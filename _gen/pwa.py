"""Piezas para que el sitio se instale como aplicacion en el movil (PWA).

El build de Cloudflare Pages solo copia *.html y *.json, asi que los iconos van
incrustados en base64 (en manifest.json y en la cabecera de cada pagina) en vez
de como ficheros PNG. Los iconos son un monograma propio, generados una vez en
_gen/pwa-iconos.json.

    python3 _gen/pwa.py      reescribe manifest.json en la raiz
"""
import json, pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
IC = json.load(open(pathlib.Path(__file__).with_name("pwa-iconos.json"), encoding="utf-8"))

# va justo despues del <meta name="viewport">; el manifiesto se pide con ruta
# absoluta, que es la de Cloudflare Pages (en GitHub Pages da 404 sin romper nada)
CABEZA = ('<link rel="manifest" href="/manifest.json">'
          '<meta name="theme-color" content="#14161a">'
          '<meta name="apple-mobile-web-app-capable" content="yes">'
          '<meta name="mobile-web-app-capable" content="yes">'
          '<meta name="apple-mobile-web-app-title" content="Briefing GRC">'
          '<meta name="apple-mobile-web-app-status-bar-style" content="black">'
          f'<link rel="apple-touch-icon" href="{IC["180"]}">')

MANIFIESTO = {
    "id": "/",
    "name": "Briefing Ciber-GRC",
    "short_name": "Briefing GRC",
    "description": "Briefing semanal de ciber-GRC en España y la UE, y boletín diario de vulnerabilidades críticas.",
    "lang": "es",
    "start_url": "/",
    "scope": "/",
    "display": "standalone",
    "background_color": "#f7f4ef",
    "theme_color": "#14161a",
    "icons": [
        {"src": IC["192"], "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": IC["512"], "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": IC["m512"], "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
    "shortcuts": [
        {"name": "Vulnerabilidades de hoy", "short_name": "Vulnerabilidades", "url": "/vulnerabilidades"},
        {"name": "Briefing semanal", "short_name": "Semanal", "url": "/"},
    ],
}


def escribe_manifiesto():
    (RAIZ / "manifest.json").write_text(json.dumps(MANIFIESTO, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    escribe_manifiesto()
    print("manifest.json escrito")
