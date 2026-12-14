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
 ('«Ciberataque a Hacienda con los datos fiscales y bancarios de 47,3 millones de contribuyentes.»',
  "<b>Comprobado y desmentido por el propio ministerio, y además es de febrero de 2026, no de ahora.</b> "
  "<b>Qué se reclamaba:</b> un actor afirmaba tener a la venta una base con documento de identidad, datos "
  "bancarios y datos fiscales de unos <b>47,3 millones de ciudadanos</b>, difundida por una firma de seguimiento de "
  "filtraciones. "
  "<b>Qué dijo el ministerio, con este literal:</b> que <b>no ha encontrado rastro de ningún ciberataque que haya "
  "provocado un robo de datos o un acceso no deseado a sus sistemas</b>. Lo descartó el 3 de febrero de 2026. "
  "<b>Por qué sigue molestando:</b> las búsquedas de ciberataque y datos en España lo devuelven en primeras "
  "posiciones <b>con el marco afirmativo y sin el desmentido</b>, y conviven piezas de febrero que lo presentan como "
  "brecha consumada. "
  "<b>Qué es en realidad:</b> una reivindicación no verificada y <b>expresamente negada por la entidad</b>. Si se "
  "cita alguna vez, se cita como bulo y con fecha de febrero de 2026."),
 ('«Los hospitales de Valladolid, Zamora y Salamanca comunican ahora una brecha de datos de pacientes.»',
  "<b>Es la trampa de fecha más grande de la tanda: tres años y medio de desfase, y cierra un pendiente abierto "
  "desde la edición 011.</b> "
  "<b>Qué circula:</b> tres comunicados de tres gerencias hospitalarias sobre una brecha en un proyecto de registro "
  "de pacientes, <b>ninguno de los tres con fecha en el cuerpo ni en la firma</b>, y los tres leen como actuales. "
  "<b>Cómo se ha roto el bloqueo:</b> yendo al canal del encargado del tratamiento y no al de los hospitales. El "
  "grupo de trabajo científico que gestiona el registro <b>sí tiene página propia fechada</b>. "
  "<b>Qué dice esa página:</b> que el proveedor tecnológico, actuando como encargado, detectó el incidente el "
  "<b>miércoles 14 de junio de 2023</b>, con última actualización de la página el <b>11 de julio de 2023</b>. "
  "<b>Comprobación de consistencia:</b> el 14 de junio de 2023 fue efectivamente miércoles, de modo que no es una "
  "errata. "
  "<b>Conclusión:</b> es un caso de <b>junio de 2023 replicado sin fecha en tres portales</b>, no un caso "
  "multihospitalario nuevo. <b>No entra en el registro como incidente actual.</b>"),
 ('«Esa página se actualizó hoy, luego el incidente es de hoy.»',
  "<b>Trampa de sello nueva, hermana del parámetro rompecachés, y por poco mete un caso de 2023 en diciembre de "
  "2026.</b> "
  "<b>Qué pasa:</b> la misma página que declara en su campo de documento «última actualización: 11 de julio de "
  "2023» muestra <b>en el pie un sello con la fecha de hoy</b>. "
  "<b>Qué es ese sello:</b> una plantilla del gestor de contenidos, <b>no la fecha del documento</b>. "
  "<b>Qué habría pasado de tomarlo por bueno:</b> el caso habría entrado como incidente de diciembre de 2026, con "
  "tres años y medio de error. "
  "<b>Regla que se añade al método:</b> cuando una página muestre <b>dos sellos de actualización</b>, vale el del "
  "campo del documento y no el del pie, y la prueba definitiva la da siempre <b>una fecha en el cuerpo</b>."),
 ('«Indra ha sufrido un ataque de ransomware con plazo de filtración.»',
  "<b>Trampa de fecha: el caso es de julio de 2026, no de diciembre.</b> "
  "<b>Qué circula:</b> varias piezas <b>sin fecha visible</b> sobre la confirmación de un ataque de rescate en una "
  "filial, con reivindicación de un grupo y plazo de publicación, que se leen como actuales. "
  "<b>Dónde está en realidad:</b> la cobertura indexada lo sitúa en <b>julio de 2026</b>, y el instituto nacional "
  "tiene una pieza propia sobre el incidente en esa filial. "
  "<b>Si alguna vez entra en el registro:</b> entra con fecha de julio de 2026, con la nota de que la compañía lo "
  "calificó de impacto mínimo y de que <b>la reivindicación de filtración es de atacante</b>. "
  "<b>Pendiente honesto:</b> fechar la pieza del instituto, que no se ha abierto."),
 ('«El pirateo del programa médico francés vuelve a la actualidad.»',
  "<b>Trampa de fecha servida por el propio titular, que dice literalmente que el caso reaparece.</b> "
  "<b>Las fechas reales:</b> el ataque es de finales de 2025, el comunicado propio es del <b>26 de febrero de "
  "2026</b> y la pieza que lo resucita está fechada el 27 de febrero de 2026. "
  "<b>Por qué importa:</b> aparece en cualquier búsqueda actual sobre brechas sanitarias francesas y es fácil "
  "contarlo como de diciembre. "
  "<b>Cómo figura en el registro:</b> entra <b>esta semana como alta tardía</b>, pero con fecha de conocimiento "
  "público de febrero de 2026, <b>nunca con fecha de diciembre</b>."),
 ('«Este agregador lista los ciberataques de 2026 en Alemania y en el mundo.»',
  "<b>El cero falso conocido, cuarta edición consecutiva, y vuelve a salir en primeras posiciones.</b> "
  "<b>Qué promete:</b> rótulos de ataques actuales en Alemania y en el mundo para 2026. "
  "<b>Qué sirve:</b> entradas antiguas y ninguna de la ventana. "
  "<b>Por qué es peor que un bulo:</b> porque un bulo afirma algo falso y esto <b>afirma que no hay nada</b>, que es "
  "el error que no se detecta. "
  "<b>Sigue vetado como fuente de ventana.</b>"),
 ('«Hay un día cero de validación de certificados en una biblioteca criptográfica embebida.»',
  "<b>No confirmado, y por eso no se publica.</b> "
  "<b>De dónde sale:</b> de un listado nacional de avisos que lo etiqueta como día cero coordinado. "
  "<b>Qué dice la fuente del proyecto:</b> su índice responde y trae <b>ciento ocho avisos de 2026, ninguno de "
  "diciembre</b>, todos los recientes del lote de noviembre. "
  "<b>El candidato más próximo por descripción</b> es de ese lote de noviembre. "
  "<b>Por qué no se puede cerrar del todo:</b> la parte nacional no se ha podido contrastar porque esa fuente no se "
  "alcanzó. <b>Queda como no confirmado, no como desmentido.</b>"),
]

LAGUNAS = '<b>El registro crece en veintiuna entradas, suma once actualizaciones sobre once entradas antiguas, corrige dos cosas que publicó mal, cierra cuatro pendientes arrastrados y saca un caso entero de 2026 porque era de 2023.</b> Siete fichas desarrolladas y catorce filas de tabla, con doce países. <b>Y el hilo de la semana es la casilla que llevaba una edición vacía a propósito.</b> <b>El vector de falta de doble factor se añadió el 7 de diciembre y se dejó deliberadamente sin ninguna entrada</b>, porque la única atribución disponible entonces no estaba sostenida por la fuente principal. <b>Esta semana la llena un regulador</b>, que es exactamente como debía llenarse: la autoridad francesa de protección de datos publica el requerimiento a su propia hacienda y declara por escrito que el acceso remoto a dos portales carecía de protección adecuada por ausencia de autenticación multifactor. <b>Con eso se corrige el vector de una entrada que llevaba desde la edición 003 sin determinar</b>, y pasa a equipo de empleado comprometido, credenciales y falta de doble factor, los tres declarados. <b>No se ha tocado ni un hecho, ni una cifra, ni una fuente, ni una etiqueta: solo la casilla y su nota.</b> <b>Es además el mejor material de concienciación del trimestre</b>, porque la autoridad publica los seis fallos encadenados y <b>cinco de los seis son controles básicos</b> que cualquier auditoría mide. <b>El patrón de vectores de la tanda, que es el argumento de fondo.</b> De las veintiuna entidades nuevas, <b>solo cuatro llevan vector distinto de sin determinar</b>: dos de tercero o proveedor, las dos <b>porque lo declara la entidad afectada</b>, una aerolínea que escribe que el incidente ocurrió dentro de los sistemas del proveedor y no afectó a los suyos, y una cadena de distribución australiana. <b>Las otras diecisiete van sin determinar.</b> <b>Y hay dos casos gemelos que explican mejor que ninguna teoría por qué no se infiere.</b> Una empresa de logística dice que se usaron <b>dos cuentas internas comprometidas</b> y no dice cómo se comprometieron; un gestor de contraseñas dice que se usó <b>la cuenta de un empleado</b> y lleva tres semanas sin decir cómo. <b>Tener identificada la cuenta no es tener identificado el vector</b>, y etiquetar cualquiera de los dos como credenciales, phishing, equipo de empleado o falta de doble factor sería inventarse la prueba. <b>Lo español de la semana, y es una plantilla útil.</b> Un grupo hospitalario privado grande publica aviso en canal propio, declara la fecha en que conoció el incidente, nombra a <b>las tres autoridades</b> a las que ha acudido y describe las categorías de datos, <b>incluidos datos de salud de la historia clínica</b>, y aun así <b>no da ni una cifra de pacientes</b> y <b>nunca usa la palabra ciberataque</b>. Ha hecho en ocho días lo que el caso ferroviario no ha hecho en siete semanas. <b>Confirma la tesis del registro: el detalle descriptivo y la cuantificación son decisiones independientes.</b> <b>Cuatro pendientes cerrados, y los cuatro con documento.</b> Uno: el literal de los dos vectores de la clínica australiana de reproducción asistida <b>queda fijado en el anuncio del emisor</b>, fechado el 4 de diciembre, y ya no lo sostiene la prensa. Dos: el proveedor alemán de nube <b>sí nombra al organismo federal</b>, y lo hace en su sala de prensa y no en su página de estado, y confirma acceso no autorizado a datos de acceso y de configuración sin pronunciarse sobre la toma específica de claves de red privada. Tres: el hospital universitario de Guadalupe <b>recupera la historia clínica el 10 de diciembre</b> y reinicia la radioterapia, con la corrección intacta, porque en toda la página de la agencia regional <b>no aparece ni la agencia nacional ni ningún proveedor</b>. Y cuatro: los medios daneses entran, <b>y hay que corregir el registro, porque no son dos grupos sino uno con nueve cabeceras</b>, verificado con agencia y con comunicado propio. <b>Dos correcciones de fondo, y la segunda es nuestra.</b> La primera, la de los medios daneses. <b>La segunda, y es la que importa:</b> este registro venía publicando que el fabricante de controladores de refrigeración <b>declaraba explotación activa</b> de un identificador y que el catálogo estadounidense no lo recogía. <b>No es así:</b> los dos registros que ese fabricante asigna como autoridad de numeración <b>no llevan declaración de explotación ni marca de madurez</b>. <b>La atribución es del catálogo, no del fabricante.</b> Lo que sí hay, verificado sobre el catálogo íntegro, es un fabricante que lleva <b>veinticuatro días prometiendo en futuro</b> un parche crítico mientras tres vulnerabilidades suyas tienen plazo federal vencido. <b>Tres avisos de método nuevos, y los tres se reutilizan cada lunes.</b> Uno: <b>el centro de respuestas se suma a la lista de canales propios</b>, porque la cronología fechada de una multinacional de alimentación estaba ahí y no en su nota de prensa, que es la repetición exacta de la lección del gran robo de criptoactivos. Ya son seis sitios: sala de prensa, página de estado, centro de anuncios, centro de ayuda, banner de portada y centro de respuestas. Dos: <b>la página de contacto puede ser la ruta buena</b> cuando la entidad no tiene sala de prensa, como pasó con una clínica parisina. Y tres: <b>dos canales propios de la misma empresa pueden tener distinto nivel de detalle</b>, y esta semana la sala de prensa nombró al regulador y la página de estado no. <b>Un hueco de taxonomía que se creía abierto y NO lo está.</b> Se propuso añadir un sector de agua y saneamiento por la empresa de aguas de Lisboa. <b>No hace falta:</b> el sector existente se llama literalmente <b>energía y agua</b>, de modo que no es un encaje por aproximación sino la casilla correcta. <b>No se ha tocado la taxonomía y no se ha tocado la maqueta.</b> <b>Dos huecos que sí siguen abiertos y necesitan decisión.</b> El primero, el de vector: una <b>vulnerabilidad propia, no identificada y declarada por la víctima</b> no encaja en ninguna casilla, y ha aparecido dos veces más esta semana, en la clínica australiana y en el grupo de medios danés, que dicen «una vulnerabilidad en el sitio web» y «una vulnerabilidad en un acceso de sistema» sin identificador, sin producto y sin decir si había parche. Las dos van hoy por vulnerabilidad conocida, que es un encaje forzado. <b>El segundo es nuevo:</b> no hay nivel de causa para <b>una entidad que niega expresamente que el origen fuera un ataque</b>. La etiqueta de causa sin determinar dice en su propia explicación que no es lo mismo que negarlo, de modo que la caída de almacenamiento en la nube del 13 de diciembre, con la causa cibernética descartada por el proveedor, <b>no entra en el registro y se cuenta como asunto</b>. Es lo honesto, pero deja fuera incidentes de consecuencia material relevante. <b>Lo que no se ha movido, con la fuente respondiendo.</b> El caso ferroviario español, <b>sexta edición sin cerrar y sin fusionar</b>, con la prensa todavía sin coincidir en qué cuerpo policial practicó la detención y sin nota de ninguno de los dos. El hospital de Barcelona, con el cero <b>ahora verificado en el índice correcto del dominio nuevo</b> de la autoridad catalana, y con la trampa de índice confirmada: las apariciones de la etiqueta de ciberataques son entradas del índice alfabético de temas, no noticias. El gestor de contraseñas, con su análisis de causa raíz <b>prometido y no publicado</b> y cero movimiento desde el 3 de diciembre. Y la otra aseguradora estadounidense, que <b>no nombra al proveedor de fotografías</b> y cuyo nexo con el centro médico universitario sigue sin confirmarse. <b>Un negativo verificado que vale más que muchos positivos.</b> La aseguradora estadounidense parada desde el 23 de noviembre <b>sigue sin presentar comunicación de hecho relevante</b>, y esto está comprobado en el registro del supervisor: su último formulario de hecho relevante es del 19 de noviembre, anterior al inicio de la caída, y desde entonces solo hay dos formularios ajenos. <b>Sigue sin decir el tipo de ataque</b>, y su primer ejecutivo dijo en una sesión interna que la desconexión fue deliberada, lo que <b>no es lo mismo que decir que hubo un ataque</b>. Entra como <b>hecho oficial con causa desconocida</b>, que junto a los economatos militares es el mejor ejemplo vivo de esa combinación. <b>Fuentes no alcanzadas, una a una, porque no es lo mismo que no haya nada.</b> Los canales propios de <b>siete entidades alemanas y polacas</b> dadas de alta esta semana, que constan todas por un mismo blog de fuente abierta que cita sus correos y avisos: <b>no es un cero, es una laguna, y en siete entradas a la vez</b>. El índice de avisos del fabricante de controladores, cuarta edición denegando el acceso, cuatro intentos con dos captadores. El servidor de anuncios del mercado australiano, un intento, de modo que el anuncio se ha leído reproducido íntegro por un agregador. Los canales propios de la aerolínea y de su proveedor de pagos, dos intentos, con las citas literales procedentes de un medio especializado. El canal propio del ministerio del interior checo y el de su autoridad nacional de ciberseguridad, un intento por ruta. Y el canal propio del hospital universitario de Guadalupe, dos intentos, con la agencia regional como fuente oficial suficiente para el hecho. <b>Y lo que no se ha barrido, que también hay que decirlo:</b> las designaciones nacionales de entidades críticas de los veintisiete, las autoridades de protección de datos de los Länder alemanes, y tres fabricantes de la ficha de vigilancia. <b>No se afirma ningún cero sobre ellos.</b> <b>Casos abiertos para la próxima edición.</b> El <b>26 de diciembre</b>, que es el plazo que un grupo extorsionador ha fijado para publicar los datos de la multinacional de alimentación, y que es el día en que se sabrá si las dos reclamaciones casi idénticas eran reales. El informe preliminar de la caída de almacenamiento en la nube, prometido <b>hacia el 17 de diciembre</b>. El análisis de causa raíz del gestor de contraseñas y el de la plataforma de infraestructura como código, los dos prometidos. Si la cadena australiana publica por fin afectados reales y si verifica la muestra, y si dice si su segundo incidente está vinculado al primero. Si la aseguradora estadounidense presenta por fin su comunicación de hecho relevante, que es el negativo más limpio del seguimiento. Si el proveedor de nube alemán publica la fecha de inicio del acceso, que él mismo dice que publicará cuando esté determinada con fiabilidad. Si el grupo hospitalario español da por fin una cifra de pacientes. Y si la autoridad letona resuelve su expediente sobre la operadora de telecomunicaciones, abierto de oficio desde el 13 de noviembre y todavía sin decisión.'
