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
  window.briefingApp={activa:activa,instala:instala};
  if(inst()||get(K))botonAvisos();
  else pinta("dl","Descárgate la aplicación",instala,K);
 });
})();
</script>"""
# ── Modo aplicacion en el movil (pedido por David el 3/12/2026) ──
# Por debajo de 700 px la web se usa como una app de periodico: cabecera fina y fija con
# la seccion en la que estas, sin la tira de pestanas de arriba, y una barra inferior con
# cinco botones: Inicio, Secciones (panel con todas), Hoy (vulnerabilidades), Guardados
# (favoritos con estrella, en este movil) y Perfil (mis tecnologias, avisos, instalar,
# tamano de letra). En el ordenador no cambia nada. Todo se guarda solo en el navegador.
# secciones semanales con su icono y su color (copiados de la navegacion de web.py), para
# el panel «Secciones» de la pagina diaria, que no tiene esas pestanas
SEM_SECCIONES = [["portada", "Portada", "#5a6570", "<path d=\"M2 4h9v10H3a1 1 0 0 1-1-1z\"/><path d=\"M11 6h3v7a1 1 0 0 1-1 1h-2\"/><path d=\"M4.4 6.6h4.2M4.4 9h4.2M4.4 11.4h2.6\"/>"], ["plazos", "Plazos", "#C62828", "<circle cx=\"8\" cy=\"8\" r=\"6\"/><path d=\"M8 4.6V8l2.4 1.4\"/>"], ["es", "España", "#C62828", "<path d=\"M8 2.2l5 1.9v3.8c0 3-2.1 5.2-5 6-2.9-.8-5-3-5-6V4.1z\"/><path d=\"M6.2 8.1l1.3 1.3 2.4-2.5\"/>"], ["eu", "Unión Europea", "#1565C0", "<circle cx=\"8\" cy=\"8\" r=\"6\"/><path d=\"M8 2c1.8 2 1.8 10 0 12M8 2c-1.8 2-1.8 10 0 12M2.3 6.2h11.4M2.3 9.8h11.4\"/>"], ["fin", "Financiero", "#00796B", "<path d=\"M2.2 6.4L8 3.2l5.8 3.2\"/><path d=\"M4 7.4v4.4M6.6 7.4v4.4M9.4 7.4v4.4M12 7.4v4.4\"/><path d=\"M2.4 13.4h11.2\"/>"], ["std", "Normas", "#6A1B9A", "<path d=\"M3.2 3.4h5.6a2 2 0 0 1 2 2v7.2H5.2a2 2 0 0 1-2-2z\"/><path d=\"M10.8 5.6h2v7\"/><path d=\"M5.4 6.6h3M5.4 9h3\"/>"], ["ai", "IA y datos", "#E65100", "<rect x=\"5.2\" y=\"5.2\" width=\"5.6\" height=\"5.6\" rx=\"1.2\"/><path d=\"M6.6 2.2v3M9.4 2.2v3M6.6 10.8v3M9.4 10.8v3M2.2 6.6h3M2.2 9.4h3M10.8 6.6h3M10.8 9.4h3\"/>"], ["thr", "Amenaza", "#AD1457", "<path d=\"M8 2.4l5.9 10.4a.8.8 0 0 1-.7 1.2H2.8a.8.8 0 0 1-.7-1.2z\"/><path d=\"M8 6.4v3.1M8 11.4h.01\"/>"], ["incidentes", "Incidentes", "#B71C1C", "<path d=\"M8 1.9l2 4.2 4.4.7-3.2 3.2.8 4.5L8 12.4 4 14.5l.8-4.5L1.6 6.8l4.4-.7z\"/>"], ["mapa", "Mapa UE", "#1565C0", "<path d=\"M6 2.6L2.2 4v9.4L6 12l4 1.4 3.8-1.4V2.6L10 4z\"/><path d=\"M6 2.6V12M10 4v9.4\"/>"], ["glosario", "Glosario", "#00695C", "<path d=\"M3.4 3h5.2a1.8 1.8 0 0 1 1.8 1.8v8.4H5.2a1.8 1.8 0 0 1-1.8-1.8z\"/><path d=\"M10.4 4.8h2.2v8.4\"/><path d=\"M5.6 6.2h2.8M5.6 8.6h2.8\"/>"], ["extra", "Correcciones", "#C62828", "<circle cx=\"8\" cy=\"8\" r=\"6\"/><path d=\"M6 6l4 4M10 6l-4 4\"/>"], ["archivo", "Archivo", "#5a6570", "<path d=\"M2.2 5.6h11.6v8H2.2z\"/><path d=\"M2.2 5.6L3.7 2.8h8.6l1.5 2.8\"/><path d=\"M6.4 8.6h3.2\"/>"]]
MOVIL = r"""<style>
#barra,#hoja,.fav,.sec-actual,.solo-movil,#brindis{display:none}
@media(max-width:700px){
html body nav[role="tablist"]{display:none!important}
html body .masthead{position:sticky;top:0;z-index:60;display:grid;grid-template-columns:auto 1fr;align-items:center;
 column-gap:11px;text-align:left;padding:9px 16px 8px}
html body .masthead .marca-logo{width:36px;height:36px;margin:0;grid-row:span 2}
html body .masthead h1{font-size:20px;line-height:1.05}
html body .mast-sub{display:none!important}
.sec-actual{display:block;margin-top:3px;font:700 10.5px/1.2 'Inter',ui-sans-serif,-apple-system,Arial,sans-serif;
 letter-spacing:.12em;text-transform:uppercase;color:#cfe0f0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
html body p,html body li{text-align:left!important}
html body{padding-bottom:calc(70px + env(safe-area-inset-bottom))}
#barra{display:flex;position:fixed;left:0;right:0;bottom:0;top:auto;height:auto;margin:0;z-index:9998;background:#0f2b46;
 border-top:1px solid rgba(212,175,106,.55);padding:5px 2px calc(5px + env(safe-area-inset-bottom))}
#barra button{all:unset;flex:1;cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:4px;padding:5px 0;
 color:#b9cde2;font:600 10.5px/1 'Inter',ui-sans-serif,-apple-system,'Segoe UI',Roboto,Arial,sans-serif;-webkit-tap-highlight-color:transparent}
#barra svg{width:23px;height:23px}
#barra .on{color:#d4af6a}
#barra .cnt{position:absolute;margin:-4px 0 0 18px;background:#d4af6a;color:#0f2b46;border-radius:999px;font-size:9.5px;padding:2px 5px}
#appdl{bottom:calc(80px + env(safe-area-inset-bottom))!important}
.solo-movil{display:inline-flex}
/* panel inferior */
#hoja{display:block;position:fixed;inset:0;z-index:10001;background:rgba(5,12,22,.5);opacity:0;pointer-events:none;transition:opacity .2s}
#hoja.si{opacity:1;pointer-events:auto}
.hoja-c{position:absolute;left:0;right:0;bottom:0;max-height:86vh;overflow:auto;background:var(--bg,#f7f4ef);color:var(--ink,#14161a);
 border-radius:18px 18px 0 0;padding:8px 18px calc(22px + env(safe-area-inset-bottom));transform:translateY(100%);transition:transform .25s ease}
#hoja.si .hoja-c{transform:none}
.hoja-a{width:42px;height:5px;border-radius:9px;background:#c9c2b6;margin:2px auto 10px}
.hoja-t{display:flex;align-items:center;justify-content:space-between;margin-bottom:12px}
.hoja-t b{font:700 19px/1.2 var(--ser,Georgia,serif)}
.hoja-x{all:unset;cursor:pointer;padding:6px;color:var(--ink3,#767d87)}.hoja-x svg{width:22px;height:22px}
.hoja-st{margin:18px 0 8px;font:700 10.5px/1 'Inter',Arial,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--ink3,#767d87)}
.rejilla{display:grid;grid-template-columns:1fr 1fr;gap:9px}
.rejilla button,.rejilla a{all:unset;cursor:pointer;display:flex;align-items:center;gap:10px;padding:14px 12px;border-radius:12px;
 background:var(--paper,#fffdfa);border:1px solid var(--rule,#d9d3c8);font:600 14px/1.2 'Inter',Arial,sans-serif;color:var(--ink,#14161a)}
.rejilla .ico{flex:none;width:38px;height:38px;border-radius:11px;background:var(--c);display:grid;place-items:center;color:#fff;
 box-shadow:0 2px 6px rgba(0,0,0,.14)}
.rejilla .ico svg{width:20px;height:20px;opacity:1}
@media(prefers-color-scheme:dark){.rejilla .ico[style*="#0f2b46"]{background:#d4af6a;color:#0f2b46}}
.rejilla button,.rejilla a{padding:11px 10px!important}
.rejilla .ya{border-color:#d4af6a;box-shadow:inset 0 0 0 1px #d4af6a}
.fila-p{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:13px 0;border-bottom:1px solid var(--rule,#d9d3c8);
 font:500 15px/1.35 'Inter',Arial,sans-serif}
.fila-p small{display:block;color:var(--ink3,#767d87);font-size:12.5px;margin-top:2px}
.bt{all:unset;cursor:pointer;flex:none;padding:9px 14px;border-radius:999px;background:#0f2b46;color:#fffdfa;font:600 13px/1 'Inter',Arial,sans-serif}
.bt.sec{background:transparent;color:#0f2b46;border:1px solid #0f2b46}
@media(prefers-color-scheme:dark){.bt.sec{color:#d4af6a;border-color:#d4af6a}}
.letra{display:flex;gap:6px}.letra .bt{padding:9px 13px}
.fav-l{display:flex;gap:10px;align-items:flex-start;padding:12px 0;border-bottom:1px solid var(--rule,#d9d3c8)}
.fav-l a{flex:1;color:var(--ink,#14161a);text-decoration:none;font:500 15px/1.35 var(--ser,Georgia,serif)}
.fav-l small{display:block;font:600 10.5px/1.3 'Inter',Arial,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--ink3,#767d87);margin-bottom:3px}
.fav-l button{all:unset;cursor:pointer;color:var(--ink3,#767d87);padding:2px 4px}.fav-l svg{width:18px;height:18px}
.vacio-p{color:var(--ink3,#767d87);font:400 15px/1.5 'Inter',Arial,sans-serif;padding:10px 0}
/* estrellas */
.fav{all:unset;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;width:34px;height:34px;flex:none;
 color:#9aa4ae;vertical-align:middle;-webkit-tap-highlight-color:transparent}
.fav svg{width:21px;height:21px}.fav.si{color:#d4af6a}.fav.si svg{fill:#d4af6a}
.tit-w{display:flex!important;align-items:flex-start;gap:4px}
.resalta{outline:3px solid #d4af6a;outline-offset:4px;border-radius:6px;transition:outline-color 1.5s}
#brindis{display:block;position:fixed;left:50%;bottom:calc(84px + env(safe-area-inset-bottom));transform:translateX(-50%) translateY(20px);
 z-index:10002;background:#0f2b46;color:#fffdfa;border:1px solid #d4af6a;border-radius:999px;padding:10px 16px;opacity:0;
 font:600 13.5px/1 'Inter',Arial,sans-serif;transition:all .2s;pointer-events:none;white-space:nowrap}
#brindis.si{opacity:1;transform:translateX(-50%)}
/* portada semanal */
html body h2.tit{font-size:23px!important;line-height:1.22!important;letter-spacing:-.01em}
html body .clave{padding:20px 18px!important;margin-top:22px!important}
.recorte{overflow:hidden;max-height:var(--h);-webkit-mask-image:linear-gradient(#000 62%,transparent);mask-image:linear-gradient(#000 62%,transparent)}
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
html body .ficha.compacta .puntos > li:nth-child(n+2),html body .ficha.compacta .etqs,
html body .ficha.compacta .fuente,html body .ficha.compacta .det{display:none}
html body .ficha .mas{margin:2px 0 0}
html body .cabf{align-items:flex-start}
/* asuntos semanales en puntos y plegados */
.bul{list-style:none;margin:6px 0 0;padding:0}
.bul li{position:relative;padding:0 0 0 18px;margin:0 0 11px;font-size:17px;line-height:1.5}
.bul li::before{content:"";position:absolute;left:2px;top:.62em;width:7px;height:7px;border-radius:2px;background:var(--ac,#0f2b46)}
@media(prefers-color-scheme:dark){.bul li::before{background:var(--ac,#d4af6a)}}
.con-bul{margin-bottom:6px}.con-bul::first-letter{all:unset}
.con-bul:not(.abierto) li.oc{display:none}
.bul li.td .pt{display:block;font:700 16.5px/1.3 'Inter',ui-sans-serif,-apple-system,Arial,sans-serif;color:var(--ink,#14161a);margin-bottom:3px;letter-spacing:-.005em}
.bul li.td .pd{display:block;color:var(--ink2,#3f464f)}
.bul-t{display:block;margin:0 0 8px;font:700 17px/1.35 var(--ser,Georgia,serif)}
.con-bul+.mas{margin-top:0}
p.titular .bul li{font-size:19px;line-height:1.4;margin-bottom:9px}
.ficha .puntos .bul li{font-size:16px;margin-bottom:7px}
#hoja #grupos{display:flex;flex-direction:column;gap:8px;padding:0}
#hoja #grupos details{width:100%}
#hoja #grupos summary{width:100%;box-sizing:border-box;justify-content:space-between}
#hoja #grupos .panelgr{position:static!important;box-shadow:none!important;min-width:0!important;margin-top:6px}
#hoja .accs{display:flex!important;gap:8px;margin:14px 0 4px;flex-wrap:wrap}
#hoja .ver-res{display:block;width:100%;box-sizing:border-box;text-align:center;margin-top:12px;padding:13px}
article.plegado .resto,.inc.plegado .resto{display:none!important}
/* reglas-2026-12-25 */
.inc .est .bul li,.inc .crono .bul li{font-size:14.5px;line-height:1.5;margin-bottom:8px}
.inc .est .bul li.td .pt,.inc .crono .bul li.td .pt{font-size:14px}
.inc dd .bul li,.inc .hoy .bul li{font-size:16.5px}
p.ctx.con-bul{border-left:0;padding-left:0}
.leer-todo{all:unset;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:6px;width:100%;box-sizing:border-box;
 margin:4px 0 8px;padding:11px 12px;border-radius:10px;border:1px solid var(--rule,#d9d3c8);background:var(--paper,#fffdfa);
 font:700 13.5px/1 'Inter',ui-sans-serif,-apple-system,Arial,sans-serif;color:var(--ac,#0f2b46)}
@media(prefers-color-scheme:dark){.leer-todo{color:#d4af6a}}
}
@media print{#barra,#hoja,.fav,.mas,.btn-filtro,#brindis{display:none!important}
.recorte{max-height:none!important;-webkit-mask-image:none!important;mask-image:none!important}}
</style><script>
document.addEventListener("DOMContentLoaded",function(){
 var B="https://briefing-ciber-grc.pages.dev",aqui=location.hostname==="briefing-ciber-grc.pages.dev",R=aqui?"":B;
 var enVuln=/\/vul(nerabilidades|-\d{4}-\d{2}-\d{2})/.test(location.pathname);
 var KF="briefing-favoritos",KZ="briefing-letra",KT="briefing-vuln-stack-v1";
 var FP="https://ccqnfoomplhivvxvmhnf.supabase.co/functions/v1/briefing-push";
 function lee(k,d){try{var v=localStorage.getItem(k);return v?JSON.parse(v):d;}catch(e){return d;}}
 function pon(k,v){try{localStorage.setItem(k,JSON.stringify(v));}catch(e){}}
 function esc(t){return String(t).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
 function ic(p,extra){return '<svg viewBox="0 0 24 24" fill="'+(extra||"none")+'" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+p+'</svg>';}
 var I={
  inicio:ic('<path d="M4 5h11v14H5a1 1 0 0 1-1-1z"/><path d="M15 8h4v10a1 1 0 0 1-1 1h-3"/><path d="M7 9h5M7 12.5h5M7 16h3"/>'),
  secciones:ic('<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>'),
  hoy:ic('<path d="M12 3 4 6v6c0 4.5 3.4 8.2 8 9 4.6-.8 8-4.5 8-9V6z"/><path d="M12 8v5M12 16.5v.01"/>'),
  guardados:ic('<path d="M6 4h12v16l-6-4-6 4z"/>'),
  perfil:ic('<circle cx="12" cy="8.5" r="3.8"/><path d="M4.5 20c1.2-3.6 4-5.3 7.5-5.3s6.3 1.7 7.5 5.3"/>'),
  estrella:'<path d="m12 3.5 2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z"/>',
  x:ic('<path d="M6 6l12 12M18 6 6 18"/>')};
 // ── pestañas de la página (siguen funcionando, aunque en el móvil no se ven) ──
 var tabs=[].slice.call(document.querySelectorAll('nav[role="tablist"] button[data-t]'));
 function nombre(b){var s=b.querySelector("span");return (s?s.textContent:b.textContent).trim();}
 function activa(){var b=document.querySelector('nav[role="tablist"] button[aria-selected="true"]');return b?b.dataset.t:"";}
 function irTab(t){var b=document.querySelector('nav[role="tablist"] button[data-t="'+t+'"]');if(!b)return false;b.click();window.scrollTo(0,0);return true;}
 var iso=enVuln?((document.querySelector('meta[name="edicion-iso"]')||{}).content||""):(typeof IED!=="undefined"?IED:"");
 var perma=iso?(enVuln?"/vul-"+iso:"/ed-"+iso):location.pathname;
 // ── cabecera: en qué sección estás ──
 var ms=document.querySelector(".mast-sub"),meta="";
 if(ms){if(!enVuln){var bb=ms.querySelector("b");meta=bb?bb.textContent.trim():"";}
  else{[].forEach.call(ms.querySelectorAll("span"),function(x){if(!meta&&/\d{4}/.test(x.textContent))meta=x.textContent.replace(/ de \d{4}.*$/,"").trim();});}}
 var mh=document.querySelector(".masthead"),sa=document.createElement("div");sa.className="sec-actual";if(mh)mh.appendChild(sa);
 function pintaSec(){var t=activa(),b=t&&document.querySelector('nav[role="tablist"] button[data-t="'+t+'"]');
  sa.textContent=(enVuln?"Vulnerabilidades · ":"")+(b?nombre(b):"")+(meta?" · "+meta:"");marca();}
 tabs.forEach(function(b){b.addEventListener("click",function(){setTimeout(pintaSec,0);});});
 // ── aviso breve ──
 var br=document.createElement("div");br.id="brindis";br.setAttribute("role","status");document.body.appendChild(br);var tb;
 function brindis(t){br.textContent=t;br.className="si";clearTimeout(tb);tb=setTimeout(function(){br.className="";},1800);}
 // ── panel inferior ──
 var hoja=document.createElement("div");hoja.id="hoja";
 hoja.innerHTML='<div class="hoja-c" role="dialog" aria-modal="true"><div class="hoja-a"></div><div class="hoja-t"><b></b><button type="button" class="hoja-x" aria-label="Cerrar">'+I.x+'</button></div><div class="hoja-b"></div></div>';
 document.body.appendChild(hoja);var abierta="";
 function abre(cual,titulo,html){if(alCerrar){var f=alCerrar;alCerrar=null;f();}abierta=cual;hoja.querySelector(".hoja-t b").textContent=titulo;hoja.querySelector(".hoja-b").innerHTML=html;hoja.className="si";marca();}
 var alCerrar=null;
 function cierra(){abierta="";hoja.className="";marca();if(alCerrar){var f=alCerrar;alCerrar=null;f();}}
 hoja.onclick=function(e){if(e.target===hoja||e.target.closest(".hoja-x"))cierra();};
 document.addEventListener("keydown",function(e){if(e.key==="Escape")cierra();});
 // ── barra inferior ──
 var bar=document.createElement("nav");bar.id="barra";bar.setAttribute("aria-label","Navegación");
 var BOT=[["inicio","Inicio"],["secciones","Secciones"],["hoy","Hoy"],["guardados","Guardados"],["perfil","Perfil"]];
 bar.innerHTML=BOT.map(function(x){return '<button type="button" data-b="'+x[0]+'">'+I[x[0]]+'<span>'+x[1]+'</span></button>';}).join("");
 document.body.appendChild(bar);
 function marca(){var on=abierta||(enVuln?(activa()==="hoy"?"hoy":"secciones"):(activa()==="portada"||!activa()?"inicio":"secciones"));
  [].forEach.call(bar.querySelectorAll("button"),function(b){b.classList.toggle("on",b.dataset.b===on);});
  var n=lee(KF,[]).length,g=bar.querySelector('[data-b="guardados"]'),c=g.querySelector(".cnt");
  if(n&&!c){c=document.createElement("span");c.className="cnt";g.appendChild(c);} if(c){if(n)c.textContent=n;else c.remove();}}
 bar.onclick=function(e){var b=e.target.closest("button");if(!b)return;var k=b.dataset.b;
  if(abierta===k){cierra();return;}
  if(k==="inicio"){cierra();if(!enVuln)irTab("portada");else location.href=R+"/";}
  else if(k==="hoy"){cierra();if(enVuln)irTab("hoy");else location.href=R+"/vulnerabilidades";}
  else if(k==="secciones")secciones();else if(k==="guardados")guardados();else perfil();};
 // ── Secciones ──
 var SEM=__SEM__;
 function ico(paths,col){return '<span class="ico" style="--c:'+col+'"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+paths+'</svg></span>';}
 function tilePropia(b){var s=b.querySelector("svg"),col=(b.getAttribute("style")||"").replace(/.*--tc:\s*([^;]+).*/,"$1")||"#0f2b46";
  return '<button type="button" data-ir="'+b.dataset.t+'"'+(b.dataset.t===activa()?' class="ya"':'')+'>'+ico(s?s.innerHTML:"",col)+'<span>'+esc(nombre(b))+'</span></button>';}
 var ICO_HOY=ico('<path d="M8 1.8 3 3.8v3.9c0 3 2.2 5.4 5 6.3 2.8-.9 5-3.3 5-6.3V3.8z"/><path d="M8 5.2v3.4M8 10.8v.01"/>',"#0f2b46");
 function secciones(){var h="";
  if(!enVuln){h='<div class="rejilla">'+tabs.map(tilePropia).join("")+'</div><p class="hoja-st">Cada día</p><div class="rejilla"><a href="'+R+'/vulnerabilidades">'+ICO_HOY+'<span>Vulnerabilidades de hoy</span></a></div>';}
  else{h='<div class="rejilla">'+tabs.map(tilePropia).join("")+'</div><p class="hoja-st">Briefing semanal</p><div class="rejilla">'+
   SEM.map(function(x){return '<a href="'+R+'/#'+x[0]+'">'+ico(x[3],x[2])+'<span>'+esc(x[1])+'</span></a>';}).join("")+'</div>';}
  abre("secciones","Secciones",h);
  [].forEach.call(hoja.querySelectorAll("[data-ir]"),function(b){b.onclick=function(){cierra();irTab(b.dataset.ir);};});}
 // ── Favoritos ──
 function slug(t){return t.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g,"").replace(/[^a-z0-9]+/g,"-").replace(/^-|-$/g,"").slice(0,48);}
 function esFav(id){return lee(KF,[]).some(function(f){return f.id===id&&f.u.indexOf(perma)===0;});}
 function estrella(cont,antes,id,titulo,tipo){
  var b=document.createElement("button");b.type="button";b.className="fav";
  function pinta(){var s=esFav(id);b.classList.toggle("si",s);b.setAttribute("aria-label",s?"Quitar de guardados":"Guardar");b.innerHTML=ic(I.estrella);}
  b.onclick=function(e){e.stopPropagation();var fs=lee(KF,[]),u=perma+"#"+id,k=-1;
   fs.forEach(function(f,i){if(f.u===u)k=i;});
   if(k>-1){fs.splice(k,1);brindis("Quitado de guardados");}
   else{fs.unshift({id:id,u:u,t:titulo.slice(0,170),k:tipo,f:meta});brindis("Guardado");}
   pon(KF,fs);pinta();marca();};
  pinta();cont.insertBefore(b,antes||null);}
 function seccionDe(el){var s=el.closest('section[id^="t-"]'),b=s&&document.querySelector('nav[role="tablist"] button[data-t="'+s.id.slice(2)+'"]');return b?nombre(b):"";}
 [].forEach.call(document.querySelectorAll('article[id^="a-"]'),function(a){var h=a.querySelector("h3.titular");if(!h)return;
  estrella(h.parentNode,h.nextSibling,a.id,h.textContent.trim(),seccionDe(a)||"Semanal");});
 [].forEach.call(document.querySelectorAll('.inc[id]'),function(n){var h=n.querySelector("h4");if(!h)return;
  var w=document.createElement("div");w.className="tit-w";h.parentNode.insertBefore(w,h);w.appendChild(h);
  estrella(w,null,n.id,h.textContent.trim(),"Incidente");});
 [].forEach.call(document.querySelectorAll(".ficha"),function(f){var p=f.querySelector(".prod"),c=f.querySelector(".cabf");if(!p||!c)return;
  if(!f.id)f.id="f-"+slug(p.textContent);var pu=f.querySelector(".punt");
  estrella(c,null,f.id,p.textContent.trim()+(pu?" · "+pu.textContent.trim():""),"Vulnerabilidad");});
 function guardados(){var fs=lee(KF,[]);
  var h=fs.length?fs.map(function(f,i){return '<div class="fav-l"><a href="'+R+esc(f.u)+'" data-u="'+esc(f.u)+'"><small>'+esc(f.k)+(f.f?' · '+esc(f.f):'')+'</small>'+esc(f.t)+'</a><button type="button" data-q="'+i+'" aria-label="Quitar">'+I.x+'</button></div>';}).join("")
   :'<p class="vacio-p">Aún no has guardado nada. Toca la <b>estrella</b> de cualquier asunto, incidente o vulnerabilidad y lo tendrás aquí, en este móvil.</p>';
  abre("guardados","Guardados",h);
  [].forEach.call(hoja.querySelectorAll("[data-q]"),function(b){b.onclick=function(){var x=lee(KF,[]);x.splice(+b.dataset.q,1);pon(KF,x);
   [].forEach.call(document.querySelectorAll(".fav"),function(s){s.classList.remove("si");});refrescaEstrellas();guardados();};});
  [].forEach.call(hoja.querySelectorAll("[data-u]"),function(a){a.onclick=function(e){var u=a.dataset.u,p=u.split("#");
   if(p[0]===perma||(p[0]===location.pathname)){e.preventDefault();cierra();salta(p[1]);}};});}
 function refrescaEstrellas(){[].forEach.call(document.querySelectorAll(".fav"),function(b){b.onclick&&0;});
  var fs=lee(KF,[]);[].forEach.call(document.querySelectorAll(".fav"),function(b){var el=b.closest('[id]');var id=el&&(el.closest('article[id^="a-"],.inc[id],.ficha')||el).id;
   b.classList.toggle("si",fs.some(function(f){return f.id===id&&f.u.indexOf(perma)===0;}));});marca();}
 // ── saltar a un elemento (enlaces de Guardados y #a-, #i-, #f-) ──
 function salta(id){var el=document.getElementById(id);if(!el)return false;
  var s=el.closest('section[id^="t-"]');if(s&&s.hidden)irTab(s.id.slice(2));
  setTimeout(function(){el.scrollIntoView({block:"start"});window.scrollBy(0,-80);el.classList.add("resalta");
   setTimeout(function(){el.classList.remove("resalta");},2200);},80);return true;}
 // ── Perfil ──
 function perfil(){var tec=lee(KT,[]).length,z=lee(KZ,1),fs=lee(KF,[]).length;
  var inst=(window.matchMedia&&matchMedia("(display-mode: standalone)").matches)||navigator.standalone===true;
  var perm=("Notification" in window)?Notification.permission:"no";
  var sc="";try{sc=localStorage.getItem("briefing-cliente")||"";}catch(e){}sc=sc.split(" ").filter(Boolean);var SN={fin:"Banca y seguros",ene:"Energía e industria",san:"Sanidad",adm:"Administración pública",tic:"Proveedor TIC"};
  var h='<div class="fila-p"><div>Mis sectores<small>'+(sc.length?sc.map(function(x){return SN[x]||"";}).filter(Boolean).join(", "):"Todos: ves la edición entera")+'</small></div><button type="button" class="bt" id="p-sec-c">Elegir</button></div><div class="fila-p"><div>Mis tecnologías<small>'+(tec?tec+" marcadas: la página diaria te enseña solo lo tuyo":"Aún no has marcado ninguna")+'</small></div><button type="button" class="bt" id="p-tec">Elegir</button></div>'
   +'<div class="fila-p"><div>Avisos en el móvil<small id="p-av-t">'+(perm==="granted"?"Comprobando…":perm==="denied"?"Bloqueados en los ajustes del móvil":"Desactivados")+'</small></div><button type="button" class="bt" id="p-av">Activar</button></div>'
   +'<div class="fila-p"><div>Aplicación<small>'+(inst?"Instalada en este móvil":"Aún no instalada")+'</small></div>'+(inst?'':'<button type="button" class="bt" id="p-in">Instalar</button>')+'</div>'
   +'<div class="fila-p"><div>Tamaño del texto<small>'+Math.round(z*100)+' %</small></div><div class="letra"><button type="button" class="bt sec" data-z="-1" aria-label="Más pequeño">A−</button><button type="button" class="bt sec" data-z="1" aria-label="Más grande">A+</button></div></div>'
   +'<div class="fila-p"><div>Guardados<small>'+fs+' en este móvil</small></div>'+(fs?'<button type="button" class="bt sec" id="p-vac">Vaciar</button>':'')+'</div>'
   +'<p class="hoja-st">Sobre el Briefing</p><p class="vacio-p">Briefing Ciber-GRC · España y UE. La edición semanal sale los lunes y las vulnerabilidades críticas, cada día a las 07:23. Lo que guardas y marcas se queda solo en este móvil.</p>';
  abre("perfil","Perfil",h);
  if(window.briefingCuenta)window.briefingCuenta.fila(hoja.querySelector(".hoja-b"));
  document.getElementById("p-sec-c").onclick=function(){cierra();var c=document.querySelector(".cli");if(!c){location.href=R+"/";return;}irTab("portada");setTimeout(function(){c.scrollIntoView({block:"center"});},120);};
  document.getElementById("p-tec").onclick=function(){cierra();if(enVuln)abreFiltros();else location.href=R+"/vulnerabilidades#filtros";};
  var av=document.getElementById("p-av"),avt=document.getElementById("p-av-t");
  if(perm==="denied"||perm==="no"||!aqui)av.remove();
  else if(perm==="granted"&&"serviceWorker" in navigator)navigator.serviceWorker.ready.then(function(r){return r.pushManager.getSubscription();}).then(function(s){
   if(s){avt.textContent="Activados: te avisamos de cada edición";av.textContent="Desactivar";av.className="bt sec";
    av.onclick=function(){av.textContent="Desactivando…";
     fetch(FP+"/baja",{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify({endpoint:s.endpoint})}).catch(function(){})
     .then(function(){return s.unsubscribe();}).then(function(){try{localStorage.setItem("briefing-avisos-oculto","1");}catch(e){}brindis("Avisos desactivados");perfil();})
     .catch(function(){av.textContent="Desactivar";brindis("No se ha podido: inténtalo otra vez");});};}
   else avt.textContent="Desactivados";});
  av&&!av.onclick&&(av.onclick=function(){if(av.textContent!=="Activar")return;cierra();if(window.briefingApp)window.briefingApp.activa();});
  var pin=document.getElementById("p-in");if(pin)pin.onclick=function(){cierra();if(window.briefingApp)window.briefingApp.instala();};
  [].forEach.call(hoja.querySelectorAll("[data-z]"),function(b){b.onclick=function(){var v=Math.min(1.3,Math.max(.85,Math.round((lee(KZ,1)+b.dataset.z*.05)*100)/100));pon(KZ,v);letra();perfil();};});
  var pv=document.getElementById("p-vac");if(pv)pv.onclick=function(){pon(KF,[]);refrescaEstrellas();perfil();};}
 function letra(){var m=document.querySelector("main"),z=lee(KZ,1);if(m)m.style.zoom=(z===1?"":z);}
 letra();
 // ── «Seguir leyendo» en la portada semanal ──
 function recorta(el,h){if(!el||el.scrollHeight<=h+40)return;el.classList.add("recorte");el.style.setProperty("--h",h+"px");
  var m=document.createElement("button");m.type="button";m.className="mas solo-movil";m.textContent="Seguir leyendo";
  m.onclick=function(){var a=el.classList.toggle("abierto");m.textContent=a?"Leer menos":"Seguir leyendo";};el.parentNode.insertBefore(m,el.nextSibling);}

 // ── diaria: filtros plegados y fichas cortas ──
 var fl=document.querySelector(".filtros"),fb=fl&&fl.querySelector(".fbar");
 function abreFiltros(){if(!fl)return;irTab("hoy");
  if(!window.matchMedia("(max-width:700px)").matches){fl.classList.add("abiertos");return;}
  // en el móvil, los filtros se abren en un panel inferior con cada grupo desplegable
  var gr=document.getElementById("grupos"),ac=fl.querySelector(".accs"),sitioG=gr.parentNode,sigG=gr.nextSibling,sitioA=ac.parentNode,sigA=ac.nextSibling;
  abre("filtros","Filtrar por tecnología",'<p class="vacio-p" style="padding-top:0">Marca lo que usas y la lista se queda solo con lo tuyo. Se guarda en este móvil.</p>');
  var cuerpo=hoja.querySelector(".hoja-b");cuerpo.appendChild(gr);cuerpo.appendChild(ac);
  var ver=document.createElement("button");ver.type="button";ver.className="bt ver-res";cuerpo.appendChild(ver);
  function txt(){var c=document.getElementById("cuenta");ver.textContent="Ver "+(c?c.textContent.replace(/\s+/g," ").trim().replace(/^Mostrando /,""):"resultados");}
  txt();cuerpo.addEventListener("click",function(){setTimeout(txt,0);});
  ver.onclick=function(){cierra();setTimeout(function(){var l=document.getElementById("lista");if(l){l.scrollIntoView({block:"start"});window.scrollBy(0,-80);}},60);};
  alCerrar=function(){sitioG.insertBefore(gr,sigG);sitioA.insertBefore(ac,sigA);cuenta();};}
 function cuenta(){}
 if(fb){var bf=document.createElement("button");bf.type="button";bf.className="btn-filtro solo-movil";
  cuenta=function(){var n=document.querySelectorAll('.chip[aria-pressed="true"]').length;
   bf.innerHTML=ic('<path d="M4 6h16M7 12h10M10 18h4"/>').replace('<svg','<svg width="16" height="16"')+'Filtrar por tecnología'+(n?' <b>'+n+'</b>':'');};
  cuenta();bf.onclick=function(){if(window.matchMedia("(max-width:700px)").matches)abreFiltros();else fl.classList.toggle("abiertos");};fb.insertBefore(bf,fb.firstChild);
  fl.addEventListener("click",function(){setTimeout(cuenta,0);});}
 [].forEach.call(document.querySelectorAll(".ficha"),function(f){var ul=f.querySelector(".puntos");if(!ul)return;f.classList.add("compacta");
  var m=document.createElement("button");m.type="button";m.className="mas solo-movil";m.textContent="Ver a qué aplica y por qué importa";
  m.onclick=function(){var c=f.classList.toggle("compacta");m.textContent=c?"Ver a qué aplica y por qué importa":"Ver menos";};ul.parentNode.insertBefore(m,ul.nextSibling);});
 // ── asuntos semanales: párrafos en puntos y plegados (solo en el móvil) ──
 // Corta por frases SOLO fuera de negritas, enlaces y abreviaturas, para no romper el HTML.
 function frases(html){
  var out=[],cur="",prof=0,re=/(<\/?[a-z][^>]*>)|([^<]+)/gi,m,ABR=/(?:\b(?:art|arts|núm|n\.º|pág|págs|aprox|apdo|Sr|Sra|Dr|Dña|vid|cf|ss|EE|UU|S\.A|p\.ej))\.$/i;
  while((m=re.exec(html))){
   if(m[1]){var tag=m[1];if(/^<\//.test(tag))prof=Math.max(0,prof-1);else if(!/\/>$/.test(tag)&&!/^<(br|wbr|img)\b/i.test(tag))prof++;cur+=tag;continue;}
   var txt=m[2],ini=0,r=/([.!?](?:»|”|\))?)(\s+)/g,k;
   while((k=r.exec(txt))){
    var fin=k.index+k[1].length,trozo=cur+txt.slice(ini,fin);
    var resto=txt.slice(r.lastIndex)+html.slice(re.lastIndex).replace(/<[^>]*>/g,"");
    var sig=resto.replace(/^\s+/,"").charAt(0);
    if(prof===0&&/[A-ZÁÉÍÓÚÑ¿¡«“0-9]/.test(sig)&&!ABR.test(txt.slice(Math.max(0,ini),fin))&&!/\b[A-Z]\.$/.test(txt.slice(0,fin))){
     out.push(trozo.trim());cur="";ini=r.lastIndex;}
   }
   cur+=txt.slice(ini);
  }
  if(cur.trim())out.push(cur.trim());
  return out;}
 var ANCHA=!window.matchMedia("(max-width:700px)").matches;
 function enPuntos(p,min){var fs=frases(p.innerHTML);
  // en pantalla ancha, la frase sin título sigue dentro del punto anterior
  if(ANCHA)fs=[].concat.apply([],fs.map(function(f){return f.replace(/([.!?»]<\/b>)\s+(?=<b>)/g,"$1\u0001").split("\u0001");})).reduce(function(o,f){if(o.length&&!/^<b\b/.test(f))o[o.length-1]+=" "+f;else o.push(f);return o;},[]);
  if((fs.length<2&&!/^<b>[^<]*:<\/b>/.test(fs[0]||""))||p.textContent.length<(min||200))return null;
  var cab=null,tmp=document.createElement("div");tmp.innerHTML=fs[0];
  if(fs.length>2&&tmp.textContent.trim().length<48){cab=document.createElement("span");cab.className="bul-t";cab.innerHTML=fs.shift();}
  var ul=document.createElement("ul");ul.className="bul";
  fs.forEach(function(f){var li=document.createElement("li");li.innerHTML=f;tituloDetalle(li);ul.appendChild(li);});
  p.innerHTML="";if(cab)p.appendChild(cab);p.appendChild(ul);p.classList.add("con-bul");return ul;}
 // si el punto empieza por una frase en negrita, esa frase es el título y el resto el detalle
 function tituloDetalle(li){var b=li.firstChild;
  while(b&&b.nodeType===3&&!b.nodeValue.trim())b=b.nextSibling;
  if(!b||b.nodeType!==1||b.tagName!=="B")return;
  var tt=b.textContent.trim(),total=li.textContent.trim();
  if(tt.length<3||tt.length>(ANCHA?140:95)||total.length-tt.length<25)return;
  var t=document.createElement("span");t.className="pt";t.innerHTML=b.innerHTML.replace(/[\s,:;.]+$/,"");
  var d=document.createElement("span");d.className="pd";b.remove();
  while(li.firstChild)d.appendChild(li.firstChild);
  if(d.firstChild&&d.firstChild.nodeType===3)d.firstChild.nodeValue=d.firstChild.nodeValue.replace(/^[\s,:;.]+/,"");
  if(d.firstChild&&d.firstChild.nodeType===3)d.firstChild.nodeValue=d.firstChild.nodeValue.replace(/^./,function(c){return c.toUpperCase();});
  li.appendChild(t);li.appendChild(d);li.classList.add("td");}
 if(window.matchMedia("(max-width:700px)").matches){
  [].forEach.call(document.querySelectorAll('article[id^="a-"]'),function(a){
   var lad=a.querySelector("h4.ladillo");if(lad)a.style.setProperty("--ac",getComputedStyle(lad).color);
   var ps=a.querySelectorAll(':scope > p:not(.ante):not(.izq), :scope > aside.why > p, :scope > p.warn');
   var primera=null;[].forEach.call(ps,function(p){var ul=enPuntos(p);if(ul&&!primera&&p.parentNode===a&&!p.classList.contains("ctx"))primera=ul;});
   // plegado: titular + «¿De dónde viene?» + primeros tres puntos de «¿Qué ha cambiado?»; el resto tras «Leer todo»
   var tit=a.querySelector(".tit-w"),primerP=primera?primera.parentNode:a.querySelector(':scope > p:not(.ante):not(.ctx)');
   if(!tit||!primerP)return;
   var ocultos=0,pasado=false;
   var cx=a.querySelector(':scope > p.ctx .bul');if(cx)[].forEach.call(cx.children,function(li,i){if(i>=3){li.classList.add("resto");ocultos++;}});
   [].forEach.call(a.children,function(ch){if(ch===primerP){pasado=true;return;}if(pasado){ch.classList.add("resto");ocultos++;}});
   if(primera)[].forEach.call(primera.children,function(li,i){if(i>=3){li.classList.add("resto");ocultos++;}});
   if(!ocultos)return;
   var n=a.querySelectorAll(".resto li, li.resto").length+[].filter.call(a.querySelectorAll(".resto"),function(e){return e.tagName!=="LI";}).length;
   var bt=document.createElement("button");bt.type="button";bt.className="leer-todo solo-movil";
   var txtC="Leer todo el asunto",txtA="Plegar";bt.textContent=txtC;
   bt.onclick=function(){var p=a.classList.toggle("plegado");bt.textContent=p?txtC:txtA;if(p)a.scrollIntoView({block:"start"}),window.scrollBy(0,-80);};
   a.classList.add("plegado");a.appendChild(bt);
  });
 }
 {
  // ── fichas de incidentes: puntos con título y detalle en todas las pantallas; plegado, solo en el móvil ──
  // A la vista quedan la cabecera, el estado, las cifras y «¿Dónde está hoy?»; si el caso no
  // lo trae, los tres primeros puntos de «¿Qué se sabe?». Lo demás, tras «Leer la ficha entera».
  function fichaInc(f){
   if(f.getAttribute("data-pt"))return;f.setAttribute("data-pt","1");
   f.style.setProperty("--ac","#B71C1C");
   [].forEach.call(f.querySelectorAll(".hoy > p, p.est, p.crono, dl dd > p:not(.fte)"),function(p){enPuntos(p,60);});
   var dl=f.querySelector("dl");if(!dl||!window.matchMedia("(max-width:700px)").matches)return;
   var n=0;function oc(e){e.classList.add("resto");n++;}
   var cr=f.querySelector("p.crono");if(cr)oc(cr);
   var hoy=f.querySelector(":scope > .hoy"),vistoDd=false;
   var pe=f.querySelector("p.est");
   if(hoy){if(pe)oc(pe);}
   else{var es=f.querySelector("p.est .bul");if(es)[].forEach.call(es.children,function(li,i){if(i>=2)oc(li);});}
   [].forEach.call(dl.children,function(ch){
    if(hoy){oc(ch);return;}
    if(!vistoDd&&ch.tagName==="DT")return;
    if(!vistoDd&&ch.tagName==="DD"){vistoDd=true;var ul=ch.querySelector(".bul");
     if(ul)[].forEach.call(ul.children,function(li,i){if(i>=3)oc(li);});
     var ft=ch.querySelector(".fte");if(ft)oc(ft);return;}
    oc(ch);});
   var al=f.querySelector(".act-l");if(al)oc(al);
   if(!n)return;
   var bt=document.createElement("button");bt.type="button";bt.className="leer-todo solo-movil";
   var tC="Leer la ficha entera",tA="Plegar";bt.textContent=tC;
   bt.onclick=function(){var p=f.classList.toggle("plegado");bt.textContent=p?tC:tA;if(p)f.scrollIntoView({block:"start"}),window.scrollBy(0,-80);};
   f.classList.add("plegado");f.appendChild(bt);
  }
  [].forEach.call(document.querySelectorAll(".inc[id]"),fichaInc);
  // las fichas del histórico llegan después, cuando el lector quita el filtro de edición
  var cajaInc=document.getElementById("lista-inc");
  if(cajaInc&&window.MutationObserver)new MutationObserver(function(ms){ms.forEach(function(m){
   [].forEach.call(m.addedNodes,function(nd){if(nd.nodeType===1&&nd.classList&&nd.classList.contains("inc"))fichaInc(nd);});});}).observe(cajaInc,{childList:true});
 }
 // ── el resto de párrafos largos de la página (mapa, plazos, portada, recuadros) ──
 if(window.matchMedia("(max-width:700px)").matches){
  var NO=["ante","izq","cif","meta","pie","firma"];
  function procesaP(p){
   if(p.querySelector(".bul")||p.closest('article[id^="a-"],.ficha,.inc,.gl,.arch,.fbar')||p.classList.contains("titular"))return;
   if(NO.some(function(c){return p.classList.contains(c);})||p.textContent.length<240)return;
   var sig=p.nextSibling;if(sig&&sig.classList&&sig.classList.contains("mas"))sig.remove();
   p.classList.remove("abierto");
   var ul=enPuntos(p);if(!ul||ul.children.length<=4)return;
   var n=0;[].forEach.call(ul.children,function(li,i){if(i>=3){li.classList.add("oc");n++;}});
   var m=document.createElement("button");m.type="button";m.className="mas solo-movil";var tx="Ver "+n+" puntos más";m.textContent=tx;
   m.onclick=function(){var a=p.classList.toggle("abierto");m.textContent=a?"Ver menos":tx;};
   p.parentNode.insertBefore(m,p.nextSibling);
  }
  [].forEach.call(document.querySelectorAll("main p"),procesaP);
  // titular de la diaria: cada noticia, un punto
  var tl=document.querySelector("p.titular");if(tl&&!tl.querySelector(".bul")&&tl.textContent.length>140)enPuntos(tl);
  // fichas de la diaria: «cómo resolverlo», «a qué aplica» e «importancia» en puntos
  [].forEach.call(document.querySelectorAll(".ficha .puntos li > p"),function(p){if(p.textContent.length>170)enPuntos(p);});
  // textos que repinta el mapa al cambiar de norma o de país: se vuelven a poner en puntos
  if(window.MutationObserver)[].forEach.call(document.querySelectorAll("#notaN,#explN"),function(el){
   new MutationObserver(function(){if(!el.querySelector(".bul"))procesaP(el);}).observe(el,{childList:true});});
  // en el móvil no hay ratón
  var w=document.createTreeWalker(document.querySelector("main")||document.body,NodeFilter.SHOW_TEXT),nd;
  while((nd=w.nextNode())){if(/Pasa el ratón por/.test(nd.nodeValue))nd.nodeValue=nd.nodeValue.replace(/Pasa el ratón por un país/g,"Toca un país").replace(/Pasa el ratón por cada país/g,"Toca cada país");}
 }
 // ── pantalla ancha: todo párrafo con «Título: detalle» va en puntos ──
 if(ANCHA){
  var rot=function(p){if(p.querySelector(".bul")||p.closest(".inc,.arch,.fbar,.bu,.hist,table,button,summary")||["ante","cif","meta","pie","firma","titular"].some(function(c){return p.classList.contains(c);}))return;
   var n=[].filter.call(p.querySelectorAll("b"),function(b){return /:\s*$/.test(b.textContent)||/^\s*:/.test((b.nextSibling||{}).nodeValue||"");}).length;
   if(n>1||(n===1&&/^<b>[^<]*:<\/b>/.test(p.innerHTML.trim())))enPuntos(p,60);};
  [].forEach.call(document.querySelectorAll("main p"),rot);
  // ── detalle de la tabla de incidentes: apartados en columnas y en puntos, al abrirlo ──
  document.addEventListener("toggle",function(e){var d=e.target;if(!d.open||!d.classList||!d.classList.contains("hst")||d.dataset.col)return;d.dataset.col="1";
   var c=document.createElement("div"),u=document.createElement("div");c.className="hst-c";u.className="hst-a";
   [].slice.call(d.querySelectorAll(":scope > p")).forEach(function(p){
    if(p.querySelector("time")){u.appendChild(p);return;}
    var m=p.innerHTML.match(/^\s*<b>([^<]{4,60})\.<\/b>\s*([\s\S]+)$/);
    if(!m){c.appendChild(p);return;}
    var b=document.createElement("div"),h=document.createElement("h4");b.className="hst-b";h.textContent=/^(Qué|Quién|Cómo|Cuándo|Dónde)/.test(m[1])?"¿"+m[1]+"?":m[1];
    p.innerHTML=m[2];b.appendChild(h);b.appendChild(p);c.appendChild(b);enPuntos(p,60);});
   if(c.firstChild)d.appendChild(c);
   if(u.firstChild){var t=document.createElement("h4");t.textContent=u.children.length>1?"Actualizaciones":"Actualización";u.insertBefore(t,u.firstChild);d.appendChild(u);}
  },true);
  var fm=document.getElementById("ficha");if(fm&&window.MutationObserver)new MutationObserver(function(){[].forEach.call(fm.querySelectorAll("p"),rot);}).observe(fm,{childList:true});
  if(window.MutationObserver)[].forEach.call(document.querySelectorAll("#notaN,#explN"),function(el){new MutationObserver(function(){rot(el);}).observe(el,{childList:true});});
 }
 // ── al abrir: enlaces directos ──
 var hs=decodeURIComponent(location.hash.slice(1));
 if(/^(a-|i-|f-)/.test(hs))salta(hs);else if(hs==="filtros")abreFiltros();
 pintaSec();
});
</script>"""

MOVIL = MOVIL.replace("__SEM__", json.dumps([s[:4] for s in SEM_SECCIONES if s[0] != "extra"], ensure_ascii=False))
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
