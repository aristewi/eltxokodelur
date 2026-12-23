#!/usr/bin/env python3
"""Genera la web estática de El Txoko de Lur en ../site"""
import os, html, shutil
from content import PAGES, FORM_AMIDOGS, FORM_EMPRESA, FORM_CONTACTO, INSTAGRAM, maps

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "site")
IMG = os.path.join(OUT, "img")
DOMAIN = "https://www.eltxokodelur.com"
e = html.escape

NAV = [("inicio", "/", "Inicio"), ("dog", "/dogfriendly/", "Dogfriendly"), ("otros", "/otros/", "'Otros'"),
       ("faq", "/preguntas-frecuentes/", "Preguntas"), ("nos", "/sobre-nosotros/", "Sobre nosotros")]

NAMES = {"dogfriendly": "Dogfriendly", "euskadi": "Euskadi", "gipuzkoa": "Gipuzkoa", "donostia-san-sebastian": "Donostia",
         "restauracion": "Restauración", "playas": "Playas", "hondarribia": "Hondarribia", "rutas": "Rutas",
         "oiartzun": "Oiartzun", "minas-de-arditurri": "Arditurri", "irun": "Irún", "navarra": "Navarra",
         "foz-de-lumbier": "Foz de Lumbier", "andorra": "Andorra", "juberri": "Juberri", "ordino": "Ordino",
         "mirador-solar": "Mirador Solar", "lacs-de-tristaina": "Tristaina", "la-massana": "La Massana",
         "cami-ral": "Camí Ral", "por-descubrir": "Por descubrir", "francia": "Francia", "hendaya": "Hendaya", "sare": "Sare"}


# Qué foto (site/img/<archivo>.jpg) usa cada hueco. Los huecos sin foto no se muestran.
ALIAS = {
    "portada": "portada-playa", "puntos-de-interes": "mirador", "otros": "retrato", "lur-retrato": "retrato",
    "dogfriendly": "mirador", "euskadi": "vacas", "andorra": "arroyo", "gipuzkoa": "txingudi",
    "euskadi-gipuzkoa": "txingudi", "gipuzkoa-donostia-san-sebastian": "concha", "donostia": "concha",
    "donostia-san-sebastian-playas": "ondarreta", "donostia-concha": "concha", "donostia-ondarreta": "ondarreta",
    "gipuzkoa-hondarribia": "txingudi", "hondarribia": "txingudi", "hondarribia-rutas": "txingudi",
    "hondarribia-txingudi": "txingudi", "gipuzkoa-oiartzun": "tunel", "oiartzun": "tunel",
    "oiartzun-minas-de-arditurri": "mina", "arditurri-via": "tunel", "arditurri-minas": "mina",
    "andorra-ordino": "mirador", "ordino": "mirador", "ordino-mirador-solar": "mirador", "mirador-plataforma": "mirador",
    "ordino-la-coma": "la-coma", "tristaina": "tristaina", "ordino-lacs-de-tristaina": "tristaina",
    "tristaina-creussans": "arroyo",
    "navarra": "lumbier2", "dogfriendly-navarra": "lumbier2", "navarra-foz-de-lumbier": "lumbier2", "lumbier": "lumbier",
    "irun": "jabugo", "gipuzkoa-irun": "jabugo", "irun-restauracion": "jabugo", "irun-don-jabugo": "jabugo",
    "francia": "hendaya", "francia-hendaya": "hendaya", "francia-sare": "sare-pueblo", "hendaya-txingudi": "hendaya",
    "sare-larhun": "sare-larhun", "donostia-san-sebastian-restauracion": "mejillonera", "donostia-baluarte": "retrato",
    "donostia-mejillonera": "mejillonera", "hondarribia-playas": "playa-h", "hondarribia-kai-zaharra": "kai",
    "hondarribia-playa": "playa-h", "andorra-juberri": "juberri", "juberri": "juberri", "la-massana": "cami-ral",
    "andorra-la-massana": "cami-ral", "la-massana-cami-ral": "cami-ral", "cami-ral": "cami-ral",
    "tatuaje": "tatuaje", "los-tres": "los-tres", "lur-cachorro": "cachorro", "dogfriendly-andorra": "arroyo",
}


def photo(key, alt, note=None, tilt="-1.5", cls="polaroid"):
    """Foto tipo polaroid. Si el hueco no tiene foto, no se muestra nada."""
    key = ALIAS.get(key, key)
    found = None
    for ext in ("jpg", "jpeg", "png", "webp"):
        if os.path.exists(os.path.join(IMG, f"{key}.{ext}")):
            found = f"/img/{key}.{ext}"; break
    if not found:
        return ""
    inner = f'<img src="{found}" alt="{e(alt)}" loading="lazy" decoding="async">'
    cap = f'<figcaption>{e(note)}</figcaption>' if note else ""
    return f'<figure class="{cls}" style="--tilt:{tilt}deg">{inner}{cap}</figure>'


def layout(title, body, current="", path="/", desc=None):
    desc = desc or "Guía dogfriendly escrita a cuatro patas: sitios para visitar, dónde comer y especialistas para ir con tu perro."
    nav = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if k == current else ""}>{label}</a>' for k, href, label in NAV)
    full = f"{title} · El Txoko de Lur" if title != "El Txoko de Lur" else "El Txoko de Lur · Guía dogfriendly"
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{DOMAIN}{path}">
<meta property="og:title" content="{e(full)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{DOMAIN}{path}">
<meta property="og:image" content="{DOMAIN}/img/{ALIAS['portada']}.jpg">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Gloock&family=Work+Sans:wght@400;500;600&family=Caveat:wght@600;700&family=Courier+Prime:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
</head>
<body>
<a class="skip" href="#main">Saltar al contenido</a>
<header class="site-header">
  <div class="topbar"><div class="wrap"><span>GUÍA DOGFRIENDLY ESCRITA A CUATRO PATAS</span><span class="tb-right"><nav class="langs" aria-label="Idioma"></nav><a href="{INSTAGRAM}">@lurthebluemerle</a></span></div></div>
  <div class="wrap bar">
    <a class="brand" href="/"><span class="brand-name">El Txoko de Lur</span><span class="brand-hand">y sus aitatxos</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="Menú"><span></span><span></span><span></span></button>
    <nav id="nav" class="main-nav" aria-label="Principal">{nav}<a class="btn" href="{FORM_AMIDOGS}">Colabora</a></nav>
    <script>document.querySelector('.menu-btn').addEventListener('click',function(){{var o=this.getAttribute('aria-expanded')==='true';this.setAttribute('aria-expanded',!o);document.getElementById('nav').classList.toggle('open',!o)}})</script>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-top">
      <div class="foot-text">
        <p class="hand big">¡Nos vemos en el próximo txoko!</p>
        <p>Una pareja de Gipuzkoa y su border collie contando dónde se puede ir con perro. Solo lugares petfriendly; los que Lur aún no ha visitado van marcados.</p>
      </div>
      <div class="foot-links">
        <nav aria-label="Pie"><a href="/dogfriendly/">Dogfriendly</a><a href="/otros/">'Otros'</a><a href="/preguntas-frecuentes/">Preguntas frecuentes</a></nav>
        <nav aria-label="Más"><a href="/sobre-nosotros/">Sobre nosotros</a><a href="https://pawelcome.com">Pawelcome</a><a href="{FORM_CONTACTO}">Contacto</a><a href="{INSTAGRAM}">Instagram</a></nav>
      </div>
    </div>
    <div class="foot-bottom mono"><span>© 2024–2026 @LURTHEBLUEMERLE · CC BY-NC-ND 4.0</span><span>HECHO CON PELOS EN EL TECLADO</span></div>
  </div>
</footer>
</body>
</html>
"""


def crumbs(path):
    parts = path.split("/")
    out, acc = [], ""
    for i, p in enumerate(parts):
        acc += "/" + p
        name = NAMES.get(p, p).upper()
        out.append(f'<span aria-current="page">{e(name)}</span>' if i == len(parts) - 1 else f'<a href="{acc}/">{e(name)}</a>')
    return '<nav class="crumbs mono" aria-label="Ruta">' + " / ".join(out) + "</nav>"


def paras(ps):
    return "".join(f"<p>{e(p)}</p>" for p in ps)


def maplink(q):
    return f'<a class="maplink mono" href="{maps(q)}">VER EN EL MAPA ↗</a>' if q else ""


def page_head(p, path):
    sub = f'<p class="hand sub">{e(p["subtitle"])}</p>' if p.get("subtitle") else ""
    kick = f'<p class="kicker mono">{e(p["kicker"])}</p>' if p.get("kicker") else ""
    return f'<section class="wrap page-head">{crumbs(path)}{kick}<h1>{e(p["title"])}</h1>{sub}</section>'


def card_list(children):
    rows = []
    for i, (name, desc, href) in enumerate(children, 1):
        key = "-".join(href.split("/")[-2:])
        rows.append(f'''<a class="row" href="/{href}/">
  <span class="num mono">{i:02d}</span>
  <div class="row-text"><h3>{e(name)}</h3><p>{e(desc)}</p></div>
  {photo(key, f"Lur en {name}", cls="thumb", tilt="0")}
  <span class="arrow" aria-hidden="true">→</span>
</a>''')
    return f'<div class="rows">{"".join(rows)}</div>'


def soon(items, note="ya estoy haciendo la maleta"):
    if not items: return ""
    stamps = "".join(f'<span class="stamp soft">{e(s.upper())}</span>' for s in items)
    return f'<section class="wrap soon"><div><h2>Próximamente…</h2><p class="hand">{note}</p></div><div class="stamps">{stamps}</div></section>'


def render_index(p, path):
    groups = ""
    for gname, items in p["groups"]:
        cards = "".join(f'''<a class="dest" href="/{href}/">
  {photo(href.split("/")[-1], f"Lur en {name}", tilt="0", cls="dest-photo") or '<div class="dest-band"></div>'}
  <div><h3>{e(name)}</h3><p>{e(places)}</p><span class="mono more">VER SITIOS →</span></div>
</a>''' for name, places, href in items)
        groups += f'<section class="wrap group"><h2 class="mono label">{gname}</h2><div class="dests">{cards}</div></section>'
    head = f'''<section class="wrap page-head split">
  <div><p class="kicker mono">{e(p["kicker"])}</p><h1>{e(p["title"])}</h1>
  <p class="lead">Cada destino tiene sus sitios para visitar y dónde comer. Todo probado por Lur.</p></div>
  {photo(p["photo"], "Lur de excursión por la montaña", p["note"], "2")}
</section>'''
    wl = '<section class="wrap pw-strip"><p><strong>Lista de deseos de Lur:</strong> sitios que aún no hemos visitado pero que tenemos apuntados. <a href="/dogfriendly/por-descubrir/">Ver los sitios por descubrir →</a></p></section>' if p.get("wishlist") else ""
    pw = wl + '<section class="wrap pw-strip"><p><strong>¿Buscas un sitio que no está aquí?</strong> Míralo en <a href="https://pawelcome.com">Pawelcome</a>, nuestro mapa de lugares donde dejan entrar con perro.</p></section>'
    return head + groups + pw + soon(p.get("soon"))


def render_hub(p, path):
    body = page_head(p, path)
    intro = paras(p.get("intro", []))
    if p.get("bullets"):
        intro += "<ul>" + "".join(f"<li>{e(b)}</li>" for b in p["bullets"]) + "</ul>"
    if intro:
        body += f'<section class="wrap intro split"><div class="prose">{intro}</div>{photo(p["photo"], "Lur en " + p["title"], "por aquí he estado", "2")}</section>'
    for t, txt in p.get("extra", []):
        ph = photo(p["extra_photo"], t, tilt="-1") if p.get("extra_photo") else ""
        body += f'<section class="wrap note-card{" split" if ph else ""}"><div><h2>{e(t)}</h2>{paras(txt.split(chr(10)))}</div>{ph}</section>'
    n = len(p["children"])
    body += f'''<section class="wrap list">
  <div class="list-head"><h2 class="mono label">¿DÓNDE HEMOS ESTADO DE VISITA?</h2><span class="mono count">{n} {"SITIO" if n == 1 else "SITIOS"}</span></div>
  {card_list(p["children"])}
  {maplink(p.get("map"))}
</section>'''
    return body + soon(p.get("soon"))


def render_detail(p, path):
    body = page_head(p, path)
    if p.get("badge"):
        a, b = p["badge"]
        body = body.replace("</section>", f'<div class="badge"><p class="mono">{e(a)}</p><p>{e(b)}</p></div></section>', 1)
    lead = p.get("lead")
    if lead:
        lead = [lead] if isinstance(lead, str) else lead
        body += f'<section class="wrap lead-block prose">{paras(lead)}</section>'
    if p.get("section"):
        body += f'<h2 class="wrap mono label section-label">{e(p["section"])}</h2>'
    for i, en in enumerate(p["entries"], 1):
        side = "flip" if i % 2 == 0 else ""
        sub = f'<p class="hand sub">{e(en["sub"])}</p>' if en.get("sub") else ""
        bl = ("<ul>" + "".join(f"<li>{e(b)}</li>" for b in en["bullets"]) + "</ul>") if en.get("bullets") else ""
        after = paras(en.get("after", []))
        acts = ""
        if en.get("link"):
            acts += f'<a class="btn" href="{e(en["link"][1])}">{e(en["link"][0])}</a>'
        acts += maplink(en.get("map"))
        media = photo(en.get("photo", ""), f'{en["title"]} con Lur', en.get("note"), "-1.5" if i % 2 else "1.5")
        if en.get("video"):
            media += f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{en["video"]}" title="Vídeo: {e(en["title"])}" loading="lazy" allow="encrypted-media; picture-in-picture" allowfullscreen></iframe></div>'
        body += f'''<article class="wrap entry {side}">
  <div class="media">{media}</div>
  <div class="prose"><p class="num mono">{i:02d}</p><h2>{e(en["title"])}</h2>{sub}{paras(en["paras"])}{bl}{after}<div class="actions">{acts}</div></div>
</article>'''
    parent = "/".join(path.split("/")[:-1])
    body += f'<nav class="wrap back mono"><a href="/{parent}/">← VOLVER A {e(NAMES.get(parent.split("/")[-1], "").upper())}</a></nav>'
    return body


# ---------------- PÁGINAS FIJAS ----------------
def home():
    stamps = [("EUSKADI", "dogfriendly/euskadi"), ("NAVARRA", "dogfriendly/navarra"),
              ("ANDORRA", "dogfriendly/andorra"), ("FRANCIA", "dogfriendly/francia")]
    st = "".join(f'<a class="stamp" style="--tilt:{t}deg" href="/{h}/">{n}</a>' for (n, h), t in zip(stamps, [-4, 3, -2, 5]))
    return f'''<section class="hero">
  {photo("portada", "Lur, border collie blue merle, tumbado en la playa de Ondarreta", cls="hero-img", tilt="0").replace('loading="lazy"', 'fetchpriority="high"')}
  <p class="hand hero-note">este soy yo ↓</p>
</section>
<div class="wrap hero-card-wrap"><div class="hero-card">
  <p class="mono kicker">KAIXO! · BIENVENIDOS</p>
  <h1>El Txoko de Lur</h1>
  <p>Disfrutando de este pequeño mundo lleno de aventuras. Aquí apuntamos todos los sitios a los que he ido con mis aitatxos, para que no dejéis a vuestro perro en casa.</p>
</div></div>

<section class="wrap how">
  <div><h2>Perderse<br><span class="hand">sin salir de casa</span></h2><p class="hand note">el menú de arriba es vuestro mapa</p></div>
  <ol class="steps">
    <li><span class="mono">01</span><div><h3>Sitios para visitar</h3><p>Por cada país y cada provincia, los lugares más chulos que hemos pisado.</p></div></li>
    <li><span class="mono">02</span><div><h3>Dónde comer en familia</h3><p>Bares y restaurantes donde me han puesto agua, sitio y alguna chuche.</p></div></li>
    <li><span class="mono">03</span><div><h3>Especialistas</h3><p>Veterinarios, peluqueros, tatuadores… gente de confianza en lo suyo.</p></div></li>
  </ol>
</section>

<section class="passport"><div class="wrap">
  <div class="passport-head"><h2>Mi pasaporte</h2><a class="mono" href="/dogfriendly/">VER TODOS LOS DESTINOS →</a></div>
  <div class="stamps">{st}<span class="hand soon-note">y pronto… Vall d'Aran, Asturias, Andalucía y Salamanca</span></div>
</div></section>

<section class="wrap pawelcome">
  <div class="pw-card">
    <p class="mono kicker">HECHO POR NOSOTROS</p>
    <h2>Pawelcome</h2>
    <p class="hand sub">¿dejan entrar con perro?</p>
    <p>Hemos creado un mapa gratuito, hecho entre toda la comunidad, para saber antes de ir en qué bares, restaurantes, hoteles, tiendas, playas y parques puedes entrar con tu perro. También tiene avisos de peligros para perros, veterinarios de urgencia y parques caninos.</p>
    <div class="actions"><a class="btn" href="https://pawelcome.com">Abrir el mapa</a><span class="hand">y si conoces un sitio, ¡añádelo!</span></div>
  </div>
</section>

<section class="wrap duo">
  <a href="/dogfriendly/">{photo("puntos-de-interes", "Lur en la montaña con su arnés rojo", "Puntos de interés", "-2.5")}</a>
  <a href="/otros/" class="lower">{photo("otros", "Lur recién salido de la peluquería", "'Otros', pero igual de importantes", "2")}</a>
</section>

<section class="wrap colab">
  <div><h2>¿Eres amidogs?</h2><p>Estamos encantados de hacer amidogs por el mundo. Si conoces rincones con tu perro y quieres contarlos desde tu experiencia, este también es tu txoko. ¡Anímate!</p><a class="btn" href="{FORM_AMIDOGS}">Enviar colaboración</a></div>
  <div><h2>¿Tienes una empresa?</h2><p>Para tener tu entrada en la web solo hay una condición: ser petfriendly. Si la cumples, no dudes en escribirnos.</p><a class="btn" href="{FORM_EMPRESA}">Enviar colaboración</a></div>
</section>

<section class="contact"><div class="wrap">
  <div><h2>¿Dudas? Escríbenos</h2><p>Si necesitáis ayuda en alguna ciudad o simplemente nos queréis conocer más, aquí estamos.</p></div>
  <div class="contact-actions"><a class="btn light" href="{FORM_CONTACTO}">Enviar mensaje</a><a class="hand" href="{INSTAGRAM}">o por DM en Instagram</a></div>
</div></section>'''


def otros():
    W = "https://api.whatsapp.com/send?phone="
    return f'''<section class="wrap page-head split">
  <div><h1>'Otros'</h1><p class="hand sub">pero igual de importantes</p>
  <p class="lead">Sitios igual o más importantes que los de visitar: veterinarios, peluqueros y demás gente que ha conocido Lur y que creemos que os puede servir. Para los peludos, y para los que no somos tan perros.</p>
  <nav class="chips mono" aria-label="En esta página"><a href="#vet">VETERINARIO</a><a href="#pelu">PELUQUERÍA</a><a href="#tattoo">TATUADORA</a><a href="#tech">ÁREA TECNOLÓGICA</a></nav></div>
  {photo("otros", "Lur recién salido de la peluquería", "blancura polar recuperada", "2")}
</section>

<article id="vet" class="wrap pro">
  <p class="mono label">VETERINARIO</p>
  <div class="pro-grid">
    <div class="prose"><h2>Nagusia</h2>
      <p>Es una clínica veterinaria en la calle Mayor de Hernani (Gipuzkoa). La lleva Emma, la veterinaria que tanto quiero.</p>
      <p>Desde que llegué a casa, por suerte o por desgracia, he tenido que pasar bastante tiempo en veterinarios. Nada más llegar fui por primera vez a ver a Emma y desde entonces le tengo un cariño especial. Aunque suene raro, me encanta ir al veterinario: tiro de la correa para que me lleven a visitarla.</p>
      <p>Aquí me han curado de varios problemas, sobre todo de uno: solo me había bajado un testículo en vez de dos. Gracias a Emma, que me dio un medicamento milagroso, terminó de bajarme el que me faltaba. Aunque la historia no terminó así: mis aitatxos acabaron castrándome.</p>
    </div>
    <aside class="info"><p class="mono">DÓNDE</p><p>Calle Mayor, Hernani (Gipuzkoa)</p><p class="mono">TELÉFONO</p><p><a href="tel:+34943557866">943 557 866</a></p>{maplink("Clínica veterinaria Nagusia Hernani")}</aside>
  </div>
</article>

<article id="pelu" class="wrap pro">
  <p class="mono label">PELUQUERÍA</p>
  <div class="pro-grid">
    <div class="prose"><h2>The Pelos Donostia</h2>
      <p>Como muchos sabéis, mi peluquería estrella es <a href="https://www.instagram.com/thepelosdonosti/">@thepelosdonosti</a>. La lleva Miriam, una chica majísima con pasión por los animales.</p>
      <p>El local es súper chulo, muy moderno y relajante. Van perros de todos los pelajes, pero ojo: hay que ir desparasitado para no crear ningún tipo de plaga entre los clientes.</p>
      <p>Cuando salgo de aquí recupero mi blancura polar y el pelo en modo pompón, como cuando era un bebé recién llegado a casa.</p>
    </div>
    <aside class="info"><p class="mono">CITAS</p><p>Por WhatsApp, Instagram o correo electrónico.</p><a class="btn" href="{W}34678239773">Reservar cita</a><p class="hand">¡corred, que las citas vuelan!</p>{maplink("The Pelos Donosti")}</aside>
  </div>
</article>

<article id="tattoo" class="wrap pro">
  <p class="mono label">TATUADORA</p>
  <div class="pro-grid flip">
    {photo("tatuaje", "Retrato realista de Lur tatuado por Alazne", "mi retrato, en piel", "-2")}
    <div class="prose"><h2>Alazne</h2><p class="hand sub"><a href="https://www.instagram.com/alaznetattoo/">@alaznetattoo</a></p>
      <p>Una artistaza que conocimos hace bien poquito, amante de los animales como nosotros. ¡Una tatuadora de diez!</p>
      <p>Tiene un local pequeño y acogedor en el que pone todo su empeño en hacer lo que le pides. A nosotros nos hizo un retrato realista, pero hace todo tipo de trabajos.</p>
      <p>Trabaja con líneas muy finas y suaves, y el dolor pasa a un segundo plano. La relación calidad-precio es muy buena, y atiende por DM en Instagram o por WhatsApp, como le venga mejor al cliente.</p>
      <div class="actions"><a class="btn" href="{W}34672402352">Reservar cita</a><a class="btn ghost" href="https://www.instagram.com/alaznetattoo/">Ir a Instagram</a></div>
    </div>
  </div>
</article>

<section id="tech" class="wrap pro">
  <p class="mono label">ÁREA TECNOLÓGICA</p>
  <div class="tech-head"><h2>Localizadores<br>que hemos probado</h2>
  <p>Hemos probado los tres y, por suerte, nunca hemos tenido que usar el localizador. El Tractive es el más completo, pero no es para todos los bolsillos, así que os dejamos también otras opciones más económicas.</p></div>
  <div class="table-wrap"><table>
    <thead><tr><th></th><th>AirTag</th><th>Tractive <span class="hand">el más completo</span></th><th>Animo</th></tr></thead>
    <tbody>
      <tr><th class="mono">QUÉ HACE</th><td>Localizador de corto alcance para el arnés o el collar. Funciona mientras haya iPhones cerca.</td><td>Localizador y control de actividad</td><td>Mide actividad, sueño y ladridos</td></tr>
      <tr><th class="mono">BATERÍA</th><td>Pila, no hay que cargarlo</td><td>Cargar cada 2 días aprox.</td><td>Pila, no hay que cargarlo</td></tr>
      <tr><th class="mono">COSTE EXTRA</th><td>Ninguno</td><td>Suscripción. Nosotros cogimos el plan de 2 años por 156 €</td><td>Ninguno</td></tr>
      <tr><th class="mono">OJO</th><td>Necesitas un iPhone</td><td>No es para todos los bolsillos</td><td>La app no va del todo bien, pero mide bien</td></tr>
      <tr><th></th><td><a href="https://www.apple.com/es/airtag/">Ver AirTag →</a></td><td><a href="https://tractive.com/r/g1XKN7">Localiza a tu mascota →</a></td><td><a href="https://www.amazon.es/dp/B07HZQ5PG7">Ver Animo →</a></td></tr>
    </tbody>
  </table></div>
</section>'''


def faq():
    return f'''<section class="wrap page-head"><h1>Preguntas frecuentes</h1><p class="hand sub">¿no está la tuya? pregúntanos</p></section>
<section class="wrap faq">
  <details open><summary>¿Cómo puedo contactar?</summary>
    <p>En la parte de abajo de la página de inicio hay dos formularios, uno si eres particular y otro si eres empresa. Haz clic en el tuyo y te contestaremos lo antes posible.</p>
    <p>También podéis escribirnos por mensaje directo en Instagram, a <a href="{INSTAGRAM}">@lurthebluemerle</a>.</p>
  </details>
  <details><summary>¿Quieres colaborar y no sabes cómo?</summary>
    <p>No te preocupes: rellena el primer formulario y empieza el mensaje con la palabra <strong>COLABORACIÓN</strong>, así lo podremos filtrar.</p>
    <p>Puede ser sobre sitios turísticos que hayáis visitado con vuestros perretes o sobre lugares para comer que sean petfriendly. Siempre mencionaremos y daremos las gracias a quien colabore.</p>
  </details>
  <div class="actions"><a class="btn" href="{FORM_AMIDOGS}">Formulario particulares</a><a class="btn ghost" href="{FORM_EMPRESA}">Formulario empresas</a></div>
</section>'''


def about():
    return f'''<section class="wrap page-head"><h1>¿Quién es Lur?</h1></section>
<section class="wrap about">
  <div class="passport-card">
    <div class="mono pc-head">PASAPORTE PERRUNO</div>
    <div class="pc-body">
      {photo("lur-retrato", "Retrato de Lur", tilt="0", cls="pc-photo")}
      <dl><dt>NOMBRE</dt><dd>Lur <span class="hand">(Lurtxito)</span></dd><dt>RAZA</dt><dd>Border collie blue merle</dd><dt>NACIMIENTO</dt><dd>Finales de marzo de 2020</dd><dt>PADRES</dt><dd>Doble merle</dd><dt>CASA</dt><dd>Gipuzkoa, con sus aitatxos</dd></dl>
    </div>
  </div>
  <div class="prose">
    <p>Mis aitatxos (padres, en euskera) me acogieron con un mes y medio de vida. Era un pomponcito y parece ser que les enamoré.</p>
    <p>Tuve la suerte de que, el mismo día que me llevaron a casa, fuimos a la veterinaria: estaba lleno de gusanos y ella me lo solucionó. Al día siguiente cambié de humor y empecé a ser más feliz.</p>
    <p>Como buen border collie, no paro. Me encanta visitar sitios nuevos, y no tan nuevos, y explorar todos los rincones posibles.</p>
    <blockquote class="hand">No sabemos muy bien quién salvó a quién, pero aquí estamos.</blockquote>
  </div>
</section>
<section class="wrap pup">{photo("lur-cachorro", "Lur de cachorro mirando a cámara", "Dos meses y medio de amor", "-2")}</section>
<section class="wrap why">
  <div><p class="mono label">¿POR QUÉ ESTAMOS AQUÍ?</p><h2>¿Quiénes están detrás de «Lurtxito»?</h2></div>
  <div class="prose">
    <p>Somos una pareja joven de Gipuzkoa a la que le encanta hacer vida con su perro, Lur, o como le llamamos nosotros, Lurtxito.</p>
    <p>Pensamos que la mejor manera de ayudar a la comunidad perruna es contar lo que vivimos con él en diferentes ciudades. Y así, que nadie tenga que dejar a su perro en casa.</p>
    <p>El objetivo de esta web es descubrir lugares petfriendly, para nosotros y para todos los demás, y contaros nuestras aventuras.</p>
    {photo("los-tres", "Lur con sus aitatxos en la montaña", "los tres", "1.5")}
  </div>
</section>'''


def write(path, html_):
    d = os.path.join(OUT, path) if path else OUT
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(html_)


def main():
    os.makedirs(OUT, exist_ok=True)
    shutil.copy(os.path.join(HERE, "styles.css"), os.path.join(OUT, "styles.css"))
    shutil.copy(os.path.join(HERE, "favicon.svg"), os.path.join(OUT, "favicon.svg"))
    write("", layout("El Txoko de Lur", home(), "inicio", "/"))
    write("otros", layout("'Otros'", otros(), "otros", "/otros/"))
    write("preguntas-frecuentes", layout("Preguntas frecuentes", faq(), "faq", "/preguntas-frecuentes/"))
    write("sobre-nosotros", layout("Sobre nosotros", about(), "nos", "/sobre-nosotros/"))
    for path, p in PAGES.items():
        r = {"index": render_index, "hub": render_hub, "detail": render_detail}[p["kind"]]
        write(path, layout(p["title"], r(p, path), "dog", f"/{path}/"))
    nf = '<section class="wrap page-head"><h1>Aquí no hay nada</h1><p class="hand sub">ni un hueso enterrado</p><p class="lead">Puede que la página haya cambiado de sitio. Vuelve al <a href="/">inicio</a> o mira todos los <a href="/dogfriendly/">destinos dogfriendly</a>.</p></section>'
    open(os.path.join(OUT, "404.html"), "w").write(layout("Página no encontrada", nf))
    # Redirecciones de las direcciones antiguas de Google Sites
    from urllib.parse import quote
    red = ["/inicio / 301", "/inicio/ / 301"]
    for old, new in [("/dogfriendly/euskadi/gipuzkoa/donostia-san-sebastian/restauración", "/dogfriendly/euskadi/gipuzkoa/donostia-san-sebastian/restauracion/"),
                     ("/dogfriendly/euskadi/gipuzkoa/irún", "/dogfriendly/euskadi/gipuzkoa/irun/"),
                     ("/dogfriendly/euskadi/gipuzkoa/irún/restauración", "/dogfriendly/euskadi/gipuzkoa/irun/restauracion/"),
                     ("/dogfriendly/andorra/la-massana/camí-ral", "/dogfriendly/andorra/la-massana/cami-ral/")]:
        red.append(f"{quote(old)} {new} 301")
    for soonp in ["vall-daran", "asturias", "andalucia", "castilla-y-le%C3%B3n/salamanca", "portugal", "euskadi/araba", "euskadi/bizkaia"]:
        red.append(f"/dogfriendly/{soonp} /dogfriendly/ 302")
    open(os.path.join(OUT, "_redirects"), "w").write("\n".join(red) + "\n")
    urls = ["/", "/otros/", "/preguntas-frecuentes/", "/sobre-nosotros/"] + [f"/{p}/" for p in PAGES]
    open(os.path.join(OUT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "".join(f"  <url><loc>{DOMAIN}{p}{u}</loc></url>\n" for p in ("", "/eu", "/fr", "/en") for u in urls) + "</urlset>\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    print(len(urls), "páginas")


LANGS = [("es", "ES", "Castellano"), ("eu", "EU", "Euskara"), ("fr", "FR", "Français"), ("en", "EN", "English")]


def translate_site():
    """Crea /eu/, /fr/ y /en/ a partir de las páginas en castellano y añade el selector de idioma."""
    import json, glob, re
    from bs4 import BeautifulSoup, Comment
    src = json.load(open(os.path.join(HERE, "strings_es.json")))
    maps = {"es": {}}
    for code, _, _ in LANGS[1:]:
        tr = json.load(open(os.path.join(HERE, "i18n", f"{code}.json")))
        maps[code] = {src[int(k)]: v for k, v in tr.items()}
    files = [f for f in glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True)
             if os.path.relpath(f, OUT).split(os.sep)[0] not in ("eu", "fr", "en")]
    static = ("/img/", "/styles.css", "/favicon.svg")
    missing = set()
    for f in files:
        rel = os.path.relpath(f, OUT).replace(os.sep, "/")
        path = "/" + (rel[:-len("index.html")] if rel.endswith("index.html") else rel)
        html_es = open(f).read()
        for code, short, name in LANGS:
            m = maps[code]
            soup = BeautifulSoup(html_es, "html.parser")
            soup.html["lang"] = code
            if code != "es":
                for t in soup.find_all(string=True):
                    if isinstance(t, Comment) or t.parent.name in ("script", "style"):
                        continue
                    s = t.strip()
                    if not s:
                        continue
                    if s in m:
                        t.replace_with(t.replace(s, m[s]))
                    elif re.search("[a-záéíóúñ]{4}", s) and s not in ("@lurthebluemerle",):
                        missing.add((code, s))
                for tag in soup.find_all(True):
                    for a in ("alt", "aria-label", "title", "content"):
                        v = tag.get(a)
                        if v and v.strip() in m:
                            tag[a] = m[v.strip()]
                for a in soup.find_all(["a", "link", "meta"]):
                    for attr in ("href", "content"):
                        v = a.get(attr)
                        if not v:
                            continue
                        if attr == "href" and v.startswith("/") and not v.startswith(static) and not v.startswith("//"):
                            a[attr] = f"/{code}{v}"
                        elif v.startswith(DOMAIN + "/") and not v.startswith(DOMAIN + "/img/"):
                            a[attr] = DOMAIN + f"/{code}" + v[len(DOMAIN):]
            head = soup.head
            for old in head.find_all("link", rel="alternate", hreflang=True):
                old.decompose()
            for c2, _, _ in LANGS:
                l = soup.new_tag("link", rel="alternate", hreflang=c2, href=DOMAIN + ("" if c2 == "es" else f"/{c2}") + path)
                head.append(l)
            nav = soup.find("nav", class_="langs")
            if nav:
                nav.clear()
                nav["aria-label"] = {"es": "Idioma", "eu": "Hizkuntza", "fr": "Langue", "en": "Language"}[code]
                for c2, s2, n2 in LANGS:
                    a = soup.new_tag("a", href=("" if c2 == "es" else f"/{c2}") + path, hreflang=c2, lang=c2, title=n2)
                    a.string = s2
                    if c2 == code:
                        a["aria-current"] = "true"
                    nav.append(a)
            dest = f if code == "es" else os.path.join(OUT, code, rel)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            open(dest, "w").write(str(soup))
    if missing:
        print("Sin traducir:", len(missing))
        for x in sorted(missing)[:40]:
            print("  ", x)


if __name__ == "__main__":
    main()
    translate_site()
