# -*- coding: utf-8 -*-
"""Registro de incidentes. Desde la edicion 012 NO se reescribe entero cada lunes.

Los incidentes viven en banco.json, que es acumulado y persistente: un caso que
entra en una edicion se ACTUALIZA en las siguientes (campo act) en lugar de
volver a ser rechazado por antiguo. Ese era el fallo que enterraba historias que
se desarrollan a lo largo de meses, como la campana contra controladores de
refrigeracion: agosto de 2026 en economatos militares de Estados Unidos con el
hecho confirmado y la causa sin determinar, octubre en Francia, noviembre en el
resto de Europa. Tres capitulos de lo mismo que la ventana de una semana no
permitia enlazar.

Lo que si se reescribe cada lunes es este fichero: BULOS y LAGUNAS.

LA REGLA DE ADMISION YA NO ES UNA PUERTA, ES UNA ETIQUETA
---------------------------------------------------------
Nada se queda fuera por no estar confirmado oficialmente. Todo incidente con
consecuencia material entra, y cada uno declara DOS niveles de confirmacion que
son preguntas distintas y que antes se confundian:

  hecho: que el incidente ocurrio      oficial | prensa | atribuido
  causa: que la causa fue un ataque    oficial | prensa | atribuido | desconocida

Ejemplo de por que son dos campos: en agosto de 2026 el Departamento de Defensa
de Estados Unidos confirmo por escrito el corte de refrigeracion en siete
economatos, y Fort Huachuca publico que todos los congeladores entraron en modo
desescarche. El hecho, oficial. La causa, desconocida hasta que Reuters publico
el 29 de octubre que el Pentagono lo trataba como presunto ciberataque. Con un
solo campo no habia forma de contarlo, y era la mejor entrada posible.

Lo estricto se mantiene en un solo sitio: el campo obl, el de obligaciones. Ahi
no se afirma que algo dispara un plazo de notificacion sobre una noticia de
prensa, porque es donde un cliente actua.

CIFRAS
------
El dinero y los afectados van con etiqueta de origen propia, separada del hecho,
porque es donde mas se rompe la veracidad: entidad, regulador, judicial, prensa,
atacante, tercero o ninguna.

DOS NIVELES DE DETALLE
----------------------
detalle = "ficha" para los casos desarrollados de la edicion, entre cinco y ocho.
detalle = "tabla" para el resto, que van en la tabla larga filtrable con entidad,
pais, sector, vector, cifra, nivel de confirmacion y enlace. El enlace es
obligatorio en los dos.

web.py ABORTA ante cualquier campo invalido. Es deliberado: se parchea la
entrada, no la salida.
"""
import datetime as _dt
import json as _json
import os as _os

SECTORES = {
 "adm":  ("Administración pública",     "#C62828"),
 "fin":  ("Banca y seguros",            "#00796B"),
 "tec":  ("Tecnología y defensa",       "#1565C0"),
 "tra":  ("Transporte y logística",     "#6A1B9A"),
 "ene":  ("Energía y agua",             "#E65100"),
 "tel":  ("Telecomunicaciones",         "#00695C"),
 "san":  ("Sanidad",                    "#AD1457"),
 "edu":  ("Educación e investigación",  "#455A64"),
 "com":  ("Distribución y comercio",    "#5D4037"),
 "ind":  ("Industria y alimentación",   "#827717"),
 "def":  ("Defensa y seguridad",        "#3E2723"),
}

TIPOS = {
 "ran": ("Ransomware",             "#C62828"),
 "rgpd":("Brecha RGPD",            "#1565C0"),
 "cont":("Continuidad de negocio", "#E65100"),
 "sum": ("Cadena de suministro",   "#6A1B9A"),
 "acc": ("Acceso no autorizado",   "#AD1457"),
 "ot":  ("Sabotaje industrial",    "#00695C"),
 "frau":("Fraude y robo de fondos","#00796B"),
 "mul": ("Sanción firme",          "#4527A0"),
}

# Vector o causa raiz. Es el filtro que convierte el registro en argumento
# comercial: poder pedir "todo lo que entro por credenciales por defecto".
# Anadido el 09/11/2026: "hum", error humano al enviar o publicar. Hacia falta y
# su ausencia estaba contaminando el filtro. El caso que lo obligo es la sancion
# polaca de la edicion 012: el regulador publica el mecanismo con todo detalle,
# una empleada adjunta un fichero por error y queda publicado en la plataforma.
# Eso no es un error de configuracion ni es "sin determinar". Meterlo en "cfg"
# habria ensuciado el filtro que tiene que ser fiable; dejarlo en "desc" habria
# perdido un dato que la fuente si publica. Las entradas antiguas NO se
# reclasifican: solo se usa en los casos cuya fuente lo declare.
VECTORES = {
 "cred": ("Credenciales por defecto o débiles", "#B71C1C"),
 "exp":  ("Servicio de gestión expuesto",       "#E65100"),
 "eol":  ("Equipo o software en fin de vida",   "#4E342E"),
 "vul":  ("Vulnerabilidad conocida sin parche", "#C62828"),
 "zero": ("Vulnerabilidad de día cero",         "#6A1B9A"),
 "phi":  ("Phishing o ingeniería social",       "#1565C0"),
 "end":  ("Equipo de un empleado comprometido", "#00695C"),
 "ter":  ("Tercero o proveedor",                "#AD1457"),
 "int":  ("Persona de dentro",                  "#455A64"),
 "cfg":  ("Error de configuración",             "#827717"),
 "hum":  ("Error humano al enviar o publicar",  "#8D6E63"),
 "desc": ("Sin determinar",                     "#78909C"),
}

NIVELES_HECHO = {
 "oficial":   ("Confirmado oficialmente", "#1B5E20",
               "Lo confirma la entidad afectada, un regulador, un CERT oficial, "
               "una fiscalía o un juzgado."),
 "proveedor": ("Declarado por el fabricante", "#00695C",
               "Lo declara el fabricante del equipo o el proveedor del servicio, "
               "no la entidad afectada ni una autoridad. Suele ser la fuente que "
               "más detalle técnico da, y la que menos dice del alcance."),
 "prensa":    ("Publicado en prensa",     "#E65100",
               "Lo publica un medio solvente identificado, con enlace. Sin "
               "confirmación de la entidad ni de una autoridad."),
 "atribuido": ("Solo reivindicado",       "#B71C1C",
               "Lo afirma el atacante, un foro de filtraciones o una fuente "
               "única. Nadie más lo sostiene."),
}

NIVELES_CAUSA = dict(NIVELES_HECHO)
NIVELES_CAUSA["desconocida"] = ("Causa sin determinar", "#78909C",
    "Consta el hecho, pero nadie ha establecido todavía que la causa fuera un "
    "ataque. No es lo mismo que negarlo.")

ORIGENES = {
 "entidad":   "declarada por la entidad afectada",
 "regulador": "declarada por un regulador",
 "judicial":  "consta en actuaciones judiciales o fiscales",
 "prensa":    "estimada por prensa",
 "atacante":  "exigida o afirmada por el atacante",
 "tercero":   "calculada por un tercero",
 "ninguna":   "sin cifra",
}

_OBLIG = ("id", "ent", "pais", "sec", "conf", "url")
_FICHA = ("estado", "fecha", "sabe", "quien", "obl", "lec")
_RUTA  = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "banco.json")


def _mal(iid, msg):
    raise SystemExit("banco.json: el incidente %r %s" % (iid, msg))


def _valida(r):
    iid = r.get("id") or "<sin id>"
    for k in _OBLIG:
        if not str(r.get(k, "")).strip():
            _mal(iid, "no tiene %r, que es obligatorio." % k)
    if r["sec"] not in SECTORES:
        _mal(iid, "tiene el sector %r, que no está en SECTORES." % r["sec"])
    if not r.get("tips"):
        _mal(iid, "no declara ningún tipo.")
    for t in r["tips"]:
        if t not in TIPOS:
            _mal(iid, "tiene el tipo %r, que no está en TIPOS." % t)
    if not r.get("vec"):
        _mal(iid, "no declara vector. Si no se conoce, va ['desc'], que no es "
                  "lo mismo que dejarlo vacío.")
    for v in r["vec"]:
        if v not in VECTORES:
            _mal(iid, "tiene el vector %r, que no está en VECTORES." % v)
    if r.get("hecho") not in NIVELES_HECHO:
        _mal(iid, "tiene el nivel de confirmación del hecho %r. Válidos: %s."
                  % (r.get("hecho"), ", ".join(NIVELES_HECHO)))
    if r.get("causa") not in NIVELES_CAUSA:
        _mal(iid, "tiene el nivel de confirmación de la causa %r. Válidos: %s."
                  % (r.get("causa"), ", ".join(NIVELES_CAUSA)))
    # cifra_pag: lo efectivamente pagado tras reducciones. La columna lleva el
    # nominal, que es el que se cita, y esto va debajo. Decisión de David del
    # 03/11/2026.
    if str(r.get("cifra_pag", "")).strip() and not str(r.get("cifra", "")).strip():
        _mal(iid, "trae importe pagado pero no trae el nominal.")
    for campo, org in (("cifra", "cifra_org"), ("afec", "afec_org")):
        val = str(r.get(campo, "")).strip()
        o = r.get(org)
        if o not in ORIGENES:
            _mal(iid, "tiene %s=%r, que no es un origen válido. Válidos: %s."
                      % (org, o, ", ".join(ORIGENES)))
        if val and o == "ninguna":
            _mal(iid, "trae %s pero deja %s en 'ninguna'. Una cifra sin "
                      "procedencia no se publica." % (campo, org))
        if not val and o != "ninguna":
            _mal(iid, "no trae %s pero declara %s=%r." % (campo, org, o))
    try:
        _dt.date(*(int(x) for x in str(r["conf"]).split("-")))
    except Exception:
        _mal(iid, "no tiene fecha de confirmación válida en formato AAAA-MM-DD "
                  "(vino %r). El filtro de fechas depende de ella." % r.get("conf"))
    if r.get("detalle") not in ("ficha", "tabla"):
        _mal(iid, "tiene detalle=%r. Solo vale 'ficha' o 'tabla'." % r.get("detalle"))
    if r["detalle"] == "ficha":
        for k in _FICHA:
            if not str(r.get(k, "")).strip():
                _mal(iid, "es una ficha desarrollada y le falta %r." % k)
    if not isinstance(r.get("ed"), int):
        _mal(iid, "no declara en qué edición entró (campo ed, entero).")
    for k, v in r.items():
        if isinstance(v, str) and ("\u2013" in v or "\u2014" in v):
            _mal(iid, "lleva un guion largo en el campo %r. El boletín no los usa." % k)
    return r


def _carga():
    with open(_RUTA, encoding="utf-8") as f:
        d = _json.load(f)
    rs = d["incidentes"]
    vistos = set()
    for r in rs:
        r.setdefault("act", [])
        r.setdefault("cifra_pag", "")
        # retro: ficha reconstruida el 03/11/2026 desde ediciones ya
        # publicadas. conf_aprox: la fecha se dedujo del texto, no se
        # capturó en su día. Las dos se enseñan en la página: un dato
        # derivado que no se declara como tal es un dato falso.
        r.setdefault("retro", False)
        r.setdefault("conf_aprox", False)
        _valida(r)
        if r["id"] in vistos:
            _mal(r["id"], "está dos veces en el banco.")
        vistos.add(r["id"])
    # mas reciente primero; a igual fecha, las fichas antes que la tabla
    rs.sort(key=lambda r: (r["conf"], r["detalle"] == "ficha"), reverse=True)
    return rs


INCIDENTES = _carga()
FICHAS = [r for r in INCIDENTES if r["detalle"] == "ficha"]
TABLA  = [r for r in INCIDENTES if r["detalle"] == "tabla"]

# Comprobado y desmentido, o trampa de fecha que circula como actual.
# NO es la papelera de lo no confirmado: eso ahora entra al banco con
# su etiqueta. Aqui solo lo que es falso o lo que te hara contar de mas.
BULOS = [
 ('«La brecha de Amadeus afecta a más de 140 aerolíneas.»',
  "<b>Es de enero de 2019 y es la peor trampa del barrido, porque multiplica por diez la magnitud de un caso "
  "real y en curso.</b> Dos piezas que aparecen en primeras posiciones al buscar la brecha de Amadeus están "
  "publicadas el 16 y el 18 de <b>enero de 2019</b>, y tratan de un fallo de control de acceso distinto, que un "
  "investigador israelí encontró al reservar un vuelo: cambiando un parámetro se podía ver la reserva de "
  "cualquier pasajero. Amadeus dijo entonces que no había prueba de brecha y lo corrigió el 16 de enero de "
  "2019. <b>Por qué engaña:</b> las dos páginas sirven mobiliario de sitio de 2026, con avisos, banderolas y "
  "noticias laterales actuales, y se leen como de esta semana. Y las <b>141</b> no eran las afectadas: eran las "
  "que <b>usaban</b> el sistema en 2019. En el caso real de 2026, las confirmadas con declaración propia son "
  "<b>ocho</b> y las que reconocen afectación sin cifra, cinco o seis más."),
 ('«Iberia ha sufrido una brecha de datos en noviembre, dentro del caso Amadeus.»',
  "<b>Las dos cosas están mal: es de noviembre de 2025 y no tiene nada que ver con Amadeus.</b> Buscar hoy "
  "devuelve piezas que se leen como actuales y son de hace un año: la alerta es del 14 de noviembre de 2025 por "
  "un anuncio de venta en un foro, e Iberia empezó a notificar a clientes el <b>sábado 22 de noviembre de "
  "2025</b>, ocho días después. Es un incidente distinto, por una instancia de un producto de transferencia de "
  "ficheros de otro fabricante, con 77 GB reclamados de documentación técnica de dos modelos de avión y un "
  "actor distinto, que exigió 150.000 dólares. Iberia declaró que «la seguridad de los vuelos no se ha visto "
  "comprometida» y que notificó a varios reguladores españoles, incluida la AEPD. <b>Entra en este registro con "
  "fecha de 2025, y no se mezcla con el racimo de Amadeus bajo ningún concepto.</b>"),
 ('«La Comisión Europea ha confirmado que el ciberataque se hizo con una herramienta de IA llamada ARTEX.»',
  "<b>No lo ha confirmado, y es la sobreinterpretación más consecuente de la semana porque la cometen titulares "
  "de medios técnicos.</b> La Comisión dijo «una herramienta de IA de disponibilidad pública», su portavoz <b>se "
  "negó a nombrarla</b> y <b>no confirmó</b> que el origen fuera chino cuando se lo sugirió un periodista. El "
  "nombre procede de una advertencia de un equipo de respuesta del <b>5 de noviembre</b> sobre actores que usan "
  "esa herramienta contra entidades de la Unión, citada por un medio. Vincular las dos cosas es una "
  "<b>inferencia por proximidad temporal</b>, no un hallazgo confirmado, y así lo dice expresamente uno de los "
  "medios que lo cubre. En este registro el caso va con <b>vector sin determinar y herramienta no nombrada por "
  "la entidad</b>."),
 ('«El corte de la banca en línea de JPMorgan del 16 de noviembre fue el ciberataque.»',
  "<b>Desmentido por la propia entidad, y el bulo consiste en fundir dos sucesos distintos de la misma "
  "semana.</b> El <b>16 y 17 de noviembre</b> hubo clientes sin acceso a la banca en línea, y la entidad lo "
  "atribuyó a <b>un defecto de software en su equipamiento propio</b>; tanto el banco como la Casa Blanca "
  "afirmaron que <b>no fue un ciberataque</b>. El <b>19 de noviembre</b>, por separado, el banco reconoció que "
  "unos atacantes accedieron probablemente a «ciertos datos de mercadotecnia» en <b>proveedores</b> "
  "comprometidos. La entidad declaró expresamente que el corte del 16 <b>no guarda relación</b> con la brecha."),
 ('«Hay una brecha del estudio nacional de enfermedad inflamatoria intestinal que acaba de comunicarse.»',
  "<b>Es de junio de 2023, y la trampa es doble.</b> El pendiente arrastrado dos ediciones pedía fechar la "
  "página de un hospital universitario de Valladolid: <b>no tiene fecha de publicación</b>, su único dato "
  "temporal es plantilla de 2017, y el aviso homólogo de otra gerencia tampoco está fechado. La fecha está en "
  "el canal del encargado del tratamiento, cuya página para pacientes declara última actualización de <b>11 de "
  "julio de 2023</b> y sitúa la detección el <b>14 de junio de 2023</b>. Y la trampa fina: <b>el pie de esa "
  "misma página muestra una fecha del 20 de noviembre de 2026</b>, que es un artefacto de plantilla y hace que "
  "parezca de la semana pasada. Entre eso y dos avisos autonómicos sin fecha, el caso se habría publicado como "
  "actual. <b>Queda resuelto y no entra en la ventana.</b> Lo conservable del contenido: las dos gerencias lo "
  "describen como ciberataque intencionado y doloso, dicen que la información clínica no fue alterada ni "
  "eliminada, y <b>que notificaron a la AEPD tanto el encargado como el responsable</b>, que es un buen ejemplo "
  "doctrinal de notificación en cascada. Pero con fecha de 2023."),
 ('«El ataque al operador de la red eléctrica sueca es de noviembre de 2026.»',
  "<b>Es de octubre de 2025.</b> Aparece en primeras posiciones al buscar ciberataques a operadores eléctricos "
  "europeos, y la pieza original es del <b>27 de octubre de 2025</b>. Entra en este registro con esa fecha."),
 ('«Más de ocho millones de registros de una aerolínea japonesa de bajo coste.»',
  "<b>No verificado, y las fuentes japonesas describen otra cosa.</b> La cifra de 8,99 millones circula en un "
  "agregador. Lo que describen las fuentes del país es ransomware en un proveedor de nube con retraso en los "
  "correos de itinerario, <b>unos 1,89 millones de envíos afectados</b> y <b>fuga de datos personales no "
  "confirmada</b>, con fecha de 9 de octubre de 2026. Úsese 1,89 millones con esa procedencia, o no se use "
  "cifra."),
 ('«Los 250 millones de euros de Ahold Delhaize son de los ataques a la refrigeración.»',
  "<b>Sigue vigente sin cambio, y sigue incrustado en la cronología de una enciclopedia abierta.</b> No son de "
  "la campaña del frío. Junto con este, siguen vigentes y sin cambio: las preguntas frecuentes de una "
  "universidad alemana que son de 2022 y 2023; el ransomware de un hospital universitario francés «del 15 de "
  "noviembre» que es de 2019; y <b>los avisos de los tres fabricantes de equipos de frío, que son del 13 de "
  "agosto de 2026 y por tanto anteriores a la campaña</b>: que existan identificadores de vulnerabilidad de "
  "2026 para esos productos <b>no significa que la campaña los explotara</b>, y dos casas de investigación lo "
  "refuerzan esta semana al valorar la campaña como técnicamente simple, sin programa malicioso ni exploits "
  "nuevos."),
 ('«España figura entre los países afectados por la oleada de ataques a la refrigeración del 2 de noviembre.»',
  "<b>Sigue sin verificar, y ahora hay dos piezas más que lo sostienen sin prueba y una fuente oficial española "
  "que no lo sostiene.</b> Un recuento semanal de consultoría incluye a España entre once países, sin entidad, "
  "sin recuento y sin cifra. Y una casa de investigación menciona una intrusión reclamada por dos grupos en un "
  "supermercado español, basada en <b>la republicación archivada de un mensaje de un canal de mensajería</b>, y "
  "la valora ella misma como <b>no verificada</b>. Frente a eso, el <b>Centro Vasco de Ciberseguridad</b>, "
  "fuente oficial española, publicó el 11 de noviembre una nota sobre la campaña que nombra cinco Estados y "
  "seis cadenas y <b>no nombra ninguna entidad española afectada</b>. Se mantiene íntegro el criterio: <b>no se "
  "eleva a España a país afectado</b>. Lo único documentado del lado español sigue siendo un aviso preventivo "
  "del centro de ciberseguridad valenciano a 21 empresas, sin ningún ataque confirmado."),
 ('«Los rastreadores de ataques dicen que esta semana no ha pasado nada relevante.»',
  "<b>Cero falso, y es peor que un bulo.</b> El agregador que aparece en primeras posiciones con el rótulo de "
  "ataques de 2026 sirve entradas de <b>enero a agosto de 2025</b> y ninguna de noviembre de 2026. No es una "
  "afirmación falsa: es una ausencia falsa, que es más difícil de detectar y produce la conclusión contraria a "
  "la verdad."),
]

LAGUNAS = '<b>El registro crece en dieciocho entradas, suma doce actualizaciones y cierra cuatro pendientes arrastrados.</b> Cuatro fichas nuevas, catorce filas de tabla y una reclasificación que es el caso español de la semana. <b>La reclasificación primero, porque es la pieza que mejor enseña.</b> La ficha de <b>Renfe</b> pasa de fila de tabla a ficha desarrollada, porque la entidad ha publicado por primera vez las categorías de datos del acceso del 24 de septiembre y porque ha notificado a la AEPD y comunicado individualmente a los afectados. Y el contenido es incómodo: el 25 de septiembre Renfe dijo que lo afectado eran «principalmente nombres y correos» y <b>descartó expresamente el DNI y los datos de pago</b>; el 20 de noviembre dice que pudieron exponerse <b>DNI, contraseñas e historial de viajes</b>. Es el mejor ejemplo del año de por qué una primera comunicación de alcance no es una conclusión, y de cómo el artículo 34 se dispara cuando la evaluación cambia, no en la fecha del incidente. Avance de paso en un pendiente de dos ediciones: con el acceso datado el 24 de septiembre, <b>la hipótesis de que las tres entradas de ferrocarril español de esa misma fecha sean un único suceso se refuerza mucho</b>, pero no se fusionan, porque la conexión la sostiene un medio y no las entidades, y fusionar sobre prensa destruiría rastro. <b>Las cuatro fichas nuevas.</b> La <b>Comisión Europea</b>, que confirma por boca de su portavoz un ataque propio contra sus sistemas de recursos humanos y lo atribuye al uso indebido de una herramienta de IA de acceso público, detectado el 22 de octubre y confirmado el 26: es el primer caso en que una institución de la Unión atribuye por escrito un incidente propio a esa causa. <b>Crédit Mutuel Arkéa</b>, que reconoce operaciones fraudulentas y es el caso europeo del año para hablar del artículo 19 de DORA sin poder afirmar que se haya notificado. <b>Equinor</b>, por sector crítico y víctima reconocible, y porque su manejo del canal propio es el contraste exacto con el caso español de la misma semana. Y la sanción de <b>cinco millones de la autoridad francesa</b> por guardar contraseñas en claro, que trae lo que casi nunca se publica: la cadena de reducción de nueve a siete y a cinco millones. <b>Dos avisos de rigor sobre obligaciones, que es donde este registro no se relaja.</b> El primero: en el caso de la Comisión Europea el régimen aplicable <b>no es NIS2 ni el RGPD</b>, sino el reglamento de ciberseguridad de las instituciones y el reglamento de protección de datos de las instituciones, cuya autoridad es el Supervisor Europeo; y no consta notificación a nadie. El segundo: en Equinor, Noruega <b>no es Estado miembro</b>, la entidad dice haber contactado con «las autoridades nacionales de seguridad pertinentes» <b>sin nombrar ninguna</b>, y no se afirma notificación a ninguna autoridad nominada. <b>El patrón de la semana, y conviene contarlo junto.</b> Tres de los casos nuevos tienen origen declarado en un <b>tercero o proveedor</b>: los proveedores comprometidos de JPMorgan, el proveedor de migración con acceso legítimo al entorno de Infoblox, y la octava aerolínea del racimo de Amadeus. En los tres el vector <b>sí</b> va como tercero, porque lo declara la entidad; en los demás va sin determinar, y eso es precisamente lo que no hay que inferir. <b>Cuatro pendientes cerrados.</b> El ayuntamiento catalán que solo constaba por una mención de pasada en un medio canario: <b>verificado por su canal propio</b>, con fecha de 28 de octubre, y entra. La planta cárnica de Estados Unidos con la carne estropeada: <b>localizado el documento de la fiscalía federal</b>, nota de prensa del 9 de diciembre de 2025, y entra con fuente judicial y con el dato que no se tenía, una fuga de amoníaco y sistemas públicos de agua de varios estados con daños en los controles. El comunicado propio del grupo postal francés con la fecha imposible de 2025: <b>localizado y datado el 15 de noviembre de 2026</b>, y con él se puede afirmar por fin el artículo 33 y la notificación a sus 20.000 clientes empresa. Y la brecha del estudio nacional de enfermedad inflamatoria intestinal: <b>resuelta, y no era lo que parecía</b>, es de junio de 2023 y está en los bulos con la trampa de fecha que la disfrazaba. <b>Un pendiente que avanza mucho y no se cierra:</b> las cifras por cadena de la campaña del frío ya existen, siete cadenas con número de tiendas y dos portavoces nominados, más Italia con cadena nombrada por primera vez, pero <b>todas llegan por prensa que cita a cada entidad y no por el canal propio de cada cadena</b>, que sigue sin abrirse una a una por tercera edición. Es laguna arrastrada, no cero. Y en la misma campaña, <b>cero ataques nuevos en dos semanas</b>, que es el primer intervalo así desde que empezó y es un cero buscado expresamente. <b>Sectores sin incidente nuevo confirmado en la ventana:</b> agua en la Unión, defensa y seguridad, educación, telecomunicaciones en la Unión, sanidad en España y en la Unión, industria y alimentación en la Unión, y puertos y logística. Administración pública, uno nuevo, la aduana lituana. <b>Banca y seguros deja de estar a cero por primera vez en cinco ediciones</b>, con dos casos europeos, el banco francés y la aseguradora sancionada, más la aseguradora española y el caso estadounidense; pero la razón estructural del silencio habitual sigue siendo la misma y conviene repetirla a cualquier cliente que deduzca tranquilidad de él: <b>bajo DORA las notificaciones de incidentes graves van a la autoridad competente y no son públicas</b>. Ausencia de noticias no es ausencia de incidentes, y esta semana la EBA ha puesto el número: <b>cerca de 5.500 incidentes graves notificados desde enero de 2025, más de 4.000 de bancos</b>, de los que el público conoce una fracción mínima. <b>Fuentes que no se han podido alcanzar en el barrido de incidentes, y se declaran una a una:</b> el <b>centro de anuncios de Binance</b>, de modo que el informe posterior al incidente sigue sin localizarse; la <b>declaración propia de Amadeus</b>, tercera semana sin poder datarla; el <b>canal propio del ayuntamiento canario</b>, tercera semana, con su contenido obtenido reproducido por medios locales; la <b>nota de prensa del Departamento de Justicia</b> sobre la incautación de los 1.200 millones, cuya acción consta por tres medios y por el FBI pero no por el documento primario; la <b>nota del Bundestag</b>, quinto y sexto intentos fallidos, aunque el índice de búsqueda ya devuelve su título y confirma los dos vectores; el <b>canal propio de la aduana lituana</b>, que es el único incidente nuevo de administración pública de la Unión y cuyo contenido llega por la radiotelevisión pública citando a su director; la pieza más completa sobre el banco francés, que <b>prohíbe el acceso automatizado</b>; el <b>comunicado propio del banco francés</b>, no localizado; la <b>deliberación de la sanción francesa</b> en el repositorio legislativo; la <b>página propia del fabricante de equipos de frío</b> sobre los casos de Rusia e Israel de 2022; el <b>canal propio de la clínica polaca</b>, localizado y no abierto; y los <b>canales propios de las siete cadenas de distribución</b>. <b>Y un aviso de método que esta semana se ha ganado dos veces, en los dos sentidos.</b> A favor de buscar más abajo: la fecha de conocimiento público del caso de Salvamento Marítimo <b>se corrige del 15 al 10 de noviembre</b>, porque había una pieza seis días anterior que la primera búsqueda no devolvía. Y a favor de desconfiar de lo que aparece arriba: <b>dos de las diez correcciones de esta edición son piezas antiguas servidas con mobiliario de sitio actual</b>, una de enero de 2019 que multiplica por diez un caso en curso y otra de noviembre de 2025 que se confunde con él. La primera fuente que aparece no es la mejor fuente, y a veces no es ni de este año. <b>Casos abiertos para la próxima edición:</b> si la AEPD abre actuación por Renfe y si aparece cifra de afectados; si el grupo de ransomware reivindica el caso de Salvamento Marítimo y si su sistema de emergencias se recupera; la resolución de la autoridad letona; si el banco francés confirma o desmiente la notificación a su autoridad prudencial; la advertencia del equipo de respuesta de las instituciones europeas del 5 de noviembre, que sostiene toda la atribución periodística del caso de la Comisión y no se ha leído; y dos pistas con cifra grande sin verificar, un operador aeroportuario británico con 8,7 millones de clientes y la clínica polaca cotizada.'
