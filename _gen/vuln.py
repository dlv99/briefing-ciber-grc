#!/usr/bin/env python3
"""Generador de la pagina diaria de vulnerabilidades criticas.

Hermano pequeno de web.py: mismo sistema visual (Source Serif 4 + Inter, paleta
del briefing, prosa justificada con particion de palabras), pero con cadencia
diaria en vez de semanal.

    python3 _gen/vuln.py _gen/vuln-datos/AAAA-MM-DD.json

Escribe, en la raiz del repositorio:
    vulnerabilidades.html   la edicion del dia (la que enlaza el correo)
    vul-AAAA-MM-DD.html     permalink de esa edicion
    vulnerabilidades.json   manifiesto del historico, para reconstruir el archivo

No toca nada del semanal. El build de Cloudflare Pages copia *.html y *.json de
la raiz, asi que estos tres ficheros se publican solos y _gen/ se queda fuera.
"""
import json, sys, html, pathlib, datetime
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pwa  # aplicacion instalable en el movil

RAIZ = pathlib.Path(__file__).resolve().parent.parent

# ── paleta, la misma del briefing semanal ──────────────────────────────────
HOT = "#C62828"          # rojo de seccion Espana, aqui "actua hoy"
AMB = "#E65100"          # naranja de IA y datos, aqui "esta semana"
VER = "#00796B"          # verde financiero, aqui "sin explotacion nueva"
GRI = "#5a6570"
STRIPE = ["#C62828", "#1565C0", "#00796B", "#6A1B9A", "#E65100", "#AD1457"]
MONO = ["#1565C0", "#00796B", "#6A1B9A", "#455A64"]          # monogramas, tema claro
MONO_D = ["#7fb0d6", "#6cc0b0", "#b19ad6", "#9fb0c6"]        # monogramas, tema oscuro

ICONOS = {
 "puesto":'<path d="M2 3.4h12v7.6H2z"/><path d="M5.6 13.6h4.8M8 11v2.6"/>',
 "correo":'<path d="M2 3.6h12v8.8H2z"/><path d="m2 4.2 6 4.6 6-4.6"/>',
 "ficheros":'<path d="M4.6 13.6V4.4m0 0L2.4 6.6M4.6 4.4l2.2 2.2"/><path d="M11.4 2.4v9.2m0 0 2.2-2.2m-2.2 2.2L9.2 9.4"/>',
 "dev":'<path d="m5.4 4.6-3.2 3.4 3.2 3.4"/><path d="m10.6 4.6 3.2 3.4-3.2 3.4"/>',
 "identidad":'<circle cx="5.4" cy="8" r="2.8"/><path d="M8.2 8h5.6m-1.9 0v2.6m-1.9-2.6v2"/>',
 "sistemas":'<path d="M2.2 2.8h11.6v4.2H2.2zM2.2 9h11.6v4.2H2.2z"/><path d="M4.6 4.9h.01M4.6 11.1h.01"/>',
 "contenedor":'<path d="m8 1.9 5.4 3v6.2L8 14.1l-5.4-3V4.9z"/><path d="m2.6 5 5.4 3 5.4-3M8 8v6.1"/>',
 "web":'<path d="M2.2 3.2h11.6v9.6H2.2z"/><path d="M2.2 6h11.6"/><path d="M4.3 4.6h.01M6.1 4.6h.01"/>',
 "industrial":'<circle cx="8" cy="8" r="2.2"/><path d="M8 2.2v1.7M8 12.1v1.7M2.2 8h1.7M12.1 8h1.7M3.9 3.9l1.2 1.2M10.9 10.9l1.2 1.2M12.1 3.9l-1.2 1.2M5.1 10.9l-1.2 1.2"/>',
}
ETIQ = {"hoy": "Actúa hoy", "semana": "Esta semana", "comprueba": "Comprueba si lo tienes"}
ORDEN = {"hoy": 0, "semana": 1, "comprueba": 2}


def ic(k, cls="ic"):
    return (f'<svg class="{cls}" viewBox="0 0 16 16" fill="none" stroke="currentColor" '
            f'stroke-width="1.45" stroke-linecap="round" stroke-linejoin="round" '
            f'aria-hidden="true">{ICONOS.get(k, ICONOS["dev"])}</svg>')


def tono(ini):
    return sum(ord(c) for c in ini) % 4


def nota_num(punt):
    """Puntuacion como numero, o None si la ficha no trae ninguna publicada.

    Hay fichas, sobre todo de CNA pequenos, que no publican ni CVSS 3.1 ni 4.0.
    No se les inventa un numero: se ordenan las primeras de su grupo de
    prioridad y la pastilla sale en ambar.
    """
    try:
        return float(str(punt).replace(",", "."))
    except (TypeError, ValueError):
        return None


CSS = """
:root{--bg:#f7f4ef;--paper:#fffdfa;--ink:#14161a;--ink2:#3f464f;--ink3:#767d87;
--rule:#d9d3c8;--hair:#ebe6dd;--hot:HOT_;--hot-t:#FDECEA;--amb:AMB_;--amb-t:#FDEEE2;
--ver:VER_;--ver-t:#E3F2F0;--gri:GRI_;--gri-t:#eef0f2;
--m0:M0_;--m1:M1_;--m2:M2_;--m3:M3_;--mfg:#fffdfa;
--ser:'Source Serif 4',Georgia,'Times New Roman',serif;
--san:'Inter',ui-sans-serif,-apple-system,'Segoe UI',Roboto,Arial,sans-serif}
@media(prefers-color-scheme:dark){:root{--bg:#0e0f11;--paper:#17191c;--ink:#f0f2f5;--ink2:#bcc2ca;
--ink3:#8b929b;--rule:#2c3036;--hair:#202329;--hot:#F0857C;--hot-t:#331d1c;
--amb:#F2A765;--amb-t:#33200f;--ver:#6CC0B0;--ver-t:#122b29;--gri:#9aa4ae;--gri-t:#1c2025;
--m0:D0_;--m1:D1_;--m2:D2_;--m3:D3_;--mfg:#14161a;color-scheme:dark}}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);
font:400 18px/1.62 var(--ser);font-optical-sizing:auto;
text-rendering:optimizeLegibility;-webkit-font-smoothing:antialiased}
p{hyphens:auto;-webkit-hyphens:auto;hyphenate-limit-chars:7 4 3;text-align:justify;
text-justify:inter-word;margin:0 0 1em}
a{color:inherit}
svg.ic{width:16px;height:16px;flex:none;opacity:.8}
.et{font:600 10px/1.4 var(--san);letter-spacing:.14em;text-transform:uppercase;color:var(--ink3)}
.mn{font:500 13px/1.5 ui-monospace,SFMono-Regular,Menlo,monospace;font-variant-numeric:tabular-nums}

.stripe{display:flex;height:5px}
.stripe i{flex:1}
.masthead{max-width:1180px;margin:0 auto;padding:26px 24px 0;text-align:center}
.masthead h1{margin:0;font:700 clamp(26px,4.6vw,42px)/1 var(--ser);letter-spacing:-.022em;font-variant:small-caps}
.mast-sub{display:flex;justify-content:center;gap:9px;flex-wrap:wrap;margin:11px 0 0;padding:9px 0;
border-top:1px solid var(--ink);border-bottom:1px solid var(--ink);
font:500 10.5px/1.4 var(--san);letter-spacing:.17em;text-transform:uppercase;color:var(--ink3)}
.mast-sub b{color:var(--ink2);font-weight:600}

nav{position:sticky;top:0;z-index:30;background:var(--bg);border-bottom:1px solid var(--rule);margin-top:14px}
.nav-in{max-width:1180px;margin:0 auto;padding:0 14px;display:flex;gap:1px;overflow-x:auto;scrollbar-width:none}
.nav-in::-webkit-scrollbar{display:none}
nav button,nav a.ext{flex:none;display:flex;align-items:center;gap:7px;background:none;border:none;
border-bottom:3px solid transparent;cursor:pointer;padding:12px 13px;text-decoration:none;
font:600 13.5px/1 var(--san);color:var(--ink3);white-space:nowrap}
nav button:hover,nav a.ext:hover{color:var(--ink)}
nav button[aria-selected=true]{color:var(--tc);border-bottom-color:var(--tc)}
nav a.ext{margin-left:auto;color:var(--ink3)}
nav a.ext svg{opacity:.7}
nav button:focus-visible,nav a.ext:focus-visible{outline:2px solid var(--hot);outline-offset:-3px}

main{max-width:1180px;margin:0 auto;padding:18px 24px 90px}
section[hidden]{display:none}
h2.sec{font:600 11px/1.4 var(--san);letter-spacing:.16em;text-transform:uppercase;color:var(--ink3);
margin:26px 0 10px;padding-bottom:6px;border-bottom:1px solid var(--rule)}
h2.sec:first-child{margin-top:4px}

.ante{font:600 10.5px/1.4 var(--san);letter-spacing:.17em;text-transform:uppercase;color:var(--hot);margin:0 0 6px}
.titular{font:400 clamp(19px,2.3vw,24px)/1.42 var(--ser);margin:0 0 16px;text-align:left;hyphens:none}
.panel{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:0 0 10px}
@media(max-width:640px){.panel{grid-template-columns:repeat(2,1fr)}}
.kpi{border:1px solid var(--rule);border-radius:3px;padding:13px 10px;text-align:center;background:var(--paper)}
.kpi .n{font:700 30px/1 var(--san);font-variant-numeric:tabular-nums}
.kpi .t{font:600 9.5px/1.3 var(--san);letter-spacing:.12em;text-transform:uppercase;padding-top:7px;color:var(--ink3)}
.kpi.v{background:var(--ver-t);border-color:var(--ver)}.kpi.v .n,.kpi.v .t{color:var(--ver)}
.kpi.r{background:var(--hot-t);border-color:var(--hot)}.kpi.r .n,.kpi.r .t{color:var(--hot)}
.kpi.a{background:var(--amb-t);border-color:var(--amb)}.kpi.a .n,.kpi.a .t{color:var(--amb)}
.kpi.g{background:var(--gri-t);border-color:var(--rule)}.kpi.g .n,.kpi.g .t{color:var(--gri)}
.nota{font-size:14.5px;color:var(--ink3);margin:0 0 4px}

.filtros{position:sticky;top:46px;z-index:20;background:var(--bg);border-bottom:1px solid var(--hair);
padding:10px 0 10px;margin-bottom:6px}
.fbar{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center}
.cuentaxy{font-size:14px;color:var(--ink3)}
.cuentaxy b{font:600 15px/1 var(--san);color:var(--ink);font-variant-numeric:tabular-nums}
.accs{display:flex;gap:7px;margin-left:auto;flex-wrap:wrap}
.btn{font:500 12.5px/1 var(--san);cursor:pointer;border:1px solid var(--rule);background:var(--paper);
color:var(--ink2);border-radius:3px;padding:7px 11px}
.btn:hover{border-color:var(--ink3);color:var(--ink)}
.desp{display:flex;flex-wrap:wrap;gap:6px;padding-top:9px}
.gr{position:relative}
.gr>summary{display:flex;align-items:center;gap:7px;cursor:pointer;list-style:none;
border:1px solid var(--rule);background:var(--paper);border-radius:3px;padding:7px 11px;
font:500 12.5px/1 var(--san);white-space:nowrap}
.gr>summary::-webkit-details-marker{display:none}
.gr>summary:hover{border-color:var(--ink3)}
.gr[open]>summary{border-color:var(--ink);color:var(--ink)}
.chev{width:10px;height:10px;stroke:currentColor;fill:none;stroke-width:2.2;
stroke-linecap:round;stroke-linejoin:round;opacity:.55}
.gr[open] .chev{transform:rotate(180deg)}
.cuenta{font:600 10.5px/1 var(--san);background:var(--hot);color:#fff;border-radius:999px;padding:3px 6px}
.panelgr{position:absolute;z-index:40;margin-top:5px;background:var(--paper);border:1px solid var(--rule);
border-radius:3px;box-shadow:0 10px 28px rgba(20,22,26,.16);padding:8px;display:flex;
flex-direction:column;gap:4px;min-width:215px}
@media(max-width:600px){.panelgr{position:static;box-shadow:none;min-width:0}}
.chip{font:500 12.5px/1.2 var(--san);cursor:pointer;text-align:left;border:1px solid var(--rule);
background:var(--bg);color:var(--ink2);border-radius:3px;padding:6px 10px;white-space:nowrap}
.chip:hover{border-color:var(--ink3);color:var(--ink)}
.chip[aria-pressed=true]{background:var(--hot-t);border-color:var(--hot);color:var(--hot);font-weight:600}
.chip:focus-visible,.btn:focus-visible,.gr>summary:focus-visible{outline:2px solid var(--hot);outline-offset:1px}

.ficha{background:var(--paper);border:1px solid var(--rule);border-left:4px solid var(--gri);
margin:0 0 10px}
.ficha[data-p=hoy]{border-left-color:var(--hot)}
.ficha[data-p=semana]{border-left-color:var(--amb)}
.fila{display:grid;grid-template-columns:minmax(0,1fr) minmax(210px,auto);gap:20px;padding:15px 18px}
@media(max-width:760px){.fila{grid-template-columns:minmax(0,1fr);gap:12px}}
.izq{min-width:0}
.cabf{display:flex;gap:12px;align-items:flex-start}
.mg{flex:none;width:38px;height:38px;border-radius:3px;display:flex;align-items:center;justify-content:center;
font:600 14px/1 var(--san);letter-spacing:-.02em;color:var(--mfg);background:var(--m0)}
.mg.t1{background:var(--m1)}.mg.t2{background:var(--m2)}.mg.t3{background:var(--m3)}
.mg.s{font-size:11.5px}
.prod{font:600 19px/1.28 var(--ser);letter-spacing:-.01em}
.area{display:flex;align-items:center;gap:6px;margin-top:3px;color:var(--ink3)}
.area span{font:600 10px/1.4 var(--san);letter-spacing:.13em;text-transform:uppercase}
.puntos{list-style:none;margin:13px 0 0;padding:0;display:flex;flex-direction:column;gap:8px}
.puntos li{display:grid;grid-template-columns:120px minmax(0,1fr);gap:12px}
@media(max-width:600px){.puntos li{grid-template-columns:minmax(0,1fr);gap:2px}}
.puntos .et{padding-top:4px}
.puntos p{margin:0;font-size:16.5px}
.puntos code,.detalle code{font:500 14px/1.45 ui-monospace,SFMono-Regular,Menlo,monospace;
 overflow-wrap:anywhere;word-break:break-word;background:var(--bg2);border-radius:3px;padding:0 3px}
.etqs{display:flex;flex-wrap:wrap;gap:4px;margin-top:11px}
.etq{font:500 10.5px/1.5 var(--san);color:var(--ink3);border:1px solid var(--hair);border-radius:2px;padding:1px 6px}
.punt{display:inline-block;font:700 14px/1 var(--san);font-variant-numeric:tabular-nums;color:#fff;
background:var(--hot);border-radius:999px;padding:5px 11px}
.punt.am{background:var(--amb)}
@media(prefers-color-scheme:dark){.punt,.punt.am{color:#14161a}}
.cves{margin-top:8px;font:400 12px/1.6 ui-monospace,SFMono-Regular,Menlo,monospace;color:var(--ink3);word-break:break-word}
.fuente{margin-top:10px;font-size:14px;line-height:1.55}
.fuente .et{display:block;margin-bottom:2px}
.fuente a{color:var(--hot);text-decoration:underline;text-underline-offset:2px;word-break:break-word}
details.det{border-top:1px solid var(--hair);margin:0 18px;padding:9px 0 13px}
details.det>summary{cursor:pointer;font:600 12.5px/1 var(--san);color:var(--hot);list-style:none}
details.det>summary::-webkit-details-marker{display:none}
details.det>summary::before{content:"+ "}
details.det[open]>summary::before{content:"\\2212 "}
.detalle{padding-top:10px;font-size:16px}
.detalle p{margin:0 0 .7em}
.detalle .mn{font-size:12.5px}
.vacio{text-align:center;color:var(--ink3);padding:36px 12px;border:1px dashed var(--rule)}

.bloque{background:var(--paper);border:1px solid var(--rule);padding:17px 19px;margin:0 0 10px}
.bloque p:last-child{margin-bottom:0}
table{border-collapse:collapse;width:100%;font-size:15px}
.tabenv{overflow-x:auto}
th{text-align:left;font:600 10px/1.4 var(--san);letter-spacing:.13em;text-transform:uppercase;
color:var(--ink3);padding:7px 9px;border-bottom:1px solid var(--rule)}
td{padding:10px 9px;border-bottom:1px solid var(--hair);vertical-align:top}
tr:last-child td{border-bottom:none}
.arch a{display:flex;flex-wrap:wrap;gap:4px 14px;align-items:baseline;padding:12px 2px;
border-bottom:1px solid var(--hair);text-decoration:none}
.arch a:hover{background:var(--hot-t)}
.arch .f{font:600 13px/1.4 var(--san);min-width:120px}
.arch .t{color:var(--ink2);font-size:15.5px;flex:1;min-width:220px}
.arch .c{font:500 11.5px/1.4 var(--san);color:var(--ink3);font-variant-numeric:tabular-nums}
.pie{margin-top:26px;padding-top:14px;border-top:1px solid var(--rule);font-size:14px;color:var(--ink3)}
@media print{nav,.filtros,.accs{display:none!important}section[hidden]{display:block!important}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
"""
for a, b in [("HOT_", HOT), ("AMB_", AMB), ("VER_", VER), ("GRI_", GRI),
             ("M0_", MONO[0]), ("M1_", MONO[1]), ("M2_", MONO[2]), ("M3_", MONO[3]),
             ("D0_", MONO_D[0]), ("D1_", MONO_D[1]), ("D2_", MONO_D[2]), ("D3_", MONO_D[3])]:
    CSS = CSS.replace(a, b)


def ficha(it):
    t = tono(it["ini"])
    _n = nota_num(it["punt"])
    am = " am" if _n is None or _n < 9.5 else ""
    cves = it["cves"].replace(", ", ",<br>")
    fu = "<br>".join(f'<a href="{html.escape(u)}" target="_blank" rel="noopener noreferrer">{html.escape(n)}</a>'
                     for n, u in it["fu"])
    etqs = "".join(f'<span class="etq">{html.escape(NOM.get(x, x))}</span>' for x in it["tags"])
    return (
      f'<article class="ficha" data-p="{it["p"]}" data-tags="{" ".join(it["tags"])}" lang="es">'
      f'<div class="fila"><div class="izq">'
      f'<div class="cabf"><div class="mg{" t"+str(t) if t else ""}{" s" if len(it["ini"])>2 else ""}" aria-hidden="true">{it["ini"]}</div>'
      f'<div><div class="prod">{it["prod"]}</div>'
      f'<div class="area">{ic(it["ic"])}<span>{it["area"]}</span></div></div></div>'
      f'<ul class="puntos">'
      f'<li><span class="et">Cómo resolverlo</span><p>{it["res"]}</p></li>'
      f'<li><span class="et">A qué aplica</span><p>{it["apl"]}</p></li>'
      f'<li><span class="et">Importancia</span><p>{it["imp"]}</p></li></ul>'
      f'<div class="etqs">{etqs}</div></div>'
      f'<div class="der"><span class="punt{am}">{it["punt"]}</span>'
      f'<div class="cves">{cves}</div>'
      f'<div class="fuente"><span class="et">Fuente</span>{fu}</div></div></div>'
      f'<details class="det"><summary>Detalle técnico</summary>'
      f'<div class="detalle">{it["det"]}</div></details></article>')


def construye(d, manifiesto):
    global NOM
    NOM = {k: v for g in d["grupos"] for k, v in g["e"]}
    k = d["kpi"]
    A = []
    A.append('<!doctype html><html lang="es"><head><meta charset="utf-8">'
             '<meta name="viewport" content="width=device-width,initial-scale=1">'
             + pwa.CABEZA +
             f'<title>Vulnerabilidades críticas · {d["fecha"]} · Briefing Ciber-GRC</title>'
             '<meta name="robots" content="noindex,nofollow">'
             f'<meta name="edicion-iso" content="{d["iso"]}">'
             '<link rel="preconnect" href="https://fonts.googleapis.com">'
             '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
             '<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;'
             '8..60,600;8..60,700&family=Inter:wght@500;600;700&display=swap" rel="stylesheet">'
             f'<style>{CSS}</style></head><body><div class="stripe">')
    for c in STRIPE:
        A.append(f'<i style="background:{c}"></i>')
    A.append('</div><header class="masthead">' + pwa.LOGO + '<h1>Briefing Ciber-GRC</h1>'
             '<div class="mast-sub"><span><b>Vulnerabilidades críticas</b></span><span>·</span>'
             f'<span>Diario</span><span>·</span><span>{d["fecha"]}</span>'
             f'<span>·</span><span>cierre {d["cierre"]}</span></div></header>')

    tabs = [("hoy", "Lo de hoy", HOT, "plazos" if False else "portada"),
            ("plazos", "Plazos", AMB, "plazos"),
            ("discr", "Discrepancias", "#6A1B9A", "dev"),
            ("archivo", "Archivo", GRI, "archivo")]
    A.append('<nav role="tablist"><div class="nav-in">')
    ICN = {"portada": ICONOS["puesto"], "plazos": '<circle cx="8" cy="8" r="6"/><path d="M8 4.6V8l2.4 1.4"/>',
           "dev": ICONOS["dev"],
           "archivo": '<path d="M2.2 5.6h11.6v8H2.2z"/><path d="M2.2 5.6 3.7 2.8h8.6l1.5 2.8"/><path d="M6.4 8.6h3.2"/>'}
    for i, (tid, lab, col, icn) in enumerate(tabs):
        A.append(f'<button role="tab" aria-selected="{"true" if i == 0 else "false"}" data-t="{tid}" '
                 f'style="--tc:{col}"><svg class="ic" viewBox="0 0 16 16" fill="none" stroke="currentColor" '
                 f'stroke-width="1.45" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
                 f'{ICN[icn]}</svg><span>{lab}</span></button>')
    A.append('<a class="ext" href="/"><svg class="ic" viewBox="0 0 16 16" fill="none" stroke="currentColor" '
             'stroke-width="1.45" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
             '<path d="M2 4h9v10H3a1 1 0 0 1-1-1z"/><path d="M11 6h3v7a1 1 0 0 1-1 1h-2"/>'
             '<path d="M4.4 6.6h4.2M4.4 9h4.2"/></svg><span>Briefing semanal</span></a>')
    A.append('</div></nav><main>')

    # ── LO DE HOY ──
    A.append('<section id="t-hoy"><p class="ante">Lo que hay que parchear</p>'
             f'<p class="titular">{d["titular"]}</p><div class="panel">'
             f'<div class="kpi v"><div class="n">{k["explotadas"]}</div><div class="t">Explotadas nuevas</div></div>'
             f'<div class="kpi r"><div class="n">{k["criticas"]}</div><div class="t">Críticas 9,0+ de {k["umbral"]}</div></div>'
             f'<div class="kpi a"><div class="n">{k["plazos"]}</div><div class="t">Plazos en 7 días</div></div>'
             f'<div class="kpi g"><div class="n">{k["caidas"]}</div><div class="t">Fuentes caídas</div></div>'
             f'</div><p class="nota">{d["nota"]}</p>')
    A.append('<div class="filtros"><div class="fbar"><span class="et">Marca tu tecnología</span>'
             '<span class="cuentaxy" id="cuenta"></span><span class="accs">'
             '<button class="btn" type="button" id="limpiar">Ver todo otra vez</button>'
             '<button class="btn" type="button" id="soloHoy">Solo lo urgente</button></span></div>'
             '<div class="desp" id="grupos"></div></div>')
    A.append('<div id="lista"></div><div class="vacio" id="vacio" hidden>'
             'Nada de lo que has marcado sale hoy. Eso también es información.</div></section>')

    # ── PLAZOS ──
    A.append('<section id="t-plazos" hidden><h2 class="sec">Plazos del catálogo que vencen en siete días</h2>'
             '<div class="bloque"><p>Encuadre, porque hace falta al reenviarlo: estos plazos obligan '
             'jurídicamente <b>solo a las agencias federales de Estados Unidos</b>. Para una empresa española '
             'son referencia de priorización, no obligación legal. Lo que sí obliga aquí es el artículo 21 de '
             'NIS2 y, en financiero, DORA: los dos exigen gestión de vulnerabilidades basada en riesgo, y '
             'cumplir estos plazos sirve como prueba de diligencia ante un supervisor o ante la aseguradora '
             'de ciber.</p><div class="tabenv"><table><tr><th>Vence</th><th>Producto</th><th>CVE</th>'
             '<th>Nota</th></tr>')
    for p in d["plazos"]:
        col = "var(--hot)" if p["urgente"] else "var(--amb)"
        A.append(f'<tr><td class="mn" style="color:{col};font-weight:600">{p["vence"]}</td>'
                 f'<td>{p["prod"]}</td><td class="mn">{p["cve"]}</td><td>{p["nota"]}</td></tr>')
    A.append(f'</table></div><p style="margin-top:10px;color:var(--ink3);font-size:14px">{d["plazos_pie"]}</p>'
             '</div></section>')

    # ── DISCREPANCIAS ──
    A.append('<section id="t-discr" hidden><h2 class="sec">Discrepancias, recogidas sin resolver</h2>'
             f'<div class="bloque"><p>{d["discrepancias"]["entrada"]}</p><div class="tabenv"><table>'
             '<tr><th>CVE</th><th>Registro</th><th>Fabricante</th><th>Nota</th></tr>')
    for cve, reg, fab, nota in d["discrepancias"]["filas"]:
        A.append(f'<tr><td class="mn">{cve}</td><td class="mn"><b>{reg}</b></td>'
                 f'<td class="mn"><b>{fab}</b></td><td>{nota}</td></tr>')
    A.append('</table></div></div>'
             '<h2 class="sec">Fuentes que no hemos podido alcanzar hoy</h2>'
             f'<div class="bloque"><p>{d["caidas"]}</p></div></section>')

    # ── ARCHIVO ──
    A.append('<section id="t-archivo" hidden><h2 class="sec">Ediciones diarias anteriores</h2><div class="arch">')
    for e in manifiesto:
        A.append(f'<a href="/vul-{e["iso"]}"><span class="f">{e["iso"]}</span>'
                 f'<span class="t">{html.escape(e["titular"])[:190]}</span>'
                 f'<span class="c">{e["explotadas"]} expl · {e["criticas"]} crít · {e["plazos"]} plazos</span></a>')
    A.append('</div><p class="pie">El briefing semanal, con normativa, plazos e incidentes, está en '
             '<a href="/" style="color:var(--hot)">la portada</a>.</p></section>')

    A.append(f'<p class="pie"><b>Fuentes.</b> {d["fuentes_pie"]} Esta página no lleva imágenes externas ni '
             'rastreadores, y lo que marques en los filtros se guarda solo en tu navegador.</p></main>')

    datos = {"grupos": d["grupos"], "items": sorted(d["items"], key=lambda x: (ORDEN[x["p"]], -(nota_num(x["punt"]) if nota_num(x["punt"]) is not None else 99.0)))}
    fichas = "".join(ficha(x) for x in datos["items"])
    # "</" escapado: un texto con "</script>" no puede cerrar el bloque antes de tiempo
    js = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
    A.append('<script>')
    A.append('var GRUPOS=' + js(d["grupos"]) + ';')
    A.append('var FICHAS=' + js(fichas) + ';')
    A.append('var ETIQ=' + js(ETIQ) + ';')
    A.append(r"""
var CLAVE="briefing-vuln-stack-v1",sel=new Set(),soloHoy=false;
try{var g=localStorage.getItem(CLAVE);if(g)sel=new Set(JSON.parse(g));}catch(e){}
var CHEV='<svg class="chev" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>';
function svg(p){return '<svg class="ic" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.45" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+p+'</svg>';}
document.getElementById("lista").innerHTML=FICHAS;
var TODAS=[].slice.call(document.querySelectorAll("#lista .ficha"));
function pintaGrupos(){
 document.getElementById("grupos").innerHTML=GRUPOS.map(function(gp,i){
  var n=gp.e.filter(function(p){return sel.has(p[0]);}).length;
  return '<details class="gr" data-i="'+i+'"><summary>'+svg(gp.icp)+'<span>'+gp.t+'</span>'+
   (n?'<span class="cuenta">'+n+'</span>':'')+CHEV+'</summary><div class="panelgr">'+
   gp.e.map(function(p){return '<button class="chip" type="button" data-k="'+p[0]+'" aria-pressed="'+(sel.has(p[0])?"true":"false")+'">'+p[1]+'</button>';}).join("")+
   '</div></details>';}).join("");
}
function pinta(){
 var vis=0,ult=null,lista=document.getElementById("lista");
 [].slice.call(lista.querySelectorAll("h2.sec")).forEach(function(h){h.remove();});
 TODAS.forEach(function(el){
  var tg=el.dataset.tags.split(" ");
  var ok=(!soloHoy||el.dataset.p==="hoy")&&(sel.size===0||tg.some(function(t){return sel.has(t);}));
  el.hidden=!ok; if(ok)vis++;
 });
 TODAS.forEach(function(el){
  if(el.hidden)return;
  if(el.dataset.p!==ult){var h=document.createElement("h2");h.className="sec";h.textContent=ETIQ[el.dataset.p];lista.insertBefore(h,el);ult=el.dataset.p;}
 });
 document.getElementById("vacio").hidden=vis>0;
 document.getElementById("cuenta").innerHTML="Mostrando <b>"+vis+"</b> de <b>"+TODAS.length+"</b>";
}
function guarda(){try{localStorage.setItem(CLAVE,JSON.stringify([].slice.call(sel)));}catch(e){}}
document.getElementById("grupos").addEventListener("click",function(e){
 var b=e.target.closest(".chip");if(!b)return;
 var k=b.dataset.k; if(sel.has(k))sel["delete"](k);else sel.add(k);
 b.setAttribute("aria-pressed",sel.has(k)?"true":"false");
 var d=b.closest(".gr"),s=d.querySelector("summary"),c=s.querySelector(".cuenta");
 var n=GRUPOS[+d.dataset.i].e.filter(function(p){return sel.has(p[0]);}).length;
 if(n&&!c){c=document.createElement("span");c.className="cuenta";s.insertBefore(c,s.querySelector(".chev"));}
 if(c){if(n)c.textContent=n;else c.remove();}
 guarda();pinta();
});
document.getElementById("grupos").addEventListener("toggle",function(e){
 if(e.target.open)[].slice.call(document.querySelectorAll(".gr[open]")).forEach(function(d){if(d!==e.target)d.open=false;});
},true);
document.getElementById("limpiar").onclick=function(){sel.clear();soloHoy=false;
 document.getElementById("soloHoy").textContent="Solo lo urgente";guarda();pintaGrupos();pinta();};
document.getElementById("soloHoy").onclick=function(){soloHoy=!soloHoy;
 this.textContent=soloHoy?"Quitar el filtro":"Solo lo urgente";pinta();};
var tabs=[].slice.call(document.querySelectorAll("nav button"));
function go(id){tabs.forEach(function(b){b.setAttribute("aria-selected",b.dataset.t===id);});
 ["hoy","plazos","discr","archivo"].forEach(function(x){var s=document.getElementById("t-"+x);if(s)s.hidden=x!==id;});
 if(location.hash.slice(1)!==id)history.replaceState(null,"","#"+id);}
tabs.forEach(function(b){b.onclick=function(){go(b.dataset.t);};});
if(["hoy","plazos","discr","archivo"].indexOf(location.hash.slice(1))>-1)go(location.hash.slice(1));
pintaGrupos();pinta();
""")
    import cuenta
    A.append('</script>' + cuenta.bloque() + '</body></html>')
    return "".join(A)


def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    d = json.load(open(sys.argv[1], encoding="utf-8"))
    for gp in d["grupos"]:
        gp["icp"] = ICONOS.get(gp.get("ic", "dev"), ICONOS["dev"])
    man_p = RAIZ / "vulnerabilidades.json"
    man = json.load(open(man_p, encoding="utf-8")) if man_p.exists() else []
    man = [e for e in man if e["iso"] != d["iso"]]
    man.insert(0, {"iso": d["iso"], "fecha": d["fecha"], "titular": d["titular"],
                   "explotadas": d["kpi"]["explotadas"], "criticas": d["kpi"]["criticas"],
                   "umbral": d["kpi"]["umbral"], "plazos": d["kpi"]["plazos"],
                   "incluidas": len(d["items"])})
    man.sort(key=lambda e: e["iso"], reverse=True)
    htmltxt = construye(d, man)
    (RAIZ / "vulnerabilidades.html").write_text(htmltxt, encoding="utf-8")
    (RAIZ / f"vul-{d['iso']}.html").write_text(htmltxt, encoding="utf-8")
    json.dump(man, open(man_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"vulnerabilidades.html y vul-{d['iso']}.html escritos "
          f"({len(htmltxt)//1024} KB, {len(d['items'])} fichas, {len(man)} ediciones en el archivo)")


if __name__ == "__main__":
    main()
