# -*- coding: utf-8 -*-
"""Graficos del boletin: la «historia en laminas» de un asunto.

DECISION DE DAVID DEL 25/12/2026. Leyo la edicion 018 en el movil, pidio que se
explicara mucho mejor y mando como referencia un reel de una web inmersiva:
«asi de graficos». Un asunto prioritario ya no es solo texto. Lleva arriba una
pieza para VER la noticia antes de leerla: un carrusel de laminas, oscuro y a
toda anchura, que se pasa con el dedo como una historia de Instagram.

COMO SE ESCRIBE. En contenido.py, dentro del noveno campo del asunto:

    {"viene": ..., "hacer": ...,
     "grafico": {
       "titulo": "El sabotaje del frío, en seis láminas",
       "fuente": "Elaboración propia con los actos del Consejo y el informe francés.",
       "laminas": [
         {"tipo": "portada", "icono": "copo", "antetitulo": "11 y 12 de octubre de 2026",
          "titulo": "Una noche sin frío", "texto": "Alguien subió la temperatura..."},
         {"tipo": "cifras", "titulo": "Los daños", "cifras": [
              ("700", "supermercados sin frío"),
              ("15", "incendios, al menos", "quince incendios")]},
         {"tipo": "pasos", "titulo": "El sabotaje, paso a paso", "pasos": [
              ("globo", "Equipos a la vista", "Controladores con la gestión abierta a internet")]},
         {"tipo": "arbol", "titulo": "A quién se sanciona", "niveles": [...]},
         {"tipo": "mapa", "titulo": "Dónde", "paises": {"FR": ("700 centros", "a")},
          "leyenda": {"a": "Cifra oficial", "b": "Dicho a la prensa"}},
         {"tipo": "fechas", "titulo": "De la noche a la sanción", "fechas": [("12 oct", "Alerta")]},
         {"tipo": "lista", "titulo": "Qué hago con esto", "puntos": ["...", "..."]},
       ]}}

TIPOS DE LAMINA: portada, cifras, pasos, arbol, mapa, fechas, lista, cita y
recorrido. Los iconos disponibles estan en ICONOS; `python3 grafico.py` los lista.

LA LAMINA «recorrido» ES LA MAQUETA EN 3D (decision de David del 25/12/2026,
con cuatro reels de referencia). Una ciudad en miniatura, de noche, en la que
cada parada es un eslabon del caso; se toca una parada y la camara entra:

         {"tipo": "recorrido", "titulo": "¿Por dónde pasó el ataque?", "paradas": [
              {"pieza": "sede", "nombre": "La unidad", "texto": "Quién ataca y con qué nombre firma."},
              {"pieza": "internet", "nombre": "Internet", "texto": "Qué busca y por dónde entra."},
              {"pieza": "tienda", "nombre": "Los supermercados", "texto": "Qué rompe."}]}

Piezas que hay: las de PIEZAS. Entre tres y seis paradas, en el orden del relato.
Como mucho UNA lamina de recorrido por grafico. Los numeros que salgan en sus
textos tienen que estar en el texto del asunto, igual que las cifras.
El 3D vive en lib/escena.min.js (three.js) y lib/modelos.glb (modelos de Kenney,
CC0); el codigo fuente esta en _gen/escena/. Solo se descarga cuando la lamina
entra en pantalla y el lector no ha pedido reducir movimiento. Si no hay WebGL,
si falla la red o al imprimir, la lamina se queda con la lista de paradas.

REGLAS, y las cuatro primeras las comprueba valida(), que ABORTA:
  1. Entre tres y ocho laminas. La primera es una portada.
  2. Textos cortos, con topes por campo: una lamina se lee en cinco segundos.
  3. Sin guiones largos y sin siglas sin explicar.
  4. CADA CIFRA DE UNA LAMINA TIENE QUE ESTAR EN EL TEXTO DEL ASUNTO. Si el texto
     la da en letras («quince incendios»), la cifra lleva un tercer elemento con
     el fragmento literal que la respalda. Un grafico no puede decir nada que el
     texto verificado no diga.
  5. El grafico no sustituye al texto: lo resume. Lo que no cabe en una lamina
     no se abrevia hasta falsearlo; se deja para el texto.

SIN JAVASCRIPT O AL IMPRIMIR se ven todas las laminas una debajo de otra. El
movimiento es CSS puro, sin librerias (la politica de seguridad del sitio no
deja cargar guiones de fuera) y se apaga con prefers-reduced-motion.
"""
import hashlib as _hashlib
import html as _html
import json as _json
import math as _math
import os as _os
import re as _re

MIN_LAMINAS, MAX_LAMINAS = 3, 8
_PREGUNTA = _re.compile(r"\b(qué|quién|quiénes|cómo|cuándo|cuánto|cuánta|cuántos|cuántas|dónde|"
                        r"adónde|cuál|cuáles)\b", _re.I)
TIPOS = ("portada", "cifras", "pasos", "arbol", "mapa", "fechas", "lista", "cita", "recorrido")
# Las piezas de la maqueta 3D. Tiene que coincidir con PIEZAS de escena/escena.js.
PIEZAS = {
    "sede": "edificio con antena y baliza roja: quien ataca, o una unidad militar",
    "internet": "nube con datos alrededor: la red, la nube, un servicio en línea",
    "controlador": "nave con un armario de control y pantalla: el equipo industrial que se manipula",
    "tienda": "comercio con camión y vitrinas de frío: el negocio afectado",
    "institucion": "edificio alto con escalinata y bandera: Consejo, Gobierno, regulador, tribunal",
    "empresa": "oficina con un escudo encima: la empresa del lector, la defensa",
    "fabrica": "nave con chimeneas: industria, energía, planta de producción",
    "plaza": "fuente y árboles: los ciudadanos, los clientes, los afectados",
}

_UE = "".join('<circle cx="%.2f" cy="%.2f" r="1.05" fill="currentColor" stroke="none"/>'
              % (12 + 7.6 * _math.sin(_math.radians(a)), 12 - 7.6 * _math.cos(_math.radians(a)))
              for a in range(0, 360, 30))

# Iconos de linea sobre una rejilla de 24. Un solo trazo, sin relleno.
ICONOS = {
 "copo": '<path d="M12 2v20M4.2 6.5l15.6 11M19.8 6.5l-15.6 11M12 2l-2.2 2.4M12 2l2.2 2.4M12 22l-2.2-2.4M12 22l2.2-2.4M4.2 6.5l3.2.4M4.2 6.5l1 3M19.8 17.5l-3.2-.4M19.8 17.5l-1-3M19.8 6.5l-3.2.4M19.8 6.5l-1 3M4.2 17.5l3.2-.4M4.2 17.5l1-3"/>',
 "termometro": '<path d="M10 4.5a2 2 0 0 1 4 0v9.3a4.2 4.2 0 1 1-4 0z"/><path d="M12 9v7.2"/><circle cx="12" cy="17.4" r="1.4" fill="currentColor" stroke="none"/><path d="M16.5 6h2.2M16.5 9h1.5M16.5 12h2.2"/>',
 "fuego": '<path d="M12 21.5c-3.9 0-6.5-2.6-6.5-6.2 0-2.6 1.6-4.4 3-6 .4 1.5 1.2 2.4 2.2 2.9-.4-3 .6-6.5 3.6-9.2.2 3.2 1.6 4.8 3 6.6 1.1 1.5 2.2 3.2 2.2 5.7 0 3.6-2.6 6.2-6.5 6.2z"/><path d="M12 21.5c-1.7 0-2.9-1.2-2.9-2.9 0-1.5 1.1-2.4 2-3.8.5 1 1.1 1.4 1.9 2 .9.7 1.9 1.3 1.9 2.4 0 1.4-1.2 2.3-2.9 2.3z"/>',
 "tienda": '<path d="M3.5 9.5l1.6-5h13.8l1.6 5"/><path d="M3.5 9.5a2.1 2.1 0 0 0 4.25 0 2.1 2.1 0 0 0 4.25 0 2.1 2.1 0 0 0 4.25 0 2.1 2.1 0 0 0 4.25 0"/><path d="M5 11.6V20h14v-8.4"/><path d="M9.5 20v-4.6h5V20"/>',
 "frigorifico": '<rect x="6" y="2.5" width="12" height="19" rx="2"/><path d="M6 9.5h12M9 5.5v1.8M9 12.5v3"/>',
 "globo": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.8 2.6 4 5.6 4 9s-1.2 6.4-4 9c-2.8-2.6-4-5.6-4-9s1.2-6.4 4-9z"/>',
 "chip": '<rect x="6.5" y="6.5" width="11" height="11" rx="1.8"/><rect x="9.6" y="9.6" width="4.8" height="4.8" rx=".8"/><path d="M9.5 3v3.5M14.5 3v3.5M9.5 17.5V21M14.5 17.5V21M3 9.5h3.5M3 14.5h3.5M17.5 9.5H21M17.5 14.5H21"/>',
 "pantalla": '<rect x="3" y="4.5" width="18" height="12" rx="1.8"/><path d="M8.5 20h7M12 16.5V20"/><path d="M7 9l2 2-2 2M11.5 13h4"/>',
 "llave": '<circle cx="8" cy="14.5" r="3.8"/><path d="M10.8 11.8L19.5 3.5M16.2 6.6l2.4 2.4M13.6 9.2l1.8 1.8"/>',
 "candado": '<rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V7.8a4 4 0 0 1 8 0v2.7"/><path d="M12 14.4v2.6"/>',
 "escudo": '<path d="M12 2.8l7.5 2.8v5.6c0 4.6-3.1 8-7.5 9.9-4.4-1.9-7.5-5.3-7.5-9.9V5.6z"/><path d="M9 11.8l2.2 2.2 3.9-4"/>',
 "mazo": '<path d="M13.2 4.2l5.6 5.6M10 7.4l5.6 5.6M11.6 5.8l4 4M12.8 10.2L4.5 18.5a1.4 1.4 0 0 0 2 2l8.3-8.3"/><path d="M14 20.5h7"/>',
 "documento": '<path d="M6.5 3h8l4 4v14h-12z"/><path d="M14.5 3v4h4M9.2 11.5h6M9.2 14.5h6M9.2 17.5h3.6"/>',
 "ue": _UE,
 "persona": '<circle cx="12" cy="8" r="3.6"/><path d="M4.8 20.5c.9-4 3.7-6 7.2-6s6.3 2 7.2 6"/>',
 "grupo": '<circle cx="9" cy="8.5" r="3.1"/><path d="M3 20c.7-3.5 3-5.2 6-5.2s5.3 1.7 6 5.2"/><circle cx="16.8" cy="9.4" r="2.4"/><path d="M16.2 14.4c2.5 0 4.2 1.5 4.8 4.4"/>',
 "atacante": '<path d="M4.5 20.5c0-4 1.2-6.4 3-7.9-1.200-1.300-1.700-2.900-1.700-4.400 0-3.500 2.800-5.700 6.200-5.700s6.200 2.200 6.200 5.700c0 1.500-.5 3.100-1.700 4.400 1.800 1.500 3 3.900 3 7.900"/><path d="M8.4 8.600c1.100-.8 2.300-1.100 3.600-1.100s2.500.3 3.600 1.100c-.2 2.700-1.600 4.600-3.600 4.600s-3.400-1.900-3.600-4.600z"/><path d="M10.4 9.900h.01M13.600 9.900h.01"/>',
 "fabrica": '<path d="M3 20.5V10l5 3.200V10l5 3.200V10l5 3.200V4.500h2.500v16z"/><path d="M6.500 16.800h2M11.500 16.800h2M16.500 16.800h2"/>',
 "presa": '<path d="M4 4.500h3.500L10 19.500H4z"/><path d="M11.500 9c1.200-1 2.300-1 3.500 0s2.300 1 3.500 0 1.800-.8 2.500-.4M12.300 13.500c1.100-.9 2.100-.9 3.200 0s2.100.9 3.200 0 1.500-.7 2.300-.3M13 18c1-.8 1.900-.8 2.900 0s1.900.8 2.900 0 1.400-.6 2.200-.2"/>',
 "rayo": '<path d="M13.500 2.500L5 13.500h6l-1 8 8.500-11h-6z"/>',
 "banco": '<path d="M3 9.500L12 4l9 5.500"/><path d="M5.500 10.500v7M9.800 10.500v7M14.200 10.500v7M18.500 10.500v7"/><path d="M3.500 20h17M4 9.500h16"/>',
 "euro": '<circle cx="12" cy="12" r="9"/><path d="M15.800 8.300a4.600 4.600 0 1 0 0 7.400M6.800 10.800h6.400M6.800 13.200h5.400"/>',
 "calendario": '<rect x="3.500" y="5" width="17" height="15.500" rx="2"/><path d="M3.500 9.800h17M8 3v4M16 3v4"/><path d="M8 13.500h.01M12 13.500h.01M16 13.500h.01M8 17h.01M12 17h.01"/>',
 "reloj": '<circle cx="12" cy="12" r="9"/><path d="M12 6.800V12l3.400 2"/>',
 "pin": '<path d="M12 21.500s-6.500-6-6.500-11a6.500 6.500 0 0 1 13 0c0 5-6.500 11-6.500 11z"/><circle cx="12" cy="10.300" r="2.400"/>',
 "alerta": '<path d="M12 3.200l9.300 16.300H2.700z"/><path d="M12 9.500v4.800M12 17h.01"/>',
 "ojo": '<path d="M2.500 12c2.300-4 5.500-6 9.500-6s7.200 2 9.500 6c-2.300 4-5.500 6-9.500 6s-7.200-2-9.500-6z"/><circle cx="12" cy="12" r="2.800"/>',
 "lupa": '<circle cx="10.800" cy="10.800" r="6.300"/><path d="M15.500 15.500L21 21"/>',
 "correo": '<rect x="3" y="5.500" width="18" height="13" rx="2"/><path d="M3.500 7l8.500 6.500L20.500 7"/>',
 "nube": '<path d="M7 18.500a4.200 4.200 0 0 1-.6-8.360 5.600 5.600 0 0 1 10.900 1.060A3.700 3.700 0 0 1 17 18.500z"/>',
 "servidor": '<rect x="4" y="4" width="16" height="6.500" rx="1.500"/><rect x="4" y="13.500" width="16" height="6.500" rx="1.500"/><path d="M7.500 7.250h.01M7.500 16.750h.01M11 7.250h5M11 16.750h5"/>',
 "datos": '<ellipse cx="12" cy="6" rx="7.500" ry="3"/><path d="M4.500 6v6c0 1.700 3.400 3 7.500 3s7.500-1.300 7.500-3V6M4.500 12v6c0 1.700 3.400 3 7.500 3s7.500-1.300 7.500-3v-6"/>',
 "cadena": '<path d="M10 13.800a4 4 0 0 0 5.700 0l3-3a4 4 0 0 0-5.700-5.700l-1.200 1.200"/><path d="M14 10.200a4 4 0 0 0-5.700 0l-3 3a4 4 0 0 0 5.700 5.700l1.200-1.200"/>',
 "check": '<circle cx="12" cy="12" r="9"/><path d="M8 12.300l2.700 2.700L16.200 9.300"/>',
 "veto": '<circle cx="12" cy="12" r="9"/><path d="M5.700 5.700l12.600 12.600"/>',
 "bandera": '<path d="M5 21V3.500M5 4.500h11.500l-2 4 2 4H5"/>',
 "hospital": '<rect x="4" y="4" width="16" height="16" rx="2.500"/><path d="M12 8v8M8 12h8"/>',
 "movil": '<rect x="7" y="2.500" width="10" height="19" rx="2.200"/><path d="M11 18.500h2"/>',
 "camion": '<path d="M2.500 6.500h11v10h-11zM13.500 10h4l3.500 3.500v3h-7.500z"/><circle cx="7" cy="17.800" r="1.900"/><circle cx="17" cy="17.800" r="1.900"/>',
 "antena": '<path d="M12 12v9.500M8.500 21.500h7"/><circle cx="12" cy="10" r="1.800"/><path d="M7.500 14.500a6.400 6.400 0 0 1 0-9M16.500 5.500a6.400 6.400 0 0 1 0 9M4.800 17.200a10.200 10.200 0 0 1 0-14.400M19.200 2.800a10.200 10.200 0 0 1 0 14.400"/>',
 "codigo": '<path d="M8.500 7.500L4 12l4.500 4.500M15.500 7.500L20 12l-4.500 4.500M13.500 5l-3 14"/>',
 "grafica": '<path d="M4 20V4M4 20h16.500"/><path d="M7.500 15.500l3.500-4 3 2.500 5-6.500"/>',
 "flecha": '<path d="M4 12h15M13.500 6.500L19 12l-5.500 5.500"/>',
}


def _ico(k, cls=""):
    return ('<svg class="g-ico %s" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '%s</svg>' % (cls, ICONOS[k]))


def _t(s):
    """Texto de una lamina: se escapa entero salvo las negritas."""
    s = _html.escape(str(s), quote=False)
    return s.replace("&lt;b&gt;", "<b>").replace("&lt;/b&gt;", "</b>")


def _plano(s):
    return _html.unescape(_re.sub(r"<[^>]+>", "", str(s or "")))


def _plano_recorrido(n):
    """El recorrido en dos dimensiones: las paradas en anillo y la ruta dorada. Es lo que
    se ve mientras carga la maqueta 3D y lo que se queda si no hay 3D (movimiento reducido,
    sin WebGL, sin red). Mismos angulos que escena.js, girados como su camara general."""
    cx, cy, rx, ry = 150.0, 126.0, 102.0, 62.0
    ang = [4 * _math.pi / 3 - i * 2 * _math.pi / n - 0.42 for i in range(n)]
    xy = lambda a, k=1.0: (cx + _math.sin(a) * rx * k, cy + _math.cos(a) * ry * k)
    a0, a1 = ang[0] + 0.3, ang[-1] - 0.3
    pts = [xy(a0 + (a1 - a0) * k / 48.0, 1.27) for k in range(49)]
    ruta = "M" + " L".join("%.1f %.1f" % q for q in pts)
    (x1, y1), (x0, y0) = pts[-1], pts[-3]
    g = _math.degrees(_math.atan2(y1 - y0, x1 - x0))
    nodos = "".join(
        '<g class="rec-nodo" data-k="%d" transform="translate(%.1f %.1f)"><circle r="15"/>'
        '<text y="4.5" text-anchor="middle">%d</text></g>' % (i, xy(a)[0], xy(a)[1], i + 1)
        for i, a in enumerate(ang))
    return ('<svg class="rec-plano" viewBox="0 0 300 248" aria-hidden="true">'
            '<ellipse cx="%.0f" cy="%.0f" rx="%.0f" ry="%.0f" class="rp-disco"/>'
            '<ellipse cx="%.0f" cy="%.0f" rx="22" ry="13" class="rp-plaza"/>'
            '<path d="%s" class="rp-ruta"/>'
            '<path d="M-5 -5L6 0L-5 5Z" class="rp-punta" transform="translate(%.1f %.1f) rotate(%.1f)"/>%s</svg>'
            % (cx, cy, rx * 1.42, ry * 1.42, cx, cy, ruta, x1, y1, g, nodos))


def _version(fichero):
    """Huella corta de un fichero de lib/, para que el navegador no sirva uno viejo.
    lib/ esta en la raiz del sitio, un nivel por encima de _gen/."""
    ruta = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "lib", fichero)
    try:
        with open(ruta, "rb") as f:
            return _hashlib.sha256(f.read()).hexdigest()[:10]
    except OSError:
        raise SystemExit("grafico: una lámina de recorrido necesita lib/%s y no está. Se genera con "
                         "`cd _gen/escena && npm ci && npm run modelos && npm run construye`." % fichero)


# ── validacion ───────────────────────────────────────────────────────────────
def _mal(donde, msg):
    raise SystemExit("grafico: %s %s" % (donde, msg))


def _largo(donde, campo, s, tope, obligatorio=True):
    s = str(s or "").strip()
    if not s:
        if obligatorio:
            _mal(donde, "no tiene «%s»." % campo)
        return
    n = len(_plano(s))
    if n > tope:
        _mal(donde, "«%s» tiene %d caracteres y el tope es %d: «%s...». Una lámina se lee "
                    "en cinco segundos; lo que no cabe va al texto." % (campo, n, tope, _plano(s)[:50]))
    if "\u2013" in s or "\u2014" in s:
        _mal(donde, "lleva un guion largo en «%s». El boletín no los usa." % campo)
    if "tulo" in campo or campo == "titulo":
        t = _plano(s)
        if t.count("¿") != t.count("?") or (_PREGUNTA.search(t) and "¿" not in t):
            _mal(donde, "tiene el título «%s», que es una pregunta sin sus dos signos. O pregunta "
                        "entera, «¿...?», o un sustantivo." % t)


def _icono(donde, k):
    if k not in ICONOS:
        _mal(donde, "pide el icono %r, que no existe. Los que hay: %s." % (k, ", ".join(sorted(ICONOS))))


def valida(g, nombre, texto_asunto=""):
    """Comprueba la especificacion de un grafico. `texto_asunto` es todo el
    texto del asunto, para exigir que cada cifra de una lamina este en el."""
    d0 = "el gráfico de «%s...»" % nombre[:48]
    if not isinstance(g, dict):
        _mal(d0, "tiene que ser un diccionario.")
    raras = set(g) - {"titulo", "fuente", "laminas"}
    if raras:
        _mal(d0, "trae claves que no existen: %s." % ", ".join(sorted(raras)))
    _largo(d0, "titulo", g.get("titulo"), 70)
    _largo(d0, "fuente", g.get("fuente"), 150)
    L = g.get("laminas") or []
    if not (MIN_LAMINAS <= len(L) <= MAX_LAMINAS):
        _mal(d0, "tiene %d láminas y deben ser entre %d y %d." % (len(L), MIN_LAMINAS, MAX_LAMINAS))
    if L[0].get("tipo") != "portada":
        _mal(d0, "tiene que empezar por una lámina de tipo «portada».")
    plano = _plano(texto_asunto)
    sin_puntos = plano.replace(".", "")
    for i, l in enumerate(L, 1):
        d = "%s, lámina %d" % (d0, i)
        tipo = l.get("tipo")
        if tipo not in TIPOS:
            _mal(d, "es de tipo %r. Tipos que hay: %s." % (tipo, ", ".join(TIPOS)))
        _largo(d, "titulo", l.get("titulo"), 62)
        _largo(d, "antetitulo", l.get("antetitulo"), 44, obligatorio=False)
        _largo(d, "pie", l.get("pie"), 120, obligatorio=False)
        if tipo == "portada":
            _icono(d, l.get("icono"))
            _largo(d, "texto", l.get("texto"), 170)
        elif tipo == "cifras":
            cs = l.get("cifras") or []
            if not (1 <= len(cs) <= 4):
                _mal(d, "lleva %d cifras y deben ser entre una y cuatro." % len(cs))
            for c in cs:
                if len(c) not in (2, 3):
                    _mal(d, "tiene una cifra mal formada: %r. Es (valor, etiqueta) o "
                            "(valor, etiqueta, respaldo)." % (c,))
                _largo(d, "valor de la cifra", c[0], 9)
                _largo(d, "etiqueta de la cifra", c[1], 52)
                nums = _re.findall(r"\d[\d.,]*\d|\d", str(c[0]))
                respaldo = c[2] if len(c) == 3 else ""
                if respaldo:
                    if _plano(respaldo) not in plano:
                        _mal(d, "respalda la cifra %r con «%s», y ese fragmento no está en el "
                                "texto del asunto." % (c[0], respaldo))
                elif not nums:
                    _mal(d, "da la cifra %r, que no lleva número: respáldala con un tercer "
                            "elemento que cite el fragmento del texto." % (c[0],))
                else:
                    for n in nums:
                        if n not in plano and n.replace(".", "") not in sin_puntos:
                            _mal(d, "da la cifra %s y ese número no está en el texto del asunto. "
                                    "Un gráfico no dice nada que el texto no diga: o entra en el "
                                    "texto, o la cifra lleva un tercer elemento con el fragmento "
                                    "literal que la respalda." % n)
        elif tipo == "recorrido":
            if sum(1 for x in L if x.get("tipo") == "recorrido") > 1:
                _mal(d0, "lleva más de una lámina de recorrido. Como mucho una por gráfico.")
            ps = l.get("paradas") or []
            if not (3 <= len(ps) <= 6):
                _mal(d, "lleva %d paradas y deben ser entre tres y seis." % len(ps))
            for p in ps:
                if not isinstance(p, dict) or set(p) != {"pieza", "nombre", "texto"}:
                    _mal(d, "tiene una parada mal formada: %r. Es {\"pieza\", \"nombre\", \"texto\"}." % (p,))
                if p["pieza"] not in PIEZAS:
                    _mal(d, "pide la pieza %r, que no existe. Las que hay: %s."
                            % (p["pieza"], "; ".join("%s (%s)" % kv for kv in PIEZAS.items())))
                _largo(d, "nombre de la parada", p["nombre"], 22)
                _largo(d, "texto de la parada", p["texto"], 118)
                for n in _re.findall(r"\d[\d.,]*\d|\d{2,}", _plano(p["texto"])):
                    if n not in plano and n.replace(".", "") not in sin_puntos:
                        _mal(d, "da el número %s en la parada «%s» y ese número no está en el texto "
                                "del asunto. Un gráfico no dice nada que el texto no diga." % (n, p["nombre"]))
        elif tipo == "pasos":
            ps = l.get("pasos") or []
            if not (2 <= len(ps) <= 5):
                _mal(d, "lleva %d pasos y deben ser entre dos y cinco." % len(ps))
            for p in ps:
                if len(p) != 3:
                    _mal(d, "tiene un paso mal formado: %r. Es (icono, título, texto)." % (p,))
                _icono(d, p[0])
                _largo(d, "título del paso", p[1], 36)
                _largo(d, "texto del paso", p[2], 96)
        elif tipo == "arbol":
            ns = l.get("niveles") or []
            if not (2 <= len(ns) <= 5):
                _mal(d, "lleva %d niveles y deben ser entre dos y cinco." % len(ns))
            for nv in ns:
                nodos = nv.get("nodos") or []
                tope = 6 if nv.get("fichas") else 2
                if not (1 <= len(nodos) <= tope):
                    _mal(d, "tiene un nivel con %d nodos; caben de uno a %d." % (len(nodos), tope))
                _largo(d, "etiqueta del nivel", nv.get("etiqueta"), 40, obligatorio=False)
                for n in nodos:
                    _largo(d, "título del nodo", n.get("t"), 44)
                    _largo(d, "subtítulo del nodo", n.get("s"), 70, obligatorio=False)
                    _largo(d, "marca del nodo", n.get("m"), 16, obligatorio=False)
        elif tipo == "mapa":
            from mapa import PAIS
            ps = l.get("paises") or {}
            if not ps:
                _mal(d, "no marca ningún país.")
            ley = l.get("leyenda") or {}
            for cod, v in ps.items():
                if cod not in PAIS:
                    _mal(d, "marca el país %r, que no está en el mapa de los 27." % cod)
                if not (isinstance(v, (tuple, list)) and len(v) == 2):
                    _mal(d, "el país %s tiene que ser (nota, clase)." % cod)
                _largo(d, "nota de %s" % cod, v[0], 90)
                if v[1] not in ("a", "b"):
                    _mal(d, "el país %s tiene la clase %r; vale «a» o «b»." % (cod, v[1]))
                if v[1] not in ley:
                    _mal(d, "usa la clase %r y la leyenda no la explica." % v[1])
            for k, v in ley.items():
                _largo(d, "leyenda %s" % k, v, 34)
        elif tipo == "fechas":
            fs = l.get("fechas") or []
            if not (2 <= len(fs) <= 6):
                _mal(d, "lleva %d fechas y deben ser entre dos y seis." % len(fs))
            for f in fs:
                if len(f) != 2:
                    _mal(d, "tiene una fecha mal formada: %r. Es (fecha, texto)." % (f,))
                _largo(d, "fecha", f[0], 14)
                _largo(d, "texto de la fecha", f[1], 84)
        elif tipo == "lista":
            ps = l.get("puntos") or []
            if not (2 <= len(ps) <= 5):
                _mal(d, "lleva %d puntos y deben ser entre dos y cinco." % len(ps))
            for p in ps:
                _largo(d, "punto", p, 100)
        elif tipo == "cita":
            _largo(d, "texto", l.get("texto"), 150)
            _largo(d, "autor", l.get("autor"), 70)
    return True


# ── pintado ──────────────────────────────────────────────────────────────────
def _cab(l):
    k = '<p class="lam-k">%s</p>' % _t(l["antetitulo"]) if l.get("antetitulo") else ""
    return '%s<p class="lam-t">%s</p>' % (k, _t(l["titulo"]))


def _pie(l):
    return '<p class="lam-p">%s</p>' % _t(l["pie"]) if l.get("pie") else ""


def _lamina(l):
    tipo = l["tipo"]
    if tipo == "portada":
        return ('<div class="lam-icoG"><span></span>%s</div>%s<p class="lam-x">%s</p>%s'
                % (_ico(l["icono"]), _cab(l), _t(l["texto"]), _pie(l)))
    if tipo == "cifras":
        cs = "".join('<div class="cif1" style="--i:%d"><b data-num="%s">%s</b><span>%s</span></div>'
                     % (i, _html.escape(str(c[0])), _t(c[0]), _t(c[1]))
                     for i, c in enumerate(l["cifras"]))
        return '%s<div class="cif-g n%d">%s</div>%s' % (_cab(l), len(l["cifras"]), cs, _pie(l))
    if tipo == "pasos":
        ps = "".join('<li style="--i:%d"><span class="p-ico">%s</span><div><b>%s</b><span>%s</span></div></li>'
                     % (i, _ico(p[0]), _t(p[1]), _t(p[2])) for i, p in enumerate(l["pasos"]))
        return '%s<ol class="pasos">%s</ol>%s' % (_cab(l), ps, _pie(l))
    if tipo == "recorrido":
        ps = l["paradas"]
        datos = _json.dumps({"paradas": [{"pieza": p["pieza"], "nombre": _plano(p["nombre"]),
                                          "texto": _plano(p["texto"])} for p in ps],
                             "modulo": "lib/escena.min.js?v=" + _version("escena.min.js"),
                             "modelos": "lib/modelos.glb?v=" + _version("modelos.glb")},
                            ensure_ascii=False, separators=(",", ":"))
        lista = "".join('<li><b>%s</b><span>%s</span></li>' % (_t(p["nombre"]), _t(p["texto"])) for p in ps)
        plano = _plano_recorrido(len(ps))
        pest = "".join('<button type="button" role="tab" aria-selected="false" data-k="%d"><i>%d</i>%s</button>'
                       % (i, i + 1, _t(p["nombre"])) for i, p in enumerate(ps))
        return ('%s<div class="rec" data-rec="%s">'
                '<div class="rec-vista">%s<div class="rec-lienzo"></div><div class="rec-chapas"></div>'
                '<button type="button" class="rec-bt rec-todo" hidden>Toda la cadena</button>'
                '<button type="button" class="rec-bt rec-auto">Ver el recorrido</button></div>'
                '<p class="rec-panel" aria-live="polite"><b></b><span>Toca una parada de la maqueta, o deja '
                'que el recorrido te lleve por todas.</span></p>'
                '<div class="rec-pest" role="tablist" aria-label="Paradas">%s</div>'
                '<ol class="rec-lista">%s</ol></div>%s'
                % (_cab(l), _html.escape(datos, quote=True), plano, pest, lista, _pie(l)))
    if tipo == "arbol":
        out, i = [], 0
        for nv in l["niveles"]:
            et = '<span class="nv-e">%s</span>' % _t(nv["etiqueta"]) if nv.get("etiqueta") else ""
            ns = ""
            for n in nv["nodos"]:
                m = '<i>%s</i>' % _t(n["m"]) if n.get("m") else ""
                s = '<span>%s</span>' % _t(n["s"]) if n.get("s") else ""
                ns += '<div class="nodo%s" style="--i:%d">%s<b>%s</b>%s</div>' % (
                    " si" if n.get("m") else "", i, m, _t(n["t"]), s)
                i += 1
            out.append('<div class="nv%s">%s<div class="nv-n">%s</div></div>'
                       % (" fichas" if nv.get("fichas") else "", et, ns))
        return '%s<div class="arbol">%s</div>%s' % (_cab(l), "".join(out), _pie(l))
    if tipo == "mapa":
        from mapa import REJILLA, PAIS
        ps = l["paises"]
        celdas = []
        for fila in REJILLA:
            for cod in fila:
                if cod is None:
                    celdas.append("<span></span>")
                elif cod in ps:
                    celdas.append('<button type="button" class="pa %s"%s data-pais="%s" data-nota="%s">%s</button>'
                                  % (ps[cod][1], " data-ini" if cod == next(iter(ps)) else "",
                                     _html.escape(PAIS[cod]), _html.escape(_plano(ps[cod][0])), cod))
                else:
                    celdas.append('<span class="pa">%s</span>' % cod)
        ley = "".join('<span class="ley %s"><i></i>%s</span>' % (k, _t(v))
                      for k, v in sorted((l.get("leyenda") or {}).items()))
        prim = next(iter(ps))
        return ('%s<div class="mapa-g" style="--cols:%d">%s</div>'
                '<p class="mapa-n" aria-live="polite"><b>%s.</b> %s</p>'
                '<p class="mapa-l">%s<span class="toca">Toca un país</span></p>%s'
                % (_cab(l), len(REJILLA[0]), "".join(celdas), _html.escape(PAIS[prim]),
                   _t(ps[prim][0]), ley, _pie(l)))
    if tipo == "fechas":
        fs = "".join('<li style="--i:%d"><time>%s</time><span>%s</span></li>' % (i, _t(f[0]), _t(f[1]))
                     for i, f in enumerate(l["fechas"]))
        return '%s<ol class="fechas">%s</ol>%s' % (_cab(l), fs, _pie(l))
    if tipo == "lista":
        ps = "".join('<li style="--i:%d">%s<span>%s</span></li>' % (i, _ico("check"), _t(p))
                     for i, p in enumerate(l["puntos"]))
        return '%s<ul class="lista">%s</ul>%s' % (_cab(l), ps, _pie(l))
    if tipo == "cita":
        return ('%s<blockquote class="cita">%s</blockquote><p class="cita-a">%s</p>%s'
                % (_cab(l), _t(l["texto"]), _t(l["autor"]), _pie(l)))
    raise SystemExit("grafico: tipo de lámina sin pintor: %r" % tipo)


def render(g, sec, sid):
    """HTML de la historia. `sec` es la clave de seccion (da el color) y `sid`
    el ancla del asunto."""
    n = len(g["laminas"])
    barras = "<i></i>" * n
    lams = "".join(
        '<section class="lam lam-%s%s" data-i="%d" aria-label="Lámina %d de %d">%s</section>'
        % (l["tipo"], " on" if i == 0 else "", i, i + 1, n, _lamina(l))
        for i, l in enumerate(g["laminas"]))
    fle_i = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
             'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14.500 6l-6 6 6 6"/></svg>')
    fle_d = fle_i.replace("M14.500 6l-6 6 6 6", "M9.500 6l6 6-6 6")
    return (
        '<div class="hist" id="h-%s" data-hist data-n="%d" style="--hc:var(--%s)" role="group" '
        'aria-roledescription="carrusel" aria-label="%s" tabindex="0">'
        '<div class="hist-bar" aria-hidden="true">%s</div>'
        '<p class="hist-tt"><span>En imágenes</span>%s</p>'
        '<div class="hist-esc">%s</div>'
        '<div class="hist-nav"><button type="button" class="hist-b prev" aria-label="Lámina anterior">%s</button>'
        '<span class="hist-c">1 / %d</span>'
        '<button type="button" class="hist-b next" aria-label="Lámina siguiente">%s</button></div>'
        '<p class="hist-f">%s</p></div>'
        % (sid, n, sec, _html.escape(_plano(g["titulo"])), barras, _t(g["titulo"]), lams,
           fle_i, n, fle_d, _t(g["fuente"])))


def texto(g):
    """Todo el texto de un grafico, para el buscador y para las reglas."""
    out = [g.get("titulo", ""), g.get("fuente", "")]
    for l in g.get("laminas", []):
        for k in ("antetitulo", "titulo", "texto", "pie", "autor"):
            out.append(l.get(k, ""))
        out += [c[1] for c in l.get("cifras", [])]
        out += ["%s %s" % (p[1], p[2]) for p in l.get("pasos", [])]
        out += ["%s %s" % (f[0], f[1]) for f in l.get("fechas", [])]
        out += list(l.get("puntos", []))
        out += ["%s %s" % (p["nombre"], p["texto"]) for p in l.get("paradas", [])]
        for nv in l.get("niveles", []):
            out += ["%s %s" % (n.get("t", ""), n.get("s", "")) for n in nv.get("nodos", [])]
        out += [v[0] for v in (l.get("paises") or {}).values()]
    return " ".join(str(x) for x in out if x)


CSS = """
/* ── historia en laminas (grafico.py) ── */
.hist{--oro:#e3c27a;position:relative;margin:6px 0 26px;padding:14px 16px 12px;border-radius:18px;overflow:hidden;
color:#f4f6fa;background:radial-gradient(120% 70% at 85% -10%,color-mix(in srgb,var(--hc) 55%,transparent),transparent 62%),
radial-gradient(90% 60% at -10% 110%,rgba(227,194,122,.16),transparent 60%),linear-gradient(165deg,#0a1626 0%,#0d2037 55%,#081220 100%);
box-shadow:0 18px 40px -22px rgba(4,12,24,.75),inset 0 0 0 1px rgba(255,255,255,.07);outline:none;
-webkit-tap-highlight-color:transparent;touch-action:pan-y}
.hist::before{content:"";position:absolute;inset:0;pointer-events:none;opacity:.5;
background:repeating-linear-gradient(0deg,rgba(255,255,255,.035) 0 1px,transparent 1px 28px),
repeating-linear-gradient(90deg,rgba(255,255,255,.035) 0 1px,transparent 1px 28px);
-webkit-mask-image:radial-gradient(90% 80% at 50% 40%,#000 30%,transparent 100%);mask-image:radial-gradient(90% 80% at 50% 40%,#000 30%,transparent 100%)}
.hist:focus-visible{box-shadow:0 0 0 3px var(--oro)}
.hist *{box-sizing:border-box}
.hist p,.hist li,.hist blockquote{text-align:left;hyphens:manual;-webkit-hyphens:manual;margin:0}
.hist-bar{position:relative;display:flex;gap:5px;margin:0 0 12px}
.hist-bar i{flex:1;height:3px;border-radius:3px;background:rgba(255,255,255,.2);overflow:hidden;position:relative}
.hist-bar i.ya{background:rgba(255,255,255,.85)}
.hist-bar i.on{background:var(--oro)}
.hist-tt{position:relative;font:700 10.5px/1.3 var(--san);letter-spacing:.15em;text-transform:uppercase;color:rgba(244,246,250,.62);
margin:0 0 2px!important;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hist-tt span{color:var(--oro);margin-right:9px}
.hist-esc{position:relative;display:grid;min-height:380px}
.hist .lam{grid-area:1/1;display:flex;flex-direction:column;justify-content:center;padding:14px 2px 10px;
visibility:hidden;opacity:0;transition:opacity .28s ease}
.hist .lam.on{visibility:visible;opacity:1}
.lam-k{font:700 10.5px/1.3 var(--san);letter-spacing:.18em;text-transform:uppercase;color:var(--oro);margin:0 0 8px!important}
.lam-t{font:800 clamp(24px,7.2vw,31px)/1.08 var(--san);letter-spacing:-.022em;color:#fff;margin:0 0 14px!important;text-wrap:balance}
.lam-x{font:400 17px/1.45 var(--ser);color:rgba(244,246,250,.9)}
.lam-p{font:500 11.5px/1.4 var(--san);color:rgba(244,246,250,.55);margin-top:14px!important}
.g-ico{width:24px;height:24px;display:block}
/* portada */
.lam-icoG{position:relative;width:112px;height:112px;margin:0 0 18px;display:grid;place-items:center;color:var(--oro)}
.lam-icoG .g-ico{width:66px;height:66px;filter:drop-shadow(0 0 14px rgba(227,194,122,.55))}
.lam-icoG span{position:absolute;inset:0;border-radius:50%;border:1px solid rgba(227,194,122,.45);
box-shadow:0 0 0 14px rgba(227,194,122,.06),inset 0 0 34px rgba(227,194,122,.16)}
.lam-portada{position:relative}
.lam-portada::before{content:"";position:absolute;left:-16px;right:-16px;bottom:-12px;height:46%;pointer-events:none;
background:repeating-linear-gradient(90deg,rgba(227,194,122,.22) 0 1px,transparent 1px 34px),
repeating-linear-gradient(0deg,rgba(227,194,122,.22) 0 1px,transparent 1px 34px);
transform:perspective(340px) rotateX(64deg);transform-origin:50% 100%;
-webkit-mask-image:linear-gradient(to top,rgba(0,0,0,.85),transparent 92%);mask-image:linear-gradient(to top,rgba(0,0,0,.85),transparent 92%)}
.lam-portada>*{position:relative}
/* cifras */
.cif-g{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.cif-g.n1,.cif-g.n3{grid-template-columns:1fr}
.cif-g.n3 .cif1{display:grid;grid-template-columns:minmax(96px,auto) 1fr;align-items:center;gap:14px;padding:12px 16px}
.cif1{padding:15px 14px 13px;border-radius:14px;background:rgba(255,255,255,.055);box-shadow:inset 0 0 0 1px rgba(255,255,255,.09)}
.cif1 b{display:block;font:800 clamp(38px,12.5vw,54px)/1 var(--san);letter-spacing:-.035em;font-variant-numeric:tabular-nums;
background:linear-gradient(180deg,#fff 20%,var(--oro) 115%);-webkit-background-clip:text;background-clip:text;color:transparent}
.cif-g.n3 .cif1 b{font-size:clamp(34px,10.5vw,44px)}
.cif1 span{display:block;font:500 13.5px/1.3 var(--san);color:rgba(244,246,250,.82);margin-top:7px}
.cif-g.n3 .cif1 span{margin-top:0}
/* pasos */
.pasos,.fechas,.lista{list-style:none;margin:0;padding:0}
.pasos li{position:relative;display:grid;grid-template-columns:42px 1fr;gap:13px;padding:0 0 15px}
.pasos li:last-child{padding-bottom:0}
.pasos li::before{content:"";position:absolute;left:20.5px;top:42px;bottom:0;width:1px;background:linear-gradient(var(--oro),rgba(227,194,122,.15))}
.pasos li:last-child::before{display:none}
.p-ico{width:42px;height:42px;border-radius:50%;display:grid;place-items:center;color:var(--oro);
background:rgba(227,194,122,.1);box-shadow:inset 0 0 0 1px rgba(227,194,122,.5)}
.pasos b{display:block;font:700 15.5px/1.25 var(--san);color:#fff;margin:2px 0 2px}
.pasos div span{display:block;font:400 14.5px/1.38 var(--ser);color:rgba(244,246,250,.82)}
/* arbol */
.arbol{display:flex;flex-direction:column;gap:0}
.nv{position:relative;padding:0 0 12px}
.nv:last-child{padding-bottom:0}
.nv:not(:last-child)::after{content:"";position:absolute;left:50%;bottom:1px;width:1px;height:11px;background:rgba(227,194,122,.7)}
.nv-e{display:block;text-align:center;font:700 9.5px/1.2 var(--san);letter-spacing:.16em;text-transform:uppercase;color:rgba(244,246,250,.6);margin:0 0 6px}
.nv-n{display:flex;gap:8px;justify-content:center;flex-wrap:wrap}
.nodo{position:relative;flex:1 1 0;min-width:0;max-width:100%;padding:7px 10px;border-radius:11px;text-align:center;
background:rgba(255,255,255,.06);box-shadow:inset 0 0 0 1px rgba(255,255,255,.12)}
.nodo.si{background:rgba(227,194,122,.1);box-shadow:inset 0 0 0 1px rgba(227,194,122,.6)}
.nodo b{display:block;font:700 14px/1.22 var(--san);color:#fff}
.nodo span{display:block;font:400 12.5px/1.3 var(--san);color:rgba(244,246,250,.75);margin-top:2px}
.nodo i{display:inline-block;font:800 8.5px/1 var(--san);font-style:normal;letter-spacing:.1em;text-transform:uppercase;
color:#0a1626;background:var(--oro);padding:3px 6px;border-radius:5px;margin:0 0 5px}
.nv.fichas .nv-n{gap:6px}
.nv.fichas .nodo{flex:0 1 auto;padding:5px 9px;border-radius:99px}
.nv.fichas .nodo b{font:600 12px/1.2 var(--san)}
/* mapa */
.mapa-g{display:grid;grid-template-columns:repeat(var(--cols),1fr);gap:4px;width:100%;max-width:236px;margin:0 auto}
.mapa-g>span,.mapa-g>button{aspect-ratio:1;border-radius:7px}
.mapa-g .pa{display:grid;place-items:center;font:700 10.5px/1 var(--san);letter-spacing:.02em;color:rgba(244,246,250,.42);
background:rgba(255,255,255,.055);border:0;padding:0}
.mapa-g button.pa{cursor:pointer;color:#0a1626}
.mapa-g button.a{background:var(--oro);box-shadow:0 0 16px rgba(227,194,122,.55)}
.mapa-g button.b{background:#9fd0ff;box-shadow:0 0 12px rgba(159,208,255,.35)}
.mapa-g button.sel{outline:2px solid #fff;outline-offset:1px}
.mapa-n{font:400 14.5px/1.38 var(--ser);color:rgba(244,246,250,.9);margin:10px 0 0!important;min-height:4.14em}
.mapa-n b{font-family:var(--san);font-weight:700;color:#fff}
.mapa-l{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center;font:500 11.5px/1.2 var(--san);color:rgba(244,246,250,.7);margin-top:8px!important}
.ley i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:6px;vertical-align:-1px}
.ley.a i{background:var(--oro)}.ley.b i{background:#9fd0ff}
.mapa-l .toca{margin-left:auto;color:rgba(244,246,250,.45)}
/* fechas */
.fechas li{position:relative;display:grid;grid-template-columns:74px 1fr;gap:12px;padding:0 0 12px 16px}
.fechas li:last-child{padding-bottom:0}
.fechas li::before{content:"";position:absolute;left:0;top:5px;width:9px;height:9px;border-radius:50%;background:var(--oro);box-shadow:0 0 0 4px rgba(227,194,122,.16)}
.fechas li::after{content:"";position:absolute;left:4px;top:16px;bottom:-4px;width:1px;background:rgba(227,194,122,.4)}
.fechas li:last-child::after{display:none}
.fechas time{font:700 12.5px/1.3 var(--san);letter-spacing:.02em;color:var(--oro);font-variant-numeric:tabular-nums}
.fechas span{font:400 14.5px/1.36 var(--ser);color:rgba(244,246,250,.9)}
/* lista */
.lista li{display:grid;grid-template-columns:24px 1fr;gap:11px;padding:0 0 11px;align-items:start}
.lista li:last-child{padding-bottom:0}
.lista .g-ico{width:22px;height:22px;color:var(--oro);margin-top:1px}
.lista span{font:400 15.5px/1.36 var(--ser);color:rgba(244,246,250,.93)}
/* cita */
.cita{font:600 21px/1.3 var(--ser);color:#fff;border-left:3px solid var(--oro);padding-left:15px}
.cita-a{font:500 12.5px/1.3 var(--san);color:rgba(244,246,250,.65);margin-top:10px!important}
/* navegacion */
.hist-nav{position:relative;display:flex;align-items:center;justify-content:space-between;margin-top:8px}
.hist-b{all:unset;cursor:pointer;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;color:#fff;
background:rgba(255,255,255,.09);box-shadow:inset 0 0 0 1px rgba(255,255,255,.14)}
.hist-b svg{width:20px;height:20px}
.hist-b.next{background:var(--oro);color:#0a1626;box-shadow:none}
.hist-b[disabled]{opacity:.28;cursor:default}
.hist-b:focus-visible{outline:2px solid #fff;outline-offset:2px}
.hist-c{font:700 12px/1 var(--san);letter-spacing:.14em;color:rgba(244,246,250,.7);font-variant-numeric:tabular-nums}
.hist-f{position:relative;font:400 10.5px/1.35 var(--san);color:rgba(244,246,250,.45);margin-top:8px!important}
/* sin JavaScript, y al imprimir: todas las laminas, una debajo de otra */
.hist:not(.js) .hist-esc{display:block;min-height:0}
.hist:not(.js) .lam{visibility:visible;opacity:1;padding:16px 2px;border-top:1px solid rgba(255,255,255,.12)}
.hist:not(.js) .hist-nav,.hist:not(.js) .hist-bar{display:none}
/* movimiento: entra al activarse la lamina y se apaga si el lector lo pide */
@media(prefers-reduced-motion:no-preference){
.hist.js .lam.on>*{animation:g-sube .5s cubic-bezier(.2,.7,.2,1) both}
.hist.js .lam.on>*:nth-child(2){animation-delay:.06s}.hist.js .lam.on>*:nth-child(3){animation-delay:.12s}
.hist.js .lam.on>*:nth-child(4){animation-delay:.18s}.hist.js .lam.on>*:nth-child(5){animation-delay:.24s}
.hist.js .lam.on [style*="--i"]{animation:g-sube .5s cubic-bezier(.2,.7,.2,1) both;animation-delay:calc(.14s + var(--i)*.09s)}
.hist.js .lam.on .lam-icoG span{animation:g-late 2.6s ease-in-out infinite}
.hist.js .lam.on .pasos li::before{animation:g-traza .55s ease-out both;animation-delay:calc(.3s + var(--i)*.09s);transform-origin:top}
}
@keyframes g-sube{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
@keyframes g-late{0%,100%{box-shadow:0 0 0 14px rgba(227,194,122,.06),inset 0 0 34px rgba(227,194,122,.16)}
50%{box-shadow:0 0 0 22px rgba(227,194,122,.02),inset 0 0 44px rgba(227,194,122,.26)}}
@keyframes g-traza{from{transform:scaleY(0)}to{transform:scaleY(1)}}
@media(min-width:701px){.hist{max-width:430px;margin-left:auto;margin-right:auto;padding:18px 20px 14px}}
@media print{.hist{background:#fff!important;color:#000;box-shadow:none;border:1px solid #bbb}
.hist .lam{visibility:visible;opacity:1;display:block;border-top:1px solid #ccc;padding:10px 0}
.hist-esc{display:block;min-height:0}.hist-nav,.hist-bar,.hist::before{display:none}
.hist p,.hist b,.hist span,.hist li,.hist time{color:#000!important;-webkit-text-fill-color:#000;background:none!important}}

/* recorrido: la maqueta 3D. Sin la clase rec3d es una lista; con ella, lienzo, panel y pestanas */
.lam-recorrido{justify-content:flex-start!important}
.hist .lam{min-width:0}.rec{min-width:0;max-width:100%}
.rec-vista,.rec-panel,.rec-pest{display:none}
.js .rec{display:flex;flex-direction:column;flex:1 1 auto}
.lam-recorrido .lam-t{font-size:clamp(19px,5.7vw,24px);margin-bottom:10px!important}
.js .rec-vista{display:block;position:relative;flex:1 1 248px;min-height:248px;border-radius:14px;overflow:hidden;background:#0a1626;
box-shadow:inset 0 0 0 1px rgba(255,255,255,.09);touch-action:pan-y}
.js .rec-lista{display:none}
.rec-plano{position:absolute;inset:0;width:100%;height:100%;transition:opacity .5s ease}
.rp-disco{fill:rgba(255,255,255,.035);stroke:rgba(255,255,255,.1)}.rp-plaza{fill:none;stroke:rgba(120,190,255,.45)}
.rp-ruta{fill:none;stroke:var(--oro);stroke-width:2;stroke-linecap:round}.rp-punta{fill:var(--oro)}
.rec-nodo{cursor:pointer}.rec-nodo circle{fill:#0d1d33;stroke:var(--oro);stroke-width:1.5;transition:fill .2s}
.rec-nodo text{font:800 13px var(--san);fill:var(--oro);transition:fill .2s}
.rec-nodo.sel circle{fill:var(--oro)}.rec-nodo.sel text{fill:#0a1626}
.rec3d .rec-plano{opacity:0;pointer-events:none}
.rec-lienzo{opacity:0;transition:opacity .6s ease}.rec3d .rec-lienzo{opacity:1}
.rec-cargando .rec-vista::before{content:"Cargando la maqueta";position:absolute;left:12px;top:10px;z-index:3;font:700 9.5px/1 var(--san);letter-spacing:.14em;text-transform:uppercase;color:rgba(244,246,250,.5)}
@media print{.js .rec-lista{display:grid!important}.js .rec-vista,.js .rec-panel,.js .rec-pest{display:none!important}}
.rec-lienzo{position:absolute;inset:0;z-index:1}
.rec-lienzo canvas{display:block;width:100%;height:100%;outline:none}
.rec-vista::after{content:"";position:absolute;inset:0;pointer-events:none;border-radius:14px;
box-shadow:inset 0 0 26px 6px rgba(10,22,38,.85)}
.rec-chapas{position:absolute;inset:0;pointer-events:none;z-index:2}
.rec-ch{position:absolute;left:0;top:0;width:26px;height:26px;padding:0;border-radius:50%;cursor:pointer;pointer-events:auto;
border:1.5px solid var(--oro);background:rgba(10,22,38,.82);color:var(--oro);font:800 12px/1 var(--san);
transition:background .2s,color .2s,box-shadow .2s;will-change:transform}
.rec-ch.sel{background:var(--oro);color:#0a1626;box-shadow:0 0 0 5px rgba(227,194,122,.22)}
.rec-bt{position:absolute;z-index:3;bottom:9px;padding:6px 11px;border-radius:99px;cursor:pointer;
font:700 10.5px/1 var(--san);letter-spacing:.08em;text-transform:uppercase;
border:1px solid rgba(255,255,255,.22);background:rgba(10,22,38,.72);color:#f4f6fa;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}
.rec-todo{left:9px}.rec-auto{right:9px;border-color:var(--oro);color:var(--oro)}
.rec-auto.on{background:var(--oro);color:#0a1626}
.rec-bt[hidden]{display:none}
.js .rec-panel{display:block;min-height:84px;margin:11px 0 0!important;font:400 14.5px/1.42 var(--ser)}
.rec-panel b{display:block;font:800 16px/1.2 var(--san);color:#fff;margin-bottom:4px}
.rec-panel b:empty{display:none}
.rec-panel span{display:block;color:rgba(244,246,250,.88)}
.js .rec-pest{display:flex;gap:6px;margin-top:9px;overflow-x:auto;scrollbar-width:none;padding:0 26px 2px 0;
-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 30px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 30px),transparent)}
.rec-pest::-webkit-scrollbar{display:none}
.rec-pest button{flex:0 0 auto;display:flex;align-items:center;gap:6px;padding:5px 10px 5px 5px;border-radius:99px;cursor:pointer;
border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.05);color:rgba(244,246,250,.82);font:600 12px/1 var(--san);white-space:nowrap}
.rec-pest button i{display:grid;place-items:center;width:19px;height:19px;border-radius:50%;font:800 10.5px/1 var(--san);font-style:normal;
background:rgba(227,194,122,.16);color:var(--oro)}
.rec-pest button.sel{border-color:var(--oro);background:rgba(227,194,122,.14);color:#fff}
.rec-pest button.sel i{background:var(--oro);color:#0a1626}
.rec-lista{list-style:none;counter-reset:rec;margin:0;padding:0;display:grid;gap:11px}
.rec-lista li{counter-increment:rec;position:relative;padding-left:38px}
.rec-lista li::before{content:counter(rec);position:absolute;left:0;top:1px;width:26px;height:26px;border-radius:50%;display:grid;place-items:center;
border:1.5px solid var(--oro);color:var(--oro);font:800 12px/1 var(--san)}
.rec-lista b{display:block;font:800 15px/1.25 var(--san);color:#fff}
.rec-lista span{font:400 14px/1.4 var(--ser);color:rgba(244,246,250,.86)}
"""

JS = r"""
(function(){
 var quieto=!window.matchMedia||!window.matchMedia("(prefers-reduced-motion: no-preference)").matches;
 function cuenta(b){
  if(b.getAttribute("data-hecho"))return;b.setAttribute("data-hecho","1");
  var crudo=b.getAttribute("data-num")||"";
  if(quieto||!/^\d{1,3}(\.\d{3})*$|^\d+$/.test(crudo))return;
  var fin=parseInt(crudo.replace(/\./g,""),10),t0=null,dur=850;
  if(!(fin>3))return;
  function fmt(n){return String(n).replace(/\B(?=(\d{3})+(?!\d))/g,".");}
  function paso(t){if(t0===null)t0=t;var k=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-k,3);
   b.textContent=fmt(Math.round(fin*e));if(k<1)requestAnimationFrame(paso);else b.textContent=crudo;}
  b.textContent="0";requestAnimationFrame(paso);}
 function monta(h){
  if(h.getAttribute("data-ok"))return;h.setAttribute("data-ok","1");
  var ls=[].slice.call(h.querySelectorAll(".lam")),bs=[].slice.call(h.querySelectorAll(".hist-bar i")),
      prev=h.querySelector(".prev"),next=h.querySelector(".next"),cont=h.querySelector(".hist-c"),i=0,n=ls.length,recs=[];
  function pinta(){
   ls.forEach(function(l,k){var on=k===i;l.classList.toggle("on",on);l.setAttribute("aria-hidden",on?"false":"true");});
   bs.forEach(function(b,k){b.className=k<i?"ya":k===i?"on":"";});
   cont.textContent=(i+1)+" / "+n;prev.disabled=i===0;next.disabled=i===n-1;
   [].forEach.call(ls[i].querySelectorAll("b[data-num]"),cuenta);
   recs.forEach(function(f){f();});}
  function ir(d){var j=Math.max(0,Math.min(n-1,i+d));if(j!==i){i=j;pinta();}}
  prev.onclick=function(e){e.stopPropagation();ir(-1);};
  next.onclick=function(e){e.stopPropagation();ir(1);};
  // como una historia: tocar la mitad derecha avanza y la izquierda retrocede
  h.querySelector(".hist-esc").addEventListener("click",function(e){
   if(e.target.closest("a,button,.rec-vista,.rec-pest"))return;
   var r=this.getBoundingClientRect();ir(e.clientX-r.left>r.width*.4?1:-1);});
  var x0=null,y0=null;
  h.addEventListener("touchstart",function(e){x0=e.touches[0].clientX;y0=e.touches[0].clientY;},{passive:true});
  h.addEventListener("touchend",function(e){if(x0===null)return;
   var dx=e.changedTouches[0].clientX-x0,dy=e.changedTouches[0].clientY-y0;x0=null;
   if(Math.abs(dx)>44&&Math.abs(dx)>Math.abs(dy)*1.4)ir(dx<0?1:-1);},{passive:true});
  h.addEventListener("keydown",function(e){if(e.key==="ArrowRight"){ir(1);e.preventDefault();}
   else if(e.key==="ArrowLeft"){ir(-1);e.preventDefault();}});
  // mapa: tocar un pais cambia la nota de debajo
  [].forEach.call(h.querySelectorAll(".lam-mapa"),function(m){
   var nota=m.querySelector(".mapa-n"),bots=[].slice.call(m.querySelectorAll("button.pa"));
   function sel(b){bots.forEach(function(x){x.classList.toggle("sel",x===b);});
    nota.innerHTML="";var s=document.createElement("b");s.textContent=b.getAttribute("data-pais")+".";
    nota.appendChild(s);nota.appendChild(document.createTextNode(" "+b.getAttribute("data-nota")));}
   bots.forEach(function(b){b.addEventListener("click",function(e){e.stopPropagation();sel(b);});});
   var ini=m.querySelector("button.pa[data-ini]")||bots[0];if(ini)ini.classList.add("sel");});
  // recorrido: la maqueta 3D. El motor (three.js) solo se pide cuando la lamina esta a la vista,
  // y nunca si el lector ha pedido reducir movimiento: en ese caso se queda la lista.
  [].forEach.call(h.querySelectorAll(".rec"),function(r){
   var d;try{d=JSON.parse(r.getAttribute("data-rec"));}catch(e){return;}
   var lam=r.closest(".lam"),pn=r.querySelector(".rec-panel"),pb=pn.querySelector("b"),px=pn.querySelector("span"),
       guia=px.textContent,pest=[].slice.call(r.querySelectorAll(".rec-pest button")),
       nodos=[].slice.call(r.querySelectorAll(".rec-nodo")),
       bTodo=r.querySelector(".rec-todo"),bAuto=r.querySelector(".rec-auto"),api=null,estado="",sel=-1,auto=null,ala=false;
   function marca(k){sel=k;
    pest.forEach(function(b,j){var on=j===k;b.classList.toggle("sel",on);b.setAttribute("aria-selected",on?"true":"false");
     if(on&&b.parentNode.scrollWidth>b.parentNode.clientWidth)b.parentNode.scrollLeft=b.offsetLeft-b.parentNode.clientWidth/2+b.offsetWidth/2;});
    nodos.forEach(function(g,j){g.classList.toggle("sel",j===k);});
    if(k<0){pb.textContent="";px.textContent=guia;}
    else{pb.textContent=(k+1)+". "+d.paradas[k].nombre;px.textContent=d.paradas[k].texto;}
    bTodo.hidden=k<0;}
   function para(){if(auto){clearInterval(auto);auto=null;bAuto.classList.remove("on");bAuto.textContent="Ver el recorrido";}}
   function elige(k,solo){if(!solo)para();marca(k);if(api)api.ve(k);}
   pest.forEach(function(b,j){b.addEventListener("click",function(e){e.stopPropagation();elige(j);});});
   nodos.forEach(function(g,j){g.addEventListener("click",function(e){e.stopPropagation();elige(j);});});
   bTodo.addEventListener("click",function(e){e.stopPropagation();elige(-1);});
   bAuto.addEventListener("click",function(e){e.stopPropagation();
    if(auto){para();return;}
    var k=0;elige(0,true);bAuto.classList.add("on");bAuto.textContent="Parar";
    auto=setInterval(function(){k++;if(k>=d.paradas.length){para();elige(-1,true);}else elige(k,true);},4300);});
   function vigila(){var on=lam.classList.contains("on");
    if(on&&ala&&!estado&&!quieto)carga();
    if(!on)para();
    if(api)api.activa(on&&ala&&!document.hidden);}
   function carga(){estado="cargando";r.classList.add("rec-cargando");
    import("./"+d.modulo).then(function(m){
      return m.monta(r,{paradas:d.paradas,modelos:d.modelos},{alElegir:function(k){elige(k);},
       alFallar:function(){estado="fallo";api=null;r.classList.remove("rec3d");}});})
     .then(function(a){api=a;estado="ok";r.classList.remove("rec-cargando");r.classList.add("rec3d");
      r.__rec=a;if(sel>=0)a.ve(sel,true);vigila();})
     .catch(function(e){estado="fallo";r.classList.remove("rec-cargando");r.classList.remove("rec3d");
      if(window.console)console.warn("recorrido 3D no disponible:",e&&e.message);});}
   if("IntersectionObserver" in window){new IntersectionObserver(function(es){ala=es[0].isIntersecting;vigila();},
     {rootMargin:"160px 0px"}).observe(h);}else ala=true;
   document.addEventListener("visibilitychange",vigila);
   recs.push(vigila);});
  h.classList.add("js");pinta();}
 function todas(){[].forEach.call(document.querySelectorAll("[data-hist]"),monta);}
 if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",todas);else todas();
})();
"""


if __name__ == "__main__":
    print("Tipos de lámina:", ", ".join(TIPOS))
    print("Iconos (%d):" % len(ICONOS), ", ".join(sorted(ICONOS)))
