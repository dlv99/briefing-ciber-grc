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

# ── Marca (elegida por David el 3/12/2026): sello dorado con candado sobre azul marino ──
AZUL, ORO = "#0f2b46", "#d4af6a"
SELLO = '<polygon points="81.00,50.00 76.77,53.52 79.94,58.02 74.94,60.33 76.85,65.50 71.42,66.44 71.92,71.92 66.44,71.42 65.50,76.85 60.33,74.94 58.02,79.94 53.52,76.77 50.00,81.00 46.48,76.77 41.98,79.94 39.67,74.94 34.50,76.85 33.56,71.42 28.08,71.92 28.58,66.44 23.15,65.50 25.06,60.33 20.06,58.02 23.23,53.52 19.00,50.00 23.23,46.48 20.06,41.98 25.06,39.67 23.15,34.50 28.58,33.56 28.08,28.08 33.56,28.58 34.50,23.15 39.67,25.06 41.98,20.06 46.48,23.23 50.00,19.00 53.52,23.23 58.02,20.06 60.33,25.06 65.50,23.15 66.44,28.58 71.92,28.08 71.42,33.56 76.85,34.50 74.94,39.67 79.94,41.98 76.77,46.48" fill="#d4af6a"/><circle cx="50" cy="50" r="23" fill="#0f2b46"/><circle cx="50" cy="50" r="20" fill="none" stroke="#d4af6a" stroke-width=".8"/><path d="M43 42.5a7 7 0 0 1 14 0v5.5h-3v-5.5a4 4 0 0 0-8 0v5.5h-3z" fill="#fffdfa"/><rect x="39" y="47" width="22" height="15" rx="2" fill="#fffdfa"/><circle cx="50" cy="53" r="2" fill="#0f2b46"/><rect x="49.1" y="54" width="1.8" height="5" fill="#0f2b46"/>'
# logo en linea para la cabecera: SVG, nunca <img> (la pagina diaria exige cero img)
LOGO = ('<svg class="marca-logo" viewBox="19 19 62 62" role="img" aria-label="Briefing Ciber-GRC">'
        + SELLO + '</svg>')
_FAV = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
        '<rect width="100" height="100" rx="22" fill="#0f2b46"/>' + SELLO + '</svg>')
FAVICON = '<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,' + _FAV.replace('"', "'").replace("#", "%23").replace("<", "%3C").replace(">", "%3E") + '">'
# estilos de marca: «html body» para ganar a los de cada pagina, que van despues
MARCA_CSS = """<style>
html body .stripe{height:3px;background:#d4af6a}html body .stripe i{display:none}
html body .masthead{background:#0f2b46;box-shadow:0 0 0 100vmax #0f2b46;clip-path:inset(0 -100vmax);
padding-top:22px;padding-bottom:18px;color:#fffdfa}
html body .masthead .marca-logo{display:block;width:64px;height:64px;margin:0 auto 10px}
html body .masthead h1{color:#d4af6a}
html body .mast-sub{color:#cfe0f0;border-top-color:rgba(212,175,106,.55);border-bottom-color:rgba(212,175,106,.55)}
html body .mast-sub b{color:#fffdfa}
html body nav{margin-top:0}
@media(max-width:560px){html body .masthead .marca-logo{width:52px;height:52px}}
@media print{html body .masthead{background:none;box-shadow:none;color:#000}html body .masthead h1{color:#000}
html body .mast-sub{color:#333}html body .masthead .marca-logo{width:40px;height:40px}}
</style>"""

# va justo despues del <meta name="viewport">; el manifiesto se pide con ruta
# absoluta, que es la de Cloudflare Pages (en GitHub Pages da 404 sin romper nada)
CABEZA = ('<link rel="manifest" href="/manifest.json">'
          '<meta name="theme-color" content="#0f2b46">'
          '<meta name="apple-mobile-web-app-capable" content="yes">'
          '<meta name="mobile-web-app-capable" content="yes">'
          '<meta name="apple-mobile-web-app-title" content="Briefing GRC">'
          '<meta name="apple-mobile-web-app-status-bar-style" content="black">'
          + FAVICON + MARCA_CSS +
          f'<link rel="apple-touch-icon" href="{IC["180"]}">')
CABEZA_SIN_BOTON = CABEZA

# Boton flotante. Sin la aplicacion instalada: «Descárgate la aplicación» (fuera de
# pages.dev lleva alli; instala con un toque si el navegador lo ofrece, esperando hasta
# 3 s; si no, guia segun el dispositivo). Con ella instalada: «Activar avisos», que
# pide permiso y suscribe el movil a la Edge Function briefing-push de Supabase
# (proyecto cissp-study, esquema briefing_push). El service worker lo sirve
# functions/sw.js.js.
BOTON = r"""<style>
#appdl{position:fixed;left:50%;bottom:calc(16px + env(safe-area-inset-bottom));transform:translateX(-50%);
z-index:9999;display:none;align-items:center;gap:4px;background:#0f2b46;color:#fffdfa;border:1px solid #d4af6a;border-radius:999px;
box-shadow:0 6px 22px rgba(0,0,0,.28);font:600 15px/1 'Inter',ui-sans-serif,-apple-system,'Segoe UI',Roboto,Arial,sans-serif}
#appdl.si{display:flex}
#appdl button{all:unset;cursor:pointer;display:flex;align-items:center;gap:9px;padding:13px 6px 13px 18px;white-space:nowrap}
#appdl button:focus-visible{outline:2px solid #F0857C;outline-offset:2px;border-radius:999px}
#appdl svg{width:18px;height:18px;flex:none;color:#d4af6a}
#appdl .x{padding:13px 16px 13px 8px;color:#8fb4d9;font-size:18px}
#appguia{position:fixed;inset:0;z-index:10000;background:rgba(0,0,0,.45);display:none;align-items:flex-end;justify-content:center}
#appguia.si{display:flex}
#appguia div{background:#fffdfa;color:#14161a;width:100%;max-width:460px;border-radius:16px 16px 0 0;
padding:22px 22px calc(22px + env(safe-area-inset-bottom));font:400 16px/1.5 'Inter',ui-sans-serif,-apple-system,Arial,sans-serif}
#appguia b{font-weight:700}#appguia ol{margin:10px 0 16px;padding-left:22px}#appguia li{margin:6px 0}#appguia p{margin:10px 0 16px}
#appguia button{all:unset;cursor:pointer;display:block;text-align:center;background:#0f2b46;color:#fffdfa;
border-radius:10px;padding:12px;font-weight:600}
@media print{#appdl,#appguia{display:none!important}}
</style><script>
(function(){
 var K="briefing-app-oculto",KA="briefing-avisos-oculto",ev=null,BUENA="briefing-ciber-grc.pages.dev";
 var F="https://ccqnfoomplhivvxvmhnf.supabase.co/functions/v1/briefing-push";
 function inst(){return (window.matchMedia&&matchMedia("(display-mode: standalone)").matches)||navigator.standalone===true;}
 function get(k){try{return localStorage.getItem(k)==="1";}catch(e){return false;}}
 function put(k){try{localStorage.setItem(k,"1");}catch(e){}}
 var ua=navigator.userAgent,ios=/iphone|ipad|ipod/i.test(ua)||(navigator.platform==="MacIntel"&&navigator.maxTouchPoints>1);
 var safari=ios&&!/crios|fxios|edgios|opios/i.test(ua),android=/android/i.test(ua),aqui=location.hostname===BUENA;
 var puedeAvisar="serviceWorker" in navigator&&"PushManager" in window&&"Notification" in window;
 if(aqui&&"serviceWorker" in navigator)navigator.serviceWorker.register("/sw.js").catch(function(){});
 window.addEventListener("beforeinstallprompt",function(e){e.preventDefault();ev=e;});
 var ICO={dl:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12m0 0-4.5-4.5M12 15l4.5-4.5"/><path d="M4 17v2.5A1.5 1.5 0 0 0 5.5 21h13a1.5 1.5 0 0 0 1.5-1.5V17"/></svg>',
  av:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/></svg>'};
 function guia(){
  if(ios&&safari)return '<b>Instala el Briefing en tu iPhone</b><ol><li>Pulsa el botón <b>Compartir</b> de Safari, el cuadrado con la flecha hacia arriba.</li><li>Elige <b>Añadir a pantalla de inicio</b> y confirma con <b>Añadir</b>.</li></ol>Después ábrela desde el icono y pulsa <b>Activar avisos</b>.';
  if(ios)return '<b>Instala el Briefing en tu iPhone</b><p>En iPhone solo se puede instalar desde <b>Safari</b>. Abre esta página en Safari, pulsa <b>Compartir</b> y elige <b>Añadir a pantalla de inicio</b>.</p>';
  if(android)return '<b>Instala el Briefing en tu móvil</b><p>Tu navegador no ha ofrecido la instalación directa. Abre el menú, los tres puntos de arriba a la derecha, y pulsa <b>Instalar aplicación</b> o <b>Añadir a pantalla de inicio</b>. Si usas Samsung Internet o Firefox, prueba desde <b>Chrome</b>, que instala con un toque.</p>';
  return '<b>Instala el Briefing en tu ordenador</b><p>En Chrome o Edge, pulsa el icono de instalar a la derecha de la barra de direcciones, o abre el menú y elige <b>Instalar Briefing GRC</b>.</p>';
 }
 document.addEventListener("DOMContentLoaded",function(){
  var d=document.createElement("div");d.id="appdl";document.body.appendChild(d);
  var g=document.createElement("div");g.id="appguia";g.setAttribute("role","dialog");document.body.appendChild(g);
  g.onclick=function(e){if(e.target===g)g.className="";};
  function aviso(html){g.innerHTML='<div>'+html+'<br><br><button type="button" id="appguia-ok">Entendido</button></div>';g.className="si";
   document.getElementById("appguia-ok").onclick=function(){g.className="";};}
  function pinta(tipo,texto,accion,clave){
   d.innerHTML='<button type="button" id="appdl-si">'+ICO[tipo]+'<span>'+texto+'</span></button><button type="button" class="x" id="appdl-no" aria-label="No mostrar más">×</button>';
   d.className="si";document.getElementById("appdl-si").onclick=accion;
   document.getElementById("appdl-no").onclick=function(){put(clave);d.className="";};
  }
  function texto(t){var s=d.querySelector("span");if(s)s.textContent=t;}
  function b64(s){s=s.replace(/-/g,"+").replace(/_/g,"/");var r=atob(s+"===".slice((s.length+3)%4)),a=new Uint8Array(r.length);for(var i=0;i<r.length;i++)a[i]=r.charCodeAt(i);return a;}
  function activa(){
   texto("Activando…");
   Notification.requestPermission().then(function(p){
    if(p!=="granted"){texto("Activar avisos");aviso('<b>Avisos bloqueados</b><p>Has denegado el permiso. Para recibirlos, permite las notificaciones de esta aplicación en los ajustes del móvil y vuelve a pulsar el botón.</p>');throw 0;}
    return Promise.all([navigator.serviceWorker.ready,fetch(F+"/clave").then(function(r){return r.json();})]);
   }).then(function(x){
    return x[0].pushManager.getSubscription().then(function(s){return s||x[0].pushManager.subscribe({userVisibleOnly:true,applicationServerKey:b64(x[1].clave)});});
   }).then(function(sub){
    return fetch(F+"/suscribir",{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify(sub.toJSON())}).then(function(r){if(!r.ok)throw new Error("suscribir "+r.status);});
   }).then(function(){d.className="";aviso('<b>Avisos activados</b><p>Te llegará una notificación en cuanto salga cada edición: la diaria de vulnerabilidades y la semanal del briefing.</p>');})
   .catch(function(e){if(e===0)return;texto("Activar avisos");aviso('<b>No se han podido activar</b><p>Vuelve a intentarlo en un momento. Si sigue fallando, cierra la aplicación y ábrela otra vez.</p>');});
  }
  function botonAvisos(){
   if(!aqui||!puedeAvisar||get(KA)||Notification.permission==="denied")return;
   if(ios&&!inst())return; // en iPhone los avisos solo funcionan con la aplicación instalada
   navigator.serviceWorker.ready.then(function(r){return r.pushManager.getSubscription();}).then(function(s){
    if(!s)pinta("av","Activar avisos",activa,KA);
   });
  }
  function instala(){
   if(!aqui){location.href="https://"+BUENA+location.pathname.replace(/^\/briefing-ciber-grc/,"").replace(/\.html$/,"");return;}
   if(ev){ev.prompt();ev.userChoice.then(function(r){ev=null;if(r.outcome==="accepted"){d.className="";setTimeout(botonAvisos,800);}});return;}
   // el navegador puede tardar unos segundos en ofrecer la instalación: esperamos un poco
   texto("Preparando…");var t=0,iv=setInterval(function(){
    if(ev){clearInterval(iv);texto("Descárgate la aplicación");instala();}
    else if(++t>=12){clearInterval(iv);texto("Descárgate la aplicación");aviso(guia());}
   },250);
  }
  window.addEventListener("appinstalled",function(){ev=null;d.className="";setTimeout(botonAvisos,800);});
  if(inst()||get(K))botonAvisos();
  else pinta("dl","Descárgate la aplicación",instala,K);
 });
})();
</script>"""
# ── Formato movil, al estilo de las apps de periodicos (pedido por David el 3/12/2026) ──
# Solo actua por debajo de 700 px: el ordenador se queda igual. Cabecera fina, barra
# inferior con las tres secciones, texto alineado a la izquierda, portada recortada con
# «Seguir leyendo» y, en la diaria, filtros plegados y fichas cortas con «Ver más».
MOVIL = r"""<style>
#barra,.solo-movil{display:none}
@media(max-width:700px){
html body .masthead{display:grid;grid-template-columns:auto 1fr;align-items:center;column-gap:11px;
 text-align:left;padding:10px 16px 9px}
html body .masthead .marca-logo{width:38px;height:38px;margin:0;grid-row:span 2}
html body .masthead h1{font-size:21px;line-height:1.05}
html body .mast-sub{border:0!important;margin:3px 0 0;padding:0;justify-content:flex-start;gap:4px 6px;
 font-size:9.5px;letter-spacing:.09em}
html body nav a.ext{display:none}
html body p,html body li{text-align:left!important}
html body{padding-bottom:calc(66px + env(safe-area-inset-bottom))}
#barra{display:flex;position:fixed;left:0;right:0;bottom:0;top:auto;height:auto;margin:0;z-index:9998;background:#0f2b46;
 border-top:1px solid rgba(212,175,106,.55);padding:6px 4px calc(6px + env(safe-area-inset-bottom))}
#barra a,#barra button{all:unset;flex:1;cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:4px;
 padding:4px 0;color:#cfe0f0;font:600 11px/1 'Inter',ui-sans-serif,-apple-system,'Segoe UI',Roboto,Arial,sans-serif;
 -webkit-tap-highlight-color:transparent}
#barra svg{width:22px;height:22px}
#barra .on{color:#d4af6a}
#appdl{bottom:calc(76px + env(safe-area-inset-bottom))!important}
.solo-movil{display:inline-flex}
/* portada semanal */
html body h2.tit{font-size:23px!important;line-height:1.22!important;letter-spacing:-.01em}
html body .clave{padding:20px 18px!important;margin-top:22px!important}
.recorte{overflow:hidden;max-height:var(--h);-webkit-mask-image:linear-gradient(#000 62%,transparent);
 mask-image:linear-gradient(#000 62%,transparent)}
.recorte.abierto{max-height:none;-webkit-mask-image:none;mask-image:none}
.mas{all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:6px;margin:8px 0 4px;
 font:700 13.5px/1 'Inter',ui-sans-serif,-apple-system,Arial,sans-serif;color:#1565C0}
@media(prefers-color-scheme:dark){.mas{color:#8fb4d9}}
/* diaria */
html body p.titular{font-size:19px!important;line-height:1.38!important}
html body .filtros:not(.abiertos) .desp{display:none}
html body .filtros{position:static!important;box-shadow:none!important}
html body .filtros:not(.abiertos) .accs,html body .filtros .fbar>.et{display:none!important}
html body .filtros .fbar{gap:8px}
.btn-filtro{all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:7px;padding:9px 14px;border-radius:999px;
 background:#0f2b46;color:#fffdfa;font:600 13.5px/1 'Inter',ui-sans-serif,-apple-system,Arial,sans-serif}
.btn-filtro b{background:#d4af6a;color:#0f2b46;border-radius:999px;padding:2px 7px;font-size:11.5px}
html body .ficha.compacta .puntos li:nth-child(n+2),html body .ficha.compacta .etqs,
html body .ficha.compacta .fuente,html body .ficha.compacta .det{display:none}
html body .ficha .mas{margin:2px 0 0}
}
@media print{#barra,.mas,.btn-filtro{display:none!important}.recorte{max-height:none!important;-webkit-mask-image:none!important;mask-image:none!important}}
</style><script>
document.addEventListener("DOMContentLoaded",function(){
 var BUENA="https://briefing-ciber-grc.pages.dev",aqui=location.hostname==="briefing-ciber-grc.pages.dev";
 var enVuln=/vul(nerabilidades|-\d{4}-\d{2}-\d{2})/.test(location.pathname);
 function ic(p){return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+p+'</svg>';}
 // barra inferior
 var b=document.createElement("nav");b.id="barra";b.setAttribute("aria-label","Secciones");
 b.innerHTML='<a href="'+(aqui?"":BUENA)+'/"'+(enVuln?'':' class="on"')+'>'+ic('<path d="M4 5h11v14H5a1 1 0 0 1-1-1z"/><path d="M15 8h4v10a1 1 0 0 1-1 1h-3"/><path d="M7 9h5M7 12.5h5M7 16h3"/>')+'Semanal</a>'
  +'<a href="'+(aqui?"":BUENA)+'/vulnerabilidades"'+(enVuln?' class="on"':'')+'>'+ic('<path d="M12 3 4 6v6c0 4.5 3.4 8.2 8 9 4.6-.8 8-4.5 8-9V6z"/><path d="M12 8v5M12 16.5v.01"/>')+'Vulnerabilidades</a>'
  +'<button type="button" id="barra-plazos">'+ic('<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 1.8"/>')+'Plazos</button>';
 document.body.appendChild(b);
 document.getElementById("barra-plazos").onclick=function(){
  var t=document.querySelector('nav [data-t="plazos"]');
  if(t){t.click();window.scrollTo({top:0,behavior:"smooth"});}else location.href=(aqui?"":BUENA)+"/#plazos";
 };
 // «Seguir leyendo»
 function recorta(el,h,txt){
  if(!el||el.scrollHeight<=h+40)return;
  el.classList.add("recorte");el.style.setProperty("--h",h+"px");
  var m=document.createElement("button");m.type="button";m.className="mas solo-movil";m.textContent=txt||"Seguir leyendo";
  m.onclick=function(){var a=el.classList.toggle("abierto");m.textContent=a?"Leer menos":(txt||"Seguir leyendo");};
  el.parentNode.insertBefore(m,el.nextSibling);
 }
 if(window.matchMedia("(max-width:700px)").matches){
  recorta(document.querySelector("p.entradilla"),190);
  recorta(document.querySelector(".clave"),260);
 }
 // diaria: filtros plegados
 var fl=document.querySelector(".filtros"),fb=fl&&fl.querySelector(".fbar");
 if(fb){
  var bf=document.createElement("button");bf.type="button";bf.className="btn-filtro solo-movil";
  function cuenta(){var n=fl.querySelectorAll('.chip[aria-pressed="true"]').length;
   bf.innerHTML=ic('<path d="M4 6h16M7 12h10M10 18h4"/>').replace('<svg','<svg width="16" height="16"')+'Filtrar por tecnología'+(n?' <b>'+n+'</b>':'');}
  cuenta();bf.onclick=function(){fl.classList.toggle("abiertos");};
  fb.insertBefore(bf,fb.firstChild);fl.addEventListener("click",function(){setTimeout(cuenta,0);});
 }
 // diaria: fichas cortas
 [].forEach.call(document.querySelectorAll(".ficha"),function(f){
  var ul=f.querySelector(".puntos");if(!ul)return;
  f.classList.add("compacta");
  var m=document.createElement("button");m.type="button";m.className="mas solo-movil";m.textContent="Ver a qué aplica y por qué importa";
  m.onclick=function(){var c=f.classList.toggle("compacta");m.textContent=c?"Ver a qué aplica y por qué importa":"Ver menos";};
  ul.parentNode.insertBefore(m,ul.nextSibling);
 });
});
</script>"""
CABEZA = CABEZA_SIN_BOTON + BOTON + MOVIL

MANIFIESTO = {
    "id": "/",
    "name": "Briefing Ciber-GRC",
    "short_name": "Briefing GRC",
    "description": "Briefing semanal de ciber-GRC en España y la UE, y boletín diario de vulnerabilidades críticas.",
    "lang": "es",
    "start_url": "/",
    "scope": "/",
    "display": "standalone",
    "background_color": "#0f2b46",
    "theme_color": "#0f2b46",
    # iconos por URL, NO incrustados: en Android el servidor de Google que construye la
    # aplicacion (WebAPK) descarga los iconos, y con data: la instalacion falla a medias.
    # Los sirven las Pages Functions que escribe escribe_iconos().
    "icons": [
        {"src": "/icono-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "/icono-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "/icono-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
    "shortcuts": [
        {"name": "Vulnerabilidades de hoy", "short_name": "Vulnerabilidades", "url": "/vulnerabilidades"},
        {"name": "Briefing semanal", "short_name": "Semanal", "url": "/"},
    ],
}


def escribe_iconos():
    """Una Pages Function por icono en functions/: el build no copia ficheros .png."""
    d = RAIZ / "functions"; d.mkdir(exist_ok=True)
    for nombre, k in (("icono-192.png", "192"), ("icono-512.png", "512"), ("icono-maskable-512.png", "m512")):
        b64 = IC[k].split(",", 1)[1]
        (d / f"{nombre}.js").write_text(
            "// Icono PNG de la aplicacion. Lo escribe _gen/pwa.py: no editar a mano.\n"
            f'const B64 = "{b64}";\n'
            "export function onRequest() {\n"
            "  const bin = Uint8Array.from(atob(B64), c => c.charCodeAt(0));\n"
            '  return new Response(bin, { headers: { "content-type": "image/png", "cache-control": "public, max-age=86400" } });\n'
            "}\n", encoding="utf-8")


def escribe_manifiesto():
    (RAIZ / "manifest.json").write_text(json.dumps(MANIFIESTO, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    escribe_manifiesto()
    escribe_iconos()
    print("manifest.json e iconos de functions/ escritos")
