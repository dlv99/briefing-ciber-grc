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
 # Añadidos el 07/12/2026, tras tres ediciones pidiendolos. Antes de existir,
 # las entradas de estos ambitos iban a administracion publica, a distribucion
 # y comercio o a banca y seguros por aproximacion, con la reserva escrita.
 "pol":  ("Partidos y organizaciones políticas", "#283593"),
 "med":  ("Medios de comunicación",     "#00838F"),
 "dep":  ("Deporte",                    "#1B5E20"),
 "oci":  ("Ocio y hostelería",          "#512DA8"),
 "cri":  ("Criptoactivos",              "#BF360C"),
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
 # Añadidos el 07/12/2026. Los tres salen de casos reales del registro que no
 # encajaban en ninguna etiqueta, no de una reorganizacion teorica.
 "disp": ("Dispositivo no autorizado en entorno controlado", "#004D40"),
 "prov": ("Fallo en la aplicación propia del proveedor",     "#283593"),
 "mfa":  ("Falta de autenticación de varios factores",       "#1B5E20"),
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
        # hoy: resumen de donde esta el caso AHORA. Es el unico campo de una
        # entrada que se reescribe (decision del 25/12/2026); el resto de la
        # ficha queda como entro y lo nuevo va a act. Opcional: solo lo llevan
        # los casos que se alargan mas de una edicion.
        r.setdefault("hoy", "")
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
 ('«El ciberataque a MediaMarkt afectó a 1.300 servidores y los atacantes pidieron 50 millones de dólares.»',
  "<b>Trampa de fecha limpia: eso es de noviembre de 2021 y no tiene nada que ver con el incidente de diciembre "
  "de 2026.</b> "
  "<b>Lo que circula:</b> la cifra de 1.300 servidores cifrados y el rescate de 50 millones, en los primeros "
  "resultados, junto al caso real de este mes. "
  "<b>La realidad:</b> el ataque de un grupo de secuestro de datos de <b>noviembre de 2021</b>, verificado "
  "con el metadato de fecha de publicación de las propias páginas que lo cuentan. "
  "<b>El caso real:</b> un aviso propio del <b>5 de diciembre de 2026</b> sobre un ciberataque a uno de "
  "sus proveedores de servicios, con datos limitados a nombre y correo y con exclusión expresa de datos bancarios "
  "y de tarjeta. "
  "<b>Motivo de la publicación:</b> porque quien busque el nombre de la cadena se lleva las dos noticias y la vieja es "
  "mucho más llamativa que la real."),
 ('«La cadena de mobiliario confirmó su brecha el 25 de diciembre.»',
  "<b>Trampa de fecha, y la desmiente su propio canal: es del 16 y el 17 de diciembre.</b> "
  "<b>Lo que circula:</b> una ola de prensa española del <b>25 de diciembre de 2026</b> que presenta la brecha como "
  "noticia de ese día. "
  "<b>Lo que dice su canal propio:</b> su sala de prensa recoge <b>dos declaraciones fechadas el 16 y el 17 de "
  "diciembre de 2026</b>, y el 17 es cuando confirma que ha habido una brecha en los sistemas del proveedor. "
  "<b>El papel del 25:</b> el día en que llegaron los correos a clientes en España, que no es la fecha de "
  "conocimiento público. "
  "<b>Modo de comprobarlo:</b> por el metadato de última modificación de esa página, que es del 18 de diciembre. "
  "<b>Importancia del matiz:</b> porque fechar el hecho por el correo al cliente desplaza nueve días una cronología que "
  "después hay que usar para contar plazos."),
 ('«A la multinacional de alimentación le robaron los datos dos veces, con dos reclamaciones de unos 987.900 '
  'registros cada una.»',
  "<b>Comprobado: es una sola exfiltración reclamada dos veces, y las cifras no se suman.</b> "
  "<b>Lo que circula:</b> dos grupos distintos reclamando sendos conjuntos de unos 987.900 registros, presentados "
  "como dos robos. "
  "<b>Lo que dicen los números:</b> <b>987.909</b> frente a <b>987.400</b>, es decir <b>509 registros de diferencia, "
  "el 0,051 por ciento</b>. "
  "<b>Lo que dicen las muestras:</b> comparten identificadores de objeto, nombres, correos corporativos y cargos, de "
  "modo que es el mismo volcado filtrado de forma algo distinta. "
  "<b>Cifra que sí tiene procedencia:</b> <b>1.048.287</b> direcciones de correo, de origen <b>tercero</b>, "
  "cargadas el 20 de diciembre de 2026 en un servicio de consulta de brechas. "
  "<b>Y la contradicción del propio atacante:</b> su prosa dice 51 gigabytes y su propio campo de tamaño dice 17, "
  "de modo que si se cita su cifra hay que citar las dos."),
 ('«Los atacantes entraron en la Dirección General de Tráfico el 6 de diciembre.»',
  "<b>No es publicable como hecho: lo sostienen fuentes sin nombre y el organismo no lo ha dicho.</b> "
  "<b>Lo que circula:</b> esa fecha de entrada, atribuida a «fuentes cercanas a la investigación», y también un robo "
  "de datos por la vía de una aplicación de cuerpos policiales. "
  "<b>Lo sostenido por el organismo:</b> que hubo un incidente de ciberseguridad el 21 de diciembre de 2026 y que ha "
  "suspendido sus servicios por internet, nada más. "
  "<b>Lo que no ha dicho:</b> ni el vector, ni los sistemas afectados, ni si se han extraído datos, que no "
  "confirma ni descarta. "
  "<b>Motivo de publicarlo aquí:</b> porque las dos afirmaciones circulan con apariencia de dato cerrado y ninguna "
  "fuente con nombre las sostiene."),
 ('«Ninguna norma armonizada del Reglamento de IA ha llegado al Diario Oficial.» (lo publicó este boletín el 21 '
  'de diciembre de 2026)',
  "<b>Corrección de esta casa, y es la más gruesa de la semana: sí había llegado, y hacía dos meses y medio.</b> "
  "<b>Lo publicado:</b> que ninguna norma armonizada del Reglamento de IA había llegado al Diario Oficial. "
  "<b>La realidad:</b> la <b>EN 18286:2026</b>, de sistema de gestión de la calidad para los fines "
  "reglamentarios de la Ley de IA, citada en el anexo de la <b>Decisión de Ejecución (UE) 2026/2274, de 12 de "
  "octubre de 2026</b>. "
  "<b>Fecha de publicación:</b> en el Diario Oficial serie L del <b>14 de octubre de 2026</b>, de modo que la "
  "afirmación ya era falsa cuando se escribió. "
  "<b>Efecto jurídico:</b> presunción de conformidad desde esa fecha, por el considerando 6 de esa decisión y el "
  "artículo 40 del Reglamento (UE) 2024/1689. "
  "<b>Lección de método, que es peor que el error:</b> un cero sobre normas armonizadas no se puede dar sin "
  "barrer los actos que citan el reglamento, y así se hará a partir de ahora."),
 ('«La Unión sancionó a la unidad Shahid Kaveh y a tres personas que la dirigen.» (lo publicó este boletín el 21 '
  'de diciembre de 2026)',
  "<b>Corrección de esta casa: dos la dirigen y el tercero la supervisa, y en un acto sancionador el cargo es "
  "parte del motivo.</b> "
  "<b>Texto del anexo:</b> que <b>Mahdi Lashgarian y Reza Salarvand</b> dirigen la unidad, y que <b>Hamid Reza "
  "Lashgarian</b> es jefe del mando ciberelectrónico de la Guardia Revolucionaria iraní, el órgano del que la "
  "unidad depende. "
  "<b>Importancia del matiz:</b> dirigir una unidad y mandar el órgano del que cuelga son dos cosas distintas, "
  "y la descripción del cargo es parte de la motivación de la inclusión. "
  "<b>Lo que no cambia:</b> los cuatro designados, las cuatro congelaciones de fondos, los tres vetos de entrada y "
  "las fechas de los dos actos del 14 de diciembre de 2026."),
 ('«La fecha de ataque que dan los sitios de seguimiento de secuestro de datos es la fecha del ataque.»',
  "<b>No lo es: es un campo calculado, y se ha vuelto a medir en vivo esta semana.</b> "
  "<b>Lo que circula:</b> cronologías construidas con el campo de fecha de ataque de esos sitios, como si lo "
  "declarase el atacante. "
  "<b>Medición realizada:</b> en la entrada de la multinacional de alimentación, el campo de fecha de ataque y el "
  "de descubrimiento están <b>a menos de una hora</b> el mismo día, que es la hora de la reivindicación. "
  "<b>Señal que lo delata:</b> cuando marca «estimada» y cero días de diferencia, es la fecha de la reivindicación "
  "reetiquetada. "
  "<b>Consecuencia:</b> ese campo no sirve para datar un incidente y no se usa en este registro."),
]

# Titular corto de cada bulo, en el mismo orden que BULOS. Dice de que va, no repite la frase falsa.
BULOS_TIT = [
 "MediaMarkt y los 1.300 servidores: una cifra de 2021",
 "La cadena de mobiliario y la fecha de su brecha",
 "La multinacional de alimentación y el robo contado dos veces",
 "La Dirección General de Tráfico y una fecha de entrada sin fuente",
 "Las normas armonizadas del Reglamento de IA en el Diario Oficial",
 "Los sancionados de Shahid Kaveh y sus cargos",
 "La «fecha de ataque» de los sitios de seguimiento",
]

LAGUNAS = '<b>El registro sube a 318 entradas: 45 altas, 7 fichas desarrolladas y 38 filas de tabla, en ocho países, más once actualizaciones sobre diez entradas antiguas y tres campos de situación reescritos.</b> <b>El dato de la tanda es español y es de volumen:</b> <b>37 de las 45 altas son de España</b>, que es la mayor concentración española de todo el registro, y la mayoría son avisos propios de la entidad y no reivindicaciones. <b>Y el dato de calidad es el que de verdad importa, porque es el que sostiene el filtro:</b> de las 45 altas, <b>solo ocho declaran un vector distinto de sin determinar</b>, y las otras treinta y siete van sin determinar. <b>Rasgo común de esas ocho:</b> ninguna es una vulnerabilidad de producto. Son credenciales en tres casos, error de configuración en dos, vulnerabilidad del proveedor en dos y proveedor comprometido en uno. <b>Identidad, configuración y proceso de publicación:</b> eso es lo que declaran las entidades cuando declaran algo, y es exactamente donde no mira un escáner de vulnerabilidades. <b>El hallazgo de canal de la semana, y tiene diecisiete ejemplos:</b> hay <b>nueve entidades españolas que avisaron por correo a los afectados y no publicaron nada en su web</b>, y el organismo con el mayor corte de servicio público del año lo cuenta en una red social con la sala de prensa muda desde el 18 de diciembre. <b>Frente a eso, los que sí lo hacen bien y con fecha:</b> una eléctrica con página de incidencia propia, una empresa de paquetería con entrada de blog fechada, una cadena hotelera con aviso en cuatro idiomas y la cronología de su proveedor, una universidad con aviso urgente fechado y un gestor de contraseñas con dos informes con marcas de tiempo. <b>La diferencia no es el tamaño ni el sector:</b> es si existe o no una página pública y fechada. <b>El racimo hotelero deja de ser un incidente y pasa a ser seis, y eso cambia la lectura.</b> En la misma ventana hay <b>al menos seis proveedores de tecnología hotelera distintos</b> con incidente propio, y uno de ellos está fuera de España. <b>Efecto sobre la hipótesis:</b> la debilita, no la refuerza. <b>Y la pregunta que el encargo dejó abierta tiene respuesta, y es que NO consta:</b> ninguno de los dos hoteles por los que se preguntaba nombra a su proveedor, y uno de ellos sitúa el incidente en un proveedor de correo, que no es un gestor de canales. <b>Contradicción publicada en los dos sentidos, porque no se puede elegir una versión:</b> un proveedor declara que quedan fuera los datos de huéspedes, reservas, documentos de identidad y pagos, y su cliente declara que de los servidores de ese proveedor se descargaron datos de huéspedes incluido el documento de identidad. <b>Cuatro seguimientos cerrados y dos que no.</b> El gestor de contraseñas <b>publicó su análisis de causa raíz</b> el 17 de diciembre y su vector pasa de sin determinar a declarado por la entidad, con señuelo de empleo en equipo personal y salto por una conexión remota abierta. <b>El de infraestructura como código cerró la investigación sin declarar el vector</b>, que no es lo mismo que no constar: dice que está completa y no dice cómo entraron en sus sistemas de integración continua. <b>El plazo del 26 de diciembre no se cumplió</b>, y de paso queda demostrado que las dos reclamaciones de unos 987.900 registros son un solo volcado, con 509 registros de diferencia. <b>Y la autoridad letona entra en su octava semana sin resolver</b>, esta vez con cero verificado y no con laguna, porque su propia página se ha abierto y no dice nada del caso. <b>Un aviso que se anota y NO se fusiona, y es la decisión editorial de la semana.</b> El 21 de diciembre un cuarto fabricante de supervisores de frío publicó que su vulnerabilidad de credenciales previsibles <b>se ha explotado</b>, y eso se ha anotado en la ficha de la campaña del frío <b>como contexto y no como capítulo</b>. <b>Motivo:</b> porque ni el fabricante ni los dos equipos de respuesta que lo han recogido la relacionan con esa campaña, y nadie atribuye su explotación. <b>Es la misma regla que mantiene separado</b> el caso de los economatos militares de Estados Unidos de agosto de 2026, que ninguna autoridad ha vinculado con la campaña europea. <b>Dos huecos de taxonomía siguen abiertos y los dos necesitan decisión de David.</b> El primero, el de vector: una <b>vulnerabilidad propia, no identificada y declarada por la víctima</b> sigue sin casilla. <b>El segundo vuelve a costar una entrada:</b> no hay nivel de causa para una entidad que <b>niega expresamente que el origen fuera un ataque</b>, de modo que la caída de almacenamiento en la nube del 13 de diciembre sigue fuera del registro. <b>Y sobre esa caída hay un dato nuevo que conviene anotar:</b> el informe que el proveedor publicó hacia el 16 de diciembre <b>ya no se llama preliminar</b> y es un informe completo, de modo que la referencia apunta a un documento que ha cambiado de naturaleza. <b>Corrección de recuento que sale de ahí:</b> los servicios dependientes que enumera son <b>veinte</b> y no veinticinco, como publicó la edición 018. <b>Fuentes no alcanzadas, una a una.</b> El canal propio de la multinacional de alimentación, con acceso denegado en tres rutas, de modo que su texto consta por el índice del buscador y no por lectura en vivo. La pieza que documenta el caso de la cadena de electrónica, <b>no leída en literal</b>, por lo que esa alta entra con reserva. El aviso propio de una cadena hotelera grande, cuyas rutas candidatas y <b>una ruta falsa de control devuelven las cuatro el mismo código</b>, de modo que ahí el código no distingue lo que existe de lo que no. La entrada propia de la procesadora de pagos italiana, <b>no localizada</b>, de modo que su literal consta por transcripción de dos medios. La fecha del aviso de la cadena hotelera mejor documentada, que <b>no lleva fecha visible</b> y no se ha podido datar. Y los comunicados de dos sitios del grupo de comunidades de compras, no localizados, y otros dos con acceso denegado, que es bloqueo y no cero. <b>Lo que no se ha barrido, y también hay que decirlo:</b> los canales propios de la veintena larga de entidades españolas que constan por recuento de prensa, y las autoridades de protección de datos de los Länder alemanes. <b>No se afirma ningún cero sobre ellos.</b> <b>Nueve pistas verificables que NO entran todavía</b>, porque solo las sostiene prensa especializada: una cifra de 723.000 clientes en la filial suiza de una cadena de mobiliario, un grupo de reparto de comida que dice que los atacantes usaron herramientas basadas en inteligencia artificial, una operadora británica, una filial de servicios postales franceses con datos de perceptores de ayudas sociales, una financiera portuguesa, un portal de gestión de una entidad financiera con sospecha no confirmada, dos farmacias suizas, un proveedor alemán de boletines que declara vulnerabilidad desconocida y un hospital estadounidense cuya confirmación descansa solo en una página de preguntas frecuentes. <b>Casos abiertos para la próxima edición.</b> Si el organismo de tráfico recupera el servicio, publica nota propia alguna vez, declara vector o exfiltración, y <b>qué efecto jurídico tiene el levantamiento de la suspensión de plazos</b>, que tiene que comunicar por todos sus canales. Si el proveedor del racimo hotelero publica algo en algún canal propio, veintisiete días después. Si la procesadora de pagos italiana dice cuántas tarjetas y cuántos clientes, y si el Garante abre expediente. Si la plataforma de aprendizaje publica, como promete, el detalle del incidente con terceros expertos una vez restaurado el servicio, y si alguna institución española está entre las de acceso a datos y no solo entre las de la caída. Si los dos grupos sanitarios privados dan por fin cifra. Si el proveedor de valoraciones dice cómo entraron, cuándo empezó el acceso y a qué reguladores notificó él. Y si la siguiente publicación del catálogo de explotadas recoge por fin alguna de las cuatro vulnerabilidades que los fabricantes y los equipos de respuesta declaran explotadas y él no, <b>porque entonces la discrepancia pasa de dato a serie</b>.'
