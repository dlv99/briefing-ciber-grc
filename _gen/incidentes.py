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
 ('«La brecha de los hospitales universitarios alemanes y su proveedor de facturación es de esta semana.»',
  "<b>Es de mayo de 2026, y el ataque de abril. Es la peor trampa de fecha del barrido y por poco entra.</b> "
  "Apareció con el marco «varios hospitales universitarios divulgaron <b>el jueves</b> que se habían robado datos "
  "de pacientes», y el jueves de esta ventana era el 26 de noviembre. La pieza que la servía <b>no lleva fecha de "
  "publicación en ninguna parte del documento</b>. Lo que la deshizo fue ir al canal propio de uno de los "
  "hospitales: su nota declara en el propio documento <b>«21.05.2026»</b>, y <b>el 21 de mayo de 2026 también era "
  "jueves</b>. El ataque es aún más antiguo: <b>«Der Angriff, der bereits am 14. April 2026 stattfand»</b>. Las "
  "cifras, para que no se usen como si fueran de esta semana y todas del propio hospital: unos <b>30.000</b> "
  "pacientes en uno, con 843 con datos de salud y 5 con datos financieros; unos <b>54.000</b> en otro; unos "
  "<b>11.000</b> en un tercero; y unos <b>1.600</b> en un cuarto. <b>Y hay una pista documental de por qué vuelve a "
  "flotar:</b> los metadatos de la página del hospital son contradictorios, llevan fecha de publicación de mayo y "
  "<b>otro campo con fecha de noviembre</b>. Un indexador que lea el campo equivocado la data en noviembre, y a "
  "partir de ahí la trampa se propaga sola."),
 ('«El aviso del equipo de respuesta de las instituciones europeas del 5 de noviembre atribuye a la Comisión '
  'Europea un ataque con una herramienta autónoma de intrusión.»',
  "<b>No lo hace, y el puente lo construye la prensa.</b> El documento está localizado y leído, y lo primero es "
  "dónde estaba: <b>no en la sección de avisos de seguridad ni en la de inteligencia de amenazas, sino en el "
  "blog</b>, que es la razón por la que llevaba dos ediciones sin encontrarse. Qué dice, literal: ha observado "
  "actividades dirigidas por inteligencia artificial <b>contra su comunidad</b>, y esas actividades <b>«highly "
  "likely involved the use of»</b> esa herramienta. Es un juicio de probabilidad. <b>Qué NO dice, y es la parte que "
  "se rellena sola:</b> <b>no menciona explícitamente a la Comisión Europea</b>, habla de instituciones, órganos y "
  "agencias de la Unión en general; <b>no atribuye a ningún actor ni a ningún Estado</b>, habla de «several threat "
  "actors around the world»; y <b>no publica ni un indicador de compromiso</b>, ni direcciones, ni dominios, ni "
  "resúmenes, solo tres técnicas del marco de referencia. <b>Y dos trampas de fecha alrededor, las dos "
  "comprobadas.</b> Buscar ese aviso devuelve en primeras posiciones un informe de inteligencia cuyo propio campo "
  "de fecha es del <b>2 de febrero de 2026</b>, nueve meses antes, y en el que la herramienta <b>no aparece</b>. Y "
  "la pieza sobre la brecha en la nube de la Comisión, que es real y del mismo emisor, está fechada el <b>2 de "
  "abril de 2026</b> y trata de <b>otro incidente distinto</b>, de cadena de suministro de una herramienta de "
  "análisis, con otro grupo atribuido y unos 91,7 gigabytes publicados. <b>No fusionar las dos cronologías, no "
  "sumar esos gigabytes al caso de octubre y no atribuir a ese grupo lo de la plataforma de formación.</b> El de "
  "esta ventana es el <b>tercer</b> incidente de la Comisión en 2026."),
 ('«Los seis fallos de los controladores de refrigeración son la causa de los ataques a los supermercados.»',
  "<b>Desmentido por las dos autoridades que se han pronunciado, y esta semana la cautela es más necesaria que "
  "nunca</b>, porque por primera vez hay un CVE y hay tres entradas en el catálogo de explotadas, de modo que el "
  "material para equivocarse está servido. El organismo federal alemán dice que <b>no tiene información de "
  "explotación</b> de los seis fallos. La agencia estadounidense escribe en su aviso industrial, literal, <b>«No "
  "known public exploitation specifically targeting these vulnerabilities has been reported to CISA at this "
  "time»</b>, y clasifica el aviso en <b>instalaciones comerciales</b> y no en alimentación. El catálogo de "
  "explotadas <b>no menciona alimentación, comercio de alimentación, supermercado, refrigeración ni cadena de frío "
  "en ninguna de sus 1.808 entradas</b>, y las notas de los tres CVE de Danfoss remiten solo a avisos del "
  "fabricante de 2023 y de 2025, <b>no al aviso nuevo</b>. Y el equipo de respuesta francés, que es quien sostiene "
  "la campaña, <b>sigue con su array de vulnerabilidades vacío</b> incluso ahora. Lo que sí es cierto, y es otra "
  "cosa: hubo pruebas de concepto públicas de una de esas vulnerabilidades en las <b>cuarenta y ocho horas</b> "
  "siguientes a los ataques franceses de octubre, antes de la segunda oleada."),
 ('«Un grupo de extorsión ha sacado datos del negocio de oncología de un gran fabricante de equipos médicos.»',
  "<b>No sostiene.</b> Es una entrada en un sitio de fuga del <b>24 de noviembre de 2026</b>, <b>sin tamaño de "
  "datos, sin recuento de ficheros y sin descripción de lo sustraído</b>, y la empresa no había comentado. Hay "
  "<b>precedente directo de sobreatribución con este mismo fabricante</b>: en 2023, datos atribuidos a una de sus "
  "marcas en el sitio de otro grupo resultaron ser de <b>un solo emplazamiento de cliente</b>, según la propia "
  "empresa. Y el operador es de volumen: publicó <b>unas veinticinco víctimas el mismo día</b> y lleva más de cien "
  "reclamaciones en un mes. <b>No se publica como incidente.</b> Añádase el contexto que explica por qué este "
  "registro exige etiqueta en lugar de puerta: un agregador contó <b>82 organizaciones listadas en sitios de fuga "
  "en veinticuatro horas</b> hasta la tarde del 25 de noviembre, y <b>1.133 entradas</b> en lo que iba de "
  "noviembre. Son reclamaciones de operadores, no incidentes verificados."),
 ('«Se ofrecen accesos a los sistemas de un gran banco español», y «un ayuntamiento italiano ha sufrido un '
  'ransomware».',
  "<b>Ninguna de las dos entra, y por motivos distintos que conviene distinguir.</b> La primera <b>no es un "
  "incidente</b>: es una <b>oferta de venta de accesos</b> en un foro, del 25 de noviembre, sin confirmación de "
  "nadie. La venta de accesos no acredita intrusión, y publicarla como brecha de una entidad nombrada es el error "
  "más caro que se puede cometer con el nombre de un banco. La segunda <b>no tiene entidad identificada</b>: el "
  "grupo la listó el 25 de noviembre como «Company #282», sin nombre. <b>Sin entidad identificada no hay ficha</b>, "
  "por definición del propio registro. En la misma línea y por la misma razón quedan fuera de ficha, aunque "
  "existan las reclamaciones: una pasarela de pagos española, una empresa española de etiquetas industriales, un "
  "ministerio y un ayuntamiento españoles por denegación de servicio reivindicada <b>sin corte observado</b>, y dos "
  "cadenas españolas de ocio y de hotelería reivindicadas por el mismo grupo que un caso que sí entra. Y una "
  "aclaración que vale la pena: <b>no hay brecha en un banco en línea español</b>; lo que hay es una advertencia de "
  "una posible <b>campaña de phishing contra sus clientes</b>, del 26 de noviembre, y una campaña dirigida a "
  "clientes no es un incidente de la entidad."),
 ('«La clínica polaca cotizada tuvo una brecha de diecinueve millones de personas.»',
  "<b>Mezcla de tres casos polacos distintos, y conviene separarlos cada vez que salgan porque van a seguir "
  "saliendo.</b> Los <b>19 millones de personas y unas 12.000 organizaciones sanitarias</b> son la cifra de las "
  "autoridades polacas sobre <b>un proveedor de software médico</b>. Los <b>5 millones de pacientes y 8 millones de "
  "fotos privadas</b> son una <b>reclamación de atacante</b> sobre <b>otro</b> proveedor, y el propio medio que la "
  "difundió declaró <b>no haber podido verificarla</b>. Y la <b>clínica cotizada</b> estima <b>más de 20.000 "
  "pacientes</b>, en torno al 3 por ciento de su base, por estimación preliminar de su consejo de administración, "
  "en un caso cuyo ataque fue la noche del <b>24 de septiembre de 2026</b> y cuyo comunicado propio es del <b>27</b>, "
  "dos meses fuera de esta ventana. <b>Tres cifras, tres entidades, y no se suman.</b> La clínica queda en "
  "vigilancia de sanción y no en el registro de esta semana. Y para completar el racimo, porque son ocho entidades "
  "distintas: a esas tres se añaden los dos proveedores que entran esta semana y otros tres que ya estaban."),
 ('«El operador aeroportuario británico con 8,7 millones de clientes es un incidente de esta semana y es parte del '
  'racimo aeronáutico del proveedor de reservas.»',
  "<b>Falso por dos motivos y además peligroso por un tercero.</b> El caso es real y la cifra de <b>8,7 millones</b> "
  "es de la entidad, en su propio aviso de brecha, pero se divulgó el <b>27 de agosto de 2026</b>, tres meses fuera "
  "de la ventana, y es de <b>Reino Unido</b>, fuera del perímetro de este boletín. El tercer motivo es el que "
  "importa: <b>es otro incidente, de otra entidad y por otra causa</b>, y no tiene nada que ver con el racimo de "
  "aerolíneas del proveedor de reservas de octubre y noviembre. Es exactamente el mismo error que la aerolínea de "
  "noviembre de 2025 que cayó la semana pasada: un caso parecido que se confunde con el racimo. Si alguna vez "
  "entra, entra como caso comparado de la autoridad británica y no como incidente del registro."),
 ('«Hay una declaración de culpabilidad nueva en el caso de la planta cárnica», y «un agregador recoge los '
  'incidentes de 2026».',
  "<b>Dos ceros falsos, y un cero falso es peor que un bulo porque produce la conclusión contraria a la verdad.</b> "
  "La pieza de la declaración de culpabilidad <b>no lleva fecha de publicación</b>, dice solo «this week», y sus "
  "dos anclajes internos la sitúan en el verano de 2026. Y sobre todo <b>es un caso distinto</b>: otro distrito "
  "judicial, un <b>técnico químico</b>, una <b>procesadora de aves</b> y <b>ninguna cifra de producto perdido</b>. "
  "No es el caso de la planta cárnica que este registro sigue, cuyo documento primario de la fiscalía federal "
  "<b>sigue sin localizarse</b>. El agregador es peor: aparece en primera posición en tres búsquedas de incidentes "
  "de noviembre de 2026 y su propio título y su encabezado de sección dicen <b>2025</b>; su entrada más reciente es "
  "del <b>11 de agosto de 2025</b> y la más antigua del 8 de enero de 2025, y describe su alcance como «an overview "
  "of known 2025 cases». <b>No miente en el documento, miente en el posicionamiento</b>, y no declara fecha de "
  "actualización. Quien no abra la página y lea el encabezado escribirá que no pasó nada en noviembre de 2026; "
  "quien la use para rellenar escribirá incidentes de hasta veintidós meses de antigüedad como actuales. <b>Queda "
  "vetado como fuente de ventana.</b>"),
 ('«Las cifras de la brecha del proveedor japonés de analítica suman 181 millones de personas afectadas.»',
  "<b>Cautela sobre una suma propia, que es la clase de error que más fácil se comete cuando el dato es ajeno.</b> "
  "Los <b>unos 181 millones de registros</b> son una <b>agregación de tercero</b> sobre las notificaciones propias "
  "de empresas distintas, con <b>solapamientos admitidos</b> y mezclando <b>registros, cuentas e identificadores de "
  "sistema</b>, que no son personas. <b>No es un recuento de personas afectadas y no debe publicarse como tal.</b> "
  "Las únicas cifras limpias del proveedor son <b>570 empresas clientes</b> con datos de clientes filtrados, "
  "<b>754</b> con claves de integración expuestas y <b>45.816</b> contactos propios. Y una confusión vecina que "
  "conviene cortar: el <b>6 por ciento de los clientes</b> que circula en los resúmenes semanales es de un gestor "
  "de tareas, <b>no del gestor de contraseñas</b> que también aparece esta semana y que <b>no da ninguna cifra</b>. "
  "Uno guarda listas de tareas y el otro guarda contraseñas: el error es fácil y es grave."),
 ('«Un fabricante de equipos de frío no ha publicado nada sobre las vulnerabilidades de sus controladores.»',
  "<b>Lo había publicado, y el error de método merece quedar escrito porque lo habría cometido cualquiera.</b> Su "
  "<b>índice público de avisos de seguridad sigue listando cinco avisos y el más reciente es de diciembre de "
  "2025</b>: leído el índice, la conclusión natural es que no hay nada nuevo. Y es falsa. El fabricante <b>es su "
  "propia autoridad de numeración</b> y <b>registró el CVE él mismo el 20 de noviembre de 2026</b>, con su "
  "puntuación, sus versiones afectadas y su plan de corrección, apuntando a una ficha de aviso propio <b>que no "
  "aparece en ese índice</b>. La agencia estadounidense referencia esa misma ficha en su aviso industrial. <b>Lo "
  "que la empresa registra y lo que la empresa enseña en su escaparate no coinciden</b>, de modo que su índice es "
  "una fuente que produce falsos negativos. Regla que queda fijada: <b>para un fabricante que sea autoridad de "
  "numeración, el registro del identificador es más fiable que su propio índice de avisos</b>. La ficha individual, "
  "por su parte, deniega el acceso automatizado en tres captadores distintos, y la inalcanzabilidad <b>afecta por "
  "igual a fichas que existen con certeza</b>: no es prueba de inexistencia."),
]

LAGUNAS = '<b>El registro crece en cincuenta y tres entradas, suma quince actualizaciones, cierra cinco pendientes arrastrados y fusiona un duplicado.</b> Ocho fichas desarrolladas, cuarenta y cinco filas de tabla y, por primera vez desde que el registro es acumulado, una <b>fusión</b>: las dos entradas del mismo centro de servicios universitario alemán eran el mismo suceso contado dos veces, y se conserva la que tenía la prosa publicada, igual que se hizo el 3 de noviembre con el duplicado de la campaña de refrigeración. Pendiente del método cerrado. <b>Las ocho fichas, y el hilo que las une es que esta semana el registro ha podido escribir sus dos lecciones de fondo con casos nuevos.</b> La primera lección, que el hecho y la causa son dos preguntas distintas, la escriben dos casos. El <b>hospital universitario francés de Burdeos</b> dijo el 23 de noviembre que <b>no había encontrado indicio de compromiso</b> de su sistema de información y el 24 por la mañana, en su propio canal, confirmó que los investigadores habían <b>confirmado un compromiso</b>: una negativa categórica envejeció en veinticuatro horas. Y la <b>plataforma de nube de la Fuerza Aérea estadounidense</b> es el caso extremo, porque <b>ni el hecho tiene fuente oficial</b>: lo sostiene una agencia con ocho fuentes anónimas y la entidad se acoge a no comentar la postura de seguridad de sistemas concretos. Las dos etiquetas van en prensa, y una ficha con el hecho en prensa <b>no es una ficha débil, es una ficha honesta</b>; la alternativa, que era la regla de este boletín hasta la edición 011, era no contarlo. <b>La segunda lección es que el daño se mide en consecuencia material y no en registros</b>, y la escribe el <b>hospital universitario de Guadalupe</b>: plan blanco activado, radioterapia suspendida por seguridad, quimioterapias canceladas, historia clínica inaccesible y mensajeros llevando papel entre servicios, con la cita del director, «we are back to pen and paper». La agencia nacional francesa está examinando si entraron <b>por un proveedor comprometido meses antes</b>, que si se confirma es el caso de cadena de suministro del año en sanidad europea; hasta que se confirme, el vector va sin determinar. <b>Las cuatro fichas españolas, y las cuatro sirven para algo distinto.</b> <b>LALIGA</b> es el <b>modelo de divulgación</b> y el contraste exacto con el caso ferroviario que este registro arrastra: en una sola página y en su canal propio da fecha del ataque, fecha de la contención, perímetro afectado, perímetro no afectado, autoridad notificada y denuncia presentada, y dice declaradamente que sigue analizando el alcance, que es lo que el artículo 33.4 del RGPD contempla. <b>Renta 4 Banco</b> abre la pregunta de DORA de forma limpia y la respuesta honesta es que <b>no se puede responder desde fuera</b>: notificó al Banco de España y a la autoridad de protección de datos, por declaración propia y <b>sin fechas</b>, y no consta ni la clasificación como incidente grave ni los informes del artículo 19. <b>El Hospital del Mar</b> es el argumento de parcheo más potente que ha dado este boletín, con su cautela puesta: una vulnerabilidad de la plataforma de recogida de datos de investigación entró en el catálogo de explotadas el <b>18 de noviembre con plazo el 21</b>, y el <b>26</b> hay un incidente en ese mismo producto en un hospital español. <b>Ocho días.</b> Lo que no se puede decir es que fuera esa la vía, porque la entidad no lo ha dicho, y por eso el vector va sin determinar y el identificador va en el apartado de contexto. Y <b>Quirónsalud</b> es la segunda aparición europea en un mes del mismo utillaje de intrusión asistida por inteligencia artificial, con el portal comprometido en otro continente y los afectados en hospitales públicos de gestión privada de Madrid. <b>Y dos fichas de fuera que valen por lo que enseñan.</b> La brecha del <b>proveedor japonés de analítica de marketing</b> es el <b>gemelo exacto</b> del caso del proveedor español de reservas de viaje, y el par vale más que cada uno: un encargado del tratamiento con centenares de responsables detrás, que notifica en cascada, donde <b>cada responsable publica su propia cifra y nadie publica un total</b>, con <b>570 empresas clientes</b> afectadas, <b>754 con claves de integración expuestas</b> y el reconocimiento del propio proveedor de que entre lo filtrado había <b>datos de clientes antiguos que ya deberían estar borrados</b>. Y la <b>sanción de 8 millones de dólares australianos</b> a un banco es la pieza con más valor de consejo del barrido, por una proporción: el daño directo fueron unos 490.000 y la sanción es <b>dieciséis veces</b> más, porque no sanciona la autoridad de protección de datos sino el <b>supervisor prudencial</b>, y no por la brecha sino por el <b>gobierno de la seguridad de la información</b> y por que las declaraciones de responsabilidad de los directivos <b>no cubrían las operaciones informáticas de la filial</b>. <b>El patrón de vectores de la semana, y es el mismo mensaje de siempre dicho con números.</b> De las cincuenta y tres entradas nuevas, solo <b>siete</b> llevan un vector distinto de «sin determinar»: cinco de tercero o proveedor, porque lo declara la entidad, y dos de error de configuración. <b>Las otras cuarenta y seis van sin determinar</b>, y eso no es pereza: es que la entidad no lo publica. Dos casos ilustran por qué no se infiere. En el gestor de contraseñas, la entidad publica <b>qué</b> se comprometió, la cuenta de repositorio corporativa de un empleado, y <b>no cómo</b>; etiquetarlo como «equipo de un empleado comprometido» sería falso, porque es una cuenta y no un equipo. Y en el proveedor japonés, el literal es <b>«a flaw in the internal processing of part of a public data-retrieval path»</b>, un fallo en su propio código, que <b>no encaja en ninguna etiqueta de la lista</b>. <b>Decisión que necesita David:</b> la taxonomía de vectores no tiene casilla para «fallo en la aplicación propia del proveedor», y la de sectores <b>no tiene categoría de deporte, medios ni ocio</b>, de modo que tres entradas españolas de esta semana han ido a distribución y comercio por aproximación. <b>Cinco pendientes cerrados, y cuatro de ellos en negativo, que también es cerrar.</b> Uno: <b>la declaración propia del proveedor de reservas de viaje</b>, leída íntegra tras tres ediciones, <b>solo declara mes</b>, «October 2026», sin día, sin historial de versiones y sin sello de fecha; la redacción que queda fijada es «fechada por su emisor únicamente como octubre de 2026», y eso <b>es un hecho sobre la calidad de su divulgación y no un fallo del barrido</b>. Dos: <b>el comunicado propio del banco francés</b>, leído en su propio dominio, <b>no confirma por nombre la notificación a su autoridad prudencial</b>: dice que se dirigió a «des instances compétentes et de supervision» y <b>no nombra a nadie</b>. Tres: <b>el aviso del equipo de respuesta de las instituciones europeas</b>, localizado por fin <b>en el blog</b> y no en las secciones donde se buscaba, y leído; está en los bulos, porque lo que dice es bastante menos de lo que se le atribuye. Cuatro: <b>la actuación de la autoridad letona</b>, que no tiene resolución ni sanción, y de paso <b>corrige una premisa que este registro traía al revés</b>, porque no consta que la actuación sea de oficio y lo que consta es que el operador estaba <b>todavía decidiendo si notificaba</b>. Y cinco: <b>la fecha de la acción judicial de incautación de los 1.200 millones</b>, con el documento primario localizado y leído, que es del <b>12 de noviembre</b> y no del 14 como anotó este registro. Corregida. <b>El pendiente de tres ediciones, por fin con respuesta publicable, y la respuesta es el hallazgo.</b> Se han leído enteras las salas de prensa de <b>tres</b> de las ocho cadenas de distribución afectadas por la campaña del frío, la belga, la finlandesa y la sueca, y <b>las tres dan cero limpio</b>. <b>Ninguna de las ocho ha publicado un comunicado propio sobre la campaña en su sala de prensa</b>: todo lo que sabemos de las cifras por cadena viene de declaraciones a agencia. Y hay un hallazgo dentro del hallazgo: la sala de prensa corporativa de la cadena sueca <b>está congelada desde mayo de 2026</b>, y sin embargo la empresa sí habló, por su canal social y a una agencia. <b>Una sala de prensa muerta no significa que la empresa calle: significa que habla en otro sitio.</b> Cinco canales propios siguen sin ser alcanzables y se declaran como laguna, no como cero. Lo más accionable de todo el seguimiento lo dijo un instalador y no una autoridad: el consejero delegado de una empresa belga de frío declaró a agencia que <b>una actualización de software no basta y que el equipo necesita además una modificación física</b>. <b>Sectores sin incidente nuevo confirmado en la ventana:</b> energía y agua en la Unión, defensa y seguridad en la Unión, telecomunicaciones en la Unión e industria y alimentación en la Unión. <b>Sanidad deja de estar a cero con fuerza</b>, con seis entradas nuevas entre España, Francia y Polonia, y es el sector de la semana. <b>Banca y seguros</b> repite presencia con una entidad española, pero la razón estructural del silencio habitual sigue siendo la misma y ahora hay número para decirla: <b>cerca de 5.500 incidentes graves notificados bajo DORA desde enero de 2025, más de 4.000 de bancos, a cierre de septiembre de 2026</b>, de los que el público conoce una fracción mínima. <b>Ausencia de noticias no es ausencia de incidentes.</b> <b>Fuentes que no se han podido alcanzar en el barrido de incidentes, una a una:</b> las <b>salas de prensa de cinco cadenas de distribución</b>, una con el fichero de robots ilegible, dos con error de servidor y dos sirviendo solo metadatos de portada; el <b>centro de anuncios del gran mercado de criptoactivos</b> solo parcialmente, porque <b>su índice no lista el incidente</b> y hay que buscar la página de detalle, que es el hallazgo de método de ese seguimiento; la <b>bitácora del equipo de respuesta español</b>, cuya ruta fichada <b>ya no vale</b>; el <b>portal del equipo de respuesta español</b>, cuarta semana; el <b>barrido completo de comunicaciones de cotizadas españolas</b>, del que en el pase de verificación solo se pudo cargar una de diez páginas, que es la laguna más molesta porque es justo donde estaría una comunicación de la entidad financiera española afectada; la <b>nota de prensa de la fiscalía federal</b> sobre la planta cárnica, que sigue sin localizarse y es el pendiente número uno de esa lista; el <b>informe anual de la agencia pública británica</b> cuyas cifras de 20 millones de libras se tienen por una pieza que lo cita; el <b>anexo de la cotizada japonesa</b> ante el supervisor de valores, por lo que su ficha va sin cifra propia; y la <b>sentencia y la nota del supervisor prudencial australiano</b>. <b>Y tres avisos de método que esta semana se han ganado.</b> Uno, y desbloquea cinco fuentes que llevaban semanas en la lista de fallos: <b>cuando una ruta deniega el acceso o devuelve cáscara de navegador, hay que reintentar con otro captador antes de declararla no alcanzada</b>; así se ha alcanzado por fin el aviso belga, el archivo de prensa de la cadena sueca y tres fuentes más. Dos: <b>no se puede barrer el supervisor de valores estadounidense buscando solo el apartado de incidentes materiales de ciberseguridad</b>, porque la cotizada japonesa de esta semana informó por el apartado genérico de «otros hechos», <b>sin declarar materialidad y sin ninguna cifra</b>. Es una laguna estructural de ese barrido. Y tres: <b>el denegación de acceso de una agencia oficial no es prueba de que un aviso no exista</b>; esta semana se ha comprobado que afecta por igual a avisos que existen con certeza, y la vía fiable para los avisos industriales es su repositorio estructurado público. <b>Casos abiertos para la próxima edición:</b> si la autoridad española abre actuación por el caso ferroviario, ahora que hay un detenido; si se recupera el sistema de emergencias marítimas, tercera semana sin novedad pública; si el hospital de Barcelona confirma el vector y notifica a la autoridad catalana, que cerraría la cadena del catálogo al incidente con fuente primaria; si el hospital de Burdeos ve publicados sus datos; si la agencia francesa confirma el proveedor como vía de entrada en Guadalupe; si el gran proveedor de software empresarial publica algo propio y fechado y notifica a su organismo federal; el informe posterior al incidente del mercado de criptoactivos, <b>cuarta edición pidiéndolo</b>, y qué regulador y qué exigencia están detrás del cambio de composición de su fondo de garantía del 28 de noviembre; el análisis de causa raíz prometido por el gestor de contraseñas; la resolución de la autoridad letona; si aparecen identificadores para los otros cinco fallos de los controladores de refrigeración y si sale la versión que los corrige; y la identidad de la ficha del colegio profesional canario, <b>tercera edición sin resolver</b>, que ya no es una laguna de búsqueda y necesita decisión.'
