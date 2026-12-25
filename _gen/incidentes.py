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
 ('«El Garante italiano multa a Meta con 805 millones y a Tinder con 11 millones.»',
  "<b>Trampa doble: de fecha y de regulador. Son de noviembre, y la segunda no es del Garante.</b> "
  "<b>Qué circula:</b> las dos sanciones juntas, en recopilatorios de diciembre, atribuidas al mismo regulador "
  "italiano y presentadas como sanciones de seguridad. "
  "<b>La primera sí es del Garante, y la fecha es otra:</b> 805 millones de euros a Meta, comunicado del "
  "<b>14 de noviembre de 2026</b>, por acceder a fotografías, vídeos y metadatos de los teléfonos de usuarios "
  "italianos <b>sin consentimiento específico</b>, con la norma violada identificada en el artículo 122 del "
  "código italiano de privacidad, que traspone la directiva de privacidad electrónica. "
  "<b>La segunda NO es del Garante:</b> los 11 millones son de la <b>autoridad irlandesa</b>, con decisión del "
  "<b>13 de noviembre de 2026</b>, contra la sociedad europea de la aplicación de citas, y no por permisos de "
  "aplicación sino <b>por el artículo 15.3 del Reglamento General de Protección de Datos</b>, es decir por no "
  "entregar copia completa de los datos a quien la pidió. "
  "<b>Y ninguna de las dos es una sanción de seguridad</b>, de modo que no entran en este registro por esa vía. "
  "<b>Por qué se publica como bulo:</b> porque un recuento de sanciones de diciembre que las incluya atribuye a "
  "un regulador una multa de otro, con fecha equivocada y materia equivocada."),
 ('«La filtración de la pasarela de pagos española afecta a entre dos y tres millones de tarjetas, según Redsys.»',
  "<b>Comprobado: esa cifra no es de Redsys, y además hay una tercera incompatible que tampoco es lo que "
  "parece.</b> "
  "<b>Qué sostiene la entidad:</b> <b>unas 500.000</b> tarjetas potencialmente comprometidas, menos del 0,34 por "
  "ciento del parque doméstico de medios de pago de su sistema. Lo mantiene y no lo ha cambiado. "
  "<b>De dónde sale la otra:</b> un diario económico publica <b>«hasta tres millones»</b> a partir de <b>dos "
  "entidades directamente afectadas</b>, no de Redsys ni del supervisor. La horquilla «entre dos y tres "
  "millones» es ya el fraseo de un tercer medio. "
  "<b>Y la tercera cifra, que es la peor atribuida:</b> una firma de seguimiento publica <b>119.904</b>, y "
  "<b>no son tarjetas de Redsys</b>: son las tarjetas <b>emitidas en España</b> dentro de un total de 737.793 "
  "validadas que esa firma atribuye a <b>tres procesadores distintos</b>. "
  "<b>Comprobado sobre su informe completo: no nombra a Redsys en ningún punto</b>, habla de «una plataforma "
  "española de orquestación de pagos». "
  "<b>Conclusión:</b> tres cifras, tres dueños y cero reconciliación. <b>Ninguna se puede presentar como dato de "
  "la entidad salvo las 500.000.</b> Y ni el Banco de España ni la autoridad de protección de datos han dado "
  "ninguna."),
 ('«La filtración de la cadena francesa de distribución afecta a 18 millones de clientes.»',
  "<b>Trampa de cifra: los 18 millones son tarjetas repartidas, no personas afectadas.</b> "
  "<b>Qué circula:</b> titulares de «millones de clientes» sobre la fuga de la base de fidelización. "
  "<b>De dónde sale el número:</b> de las <b>18 millones de tarjetas de fidelidad ya distribuidas</b> a clientes "
  "de la enseña, dato del informe anual de 2024 del banco del propio grupo. "
  "<b>Qué dice la entidad:</b> no ha dado <b>ninguna</b> cifra de afectados y <b>ni siquiera dice si afecta a "
  "toda la red o a una parte</b>. "
  "<b>Dónde se detectó la trampa, y conviene decirlo:</b> la señaló el mismo blog de fuente abierta que dio la "
  "noticia, advirtiendo que la cifra «no constituye en ningún caso un balance del ciberataque». "
  "<b>Salvedad de método, porque este boletín no desmiente de oído:</b> el informe anual del banco <b>no se ha "
  "abierto en fuente primaria</b>, de modo que la atribución está verificada en quien la formula y no en el "
  "documento de origen. Si se cita, se cita así."),
 ('«Los hospitales belgas con cirugías canceladas son un caso de diciembre de 2026.»',
  "<b>Trampa de fecha de once meses, y con una errata de consulta que la relanza.</b> "
  "<b>Qué circula:</b> el caso de un grupo hospitalario belga con al menos setenta cirugías canceladas y "
  "pacientes trasladados, presentado como actual. "
  "<b>Las fechas reales:</b> detectado el <b>martes 13 de enero de 2026</b>, con sistemas reiniciados el 5 de "
  "febrero de 2026. "
  "<b>Qué lo resucita:</b> una ficha enciclopédica que lo recoge <b>con fecha de consulta errónea de noviembre "
  "de 2026</b>, que es exactamente el tipo de sello que convierte un caso de enero en una noticia de diciembre. "
  "<b>Cómo figura en el registro:</b> como caso de enero de 2026, <b>nunca con fecha de diciembre</b>."),
 ('«En España ha habido más de veinte ciberataques en una semana.»',
  "<b>No es un bulo, es un recuento de avisos presentado como recuento de ataques, y lo advierte el propio "
  "registro del que sale.</b> "
  "<b>Qué circula:</b> el titular de una oleada de más de veinte ciberataques en España en siete días. "
  "<b>Qué es en realidad:</b> una lista de <b>notificaciones y avisos publicados</b>, no de intrusiones. "
  "<b>Y lo dice la fuente, literal:</b> «La fecha corresponde al aviso o a la publicación citada», y además "
  "advierte de que no garantiza listarlas todas. "
  "<b>El sesgo que explica media oleada, también en sus palabras:</b> «Más notificaciones no significa más "
  "brechas en la misma proporción. <b>Cuando falla un proveedor, cada organización afectada puede enviar la "
  "suya</b>». "
  "<b>Por qué importa esta semana en concreto:</b> porque dos de los incidentes de la edición son de proveedor, "
  "y cada comercio afectado publica su propio aviso. "
  "<b>Regla que se mantiene:</b> cualquier cifra de ataques semanales tomada de un agregador es <b>un recuento "
  "de notificaciones</b>, y así hay que citarla."),
 ('«Este agregador lista los ciberataques de 2026 en Alemania y en el mundo.»',
  "<b>El cero falso conocido, quinta edición consecutiva, y sigue saliendo en primeras posiciones.</b> "
  "<b>Qué promete:</b> rótulos de ataques actuales en Alemania y en el mundo para 2026. "
  "<b>Qué sirve:</b> entradas antiguas y ninguna de la ventana. "
  "<b>Por qué es peor que un bulo:</b> porque un bulo afirma algo falso y esto <b>afirma que no hay nada</b>, "
  "que es el error que no se detecta. "
  "<b>Sigue vetado como fuente de ventana.</b>"),
]

LAGUNAS = '<b>El registro crece en veinticinco entradas, suma diez actualizaciones sobre diez entradas antiguas, sube de nivel la causa de un caso que llevaba cuatro meses abierto y cierra cuatro seguimientos.</b> Seis fichas desarrolladas y diecinueve filas de tabla, con seis países. <b>Lo que de verdad pasó esta semana en el registro es un ascenso de etiqueta, y es el que este boletín llevaba esperando desde agosto.</b> <b>La campaña contra los controladores de refrigeración de la distribución alimentaria pasa de causa publicada en prensa a causa confirmada oficialmente</b>, porque la sostiene un acto jurídico de la Unión en vigor y no una noticia. <b>Es la demostración de para qué sirven dos campos y no uno:</b> el hecho estaba confirmado desde octubre por tres equipos de respuesta nacionales y por una cadena en su propia web, y la causa tardó cuatro meses más en poder escribirse. <b>Con un solo campo, ese caso habría estado mal etiquetado los cuatro meses, en un sentido o en el otro.</b> <b>Las dos cautelas que no desaparecen por haber ganado:</b> la cifra de 700 supermercados la publica el Consejo en su motivación y <b>no se ha podido establecer quién la produjo originalmente</b> ni existe validación independiente, y <b>ninguna de las cadenas afectadas ha reaccionado</b> a la atribución. <b>El patrón de vectores de la tanda, que sigue siendo el argumento de fondo.</b> De las veinticinco entidades nuevas, <b>solo una lleva vector distinto de sin determinar</b>, y es el grupo de comunidades de compras, <b>porque la propia entidad declara que la entrada fue por una herramienta de un proveedor externo</b>. <b>Las otras veinticuatro van sin determinar.</b> <b>Y el caso que mejor explica por qué no se infiere es justo esa única excepción.</b> La misma entidad describe el mismo vector <b>de tres maneras distintas en cuatro avisos</b>: la versión española añade «ampliamente utilizado en la industria», la alemana y la polaca dicen «de un proveedor externo» y la austriaca solo «una herramienta de software externa». <b>Ninguna de las cuatro nombra al proveedor ni a la herramienta.</b> <b>Y hay una versión que contradice al comunicado y que NO se publica, porque no se ha podido verificar.</b> Circula, atribuida a un comentario en el foro alemán de la propia entidad, que la entrada no habría sido por esa herramienta sino por software libre en el portátil de un empleado. <b>Se ha intentado por cuatro vías y ninguna la sostiene:</b> los comentarios no viajan en el documento de la página, el enlace permanente del comentario responde con recurso ya retirado, la ruta de la interfaz devuelve no encontrado, y al menos una publicación profesional alemana <b>da los comentarios por desactivados</b>. <b>Tres piezas alemanas leídas no la transcriben, y dos dicen expresamente que el método de hash no consta en el comunicado.</b> <b>Por eso no va entre comillas, con autor y con fecha: va como laguna declarada.</b> Publicar una contradicción documentada exige poder enseñar el segundo canal, y aquí no se puede. <b>Lo español de la semana, y es una tanda entera.</b> Entran veinte entidades españolas, y el reparto de calidad de fuente es el dato: <b>siete tienen aviso propio verificado</b>, con el gestor aeroportuario a la cabeza, que publica en dos días, nombra <b>las cinco autoridades</b> a las que ha acudido y deslinda la operativa del dato. <b>Las otras trece constan por un recuento de prensa</b> y sus canales propios no se han abierto uno a uno: <b>no es un cero, es una laguna, y en trece entradas a la vez</b>. <b>Un negativo verificado que vale más que muchos positivos.</b> Dos grupos sanitarios privados fueron <b>preguntados expresamente el 12 de diciembre</b> por cuántas personas estaban afectadas y <b>ninguno de los dos dio cifra</b>. No es que no se sepa: es que se preguntó y no se contestó, y eso es un dato distinto y mejor que un «sin determinar». <b>Dos casos que enseñan a no confundir acceso con brecha.</b> Una entidad pública estatal declara haber cortado un acceso no autorizado y <b>descarta por ahora filtración de datos personales</b>: publicarlo como brecha de datos sería afirmar más de lo que dice la fuente. Y una plataforma de pagos <b>apagó su servicio preventivamente</b> y dice no haber encontrado extracción, de modo que lo que hay es una decisión de continuidad y no un robo confirmado. <b>Cuatro seguimientos cerrados, y los cuatro con documento.</b> Uno: el gestor de contraseñas <b>publicó su análisis de causa raíz</b>, y corrige lo que este registro decía, porque ya no es «una cuenta y no se sabe cómo»: la entidad declara señuelo de empleo ejecutado en equipo personal y pivote por una sesión remota abierta. Dos: la aseguradora estadounidense <b>presentó su formulario de hecho relevante</b> el 15 de diciembre, que era el negativo más limpio del seguimiento y ya no lo es. Tres: el informe preliminar de la caída de almacenamiento en la nube <b>se publicó</b> hacia el 17 de diciembre y el proveedor <b>mantiene que no hubo actividad maliciosa</b>, con la causa en un defecto propio activado por su propio escáner de seguridad. Y cuatro: del fabricante de infraestructura como código hay aviso propio pero <b>NO consta análisis de causa raíz</b>, y no se afirma que exista. <b>Dos avisos de método nuevos.</b> Uno: <b>el perfil corporativo en una red social puede ser el único canal propio que existe</b>, como ha pasado con la pasarela de pagos española, que no tiene sala de prensa, ni centro de anuncios, ni página de estado, y cuya web redirige entera a un portal de autenticación. Dos: <b>la página de estado puede mentir por omisión mientras el blog ya lo cuenta</b>, y esta semana un proveedor de reseñas con aviso firmado por su primer ejecutivo seguía marcando todos los sistemas operativos cinco días después. <b>Dos huecos de taxonomía que siguen abiertos y necesitan decisión.</b> El primero, el de vector: una <b>vulnerabilidad propia, no identificada y declarada por la víctima</b> sigue sin casilla. <b>El segundo sigue costando entradas:</b> no hay nivel de causa para <b>una entidad que niega expresamente que el origen fuera un ataque</b>, de modo que la caída de almacenamiento en la nube del 13 de diciembre, con la causa cibernética descartada por el proveedor y dieciocho horas y media de impacto sobre veinticinco servicios dependientes, <b>sigue fuera del registro</b>. Es lo honesto y deja fuera un incidente de consecuencia material grande. <b>Fuentes no alcanzadas, una a una.</b> El perfil propio de la pasarela de pagos, cuya publicación <b>no se ha podido abrir en su origen</b>, de modo que su texto consta por cuatro transcripciones coincidentes. La página del aviso austriaco del grupo de comunidades de compras, con verificación anti robot que <b>no se ha tocado</b>, de modo que su fecha exacta consta pero sin abrir. La categoría de anuncios del sitio británico del mismo grupo, <b>no localizada</b>, de modo que para el sitio francés el «no hay aviso» está comprobado abriendo su categoría y para el británico <b>solo por ausencia en buscador</b>, y así se dice. El aviso propio de la empresa de paquetería, un intento. Y el diario económico que publica la cifra mayor del caso de las tarjetas, bloqueado al recuperador. <b>Y lo que no se ha barrido, que también hay que decirlo:</b> los canales propios de las trece entidades españolas de la tanda de prensa, las designaciones nacionales de entidades críticas de los veintisiete y las autoridades de protección de datos de los Länder alemanes. <b>No se afirma ningún cero sobre ellos.</b> <b>Casos abiertos para la próxima edición.</b> El <b>26 de diciembre</b>, que es el plazo que un grupo extorsionador fijó para publicar los datos de la multinacional de alimentación, cuya propia página lleva <b>once días sin tocarse</b>. Si el grupo de comunidades de compras <b>corrige su comunicado</b> o da por fin cifra de cuentas, y si alguna de las dos autoridades implicadas se pronuncia. Si la pasarela de pagos publica categorías de datos en canal propio y no solo preguntada por un medio, y si la autoridad de protección de datos exige la comunicación a los titulares por la vía del artículo 34.4. Si el proveedor de reseñas dice por fin <b>cómo entraron, cuándo empezó el acceso y a qué reguladores ha notificado él</b>. Si los dos grupos sanitarios privados dan cifra. Si la autoridad letona resuelve su expediente sobre la operadora de telecomunicaciones, <b>sexta semana sin decisión</b>. Y si el fabricante de infraestructura como código publica causa raíz.'
