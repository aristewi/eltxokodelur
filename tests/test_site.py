"""Pruebas de la web estática de El Txoko de Lur.

Se ejecutan con:  python3 -m pytest -q tests
Cada sesión construye la web completa en una carpeta temporal, así que
las pruebas no tocan la carpeta site/ que se publica.
"""
import glob
import json
import os
import re
import shutil
import sys
from urllib.parse import unquote, urlparse

import pytest
from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "build")
sys.path.insert(0, BUILD)

import build  # noqa: E402
from content import PAGES  # noqa: E402

LANGS = ["es", "eu", "fr", "en"]
DOMAIN = build.DOMAIN
FIXED = ["", "otros", "preguntas-frecuentes", "sobre-nosotros"]
ALL_PATHS = FIXED + list(PAGES)


def page_file(out, lang, path):
    parts = [out] + ([] if lang == "es" else [lang]) + ([path] if path else []) + ["index.html"]
    return os.path.join(*parts)


def soup_of(out, lang, path):
    with open(page_file(out, lang, path), encoding="utf-8") as f:
        return BeautifulSoup(f.read(), "html.parser")


def run_build(out, monkeypatch):
    """Construye la web en `out` usando las fotos reales."""
    os.makedirs(os.path.join(out, "img"), exist_ok=True)
    for f in glob.glob(os.path.join(ROOT, "site", "img", "*")):
        shutil.copy(f, os.path.join(out, "img"))
    monkeypatch.setattr(build, "OUT", out)
    monkeypatch.setattr(build, "IMG", os.path.join(out, "img"))
    build.main()
    build.translate_site()


@pytest.fixture(scope="session")
def site(tmp_path_factory):
    mp = pytest.MonkeyPatch()
    out = str(tmp_path_factory.mktemp("site"))
    run_build(out, mp)
    yield out
    mp.undo()


# ---------------------------------------------------------------- funciones sueltas

class TestPhoto:
    def test_hueco_con_foto_usa_el_alias(self):
        html = build.photo("portada", "Lur")
        assert 'src="/img/portada-playa.jpg"' in html

    def test_hueco_sin_foto_no_pinta_nada(self):
        assert build.photo("no-existe-este-hueco", "Lur") == ""

    def test_clave_vacia_no_pinta_nada(self):
        assert build.photo("", "Lur") == ""

    def test_alt_y_pie_se_escapan(self):
        html = build.photo("retrato", 'Lur "el <malo>"', note="a & b <i>")
        assert 'alt="Lur &quot;el &lt;malo&gt;&quot;"' in html
        assert "<figcaption>a &amp; b &lt;i&gt;</figcaption>" in html

    def test_sin_pie_no_hay_figcaption(self):
        assert "figcaption" not in build.photo("retrato", "Lur")

    def test_busca_otras_extensiones(self, tmp_path, monkeypatch):
        (tmp_path / "solo-png.png").write_bytes(b"x")
        monkeypatch.setattr(build, "IMG", str(tmp_path))
        assert 'src="/img/solo-png.png"' in build.photo("solo-png", "x")

    def test_todos_los_alias_apuntan_a_una_foto_que_existe(self):
        img = os.path.join(ROOT, "site", "img")
        faltan = sorted({v for v in build.ALIAS.values()
                         if not any(os.path.exists(os.path.join(img, f"{v}.{x}")) for x in ("jpg", "jpeg", "png", "webp"))})
        assert faltan == []


class TestHelpers:
    def test_migas_de_pan(self):
        html = build.crumbs("dogfriendly/euskadi/gipuzkoa")
        assert '<a href="/dogfriendly/">DOGFRIENDLY</a>' in html
        assert '<a href="/dogfriendly/euskadi/">EUSKADI</a>' in html
        assert '<span aria-current="page">GIPUZKOA</span>' in html

    def test_migas_con_un_solo_nivel(self):
        html = build.crumbs("dogfriendly")
        assert "<a " not in html and 'aria-current="page">DOGFRIENDLY<' in html

    def test_migas_de_un_tramo_sin_nombre_usan_el_slug(self):
        assert "TRAMO-NUEVO" in build.crumbs("dogfriendly/tramo-nuevo")

    def test_parrafos_escapan_html(self):
        assert build.paras(["<b>hola</b>", "a & b"]) == "<p>&lt;b&gt;hola&lt;/b&gt;</p><p>a &amp; b</p>"

    def test_parrafos_vacios(self):
        assert build.paras([]) == ""

    def test_enlace_mapa_solo_si_hay_lugar(self):
        assert build.maplink(None) == "" and build.maplink("") == ""
        assert "google.com/maps" in build.maplink("Playa de Ondarreta")

    def test_proximamente_vacio_no_pinta_nada(self):
        assert build.soon(None) == "" and build.soon([]) == ""

    def test_detalle_sin_foto_ni_enlace_no_falla(self):
        p = dict(kind="detail", title="T", entries=[dict(title="Sitio", paras=["Texto"])])
        html = build.render_detail(p, "dogfriendly/prueba")
        assert "<h2>Sitio</h2>" in html and "<img" not in html and 'class="btn"' not in html

    def test_detalle_escapa_el_enlace(self):
        p = dict(kind="detail", title="T",
                 entries=[dict(title="S", paras=[], link=('Web "oficial"', 'https://a.com/?x=1&y="2"'))])
        a = BeautifulSoup(build.render_detail(p, "dogfriendly/x"), "html.parser").find("a", class_="btn")
        assert a["href"] == 'https://a.com/?x=1&y="2"'
        assert a.get_text() == 'Web "oficial"'


# ---------------------------------------------------------------- contenido

class TestContenido:
    def test_cada_pagina_tiene_tipo_valido_y_titulo(self):
        for path, p in PAGES.items():
            assert p["kind"] in ("index", "hub", "detail"), path
            assert p.get("title"), path

    def test_paginas_de_detalle_tienen_entradas_completas(self):
        for path, p in PAGES.items():
            if p["kind"] == "detail":
                assert p["entries"], path
                for en in p["entries"]:
                    assert en.get("title") and isinstance(en.get("paras"), list), (path, en.get("title"))

    def test_hijos_de_los_hubs_existen(self):
        for path, p in PAGES.items():
            for _, _, href in p.get("children", []):
                assert href in PAGES, f"{path} enlaza a {href}, que no existe"

    def test_los_sitios_sin_visitar_estan_marcados_y_sin_fotos(self):
        p = PAGES["dogfriendly/por-descubrir"]
        assert p["badge"][0] == "TODAVÍA NO HEMOS IDO"
        assert all("photo" not in en for en in p["entries"])
        for en in p["entries"]:
            if en.get("link"):
                assert en["link"][1].startswith("https://")


# ---------------------------------------------------------------- traducciones

class TestTraducciones:
    def test_tablas_validas(self):
        src = json.load(open(os.path.join(BUILD, "strings_es.json"), encoding="utf-8"))
        assert len(src) == len(set(src)), "hay frases repetidas en strings_es.json"
        for code in LANGS[1:]:
            tr = json.load(open(os.path.join(BUILD, "i18n", f"{code}.json"), encoding="utf-8"))
            for k, v in tr.items():
                assert 0 <= int(k) < len(src), (code, k)
                assert v.strip(), (code, k)

    # Nombres propios y palabras clave que se dejan tal cual en algún idioma.
    SE_QUEDAN = {
        "Andorra", "San Sebastián", "La Concha", "DONOSTIA – SAN SEBASTIÁN", "Donostia – San Sebastián",
        "Irún", "Irún · El Txoko de Lur", "IRÚN", "Donostia · Hondarribia · Oiartzun · Irún", "Sare",
        "Sare · El Txoko de Lur", "SARE", "Le Train de la Rhune",
        "Gipuzkoa · Donostia · Hondarribia · Oiartzun · Irún", "Foz de Lumbier", "VALL D'ARAN", "SALAMANCA",
        "PORTUGAL", "Foz de Lumbier · El Txoko de Lur", "FOZ DE LUMBIER", "ASTURIAS",
        "COLABORACIÓN",  # palabra que el lector escribe en el formulario: no se traduce
    }

    def test_cada_frase_tiene_los_tres_idiomas(self):
        src = json.load(open(os.path.join(BUILD, "strings_es.json"), encoding="utf-8"))
        tabla = {c: json.load(open(os.path.join(BUILD, "i18n", f"{c}.json"), encoding="utf-8")) for c in LANGS[1:]}
        todas = set().union(*tabla.values())
        # Una frase traducida a un idioma pero no a otro sale a medias, salvo los nombres que se quedan igual.
        a_medias = sorted({src[int(k)] for c, t in tabla.items() for k in todas - set(t)} - self.SE_QUEDAN)
        assert a_medias == []
        # Lo que no tiene traducción en ningún idioma tiene que ser un nombre, no una frase en castellano.
        sin_nada = [s for i, s in enumerate(src) if str(i) not in todas and s != "html"]
        frases = [s for s in sin_nada if re.search(r"(^|\s)[a-záéíóúñ]{4,}", s)]
        assert frases == []

    @pytest.mark.parametrize("lang", LANGS[1:])
    def test_no_queda_castellano_traducible(self, site, lang):
        src = json.load(open(os.path.join(BUILD, "strings_es.json"), encoding="utf-8"))
        tr = json.load(open(os.path.join(BUILD, "i18n", f"{lang}.json"), encoding="utf-8"))
        traducibles = {src[int(k)] for k, v in tr.items() if v != src[int(k)] and len(src[int(k)]) > 12}
        sobra = []
        for path in ALL_PATHS:
            s = soup_of(site, lang, path)
            for t in s.find_all(string=True):
                if t.strip() in traducibles:
                    sobra.append((path, t.strip()))
        assert sobra == []


# ---------------------------------------------------------------- web construida

class TestWeb:
    @pytest.mark.parametrize("lang", LANGS)
    def test_existen_todas_las_paginas(self, site, lang):
        for path in ALL_PATHS:
            assert os.path.exists(page_file(site, lang, path)), (lang, path)
        assert os.path.exists(os.path.join(site, "404.html"))

    @pytest.mark.parametrize("lang", LANGS)
    def test_estructura_basica(self, site, lang):
        for path in ALL_PATHS:
            s = soup_of(site, lang, path)
            assert s.html["lang"] == lang, path
            assert len(s.find_all("h1")) == 1, path
            assert s.title and s.title.get_text().strip(), path
            assert s.find("meta", attrs={"name": "description"})["content"].strip(), path

    @pytest.mark.parametrize("lang", LANGS)
    def test_hreflang_y_selector_de_idioma(self, site, lang):
        for path in ALL_PATHS:
            s = soup_of(site, lang, path)
            alts = s.find_all("link", rel="alternate")
            assert sorted(a["hreflang"] for a in alts) == sorted(LANGS), path
            sel = s.find("nav", class_="langs").find_all("a")
            assert [a["hreflang"] for a in sel] == LANGS, path
            actual = [a["hreflang"] for a in sel if a.get("aria-current") == "true"]
            assert actual == [lang], path

    @pytest.mark.parametrize("lang", LANGS)
    def test_canonical_en_su_idioma(self, site, lang):
        for path in ALL_PATHS:
            can = soup_of(site, lang, path).find("link", rel="canonical")["href"]
            pref = "" if lang == "es" else f"/{lang}"
            assert can == f"{DOMAIN}{pref}/{path + '/' if path else ''}", (lang, path)

    @pytest.mark.parametrize("lang", LANGS)
    def test_enlaces_internos_no_rotos(self, site, lang):
        rotos = []
        for path in ALL_PATHS:
            s = soup_of(site, lang, path)
            for tag, attr in (("a", "href"), ("img", "src"), ("link", "href")):
                for el in s.find_all(tag):
                    v = el.get(attr)
                    if not v or not v.startswith("/") or v.startswith("//"):
                        continue
                    target = os.path.join(site, unquote(urlparse(v).path).lstrip("/"))
                    if v.endswith("/"):
                        target = os.path.join(target, "index.html")
                    if not os.path.exists(target):
                        rotos.append((path, v))
            if lang != "es":
                for a in s.find_all("a", href=re.compile(r"^/(?!img/|styles|favicon)")):
                    if a.find_parent("nav", class_="langs"):
                        continue
                    assert a["href"].startswith(f"/{lang}/"), (path, a["href"])
        assert rotos == []

    def test_imagen_para_redes_existe(self, site):
        og = soup_of(site, "es", "").find("meta", property="og:image")["content"]
        assert og.startswith(DOMAIN + "/img/")
        assert os.path.exists(os.path.join(site, og[len(DOMAIN) + 1:]))

    def test_portada_carga_la_foto_con_prioridad(self, site):
        img = soup_of(site, "es", "").select_one(".hero-img img")
        assert img["fetchpriority"] == "high" and img.get("loading") is None

    def test_enlaces_externos_seguros(self, site):
        for lang in LANGS:
            for path in ALL_PATHS:
                for a in soup_of(site, lang, path).find_all("a", href=True):
                    assert not a["href"].startswith("http://"), (lang, path, a["href"])

    def test_dogfriendly_enlaza_a_por_descubrir(self, site):
        for lang in LANGS:
            pref = "" if lang == "es" else f"/{lang}"
            hrefs = [a["href"] for a in soup_of(site, lang, "dogfriendly").find_all("a", href=True)]
            assert f"{pref}/dogfriendly/por-descubrir/" in hrefs, lang

    def test_el_pie_no_dice_que_todo_esta_visitado(self, site):
        # Hay sitios marcados como "todavía no hemos ido": el pie no puede afirmar lo contrario.
        pie = soup_of(site, "es", "dogfriendly/por-descubrir").find("footer").get_text()
        assert "todos visitados por Lur" not in pie


class TestSitemapYRedirecciones:
    def test_sitemap_completo_y_sin_repetidos(self, site):
        locs = re.findall(r"<loc>(.*?)</loc>", open(os.path.join(site, "sitemap.xml"), encoding="utf-8").read())
        assert len(locs) == len(set(locs)) == len(ALL_PATHS) * len(LANGS)
        for loc in locs:
            assert loc.startswith(DOMAIN + "/")
            rel = loc[len(DOMAIN) + 1:]
            assert os.path.exists(os.path.join(site, rel, "index.html")), loc

    def test_robots_apunta_al_sitemap(self, site):
        assert f"Sitemap: {DOMAIN}/sitemap.xml" in open(os.path.join(site, "robots.txt")).read()

    def test_redirecciones_validas(self, site):
        lineas = [l.split() for l in open(os.path.join(site, "_redirects")).read().splitlines() if l.strip()]
        origenes = [l[0] for l in lineas]
        assert len(origenes) == len(set(origenes))
        for src, dst, code in lineas:
            assert code in ("301", "302")
            assert src.isascii(), src
            assert os.path.exists(os.path.join(site, dst.lstrip("/"), "index.html")), dst
            # Una redirección nunca puede tapar una página que existe.
            assert not os.path.exists(os.path.join(site, unquote(src).strip("/"), "index.html")), src


class TestReconstruccion:
    def test_construir_dos_veces_da_lo_mismo(self, tmp_path, monkeypatch):
        out = str(tmp_path / "s")
        run_build(out, monkeypatch)
        antes = {f: open(f, encoding="utf-8").read() for f in glob.glob(out + "/**/*.html", recursive=True)}
        run_build(out, monkeypatch)
        despues = {f: open(f, encoding="utf-8").read() for f in glob.glob(out + "/**/*.html", recursive=True)}
        assert antes == despues

    def test_traducir_dos_veces_no_duplica_idiomas(self, tmp_path, monkeypatch):
        out = str(tmp_path / "s")
        run_build(out, monkeypatch)
        build.translate_site()
        s = soup_of(out, "es", "dogfriendly")
        assert len(s.find_all("link", rel="alternate")) == 4
        assert len(s.find("nav", class_="langs").find_all("a")) == 4
