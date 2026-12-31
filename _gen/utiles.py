# -*- coding: utf-8 -*-
"""Utilidades del lector (ideas aprobadas por David el 25/12/2026, desde la edicion 019):

  1. «Lo que cambia para tu cliente»: filtro por perfil sobre asuntos y plazos.
     El asunto lo declara en su noveno campo, {"cli": ["fin", "ene"]}, y el plazo
     en un quinto campo, ["fin"]. Sin declarar, o con "todos", se ve siempre.
  2. Plazos al calendario: Google Calendar o fichero .ics, con aviso previo.
  3. Hilo de cada caso: una pagina caso-<id>.html por incidente con MIN_HILO o
     mas actualizaciones, con la cronologia entera. Sale de banco.json, no anade nada.
  5. Contador anonimo de lectura (medir): suma uno por asunto que ha estado ocho segundos
     en el centro de la pantalla. Solo totales; ni cookies, ni identificadores, ni fecha.
  6. Hilo de la transposicion (hilo_transposicion): hitos de contador.py, ya verificados.
  4. Resumen en audio: GUION en contenido.py, leido por la voz del propio movil.
"""
import datetime as _dt
import html as _h
import re as _re
from urllib.parse import quote as _q

MIN_HILO = 3
PERFILES = {"fin": "Banca y seguros", "ene": "Energía e industria", "san": "Sanidad",
            "adm": "Administración pública", "tic": "Proveedor TIC"}


def _plano(s):
    return _re.sub(r"\s+", " ", _h.unescape(_re.sub(r"<[^>]+>", "", s or ""))).strip()


def perfiles(v, donde):
    """Atributo data-cli de un asunto o plazo. Vacio: interesa a todos."""
    if not v or v == "todos":
        return ""
    v = [v] if isinstance(v, str) else list(v)
    mal = [x for x in v if x not in PERFILES]
    if mal:
        raise SystemExit("utiles: %s declara perfiles que no existen: %s. Los que hay: %s, o «todos»."
                         % (donde, ", ".join(mal), ", ".join(PERFILES)))
    return ' data-cli="%s"' % " ".join(v)


def calendario(iso, que):
    d = _dt.date.fromisoformat(iso)
    t = _plano(que)
    corto = t if len(t) <= 90 else t[:90].rsplit(" ", 1)[0] + "..."
    fin = (d + _dt.timedelta(days=1)).strftime("%Y%m%d")
    g = ("https://calendar.google.com/calendar/render?action=TEMPLATE&text=%s&dates=%s/%s&details=%s"
         % (_q("Vence: " + corto), d.strftime("%Y%m%d"), fin, _q(t + " (Briefing Ciber-GRC)")))
    return ('<details class="cal"><summary>Al calendario</summary>'
            '<button type="button" class="ics" data-f="%s" data-g="%s" data-t="%s" data-d="%s">Outlook o iPhone</button>'
            '<a href="%s">Google</a></details>'
            % (d.strftime("%Y%m%d"), fin, _h.escape("Vence: " + corto, True), _h.escape(t, True), _h.escape(g, True)))


def barra(guion):
    """Selector de cliente y boton de audio, en la portada."""
    ops = "".join('<button type="button" data-c="%s">%s</button>' % kv for kv in PERFILES.items())
    au = ""
    if guion.strip():
        t = _plano(guion)
        m = max(1, round(len(t.split()) / 150))
        au = ('<div class="audio" hidden><button type="button" id="oir" aria-pressed="false">Escuchar el resumen</button>'
              '<span>%d min, con la voz de tu dispositivo</span><script type="text/plain" id="guion">%s</script></div>' % (m, t.replace("<", "")))
    return ('<div class="utiles">%s<div class="cli" hidden><span class="et">¿Para qué cliente lo lees?</span>'
            '<div class="cli-b"><button type="button" data-c="">Todos</button>%s</div>'
            '<p id="cli-n" aria-live="polite"></p></div></div>' % (au, ops))


def con_hilo(incidentes):
    return [r for r in incidentes if len(r.get("act", [])) >= MIN_HILO]


def lista_hilos(incidentes):
    c = sorted(con_hilo(incidentes), key=lambda r: -len(r["act"]))
    if not c:
        return ""

    def en(rs):
        return "".join('<a href="caso-%s.html">%s <i>%d</i></a>' % (r["id"], r["ent"], len(r["act"])) for r in rs)
    return ('<div class="col hilos"><span class="et">Casos con hilo completo</span><div class="cli-b"><a href="hilo-transposicion.html">Transposición de NIS2 y CER en España</a>%s</div></div>'
            % (en(c[:5]) + ('<details><summary>Otros %d casos</summary><div class="cli-b">%s</div></details>'
                            % (len(c) - 5, en(c[5:])) if len(c) > 5 else "")))


def pagina(r, eds, css_raiz, fecha_es, marcar):
    """Pagina del hilo. `eds` es ediciones.json, para enlazar cada paso con su edicion."""
    donde = {e["n"]: e["iso"] for e in eds}
    v = set()

    def ed(n):
        return '<a href="ed-%s.html">edición %03d</a>' % (donde[n], n) if n in donde else "edición %03d" % n
    pasos = "".join('<li><p class="f"><time datetime="%s">%s</time> · %s</p><p>%s</p></li>'
                    % (u["fecha"], fecha_es(u["fecha"]), ed(u["ed"]), marcar(u["nota"], v))
                    for u in sorted(r["act"], key=lambda u: u["fecha"], reverse=True))
    hoy = ('<section class="hoy"><h2>¿Dónde está hoy?</h2>%s</section>' % "".join(
        "<p>%s</p>" % x for x in _re.split(r"\s+(?=<b>[^<]*:</b>)", marcar(r["hoy"], v)))) if r.get("hoy") else ""
    return ('<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">'
            '<title>%s · Hilo del caso</title><style>%s%s</style></head><body><header>'
            '<a href="index.html#i-%s">Volver al Briefing</a><p>Hilo del caso · %s</p><h1>%s</h1>'
            '<p class="f">Se conoció el %s · %d actualizaciones</p></header><main>%s'
            '<section><h2>Cronología, de lo último a lo primero</h2><ol>%s</ol></section>'
            '<p><a href="%s">Fuente principal del caso</a></p></main></body></html>'
            % (_plano(r["ent"]), css_raiz, CSS_CASO, r["id"], r["pais"], r["ent"], fecha_es(r["conf"]),
               len(r["act"]), hoy, pasos, _h.escape(r["url"], True)))


NOTA_MEDIR = ("<p><b>Medición.</b> Contamos cuántas veces se lee cada asunto, solo en totales, sin cookies y "
              "sin identificar a nadie. Si tu navegador pide no ser rastreado, no contamos nada.</p>")


def medir(num):
    """Guion del contador. Solo actua en la web publicada, nunca en pruebas ni vistas previas."""
    return ("""<script>(function(){
 var H=["briefing-ciber-grc.pages.dev","dlv99.github.io"];
 if(H.indexOf(location.hostname)<0&&!window.__medir)return;
 if(navigator.globalPrivacyControl||navigator.doNotTrack==="1")return;
 var hecho={},seg={};
 function suma(c){if(hecho[c])return;hecho[c]=1;
  fetch("https://ccqnfoomplhivvxvmhnf.supabase.co/rest/v1/rpc/briefing_lectura_suma",{method:"POST",keepalive:true,credentials:"omit",referrerPolicy:"no-referrer",
   headers:{"content-type":"application/json",apikey:"sb_publishable_USTc0GxYPCzuxJaMCZ1nHA_tXmCTHJ1"},body:JSON.stringify({p_edicion:%d,p_clave:c})}).catch(function(){});}
 setTimeout(function(){suma("visita");},3000);
 setInterval(function(){if(document.hidden)return;
  var e=document.elementFromPoint(innerWidth/2,innerHeight/2),a=e&&e.closest("article[id],.inc[id]");if(!a)return;
  var c=a.id.slice(0,90);seg[c]=(seg[c]||0)+2;if(seg[c]>=8)suma(c);},2000);
})();</script>""" % num)


def hilo_transposicion(css_raiz, fecha_es):
    """Pagina fija del hilo de NIS2 y CER en España. Todas las fechas salen de contador.py."""
    from contador import CER, NIS2
    p = [(CER["fin_plazo"], "Fin del plazo", "vence el plazo para transponer las directivas NIS2 y CER. España no lo cumple en ninguna de las dos."),
         (NIS2["emplazamiento"], "Carta de emplazamiento por NIS2", "la Comisión abre el expediente %s." % NIS2["expediente"]),
         (NIS2["dictamen_motivado"], "Dictamen motivado por NIS2", "último aviso de la Comisión antes de poder ir al Tribunal de Justicia."),
         (CER["recurso"], "Recurso por CER", "la Comisión demanda a España ante el Tribunal de Justicia, asunto %s." % CER["asunto"]),
         (NIS2["decision_remision"], "Decisión de remisión por NIS2", "la Comisión decide llevar a España al Tribunal y pedir sanciones económicas."),
         (CER["publicacion_doue"], "Publicación del recurso por CER", "el Diario Oficial publica el asunto %s, C/2026/3986." % CER["asunto"]),
         (NIS2["recurso"], "Recurso por NIS2", "la Comisión presenta la demanda, asunto %s." % NIS2["asunto"]),
         (NIS2["publicacion_doue"], "Publicación del recurso por NIS2", "el Diario Oficial publica el asunto %s, C/2026/5893." % NIS2["asunto"])]
    pasos = "".join('<li><p class="f"><time datetime="%s">%s</time></p><p><b>%s:</b> %s</p></li>'
                    % (d.isoformat(), fecha_es(d.isoformat()), t, x) for d, t, x in sorted(p, key=lambda z: z[0], reverse=True))
    return ('<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta name="robots" content="noindex"><title>Transposición de NIS2 y CER en España</title><style>%s%s</style></head><body><header>'
            '<a href="index.html">Volver al Briefing</a><p>Hilo del caso · España</p><h1>Transposición de NIS2 y CER en España</h1>'
            '<p class="f">Seguridad de redes (NIS2) y resiliencia de entidades críticas (CER) · %d hitos</p></header><main>'
            '<section class="hoy"><h2>¿Dónde está hoy?</h2><p>El estado de esta semana y lo que se acumula en sanciones están en el '
            '<a href="index.html#es">asunto fijo de la edición</a>.</p></section>'
            '<section><h2>Cronología, de lo último a lo primero</h2><ol>%s</ol></section>'
            '<p>Fuentes: <a href="http://data.europa.eu/eli/C/2026/3986/oj">recurso por CER</a> y '
            '<a href="http://data.europa.eu/eli/C/2026/5893/oj">recurso por NIS2</a>, en el Diario Oficial.</p></main></body></html>'
            % (css_raiz, CSS_CASO, len(p), pasos))


CSS_CASO = """
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Georgia,serif;overflow-wrap:anywhere}
header{background:#0f2b46;color:#fff;padding:22px max(18px,calc((100% - 720px)/2)) 24px}header a{color:#e3c27a}header p{margin:10px 0 0;color:#cfe0f0}
h1,h2,.f,header{font-family:Helvetica,Arial,sans-serif}h1{font-size:26px;line-height:1.2;margin:6px 0}h2{font-size:18px;margin:0 0 12px}
main{max-width:756px;margin:auto;padding:24px 18px 50px}main a{color:inherit}.hoy{border-left:4px solid #C62828;padding-left:16px;margin-bottom:30px}
ol{list-style:none;margin:0 0 0 6px;padding:0;border-left:2px solid #c9a24d}li{position:relative;padding:0 0 22px 20px}
li::before{content:"";position:absolute;left:-7px;top:6px;width:12px;height:12px;border-radius:50%;background:#c9a24d}
li p{margin:4px 0}.f{font-size:13px;color:var(--ink2);font-weight:700}header .f{color:#cfe0f0}abbr{text-decoration:none}
"""

CSS = """
.utiles{margin:18px 0}.audio:not([hidden]){display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-bottom:16px;font:13px var(--san);color:var(--ink2)}
#oir{padding:11px 18px;border:0;border-radius:99px;background:#0f2b46;color:#fff;font:700 14px var(--san);cursor:pointer}
.cli-b{display:flex;flex-wrap:wrap;gap:8px;margin-top:9px}
.cli-b button,.cli-b a{padding:8px 13px;border-radius:99px;border:1px solid var(--ink3);background:transparent;color:var(--ink);font:600 13px var(--san);text-decoration:none;cursor:pointer}
.cli-b button.sel{background:#0f2b46;border-color:#0f2b46;color:#fff}.cli-b a i{font-style:normal;color:var(--ink3);margin-left:4px}
#cli-n{font:13px var(--san);color:var(--ink2);margin:9px 0 0}.fuera-cli{display:none!important}
.hilos details{width:100%;font:600 13px var(--san)}.hilos summary{cursor:pointer;padding:6px 0}
.cal{margin-top:7px;font:600 12px var(--san)}.cal summary{cursor:pointer;color:var(--ink2);white-space:nowrap}
.cal a,.cal button{display:block;margin-top:6px;padding:7px 9px;border:1px solid var(--ink3);border-radius:8px;background:transparent;color:var(--ink);font:600 12px var(--san);text-decoration:none;cursor:pointer;text-align:left}
/* en el movil, cada plazo es un bloque: antes «A quien obliga» no se veia */
@media(max-width:640px){#t-plazos thead{display:none}#t-plazos table,#t-plazos tbody,#t-plazos tr,#t-plazos td{display:block;width:auto!important}
#t-plazos tr{padding:12px 0}#t-plazos td{border:0!important;padding:4px 13px!important}#t-plazos td.a::before{content:"A quién obliga: ";font:700 12px var(--san)}}
@media print{.utiles,.cal,.hilos{display:none!important}}
"""

JS = r"""
(function(){
 var K="briefing-cliente",cli=document.querySelector(".cli"),n=document.getElementById("cli-n");
 function pon(c){var t=0,v=0;
  [].forEach.call(document.querySelectorAll("article[data-sec],#t-plazos tbody tr"),function(e){
   var d=e.getAttribute("data-cli"),ok=!c||!d||d.split(" ").indexOf(c)>=0;e.classList.toggle("fuera-cli",!ok);
   if(e.tagName==="ARTICLE"){t++;if(ok)v++;}});
  [].forEach.call(cli.querySelectorAll("button"),function(b){var s=b.dataset.c===c;b.classList.toggle("sel",s);b.setAttribute("aria-pressed",s);});
  n.textContent=c?v+" de "+t+" asuntos le afectan. Los plazos también quedan filtrados.":"";
  try{localStorage.setItem(K,c);}catch(e){}}
 if(cli){cli.hidden=false;var c0="";try{c0=localStorage.getItem(K)||"";}catch(e){}
  if(!cli.querySelector('button[data-c="'+c0+'"]'))c0="";pon(c0);
  cli.addEventListener("click",function(e){var b=e.target.closest("button");if(b)pon(b.dataset.c);});}
 // un enlace directo a un asunto oculto por el filtro lo quita, en vez de no llevar a ningun sitio
 function hash(){var e=location.hash.length>1&&document.getElementById(location.hash.slice(1));if(cli&&e&&e.classList.contains("fuera-cli")){pon("");e.scrollIntoView();}}
 addEventListener("hashchange",hash);hash();
 // calendario .ics, con aviso siete dias antes, o la vispera si ya no quedan siete
 function esc(s){return s.replace(/\\/g,"\\\\").replace(/([,;])/g,"\\$1");}
 function pliega(l){var o=[],a="",b=0,E=new TextEncoder();Array.from(l).forEach(function(ch){var k=E.encode(ch).length;if(b+k>73){o.push(a);a=" ";b=1;}a+=ch;b+=k;});o.push(a);return o.join("\r\n");}
 document.addEventListener("click",function(e){var b=e.target.closest(".ics");if(!b)return;var f=b.dataset.f;
  var falta=(new Date(+f.slice(0,4),f.slice(4,6)-1,+f.slice(6))-Date.now())/864e5;
  var h=0;Array.from(b.dataset.d).forEach(function(c){h=(h*31+c.codePointAt(0))>>>0;});
  var t=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//Briefing Ciber-GRC//ES","BEGIN:VEVENT","UID:"+f+"-"+h+"@briefing-ciber-grc",
   "DTSTAMP:"+new Date().toISOString().replace(/[-:]|\.\d+/g,""),"DTSTART;VALUE=DATE:"+f,"DTEND;VALUE=DATE:"+b.dataset.g,"SUMMARY:"+esc(b.dataset.t),"DESCRIPTION:"+esc(b.dataset.d),
   "BEGIN:VALARM","ACTION:DISPLAY","DESCRIPTION:"+esc(b.dataset.t),"TRIGGER:-P"+(falta>7?7:1)+"D","END:VALARM","END:VEVENT","END:VCALENDAR"].map(pliega).join("\r\n")+"\r\n";
  var a=document.createElement("a"),u=URL.createObjectURL(new Blob([t],{type:"text/calendar"}));a.href=u;a.download="plazo-"+f+".ics";document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u);},4000);});
 // audio: frase a frase, porque algunos navegadores cortan las lecturas largas
 var o=document.getElementById("oir"),S=window.speechSynthesis;
 if(o&&S&&window.SpeechSynthesisUtterance){o.closest(".audio").hidden=false;var viva=0;
  var para=function(){viva++;S.cancel();o.textContent="Escuchar el resumen";o.setAttribute("aria-pressed","false");};
  o.onclick=function(){if(o.getAttribute("aria-pressed")==="true"){para();return;}
   var fr=document.getElementById("guion").textContent.match(/[^.!?]+[.!?]+(?=\s|$)|.+$/g)||[],i=0,yo=++viva;S.cancel();o.textContent="Parar";o.setAttribute("aria-pressed","true");
   (function sig(){if(yo!==viva)return;if(i>=fr.length){para();return;}var x=new SpeechSynthesisUtterance(fr[i++].trim()),vs=S.getVoices().filter(function(z){return /^es[-_]ES/i.test(z.lang);});
    x.lang="es-ES";if(vs[0])x.voice=vs[0];x.onend=sig;x.onerror=function(){if(yo===viva)para();};S.speak(x);})();};
  addEventListener("pagehide",para);}
})();
"""


def hemeroteca(iso):
    """Va en TODAS las ediciones, tambien en las ya publicadas (31/12/2026, pedido por David).
    Al abrirse, la pagina lee ediciones.json: si no es la ultima lo dice y enlaza a la fija, y
    rehace su archivo con todas. Antes, la 012 solo conocia las doce primeras para siempre."""
    return """<style>.aviso-ed{background:#fff4d6;color:#3d2c00;border-bottom:1px solid #e3c27a;padding:11px 18px;text-align:center;font:600 14px/1.45 Helvetica,Arial,sans-serif}
.aviso-ed a{color:#0f2b46;font-weight:800;margin:0 7px;white-space:nowrap}.fijo{font:14px/1.5 Helvetica,Arial,sans-serif;margin:16px 0 0}
.fijo button{margin-left:8px;padding:6px 12px;border:1px solid currentColor;border-radius:99px;background:none;color:inherit;font:600 13px Helvetica,Arial,sans-serif;cursor:pointer}</style>
<script>(function(){var I="%s";fetch("ediciones.json",{cache:"no-cache"}).then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(d){
 d=d.filter(function(e){return /^\\d{4}-\\d\\d-\\d\\d$/.test(e.iso);}).sort(function(a,b){return b.n-a.n;});if(!d.length)return;
 function t(k,c,x){var e=document.createElement(k);if(c)e.className=c;e.textContent=x;return e;}
 function n3(n){return ("00"+n).slice(-3);}
 var u=d[0],yo=d.filter(function(e){return e.iso===I;})[0];
 if(yo&&u.iso!==I){var v=t("div","aviso-ed","Estás leyendo la edición "+n3(yo.n)+", del "+yo.fecha+". "),a=t("a","","Ir a la última ("+n3(u.n)+")"),b=t("a","","Ver todas");
  a.href="./";b.href="#archivo";b.onclick=function(e){e.preventDefault();if(typeof go==="function")go("archivo");};v.appendChild(a);v.appendChild(b);
  var h=document.querySelector("header");h.parentNode.insertBefore(v,h.nextSibling);}
 var s=document.getElementById("t-archivo");if(!s)return;var p=s.querySelector(".entradilla"),c=p&&p.nextElementSibling;if(!c)return;
 p.textContent="Cada lunes se publica una edición nueva y se conservan todas. Ahora mismo hay "+d.length+" en el histórico.";
 var f=t("p","fijo","Enlace fijo, siempre con la última edición: "),raiz=new URL("./",location.href).href,l=t("a","",raiz.replace(/^https?:\\/\\/|\\/$/g,""));l.href=raiz;f.appendChild(l);
 if(navigator.clipboard){var k=t("button","","Copiar");k.type="button";k.onclick=function(){navigator.clipboard.writeText(raiz).then(function(){k.textContent="Copiado";});};f.appendChild(k);}
 p.parentNode.insertBefore(f,c);c.textContent="";
 d.forEach(function(e){var x=t("a","ed","");x.href="ed-"+e.iso+".html";if(e.iso===I)x.style.cssText="background:var(--es-t);border-color:var(--es)";
  x.appendChild(t("span","ed-n","Edición "+n3(e.n)));x.appendChild(t("span","ed-f",e.fecha));x.appendChild(t("span","ed-t",e.titular));
  x.appendChild(t("span","ed-m",e.asuntos+" asuntos · "+e.plazos+" plazos vivos · "+e.periodo));c.appendChild(x);});
}).catch(function(){});})();</script>""" % iso


# Pantallas anchas (31/12/2026, pedido por David: «alargarlo segun la pantalla, como El Mundo»).
# El ancho se reparte en columnas de lectura, no en renglones mas largos: por encima de unas
# noventa letras por linea se pierde el renglon. Por debajo de 1.100 px no cambia nada.
ANCHO = """
@media screen and (min-width:1100px){
main,.masthead,.nav-in,.busca{max-width:1800px;padding-left:44px;padding-right:44px}
.col,footer{max-width:none}
.col.izq>.entradilla,.col.izq>.tit{max-width:62em}.col.cab-n p{max-width:58em}
.col.filtros{margin-top:22px}.hilos{margin-top:30px;margin-bottom:22px}
#t-portada>.col:first-child{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);grid-template-rows:auto auto auto 1fr;column-gap:56px;align-items:start}
#t-portada>.col:first-child>*{grid-column:2;min-width:0}
#t-portada>.col:first-child>.ante,#t-portada>.col:first-child>.clave{grid-column:1/-1}
#t-portada>.col:first-child>.tsum{grid-column:1;grid-row:2/5;margin-top:0}
#t-portada>.col:first-child>.utiles{margin-top:0}
#t-portada .grid{grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}
article[data-sec],#t-portada .clave,.nota-n.col,.col.panel,#t-incidentes>.col:last-child>.warn{columns:2;column-gap:48px}
article[data-sec]>.ante,article[data-sec]>.tit-w,.col.panel>.et{column-span:all}
article[data-sec]>.tit-w{max-width:1180px}
article[data-sec]>h4{break-after:avoid;margin-top:0}
article[data-sec]>.hist,.bulo,article[data-sec]>.read,article[data-sec]>.warn{break-inside:avoid}
article[data-sec] p{orphans:3;widows:3}
.nota-n.col{max-width:none}
#lista-inc{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
#lista-inc>.inc{margin:0}
#t-glosario>.col:last-child{columns:2;column-gap:56px}
#t-glosario .gl{break-inside:avoid}#t-glosario .gcat{break-after:avoid}
#t-archivo .col>div:last-child{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;align-items:stretch}
#t-archivo .ed{margin:0}
.mapa-w{grid-template-columns:minmax(0,1fr) 400px!important}
.euromapa{max-height:900px}
}
@media screen and (min-width:1600px){
article[data-sec],.nota-n.col,.col.panel,#t-incidentes>.col:last-child>.warn,#t-glosario>.col:last-child{columns:3}
#lista-inc,#t-archivo .col>div:last-child{grid-template-columns:repeat(3,minmax(0,1fr))}
}
"""
