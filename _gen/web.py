# -*- coding: utf-8 -*-
"""Sitio en formato diario: medida corta, cuerpo grande, texto justificado
con particion de palabras, ladillos interrogativos e iconos de navegacion."""
import re, json, os, html
import pwa  # aplicacion instalable en el movil
from contenido import (SEC, SEC_DARK, HOT, HOTBG, ITEMS, PLAZOS, BULOS,
                       SILENCIO, TITULAR, TITULAR_TXT, ENTRADA, CLAVE_1, CLAVE_2, counts,
                       NUM, FECHA_ISO, FECHA_TXT, PERIODO, TITS)
from glosario import entradas as GLOS, CATS as GCATS
import cuenta
import contenido as _cont
ERRATAS = getattr(_cont, "ERRATAS", [])
from mapa import EST, ETIQ, CLARO, REJILLA, PAIS, NORMAS, D as MAPA
from incidentes import (INCIDENTES, FICHAS, TABLA, BULOS, BULOS_TIT, LAGUNAS,
                        SECTORES, TIPOS, VECTORES,
                        NIVELES_HECHO, NIVELES_CAUSA, ORIGENES)

# Plazos vivos: los marcados como tales, no todos. Se cuenta, no se escribe a mano.
# Un plazo puede llevar un quinto campo con los perfiles de cliente (utiles.py).
PLAZOS_CLI = [(_p[4] if len(_p) > 4 else None) for _p in PLAZOS]
PLAZOS_LL = [(tuple(_p[5:7]) if len(_p) > 6 else ("", "")) for _p in PLAZOS]  # bandera y «en claro»
PLAZOS = [tuple(_p[:4]) for _p in PLAZOS]
VIVOS = sum(1 for _p in PLAZOS if _p[1])
import unicodedata, datetime
from siglas import marcar as _marcar
from silabas import blandear
import redaccion  # [reglas-2026-12-25]
import grafico
import utiles
import articulos
import vigilancia
import contenido as _cont
try:
    import contexto as _contexto
except ImportError:      # una edicion antigua puede no traer el fondo de contexto
    _contexto = None

# Reglas de redaccion (decision de David del 25/12/2026). Se comprueban aqui,
# antes de escribir un solo fichero: abortar a medias dejaria ediciones.json tocado.
_RED_ERR, _RED_AVI = redaccion.revisa(NUM, ITEMS, INCIDENTES, BULOS, LAGUNAS,
                                      ENTRADA, CLAVE_1, CLAVE_2)
if _RED_ERR and NUM >= redaccion.DESDE:
    if os.environ.get("REDACCION_SOLO_AVISA") == "1":
        # Salida de emergencia: ver «Reglas de redaccion» en el LEEME. Quien la usa lo dice.
        print("REDACCIÓN: REDACCION_SOLO_AVISA=1, se genera CON ERRORES. Hay que decírselo a David.")
    else:
        raise SystemExit(redaccion.informe(NUM, _RED_ERR, _RED_AVI) + redaccion.COMO_SE_ARREGLA)
# Los graficos se validan tambien aqui, antes de escribir nada. Cada cifra de una
# lamina tiene que estar en el texto del asunto: un grafico no anade datos.
# Utilidades del lector, desde la edicion 019: filtro por cliente, calendario, hilos y audio.
UTIL = NUM >= redaccion.DESDE
vigilancia.revisa(NUM, FECHA_ISO, MAPA)
GUION = getattr(_cont, "GUION", "") or ""
for _k, _p in zip(PLAZOS_CLI, PLAZOS):
    utiles.perfiles(_k, "el plazo del %s" % _p[0])
for _it in ITEMS:
    utiles.perfiles(redaccion.partes(_it)[8].get("cli"), "el asunto «%s»" % redaccion.texto(_it[3])[:50])
HAY_GRAF = False
for _it in ITEMS:
    _p = redaccion.partes(_it)
    if _p[8].get("grafico"):
        HAY_GRAF = True
        grafico.valida(_p[8]["grafico"], redaccion.texto(_p[3]),
                       " ".join([_p[3], _p[8].get("viene", ""), _p[4], _p[5],
                                 _p[8].get("hacer", ""), _p[7] or ""]))

def marcar(t, v, modo='web', contexto=None):
    return blandear(_marcar(t, v, modo, contexto))

def _proxima(iso_hoy):
    """El lunes siguiente a la fecha de la edicion, en palabras. Antes era un
    texto fijo y la web publico «lunes 17 de agosto de 2026» hasta diciembre."""
    d = datetime.date(*(int(x) for x in iso_hoy.split("-")))
    d += datetime.timedelta(days=(7 - d.weekday()) or 7)
    meses = ("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
             "septiembre", "octubre", "noviembre", "diciembre")
    return "lunes %d de %s de %d" % (d.day, meses[d.month - 1], d.year)

PROXIMA = _proxima(FECHA_ISO)

TOTAL = sum(counts.values())

def slug(t):
    # Las etiquetas se quitan ANTES de normalizar, o un <b> deja una «b» suelta
    # dentro del ancla y el enlace que se comparte sale ilegible.
    t = re.sub(r"<[^>]+>", " ", t)
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", t.lower())).strip("-")[:52]

MESES = {"ene":1,"feb":2,"mar":3,"abr":4,"may":5,"jun":6,
         "jul":7,"ago":8,"sep":9,"oct":10,"nov":11,"dic":12}
def iso(f):
    """'9 sep 2026' -> '2026-09-09'"""
    m = re.match(r"(\d{1,2})\s+([a-z]{3})\s+(\d{4})", f.strip().lower())
    if not m: return ""
    d, mes, a = m.groups()
    return f"{a}-{MESES[mes]:02d}-{int(d):02d}"
NOMBRES = {"es":"España","eu":"Unión Europea","fin":"Financiero",
           "std":"Normas","ai":"IA y datos","thr":"Amenaza"}

IC = {
 "portada":'<path d="M2 4h9v10H3a1 1 0 0 1-1-1z"/><path d="M11 6h3v7a1 1 0 0 1-1 1h-2"/><path d="M4.4 6.6h4.2M4.4 9h4.2M4.4 11.4h2.6"/>',
 "plazos":'<circle cx="8" cy="8" r="6"/><path d="M8 4.6V8l2.4 1.4"/>',
 "es":'<path d="M8 2.2l5 1.9v3.8c0 3-2.1 5.2-5 6-2.9-.8-5-3-5-6V4.1z"/><path d="M6.2 8.1l1.3 1.3 2.4-2.5"/>',
 "eu":'<circle cx="8" cy="8" r="6"/><path d="M8 2c1.8 2 1.8 10 0 12M8 2c-1.8 2-1.8 10 0 12M2.3 6.2h11.4M2.3 9.8h11.4"/>',
 "fin":'<path d="M2.2 6.4L8 3.2l5.8 3.2"/><path d="M4 7.4v4.4M6.6 7.4v4.4M9.4 7.4v4.4M12 7.4v4.4"/><path d="M2.4 13.4h11.2"/>',
 "std":'<path d="M3.2 3.4h5.6a2 2 0 0 1 2 2v7.2H5.2a2 2 0 0 1-2-2z"/><path d="M10.8 5.6h2v7"/><path d="M5.4 6.6h3M5.4 9h3"/>',
 "ai":'<rect x="5.2" y="5.2" width="5.6" height="5.6" rx="1.2"/><path d="M6.6 2.2v3M9.4 2.2v3M6.6 10.8v3M9.4 10.8v3M2.2 6.6h3M2.2 9.4h3M10.8 6.6h3M10.8 9.4h3"/>',
 "thr":'<path d="M8 2.4l5.9 10.4a.8.8 0 0 1-.7 1.2H2.8a.8.8 0 0 1-.7-1.2z"/><path d="M8 6.4v3.1M8 11.4h.01"/>',
 "extra":'<circle cx="8" cy="8" r="6"/><path d="M6 6l4 4M10 6l-4 4"/>',
 "glosario":'<path d="M3.4 3h5.2a1.8 1.8 0 0 1 1.8 1.8v8.4H5.2a1.8 1.8 0 0 1-1.8-1.8z"/><path d="M10.4 4.8h2.2v8.4"/><path d="M5.6 6.2h2.8M5.6 8.6h2.8"/>',
 "mapa":'<path d="M6 2.6L2.2 4v9.4L6 12l4 1.4 3.8-1.4V2.6L10 4z"/><path d="M6 2.6V12M10 4v9.4"/>',
 "incidentes":'<path d="M8 1.9l2 4.2 4.4.7-3.2 3.2.8 4.5L8 12.4 4 14.5l.8-4.5L1.6 6.8l4.4-.7z"/>',
 "archivo":'<path d="M2.2 5.6h11.6v8H2.2z"/><path d="M2.2 5.6L3.7 2.8h8.6l1.5 2.8"/><path d="M6.4 8.6h3.2"/>',
 # sectores de incidentes
 "s-adm":'<path d="M2.6 13.6h10.8"/><path d="M3.8 13.6V7h8.4v6.6"/><path d="M8 1.8v2.4M8 2.4h3.4v2H8"/><path d="M3.2 7l4.8-2.8L12.8 7"/>',
 "s-fin":'<path d="M2.2 6.4L8 3.2l5.8 3.2"/><path d="M4 7.4v4.4M6.6 7.4v4.4M9.4 7.4v4.4M12 7.4v4.4"/><path d="M2.4 13.4h11.2"/>',
 "s-tec":'<rect x="5" y="5" width="6" height="6" rx="1"/><path d="M6.6 2.4v2.6M9.4 2.4v2.6M6.6 11v2.6M9.4 11v2.6M2.4 6.6h2.6M2.4 9.4h2.6M11 6.6h2.6M11 9.4h2.6"/>',
 "s-tra":'<path d="M1.8 4.6h7.4v6.2H1.8z"/><path d="M9.2 6.8h2.6l2.4 2.2v1.8H9.2z"/><circle cx="4.6" cy="12.2" r="1.4"/><circle cx="11.4" cy="12.2" r="1.4"/>',
 "s-ene":'<path d="M9 1.8L3.6 9h3.6l-.6 5.2L12.4 7H8.8z"/>',
 "s-tel":'<path d="M8 11.4V14"/><circle cx="8" cy="9.2" r="1.5"/><path d="M5.2 6.4a4 4 0 0 0 0 5.6M10.8 6.4a4 4 0 0 1 0 5.6"/><path d="M3.2 4.4a6.8 6.8 0 0 0 0 9.6M12.8 4.4a6.8 6.8 0 0 1 0 9.6"/>',
 "s-san":'<path d="M2 8.4h3l1.4-3 2.4 6 1.4-3H14"/>',
 "s-edu":'<path d="M1.8 5.8L8 3l6.2 2.8L8 8.6z"/><path d="M4.4 7v3.6c0 .9 1.6 1.8 3.6 1.8s3.6-.9 3.6-1.8V7"/><path d="M13.4 6.2v3.4"/>',
 "s-ind":'<path d="M2 13.2V6.8l3.6 2.1V6.8l3.6 2.1V5.9l4.6 2.8v4.5z"/><path d="M1.2 13.6h13.6"/><path d="M4.6 11.2v1.1M7.9 11.2v1.1M11.2 11.2v1.1"/>',
 "s-def":'<path d="M8 1.9l5 1.9v4c0 3-2 5.3-5 6.3-3-1-5-3.3-5-6.3v-4z"/><path d="M5.9 7.9l1.6 1.6 2.7-3"/>',
 "t-ot":'<circle cx="8" cy="8" r="2.3"/><path d="M8 1.5v2.1M8 12.4v2.1M1.5 8h2.1M12.4 8h2.1M3.4 3.4l1.5 1.5M11.1 11.1l1.5 1.5M12.6 3.4l-1.5 1.5M4.9 11.1l-1.5 1.5"/>',
 "t-mul":'<path d="M2.6 13.4h10.8"/><path d="M4.4 11.2h7.2"/><path d="M5.2 2.6h5.6l1.4 3.2a3.6 3.6 0 0 1-8.4 0z"/><path d="M8 5.8v5.4"/>',
 "t-frau":'<circle cx="6.4" cy="6.4" r="4.1"/><path d="M4.9 6.4h3M6.4 4.9v3"/><path d="M10.1 10.1l3.4 3.4"/><path d="M10.9 13.8h3v-3"/>',
 "s-pol":'<path d="M8 1.9v12.2"/><path d="M8 3.1h5.4l-1.3 2.2 1.3 2.2H8"/><path d="M4.4 14.1h7.2"/>',
 "s-med":'<rect x="1.9" y="3.4" width="12.2" height="9.2" rx="1.1"/><path d="M4.3 6h4.2v3.2H4.3z"/><path d="M10.1 6h2.6M10.1 8.1h2.6M10.1 10.2h2.6"/>',
 "s-dep":'<circle cx="8" cy="8" r="6.1"/><path d="M8 1.9l2.4 3.3-2.4 2.6-2.4-2.6z"/><path d="M2.6 6.2l3.2 1.1M13.4 6.2l-3.2 1.1M5.1 13.4l1.1-3.3M10.9 13.4l-1.1-3.3"/>',
 "s-oci":'<path d="M3.2 2.4h9.6l-4.8 5.6z"/><path d="M8 8v4.2"/><path d="M5.4 13.6h5.2"/>',
 "s-cri":'<circle cx="8" cy="8" r="6.1"/><path d="M6.4 5.2h3a1.6 1.6 0 0 1 0 3.2h-3"/><path d="M6.4 8.4h3.2a1.6 1.6 0 0 1 0 3.2H6.4z" fill="none"/><path d="M7.3 3.6v1.6M9.1 3.6v1.6M7.3 11.6v1.6M9.1 11.6v1.6"/>',
 "s-com":'<path d="M2 2.6h1.8l1.9 7.6h6.1"/><path d="M4.2 5h9.4l-1.2 4.2"/><circle cx="6.4" cy="12.8" r="1.1"/><circle cx="11.4" cy="12.8" r="1.1"/>',
 # tipos de incidente
 "t-ran":'<rect x="3.2" y="7" width="9.6" height="6.6" rx="1.2"/><path d="M5.4 7V5.2a2.6 2.6 0 0 1 5.2 0V7"/><path d="M8.6 9.4l-1.2 1.6h1.6l-1.2 1.6"/>',
 "t-rgpd":'<path d="M3.4 2.4h5.4l3.4 3.4v7.8H3.4z"/><path d="M8.6 2.4v3.4h3.4"/><circle cx="7.8" cy="9" r="1.2"/><path d="M5.6 12.4c.4-1.2 1.2-1.8 2.2-1.8s1.8.6 2.2 1.8"/>',
 "t-cont":'<path d="M13.2 8a5.2 5.2 0 1 0-1.6 3.8"/><path d="M13.4 4.4v3.4H10"/><path d="M8 5.4v3l1.8 1.2"/>',
 "t-sum":'<path d="M6.6 9.4a2.4 2.4 0 0 1 0-3.4l1.8-1.8a2.4 2.4 0 0 1 3.4 3.4l-.9.9"/><path d="M9.4 6.6a2.4 2.4 0 0 1 0 3.4l-1.8 1.8a2.4 2.4 0 0 1-3.4-3.4l.9-.9"/>',
 "t-acc":'<rect x="3.2" y="7" width="9.6" height="6.6" rx="1.2"/><path d="M5.4 7V5.2a2.6 2.6 0 0 1 4.6-1.7"/><circle cx="8" cy="10.3" r="1.1"/>',
 # interfaz del filtro
 "f-sec":'<circle cx="8" cy="8" r="5.8"/><path d="M8 2.2v11.6M2.2 8h11.6"/>',
 "f-tip":'<path d="M8 2.4l5.9 10.4a.8.8 0 0 1-.7 1.2H2.8a.8.8 0 0 1-.7-1.2z"/><path d="M8 6.4v3.1M8 11.4h.01"/>',
 "f-fec":'<rect x="2.4" y="3.6" width="11.2" height="10" rx="1.2"/><path d="M2.4 6.6h11.2M5.6 2.2v2.8M10.4 2.2v2.8"/>',
 "chev":'<path d="M4.4 6.4L8 10l3.6-3.6"/>',
 "check":'<path d="M3.4 8.4l3 3 6.2-6.6"/>',
}
def icono(k):
    return (f'<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.45" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[k]}</svg>')

TABS = [("portada","Portada","#5a6570"),("plazos","Plazos",HOT)] + \
       [(k, NOMBRES[k], SEC[k][0]) for k in SEC] + \
       [("incidentes","Incidentes","#B71C1C"),("mapa","Mapa UE","#1565C0"),("glosario","Glosario","#00695C"),("extra","Correcciones",HOT),
        ("archivo","Archivo","#5a6570")]

svars = "\n".join(f"  --{k}:{v[0]};--{k}-t:{v[1]};" for k, v in SEC.items())
sdark = "\n".join(f"  --{k}:{SEC_DARK[k]};--{k}-t:{SEC[k][2]};" for k in SEC)

CSS = f"""
:root{{--bg:#f7f4ef;--paper:#fffdfa;--ink:#14161a;--ink2:#3f464f;--ink3:#767d87;
--rule:#d9d3c8;--hair:#ebe6dd;--hot:{HOT};--hot-t:{HOTBG};
{svars}
--ser:'Source Serif 4',Georgia,'Times New Roman',serif;
--san:'Inter',ui-sans-serif,-apple-system,'Segoe UI',Roboto,Arial,sans-serif;
--medida:34em}}
@media(prefers-color-scheme:dark){{:root{{--bg:#0e0f11;--paper:#17191c;--ink:#f0f2f5;--ink2:#bcc2ca;
--ink3:#8b929b;--rule:#2c3036;--hair:#202329;--hot:#F0857C;--hot-t:#331d1c;
{sdark}}}}}
*{{box-sizing:border-box}}
html{{-webkit-text-size-adjust:100%}}
body{{margin:0;background:var(--bg);color:var(--ink);
font:400 19px/1.68 var(--ser);font-optical-sizing:auto;
text-rendering:optimizeLegibility;-webkit-font-smoothing:antialiased}}
p{{hyphens:auto;-webkit-hyphens:auto;hyphenate-limit-chars:7 4 3;text-align:justify;text-justify:inter-word;margin:0 0 1.05em}}
.izq,.izq p{{text-align:left;hyphens:none}}
a{{color:inherit}}
abbr[title]{{text-decoration:underline dotted;text-underline-offset:3px;cursor:help;
text-decoration-thickness:1px;text-decoration-color:var(--ink3)}}
.exp{{color:var(--ink3);font-size:.86em}}

/* ── cabecera ── */
.stripe{{display:flex;height:5px}}
.stripe i{{flex:1}}
.masthead{{max-width:1080px;margin:0 auto;padding:26px 24px 0;text-align:center}}
.masthead h1{{margin:0;font:700 clamp(28px,5.2vw,46px)/1 var(--ser);
letter-spacing:-.022em;font-variant:small-caps}}
.mast-sub{{display:flex;justify-content:center;gap:9px;flex-wrap:wrap;margin:11px 0 0;
padding:9px 0;border-top:1px solid var(--ink);border-bottom:1px solid var(--ink);
font:500 10.5px/1.4 var(--san);letter-spacing:.17em;text-transform:uppercase;color:var(--ink3)}}
.mast-sub b{{color:var(--ink2);font-weight:600}}

/* ── navegacion ── */
nav{{position:sticky;top:0;z-index:20;background:var(--bg);border-bottom:1px solid var(--rule);
margin-top:14px}}
.nav-in{{max-width:1080px;margin:0 auto;padding:0 14px;display:flex;gap:1px;
overflow-x:auto;scrollbar-width:none}}
.nav-in::-webkit-scrollbar{{display:none}}
nav button{{flex:none;display:flex;align-items:center;gap:7px;background:none;border:none;
border-bottom:3px solid transparent;cursor:pointer;padding:12px 13px;
font:600 13.5px/1 var(--san);color:var(--ink3);white-space:nowrap}}
nav button svg{{width:16px;height:16px;flex:none;opacity:.75}}
nav button:hover{{color:var(--ink)}}
nav button:hover svg{{opacity:1}}
nav button[aria-selected=true]{{color:var(--tc);border-bottom-color:var(--tc)}}
nav button[aria-selected=true] svg{{opacity:1}}
nav a.ext{{flex:none;display:flex;align-items:center;gap:7px;margin-left:auto;
border-bottom:3px solid transparent;padding:12px 13px;text-decoration:none;
font:600 13.5px/1 var(--san);color:var(--ink3);white-space:nowrap}}
nav a.ext svg{{width:16px;height:16px;flex:none;opacity:.75}}
nav a.ext:hover{{color:var(--ink)}}
nav a.ext:hover svg{{opacity:1}}

main{{max-width:1080px;margin:0 auto;padding:0 24px 110px}}
section[hidden]{{display:none}}
.col{{max-width:var(--medida);margin-left:auto;margin-right:auto}}

/* ── portada ── */
.ante{{font:600 11px/1.4 var(--san);letter-spacing:.15em;text-transform:uppercase;
color:var(--es);margin:34px 0 13px;text-align:left}}
h2.tit{{margin:0;font:700 clamp(30px,4.8vw,44px)/1.1 var(--ser);
letter-spacing:-.025em;text-wrap:balance;text-align:left;hyphens:none}}
ol.tsum{{margin:0;padding:0;list-style:none;counter-reset:ts}}
ol.tsum li{{border-top:1px solid var(--rule)}}
ol.tsum li:first-child{{border-top:none}}
ol.tsum a{{display:grid;grid-template-columns:auto 1fr;gap:4px 13px;align-items:baseline;
padding:15px 0;text-decoration:none;color:inherit}}
ol.tsum a:hover .tt{{text-decoration:underline;text-underline-offset:3px}}
.tsum .tn{{grid-row:1/3;align-self:start;margin-top:5px;width:25px;height:25px;border-radius:50%;
display:flex;align-items:center;justify-content:center;color:#fff;
font:700 13px/1 var(--san);flex:none}}
.tsum .tt{{font:700 clamp(22px,3vw,30px)/1.17 var(--ser);letter-spacing:-.02em;
text-wrap:balance;hyphens:none}}
.tsum .ts{{font:600 12px/1 var(--san);text-transform:uppercase;letter-spacing:.07em}}
@media(max-width:560px){{ol.tsum a{{gap:3px 10px}}.tsum .tn{{width:22px;height:22px;font-size:12px}}}}
.entradilla{{margin:19px 0 0;font:400 21px/1.55 var(--ser);color:var(--ink2)}}
.firma{{margin:20px 0 0;padding:10px 0;border-top:1px solid var(--rule);
border-bottom:1px solid var(--rule);font:500 11.5px/1.5 var(--san);color:var(--ink3);
display:flex;gap:7px 20px;flex-wrap:wrap;text-align:left}}
.firma b{{color:var(--ink2);font-weight:600}}
.clave{{margin:30px auto 0;padding:27px 30px;border-left:5px solid var(--es);
background:var(--es-t);border-radius:0 4px 4px 0}}
.clave .et{{color:var(--es)}}
.clave p:last-child{{margin:0}}
.capitular::first-letter{{float:left;font:700 3.05em/.84 var(--ser);
margin:.06em .1em 0 0;color:var(--es)}}

/* ── etiquetas y ladillos ── */
.et{{font:700 10.5px/1 var(--san);letter-spacing:.17em;text-transform:uppercase;
display:block;margin:0 0 13px;text-align:left}}
h4.ladillo{{margin:0 0 8px;font:600 15px/1.35 var(--ser);font-style:italic;text-align:left}}

/* ── tarjetas de portada ── */
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(232px,1fr));
gap:12px;margin:32px 0 0;max-width:none}}
.card{{display:block;padding:19px 21px;border-radius:4px;text-decoration:none;
color:inherit;border:1px solid transparent}}
.card:hover{{border-color:var(--rule)}}
.card .ci{{display:flex;align-items:center;gap:8px;margin-bottom:11px;
font:700 10.5px/1 var(--san);letter-spacing:.14em;text-transform:uppercase}}
.card .ci svg{{width:15px;height:15px}}
.card .ct{{font:400 16px/1.42 var(--ser);color:var(--ink2);display:block;text-align:left}}
.card .cm{{font:600 11.5px/1 var(--san);color:var(--ink3);display:block;margin-top:12px}}

/* ── tabla de plazos ── */
.tabla{{max-width:none;overflow-x:auto}}
table{{width:100%;border-collapse:collapse;margin-top:20px}}
th{{text-align:left;font:700 10px/1 var(--san);letter-spacing:.14em;text-transform:uppercase;
color:var(--ink3);padding:0 15px 10px 0;border-bottom:2px solid var(--ink)}}
td{{padding:13px 15px 13px 0;border-bottom:1px solid var(--hair);vertical-align:top;
font-size:17px;line-height:1.5}}
td.f{{white-space:nowrap;font:600 14px/1.5 var(--san);width:1%}}
td.a{{color:var(--ink3);font:400 14.5px/1.5 var(--san)}}
tr.u td{{background:var(--hot-t)}}
tr.u td.f{{color:var(--hot);font-weight:700;padding-left:13px}}

/* ── seccion y asuntos ── */
.sec-h{{display:flex;align-items:center;gap:11px;padding:14px 19px;border-radius:4px;
margin:34px 0 0;max-width:none}}
.sec-h svg{{width:19px;height:19px;color:#fff;flex:none}}
.sec-h h3{{font:700 12px/1.3 var(--san);letter-spacing:.16em;text-transform:uppercase;
margin:0;color:#fff}}
.sec-h span{{margin-left:auto;font:600 11px/1 var(--san);color:rgba(255,255,255,.78)}}
article{{padding:38px 0 10px;border-bottom:1px solid var(--hair)}}
article:last-of-type{{border-bottom:none}}
.pri{{display:inline-block;font:700 9.5px/1 var(--san);letter-spacing:.12em;
text-transform:uppercase;padding:5px 8px;border-radius:2px;color:#fff;margin-right:9px;
vertical-align:1px}}
h3.titular{{font:600 clamp(23px,3.1vw,29px)/1.24 var(--ser);letter-spacing:-.016em;
margin:0 0 20px;text-wrap:balance;text-align:left;hyphens:none}}
.why{{margin:0 0 20px;padding:19px 22px;border-radius:4px}}
.why p:last-child{{margin:0}}
.read{{margin:0;padding:17px 20px;background:var(--paper);border:1px solid var(--rule);
border-radius:4px}}
.read p{{margin:0;font-size:17px}}
.read a{{font-weight:600;text-decoration:underline;text-underline-offset:3px}}
.warn{{margin:15px 0 0;padding:2px 0 2px 16px;border-left:3px solid var(--rule);
font:400 16px/1.55 var(--ser);color:var(--ink3)}}

/* ── paneles ── */
.panel{{padding:30px 32px;border-radius:4px;margin:30px auto 0}}
.bulo{{margin:0 0 20px;padding-bottom:20px;border-bottom:1px solid var(--rule)}}
.bulo:last-child{{margin:0;padding:0;border:none}}
.bulo .f{{font:600 18px/1.4 var(--ser);margin:0 0 8px;text-align:left;hyphens:none}}
.bulo .f span{{color:var(--hot);font:700 15px/1 var(--san);margin-right:9px}}
.bulo p:last-child{{margin:0;font-size:17px;color:var(--ink2)}}
.sil p{{margin:0;padding:12px 0;border-bottom:1px solid var(--rule);
font-size:17px;color:var(--ink2)}}
.sil p:last-child{{border:none}}

/* ── archivo ── */
.ed{{display:block;padding:22px 24px;margin:0 0 11px;border:1px solid var(--rule);
border-radius:4px;text-decoration:none;color:inherit;background:var(--paper)}}
.ed:hover{{border-color:var(--ink3)}}
.ed-n{{font:700 10.5px/1 var(--san);letter-spacing:.15em;color:var(--es);
display:block;margin-bottom:9px}}
.ed-f{{font:600 12.5px/1 var(--san);color:var(--ink3);display:block;margin-bottom:10px}}
.ed-t{{font:600 20px/1.32 var(--ser);display:block;margin-bottom:10px;text-align:left}}
.ed-m{{font:400 13px/1.5 var(--san);color:var(--ink3);display:block}}

footer{{margin:56px auto 0;padding-top:24px;border-top:3px solid var(--ink);
max-width:var(--medida)}}
footer p{{font:400 14.5px/1.65 var(--san);color:var(--ink3);margin:0 0 12px}}
footer b{{color:var(--ink2);font-weight:600}}
code{{font:13.5px/1 ui-monospace,Menlo,monospace;background:var(--hair);
padding:2px 5px;border-radius:2px}}

/* ── buscador ── */
.busca{{max-width:1080px;margin:0 auto;padding:11px 24px 0;display:flex;gap:10px;align-items:center}}
.busca input{{flex:1;max-width:420px;background:var(--paper);border:1px solid var(--rule);
border-radius:4px;padding:9px 13px;font:400 15px/1.4 var(--san);color:var(--ink)}}
.busca input:focus{{outline:2px solid var(--es);outline-offset:-1px;border-color:var(--es)}}
.busca .res{{font:500 13px/1 var(--san);color:var(--ink3)}}
body.buscando nav button{{opacity:.35;pointer-events:none}}
body.buscando .no-busca{{display:none!important}}
article[data-oculto]{{display:none}}
.sec-h[data-oculto]{{display:none}}

/* ── radar de plazos ── */
.radar{{margin:30px 0 0;max-width:none}}
.radar-g{{display:grid;grid-template-columns:repeat(auto-fit,minmax(215px,1fr));gap:11px;margin-top:14px}}
.rad{{padding:17px 19px;border-radius:4px;border:1px solid var(--rule);background:var(--paper)}}
.rad .cd{{font:700 12px/1 var(--san);letter-spacing:.06em;text-transform:uppercase;
color:var(--ink3);display:block;margin-bottom:9px}}
.rad .cd.urg{{color:var(--hot)}} .rad .cd.pron{{color:#E65100}}
.rad.urg{{border-color:var(--hot);background:var(--hot-t)}}
.rad .fq{{font:400 15.5px/1.42 var(--ser);display:block;text-align:left}}
.rad .fh{{font:600 12.5px/1 var(--san);color:var(--ink2);display:block;margin-top:10px}}
td .cd{{font:700 11px/1 var(--san);display:block;margin-top:4px;color:var(--ink3)}}
td .cd.urg{{color:var(--hot)}} td .cd.pron{{color:#E65100}}

/* ── enlace por asunto ── */
.tit-w{{display:flex;align-items:flex-start;gap:10px}}
.ancla{{flex:none;margin-top:9px;background:none;border:none;cursor:pointer;padding:4px;
color:var(--ink3);opacity:0;transition:opacity .15s;border-radius:3px}}
article:hover .ancla{{opacity:1}}
article.resalta,.inc.resalta{{animation:res 2s ease-out}}
p.ctx{{border-left:3px solid var(--rule);padding-left:15px;color:var(--ink2)}}
h4.hacer-h{{margin-top:22px}}
@keyframes res{{0%,55%{{background:var(--hair)}}100%{{background:transparent}}}}
@media(prefers-reduced-motion:reduce){{article.resalta{{animation:none}}}}
.ancla:hover{{color:var(--ink);background:var(--hair)}}
.ancla svg{{width:15px;height:15px;display:block}}
.ancla.ok{{color:#2E7D32;opacity:1}}

/* ── incidentes ── */
.filtros{{margin:22px 0 0;max-width:none;border:1px solid var(--rule);border-radius:6px;
background:var(--paper);padding:17px 19px 4px}}
.filtros-h{{display:flex;align-items:baseline;justify-content:space-between;gap:12px;
flex-wrap:wrap;margin:0 0 16px;padding-bottom:13px;border-bottom:1px solid var(--hair)}}
.filtros-h .ft{{font:700 11px/1 var(--san);letter-spacing:.15em;text-transform:uppercase;
color:var(--ink)}}
.filtros-h .fr{{display:flex;align-items:baseline;gap:14px}}
#cuenta{{font:500 12px/1 var(--san);color:var(--ink3);font-variant-numeric:tabular-nums}}
#cuenta b{{color:var(--ink);font-weight:600}}
.limpiar{{background:none;border:0;padding:0;cursor:pointer;font:600 12px/1 var(--san);
color:var(--ink3);text-decoration:underline;text-underline-offset:3px}}
.limpiar:hover{{color:var(--hot)}}
.limpiar[hidden]{{display:none}}
.fbar{{position:relative;display:flex;flex-wrap:wrap;gap:9px;margin-bottom:14px}}
.dd{{position:relative}}
.ddb{{display:inline-flex;align-items:center;gap:8px;background:transparent;cursor:pointer;
border:1px solid var(--rule);border-radius:6px;padding:9px 12px;
font:600 13px/1 var(--san);color:var(--ink2);transition:border-color .12s,background .12s}}
.ddb svg{{width:15px;height:15px;flex:0 0 auto;color:var(--ink3)}}
.ddb svg:last-child{{width:13px;height:13px;transition:transform .15s}}
.ddb:hover{{border-color:var(--ink3)}}
.ddb:focus-visible{{outline:2px solid var(--ink3);outline-offset:2px}}
.ddb[aria-expanded=true]{{border-color:var(--ink);background:var(--hair)}}
.ddb[aria-expanded=true] svg:last-child{{transform:rotate(180deg)}}
.ddb.act{{border-color:var(--ink);color:var(--ink)}}
.ddb.act svg:first-child{{color:var(--ink)}}
.ddn{{display:inline-flex;align-items:center;justify-content:center;min-width:18px;height:18px;
padding:0 5px;border-radius:9px;background:var(--ink);color:var(--paper);
font:700 11px/1 var(--san);font-variant-numeric:tabular-nums}}
.ddn[hidden]{{display:none}}
.pop{{position:absolute;z-index:30;top:calc(100%% + 6px);left:0;min-width:252px;
background:var(--paper);border:1px solid var(--rule);border-radius:8px;padding:6px;
box-shadow:0 10px 28px rgba(0,0,0,.14),0 2px 6px rgba(0,0,0,.07);
max-height:min(62vh,420px);overflow:auto}}
.pop[hidden]{{display:none}}
.opt{{display:flex;align-items:center;gap:10px;width:100%%;background:transparent;border:0;
cursor:pointer;border-radius:5px;padding:9px 10px;text-align:left;
font:500 13.5px/1.25 var(--san);color:var(--ink2)}}
.opt:hover{{background:var(--hair)}}
.opt:focus-visible{{outline:2px solid var(--cc);outline-offset:-2px}}
.opt .ok{{flex:0 0 auto;width:17px;height:17px;border:1.5px solid var(--rule);border-radius:4px;
display:flex;align-items:center;justify-content:center;color:transparent}}
.opt .ok svg{{width:12px;height:12px}}
.opt[aria-pressed=true] .ok{{background:var(--cc);border-color:var(--cc);color:#fff}}
.opt .oi{{flex:0 0 auto;display:flex;color:var(--cc)}}
.opt .oi svg{{width:16px;height:16px}}
.opt .on{{flex:1}}
.opt[aria-pressed=true]{{color:var(--ink);font-weight:600}}
.opt b{{font:600 11.5px/1 var(--san);color:var(--ink3);font-variant-numeric:tabular-nums}}
.pop-f{{min-width:270px;padding:12px 13px 4px}}
.pop-f .pl{{display:block;font:700 9.5px/1 var(--san);letter-spacing:.14em;
text-transform:uppercase;color:var(--ink3);margin:0 0 9px}}
.pers{{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:15px}}
.per{{background:transparent;border:1px solid var(--rule);border-radius:5px;cursor:pointer;
padding:7px 10px;font:600 12.5px/1 var(--san);color:var(--ink2)}}
.per:hover{{border-color:var(--ink3)}}
.per:focus-visible{{outline:2px solid var(--ink3);outline-offset:2px}}
.per[aria-pressed=true]{{background:var(--ink);border-color:var(--ink);color:var(--paper)}}
.rango{{display:flex;flex-direction:column;gap:9px;margin-bottom:13px}}
.rango label{{font:600 12px/1 var(--san);color:var(--ink3);display:flex;
align-items:center;justify-content:space-between;gap:10px}}
.rango input{{font:500 12.5px/1 var(--san);color:var(--ink);background:var(--bg);
border:1px solid var(--rule);border-radius:5px;padding:7px 9px;color-scheme:light dark;
flex:1;min-width:0}}
.rango input:focus-visible{{outline:2px solid var(--ink3);outline-offset:1px}}
@media(max-width:560px){{
 .fbar{{gap:7px}}
 .dd{{position:static;flex:1}}
 .ddb{{width:100%%;justify-content:center;padding:10px 6px;gap:6px}}
 .ddb span:not(.ddn){{white-space:nowrap}}
 .pop{{left:0;right:0;width:auto;min-width:0;max-height:56vh;top:calc(100%% + 6px)}}
 .opt{{padding:11px 10px}}
}}
.inc{{border:1px solid var(--rule);border-radius:4px;background:var(--paper);
padding:23px 25px;margin:0 0 13px}}
.inc[data-oculto],.gl[data-oculto]{{display:none}}
.nivs{{display:flex;flex-wrap:wrap;gap:7px;margin:0 0 13px}}
.niv{{display:inline-flex;align-items:center;gap:5px;font:600 9.5px/1 var(--san);
 letter-spacing:.07em;text-transform:uppercase;padding:5px 8px;border-radius:3px;
 border:1px solid var(--nv);color:var(--nv);background:transparent}}
.niv i{{width:6px;height:6px;border-radius:50%;background:var(--nv);display:block;flex:none}}
.niv em{{font-style:normal;opacity:.72;font-weight:500;letter-spacing:.02em;
 text-transform:none}}
.cif{{display:flex;flex-wrap:wrap;gap:6px 20px;margin:0 0 15px;
 font:600 14px/1.4 var(--san);color:var(--ink2)}}
.cif b{{font-variant-numeric:tabular-nums;color:var(--ink)}}
.cif span{{font-weight:400;color:var(--ink3)}}
#tabla-inc{{max-width:none}}
.envol{{overflow-x:auto;-webkit-overflow-scrolling:touch;margin-top:8px}}
.tabi{{width:100%;border-collapse:collapse;table-layout:fixed;min-width:820px;
 font:400 13.5px/1.45 var(--san);text-align:left}}
.tabi col.c1{{width:20%}}.tabi col.c2{{width:19%}}.tabi col.c3{{width:20%}}
.tabi col.c4{{width:15%}}.tabi col.c5{{width:14%}}.tabi col.c6{{width:12%}}
.tabi th{{font:700 9px/1.2 var(--san);letter-spacing:.14em;text-transform:uppercase;
 color:var(--ink3);text-align:left;padding:0 14px 9px 0;border-bottom:1px solid var(--rule);
 white-space:nowrap}}
.tabi td{{padding:13px 14px 13px 0;border-bottom:1px solid var(--hair);vertical-align:top;
 text-align:left;hyphens:none}}
.tabi tr[data-oculto],.tabi tr.det[data-oculto]{{display:none}}
.tabi td.ent{{font:600 14.5px/1.35 var(--ser);color:var(--ink);width:24%;min-width:155px}}
.tabi .arch{{display:inline-block;margin-left:7px;padding:2px 5px;border-radius:2px;
 background:var(--hair);color:var(--ink3);font:600 9px/1.3 var(--san);
 letter-spacing:.1em;text-transform:uppercase;vertical-align:1px}}
.tabi td.ent em{{display:block;font:500 12px/1.4 var(--san);color:var(--ink3);
 font-style:normal;margin-top:3px}}
.tabi td.ci b{{display:block;font:600 13px/1.4 var(--san);color:var(--ink)}}
.tabi td.ci .nada,.tabi td.ci i,.tabi td.ci u{{font-family:var(--san)}}
.tabi td.ci i{{display:block;font:400 11.5px/1.4 var(--san);color:var(--ink3);
 font-style:normal;margin:1px 0 7px}}
.tabi td.ci .nada{{display:block;color:var(--ink3);margin-bottom:7px}}
.tabi td.ci u{{display:block;text-decoration:none;font:500 11.5px/1.4 var(--san);
 color:var(--hot);margin:-5px 0 7px}}
.tabi td.pt abbr{{border-bottom:1px dotted var(--ink3);text-decoration:none;
 cursor:help;font-variant-numeric:normal}}
.hst p.rec{{border-left-color:var(--ink3);color:var(--ink3);font-style:italic}}
.tabi td.cf span{{display:flex;align-items:flex-start;gap:6px;font:500 12px/1.45 var(--san);
 color:var(--ink2);margin-bottom:5px}}
.tabi td.cf i{{margin-top:5px}}
.tabi td.cf i{{width:7px;height:7px;border-radius:50%;background:var(--nv);flex:none}}
.tabi th:last-child,.tabi td:last-child{{padding-right:0}}
.tabi td.pt{{white-space:nowrap;color:var(--ink3);font-variant-numeric:tabular-nums}}
.tabi td.pt a{{display:block;margin-top:5px}}
.tabi td.ci .nada,.tabi td.ci i,.tabi td.ci u,.tabi td.cf span,.tabi td.ent em,.tabi td.pt,.tabi td.pt time,.tabi td.pt a,.tabi td.pt abbr{{font-size:13px;line-height:1.45}}
.tabi .mini{{display:inline-block;font:600 11.5px/1.35 var(--san);padding:3px 6px;
 border-radius:3px;border:1px solid var(--tg);color:var(--tg);margin:0 4px 4px 0;
 white-space:normal;max-width:100%}}
.tabi tr.det td{{padding-top:0;border-bottom:1px solid var(--hair)}}
.hst summary{{cursor:pointer;font:600 10.5px/1.3 var(--san);color:var(--es);
 letter-spacing:.09em;text-transform:uppercase;list-style:none;display:inline-block;
 padding:3px 0}}
.hst summary::-webkit-details-marker{{display:none}}
.hst summary::before{{content:"+";font-weight:700;margin-right:5px}}
.hst[open] summary::before{{content:"-"}}
.hst p{{margin:7px 0 0;font:400 13.5px/1.6 var(--san);color:var(--ink2);
 border-left:2px solid var(--es);padding-left:12px;max-width:62em;
 text-align:left;hyphens:none}}
.hst time{{font-weight:600;font-variant-numeric:tabular-nums;color:var(--ink);
 margin-right:5px}}
.act-l{{border-left:2px solid var(--es);padding-left:14px;margin:15px 0 0}}
.act-l p{{margin:0 0 8px;font:400 14.5px/1.55 var(--san);color:var(--ink2)}}
.act-l p:last-child{{margin-bottom:0}}
.act-l time{{font-weight:600;font-variant-numeric:tabular-nums;color:var(--ink)}}
.inc-h{{display:flex;flex-wrap:wrap;gap:7px;align-items:center;margin-bottom:12px}}
.tag{{font:700 9.5px/1 var(--san);letter-spacing:.09em;text-transform:uppercase;
padding:5px 9px;border-radius:2px;color:#fff}}
.tag.sec{{background:var(--tg)}}
.tag.tip{{background:none;border:1px solid var(--tg);color:var(--tg)}}
.inc h4{{font:600 20px/1.32 var(--ser);margin:0 0 5px;text-align:left;hyphens:none}}
.inc .meta{{font:500 12.5px/1.5 var(--san);color:var(--ink3);margin:0 0 14px}}
.inc .meta.crono{{font-size:12px;color:var(--ink3);margin:-10px 0 14px;
padding-left:11px;border-left:2px solid var(--hair)}}
.inc .meta b{{color:var(--ink2)}}
.inc dl{{margin:0}}
.inc dt{{font:700 9.5px/1 var(--san);letter-spacing:.15em;text-transform:uppercase;
color:var(--ink3);margin:14px 0 6px}}
.inc dd{{margin:0;font-size:16.5px}}
.inc .lec{{background:var(--es-t);border-radius:4px;padding:15px 17px;margin-top:15px}}
.inc .lec dt{{margin-top:0;color:var(--es)}}
.inc .hoy{{border-left:3px solid var(--es);padding:2px 0 2px 15px;margin:0 0 16px}}
.inc .hoy-t{{display:block;font:700 9.5px/1 var(--san);letter-spacing:.15em;text-transform:uppercase;
color:var(--es);margin:0 0 8px}}
.inc .hoy p{{margin:0;font-size:16.5px}}
.inc .est .lbl{{font-weight:600;color:var(--ink3)}}
.inc .est{{margin:-8px 0 14px;font:400 14.5px/1.55 var(--san);color:var(--ink2)}}
.inc .fte{{margin:6px 0 0;font:600 13px/1.3 var(--san)}}
.act-l details{{margin-top:8px}}
.act-l summary{{cursor:pointer;font:600 13px/1.4 var(--san);color:var(--es);margin:0 0 8px}}
.vacio{{padding:30px;text-align:center;font:400 17px/1.5 var(--ser);color:var(--ink3)}}




.gcat{{font:700 10.5px/1 var(--san);letter-spacing:.17em;text-transform:uppercase;
color:var(--ink3);margin:34px 0 14px;padding-bottom:9px;border-bottom:2px solid var(--ink)}}
.gcat:first-of-type{{margin-top:26px}}
.gl{{padding:15px 0;border-bottom:1px solid var(--hair)}}
.gl:last-child{{border:none}}
.gl-h{{display:flex;flex-wrap:wrap;align-items:baseline;gap:12px}}
.gl-s{{font:700 17px/1.2 var(--san);color:var(--ink);letter-spacing:-.01em;flex:none}}
.gl-e{{font:400 16.5px/1.4 var(--ser);color:var(--ink2)}}
.gl-t{{margin:10px 0 0;font:400 16px/1.6 var(--ser);color:var(--ink2)}}
/* ── mapa real ── */
.mapa-w{{display:grid;grid-template-columns:minmax(0,1.32fr) minmax(0,300px);gap:32px;
align-items:start;margin:22px 0 0;max-width:none}}
@media(max-width:860px){{.mapa-w{{grid-template-columns:1fr}}}}
.cab-n{{margin-top:20px}}
.euromapa{{width:100%;height:auto;display:block;overflow:visible}}
.euromapa .ctx{{fill:var(--hair);stroke:var(--rule);stroke-width:1;pointer-events:none}}
.euromapa path,.euromapa circle{{stroke-width:1.6;stroke-linejoin:round;cursor:pointer;
transition:filter .12s,stroke-width .12s;vector-effect:non-scaling-stroke}}
.euromapa .sol{{stroke:var(--paper);stroke-width:1.8}}
.ficha p b{{display:inline;font:inherit;font-weight:600;margin:0}}
.euromapa path:hover,.euromapa circle:hover,.euromapa .act{{stroke:var(--ink)!important;
stroke-width:2.6;filter:brightness(1.12)}}
.euromapa path:focus,.euromapa circle:focus{{outline:none;stroke:var(--ink)!important;stroke-width:3}}
.euromapa .ray{{fill-opacity:.34}}
.euromapa .mini{{stroke-width:2.4}}
.euromapa.fijo .act{{stroke-width:4}}.euromapa.fijo path:not(.act):hover,.euromapa.fijo circle:not(.act):hover{{filter:none;stroke-width:1.6}}
.suelta{{margin-top:12px;min-height:44px;padding:0;border:0;background:none;color:var(--ink);font:600 13px/1.3 var(--san);text-decoration:underline;cursor:pointer}}
.pie-m{{margin:12px 0 0;font:500 12px/1.5 var(--san);color:var(--ink3)}}
.ficha{{margin:22px 0 0;padding:17px 19px;border:1px solid var(--rule);border-radius:4px;
background:var(--paper);min-height:120px}}
.ficha-v{{font:400 15px/1.5 var(--ser);color:var(--ink3)}}
.ficha-h{{display:flex;gap:12px;align-items:flex-start;margin-bottom:11px}}
.ficha b{{display:block;font:600 17px/1.3 var(--ser);color:var(--ink);margin-bottom:6px}}
.ficha .st{{display:inline-block;font:700 9.5px/1.35 var(--san);letter-spacing:.07em;
text-transform:uppercase;padding:4px 8px;border-radius:2px;color:#fff}}
.ficha p{{margin:0;font:400 14.5px/1.55 var(--ser);color:var(--ink2);text-align:left;hyphens:none}}
.bnd{{width:26px;height:auto;border-radius:2px;display:block;
box-shadow:0 0 0 1px rgba(0,0,0,.13)}}
.bnd-g{{width:46px;height:auto;border-radius:3px;flex:none;
box-shadow:0 0 0 1px rgba(0,0,0,.15)}}
.lg{{cursor:default}}
@media print{{.euromapa path,.euromapa circle{{stroke:#333!important}}}}
/* ── mapa de la UE ── */
.norm-sel{{display:flex;flex-wrap:wrap;gap:7px;margin:22px 0 0}}
.norm{{background:var(--paper);border:1px solid var(--rule);border-radius:4px;cursor:pointer;
padding:11px 16px;font:600 13.5px/1.2 var(--san);color:var(--ink2);text-align:left}}
.norm:hover{{border-color:var(--ink3)}}
.norm[aria-pressed=true]{{background:var(--ink);border-color:var(--ink);color:var(--bg)}}
.norm small{{display:block;font:500 11px/1.3 var(--san);opacity:.7;margin-top:3px}}
.mapa-w{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,280px);gap:30px;
align-items:start;margin:24px 0 0;max-width:none}}
@media(max-width:820px){{.mapa-w{{grid-template-columns:1fr}}}}
.rej{{display:grid;grid-template-columns:repeat(7,1fr);gap:5px;max-width:430px}}
.cel{{aspect-ratio:1;border-radius:4px;display:flex;flex-direction:column;
align-items:center;justify-content:center;gap:1px;position:relative;cursor:default;
border:2px solid transparent}}
.cel.hueca{{background:none!important;border-style:dashed}}
.cel.rayada{{background-image:repeating-linear-gradient(45deg,rgba(0,0,0,.16) 0 3px,transparent 3px 7px)}}
.cel .cc{{font:700 12.5px/1 var(--san);letter-spacing:.02em}}
.cel .cg{{font:700 11px/1;opacity:.85}}
.cel.solido{{color:#fff}} .cel.solido .cg{{opacity:.95}}
.cel.hueco,.cel.rayado{{color:var(--ink)}}
.cel.vacia{{background:none;border:none}}
.cel.es-tag{{outline:2.5px solid var(--ink);outline-offset:2px}}
.cel:hover{{transform:scale(1.09);z-index:5;transition:transform .1s}}
.tip{{position:fixed;z-index:60;background:var(--ink);color:var(--bg);border-radius:5px;
padding:11px 14px;max-width:290px;font:400 13.5px/1.5 var(--san);pointer-events:none;
opacity:0;transition:opacity .12s;box-shadow:0 6px 22px rgba(0,0,0,.28)}}
.tip.on{{opacity:1}}
.tip b{{display:block;font:700 14px/1.3 var(--san);margin-bottom:5px}}
.tip .st{{display:inline-block;font:700 10.5px/1 var(--san);letter-spacing:.08em;
text-transform:uppercase;padding:4px 7px;border-radius:2px;margin-bottom:7px}}
.leyenda{{margin:0}}
.leyenda h4{{font:700 10px/1 var(--san);letter-spacing:.16em;text-transform:uppercase;
color:var(--ink3);margin:0 0 13px}}
.lg{{display:flex;align-items:center;gap:10px;padding:8px 0;border-bottom:1px solid var(--hair)}}
.lg:last-of-type{{border:none}}
.lg .sw{{width:26px;height:26px;border-radius:4px;flex:none;display:flex;align-items:center;
justify-content:center;font:700 12px/1;border:2px solid transparent}}
.lg .tx{{font:500 13.5px/1.35 var(--san);color:var(--ink2);flex:1}}
.lg .nu{{font:700 14px/1 var(--san);color:var(--ink);font-variant-numeric:tabular-nums}}
.lg .pc{{font:500 12px/1 var(--san);color:var(--ink3);display:block;margin-top:3px;
font-variant-numeric:tabular-nums}}
.barra{{display:flex;height:13px;border-radius:3px;overflow:hidden;margin:16px 0 0;gap:2px}}
.barra i{{display:block}}
.nota-n{{margin:20px 0 0;padding:15px 17px;border-radius:4px;background:var(--eu-t);
font:400 15px/1.55 var(--ser);color:var(--ink2)}}
.nota-n b{{color:var(--ink)}}
.tipo-b{{display:inline-block;font:700 9.5px/1 var(--san);letter-spacing:.1em;
text-transform:uppercase;padding:5px 9px;border-radius:2px;margin-bottom:11px;color:#fff}}
.tabla-v{{margin:26px 0 0}}
.tabla-v summary{{cursor:pointer;font:600 13.5px/1 var(--san);color:var(--ink3);padding:9px 0}}
.tabla-v summary:hover{{color:var(--ink)}}
.tabla-v td.p{{font:600 14px/1.4 var(--san);white-space:nowrap}}
@media print{{.norm-sel,.tip{{display:none!important}}.tabla-v[open] summary{{display:none}}}}
/* ── impresion ── */
@media print{{
 @page{{margin:16mm 14mm}}
 body{{background:#fff;color:#000;font-size:10.5pt;line-height:1.45}}
 nav,.busca,.filtros,.ancla,.stripe,.card .cm,.radar{{display:none!important}}
 section[hidden]{{display:block!important}}
 .masthead{{padding:0;text-align:left}}
 .masthead h1{{font-size:22pt}}
 main{{max-width:none;padding:0}}
 .col,footer{{max-width:none}}
 article,.inc,.bulo{{page-break-inside:avoid;border-bottom:1px solid #ccc}}
 h2.tit,h3.titular,.sec-h{{page-break-after:avoid}}
 .sec-h{{background:#000!important;color:#fff!important;-webkit-print-color-adjust:exact;
 print-color-adjust:exact}}
 .why,.read,.clave,.panel,.inc .lec{{background:#f4f4f4!important;border:1px solid #ddd;
 -webkit-print-color-adjust:exact;print-color-adjust:exact}}
 a{{text-decoration:none;color:#000}}
 .read a::after,.inc dd a::after{{content:" (" attr(href) ")";font-size:8pt;color:#555;
 word-break:break-all}}
 abbr[title]{{text-decoration:none}}
 .exp{{color:#555}}
}}
@media(max-width:640px){{
 body{{font-size:18px}}
 main{{padding:0 18px 80px}}
 .clave,.panel{{padding:22px 20px}}
 td.a{{display:none}}
 .entradilla{{font-size:19px}}
}}
"""

def render(eds, permalink=False):
    o = []; A = o.append
    A(f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">'
      f'<meta name="robots" content="noindex,nofollow">'
      f'<meta name="viewport" content="width=device-width,initial-scale=1">'
      f'{pwa.CABEZA}'
      f'<title>Briefing Ciber-GRC · España y UE · Ed. {NUM:03d}</title>'
      f'<link rel="preconnect" href="https://fonts.googleapis.com">'
      f'<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
      f'<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@'
      f'0,8..60,400;0,8..60,600;0,8..60,700;1,8..60,400;1,8..60,600&family=Inter:wght@500;600;700'
      f'&display=swap" rel="stylesheet">'
      f'<style>{CSS}{grafico.CSS if HAY_GRAF else ""}{utiles.CSS if UTIL else ""}</style></head><body><div class="stripe">')
    for k in SEC: A(f'<i style="background:var(--{k})"></i>')
    A(f'</div><header class="masthead">{pwa.LOGO}<h1>Briefing Ciber-GRC</h1>'
      f'<div class="mast-sub"><span>España y Unión Europea</span><span>·</span>'
      f'<span><b>Edición {NUM:03d}</b></span><span>·</span><span>{FECHA_TXT}</span></div>'
      f'</header><nav role="tablist"><div class="nav-in">')
    for i, (tid, lab, col) in enumerate(TABS):
        A(f'<button role="tab" aria-selected="{"true" if i==0 else "false"}" data-t="{tid}" '
          f'style="--tc:{col}">{icono(tid if tid in IC else "portada")}<span>{lab}</span></button>')
    A(f'<a class="ext" href="https://briefing-ciber-grc.pages.dev/vulnerabilidades" title="Se actualiza cada dia">'
      f'{icono("thr")}<span>Vulnerabilidades</span></a>')
    A('</div></nav>'
      '<div class="busca"><input type="search" id="q" placeholder="Buscar en esta edición, por ejemplo DORA, plazo, ransomware" '
      'aria-label="Buscar"><span class="res" id="res"></span></div><main>')

    # ── PORTADA ──
    A(f'<section id="t-portada"><div class="col">'
      f'<p class="ante">Lo más importante de la semana</p>'
      f'<ol class="tsum">')
    for _n, (_txt, _sec, _itit) in enumerate(TITULAR, 1):
        _sid = slug(_itit)
        A(f'<li><a href="#a-{_sid}" data-go="a-{_sid}">'
          f'<span class="tn" style="background:var(--{_sec})">{_n}</span>'
          f'<span class="tt">{_txt}</span>'
          f'<span class="ts" style="color:var(--{_sec})">{NOMBRES[_sec]}</span></a></li>')
    A(f'</ol>{utiles.barra(GUION) if UTIL else ""}'
      f'<p class="entradilla">{ENTRADA}</p>'
      f'<div class="firma"><span><b>Periodo</b> {PERIODO}</span>'
      f'<span><b>{TOTAL} asuntos</b></span><span><b>{VIVOS} plazos vivos</b></span>'
      f'<span>Verificado contra fuentes primarias</span></div>'
      f'<div class="clave"><span class="et">Lo único que hay que retener</span>'
      f'<p class="capitular">{marcar(CLAVE_1, set())}</p><p>{marcar(CLAVE_2, set())}</p></div></div>')
    A('<div class="grid">')
    for k in SEC:
        A(f'<a class="card" href="#{k}" data-go="{k}" style="background:var(--{k}-t)">'
          f'<span class="ci" style="color:var(--{k})">{icono(k)}{NOMBRES[k]}</span>'
          f'<span class="ct">{TITS[k]}</span>'
          f'<span class="cm">{counts[k]} asuntos</span></a>')
    prox = sorted([p for p in PLAZOS if iso(p[0])], key=lambda p: iso(p[0]))[:4]
    A('<div class="col radar"><span class="et" style="color:var(--hot)">Lo que vence antes</span>'
      '<div class="radar-g">')
    for f_, urg, q, a in prox:
        A(f'<div class="rad{" urg" if urg else ""}"><span class="cd" data-venc="{iso(f_)}">{f_}</span>'
          f'<span class="fq">{q}</span><span class="fh">{f_}</span></div>')
    A('</div></div></section>')

    # ── PLAZOS ──
    A(f'<section id="t-plazos" hidden><div class="col izq">'
      f'<p class="ante" style="color:var(--hot)">Calendario</p>'
      f'<h2 class="tit">Plazos vivos</h2>'
      f'<p class="entradilla"><b>{VIVOS} de {len(PLAZOS)}</b> están vivos y van resaltados: '
      f'son los que vencen antes. La cuenta atrás de cada uno se calcula al abrir la página.</p>'
      f'</div><div class="tabla">'
      f'<table><thead><tr><th>Fecha</th><th>Qué vence</th><th>A quién obliga</th></tr></thead><tbody>')
    for (f_, urg, q, a), _pc, (_bd, _ll) in zip(PLAZOS, PLAZOS_CLI, PLAZOS_LL):
        v = set()
        _cal = utiles.calendario(iso(f_), q) if UTIL and iso(f_) else ''
        _dc = utiles.perfiles(_pc, f_) if UTIL else ''
        A(f'<tr class="{"u" if urg else ""}"{_dc}><td class="f">{f_}'
          f'<span class="cd" data-venc="{iso(f_)}"></span>{_cal}</td>'
          f'<td>{utiles.plazo_pais(_bd) if _ll else ""}{marcar(q, v)}{utiles.plazo_claro(_ll)}</td><td class="a">{marcar(a, v)}</td></tr>')
    A('</tbody></table></div></section>')

    # ── SECCIONES ──
    for k in SEC:
        A(f'<section id="t-{k}" hidden><div class="sec-h" data-sec="{k}" style="background:var(--{k})">'
          f'{icono(k)}<h3>{SEC[k][3]}</h3><span>{counts[k]} {"asunto" if counts[k] == 1 else "asuntos"}</span></div><div class="col">')
        for _it in ITEMS:
            sec, marcas, urg, tit, cambio, porque, leer, aviso, extra = redaccion.partes(_it)
            if sec != k or extra.get("breve"): continue
            v = set()
            pri = f'<span class="pri" style="background:var(--{k})">Prioritario</span>' if urg else ''
            lk = leer.replace("@L", f"style=color:var(--{k})").replace("%%", "%")
            # Bloques nuevos, opcionales: antecedentes delante y acciones detras.
            viene = (extra.get("viene") or "").replace("@L", f"style=color:var(--{k})")
            hacer = (extra.get("hacer") or "").replace("@L", f"style=color:var(--{k})")
            ctx = " ".join([tit] + ([viene] if viene else []) + [cambio, porque]
                           + ([hacer] if hacer else []) + [lk, aviso or ""])
            sid = slug(tit)
            # Las siglas se despliegan en el orden en que se leen.
            h_viene = marcar(viene, v, contexto=ctx) if viene else ""
            h_cambio = marcar(cambio, v, contexto=ctx)
            h_porque = marcar(porque, v, contexto=ctx)
            h_hacer = marcar(hacer, v, contexto=ctx) if hacer else ""
            b_viene = (f'<h4 class="ladillo" style="color:var(--{k})">¿De dónde viene?</h4>'
                       f'<p class="ctx">{h_viene}</p>') if viene else ""
            b_hacer = (f'<h4 class="ladillo hacer-h" style="color:var(--{k})">¿Qué hago con esto?</h4>'
                       f'<p class="hacer">{h_hacer}</p>') if hacer else ""
            b_graf = grafico.render(extra["grafico"], k, sid) if extra.get("grafico") else ""
            b_ent = f'<div class="sumario">{marcar(extra["entrada"], v, contexto=ctx)}</div>' if extra.get("entrada") else ""
            b_ana = (f'<div class="analisis"><h4 class="ladillo">Análisis</h4><p>{marcar(extra["analisis"], v, contexto=ctx)}</p></div>'
                     if extra.get("analisis") else "")
            A(f'<article id="a-{sid}" data-sec="{k}"{utiles.perfiles(extra.get("cli"), sid) if UTIL else ""}>'
              f'<p class="ante" style="color:var(--{k})">{pri}{marcas}</p>'
              f'<div class="tit-w"><h3 class="titular">{tit}</h3>'
              f'<button class="ancla" data-a="a-{sid}" title="Copiar enlace a este asunto" '
              f'aria-label="Copiar enlace a este asunto">'
              f'<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" '
              f'stroke-linecap="round"><path d="M6.6 9.4a3 3 0 0 0 4.3 0l2.1-2.1a3 3 0 1 0-4.3-4.3l-1.2 1.2"/>'
              f'<path d="M9.4 6.6a3 3 0 0 0-4.3 0L3 8.7a3 3 0 1 0 4.3 4.3l1.2-1.2"/></svg></button></div>'
              f'{b_ent}{b_graf}{b_viene}'
              f'<h4 class="ladillo" style="color:var(--{k})">¿Qué ha cambiado?</h4>'
              f'<p>{h_cambio}</p>'
              f'<aside class="why" style="background:var(--{k}-t)">'
              f'<h4 class="ladillo" style="color:var(--{k})">¿Por qué te importa?</h4>'
              f'<p>{h_porque}</p></aside>'
              f'{b_hacer}{b_ana}'
              f'<div class="read"><h4 class="ladillo" style="color:var(--{k})">¿Dónde leerlo?</h4>'
              f'<p class="izq">{marcar(lk, v, contexto=ctx)}</p></div>')
            if aviso:
                A(f'<p class="warn" style="border-left-color:var(--{k})">{marcar(aviso, v, contexto=ctx)}</p>')
            A('</article>')
        _br = [redaccion.partes(i) for i in ITEMS if i[0] == k and redaccion.partes(i)[8].get("breve")]
        if _br:
            A(f'<h3 class="breves-h" style="color:var(--{k})">Breves</h3><div class="breves">')
            for _, marcas, _u, tit, _c, _p, leer, _a, extra in _br:
                v, sid = set(), slug(tit)
                lk = leer.replace("@L", f"style=color:var(--{k})").replace("%%", "%")
                A(f'<article id="a-{sid}" data-breve{utiles.perfiles(extra.get("cli"), sid) if UTIL else ""}>'
                  f'<p class="ante" style="color:var(--{k})">{marcas}</p><h4 class="breve-t">{tit}</h4>'
                  f'<div class="breve-p">{marcar(extra["entrada"], v, contexto=tit + extra["entrada"])}</div>'
                  f'<div class="breve-f">{lk}</div></article>')
            A('</div>')
        A('</div></section>')


    # ── INCIDENTES ──
    # Registro acumulado. La validacion de cada campo vive en incidentes.py y
    # aborta alli: aqui ya llegan datos buenos. Dos niveles de presentacion,
    # fichas desarrolladas y tabla larga, y los dos obedecen al mismo filtro.
    _MES = ("enero","febrero","marzo","abril","mayo","junio","julio","agosto",
            "septiembre","octubre","noviembre","diciembre")
    def fecha_es(iso):
        a, m, d = iso.split("-")
        return "%d de %s de %s" % (int(d), _MES[int(m) - 1], a)
    def fecha_corta(iso):
        a, m, d = iso.split("-")
        return "%s/%s/%s" % (d, m, a)
    # Una fecha deducida no se presenta como exacta. Si se calla, es un dato falso.
    def fecha_marca(r):
        f = fecha_corta(r["conf"])
        return ("<abbr title=\"Fecha deducida del texto de la edición en que se "
                "publicó, no capturada en su día\">hacia</abbr> " + f) if r["conf_aprox"] else f
    _confs = [r["conf"] for r in INCIDENTES]
    CMIN, CMAX = (min(_confs), max(_confs)) if _confs else ("", "")

    def datos(r):
        eds = sorted({r["ed"]} | {u["ed"] for u in r["act"]})
        return (f'data-inc data-id="{r["id"]}" data-sector="{r["sec"]}" '
                f'data-tipo="{",".join(r["tips"])}" ' 
                f'data-vec="{",".join(r["vec"])}" data-hecho="{r["hecho"]}" '
                f'data-ed="{",".join(str(e) for e in eds)}" '
                f'data-conf="{r["conf"]}"')

    def badges(r):
        hn, hc, _ = NIVELES_HECHO[r["hecho"]]
        cn, cc, _ = NIVELES_CAUSA[r["causa"]]
        return (f'<div class="nivs">'
                f'<span class="niv" style="--nv:{hc}"><i></i>Hecho <em>{hn}</em></span>'
                f'<span class="niv" style="--nv:{cc}"><i></i>Causa <em>{cn}</em></span>'
                f'</div>')

    def cifras(r):
        tr = []
        if r["cifra"].strip():
            tr.append(f'<span>Importe:</span> <b>{r["cifra"]}</b> '
                      f'<span>({ORIGENES[r["cifra_org"]]})</span>')
        if r["afec"].strip():
            tr.append(f'<span>Afectados:</span> <b>{r["afec"]}</b> '
                      f'<span>({ORIGENES[r["afec_org"]]})</span>')
        if not tr:
            return '<p class="cif"><span>Sin cifra publicada de importe ni de afectados.</span></p>'
        return '<p class="cif">' + '&nbsp;&nbsp;'.join(tr) + '</p>'

    A(f'<section id="t-incidentes" hidden><div class="col izq no-busca">'
      f'<p class="ante" style="color:#B71C1C">Casos reales</p>'
      f'<h2 class="tit">Registro de incidentes</h2>'
      f'<p class="entradilla">Registro <b>acumulado</b>: un caso entra cuando se conoce y '
      f'se <b>actualiza</b> después, en lugar de caducar. El filtro de fechas viene puesto en '
      f'esta edición; quítalo y tienes todo el histórico, incluidos los casos marcados '
      f'como <b>archivo</b>, que no llegaron a publicarse en ninguna edición. '
      f'<b>Nada se queda fuera por no estar confirmado oficialmente</b>: cada incidente declara '
      f'dos niveles, uno para <b>el hecho</b> y otro para <b>la causa</b>, que son preguntas '
      f'distintas. Las cifras llevan su propia procedencia. Lo comprobado y desmentido no está '
      f'aquí: está al final, en bulos.</p></div>'
      f'<div class="col filtros no-busca">'
      f'<div class="filtros-h"><span class="ft">Filtrar incidentes</span>'
      f'<span class="fr"><span id="cuenta" aria-live="polite"></span>'
      f'<button class="limpiar" id="limpiar" hidden>Limpiar</button></span></div>'
      f'<div class="fbar">'
      f'<div class="dd"><button class="ddb" id="b-sec" aria-expanded="false" aria-controls="p-sec">'
      f'{icono("f-sec")}<span>Sector</span><span class="ddn" id="n-sec" hidden></span>'
      f'{icono("chev")}</button>'
      f'<div class="pop" id="p-sec" role="group" aria-labelledby="b-sec" hidden>')
    for sk, (sn, sc) in SECTORES.items():
        n = sum(1 for r in INCIDENTES if r["sec"] == sk)
        if n: A(f'<button class="opt" data-f="sector" data-v="{sk}" aria-pressed="false" '
                f'style="--cc:{sc}"><span class="ok">{icono("check")}</span>'
                f'<span class="oi">{icono("s-" + sk)}</span>'
                f'<span class="on">{sn}</span><b>{n}</b></button>')
    A(f'</div></div>'
      f'{utiles.filtro_pais(INCIDENTES, icono("f-sec"), icono("chev"), icono("check")) if UTIL else ""}'
      f'<div class="dd"><button class="ddb" id="b-tip" aria-expanded="false" aria-controls="p-tip">'
      f'{icono("f-tip")}<span>Tipo</span><span class="ddn" id="n-tip" hidden></span>'
      f'{icono("chev")}</button>'
      f'<div class="pop" id="p-tip" role="group" aria-labelledby="b-tip" hidden>')
    for tk, (tn, tc) in TIPOS.items():
        n = sum(1 for r in INCIDENTES if tk in r["tips"])
        if n: A(f'<button class="opt" data-f="tipo" data-v="{tk}" aria-pressed="false" '
                f'style="--cc:{tc}"><span class="ok">{icono("check")}</span>'
                f'<span class="oi">{icono("t-" + tk)}</span>'
                f'<span class="on">{tn}</span><b>{n}</b></button>')
    # Vector o causa raiz: el filtro que convierte el registro en argumento de venta.
    A(f'</div></div>'
      f'<div class="dd"><button class="ddb" id="b-vec" aria-expanded="false" aria-controls="p-vec">'
      f'{icono("f-tip")}<span>Vector</span><span class="ddn" id="n-vec" hidden></span>'
      f'{icono("chev")}</button>'
      f'<div class="pop" id="p-vec" role="group" aria-labelledby="b-vec" hidden>')
    for vk, (vn, vc) in VECTORES.items():
        n = sum(1 for r in INCIDENTES if vk in r["vec"])
        if n: A(f'<button class="opt" data-f="vec" data-v="{vk}" aria-pressed="false" '
                f'style="--cc:{vc}"><span class="ok">{icono("check")}</span>'
                f'<span class="on">{vn}</span><b>{n}</b></button>')
    A(f'</div></div>'
      f'<div class="dd"><button class="ddb" id="b-niv" aria-expanded="false" aria-controls="p-niv">'
      f'{icono("f-sec")}<span>Confirmación</span><span class="ddn" id="n-niv" hidden></span>'
      f'{icono("chev")}</button>'
      f'<div class="pop" id="p-niv" role="group" aria-labelledby="b-niv" hidden>')
    for nk, (nn, nc, _d) in NIVELES_HECHO.items():
        n = sum(1 for r in INCIDENTES if r["hecho"] == nk)
        if n: A(f'<button class="opt" data-f="hecho" data-v="{nk}" aria-pressed="false" '
                f'style="--cc:{nc}"><span class="ok">{icono("check")}</span>'
                f'<span class="on">{nn}</span><b>{n}</b></button>')
    A(f'</div></div>'
      f'<div class="dd"><button class="ddb" id="b-fec" aria-expanded="false" aria-controls="p-fec">'
      f'{icono("f-fec")}<span>Fecha</span><span class="ddn" id="n-fec" hidden></span>'
      f'{icono("chev")}</button>'
      f'<div class="pop pop-f" id="p-fec" role="group" aria-labelledby="b-fec" hidden>'
      f'<span class="pl">Se conoció en</span>'
      f'<div class="pers" id="fp">'
      f'<button class="per" data-p="ed" aria-pressed="true">Esta edición</button>'
      f'<button class="per" data-p="30" aria-pressed="false">Últimos 30 días</button>'
      f'<button class="per" data-p="90" aria-pressed="false">Últimos 90 días</button>'
      f'<button class="per" data-p="all" aria-pressed="false">Todo el histórico</button></div>'
      f'<span class="pl">O un intervalo</span>'
      f'<div class="rango">'
      f'<label for="d1">Desde <input type="date" id="d1" min="{CMIN}" max="{CMAX}"></label>'
      f'<label for="d2">Hasta <input type="date" id="d2" min="{CMIN}" max="{CMAX}"></label>'
      f'</div></div></div>'
      f'</div></div>{utiles.calendario_inc(INCIDENTES, FECHA_ISO, SECTORES) if UTIL else ""}'
      f'{utiles.lista_hilos(INCIDENTES) if UTIL else ""}<div class="col" id="lista-inc">')
    # ── Registro aparte (07/12/2026, decision de David) ──────────────────
    # El HTML lleva inline solo los incidentes VIVOS de esta edicion. El resto
    # del registro se escribe en un fichero de datos aparte, que el navegador
    # pide solo cuando el lector quita el filtro de edicion o busca. El render
    # es EL MISMO para los dos sitios: se construye una vez y se reparte.
    def eds_de(r):
        return sorted({r["ed"]} | {u["ed"] for u in r["act"]})

    def vivo(r):
        return NUM in eds_de(r)

    def ficha_html(r, orden):
        B = []
        a = B.append
        sn, sc = SECTORES[r["sec"]]
        v = set()
        hoy = (r.get("hoy") or "").strip()
        ctx = " ".join(([hoy] if hoy else []) + [r["sabe"], r["quien"], r["obl"], r["lec"]])
        # «hoy» es el unico campo de un caso que se REESCRIBE: el resumen de donde
        # esta el caso ahora. Lo demas es la ficha tal como entro, y el historial.
        b_hoy = (f'<div class="hoy"><span class="hoy-t">¿Dónde está hoy?</span>'
                 f'<p>{marcar(hoy, v, contexto=ctx)}</p></div>') if hoy else ""
        b_est = ('<span class="lbl">Estado al entrar en el registro:</span> ' if hoy else "")
        a(f'<div class="inc" id="i-{r["id"]}" data-ord="{orden}" {datos(r)}>'
          f'<div class="inc-h"><span class="tag sec" style="--tg:{sc}">{sn}</span>')
        for t in r["tips"]:
            tn, tc = TIPOS[t]
            a(f'<span class="tag tip" style="--tg:{tc}">{tn}</span>')
        for vv in r["vec"]:
            vn, vc = VECTORES[vv]
            a(f'<span class="tag tip" style="--tg:{vc}">{vn}</span>')
        a(f'</div><h4>{r["ent"]}</h4>'
          f'<p class="meta"><b>{r["pais"]}</b> &nbsp;·&nbsp; se conoció el '
          f'<time datetime="{r["conf"]}">{fecha_es(r["conf"])}</time>'
          + (f' &nbsp;·&nbsp; <a href="caso-{r["id"]}.html">Hilo completo</a>' if UTIL and len(r["act"]) >= utiles.MIN_HILO else '') +
          f'</p>{b_hoy}'
          f'<p class="est">{b_est}{r["estado"]}</p>'
          f'<p class="meta crono">{r["fecha"]}</p>'
          + badges(r) + cifras(r) +
          f'<dl><dt>¿Qué se sabe?</dt><dd><p>{marcar(r["sabe"], v, contexto=ctx)}</p></dd>'
          f'<dt>¿Quién lo sostiene?</dt><dd><p>{marcar(r["quien"], v, contexto=ctx)}</p>'
          f'<p class="fte"><a href="{r["url"]}">Abrir la fuente</a></p></dd>'
          f'<dt>¿Qué obligaciones dispara?</dt><dd><p>{marcar(r["obl"], v, contexto=ctx)}</p></dd>'
          f'<div class="lec"><dt>¿Qué te llevas?</dt><dd><p>{marcar(r["lec"], v, contexto=ctx)}</p></dd></div>'
          f'</dl>')
        if r["act"]:
            # Lo de esta edicion va a la vista; lo anterior, plegado. Un caso con
            # quince actualizaciones era un muro que nadie leia en el movil.
            def _act(u):
                return (f'<p><time datetime="{u["fecha"]}">{fecha_es(u["fecha"])}</time>, '
                        f'edición {u["ed"]}: {u["nota"]}</p>')
            _nuevas = [u for u in r["act"] if u["ed"] == NUM] or r["act"][-1:]
            _viejas = [u for u in r["act"] if u not in _nuevas]
            a('<div class="act-l">')
            for u in _nuevas:
                a(_act(u))
            if _viejas:
                a(f'<details><summary>Historial del caso: {len(_viejas)} '
                  f'{"actualización anterior" if len(_viejas) == 1 else "actualizaciones anteriores"}'
                  f'</summary>')
                for u in _viejas:
                    a(_act(u))
                a('</details>')
            a('</div>')
        a('</div>')
        return "".join(B)

    ARCHIVO_AP.clear()   # lo que va al fichero de datos, en el orden del registro

    for i, r in enumerate(FICHAS):
        h = ficha_html(r, i)
        if vivo(r):
            A(h)
        else:
            ARCHIVO_AP.append({"id": r["id"], "donde": "ficha", "ord": i, "html": h})
    A('<p class="vacio" id="hidra-av" hidden>Cargando el resto del registro.</p>'
      '<p class="vacio" id="hidra-err" hidden>No se ha podido cargar el resto del '
      'registro. Lo que ves es solo esta edición, y el filtro de fechas no puede ir '
      'más atrás hasta que cargue. Recarga la página para volver a intentarlo.</p>'
      '<p class="vacio" id="vacio" hidden>Ningún incidente encaja con ese filtro.</p></div>')
    # Tabla larga: el resto del registro. Seis columnas, no diez: con diez no
    # cabe y el lector no lee lo que tiene que arrastrar. El historial va en su
    # propia fila, sincronizada con la de arriba por data-det.
    if TABLA:
        A(f'<div class="col" id="tabla-inc" style="margin-top:30px">'
          f'<span class="et" style="color:var(--ink3)">El resto del registro</span>'
          f'<div class="envol"><table class="tabi">'
          f'<colgroup><col class="c1"><col class="c2"><col class="c3">'
          f'<col class="c4"><col class="c5"><col class="c6"></colgroup>'
          f'<thead><tr><th>Entidad</th><th>Sector y tipo</th><th>Vector</th>'
          f'<th>Cifras</th><th>Confirmación</th><th>Se conoció</th></tr></thead><tbody>')
        def fila_html(r, orden):
            B = []
            a = B.append
            sn, sc = SECTORES[r["sec"]]
            hn, hc, _d = NIVELES_HECHO[r["hecho"]]
            cn, cc, _d = NIVELES_CAUSA[r["causa"]]
            tn = "".join(f'<span class="mini" style="--tg:{TIPOS[t][1]}">{TIPOS[t][0]}</span>'
                         for t in r["tips"])
            vn = "".join(f'<span class="mini" style="--tg:{VECTORES[x][1]}">{VECTORES[x][0]}</span>'
                         for x in r["vec"])
            pag = (f'<u>{r["cifra_pag"]} pagados tras reducciones</u>'
                   if r["cifra_pag"].strip() else "")
            ci = (f'<b>{r["cifra"]}</b><i>{ORIGENES[r["cifra_org"]]}</i>{pag}'
                  if r["cifra"].strip() else '<span class="nada">sin importe</span>')
            af = (f'<b>{r["afec"]}</b><i>{ORIGENES[r["afec_org"]]}</i>'
                  if r["afec"].strip() else '<span class="nada">sin recuento</span>')
            arch = ('<span class="arch">Archivo</span>' if r["ed"] == 0 else "")
            a(f'<tr data-ord="{orden}" {datos(r)}>'
              f'<td class="ent">{r["ent"]}<em>{r["pais"]}{arch}</em></td>'
              f'<td><span class="mini" style="--tg:{sc}">{sn}</span>{tn}</td>'
              f'<td>{vn}</td>'
              f'<td class="ci">{ci}{af}</td>'
              f'<td class="cf"><span><i style="--nv:{hc}"></i>Hecho: {hn}</span>'
              f'<span><i style="--nv:{cc}"></i>Causa: {cn}</span></td>'
              f'<td class="pt"><time datetime="{r["conf"]}">{fecha_marca(r)}</time>'
              f'<a href="{r["url"]}">Fuente</a></td></tr>')
            cuerpo = ""
            if r["ed"] == 0:
                cuerpo += ('<p class="rec">Entrada de archivo: este caso no se publicó en '
                           'ninguna edición del boletín. Se dio de alta el 3 de noviembre de '
                           '2026 al reconstruir el registro, con sus fuentes verificadas '
                           'entonces.</p>')
            if r["retro"]:
                cuerpo += ('<p class="rec">Ficha reconstruida el 3 de noviembre de 2026 a '
                           f'partir de la edición {r["ed"]:03d}, donde se publicó y se '
                           'verificó en su día. El vector de entrada y la fecha exacta no '
                           'se registraban entonces como campo propio.</p>')
            if r["sabe"].strip():
                cuerpo += f'<p><b>Qué se sabe.</b> {r["sabe"]}</p>'
            if r["quien"].strip():
                cuerpo += f'<p><b>Quién lo sostiene.</b> {r["quien"]}</p>'
            if r["obl"].strip():
                cuerpo += f'<p><b>Qué obligaciones dispara.</b> {r["obl"]}</p>'
            if r["lec"].strip():
                cuerpo += f'<p><b>Qué te llevas.</b> {r["lec"]}</p>'
            cuerpo += "".join(
                f'<p><time datetime="{u["fecha"]}">{fecha_corta(u["fecha"])}</time> '
                f'{u["nota"]}</p>' for u in r["act"])
            if cuerpo:
                n = len(r["act"])
                rot = "Ver el detalle" if not n else (
                    "Ver el detalle y 1 actualización" if n == 1
                    else f"Ver el detalle y {n} actualizaciones")
                a(f'<tr class="det" data-det="{r["id"]}"><td colspan="6">'
                  f'<details class="hst"><summary>{rot}</summary>{cuerpo}</details>'
                  f'</td></tr>')
            return "".join(B)

        for i, r in enumerate(TABLA):
            h = fila_html(r, i)
            if vivo(r):
                A(h)
            else:
                ARCHIVO_AP.append({"id": r["id"], "donde": "fila", "ord": i, "html": h})
        A('</tbody></table></div>'
          '<p class="vacio" id="vacio-t" hidden>Ninguna fila encaja con ese filtro.</p></div>')
    A(f'<p class="col no-busca" id="bulos-f" hidden>Los bulos de la semana no se reparten por filtros: están todos en <a href="#extra" onclick="go(\'extra\');scrollTo(0,0);return false">Correcciones</a>.</p>'
      f'<div class="col panel no-busca" id="bulos" style="background:var(--hair);margin-top:30px">'
      f'<span class="et" style="color:var(--ink3)">Bulos y trampas de fecha</span>'
      f'<p style="margin:0 0 15px;font-size:15px;color:var(--ink3)">Esto no es la papelera de '
      f'lo no confirmado, que ahora entra al registro con su etiqueta. Aquí solo lo que está '
      f'<b>comprobado y desmentido</b>, y lo que circula como actual sin serlo.</p>')
    for _i, (t, rz) in enumerate(BULOS):
        A(utiles.bulo_html(t, rz, BULOS_TIT[_i] if _i < len(BULOS_TIT) else ""))
    A(f'</div><div class="col" style="margin-top:22px"><details class="tabla-v" id="lagunas"><summary>Notas de método y lagunas de esta edición</summary><p class="warn">{LAGUNAS}</p></details></div></section>')


    # ── MAPA UE, geometria real ──
    import json as _j
    geo = _j.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "geo.json")))
    A('<section id="t-mapa" hidden><div class="col izq">'
      '<p class="ante" style="color:var(--eu)">Panorama europeo</p>'
      '<h2 class="tit">¿Dónde se aplica cada norma?</h2>'
      '<p class="entradilla">Estado de las cinco normas en los 27 Estados miembros. '
      '<b>Conviene no confundir directiva con reglamento</b>: NIS2 y CER hay que transponerlas, '
      'así que su estado varía de verdad. DORA, el Reglamento de IA y el CRA se aplican igual en '
      'los 27 desde su fecha, y lo que varía es si el país ha designado autoridades y aprobado '
      'su régimen sancionador.</p></div><div class="col norm-sel">')
    for i2, (nid, nom, ref, tipo, _, _) in enumerate(NORMAS):
        A(f'<button class="norm" data-n="{nid}" aria-pressed="{"true" if i2==0 else "false"}">'
          f'{nom}<small>{ref}</small></button>')
    A('</div><div class="col cab-n"><span class="tipo-b" id="tipoB"></span>'
      '<p id="explN" style="margin:0"></p><div class="llano" id="claroN" style="flex-basis:100%"></div></div>'
      f'<div class="col mapa-w"><div class="mapa-c">'
      f'<svg viewBox="0 0 {geo["w"]} {geo["h"]}" class="euromapa" role="img" '
      f'aria-label="Mapa de la Unión Europea por estado de la norma seleccionada">'
      f'<path class="ctx" d="{geo["ctx"]}" aria-hidden="true"/>')
    for cod, p in sorted(geo["p"].items()):
        A(f'<path id="p-{cod}" d="{p["d"]}" data-c="{cod}" tabindex="0" role="button" '
          f'aria-label="{PAIS[cod]}"><title>{PAIS[cod]}</title></path>')
    for cod, p in sorted(geo["p"].items()):
        if p.get("min"):
            A(f'<circle class="mini" id="m-{cod}" cx="{p["cx"]}" cy="{p["cy"]}" r="13" '
              f'data-c="{cod}" tabindex="0" role="button" aria-label="{PAIS[cod]}">'
              f'<title>{PAIS[cod]}</title></circle>')
    A('</svg><p class="pie-m">Pasa el ratón o navega con el tabulador; un clic deja el país fijo. '
      'Luxemburgo y Malta llevan marca circular por tamaño. '
      'Proyección oficial europea, ETRS89 / LAEA.</p></div>'
      '<div><div class="leyenda"><h4>Reparto</h4><div id="leg"></div>'
      '<div class="barra" id="bar"></div>'
      '<p style="margin:11px 0 0;font:500 12.5px/1.4 var(--san);color:var(--ink3)">'
      '27 Estados miembros</p></div>'
      '<div class="ficha" id="ficha"><div class="ficha-v">Pasa el ratón por un país '
      'para ver su situación. Haz clic para dejarlo fijo.</div></div></div></div>'
      '<p class="nota-n col" id="notaN"></p>'
      '<details class="tabla-v col"><summary>Ver los 27 en tabla</summary>'
      '<table><thead><tr><th></th><th>País</th><th>Estado</th><th>Detalle</th></tr></thead>'
      '<tbody id="tbody"></tbody></table></details>')
    A('<script>const GEO=' + _j.dumps({
        "est": {k: {"l": v[0], "c": v[1], "s": v[2], "r": v[3]} for k, v in EST.items()},
        "pais": PAIS,
        "norm": {n[0]: {"nom": n[1], "tipo": n[3], "expl": n[4], "nota": n[5], "claro": CLARO[n[0]], "et": ETIQ[n[0]]} for n in NORMAS},
        "dat": {n[0]: {c: list(MAPA[n[0]][c]) for c in PAIS} for n in NORMAS},
      }, ensure_ascii=False, separators=(",", ":")) + ';</script></section>')


    # ── GLOSARIO ──
    A('<section id="t-glosario" hidden><div class="col izq no-busca">'
      '<p class="ante" style="color:var(--fin)">Referencia</p>'
      '<h2 class="tit">Glosario de siglas</h2>'
      '<p class="entradilla">Todas las siglas que aparecen en el briefing, con lo que significan '
      'y, en las que lo merecen, qué son en realidad y por qué importan. '
      'El buscador de arriba también recorre esta pestaña.</p></div><div class="col">')
    ents = GLOS()
    for cat in GCATS:
        deste = [e for e in ents if e[2] == cat]
        if not deste: continue
        A(f'<h3 class="gcat">{cat}</h3>')
        for sig, exp, _, txt in deste:
            A(f'<div class="gl" id="g-{sig}"><div class="gl-h"><span class="gl-s">{sig}</span>'
              f'<span class="gl-e">{exp}</span></div>')
            if txt: A(f'<p class="gl-t">{txt}</p>')
            A('</div>')
    A('</div></section>')

    # ── CORRECCIONES ──
    A(f'<section id="t-extra" hidden><div class="col izq">'
      f'<p class="ante" style="color:var(--hot)">Verificación</p>'
      f'<h2 class="tit">¿Qué circula por ahí que es falso?</h2>'
      f'<p class="entradilla">Afirmaciones que conviene desmontar en cuanto aparezcan '
      f'en una reunión, y comprobaciones que permiten afirmar con seguridad que algo '
      f'no ha cambiado.</p></div>'
      f'<div class="col panel" style="background:var(--hot-t)">'
      f'<span class="et" style="color:var(--hot)">Correcciones</span>')
    for _i, (f_, t) in enumerate(BULOS):
        v = set()
        A(utiles.bulo_html(f_, t, BULOS_TIT[_i] if _i < len(BULOS_TIT) else "", lambda h: marcar(h, v)))
    if ERRATAS:
        A('</div><div class="col panel erratas"><span class="et">Fe de errores</span>'
          '<p class="er-i">Lo que publicamos mal y cómo es en realidad.</p>')
        for _fe, _ed, _mal, _bien in ERRATAS:
            A(f'<div class="er"><p class="er-f">{_fe} · edición {int(_ed):03d}</p>'
              f'<p><b>Decíamos</b> {marcar(_mal, set())}</p><p><b>Lo correcto</b> {marcar(_bien, set())}</p></div>')
    A(f'</div><div class="col panel sil" style="background:var(--fin-t)">'
      f'<span class="et" style="color:var(--fin)">Comprobado y sin novedad</span>')
    for b, t in SILENCIO:
        v = set()
        A(f'<p><b style="color:var(--ink)">{b}</b>: {marcar(t, v)}</p>')
    A('</div></section>')

    # ── ARCHIVO ──
    A(f'<section id="t-archivo" hidden><div class="col izq">'
      f'<p class="ante" style="color:var(--ink3)">Hemeroteca</p>'
      f'<h2 class="tit">Archivo de ediciones</h2>'
      f'<p class="entradilla">Cada lunes se publica una edición nueva y se conservan todas. '
      f'Ahora mismo hay {len(eds)} en el histórico.</p><div style="margin-top:28px">')
    for e in eds:
        act = ' style="background:var(--es-t);border-color:var(--es)"' if e["iso"] == FECHA_ISO else ""
        href = f'ed-{e["iso"]}.html'
        A(f'<a class="ed" href="{href}"{act}><span class="ed-n">Edición {e["n"]:03d}</span>'
          f'<span class="ed-f">{e["fecha"]}</span>'
          f'<span class="ed-t">{html.escape(e["titular"])}</span>'
          f'<span class="ed-m">{e["asuntos"]} asuntos · {e["plazos"]} plazos vivos · '
          f'{e["periodo"]}</span></a>')
    A('</div></div></section>')

    A('<footer><p><b>Método.</b> Fuentes primarias siempre que han sido accesibles: EUR-Lex, '
      'digital-strategy.ec.europa.eu, ENISA, Supervisión Bancaria del Banco Central Europeo, '
      'Junta Europea de Riesgo Sistémico, EBA, ESMA, EIOPA, Comité Europeo de Protección de Datos, '
      'ccn.cni.es, BOE, Congreso de los Diputados, iso.org y csrc.nist.gov. Cada incidente lleva '
      'escrito quién confirma el hecho y quién confirma la causa, también cuando solo lo dice el atacante. '
      'Cada plazo se ha reverificado de forma independiente contra su fuente primaria.</p>'
      f'<p><b>Próxima edición</b> {PROXIMA}.</p>{utiles.NOTA_MEDIR if UTIL else ""}</footer></main>'
      '<script>'
      'const tabs=[...document.querySelectorAll("nav button")];'
      'function go(id){let art=null,hash=id;'
      'if(id&&(id.indexOf("a-")===0||id.indexOf("i-")===0)){const esInc=id.indexOf("i-")===0;'
      'art=document.getElementById(id);'
      'if(art&&!(esInc&&art.hasAttribute("data-oculto"))){const sc=art.closest("main>section");if(sc)id=sc.id.slice(2);}'
      'else{art=null;hash=id=esInc?"incidentes":"portada"}}'
      'tabs.forEach(b=>b.setAttribute("aria-selected",b.dataset.t===id));'
      'document.querySelectorAll("main>section").forEach(s=>s.hidden=(s.id!=="t-"+id));'
      'if(location.hash.slice(1)!==hash)history.replaceState(null,"","#"+hash);'
      'const n=document.querySelector("nav button[aria-selected=true]");'
      'if(n)n.scrollIntoView({block:"nearest",inline:"center"});'
      'if(art){art.scrollIntoView({block:"start",behavior:"instant"});'
      'art.classList.add("resalta");setTimeout(()=>art.classList.remove("resalta"),2000);}'
      'else window.scrollTo(0,0);}'
      'tabs.forEach(b=>b.onclick=()=>go(b.dataset.t));'
      'document.querySelectorAll("[data-go]").forEach(a=>a.onclick=e=>{e.preventDefault();go(a.dataset.go)});'
      'const hoy=new Date();hoy.setHours(0,0,0,0);'
      'document.querySelectorAll("[data-venc]").forEach(e=>{'
      'const d=Math.round((new Date(e.dataset.venc+"T00:00:00")-hoy)/864e5);'
      'e.textContent=d<0?"vencido":d===0?"vence hoy":d===1?"vence mañana":"faltan "+d+" días";'
      'if(d<=15)e.classList.add("urg");else if(d<=35)e.classList.add("pron");});'
      'document.querySelectorAll(".ancla").forEach(b=>b.onclick=()=>{'
      'const u=location.origin+location.pathname+"#"+b.dataset.a;'
      'navigator.clipboard.writeText(u).then(()=>{b.classList.add("ok");'
      'setTimeout(()=>b.classList.remove("ok"),1400);});});'
      f'const IED="{FECHA_ISO}";'
      'const _dsum=(iso,n)=>{const p=iso.split("-");'
      'const x=new Date(Date.UTC(+p[0],+p[1]-1,+p[2]));x.setUTCDate(x.getUTCDate()+n);'
      'return x.toISOString().slice(0,10);};'
      'const selS=new Set(),selT=new Set(),selV=new Set(),selN=new Set(),selP=new Set(),PAI={};try{JSON.parse(document.getElementById("ci-j").textContent).inc.forEach(x=>PAI[x[1]]=x[8].split(","));}catch(e){}'
      'let fD1="",fD2="",fEd=false;'
      f'const NUM="{NUM}";'
      # Registro aparte: el HTML trae solo los vivos de esta edicion y el resto
      # llega de un fichero de datos, pedido solo cuando hace falta.
      f'const ARCH="registro-{NUM:03d}.json";const TOT_INC={len(INCIDENTES)};'
      'let hidratado=false,hidratando=null;'
      'function _ins(html,ficha,ord){'
      'const t=document.createElement("template");'
      't.innerHTML=ficha?html:"<table><tbody>"+html+"</tbody></table>";'
      'const nodos=ficha?[...t.content.children]'
      ':[...t.content.querySelector("tbody").children];'
      'if(ficha){const c=document.getElementById("lista-inc");'
      'const ref=[...c.querySelectorAll(":scope > .inc")]'
      '.find(x=>+x.dataset.ord>ord)||document.getElementById("hidra-av");'
      'nodos.forEach(n=>c.insertBefore(n,ref));return;}'
      'const tb=document.querySelector("#tabla-inc tbody");if(!tb)return;'
      'const ref=[...tb.querySelectorAll("tr[data-inc]")]'
      '.find(x=>+x.dataset.ord>ord)||null;'
      'nodos.forEach(n=>tb.insertBefore(n,ref));}'
      'function hidrata(){'
      'if(hidratado)return Promise.resolve(true);'
      'if(hidratando)return hidratando;'
      'const av=document.getElementById("hidra-av"),er=document.getElementById("hidra-err");'
      'if(er)er.hidden=true;if(av)av.hidden=false;'
      'hidratando=fetch(ARCH).then(r=>{if(!r.ok)throw 0;return r.json();}).then(j=>{'
      'j.forEach(x=>_ins(x.html,x.donde==="ficha",x.ord));'
      'hidratado=true;if(av)av.hidden=true;refrescaPiezas();filtra();return true;})'
      '.catch(()=>{hidratando=null;if(av)av.hidden=true;if(er)er.hidden=false;'
      'return false;});'
      'return hidratando;}'
      'const SETS={sector:selS,tipo:selT,vec:selV,hecho:selN,pais:selP};'
      'const inD1=document.getElementById("d1"),inD2=document.getElementById("d2");'
      'function casa(c){const cf=c.dataset.conf||"";'
      'if(fEd&&!(c.dataset.ed||"").split(",").includes(NUM))return false;'
      'return (!selS.size||selS.has(c.dataset.sector))'
      '&&(!selT.size||(c.dataset.tipo||"").split(",").some(t=>selT.has(t)))'
      '&&(!selV.size||(c.dataset.vec||"").split(",").some(t=>selV.has(t)))'
      '&&(!selN.size||selN.has(c.dataset.hecho))&&(!selP.size||(PAI[c.dataset.id]||[]).some(k=>selP.has(k)))'
      '&&(!fD1||(cf&&cf>=fD1))&&(!fD2||(cf&&cf<=fD2));}'
      # Fichas y filas de la tabla obedecen al mismo filtro: si no, el contador
      # miente y el lector cree que un incidente no esta.
      'function filtra(){let n=0,tot=0,nf=0,nt=0;'
      'document.querySelectorAll("[data-inc]").forEach(c=>{tot++;const ok=casa(c);'
      'ok?c.removeAttribute("data-oculto"):c.setAttribute("data-oculto","");'
      'if(ok){n++;if(c.tagName==="TR")nt++;else nf++;}});''document.querySelectorAll("tr.det").forEach(d=>{''const p=document.querySelector(\'tr[data-inc][data-id="\'+d.dataset.det+\'"]\');''const oc=p?p.hasAttribute("data-oculto"):true;''oc?d.setAttribute("data-oculto",""):d.removeAttribute("data-oculto");});'
      'const v=document.getElementById("vacio");if(v)v.hidden=nf>0;'
      'const vt=document.getElementById("vacio-t");if(vt)vt.hidden=nt>0;'
      'const tb=document.getElementById("tabla-inc");'
      'if(tb){const t=tb.querySelector("table");if(t)t.hidden=nt===0;}'
      'const cu=document.getElementById("cuenta");'
      'if(cu)cu.innerHTML=n===TOT_INC?"<b>"+TOT_INC+"</b> incidentes"'
      ':"<b>"+n+"</b> de "+TOT_INC;'
      'const bu=document.getElementById("bulos"),bf=document.getElementById("bulos-f");'
      'if(bu){bu.hidden=!!(selS.size||selP.size||selT.size||selV.size||selN.size||fD1||fD2);if(bf)bf.hidden=!bu.hidden;}'
      'const lp=document.getElementById("limpiar");'
      'if(lp)lp.hidden=!(selS.size||selP.size||selT.size||selV.size||selN.size||fD1||fD2||fEd);'
      'if(typeof pintaDD==="function")pintaDD();}'
      'function pintaDD(){const g=[["n-sec","b-sec",selS.size],["n-pai","b-pai",selP.size],["n-tip","b-tip",selT.size],'
      '["n-vec","b-vec",selV.size],["n-niv","b-niv",selN.size],'
      '["n-fec","b-fec",(fD1||fD2||fEd)?1:0]];'
      'g.forEach(([ni,bi,n])=>{const e=document.getElementById(ni),b=document.getElementById(bi);'
      'if(e){e.textContent=n;e.hidden=!n;}if(b)b.classList.toggle("act",!!n);});}'
      'function cierraDD(menos){document.querySelectorAll(".dd").forEach(d=>{'
      'const b=d.querySelector(".ddb"),p=d.querySelector(".pop");'
      'if(d!==menos){b.setAttribute("aria-expanded","false");p.hidden=true;}});}'
      'document.querySelectorAll(".dd").forEach(d=>{'
      'const b=d.querySelector(".ddb"),p=d.querySelector(".pop");'
      'b.onclick=e=>{e.stopPropagation();const ab=b.getAttribute("aria-expanded")==="true";'
      'cierraDD(d);b.setAttribute("aria-expanded",ab?"false":"true");p.hidden=ab;};'
      'p.onclick=e=>e.stopPropagation();});'
      'document.addEventListener("click",()=>cierraDD(null));'
      'document.addEventListener("keydown",e=>{if(e.key==="Escape")cierraDD(null);});'
      'document.querySelectorAll(".opt").forEach(c=>c.onclick=()=>{'
      'const st=SETS[c.dataset.f],vv=c.dataset.v;if(!st)return;'
      'if(st.has(vv)){st.delete(vv);c.setAttribute("aria-pressed","false");}'
      'else{st.add(vv);c.setAttribute("aria-pressed","true");}filtra();});'
      'function marcaPer(p){document.querySelectorAll("#fp .per")'
      '.forEach(b=>b.setAttribute("aria-pressed",b.dataset.p===p));}'
      'function ponPer(p){fEd=(p==="ed");'
      'if(p==="all"||p==="ed"){fD1="";fD2="";}'
      'else{fD1=_dsum(IED,-parseInt(p));fD2=IED;}'
      'if(inD1)inD1.value=fD1;if(inD2)inD2.value=fD2;marcaPer(p);filtra();'
      'if(p!=="ed")hidrata().then(()=>filtra());}'
      'document.querySelectorAll("#fp .per").forEach(b=>b.onclick=()=>ponPer(b.dataset.p));'
      'if(inD1)inD1.onchange=()=>{fEd=false;fD1=inD1.value;marcaPer(fD1||fD2?"":"all");'
      'filtra();hidrata().then(()=>filtra());};'
      'if(inD2)inD2.onchange=()=>{fEd=false;fD2=inD2.value;marcaPer(fD1||fD2?"":"all");'
      'filtra();hidrata().then(()=>filtra());};'
      'const lpB=document.getElementById("limpiar");'
      'if(lpB)lpB.onclick=()=>{selS.clear();selP.clear();selT.clear();selV.clear();selN.clear();'
      'document.querySelectorAll(".opt").forEach(c=>c.setAttribute("aria-pressed","false"));'
      'cierraDD(null);ponPer("all");};'
      # El registro es acumulado, asi que por defecto se abre en esta edicion.
      # Quitar el filtro da el historico completo.
      'ponPer("ed");'
      'const q=document.getElementById("q"),res=document.getElementById("res");'
      'let piezas=[];'
      'function refrescaPiezas(){piezas=[...document.querySelectorAll('
      '"article[data-sec], .inc, .gl, tr[data-inc]")];}'
      'refrescaPiezas();'
      'q.addEventListener("input",()=>{const t=q.value.trim().toLowerCase();'
      'if(!t){document.body.classList.remove("buscando");res.textContent="";'
      'piezas.forEach(p=>p.removeAttribute("data-oculto"));'
      'document.querySelectorAll(".sec-h").forEach(h=>h.removeAttribute("data-oculto"));'
      'filtra();go(location.hash.slice(1)||"portada");return;}'
      'if(!hidratado)hidrata().then(ok=>{if(ok&&q.value.trim())'
      'q.dispatchEvent(new Event("input"));});'
      'document.body.classList.add("buscando");'
      'document.querySelectorAll("main>section").forEach(s=>s.hidden=(s.id==="t-portada"||s.id==="t-archivo"));'
      'let n=0;piezas.forEach(p=>{const ok=p.textContent.toLowerCase().includes(t);'
      'ok?p.removeAttribute("data-oculto"):p.setAttribute("data-oculto","");if(ok)n++;});'
      'document.querySelectorAll("main>section").forEach(s=>{const h=s.querySelector(".sec-h");'
      'if(h){const vis=[...s.querySelectorAll("article")].some(a=>!a.hasAttribute("data-oculto"));'
      'vis?h.removeAttribute("data-oculto"):h.setAttribute("data-oculto","");}'
      'const alguno=s.querySelector("article:not([data-oculto]), .inc:not([data-oculto]), .gl:not([data-oculto]), tr[data-inc]:not([data-oculto])");'
      'if(!alguno&&s.id!=="t-portada")s.hidden=true;});'
      'res.textContent=n===0?"sin resultados":n===1?"1 resultado":n+" resultados";});'
      'q.addEventListener("keydown",e=>{if(e.key==="Escape"){q.value="";q.dispatchEvent(new Event("input"));}});'
      'const F=c=>"https://flagcdn.com/"+c.toLowerCase()+".svg";'
      'const pts=t=>{const f=t.split(/<br>(?=<[bi]>)/);if(f.length<3||f.some(x=>x.length>900)||!f.slice(0,2).every(x=>/^<b>/.test(x)))return t;const M=s=>s.charAt(0).toUpperCase()+s.slice(1);return "<ul class=bul>"+f.map(x=>{const m=x.match(/^<b>([^<]+?):<\\/b> *([^]+)$/);return m?"<li class=td><span class=pt>"+m[1]+"</span><span class=pd>"+M(m[2])+"</span></li>":"<li>"+x+"</li>";}).join("")+"</ul>";};let normaAct="nis2";const eti=(n,k)=>Object.assign({},GEO.est[k],{l:GEO.norm[n].et[k]||GEO.est[k].l});'
      'function pinta(n){normaAct=n;const N=GEO.norm[n],D=GEO.dat[n];'
      'document.getElementById("tipoB").textContent=N.tipo;'
      'document.getElementById("tipoB").style.background=N.tipo==="directiva"?"#6A1B9A":"#1565C0";'
      'document.getElementById("explN").innerHTML=N.expl;document.getElementById("claroN").innerHTML="<b>En claro:</b> "+N.claro;'
      '{const x=document.getElementById("notaN"),y=x.nextElementSibling;x.classList.remove("con-bul","abierto","corto");if(y&&y.matches("button.mas"))y.remove();}document.getElementById("notaN").innerHTML=(pts(N.nota)===N.nota?"<b>Lo que hay detrás.</b> ":"<span class=bul-t>Lo que hay detrás</span>")+pts(N.nota);'
      'const cont={};'
      'for(const c in D){const e=D[c][0];cont[e]=(cont[e]||0)+1;'
      'const E=GEO.est[e];["p-","m-"].forEach(pre=>{const el=document.getElementById(pre+c);'
      'if(!el)return;el.setAttribute("fill",E.r==="hueco"?"transparent":E.c);'
      'el.setAttribute("stroke",E.c);el.classList.toggle("ray",E.r==="rayado");el.classList.toggle("sol",E.r==="solido");});}'
      'const orden=["completa","parcial","ninguna","tjue","desc"];'
      'document.getElementById("leg").innerHTML=orden.filter(k=>cont[k]).map(k=>{'
      'const E=eti(n,k);const sw=E.r==="solido"?"background:"+E.c+";color:#fff"'
      ':"border-color:"+E.c+";color:"+E.c;'
      'return "<div class=lg data-f=\'"+k+"\'><span class=sw style=\'"+sw+"\'>"+E.s'
      '+"</span><span class=tx>"+E.l+"</span><span class=nu>"+cont[k]'
      '+"<span class=pc>"+Math.round(cont[k]*100/27)+" %</span></span></div>";}).join("");'
      'document.getElementById("bar").innerHTML=orden.filter(k=>cont[k]).map(k=>'
      '"<i style=\'background:"+GEO.est[k].c+";flex:"+cont[k]+"\'></i>").join("");'
      'const cods=Object.keys(GEO.pais).sort((a,b)=>GEO.pais[a].localeCompare(GEO.pais[b],"es"));'
      'document.getElementById("tbody").innerHTML=cods.map(c=>{const E=eti(n,D[c][0]);'
      'return "<tr><td><img class=bnd src=\'"+F(c)+"\' alt=\'\' loading=lazy onerror=this.remove()></td>"'
      '+"<td class=p>"+GEO.pais[c]+"</td><td class=p style=\'color:"+E.c+"\'>"+E.s+" "+E.l'
      '+"</td><td style=font-size:15px>"+D[c][1]+"</td></tr>";}).join("");}'
      'function ficha(c){const D=GEO.dat[normaAct][c],E=eti(normaAct,D[0]);'
      'document.getElementById("ficha").innerHTML="<div class=ficha-h><img class=bnd-g src=\'"'
      '+F(c)+"\' alt=\'\' onerror=this.remove()><div><b>"+GEO.pais[c]+"</b><span class=st style=\'background:"'
      '+E.c+"\'>"+E.s+" "+E.l+"</span></div></div><p>"+pts(D[1])+"</p>";}'
      'let cVis="",cFij="";const fEl=document.getElementById("ficha"),mEl=document.querySelector(".euromapa");'
      'function muestra(c){cVis=c;ficha(c);document.querySelectorAll(".act").forEach(x=>x.classList.remove("act"));'
      'document.querySelectorAll("#p-"+c+",#m-"+c).forEach(x=>x.classList.add("act"));'
      'mEl.classList.toggle("fijo",!!cFij);'
      'if(cFij){const b=document.createElement("button");b.type="button";b.className="suelta";'
      'b.textContent="País fijado. Soltar";b.onclick=()=>suelta();fEl.appendChild(b);}}'
      'function suelta(){if(!cFij)return;cFij="";muestra(cVis);}'
      'document.querySelectorAll("[data-c]").forEach(el=>{const c=el.dataset.c;'
      'if(!GEO.pais[c])return;'
      'const on=()=>{if(!cFij)muestra(c);};'
      'const fija=e=>{e.stopPropagation();if(cFij===c)suelta();else{cFij=c;muestra(c);}};'
      'el.addEventListener("mouseenter",on);el.addEventListener("focus",on);'
      'el.addEventListener("click",fija);'
      'el.addEventListener("keydown",e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();fija(e);}});});'
      'mEl.addEventListener("click",suelta);'
      'addEventListener("keydown",e=>{if(e.key==="Escape")suelta();});'
      'document.querySelectorAll(".norm").forEach(b=>b.onclick=()=>{'
      'document.querySelectorAll(".norm").forEach(o=>o.setAttribute("aria-pressed",o===b));'
      'pinta(b.dataset.n);if(cVis)muestra(cVis);});'
      'pinta("nis2");'
      'go(location.hash.slice(1)||"portada");'
      'addEventListener("hashchange",()=>{if(!q.value)go(location.hash.slice(1)||"portada")});'
      '</script>' + (f'<script>{grafico.JS}</script>' if HAY_GRAF else '')
      + (f'<script>{utiles.JS}</script>{utiles.medir(NUM)}' if UTIL else '') + utiles.hemeroteca(FECHA_ISO)
      + (f'<style id="ancho">{utiles.ANCHO}{utiles.CAL_CSS}</style><script id="ci-js">{utiles.CAL_JS}</script>{utiles.NUEVA}{articulos.bloque()}{cuenta.bloque()}{utiles.PERIODICO if NUM >= 20 else ""}' if UTIL else '') + '</body></html>')
    return "".join(o)

ARCHIVO_AP = []

RAIZ = os.environ.get("SALIDA", "/mnt/user-data/outputs/site")
os.makedirs(RAIZ, exist_ok=True)
MAN = f"{RAIZ}/ediciones.json"
eds = json.load(open(MAN, encoding="utf-8")) if os.path.exists(MAN) else []
eds = [e for e in eds if e["iso"] != FECHA_ISO]
eds.insert(0, {"n": NUM, "iso": FECHA_ISO, "fecha": FECHA_TXT, "titular": TITULAR_TXT,
               "entrada": ENTRADA, "periodo": PERIODO,
               "asuntos": TOTAL, "plazos": VIVOS})
eds.sort(key=lambda x: x["iso"], reverse=True)
json.dump(eds, open(MAN, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def enlaces(h):
    return re.sub(r'<a href="(https?://[^"]+)"',
                  r'<a href="\1" target="_blank" rel="noopener noreferrer"', h)

pag = render(eds)
pag = enlaces(pag)
assert not re.search(r"[–—]", pag), "guion largo"

# El resto del registro va aparte, con el mismo tratamiento de enlaces y la
# misma prohibicion de guiones. Un fichero por edicion, para que una edicion
# antigua no se hidrate nunca con incidentes posteriores a ella.
ARCH = f"{RAIZ}/registro-{NUM:03d}.json"
_ap = [{"id": x["id"], "donde": x["donde"], "ord": x["ord"],
        "html": enlaces(x["html"])} for x in ARCHIVO_AP]
for x in _ap:
    assert not re.search(r"[–—]", x["html"]), "guion largo en " + x["id"]
json.dump(_ap, open(ARCH, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

_dentro = pag.count('data-inc data-id="')   # el patron exacto de datos(), no la cadena del JS
assert _dentro + len(_ap) == len(INCIDENTES), (
    "el reparto no cuadra: %d inline + %d aparte != %d en el registro"
    % (_dentro, len(_ap), len(INCIDENTES)))

if UTIL:
    def _fes(x):
        y, m, d = x.split("-")
        return "%d de %s de %s" % (int(d), ("enero febrero marzo abril mayo junio julio agosto septiembre "
                                             "octubre noviembre diciembre").split()[int(m) - 1], y)
    _raiz = (re.findall(r":root\{[^}]*\}", CSS)[:1]
             + re.findall(r"@media\(prefers-color-scheme:dark\)\{:root\{[^}]*\}", CSS)[:1])
    _raiz = "".join(x + ("}" if x.startswith("@") else "") for x in _raiz)
    _hil = utiles.con_hilo(INCIDENTES)
    for _r in _hil:
        _pg = enlaces(utiles.pagina(_r, eds, _raiz, _fes, marcar))
        assert not re.search(r"[–—]", _pg), "guion largo en el hilo de " + _r["id"]
        open(f"{RAIZ}/caso-{_r['id']}.html", "w", encoding="utf-8").write(_pg)
    _pg = enlaces(utiles.hilo_transposicion(_raiz, _fes))
    assert not re.search(r"[–—]", _pg), "guion largo en hilo-transposicion"
    open(f"{RAIZ}/hilo-transposicion.html", "w", encoding="utf-8").write(_pg)
    print(f"hilos: {len(_hil)} páginas caso-*.html, que van en el commit")
open(f"{RAIZ}/index.html", "w", encoding="utf-8").write(pag)
open(f"{RAIZ}/ed-{FECHA_ISO}.html", "w", encoding="utf-8").write(pag)
open(f"{RAIZ}/robots.txt", "w", encoding="utf-8").write("User-agent: *\nDisallow: /\n")
print(f"web: {len(pag)/1024:.1f} KB | {TOTAL} asuntos | siglas desplegadas: {pag.count('<abbr')}")
print(f"registro: {_dentro} incidentes inline + {len(_ap)} aparte = {len(INCIDENTES)} "
      f"| {os.path.basename(ARCH)}: {os.path.getsize(ARCH)/1024:.1f} KB")
print(f"iconos: {pag.count('<svg')} | justificado: {'text-align:justify' in pag}")
print(redaccion.informe(NUM, _RED_ERR, _RED_AVI))
if UTIL and not GUION.strip():
    print("AVISO: falta GUION en contenido.py, el resumen en audio no sale.")
if _contexto is not None:
    for _l in _contexto.avisos(FECHA_ISO):
        print(_l)
