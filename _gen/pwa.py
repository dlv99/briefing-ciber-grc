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
CABEZA_SIN_BOTON = CABEZA

# Boton flotante «Descárgate la aplicación». En Android y en Chrome o Edge de
# escritorio instala con un toque (evento beforeinstallprompt); en iPhone y iPad,
# donde Apple no deja instalar desde la web, abre una guia de dos pasos. No sale
# si ya se esta usando la aplicacion instalada, ni si el lector lo ha cerrado.
BOTON = r"""<style>
#appdl{position:fixed;left:50%;bottom:calc(16px + env(safe-area-inset-bottom));transform:translateX(-50%);
z-index:9999;display:none;align-items:center;gap:4px;background:#14161a;color:#fffdfa;border-radius:999px;
box-shadow:0 6px 22px rgba(0,0,0,.28);font:600 15px/1 'Inter',ui-sans-serif,-apple-system,'Segoe UI',Roboto,Arial,sans-serif}
#appdl.si{display:flex}
#appdl button{all:unset;cursor:pointer;display:flex;align-items:center;gap:9px;padding:13px 6px 13px 18px;white-space:nowrap}
#appdl button:focus-visible{outline:2px solid #F0857C;outline-offset:2px;border-radius:999px}
#appdl svg{width:18px;height:18px;flex:none}
#appdl .x{padding:13px 16px 13px 8px;color:#9aa4ae;font-size:18px}
#appguia{position:fixed;inset:0;z-index:10000;background:rgba(0,0,0,.45);display:none;align-items:flex-end;justify-content:center}
#appguia.si{display:flex}
#appguia div{background:#fffdfa;color:#14161a;width:100%;max-width:460px;border-radius:16px 16px 0 0;
padding:22px 22px calc(22px + env(safe-area-inset-bottom));font:400 16px/1.5 'Inter',ui-sans-serif,-apple-system,Arial,sans-serif}
#appguia b{font-weight:700}#appguia ol{margin:10px 0 16px;padding-left:22px}#appguia li{margin:6px 0}
#appguia button{all:unset;cursor:pointer;display:block;text-align:center;background:#14161a;color:#fffdfa;
border-radius:10px;padding:12px;font-weight:600}
@media print{#appdl,#appguia{display:none!important}}
</style><script>
(function(){
 var K="briefing-app-oculto",ev=null;
 function inst(){return (window.matchMedia&&matchMedia("(display-mode: standalone)").matches)||navigator.standalone===true;}
 function oculto(){try{return localStorage.getItem(K)==="1";}catch(e){return false;}}
 var ios=/iphone|ipad|ipod/i.test(navigator.userAgent)||(navigator.platform==="MacIntel"&&navigator.maxTouchPoints>1);
 function boton(){return document.getElementById("appdl");}
 function muestra(){var b=boton();if(b&&!inst()&&!oculto())b.className="si";}
 function quita(){var b=boton();if(b)b.className="";}
 window.addEventListener("beforeinstallprompt",function(e){e.preventDefault();ev=e;muestra();});
 window.addEventListener("appinstalled",function(){ev=null;quita();});
 document.addEventListener("DOMContentLoaded",function(){
  var d=document.createElement("div");d.id="appdl";
  d.innerHTML='<button type="button" id="appdl-si"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12m0 0-4.5-4.5M12 15l4.5-4.5"/><path d="M4 17v2.5A1.5 1.5 0 0 0 5.5 21h13a1.5 1.5 0 0 0 1.5-1.5V17"/></svg>Descárgate la aplicación</button><button type="button" class="x" id="appdl-no" aria-label="No mostrar más">×</button>';
  document.body.appendChild(d);
  var g=document.createElement("div");g.id="appguia";g.setAttribute("role","dialog");g.setAttribute("aria-label","Instalar la aplicación");
  g.innerHTML='<div><b>Instala el Briefing en tu iPhone</b><ol><li>Pulsa el botón <b>Compartir</b> de Safari, el cuadrado con la flecha hacia arriba.</li><li>Elige <b>Añadir a pantalla de inicio</b> y confirma con <b>Añadir</b>.</li></ol>Si no lo ves, abre esta página en Safari: desde otros navegadores el iPhone no deja instalarla.<br><br><button type="button" id="appguia-ok">Entendido</button></div>';
  document.body.appendChild(g);
  document.getElementById("appdl-si").onclick=function(){
   if(ev){ev.prompt();ev.userChoice.then(function(r){if(r.outcome==="accepted")quita();ev=null;});}
   else if(ios){g.className="si";}
  };
  document.getElementById("appdl-no").onclick=function(){try{localStorage.setItem(K,"1");}catch(e){}quita();};
  document.getElementById("appguia-ok").onclick=function(){g.className="";};
  g.onclick=function(e){if(e.target===g)g.className="";};
  if(ev||ios)muestra();
 });
})();
</script>"""
CABEZA = CABEZA_SIN_BOTON + BOTON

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
