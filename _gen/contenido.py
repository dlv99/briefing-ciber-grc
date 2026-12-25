# -*- coding: utf-8 -*-
"""Contenido de la edición. Se reescribe entero cada lunes.
Reglas: nada de guiones largos ni medios, cifras calculadas, % directo.

FORMATO DESDE LA EDICIÓN 016 (decisión de David del 03/12/2026): en
«¿Qué ha cambiado?», «¿Por qué te importa?», las notas, los recuadros, la
entradilla y los textos del mapa, CADA FRASE EMPIEZA POR UN TÍTULO CORTO EN
NEGRITA de dos a seis palabras, seguido de dos puntos y del detalle. Una idea
por frase y frases de unas cuarenta palabras como mucho. En el móvil, `pwa.py`
convierte cada frase en un punto con su título encima (comprobado el 25/12/2026:
ese troceado SÍ existe, la nota que decía lo contrario era antigua).

FORMATO DESDE LA EDICIÓN 019 (decisión de David del 25/12/2026). Lo comprueba
`redaccion.py` y `web.py` ABORTA si no se cumple. Está explicado en el LEEME,
sección «Reglas de redacción y de gráficos», y hay un asunto entero escrito así
en `modelo_asunto.py`. En corto:
  1. El título en negrita de cada frase es un SUSTANTIVO («Personas
     sancionadas:») o una PREGUNTA COMPLETA con sus dos signos («¿Desde cuándo
     se aplica?»). «Qué se publicó y cuándo:» ya no vale.
  2. Un asunto puede llevar un NOVENO CAMPO, un diccionario con tres claves
     opcionales: "viene" (el bloque «¿De dónde viene?», dos o tres frases de
     antecedentes fechados), "hacer" (el bloque «¿Qué hago con esto?», acciones
     concretas con verbo y destinatario) y "grafico" (la historia en láminas,
     ver `grafico.py`).
  3. Todo asunto PRIORITARIO lleva "viene". Los tres de la portada llevan además
     "hacer" y "grafico".
  4. Los antecedentes que se repiten salen de `contexto.py` con `ctx("clave")`,
     no se reescriben de memoria cada lunes.

FORMATO DEL TITULAR DE PORTADA (decisión de David del 14/12/2026): `TITULAR` es
una lista de tuplas (titular_corto, seccion, titular_completo), construida con
`_ancla()`, que ABORTA si el titular de portada no apunta a un asunto real.
`TITULAR` va DESPUÉS de todos los bloques `ITEMS += [...]`.
"""
from contador import (CER, NIS2, NIS2_OTROS, dias, tanto_alzado, eur,
                      millones, resumen)

R = resumen()
CER_DIAS = R["cer"]["dias"]
CER_EUR = R["cer"]["tanto_alzado_eur"]
CER_MILL = R["cer"]["tanto_alzado_millones"]
CER_SEMANA = eur(CER["diario"] * 7, 2)
CER_DIARIO = eur(CER["diario"], 2)
CER_MINIMO = eur(CER["minimo"])
CER_COERC = eur(CER["coercitiva"], 2)

NIS2_ASUNTO = NIS2["asunto"]
NIS2_DIAS = R["nis2"]["dias"]
NIS2_EUR = R["nis2"]["tanto_alzado_eur"]
NIS2_MILL = R["nis2"]["tanto_alzado_millones"]
NIS2_DIARIO = eur(NIS2["diario"], 2)
NIS2_MINIMO = eur(NIS2["minimo"])
NIS2_COERC = eur(NIS2["coercitiva"], 2)
NIS2_SEMANA = eur(NIS2["diario"] * 7, 2)

DOS_EUR = eur(tanto_alzado(CER) + tanto_alzado(NIS2))
DOS_MILL = millones(tanto_alzado(CER) + tanto_alzado(NIS2))
DOS_DIARIO = eur(CER["diario"] + NIS2["diario"], 2)
DOS_SEMANA = eur((CER["diario"] + NIS2["diario"]) * 7, 2)
DOS_COERC = eur(CER["coercitiva"] + NIS2["coercitiva"], 2)
IE_DIARIO = eur(NIS2_OTROS["IE"]["diario"], 2)
IE_MINIMO = eur(NIS2_OTROS["IE"]["minimo"])
FR_DIARIO = eur(NIS2_OTROS["FR"]["diario"], 2)
FR_MINIMO = eur(NIS2_OTROS["FR"]["minimo"])
FR_ASUNTO = NIS2_OTROS["FR"]["asunto"]
FR_COERC = eur(NIS2_OTROS["FR"]["coercitiva"], 2)

# ══════════ PALETA (no cambia) ══════════
SER = "Georgia,'Times New Roman',serif"
SAN = "Helvetica,Arial,sans-serif"

# (color, fondo, oscuro, titulo de seccion)
SEC = {
 "es":  ("#C62828", "#FDECEA", "#3A1A18", "01. España: ENS, CCN y normativa nacional"),
 "eu":  ("#1565C0", "#E8F1FB", "#152534", "02. Unión Europea: regulación horizontal"),
 "fin": ("#00796B", "#E3F2F0", "#122B29", "03. Sector financiero: DORA y supervisores"),
 "std": ("#6A1B9A", "#F4E9F8", "#261830", "04. Normas y marcos de referencia"),
 "ai":  ("#E65100", "#FDEEE2", "#33200F", "05. Reglamento de IA, datos y sanciones"),
 "thr": ("#AD1457", "#FCE9F1", "#331522", "06. Amenaza y exposición"),
}
SEC_DARK = {"es":"#F08A80","eu":"#7FB0F5","fin":"#4FC9B8","std":"#C39BF0","ai":"#F2A25C","thr":"#F08BB4"}

HOT = "#C62828"
HOTBG = "#FDECEA"

# ══════════ CABECERA DE LA EDICIÓN ══════════
NUM        = 18
FECHA_ISO  = "2026-12-21"
FECHA_TXT  = "21 de diciembre de 2026"
PERIODO    = "del 14 al 20 de diciembre de 2026"

ENTRADA = ("<b>La campaña que este boletín sigue desde la edición 009 ya tiene autor oficial:</b> el 14 de diciembre "
           "el Consejo sancionó a una unidad de la Guardia Revolucionaria iraní y escribió en el anexo que sus "
           "ataques dejaron sin frío a <b>700 supermercados franceses</b> y provocaron <b>al menos quince "
           "incendios</b>. "
           "<b>Lo que eso cambia en el registro:</b> la causa de ese caso pasa de publicada en prensa a confirmada "
           "oficialmente, que es el salto que llevaba cuatro meses sin poder darse. "
           "<b>En España la semana ha sido de notificaciones, no de normas:</b> cero disposiciones de "
           "ciberseguridad en seis días de boletín oficial y, a la vez, la mayor tanda de avisos de brecha del año. "
           "<b>El caso que de verdad obliga es el de la pasarela de pagos:</b> el Banco de España ha escrito a las "
           "entidades emisoras de tarjetas que <b>no haber detectado fraude no basta</b> para ahorrarse el aviso al "
           "titular. "
           "<b>Y el aviso de fondo lo firman tres a la vez:</b> la agencia europea de ciberseguridad, la red de "
           "equipos de respuesta y la oficina europea de policía dicen por escrito que los marcos ofensivos con "
           "inteligencia artificial <b>ya se han usado en la Unión</b> y que varios Estados han tenido que "
           "responder a incidentes asociados. "
           "<b>Lo que no se ha movido, y hay que decirlo igual:</b> la transposición española sigue clavada, el "
           "plazo de organismos notificados del Reglamento de Ciberresiliencia venció sin un solo organismo, y el "
           "paquete de infracción de diciembre no trae ni un expediente de ciberseguridad.")

CLAVE_1 = ("<b>Un acto jurídico de la Unión ha hecho lo que ninguna cadena de supermercados quiso hacer: poner "
           "nombre al sabotaje del frío.</b> "
           "<b>Qué se publicó:</b> la Decisión (PESC) 2026/2747 y el Reglamento de Ejecución (UE) 2026/2748, los "
           "dos del <b>14 de diciembre de 2026</b> y en vigor el día de su publicación. "
           "<b>A quién señalan:</b> a la unidad <b>Shahid Kaveh</b> del mando ciberelectrónico de la Guardia "
           "Revolucionaria iraní y a tres personas que la dirigen y la supervisan. "
           "<b>Con qué palabras, que son las que importan:</b> el anexo dice que la unidad «opera detrás de "
           "hacktivistas» y que en Francia sus actividades «conllevaron la interrupción de los sistemas de "
           "refrigeración en 700 supermercados y ataques contra pequeñas instalaciones hidroeléctricas, lo que "
           "provocó importantes pérdidas de existencias, daños económicos y al menos quince incendios». "
           "<b>Por qué esto vale más que cien titulares:</b> durante cuatro meses este caso se sostuvo con avisos "
           "de equipos de respuesta, un boletín de fabricante y una sola cifra monetaria verificada, 15.000 euros "
           "de carne en una carnicería belga. "
           "<b>Las dos cautelas, que no desaparecen por haber ganado:</b> la cifra de 700 supermercados la publica "
           "el Consejo en su motivación y <b>nadie ha establecido quién la produjo</b> ni la ha validado de forma "
           "independiente, y <b>ninguna de las cadenas afectadas ha reaccionado</b> a la atribución. "
           "<b>El dato operativo lo da la agencia francesa:</b> dice haber conseguido la desconexión del <b>90 por "
           "ciento</b> de las unidades de refrigeración conectadas a internet en Francia en los dos últimos meses. "
           "<b>Y la lección técnica no ha cambiado en cuatro meses:</b> lo que funcionó fue <b>sacar el equipo de "
           "internet</b>, no parchearlo, porque la alerta francesa nunca citó un solo identificador de "
           "vulnerabilidad. "
           "<b>Comprobado y dicho para que nadie lo estire:</b> en el texto íntegro de los dos actos <b>no aparece "
           "España</b>, ni ninguna entidad española, ni ningún fabricante de controladores.")

CLAVE_2 = ("<b>La segunda clave es la corrección a lo que este boletín publicó hace siete días, y van cinco "
           "ediciones seguidas haciéndola.</b> "
           "<b>Lo primero, con el mismo rigor con el que se corrige:</b> el pase adversarial de esta semana sometió "
           "la edición 017 a verificación en fuente primaria afirmación por afirmación y <b>el grueso aguanta</b>, "
           "incluidos el cuadro sancionador entero de los centros de datos, las tres cuantías del asunto francés, "
           "los contadores de transposición y los doce datos de la nueva metodología de análisis de riesgos, "
           "errata del documento oficial incluida. "
           "<b>La corrección que de verdad cambia lo que un cliente hace, y conviene porque le ahorra trabajo:</b> "
           "la edición 017 escribió que la cascada contractual del régimen de soberanía digital obliga a "
           "«cualquier proveedor que aloje sistemas de categoría alta del sector público» a ver contratos "
           "modificados. "
           "<b>El literal dice menos:</b> el deber es trasladar las obligaciones «a los contratos con los clientes, "
           "proveedores y subcontratistas directos <b>que intervengan en la prestación</b>». "
           "<b>Qué significa la diferencia:</b> queda fuera la subcontratación de segundo nivel y quedan fuera los "
           "proveedores que no intervienen en el servicio alojado, de modo que son menos contratos que abrir, no "
           "más. "
           "<b>Segunda corrección, de atribución:</b> la cifra de que casi la mitad va corta en DORA se publicó "
           "como referida a «las entidades significativas», y la fuente dice «los bancos», sin calificar. "
           "<b>El 40 por ciento de incidentes graves que vienen de terceros sí dice entidades significativas</b>, y "
           "esa atribución era correcta. "
           "<b>Tercera, de verbo:</b> se escribió que la nueva metodología de análisis de riesgos «sustituye» a la "
           "versión de 2012, y ni el documento ni la ficha oficial declaran sustitución ni derogación. "
           "<b>Dice «actualiza», y los tres libros de la versión anterior siguen publicados y descargables</b>, de "
           "modo que a un cliente que pregunte si la versión 3 está derogada hay que decirle que no. "
           "<b>Cuarta, de fecha:</b> los dos asuntos de Francia y Países Bajos sobre entidades críticas se "
           "interpusieron en <b>mayo</b> de 2026 y se publicaron en julio; se publicó «en julio», que es la "
           "publicación y no el recurso. "
           "<b>Y la quinta es de método, es nuestra y es la que más podía costar:</b> la receta de consulta que "
           "este boletín documenta para reproducir los recuentos de transposición <b>devuelve cero</b>, porque "
           "filtra el identificador europeo sobre una dirección interna del repositorio que nunca lo contiene. "
           "<b>Por qué importa tanto una receta:</b> cualquiera que la siguiera obtendría cero medidas y podría "
           "concluir que el registro europeo está vacío, que es exactamente el falso negativo contra el que este "
           "boletín lleva meses avisando. "
           "<b>La forma que sí reproduce las cifras:</b> resolver primero la directiva por su identificador "
           "tipado y después unir las medidas nacionales, nunca filtrar por el objeto del predicado. "
           "<b>Las cifras publicadas eran correctas; lo que estaba mal era el camino para comprobarlas.</b>")

PLAZOS = [
 ("22 dic 2026", True,
  "<b>Mañana</b> se reúne la <b>Diputación Permanente del Congreso</b>, sesión número 13, para convalidar o "
  "derogar <b>cinco reales decretos-leyes</b>",
  "Nadie en concreto por su contenido, porque <b>ninguno de los cinco es de ciberseguridad</b>. Es la última "
  "actuación de la Cámara disuelta y se publica para dejar constancia de que <b>el vehículo normativo siguió "
  "existiendo y no se usó para transponer</b>"),
 ("23 dic 2026", True,
  "<b>Pasado mañana, a las diez horas</b>, se reúnen en sesión constitutiva el <b>Congreso y el Senado</b> "
  "surgidos de las elecciones del 29 de noviembre, primera sesión de la XVI Legislatura",
  "Cualquiera que espere la transposición española. <b>No es un plazo material, es el hito que devuelve al "
  "Gobierno la posibilidad de presentar proyectos de ley</b>. Detrás vienen cinco días para constituir grupos "
  "parlamentarios, y sin grupos constituidos no hay ni enmiendas"),
 ("23 dic 2026", True,
  "Vence el plazo del catálogo estadounidense de vulnerabilidades explotadas para <b>CVE-2026-23871</b> en "
  "<b>WhatsApp</b> y <b>CVE-2026-144435</b> en <b>F5 AI Guardrails and Red Team</b>",
  "Flotas con mensajería corporativa y quien haya desplegado barandillas de IA de ese fabricante. <b>Los dos "
  "siguen vivos a hoy</b>, reverificados en el catálogo"),
 ("24 dic 2026", True,
  "Vence el plazo del catálogo de explotadas para <b>CVE-2026-0342</b> en <b>PAN-OS</b>, elusión de firma en el "
  "ensamblado de federación de identidad",
  "Quien tenga cortafuegos de ese fabricante con federación de identidad. <b>Elusión de autenticación en el "
  "perímetro, que es el patrón repetido de diciembre</b>"),
 ("26 dic 2026", True,
  "Vence el plazo que un grupo extorsionador ha fijado públicamente para <b>publicar los datos de Nestlé</b>",
  "Nadie en concreto, y por eso va con la misma advertencia que hace siete días: <b>es un plazo de atacante, no "
  "una obligación</b>. Se publica porque es el día en que se sabrá si las dos reclamaciones casi idénticas de "
  "unos 987.900 registros eran reales"),
 ("30 dic 2026", True,
  "Vence el plazo del catálogo de explotadas para cuatro altas del 16 de diciembre: <b>Chromium</b>, <b>Adobe "
  "Experience Manager</b>, <b>Grafana</b> y <b>Liferay</b>",
  "Navegador corporativo, gestor de contenidos, observabilidad y portal. Son las cuatro altas de la tanda a las "
  "que el catálogo dio <b>catorce días en lugar de tres</b>"),
 ("1 ene 2027", True,
  "Vence el plazo del catálogo de explotadas para <b>CVE-2026-152070</b> y <b>CVE-2026-152079</b> en el "
  "complemento de copias de seguridad de <b>Acronis</b> para paneles de hospedaje",
  "Hospedaje y copias gestionadas. <b>Y es una de las cinco discrepancias de la semana</b>: el fabricante las "
  "publica como elevación de privilegios <b>de vector local</b> y no declara explotación en ninguna parte"),
 ("8 ene 2027", True,
  "Cierra a las <b>22.00</b> la consulta pública de la Comisión sobre el proyecto de directrices de las dos "
  "prácticas prohibidas que el Omnibus de IA añadió al artículo 5 del Reglamento de IA",
  "Proveedores y desplegadores de sistemas de IA generativos. Sigue siendo <b>la única consulta digital abierta "
  "de la Comisión</b>, y se abrió el 2 de diciembre"),
 ("8 ene 2027", True,
  "Cierra la audiencia pública de la <b>Comisión Nacional del Mercado de Valores</b> sobre el proyecto de circular "
  "que modifica el modelo de notificación de acciones propias",
  "Cotizadas españolas. <b>No es un asunto de ciberseguridad</b> y se publica diciéndolo, porque es la única "
  "producción normativa viva del supervisor español de mercados"),
 ("19 ene 2027", True,
  "Cierra a las <b>23.59</b> la audiencia pública del <b>Ministerio para la Transformación Digital</b> sobre la "
  "propuesta europea de reglamento del ecosistema cuántico",
  "Quien dependa de criptografía, módulos de seguridad, infraestructura de clave pública o componentes con "
  "dependencia externa. <b>Es la ventana real de incidencia</b> sobre un texto que la Comisión presentó el 25 de "
  "noviembre y que incluye apoyo a la criptografía poscuántica y <b>un mecanismo de seguimiento de dependencias "
  "basado en el riesgo</b>"),
 ("19 ene 2027", True,
  "Siguiente <b>actualización crítica de parches de Oracle</b>, declarada en el cuerpo de la de diciembre",
  "Toda base instalada de ese fabricante. La de diciembre trajo <b>305 parches</b> y entre ellos el que obligó al "
  "único aviso del equipo nacional de respuesta en toda la ventana"),
 ("21 ene 2027", True,
  "Cierra la consulta pública de la <b>agencia europea de ciberseguridad</b> sobre su advertencia técnica de "
  "defensa frente a amenazas potenciadas por inteligencia artificial",
  "Cualquiera que vaya a tener que explicar a su consejo qué hace frente a los marcos ofensivos con IA. <b>Es el "
  "documento al que remite la declaración conjunta del 18 de diciembre</b>, y está en consulta, no cerrado"),
 ("29 ene 2027", True,
  "Cierran los comentarios al borrador de la <b>revisión 1 de la SP 800-38A</b> del instituto estadounidense de "
  "normas, sobre modos de operación de cifrado por bloques",
  "Quien mida criptografía contra referencias de ese instituto. Lo sustantivo: <b>la aprobación del modo ECB "
  "queda limitada</b> a los casos que otras normas suyas permitan expresamente"),
 ("1 feb 2027", True,
  "Cierra la retroalimentación de la industria sobre el <b>paquete técnico de la fase 2 de la versión 4.4</b> de "
  "la Autoridad Bancaria Europea",
  "Entidades sujetas a remisión de información supervisora. Va con el paquete final que la autoridad cerró el 18 "
  "de diciembre, con una <b>reducción neta del 53 por ciento</b> de puntos de datos"),
 ("12 feb 2027", True,
  "Cierran los comentarios a los borradores <b>IR 8605 e IR 8605A</b> del instituto estadounidense de normas, "
  "superposiciones de control para sistemas de inteligencia avanzada",
  "Quien use el catálogo de controles SP 800-53 o el Esquema Nacional de Seguridad por correspondencia. <b>Aviso "
  "de terminología que hay que repetir:</b> donde pone «SI systems» el propio instituto aclara que es "
  "superinteligencia, <b>no</b> es una errata por IA"),
 ("12 feb 2027", True,
  "Cierra la convocatoria de aportaciones de la <b>Autoridad Europea de Valores y Mercados</b> sobre la eficacia "
  "del requisito de cuenta activa",
  "Entidades con compensación en contrapartidas centrales de terceros países. <b>Tampoco es DORA</b>, y conviene "
  "decirlo: es concentración de compensación, aunque el vocabulario de dependencia sea el mismo"),
 ("12 feb 2027", True,
  "Cierra la consulta de la misma autoridad sobre las directrices de <b>gestión de incumplimientos de "
  "participantes en depositarios centrales de valores</b>",
  "Infraestructuras de poscontratación. Es resiliencia operativa de infraestructura, <b>no ciberseguridad de "
  "TIC</b>, y se publica con esa distinción hecha"),
 ("16 feb 2027", True,
  "Siguiente <b>actualización crítica de seguridad</b> de Oracle, la mensual, distinta de la trimestral",
  "Ídem. Se publica porque la de diciembre, la del 15, fue de este tipo y no de las trimestrales, y confundirlas "
  "lleva a esperar el parche en el mes equivocado"),
 ("1T 2027", True,
  "El <b>Banco Central Europeo</b> celebrará un segundo taller con todas las entidades significativas y publicará "
  "observaciones de alto nivel sobre los planes de acción frente a amenazas habilitadas por IA",
  "Entidades significativas, que entregaron esos planes a <b>finales de octubre de 2026</b>. <b>Es una fecha de "
  "exposición, no de cumplimiento</b>, y el trimestre no está acotado a un día concreto"),
 ("4 mar 2027", False,
  "Cierran los comentarios al <b>segundo borrador del IR 8546</b>, perfil del marco de ciberseguridad para "
  "fabricación de semiconductores",
  "Cadena de suministro de microelectrónica. En esta revisión el propio instituto ha aclarado que el perfil es "
  "<b>voluntario y no regulatorio</b> y ha retirado las tablas de criticidad"),
 ("8 mar 2027", False,
  "Sesión plenaria indicativa del expediente <b>2026/0012(COD)</b>, que modifica NIS2 con medidas de "
  "simplificación y la alineación con el Reglamento de Ciberseguridad",
  "Todo sujeto de NIS2. <b>Y sigue siendo el dato que cierra la conversación con quien quiera esperar:</b> la "
  "fase continúa en espera de decisión de comisión y el último documento sigue siendo el del 16 de noviembre, "
  "sin una sola entrada nueva en la ventana"),
 ("15 mar 2027", False,
  "Cierra la consulta de la Autoridad Bancaria Europea sobre las normas técnicas de los requisitos de capital en "
  "el requerimiento mínimo de fondos propios y pasivos admisibles",
  "Entidades de crédito. <b>No es ciberseguridad</b> y se publica para dejar hecho el deslinde con el resto de "
  "producción de la autoridad en la ventana"),
 ("may 2027", False,
  "Vence el plazo de seis meses que la autoridad francesa de protección de datos dio a la <b>hacienda "
  "francesa</b> para ponerse en conformidad, contado desde el requerimiento del 26 de noviembre de 2026",
  "Nadie fuera de Francia, pero es el plazo que convierte el requerimiento en algo más que un comunicado: <b>la "
  "autoridad ha anunciado que verificará el cumplimiento</b> al vencer"),
 ("2 dic 2027", False,
  "Se aplican las obligaciones de alto riesgo de los casos de uso del <b>anexo III</b> del Reglamento de IA, tras "
  "la ampliación acordada en el Omnibus de IA",
  "Quien tenga sistemas de los ocho ámbitos del anexo III. Es la fecha que de verdad manda ahora, por encima del "
  "2 de agosto de 2026 de aplicación general"),
 ("11 dic 2027", False,
  "Aplicación general del <b>Reglamento de Ciberresiliencia</b>",
  "Fabricantes de productos con elementos digitales. <b>Y a doce meses vista el panorama es el del asunto de esta "
  "semana:</b> cero organismos notificados en toda la Unión y las preguntas frecuentes de la Comisión diciendo "
  "por escrito que la ausencia de organismo <b>no crea exención</b>"),
 ("2 ago 2028", False,
  "Se aplican las obligaciones de alto riesgo del <b>anexo I</b> del Reglamento de IA, productos con evaluación "
  "de conformidad sectorial",
  "Fabricantes de producto regulado que incorporen IA. Transición ampliada y confirmada en la página oficial de "
  "la Comisión"),
]

# Una línea por sección, corta y concreta.
TITS = {
 "es":  "El Centro Criptológico reescribe la criptografía del Esquema Nacional y crea el sello Quantum-Resistant, "
        "abre dos catálogos nuevos para sanidad conectada e industria, y la Agencia de Protección de Datos "
        "publica que las brechas notificadas se han multiplicado por casi tres",
 "eu":  "La Unión sanciona a la unidad iraní que dejó sin frío a 700 supermercados franceses, el plazo de "
        "organismos notificados del Reglamento de Ciberresiliencia vence con cero, y el paquete de infracción de "
        "diciembre no trae ni un expediente de ciberseguridad",
 "fin": "El Banco de España escribe a las emisoras de tarjetas que la ausencia de fraude no basta para no avisar "
        "al titular, y las tres autoridades europeas designan 19 proveedores críticos citando un artículo que su "
        "propia web cita mal",
 "std": "La norma que dirá cómo se documenta un ejercicio de equipo rojo sobre IA entra en consulta de comité, y "
        "la de privacidad en inteligencia artificial cierra votación y pasa a publicación el mismo día",
 "ai":  "El grupo científico del Reglamento de IA pide por escrito herramientas para pausar el crecimiento de "
        "capacidades, y España sigue sin poder imponer las multas de ese mismo reglamento",
 "thr": "Tres instituciones europeas firman que los marcos ofensivos con IA ya se han usado en la Unión, el "
        "catálogo de explotadas discrepa del fabricante en cinco de treinta y siete altas, y ocho "
        "vulnerabilidades de Mitel vencen hoy",
}

# (seccion, marcas, prioritario, titular, que_cambia, por_que, que_leer, aviso)
# y, opcional, un noveno campo: {"viene": ..., "hacer": ..., "grafico": {...}}
ITEMS = []

ITEMS += [

("es", f"Seguimiento del incumplimiento · a {FECHA_TXT}", True,
 f"España cierra el año como <b>uno de los dos únicos Estados ausentes</b> de la lista de transposición de "
 f"entidades críticas, y sus dos asuntos de Luxemburgo acumulan ya {DOS_EUR} euros pedidos, {DOS_DIARIO} euros "
 f"más cada día",
 f"<b>Este bloque va todas las semanas:</b> se haya movido algo o no, porque la cifra sube sola y es el mejor "
 f"argumento disponible para explicar por qué un real decreto-ley es probable. "
 f"<b>A día de hoy, {CER_DIAS} días:</b> desde que venció el 17 de octubre de 2024 el plazo de transposición de "
 f"las dos directivas. "
 f"<b>Eso da {CER_EUR} euros en el C-616/26</b> de entidades críticas y <b>{NIS2_EUR} euros en el "
 f"{NIS2_ASUNTO}</b> de NIS2, para un total de <b>{DOS_EUR} euros</b>. "
 f"<b>El delta de la semana son {DOS_SEMANA} euros</b> que ya no se recuperan transponiendo después. "
 f"<b>Cero movimiento en la ventana, y está verificado por camino propio:</b> <b>305 medidas de NIS2 de 25 "
 f"Estados</b>, faltando España e Irlanda, y <b>227 de entidades críticas de 25</b>, faltando ya solo Bulgaria y "
 f"España. "
 f"<b>Ninguna notificación nueva entre el 14 y el 20 de diciembre</b>, con filtro explícito sobre la fecha "
 f"tipada y desglose por fecha, nunca con el agregado que produce falsos positivos. "
 f"<b>Prueba de control superada</b> sobre la primera directiva de seguridad de las redes, que devuelve 225 "
 f"medidas de 28 Estados <b>e incluye a España con una</b>, de modo que la consulta ve a España cuando España "
 f"está. "
 f"<b>Las seis medidas suecas se reprocesaron dentro de la ventana</b>, el 18 de diciembre, sin que el recuento "
 f"cambiara: ya estaban cargadas el 11. "
 f"<b>Y la norma cabecera sueca tiene nombre y número:</b> la ley 2026:2139 de resiliencia de las entidades "
 f"críticas, publicada en su boletín oficial el 4 de diciembre y notificada el 9.",
 f"<b>Porque es el argumento que se lleva a un consejo</b> y esta semana el calendario español por fin da una "
 f"fecha con la que contar. "
 f"<b>El 23 de diciembre se constituyen las Cortes</b>, y hasta entonces no hay Cámara: solo Diputación "
 f"Permanente, que se reúne mañana para convalidar cinco reales decretos-leyes y <b>ninguno es de "
 f"ciberseguridad</b>. "
 f"<b>Lo que eso significa para un plan de adecuación:</b> tras la sesión constitutiva vienen cinco días para "
 f"constituir grupos parlamentarios, y sin grupos no hay ni enmiendas, de modo que <b>nada puede tramitarse "
 f"antes de 2027</b>. "
 f"<b>El expediente de entidades críticas está muerto y documentado:</b> el 121/000088 figura «Concluido "
 f"(Caducado)» desde el 6 de octubre de 2026, con su caducidad publicada en el boletín de las Cortes del 4 de "
 f"noviembre. "
 f"<b>Y de NIS2 no hay ni ha habido nunca proyecto de ley en esta legislatura</b>, comprobado esta semana por "
 f"tercera vez y con prueba de control: la misma consulta que devuelve cero para ciberseguridad devuelve el "
 f"expediente de entidades críticas cuando se le pide. "
 f"<b>Lo que sí existe es un anteproyecto</b>, el de la Ley de Coordinación y Gobernanza de la Ciberseguridad, "
 f"aprobado en Consejo de Ministros el 14 de enero de 2025, <b>y un anteproyecto no entra en las Cortes</b>. "
 f"<b>Francia se queda a un paso, y el paso importa:</b> la Asamblea Nacional adoptó el <b>14 de diciembre</b> el "
 f"texto de la comisión mixta paritaria sobre resiliencia de las infraestructuras críticas, y del Senado consta "
 f"sesión del <b>15 de diciembre</b>. "
 f"<b>Pero su ficha legislativa no declara adopción definitiva, ni promulgación, ni publicación en el diario "
 f"oficial francés</b>, revisada hoy. "
 f"<b>Y aunque la declarase, la lección sueca de hace tres semanas sigue valiendo:</b> aprobar no es notificar, y "
 f"el contador solo se detiene con la notificación a la Comisión. "
 f"<b>Las dos cautelas de siempre:</b> es <b>lo pedido por la Comisión, no lo impuesto</b>, y el tanto alzado es "
 f"<b>el importe más elevado de los dos</b>, nunca la suma del diario y del mínimo. "
 f"<b>Primera comprobación obligatoria, hecha:</b> sigue sin haber sentencia, conclusiones ni auto en ninguno de "
 f"los dos asuntos, verificado por identificador directo y con prueba de control sobre asuntos antiguos que sí "
 f"devuelven sentencia. "
 f"<b>Segunda comprobación, también hecha:</b> 41 avisos judiciales publicados en el Diario Oficial en la "
 f"ventana, todos el 14 de diciembre, <b>y ninguno cita NIS2, entidades críticas ni DORA</b>, leídos los 41 "
 f"documentos completos. "
 f"<b>La comparación europea sitúa la cifra española:</b> Irlanda {IE_DIARIO} diarios con mínimo de "
 f"{IE_MINIMO}, España {NIS2_DIARIO} con {NIS2_MINIMO}, Francia {FR_DIARIO} con {FR_MINIMO}. "
 f"<b>Y el dato que sigue siendo el más fuerte:</b> cero asuntos que invoquen DORA en toda la serie histórica, "
 f"con el predicado vivo porque devuelve nueve asuntos para las dos directivas, tres de NIS2 y seis de entidades "
 f"críticas.",
 'El aviso del <a href="http://data.europa.eu/eli/C/2026/5893/oj" @L>asunto C-1080/26, Diario Oficial serie C, '
 'C/2026/5893 de 16 de noviembre de 2026</a>, y el del '
 '<a href="http://data.europa.eu/eli/C/2026/3986/oj" @L>C-616/26, C/2026/3986 de 3 de agosto</a>. '
 'El francés, con la referencia del Diario Oficial que la edición pasada no llegó a imprimir: '
 '<a href="http://data.europa.eu/eli/C/2026/5894/oj" @L>C-1089/26, Comisión contra República Francesa, '
 'C/2026/5894 de 16 de noviembre de 2026</a>. '
 'El paralelo irlandés: <a href="http://data.europa.eu/eli/C/2026/5892/oj" @L>C-1076/26, Comisión contra '
 'Irlanda</a>. '
 'El real decreto de disolución y su artículo 5, que fija la sesión constitutiva: '
 '<a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-20742" @L>Real Decreto 806/2026, de 5 de '
 'octubre</a>. '
 'Y la ficha del expediente caducado: '
 '<a href="https://www.congreso.es/es/proyectos-de-ley" @L>Proyecto de Ley de protección y resiliencia de las '
 'entidades críticas, 121/000088, XV Legislatura</a>.',
 "<b>Dos cuantías que faltaban y que hoy se imprimen, porque un cliente las va a pedir.</b> "
 "<b>La multa coercitiva diaria</b>, que es la que empieza a correr el día de la sentencia y que es distinta del "
 "tanto alzado: <b>204.201,60 euros</b> en el asunto de NIS2 y <b>183.781,44 euros</b> en el de entidades "
 "críticas. "
 "<b>Las dos estaban en los avisos desde el primer día</b> y este boletín había publicado solo el importe diario "
 "y el mínimo. "
 "<b>Y una laguna de alcance que se mantiene y que conviene repetir cada vez:</b> el buscador de jurisprudencia "
 "del Tribunal no es consultable de forma automatizada y su calendario judicial responde con denegación. "
 "<b>Qué se deduce de eso, con precisión:</b> el repositorio europeo es <b>concluyente para lo publicado</b>, de "
 "modo que puede afirmarse que no hay sentencia, conclusiones ni auto publicados, pero <b>una vista o un "
 "señalamiento acordado y no publicado no se verían desde aquí</b>."),
]

ITEMS += [

("es", "CCN-STIC 221 y 807 · Criptografía del ENS · Sello Quantum-Resistant", True,
 "El Centro Criptológico actualiza de golpe sus <b>dos guías de criptografía</b> y crea dentro del Esquema "
 "Nacional de Seguridad un distintivo <b>Quantum-Resistant</b> para identificar lo que está preparado para la "
 "transición poscuántica",
 "<b>Qué se publicó y cuándo:</b> el 14 de diciembre de 2026, en el portal del propio Centro Criptológico, la "
 "actualización simultánea de la <b>CCN-STIC 221</b> de mecanismos criptográficos autorizados, en versión 3.0, y "
 "de la <b>CCN-STIC 807</b> de criptología de empleo en el Esquema Nacional de Seguridad. "
 "<b>Qué es el sello, con el literal de la guía:</b> «Obtendrán este sello aquellos productos o servicios que "
 "permitan una configuración en la que toda la criptografía que emplean pueda proporcionarse haciendo uso "
 "únicamente de mecanismos criptográficos categorizados como Recomendados (R) en la presente guía». "
 "<b>De dónde viene:</b> el propio Centro lo encuadra tras la publicación en noviembre de la hoja de ruta de "
 "transición a criptografía poscuántica en España. "
 "<b>Y lo que no es, dicho antes de que alguien lo venda mal:</b> es un <b>distintivo de identificación "
 "voluntario</b> y la palabra obligatorio no aparece ni una vez en todo el anuncio.",
 "<b>Porque cambia el criterio de admisibilidad criptográfica de cualquier sistema en ámbito del Esquema "
 "Nacional</b>, y eso incluye a la empresa privada que sea proveedora del sector público. "
 "<b>Dónde se nota primero:</b> en renovaciones de certificación, donde la categorización de mecanismos pasa a "
 "ser verificable contra una guía recién actualizada. "
 "<b>Dónde se nota después, y es lo que hay que anticipar:</b> en los pliegos, porque un distintivo que el "
 "Centro crea para «facilitar la identificación» termina citado como requisito de solvencia técnica. "
 "<b>Qué revisar ya:</b> canales cifrados, redes privadas y módulos de seguridad heredados, porque la 807 "
 "regula expresamente la autorización temporal de mecanismos heredados. "
 "<b>Y el arco de la semana se cierra solo:</b> el mismo Ministerio abrió el 17 de diciembre audiencia pública "
 "sobre el reglamento europeo del ecosistema cuántico, de modo que en siete días España ha creado un sello "
 "poscuántico y ha pedido opinión sobre el marco europeo que lo rodea.",
 '<a href="https://www.ccn.cni.es/es/actualidad-ccn/1424-el-ccn-actualiza-sus-guias-de-criptografia-y-lanza-el-sello-quantum-resistant-para-facilitar-la-transicion-a-la-criptografia-postcuantica" @L>El CCN actualiza sus guías de criptografía y lanza el sello Quantum-Resistant</a>, 14 de diciembre de 2026. '
 'Y la audiencia pública del ecosistema cuántico: '
 '<a href="https://digital.gob.es/ministerio/participacion-proyectos-normativos/participacion_publica_propuestas_legislativas_europeas/2026-12-17" @L>participación pública sobre la propuesta de reglamento, hasta el 19 de enero de 2027</a>.',
 "<b>Laguna declarada, y es la de siempre con este organismo.</b> El portal del equipo de respuesta y el del "
 "catálogo de productos <b>siguen denegando el acceso automatizado</b>, tres y dos intentos, de modo que "
 "<b>las guías en sí no se han podido abrir</b>. "
 "<b>Qué está verificado y qué no:</b> están verificados los identificadores de guía, las versiones y los "
 "literales del anuncio del Centro, que es fuente primaria suya; <b>no está verificado el contenido de las "
 "guías</b>, porque el fichero no es alcanzable desde aquí."),

("es", "CCN-STIC 140 · Taxonomía del CPSTIC · Cuatro familias nuevas", False,
 "La taxonomía de productos cualificados se reordena <b>según las medidas del Esquema Nacional</b> y publica por "
 "primera vez requisitos para <b>autenticación multifactor</b> y para <b>infraestructura de clave pública</b>",
 "<b>Qué se publicó:</b> el 16 de diciembre de 2026, nueva versión de la <b>CCN-STIC 140</b>, la taxonomía de "
 "referencia para productos y servicios de seguridad de las tecnologías de la información. "
 "<b>Los cuatro anexos nuevos, con sus familias:</b> «A.7 Autenticación multifactor (MFA), L.3 Infraestructura "
 "de clave pública (PKI), L.4 Dispositivos para gestión de claves criptográficas y O.1 Estaciones de carga de "
 "vehículos eléctricos». "
 "<b>El volumen:</b> cuatro anexos nuevos y <b>50 actualizados</b>, y por primera vez los <b>54</b> se publican "
 "también en inglés. "
 "<b>El cambio estructural:</b> las familias se relacionan con las medidas del Esquema Nacional y la taxonomía "
 "se ordena según los tres listados del catálogo, productos y servicios cualificados, productos aprobados, y "
 "conformidad y gobernanza.",
 "<b>Porque el catálogo es de uso obligado en adquisiciones de categoría ALTA</b>, y la aparición por primera "
 "vez de requisitos para doble factor y clave pública cambia qué productos de identidad pueden cualificarse. "
 "<b>El beneficio inmediato y poco glamuroso:</b> que la taxonomía se ordene por medidas del anexo II del Real "
 "Decreto 311/2022 <b>permite trazar la Declaración de Aplicabilidad contra el catálogo</b> sin tabla de "
 "equivalencias propia. "
 "<b>Dónde aparece la fricción:</b> en productos de identidad ya desplegados que nunca pasaron por una familia "
 "con requisitos publicados, porque ahora la hay. "
 "<b>Y la de recarga de vehículo eléctrico no es anecdótica:</b> es infraestructura conectada que entra en "
 "pliegos municipales y autonómicos sin que nadie le hubiera puesto requisitos de seguridad.",
 '<a href="https://www.ccn.cni.es/es/actualidad-ccn/1426-actualizada-la-taxonomia-de-referencia-para-productos-y-servicios-de-seguridad-tic" @L>Actualizada la taxonomía de referencia para productos y servicios de seguridad TIC</a>, 16 de diciembre de 2026.',
 "<b>Errata del original que no hay que arreglar al citarlo.</b> El propio Centro escribe «Requisitos "
 "<b>Fundamentales</b> de Seguridad» en dos de sus anuncios de esta semana y «Requisitos <b>Funcionales</b> de "
 "Seguridad» en un tercero. <b>Se cita como lo escribe la fuente</b>, y se avisa de que hay dos formas."),

("es", "CPSMED y CPSOT · Sanidad conectada y entorno industrial", False,
 "El Centro Criptológico da los primeros pasos de <b>dos catálogos nuevos</b>, uno para producto médico conectado "
 "y otro para producto de seguridad industrial, y publica sus guías base con requisitos públicos",
 "<b>Qué se publicó, y en dos días seguidos:</b> el 17 de diciembre de 2026 las guías del <b>CPSMED</b>, catálogo "
 "de productos y servicios médicos conectados, y el 18 las del <b>CPSOT</b>, catálogo para entornos de tecnología "
 "operativa. "
 "<b>Los identificadores:</b> CCN-STIC 142 de taxonomía de producto médico conectado y CCN-STIC 163 de "
 "procedimiento de inclusión; y CCN-STIC 143 de taxonomía de producto de seguridad industrial, con sus tres "
 "primeros anexos. "
 "<b>Las tres categorías industriales de esta primera edición:</b> «Control de campo (PLC) / Supervisión y "
 "Operación (SCADA) / Gestión de datos industriales (Historian)». "
 "<b>El criterio sanitario, que es el dato de gobierno:</b> la guía «asigna a cada familia un nivel de "
 "criticidad en función del impacto que tendría un compromiso de su seguridad <b>sobre el paciente y la "
 "continuidad de la asistencia</b>». "
 "<b>La doble condición de entrada:</b> el producto debe contar con una certificación de ciberseguridad "
 "reconocida y además cumplir los requisitos de su familia.",
 "<b>Porque por primera vez hay una vía española de cualificación de producto con requisitos públicos para "
 "sanidad y para industria</b>, y eso termina en los pliegos. "
 "<b>A quién le llega primero:</b> a servicios de salud y a grupos hospitalarios, que compran equipo conectado "
 "sin criterio de seguridad homologado, y a operadores con tecnología operativa. "
 "<b>Por qué llega justo ahora en industria:</b> la misma semana en que la Unión sanciona a una unidad por "
 "sabotear sistemas de refrigeración, el Centro abre un catálogo de producto industrial. "
 "<b>Y el precedente que conviene anotar:</b> es previsible que lo que hoy son requisitos de catálogo aparezcan "
 "mañana en el marco español de NIS2, cuando se retome.",
 '<a href="https://www.ccn.cni.es/es/actualidad-ccn/1428-cpsmed-nuevo-catalogo-de-productos-y-servicios-medicos-conectados-del-centro-criptologico-nacional" @L>CPSMED, nuevo catálogo de productos y servicios médicos conectados</a>, 17 de diciembre de 2026, y '
 '<a href="https://www.ccn.cni.es/es/actualidad-ccn/1430-cpsot-nuevo-catalogo-de-productos-de-seguridad-para-entornos-ot" @L>CPSOT, nuevo catálogo de productos de seguridad para entornos OT</a>, 18 de diciembre de 2026.',
 "<b>Precisión que el propio Centro obliga a hacer, y que su titular no hace.</b> Los anuncios se titulan «nuevo "
 "Catálogo», pero el cuerpo dice otra cosa: en el sanitario, «<b>como paso previo a la publicación del "
 "Catálogo</b>, el CCN presenta dos nuevas guías»; en el industrial, «el nuevo Catálogo <b>que está "
 "desarrollándose</b>». "
 "<b>Lo publicado son las guías y los anexos, no los catálogos.</b> Decir que ya hay catálogo es adelantarse al "
 "propio organismo."),

("es", "Agencia Española de Protección de Datos · Brechas notificadas", True,
 "La Agencia publica que ha recibido <b>más de 7.500 notificaciones de brecha en doce meses</b> frente a 2.765 "
 "en todo 2025, y confirma haber recibido las de los dos casos grandes de diciembre",
 "<b>Qué se publicó:</b> nota propia del 15 de diciembre de 2026, con la cifra y con el acuse de recibo de los "
 "incidentes de la semana. "
 "<b>El literal de la cifra, sin mejorarlo:</b> «En los últimos 12 meses la AEPD ha recibido más de 7.500 "
 "notificaciones de brechas de datos personales, frente a las 2.765 recibidas en 2025. Solo en el mes de octubre "
 "de 2026 se recibieron 1.576 notificaciones, más de cinco veces las registradas en el mismo mes del año "
 "anterior». "
 "<b>Lo que dice sobre los casos de la semana:</b> que «ha recibido la notificación de estos incidentes por "
 "parte de los responsables del tratamiento» en el ámbito sanitario y en el de las tarjetas de pago, y que los "
 "ha trasladado a la Subdirección General de Inspección de Datos «para su análisis». "
 "<b>A quién nombra: a nadie.</b> Comprobado sobre el texto de la nota, no aparece ninguna entidad. "
 "<b>Y la atribución a la inteligencia artificial, con su alcance exacto:</b> la Agencia la vincula al aumento "
 "de «capacidad, velocidad y sofisticación de los ciberataques», no directamente al número de notificaciones.",
 "<b>Porque multiplicar por 2,7 el volumen de notificaciones multiplica la probabilidad de inspección</b>, y la "
 "Agencia publica la cifra a la vez que anuncia traslado a inspección. "
 "<b>Lo que recuerda, y es obligación vigente:</b> comunicar al interesado sin dilación indebida cuando sea "
 "probable que la brecha entrañe un alto riesgo. "
 "<b>Pero la cifra hay que leerla con cuidado, y esto es lo que aporta el boletín:</b> los «más de 7.500» son de "
 "<b>doce meses móviles</b>, no del año 2026, y se comparan con un <b>año natural</b>. "
 "<b>Por qué importa la diferencia:</b> son ventanas de la misma longitud pero de distinta naturaleza y con "
 "solape sobre diciembre de 2025, de modo que quien escriba «7.500 en 2026 frente a 2.765 en 2025» está "
 "mejorando a la Agencia. "
 "<b>El contraste que lo confirma:</b> la serie mensual de la propia Agencia da <b>7.090 notificaciones de enero "
 "a octubre de 2026</b>, que es una cifra distinta de un periodo distinto y no debe fundirse con la otra. "
 "<b>Y la advertencia que vale para cualquier recuento de la semana:</b> más notificaciones no significan más "
 "intrusiones en la misma proporción, porque <b>cuando falla un proveedor cada organización afectada presenta la "
 "suya</b>.",
 '<a href="https://www.aepd.es/prensa-y-comunicacion/notas-de-prensa/aepd-recuerda-necesidad-reforzar-medidas-seguridad-ante-incremento-brechas-datos-personales" @L>La AEPD recuerda la necesidad de reforzar las medidas de seguridad ante el incremento de brechas</a>, 15 de diciembre de 2026.',
 "<b>Laguna declarada sobre las resoluciones, y es nueva.</b> El canal de resoluciones de la Agencia responde "
 "con sus cien últimas entradas, pero <b>todas llegan con la fecha de publicación vacía</b>, y el listado en "
 "pantalla solo trae identificador de expediente y tamaño de fichero, <b>sin ninguna fecha</b>. "
 "<b>Consecuencia dicha con precisión:</b> no se puede afirmar qué resoluciones se publicaron dentro de la "
 "ventana, ni confirmar ni negar que haya sanciones con importe. <b>No es un cero, es una laguna</b>, y aquí la "
 "reserva no es de caché sino de ausencia de fecha en la propia fuente."),
]

ITEMS += [

("eu", "Medidas restrictivas · Ciberataques · IRGC-CEC", True,
 "La Unión sanciona a la unidad <b>Shahid Kaveh</b> y a tres personas que la dirigen, y pone por escrito que en "
 "Francia sus ataques interrumpieron <b>la refrigeración de 700 supermercados</b> y provocaron al menos quince "
 "incendios",
 "<b>Qué se publicó y cuándo:</b> la Decisión (PESC) 2026/2747 y el Reglamento de Ejecución (UE) 2026/2748, los "
 "dos de <b>14 de diciembre de 2026</b>, publicados ese mismo día en la serie L del Diario Oficial y <b>en vigor "
 "el día de su publicación</b>. "
 "<b>A quién añaden a la lista:</b> tres personas físicas, con los números de orden 28, 29 y 30, y una entidad, "
 "con el número 13, que es la unidad. "
 "<b>Qué dice el anexo de la unidad:</b> que es «una unidad de operaciones cibernéticas ofensivas del Mando "
 "Ciberelectrónico del Cuerpo de los Guardianes de la Revolución Islámica» y que «opera detrás de hacktivistas». "
 "<b>Y la frase entera, que es la que hay que citar completa:</b> «En Francia, estas actividades informáticas "
 "malintencionadas conllevaron la interrupción de los sistemas de refrigeración en 700 supermercados y ataques "
 "contra pequeñas instalaciones hidroeléctricas, lo que provocó importantes pérdidas de existencias, daños "
 "económicos y al menos quince incendios». "
 "<b>El fundamento jurídico que cierra el círculo:</b> el anexo concluye que, «al identificar como objetivos "
 "servicios necesarios para el mantenimiento de actividades sociales o económicas esenciales», la unidad es "
 "responsable de ciberataques con efecto significativo que constituyen una amenaza externa para la Unión.",
 "<b>Porque es el único acto normativo de ciberseguridad que el Diario Oficial publicó en toda la semana</b>, de "
 "128 actos en la serie L. "
 "<b>Qué obliga, y obliga desde ya:</b> congelación de fondos y prohibición de ponerlos a disposición, "
 "directamente aplicable en todos los Estados miembros desde el 14 de diciembre. "
 "<b>A quién le toca hacer algo mañana:</b> a cualquier entidad financiera y a cualquier operador con relación "
 "económica con los designados, por deber de cribado de sanciones. "
 "<b>Y para el resto, que es casi todo el mundo, el valor es otro:</b> convierte una campaña que se seguía con "
 "avisos técnicos en <b>un hecho con autor declarado por la Unión</b>, que es lo que hace falta para llevar un "
 "riesgo de tecnología operativa a un consejo. "
 "<b>El matiz que impide sobrevenderlo:</b> la atribución la sostienen el Consejo y, antes, Francia; <b>no la "
 "confirma ninguna de las entidades afectadas</b>, y el acto no declara ningún vector. "
 "<b>Y un aviso de perímetro que conviene tener:</b> la declaración conjunta europea de noviembre sobre estos "
 "mismos incidentes hablaba de «varios Estados miembros», de modo que 700 supermercados franceses <b>no es el "
 "perímetro total del caso</b>.",
 'La <a href="https://publications.europa.eu/resource/celex/32026D2747" @L>Decisión (PESC) 2026/2747 del Consejo, de 14 de diciembre de 2026</a> y el '
 '<a href="https://publications.europa.eu/resource/celex/32026R2748" @L>Reglamento de Ejecución (UE) 2026/2748</a>, los dos con su anexo. '
 'Y los dos anuncios a los designados, publicados el 15 de diciembre: '
 '<a href="https://publications.europa.eu/resource/celex/52026XG06588" @L>C/2026/6588</a>, que abre el plazo de '
 'solicitud de reexamen ante el Consejo.',
 "<b>Inconsistencia de traducción del propio Diario Oficial, para que nadie la tome por errata ajena.</b> La "
 "entrada de la unidad traduce las siglas del mando como «Mando Ciberelectrónico» y las entradas de las tres "
 "personas las traducen como «Centro Electrónico y Cibernético». <b>Es del original, no de la cita.</b> "
 "<b>Y una comprobación hecha expresamente, porque alguien la va a preguntar:</b> en el texto íntegro de los dos "
 "actos <b>no aparece España</b>, ni ninguna entidad española, ni ningún fabricante de controladores de "
 "refrigeración."),

("eu", "Reglamento de Ciberresiliencia · Artículo 35.2 · Censo de organismos", True,
 "El plazo para que haya «un número suficiente de organismos notificados en la Unión» <b>venció el 11 de "
 "diciembre con cero organismos acreditados</b>, y España no figura ni siquiera entre los quince Estados con "
 "autoridad notificante registrada",
 "<b>Qué dice el artículo, literal y en español:</b> «Los Estados se esforzarán por garantizar, a más tardar el "
 "11 de diciembre de 2026, que haya un número suficiente de organismos notificados en la Unión para llevar a "
 "cabo evaluaciones de la conformidad, con objeto de evitar cuellos de botella y obstáculos para el acceso al "
 "mercado». "
 "<b>Qué clase de obligación es, y conviene no exagerarla:</b> es <b>obligación de medios</b>, porque dice «se "
 "esforzarán»; el umbral es <b>agregado en la Unión</b>, no un cupo por Estado; y no hay reparto nacional, de "
 "modo que un Estado sin organismo propio no incumple por ese solo hecho. "
 "<b>Qué hay en el censo a día de hoy, verificado con prueba de control:</b> <b>cero organismos notificados</b> "
 "bajo este reglamento, frente a los 310 que la misma consulta devuelve para la legislación de ascensores y los "
 "61 para el esquema europeo de certificación. "
 "<b>Quién sí tiene autoridad notificante:</b> quince Estados, con nombre, y la lista es Alemania, Croacia, "
 "Chipre, Eslovaquia, Eslovenia, Estonia, Finlandia, Francia, Hungría, Irlanda, Lituania, Malta, Países Bajos, "
 "Polonia y Suecia. "
 "<b>España no está entre ellos</b>, comprobado sobre los 642 registros de autoridades descargados y filtrados.",
 "<b>Porque a doce meses de la aplicación general, el 11 de diciembre de 2027, no hay por dónde certificar.</b> "
 "<b>Y la Comisión ya ha escrito qué pasa entonces</b>, en unas preguntas frecuentes del 11 de diciembre: «la "
 "ausencia de un organismo notificado con el alcance o la capacidad requeridos <b>no crea una exención</b> de "
 "ese requisito». "
 "<b>Y cierra la salida de emergencia:</b> cuando la evaluación por tercero es obligatoria y no puede "
 "completarse, «el Reglamento <b>no prevé un retorno al control interno</b> solo porque no haya capacidad de "
 "organismo notificado». "
 "<b>Lo único que ofrece:</b> que el fabricante «puede poner el asunto en conocimiento de la autoridad "
 "notificante nacional y de la Comisión», que no es una solución sino un buzón. "
 "<b>Qué significa para un fabricante español:</b> que su autoridad notificante <b>no existe todavía</b>, y la "
 "designación de esa autoridad es condición para iniciar formalmente el procedimiento de notificación. "
 "<b>Qué hacer con esto, en concreto:</b> si su producto cae en las categorías importantes o críticas del anexo "
 "III, el camino realista hoy pasa por un organismo de otro Estado, y la cola se está formando ahora.",
 'El <a href="https://publications.europa.eu/resource/celex/32024R2847" @L>Reglamento (UE) 2024/2847, artículo 35, apartado 2</a>. '
 'Y las preguntas frecuentes de la Comisión sobre el régimen de evaluación de la conformidad: '
 '<a href="https://digital-strategy.ec.europa.eu/en/library/frequently-asked-questions-implementation-conformity-assessment-regime-under-cyber-resilience-act" @L>Frequently asked questions on the implementation of the conformity assessment regime under the CRA</a>, 11 de diciembre de 2026, 18 páginas y 28 preguntas.',
 "<b>Aviso de cita, y hay que ponerlo o parece que copiamos mal.</b> El apartado 2 dice en español «Los "
 "<b>Estados</b> se esforzarán», sin «miembros», mientras el apartado 1 del mismo artículo sí dice «Los Estados "
 "miembros» y la versión inglesa dice «Member States shall strive to ensure». "
 "<b>Es una omisión de la versión española del Diario Oficial</b>, no de este boletín, y por eso la cita va con "
 "un «sic» implícito: corregirla entre comillas sería una cita falsa. "
 "<b>Y una laguna de interfaz que se repite cada vez:</b> el frontal público del censo devuelve siempre el mismo "
 "esqueleto de aplicación con código correcto, también para rutas inventadas, de modo que <b>un código 200 de "
 "ese sitio no distingue «no hay datos» de «ruta inexistente»</b>. El cero se ha obtenido por la interfaz de "
 "búsqueda real y con control sobre otra legislación."),

("eu", "Paquete de infracción · Diciembre de 2026 · Sin ciberseguridad", False,
 "La Comisión decidió el <b>16 de diciembre</b> su paquete de infracción y <b>no contiene ni un solo expediente "
 "de ciberseguridad</b>, ni contra España ni contra nadie",
 "<b>Qué es y cuándo:</b> el paquete INF/26/2491, «December infringements package: key decisions», con fecha de "
 "decisión del 16 de diciembre de 2026 y comunicado el 18, los dos dentro de la ventana. "
 "<b>Qué no hay, contado sobre el cuerpo completo del documento:</b> <b>cero</b> apariciones de ciber, cero de "
 "la directiva NIS2, cero de la de entidades críticas, cero de «critical entities» y cero de «network and "
 "information». "
 "<b>Y la trampa de recuento que se ha evitado:</b> las 21 coincidencias aparentes de las siglas NIS son todas "
 "subcadenas de palabras inglesas corrientes, de «administrative» a «harmonised». "
 "<b>Las áreas que sí tiene:</b> medio ambiente, mercado interior, migración, justicia, energía y clima, "
 "fiscalidad, transporte, estabilidad financiera, asuntos económicos y empleo. "
 "<b>Y una corrección de calendario al propio método de este boletín:</b> los paquetes de 2026 son <b>ocho, no "
 "siete</b>, y el de diciembre llegó a cuatro semanas del anterior, no a las seis u ocho que la ficha de método "
 "daba por cadencia.",
 "<b>Porque el silencio también es información, y aquí lo es de la buena para España.</b> "
 "<b>Qué significa:</b> que en diciembre no hubo ni carta de emplazamiento, ni dictamen motivado, ni remisión "
 "nueva al Tribunal por las dos directivas que España no ha transpuesto. "
 "<b>Lo que NO significa:</b> que el reloj se haya parado, porque los dos asuntos ya están interpuestos y el "
 "tanto alzado sigue corriendo día a día. "
 "<b>Y por qué es coherente con el resto de la edición:</b> encaja con que no haya ningún asunto nuevo ante el "
 "Tribunal en la ventana y con que los 41 avisos judiciales publicados no citen ninguna de las dos directivas. "
 "<b>Qué conviene decirle a un cliente que pregunte si esto le da margen:</b> que la Comisión ya hizo su "
 "trabajo en junio y en octubre, y que lo que viene ahora no es otro expediente sino una sentencia.",
 'El paquete completo, por la interfaz de documentos del servicio de prensa de la Comisión: '
 '<a href="https://ec.europa.eu/commission/presscorner/api/documents?reference=INF/26/2491&amp;language=en" @L>INF/26/2491, December infringements package: key decisions</a>, decidido el 16 de diciembre y comunicado el 18.',
 "<b>Aviso de método que se ha verificado en vivo esta semana y que ahorra una pasada entera.</b> El sondeo de "
 "referencias por tramos de numeración <b>falló once de once</b> mientras el paquete real existía con un número "
 "intermedio. "
 "<b>La ruta que lo encuentra es la búsqueda por texto</b>, no la numeración. "
 "<b>Y la huella de error que lo hace peligroso:</b> una referencia mal formada devuelve <b>cuerpo vacío con "
 "código correcto</b>, que es exactamente la misma señal que una referencia inexistente."),

("eu", "Agencia europea de ciberseguridad · Programación 2027-2029", False,
 "La agencia aprueba su documento único de programación y queda consolidada como <b>operadora de la plataforma "
 "única de notificación</b> del Reglamento de Ciberresiliencia, con 15 millones de euros asignados",
 "<b>Qué se publicó:</b> el documento único de programación 2027-2029, aprobado por su consejo de "
 "administración mediante la Decisión MB/2026/18. "
 "<b>Qué asigna, y es lo que importa para cumplimiento:</b> el desarrollo y mantenimiento de la plataforma única "
 "de notificación del Reglamento de Ciberresiliencia, con financiación declarada de <b>15 millones de euros</b>. "
 "<b>Y una obligación que la propia agencia se autoimpone:</b> gestionar los riesgos de seguridad de la "
 "plataforma y notificar sin dilación indebida cualquier incidente de seguridad que la afecte. "
 "<b>Dónde se sitúa la agencia:</b> dice ofrecer servicios de vulnerabilidad y haberse convertido "
 "recientemente en raíz de primer nivel del programa de identificadores de vulnerabilidad.",
 "<b>Porque la plataforma de notificación no es un proyecto futuro: lleva en marcha desde el 11 de septiembre de "
 "2026</b> y es por donde los fabricantes tienen que notificar incidentes graves y vulnerabilidades activamente "
 "explotadas. "
 "<b>Qué significa que la agencia la opere y a la vez se obligue a notificar sus propios incidentes:</b> que el "
 "punto único de notificación de toda la Unión es también un punto único de fallo, y su operadora lo reconoce "
 "por escrito. "
 "<b>Qué hacer con esto si fabrica producto con elementos digitales:</b> comprobar que el procedimiento interno "
 "de notificación apunta a esa plataforma y no al equipo de respuesta nacional, que es el error de encaminamiento "
 "más probable.",
 '<a href="https://www.enisa.europa.eu/publications/enisa-single-programming-document-2027-2029" @L>ENISA Single Programming Document 2027-2029</a>, aprobado por la Decisión MB/2026/18.',
 "<b>Los tres marcadores temporales no coinciden a nivel de día, y así se publica.</b> La fecha de listado es el "
 "18 de diciembre, <b>la portada del documento declara solo «diciembre de 2026»</b>, sin día, y la decisión del "
 "consejo de administración <b>no lleva fecha declarada</b> en el propio documento. "
 "<b>Vale la del cuerpo</b>, que es la regla de siempre, de modo que la publicación se sitúa en la ventana pero "
 "sin precisar el día, y la fecha de la decisión <b>no consta</b>. "
 "<b>Y un dato que no hay que confundir:</b> el lanzamiento de la plataforma única de notificación es del <b>11 "
 "de septiembre de 2026</b>, aunque el informe de la Comisión del 14 de diciembre lo liste entre los hitos "
 "recientes. <b>No es una noticia de diciembre.</b>"),

("eu", "Simplificación de NIS2 · Expediente 2026/0012(COD)", False,
 "El expediente que modifica NIS2 y lo alinea con el Reglamento de Ciberseguridad <b>no ha movido una sola "
 "entrada</b> en la ventana y sigue en espera de decisión de comisión",
 "<b>Qué es:</b> el expediente 2026/0012(COD), «Amending the NIS 2 Directive as regards simplification measures "
 "and alignment with the Cybersecurity Act», sobre la propuesta de la Comisión de 14 de enero de 2026. "
 "<b>En qué fase está, con el literal del observatorio legislativo:</b> «Awaiting committee decision». "
 "<b>Cuál es el último documento:</b> la opinión de la comisión de mercado interior, PE797.654, de <b>16 de "
 "noviembre de 2026</b>, que sigue siendo el último a 21 de diciembre. "
 "<b>Qué se espera y cuándo:</b> sesión plenaria indicativa en primera lectura el <b>8 de marzo de 2027</b>. "
 "<b>Y el recordatorio que evita buscar donde no hay nada:</b> la revisión del Reglamento de Ciberseguridad "
 "<b>no es expediente propio</b>, va dentro de este.",
 "<b>Porque es el argumento que un cliente va a usar para no hacer nada, y hay que desmontarlo con fechas.</b> "
 "<b>Qué dice quien quiere esperar:</b> que NIS2 se va a simplificar, así que para qué adelantar trabajo. "
 "<b>Qué dicen las fechas:</b> que la plenaria indicativa es de marzo de 2027, que después vendría el trílogo, y "
 "que una directiva modificada tendría a su vez su propio plazo de transposición. "
 "<b>Cuánto margen da eso de verdad:</b> ninguno sobre las obligaciones que ya están vigentes en los 25 Estados "
 "que sí han transpuesto. "
 "<b>Y para un grupo con filiales, que es el caso que importa:</b> la simplificación futura no cambia que hoy "
 "haya que cumplir veinticinco leyes nacionales distintas.",
 '<a href="https://oeil.secure.europarl.europa.eu/oeil/en/procedure-file?reference=2026/0012(COD)" @L>Observatorio legislativo del Parlamento Europeo, expediente 2026/0012(COD)</a>, con su fase y su último documento.',
 "<b>Cero comprobado, no laguna.</b> El observatorio responde y se ha leído entero: entre el 14 y el 20 de "
 "diciembre <b>no hay ninguna entrada nueva</b> ni en eventos ni en la pasarela documental."),
]

ITEMS += [

("fin", "Redsys · Orientaciones del Banco de España · DORA", True,
 "El Banco de España escribe a las entidades emisoras de tarjetas que <b>no haber detectado fraude no basta</b> "
 "para ahorrarse el aviso individual al titular, y ancla la respuesta en los artículos 18, 19.1 y 19.3 de DORA",
 "<b>Qué se publicó y cuándo:</b> la nota presbe2026-120, fechada en Madrid el <b>16 de diciembre de 2026</b>, "
 "con orientaciones de conducta ante un ciberincidente concreto en curso. "
 "<b>Cómo describe el supervisor el hecho:</b> «el incidente de seguridad que ha afectado a Redsys y <b>la "
 "posible</b> exposición de datos de tarjetas de pago», y advierte de que orienta <b>sin prejuzgar</b> la "
 "naturaleza, el alcance ni los incumplimientos. "
 "<b>Qué pide, artículo por artículo:</b> «Se espera que clasifique el incidente conforme al artículo 18 de "
 "DORA»; «Si no lo han hecho ya, las entidades deberán notificar los incidentes graves a la autoridad competente "
 "conforme al artículo 19.1»; y «Si el incidente se clasifica como grave y concurren las condiciones del "
 "artículo 19.3 de DORA, la entidad deberá informar a los clientes afectados». "
 "<b>La frase que de verdad manda, citada entera porque parafrasearla la suaviza:</b> «Se espera que las "
 "entidades prioricen la comunicación individual si la exposición de datos puede suponer un riesgo financiero "
 "significativo. <b>No haber detectado fraude no basta para descartarla</b>». "
 "<b>Y una línea sobre reparto de la carga que conviene enmarcar:</b> «Las medidas de seguridad no deberán "
 "trasladar indebidamente a los clientes la carga de prevenir el fraude ni de asumir sus consecuencias "
 "económicas».",
 "<b>Porque es lo más parecido a una instrucción operativa que un supervisor español ha escrito sobre un "
 "incidente concreto</b>, y se puede llevar tal cual a un comité de crisis. "
 "<b>Qué cambia en la práctica:</b> el «no hemos visto fraude» deja de ser un argumento para no avisar, porque "
 "lo que la frase descarta es <b>la comunicación individual</b>, no el riesgo. "
 "<b>Qué más pide, y cuesta dinero:</b> bloqueo o sustitución de tarjetas de forma proporcionada, con "
 "<b>reemplazo gratuito y sencillo como buena práctica</b> si el riesgo persiste, verificando antes la dirección "
 "postal. "
 "<b>Y lo que convierte la orientación en expediente:</b> el propio Banco de España dice que «podrá solicitar "
 "esa información y las cifras de titulares informados, tarjetas sustituidas, fraudes detectados y reclamaciones "
 "recibidas». "
 "<b>Para una entidad significativa hay un paso más:</b> la autoridad nacional competente remite de inmediato la "
 "notificación al Banco Central Europeo. "
 "<b>Y la pieza de protección de datos que queda abierta:</b> el procesador sostiene haberse acogido al artículo "
 "34.3.b del Reglamento General de Protección de Datos para no avisar a los titulares, y <b>el artículo 34.4 "
 "permite a la autoridad exigir la comunicación de todos modos</b>.",
 'La <a href="https://www.bde.es/f/webbe/GAP/Secciones/SalaPrensa/NotasInformativas/26/presbe2026-120.pdf" @L>nota de prensa presbe2026-120 del Banco de España, 16 de diciembre de 2026</a>, tres páginas. '
 'Y el acuse de la autoridad de protección de datos, que dice haber recibido la notificación «en el ámbito '
 'sanitario y en el de las tarjetas de pago» y haberla trasladado a inspección: '
 '<a href="https://www.aepd.es/prensa-y-comunicacion/notas-de-prensa/aepd-recuerda-necesidad-reforzar-medidas-seguridad-ante-incremento-brechas-datos-personales" @L>nota de la AEPD de 15 de diciembre de 2026</a>.',
 "<b>Dos comprobaciones hechas expresamente sobre el texto, porque cambian cómo se cuenta el caso.</b> "
 "<b>La primera:</b> en toda la nota del supervisor <b>no aparece ni una vez</b> la palabra ataque, ciberataque "
 "ni atacante. Habla de incidente de seguridad y de ciberincidentes. <b>La calificación de ciberataque es de la "
 "prensa</b>, y el registro de incidentes de esta edición la etiqueta como tal. "
 "<b>La segunda:</b> ni el Banco de España ni la autoridad de protección de datos <b>dan una sola cifra</b> del "
 "caso, y la autoridad no nombra a ninguna entidad. "
 "<b>Y una advertencia sobre las cifras que circulan, porque son tres y no son la misma:</b> el procesador "
 "mantiene unas 500.000 tarjetas; un diario económico publica «hasta tres millones» a partir de dos entidades "
 "afectadas; y una firma de seguimiento cifra 119.904 tarjetas <b>emitidas en España</b> entre 737.793 validadas "
 "de <b>tres procesadores distintos</b>, <b>sin nombrar a Redsys en ningún punto de su informe</b>. "
 "<b>No miden lo mismo y no deben sumarse ni intercambiarse.</b>"),

("fin", "DORA · Proveedores terceros críticos · Artículo 31(9)", True,
 "Las tres autoridades europeas designan <b>19 proveedores críticos</b> en su segunda designación anual, y lo "
 "hacen citando un artículo que <b>su propia página de vigilancia cita mal</b>",
 "<b>Qué se publicó:</b> el <b>16 de diciembre de 2026</b>, la lista anual de proveedores terceros críticos de "
 "servicios de tecnologías de la información, con 19 entidades y la Autoridad Bancaria Europea como supervisora "
 "principal. "
 "<b>Qué cambia respecto de 2025, y es poco pero con efecto:</b> se mantienen 19, con <b>dos sustituciones "
 "intragrupo que surten efecto desde 2027</b>, una del grupo de bases de datos y otra del grupo de centros de "
 "datos. "
 "<b>Qué dice el documento:</b> «In accordance with Article 31(9) of the Digital Operational Resilience Act, the "
 "list of designated critical ICT third-party service providers at Union level...». "
 "<b>Qué dice la página de vigilancia de las mismas autoridades:</b> «According to Article 31(8) of DORA, the "
 "ESAs publish and update the list of CTPPs across the EU on an annual basis». "
 "<b>Y quién tiene razón, que no es una discrepancia simétrica:</b> el artículo 31(9) es el que ordena "
 "«establecer, publicar y actualizar anualmente la lista», mientras <b>el 31(8) es el apartado de exclusiones</b> "
 "de la designación. <b>El documento cita bien y la página cita mal.</b>",
 "<b>Porque la racha se acabó y conviene medirla:</b> la lista llevaba <b>393 días</b> sin tocarse desde el 18 "
 "de noviembre de 2025, y este boletín la venía contando semana a semana. "
 "<b>Qué significa para una entidad financiera:</b> que los 19 siguen bajo vigilancia conjunta con interacción a "
 "lo largo de 2027, y que las dos sustituciones obligan a revisar en qué entidad jurídica del grupo está firmado "
 "el contrato. "
 "<b>Por qué eso no es un trámite:</b> el registro de información del artículo 28 identifica al proveedor por "
 "entidad jurídica, de modo que una sustitución intragrupo <b>cambia el dato que hay que remitir</b> aunque no "
 "cambie el servicio. "
 "<b>Y el consejo práctico sobre la cita:</b> si va a citar el artículo en un informe, cite el 31(9) y no el "
 "31(8), porque el 31(8) dice lo contrario de lo que se quiere decir.",
 'La nota conjunta: <a href="https://www.eba.europa.eu/publications-and-media/press-releases/eba-eiopa-and-esma-designate-19-ict-third-party-providers-critical-based-their-2026-dora-designation" @L>EBA, EIOPA and ESMA designate 19 ICT third-party providers as critical</a>, 16 de diciembre de 2026. '
 'Y la lista oficial: <a href="https://www.eba.europa.eu/sites/default/files/2026-12/06450422-44da-4ea2-893a-2326c9797c89/List%20of%20CTPPs.pdf" @L>List of CTPPs</a>, una página.',
 "<b>Precisión de cita que conviene respetar.</b> En el párrafo de la sustitución la nota escribe el nombre del "
 "grupo de centros de datos <b>sin su forma societaria</b>, que solo aparece en la lista. Si se entrecomilla la "
 "sustitución, se respeta esa forma."),

("fin", "Banco de España y Banco de Portugal · IBERQ · Criptografía poscuántica", False,
 "Los dos bancos centrales lanzan un <b>portal común de recursos</b> para la migración poscuántica del sector "
 "financiero ibérico, primer resultado tangible de un memorando firmado en octubre",
 "<b>Qué se publicó:</b> el <b>16 de diciembre de 2026</b>, la nota presbe2026-119, que presenta el portal "
 "QReadyFinance como primer resultado del programa ibérico de resiliencia cuántica. "
 "<b>De dónde viene:</b> «IBERQ se enmarca en el memorándum de entendimiento suscrito por ambos bancos centrales "
 "el pasado mes de octubre». "
 "<b>Cómo se estructura, en tres capas:</b> intercambio de información y metodologías comunes, que es la capa de "
 "la que sale el portal; análisis de dependencias compartidas y prioridades de migración; y pruebas, "
 "evaluaciones de interoperabilidad y tecnologías emergentes. "
 "<b>Qué no es:</b> no impone ninguna obligación. Es un recurso voluntario, y el propio texto pide implicación "
 "del sector mediante grupos de trabajo específicos.",
 "<b>Porque la segunda capa es la que va a doler, y conviene verla venir:</b> «análisis de dependencias "
 "compartidas» significa que dos bancos centrales se proponen mirar <b>de qué proveedores criptográficos "
 "dependen a la vez todas las entidades de dos países</b>. "
 "<b>Dónde encaja eso:</b> justo en el vocabulario de concentración y sustituibilidad que DORA ya usa para "
 "proveedores de tecnología. "
 "<b>Y por qué la semana tiene sentido leída entera:</b> en siete días el Centro Criptológico ha creado un sello "
 "poscuántico en el Esquema Nacional, el Ministerio ha abierto audiencia sobre el reglamento europeo del "
 "ecosistema cuántico, y los dos bancos centrales ibéricos han montado el portal sectorial. "
 "<b>Qué hacer si es entidad financiera:</b> el inventario criptográfico deja de ser un proyecto técnico y pasa "
 "a ser el dato que su supervisor le va a pedir, porque ya ha dicho que va a mirar dependencias compartidas.",
 'La <a href="https://www.bde.es/f/webbe/GAP/Secciones/SalaPrensa/NotasInformativas/26/presbe2026-119.pdf" @L>nota de prensa presbe2026-119 del Banco de España, 16 de diciembre de 2026</a>, y el portal '
 '<a href="https://qreadyfinance.org/" @L>QReadyFinance</a>, disponible en español e inglés.',
 ""),

("fin", "Autoridades europeas · Producción de la ventana · Deslinde", False,
 "Las tres autoridades europeas publicaron quince piezas en la semana y <b>solo una es de ciberseguridad</b>, la "
 "designación de proveedores críticos; el resto se publica para dejar el deslinde hecho",
 "<b>Autoridad Bancaria Europea, ocho notas:</b> la designación conjunta, el paquete final de simplificación de "
 "información supervisora con una <b>reducción neta del 53 por ciento</b> de puntos de datos, mapeos de "
 "calificaciones, remuneraciones, factores ambientales y sociales en riesgo de crédito, cooperación entre "
 "autoridades, una consulta sobre normas técnicas y validación de márgenes. "
 "<b>Autoridad de Valores y Mercados, siete:</b> la designación conjunta, una consulta sobre gestión de "
 "incumplimientos de participantes en depositarios centrales, preguntas y respuestas que <b>no incluyen ninguna "
 "de DORA</b>, un memorando de entendimiento, supervisión basada en riesgo, una autorización y un aviso a "
 "inversores. "
 "<b>Autoridad de Seguros y Pensiones, dos:</b> la designación conjunta y una recomendación a un supervisor "
 "nacional de pensiones. "
 "<b>Banco Central Europeo:</b> estadísticas supervisoras del tercer trimestre y la prórroga hasta el 31 de "
 "diciembre de 2027 del régimen transitorio de calificaciones con apoyo público implícito. <b>Ninguna de las dos "
 "es de ciberseguridad.</b>",
 "<b>Porque el deslinde es lo que evita que un cliente confunda resiliencia operativa con ciberseguridad.</b> "
 "<b>El caso más claro de la semana:</b> la consulta sobre gestión de incumplimientos de participantes en "
 "depositarios centrales es resiliencia operativa de infraestructura de poscontratación, <b>no seguridad de "
 "TIC</b>, aunque el vocabulario se parezca. "
 "<b>Lo que sí es accionable del resto:</b> el paquete de simplificación de información, porque una reducción "
 "del 53 por ciento de puntos de datos cambia procesos de remisión que hoy están automatizados, con plazo de "
 "retroalimentación hasta el 1 de febrero de 2027. "
 "<b>Y lo que no se ha movido, con la fuente respondiendo:</b> cero actos delegados o de ejecución nuevos de "
 "DORA, cero publicaciones de marco o estadísticas de pruebas de penetración basadas en amenazas, y cero "
 "novedades sobre los planes frente a amenazas habilitadas por IA que las entidades significativas entregaron a "
 "finales de octubre.",
 '<a href="https://www.eba.europa.eu/publications-and-media/press-releases" @L>Notas de prensa de la Autoridad Bancaria Europea</a> y '
 '<a href="https://www.esma.europa.eu/press-news/esma-news" @L>novedades de la Autoridad Europea de Valores y Mercados</a>, las dos barridas en la ventana.',
 "<b>Dos trampas de fuente medidas esta semana y que conviene fichar.</b> "
 "<b>La primera, de menú:</b> en las páginas del Banco Central Europeo el menú lateral inyecta fechas recientes "
 "de otras secciones, de modo que <b>una fecha tomada del menú no es la fecha de la publicación</b>. Las "
 "apariciones de resiliencia cibernética y de pruebas basadas en amenazas en esas páginas eran navegación, no "
 "contenido. "
 "<b>La segunda, de índice:</b> el índice sin su sufijo de inclusión devuelve el armazón sin resultados, que es "
 "un <b>falso cero</b> perfecto. "
 "<b>Y una laguna declarada:</b> la Dirección General de Seguros no se ha podido alcanzar en cuatro intentos, "
 "con la conexión cerrada a mitad de intercambio y un código 503 por vía no cifrada. <b>No se afirma que no "
 "publicara nada.</b>"),
]

ITEMS += [

("std", "ISO/IEC 42119-7 y 42119-8 · Ensayo y evaluación de IA", True,
 "La norma que dirá <b>cómo se documenta un ejercicio de equipo rojo sobre inteligencia artificial</b> entró en "
 "consulta de comité el 14 de diciembre, y tres días después entró la de medición por indicaciones",
 "<b>Qué se movió y cuándo, con la fecha del ciclo de vida de cada ficha:</b> la <b>ISO/IEC CD TS 42119-7</b>, "
 "«Artificial intelligence, Testing and evaluation, Part 7: Red teaming», registró borrador de comité el 11 de "
 "diciembre y <b>abrió consulta el 14</b>. "
 "<b>Y no viene sola:</b> la <b>42119-8</b>, de medición por indicaciones de texto a texto sobre modelos y "
 "sistemas de IA, registró borrador el 16 y abrió consulta el 17. "
 "<b>Qué clase de documento es, para no venderlo de más:</b> es una <b>especificación técnica</b>, no una norma "
 "certificable, y está en comité, de modo que <b>no hay texto público</b>. "
 "<b>Dónde encaja:</b> la serie ya tiene publicadas la parte 2, de visión general del ensayo de sistemas de IA, "
 "y la parte 3, de verificación y validación, esta última en etapa de publicación desde el 2 de diciembre.",
 "<b>Porque es la primera vez que la serie de ensayo y evaluación de IA mueve dos partes nuevas en la misma "
 "semana</b>, y porque el equipo rojo sobre IA es hoy una obligación sin método. "
 "<b>Quién tiene esa obligación ya:</b> los proveedores de modelos de uso general con riesgo sistémico, por el "
 "artículo 55 del Reglamento de IA y por el código de buenas prácticas. "
 "<b>Cuál es el problema práctico de hoy:</b> que la obligación existe y <b>no hay norma que diga qué cuenta "
 "como ejercicio suficiente ni cómo se documenta</b>, de modo que cada proveedor lo justifica a su manera. "
 "<b>Qué hacer mientras tanto, que es lo accionable:</b> documentar los ejercicios con la estructura que la "
 "serie ya tiene publicada en sus partes 2 y 3, porque es la que previsiblemente heredará la parte 7. "
 "<b>Y para quien venda servicios de equipo rojo:</b> conviene seguir la consulta, porque cuando haya "
 "especificación los pliegos la citarán.",
 '<a href="https://committee.iso.org/standard/91240.html" @L>ISO/IEC CD TS 42119-7, Artificial intelligence, Testing and evaluation, Part 7: Red teaming</a>, etapa 30.20 desde el 14 de diciembre de 2026, y '
 '<a href="https://committee.iso.org/standard/91609.html" @L>ISO/IEC CD TS 42119-8</a>, etapa 30.20 desde el 17 de diciembre.',
 "<b>Precisión sobre lo que este boletín publicó hace siete días.</b> La edición 017 dijo que «arranca la norma "
 "que dirá cómo se documenta un ejercicio de equipo rojo sobre IA». "
 "<b>Lo que arrancó entonces fue el registro del borrador, el 11 de diciembre; la consulta es de esta "
 "ventana</b>, el 14. Son dos etapas distintas del mismo documento, y ahora están las dos fechadas."),

("std", "ISO/IEC 27091 · Privacidad en inteligencia artificial", False,
 "La norma puente entre protección de datos e inteligencia artificial <b>cierra votación y pasa a publicación el "
 "mismo día</b>, lo que la sitúa a semanas de estar disponible",
 "<b>Qué se movió:</b> la <b>ISO/IEC 27091</b>, «Cybersecurity and Privacy, Artificial Intelligence, Privacy "
 "protection», registró cierre de votación con prueba devuelta por secretaría y entró en etapa de publicación, "
 "<b>las dos el 15 de diciembre de 2026</b>. "
 "<b>Qué significa esa etapa:</b> que el texto está cerrado y en producción editorial, de modo que la "
 "publicación es cuestión de semanas y no de revisiones. "
 "<b>Dónde se sitúa en el mapa de normas:</b> entre el Reglamento General de Protección de Datos y la familia "
 "de gestión de información de privacidad, aplicada a sistemas de inteligencia artificial.",
 "<b>Porque es la pieza que faltaba para responder a la pregunta que ya hacen los clientes:</b> cómo se "
 "demuestra que un sistema de IA que trata datos personales cumple, sin inventarse el marco. "
 "<b>Por qué es oportuna justo ahora en España:</b> la propia autoridad de protección de datos ha dicho esta "
 "semana, por boca de su presidente, que «la normativa de protección de datos constituye el marco jurídico "
 "central aplicable a los sistemas de IA que tratan información personal». "
 "<b>Qué anticipa eso:</b> que la inspección española de IA va a llegar por la vía de protección de datos antes "
 "que por la del Reglamento de IA, sobre todo mientras España no pueda imponer las multas de ese reglamento. "
 "<b>Qué hacer ahora:</b> si tiene un sistema de gestión de privacidad certificado, prepare el encaje, porque "
 "esta norma es por donde va a pasar la ampliación de alcance a IA.",
 '<a href="https://committee.iso.org/standard/56582.html" @L>ISO/IEC 27091, Cybersecurity and Privacy, Artificial Intelligence, Privacy protection</a>, etapa 60.00 desde el 15 de diciembre de 2026.',
 ""),

("std", "ISO/IEC · Cifrado homomórfico, cuántica y medición de datos personales", False,
 "Otras cinco normas movieron etapa en la ventana, y dos de ellas tocan directamente la agenda poscuántica y la "
 "de anonimización",
 "<b>Publicada el 14 de diciembre:</b> la <b>ISO/IEC 28033-4:2026</b>, cuarta parte de cifrado totalmente "
 "homomórfico, sobre mecanismos aritméticos basados en evaluación de tablas de consulta. "
 "<b>A publicación el 17 de diciembre:</b> el informe técnico <b>ISO/IEC TR 25544</b>, sobre el efecto de medios "
 "de transmisión específicos en la evaluación de seguridad de la distribución cuántica de claves. "
 "<b>Texto final recibido el 18 de diciembre:</b> la <b>ISO/IEC FDIS 10267</b>, «Methods to quantify the amount "
 "of personal information in a dataset». "
 "<b>Y dos más en comité:</b> la 25880, sobre implantación organizativa de equipos de persona y máquina, inició "
 "estudio de borrador el 17; y la 27115-1, de arquitectura de seguridad de sistemas de sistemas, <b>volvió al "
 "grupo de trabajo y reabrió consulta</b> el 16 y el 17, en segunda vuelta.",
 "<b>Porque la de medición de información personal es la que más lejos llega, y casi nadie la está mirando.</b> "
 "<b>Qué resuelve:</b> pone método a «cuánta información personal hay en este conjunto de datos», que es la "
 "pregunta sobre la que se decide si algo está anonimizado o solo seudonimizado. "
 "<b>Por qué eso vale dinero:</b> porque de esa distinción depende que un tratamiento esté dentro o fuera del "
 "Reglamento General de Protección de Datos. "
 "<b>Y la de cifrado homomórfico tiene un uso concreto en banca y sanidad:</b> permite calcular sobre datos "
 "cifrados sin descifrarlos, que es la vía para compartir datos sin compartirlos. "
 "<b>Lo que hay que saber de la segunda vuelta de la 27115-1:</b> un borrador devuelto al grupo de trabajo "
 "significa que la arquitectura de seguridad de sistemas de sistemas sigue sin consenso, y es justo el marco que "
 "haría falta para entornos industriales conectados.",
 '<a href="https://committee.iso.org/standard/87641.html" @L>ISO/IEC 28033-4:2026</a>, publicada el 14 de diciembre; '
 '<a href="https://committee.iso.org/standard/90711.html" @L>ISO/IEC TR 25544</a>, etapa 60.00 el 17 de diciembre; y '
 '<a href="https://committee.iso.org/standard/89607.html" @L>ISO/IEC FDIS 10267</a>, etapa 50.00 el 18 de diciembre.',
 "<b>Ruta nueva verificada, y resuelve un hueco del catálogo que venía de lejos.</b> Además de la ficha por "
 "número, funciona el <b>atajo por referencia</b> de la norma, siguiendo la redirección y con cabeceras de "
 "navegador. "
 "<b>Por qué hacía falta:</b> el catálogo por comité <b>omite tres normas de gestión de IA</b> de la lista de su "
 "propio subcomité, incluida la certificable, y solo se recuperan por ese atajo. "
 "<b>Y el aviso que lo acompaña:</b> si el catálogo omite tres, puede omitir más, de modo que un cero sobre "
 "movimiento de etapa obtenido solo del catálogo por comité <b>no es concluyente</b>."),

("std", "Reglamento de IA · Normas armonizadas · Cero en el Diario Oficial", False,
 "Ninguna norma armonizada del Reglamento de IA ha llegado todavía al Diario Oficial, y la propia organización "
 "europea de normalización lo dice en futuro",
 "<b>Qué se ha barrido:</b> los cinco números de la serie L de la ventana, acto por acto. <b>El 19 de diciembre "
 "no hubo número.</b> "
 "<b>Qué normas armonizadas sí se tocaron, y ninguna es de IA:</b> juguetes el 14 de diciembre, embarcaciones de "
 "recreo el 15, <b>equipos radioeléctricos el 17</b> mediante la Decisión de Ejecución (UE) 2026/2770, y una "
 "corrección de errores sobre normas ferroviarias el 18. "
 "<b>Qué dice la organización europea de normalización sobre las suyas de IA:</b> «Once published in the "
 "Official Journal of the European Union, these standards will provide companies with a legal presumption of "
 "conformity». <b>En futuro, es decir, sin publicar.</b> "
 "<b>Y la respuesta directa a la pregunta de si alguna norma de máquinas se ha convertido en puente con el "
 "marcado CE:</b> no. El puente entre máquinas e IA está en el <b>Reglamento (UE) 2026/1744</b>, el Omnibus "
 "digital de IA de 8 de julio de 2026, que modifica a la vez el Reglamento de IA, el de aviación y <b>el "
 "Reglamento de Máquinas</b>.",
 "<b>Porque sin normas armonizadas publicadas no hay presunción de conformidad, y sin presunción de conformidad "
 "cada fabricante demuestra el cumplimiento a su manera.</b> "
 "<b>Qué significa para quien vende producto con IA:</b> que a día de hoy no puede apoyarse en una norma para "
 "justificar conformidad con el Reglamento de IA, y tiene que construir el expediente técnico desde los "
 "requisitos. "
 "<b>Dónde está el trabajo real, y es la buena noticia:</b> el comité técnico europeo declara más de 300 "
 "expertos de más de veinte países y cinco grupos de trabajo, uno de ellos específico de <b>ciberseguridad para "
 "sistemas de IA</b>. "
 "<b>Y el dato que conviene tener a mano para el 2 de diciembre de 2027:</b> esa es la fecha en que se aplican "
 "las obligaciones de alto riesgo del anexo III, de modo que el margen para que lleguen normas armonizadas se "
 "está estrechando.",
 'La <a href="http://data.europa.eu/eli/dec_impl/2026/2770/oj" @L>Decisión de Ejecución (UE) 2026/2770, de 16 de diciembre de 2026</a>, sobre normas armonizadas de equipos radioeléctricos, que es el acto de normalización de la ventana. '
 'Y el <a href="https://publications.europa.eu/resource/celex/32026R1744" @L>Reglamento (UE) 2026/1744, Omnibus digital sobre IA</a>, que modifica tres reglamentos y no solo el de IA.',
 "<b>Laguna declarada, y lleva dos meses abierta.</b> El programa de trabajo y las normas publicadas del comité "
 "técnico europeo de IA <b>no se han podido alcanzar</b>: la ficha general del comité carga, pero sus dos "
 "pestañas de programa y de normas publicadas devuelven error de servidor con un cuerpo de 75 bytes, con la "
 "sesión extraída de la propia página y en tres intentos. "
 "<b>Es el mismo fallo registrado en la edición 010</b>, de modo que la etapa de cada entregable del comité "
 "lleva dos meses sin poder reverificarse. <b>No es ausencia de entregables: es fuente inalcanzable.</b> "
 "<b>Y el estado del mandato de normalización tampoco:</b> la plataforma que lo publica sirve solo el armazón de "
 "su aplicación, probadas tres rutas de interfaz."),
]

ITEMS += [

("ai", "Reglamento de IA · Grupo científico · Automejora recursiva", True,
 "El grupo científico del Reglamento de IA pide por escrito <b>herramientas para limitar y, si hace falta, "
 "pausar</b> el crecimiento de capacidades de los modelos de frontera, y visibilidad regulatoria de los "
 "despliegues internos",
 "<b>Qué se publicó y cuándo:</b> el dictamen del grupo científico de expertos independientes sobre "
 "automatización de la investigación y desarrollo en IA y automejora recursiva, publicado el <b>17 de "
 "diciembre</b> con <b>fecha de 16 de diciembre en la portada</b> del documento y adoptado por procedimiento "
 "escrito el 22 de noviembre. "
 "<b>De dónde sale su competencia:</b> es el grupo establecido por el Reglamento de Ejecución (UE) 2025/454 en "
 "aplicación del artículo 68.1 del Reglamento de IA. "
 "<b>Qué dice sobre plazos, que es lo que lo hace noticia:</b> que «algunos sostienen que lograr la automejora "
 "recursiva en 2027 o 2028 es plausible» y que «la viabilidad de la automejora recursiva no puede descartarse en "
 "el escenario de continuidad». "
 "<b>Y lo que dice sobre el estado del arte en seguridad:</b> que las técnicas de alineamiento «no van camino de "
 "ser fiables». "
 "<b>Sus cuatro recomendaciones:</b> herramientas y disparadores para limitar y si hace falta pausar el "
 "crecimiento de capacidades, con verificación por terceros de confianza; protocolos de deliberación y "
 "aprobación multietapa con órganos de supervisión que incluyan partes externas; <b>visibilidad para los "
 "reguladores</b> mediante notificación de despliegues internos significativos e indicadores periódicos; y "
 "priorización del trabajo de alineamiento con defensa en profundidad.",
 "<b>Porque es el primer pronunciamiento del órgano del artículo 68 sobre pérdida de control</b>, y marca el "
 "terreno de lo que la Oficina Europea de IA puede pedir sin cambiar una coma del Reglamento. "
 "<b>La cautela que el propio documento impone y que hay que reproducir:</b> «no constituye una alerta "
 "cualificada en el sentido del artículo 90 del Reglamento de IA». <b>No obliga a la Comisión a nada.</b> "
 "<b>Por qué aun así importa en una conversación de gobierno:</b> porque la recomendación de notificar "
 "despliegues internos significativos y de informar de la cuota de cómputo dedicada a inferencia interna y a "
 "investigación de seguridad <b>es un requisito de transparencia operativa</b>, no una reflexión. "
 "<b>Qué hacer con esto si despliega modelos de terceros:</b> es el argumento para pedir a su proveedor qué "
 "evaluaciones hace antes de subir capacidades y qué disparadores tiene para parar. "
 "<b>Y un dato de composición útil para España:</b> tres de los miembros del grupo son españoles.",
 'El dictamen y su contexto: <a href="https://digital-strategy.ec.europa.eu/en/library/eu-ai-scientific-panel-publishes-opinion-ai-rd-automation-and-recursive-self-improvement" @L>EU AI Scientific Panel publishes opinion on AI R&amp;D Automation and Recursive Self-Improvement</a>, publicado el 17 de diciembre de 2026, documento de doce páginas fechado el 16.',
 "<b>Dos fechas distintas y las dos son ciertas, que es el caso en que hay que dar las dos.</b> La página "
 "declara publicación el 17 de diciembre y la portada del documento declara el 16, y además el propio descargo "
 "dice que se adoptó por procedimiento escrito el <b>22 de noviembre</b> y que «tiene en cuenta información "
 "públicamente disponible a 17 de noviembre de 2026». "
 "<b>Vale la del cuerpo para fechar el documento</b>, y las otras dos se publican porque explican por qué su "
 "contenido parece ir un mes por detrás."),

("ai", "Comité Europeo de Protección de Datos · Cuatro dictámenes · Uno sobre España", False,
 "El comité adopta cuatro dictámenes el 15 de diciembre, y <b>uno de ellos corrige a la autoridad española</b> "
 "los requisitos de acreditación de un organismo de certificación",
 "<b>Qué se adoptó y cuándo:</b> cuatro dictámenes, los cuatro con «Adopted on 15 December 2026» en su cuerpo, "
 "numerados del 36 al 39 de 2026. "
 "<b>El que afecta a España, el 36/2026:</b> sobre el proyecto de decisión de la autoridad española de "
 "aprobación de los requisitos de acreditación de un organismo de certificación, por el artículo 43.3 del "
 "Reglamento General de Protección de Datos. "
 "<b>Qué concluye:</b> no se opone, pero exige una lista de enmiendas a la autoridad española, entre ellas "
 "independencia y ausencia de conflicto de interés del personal, <b>reconocimiento de universidades del Espacio "
 "Económico Europeo y no solo de la Unión</b>, inclusión de protocolos y garantías del objeto de evaluación, y "
 "un plazo de <b>30 días naturales</b> para informar por escrito de una solicitud de terminación. "
 "<b>El de más alcance doctrinal, el 38/2026:</b> sobre el ámbito del artículo 10, a petición de la autoridad "
 "sueca, concluye que «el artículo 10 del RGPD se aplica únicamente al tratamiento de información relativa a una "
 "persona que verse sobre procedimientos penales». "
 "<b>Y añade el contrapeso:</b> que la competencia para determinar si una conducta puede ser delictiva "
 "«corresponde a las autoridades competentes, no a los responsables o encargados».",
 "<b>Porque el dictamen sobre el artículo 10 resuelve una duda que aparece en cualquier proyecto de "
 "cumplimiento o de investigación de fraude interno.</b> "
 "<b>Qué significa en la práctica:</b> que no todo dato que sugiera una conducta reprochable es «dato de "
 "infracciones penales» del artículo 10, y que un responsable <b>no puede calificar por su cuenta</b> una "
 "conducta como delictiva. "
 "<b>Pero el comité cierra la puerta al alivio fácil:</b> esos datos «pueden seguir entrañando altos riesgos "
 "para los interesados» y siguen exigiendo demostrar el resto de requisitos del Reglamento. "
 "<b>Y el 36/2026 importa a quien venda o compre certificación en España:</b> fija requisitos de independencia "
 "del personal evaluador y obliga a que la titulación admitida sea del Espacio Económico Europeo, que es un "
 "detalle con efecto directo en la contratación de auditores.",
 '<a href="https://www.edpb.europa.eu/our-work-tools/our-documents_en" @L>Registro de documentos del Comité Europeo de Protección de Datos</a>, con los dictámenes 36, 37, 38 y 39 de 2026, los cuatro adoptados el 15 de diciembre de 2026.',
 "<b>Desfase de fecha declarado, y vale la del documento.</b> Los cuatro dictámenes dicen «Adopted on 15 "
 "December 2026» y el registro los fecha el 15, pero <b>la nota de prensa está fechada el 16</b> y abre con "
 "«Brussels, 16 December». <b>La fecha buena es el 15</b>, por la regla de siempre. "
 "<b>Y un hueco de numeración que se anota sin interpretarlo:</b> en el registro <b>falta el 35/2026</b>. Están "
 "el 36, el 37, el 38 y el 39. No se deduce nada de esa ausencia."),

("ai", "AESIA · Expediente 121/000096 · Caducado", False,
 "La ley orgánica que daba competencias formales a la agencia española de supervisión de la IA <b>sigue "
 "caducada</b>, y por tanto ninguna autoridad española puede imponer las multas del Reglamento de IA",
 "<b>Qué no ha cambiado, y se reverifica cada semana porque es la pregunta más repetida:</b> el expediente "
 "121/000096, Proyecto de Ley Orgánica para el buen uso y la gobernanza de la inteligencia artificial, figura en "
 "la ficha oficial con «Resultado tramitación: Caducado». "
 "<b>Las fechas exactas:</b> enmiendas desde el 12 de junio hasta el 6 de octubre de 2026, y «Concluido "
 "(Caducado)» desde el <b>6 de octubre de 2026</b>, con la caducidad publicada en el boletín de las Cortes del 4 "
 "de noviembre. "
 "<b>Qué se cayó con él:</b> el régimen que habilitaba a imponer las sanciones de los artículos 99 y siguientes "
 "del Reglamento de IA. "
 "<b>Y la agencia, sin novedad propia:</b> su última publicación es del 3 de diciembre de 2026, anterior a la "
 "ventana. <b>Cero publicaciones, nombramientos o competencias nuevas</b> entre el 14 y el 20.",
 "<b>Porque es el hueco más incómodo de explicar a un cliente, y no se arregla solo.</b> "
 "<b>Qué significa hoy:</b> que el Reglamento de IA es directamente aplicable, que sus prohibiciones del "
 "artículo 5 obligan, y que <b>en España no hay quien ponga la multa</b>. "
 "<b>Por qué no se arregla por la vía rápida:</b> el artículo 86.1 de la Constitución impide regular por real "
 "decreto-ley lo que afecta a derechos fundamentales, de modo que <b>un decreto-ley no puede resucitar una ley "
 "orgánica</b>. "
 "<b>Qué cambia el 23 de diciembre:</b> que con las Cortes constituidas vuelve a existir la vía, pero el "
 "expediente está caducado y tendría que presentarse de nuevo desde el principio. "
 "<b>Y qué significa eso en la práctica para un desplegador español:</b> que el riesgo sancionador llega antes "
 "por protección de datos que por el Reglamento de IA, que es exactamente lo que la autoridad española lleva "
 "toda la semana diciendo.",
 '<a href="https://www.congreso.es/public_oficiales/L15/CONG/BOCG/D/BOCG-15-D-610.PDF" @L>Boletín Oficial de las Cortes Generales, Congreso, Serie D, número 610, de 4 de noviembre de 2026</a>, donde se publica la caducidad del expediente 121/000096.',
 ""),

("ai", "Agencia Española de Protección de Datos · Doctrina y cooperación", False,
 "La autoridad española afirma que la normativa de protección de datos es <b>el marco jurídico central</b> "
 "aplicable a los sistemas de IA, y publica un informe jurídico que exige evaluación de impacto a una captura "
 "masiva de publicaciones",
 "<b>Qué se publicó el 17 de diciembre:</b> la red iberoamericana de autoridades pasa a llamarse <b>red de "
 "protección de datos e inteligencia artificial</b>, con un grupo de trabajo nuevo sobre experimentación "
 "regulatoria y espacios controlados de pruebas que <b>colidera España con Brasil</b>. "
 "<b>La frase del presidente de la autoridad española, que es la que fija doctrina:</b> «No siempre se tiene "
 "suficientemente presente que la normativa de protección de datos constituye el marco jurídico central "
 "aplicable a los sistemas de IA que tratan información personal». "
 "<b>Qué se publicó el 18 de diciembre:</b> el informe jurídico 0051/2026, preceptivo, sobre el proyecto de real "
 "decreto de depósito legal de las publicaciones. "
 "<b>Qué dice sobre seguridad:</b> que «no es necesario que el Proyecto reproduzca exhaustivamente las "
 "obligaciones directamente aplicables de los artículos 25 y 32 del RGPD ni que imponga soluciones tecnológicas "
 "rígidas», y que los responsables deberán «aplicar el Esquema Nacional de Seguridad cuando resulte procedente». "
 "<b>Y qué dice sobre evaluación de impacto:</b> que la aprobación «no determina por sí sola la obligación de "
 "realizar una nueva evaluación», pero que la captura automatizada de un número elevado de recursos, la "
 "conservación prolongada y la posible presencia de categorías especiales <b>exigen una valoración expresa</b> "
 "conforme al artículo 35.",
 "<b>Porque la frase sobre el marco jurídico central es una declaración de competencia, no una opinión.</b> "
 "<b>Qué anticipa:</b> el criterio con el que la autoridad española va a inspeccionar despliegues de IA, al "
 "margen de que el Reglamento de IA no tenga aquí autoridad sancionadora. "
 "<b>Y el informe jurídico es más útil de lo que parece por su título:</b> da la posición oficial sobre qué "
 "tiene que decir una norma reglamentaria y qué no, cuando las obligaciones de seguridad ya son directamente "
 "aplicables. "
 "<b>El criterio que se puede reutilizar:</b> no hace falta copiar los artículos 25 y 32 en un reglamento, pero "
 "sí hace falta que el tratamiento masivo venga con su valoración expresa del artículo 35 y, si queda alto "
 "riesgo residual, con consulta previa del 36. "
 "<b>Y una exigencia de rango que conviene conocer:</b> el informe pide cobertura con rango de ley para la "
 "comunicación obligatoria de nombres de dominio cuando identifiquen a personas físicas.",
 'El <a href="https://www.aepd.es/documento/2026-0051.pdf" @L>informe jurídico 0051/2026 de la AEPD</a>, catorce páginas, y la nota sobre la nueva denominación de la red iberoamericana: '
 '<a href="https://www.aepd.es/prensa-y-comunicacion/notas-de-prensa/ripd-incorpora-inteligencia-artificial-a-su-denominacion-y-abre-nueva-etapa-cooperacion-internacional" @L>la RIPD incorpora la inteligencia artificial a su denominación</a>, 17 de diciembre de 2026.',
 "<b>Cero comprobado en el Comité Europeo de Protección de Datos, y por fin sin la trampa de siempre.</b> Su "
 "página de consultas públicas declara ahora literalmente «There is currently no consultation open for "
 "feedback», de modo que <b>el cero es del propio sitio y no una deducción</b> de un listado mal ordenado. "
 "<b>Queda resuelta la trampa que costó dos ediciones:</b> el listado no ordenaba por fecha ni ponía las "
 "abiertas primero, y había que ir a las fichas individuales para no concluir en falso."),
]

ITEMS += [

("thr", "Declaración conjunta · Marcos ofensivos con IA · Tres firmantes", True,
 "La agencia europea de ciberseguridad, la red de equipos de respuesta y la oficina europea de policía firman "
 "que los <b>marcos ofensivos agénticos con IA ya se han usado en la Unión</b> y que varios Estados han "
 "respondido a incidentes asociados",
 "<b>Qué se publicó y cuándo:</b> el <b>18 de diciembre de 2026</b>, una declaración conjunta sobre el aumento "
 "del nivel de actividad de ciberamenaza en la Unión, firmada por tres: la agencia, la red de equipos de "
 "respuesta de los Estados miembros con el equipo de las instituciones europeas, y la oficina europea de "
 "policía. "
 "<b>La frase que lo hace noticia, literal:</b> «AI Agentic Offensive Frameworks have already been used in the "
 "EU, with several EU Member States responding to associated incidents». "
 "<b>Qué ha cambiado en el modo de uso, con sus palabras:</b> «el uso de la IA ha pasado de la IA principalmente "
 "como asesor, ayudando con la investigación, la generación de código y la creación de contenido, a la IA "
 "actuando cada vez más como <b>operador</b>, ejecutando tareas de varios pasos dentro del ciclo de vida de un "
 "ataque con supervisión humana reducida». "
 "<b>Y el dato que más duele a un equipo de parcheo:</b> «la IA se ha usado para el descubrimiento de "
 "vulnerabilidades a escala, pero también para <b>generar exploits funcionales a partir de parches "
 "publicados</b>». "
 "<b>El ejemplo concreto que cita:</b> una campaña de brote que aprovecha una vulnerabilidad del marco .NET de "
 "Microsoft sobre su servidor web, CVE-2026-142748, con su identificador europeo EUVD-2026-149816. "
 "<b>Qué pide, y conviene no exagerarlo:</b> «aumentar la preparación, incluido el uso de marcos defensivos que "
 "aprovechen la IA». <b>No decreta ningún nivel de alerta ni impone medidas nuevas.</b>",
 "<b>Porque hasta esta semana lo de los marcos ofensivos con IA era una tesis de proveedor, y ahora lo firman "
 "tres instituciones europeas.</b> "
 "<b>Qué cambia en una conversación de consejo:</b> que ya no hay que discutir si pasa; hay que explicar qué se "
 "hace, y el documento es la cita. "
 "<b>Lo que de verdad reordena las prioridades técnicas:</b> si se generan exploits funcionales a partir del "
 "parche publicado, <b>la ventana entre parche y explotación se mide en días</b> y el calendario mensual de "
 "parcheo deja de ser suficiente para el perímetro. "
 "<b>Qué dicen los propios equipos de respuesta sobre su capacidad:</b> el presidente de la red subraya «la "
 "creciente presión operativa» sobre sus miembros y sobre los proveedores de servicios de gestión de "
 "vulnerabilidades y respuesta, y la red reconoce que esto será «un aumento sostenido de las demandas "
 "operativas» y no un repunte temporal. "
 "<b>Y el recordatorio normativo que pasa desapercibido y es el más accionable:</b> «desde el 11 de septiembre "
 "de 2026 los fabricantes de productos de hardware y software deben notificar incidentes graves y "
 "vulnerabilidades activamente explotadas a través de la plataforma única de notificación del Reglamento de "
 "Ciberresiliencia». "
 "<b>Qué hacer con eso esta semana:</b> si fabrica producto, compruebe que su procedimiento de notificación "
 "apunta a esa plataforma; si lo compra, pregúntele a su proveedor si ha notificado por ahí.",
 '<a href="https://www.enisa.europa.eu/news/joint-statement-on-the-increased-level-of-cyber-threat-activities-across-the-union" @L>Joint statement on the increased level of cyber threat activities across the Union</a>, 18 de diciembre de 2026. '
 'Remite al repositorio de avisos de los Estados miembros y a la advertencia técnica sobre defensa frente a '
 'amenazas potenciadas por IA, que está <b>en consulta pública hasta el 21 de enero de 2027</b>.',
 "<b>Precisión de sigla, para quien vaya a citarlo en un informe.</b> El propio documento usa dos nombres para "
 "lo mismo: define «AI-enabled offensive frameworks», con la sigla <b>AOF</b>, y en la frase que se cita escribe "
 "«AI Agentic Offensive Frameworks». <b>La cita es literal; si se usa la sigla, la que el documento define es "
 "AOF.</b> "
 "<b>Y un detalle de formato que evita citarlo de más:</b> es una entrada de noticias, no una nota de prensa, y "
 "sus dos únicos «deben» son recordatorios de obligaciones <b>ya vigentes</b>."),

("thr", "Catálogo de explotadas · 37 altas · Cinco discrepancias con el fabricante", True,
 "El catálogo estadounidense sumó <b>37 vulnerabilidades explotadas</b> en la ventana, y en cinco de ellas el "
 "fabricante <b>no declara explotación en ninguna parte</b>",
 "<b>El recuento, con la versión del catálogo:</b> 37 altas entre el 15 y el 18 de diciembre, dos el 15, "
 "veintidós el 16, tres el 17 y diez el 18, sobre un catálogo de 1.861 entradas. <b>Cero altas el 14, el 19 y el "
 "20.</b> "
 "<b>Un dato que contrasta con la semana pasada:</b> las 37 llevan el campo de uso en campaña de rescate en "
 "«desconocido». <b>Ninguna alta nueva con uso en ransomware declarado.</b> "
 "<b>La discrepancia más fuerte, la de un fabricante de copias de seguridad:</b> el catálogo da por explotadas "
 "dos vulnerabilidades suyas con plazo de tres días y cita un documento del fabricante cuya cabecera dice "
 "<b>publicado el 4 de agosto y modificado el 5</b>, sin tocarse en cuatro meses y medio, y que consigna el "
 "origen como reporte por programa de recompensas. "
 "<b>La segunda, la de un fabricante de virtualización:</b> alta el 15 de diciembre con plazo al 18, mientras su "
 "aviso declara fecha de emisión del 24 de noviembre, dice que las vulnerabilidades «fueron reportadas de forma "
 "privada» y <b>no ha sido revisado tras el alta</b>. "
 "<b>La tercera, y es un fabricante de copias en panel de hospedaje:</b> su propia interfaz declara severidad "
 "alta con <b>vector local</b> y sin un solo indicio de explotación. "
 "<b>Y la cuarta es de clase y de mes:</b> el catálogo titula una vulnerabilidad de un fabricante de software "
 "empresarial como verificación incorrecta de firma criptográfica, y el fabricante la titula como <b>falta de "
 "autenticación</b> en su proveedor de servicio de federación, con puntuación 10.0, y <b>no está en su boletín "
 "de diciembre sino en el de noviembre</b>.",
 "<b>Porque el catálogo ha dejado de ser un espejo del fabricante, y priorizar solo por él produce a la vez "
 "falsos plazos y falsos ceros.</b> "
 "<b>El caso que mejor lo enseña, y es el de un fabricante de comunicaciones unificadas:</b> de sus quince "
 "vulnerabilidades, el catálogo recoge las <b>ocho</b> cuya explotación el fabricante confirma, pero <b>deja "
 "fuera las cuatro críticas de mayor puntuación</b>, dos de 10.0, una de 9.8 y una de 9.1. "
 "<b>Qué significa eso para una lista de parcheo:</b> que quien priorice solo por catálogo deja sin tocar una "
 "ejecución remota sin autenticar de puntuación máxima. "
 "<b>Y el matiz inverso, que también cuenta:</b> en una de las ocho el catálogo omite la condición que el "
 "fabricante sí pone, conocimiento previo de un identificador de conferencia activa, que es lo que la hace "
 "difícil de explotar. "
 "<b>La quinta discrepancia es de Microsoft y es interna:</b> su propio documento dice que «a 16 de diciembre de "
 "2026 Microsoft tiene pruebas fiables de explotación» de una vulnerabilidad y, en el mismo documento, su índice "
 "de explotabilidad sigue diciendo <b>explotación no detectada y menos probable</b>, con severidad importante y "
 "no crítica. "
 "<b>Qué hacer con esto, que es lo accionable:</b> no sustituya la lectura del aviso del fabricante por el "
 "catálogo. Úselo como disparador y decida con el aviso.",
 'El catálogo completo, en su versión 2026.12.18: '
 '<a href="https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json" @L>Known Exploited Vulnerabilities Catalog</a>, 1.861 entradas.',
 "<b>Dos defectos internos del catálogo, anotados sin dramatizar.</b> Una de las 37 conserva la redacción de la "
 "directiva antigua en su campo de acción requerida mientras las otras 36 citan la vigente, y su descripción "
 "corta arranca con una comilla doble suelta. "
 "<b>Y una de las altas no se respalda con un aviso de seguridad</b>, sino con una entrada de blog de producto "
 "de noviembre de 2026."),

("thr", "Mitel MiCollab · Explotación confirmada · Plazo que vence hoy", True,
 "El fabricante confirma explotación activa de ocho vulnerabilidades en su plataforma de comunicaciones "
 "unificadas, y <b>el plazo del catálogo para esas ocho vence hoy</b>",
 "<b>Qué dice el fabricante, en su aviso MISA-2026-0015, revisión 3.0 de 17 de diciembre:</b> que «ha tenido "
 "conocimiento de que hay vulnerabilidades que afectan a MiCollab y a MiVoice Business Solution Virtual Instance "
 "que están siendo <b>explotadas activamente</b>». "
 "<b>Cuántas confirma nominalmente:</b> ocho, y dice de las demás que se identificaron en pruebas internas o por "
 "investigadores y que <b>no ha confirmado explotación activa</b> de ellas. "
 "<b>El aviso de encadenamiento, que es lo que lo hace peligroso:</b> «explotar estas vulnerabilidades juntas "
 "puede amplificar significativamente su impacto». "
 "<b>Las puntuaciones del conjunto:</b> dos de 10.0, una de 9.9, una de 9.8, una de 9.1 y una de 9.0, con la "
 "severidad global calificada de crítica. "
 "<b>La corrección:</b> MiCollab 10.3 HF1, versión 10.3.0.105 o posterior, y la instancia virtual en "
 "R2.1.0.9-6 o posterior. "
 "<b>Y la advertencia operativa, textual y poco habitual:</b> «este endurecimiento afecta al servicio de la "
 "funcionalidad de MiCollab. Los clientes deben evaluar el impacto operativo frente a su exposición al riesgo de "
 "ciberseguridad».",
 "<b>Porque es el plazo más corto de la edición y vence el día en que se publica esto.</b> "
 "<b>Qué significa el plazo, con precisión:</b> obliga a las agencias federales estadounidenses por su directiva "
 "operativa vinculante, <b>no a una empresa española</b>. "
 "<b>Por qué sirve igual:</b> es el reloj de referencia sobre una plataforma de comunicaciones unificadas "
 "expuesta a internet, y siete de las ocho llevan marcado el requisito de triaje forense. "
 "<b>El dato que convierte esto en decisión y no en tarea:</b> la medida de endurecimiento <b>degrada "
 "funcionalidad</b>, y el fabricante lo dice él mismo, de modo que no es un parche que se aplica y ya está. "
 "<b>Qué hay que llevar a quien decide:</b> una comparación entre el impacto en el servicio de telefonía y la "
 "exposición real del sistema a internet. "
 "<b>Y una cautela de alcance:</b> el material de endurecimiento está en una base de conocimiento <b>reservada a "
 "socios</b>, de modo que quien no tenga acceso tiene que pedirlo a su distribuidor autorizado.",
 'El aviso del fabricante, <a href="https://www.mitel.com/support/security-advisories" @L>MISA-2026-0015, con primera emisión de 2 de diciembre de 2026 y última actualización de 17 de diciembre, revisión 3.0</a>, con las quince vulnerabilidades y las ocho confirmadas como explotadas.',
 ""),

("thr", "Perímetro e identidad · Cisco, Fortinet, SonicWall y Red Hat", True,
 "Cuatro productos de acceso remoto e identidad concentran la explotación de la semana, y en uno de ellos el "
 "parche existía desde septiembre",
 "<b>La de puntuación máxima, en un cortafuegos:</b> CVE-2026-131524 en el servidor web de la red privada "
 "virtual de Cisco Secure Firewall, aviso de 16 de diciembre, <b>puntuación 10.0</b> y <b>sin soluciones de "
 "contorno</b>. El fabricante escribe que «en noviembre de 2026 su equipo de respuesta tuvo conocimiento de "
 "explotación activa de esta vulnerabilidad». "
 "<b>El dato que añade el equipo de respuesta sueco y que cambia la lectura:</b> que la actualización de "
 "seguridad se publicó ya <b>en septiembre</b> y que hay indicios de explotación desde al menos noviembre. "
 "<b>La de un cortafuegos de aplicación web:</b> CVE-2026-142383 en Fortinet FortiWeb, puntuación 9.8, con dos "
 "movimientos dentro de la ventana y la línea «2026-12-18: Adding Known exploited» en su propia cronología. "
 "Permite «eludir la autenticación y ejecutar cualquier petición como administrador», y el fabricante publica "
 "<b>cinco direcciones como indicadores de compromiso</b>. "
 "<b>La de un concentrador de acceso remoto:</b> CVE-2026-152654 en SonicWall SMA 1000, puntuación 9.8, "
 "elusión de autenticación en la interfaz de gestión; el fabricante habla de «intentos sospechosos de "
 "explotación» pero dice que la explotación en sistemas de clientes <b>sigue sin confirmarse</b>. "
 "<b>Y la de identidad federada:</b> CVE-2026-127227 en Keycloak, puntuación 9.6, que permite «comprometer por "
 "completo cuentas arbitrarias de reino, incluidos los usuarios administradores, sin necesidad de credenciales "
 "de la víctima ni interacción», en despliegues con intermediación de identidad externa configurada. <b>Sin "
 "mitigación disponible: solo parche.</b>",
 "<b>Porque las cuatro son la misma historia contada cuatro veces: elusión de autenticación en lo que da acceso "
 "al resto.</b> "
 "<b>Qué hacer esta semana, por orden:</b> cortafuegos con red privada virtual o acceso remoto publicados a "
 "internet, cortafuegos de aplicación web, concentradores de acceso remoto y, por último, servidores de "
 "identidad con federación externa. "
 "<b>El contorno disponible, cuando lo hay:</b> en el cortafuegos de aplicación web el propio fabricante indica "
 "deshabilitar el protocolo web en las interfaces expuestas a internet. "
 "<b>Y el dato que vale para una reunión de dirección:</b> en el caso del cortafuegos de puntuación máxima <b>el "
 "parche llevaba tres meses disponible</b> cuando empezó la explotación conocida. "
 "<b>Qué se deduce de eso:</b> el problema de ese caso no fue la ventana de parcheo del fabricante, fue la del "
 "cliente. "
 "<b>Y una ironía que conviene no pasar por alto, porque dice hacia dónde va esto:</b> el aviso del cortafuegos "
 "de aplicación web acredita el hallazgo a un modelo de inteligencia artificial de frontera, y el de otro "
 "fabricante de la semana a «análisis avanzado asistido por IA». <b>La misma tecnología que la declaración "
 "conjunta señala del lado atacante está firmando los hallazgos del lado defensor.</b>",
 'El aviso de Cisco <a href="https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-vpn-rce-r4rHZ4QV" @L>cisco-sa-asaftd-vpn-rce-r4rHZ4QV</a>, de 16 de diciembre de 2026; '
 'el de Fortinet <a href="https://fortiguard.fortinet.com/psirt/FG-IR-26-280" @L>FG-IR-26-280</a>, actualizado el 18; '
 'y el de SonicWall <a href="https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024" @L>SNWLID-2026-0024</a>, de 17 de diciembre.',
 "<b>Contradicción dentro del propio aviso de SonicWall, anotada para que nadie se quede en el párrafo "
 "equivocado.</b> Su bloque de soluciones de contorno termina diciendo «instale el firmware corregido una vez "
 "publicado», texto obsoleto, mientras el bloque de software corregido del mismo aviso <b>ya da la versión del "
 "parche</b>. "
 "<b>Y un deslinde de alcance que el fabricante sí hace bien:</b> no afecta a la línea SMA 100 ni al acceso "
 "remoto de sus cortafuegos, y la vulnerabilidad <b>no está en el catálogo de explotadas</b>."),

("thr", "Microsoft · Cuarta explotada del ciclo · Escalada no reconocida", False,
 "Una vulnerabilidad del servicio web de Windows pasa a explotada el 16 de diciembre, y un equipo de respuesta "
 "nacional documenta una <b>escalada a ejecución de código</b> que Microsoft no recoge",
 "<b>Qué cambió en la ventana:</b> la revisión 1.1 del 16 de diciembre de CVE-2026-145705, divulgación de "
 "información en el servicio web de Windows, añade el texto «a 16 de diciembre de 2026 Microsoft tiene pruebas "
 "fiables de explotación de esta vulnerabilidad». "
 "<b>Cuántas van en el ciclo de diciembre:</b> con esta son <b>cuatro</b> las vulnerabilidades de Microsoft con "
 "explotación declarada que se solapan, y la edición pasada contó tres. "
 "<b>La escalada que añade el equipo de respuesta neerlandés:</b> que «investigadores han demostrado que en "
 "circunstancias específicas pueden obtenerse claves criptográficas del fichero de configuración web, con las "
 "que a continuación se puede ejecutar código arbitrario en el servidor». "
 "<b>Lo que Microsoft mantiene:</b> la clasifica como divulgación de información y severidad importante, no "
 "crítica. "
 "<b>Y una ampliación de alcance que sí movió:</b> la revisión del 14 de diciembre de otra explotada del ciclo "
 "añade cinco versiones del entorno de desarrollo del fabricante a la tabla de actualizaciones, «porque estos "
 "productos también están afectados».",
 "<b>Porque la escalada cambia la prioridad y la clasificación del fabricante no la refleja.</b> "
 "<b>Qué significa en la práctica:</b> una vulnerabilidad catalogada como fuga de información en el perímetro "
 "web se convierte, en condiciones concretas, en ejecución de código en el servidor. "
 "<b>Qué hacer con eso:</b> si prioriza por severidad del fabricante, esta se le queda en la cola; si prioriza "
 "por exposición, es de las primeras. "
 "<b>La ampliación a puestos de desarrollo no es menor:</b> extiende una vulnerabilidad con explotación "
 "detectada desde el servidor hasta las estaciones de los desarrolladores. "
 "<b>Y el matiz tranquilizador sobre lo demás, que también hay que dar:</b> las nueve vulnerabilidades críticas "
 "de servicios en nube que Microsoft publicó el 17 de diciembre llevan todas <b>acción requerida del cliente: "
 "no</b>, con el texto «esta vulnerabilidad ya ha sido mitigada completamente por Microsoft». <b>Cero acción, "
 "aunque una puntúe 9.8.</b>",
 'El documento mensual de vulnerabilidades del fabricante, <a href="https://api.msrc.microsoft.com/cvrf/v3.0/cvrf/2026-Dec" @L>CVRF 2026-Dec</a>, con sus revisiones, y el aviso del equipo de respuesta neerlandés NCSC-2026-0550 en su versión 1.01 de 17 de diciembre.',
 "<b>Las otras veintiuna revisiones de la ventana no son novedad, y lo dice el propio fabricante.</b> Están "
 "marcadas como «cambio meramente informativo»: agradecimientos, preguntas frecuentes y correcciones de "
 "puntuación. "
 "<b>Se publica el recuento para que nadie confunda actividad con novedad</b>, que es el error que produce "
 "informes de parcheo inflados."),

("thr", "CERT-FR · Cambio de política de publicación", False,
 "El equipo francés de respuesta deja de publicar avisos salvo riesgo significativo, <b>suprime su boletín "
 "semanal</b> y anuncia que borrará de su sitio lo anterior a tres años",
 "<b>Qué anunció y cuándo:</b> el 17 de diciembre de 2026, un cambio de criterio editorial de sus "
 "publicaciones. "
 "<b>Qué pasa a publicar:</b> solo lo que supere un umbral de explotación, impacto y exposición, en lugar de la "
 "cobertura sistemática de avisos de fabricante. "
 "<b>Qué desaparece:</b> el boletín de actualidad semanal, que era una de las pocas fuentes europeas con "
 "resumen periódico. "
 "<b>Y qué se borra:</b> el contenido anterior a tres años dejará de estar en el sitio. "
 "<b>Dato de contexto del mismo organismo:</b> su dominio ya había migrado, y los canales antiguos redirigen a "
 "una página de error, de modo que cualquier proceso de vigilancia que los use lleva tiempo recibiendo vacío.",
 "<b>Porque mucha gente tiene a este equipo como fuente de cobertura y no de alerta, y eso se acaba.</b> "
 "<b>Qué romper y rehacer:</b> cualquier proceso de vigilancia que dependa de su boletín semanal para cerrar un "
 "cero, porque a partir de ahora <b>la ausencia de aviso ya no significa ausencia de vulnerabilidad</b>. "
 "<b>Qué hacer con las citas antiguas:</b> si su documentación interna cita avisos suyos de hace más de tres "
 "años, esos enlaces van a morir. "
 "<b>Y por qué esto encaja con lo demás de la sección:</b> leído junto a la declaración conjunta del 18 de "
 "diciembre, el mensaje de las dos fuentes europeas coincide: <b>la ventana entre parche y explotación se ha "
 "estrechado y la cobertura informativa se va a estrechar también</b>. "
 "<b>Qué se lleva un responsable de vulnerabilidades:</b> que el filtro de relevancia lo va a tener que hacer "
 "él, porque las fuentes públicas han dejado de hacérselo.",
 'El aviso de actualidad del equipo francés de respuesta, ACT-053, de 17 de diciembre de 2026, en '
 '<a href="https://cert.cyber.gouv.fr/actualite/" @L>su canal de actualidad</a>, que es el dominio vigente.',
 "<b>Cero comprobado sobre la alerta del frío, por si alguien espera movimiento ahí.</b> La alerta de "
 "controladores de refrigeración de la distribución alimentaria <b>no se ha movido</b> y consta cerrada desde el "
 "1 de diciembre. "
 "<b>Y cero alertas con la marca de actualización</b> en toda la ventana: las dos alertas nuevas del periodo son "
 "versión inicial."),
]

# ══════════ BULOS (los que llegan al lector viven en incidentes.py) ══════════
BULOS = []

# ══════════ COMPROBADO Y SIN NOVEDAD ══════════
SILENCIO = [
 ("BOE", "Revisados íntegramente por la interfaz de datos abiertos, con recorrido recursivo del árbol, los "
  "sumarios del 14 al 19 de diciembre: <b>1.459 asuntos únicos</b>. El <b>20 de diciembre no hubo edición</b>, "
  "domingo, confirmado por la propia interfaz y además por la web, las dos con cuerpo de error explícito. "
  "<b>Cero asuntos</b> de ciberseguridad, Esquema Nacional de Seguridad, entidades críticas, NIS2, soberanía "
  "digital o centros de datos. <b>Cero instrucciones técnicas de seguridad</b> y <b>cero órdenes de "
  "desarrollo</b> del Real Decreto 1032/2026, cuyo texto consolidado sigue declarando una sola actualización, la "
  "del 21 de noviembre. <b>Quince disposiciones generales en la ventana y ninguna toca las materias "
  "vigiladas</b>, enumeradas una a una. De las ocho correcciones de errores del periodo, <b>ninguna afecta a "
  "norma vigilada</b>. <b>Y el único real decreto-ley es el de revalorización de pensiones</b>, sin una sola "
  "coincidencia de ciber, Esquema Nacional, NIS o protección de datos en sus 48.719 caracteres."),
 ("Consejo de Ministros", "Una sola reunión en la ventana, el <b>martes 15 de diciembre</b>, verificada contra "
  "el índice oficial de referencias de 2026, que en diciembre solo lista cuatro fechas. Barrido el sumario "
  "íntegro, <b>20.116 caracteres</b>: cero apariciones de ciber, cero de NIS, cero de Esquema Nacional y cero de "
  "centros de datos. <b>Undécima semana consecutiva sin vehículo normativo de ciberseguridad.</b> <b>Precisión "
  "sobre el truncado, que corrige lo que decía la ficha de método:</b> el <b>sumario</b> está completo y lista "
  "todos los departamentos; lo truncado en origen es la ampliación de contenidos, de modo que <b>el cero se "
  "apoya en la parte completa</b> y no en la cortada. Lo más cercano a la materia es un real decreto que crea un "
  "registro central de información sobre violencia contra la infancia, <b>que a 19 de diciembre no estaba "
  "publicado en el boletín oficial</b> y que creará un tratamiento masivo de categorías especiales de menores: "
  "conviene vigilar su publicación y su encaje con el Esquema Nacional."),
 ("INCIBE-CERT", "Alcanzado por navegador y con <b>29 avisos</b> en la ventana: seis el 14 de diciembre, dos el "
  "15, siete el 16, cinco el 17, nueve el 18 y <b>cero el 19 y el 20</b>, porque no publica en fin de semana. "
  "<b>Ninguno es normativo.</b> Dentro de la ventana hay además <b>una actualización, del 17 de diciembre</b>, de "
  "un aviso de Fortinet publicado el 10. <b>Y la huella de error ha cambiado de forma otra vez, que es el dato "
  "de método:</b> ya no alternan código correcto y redirección vacía, ahora <b>todo el dominio está bloqueado "
  "por cortafuegos de aplicación</b>, que devuelve <b>732 bytes con código 200</b> y un cuerpo de error "
  "genérico, también para la raíz. Catorce intentos por línea de órdenes y dos por recuperador, todos con la "
  "misma huella. <b>El dato se obtuvo por navegador, de modo que no es una laguna: es un cero y un recuento "
  "verificados.</b>"),
 ("Consejo de Estado", "Base de dictámenes alcanzada. Declara en su propia cabecera que cubre dictámenes "
  "aprobados <b>hasta el 23 de noviembre de 2026</b>, de modo que la ventana del 14 al 20 de diciembre <b>queda "
  "fuera de su cobertura por construcción</b>. <b>Su cero ni siquiera es un cero:</b> la base no alcanza la "
  "ventana, y cualquier dictamen de diciembre sobre un proyecto de real decreto de ciberseguridad sería "
  "invisible aquí."),
 ("Tribunal de Justicia de la Unión Europea", "<b>Cero asuntos nuevos de ciberseguridad en la ventana, y no se "
  "afirma por barrido de numeración.</b> Consultado por fecha de publicación en el Diario Oficial, hay <b>79 "
  "documentos de jurisprudencia publicados</b>, todos el 14 de diciembre, porque las notificaciones salen los "
  "lunes. <b>Leídos los 79</b>, cero coincidencias con las directivas NIS2 y de entidades críticas, con DORA, "
  "con ciberseguridad y con resiliencia. <b>Control de método superado:</b> la misma consulta del 1 de noviembre "
  "al 20 de diciembre devuelve 393 documentos repartidos en siete lunes, de modo que el método no produce "
  "vacíos silenciosos. <b>Y de los dos asuntos españoles:</b> ni sentencia, ni conclusiones, ni auto, "
  "comprobado identificador por identificador sobre once descriptores de documento y con prueba de control sobre "
  "asuntos antiguos que sí responden."),
 ("Diario Oficial de la Unión Europea", "Barrida la serie L entera de la ventana: <b>128 actos</b> publicados "
  "entre el 14 y el 20 de diciembre, de los que <b>solo dos son de ciberseguridad</b>, y son los dos de "
  "sanciones de esta edición. <b>Cero reglamentos de ejecución, decisiones o dictámenes de ciberseguridad</b> "
  "distintos de esos dos, y <b>cero actos de ejecución del Reglamento de IA</b>. Los 24 actos sin título en "
  "inglés son todos correcciones de errores, y ninguna tiene por acto base NIS2, entidades críticas, el "
  "Reglamento de Ciberresiliencia, DORA ni el Reglamento de Ciberseguridad. <b>Laguna declarada:</b> no se ha "
  "barrido la serie C completa, de modo que si alguna comunicación de normas armonizadas salió por ahí, no está "
  "cubierta."),
 ("Agencia europea de ciberseguridad", "Alcanzados sus listados de noticias y de publicaciones, de modo que "
  "<b>esto es un cero y no una laguna</b>. En la ventana solo dos entradas, las dos del 18 de diciembre: la "
  "declaración conjunta y el documento de programación, las dos recogidas como asunto. <b>Cero publicaciones "
  "sobre criptografía poscuántica o normalización de IA en la ventana</b>: su pieza sobre el impacto de la IA en "
  "la criptografía poscuántica es del <b>7 de diciembre</b>, un día antes de la ventana anterior. <b>Y una "
  "advertencia de calidad de fuente:</b> una de sus publicaciones muestra una fecha en la tarjeta resumen y otra "
  "distinta en el bloque de detalle, de modo que su listado tampoco es fiable al día."),
 ("Oficina Europea de IA", "<b>Cero publicaciones propias en la ventana</b>, con la página alcanzada. <b>Y el "
  "cero más concreto, que es un seguimiento abierto desde hace dos ediciones:</b> del taller de evaluaciones "
  "embebidas de modelos de uso general con riesgo sistémico, cuya expresión de interés cerraba el 9 de "
  "diciembre, <b>sigue sin publicarse nada</b>: ni acta, ni lista de seleccionados, ni agenda, ni prórroga. Su "
  "página mantiene la última actualización del <b>27 de noviembre</b> y sigue diciendo en futuro que la "
  "selección de participantes está prevista para diciembre de 2026 y el taller para enero de 2027. <b>El código "
  "de buenas prácticas de IA de uso general</b> declara última actualización del 7 de diciembre, anterior a la "
  "ventana."),
 ("Autoridades de protección de datos", "<b>Cero sanciones con importe verificadas en la ventana.</b> El comité "
  "europeo adoptó cuatro dictámenes el 15 de diciembre, recogidos como asunto, y publicó el mensaje de fin de "
  "año de su presidenta el 18. <b>La autoridad bávara no ha publicado nada</b> sobre el caso del grupo de "
  "comunidades de compras, comprobados sus comunicados. <b>Y la española tampoco</b> sobre ese caso concreto, "
  "comprobados sus dos canales. <b>Laguna declarada y es nueva:</b> el canal de resoluciones de la autoridad "
  "española sirve sus cien últimas entradas <b>con la fecha de publicación vacía en todas</b>, y el listado en "
  "pantalla no trae ninguna fecha, de modo que <b>no se puede adscribir ninguna resolución a la ventana</b>. No "
  "es un cero: es una laguna, y aquí la reserva no es de caché sino de ausencia de fecha en origen."),
 ("Fabricantes sin barrer", "<b>Hueco declarado, y no es un cero.</b> Un fabricante de servidores no se ha "
  "podido barrer: su biblioteca de boletines devuelve 4.112 bytes de armazón de aplicación, su interfaz de "
  "búsqueda 183 bytes y una tercera ruta no responde en absoluto. <b>Tampoco se ha leído el aviso de un "
  "fabricante de identidad</b>, que consta por tres fuentes de terceros pero cuyo documento propio devuelve 585 "
  "bytes de portal tras autenticación: <b>no se conoce su fecha declarada, ni versiones corregidas, ni si "
  "declara explotación</b>. <b>Ni el de un fabricante de equilibradores de carga</b>, cuya página sirve un texto "
  "de carga indefinida. <b>Y el índice completo del equipo de respuesta de producto de Fortinet no se ha "
  "enumerado por fecha de revisión</b>, de modo que no se cierra un cero sobre el resto de sus avisos."),
 ("Equipos de respuesta nacionales", "<b>Dos ceros y dos lagunas, y conviene distinguirlos.</b> <b>Cero del "
  "británico</b>, con su canal respondiendo: su última entrada es del 9 de diciembre, anterior a la ventana. "
  "<b>Cero movimiento del francés sobre la alerta del frío</b>, cerrada desde el 1 de diciembre. <b>Laguna del "
  "estadounidense:</b> su catálogo de explotadas responde, pero sus canales de avisos y de alertas devuelven "
  "denegación en cinco rutas distintas, de modo que <b>no se puede afirmar ni negar que haya habido avisos "
  "conjuntos ni de sistemas de control industrial</b>. <b>Laguna del belga:</b> su página de avisos sirve solo "
  "menú y armazón, y su canal devuelve no encontrado. <b>Es el patrón conocido y por eso no se cita con "
  "fecha.</b> El neerlandés y el sueco sí se han barrido, y el alemán por su índice de documentos estructurados, "
  "con <b>772 avisos nuevos o actualizados entre el 14 y el 17</b>, sin cobertura del 19 y el 20."),
]

# Resumen de titulares de portada (decisión de David del 14/12/2026): cada uno
# corto y claro, en su propia línea, y pinchable hasta el asunto que lo desarrolla.
# _ancla() comprueba que el asunto existe: si no, el generador ABORTA aquí y no
# se publica un titular que lleva a ninguna parte.
def _ancla(sec, fragmento):
    for it in ITEMS:
        if it[0] == sec and fragmento in it[3]:
            return (sec, it[3])
    raise SystemExit("TITULAR: ningún asunto de la sección %r contiene %r" % (sec, fragmento))

TITULAR = [
 ("La Unión atribuye a una unidad iraní el sabotaje del frío de 700 supermercados franceses",
  *_ancla("eu", "La Unión sanciona a la unidad <b>Shahid Kaveh")),
 ("El Banco de España escribe que no haber detectado fraude no basta para no avisar al titular",
  *_ancla("fin", "no haber detectado fraude no basta")),
 ("Tres instituciones europeas firman que los marcos ofensivos con IA ya se han usado en la Unión",
  *_ancla("thr", "marcos ofensivos agénticos con IA ya se han usado en la Unión")),
 ("El Centro Criptológico reescribe la criptografía del ENS y crea el sello Quantum-Resistant",
  *_ancla("es", "crea dentro del Esquema")),
 ("El plazo del Reglamento de Ciberresiliencia vence con cero organismos notificados",
  *_ancla("eu", "venció el 11 de diciembre con cero organismos acreditados")),
 ("Ocho vulnerabilidades de Mitel explotadas, y su plazo vence hoy",
  *_ancla("thr", "el plazo del catálogo para esas ocho vence hoy")),
]

# El archivo histórico guarda una cadena, de modo que se calcula, no se escribe.
TITULAR_TXT = " · ".join(t[0] for t in TITULAR)

counts = {k: 0 for k in SEC}
for it in ITEMS: counts[it[0]] = counts.get(it[0], 0) + 1
