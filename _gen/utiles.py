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


# Icono y color de cada perfil (David, 02/01/2027). Mismo trazo y mismos tonos que el filtro de incidentes.
ICO_CLI = {
 "": ("var(--ink3)", '<rect x="2.4" y="2.4" width="4.6" height="4.6" rx="1"/><rect x="9" y="2.4" width="4.6" height="4.6" rx="1"/><rect x="2.4" y="9" width="4.6" height="4.6" rx="1"/><rect x="9" y="9" width="4.6" height="4.6" rx="1"/>'),
 "fin": ("#00796B", '<path d="M2.2 6.4L8 3.2l5.8 3.2"/><path d="M4 7.4v4.4M6.6 7.4v4.4M9.4 7.4v4.4M12 7.4v4.4"/><path d="M2.4 13.4h11.2"/>'),
 "ene": ("#E65100", '<path d="M9 1.8L3.6 9h3.6l-.6 5.2L12.4 7H8.8z"/>'),
 "san": ("#AD1457", '<path d="M2 8.4h3l1.4-3 2.4 6 1.4-3H14"/>'),
 "adm": ("#C62828", '<path d="M2.6 13.6h10.8"/><path d="M3.8 13.6V7h8.4v6.6"/><path d="M8 1.8v2.4M8 2.4h3.4v2H8"/><path d="M3.2 7l4.8-2.8L12.8 7"/>'),
 "tic": ("#1565C0", '<rect x="2.4" y="2.8" width="11.2" height="4.2" rx="1"/><rect x="2.4" y="9" width="11.2" height="4.2" rx="1"/><path d="M5 4.9v.01M5 11.1v.01M8 4.9h3M8 11.1h3"/>'),
}


def _ici(k):
    return ('<svg class="ci" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true">%s</svg>' % ICO_CLI[k][1])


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
    ops = "".join('<button type="button" data-c="%s" style="--cc:%s">%s%s</button>' % (k, ICO_CLI[k][0], _ici(k), n) for k, n in PERFILES.items())
    au = ""
    if guion.strip():
        t = _plano(guion)
        m = max(1, round(len(t.split()) / 150))
        au = ('<div class="audio" hidden><button type="button" id="oir" aria-pressed="false">Escuchar el resumen</button>'
              '<span>%d min, con la voz de tu dispositivo</span><script type="text/plain" id="guion">%s</script></div>' % (m, t.replace("<", "")))
    return ('<div class="utiles">%s<div class="cli" hidden><span class="et">¿Qué sectores te interesan?</span>'
            '<div class="cli-b"><button type="button" data-c="">%s</button>%s</div>'
            '<p id="cli-n" aria-live="polite"></p></div></div>' % (au, _ici("") + "Todos", ops))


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
.cli-b button{display:inline-flex;align-items:center;gap:8px}.cli-b .ci{width:18px;height:18px;flex:none;color:var(--cc,var(--ink3))}.cli-b button.sel .ci{color:#d4af6a}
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
 function pon(c){var t=0,v=0,L=c.split(" ");
  [].forEach.call(document.querySelectorAll("article[data-sec],article[data-breve],#t-plazos tbody tr"),function(e){
   var d=e.getAttribute("data-cli"),ok=!c||!d||d.split(" ").some(function(x){return L.indexOf(x)>=0;});e.classList.toggle("fuera-cli",!ok);
   if(e.tagName==="ARTICLE"){t++;if(ok)v++;}});
  [].forEach.call(cli.querySelectorAll("button"),function(b){var s=b.dataset.c?L.indexOf(b.dataset.c)>=0:!c;b.classList.toggle("sel",s);b.setAttribute("aria-pressed",s);});
  n.textContent=c?v+" de "+t+" noticias son para ti. Los plazos también quedan filtrados. Lo recordamos en este dispositivo.":"Elige uno o varios y verás solo lo que les afecta.";
  try{localStorage.setItem(K,c);}catch(e){}}
 if(cli){cli.hidden=false;var c0="";try{c0=localStorage.getItem(K)||"";}catch(e){}
  c0=c0.split(" ").filter(function(x){return x&&cli.querySelector('button[data-c="'+x+'"]');}).join(" ");pon(c0);
  cli.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var k=b.dataset.c,L=(localStorage_c()||"").split(" ").filter(Boolean),i=L.indexOf(k);if(!k)L=[];else if(i>=0)L.splice(i,1);else L.push(k);pon(L.join(" "));});
  function localStorage_c(){return [].filter.call(cli.querySelectorAll("button.sel"),function(b){return b.dataset.c;}).map(function(b){return b.dataset.c;}).join(" ");}}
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
.col.izq>.tit{max-width:none}.col.izq>.entradilla{max-width:62em}.col.cab-n p{max-width:58em}
.col.filtros{margin-top:22px}.hilos{margin-top:30px;margin-bottom:22px}
#t-portada>.col:first-child{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);grid-template-rows:auto auto auto 1fr;column-gap:56px;align-items:start}
#t-portada>.col:first-child>*{grid-column:2;min-width:0}
#t-portada>.col:first-child>.ante,#t-portada>.col:first-child>.clave{grid-column:1/-1}
#t-portada>.col:first-child>.tsum{grid-column:1;grid-row:2/5;margin-top:0}
#t-portada>.col:first-child>.utiles{margin-top:0}
#t-portada .grid{grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}
article[data-sec],#t-portada .clave,.nota-n.col,.col.panel,#t-incidentes>.col:last-child .warn{columns:2;column-gap:48px}
article[data-sec]>.ante,article[data-sec]>.tit-w,.col.panel>.et{column-span:all}
article[data-sec]>.tit-w,article[data-sec]>.tit-w>*{max-width:none}article[data-sec]>.tit-w>:first-child{flex:1;text-wrap:wrap}
.bul li{break-inside:avoid}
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
article[data-sec],.nota-n.col,.col.panel,#t-incidentes>.col:last-child .warn,#t-glosario>.col:last-child{columns:3}
#lista-inc,#t-archivo .col>div:last-child{grid-template-columns:repeat(3,minmax(0,1fr))}
}
"""


# Filtro por pais (02/01/2027, pedido por David). El campo `pais` es texto libre y mezcla nombres y codigos:
# aqui se reduce a codigos. Un caso con dos paises sale en los dos; lo que no se reconoce va a ZZ.
PAISES = {
 "ES": "España", "AD": "Andorra", "AT": "Austria", "AU": "Australia", "BE": "Bélgica", "BG": "Bulgaria", "BR": "Brasil",
 "CA": "Canadá", "CH": "Suiza", "CY": "Chipre", "CZ": "Chequia", "DE": "Alemania", "DK": "Dinamarca", "EE": "Estonia",
 "EU": "Unión Europea", "FI": "Finlandia", "FR": "Francia", "GB": "Reino Unido", "GR": "Grecia", "HK": "Hong Kong",
 "HR": "Croacia", "HU": "Hungría", "IE": "Irlanda", "IL": "Israel", "IN": "India", "IT": "Italia", "JP": "Japón",
 "KR": "Corea del Sur", "LT": "Lituania", "LU": "Luxemburgo", "LV": "Letonia", "MT": "Malta", "MX": "México",
 "NL": "Países Bajos", "NO": "Noruega", "NZ": "Nueva Zelanda", "PL": "Polonia", "PT": "Portugal", "RO": "Rumanía",
 "SE": "Suecia", "SG": "Singapur", "SI": "Eslovenia", "SK": "Eslovaquia", "TT": "Trinidad y Tobago", "TW": "Taiwán",
 "US": "Estados Unidos", "ZA": "Sudáfrica", "ZZ": "Varios o sin determinar",
}


def paises(r):
    import unicodedata
    lla = lambda t: "".join(c for c in unicodedata.normalize("NFD", t.lower()) if unicodedata.category(c) != "Mn")
    t = (r.get("pais") or "").strip()
    if t.upper() in PAISES:
        return [t.upper()]
    # «con clientes en...» y «con alcance en...» no son el pais del caso
    t = lla(t).split(", con ")[0]
    hay = sorted((t.find(lla(n)), c) for c, n in PAISES.items() if c != "ZZ" and lla(n) in t)
    return [c for _, c in hay] or ["ZZ"]


def filtro_pais(incidentes, lupa, chev, check):
    from collections import Counter
    c = Counter(k for r in incidentes for k in paises(r))
    fila = "".join(
        f'<button class="opt" data-f="pais" data-v="{k}" aria-pressed="false" style="--cc:#0f2b46"><span class="ok">{check}</span>'
        + ('<span class="oi"></span>' if k == "ZZ" else
           f'<span class="oi"><img class="bd" src="https://flagcdn.com/{k.lower()}.svg" alt="" loading="lazy" onerror="this.remove()"></span>')
        + f'<span class="on">{PAISES[k]}</span><b>{n}</b></button>'
        for k, n in sorted(c.items(), key=lambda x: (x[0] == "ZZ", -x[1], PAISES[x[0]])))
    return (f'<div class="dd" id="dd-pai"><button class="ddb" id="b-pai" aria-expanded="false" aria-controls="p-pai">{lupa}'
            f'<span>País</span><span class="ddn" id="n-pai" hidden></span>{chev}</button>'
            f'<div class="pop" id="p-pai" role="group" aria-labelledby="b-pai" hidden>{fila}</div></div>')


# Calendario de incidentes (31/12/2026, pedido por David). El dia es `conf`, cuando SE CONOCIO
# el caso, no cuando ocurrio, y asi se rotula. Los 318 van en un resumen minimo dentro de la
# pagina, de modo que los recuentos obedecen a los filtros sin pedir el registro entero.
def calendario_inc(incidentes, fecha_iso, sectores):
    import json, re, html
    limpio = lambda t: html.unescape(re.sub(r"<[^>]+>", "", t))
    datos = [[r["conf"], r["id"], limpio(r["ent"]), r["sec"], ",".join(r["tips"]), ",".join(r["vec"]),
              r["hecho"], 1 if r.get("conf_aprox") else 0, ",".join(paises(r))] for r in incidentes if r.get("conf")]
    j = json.dumps({"hoy": fecha_iso, "sec": {k: v[0] for k, v in sectores.items()}, "pai": PAISES, "inc": datos},
                   ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return ('<div class="col calinc no-busca" id="calinc"><div class="ci-h"><span class="et">Calendario de incidentes</span>'
            '<span class="ci-n"><button type="button" id="ci-a" aria-label="Meses anteriores">&#8249;</button>'
            '<button type="button" id="ci-s" aria-label="Meses siguientes">&#8250;</button></span></div>'
            '<div class="ci-c"><div class="ci-m" id="ci-m"></div><div class="ci-d" id="ci-d" aria-live="polite"></div></div>'
            '<p class="ci-p">Cada caso está en el día en que <b>se conoció</b>, que no siempre es el día en que ocurrió. '
            'El número es la cantidad de casos y cambia con los filtros.</p>'
            f'<script type="application/json" id="ci-j">{j}</script></div>')


CAL_CSS = """
.lgo{display:inline-flex;align-items:center;justify-content:center;flex:none;width:36px;height:36px;border-radius:7px;background:#E4E0D8;color:#4A5561;font:700 16px/1 Inter,system-ui,sans-serif;overflow:hidden}
.lgo.con{background:#fff;box-shadow:0 0 0 1px rgba(0,0,0,.12)}.lgo img{width:28px;height:28px;object-fit:contain;display:block}
.inc>h4[data-lg]{display:flex!important;align-items:center;gap:11px}.lgo-t{min-width:0}
.tabi td.ent[data-lg] .lgo{float:left;margin:2px 10px 4px 0}.tabi td.ent[data-lg] .lgo-t{display:block;overflow:hidden}
.ci-d li button{display:grid!important;grid-template-columns:36px minmax(0,1fr);column-gap:11px;align-items:center}.ci-d li button .lgo{grid-row:1/3}.ci-d li button small{grid-column:2}
#p-pai{max-height:56vh;overflow:auto}#p-pai .bd{width:20px;height:14px;object-fit:cover;border-radius:2px;display:block;box-shadow:0 0 0 1px rgba(0,0,0,.15)}

@media screen and (min-width:701px){.hst-c,.hst-a{margin-top:14px;text-align:justify;hyphens:auto}
.hst h4{margin:0 0 8px;font:700 15px/1.35 var(--ser);color:var(--es);text-align:left;break-after:avoid}
.hst-b{margin-bottom:20px}.hst .hst-b p,.hst .hst-a p{max-width:none;margin:0 0 8px;padding:0;border:0;font-size:14.5px;line-height:1.55;text-align:justify}
.hst .bul,.hst .bul li{text-align:justify!important}.hst .bul li{font-size:14.5px;margin-bottom:8px}.hst .bul li.td .pt{font-size:14px;text-align:left}
.hst-a{padding-top:12px;border-top:1px solid var(--rule)}.hst-a p{break-inside:avoid}}
@media screen and (min-width:1100px){.hst-c,.hst-a{columns:2;column-gap:44px}.hst-a h4{column-span:all}}
@media screen and (min-width:1600px){.hst-c,.hst-a{columns:3}}

@media screen and (min-width:701px){.bul{list-style:none;margin:6px 0 0;padding:0}.bul li{position:relative;padding:0 0 0 18px;margin:0 0 10px;font-size:16px;line-height:1.5}
.bul li::before{content:"";position:absolute;left:2px;top:.6em;width:7px;height:7px;border-radius:2px;background:var(--ac,#B71C1C)}
.bul li.td .pt{display:block;font:700 15px/1.35 Inter,system-ui,sans-serif;color:var(--ink);margin-bottom:2px}.bul li.td .pd{display:block;color:var(--ink2)}
.bul-t{display:block;font-weight:700;margin-bottom:6px}.con-bul::first-letter{all:unset}
.inc .est .bul li,.inc .est .bul li.td .pt{font-size:14.5px}}
.bu{text-align:left;hyphens:manual;break-inside:avoid}
.bu-k{display:inline-block;font:700 11.5px/1 Inter,system-ui,sans-serif;padding:6px 9px;border-radius:4px;color:#fff;background:#B71C1C}
.bu-k[data-k=T]{background:#8A4B00}.bu-k[data-k=S]{background:#4A5561}.bu-k[data-k=E]{background:#0f2b46}
.bu .bu-t{font:700 21px/1.3 var(--ser);color:var(--ink);margin:10px 0 12px;text-wrap:balance}
.bu p.bu-l,.bu p.bu-l:last-child{text-align:left;margin:0 0 10px;padding:0 0 0 14px;border-left:4px solid #C2362F;font-size:16px;line-height:1.5;color:var(--ink2)}
.bu p.bu-s{border-left-color:#2E7D32;color:var(--ink);font-weight:600}
.bu-l>b:first-child{display:block;font:700 13px/1.4 Inter,system-ui,sans-serif;color:#C2362F}.bu-s>b:first-child{color:#2E7D32}
@media(prefers-color-scheme:dark){.bu-l>b:first-child{color:#FF8A80}.bu-s>b:first-child{color:#81C784}.bu-k[data-k=E]{background:#2A5C8C}}
.bu .bul{margin-top:14px}

#bulos[hidden]{display:none!important}#bulos-f{font:400 14px/1.5 Inter,system-ui,sans-serif;color:var(--ink3);margin-top:30px}
.bul,.bul li{text-align:left!important}
@media screen and (min-width:701px){.inc dd .bul li,.inc .hoy .bul li{font-size:16px;margin-bottom:10px}.inc dd .bul li.td .pt{font-size:15px}
.inc .crono .bul li{margin-bottom:5px;font-size:13.5px}.inc .crono .bul li.td .pt,.inc .crono .bul li.td .pd{display:inline;font-size:13.5px}.inc .crono .bul li.td .pt::after{content:": "}}

.calinc{margin-top:26px;margin-bottom:22px}
.ci-h{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px}
.ci-n{display:flex;gap:8px}
.ci-n button{width:44px;height:44px;font-size:24px;line-height:1;border:1px solid var(--rule);border-radius:6px;background:var(--paper);color:var(--ink);cursor:pointer}
.ci-n button:disabled{opacity:.35;cursor:default}
.ci-c,.ci-m{display:grid;gap:22px;align-items:start}
.ci-mes h3{font:600 15px/1.3 Inter,system-ui,sans-serif;margin:0 0 8px;color:var(--ink)}
.ci-mes h3 span{font-weight:400;color:var(--ink3)}
.ci-g{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:4px;font-family:Inter,system-ui,sans-serif}
.ci-g i{font:600 11px/20px Inter,system-ui,sans-serif;text-align:center;color:var(--ink3)}
.ci-g>span,.ci-g>button{height:46px;border-radius:5px;padding:4px 6px;box-sizing:border-box;font:400 12px/1.2 Inter,system-ui,sans-serif;color:var(--ink3);text-align:left}
.ci-g>button{border:1px solid transparent;cursor:pointer;display:flex;flex-direction:column;justify-content:space-between;min-width:0}
.ci-g>button b{font-size:15px;line-height:1;align-self:flex-end}
.ci-g .n1{background:#F6D9D5;color:#5A1212}.ci-g .n2{background:#E9A49C;color:#4A0D0D}
.ci-g .n3{background:#C2362F;color:#fff}.ci-g .n4{background:#8E1414;color:#fff}
.ci-g>button[aria-pressed=true]{outline:3px solid var(--ink);outline-offset:1px}
.ci-d{font-family:Inter,system-ui,sans-serif;font-size:14px;color:var(--ink3)}
.ci-d h3{font:600 15px/1.3 Inter,system-ui,sans-serif;margin:0 0 8px;color:var(--ink)}
.ci-d ul{list-style:none;margin:0;padding:0;max-height:330px;overflow:auto}
.ci-d li{margin:0;padding:0;border-top:1px solid var(--rule)}
.ci-d li button{display:block;width:100%;min-height:44px;text-align:left;background:none;border:0;padding:8px 2px;font:600 14px/1.35 Inter,system-ui,sans-serif;color:var(--ink);cursor:pointer}
.ci-d li button:hover{text-decoration:underline}
.ci-d li small{display:block;font-weight:400;font-size:12.5px;color:var(--ink3)}
.ci-d .ci-q{margin-top:10px;min-height:44px;background:none;border:0;padding:0;font:600 13px/1.3 Inter,system-ui,sans-serif;color:var(--ink);text-decoration:underline;cursor:pointer}
.ci-p{font:400 13px/1.5 Inter,system-ui,sans-serif;color:var(--ink3);margin:14px 0 0}
@media screen and (min-width:1100px){.ci-c{grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:36px}.ci-m{grid-template-columns:repeat(2,minmax(0,1fr));gap:28px}}
@media screen and (min-width:1600px){.ci-c{grid-template-columns:minmax(0,3fr) minmax(0,1fr)}.ci-m{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media print{.calinc{display:none}}
"""

CAL_JS = r"""(function(){
var E=function(i){return document.getElementById(i);},j=E("ci-j");if(!j||typeof filtra!=="function")return;
var D=JSON.parse(j.textContent),M="enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split(" "),
 fin=D.hoy.slice(0,7),ini=D.inc.reduce(function(a,x){return x[0]<a?x[0]:a;},D.hoy).slice(0,7),cab=fin,dia="";
function mas(m,n){var a=+m.slice(0,4)*12+ +m.slice(5)-1+n;return Math.floor(a/12)+"-"+("0"+(a%12+1)).slice(-2);}
function cuantos(){return innerWidth>=1600?3:innerWidth>=1100?2:1;}
function el(g,c,x){var e=document.createElement(g);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
function largo(d){return +d.slice(8)+" de "+M[+d.slice(5,7)-1]+" de "+d.slice(0,4);}
function casos(n){return n===1?"1 caso":n+" casos";}
function alguno(s,v){return !s.size||v.split(",").some(function(t){return s.has(t);});}
function pasa(x){return (!selS.size||selS.has(x[3]))&&alguno(selT,x[4])&&alguno(selV,x[5])&&(!selN.size||selN.has(x[6]))&&alguno(selP,x[8]);}
// logos: fichero propio, se pide al entrar en Incidentes; sin logo, la inicial
var LG=null,pid=false;
function pon(t){var d=LG&&LG.i[t.dataset.l];if(!d||t.firstElementChild)return;var g=new Image();g.alt="";g.src=LG.l[d];t.textContent="";t.classList.add("con");t.appendChild(g);}
function logo(id,n){var t=el("span","lgo",(n.match(/[A-Za-zÀ-ÿ0-9]/)||["?"])[0].toUpperCase());t.dataset.l=id;t.setAttribute("aria-hidden","true");pon(t);return t;}
function viste(){document.querySelectorAll(".inc[data-id]>h4:not([data-lg]),tr[data-inc]>td.ent:not([data-lg])").forEach(function(h){h.dataset.lg="1";
 var id=h.parentNode.dataset.id,b=el("span","lgo-t");while(h.firstChild)b.appendChild(h.firstChild);var w=h.tagName==="TD"?h.querySelector("em"):h.parentNode.querySelector(".meta>b:first-child"); 
 var q=w||b.querySelector("em");if(q&&q.firstChild&&q.firstChild.nodeType===3){var k=q.firstChild.nodeValue.trim();if(D.pai[k])q.firstChild.nodeValue=D.pai[k];}
 h.appendChild(logo(id,b.querySelector("em")?b.firstChild.textContent:b.textContent));h.appendChild(b);});}
function pide(){if(pid)return;pid=true;fetch("logos.json").then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(j){LG=j;document.querySelectorAll(".lgo").forEach(pon);}).catch(function(){pid=false;});}
var ti=E("t-incidentes");if("IntersectionObserver" in window)new IntersectionObserver(function(e,o){if(e.some(function(x){return x.isIntersecting;})){o.disconnect();pide();}}).observe(ti);else pide();
function pinta(){var por={},k=cuantos(),c=E("ci-m");
 D.inc.filter(pasa).forEach(function(x){(por[x[0]]=por[x[0]]||[]).push(x);});c.textContent="";
 for(var i=k-1;i>=0;i--){var m=mas(cab,-i),b=el("div","ci-mes"),g=el("div","ci-g"),t=0,a=+m.slice(0,4),n=+m.slice(5);
  "LMXJVSD".split("").forEach(function(l){g.appendChild(el("i","",l));});
  var h=(new Date(Date.UTC(a,n-1,1)).getUTCDay()+6)%7,u=new Date(Date.UTC(a,n,0)).getUTCDate();
  for(var q=0;q<h;q++)g.appendChild(el("span"));
  for(var d=1;d<=u;d++){var f=m+"-"+("0"+d).slice(-2),r=por[f];
   if(!r){g.appendChild(el("span","",d));continue;}
   t+=r.length;var z=el("button",r.length>8?"n4":r.length>4?"n3":r.length>1?"n2":"n1");z.type="button";z.dataset.d=f;
   z.setAttribute("aria-label",largo(f)+", "+casos(r.length));z.setAttribute("aria-pressed",f===dia);
   z.appendChild(el("span","",d));z.appendChild(el("b","",r.length));g.appendChild(z);}
  var y=el("h3","",M[n-1].charAt(0).toUpperCase()+M[n-1].slice(1)+" "+a+" ");y.appendChild(el("span","",t?casos(t):"sin casos"));
  b.appendChild(y);b.appendChild(g);c.appendChild(b);}
 E("ci-s").disabled=cab>=fin;E("ci-a").disabled=mas(cab,1-k)<=ini;lista(por[dia]||[]);}
function lista(r){var c=E("ci-d");c.textContent="";
 if(!dia){c.appendChild(el("p","","Pulsa un día para ver sus casos."));return;}
 c.appendChild(el("h3","",largo(dia)+": "+(r.length?casos(r.length):"ningún caso con estos filtros")));var l=el("ul");
 r.forEach(function(x){var i=el("li"),b=el("button");b.type="button";b.dataset.i=x[1];b.appendChild(logo(x[1],x[2]));b.appendChild(el("span","",x[2]));
  b.appendChild(el("small","",(D.sec[x[3]]||"")+" · "+x[8].split(",").map(function(k){return D.pai[k];}).join(", ")+(x[7]?" · fecha aproximada":"")));i.appendChild(b);l.appendChild(i);});
 c.appendChild(l);var q=el("button","ci-q","Quitar el día");q.type="button";q.onclick=function(){dia="";ponPer("ed");};c.appendChild(q);}
function elige(d){dia=d;fEd=false;fD1=fD2=d;if(inD1)inD1.value=d;if(inD2)inD2.value=d;marcaPer("");filtra();return hidrata().then(function(){filtra();});}
function mueve(n){cab=mas(cab,n);if(cab>fin)cab=fin;pinta();}
E("ci-a").onclick=function(){mueve(-1);};E("ci-s").onclick=function(){mueve(1);};
E("ci-m").onclick=function(e){var b=e.target.closest("button[data-d]");if(!b)return;var d=b.dataset.d;
 if(d===dia){dia="";ponPer("ed");}else elige(d);var v=E("ci-m").querySelector('[data-d="'+d+'"]');if(v)v.focus({preventScroll:true});};
E("ci-d").onclick=function(e){var b=e.target.closest("button[data-i]");if(!b)return;
 elige(dia).then(function(){var x=document.querySelector('[data-inc][data-id="'+b.dataset.i+'"]');if(!x)return;
  var p=x.closest("details");if(p)p.open=true;if(x.tagName==="TR"){var t=document.querySelector('tr.det[data-det="'+b.dataset.i+'"] details');if(t)t.open=true;}
  x.scrollIntoView({block:"start"});scrollBy(0,-90);});};
var base=filtra;filtra=function(){base();viste();if(!(fD1&&fD1===fD2))dia="";else dia=fD1;pinta();};
var an=cuantos();addEventListener("resize",function(){if(cuantos()!==an){an=cuantos();pinta();}});viste();pinta();
})();"""


# Aviso de version nueva (31/12/2026): la ventana de la aplicacion instalada puede quedarse
# abierta dias con la pagina vieja y no tiene boton de recargar. Al volver a ella, y cada diez
# minutos, se compara la etiqueta del servidor con la de la carga. Nunca recarga sin permiso.
NUEVA = r"""<style>#nueva{position:fixed;z-index:99;top:64px;left:50%;transform:translateX(-50%);min-height:44px;padding:10px 20px;border:1px solid #d5a94e;border-radius:24px;background:#0f2b46;color:#fff;font:600 15px/1.3 Helvetica,Arial,sans-serif;box-shadow:0 6px 20px rgba(0,0,0,.3);cursor:pointer;white-space:nowrap}@media print{#nueva{display:none}}</style><script id="nueva-js">(function(){
if(!/^http/.test(location.protocol))return;var v0=null,ult=0;
function mira(){if(document.hidden||document.getElementById("nueva")||(v0&&Date.now()-ult<15000))return;ult=Date.now();
 fetch(location.pathname,{method:"HEAD",cache:"no-store"}).then(function(r){var v=r.ok&&(r.headers.get("etag")||r.headers.get("last-modified")||"").replace(/^W\//,"");if(!v)return;
  if(!v0){v0=v;return;}if(v===v0)return;var b=document.createElement("button");b.id="nueva";b.type="button";b.textContent="Hay una versión nueva. Actualizar";
  b.onclick=function(){location.reload();};document.body.appendChild(b);}).catch(function(){});}
mira();document.addEventListener("visibilitychange",mira);addEventListener("focus",mira);setInterval(mira,600000);})();</script>"""


# Bulos (31/12/2026, pedido por David: titulares distintos y una estructura fija para leerlos).
# Siempre igual: tipo, titular, «Se dice», «Veredicto» y los detalles en puntos.
def bulo_html(frase, texto, titular="", marca=lambda t: t):
    import re
    m = re.match(r"\s*<b>(.+?)</b>\s*(.*)$", texto, re.S)
    ver, resto = (m.group(1), m.group(2)) if m else ("", texto)
    tipo = ("Trampa de fecha" if ver.startswith("Trampa de fecha") else
            "Error nuestro" if ver.startswith(("Nos equivocamos", "Corrección de esta casa")) else
            "Sin confirmar" if ver.startswith("No es publicable") else "Falso")
    li = ""
    for tr in re.split(r"(?=<b>[^<:]{3,80}:</b>)", resto):
        if not tr.strip():
            continue
        k = re.match(r"<b>([^<:]{3,80}):</b>\s*(.*)$", tr.strip(), re.S)
        if k:
            d = k.group(2)
            d = re.sub(r"^((?:<[^>]+>)*)([a-záéíóúñ])", lambda x: x.group(1) + x.group(2).upper(), d)
            li += f'<li class="td"><span class="pt">{k.group(1)}</span><span class="pd">{marca(d)}</span></li>'
        else:
            li += f"<li>{marca(tr.strip())}</li>"
    return (f'<div class="bulo bu"><span class="bu-k" data-k="{tipo[0]}">{tipo}</span>'
            + (f'<h3 class="bu-t">{titular}</h3>' if titular else "")
            + f'<p class="bu-l bu-n"><b>Se dice</b>{frase}</p>'
            + (f'<p class="bu-l bu-s"><b>Veredicto</b>{marca(ver)}</p>' if ver else "")
            + (f'<ul class="bul">{li}</ul>' if li else "") + "</div>")


# Plazos en claro (David, 02/01/2027): de quien es cada fecha, con bandera, y que significa para quien no es tecnico
def plazo_pais(k):
    if not k:
        return '<span class="pz-p">Mundial</span>'
    return (f'<span class="pz-p"><img class="bdr" src="https://flagcdn.com/{k.lower()}.svg" alt="" loading="lazy" '
            f'onerror="this.remove()">{PAISES[k]}</span>')


def plazo_claro(t):
    return f'<p class="llano"><b>En claro:</b> {t}</p>' if t else ""


# Libro de estilo (David, 02/01/2027): entradilla, analisis, breves y fe de errores. Solo desde la 020.
PERIODICO = """<style id="periodico">
.sumario{margin:2px 0 18px;font:400 20px/1.5 var(--ser,Georgia,serif);color:var(--ink2);text-align:left;hyphens:manual;text-wrap:pretty}
.analisis{margin:16px 0 18px;padding:13px 16px;border:1px solid var(--line,rgba(128,128,128,.35));border-radius:4px;break-inside:avoid}
.analisis .ladillo{margin:0 0 6px;color:var(--ink3);font-style:normal}
.analisis p{margin:0;font-style:italic;font-size:17px;line-height:1.5;text-align:left!important}
.breves-h{margin:34px 0 4px;padding-top:14px;border-top:2px solid currentColor;font:700 20px/1.2 Inter,system-ui,sans-serif}
.breves{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:0 30px}
.breves article{padding:16px 0;margin:0;border:0;border-bottom:1px solid var(--line,rgba(128,128,128,.35));columns:auto}
.breve-t{margin:4px 0 6px;font:700 19px/1.28 var(--ser,Georgia,serif);color:var(--ink);text-wrap:pretty}
.breve-p{font:400 16px/1.5 var(--ser,Georgia,serif);color:var(--ink2);text-align:left}
.breve-f{margin-top:7px;font:500 13.5px/1.4 Inter,system-ui,sans-serif}
.erratas{background:rgba(128,128,128,.09)}.erratas .et{color:var(--ink2)}.er-i{color:var(--ink3)}
.er{margin:0 0 16px;break-inside:avoid}.er p{margin:0 0 5px;text-align:left}.er-f{font:600 12.5px/1.3 Inter,system-ui,sans-serif;color:var(--ink3)}
.er b{display:block;font:700 12.5px/1.4 Inter,system-ui,sans-serif;color:var(--ink3)}
@media screen and (min-width:701px){article[data-sec]>.sumario{column-span:all;font-size:21px}}
@media(max-width:700px){.sumario{font-size:18.5px}}
</style>"""
