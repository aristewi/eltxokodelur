# El Txoko de Lur

Web de [eltxokodelur.com](https://eltxokodelur.com): guía dogfriendly escrita a cuatro patas.

- `build/content.py`: textos de todas las páginas de destinos.
- `build/build.py`: genera la web (inicio, 'Otros', preguntas y sobre nosotros están aquí).
- `build/styles.css`: estilos.
- `site/`: la web generada, la que publica Cloudflare Pages. Las fotos van en `site/img/` con el nombre que usa cada página (por ejemplo `site/img/portada.jpg`).

Para regenerar: `python3 build/build.py`.
