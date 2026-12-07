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
 ('«Alerta por ciberataque en España: caos logístico y falta de peritos.»',
  "<b>Es la peor de la semana y sale en primera posición.</b> <b>Es de marzo de 2026, actualizada en noviembre, y se "
  "sirve con mobiliario de diciembre.</b> Describe «una de las mayores redes de logística y distribución de la "
  "península» con pantallas bloqueadas, cuenta atrás y rescate millonario, <b>sin nombrar la entidad, sin fecha del "
  "incidente, sin cifra y sin una sola fuente primaria enlazada</b>. <b>Qué es en realidad:</b> una pieza "
  "promocional de cursos con un incidente decorativo. <b>Regla que la deshace:</b> un incidente que no se puede "
  "verificar desde la propia pieza no es un incidente, es un reclamo. <b>No entra.</b>"),
 ('«La brecha de Naturgy de esta semana afecta a medio millón de clientes y lleva datos bancarios dentro.»',
  "<b>Son dos brechas distintas de la misma empresa, y mezclarlas publica un número falso. Es la trampa más "
  "peligrosa de la ventana, porque una de las dos sí está dentro.</b> <b>La brecha de mayo:</b> publicada el 1 de "
  "mayo de 2026, en <b>base de datos propiedad de un proveedor</b>, <b>con datos bancarios incluidos</b>, afectando "
  "al <b>3 % de los usuarios comerciales en España</b> según portavoz de la matriz. <b>Fuera de ventana.</b> <b>La "
  "brecha de diciembre, que es la que está en el registro:</b> detectada el 2 de diciembre, en <b>la "
  "distribuidora</b>, <b>sin datos bancarios</b>, afectando al <b>4 % de los clientes de la distribuidora</b> según "
  "la propia distribuidora. <b>No son la misma brecha, no afectan a la misma sociedad del grupo, no afectan a las "
  "mismas categorías de datos y sus porcentajes se calculan sobre bases distintas.</b> No se suman, no se fusionan "
  "cronologías y no se arrastra el medio millón. <b>Y hay una segunda trampa dentro del mismo documento de mayo:</b> "
  "la dirección web, el título social y las metadescripciones de la pieza dicen <b>medio millón</b>, y el titular "
  "visible y el cuerpo dicen <b>200.000</b>, sin que el artículo explique la discrepancia. <b>El 200.000 tampoco es "
  "de la empresa:</b> la empresa dio un porcentaje y el medio lo multiplicó por una base de unos siete millones que "
  "estimó él. <b>Quien cita medio millón de clientes está citando un campo de metadatos.</b>"),
 ('«La sanción italiana de dos millones por geolocalizar a vigilantes es del 1 de diciembre.»',
  "<b>Es la trampa inversa, y es la más fina de la semana: aquí el riesgo no es publicar algo viejo como nuevo, sino "
  "publicar dos fechas intercambiadas.</b> <b>La decisión es del 25 de noviembre de 2026, fuera de ventana.</b> <b>El "
  "conocimiento público es del 1 al 3 de diciembre, en ventana.</b> Quien ponga la fecha de la decisión como fecha de "
  "divulgación pierde el caso; <b>quien ponga la de divulgación como fecha de la decisión falsifica el documento</b>. "
  "<b>Y hay una tercera trampa dentro:</b> los <b>7.345 empleados</b> de la empresa a 30 de junio de 2026 <b>no son "
  "los afectados</b>; los afectados son los tres reclamantes más todo el personal con funciones de guardia armada, "
  "<b>grupo cuyo tamaño la resolución no da</b>. <b>Y la sanción no es firme en sentido estricto:</b> cabe oposición "
  "ante el tribunal ordinario en treinta días, sesenta si el recurrente reside en el extranjero. <b>En el registro "
  "va etiquetada como sanción firme con esa reserva escrita, y con el importe nominal y el reducido por separado.</b>"),
 ('«Los 14 millones de registros de la cadena australiana son 14 millones de personas afectadas.»',
  "<b>No lo son, y lo dice la propia entidad en la misma frase que da la cifra.</b> Literal: la base de datos "
  "relevante <b>contiene</b> aproximadamente 14 millones de registros de socios y clientes australianos, y <b>el "
  "número de socios y clientes afectados está en evaluación</b>. <b>Es el tamaño de la tabla, no el recuento de "
  "personas.</b> <b>Por qué está aquí y no solo en la ficha:</b> porque es la clase de cifra que entra en una "
  "presentación el lunes y se queda tres meses, y porque la entidad ha hecho lo correcto al acompañarla de su "
  "reserva. <b>Cuando la entidad acompaña la cifra de su reserva, la reserva se publica con la cifra.</b>"),
 ('«La brecha de Aura, con 900.000 registros, es de diciembre de 2026.»',
  "<b>Es de marzo de 2026, y además la cifra está mal leída, con un factor de veintiséis.</b> Apareció <b>en primera "
  "posición</b> de la búsqueda general de incidentes de diciembre, por la vía de una entrada de enciclopedia sin "
  "fecha visible en el fragmento. <b>Verificado abriendo el medio original: publicado el 19 de marzo de 2026.</b> "
  "<b>Y la cifra:</b> los 900.000 registros son registros <b>en una herramienta de marketing de una empresa que la "
  "entidad adquirió en 2021</b>, mientras que <b>su propio aviso habla de unos 20.000 clientes actuales y 15.000 "
  "antiguos, es decir unas 35.000 personas</b>. <b>Nueve meses de desfase y un factor de veintiséis.</b> Vetada como "
  "entrada de la ventana."),
 ('«La brecha de la plataforma educativa con 275 millones de usuarios es de esta semana.»',
  "<b>Es de mayo de 2026, con siete meses de desfase, y arrastra una trampa de cifra de las gordas.</b> Cronología "
  "verificada: acceso el 25 de abril, divulgación en su página de estado el 1 de mayo, segundo ataque que sustituyó "
  "la página de acceso el 7 de mayo y acuerdo con el actor no autorizado el 11 de mayo. <b>Y las magnitudes que "
  "circulan son tres, de tres fuentes distintas, y no se suman ni se promedian:</b> los <b>275 millones de usuarios, "
  "3,65 terabytes y cerca de 9.000 centros</b> son <b>reclamación de atacante no verificada</b>; <b>hasta 200 "
  "millones de personas</b> es de un ministro regional de educación; y <b>42.000</b> es de una universidad concreta. "
  "<b>El rumor de un pago de diez millones de dólares sigue sin confirmar.</b>"),
 ('«La brecha de la plataforma neozelandesa de historia clínica, con 126.000 pacientes, es de diciembre.»',
  "<b>Es de enero de 2026. Once meses de desfase, y es la trampa más insistente de la semana: apareció cuatro veces, "
  "en dos búsquedas distintas de diciembre y en una de noviembre.</b> Verificada por dos medios neozelandeses "
  "fechados el 8 de enero de 2026 y días siguientes. <b>Aviso de método:</b> cuando una misma pieza antigua reaparece "
  "cuatro veces en un solo barrido, no es casualidad del buscador, es posicionamiento; conviene vetarla por nombre en "
  "el barrido de la semana siguiente."),
 ('«La clínica australiana de reproducción asistida ya tuvo un ciberataque en 2025.»',
  "<b>Es una trampa de ENTIDAD, no solo de fecha, y es la más sutil del barrido.</b> Una búsqueda sobre la brecha de "
  "diciembre de 2026 devolvió una pieza de <b>febrero de 2025</b> que trata de <b>otro operador</b>, en la que la "
  "entidad de esta semana solo aparece mencionada de pasada como una de las tres que concentran el 80 % de los "
  "ingresos del sector. <b>Si se toma esa pieza como fuente, se atribuye a una entidad un incidente de otra con "
  "veintidós meses de desfase.</b> <b>Y hay un riesgo simétrico en sentido contrario:</b> la entidad de esta semana "
  "<b>sí</b> tuvo titulares en 2025, pero <b>por dos intercambios de embriones y no por un ciberataque</b>, y su "
  "incidente cibernético anterior es <b>de 2019</b>, por correos fraudulentos. <b>Tres hechos distintos, dos "
  "entidades y tres años, todos a un clic de confundirse.</b>"),
 ('«El ayuntamiento madrileño con 776 gigabytes filtrados es de esta semana.»',
  "<b>Es de agosto de 2026, y la cifra se invalida sola.</b> Su comunicado propio es del 28 de agosto de 2026, "
  "actualización de un incidente comunicado el 21 de agosto. <b>Y el detalle que basta para descartar la cifra:</b> "
  "las cifras del atacante <b>oscilan entre 77 y 776 gigabytes según el medio que la recoja</b>. Un factor de diez "
  "entre fuentes es una cifra que no se publica. <b>Fuera de ventana.</b> <b>Y un segundo ayuntamiento madrileño en "
  "la misma trampa:</b> otra pieza se sirve como actual con el marco «el ciberataque sufrido ayer», y ese ayer es el "
  "<b>15 de septiembre de 2026</b>. Útil de todos modos por un dato de contexto que sí aporta: fue el tercer "
  "ciberataque municipal en la Comunidad de Madrid desde mayo."),
 ('«La brecha de la eléctrica española con 20 millones de clientes se comunicó a la AEPD este diciembre.»',
  "<b>Es de enero de 2026, y la cifra no es ni de la empresa ni de la autoridad.</b> Aparece en los primeros puestos "
  "al buscar brechas comunicadas a la autoridad española en diciembre de 2026, y sus piezas son del 13 y el 17 de "
  "enero. <b>Fuera de ventana.</b> <b>Y los 20 millones de clientes que circulan asociados salen de un blog de "
  "peritaje</b>, no de la empresa ni de la autoridad. <b>Cifra sin procedencia, no se publica.</b>"),
 ('«El proveedor de alojamiento español con 129 gigabytes y 342.623 ficheros filtrados es de ahora.»',
  "<b>Es de julio de 2026 y tiene desmentido expreso de la supuesta matriz.</b> La operadora declaró a un medio "
  "especializado que <b>los datos filtrados no corresponden ni a ella ni a ninguna de sus empresas</b>, nombrando "
  "expresamente a la filial citada. <b>La cifra la reivindica un grupo de extorsión y su origen es un mensaje en una "
  "red social.</b> <b>Fuera de ventana y con desmentido.</b> Es el caso que conviene tener a mano cuando un cliente "
  "pregunta si una filtración reivindicada en una red social cuenta como brecha."),
 ('«Las dos sanciones millonarias de la autoridad irlandesa son de diciembre.»',
  "<b>No, y además ninguna de las dos es una brecha de seguridad, que es el error de clasificación que más se repite "
  "con estas piezas.</b> <b>La de 403 millones de euros:</b> fecha de la decisión final, <b>21 de septiembre de "
  "2026</b>, nota del 23. No es seguridad: es licitud, lealtad, transparencia, responsabilidad proactiva y "
  "conservación. <b>La de 11 millones:</b> <b>13 de noviembre de 2026</b>, leído en el cuerpo. Tampoco es seguridad: "
  "es el <b>derecho de acceso</b>, por una herramienta de descarga de datos propios que no entregaba copia completa. "
  "<b>Y el aviso de método, que van nueve de nueve:</b> en esa autoridad hay que abrir la ficha y leer la fecha de "
  "la decisión final, <b>que no coincide con la fecha del listado</b>."),
 ('«El hospital belga con la historia clínica reiniciada es un caso de diciembre.»',
  "<b>El ataque es del 13 de enero de 2026, y el caso ya está cerrado:</b> los registros electrónicos se reiniciaron "
  "tres semanas después del ataque. Aparece en resultados al buscar brechas hospitalarias europeas de diciembre de "
  "2026 porque lo sirve un artículo de enciclopedia que parece vigente. <b>Fuera de ventana.</b> <b>Aviso general:</b> "
  "las entradas de enciclopedia son el vehículo favorito de la trampa de fecha, porque no muestran fecha de "
  "publicación en el fragmento del buscador."),
 ('«La brecha del proveedor común de dos grandes bancos de Singapur es la de esta semana.»',
  "<b>No lo es: esa es de 2025, y corresponde a otro proveedor.</b> Apareció buscando el caso de la gestora "
  "singapurense de esta ventana, <b>y es fácil de confundir porque el escenario es idéntico</b>: Singapur, entidades "
  "financieras y un proveedor común. <b>No entra.</b> <b>Y el apunte útil:</b> cuando dos incidentes comparten país, "
  "sector y arquitectura de proveedor, la única forma de distinguirlos es el nombre del proveedor, no el relato."),
 ('«La campaña de extorsión con mensajes de rescate reproducidos por audio en hospitales y universidades es de esta semana.»',
  "<b>Es del 20 de noviembre de 2026, fuera de ventana. No entra, pero conviene anotarla para vigilancia porque la "
  "técnica es genuinamente nueva y los afectados son grandes.</b> <b>Consecuencia material que sí está documentada:</b> "
  "en un centro de ciencias de la salud universitario estadounidense, atacado el 26 de octubre, <b>el único centro de "
  "trauma de nivel uno del estado desvió ambulancias dos horas y más de treinta clínicas cancelaron consultas y "
  "cirugía ambulatoria</b>. <b>Y todas las cifras del grupo son reclamación de atacante no verificada:</b> 36.000 "
  "sistemas, más de un millón de números de seguridad social en una universidad y 1,3 millones de estudiantes en "
  "otra. <b>Ninguna confirmada.</b>"),
 ('«Un agregador que sale primero al buscar ataques de hoy es una fuente de la semana.»',
  "<b>Decimocuarta aparición del mismo agregador en primera posición, y sigue vetado.</b> Esta semana volvió a salir "
  "primero en cuatro búsquedas distintas, con rótulos de actualidad. <b>El motivo del veto no ha cambiado:</b> su "
  "entrada más reciente es de agosto de <b>2025</b>. <b>Que aparezca primero en búsquedas con rótulo de actualidad es "
  "exactamente el peligro: es un cero falso, y un cero falso es peor que un bulo</b>, porque te hace concluir que no "
  "hay nada. <b>Y un veto que esta semana se LEVANTA, con la prueba:</b> otro agregador que venía como sospechoso se "
  "comprobó y su página de diciembre tiene <b>55 entradas, todas fechadas entre el 1 y el 5 de diciembre de 2026</b>, "
  "con el día de la semana de una de ellas cuadrando con el calendario. <b>No es el mismo caso.</b> <b>Reserva que sí "
  "se mantiene:</b> no muestra sello de publicación ni de rastreo, y una de sus entradas cita un enlace cuya "
  "dirección contiene una fecha de octubre. <b>Útil como enumerador, nunca como fuente de fecha.</b>"),
 ('CORRECCIÓN A LA EDICIÓN 015 · «El aviso industrial estadounidense de los controladores de refrigeración cubre seis fallos y cinco no tienen identificador.»',
  "<b>Falso, y la premisa era nuestra. El aviso contiene UNA sola vulnerabilidad.</b> Descargado el documento "
  "estructurado canónico y leído: <b>un único identificador, con dos puntuaciones del mismo fallo, 9,8 en una versión "
  "de la escala y 9,3 en la otra</b>, versión 1, estado final y revisión única. <b>No se ha revisado nunca.</b> <b>De "
  "dónde venían los seis:</b> son los <b>seis días cero de una investigación independiente</b>, cuyo autor aparece "
  "reconocido en el propio documento, recogidos por prensa especializada. <b>La redacción correcta, que queda "
  "fijada:</b> de los seis fallos de esa investigación, el fabricante ha publicado identificador para uno, los otros "
  "cinco siguen sin identificador, y el aviso de la agencia <b>solo cubre ese uno</b>. Comprobados uno a uno los cinco "
  "candidatos restantes: inexistentes todos salvo uno, que es de otro organismo y de otro producto."),
 ('CORRECCIÓN A LA EDICIÓN 015 · «La nota de la planta cárnica de Los Ángeles es de la fiscalía federal del distrito y habla de más de 900 kilos de carne.»',
  "<b>Tres errores en una línea, y el primero explica por qué cuatro ediciones no encontraron el documento.</b> "
  "<b>Uno:</b> la nota <b>no es de la fiscalía del distrito, es de la oficina de asuntos públicos del departamento de "
  "justicia</b>. Buscar por distrito no podía encontrarla; las acusaciones sí se presentan en ese distrito y la "
  "oficina de campo que investiga sí es la de Los Ángeles, pero <b>la nota es central</b>. <b>Dos:</b> la fecha del "
  "ataque es <b>noviembre de 2024</b>, no 2024 a secas, y <b>la nota es del 9 de diciembre de 2025</b>. <b>Tres:</b> "
  "<b>los más de 900 kilos no los sostiene el emisor</b>, que dice <b>miles de libras sin cifra exacta</b>; los 900 "
  "kilos eran nuestra conversión de dos mil libras y <b>el registro estaba inventando precisión</b>. <b>Y faltaba el "
  "daño que de verdad lo hace publicable:</b> una <b>fuga de amoniaco</b> en la instalación, que convierte el caso de "
  "pérdida de producto en riesgo para las personas. <b>Trampa de fecha esquivada al leerlo:</b> la página sirve, en "
  "una columna de notas relacionadas, titulares fechados en diciembre de 2026, y el pie dice actualizada en julio de "
  "2026. <b>Una pieza de diciembre de 2025 servida con mobiliario de diciembre de 2026.</b>"),
 ('CORRECCIÓN A LA EDICIÓN 015 · «El centro de servicios universitario alemán detectó el ataque el 9 o el 17 de octubre.»',
  "<b>Ni una ni otra: fue la tarde-noche del 7 de octubre de 2026, por declaración propia del centro.</b> <b>Las dos "
  "fichas que la edición 015 fusionó estaban las dos equivocadas en la fecha</b>, y la corrección llega por un "
  "hallazgo de método: <b>el centro tiene un sitio de crisis en dominio propio</b>, con preguntas frecuentes, donde "
  "declara que esa tarde su departamento de informática detectó el ciberataque, que puso todos los sistemas fuera de "
  "línea, cortó internet y desactivó la centralita, y que <b>informó esa misma tarde a las autoridades de "
  "investigación y a la agencia regional de ciberseguridad</b>. <b>Y la cautela de cifras que hay que mantener:</b> "
  "circula en prensa un dato de <b>51.000 datos de solicitantes que el centro no sostiene</b>; lo que el centro "
  "publica es un volumen de <b>alrededor de 1 gigabyte</b> y una probabilidad <b>muy pequeña</b>, aunque no "
  "descartable, de que incluyera datos personales. <b>No sumar ni mezclar.</b>"),
 ('CORRECCIÓN A LA EDICIÓN 015 · «La autoridad letona ha abierto una actuación de oficio contra la operadora de telecomunicaciones.»',
  "<b>No es una actuación de oficio formalizada y no hay procedimiento abierto: es un requerimiento de información "
  "previo a decidir si actúa.</b> Leída íntegra su única entrada sobre el caso, cuyo literal dice que <b>ha iniciado "
  "el esclarecimiento de las circunstancias y se ha dirigido a la operadora requiriéndole información</b>, y que la "
  "información obtenida <b>permitirá valorar las circunstancias y decidir sobre la actuación ulterior</b>. "
  "<b>Verificado además que no hay resolución ni sanción</b>, en su página de decisiones, en su actualidad y en la "
  "propia entrada, que lleva una sola fecha en el cuerpo y ninguna marca de actualización: veinticuatro días sin "
  "tocarse. <b>Y el dato que su nota aporta con su procedencia puesta:</b> más de <b>125 millones de mensajes de "
  "texto</b> potencialmente accesibles, <b>cifra que la propia nota atribuye a lo publicado en prensa y no a una "
  "verificación de la inspección</b>."),
 ('CORRECCIÓN A LA EDICIÓN 015 · «El gran mercado de criptoactivos lleva cinco semanas incumpliendo el plazo de su informe posterior al incidente.»',
  "<b>No hay plazo que incumplir, y lo hemos estado contando mal.</b> Leído el literal del compromiso, del 1 de "
  "noviembre: <b>una vez completada la investigación</b>, publicarán un informe posterior al incidente con más "
  "detalles. <b>Es decir: el compromiso está condicionado al cierre de la investigación, no a una fecha.</b> "
  "<b>Redacción que queda fijada:</b> el informe sigue sin publicarse, quinta edición pidiéndolo, <b>y eso no es un "
  "plazo vencido</b>. <b>Y una trampa dentro del mismo canal:</b> su anuncio de seguridad del 5 de diciembre sobre "
  "criptografía post-cuántica <b>no es ese informe</b>, no menciona el incidente ni una sola vez y promete un informe "
  "de progreso sobre otra cosa. <b>No confundirlos.</b>"),
 ('CORRECCIÓN A LA EDICIÓN 015 · «El operador aeroportuario británico tiene un incidente de 8,7 millones de libras.»',
  "<b>Son 8,7 millones de CLIENTES, no de libras, y la divulgación es del 27 de agosto de 2026.</b> Verificado con "
  "cobertura concordante de cuatro fuentes, y afecta a tres aeropuertos del grupo. <b>Fuera de ventana, y es otro "
  "incidente, no el racimo del proveedor de reservas.</b> <b>Flanco que queda en vigilancia:</b> circula una pieza "
  "que afirma que los datos ya se han publicado, <b>y no se ha podido fechar en fuente primaria</b>; la sala de "
  "prensa del operador responde, con entradas de diciembre de 2026, y <b>cero titulares de incidente</b>. <b>Es "
  "decir: si los datos se han publicado, el operador no lo ha dicho en su sala de prensa. No reconfirmado en fuente "
  "primaria esta semana.</b>"),
 ('AVISO DE FECHA · «La notificación del hospital universitario francés dice "cyberattaque du 23/11/2016".»',
  "<b>Es una errata del propio hospital por 2026, y si entra así el incidente se va diez años atrás.</b> La portada y "
  "el índice de actualidad del centro enlazan su notificación del artículo 34 con ese año en el título. <b>El resto "
  "del hilo cronológico del canal propio está bien fechado</b>, con puntos de situación del 23 y 24 de noviembre, del "
  "29 y del 4 de diciembre. <b>Se corrige y se dice que se corrige:</b> cuando la errata es del emisor, no se "
  "silencia, se anota, porque es la que acabará propagándose por los indexadores."),
 ('AVISO DE CONCEPTO · «Si una administración detecta un incidente, hay fuga de datos personales.»',
  "<b>No, y lo formula mejor que nosotros un medio local griego, así que se cita.</b> Su pieza del 5 de diciembre "
  "sobre la intrusión en la secretaría general de sistemas de información advierte expresamente de que <b>detectar un "
  "incidente no debe confundirse con una fuga de datos personales confirmada</b>. <b>Es la tesis central de este "
  "boletín dicha por un tercero</b>, y vale la pena tenerla a mano: es exactamente la frase que hay que decirle a un "
  "comité que quiere notificar el día uno «por si acaso», y también al que quiere no notificar nunca. <b>El hecho y la "
  "causa son dos preguntas distintas, y el acceso a datos es una tercera.</b>"),
]

LAGUNAS = '<b>El registro crece en cincuenta entradas, suma veinticuatro actualizaciones sobre veintiuna entradas antiguas, cierra cinco pendientes arrastrados y corrige seis cosas que publicó mal.</b> Ocho fichas desarrolladas y cuarenta y dos filas de tabla, con veintitrés países y veintitrés entidades revisadas solo en el barrido de fuera de la Unión. <b>Y esta semana el registro tiene un hilo claro: la divulgación es un control, y se puede medir.</b> <b>Las dos caras del mismo hecho, en el mismo tipo de incidente y con cuatro días de diferencia.</b> Una cadena de distribución australiana identificó el acceso el 4 de diciembre por la mañana, publicó <b>ese mismo día</b> la notificación inicial, el mensaje firmado por su consejera delegada y la lista de lo que <b>no</b> se había comprometido, y <b>esa misma tarde empezó a enviar correos a los clientes</b>. Una aseguradora estadounidense detectó actividad sospechosa la noche del 2 de diciembre, <b>apagó todos sus sistemas</b>, y durante varios días su web mostró <b>un aviso de avería que no decía que fuera un incidente de seguridad</b>: solo confirmó la naturaleza el domingo 6, y lo hizo <b>a pregunta de un medio</b>. Un cliente de un plan de jubilación estuvo varios días sin acceso a su cuenta leyendo que había una avería. <b>Mismo tipo de hecho, cuarenta y ocho horas frente a cuatro días, página de incidente con historial frente a banner de avería, primera ejecutiva con nombre frente a declaración a un medio.</b> <b>El caso que mejor explica por qué el vector casi nunca se publica, porque es el único que lo publica.</b> De las cincuenta entradas nuevas, <b>cuarenta y una van con vector desconocido</b> y solo <b>nueve</b> llevan uno declarado: seis de tercero o proveedor, porque lo dice la entidad afectada, y tres por vulnerabilidad o credencial. <b>Y una sola entidad en toda la ventana publica cómo entraron:</b> una clínica australiana de reproducción asistida, que además declara <b>dos vías a la vez</b>, ingeniería social y una vulnerabilidad en su sitio web, en su comunicación al mercado. <b>Si una entidad puede declarar las dos y seguir cotizando, el argumento de que el vector no se publica por seguridad se queda sin apoyo.</b> Lo que esa entidad tampoco dice es si la vulnerabilidad está corregida: solo que ha añadido medidas para restringir más el acceso por esa vía, y no es lo mismo. <b>Dos ejemplos de por qué no se infiere el vector, los dos con literal del emisor.</b> El fabricante taiwanés dice que su equipo de seguridad <b>parcheó las vulnerabilidades de seguridad correspondientes</b>, y eso <b>no permite etiquetar vulnerabilidad conocida sin parche</b>, porque no dice si eran conocidas, si estaban sin parche en el momento del ataque ni si fueron la vía de entrada. Y la plataforma estadounidense de reparto dice que se explotó <b>una vulnerabilidad</b> y que la parchearon, <b>sin decir cuál ni cómo se llegó a ella</b>. Las dos van con vector desconocido y se cita el literal. <b>Lo que esta semana sí ha dicho una entidad y vale como argumento de venta entero:</b> esa plataforma de reparto es <b>la primera brecha grande que una entidad atribuye por escrito, en su propio canal, a herramientas de inteligencia artificial del atacante</b>, y su portavoz lo resume en una frase citable. <b>Y el supervisor financiero de Singapur lo dice en el mismo sentido y por escrito</b>, en un comunicado de tres párrafos que nombra a dos entidades supervisadas, confirma la exfiltración, dice que va <b>a la causa raíz</b> y pone al sector entero <b>en alerta reforzada</b>, todo <b>sin publicar un solo número</b>. Es el contrapunto exacto de la sanción prudencial australiana de la edición 015: misma clase de autoridad, dos instrumentos opuestos, cinco días de diferencia. <b>Es la plantilla de lo que una autoridad europea puede hacer con DORA en la mano.</b> <b>La consecuencia financiera más limpia del año, y no es una multa.</b> Una compañía japonesa de programas de recursos humanos sufrió acceso a su almacenamiento en la nube, con más de dos mil ficheros de datos personales descargados, y <b>su consejo aprobó cancelar la mayor salida a bolsa del año en Japón</b>, con esta razón literal: con el objetivo de priorizar la respuesta al incidente de fuga de datos. <b>No hubo parada de producción, ni rescate pagado, ni sanción: hubo una decisión de consejo.</b> Y con otra operación japonesa abortada el mes pasado por lo mismo, son <b>dos operaciones de mercado de capitales canceladas por ciberincidentes en cinco semanas en el mismo país</b>. Es el mejor material disponible para la conversación de cuantificación. <b>El desfase medido, con el documento delante.</b> Una cadena estadounidense de conveniencia notificó una brecha de su repositorio de documentos de franquicia con este calendario, leído en el documento original: <b>brecha el 8 de abril, determinación del contenido el 9 de noviembre, doscientos quince días, notificación el 2 de diciembre, doscientos treinta y ocho días desde la brecha y veintitrés desde la determinación</b>. <b>Y los afectados no son consumidores, son franquiciados</b>, es decir socios de negocio. <b>La pregunta para el cliente es cuánto tardaría en saber qué había en una carpeta comprometida:</b> si la respuesta se mide en meses, el plazo de setenta y dos horas es decorativo. <b>Lo español de la semana, y hay cinco cosas que se llevan a una reunión.</b> La distribuidora eléctrica, con cifra de afectados en porcentaje y <b>sin comunicado propio localizado</b>, solo respuesta a un medio. La aseguradora de salud, que <b>tardó tres días en reconocer la exfiltración</b> y lo hizo por correo a clientes reproducido por prensa. La intranet portuaria, con la mejor delimitación de lo confirmado y lo no confirmado de la semana, escrita por <b>prensa portuaria a las 23:02 del último día de la ventana</b>. La plataforma de pagos no identificada, donde <b>el vector lo declara un investigador y no la entidad</b>, y por eso va con esa procedencia. Y un partido político con brecha <b>en un proveedor que no nombra</b>, con los campos todavía sin identificar y con una trampa de cifra servida: <b>el número que circula no es un recuento de registros, es el censo de afiliados del mes anterior</b>. <b>Cinco pendientes cerrados, y los cinco con documento primario.</b> Uno: la nota de la planta cárnica, buscada durante cuatro ediciones por el distrito equivocado, <b>es de la oficina central del departamento de justicia y es de diciembre de 2025</b>, y además corrige nuestra cifra y añade una fuga de amoniaco que no teníamos. Dos: el colegio profesional canario, tercera edición sin resolver, <b>se cierra en positivo</b>: el incidente existe, es el de médicos, es del 13 de octubre y se notificó a las dos autoridades españolas. Tres: el duplicado del centro universitario alemán, <b>cerrado con su propio sitio de crisis, que además refuta las dos fechas que teníamos</b>. Cuatro: el ayuntamiento catalán, que pasa de mención de pasada a entrada verificada con canal propio, fecha y portavoz nombrada. Y cinco: el banco de inversión español, <b>cerrado en negativo con prueba de cobertura</b>, barridos los dos registros del supervisor de mercados, 189 asientos y 14 asientos, <b>con numeración contigua y sin un solo hueco</b>, y cero menciones del caso. <b>Sigue sin constar la clasificación como incidente grave de DORA.</b> <b>Tres novedades grandes en seguimientos abiertos.</b> El hospital de Barcelona publica en canal propio, con fecha y cifra: <b>9.144 personas</b>, con categorías del artículo 9 dentro, plataforma restablecida sin pérdida de datos y <b>el vector todavía sin confirmar</b>, de modo que la cadena del catálogo de explotadas al incidente sigue sin poder afirmarse pese a que ahora el producto está fijado con fuente primaria. El hospital universitario de Burdeos confirma en su propio canal que <b>los datos están publicados en la web oscura y que afectan a cerca de cuatro millones de personas</b>, con su reserva puesta en el mismo párrafo, porque el informe definitivo de su proveedor de respuesta no está cerrado y la cifra es una revisión <b>al alza</b>; y presenta excusas. <b>Es la mejor calidad de fuente que puede tener una cifra de esta clase: no es reclamación de atacante y no es prensa.</b> Y el fabricante de controladores de refrigeración <b>declara explotación activa</b> de la serie antigua, con identificador nuevo, puntuación 9,9, credenciales por defecto documentadas en el manual, <b>todas las versiones afectadas y remediación que no es un parche sino migrar el parque</b>. <b>Discrepancia publicable:</b> el fabricante dice explotado en el mundo real y <b>el catálogo de explotadas no lo recoge</b>. <b>Lo que no se ha movido, con la fuente respondiendo.</b> El caso ferroviario español, quinta edición sin cerrar y <b>sin fusionar</b>: la autoridad de protección de datos responde y da cero, las dos salas de prensa responden y dan cero, y la prensa <b>ni siquiera coincide en qué cuerpo policial detuvo al presunto autor</b>. El sistema de emergencias marítimas, cuarta semana, con la portada publicando y <b>nada del incidente</b>. El gran proveedor alemán de programas empresariales, <b>sin nada propio y fechado</b>, con su centro de confianza denegando el acceso y <b>cero fuentes</b> sosteniendo notificación a su organismo federal. Y el informe posterior al incidente del mercado de criptoactivos, quinta edición pidiéndolo, <b>que ya no se cuenta como plazo vencido</b> porque el compromiso está condicionado al cierre de la investigación. <b>Cuatro avisos de método ganados, y dos son reutilizables cada lunes.</b> Uno, y es el de más valor: <b>un canal de crisis puede vivir en un dominio propio, fuera del sitio de la entidad</b>. Dos casos esta semana, un hospital francés y el centro universitario alemán: los dos son el canal oficial, los dos están fechados y <b>ninguno se encuentra buscando en la sala de prensa</b>. Dos: <b>sala de prensa, página de estado, centro de anuncios, centro de ayuda y banner de portada son cinco sitios distintos y hay que mirar los cinco</b>; esta semana el documento clave estaba en el centro de ayuda en un caso y en el <b>banner de la portada</b> en otro. Tres: <b>la prueba de cobertura por numeración contigua vale más que cualquier prueba de control</b>, porque demuestra que no falta un asiento, y es aplicable a cualquier registro secuencial. Y cuatro: <b>los metadatos pueden ser más antiguos que el cuerpo</b>, que es el inverso de la trampa habitual, y <b>el reloj del servidor en la cabecera no es la fecha de la pieza</b>. <b>Sectores sin incidente nuevo confirmado en la ventana, y es un cero con barrido detrás.</b> Energía y agua en España y la Unión fuera del caso de la distribuidora. Telecomunicaciones españolas, cero. Industria y alimentación española, cero. Defensa y seguridad en España y la Unión fuera de la sanción italiana. <b>Sanciones firmes: cero en España y cero de la autoridad francesa en la ventana</b>, con la reserva de datación de siempre, porque el canal de resoluciones de la autoridad española <b>no trae fecha de publicación en ninguno de sus cien elementos</b> y no permite acotar a una semana. <b>Y el mercado de valores español, cero con la paginación agotada</b>: ninguna cotizada española comunicó incidente de ciberseguridad al mercado, <b>ni la matriz de la distribuidora</b>. <b>Fuentes no alcanzadas, una a una, porque no es lo mismo que no haya nada.</b> El equipo de respuesta español, cuatro intentos, con dos devolviendo su página de error <b>bajo código de respuesta correcto</b> y huella de 258.681 bytes, actualizada en la ficha de método. El equipo nacional español, <b>quinta edición consecutiva denegando el acceso</b>, que ya no es incidencia sino patrón. El boletín semanal del equipo nórdico, que <b>consta que existe y está fechado y no se ha podido leer</b>, y es el hueco más molesto porque es el enumerador de la región. El canal de prensa del organismo federal alemán, con la ruta fichada caducada, igual que pasó con la bitácora española. El centro belga, cuarta edición. El centro de confianza y la sala de prensa de inversores del proveedor alemán de programas. Las salas de prensa de <b>cuatro de las ocho cadenas de distribución</b> de la campaña del frío, aunque la cuarta verificada da <b>cero limpio</b> y ninguna de las ocho ha publicado comunicado propio. La nota parlamentaria alemana, <b>doce intentos nuevos y dieciocho acumulados</b>. Y la comunicación original al mercado australiano de la clínica de reproducción asistida, que es <b>el mejor dato de vector del trimestre y hoy lo sostiene prensa</b>. <b>Y hay que decir también lo que no se ha barrido:</b> dieciséis autoridades europeas de protección de datos y de ciberseguridad no entraron en este pase, de modo que <b>no se afirma ningún cero sobre ellas</b>. <b>LA TAXONOMÍA SE HA AMPLIADO HOY, y llevaba tres ediciones pedida.</b> <b>Cinco sectores nuevos:</b> partidos y organizaciones políticas, medios de comunicación, deporte, ocio y hostelería, y criptoactivos. <b>Tres vectores nuevos:</b> dispositivo no autorizado en entorno controlado, fallo en la aplicación propia del proveedor, y falta de autenticación de varios factores. <b>Y se ha reclasificado lo que había entrado por aproximación, ocho entradas en total, cada una con su nota de reclasificación.</b> El partido español sale de administración pública; la competición deportiva, las cajas de experiencias, la aplicación de loterías y la cadena hotelera salen de distribución y comercio; las dos plataformas de criptoactivos salen de banca y seguros, donde estaban con reserva expresa de encaje forzado; y la radio pública con diarios sale de tecnología y defensa, que era directamente un error y no una aproximación. <b>En vectores se reclasifican dos:</b> el fallo que el proveedor japonés describe en su propio código pasa a fallo en la aplicación propia del proveedor, y el teléfono móvil en la celda pasa a dispositivo no autorizado en entorno controlado. <b>Lo que no se ha reclasificado, y es la parte que importa del método:</b> el tercer vector nuevo, la falta de autenticación de varios factores, <b>se queda sin ninguna entrada asignada</b>. La compañía japonesa a la que una pieza secundaria se lo atribuye sigue con vector sin determinar, porque esa atribución no está en las fuentes principales ni reconfirmada en el comunicado de la entidad. <b>Tener la casilla no autoriza a rellenarla: la casilla resuelve un problema de taxonomía, no un problema de prueba.</b> <b>Ninguna reclasificación ha tocado un hecho, una cifra, una fuente ni una etiqueta de confirmación:</b> solo la casilla. <b>Y queda un hueco declarado:</b> los dos grupos de medios daneses de esta semana ya tendrían sector, pero <b>no entran hoy</b> porque su confirmación es de listado de observatorio y no se ha verificado; entran cuando se verifiquen. <b>Casos abiertos para la próxima edición.</b> Si la cadena australiana publica el número real de afectados frente al tamaño de su base y si verifica la muestra de la web oscura. Si la aseguradora estadounidense presenta comunicación de hecho relevante y dice por fin el tipo de ataque. Si la otra aseguradora nombra al proveedor de fotografías y si se confirma que es el mismo nexo que el centro médico universitario reclamado por el mismo grupo. Si el proveedor alemán de nube confirma o niega la toma de las claves de red privada de sus clientes y si nombra al organismo federal entre las autoridades notificadas. Si el hospital de Barcelona notifica a la autoridad catalana de protección de datos, que cerraría la cadena con fuente primaria. Si el hospital de Guadalupe levanta el plan blanco y recupera la historia clínica, veinticuatro días después. Si la agencia francesa confirma el proveedor como vía de entrada, que hoy <b>no ha confirmado y hay que decirlo así</b>. Si el fabricante de controladores publica la versión prometida y retira la opción de desactivar el modo estricto, <b>diecisiete días después de prometerlo</b>. Si aparecen identificadores para los otros cinco fallos. El análisis de causa raíz del gestor de contraseñas, que ya ha completado la notificación a afectados pero <b>sigue sin decir cómo se comprometió la cuenta</b>. La decisión de la autoridad letona, que hoy solo ha requerido información. Y la comunicación original de la clínica australiana en el servidor de anuncios de su mercado, para fijar en el documento del emisor los dos vectores que hoy sostiene prensa.'
