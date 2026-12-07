# -*- coding: utf-8 -*-
"""Contenido de la edición. Se reescribe entero cada lunes.
Reglas: nada de guiones largos ni medios, cifras calculadas, % directo.

FORMATO DESDE LA EDICIÓN 016 (decisión de David del 03/12/2026): en
«¿Qué ha cambiado?», «¿Por qué te importa?», las notas, los recuadros, la
entradilla y los textos del mapa, CADA FRASE EMPIEZA POR UN TÍTULO CORTO EN
NEGRITA de dos a seis palabras, seguido de dos puntos y del detalle. Una idea
por frase y frases de unas cuarenta palabras como mucho.

AVISO PARA QUIEN VENGA: la decisión dice que «en el móvil la web convierte cada
frase en un punto con su título encima y el detalle debajo». Comprobado hoy:
`web.py` NO tiene ese troceado. No existe ninguna función que parta por
`<b>...</b>:`. El formato se ha escrito como manda la decisión, de modo que sale
como prosa encabezada en negrita, que ya se lee mucho mejor que el texto
corrido, pero la conversión en puntos hay que implementarla en `web.py` y un
lunes no toca maqueta. Queda en las decisiones que necesita David.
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


NUM        = 16
FECHA_ISO  = "2026-12-07"
FECHA_TXT  = "7 de diciembre de 2026"
PERIODO    = "del 30 de noviembre al 6 de diciembre de 2026"

TITULAR = ("España ya tiene multas de hasta cinco millones de euros por la soberanía digital de los centros de "
           "datos que alojan sistemas ENS de categoría alta, y el cuadro sancionador llegó escondido dentro de un "
           "real decreto-ley de comercio de derechos de emisión, con un corchete de redacción sin cerrar en el "
           "Boletín Oficial justo en el apartado que designa al órgano que sanciona; Suecia promulgó su ley de "
           "entidades críticas y decidió que ser designado crítico mete automáticamente en NIS2 y en la categoría "
           "de entidad esencial, aunque todavía no ha notificado; y el hito de organismos notificados del "
           "Reglamento de Ciberresiliencia vence el viernes sin un solo organismo acreditado")

ENTRADA = ("<b>El hallazgo de la semana es español y era un pendiente de tres ediciones:</b> el cuadro sancionador "
           "de la soberanía digital de los centros de datos existe, está en vigor y llega hasta <b>5.000.000 de "
           "euros</b>. "
           "<b>No es del 20 de marzo:</b> el artículo 10 del Real Decreto 1032/2026 remite al Real Decreto-ley "
           "7/2026, pero ese régimen no estaba en su texto original. "
           "<b>Se añadió el 21 de noviembre:</b> lo introdujo la disposición final quinta del Real Decreto-ley "
           "41/2026, que es una norma de comercio de derechos de emisión, y está en vigor desde el <b>22 de "
           "noviembre</b>. "
           "<b>Un barrido por título no lo encuentra:</b> es la lección de método de la edición y explica por qué "
           "nadie lo había leído. "
           "<b>Y hay un corchete sin cerrar:</b> el apartado que atribuye la competencia sancionadora se publicó "
           "con un marcador de redacción entre corchetes que sigue sin corregir dieciséis días después. "
           "<b>La segunda pieza es sueca y es el mejor contraste disponible:</b> Suecia promulgó el 3 de diciembre "
           "su ley de entidades críticas y, en la misma tanda, decidió que ser designado entidad crítica mete "
           "automáticamente en NIS2 y en la categoría <b>esencial</b>. "
           "<b>Pero aprobar y promulgar no es notificar:</b> en el registro europeo España sigue acompañada de "
           "Bulgaria <b>y de Suecia</b>, no sola con Bulgaria, y conviene decirlo así. "
           "<b>La tercera vence el viernes:</b> al hito de organismos notificados del artículo 35.2 del Reglamento "
           "de Ciberresiliencia le quedan <b>cuatro días</b> y no hay ninguno acreditado. "
           "<b>El contador de las dos demandas no se detiene:</b> va por <b>" + DOS_EUR + " euros</b> y sube "
           "<b>" + DOS_DIARIO + " euros cada día</b>. "
           "<b>Y en amenaza hay tres fabricantes declarando explotación activa sin parche:</b> Microsoft en "
           "Exchange el domingo, Mitel sin siquiera asignar identificador, y Danfoss en los controladores de "
           "refrigeración heredados.")

# ══════════ PLAZOS ══════════
# (fecha, vivo, que, a_quien)
CLAVE_1 = ("<b>La primera clave es española y era un pendiente de tres ediciones:</b> el cuadro sancionador de la "
           "soberanía digital de los centros de datos <b>existe, está en vigor y llega hasta 5.000.000 de "
           "euros</b>. "
           "<b>Dónde estaba:</b> no en el Real Decreto 1032/2026, cuyo artículo 10 solo remite, sino en la "
           "<b>disposición adicional primera bis del Real Decreto-ley 7/2026</b>, que no figuraba en su texto "
           "original. "
           "<b>Quién la metió:</b> la <b>disposición final quinta del Real Decreto-ley 41/2026</b>, una norma de "
           "comercio de derechos de emisión, publicada el 21 de noviembre y en vigor desde el <b>22 de "
           "noviembre</b>. "
           "<b>Por qué nadie lo había leído:</b> un barrido por título no lo encuentra, porque el régimen "
           "sancionador de la soberanía digital viaja dentro de una norma de emisiones, y <b>esa es la lección de "
           "método de la edición</b>. "
           "<b>La escala, para que se pueda repetir en una reunión:</b> hasta <b>5.000.000 de euros</b> en las "
           "infracciones muy graves, hasta <b>500.000</b> en las graves y hasta <b>50.000</b> en las leves, con el "
           "volumen de negocio como criterio de graduación. "
           "<b>Y el detalle que conviene llevar con cautela:</b> el apartado que atribuye la competencia "
           "sancionadora se publicó en el Boletín Oficial del Estado <b>con un marcador de redacción entre "
           "corchetes</b>, verificado por cuatro caminos distintos, y <b>sigue sin corregir dieciséis días "
           "después</b>. "
           "<b>Qué significa eso en la práctica:</b> el régimen está en vigor y los importes son los que son, "
           "<b>pero el órgano que sanciona no está identificado con un nombre cerrado en el texto publicado</b>, "
           "de modo que lo honesto es contarlo así y no suponer el departamento. "
           "<b>Qué se lleva un cliente:</b> si tiene centro de datos propio o alojado en España, <b>hay una "
           "obligación nueva con multa de siete cifras que no estaba en su mapa normativo hace tres semanas</b>, y "
           "la revisión del inventario de obligaciones no puede hacerse buscando por el título de las normas.")

CLAVE_2 = ("<b>La segunda clave es una corrección a lo que este boletín publicó hace siete días, y van tres.</b> "
           "<b>La que más importa, porque afecta a una recomendación operativa:</b> la edición pasada dijo que el "
           "aviso industrial estadounidense de los controladores de refrigeración cubría <b>seis fallos y que "
           "cinco no tenían identificador</b>. "
           "<b>Es falso, y la premisa era nuestra:</b> descargado el documento estructurado canónico, el aviso "
           "contiene <b>una sola vulnerabilidad</b>, con dos puntuaciones del mismo fallo, 9,8 en una versión de "
           "la escala y 9,3 en la otra, y <b>revisión única</b>. "
           "<b>De dónde venían los seis:</b> son los <b>seis días cero de una investigación independiente</b>, "
           "cuyo autor aparece reconocido en el propio documento, y de esos seis el fabricante ha publicado "
           "identificador para uno. "
           "<b>La redacción que queda fijada:</b> el aviso de la agencia cubre ese uno, los otros cinco siguen sin "
           "identificador, y eso <b>se ha comprobado candidato a candidato</b> en el registro de vulnerabilidades. "
           "<b>La segunda corrección es de numeración judicial:</b> el asunto francés de NIS2 que este boletín "
           "venía publicando como <b>C-1089/26 no existe</b>, barrido el rango completo en la base documental de "
           "la Unión, y el candidato plausible, <b>no publicable todavía</b>, es otro que se ha indexado hoy "
           "mismo sin título. "
           "<b>La tercera es de censo:</b> las <b>305 medidas de NIS2 y 221 de entidades críticas</b> de la semana "
           "pasada son hoy <b>302 y 220</b>, con el mismo método y por dos caminos independientes. "
           "<b>Y el matiz que evita el error contrario:</b> no hubo ninguna notificación nueva en la ventana, de "
           "modo que la bajada es una <b>reindexación del propio registro de la Comisión</b> y no un acto de "
           "transposición de nadie. "
           "<b>Lo que no cambia en ninguna de las tres:</b> los Estados ausentes son exactamente los mismos, y "
           "<b>España sigue siendo el único de los veintisiete ausente de las dos listas a la vez</b>.")

PLAZOS = [
 ("9 dic 2026", True,
  "Vencen <b>pasado mañana</b> los dos únicos plazos del catálogo estadounidense de vulnerabilidades explotadas "
  "fijados para ese día: <b>CVE-2025-41450</b> en Danfoss AK-SM 800A Series y <b>CVE-2026-133311</b> en "
  "<b>Mitel MiCollab</b>, los dos dados de alta el 25 de noviembre con catorce días",
  "Quien tenga un controlador de refrigeración de la serie nueva o una centralita MiCollab. El de Danfoss es el "
  "que hay que mirar con cuidado, porque es el mismo tipo de producto que nombra la alerta francesa de la campaña "
  "contra la distribución alimentaria, <b>pero ninguna autoridad vincula ese identificador con la campaña</b>"),
 ("9 dic 2026", True,
  "<b>Martes de parches</b> de diciembre: coinciden Microsoft, SAP, Fortinet, Siemens y Schneider",
  "Todo el mundo. Y esta vez con dos avisos previos ya en la calle con explotación declarada, uno de Exchange y "
  "otro de Azure, que no esperan al martes"),
 ("9 dic 2026", True,
  "Cierra la expresión de interés para el <b>taller de evaluaciones embebidas de modelos de IA de uso general con "
  "riesgo sistémico</b> de la Oficina de IA",
  "Evaluadores independientes y proveedores de modelos de uso general. Lo que se discute es dar a evaluadores "
  "externos <b>acceso de tipo empleado</b> a modelos internos, datos de entrenamiento y registros de despliegue, "
  "y la Oficina advierte expresamente que no es posición oficial ni orientación sobre la aplicación del Reglamento"),
 ("10 dic 2026", True,
  "Se reúne a las <b>9.30</b> en la Asamblea Nacional la <b>comisión mixta paritaria</b> francesa sobre el "
  "proyecto de resiliencia de las infraestructuras críticas y refuerzo de la ciberseguridad, con siete diputados y "
  "siete senadores",
  "Cualquier grupo con filial en Francia. Es el paso que decide si Francia transpone antes de 2027, y el campo de "
  "resultado del expediente del Senado <b>figura vacío</b>: no hay acuerdo todavía"),
 ("10 dic 2026", True,
  "Webinario de arranque del <b>NIST IR 8546</b>, segundo borrador público del perfil del marco de ciberseguridad "
  "para fabricación de semiconductores, de 12.00 a 13.00 hora del este",
  "Quien tenga cadena de suministro de microelectrónica. Conviene saber antes de citarlo que el propio NIST ha "
  "metido en esta revisión una aclaración de que el perfil es <b>voluntario y no regulatorio</b>, y ha retirado "
  "las tablas de criticidad"),
 ("11 dic 2026", True,
  "Vence el hito del <b>artículo 35.2 del Reglamento de Ciberresiliencia</b>: los Estados «se esforzarán por "
  "garantizar» que haya un número suficiente de organismos notificados en la Unión",
  "Fabricantes de productos con elementos digitales, y sobre todo los del anexo IV. <b>Pero hay que darlo con sus "
  "tres límites o se sobrevende:</b> obliga a los Estados y no a las empresas, es obligación de medios y no de "
  "resultado, y el umbral es <b>agregado en la Unión</b> y no un cupo por Estado"),
 ("14 dic 2026", True,
  "Vence el plazo del catálogo de explotadas para <b>CVE-2026-125160</b> en <b>TYPO3 CMS</b>, dado de alta el 30 "
  "de noviembre con catorce días",
  "Quien tenga un gestor de contenidos TYPO3. Dato de calendario que conviene conocer: el aviso del fabricante es "
  "del <b>17 de noviembre</b> y el catálogo lo recogió trece días después, de modo que el plazo se cuenta desde el "
  "alta y no desde que el parche existe"),
 ("15 dic 2026", True,
  "Ciclo de parches de <b>Oracle</b> del segundo martes alterno, según la cadencia que su propia página declara",
  "Quien tenga base de datos, middleware o aplicaciones de Oracle. La actualización crítica trimestral no toca "
  "hasta el 19 de enero de 2027"),
 ("15 y 16 dic 2026", True,
  "<b>Plenario 126 del Comité Europeo de Protección de Datos</b>, presencial, el primero desde el 10 de noviembre",
  "Cualquiera que siga directrices o dictámenes europeos de protección de datos. Y la cautela que toca hoy: "
  "<b>todavía no ha adoptado nada</b>, de modo que cualquier afirmación sobre lo que apruebe es anticipación"),
 ("17 dic 2026", True,
  "Vence el plazo del catálogo de explotadas para <b>CVE-2026-87887</b> en <b>Acronis Backup</b>, dado de alta el "
  "3 de diciembre con catorce días",
  "Quien tenga la copia de seguridad en Acronis, que es precisamente el sistema del que depende la recuperación "
  "cuando todo lo demás falla"),
 ("19 dic 2026", True,
  "Vence la <b>cuenta atrás de extorsión</b> que el grupo atacante fijó contra <b>Hon Hai Precision (Foxconn)</b>, "
  "anunciada el 29 de noviembre",
  "Nadie en España directamente. Va aquí porque el perímetro que reclama el atacante no son clientes sino "
  "<b>candidatos a empleo, proveedores y pases de acceso a planta</b>, que es un tipo de dato que casi nadie "
  "inventaría y que ninguna empresa ha confirmado robado"),
 ("22 dic 2026", True,
  "Entra en vigor y pasa a ser aplicable la <b>Decisión (UE) 2026/569 del Consejo</b>, de 19 de noviembre de 2026, "
  "sobre las normas de seguridad para la protección de la información clasificada de la Unión, que deroga la "
  "Decisión 2013/488/UE",
  "Contratistas y subcontratistas con contratos clasificados del Consejo o de su Secretaría General. Su capítulo "
  "VII de seguridad industrial obliga a elaborar una <b>guía de clasificación de seguridad</b> antes de publicar "
  "la invitación a presentar ofertas"),
 ("23 dic 2026", True,
  "Sesiones constitutivas del Congreso y del Senado, <b>a las diez horas</b>, por el artículo 5 del Real Decreto "
  "806/2026",
  "Cualquiera que espere transposición española de NIS2 o de entidades críticas por ley ordinaria. Es la primera "
  "fecha dura del calendario, y hasta que no pase no hay Cámaras que puedan tramitar nada"),
 ("31 dic 2026", True,
  "Cierra la consulta <b>EBA/CP/2026/18</b> sobre la norma técnica del marco de gestión del riesgo operacional",
  "Entidades de crédito. <b>Y la precisión que evita confundir expedientes:</b> es riesgo operacional de la "
  "normativa de solvencia, <b>no</b> una consulta de resiliencia operativa digital, y tiene cero menciones de "
  "DORA en todo el documento"),
 ("1 ene 2027", True,
  "Entran en vigor dos cosas a la vez: la <b>ley sueca de resiliencia de los operadores críticos</b>, SFS "
  "2026:2139, y la <b>Resolución de la Secretaría de Estado de Energía</b> que aprueba el procedimiento de la "
  "plataforma del sistema de certificados de ahorro energético, con su apartado de ciberseguridad",
  "A clientes con filial sueca, la primera. La segunda a <b>comercializadoras de gas y electricidad y operadores "
  "petrolíferos y de gases licuados al por mayor</b> en España, que pasan a tener deber contractual de notificar "
  "incidentes de seguridad «sin demora injustificada»"),
 ("4 ene 2027", True,
  "Cierra la consulta <b>EBA/CP/2026/19</b> sobre decisiones conjuntas en materia de requisitos prudenciales "
  "específicos de entidad",
  "Grupos bancarios transfronterizos. No es de ciberseguridad, y va aquí para que nadie la cuente como tal"),
 ("8 ene 2027", True,
  "Cierran a las <b>22.00</b> las aportaciones al <b>proyecto de adenda a las directrices sobre prácticas "
  "prohibidas</b> del Reglamento de IA, en lo relativo a sistemas que generan material íntimo no consentido y "
  "material de abuso sexual infantil",
  "Proveedores y responsables del despliegue de sistemas generativos de imagen. <b>Y un aviso de encaje:</b> es "
  "una consulta de las directrices del <b>artículo 5</b>, no de las de transparencia del artículo 50, que ya están "
  "publicadas y no están en consulta. Confundirlas mezcla dos instrumentos"),
 ("15 ene 2027", True,
  "Cierra la consulta pública sobre el <b>proyecto de plantilla de evaluación de impacto sobre los derechos "
  "fundamentales</b> del artículo 27 del Reglamento de IA",
  "Responsables del despliegue de sistemas de alto riesgo del anexo III. Quien quiera influir en el formato con el "
  "que tendrá que documentar y notificar tiene estos días, porque la obligación de fondo no vence hasta el <b>2 de "
  "diciembre de 2027</b>"),
 ("18 ene 2027", True,
  "Cierra la consulta de <b>EIOPA</b> sobre la declaración supervisora relativa a los procesos de venta de "
  "productos de inversión basados en seguros",
  "Aseguradoras y mediadores. Tampoco es de ciberseguridad: va para cerrar el inventario de consultas abiertas de "
  "las tres autoridades europeas, que en resiliencia digital es <b>cero</b>"),
 ("30 ene 2027", True,
  "Fecha de aplicación de la <b>Directiva de recuperación y resolución de seguros</b>, para la que EIOPA publicó "
  "el 30 de noviembre su enfoque de implantación proporcionada y secuencial",
  "Aseguradoras y grupos de seguros. Relevante para nosotros por adyacencia: los planes de resolución preventivos "
  "se cruzan con la continuidad operativa que DORA ya exige, y conviene no construir dos veces lo mismo"),
 ("24 feb 2027", False,
  "Cierra el voto <b>DIS</b> de doce semanas de la <b>ISO/IEC 27003</b>, la guía de aplicación de la ISO/IEC "
  "27001:2022, abierto el 2 de diciembre de 2026",
  "Quien tenga o quiera un sistema de gestión de seguridad de la información certificado. Conviene saber que el "
  "documento <b>ya fue devuelto una vez al grupo de trabajo</b>, en abril de 2026, y que lo que los auditores "
  "pidan como «guía de aplicación» depende de cómo salga de aquí"),
 ("4 mar 2027", False,
  "Cierran los comentarios al segundo borrador público del <b>NIST IR 8546</b>",
  "Fabricación de semiconductores y su cadena de suministro"),
 ("8 mar 2027", False,
  "Fecha indicativa de sesión plenaria en primera lectura para la <b>modificación de la Directiva NIS2</b>, "
  "expediente 2026/0012(COD), según el observatorio legislativo del Parlamento Europeo",
  "Cualquier entidad del ámbito de NIS2. Es <b>el único hito futuro de calendario que el Parlamento ha puesto por "
  "escrito</b> sobre el paquete de ciberseguridad, y conviene retenerlo: el expediente hermano del Reglamento de "
  "Ciberseguridad 2 no tiene ninguna fecha indicativa"),
 ("15 may 2027", False,
  "Primer vencimiento del envío anual de información del <b>artículo 13 del Real Decreto 1032/2026</b>, con los "
  "anexos del Reglamento Delegado (UE) 2024/1364 y, para centros de 1 MW o más de potencia de tecnologías de la "
  "información, la comunicación sobre el código de conducta europeo",
  "Titulares de centros de datos en España. Es la obligación de información que acompaña al régimen sancionador "
  "nuevo, y la primera que deja rastro documental comprobable"),
 ("2 dic 2027", False,
  "Vence la obligación de fondo del <b>artículo 27 del Reglamento de IA</b>: los responsables del despliegue de "
  "sistemas de alto riesgo del anexo III tienen que haber hecho la evaluación de impacto sobre los derechos "
  "fundamentales",
  "Quien despliegue alto riesgo del anexo III. Lo decimos con la fecha correcta a propósito, porque la que circula "
  "es la del 2 de diciembre de <b>2026</b>, y la propia Comisión escribe 2027"),
 ("11 dic 2027", False,
  "Aplicación general del <b>Reglamento de Ciberresiliencia</b>, incluida la evaluación de la conformidad del "
  "artículo 32, y además el artículo 69.3 alcanza a <b>todos los productos comercializados antes de esa fecha</b> "
  "en lo relativo al artículo 14",
  "Fabricantes, importadores y distribuidores de productos con elementos digitales. Es la fecha que de verdad "
  "muerde, y es la razón por la que el hito del viernes es un problema de oferta y no un incumplimiento de "
  "fabricantes hoy"),
]

TITS = {
 "es":  "Multas de hasta cinco millones por la soberanía digital de los centros de datos, en vigor desde el 22 de "
        "noviembre, metidas dentro de un real decreto-ley de comercio de emisiones y con un corchete de redacción "
        "sin cerrar en el apartado que designa al órgano sancionador",
 "eu":  "Suecia promulga su ley de entidades críticas y hace automática la entrada en NIS2 como entidad esencial, "
        "pero no notifica, de modo que España sigue acompañada de Bulgaria y de Suecia; y el hito de organismos "
        "notificados del Reglamento de Ciberresiliencia vence el viernes",
 "fin": "El supervisor francés pone sobre la mesa plazos máximos de parcheo por norma y el reconocimiento de la IA "
        "como categoría de servicio de tecnologías de la información, mientras la lista de proveedores críticos "
        "cumple 384 días sin actualizar y el Banco de España lanza con Portugal una iniciativa poscuántica ibérica",
 "std": "Diecinueve normas cambian de etapa, se publica la primera de verificación y validación de sistemas de IA, "
        "la guía de aplicación de la 27001 entra en voto de doce semanas, y la norma que dará formato a la "
        "notificación de incidentes de IA sigue atascada en comité",
 "ai":  "Las dos obligaciones del 2 de diciembre ya se aplican y las dos traen excepciones que hay que leer antes "
        "de alarmar a nadie, mientras España sigue sin poder imponer multas de hasta 35 millones porque su "
        "proyecto caducó, y la autoridad danesa declara insuficientes las políticas escritas sobre IA generativa",
 "thr": "Tres fabricantes declaran explotación activa sin parche en la misma semana, Microsoft en Exchange el "
        "domingo, Mitel sin asignar siquiera identificador y Danfoss en los controladores de refrigeración "
        "heredados, mientras la alerta francesa de la campaña del frío se cierra avisando de que los ataques siguen",
}

# (seccion, marcas, prioritario, titular, que_cambia, por_que, que_leer, aviso)
ITEMS = []

ITEMS += [

("es", f"Seguimiento del incumplimiento · a {FECHA_TXT}", True,
 f"España sigue siendo el <b>único Estado de los veintisiete ausente de las dos listas de transposición a la "
 f"vez</b>, y sus dos asuntos de Luxemburgo acumulan ya {DOS_EUR} euros pedidos, {DOS_DIARIO} euros más cada día",
 f"<b>Este bloque va todas las semanas:</b> se haya movido algo o no, porque la cifra sube sola y es el mejor "
 f"argumento disponible para explicar por qué un real decreto-ley es probable. "
 f"<b>A día de hoy, {CER_DIAS} días:</b> desde que venció el 17 de octubre de 2024 el plazo de transposición de "
 f"las dos directivas. "
 f"<b>Eso da {CER_EUR} euros en el C-616/26</b> de entidades críticas y <b>{NIS2_EUR} euros en el "
 f"{NIS2_ASUNTO}</b> de NIS2, para un total de <b>{DOS_EUR} euros</b>. "
 f"<b>El delta de la semana son {DOS_SEMANA} euros</b> que ya no se recuperan transponiendo después. "
 f"<b>Reverificado hoy el registro europeo de medidas nacionales</b>, con los tres predicados correctos y prueba "
 f"de control superada sobre la primera NIS: <b>302 medidas de NIS2 de 25 Estados</b>, faltando España e Irlanda, "
 f"y <b>220 de entidades críticas de 24</b>, faltando Bulgaria, España y Suecia. "
 f"<b>España no aparece en ninguna de las dos:</b> Irlanda sí tiene una medida de entidades críticas y Bulgaria sí "
 f"tiene una de NIS2. "
 f"<b>Cero notificaciones nuevas en la ventana:</b> la última de NIS2 sigue siendo la de Hungría del 21 de octubre "
 f"y la última de entidades críticas la de Dinamarca del 1 de octubre.",
 f"<b>Porque es el argumento que se lleva a un consejo</b> para explicar por qué la vía rápida es probable, y esta "
 f"semana trae dos piezas de contexto nuevas. "
 f"<b>La primera, sueca y a favor de España:</b> Suecia promulgó su ley pero no ha notificado, de modo que el "
 f"recuento de la Comisión no se ha movido y España <b>no</b> se ha quedado sola con Bulgaria. "
 f"<b>La segunda, aritmética y en contra:</b> las cifras de medidas han bajado respecto de la semana pasada, de "
 f"305 a 302 y de 221 a 220, sin que haya habido ninguna notificación nueva. "
 f"<b>Las dos cautelas de siempre:</b> es <b>lo pedido por la Comisión, no lo impuesto</b>, y el tanto alzado es "
 f"<b>el importe más elevado de los dos</b>, nunca la suma del diario y del mínimo. "
 f"<b>Y la que convierte el dato en incentivo:</b> el contador se detiene <b>al transponer</b>, no al dictarse "
 f"sentencia. "
 f"<b>Primera comprobación obligatoria, hecha:</b> sigue sin haber sentencia, conclusiones ni auto en ninguno de "
 f"los dos asuntos, y la prueba de control sobre asuntos de 2021 a 2023 devuelve sentencias, conclusiones, autos y "
 f"resúmenes, de modo que el método ve lo que hay. "
 f"<b>Segunda comprobación, también hecha:</b> ningún aviso nuevo de recurso por incumplimiento en el Diario "
 f"Oficial serie C que invoque ninguna de las dos directivas ni DORA. "
 f"<b>La comparación europea sitúa la cifra española:</b> Irlanda {IE_DIARIO} diarios con mínimo de {IE_MINIMO}, "
 f"España {NIS2_DIARIO} con {NIS2_MINIMO}, Francia {FR_DIARIO} con {FR_MINIMO}. "
 f"<b>Y el dato que sigue siendo el más fuerte:</b> no existe ni un solo aviso de recurso por incumplimiento que "
 f"invoque DORA en toda la serie, y el predicado está vivo porque devuelve cientos de actos para otras normas.",
 'El aviso del <a href="http://data.europa.eu/eli/C/2026/5893/oj" @L>asunto C-1080/26, Diario Oficial serie C, '
 'C/2026/5893 de 16 de noviembre de 2026</a>, y el del '
 '<a href="http://data.europa.eu/eli/C/2026/3986/oj" @L>C-616/26, C/2026/3986 de 3 de agosto</a>. '
 'El paralelo irlandés, para la comparación: '
 '<a href="http://data.europa.eu/eli/C/2026/5892/oj" @L>C-1076/26, Comisión contra Irlanda</a>.',
 "<b>Dos correcciones a lo que este boletín publicó, y la primera es de la edición 014.</b> "
 "<b>El asunto «C-1089/26, Francia» no existe:</b> barridos uno a uno los avisos de recurso del tramo 1060 a 1099 "
 "del repositorio europeo, no hay ningún asunto francés, y el número que se publicó no corresponde a nada. "
 "<b>Y el candidato que se apuntó también es falso:</b> el C-1090/26 es una petición de decisión prejudicial "
 "danesa del Vestre Landsret sobre el impuesto de ingredientes del chocolate, sin ninguna relación. "
 "<b>El paralelo que sí existe es el irlandés:</b> el C-1076/26, Comisión contra Irlanda, publicado el mismo 16 de "
 "noviembre. "
 "<b>Lectura correcta, por tanto:</b> la Comisión decidió el 8 de julio de 2026 demandar a cuatro Estados y solo "
 "constan dos avisos publicados invocando NIS2, el español y el irlandés. "
 "<b>La segunda corrección es de la semana pasada y es de método:</b> la bajada de 305 a 302 y de 221 a 220 la "
 "damos como <b>hipótesis de reajuste interno del registro</b>, no como hecho. "
 "<b>El registro europeo no publica su histórico:</b> no hay forma de comprobar qué contenía la semana pasada, de "
 "modo que llamarlo «reindexación» sería atribuir al registro algo que no declara. "
 "<b>Lo que no cambia son los ausentes:</b> España e Irlanda en NIS2, y Bulgaria, España y Suecia en entidades "
 "críticas. "
 "<b>Y una laguna de alcance que se mantiene:</b> el buscador de jurisprudencia del Tribunal no es consultable de "
 "forma automatizada y su calendario judicial responde con navegación institucional y cero números de asunto, de "
 "modo que <b>una vista o una sentencia señaladas y no publicadas no se verían desde aquí</b>."),
]

ITEMS += [

("es", "Soberanía digital · Centros de datos · Régimen sancionador", True,
 "El cuadro sancionador de la soberanía digital de los centros de datos existe, llega a <b>5.000.000 de euros</b> "
 "y está en vigor desde el 22 de noviembre, pero <b>no es del 20 de marzo</b>: lo metió en noviembre un real "
 "decreto-ley de comercio de derechos de emisión",
 "<b>Pendiente número uno cerrado:</b> el artículo 10 del Real Decreto 1032/2026 remite, para los requisitos de "
 "soberanía digital, al Real Decreto-ley 7/2026, de 20 de marzo, y este boletín llevaba tres ediciones sin poder "
 "citar una cuantía porque ese cuadro no se había leído. "
 "<b>La razón de que no se encontrase:</b> no estaba en el texto original del Real Decreto-ley 7/2026, que solo "
 "preveía «la pérdida de los permisos de acceso y conexión y/o las penalizaciones, en los términos que "
 "reglamentariamente se determinen». "
 "<b>Se añadió como disposición adicional primera bis:</b> lo hizo la <b>disposición final quinta, apartado Dos, "
 "del Real Decreto-ley 41/2026, de 20 de noviembre</b>, publicado el 21 y en vigor el <b>22 de noviembre de "
 "2026</b>. "
 "<b>Y el vehículo explica el silencio:</b> ese real decreto-ley se titula «por el que se modifica la Ley 1/2005 "
 "por la que se regula el régimen del comercio de derechos de emisión de gases de efecto invernadero». "
 "<b>Entró en vigor el mismo día que el reglamento que lo invoca:</b> los tres identificadores son consecutivos en "
 "el mismo Boletín, 24437, 24438 y 24439. "
 "<b>Las cuantías, literales del apartado 8:</b> «hasta <b>5.000.000 de euros</b> las muy graves, de hasta "
 "<b>1.000.000 de euros</b> las graves y de hasta <b>100.000 euros</b> las leves». "
 "<b>Y hay multas coercitivas, que es lo que de verdad aprieta:</b> el apartado 3 permite imponer, previo "
 "apercibimiento, multas de <b>hasta 100.000 euros cada una, reiterables por lapsos de un mes</b> hasta que se "
 "cumpla la orden. "
 "<b>Tres órdenes posibles antes de la multa:</b> adoptar medidas correctoras en plazo, <b>limitar el alojamiento "
 "de nuevos sistemas de categoría ALTA</b> mientras persista el incumplimiento, y ordenar la <b>migración "
 "ordenada</b> de los sistemas afectados. "
 "<b>El tipo muy grave es el de la ubicación del dato:</b> el incumplimiento <b>reiterado o persistente</b> del "
 "deber de tratar, almacenar y transferir exclusivamente dentro de la Unión o del Espacio Económico Europeo los "
 "datos de los sistemas ENS de categoría ALTA. "
 "<b>Y la norma define los dos adjetivos:</b> reiterado es dos o más episodios distintos en doce meses, y "
 "persistente es no cesar en el plazo del requerimiento.",
 "<b>Porque es la primera cuantía citable</b> que este boletín puede dar sobre soberanía digital, y porque cambia "
 "la conversación con cualquier cliente que aloje sistemas ENS de categoría alta. "
 "<b>Dos puntos que el texto resuelve a favor del titular:</b> la obligación de ubicación solo muerde <b>desde que "
 "se le haya comunicado la categoría</b> del sistema, y su responsabilidad se limita a su <b>ámbito de control "
 "directo o contractual</b>. "
 "<b>El texto es expreso en eso:</b> «No responde de los sistemas, datos o decisiones de sus clientes sobre los "
 "que no tenga acceso ni control, salvo que conociera el incumplimiento y no adoptara las medidas a su alcance». "
 "<b>Y un punto que le perjudica, y es trabajo contractual en cadena:</b> el deber del apartado 2.e) obliga a "
 "<b>trasladar estas obligaciones a los contratos con clientes, proveedores y subcontratistas directos</b>, y su "
 "incumplimiento es infracción leve autónoma. "
 "<b>La exclusión de metadatos viene con cláusula antielusión:</b> no son datos protegidos los metadatos ni los "
 "datos de telemetría «que no incluyan datos de contenido», pero el artículo 3 del reglamento ya decía que el "
 "contenido conserva su consideración aunque se presente como metadato y que <b>cifrarlo no la modifica</b>. "
 "<b>La prescripción no es propia, es por remisión:</b> la disposición no fija plazos, su apartado 10 remite a las "
 "Leyes 39/2015 y 40/2015, y por tanto rige el artículo 30.1 de la Ley 40/2015, tres años las muy graves, dos las "
 "graves y seis meses las leves. "
 "<b>Hay regla de no bis in idem escrita:</b> no se sancionarán los hechos ya sancionados penal o "
 "administrativamente, «en particular conforme a la normativa de ciberseguridad o de protección de datos», cuando "
 "haya identidad de sujeto, hecho y fundamento. "
 "<b>Y hay garantías de procedimiento que conviene conocer:</b> las órdenes exigen audiencia previa del titular y "
 "de la entidad responsable de cada sistema, y las de limitación y migración se adoptan <b>en coordinación con esa "
 "entidad</b>.",
 'El <a href="https://www.boe.es/eli/es/rdl/2026/03/20/7/con" @L>texto consolidado del Real Decreto-ley 7/2026, '
 'de 20 de marzo</a>, donde vive hoy la disposición adicional primera bis. La norma que la introduce: '
 '<a href="https://www.boe.es/diario_boe/xml.php?id=BOE-A-2026-24438" @L>Real Decreto-ley 41/2026, de 20 de '
 'noviembre</a>, disposición final quinta, apartado Dos, y su '
 '<a href="https://www.boe.es/boe/dias/2026/11/21/pdfs/BOE-A-2026-24438.pdf" @L>PDF oficial del Boletín número '
 '290</a>, donde el corchete se ve en la página 158183. El reglamento que remite: '
 '<a href="https://www.boe.es/eli/es/rd/2026/11/20/1032/con" @L>Real Decreto 1032/2026, de 20 de noviembre</a>, '
 'artículo 10. Y la convalidación: '
 '<a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-25024" @L>Resolución de 26 de noviembre de 2026 '
 'del Congreso de los Diputados</a>.',
 "<b>Hay un corchete sin cerrar en el Boletín Oficial, y está justo donde más duele.</b> "
 "<b>El apartado 9 se publicó así, literalmente:</b> «Corresponderán a la persona titular de <b>[la Secretaría de "
 "Estado competente del Ministerio para la Transformación Digital y de la Función Pública]</b> dictar las órdenes "
 "del apartado 3, incoar los procedimientos sancionadores y resolverlos». "
 "<b>No es un artefacto de extracción:</b> se ha verificado por cuatro caminos, el XML del Boletín, la extracción "
 "de texto del PDF oficial, el texto consolidado y el <b>renderizado del PDF a imagen</b>, leyendo la página. "
 "<b>El preámbulo sí lo dice sin corchetes:</b> habla de «la atribución de competencias al Ministerio para la "
 "Transformación Digital y de la Función Pública», de modo que la intención está clara. "
 "<b>Y no hay corrección de errores:</b> las referencias posteriores de la norma contienen una sola entrada, la de "
 "convalidación, de modo que a día de hoy el marcador sigue vivo dieciséis días después. "
 "<b>Qué significa para un cliente:</b> que el precepto que designa al órgano sancionador de la soberanía digital "
 "tiene un marcador de redacción sin resolver, y eso es materia de alegación para cualquier expedientado. "
 "<b>El régimen tampoco está cerrado por otro lado:</b> los seis deberes del apartado 2 van «en los términos y con "
 "las excepciones que se establezcan reglamentariamente», y las «condiciones reglamentarias» del soporte desde "
 "terceros países <b>no constan dictadas</b>. "
 "<b>Consecuencia que hay que decir con honradez:</b> mientras no se dicten, el tipo grave que castiga incumplir "
 "esas condiciones es de difícil aplicación, y no se puede prometer a un cliente un régimen cerrado. "
 "<b>Lo que sí está cerrado es el riesgo de caducidad:</b> el real decreto-ley quedó convalidado por la Diputación "
 "Permanente el 26 de noviembre, de modo que el cuadro no se cae por el artículo 86.2 de la Constitución. "
 "<b>Y la regla de método que sale de aquí:</b> cuando una norma remita a otra para el régimen sancionador, hay "
 "que abrir el <b>texto consolidado y su detalle de versiones por bloque</b>, porque el texto original engaña por "
 "omisión y el consolidado sin versiones engaña por anacronismo."),

("es", "Boletín Oficial · Sección III · Sector energético", True,
 "El único documento de toda la semana con obligaciones de ciberseguridad nuevas y nominadas impone a "
 "comercializadoras y operadores petrolíferos un <b>deber de notificar incidentes «sin demora injustificada»</b>, "
 "y está en la sección III",
 "<b>Es una resolución, no una ley:</b> la Resolución de 27 de noviembre de 2026 de la Secretaría de Estado de "
 "Energía aprueba el procedimiento de funcionamiento de la plataforma electrónica del sistema de certificados de "
 "ahorro energético. "
 "<b>Publicada el 4 de diciembre</b> en el Boletín número 301, sección III, páginas 166065 a 166105, con entrada "
 "en vigor el <b>1 de enero de 2027</b>. "
 "<b>Tiene un apartado 6.3 titulado «Aspectos de ciberseguridad»</b> y un 6.3.1 de obligaciones de los agentes, y "
 "eso es lo que la convierte en asunto de este boletín. "
 "<b>Los sujetos obligados son privados:</b> comercializadoras de gas y de electricidad, operadores de productos "
 "petrolíferos al por mayor y operadores de gases licuados del petróleo al por mayor, más los sujetos delegados. "
 "<b>El deber de notificación, literal:</b> «Comunicar al gestor de la plataforma, <b>sin demora injustificada y "
 "tan pronto como tengan conocimiento de ello</b>, cualquier incidente de seguridad, sospecha de compromiso de "
 "credenciales o certificados, acceso no autorizado, pérdida de información o cualquier otra circunstancia que "
 "pueda afectar a la seguridad de la plataforma». "
 "<b>Y el resto son controles de acceso reconocibles:</b> custodia exclusiva de credenciales y claves privadas en "
 "ubicaciones protegidas, actualizaciones de seguridad y protección frente a programas maliciosos en los equipos "
 "de acceso, inventario actualizado de usuarios y sistemas autorizados, y revocación de permisos cuando un usuario "
 "deje de estar autorizado. "
 "<b>Con una consecuencia operativa con filo:</b> el apartado 6.4 permite al gestor de la plataforma "
 "<b>restringir el acceso</b> al agente que ponga en riesgo su funcionamiento o el acceso del resto.",
 "<b>Porque es un deber de notificación de incidentes que no viene de NIS2 ni del Reglamento General de Protección "
 "de Datos</b>, y que un responsable de cumplimiento no tiene en su matriz de plazos. "
 "<b>Es privado y contractualizado:</b> se notifica al gestor de la plataforma, no a una autoridad, por "
 "habilitación del artículo 11 del Real Decreto-ley 7/2026. "
 "<b>Se suma, no sustituye:</b> conviven con los plazos del artículo 33 del Reglamento General de Protección de "
 "Datos y, el día que España transponga, con los del artículo 23 de NIS2. "
 "<b>Y la redacción del plazo es la del Reglamento, sin número de horas:</b> «sin demora injustificada», lo que "
 "deja la carga de justificar la demora en el agente y no en el gestor. "
 "<b>Lo accionable para un cliente del sector:</b> a 25 días de la entrada en vigor hace falta tener designado "
 "quién comunica, por qué canal y en qué plazo interno, y tener el inventario de usuarios autorizados al día. "
 "<b>Y hay un segundo acto español de gobernanza del ENS en el mismo Boletín</b>, que sirve de plantilla: la "
 "Autoridad Portuaria de Málaga publicó el 1 de diciembre la delegación en su presidente de la competencia para "
 "designar a <b>los responsables previstos en el Esquema Nacional de Seguridad</b> y los demás roles de seguridad. "
 "<b>Con una reserva que conviene copiar:</b> quedan excluidas de la delegación las modificaciones que afecten a "
 "«la estructura esencial del gobierno de la seguridad», a las funciones fundamentales del comité o al contenido "
 "sustancial de la política. "
 "<b>Y recuerda algo que muchos no saben:</b> la delegación de la competencia para designar responsables del ENS "
 "<b>se publica en el Boletín Oficial del Estado</b>, por el artículo 9.3 de la Ley 40/2015.",
 'La <a href="https://www.boe.es/diario_boe/xml.php?id=BOE-A-2026-25540" @L>Resolución de 27 de noviembre de 2026 '
 'de la Secretaría de Estado de Energía</a>, apartados 6.3, 6.3.1 y 6.4. Y la '
 '<a href="https://www.boe.es/diario_boe/xml.php?id=BOE-A-2026-25273" @L>Resolución de 29 de octubre de 2026 de '
 'la Autoridad Portuaria de Málaga</a> sobre delegación de competencias.',
 "<b>La lección de método de la semana, y sube de categoría.</b> "
 "<b>Los dos hallazgos normativos reales están en la sección III:</b> la resolución de energía y la delegación "
 "portuaria, y la sección I <b>no contiene ni uno</b>. "
 "<b>Un barrido que solo mirase la sección I</b> se habría ido con las manos vacías y habría publicado «semana sin "
 "novedad normativa», que es falso. "
 "<b>En ciberseguridad española la sección III es la sección principal</b>, no la excepción, y así queda fichado. "
 "<b>Y hay un tercer documento del Boletín que no es normativo pero es una referencia de mercado dura:</b> el "
 "anuncio de formalización del contrato de certificación conjunta del Esquema Nacional de Seguridad y de la ISO/IEC "
 "27001:2022 en el Ministerio de Sanidad. "
 "<b>El precio es público:</b> <b>5.687,50 euros</b>, adjudicado a AENOR CONFIA el 21 de noviembre, con dos ofertas "
 "recibidas y las dos de pequeña y mediana empresa. "
 "<b>Y el reparto de ponderaciones también:</b> 60 % precio, 15 % experiencia adicional del auditor jefe del ENS, "
 "15 % la del auditor jefe de la ISO 27001, y 5 % más 5 % los dos plazos de entrega. "
 "<b>Sirve para dos cosas:</b> calibrar una propuesta y explicarle a un cliente por qué una adjudicación de "
 "auditoría se decide en precio."),
]

ITEMS += [

("es", "CCN · CCN-STIC 863 y 8001 · CPSTIC · Postcuántico", True,
 "El Centro Criptológico Nacional publica cinco cosas en la ventana, y dos son guías nuevas: una de <b>uso seguro "
 "de la IA en el marco del ENS</b> con criterios de aplicabilidad para <b>30 medidas del anexo II</b>, y otra que "
 "proyecta el ENS hacia fuera",
 "<b>La primera es la CCN-STIC 863</b>, «Uso seguro de los sistemas de inteligencia artificial en el marco del "
 "ENS», publicada el <b>2 de diciembre de 2026</b>. "
 "<b>Lo que trae y es lo que un cliente necesita:</b> inventario de activos de IA separando datos, software y "
 "modelos, infraestructura, supervisión y cadena de valor, clasificación y gestión de riesgos conforme al "
 "Reglamento de IA, y marco de gobierno con supervisión humana, transparencia, trazabilidad y mitigación de "
 "sesgos. "
 "<b>Y el núcleo operativo:</b> criterios de aplicabilidad para <b>30 medidas de seguridad del anexo II del "
 "ENS</b> y una matriz de escenarios, con dos casos de uso desarrollados, un asistente normativo y un sistema "
 "autónomo de evaluación de competencias, «incluyendo la distribución de tareas entre la entidad y sus "
 "proveedores». "
 "<b>La frase que hay que citar, porque evita vender obligaciones inexistentes:</b> la guía facilita la adopción "
 "de la IA «<b>sin modificar el catálogo de medidas de seguridad del ENS ni su régimen de exigibilidad</b>». "
 "<b>No confundirla con las de IA ofensiva:</b> complementa, y no sustituye, la CCN-CERT BP/36 y la CCN-STIC 861, "
 "que van de la IA usada <b>contra</b> la entidad; la 863 va de la IA que usa la propia entidad. "
 "<b>La segunda es la CCN-STIC 8001</b>, «ENS 360», publicada el <b>3 de diciembre</b>, con serie de numeración "
 "nueva y disponible en español y en inglés. "
 "<b>Su interés real es la correspondencia:</b> cubre la aplicación del ENS en la contratación pública, los "
 "servicios externalizados y la cadena de suministro, y su relación con los marcos europeos e internacionales, "
 "<b>NIS2 y las normas ISO incluidas</b>. "
 "<b>Y hay catálogo nuevo:</b> el CPSTIC incorporó el 4 de diciembre 18 productos cualificados, 70 aprobados y un "
 "servicio nuevo de conformidad y gobernanza, con casi todos los aprobados contando ya con aprobación para "
 "<b>DIFUSIÓN LIMITADA y NATO RESTRICTED</b>.",
 "<b>Porque es el entregable con más valor inmediato de la semana para un cliente con ENS y un sistema de IA.</b> "
 "<b>Resuelve la pregunta que llega siempre:</b> si meto un asistente de IA en un sistema certificado, qué medidas "
 "del anexo II me aplican y cómo se reparten con el proveedor. "
 "<b>Y la responde sin inventar obligaciones:</b> la propia guía declara que no modifica el catálogo ni el régimen "
 "de exigibilidad, de modo que lo que hace es interpretar, no ampliar. "
 "<b>La 8001 sirve para otra conversación:</b> la del cliente que tiene ENS y le piden NIS2 o ISO 27001, porque "
 "pone por escrito las correspondencias y el encaje en cadena de suministro. "
 "<b>Y hay una quinta publicación que es la más delicada de citar:</b> la nota del CCN del <b>4 de diciembre</b> "
 "sobre criptografía postcuántica e IA. "
 "<b>Su valoración es tranquilizadora y coincide con las de fuera:</b> las investigaciones publicadas «son "
 "principalmente <b>teóricas</b> y <b>no representan una amenaza inmediata</b>» para los sistemas de cifrado, y "
 "los propios investigadores señalan que el resultado no supone una vulnerabilidad práctica. "
 "<b>Los hitos españoles que da son tres:</b> gobernanza, políticas e inventario inicial de activos "
 "criptográficos <b>antes de mayo de 2027</b>, migración de los sistemas de riesgo alto <b>antes de finales de "
 "2030</b>, y riesgo medio y, <b>cuando sea viable</b>, bajo, antes de finales de 2035. "
 "<b>Y un dato de comparación que vale una línea en una propuesta:</b> España fija finales de 2030 para el riesgo "
 "alto y el servicio británico fija 2031 para sus acciones de máxima prioridad, de modo que los dos calendarios "
 "son prácticamente el mismo.",
 'La nota de la <a href="https://www.ccn.cni.es/index.php/es/actualidad-ccn/1416-el-centro-criptologico-nacional-'
 'publica-una-nueva-guia-para-el-uso-seguro-de-la-inteligencia-artificial-en-el-marco-del-ens" @L>CCN-STIC 863, '
 'de 2 de diciembre de 2026</a>, y la de la '
 '<a href="https://www.ccn.cni.es/index.php/es/actualidad-ccn/1417-el-ccn-publica-una-nueva-guia-que-ofrece-una-'
 'vision-integral-del-esquema-nacional-de-seguridad-y-su-proyeccion-internacional" @L>CCN-STIC 8001, ENS 360, de '
 '3 de diciembre</a>, con su espacio en <a href="https://ens.ccn.cni.es/ens-360/" @L>ens.ccn.cni.es/ens-360</a>. '
 'La actualización del catálogo en <a href="https://www.cpstic.ccn.cni.es" @L>cpstic.ccn.cni.es</a>. Y la nota '
 'postcuántica del <a href="https://www.ccn.cni.es/index.php/es/actualidad-ccn/1419-el-ccn-pide-mantener-el-ritmo'
 '-de-la-transicion-postcuantica-los-avances-recientes-en-ia-no-cambian-el-riesgo-actual-pero-refuerzan-la-'
 'necesidad-de-planifica" @L>4 de diciembre</a>.',
 "<b>Aviso de cita sobre la nota postcuántica, y corrige a este boletín.</b> "
 "<b>La hoja de ruta del 19 de noviembre declara expresamente que «no crea por sí misma obligaciones "
 "jurídicas»</b> y enuncia sus hitos en condicional, «deberían estar establecidos». "
 "<b>La nota del 4 de diciembre los enuncia en infinitivo y no reproduce esa cláusula</b>, de modo que quien cite "
 "los hitos desde la nota los endurece sin querer. "
 "<b>La propia nota sí los relativiza, pero por el otro lado:</b> los llama «<b>las fechas propuestas</b>» y "
 "advierte de que, ante una emergencia cuántica, «pueden <b>necesitar ser adelantadas</b>», recomendando avanzar "
 "«sin dilación». "
 "<b>Y eso obliga a corregir un matiz de la edición pasada:</b> se escribió que el hito de 2035 «también cubre el "
 "riesgo bajo», y es más flojo que eso, porque el riesgo bajo entra «<b>cuando sea viable</b>» y no sin "
 "condición. "
 "<b>Regla para citarlos:</b> si se publican los hitos como plazos, hay que decir de dónde salen y que la hoja de "
 "ruta no crea obligaciones; si se citan desde la nota, hay que advertir que la formula de otro modo que el "
 "documento. "
 "<b>Y un dato que está sin leer y hay que decirlo:</b> las dos guías nuevas se han localizado y fechado en el "
 "canal del organismo, pero <b>no se han descargado</b>, de modo que los «criterios de aplicabilidad para 30 "
 "medidas» se dan como los anuncia el propio Centro y no contados una a una. "
 "<b>Pendiente declarado para la próxima edición:</b> abrir la CCN-STIC 863 entera y enumerar las treinta."),

("es", "Elecciones del 29N · Gobierno en funciones · Transposición", True,
 "El reparto provisional de escaños ya es publicable, <b>PP y VOX suman 184 sobre una mayoría absoluta de 176</b>, "
 "y la vía ordinaria para transponer sigue cerrada hasta que las Cámaras se constituyan el 23 de diciembre",
 "<b>La edición pasada no publicó el reparto</b> porque el portal oficial no respondía, y lo dejó declarado como "
 "«no reconfirmado en fuente primaria». "
 "<b>Esta semana sí se ha podido:</b> el portal del Ministerio del Interior es alcanzable, pero no por la ruta que "
 "se probaba, sino entrando por el índice de la Junta Electoral Central. "
 "<b>El dato lleva su propio sello temporal:</b> «Refrescar datos <b>03:12 del 30 de noviembre de 2026</b>», "
 "rótulo «Resultados provisionales» y totalizado del <b>99,99 %</b>. "
 "<b>El reparto del Congreso, con la variación que publica el propio portal:</b> PP 132 con cinco menos, PSOE 116 "
 "con cinco menos, VOX 52 con diecinueve más, ERC 11, FA 9, EH Bildu 7, JxCat 5, Adelante Andalucía 4, "
 "Compromís-EUPV-Podem-ERPV 3, BNG 3, EAJ-PNV 3, CCa 2, UPN-PP 2 y Aramés-EU-MS 1. "
 "<b>Suma comprobada, 350</b>, con participación del <b>79,52 %</b> y 28.593.848 votantes. "
 "<b>La aritmética que importa para este boletín, y es nuestra:</b> PP más VOX dan <b>184</b>, ocho por encima de "
 "la mayoría absoluta de 176. "
 "<b>El Gobierno sigue en funciones, y consta en fuente primaria:</b> la referencia del Consejo de Ministros del 1 "
 "de diciembre habla de «se solicita al <b>presidente del Gobierno en funciones</b>» la interposición de un "
 "recurso de inconstitucionalidad. "
 "<b>Y el Consejo del 1 de diciembre no llevó nada de ciberseguridad:</b> barrida la referencia completa con "
 "límite de palabra, cero en ciberseguridad, NIS2, DORA, entidades críticas, Esquema Nacional de Seguridad, CCN e "
 "INCIBE.",
 "<b>Porque cierra el pronóstico que este boletín viene estrechando desde octubre</b>, y ahora con las dos mitades "
 "puestas y un dato de aritmética parlamentaria encima. "
 "<b>La mitad que bloquea:</b> los tres proyectos que importaban caducaron el 6 de octubre, están publicados como "
 "caducados en el boletín de la Cámara del 4 de noviembre, y relanzarlos exige Cámaras constituidas, Gobierno "
 "nuevo y empezar de cero. "
 "<b>Eso sitúa cualquier ley ordinaria no antes del segundo semestre de 2027</b>, con 2028 como caso central. "
 "<b>La mitad que habilita:</b> el circuito del real decreto-ley funciona con las Cámaras disueltas, incluido su "
 "control por la Diputación Permanente, y lleva nueve usos desde la disolución del 6 de octubre. "
 "<b>La frase que conviene llevar a un cliente sigue siendo la misma:</b> no es falta de instrumento, es falta de "
 "decisión. "
 "<b>Y la novedad de esta semana la refuerza:</b> el cuadro sancionador de la soberanía digital ha entrado "
 "precisamente por esa vía, dentro de un real decreto-ley, lo que demuestra que el canal está operativo para "
 "materia de ciberseguridad. "
 "<b>Un matiz jurídico que hay que seguir dando con honradez:</b> el artículo 21.5 de la Ley 50/1997 <b>no "
 "incluye</b> la aprobación de reales decretos-leyes entre las facultades prohibidas al Gobierno en funciones. "
 "<b>No la prohíbe, pero tampoco la autoriza:</b> el apartado 21.3 somete cualquier otra medida a casos de "
 "urgencia debidamente acreditados o razones de interés general, y <b>no se ha podido verificar en fuente primaria "
 "ningún criterio del Consejo de Estado ni jurisprudencia constitucional</b> al respecto. "
 "<b>Cero reales decretos-leyes nuevos en la ventana</b>, con prueba de control positiva: el mismo método aplicado "
 "al Boletín del 21 de noviembre detecta los dos que sí existen, de modo que la serie estatal sigue en el 45/2026.",
 'El <a href="https://resultados.29neleccionesgenerales.es/" @L>portal de resultados del Ministerio del '
 'Interior</a>, al que se llega por el <a href="https://www.juntaelectoralcentral.es/cs/jec/inicio" @L>índice de '
 'la Junta Electoral Central</a>. El <a href="https://www.boe.es/eli/es/rd/2026/10/05/806" @L>Real Decreto '
 '806/2026, de 5 de octubre</a>, artículo 5, con las sesiones constitutivas. La '
 '<a href="https://www.boe.es/buscar/act.php?id=BOE-A-1997-25336" @L>Ley 50/1997 del Gobierno</a>, artículo 21. '
 'Y la <a href="https://www.lamoncloa.gob.es/consejodeministros/referencias/Paginas/2026/20261201-referencia-'
 'rueda-de-prensa-ministros.aspx" @L>referencia del Consejo de Ministros de 1 de diciembre de 2026</a>.',
 "<b>Tres reservas que van con el dato, y la primera es la que lo acota.</b> "
 "<b>Son resultados provisionales del escrutinio de mesa:</b> el escrutinio general lo hacen las Juntas "
 "Electorales Provinciales y la <b>proclamación de electos es posterior</b>, de modo que el reparto puede moverse "
 "en provincias ajustadas con el voto de residentes en el exterior. "
 "<b>El Boletín Oficial no publicó ni escrutinio ni proclamación en la ventana:</b> barrido el texto íntegro de "
 "las 194 normas de las secciones I y III, cero en junta electoral, escrutinio y proclamación de electos. "
 "<b>Y hay prueba de control de que el barrido alcanza la materia:</b> sí encuentra cuatro anuncios de "
 "contratación de material electoral, papeletas, actas y transporte. "
 "<b>La Junta Electoral Central no celebró sesión en la ventana:</b> la última fue la del 29 de noviembre, y su "
 "acuerdo 502/2026 de ese día es un «recordatorio a las Juntas Electorales Provinciales de la forma de proceder "
 "para la realización del <b>escrutinio general</b>». "
 "<b>O sea que el 29 de noviembre el escrutinio general ni había empezado</b>, lo que confirma por sí solo que "
 "cualquier reparto de hoy es provisional. "
 "<b>De formación de Gobierno no hay nada en fuente primaria:</b> ni rondas de consultas, ni candidato propuesto, "
 "ni fecha de investidura. <b>No reconfirmado en fuente primaria esta semana</b>, y lo único localizable es prensa, "
 "que esta edición no usa para fechar. "
 "<b>Y una corrección de método que conviene generalizar:</b> el camino al portal electoral se encontró entrando "
 "por un índice oficial y no construyendo la dirección por patrón, que es exactamente la lección que este boletín "
 "ya tenía escrita para las referencias del Consejo de Ministros."),
]

ITEMS += [

("es", "Registro del ENS · Captura del 7 de diciembre, 08:33 UTC", False,
 "El registro de certificaciones del ENS <b>baja 108 certificados en una semana</b>, y el desglose dice que no es "
 "desgaste general: las tres categorías suben 54 y lo que cae son los <b>perfiles de cumplimiento específico, 162 "
 "menos</b>",
 "<b>Cifra con hora, porque es un contador vivo:</b> capturado el <b>7 de diciembre de 2026 a las 08:33:39 "
 "UTC</b> en el registro de gobernanza, que es el que este boletín cita siempre. "
 "<b>El total pasa de 3.422 a 3.314</b>, ciento ocho menos en siete días. "
 "<b>Pero el desglose lo desmonta como tendencia:</b> básica sube de 74 a 77, media queda en 1.912 y alta en "
 "1.081, de modo que las tres categorías suman 3.070 frente a 3.016, cincuenta y cuatro más. "
 "<b>Y los perfiles de cumplimiento específico caen de 406 a 244</b>, ciento sesenta y dos menos, que es lo que "
 "explica el signo del total. "
 "<b>Medición doble e independiente, como manda el método:</b> el contador servido en la página y el recuento de "
 "registros en los servicios de datos del propio registro dan exactamente lo mismo, 3.314, 77, 1.912, 1.081 y "
 "244. "
 "<b>Hay una aritmética del propio registro que conviene declarar y no resolver:</b> el desglose por categoría no "
 "reparte los perfiles y el desglose por tipo de organismo sí, de modo que uno suma 3.070 más 244 y el otro suma "
 "3.314 directamente. "
 "<b>Son dos cortes distintos del mismo universo</b> y la página no lo advierte.",
 "<b>Porque es la cifra con la que se mide la adopción del ENS</b> y la que un cliente cita en una propuesta, y "
 "porque este boletín ha publicado dos lecturas contradictorias en tres semanas. "
 "<b>La serie completa es esta:</b> 3.415, luego 3.422 el 30 de noviembre, y 3.314 hoy. "
 "<b>No se publique «el registro sube» como tendencia:</b> en tres mediciones ha hecho dos movimientos de signo "
 "contrario, y el componente volátil está localizado. "
 "<b>Lo defendible es esto:</b> la caída no es de certificados vencidos en bloque, porque las tres categorías "
 "crecen; es una reclasificación o una expiración concentrada en los perfiles de cumplimiento específico. "
 "<b>No se afirma la causa:</b> ninguno de los dos portales publica la definición de su contador. "
 "<b>Y la refutación de la hipótesis del desfase queda reforzada con una prueba mejor:</b> el contador de portada "
 "del portal del ENS marca <b>3.580, exactamente el mismo número que hace una semana</b>, con desglose idéntico, "
 "mientras el registro se ha movido en ciento ocho. "
 "<b>Un contador que no varía en siete días no puede ser el mismo contador con retraso</b>, y el cruce por "
 "categorías vuelve a dar signos opuestos: el registro va por encima en media y en alta y por debajo en básica y "
 "en perfiles. "
 "<b>La regla se mantiene, por tanto:</b> citar siempre el registro de gobernanza y con hora de captura.",
 'El <a href="https://gobernanza.ccn-cert.cni.es/certificados" @L>registro de certificaciones del ENS</a> del '
 'portal de gobernanza del CCN-CERT, que es el que hay que citar, y no el contador de portada del portal del ENS.',
 "<b>Pendiente que deja esta medición:</b> si la caída de los perfiles de cumplimiento específico continúa, hay "
 "una historia; si rebota, era un artefacto de carga. "
 "<b>Hacen falta dos mediciones más</b> antes de escribir nada sobre la causa."),

("es", "INCIBE-CERT · Rutas vivas localizadas · Bitácora", False,
 "Localizadas las dos rutas vivas del INCIBE-CERT que este boletín llevaba dos ediciones buscando, y en la "
 "bitácora está el <b>primer relato oficial español y fechado</b> del incidente de la Comisión Europea",
 "<b>El error era de nivel, no de nombre:</b> las dos cadenas que este boletín tenía fichadas eran correctas y "
 "conviven, y lo que faltaba era el segmento intermedio. "
 "<b>El índice de la bitácora está bajo publicaciones:</b> la ruta viva es `/incibe-cert/publicaciones/bitacora-"
 "ciberseguridad`, con su propio canal. "
 "<b>Y las fichas cuelgan de la otra cadena:</b> `/incibe-cert/publicaciones/bitacora-de-seguridad/` más el "
 "identificador de la entrada. "
 "<b>Los avisos industriales también están localizados:</b> `/incibe-cert/alerta-temprana/avisos-sci`, con canal "
 "propio, después de dos ediciones declarados como no alcanzados. "
 "<b>La entrada que vale la pena es del 3 de diciembre:</b> «Filtración de datos personales de usuarios de EU "
 "Academy», y es el primer relato oficial español del caso de la Comisión. "
 "<b>Lo que fija, y no lo fijaba nadie en español:</b> que la Comisión «detectó el 22 de octubre de 2026 una "
 "campaña de ciberataques contra sus sistemas, cuya investigación confirmó posteriormente la afectación de EU "
 "Academy», y que <b>no se ha precisado la fecha del acceso</b>. "
 "<b>Y tres datos operativos:</b> que la institución <b>informó al Supervisor Europeo de Protección de Datos</b>, "
 "que el 23 de noviembre comunicó la brecha por un aviso en la web de la plataforma <b>sin enviar notificaciones "
 "individuales por correo</b>, y que la plataforma prevé una versión nueva para el <b>14 de enero de 2027</b>. "
 "<b>Hay una segunda entrada, del 1 de diciembre:</b> «Detención en Burgos por presunta vinculación con "
 "NoName057(16)», que data la detención el 17 de noviembre.",
 "<b>Porque desbloquea una fuente primaria española</b> que este boletín necesitaba y que llevaba dos ediciones "
 "declarada como laguna, y porque lo que hay dentro vale por sí mismo. "
 "<b>El caso de la Comisión se venía sosteniendo solo con prensa:</b> ahora hay un relato de un equipo de "
 "respuesta nacional, fechado, que confirma la cadena y además dice qué <b>no</b> se ha precisado. "
 "<b>Y en avisos industriales hay volumen:</b> nueve en la ventana, todos marcados con importancia crítica, de "
 "B&amp;R, Helmholz, MB connect line, ABB con dieciocho vulnerabilidades, Semtech, Phoenix Contact, el conjunto de "
 "herramientas DICOM de OFFIS, Innovar Healthcare y Weidmueller. "
 "<b>Un dato de taxonomía que merece seguimiento propio:</b> el filtro temático de esos avisos industriales "
 "incluye ya las etiquetas «<b>NIS2</b>», «Resiliencia», «<b>Entidad esencial</b>» y «<b>Entidad importante</b>». "
 "<b>Es decir que el equipo de respuesta español está clasificando avisos por categoría de entidad de NIS2 antes "
 "de que España transponga la directiva</b>, lo que es una señal de preparación que no está en ninguna norma.",
 'El índice de la <a href="https://www.incibe.es/incibe-cert/publicaciones/bitacora-ciberseguridad" @L>bitácora de '
 'ciberseguridad del INCIBE-CERT</a>, y los <a href="https://www.incibe.es/incibe-cert/alerta-temprana/avisos-sci" '
 '@L>avisos de sistemas de control industrial</a>, las dos rutas con canal propio.',
 "<b>Dos reservas de alcance, y la primera limita el recuento.</b> "
 "<b>Los nueve avisos industriales son los de la primera página:</b> no se ha podido recorrer la paginación, de "
 "modo que el número de la ventana es «<b>al menos nueve</b>» y no nueve. "
 "<b>Y la página siguiente del listado general de avisos devolvió error de servidor</b>, de modo que <b>no se "
 "puede afirmar nada sobre lo que el INCIBE-CERT publicara el 30 de noviembre</b>. "
 "<b>La huella de inalcanzabilidad ha cambiado y la que este boletín tenía ya no sirve:</b> el método fijaba una "
 "página de error de 258.664 bytes servida con código 200, y hoy se han medido <b>258.681</b>, diecisiete bytes "
 "más. "
 "<b>No comparar por tamaño exacto:</b> el criterio robusto es el enlace canónico a la página 404 en la cabecera y "
 "el texto «No se ha encontrado la página solicitada». "
 "<b>Y hay una huella nueva distinta:</b> para algunas herramientas el sitio devuelve ahora código 200 con "
 "<b>245 bytes</b> y el título «Request Rejected», que es bloqueo de cortafuegos al captador y no ruta muerta. "
 "<b>Son dos cosas distintas y hay que distinguirlas:</b> el bloqueo es fuente no alcanzada, y la página de error "
 "de Drupal con «Página no encontrada» es ruta equivocada con fuente alcanzada."),
]

ITEMS += [

("eu", "Suecia · SFS 2026:2139 y 2026:2143 · Entidades críticas y NIS2", True,
 "Suecia promulgó el 3 de diciembre su ley de entidades críticas y, en la misma tanda, decidió que <b>ser "
 "designado entidad crítica mete automáticamente en NIS2 y en la categoría esencial</b>; pero aprobar y promulgar "
 "no es notificar, y España sigue acompañada de Bulgaria <b>y de Suecia</b>",
 "<b>Ya es derecho positivo y tiene número:</b> es la <b>Lag (2026:2139) om motståndskraft hos kritiska "
 "verksamhetsutövare</b>, con la cabecera del boletín oficial sueco declarando «promulgada el <b>3 de diciembre de "
 "2026</b>» y «publicada el <b>4 de diciembre</b>». "
 "<b>Y la entrada en vigor ya no va en condicional:</b> el articulado dice «esta ley entra en vigor el <b>1 de "
 "enero de 2027</b>», en indicativo, donde la edición pasada solo podía citar un «se propone que entre en vigor». "
 "<b>Es un paquete de diez normas promulgadas el mismo día</b>, con la ley principal, el reglamento que designa "
 "autoridades y ocho modificaciones de leyes y reglamentos existentes. "
 "<b>La decisión de diseño más interesante de la semana en toda la Unión está en una de esas modificaciones:</b> "
 "la SFS 2026:2143 introduce un artículo nuevo en la ley sueca de ciberseguridad que dice que «la ley se aplica "
 "también al operador que haya sido identificado como operador crítico» conforme a la ley de entidades críticas. "
 "<b>Y la clasifica en el escalón más severo:</b> reescribe la lista de «operador esencial» para añadir un punto "
 "nuevo que remite precisamente a ese artículo. "
 "<b>Traducido al efecto práctico:</b> en Suecia, la designación como entidad crítica por la directiva de "
 "entidades críticas <b>arrastra automáticamente a NIS2 y a la categoría esencial</b>, que es la del régimen más "
 "severo. "
 "<b>No es una pasarela ni una remisión:</b> es una regla de clasificación automática, y es la primera vez que un "
 "Estado la escribe así. "
 "<b>Las obligaciones suecas, leídas en el articulado:</b> notificación de incidentes en <b>24 horas</b> con "
 "informe completo en un mes, y evaluación de riesgos documentada y actualizada al menos cada cuatro años. "
 "<b>Con un diferimiento que modera la alarma:</b> la evaluación de riesgos se retrasa <b>nueve meses</b> y las "
 "medidas de resiliencia y la notificación <b>diez meses</b> desde que cada operador recibe la notificación de su "
 "designación. "
 "<b>Y las multas, literales:</b> entre un suelo de <b>5.000 coronas</b> y, para operador privado, el más alto de "
 "el <b>2 % del volumen de negocios anual mundial</b> y un importe en coronas equivalente a <b>10.000.000 de "
 "euros</b>; para operador público, 10.000.000 de coronas.",
 "<b>Porque es el mejor contraste disponible para explicar a un cliente multinacional</b> por qué el perímetro "
 "sueco y el español no van a coincidir, y porque el techo sueco dice algo que la directiva no dice. "
 "<b>Observación propia, no del texto:</b> ese techo del 2 % o diez millones es exactamente el del artículo 34.4 "
 "de NIS2 para entidades esenciales, que la directiva de entidades críticas <b>no impone</b>. "
 "<b>Suecia ha importado el techo de NIS2 al incumplimiento de entidades críticas</b>, y eso es una elección "
 "nacional, no una exigencia europea. "
 "<b>Y la clasificación automática tiene consecuencia inmediata de inventario:</b> una empresa designada crítica "
 "en Suecia no tiene que preguntarse si además está en NIS2, porque lo está, y como esencial. "
 "<b>España no ha hecho ninguna de las dos elecciones</b>, porque no ha transpuesto ninguna de las dos directivas, "
 "y ahí está la conversación con el cliente. "
 "<b>Las autoridades suecas de supervisión quedan repartidas por sector</b>, con la agencia de energía, la de "
 "transportes, el supervisor financiero para banca e infraestructura de mercados, dos autoridades distintas para "
 "sanidad, la agencia de alimentación para agua y alimentos, la de digitalización para infraestructura digital, "
 "seis gobiernos provinciales para administración pública y la autoridad de defensa civil para espacio. "
 "<b>Y esa última es el punto de contacto único</b> del artículo 9.2 de la directiva, hace la evaluación nacional "
 "de riesgos y es quien canaliza hacia la Comisión. "
 "<b>Dos exclusiones del ámbito que conviene conocer:</b> quedan fuera, por la parte afectada de su actividad, "
 "banca, infraestructura de los mercados financieros e infraestructura digital, y hay regla de equivalencia si "
 "otra norma nacional da efecto al menos equivalente.",
 'El texto auténtico de la <a href="https://svenskforfattningssamling.se/sites/default/files/sfs/2026-12/'
 'SFS2026-2139.pdf" @L>Lag (2026:2139) om motståndskraft hos kritiska verksamhetsutövare</a>, con sus dos fechas '
 'en la cabecera. Y la modificación que hace automática la clasificación: '
 '<a href="https://svenskforfattningssamling.se/sites/default/files/sfs/2026-12/SFS2026-2143.pdf" @L>SFS '
 '2026:2143, Lag om ändring i cybersäkerhetslagen (2025:1506)</a>. El escrito del Parlamento al Gobierno: '
 '<a href="https://www.riksdagen.se/sv/dokument-och-lagar/dokument/riksdagsskrivelse/_HE0K40/" @L>Riksdagsskrivelse '
 '2026/27:40, de 25 de noviembre de 2026</a>.',
 "<b>La frase que NO se puede publicar, y este boletín estuvo a punto.</b> "
 "<b>«España se queda sola con Bulgaria» es falsa hoy:</b> Suecia ha promulgado, pero <b>no ha notificado</b>, y "
 "en el registro europeo España sigue acompañada de Bulgaria <b>y de Suecia</b>. "
 "<b>Promulgar no es notificar, y el contador de la Comisión no se ha movido:</b> la última notificación de "
 "entidades críticas sigue siendo la danesa del 1 de octubre. "
 "<b>Prueba de control de que el cero sueco es real:</b> Suecia sí aparece en NIS2 con trece medidas notificadas, "
 "de modo que su canal funciona y lo que falta es el acto. "
 "<b>La frase será cierta el día que notifique</b>, previsiblemente no antes de enero, y eso es lo que hay que "
 "vigilar. "
 "<b>Y una corrección a la edición pasada, que se equivocó por exceso de celo:</b> se publicó que el escrito "
 "formal del Parlamento al Gobierno, paso previo a la promulgación, «figura vacío». "
 "<b>No estaba vacío:</b> el escrito existe, es el 2026/27:40, está fechado el <b>25 de noviembre de 2026</b> a "
 "las 16.46, y ya existía cuando se publicó aquello. "
 "<b>El campo vacío era el del expediente de la comisión</b>, no el conjunto de escritos, y se localiza buscando "
 "la referencia de comisión dentro de cada uno de los escritos de aquel día. "
 "<b>Regla que sale de aquí:</b> un campo vacío en un expediente parlamentario <b>no acredita la inexistencia del "
 "documento</b>; hay que buscarlo en su propia serie. "
 "<b>Y una ganancia de método que desbloquea una fuente de varias semanas:</b> el boletín oficial sueco ya no "
 "deniega el acceso, aunque su versión en pantalla sí; el PDF auténtico responde y es el que hay que citar. "
 "<b>Ojo con el conjunto de datos abiertos del Parlamento sueco:</b> sigue congelado en el 12 de noviembre, y "
 "quien se guíe solo por él concluirá que Suecia no tiene número de boletín, que es un cero falso perfecto."),

("eu", "Reglamento de Ciberresiliencia · Artículo 35.2 · Cuatro días", True,
 "Al hito de organismos notificados del artículo 35.2 le quedan <b>cuatro días</b>, no hay ninguno acreditado y "
 "<b>no hay ni una sola norma armonizada citada en el Diario Oficial</b>, pero las dos primeras normas publicadas "
 "no estaban destinadas a citarse y eso cambia la lectura",
 "<b>El literal del artículo 35.2, reverificado palabra por palabra:</b> «<b>Los Estados</b> se esforzarán por "
 "garantizar, a más tardar el 11 de diciembre de 2026, que haya <b>un número suficiente de organismos notificados "
 "en la Unión</b> para llevar a cabo evaluaciones de la conformidad, con objeto de evitar cuellos de botella y "
 "obstáculos para el acceso al mercado». "
 "<b>Los tres límites quedan confirmados:</b> obliga a los Estados y no a las empresas, es obligación <b>de "
 "medios</b> y no de resultado, y el umbral es <b>agregado en la Unión</b> y no un cupo por Estado. "
 "<b>Sobre organismos notificados, la Comisión sigue escribiendo en futuro:</b> sus tres páginas de política del "
 "Reglamento siguen con fecha de última actualización del <b>23 de noviembre</b> y dicen «(<b>once available</b>)» "
 "y «(<b>link available soon</b>)». "
 "<b>Por tanto el cero es inferencia y no declaración:</b> la Comisión no afirma que haya cero, y hay que decirlo "
 "así. "
 "<b>En normas armonizadas el cero sí está medido:</b> consultados los actos basados en el Reglamento, hay cinco y "
 "<b>ninguno cita normas armonizadas</b>, con prueba de control positiva de 38 actos para otra directiva por el "
 "mismo método. "
 "<b>Y aquí está el matiz que mejora la tesis y que faltaba:</b> el comité europeo de normalización publicó las "
 "<b>EN 40000-1-1 y EN 40000-1-2 el 19 de noviembre de 2026</b> y su propia nota <b>no reclama en ningún punto "
 "presunción de conformidad ni cita en el Diario Oficial</b>. "
 "<b>O sea que no estaban destinadas a citarse:</b> lo que anuncia esa nota es que viene la FprEN 40000-1-3 y las "
 "primeras normas específicas de producto, y la candidata a cita es <b>la de gestión de vulnerabilidades</b>.",
 "<b>Porque es la diferencia entre un titular correcto y uno sobrevendido</b>, y este boletín llevaba dos "
 "ediciones apuntando al cero de las dos primeras normas. "
 "<b>Decir «no hay decisión que las cite» sin ese matiz sugiere un incumplimiento que no existe</b>, y es "
 "refutable abriendo la nota del comité. "
 "<b>Lo que sí se sostiene, y es fuerte:</b> a cuatro días del hito, <b>no existe presunción de conformidad por "
 "norma armonizada para ningún producto con elementos digitales</b>, y la maquinaria de citar normas en el Diario "
 "Oficial funciona y se ha usado dieciocho veces en tres meses, una de ellas para el Reglamento de IA. "
 "<b>El encuadre que evita la alarma falsa hay que mantenerlo:</b> el capítulo IV, donde vive el artículo 35, está "
 "en aplicación desde el <b>11 de junio de 2026</b>, pero la evaluación de la conformidad del fabricante del "
 "artículo 32 no muerde hasta el <b>11 de diciembre de 2027</b>, a 369 días. "
 "<b>Es un problema de oferta y de preparación</b>, no un incumplimiento de fabricantes hoy. "
 "<b>Y para el producto crítico del anexo IV hay que decirlo con la precisión de la edición pasada:</b> la "
 "autoevaluación está excluida, solo hay dos caminos de tercero, y <b>hoy ninguno de los dos está operativo</b>, "
 "porque la vía de certificación exige un acto delegado que no consta adoptado. "
 "<b>Lo que un cliente fabricante se lleva:</b> que la fecha que de verdad le obliga es diciembre de 2027, que a "
 "esa fecha le quedan doce meses, y que la infraestructura de evaluación que necesitará para entonces todavía no "
 "existe.",
 'El <a href="http://data.europa.eu/eli/reg/2024/2847/oj" @L>Reglamento (UE) 2024/2847</a>, artículos 35, 32 y 71. '
 'Las tres páginas de política de la Comisión, con su fecha de última actualización: '
 '<a href="https://digital-strategy.ec.europa.eu/en/policies/cra-conformity-assessment" @L>evaluación de la '
 'conformidad</a>, <a href="https://digital-strategy.ec.europa.eu/en/policies/cra-standardisation" @L>'
 'normalización</a> y <a href="https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act" @L>'
 'la del propio Reglamento</a>. Y la nota del comité europeo de normalización sobre las dos primeras normas: '
 '<a href="https://www.cencenelec.eu/news-events/news/2026/en-in-the-spotlight/2026-11-19-cra-standards-en-40000-'
 '1-1-and-en-40000-1-2/" @L>EN 40000-1-1 y EN 40000-1-2, de 19 de noviembre de 2026</a>.',
 "<b>Dos avisos de cita, y el primero afecta a cualquiera que cite el texto español.</b> "
 "<b>El artículo 35.2 español dice «Los Estados», no «Los Estados miembros»</b>, mientras el 35.1 inmediatamente "
 "anterior sí dice «Los Estados miembros». "
 "<b>Es una anomalía de la versión española:</b> el inglés dice «Member States shall endeavour», de modo que "
 "<b>no se puede apoyar ninguna tesis jurídica en esa elisión</b>, porque las demás versiones no la tienen. "
 "<b>Cítese el literal si se quiere, pero sin construir nada encima.</b> "
 "<b>El segundo aviso es sobre el censo de organismos:</b> el registro europeo que lo acreditaría sigue "
 "inalcanzable desde este entorno y <b>no se ha eludido ni se eludirá por iniciativa propia</b>. "
 "<b>Eso significa que el cero se publica como inferencia del tiempo futuro de la Comisión</b>, con su cita "
 "literal, y no como dato acreditado. "
 "<b>Sigue siendo decisión pendiente de David</b>, aunque desde la edición pasada el bloqueo ya no impide publicar "
 "el dato, porque hay una cita mejor que la del censo. "
 "<b>Y una pieza de contexto que es exactamente la que falta aguas abajo:</b> la agencia europea de ciberseguridad "
 "publicó el 16 de noviembre un documento técnico no vinculante sobre acreditación de organismos de evaluación "
 "para su notificación bajo los módulos B y H del Reglamento."),
]

ITEMS += [

("eu", "Consejo de Telecomunicaciones · 1 de diciembre · Paquete de ciberseguridad", True,
 "El paquete de ciberseguridad fue al Consejo del 1 de diciembre como <b>punto vario</b>, no hubo orientación "
 "general y <b>tampoco hubo nota de prensa</b>, lo que corrige la previsión que este boletín publicó hace siete "
 "días",
 "<b>Estaba en el orden del día como información de la presidencia:</b> el documento 16109/26, de 27 de noviembre, "
 "sitúa el «Cybersecurity Package» en el punto 9 de asuntos varios, en deliberación pública conforme al artículo "
 "16.8 del Tratado de la Unión. "
 "<b>Con sus dos expedientes nombrados:</b> el Reglamento de Ciberseguridad 2, documento 5611/26, y la directiva "
 "que modifica NIS2 «en lo relativo a medidas de simplificación y alineamiento con el Reglamento de Ciberseguridad "
 "2», documento 5627/26. "
 "<b>Y los dos números de procedimiento, que este boletín no tenía:</b> el Reglamento de Ciberseguridad 2 es "
 "<b>2026/0011(COD)</b>, propuesta COM(2026) 11 final, y la modificación de NIS2 es <b>2026/0012(COD)</b>, "
 "propuesta COM(2026) 13 final. "
 "<b>Lo único que se decidió en toda la reunión fue otra cosa:</b> una orientación general sobre el reglamento de "
 "servicios móviles por satélite, que es el único punto con nota de prensa propia. "
 "<b>El resumen oficial de resultados no menciona el paquete de ciberseguridad en absoluto:</b> cubre satélites, "
 "redes digitales, el reglamento de nube e inteligencia artificial y un debate sobre seguridad y resiliencia de la "
 "IA. "
 "<b>Y en documentos de resultado solo hay lista de participantes y vídeo:</b> no existe documento de resultado "
 "del punto vario de ciberseguridad. "
 "<b>En el Parlamento sí hay una fecha, y es la única del paquete:</b> el observatorio legislativo fija para la "
 "modificación de NIS2 una <b>sesión plenaria indicativa en primera lectura el 8 de marzo de 2027</b>. "
 "<b>El Reglamento de Ciberseguridad 2 no tiene ninguna:</b> sigue en «pendiente de decisión de comisión».",
 "<b>Porque corrige una previsión propia, y conviene decirlo sin rodeos.</b> "
 "<b>Este boletín escribió que iría como punto vario, de modo que no habría orientación general «pero habría nota "
 "de prensa»:</b> lo primero se cumplió y lo segundo <b>no</b>. "
 "<b>La regla que sale de aquí:</b> un punto vario de información de la presidencia <b>no genera por sí mismo "
 "comunicación pública</b>, y no hay que prometerla. "
 "<b>Para un cliente, la consecuencia práctica es que el calendario sigue abierto:</b> si la modificación de NIS2 "
 "va a pleno en marzo de 2027, el texto definitivo no estará antes, y cualquier plan de adecuación que cuente con "
 "la simplificación tiene que asumir ese horizonte. "
 "<b>Y hay un documento del mismo Consejo que sí es material directo</b>, y es el informe de situación del "
 "reglamento de nube e inteligencia artificial, el 16007/26. "
 "<b>Su cambio más relevante amplía el ámbito a entidades privadas:</b> las disposiciones de contratación se "
 "extienden a las entidades de la directiva de sectores especiales, es decir a <b>empresas privadas de "
 "electricidad y agua</b> que contratan con reglas de contratación pública, «porque esos sectores se consideran "
 "críticos para el orden público». "
 "<b>Tres cambios más que tocan a un proveedor:</b> la auditoría pasa de anual a <b>cada dos años</b>, la "
 "migración obligada pasa de <b>12 a 18 meses</b> con prórroga excepcional posible, y se incorporan techos máximos "
 "de multa administrativa por infracción del marco de soberanía de la nube. "
 "<b>Y el propio Consejo escribe la dependencia:</b> dice que hará falta «alinear más las disposiciones con las "
 "del <b>próximo</b> Reglamento de Ciberseguridad 2», llamando «upcoming» a una norma que todavía se negocia.",
 'El orden del día del Consejo, <a href="https://data.consilium.europa.eu/doc/document/ST-16109-2026-INIT/en/pdf" '
 '@L>documento 16109/26, de 27 de noviembre de 2026</a>, punto 9. La '
 '<a href="https://www.consilium.europa.eu/en/meetings/tte/2026/12/01/" @L>página de resultados de la reunión del '
 '1 de diciembre</a>. El informe de situación del reglamento de nube e inteligencia artificial, '
 '<a href="https://data.consilium.europa.eu/doc/document/ST-16007-2026-INIT/en/pdf" @L>documento 16007/26</a>. Y '
 'los dos expedientes en el observatorio legislativo: <a href="https://oeil.europarl.europa.eu/oeil/en/procedure-'
 'file?reference=2026%2F0011%28COD%29" @L>2026/0011(COD)</a> y '
 '<a href="https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2026%2F0012%28COD%29" @L>'
 '2026/0012(COD)</a>.',
 "<b>Aviso de fecha sobre el dictamen de mercado interior, y es la trampa de siempre.</b> "
 "<b>El observatorio legislativo lo fecha el 4 de diciembre</b>, dentro de la ventana, y por tanto tentaría "
 "escribir que el Parlamento se pronunció esta semana. "
 "<b>El documento dice otra cosa:</b> declara <b>13 de noviembre</b> en portada y <b>adopción el 10 de "
 "noviembre</b> en su ficha, con 38 votos a favor, 4 en contra y 5 abstenciones. "
 "<b>Lo que ocurre en la ventana es su registro en el expediente, no su adopción</b>, y manda la fecha del "
 "documento. "
 "<b>Su contenido sí merece citarse, porque es fuerte:</b> el ponente propone «hacer las certificaciones europeas "
 "de ciberseguridad <b>obligatorias en lugar de voluntarias</b>», con proporcionalidad por tamaño y nivel de "
 "riesgo. "
 "<b>Y cose por primera vez dos piezas por escrito:</b> pide tratar los servicios en la nube como tecnología de "
 "riesgo propio y más elevado, teniendo en cuenta el <b>marco de soberanía de la nube y sus niveles de "
 "garantía</b>, y que la evaluación de riesgos considere la «exposición a medidas legales o administrativas de "
 "terceros países». "
 "<b>Si la certificación obligatoria sobrevive al trílogo</b>, el Reglamento de Ciberseguridad 2 deja de ser un "
 "marco voluntario y pasa a ser exigencia de mercado."),

("eu", "Información clasificada · Decisiones 2026/2577 y 2026/569", True,
 "La Unión ha reemplazado <b>sus dos regímenes de información clasificada en la misma semana</b>, y ninguno de los "
 "dos lleva «ciber» en el título: el de la Comisión ya está en vigor desde el 3 de diciembre y el del Consejo "
 "entra el <b>22 de diciembre</b>",
 "<b>El primero es la Decisión (UE) 2026/2577 de la Comisión</b>, de 13 de noviembre de 2026, publicada el 30 de "
 "noviembre, que <b>deroga la Decisión (UE, Euratom) 2015/444</b>. "
 "<b>Entró en vigor a los tres días de su publicación:</b> el 3 de diciembre de 2026, es decir hace cuatro días. "
 "<b>Y lleva tabla de correspondencias en el anexo IV</b>, con los artículos 14 a 61 de la norma antigua pasando a "
 "los 15 a 63 de la nueva. "
 "<b>Su considerando 2 declara el motivo con nombres propios:</b> la Comisión «se enfrenta a graves amenazas y "
 "desafíos en el ámbito de la seguridad, en particular por lo que se refiere al terrorismo, los "
 "<b>ciberataques</b>, el sabotaje y el espionaje político y comercial». "
 "<b>El capítulo que afecta a una empresa es el 6, de seguridad industrial</b>, artículos 41 a 43: alcanza a "
 "candidatos y licitadores durante <b>todo</b> el procedimiento, a contratistas y subcontratistas durante toda la "
 "vigencia, y a beneficiarios de <b>acuerdos de subvención clasificados</b> durante todo su ciclo de vida. "
 "<b>Con un tope de clasificación que conviene saber:</b> esos contratos y subvenciones <b>no pueden implicar el "
 "nivel más alto</b> de clasificación. "
 "<b>El segundo es la Decisión (UE) 2026/569 del Consejo</b>, de 19 de noviembre de 2026, publicada el 2 de "
 "diciembre, que deroga la Decisión 2013/488/UE. "
 "<b>Entra en vigor a los veinte días:</b> el <b>22 de diciembre de 2026</b>, a 15 días, con dos artículos "
 "diferidos al 23 de junio de 2027. "
 "<b>Y la derogación es escalonada:</b> la norma antigua queda derogada el 22 de diciembre «excepto los puntos 15 "
 "y 16 del anexo II», que se derogan el 23 de junio de 2027. "
 "<b>Su capítulo VII de seguridad industrial trae la pieza que más interesa:</b> permite adjudicar contratos "
 "clasificados a empresas registradas en un Estado miembro <b>y también en un tercer Estado</b> con el que la "
 "Unión tenga acuerdo de seguridad de la información en vigor. "
 "<b>Y obliga a un documento previo:</b> elaborar una <b>guía de clasificación de seguridad</b> antes de publicar "
 "la invitación a presentar ofertas.",
 "<b>Porque es trabajo contractual inmediato y nadie lo ha anunciado como tal</b>, y porque un barrido por "
 "vocabulario de ciberseguridad no los habría encontrado: aparecieron por la vía de las citas al reglamento de "
 "protección de datos de las instituciones. "
 "<b>Para cualquier empresa que licite o subcontrate con la Comisión</b> en contratos que impliquen crear, manejar "
 "o almacenar información clasificada de la Unión, el marco cambió el 3 de diciembre. "
 "<b>Y eso significa revisar cláusulas, no leer una novedad:</b> las referencias a la norma antigua que haya en "
 "contratos y procedimientos internos quedan redirigidas por la tabla del anexo IV. "
 "<b>Para un contratista del Consejo, el reloj corre:</b> quedan 15 días, y lo primero que hay que tener es la "
 "guía de clasificación de seguridad del expediente. "
 "<b>Los dos textos definen sistema de información y comunicaciones y articulan la acreditación</b>, con "
 "veinticuatro menciones de acreditación y veintinueve de habilitación de seguridad en el de la Comisión y "
 "cuarenta y una de acreditación en el del Consejo. "
 "<b>Y el personal de proveedores entra expresamente en el ámbito personal</b> del de la Comisión, lo que obliga a "
 "mirar las habilitaciones de la plantilla subcontratada y no solo de la propia. "
 "<b>Hay un documento que vigilar y que todavía no existe:</b> el Consejo «aprobará una política de seguridad "
 "sobre seguridad industrial», y es ahí donde se concretará lo exigible. "
 "<b>Y un detalle operativo útil:</b> los anexos del texto del Consejo traen el directorio completo de "
 "Autoridades Nacionales de Seguridad de los Estados miembros, con direcciones y correos.",
 'La <a href="http://data.europa.eu/eli/dec/2026/2577/oj" @L>Decisión (UE) 2026/2577 de la Comisión, de 13 de '
 'noviembre de 2026</a>, Diario Oficial L de 30 de noviembre, con su tabla de correspondencias en el anexo IV. Y '
 'la <a href="http://data.europa.eu/eli/dec/2026/569/oj" @L>Decisión (UE) 2026/569 del Consejo, de 19 de noviembre '
 'de 2026</a>, Diario Oficial L de 2 de diciembre, artículos 59 y siguientes y 81 y 82.',
 "<b>El Diario Oficial de la semana, medido, y el cero de ciberseguridad con tres pruebas de control.</b> "
 "<b>Son 156 registros en la ventana:</b> 83 el 30 de noviembre, 34 el 1 de diciembre, 24 el 2, 14 el 3 y uno el "
 "4, y cero el sábado y el domingo. "
 "<b>Cero actos de ciberseguridad</b>, verificado por barrido de títulos, por barrido del grafo de citas y por "
 "barrido de títulos en inglés desde el 1 de noviembre. "
 "<b>Con control positivo en los tres:</b> sí aparecen catorce citas al reglamento general de protección de datos "
 "y al de las instituciones en la ventana, y sí aparecen ocho actos con vocabulario ciber en noviembre. "
 "<b>El último acto de ciberseguridad del Diario Oficial sigue siendo la corrección de errores de la norma técnica "
 "de las pruebas de penetración de DORA</b>, del 26 de noviembre. "
 "<b>Aviso de alcance declarado:</b> el día <b>4 de diciembre está subindexado</b>, con un solo registro frente a "
 "catorce el día anterior y cuatro decisiones adoptadas sin fecha de publicación asignada. "
 "<b>El barrido es concluyente hasta el 3 de diciembre y provisional para el 4</b>, y la semana anterior completa "
 "da 204 registros, que es el contraste. "
 "<b>Y una trampa que dejaba fuera diecinueve obras de las 156:</b> filtrar títulos solo en español o en inglés "
 "pierde las correcciones de errores monolingües, que esta semana eran dieciocho, en eslovaco, neerlandés, polaco, "
 "checo, italiano, búlgaro, finés y sueco. "
 "<b>Las dos que podían sonar a ciberseguridad no lo son:</b> una corrige un reglamento de transparencia de "
 "derivados y la otra la directiva del cargador común. "
 "<b>Y la trampa de los paréntesis sigue viva:</b> los identificadores de corrección de errores hay que "
 "codificarlos, porque sin codificar devuelven «recurso no encontrado» y eso se lee exactamente como inexistencia."),
]

ITEMS += [

("eu", "ENISA · Programa CVE · Raíz de nivel superior", False,
 "La agencia europea de ciberseguridad pasa a ser <b>raíz de nivel superior del programa mundial de "
 "identificadores de vulnerabilidades</b>, junto a las dos estadounidenses, y asume además el papel de "
 "<b>autoridad de numeración de último recurso</b>",
 "<b>Anunciado el 3 de diciembre de 2026</b>, en los márgenes del plenario del grupo de trabajo de ciberseguridad "
 "del G7 en París. "
 "<b>Qué significa raíz de nivel superior:</b> pasa a operar en el nivel más alto de la jerarquía federada, donde "
 "recluta, incorpora, forma y supervisa a las autoridades de numeración y raíces europeas de su ámbito. "
 "<b>Y asume la resolución de disputas:</b> garantiza la aplicación coherente de las reglas del programa y sostiene "
 "la calidad y la oportunidad de la información de vulnerabilidades. "
 "<b>No empieza de cero:</b> era autoridad de numeración desde 2024 y raíz desde noviembre de 2025, con <b>más de "
 "treinta autoridades de numeración</b> bajo su raíz. "
 "<b>Las que ya existen podrán transitar voluntariamente</b> a su jerarquía mediante un proceso por fases. "
 "<b>Y el papel de último recurso es el que cambia algo operativo:</b> podrá asignar identificadores y publicar "
 "registros para «vulnerabilidades que se le comuniquen o que observe <b>ella o un miembro de la red de equipos de "
 "respuesta de la Unión</b> y que no estén cubiertas por el ámbito de otra autoridad de numeración». "
 "<b>Se apoya en el acuerdo de trabajo con la agencia estadounidense</b>, cuyo responsable declara que la "
 "incorporación «animará a más fabricantes de la Unión a participar en el programa».",
 "<b>Porque es la pieza que faltaba para que la cadena europea de vulnerabilidades sea autónoma</b>, y ahora está "
 "completa. "
 "<b>La agencia ya tenía las dos de abajo:</b> la base de datos europea de vulnerabilidades y la plataforma única "
 "de notificación del Reglamento de Ciberresiliencia. "
 "<b>Ahora controla además la asignación de identificadores en Europa</b> y tiene red de seguridad cuando ningún "
 "fabricante asume una vulnerabilidad. "
 "<b>Para un fabricante sujeto al Reglamento de Ciberresiliencia que no sea autoridad de numeración</b>, cambia a "
 "quién acudir, y conviene saberlo antes de necesitarlo. "
 "<b>Y para cualquier equipo de gestión de vulnerabilidades hay un hecho nuevo:</b> es la primera vez que un "
 "identificador puede nacer por la vía de la red de equipos de respuesta de la Unión, sin pasar por el fabricante. "
 "<b>El contraste con la semana lo hace más pertinente:</b> en esta misma edición hay un fabricante declarando "
 "explotación activa de vulnerabilidades <b>sin identificador asignado</b>, que es exactamente el hueco que un "
 "último recurso cubre.",
 'La nota de la <a href="https://www.enisa.europa.eu/news/enisa-becomes-top-level-root-in-the-global-cve-program" '
 '@L>agencia europea de ciberseguridad, de 3 de diciembre de 2026</a>.',
 "<b>Reserva de datación, y es la trampa conocida de esta fuente.</b> "
 "<b>La agencia sirve cada publicación dos veces en la misma página, con fechas distintas:</b> esta semana se ha "
 "vuelto a reproducir con su informe sobre el estado de la ciberseguridad, que aparece con 9 y con 10 de noviembre. "
 "<b>Anclar en la primera aparición desplaza la fecha un día</b>, y la nota de prensa de ese informe dice 10. "
 "<b>Esta nota concreta no está afectada:</b> tiene una sola fecha en la página, y la trampa vive en el listado de "
 "publicaciones. "
 "<b>Y el resto de la agencia da cero en la ventana:</b> su publicación más reciente sigue siendo la del 16 de "
 "noviembre sobre acreditación de organismos de evaluación."),

("eu", "Francia · Comisión mixta paritaria · 10 de diciembre", False,
 "La comisión mixta paritaria francesa sobre el proyecto de resiliencia de infraestructuras críticas y refuerzo de "
 "la ciberseguridad <b>está convocada y se reúne dentro de tres días</b>, y el campo de resultado figura vacío",
 "<b>Convocada el martes 24 de noviembre de 2026</b>, el mismo día en que el texto modificado por la Asamblea se "
 "depositó en el Senado como número 189. "
 "<b>Se reúne el jueves 10 de diciembre a las 9.30</b> en la Asamblea Nacional, con siete diputados y siete "
 "senadores, según el literal del Senado. "
 "<b>No hay acuerdo todavía:</b> la ficha de la comisión en el Senado tiene el campo «Résultat» <b>vacío</b> y la "
 "sección de trabajos del expediente de la Asamblea está sin contenido. "
 "<b>La cronología completa, de fuente primaria:</b> procedimiento acelerado desde el 15 de octubre de 2024, "
 "primera lectura del Senado aprobada el 12 de marzo de 2025, y primera lectura de la Asamblea aprobada el <b>17 "
 "de noviembre de 2026</b>, texto número 366. "
 "<b>Y hay una precisión de alcance que este boletín no había hecho:</b> el proyecto francés transpone <b>tres</b> "
 "directivas, y la tercera no es el Reglamento DORA. "
 "<b>El Senado lo escribe así:</b> la directiva de entidades críticas, NIS2, y la <b>Directiva (UE) 2022/2556</b>, "
 "que es la directiva de acompañamiento «en lo relativo a la resiliencia operativa digital del sector financiero». "
 "<b>Citar «DORA» a secas ahí confunde dos instrumentos:</b> la directiva de acompañamiento es la 2022/2556 y el "
 "reglamento es el 2022/2554, y lo que Francia transpone es la primera.",
 "<b>Porque decide si Francia transpone antes de 2027</b>, y porque las magnitudes que el propio Senado declara "
 "sirven para dimensionar cualquier conversación española. "
 "<b>La transposición francesa de NIS2 pasa de unas 500 infraestructuras críticas a garantizar la resiliencia de "
 "unas 15.000 entidades esenciales o importantes</b>, e incluye cerca de <b>1.500 entidades locales</b>, "
 "agrupaciones y organismos bajo su tutela. "
 "<b>Y por el lado de entidades críticas amplía el ámbito</b> del dispositivo francés de 2006 a <b>redes de calor "
 "y frío, hidrógeno y saneamiento</b>. "
 "<b>Ese dato de las entidades locales es el que conviene retener en España:</b> es el orden de magnitud que un "
 "Estado comparable asume cuando transpone de verdad, y es el que aquí nadie ha puesto por escrito. "
 "<b>Con procedimiento acelerado, lo que sale de la comisión mixta no vuelve a segunda lectura:</b> va a lectura "
 "de sus conclusiones en las dos cámaras, de modo que si hay acuerdo el 10 de diciembre el calendario se acorta "
 "mucho. "
 "<b>Y si no lo hay, el pronóstico se desliza al primer trimestre de 2027</b>, con el calendario presupuestario y "
 "cualquier incidencia política como frenos.",
 'La ficha de la comisión mixta paritaria en el <a href="https://www.senat.fr/travaux-parlementaires/structures-'
 'temporaires/commissions-mixtes-paritaires/detail-actualite/projet-de-loi-relatif-a-la-resilience-des-'
 'infrastructures-critiques-et-au-renforcement-de-la-cybersecurite-8772.html" @L>Senado francés</a>, con la fecha '
 'y la composición, y el <a href="https://www.assemblee-nationale.fr/dyn/17/dossiers/DLR5L17N50731" @L>expediente '
 'en la Asamblea Nacional</a>.',
 "<b>Aviso de método que ya costó un falso negativo y conviene repetir.</b> "
 "<b>La ficha de la Asamblea declara una puesta en línea del texto aprobado el 23 de noviembre a las 11.00</b>, y "
 "eso es <b>trámite editorial</b>, no una etapa del procedimiento. "
 "<b>El texto se aprobó el 17</b>, y quien barra el expediente por fechas confundirá la publicación con el voto. "
 "<b>Y el listado general de comisiones mixtas paritarias del Senado da error</b>: hay que entrar por la ficha "
 "individual, que sí responde."),
]

ITEMS += [

("fin", "DORA · Conferencia de las tres autoridades europeas · 2 de diciembre", True,
 "El subgobernador primero del Banco de Francia pone sobre la mesa <b>plazos máximos de parcheo fijados por "
 "norma</b> y el reconocimiento de los <b>servicios de IA como categoría propia de servicio de tecnologías de la "
 "información</b>, y dice en público que tiene dudas sobre la eficacia de la vigilancia",
 "<b>Fue una conferencia conjunta de las tres autoridades europeas</b>, el 2 de diciembre de 2026 en la sede de la "
 "autoridad bancaria en La Défense, titulada «los dos primeros años de la vigilancia de DORA». "
 "<b>El presidente de la autoridad bancaria hizo el balance:</b> «el marco de vigilancia de DORA está ahora "
 "plenamente operativo», con los equipos de examen conjunto formados con las autoridades nacionales y el Banco "
 "Central Europeo, «<b>unos 90 equivalentes a tiempo completo en total</b>». "
 "<b>Y dejó una frase que responde a un pendiente de este boletín:</b> los 19 proveedores críticos designados en "
 "noviembre de 2025 «<b>están a punto de ser confirmados para 2026</b>». "
 "<b>El verbo importa:</b> habla de confirmar, no de designar de nuevo, lo que apunta a que la lista de 2026 "
 "repetirá los mismos diecinueve. "
 "<b>El discurso de apertura es lo más accionable, y son seis propuestas para la revisión de DORA.</b> "
 "<b>La primera es una duda, dicha en voz alta:</b> «habrá que evaluar si el marco de vigilancia actual es "
 "realmente capaz de impulsar cambios en las prácticas de los mayores proveedores tecnológicos... <b>cuando digo "
 "esto, se oye que tengo mis dudas</b>, y que merecería la pena considerar reforzar el conjunto de incentivos de "
 "los supervisores europeos». "
 "<b>La segunda es la que más toca a un procedimiento interno:</b> «podrían establecerse <b>plazos máximos para "
 "desplegar parches de seguridad, que hoy quedan a discreción de las entidades financieras</b>». "
 "<b>La tercera abre una categoría nueva:</b> reconocer explícitamente «los servicios de IA como categoría "
 "distinta de servicios de tecnologías de la información» facilitaría mapear las dependencias y «podría, en el "
 "futuro, <b>facilitar la designación de esos actores como proveedores terceros críticos</b>». "
 "<b>La cuarta es poscuántica:</b> el desarrollo de la computación cuántica «justifica reforzar los requisitos de "
 "criptoagilidad». "
 "<b>La quinta cambia la periodicidad:</b> pasar a un <b>ciclo de designación de proveedores críticos de tres "
 "años</b>. "
 "<b>Y la sexta es nacional:</b> los supervisores nacionales están reflexionando sobre la noción de «<b>proveedores "
 "críticos nacionales</b>».",
 "<b>Porque es el mapa de lo que viene en la revisión de DORA</b>, dicho por el supervisor francés que presidirá "
 "su autoridad de control, en un acto organizado por las tres autoridades europeas. "
 "<b>Dos de las seis propuestas tocan contratos y procedimientos si cuajan.</b> "
 "<b>Plazos máximos de parcheo por norma cambian la gestión de vulnerabilidades de raíz:</b> hoy el plazo lo fija "
 "la política interna de cada entidad, y pasaría a ser un requisito regulatorio comprobable en inspección. "
 "<b>Y reconocer los servicios de IA como servicio de tecnologías de la información arrastra tres cosas a la vez:</b> "
 "registro de información, cláusulas contractuales del artículo 30 y mapa de dependencias. "
 "<b>La propuesta del ciclo trienal cambia además la lectura de un pendiente de este boletín:</b> si se adopta, la "
 "periodicidad anual del artículo 31.9 dejaría de ser un incumplimiento de hecho y pasaría a ser el régimen. "
 "<b>Y hay una tercera cifra sobre el peso de los terceros que hay que separar de las dos del Banco Central "
 "Europeo:</b> «<b>en Francia, el 60 % de los incidentes graves notificados a los supervisores implican, directa o "
 "indirectamente, a un proveedor de servicios externo</b>». "
 "<b>Dato de composición que dice bastante del formato:</b> en el panel sobre designaciones, dependencias y "
 "soberanía digital se sentaron <b>dos de los diecinueve proveedores designados</b>, el responsable adjunto de "
 "seguridad para Europa de uno y el responsable de gobierno de seguridad y cumplimiento del otro. "
 "<b>Lo que un cliente financiero se lleva:</b> que la revisión de DORA no va a ser cosmética, y que la discusión "
 "ya está en plazos de parcheo y en IA, no en papeleo.",
 'La <a href="https://www.eba.europa.eu/publications-and-media/events/first-two-years-dora-oversight-key-european-'
 'response-context-rising-global-cyber-challenges" @L>ficha de la conferencia de 2 de diciembre de 2026</a>, con '
 'el programa y los dos discursos publicados.',
 "<b>Aviso de método: los materiales de una conferencia de las tres autoridades viven en el sitio de una sola.</b> "
 "<b>Búsquedas acotadas a los dominios de las otras dos no devuelven ni la ficha ni los discursos</b>, de modo que "
 "quien barra por autoridad se dejará el acto entero. "
 "<b>Y hay una aportación que no es citable:</b> la intervención del Banco Central Europeo <b>no se ha publicado "
 "como texto</b>, solo consta anunciada en su boletín de supervisión. "
 "<b>Cuatro intentos, dos canales de discursos, dos de prensa y la ficha del acto:</b> <b>no reconfirmado en "
 "fuente primaria esta semana</b> el contenido de esa intervención. "
 "<b>Y el silencio más llamativo del acto:</b> ni la conferencia sobre dos años de vigilancia de DORA, celebrada "
 "cinco días después del Diario Oficial, <b>menciona la corrección de errores de la norma técnica de las pruebas "
 "de penetración</b>. "
 "<b>Cero menciones en los tres documentos</b> de la ventana con más probabilidad de llevarla, y cero reacción de "
 "cualquier autoridad europea, del Banco Central o del marco de pruebas. "
 "<b>El cero está probado:</b> el documento corregido sí es alcanzable y legible por la misma vía, y la misma "
 "herramienta devuelve error para un identificador inexistente, de modo que discrimina."),

("fin", "DORA · Lista de proveedores críticos · 384 días", True,
 "La lista de proveedores terceros críticos de tecnologías de la información sigue siendo la de noviembre de 2025, "
 "con <b>384 días</b> sin tocarse, y las tres páginas oficiales que la explican citan <b>un reglamento que no "
 "existe</b>",
 "<b>El detector corrido hoy contra cada autoridad por separado:</b> la copia de la autoridad bancaria y la de la "
 "de mercados siguen declarando última modificación del <b>18 de noviembre de 2025</b>, a las 09:24:48 y las "
 "09:38:17. "
 "<b>Eso son 384 días desde entonces</b> y 19 días desde el primer aniversario. "
 "<b>La frase defendible sigue siendo la misma:</b> «<b>periodicidad anual incumplida de hecho</b>», no «plazo "
 "vencido», porque el artículo 31.9 fija periodicidad y no fecha de calendario. "
 "<b>Y hay que añadir el matiz de esta semana:</b> la autoridad bancaria dice en público que los diecinueve «están "
 "a punto de ser confirmados para 2026». "
 "<b>El contenido está reconfirmado:</b> las tres copias dan <b>19 proveedores</b> y citan correctamente el "
 "artículo 31.9. "
 "<b>Pero la corrección más limpia de la semana está en otra parte del mismo sitio</b>, y afecta a las tres "
 "autoridades. "
 "<b>En la definición de proveedor crítico, las tres escriben literalmente lo mismo:</b> designados «en aplicación "
 "del artículo 31 de DORA y del <b>Reglamento Delegado (UE) 2024/0502</b> de la Comisión». "
 "<b>Ese reglamento no existe:</b> comprobado en el repositorio oficial, el identificador devuelve «recurso no "
 "encontrado». "
 "<b>El bueno es el Reglamento Delegado (UE) 2024/1502</b>, de 22 de febrero de 2024, que especifica los criterios "
 "de designación. "
 "<b>Y lo que lo convierte en error indiscutible:</b> las mismas tres páginas <b>citan correctamente el 2024/1502 "
 "unos párrafos más abajo</b>, en su lista de normativa de nivel 2. Cada una se contradice a sí misma.",
 "<b>Porque es el documento que un cliente financiero usa para saber si su proveedor está designado</b>, y lleva "
 "más de un año sin actualizarse mientras el marco se declara plenamente operativo. "
 "<b>Y porque la cita equivocada no es una errata inocua:</b> quien busque el reglamento de criterios por el "
 "número que publican las tres autoridades no lo encontrará. "
 "<b>El error del artículo también sigue vivo, y es el que este boletín viene señalando:</b> las páginas de la "
 "autoridad bancaria y de la de mercados siguen diciendo que la lista se publica «conforme al <b>artículo "
 "31(8)</b>», que es la lista de <b>exclusiones</b> de la designación. "
 "<b>El bueno es el 31(9)</b>, y los dos PDF sí citan bien: el error está solo en las webs. "
 "<b>Y hay que precisar el aviso heredado sobre la tercera autoridad:</b> la de seguros sigue sin tener el "
 "apartado de la lista y por eso no comete el error del 31(8). "
 "<b>Pero sí comete el del reglamento inexistente</b>, y además afirma que «la lista se publica en los sitios web "
 "de las autoridades» sin enlazarla en esa página. "
 "<b>Las tres páginas son hoy mucho más parecidas de lo que este boletín sugería:</b> la única diferencia real es "
 "el bloque de la lista. "
 "<b>Prueba de control de la verificación, para que nadie dude:</b> los otros tres reglamentos citados en esas "
 "mismas páginas <b>sí existen</b> por la misma vía, de modo que el método discrimina.",
 'Las tres páginas de vigilancia de DORA, con las rutas vivas, que conviene fichar porque las anteriores dan error: '
 '<a href="https://www.eba.europa.eu/activities/direct-supervision-and-oversight/digital-operational-resilience-act'
 '/dora-oversight" @L>autoridad bancaria</a>, <a href="https://www.esma.europa.eu/dora-oversight" @L>autoridad de '
 'mercados</a> y <a href="https://www.eiopa.europa.eu/digital-operational-resilience-act-dora/dora-oversight_en" '
 '@L>autoridad de seguros</a>. Y el reglamento que de verdad fija los criterios: '
 '<a href="http://data.europa.eu/eli/reg_del/2024/1502/oj" @L>Reglamento Delegado (UE) 2024/1502</a>.',
 "<b>Hallazgo de datación nuevo, y tiene consecuencia práctica.</b> "
 "<b>Las copias de la autoridad bancaria y de la de mercados no llevan la fecha en el cuerpo del documento:</b> "
 "721 caracteres extraíbles y ninguna fecha dentro. "
 "<b>Solo la copia de la autoridad de seguros se autofecha</b>, con «18 November 2025» en el encabezado de su "
 "primera página. "
 "<b>Eso significa que la regla «lee la fecha en el cuerpo del documento» no se puede cumplir con dos de las tres "
 "copias</b>: hay que ir a la de seguros. "
 "<b>Y explica el misterio de los tres resúmenes criptográficos distintos</b> pese a contenido idéntico: son tres "
 "generaciones del fichero, no tres copias del mismo. "
 "<b>Por eso el detector hay que correrlo contra cada autoridad por separado</b>, como se ha hecho, y no contra "
 "una sola."),
]

ITEMS += [

("fin", "BCE · Buch ante el Parlamento Europeo · 1 de diciembre", True,
 "El Banco Central Europeo está <b>revisando ahora los planes de acción contra amenazas de ciberseguridad "
 "habilitadas por IA</b> que exigió a los bancos y que vencieron el 31 de octubre, y se ha comprometido a publicar "
 "resultados agregados y buenas prácticas",
 "<b>Lo dijo la presidenta de su Consejo de Supervisión</b> en la audiencia de la comisión de asuntos económicos "
 "del Parlamento Europeo, en Bruselas, el <b>1 de diciembre de 2026</b>. "
 "<b>El literal es el calendario:</b> «en julio de este año pedimos a los bancos que desarrollaran planes de "
 "acción para afrontar las amenazas de ciberseguridad habilitadas por IA. <b>Estamos revisando ahora los planes, "
 "que debían presentarse a finales de octubre. Compartiremos buenas prácticas con el sector... y publicaremos "
 "nuestros resultados globales</b>». "
 "<b>Con el contexto que lo motiva:</b> «más del 90 % de los bancos bajo nuestra supervisión usan herramientas de "
 "IA», y los bancos «identifican el <b>riesgo ciber y la seguridad de los datos como motores principales del "
 "riesgo operacional</b>». "
 "<b>Y una frase que es la tesis del boletín dicha por el supervisor:</b> «los modelos avanzados de IA pueden "
 "ayudar a los atacantes a explotar vulnerabilidades más rápido». "
 "<b>La segunda prioridad supervisora es operacional:</b> «reforzar la resiliencia operativa y la gestión de "
 "riesgos de los bancos, incluida la agregación de datos de riesgo», con gobernanza, riesgo de crédito y "
 "<b>resiliencia operativa</b> como áreas de atención para muchos bancos. "
 "<b>Y el dato que esta semana queda acotado:</b> «en torno al <b>40 % de las perturbaciones notificadas bajo "
 "DORA</b> están relacionadas con proveedores terceros».",
 "<b>Porque es una expectativa supervisora con fecha, estado y compromiso</b>, y eso es lo más accionable que un "
 "cliente bancario puede tener. "
 "<b>El plazo de entrega venció el 31 de octubre</b>, los planes están en revisión, y habrá publicación de "
 "resultados agregados y de buenas prácticas. "
 "<b>Para una entidad bajo supervisión directa, eso es el calendario:</b> lo que se publique será el patrón con el "
 "que se medirá su propio plan. "
 "<b>Y para una entidad no significativa es el anticipo</b> de lo que su autoridad nacional le pedirá después. "
 "<b>El 40 % queda por fin acotado, y esto resuelve un choque de cifras que arrastraba este boletín.</b> "
 "<b>La nota al pie dice que es análisis interno:</b> «esta cifra se basa en un <b>análisis interno del Banco "
 "Central Europeo</b> de incidentes notificados por <b>entidades significativas</b>». "
 "<b>Por tanto el 40 % es tres cosas a la vez:</b> son «perturbaciones» y no «incidentes» a secas, son de "
 "entidades significativas y no del universo de DORA, y vienen de un análisis interno y no de un conjunto de datos "
 "publicado. "
 "<b>Al citarlo hay que decir las tres</b>, porque la quinta parte del informe de estabilidad financiera del 18 de "
 "noviembre es de <b>ciberincidentes</b>, que es otra magnitud. "
 "<b>Y con la tercera cifra de esta semana ya son tres que no se suman ni se comparan:</b> una quinta parte de los "
 "ciberincidentes en el informe europeo, en torno al 40 % de las perturbaciones notificadas por entidades "
 "significativas, y el 60 % de los incidentes graves notificados a los supervisores <b>en Francia</b>. "
 "<b>Resultados del examen supervisor que cita, por si hacen falta:</b> puntuación media de <b>2,5, sin "
 "cambios</b>, con mejora en torno al 8 % de los bancos y empeoramiento en torno al 7 %, y requisito y orientación "
 "de capital para 2027 en el <b>11,3 %</b> de los activos ponderados por riesgo.",
 'La <a href="https://www.bankingsupervision.europa.eu/press/speeches/date/2026/html/ssm.sp261201~9eff67dfe3.en.html" '
 '@L>declaración introductoria de 1 de diciembre de 2026 ante la comisión de asuntos económicos</a>, con sus notas '
 'al pie 12, 13 y 14, que son las que acotan las cifras.',
 "<b>Corrección a una premisa de este boletín, que esperaba otra cosa.</b> "
 "<b>Las prioridades supervisoras para 2027 ya están publicadas y están FUERA de la ventana:</b> salieron el <b>19 "
 "de noviembre de 2026</b>, junto con los resultados agregados del examen supervisor, hace dieciocho días. "
 "<b>Lo que hay en la ventana es su presentación ante el Parlamento</b>, no su publicación, y conviene no "
 "confundirlo. "
 "<b>Y dos trampas de esta fuente, reconfirmadas hoy.</b> "
 "<b>La página trae un metadato de fecha que dice «1 de enero de 1970»</b>, y un extractor puede tomarlo por la "
 "fecha del documento. "
 "<b>Y el menú de navegación del sitio es una fábrica de falsos positivos de nuestro vocabulario:</b> un barrido "
 "ingenuo da positivo en ciber, en el marco de pruebas de penetración, en vigilancia y en resiliencia <b>en todas "
 "las páginas del sitio</b>. "
 "<b>La solución está medida y funciona:</b> anclando la extracción en el bloque principal y descartando "
 "navegación, cabecera, pie y barras laterales, la línea base desaparece y seis de las diez piezas de la ventana "
 "dan cero limpio en todo el vocabulario. "
 "<b>Y un cero que vale la pena dejar escrito:</b> la nota de prensa del 2 de diciembre con el primer informe de "
 "progreso del euro digital, que anuncia el piloto para el segundo semestre de 2027 con diecinueve bancos "
 "centrales nacionales y treinta y seis proveedores de servicios de pago, tiene <b>cero menciones de seguridad, "
 "resiliencia, incidentes o terceros</b>."),

("fin", "Poscuántico · Banco de España y Banco de Portugal · EBA", True,
 "El Banco de España y el Banco de Portugal han lanzado una <b>iniciativa conjunta para coordinar la migración "
 "poscuántica del sector financiero ibérico</b>, y la autoridad bancaria europea fija 2030 y 2035 el mismo día; "
 "los dos documentos tienen <b>cero menciones de DORA</b>",
 "<b>La pieza española está en el recuadro 2 del Informe de Estabilidad Financiera de otoño</b>, publicado el "
 "<b>3 de diciembre de 2026</b>, con cierre de datos el 18 de noviembre. "
 "<b>Y es iniciativa, no estudio:</b> «se ha lanzado una iniciativa conjunta» que pretende, primero, el "
 "intercambio de conocimiento y referencias. "
 "<b>Segundo, y es lo que toca a un cliente:</b> «coordinar el análisis de <b>dependencias compartidas y del grado "
 "de preparación de terceros relevantes</b>, con el fin de detectar concentraciones, retrasos o secuencias "
 "problemáticas». "
 "<b>Y tercero, se contempla estudiar el desarrollo de un espacio de pruebas</b> para ejercicios conjuntos y "
 "acotados de compatibilidad, continuidad y mecanismos de seguridad. "
 "<b>Con el límite de alcance que el propio Banco de España escribe:</b> esta orientación «<b>no sustituye la "
 "responsabilidad individual de las entidades bancarias</b>» ni favorece soluciones tecnológicas concretas. "
 "<b>El estado del arte, literal y útil para frenar alarmismos:</b> «a fecha de septiembre de 2026 <b>no hay "
 "evidencia conocida de que exista un ordenador cuántico capaz de comprometer a gran escala</b> la criptografía de "
 "clave pública utilizada por el sistema financiero». "
 "<b>Y el argumento menos obvio y más citable del recuadro:</b> los actores más rezagados «pueden <b>obligar al "
 "resto del ecosistema a mantener mecanismos de compatibilidad basados en algoritmos heredados</b>, prolongando la "
 "exposición colectiva». "
 "<b>La pieza europea es del mismo 3 de diciembre</b>, y es la ficha de tendencias de innovación de la autoridad "
 "bancaria. "
 "<b>Su línea de plazos, literal:</b> «las entidades deben empezar a prepararse para la transición a criptografía "
 "poscuántica: <b>para finales de 2030 en los casos de uso de riesgo alto, y para finales de 2035 en los de riesgo "
 "medio</b>». "
 "<b>Y la nota al pie que un cliente tiene que leer dos veces:</b> «la hoja de ruta coordinada <b>no define los "
 "casos de uso de riesgo alto o medio; estos deben ser determinados por cada entidad financiera mediante "
 "evaluaciones basadas en riesgo</b>».",
 "<b>Porque es la primera vez que dos bancos centrales de la Unión coordinan una migración criptográfica por "
 "sector</b>, y porque la decisión de clasificación, que es lo difícil, queda delegada en la entidad. "
 "<b>Eso es exactamente el trabajo que hay que vender:</b> inventario criptográfico, clasificación de casos de uso "
 "por riesgo y plan de migración con prueba de compatibilidad con terceros. "
 "<b>Los seis factores que la autoridad bancaria enumera son el índice de ese trabajo:</b> gobernanza estratégica, "
 "inventario criptográfico, priorización, criptoagilidad, dependencias de terceros y cooperación. "
 "<b>Y el dato incómodo es el que de verdad hay que contar, porque es la divergencia de encaje jurídico más útil "
 "de la semana.</b> "
 "<b>El informe español tiene cero menciones de DORA</b>, medido con límite de palabra sobre un documento de "
 "sesenta y cinco páginas. "
 "<b>Y la ficha europea también:</b> cero de DORA, cero de proveedores críticos, cero de «resilience» y cero del "
 "marco de pruebas de penetración. "
 "<b>Mientras la Comisión hizo justo lo contrario el mismo 3 de diciembre:</b> ancló la preparación poscuántica "
 "del sector financiero en <b>la gobernanza criptográfica de DORA</b>, diciendo que «DORA proporciona un marco "
 "común para la resiliencia operativa digital, <b>incluida la gobernanza criptográfica</b>». "
 "<b>Tres documentos del mismo día y tres encajes distintos:</b> el Banco de España lo trata como estabilidad "
 "financiera, la autoridad bancaria como vigilancia de la innovación y la Comisión como obligación ya vigente de "
 "DORA. "
 "<b>Al cliente le conviene el tercero</b>, porque es el único que convierte el poscuántico en algo exigible hoy "
 "y no en una recomendación para 2030.",
 'El <a href="https://www.bde.es/wbe/es/publicaciones/estabilidad-financiera-politica-macroprudencial/informe-'
 'estabilidad-financiera/informe-de-estabilidad-financiera-otono-2026.html" @L>Informe de Estabilidad Financiera '
 'de otoño de 2026 del Banco de España</a>, recuadro 2, página 60. La '
 '<a href="https://www.eba.europa.eu/publications-and-media/press-releases/nearly-all-eu-banks-use-ai-tokenisation'
 '-gaining-momentum-and-preparations-quantum-related-security" @L>ficha de tendencias de innovación de la '
 'autoridad bancaria europea</a>, de 3 de diciembre de 2026, con su nota 9.',
 "<b>Choque de cifras a dos días, y hay que decir cuál es cuál.</b> "
 "<b>El 1 de diciembre el Banco Central Europeo dijo «más del 90 %» de uso de IA</b> en los bancos «bajo nuestra "
 "supervisión», con datos de un ejercicio de finales de <b>2025</b>. "
 "<b>El 3 de diciembre la autoridad bancaria dijo «99 %»</b>, con su cuestionario de evaluación de riesgos de "
 "<b>2026</b> y universo de la Unión y del Espacio Económico Europeo. "
 "<b>No son contradictorias, son tres cosas distintas:</b> distinto universo, distinta encuesta y distinta "
 "antigüedad del dato. Al citar hay que decir las tres o circulará como una sola cifra. "
 "<b>Otras cifras de la ficha europea, por si hacen falta:</b> IA de propósito general en el 92 % de las "
 "entidades, agentes de IA en el <b>65 %</b>, pagos con IA agéntica en el 5 % en uso, nube o borde en el 96 %, y "
 "computación cuántica en el 1 % con un 5 % probándola. "
 "<b>Y un dato de concentración de terceros que vale para una conversación de registro de información:</b> «más "
 "del <b>72 %</b> de las entidades encuestadas declaran usar modelos del <b>mismo desarrollador de modelos</b>», "
 "y «el 60 % de los proveedores terceros de IA se apoyan en sus propios servicios de nube». "
 "<b>Y el falso positivo de siempre, remedido en cuatro corpus distintos esta semana:</b> buscar «dora» sin límite "
 "de palabra da cuatro aciertos en el informe español, todos por «aseguradoras», «desarrolladoras», «exportadora» "
 "e «hiperescaladoras», y cero con límite de palabra."),
]

ITEMS += [

("fin", "TIBER-ES · Hallazgo propio · 1.785 días", True,
 "La página y la guía de TIBER-ES del Banco de España llevan <b>1.785 días sin tocarse</b>, tienen <b>cero "
 "menciones de DORA</b>, mantienen el marco como voluntario y citan documentos del Banco Central Europeo con "
 "nombres que ya no existen",
 "<b>No hay novedad en la ventana, y la comprobación destapa algo publicable.</b> "
 "<b>La guía española lleva 1.785 días sin modificarse</b> según su propia cabecera de servidor, con fecha de "
 "enero de 2022, y la inglesa 1.669, con fecha de mayo de 2022. "
 "<b>Las dos son anteriores a la aplicación de DORA</b>, que fue el 17 de enero de 2025, hace 689 días, y por "
 "tanto anteriores a todo el régimen de pruebas de penetración obligatorias. "
 "<b>La página tiene cero menciones de DORA, cero de 2025, cero de 2026 y cero del reglamento que fija los "
 "requisitos del probador:</b> medido sobre el bloque principal, 4.142 caracteres. "
 "<b>Encuadra TIBER-ES solo como adopción nacional del marco europeo</b>, y mantiene el carácter voluntario: "
 "«cualquier institución financiera o infraestructura de mercado que opere en España puede someterse a una prueba "
 "TIBER-ES, <b>de manera voluntaria</b>». "
 "<b>Y no distingue ese régimen voluntario del obligatorio de DORA</b> para las entidades designadas, que es "
 "justo la pregunta que lleva a esa página. "
 "<b>Cita además dos documentos del Banco Central Europeo con nombres retirados:</b> habla de la guía del equipo "
 "blanco, cuando la página vigente del Banco Central ya no usa ese nombre y en su lista de cinco equipos el equipo "
 "blanco <b>se llama ahora equipo de control</b>. "
 "<b>Y hay una errata literal en la página de la autoridad propietaria del marco:</b> escribe «<b>TLTP</b>» dos "
 "veces y «TLPT» una, invirtiendo dos letras de la sigla de las pruebas de penetración basadas en amenazas.",
 "<b>Porque es el escenario real de un cliente designado para pruebas de penetración bajo DORA</b> que busca en el "
 "sitio de su supervisor la guía aplicable. "
 "<b>Lo que encuentra es un marco de 2022, voluntario</b>, que no nombra DORA ni el reglamento que fija los "
 "requisitos del probador. "
 "<b>Y la coincidencia temporal lo agrava:</b> la corrección de errores del 26 de noviembre amplía precisamente la "
 "regla de independencia del probador, y no hay nada en el canal español que lo recoja. "
 "<b>El cambio de esa corrección es el que hay que explicarle al cliente, porque le toca los contratos.</b> "
 "<b>Donde decía «un proveedor de inteligencia sobre amenazas» ahora dice «<b>un proveedor</b>»</b>, en el "
 "requisito de que el probador no tenga relación laboral con quien haga equipo azul en la misma entidad. "
 "<b>Eso amplía la regla de independencia a cualquier proveedor</b>, lo que alcanza a proveedores de centro de "
 "operaciones de seguridad, de detección y respuesta gestionada y de consultoría defensiva. "
 "<b>Y la segunda corrección de fondo repara una remisión imposible:</b> donde el formulario del anexo VIII "
 "remitía al «artículo 5, apartado 3, párrafo segundo» ahora remite al «artículo 7, apartado 2, párrafo segundo». "
 "<b>El artículo 5 solo tiene dos apartados:</b> la remisión anterior apuntaba a una disposición <b>inexistente</b>, "
 "y el destino nuevo es la excepción que permite contratar probadores que no cumplen los requisitos. "
 "<b>Ese campo del formulario solo se vuelve operable con esta corrección</b>, y es más de fondo que la del "
 "considerando. "
 "<b>Dato institucional reutilizable, de la propia página:</b> el Banco de España es la autoridad propietaria del "
 "marco local, pero cuenta con la colaboración estrecha de la Comisión Nacional del Mercado de Valores y de la "
 "Dirección General de Seguros y Fondos de Pensiones, y el equipo está liderado por el Banco con las dos.",
 'La <a href="https://www.bde.es/wbe/es/entidades-profesionales/supervisadas/normativa-guias-recomendaciones/'
 'tiber-es/" @L>página de TIBER-ES del Banco de España</a> y su '
 '<a href="https://www.bde.es/f/webbde/INF/MenuHorizontal/Servicios/TIBER-ES/Guia_implantacion_Tiber.pdf" @L>guía '
 'de implantación</a>, que es la ruta viva en español. Y la corrección de errores: '
 '<a href="http://data.europa.eu/eli/reg_del/2025/1190/corrigendum/2026-11-26/oj" @L>corrección del Reglamento '
 'Delegado (UE) 2025/1190, Diario Oficial L 2026/91002 de 26 de noviembre de 2026</a>.',
 "<b>Lo que no se ha podido comprobar, dicho con la frase que toca.</b> "
 "<b>No se ha localizado ninguna versión de la guía de TIBER-ES posterior a DORA:</b> tres intentos por tres "
 "rutas, dos de ellas con error, y la búsqueda acotada al dominio devuelve las dos guías de 2022. "
 "<b>No se puede afirmar que no exista una versión más reciente no publicada en esas rutas</b>, solo que por esas "
 "tres vías no aparece. <b>No reconfirmado en fuente primaria esta semana.</b> "
 "<b>Y el detector barato para la próxima edición queda fijado:</b> la fecha de última modificación de la guía en "
 "español, hoy enero de 2022, y el recuento de menciones de DORA en la página, hoy cero. "
 "<b>Aviso de ruta, porque cuesta encontrarla:</b> el nombre de fichero de la guía en español no sigue el patrón "
 "del de la inglesa, y la ruta que parece canónica redirige y acaba en error."),

("fin", "ESMA · Acción supervisora común sobre IA · CNMV", False,
 "La autoridad europea de mercados lanzará con las autoridades nacionales una <b>acción supervisora común sobre el "
 "uso de IA en servicios de inversión</b> durante 2027, y uno de sus tres focos es la <b>vigilancia de herramientas "
 "de IA de terceros</b>",
 "<b>Anunciado el 1 de diciembre de 2026</b>, con base jurídica en la directiva de mercados de instrumentos "
 "financieros y no en DORA. "
 "<b>El objeto, literal:</b> examinar «cómo las empresas usan inteligencia artificial y otras tecnologías "
 "innovadoras al prestar servicios de inversión». "
 "<b>Tres focos declarados, y el segundo es el que importa:</b> «Gobernanza y vigilancia. <b>Quién es responsable "
 "de las herramientas de IA y de sus resultados</b>, cómo se aprueban y se supervisan los usos nuevos, si el "
 "personal está adecuadamente formado, y <b>cómo vigilan las empresas las herramientas de IA de terceros o "
 "disponibles públicamente</b>». "
 "<b>Los otros dos son el uso en servicios de inversión y los riesgos y salvaguardias.</b> "
 "<b>Y el calendario es explícito:</b> «la autoridad y las autoridades nacionales llevarán a cabo la acción "
 "<b>durante 2027</b>».",
 "<b>Porque para una empresa de servicios de inversión española esto se traduce en que la Comisión Nacional del "
 "Mercado de Valores le pedirá precisamente eso durante 2027</b>, y conviene tener la respuesta antes. "
 "<b>Y porque hay un solapamiento que no hay que fundir:</b> el eje de gobernanza de herramientas de IA de "
 "terceros se cruza con el registro de información de DORA, pero la base jurídica es la directiva de mercados. "
 "<b>Son dos expedientes distintos</b> y conviene no responder a uno con la documentación del otro. "
 "<b>La pregunta que un cliente no suele tener respondida es la primera:</b> quién es el responsable nombrado de "
 "cada herramienta de IA y de sus resultados. "
 "<b>Y la segunda es la de las herramientas disponibles públicamente</b>, que casi nunca están en el inventario "
 "porque nadie las contrató. "
 "<b>Eso conecta directamente con el criterio danés de esta misma edición:</b> políticas escritas que prohíben "
 "usar IA pública no bastan, hacen falta medidas técnicas y control de eficacia.",
 'La <a href="https://www.esma.europa.eu/press-news/esma-news/esma-and-national-authorities-examine-use-ai-'
 'investment-services" @L>nota de la autoridad europea de mercados de 1 de diciembre de 2026</a>.',
 "<b>Dos ceros de la ventana que conviene dejar escritos, los dos con prueba de control.</b> "
 "<b>Cero consultas abiertas de DORA en las tres autoridades europeas:</b> hay cinco consultas abiertas en total y "
 "ninguna de resiliencia operativa digital. "
 "<b>Y cero comunicaciones de ciberseguridad al mercado español:</b> barridos los dos registros de la Comisión "
 "Nacional del Mercado de Valores del 23 de noviembre al 6 de diciembre, 168 asientos de otra información "
 "relevante en diecisiete páginas y trece de información privilegiada, con cero en todo el vocabulario, en español "
 "y en inglés. "
 "<b>Con prueba de control positivo superada:</b> «2026» aparece 242 veces y «S.A» 120 en el bloque de resultados, "
 "que es lo que demuestra que el extractor lee de verdad. "
 "<b>El agujero declarado de la edición pasada queda cerrado:</b> los cinco días que no se cubrieron, del 23 al 26 "
 "y el 29 de noviembre, están cubiertos ahora. "
 "<b>Y salen dos correcciones de método con efecto directo sobre los falsos ceros.</b> "
 "<b>El portal sirve el contenido en inglés si no se le pide español:</b> sin cabecera de idioma devuelve «Page 1 "
 "out of 17» y «Register number», lo que fabricaría un cero perfecto para cualquier vocabulario español. "
 "<b>Y no son diez páginas, son diecisiete:</b> un barrido planificado para nueve habría perdido siete. "
 "<b>La buena noticia es que funciona sin navegador</b>, y que el control de cierre de la serie es el error que "
 "devuelve la página siguiente a la última, no el número de páginas."),
]

ITEMS += [

("std", "ISO/IEC · SC 27 y SC 42 · Diecinueve cambios de etapa", True,
 "Se publica la primera norma de <b>verificación y validación de sistemas de IA</b>, la guía de aplicación de la "
 "ISO/IEC 27001 entra en <b>voto de doce semanas</b>, y la norma de divulgación de vulnerabilidades vuelve a "
 "borrador <b>por tercera vez en once meses</b>",
 "<b>Barrido completo y con prueba de cobertura:</b> 676 fichas de los dos subcomités, las 676 con respuesta y con "
 "fecha, y <b>19 cambios de etapa</b> dentro de la ventana. "
 "<b>La única norma publicada es de IA:</b> la <b>ISO/IEC TS 42119-3:2026</b>, «Pruebas de la IA, parte 3: análisis "
 "de verificación y validación de sistemas de IA», alcanzó la etapa de publicación el <b>2 de diciembre de "
 "2026</b>. "
 "<b>Y completa una serie:</b> la parte 2, de visión general de las pruebas de sistemas de IA, es de noviembre de "
 "2025. "
 "<b>La segunda pieza es la que más va a notar un auditado:</b> la <b>ISO/IEC DIS 27003</b>, la guía de aplicación "
 "de la 27001:2022, pasó a <b>voto de doce semanas el 2 de diciembre</b>, de modo que cierra en torno al 24 de "
 "febrero de 2027. "
 "<b>Con un antecedente que conviene conocer:</b> ese documento <b>ya fue devuelto una vez al grupo de trabajo</b>, "
 "en abril de 2026. "
 "<b>La tercera es un retroceso y es de las que más importan para el Reglamento de Ciberresiliencia:</b> la "
 "<b>ISO/IEC 30111</b>, de tratamiento y divulgación de vulnerabilidades, volvió a borrador de trabajo el 1 de "
 "diciembre. "
 "<b>Van tres reinicios en once meses:</b> enero, junio y diciembre de 2026. "
 "<b>En criptografía hay movimiento de fondo:</b> dos modificaciones pasaron a etapa de aprobación el 3 de "
 "diciembre, una de cifrados de bloque ajustables y otra de criptografía ligera con cifrado autenticado, y la "
 "norma de pruebas de conformidad de algoritmos criptográficos entró en consulta de comité. "
 "<b>Y cinco normas de 2021 cerraron su revisión sistemática el 3 de diciembre</b>, entre ellas la de "
 "<b>relaciones con proveedores</b>, la de sellado de tiempo y la de gestión de claves entre dominios.",
 "<b>Porque la 27003 condiciona lo que un auditor pedirá como «guía de aplicación» de la 27001</b>, y porque su "
 "revisión está en el único punto del ciclo en el que todavía se puede influir. "
 "<b>Doce semanas de voto significan que el texto definitivo no estará antes de la primavera de 2027</b>, y que "
 "cualquier cliente que esté implantando ahora lo hará con la guía vieja. "
 "<b>La 42119-3 es el soporte técnico que faltaba para el Reglamento de IA:</b> es la norma de método para la "
 "verificación interna que exige su artículo 17 y para las evidencias que pedirá una auditoría de sistema de "
 "gestión de IA. "
 "<b>Quien esté montando un sistema de gestión de IA ya tiene norma de método para la verificación y la "
 "validación</b>, que es exactamente lo que no tenía. "
 "<b>Y el retroceso de la 30111 tiene una consecuencia de calendario que conviene decir:</b> es la norma más "
 "cercana al artículo 13 y al anexo I del Reglamento de Ciberresiliencia, y con tres reinicios en once meses <b>no "
 "habrá norma a tiempo para diciembre de 2027</b>. "
 "<b>Eso significa que la gestión de vulnerabilidades del Reglamento habrá que documentarla sin norma "
 "internacional de referencia</b>, o apoyándose en la versión actual. "
 "<b>Y una cautela sobre las cinco revisiones sistemáticas:</b> el cierre del voto no dice el resultado. "
 "<b>Confirmar, revisar o retirar se publica después</b>, y los campos están vacíos en las cinco fichas, de modo "
 "que <b>no se puede afirmar que se confirmen ni que se revisen</b>.",
 'El catálogo del subcomité de seguridad de la información y el del de inteligencia artificial en el espejo '
 '<a href="https://committee.iso.org/committee/45306/x/catalogue/p/0/u/1/w/1/d/1" @L>committee.iso.org</a>, y la '
 'ficha de la norma publicada, <a href="https://committee.iso.org/standard/85072.html?browse=tc" @L>ISO/IEC TS '
 '42119-3:2026</a>, con su ciclo de vida completo.',
 "<b>La norma que dará formato a la notificación de incidentes de IA sigue atascada, y hay que corregir una fecha "
 "propia.</b> "
 "<b>La ISO/IEC CD 25870, «elementos de datos para notificar incidentes de sistemas de IA», sigue en cierre de "
 "periodo de comentarios</b> desde el 17 de noviembre de 2026, sin movimiento en la ventana. "
 "<b>Y los pasos siguientes están vacíos en la ficha:</b> ni devolución al grupo ni aprobación para registrar como "
 "proyecto de norma internacional, de modo que <b>no hay norma de formato a la vista</b>. "
 "<b>La corrección es nuestra:</b> este boletín escribió que ese movimiento fue seis días antes de la edición "
 "pasada, y fueron <b>trece</b>. El 17 de noviembre, no el 24. "
 "<b>Y las normas bandera no se movieron:</b> verificadas ficha a ficha, la 27001, la 27002, la 27005, la 42001, "
 "la 42005, la 42006 y la 42106 siguen todas en su etapa de publicación anterior. "
 "<b>Cierre de un arrastre de la edición 010, y conviene decirlo de una vez:</b> la <b>ISO/IEC 27028 está "
 "publicada</b>, desde el 11 de noviembre de 2026, de modo que lo que era falso entonces es verdadero ahora. "
 "<b>Dos hallazgos de contexto que el barrido saca y que conviene fichar:</b> la <b>27090</b>, sobre amenazas y "
 "compromisos de seguridad a sistemas de IA, ya está publicada desde el 14 de octubre de 2026, y la <b>FDIS "
 "27091</b>, de protección de la privacidad en IA, está en etapa de aprobación desde el 2 de noviembre, de modo "
 "que su publicación es inminente. "
 "<b>Y la trampa de las fichas sigue viva:</b> la dirección por número de norma con extensión no es la ficha y "
 "devuelve normas equivocadas con código de éxito; la forma que resuelve es sin extensión y con el parámetro de "
 "comité."),

("std", "JTC 21 · NIST · Normas del Reglamento de IA", False,
 "La norma europea de <b>ciberseguridad del artículo 15 del Reglamento de IA</b> está en aprobación formal, y "
 "sigue habiendo <b>una sola norma armonizada citada</b> de todo ese Reglamento",
 "<b>El catálogo del comité europeo refrescó seis fichas el 4 de diciembre</b>, y son las partes 3 a 8 de la serie "
 "de requisitos de sistemas de IA. "
 "<b>Cada parte va con su artículo:</b> registro de actividad por el artículo 12, transparencia por el 13, "
 "supervisión humana por el 14, y exactitud, robustez y <b>ciberseguridad</b> por el 15. "
 "<b>Las etapas son desiguales:</b> las partes de registro, supervisión humana y <b>ciberseguridad</b> están en "
 "etapa 50, es decir texto final en aprobación formal; transparencia en 40; exactitud y robustez en 30. "
 "<b>Cautela obligada, porque el campo engaña:</b> la fecha del 4 de diciembre es de <b>actualización del registro "
 "en el catálogo del comité</b>, no de cambio de etapa, y el único cambio de etapa reciente es del 25 de "
 "noviembre y de otras dos partes. "
 "<b>Lo correcto es decir que el catálogo refrescó las fichas</b>, no que las normas cambiaran de etapa. "
 "<b>Y el dato de estado que hay que sostener:</b> de las doce normas marcadas como armonizadas en ese catálogo, "
 "<b>solo una tiene cita en el Diario Oficial</b>, la de sistema de gestión de la calidad para el Reglamento de "
 "IA, del artículo 17. "
 "<b>Las once restantes no están citadas</b>, de modo que hay una sola norma armonizada vigente de todo el "
 "Reglamento de IA. "
 "<b>En el instituto estadounidense de normas hay una sola publicación en la ventana:</b> el <b>IR 8546</b>, "
 "segundo borrador público del perfil del marco de ciberseguridad para fabricación de semiconductores, del <b>2 de "
 "diciembre de 2026</b>.",
 "<b>Porque la parte 8 es la que dará presunción de conformidad al requisito de ciberseguridad de los sistemas de "
 "IA de alto riesgo</b>, y está en el último escalón antes de publicarse. "
 "<b>Para un cliente que esté preparando un sistema de alto riesgo, eso es una buena noticia con fecha incierta:</b> "
 "el texto está cerrado pero la cita en el Diario Oficial, que es lo que da la presunción, no tiene calendario. "
 "<b>Y el contraste con el Reglamento de Ciberresiliencia es ilustrativo:</b> el de IA tiene una norma citada y el "
 "de Ciberresiliencia ninguna, aunque su hito de organismos notificados venza esta misma semana. "
 "<b>Del borrador estadounidense interesan sobre todo los tres cambios que el propio instituto declara</b> frente "
 "a su versión de 2025. "
 "<b>Afina la relación con el perfil general de fabricación</b>, actualiza el contenido de las tablas del marco y "
 "<b>retira las tablas de criticidad</b>. "
 "<b>Y añade una aclaración que es la que un responsable de seguridad necesita antes de citarlo en un pliego:</b> "
 "aclara «la naturaleza <b>voluntaria y no regulatoria</b> del perfil». "
 "<b>Su autoría mixta explica el peso que tendrá:</b> el instituto con dos fabricantes de equipos de litografía y "
 "varios fabricantes de semiconductores entre los autores. "
 "<b>Para un cliente europeo es la referencia técnica que acompañará</b> a la política europea de "
 "semiconductores y al encaje de la cadena de suministro de microelectrónica en NIS2.",
 'La ficha del <a href="https://csrc.nist.gov/pubs/ir/8546/2pd" @L>NIST IR 8546, segundo borrador público, de 2 de '
 'diciembre de 2026</a>, con su historial de documento y el plazo de comentarios. Y el catálogo del comité europeo '
 'de normalización de inteligencia artificial en <a href="https://www.jtc21.eu/" @L>jtc21.eu</a>.',
 "<b>Aviso de datación del instituto estadounidense, y es la trampa documentada.</b> "
 "<b>Su campo de fecha de publicación da solo el mes</b> para este tipo de documentos, de modo que el día hay que "
 "sacarlo del historial del documento, que aquí dice 2 de diciembre de 2026. "
 "<b>Y hay una divergencia de un día que conviene declarar:</b> su entrada de novedades dice «creado el 1 de "
 "diciembre, actualizado el 2» y se titula con el 2. <b>Manda el documento:</b> 2 de diciembre. "
 "<b>Cero en el resto del instituto, con prueba de control:</b> el listado completo ordenado por fecha no tiene "
 "ninguna otra publicación en la ventana, y su página de novedades tiene una sola entrada en diciembre y seis en "
 "noviembre. "
 "<b>Nada de criptografía poscuántica en la ventana:</b> su documento de transición a las normas poscuánticas se "
 "publicó en versión final el 27 de octubre de 2026. "
 "<b>Y una incidencia de acceso que no se convirtió en cero:</b> dos rutas del instituto devolvieron error de "
 "servidor al primer intento y respondieron al reintentar. <b>Un error transitorio no es ausencia de "
 "publicación.</b> "
 "<b>Sobre el organismo que sustituyó a los dos foros de acreditación, una laguna honesta:</b> su página de "
 "novedades <b>no existe</b>, devuelve error con dos herramientas distintas y sus propios metadatos dicen «próxima "
 "apertura». "
 "<b>Por tanto no se puede afirmar ni negar actividad suya en la ventana:</b> <b>no reconfirmado en fuente primaria "
 "esta semana</b>. Lo que sí se mantiene es que hay que decir «documentos obligatorios» del organismo nuevo, y no "
 "de los dos foros que cesaron el 1 de enero de 2026."),
]

ITEMS += [

("ai", "Reglamento de IA · 2 de diciembre · Las dos obligaciones", True,
 "Las dos obligaciones del 2 de diciembre ya se aplican, y las dos traen excepciones que hay que leer antes de "
 "alarmar a nadie: el marcado legible por máquina tiene <b>tres excepciones</b> y la prohibición nueva tiene un "
 "<b>puerto seguro condicionado a salvaguardias</b>",
 "<b>La primera es un periodo transitorio que venció:</b> el artículo 111.4, añadido por el reglamento ómnibus "
 "digital, daba hasta el <b>2 de diciembre de 2026</b> a los sistemas generativos de audio, imagen, vídeo o texto "
 "<b>introducidos en el mercado antes del 2 de agosto de 2026</b> para cumplir el artículo 50.2. "
 "<b>El 50.2 obliga a marcar en formato legible por máquina</b> y a que sea posible detectar que el resultado ha "
 "sido generado o manipulado artificialmente. "
 "<b>Pero tiene tres excepciones, no una, y son literales:</b> no se aplica cuando los sistemas «desempeñen una "
 "función de <b>apoyo a la edición estándar</b>», cuando «<b>no alteren sustancialmente los datos de entrada</b> "
 "facilitados por el responsable del despliegue o su semántica», o cuando «estén <b>autorizados por ley</b> para "
 "detectar, prevenir, investigar o enjuiciar delitos». "
 "<b>Y hay una cláusula que modula la calidad exigida, no el deber:</b> las soluciones han de ser eficaces, "
 "interoperables, sólidas y fiables «en la medida en que sea técnicamente viable», teniendo en cuenta los costes y "
 "el estado de la técnica. "
 "<b>La segunda son las prohibiciones nuevas del artículo 5</b>, letras b bis) y b ter) y apartados 1 bis y 1 "
 "ter, aplicables desde el mismo 2 de diciembre. "
 "<b>Prohíben los sistemas que generen o manipulen material íntimo no consentido de persona identificable</b>, y "
 "los que generen material de abuso sexual infantil. "
 "<b>Y el puerto seguro está en el ordinal ii) del apartado 1 bis, letra a):</b> la prohibición de introducir en el "
 "mercado solo muerde cuando el resultado sea «razonablemente previsible y reproducible, sin requerir "
 "modificaciones técnicas sustanciales», <b>y</b> el sistema «no disponga de medidas técnicas de seguridad "
 "razonables y adecuadas y de otras salvaguardias» para evitarlo de forma fiable y para corregir el uso indebido "
 "observado o notificado. "
 "<b>La conjunción es «y»:</b> son dos condiciones acumulativas, y tener salvaguardias adecuadas es literalmente "
 "lo que saca al sistema de la prohibición.",
 "<b>Porque es donde este boletín no se puede pasar de frenada</b>, y porque la lectura simplificada es falsa en "
 "las dos obligaciones. "
 "<b>El 2 de diciembre no obliga a marcar todo:</b> obliga a que los sistemas generativos ya en el mercado cumplan "
 "el 50.2 con sus tres excepciones y con su cláusula de viabilidad técnica. "
 "<b>Y la prohibición nueva no prohíbe el sistema de propósito general capaz de producir ese material:</b> lo "
 "prohíbe solo si concurren las dos cosas del ordinal ii). "
 "<b>Pero hay un límite al puerto seguro que hay que decir o se sobrevende:</b> los ordinales i) y ii) van unidos "
 "por «<b>o</b>», y el i) es que esa generación «sea la <b>finalidad prevista</b> del sistema». "
 "<b>Si generar ese material es la finalidad prevista, la prohibición muerde igualmente y las salvaguardias no "
 "salvan.</b> "
 "<b>Y el uso se rige por otra letra:</b> la b) prohíbe el uso cuando el responsable del despliegue usa el sistema "
 "con ese fin, <b>sin test de salvaguardias</b>. "
 "<b>El proyecto de directrices dice qué cuenta como salvaguardia adecuada</b>, y es el material técnico más "
 "aprovechable del año para vender control de modelos. "
 "<b>Enumera ocho familias:</b> limpieza de datos y controles de conjuntos de datos, entrenamiento de rechazo, "
 "diseño seguro de las instrucciones del sistema, controles de entrada y salida y filtros, restricciones de "
 "funcionalidad y uso, verificación del consentimiento, mecanismos de detección de abuso y mecanismos de "
 "notificación y actuación. "
 "<b>Con dos frases que van directas a un pliego.</b> "
 "<b>La primera cierra una puerta habitual:</b> «una cláusula en las condiciones de servicio que prohíba a los "
 "usuarios usar el sistema para generar ese contenido <b>no constituye, por sí misma, una salvaguardia "
 "suficiente</b>». "
 "<b>Y la segunda cierra la otra:</b> «<b>ninguna medida aislada debe presumirse suficiente en todos los casos, y "
 "en la mayoría hará falta una combinación</b>». "
 "<b>Y un punto para quien vaya a hacer pruebas:</b> «la <b>incapacidad de reproducir</b> un resultado prohibido "
 "observado previamente durante pruebas o auditorías posteriores <b>no excluye</b>, por sí misma, la previsibilidad "
 "razonable de ese resultado».",
 'El <a href="http://data.europa.eu/eli/reg/2026/1744/oj" @L>Reglamento (UE) 2026/1744</a>, puntos 7, 39 y 40, que '
 'es el que introduce el artículo 111.4 y las prohibiciones nuevas, y el '
 '<a href="http://data.europa.eu/eli/reg/2024/1689/oj" @L>Reglamento (UE) 2024/1689</a>, artículos 5 y 50. El '
 'comunicado de la Comisión: <a href="https://digital-strategy.ec.europa.eu/en/news/eu-ban-ai-nudification-apps-'
 'starts-apply" @L>«EU ban on AI nudification apps starts to apply», de 2 de diciembre de 2026</a>. Y la consulta '
 'del proyecto de adenda, abierta hasta el 8 de enero de 2027: '
 '<a href="https://digital-strategy.ec.europa.eu/en/consultations/consultation-draft-guidelines-prohibited-'
 'practices-ai-systems-generating-non-consensual-intimate" @L>ficha de la consulta</a>.',
 "<b>Aquí hay un hallazgo propio, y además una corrección a cómo iba a contarse.</b> "
 "<b>La página de política de la Comisión sobre transparencia de contenido generado por IA se actualizó el 1 de "
 "diciembre, el día antes del vencimiento, y no menciona el plazo:</b> cero apariciones de «111», de «2 December», "
 "de «transitional» y de «before 2 August». "
 "<b>Pero la Comisión sí publica el plazo, en otros dos sitios suyos</b>, y eso cambia la conclusión. "
 "<b>Su cronología de implantación del Reglamento lo recoge expresamente</b> para el 2 de diciembre de 2026, con "
 "las prohibiciones nuevas y «el plazo transitorio para ciertos proveedores de sistemas que generan contenido "
 "sintético» ya en el mercado. "
 "<b>Y su documento de preguntas frecuentes del artículo 50 lo llama «periodo de gracia limitado»</b> y menciona "
 "la fecha. "
 "<b>Lo señalable no es que la Comisión lo oculte, y publicarlo así sería falso y refutable en un clic.</b> "
 "<b>Lo señalable es otra cosa:</b> la página a la que llega quien busca «transparencia de contenido generado por "
 "IA» <b>no lleva el plazo</b>, y se actualizó el día antes sin añadirlo. "
 "<b>Segunda precisión, también de encuadre:</b> lo que la Comisión hizo el 2 de diciembre <b>sí es acción del "
 "Reglamento de IA</b>, y principalmente. "
 "<b>Lo que hay además, y es adicional, son cuatro requerimientos de información del Reglamento de Servicios "
 "Digitales</b> a dos tiendas de aplicaciones, un buscador y una red social, sobre la disponibilidad de esas "
 "aplicaciones y las medidas de mitigación. "
 "<b>Lo que no hubo fue ninguna acción referida al plazo del 50.2.</b> "
 "<b>Y tercera precisión, de instrumento:</b> la consulta que cierra el 8 de enero es de las directrices del "
 "<b>artículo 5</b>, no de las de transparencia del artículo 50, que ya están publicadas y no están en consulta. "
 "<b>Confundirlas mezcla dos instrumentos distintos.</b> "
 "<b>Y la multa, por si hace falta:</b> hasta <b>35.000.000 de euros</b> o, si el infractor es una empresa, hasta "
 "el <b>7 % de su volumen de negocios mundial total</b>, la cuantía que sea superior."),

("ai", "AESIA · 121/000096 caducado · Quién multa en España", True,
 "El 2 de diciembre entraron en aplicación dos prohibiciones cuya multa máxima es de 35 millones de euros o el "
 "7 % del volumen de negocios mundial, y <b>en España no hay ninguna autoridad que pueda imponerlas</b>",
 "<b>El bloqueo institucional no ha cambiado nada, y está verificado con prueba de control.</b> "
 "<b>El proyecto de ley orgánica para el buen uso y la gobernanza de la inteligencia artificial, expediente "
 "121/000096, sigue caducado desde el 6 de octubre de 2026</b>, no «pendiente», y la distinción importa porque "
 "pendiente sugiere que avanza. "
 "<b>Verificado hoy en la ficha de tramitación con los tres campos que el método exige:</b> encabezado de "
 "legislatura, fecha de presentación del 28 de mayo de 2026 y título literal, con resultado «Concluido - "
 "(Caducado)». "
 "<b>Y publicado como caducado en el boletín de la Cámara</b> del 4 de noviembre de 2026, en la relación de "
 "iniciativas caducadas. "
 "<b>La consecuencia verificada:</b> hoy ninguna autoridad española puede imponer las multas de los artículos 99 y "
 "siguientes del Reglamento de IA. "
 "<b>Y no se puede arreglar por la vía rápida:</b> el artículo 86.1 de la Constitución impide que un real "
 "decreto-ley afecte a materia reservada a ley orgánica. "
 "<b>Barrido del Boletín Oficial de toda la ventana, con prueba de control positiva:</b> una sola coincidencia de "
 "inteligencia artificial o de la agencia en 1.360 asuntos, y es un anuncio de formalización de un contrato de "
 "servicio bancario de gestión de cuentas de la propia agencia. "
 "<b>Esa coincidencia es precisamente la prueba de que el barrido la encuentra cuando aparece.</b> "
 "<b>Lo único que la agencia publicó en la ventana es una nota de actividad divulgativa</b>, del 3 de diciembre, "
 "sobre su buzón ciudadano.",
 "<b>Porque es el contraste más brutal de la edición y conviene decirlo en una frase.</b> "
 "<b>El 2 de diciembre empezaron a aplicarse dos prohibiciones con multa de hasta 35 millones o el 7 %, y España "
 "no tiene quién la imponga.</b> "
 "<b>La ejecución la comparten las autoridades nacionales y la Oficina de IA</b>, de modo que en España lo que hay "
 "operativo es la vía europea y la judicial, no la administrativa nacional. "
 "<b>Y hay dos cosas que sí funcionan y conviene saber:</b> particulares y organizaciones pueden reclamar ante las "
 "autoridades competentes <b>o accionar directamente ante los tribunales</b>, y hay herramienta de reclamación "
 "específica para los sistemas del ámbito de la Oficina de IA. "
 "<b>Las cifras de la agencia española hay que darlas con su etiqueta, porque es divulgación y no supervisión:</b> "
 "su buzón ciudadano «ha atendido cerca de <b>1.500 consultas</b>» y «durante 2026 la agencia gestionó <b>861 "
 "peticiones</b>». "
 "<b>Esas 861 peticiones no son expedientes sancionadores ni actuaciones de vigilancia del mercado:</b> si alguien "
 "lo cuenta como actividad supervisora, miente. "
 "<b>Y para un cliente español la lectura práctica es doble.</b> "
 "<b>La buena:</b> no hay riesgo sancionador administrativo nacional inmediato por el Reglamento de IA. "
 "<b>La mala, y es la que hay que trabajar:</b> el riesgo llega por la Oficina de IA, por los tribunales y por "
 "otras autoridades europeas con las que un mismo hecho puede detonar dos expedientes, lo que esta misma edición "
 "documenta con la plantilla de cooperación interregulatoria.",
 'La nota de la agencia de <a href="https://aesia.digital.gob.es/es/actualidad/20261203-el-barometro-de-la-ia-en-'
 'espana-las-dudas-sobre-su-uso-y-regulacion-encabezan-las-consultas-a-la-aesia" @L>3 de diciembre de 2026</a>. Y '
 'el <a href="https://www.congreso.es/public_oficiales/L15/CONG/BOCG/D/BOCG-15-D-610.PDF" @L>Boletín Oficial de '
 'las Cortes Generales, serie D, número 610, de 4 de noviembre de 2026</a>, con las relaciones de iniciativas, '
 'donde consta el 121/000096 como caducado.',
 "<b>Nota de alcance que hay que declarar, y es la de siempre con esta fuente.</b> "
 "<b>El sitio del Congreso deniega el acceso automatizado</b> y no se ha intentado forzar, de modo que el cero "
 "sobre un posible proyecto nuevo se sostiene solo en el Boletín Oficial de la ventana. "
 "<b>Si se hubiera registrado una iniciativa nueva en la Cámara sin reflejo en el Boletín, no se vería desde "
 "aquí:</b> <b>no reconfirmado en fuente primaria esta semana</b> el registro de iniciativas del Congreso. "
 "<b>Y el aviso de método que ya costó un falso positivo perfecto se mantiene vivo:</b> en la vista de detalle del "
 "Congreso el valor correcto de legislatura es el romano, porque el número devuelve la Legislatura Constituyente "
 "con una ficha completa y creíble de 1978. "
 "<b>Esta semana no se ha reproducido porque se usó directamente el valor correcto</b>, y el aviso se conserva. "
 "<b>Dos rutas de la agencia, para quien venga:</b> su listado de noticias no existe y devuelve una página «en "
 "construcción», y la ficha de actualidad solo sirve el cuerpo con un captador que ejecute guiones."),
]

ITEMS += [

("ai", "CEPD · Plantilla de cooperación interregulatoria · 2 de diciembre", True,
 "El Comité Europeo de Protección de Datos publicó en versión final la <b>plantilla con la que las autoridades de "
 "datos firmarán acuerdos con otros reguladores</b>, sin ninguna noticia que lo anuncie, y a la vez pide a la "
 "Comisión una base jurídica para el intercambio de información",
 "<b>Es la segunda vez que su página de noticias omite un documento definitivo</b>, y por eso hay que cruzar "
 "siempre el listado de documentos con las autoridades nacionales. "
 "<b>El documento es del 2 de diciembre de 2026</b>, con triple verificación de fecha: la ficha, el canal de "
 "publicaciones y la cabecera del propio fichero coinciden. "
 "<b>Sustituye a la versión de julio de 2026</b>, cuya ficha ahora declara expresamente que ha sido sustituida, y "
 "refleja «los comentarios recibidos durante la consulta de <b>doce semanas</b>». "
 "<b>Es una nota explicativa más un acuerdo modelo de veinte artículos en cuatro capítulos</b>, y tres de esos "
 "artículos son los que cambian el riesgo de un cliente. "
 "<b>El artículo 10 institucionaliza el intercambio de información:</b> los firmantes se informan mutuamente de "
 "los hechos relevantes «<b>en particular para abrir procedimientos administrativos e investigaciones</b> sobre "
 "posibles infracciones de la legislación competencia del firmante receptor». "
 "<b>El artículo 12 crea una estrategia común de ejecución</b>, revisable, publicable, no vinculante y sin limitar "
 "las prioridades propias de cada uno. "
 "<b>Y el artículo 13 crea el procedimiento conjunto</b>, con equipo conjunto de tramitación, visitas conjuntas y "
 "una regla que es la que hay que leer dos veces: «un procedimiento conjunto dará lugar a <b>decisiones "
 "separadas</b>, cada una adoptada por el firmante competente dentro de su propio marco jurídico». "
 "<b>Hay además una regla de vinculación en el artículo 11:</b> un firmante <b>no puede apartarse</b> de una "
 "decisión ya adoptada por el otro sobre la misma conducta, aunque sí sacar sus propias conclusiones desde su "
 "campo. "
 "<b>Y una previsión de confidencialidad que conviene conocer:</b> «la información intercambiada se marcará con "
 "una clasificación de seguridad adecuada».",
 "<b>Porque es la plantilla con la que las autoridades de protección de datos van a firmar con autoridades de "
 "competencia, de consumo, de telecomunicaciones y, por extensión, con las autoridades de vigilancia del mercado "
 "del Reglamento de IA y las de NIS2.</b> "
 "<b>Traducido para un consejo de administración:</b> un mismo hecho puede detonar <b>dos expedientes coordinados "
 "con dos multas</b>, y lo que una autoridad concluya condiciona a la otra. "
 "<b>Eso cambia el cálculo de riesgo de un incidente</b>, porque hasta ahora la coordinación entre reguladores era "
 "informal y ahora tiene documento modelo. "
 "<b>Y hay una grieta en el instrumento que hay que decir, porque la señala el propio Comité:</b> el 12 de "
 "noviembre escribió a la Comisión «sobre la <b>necesidad de una base jurídica</b> para el intercambio "
 "interregulatorio de información». "
 "<b>Publica la plantilla y a la vez pide la base jurídica para usarla</b>, y esa tensión es exactamente lo que un "
 "cliente debe saber si recibe un requerimiento cruzado. "
 "<b>La base que el modelo invoca hoy es el artículo 6.1.e) del Reglamento General de Protección de Datos</b>, con "
 "remisión al artículo 26 si hay corresponsabilidad. "
 "<b>Y hay un caso real de esta misma semana que demuestra que esto no es teórico:</b> la autoridad danesa ha "
 "abierto el acceso a sus datos de notificaciones de brecha a otras autoridades públicas con tareas de "
 "ciberseguridad y seguridad de la información. "
 "<b>Sus cifras dan la dimensión:</b> «desde 2018 ha recibido <b>más de 75.000 notificaciones</b> de violación de "
 "la seguridad de los datos personales» y «cada año llegan <b>unas 10.000 nuevas</b>». "
 "<b>Lo que un cliente danés notifique por el artículo 33 ya no se queda en el expediente:</b> alimenta la "
 "vigilancia de seguridad de la información de otras autoridades. "
 "<b>Y esas 75.000 notificaciones con 10.000 anuales son la mejor base estadística pública que hay</b> para "
 "argumentar inversión en seguridad ante un comité.",
 'La ficha de la <a href="https://www.edpb.europa.eu/documents/other-guidance/template-for-cross-regulatory-'
 'cooperation-agreements-0_en" @L>plantilla de acuerdos de cooperación interregulatoria, versión final de 2 de '
 'diciembre de 2026</a>. Y la nota de la autoridad danesa de '
 '<a href="https://www.datatilsynet.dk/presse-og-nyheder/nyhedsarkiv/2026/dec/datatilsynet-aabner-for-adgang-til-'
 'data-om-sikkerhedsbrud" @L>2 de diciembre de 2026</a> sobre el acceso de otras autoridades a sus datos de '
 'brechas.',
 "<b>Dos ceros del Comité con doble prueba de control, y una corrección al método propio.</b> "
 "<b>Cero noticias en la ventana:</b> su listado declara 213 elementos y el más reciente es del 25 de noviembre, y "
 "su canal devuelve diez elementos con fecha, el más reciente del mismo día. "
 "<b>Cero directrices, dictámenes y declaraciones:</b> su listado declara 558 documentos, y tras la plantilla del "
 "2 de diciembre los siguientes son todos del 10 y del 12 de noviembre. "
 "<b>Y no hubo plenario:</b> el 125 fue el 10 de noviembre y el 126 es el 15 y 16 de diciembre, de modo que "
 "<b>cualquier afirmación sobre lo que adopte en diciembre es anticipación</b>. "
 "<b>La corrección de método es favorable y simplifica el trabajo:</b> este boletín tenía escrito que el listado "
 "de consultas no ordena por fecha ni pone las abiertas primero, y que había que ir ficha a ficha. "
 "<b>Hoy la propia página declara que no hay ninguna abierta</b>, literalmente, de modo que para el caso de cero "
 "consultas la declaración de la fuente basta. "
 "<b>El aviso se conserva para cuando sí haya alguna.</b> "
 "<b>Y la trampa de las fichas de sanciones no se ha activado esta semana por ausencia de material</b>, no por "
 "haberla ignorado: no hay fichas nuevas de noticias nacionales. "
 "<b>Recordatorio del arrastre, que sigue vigente:</b> la sanción helénica que apareció en el listado el 25 de "
 "noviembre declara en su ficha fecha de decisión del <b>5 de octubre de 2026</b>."),

("ai", "Autoridades nacionales · Dinamarca, Irlanda y España", False,
 "La autoridad danesa declara que <b>las medidas organizativas no bastan</b> para la IA generativa pública, la "
 "irlandesa arranca compromisos de <b>no entrenar modelos con comunicaciones privadas</b>, y la española publica "
 "guía nueva de <b>biométricos para control de accesos</b>",
 "<b>La danesa es el argumento más limpio del año para vender control técnico de uso de IA</b>, y es una carta de "
 "cierre del 1 de diciembre de 2026. "
 "<b>El hecho que la motiva:</b> «muchas notificaciones» de brecha de organismos públicos y empresas privadas en "
 "las que empleados «han tratado datos personales de ciudadanos en soluciones de IA generativa accesibles "
 "públicamente en internet, <b>en contra de las directrices internas de la organización</b>». "
 "<b>Tanto en herramientas no autorizadas como en autorizadas</b> cuya política prohibía meter datos personales, "
 "subiendo documentos o copiando y pegando. "
 "<b>Y el criterio nuevo, literal:</b> «a la luz de las muchas violaciones notificadas, la autoridad constata que "
 "<b>a menudo no es suficiente implantar únicamente medidas organizativas</b>». "
 "<b>Lo que pedirá en adelante son tres cosas:</b> que las organizaciones que tratan muchos datos personales "
 "«<b>complementen las medidas organizativas con medidas técnicas apropiadas</b>», y que implanten medidas de "
 "control de eficacia, «por ejemplo <b>registrando el uso de IA por los empleados y realizando controles por "
 "muestreo</b>». "
 "<b>El caso concreto se cerró con requerimiento y no con multa:</b> un municipio que ya había limitado el acceso "
 "a una sola herramienta, tenía directrices escritas y había valorado el riesgo, y aun así recibió requerimiento. "
 "<b>Con el principio general escrito:</b> «las medidas organizativas en forma de instrucciones sobre limitaciones "
 "y prohibiciones de uso <b>generalmente no serán suficientes</b> para afrontar el riesgo para los derechos de los "
 "interesados». "
 "<b>La irlandesa es la declaración más fuerte de la semana</b>, del 4 de diciembre, y viene de la autoridad "
 "principal de las grandes tecnológicas. "
 "<b>Dice que ha identificado y comunicado «preocupaciones críticas de protección de datos»</b> a varias empresas "
 "tecnológicas globales sobre agentes de IA y entrenamiento de modelos. "
 "<b>Y declara haber arrancado compromisos:</b> «varias empresas... planeaban originalmente usar datos extraídos "
 "de servicios de mensajería privada para entrenar sus modelos de IA. Tras un compromiso extenso, <b>la autoridad "
 "ha obtenido compromisos claros de esas empresas de que el entrenamiento con comunicaciones privadas no se va a "
 "producir</b>». "
 "<b>Con el criterio jurídico dicho sin expediente:</b> entrenar modelos con comunicaciones privadas «es una "
 "intrusión grave en el espacio privado de usuarios y no usuarios y <b>no cumple el Reglamento General de "
 "Protección de Datos</b>».",
 "<b>Porque el criterio danés se traduce en pliego directamente</b>, y porque es la respuesta a la pregunta que "
 "llega siempre cuando un cliente prohíbe por política el uso de IA pública. "
 "<b>Una política escrita y formación no bastan:</b> hacen falta medidas técnicas, más registro de uso, más "
 "muestreo. "
 "<b>Eso es exactamente lo que se cruza con la acción supervisora de mercados de esta misma edición</b>, que "
 "preguntará cómo vigila una empresa las herramientas de IA de terceros o disponibles públicamente. "
 "<b>Y el irlandés abre un frente que casi nadie tiene cubierto:</b> el de los <b>terceros no usuarios</b>. "
 "<b>Conectar un agente al correo y a la mensajería «le da acceso a una escala sin precedentes a algunos de los "
 "datos más privados y personales» de una persona</b>, y plantea el problema de los terceros que escriben a esa "
 "cuenta y «es probable que no tengan conocimiento del uso del agente». "
 "<b>Para un cliente que esté desplegando agentes con acceso al correo corporativo, ese es el criterio de "
 "referencia</b>, y el que no está en su registro de actividades de tratamiento. "
 "<b>La guía española es la de aplicación más inmediata de las tres:</b> del 3 de diciembre, sobre tratamiento de "
 "datos biométricos para controlar el acceso a instalaciones. "
 "<b>Y cierra una puerta que muchos clientes industriales y logísticos siguen usando:</b> «en el ámbito laboral, "
 "la guía precisa que <b>solo cabe recurrir al consentimiento cuando la elección de la persona trabajadora es "
 "libre y existe una alternativa no biométrica real, sin cargas ni penalizaciones</b>». "
 "<b>Y refuerza el test de necesidad:</b> «actualiza el análisis de la necesidad, que exige comprobar si existe "
 "una alternativa menos intrusiva e igual de eficaz». "
 "<b>Eso cruza además con el anexo III del Reglamento de IA</b> si el sistema hace categorización biométrica, de "
 "modo que es una conversación de dos normas y no de una.",
 'La carta de cierre de la autoridad danesa de '
 '<a href="https://www.datatilsynet.dk/presse-og-nyheder/nyhedsarkiv/2026/dec/skaerpet-fokus-paa-utilsigtet-brug-'
 'af-personoplysninger-i-ai" @L>1 de diciembre de 2026</a>. La declaración de la autoridad irlandesa de '
 '<a href="https://www.dataprotection.ie/en/dpc-statement-ai-agents-other-personalised-intelligence-tools-and-ai-'
 'model-training" @L>4 de diciembre de 2026</a>. Y la nota de la '
 '<a href="https://www.aepd.es/prensa-y-comunicacion/notas-de-prensa/aepd-publica-nueva-guia-trataimento-datos-'
 'biometricos-controlar-acceso-instalaciones" @L>Agencia Española de Protección de Datos de 3 de diciembre de '
 '2026</a>, cuya dirección lleva una errata en origen y hay que copiar tal cual.',
 "<b>Dos cosas que no se pueden afirmar esta semana, y la primera es estructural.</b> "
 "<b>No hay ni una sola multa por medidas de seguridad insuficientes del artículo 32</b> en las once autoridades "
 "barridas, y eso es un cero con barrido detrás y no una ausencia por no haber mirado. "
 "<b>El arrastre citable del artículo 32 sigue siendo el italiano de 1,7 millones</b> por fallos de seguridad de "
 "datos que afectaron a más de 365.000 clientes, cuya ficha apareció el 10 de noviembre. "
 "<b>Y la segunda es la laguna española de siempre, reconfirmada hoy elemento a elemento:</b> el canal de "
 "resoluciones de la agencia española devuelve <b>cien elementos y cero con fecha</b>. "
 "<b>No es posible acotar ninguna resolución de la agencia española a una ventana semanal:</b> es laguna "
 "estructural, no de búsqueda, y por tanto <b>no reconfirmado en fuente primaria esta semana</b> si hubo o no "
 "sanción española del artículo 32 en estos siete días. "
 "<b>Lo que sí se puede afirmar es que sus dos notas de la ventana no son sanciones:</b> la guía de biométricos y "
 "una guía para la comunidad educativa del 30 de noviembre. "
 "<b>Y el cero de noticias va con reserva de caché</b>, por el retraso ya demostrado en ediciones anteriores. "
 "<b>Una autoridad española no barrida, y hay que decirlo:</b> la vasca no responde por ninguna de las cinco rutas "
 "probadas, de modo que <b>no se puede afirmar nada sobre sus publicaciones en la ventana</b>."),
]

ITEMS += [

("thr", "Microsoft · Exchange y Azure · Explotación declarada", True,
 "Microsoft publicó <b>el domingo 6 de diciembre</b> un aviso de Exchange en instalación propia con explotación "
 "detectada y <b>sin actualización permanente</b>, y el remedio es el mismo paliativo que publicó en mayo para "
 "otro fallo",
 "<b>Es CVE-2026-145693</b>, «Microsoft Exchange Server Spoofing Vulnerability», con fecha de publicación del "
 "<b>6 de diciembre de 2026</b>, que fue domingo, tres días antes del martes de parches. "
 "<b>Puntuación 9,3 de base y 8,6 temporal, en la versión 3.1 del baremo</b>, severidad crítica, y la categoría "
 "del fallo es secuencias de comandos en sitios cruzados. "
 "<b>Microsoft declara explotación:</b> el campo de explotada dice «sí» y el estado es «explotación detectada», "
 "con divulgación pública «no». "
 "<b>El mecanismo, literal:</b> «un atacante no autenticado podría enviar un correo especialmente diseñado a un "
 "buzón de un servidor Exchange afectado. Cuando un usuario ve el mensaje en Outlook en la web, el atacante podría "
 "ejecutar guiones en la sesión de ese usuario y <b>leer o enviar correo como ese usuario</b>». "
 "<b>No hay parche, y Microsoft lo dice con esas palabras:</b> «<b>esta es una mitigación de emergencia, no una "
 "actualización de seguridad permanente</b>». "
 "<b>El remedio es el servicio de mitigación de emergencia</b>, y para quien no pueda usarlo la herramienta de "
 "mitigación en instalación propia, <b>especificando el identificador de otro fallo</b>, el CVE-2026-42897 de "
 "mayo. "
 "<b>Con una condición que hay que leer:</b> la recomendación del servicio de mitigación está limitada a "
 "servidores de la edición por suscripción <b>actualizados a junio de 2026 o posterior</b>; el resto tiene que ir "
 "por la herramienta. "
 "<b>Y con un límite que el propio fabricante declara:</b> la mitigación <b>no protege las sesiones de Outlook en "
 "la web abiertas con Internet Explorer</b> ni con el modo Internet Explorer del otro navegador, porque no admiten "
 "la política de seguridad de contenidos que usa la mitigación.",
 "<b>Porque es el segundo fallo de este tipo explotado en Exchange en 2026</b> y el único remedio sigue siendo el "
 "paliativo de mayo, lo que para un responsable de cumplimiento es el peor caso: hay que actuar y no hay "
 "actualización que cerrar. "
 "<b>El primero fue CVE-2026-42897, de 14 de mayo de 2026</b>, también explotado, también de la misma categoría, "
 "con 8,1 de puntuación, y está en el catálogo estadounidense de explotadas. "
 "<b>Y Microsoft lo dice explícitamente:</b> los servidores donde esa mitigación siga aplicada «<b>ya están "
 "mitigados</b>» frente al fallo nuevo. "
 "<b>Medio punto más de puntuación y alcance cambiado</b>, porque el vector indica que el impacto sale del "
 "componente vulnerable. "
 "<b>Lo accionable es una sola pregunta para el cliente:</b> si retiró la mitigación de mayo, está expuesto hoy. "
 "<b>Y a 7 de diciembre el fallo nuevo todavía NO está en el catálogo de explotadas</b>, cuya última versión es "
 "del 4 de diciembre, de modo que no tiene plazo federal y es candidato evidente al alta de esta semana. "
 "<b>El segundo aviso del mismo bloque es más caro de lo que parece:</b> CVE-2026-139934 en la gestión de "
 "interfaces de programación de Azure, con <b>9,8 en la versión 3.1</b>, explotación detectada y elevación de "
 "privilegios. "
 "<b>Su cronología es la lección:</b> «<b>Microsoft corrigió el problema de la plataforma el 19 de noviembre de "
 "2026, pero esa corrección no invalida las credenciales previamente expuestas</b>». "
 "<b>O sea catorce días entre la corrección y el identificador público</b>, con avisos por el panel de estado del "
 "servicio el 21 y el 24 de noviembre y el identificador el 3 de diciembre. "
 "<b>Quien no leyera el panel de estado se enteró el 3 y tuvo cuatro días para rotar secretos</b>, porque el plazo "
 "del catálogo <b>vence hoy</b>. "
 "<b>Y la acción obligatoria no es instalar nada:</b> es rotar credenciales y secretos almacenados en el servicio "
 "<b>y los del almacén de claves referenciados por él</b>, e investigar actividad inesperada.",
 'La interfaz de datos del centro de respuesta de seguridad de Microsoft, que es la vía que funciona porque la web '
 'es una aplicación de guiones: ficha de <a href="https://api.msrc.microsoft.com/sug/v2.0/en-US/vulnerability/'
 'CVE-2026-145693" @L>CVE-2026-145693</a> y de <a href="https://api.msrc.microsoft.com/sug/v2.0/en-US/vulnerability/'
 'CVE-2026-139934" @L>CVE-2026-139934</a>, con fechas, puntuaciones, estado de explotación y el texto de las '
 'preguntas frecuentes.',
 "<b>Ganancia de método que conviene incorporar, porque desbloquea una fuente que no se leía.</b> "
 "<b>La web del centro de respuesta de seguridad de Microsoft es una aplicación de guiones</b> que los captadores "
 "normales no pueden leer, y por eso este boletín venía dependiendo de terceros. "
 "<b>Pero hay una interfaz de datos que responde</b> y da fecha de publicación, fecha de última revisión, estado "
 "de explotación, divulgación pública, puntuación base y temporal, vector, categoría del fallo, autoridad emisora "
 "y el texto íntegro de las preguntas frecuentes. "
 "<b>Con un filtro imprescindible para no ahogarse:</b> el bloque mensual trae 835 registros y la inmensa mayoría "
 "son identificadores de terceros ingeridos, de modo que hay que filtrar por autoridad emisora para separar lo "
 "propio. "
 "<b>Filtrado así, Microsoft figura como emisora en tres</b> en el bloque de diciembre, y los tres caen en la "
 "ventana: los dos de arriba y uno del portal de Azure que ya está mitigado y no requiere acción del cliente. "
 "<b>Y una precisión sobre el titular, para no sobrevender:</b> existe un tercer fallo de la misma categoría en "
 "Exchange este año, de julio, pero <b>no está explotado</b>, de modo que lo correcto es decir «segundo "
 "explotado», no «segundo de su tipo»."),

("thr", "Mitel · Dos lotes · Explotación sin identificador", True,
 "Mitel declaró el 2 de diciembre que hay vulnerabilidades de MiCollab <b>siendo explotadas activamente, sin "
 "identificador asignado y sin parche</b>, y el equipo de respuesta francés publica indicadores de compromiso "
 "completos sobre el otro lote, el que sí tiene identificadores",
 "<b>Son dos lotes y hay que separarlos o se cae la propia tesis.</b> "
 "<b>El lote nuevo es el del 2 de diciembre:</b> el aviso MISA-2026-0015, revisión 1.0, dice que «Mitel ha tenido "
 "conocimiento de que vulnerabilidades que afectan a Mitel MiCollab y a MiVoice Business Solution Virtual Instance "
 "<b>están siendo explotadas activamente</b>». "
 "<b>Sin identificador:</b> el aviso no asigna ni cita un solo identificador para esos fallos. "
 "<b>Y sin parche:</b> «las actualizaciones de seguridad están <b>en desarrollo</b> y se publicarán... en cuanto "
 "estén disponibles», con guía de configuración y un guion de endurecimiento como único remedio. "
 "<b>Con un dato que es el que más le importa a un cliente y que casi nadie cuenta:</b> las mitigaciones "
 "«<b>degradan funcionalidad</b> de MiCollab y de MiVoice», y el fabricante pide evaluar el impacto operativo "
 "frente a la exposición al riesgo. "
 "<b>Afectados: MiCollab 10.3.0.18 y anteriores</b>, y la instancia virtual de MiVoice R2.1.0.9-2 y anteriores. "
 "<b>El otro lote es el de noviembre, y es el que tiene identificadores y correctivos:</b> cinco fallos, los cinco "
 "en el catálogo estadounidense de explotadas desde el 25 de noviembre, y con remedio publicado. "
 "<b>Y es sobre esos cinco sobre los que el equipo de respuesta francés hace su afirmación más fuerte:</b> «el "
 "equipo de respuesta <b>tiene conocimiento de varias compromisiones</b> en las que se explotaron estas "
 "vulnerabilidades <b>con fuertes sospechas del uso de un agente automatizado</b>». "
 "<b>La atribución es de la autoridad y en primera persona</b>, no de un proveedor citado, y es la primera vez que "
 "un equipo de respuesta europeo lo pone en indicadores concretos de un caso. "
 "<b>Pero es sospecha fundada y no constatación:</b> «fuertes sospechas» no es «se ha constatado», y así hay que "
 "citarlo.",
 "<b>Porque para un responsable de cumplimiento el lote nuevo es el peor caso posible</b>, y conviene nombrarlo "
 "así ante un comité. "
 "<b>No se puede inventariar por identificador</b>, porque no hay. "
 "<b>No se puede rastrear por el catálogo de explotadas</b>, por lo mismo. "
 "<b>Y no se puede cerrar con un parche</b>, porque no existe. "
 "<b>Queda la obligación de actuar sin ningún identificador al que colgar la evidencia</b>, que es exactamente el "
 "hueco que el papel de autoridad de numeración de último recurso de la agencia europea viene a cubrir. "
 "<b>Y la decisión que el fabricante deja al cliente es de negocio, no técnica:</b> aplicar una mitigación que "
 "degrada la centralita, o aceptar la exposición. "
 "<b>Eso se decide en un comité de dirección y conviene tenerlo documentado antes, no después.</b> "
 "<b>Los indicadores que publica el equipo francés son inusualmente completos para una alerta suya</b>, y son "
 "directamente accionables en una búsqueda retrospectiva. "
 "<b>Hay servidor de mando y control con dirección y dominio</b>, y un artefacto de persistencia en una ruta "
 "oculta de la caché del sistema. "
 "<b>En el propio MiCollab sobre Linux describe un entorno de Python</b> con dos bibliotecas de intrusión en el "
 "directorio temporal y «un gran número de guiones de Python <b>creados por el agente</b>». "
 "<b>Y después pivote a Windows con dos herramientas públicas de elevación de privilegios renombradas</b>, con sus "
 "resúmenes criptográficos publicados, más volcado de la memoria del proceso de credenciales y de una rama del "
 "registro en el directorio temporal del sistema. "
 "<b>Lo novedoso no es ninguna de esas herramientas, que son todas públicas y conocidas:</b> es que una autoridad "
 "atribuya la <b>generación de los guiones</b> a un agente automatizado.",
 'El aviso del fabricante, <a href="https://www.mitel.com/support/security-advisories/mitel-product-security-'
 'advisory-misa-2026-0015" @L>MISA-2026-0015, de 2 de diciembre de 2026</a>. Y la alerta del equipo de respuesta '
 'francés, <a href="https://cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/" @L>CERTFR-2026-ALE-018</a>, publicada '
 'el 2 de diciembre y actualizada el 3 con la información del aviso del fabricante.',
 "<b>Encuadre que hay que respetar, porque este boletín estuvo a punto de equivocarse.</b> "
 "<b>La frase del agente automatizado NO se refiere al lote sin identificador</b>, sino a los cinco fallos de "
 "noviembre que sí tienen identificador y sí tienen correctivo. "
 "<b>Está colocada al final del bloque de publicación inicial</b>, justo después de enumerar los cinco, de modo "
 "que el antecedente de «estas vulnerabilidades» son esos cinco. "
 "<b>El lote del 2 de diciembre se describe en un bloque distinto y posterior</b>, el de la actualización del 3. "
 "<b>Quien lea «Mitel sin identificador y sin parche» junto a esa alerta se contradice solo</b>, porque la alerta "
 "trae cinco identificadores y remite a un artículo con correctivos para ellos. "
 "<b>Hay que decir dos lotes, y así queda dicho.</b> "
 "<b>Un dato de cobertura que conviene anotar:</b> el equipo de respuesta belga publicó el 26 de noviembre un "
 "aviso titulado «parchee inmediatamente» sobre los fallos de noviembre, y seis días después el fabricante dice "
 "que hay fallos nuevos explotados <b>para los que no hay parche</b>. "
 "<b>El «parchee inmediatamente» se queda sin objeto para la segunda tanda</b>, y es un buen ejemplo de por qué un "
 "aviso no caduca solo. "
 "<b>Y el equipo español lo recogió el 4 de diciembre</b>, que es la vía española de entrada del caso."),
]

ITEMS += [

("thr", "Danfoss · Explotación declarada por el fabricante · Campaña del frío", True,
 "Danfoss afirma en su propia ficha que hay <b>informes de explotación activa</b> de un fallo de credenciales por "
 "defecto en sus controladores de refrigeración heredados, <b>sin parche</b>, y la agencia estadounidense no tiene "
 "ningún aviso sobre ese fallo; pero <b>nadie, tampoco el fabricante, lo vincula con la campaña</b> contra la "
 "distribución alimentaria",
 "<b>La ficha es DSA-2026-12-02 y tiene un epígrafe que ningún aviso suyo tenía</b>, titulado «Exploitation "
 "Status», con este literal: «<b>Danfoss tiene conocimiento de informes que indican que esta vulnerabilidad ha "
 "sido explotada activamente en el mundo real</b>». "
 "<b>Cubre CVE-2026-127057</b>, con <b>9,9 según el registro del identificador, en la versión 4.0 del baremo</b>, "
 "y la categoría es uso de credenciales por defecto. "
 "<b>La causa la declara el fabricante:</b> «estos productos se fabricaron con <b>credenciales por defecto "
 "documentadas en el manual del producto</b>». "
 "<b>Afecta a las dos series heredadas y a todas sus versiones</b>, el AK-SC 355 y el AK-SM 800. "
 "<b>Y no hay parche:</b> la remediación es sustituir la flota, «actualizar la flota a los productos de la "
 "generación actual», es decir cambiar de equipo. "
 "<b>Esto cierra un hueco de tres ediciones:</b> este boletín escribió que «no existe ningún aviso de Danfoss para "
 "la serie AK-SC», que es uno de los cuatro productos que nombra la alerta francesa. <b>Existe, y es este.</b> "
 "<b>Y corrige otra cosa propia:</b> el 20 de noviembre Danfoss no registró un identificador, registró <b>dos</b>, "
 "tres minutos uno del otro. "
 "<b>Hay un tercer identificador de Danfoss en la ventana, del 3 de diciembre, y NO es de refrigeración:</b> es de "
 "su aplicación de suelo radiante residencial, con 6,8, credencial codificada en la aplicación, y <b>sí tiene "
 "corrección</b>. "
 "<b>No mezclarlo con el hilo del frío:</b> el propio fabricante precisa que ese almacenamiento «no estaba "
 "conectado a los controladores principales».",
 "<b>Porque es la primera vez en toda la campaña que el fabricante del equipo declara explotación activa</b>, y "
 "porque la lectura fácil de esa frase es falsa y conviene no darla. "
 "<b>La agencia estadounidense NO contradice al fabricante:</b> no dice nada de ese fallo. "
 "<b>Su aviso de noviembre va de otro producto:</b> cubre la serie <b>nueva</b>, el AK-SM 8xxA, y un único "
 "identificador distinto, y por tanto son flotas distintas. "
 "<b>Comprobado con control positivo:</b> en el repositorio oficial de avisos, el identificador del aviso devuelve "
 "un acierto y el del fallo que el fabricante marca como explotado devuelve <b>cero</b>. "
 "<b>Y su frase de que no se le ha reportado explotación es texto de plantilla</b>, la última de ocho notas de "
 "prácticas recomendadas, hablando de «estas vulnerabilidades» en plural en un aviso de una sola. "
 "<b>No es una valoración específica de estos fallos</b>, y presentarlo como contradicción entre dos autoridades "
 "sería un error material. "
 "<b>Lo que sí es publicable, y es fuerte:</b> el fabricante declara explotación activa y <b>ninguno de los dos "
 "identificadores está en el catálogo de explotadas</b>, donde Danfoss figura con tres entradas y las tres son de "
 "la serie nueva. "
 "<b>Y nadie vincula nada con la campaña, medido:</b> el catálogo no menciona alimentación, comercio de "
 "alimentación, supermercado, refrigeración, cadena de frío ni agricultura <b>en ninguna de sus 1.814 "
 "entradas</b>. "
 "<b>Con una pieza que lo refuerza:</b> la ficha conjunta de cinco organismos estadounidenses del 5 de noviembre "
 "describe la campaña con todo detalle, «actores maliciosos atacando controladores electrónicos de temperatura y "
 "controladores de refrigeración comercial en instalaciones de comercio de alimentación y almacenamiento "
 "frigorífico», y <b>no nombra ni un identificador ni un fabricante</b>. "
 "<b>La formulación defendible es, por tanto, esta:</b> el fabricante declara explotación activa de los "
 "controladores heredados, y nadie, tampoco él, la vincula públicamente con la campaña contra la distribución "
 "alimentaria.",
 'La ficha del fabricante, <a href="https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-'
 'disclosure/danfoss-security-advisories/dsa-2026-12-02/" @L>DSA-2026-12-02</a>, con su epígrafe de estado de '
 'explotación. Y la ficha conjunta de cinco organismos estadounidenses del 5 de noviembre de 2026 sobre '
 '<a href="https://www.cisa.gov/resources-tools/resources/us-government-partners-urge-hardening-industrial-'
 'refrigeration-and-cold-chain-monitoring-systems" @L>endurecimiento de los sistemas de refrigeración industrial y '
 'de vigilancia de la cadena de frío</a>, que describe la campaña sin citar ningún identificador.',
 "<b>La frase de explotación NO se puede fechar, y por eso no se publica con fecha.</b> "
 "<b>El registro de cambios de la ficha tiene dos entradas</b>, publicación el 20 de noviembre y «actualización» "
 "el 30, y el fabricante <b>no publica resumen de revisión</b>. "
 "<b>No hay forma de probar en qué fecha entró el epígrafe</b>, y el archivo histórico de internet está bloqueado "
 "en este entorno, con cuatro intentos y tres herramientas. "
 "<b>Escribir «el aviso, actualizado el 30 de noviembre, declara explotación activa» insinúa novedad ese día</b>, "
 "y hay un dato que lo hace improbable. "
 "<b>La explotación de estos equipos era pública desde el 12 de octubre:</b> la alerta francesa se abrió ese día "
 "diciendo que tenía conocimiento de «numerosas compromisiones» de esos mismos controladores. "
 "<b>Cuando el fabricante publicó el aviso el 20 de noviembre, las compromisiones llevaban cinco semanas "
 "documentadas por una autoridad</b>, de modo que lo más probable es que el epígrafe estuviera desde el principio. "
 "<b>Y hay un detalle que es munición de primer orden:</b> Danfoss es la <b>autoridad de numeración de su propio "
 "identificador</b>, no ha tocado el registro desde el 20 de noviembre, y en él el campo de madurez de explotación "
 "sigue <b>sin declarar</b>. "
 "<b>La casa declara explotación en su web y la deja sin declarar en el registro que ella misma controla.</b> "
 "<b>Dos cosas que siguen incumplidas, diecisiete días después:</b> la versión que corrige el otro fallo sigue en "
 "futuro, «será abordada en la <b>próxima</b> versión», y la retirada de la opción de desactivar el modo estricto "
 "también, «<b>eliminaremos</b> la opción». "
 "<b>Y el aviso de método sobre el índice del fabricante hay que marcarlo como no reproducible:</b> hoy lista las "
 "tres fichas y las tres son alcanzables, cuando la semana pasada no lo eran. La regla de oro sigue valiendo; el "
 "caso que la ilustraba ya no se reproduce. "
 "<b>Y un aviso nuevo, porque engaña:</b> Danfoss prenumera sus identificadores de aviso, y dos fichas publicadas "
 "el 20 de noviembre llevan «12» en el identificador. <b>No se puede leer la fecha del identificador del "
 "aviso.</b>"),

("thr", "CERT-FR · ALE-012 cerrada · La contradicción está en el mismo documento", True,
 "El equipo de respuesta francés <b>cerró el 1 de diciembre</b> la alerta de la campaña contra los controladores "
 "de refrigeración, y el cuerpo del mismo documento sigue diciendo sin tocar que <b>los ataques probablemente "
 "continúan</b>",
 "<b>Es el pendiente prioritario de este boletín y por fin se ha movido:</b> la alerta llevaba desde el 16 de "
 "octubre sin revisarse y figuraba como abierta. "
 "<b>Hoy el campo de cierre dice 1 de diciembre de 2026</b>, donde antes estaba vacío, y la cabecera del boletín "
 "declara «fecha de la primera versión 12 de octubre de 2026, fecha de la última versión <b>1 de diciembre de "
 "2026</b>». "
 "<b>La cuarta entrada del historial es la nota de cierre, literal:</b> «<b>Cierre de la alerta. Esto no significa "
 "el fin de una amenaza.</b> Solo la aplicación de la actualización permite protegerse de la explotación de la "
 "vulnerabilidad correspondiente». "
 "<b>Y el cuerpo sigue intacto, con esta advertencia:</b> «<b>ATENCIÓN: campañas de ataque probablemente siguen "
 "en curso</b> contra estos equipos. Mantener una exposición a internet de un equipo sin correctivo de seguridad "
 "en fin de vida es exponerlo a una probabilidad muy alta de compromiso». "
 "<b>Cierra el expediente, no la amenaza, y lo dice en la propia nota de cierre.</b> "
 "<b>Lo que no ha cambiado, y hay que seguir diciéndolo:</b> la alerta sigue con la lista de identificadores "
 "<b>vacía</b> y la de avisos de fabricante también, incluso al cerrarse. "
 "<b>Su campo de riesgo sigue diciendo «no especificado por el editor»</b>, y su único enlace documental sigue "
 "siendo un boletín de un distribuidor francés de octubre. "
 "<b>Los cuatro equipos afectados siguen siendo los mismos:</b> dos series de Danfoss y dos de otro fabricante. "
 "<b>Y la advertencia de seguro se mantiene</b>, que es el detalle más accionable de toda la alerta: «verificar "
 "las condiciones contractuales del seguro» antes de cortar el envío de datos al frigorista.",
 "<b>Porque la nota de cierre es texto de plantilla y aquí chirría de una forma que hay que explicar.</b> "
 "<b>La frase remite a «la aplicación de la actualización»</b>, y esa alerta <b>nunca identificó ninguna "
 "actualización ni ningún identificador</b>. "
 "<b>El cambio de estado es real y publicable:</b> de abierta a cerrada. "
 "<b>El contenido técnico no se ha tocado desde el 16 de octubre</b>, y eso también es publicable, porque es lo "
 "que un cliente necesita saber antes de dar el expediente por resuelto. "
 "<b>La lectura para un cliente con controladores expuestos es la que no cambia:</b> si el equipo está en fin de "
 "vida y accesible desde internet, cerrar la alerta no cierra nada. "
 "<b>Y la pregunta de seguro sigue abierta y nadie la ha respondido:</b> cortar la telemetría al frigorista puede "
 "romper condiciones de la póliza, y eso hay que comprobarlo en el contrato antes de tocar la red, no después. "
 "<b>En toda la ventana el equipo francés publicó 39 avisos, del 1641 al 1680</b>, y hay dos ceros medidos que "
 "valen. "
 "<b>Cero revisiones de avisos antiguos:</b> ninguno de los 39 lleva el prefijo de actualización, medido sobre el "
 "índice completo de más de dieciocho mil entradas, que es la única ruta que las detecta. "
 "<b>Y cero avisos industriales:</b> el campo de control industrial es falso en los 39, con prueba de control de "
 "que ese campo está poblado con quinientas once entradas en el histórico y las más recientes del 25, el 20 y el "
 "10 de noviembre. "
 "<b>El cero es real, por tanto, no un fallo de barrido.</b>",
 'La <a href="https://cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-012/" @L>alerta CERTFR-2026-ALE-012</a>, con su '
 'historial de cuatro entradas y su advertencia intacta en el cuerpo. El índice completo de alertas y de avisos en '
 'formato de datos está en el mismo dominio y es la ruta que detecta las revisiones.',
 "<b>Dos avisos de método nuevos sobre esta fuente, y el primero fabrica un falso negativo.</b> "
 "<b>El índice de alertas devuelve el campo de cierre vacío en TODAS las alertas</b>, incluida esta, que está "
 "cerrada. "
 "<b>El índice no puebla ese campo:</b> el estado de cierre <b>solo se lee en la ficha individual</b>, y quien lo "
 "compruebe contra el índice concluirá que la alerta sigue abierta. "
 "<b>El segundo es sobre los códigos de respuesta:</b> ese dominio responde con código de éxito sirviendo una "
 "página de error para referencias inexistentes. "
 "<b>Por tanto el código de éxito no prueba existencia ahí:</b> hay que comprobar que el cuerpo es datos y no una "
 "página. "
 "<b>Y la incoherencia de otra alerta sigue viva, reproducida hoy:</b> la de noviembre sobre el servicio de acceso "
 "remoto declara <b>una sola entrada</b> en su historial, del 5 de noviembre, y sin embargo el cuerpo de su "
 "resumen empieza por «actualización del 6 de noviembre». "
 "<b>Hay que mirar las dos cosas, el historial y el texto</b>, porque un día de desfase entre ambos es suficiente "
 "para fechar mal una revisión."),
]

ITEMS += [

("thr", "Catálogo de explotadas · 1.814 entradas · Seis altas", False,
 "El catálogo sumó seis entradas en la ventana, cuatro con plazo de tres días, y <b>tres de ellas se agotan hoy</b>, "
 "el día en que el lector abre el boletín",
 "<b>Las cifras, medidas sobre el fichero descargado hoy:</b> versión del catálogo del 4 de diciembre, publicado "
 "ese día a las 18:49, con <b>1.814 entradas</b>, coincidiendo el campo declarado y la longitud real. "
 "<b>Las seis altas, con sus plazos recalculados desde hoy:</b> un gestor de contenidos el 30 de noviembre con "
 "plazo el 14 de diciembre, <b>vivo con siete días</b>; un servidor de ficheros el 30 de noviembre con plazo el 3 "
 "de diciembre, <b>vencido hace cuatro días</b>; un producto de copia de seguridad el 3 de diciembre con plazo el "
 "17, <b>vivo con diez días</b>; y tres el 4 de diciembre con plazo <b>hoy mismo</b>, uno de gestión de interfaces "
 "de programación de Azure y dos de una plataforma de gestión de identidad. "
 "<b>Cuatro de las seis llevan plazo de tres días</b>, que es la ventana más corta que usa el catálogo. "
 "<b>Nota obligatoria sobre puntuaciones:</b> el catálogo <b>no contiene ningún campo de puntuación</b>. "
 "<b>Verificado sobre la unión de campos de todas las entradas:</b> no hay ningún campo de puntuación, de "
 "severidad ni de probabilidad de explotación. "
 "<b>Por tanto cualquier cifra que se publique junto a un alta viene de otra fuente y hay que atribuirla</b>, y en "
 "este boletín se atribuye. "
 "<b>El plazo no se deriva del triaje forense</b>, y el dato correcto es más matizado de lo que se publicó. "
 "<b>Las 127 entradas marcadas con triaje tienen todas, sin excepción, ventana de tres días.</b> "
 "<b>Pero hay 59 entradas con ventana de tres días y sin triaje</b>, de modo que el triaje implica el plazo corto "
 "y el plazo corto no implica triaje. "
 "<b>Y el reparto de directivas sigue cuadrando al dígito:</b> 197 citan la nueva, 340 la antigua y <b>1.277 no "
 "citan ninguna</b>, que suman 1.814.",
 "<b>Porque la consecuencia editorial se repite y esta semana queda medida con precisión.</b> "
 "<b>Una venció antes de que este boletín exista</b>, hace cuatro días. "
 "<b>Tres vencen hoy mismo</b>, el día de publicación. "
 "<b>Y solo dos llegan al lector con plazo por delante.</b> "
 "<b>La tabla de plazos de este boletín es, por tanto, un registro de incumplimientos</b> más que una lista de "
 "tareas, y conviene presentarla así ante un cliente. "
 "<b>Pero no se puede decir «casi todas llegan vencidas», porque es falso:</b> el reparto real es una vencida, "
 "tres que vencen hoy y dos vivas con una semana o más. "
 "<b>Lo cierto es más útil y además es verdad:</b> tres de las seis se agotan el día en que se lee el boletín. "
 "<b>Dos avisos de contenido que salen del campo de notas y que valen por sí mismos.</b> "
 "<b>En el servidor de ficheros, la agencia advierte de alcance indirecto:</b> «esta vulnerabilidad afecta a un "
 "componente de código abierto, biblioteca de terceros, protocolo o implementación propietaria <b>que podría ser "
 "usado por productos distintos</b>». "
 "<b>Y en el de Azure el parche no cierra el incidente:</b> «hay que seguir orientación adicional del fabricante "
 "para asegurar la remediación completa, incluida la <b>rotación de credenciales y secretos afectados</b> y la "
 "investigación de actividad inesperada». "
 "<b>Y un dato de calendario que explica la asimetría de los plazos:</b> el aviso del gestor de contenidos es del "
 "17 de noviembre y el catálogo lo recogió el 30, trece días después, dándole catorce más. "
 "<b>El plazo se cuenta desde el alta, no desde que el parche existe</b>, de modo que el administrador obligado "
 "tuvo veintisiete días naturales desde que la corrección estaba disponible.",
 'El fichero del <a href="https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json" '
 '@L>catálogo de vulnerabilidades explotadas conocidas</a>, versión del 4 de diciembre de 2026, que es la vía que '
 'responde con normalidad cuando el sitio en formato de página está bloqueado.',
 "<b>Lo que no se puede afirmar y la semana pasada se afirmó.</b> "
 "<b>«Sin bajas» no es verificable desde una sola descarga:</b> el catálogo no publica historial de retiradas. "
 "<b>O se guarda la instantánea anterior, o se escribe «sumó seis entradas» sin afirmar la ausencia de bajas</b>, "
 "que es lo que se hace aquí. "
 "<b>Y una corrección a una cifra propia, de orden de magnitud:</b> la edición pasada publicó que había cinco "
 "entradas con triaje negativo y plazo de tres días. "
 "<b>Son 59, no cinco:</b> las cinco eran las de una ventana concreta de noviembre, y se publicó una muestra como "
 "si fuera el total. "
 "<b>El otro lado del cruce es más concluyente de lo que se dijo:</b> las 127 con triaje lo tienen todas de tres "
 "días, sin ninguna excepción. "
 "<b>Dos plazos más vencen pasado mañana y son los únicos de esa fecha en todo el catálogo</b>, uno de los "
 "controladores de refrigeración de la serie nueva y otro de la centralita. "
 "<b>Y un pendiente de la edición pasada que sigue vivo:</b> el identificador que la agencia citaba como eslabón "
 "encadenable del servidor de datos geoespaciales, y que el propio proyecto califica de crítico, <b>sigue sin "
 "estar en el catálogo</b> nueve días después. "
 "<b>Este año el catálogo ha usado cinco ventanas distintas:</b> dos días en dos casos, tres días en 186, cinco "
 "días en uno, catorce en 97 y veintiuno en 44."),

("thr", "IA ofensiva · Seis autoridades en siete días", False,
 "La agencia estadounidense afirma haber <b>respondido a numerosos incidentes</b> con marcos ofensivos agénticos, "
 "incluidos los de organizaciones de infraestructura crítica, y el servicio británico pide <b>parchear en horas</b> "
 "lo expuesto a internet; pero los dos ponen límites que hay que publicar",
 "<b>La alerta estadounidense es del 30 de noviembre de 2026</b> y nombra cinco marcos ofensivos impulsados por "
 "modelos de lenguaje. "
 "<b>La afirmación, con sus tres acotaciones y es importante dar las tres:</b> «<b>a noviembre de 2026</b>, la "
 "agencia ha observado y respondido a numerosos incidentes que implican estos marcos <b>en Estados Unidos</b>, en "
 "agencias federales, en gobiernos estatales, locales, tribales y territoriales, <b>y en organizaciones de "
 "infraestructura crítica</b>». "
 "<b>Está acotada a Estados Unidos</b>, y en un boletín de España y la Unión hay que decirlo, porque no es "
 "telemetría europea. "
 "<b>Y el matiz que evita el alarmismo es del propio documento:</b> «estos marcos <b>no cambian las tácticas, "
 "técnicas y procedimientos</b> que usan los atacantes ni las vulnerabilidades que atacan. Lo que permiten es "
 "operar a mayor velocidad y escala, aumentando tanto el número de organizaciones atacadas como la variedad de "
 "rutas de ataque». "
 "<b>La detección específica que pide es la que un centro de operaciones puede implantar mañana:</b> vigilar "
 "«ráfagas de actividad de gran volumen y herramientas de seguridad deshabilitadas», y examinar el tráfico de "
 "salida. "
 "<b>La pieza británica es del 1 de diciembre</b>, firmada por el director adjunto de tecnología de su servicio "
 "nacional. "
 "<b>Lo observado:</b> en pruebas de su instituto de seguridad de la IA, los modelos más capaces «fueron capaces "
 "de <b>encontrar y ejecutar una ruta de ataque compleja</b>» en una simulación de red endurecida en la que, al "
 "contrario que en pruebas anteriores, «<b>no había ruta plantada</b>». "
 "<b>Y la previsión, que es la frase citable:</b> capacidades comparables «<b>estarán probablemente disponibles en "
 "modelos abiertos durante 2027</b>», porque los lanzamientos abiertos van cuatro a seis meses por detrás.",
 "<b>Porque el matiz limitativo es lo que separa un informe útil de una venta por miedo</b>, y el británico es "
 "triple y hay que darlo entero. "
 "<b>Primero:</b> la prueba «<b>no</b> estaba diseñada para ser una simulación perfecta de una red empresarial "
 "real». "
 "<b>Segundo:</b> el modelo probado «<b>no</b> tenía las barreras de seguridad que los modelos públicos sí "
 "tienen». "
 "<b>Y tercero, que es el que desactiva el alarmismo y faltaba:</b> los resultados «<b>no</b> deben leerse como "
 "prueba de que la IA pueda comprometer de forma fiable a ninguna organización endurecida hoy. <b>Tampoco aportan "
 "evidencia de que un modelo pudiera evadir a un equipo de operaciones de seguridad competente</b>». "
 "<b>Y el contrapeso en la otra dirección, para ser honesto:</b> el mismo documento dice que «es posible, quizá "
 "probable, que los modelos más recientes pudieran comprometer de forma independiente una proporción de las redes "
 "empresariales del Reino Unido», y que esos ataques «serían probablemente detectables, <b>lo que solo actúa como "
 "mitigación si los defensores responden a tiempo</b>». "
 "<b>Lo que pide a las organizaciones rompe el marco de cumplimiento habitual</b>, y por eso conviene citarlo con "
 "su ámbito exacto. "
 "<b>Dar por caduco cualquier análisis de riesgo de 2025 o anterior</b>, poner los sistemas expuestos detrás de "
 "gestión de identidad o red privada, y <b>retirar o sustituir sistemas heredados asumiendo que pueden estar ya "
 "comprometidos</b>. "
 "<b>Y el «parchear en horas» hay que acotarlo o se publica mal:</b> el literal es «parchear vulnerabilidades en "
 "horas en lugar de días», y aparece <b>dentro del apartado del perímetro expuesto a internet</b>. "
 "<b>No es una recomendación general de parchear todo en horas:</b> publicarlo sin el ámbito convierte una medida "
 "de perímetro en un imposible operativo. "
 "<b>Y el choque con la realidad medida en esta misma edición es la mejor diapositiva de la semana:</b> una "
 "autoridad nacional pide parchear en horas, y el catálogo de explotadas pone plazos de tres días que llegan al "
 "lector ya vencidos.",
 'La alerta de la agencia estadounidense de <a href="https://www.cisa.gov/news-events/alerts/2026/11/30/defending-'
 'against-malicious-use-agentic-offensive-frameworks" @L>30 de noviembre de 2026</a>. Y la entrada del servicio '
 'nacional británico de <a href="https://www.ncsc.gov.uk/blogs/major-step-change-in-ais-offensive-cyber-capability-'
 'demands-response" @L>1 de diciembre de 2026</a>.',
 "<b>Separación de voces, que es obligatoria aquí y la sostiene la propia lista de recursos de la agencia.</b> "
 "<b>Son autoridades la agencia estadounidense, su oficina federal de investigación, el servicio nacional "
 "británico y el centro canadiense</b>, que además contribuyó a la alerta. "
 "<b>Y son proveedores de seguridad con telemetría propia dos de los recursos citados</b>, los blogs de dos "
 "grandes tecnológicas. "
 "<b>El titular de uno de ellos es la única fuente de todo el conjunto que nombra un sector objetivo</b>, y es el "
 "financiero. "
 "<b>Comprobado sobre los seis títulos de la lista:</b> ninguno de los otros cinco nombra sector. "
 "<b>No fundirlos</b>, y la propia agencia marca la distancia por escrito: «no respalda ninguna entidad comercial, "
 "producto, empresa o servicio, incluidos los enlazados en este documento». "
 "<b>Dos avisos de fecha, porque son dos piezas distintas del mismo servicio:</b> la alerta británica sobre "
 "ataques agénticos que la agencia estadounidense cita es del <b>24 de noviembre</b>, no del 1 de diciembre. "
 "<b>Y la autoría de la prueba no es del servicio nacional:</b> la hizo su <b>instituto de seguridad de la IA</b>, "
 "trabajando con él, y la pieza del 1 de diciembre la firma su director adjunto de tecnología, que no es quien "
 "firma la declaración poscuántica de esta misma semana. "
 "<b>Y los dos blogs de proveedor NO se han abierto:</b> solo se tienen sus títulos, de la lista de recursos de la "
 "agencia, de modo que <b>no se afirma su contenido</b>."),
]

ITEMS += [

("thr", "Poscuántico · Tres autoridades, tres urgencias distintas", False,
 "Las tres autoridades coinciden en que la investigación es teórica y que no rompe los algoritmos normalizados, "
 "pero <b>no coinciden en la urgencia</b>: Estados Unidos dice por escrito que ha acelerado, y su agencia de "
 "seguridad nacional pide acelerar <b>de inmediato</b>",
 "<b>El servicio británico es el único que mantiene su posición sin cambios</b>, en una declaración de su director "
 "de tecnología del 1 de diciembre. "
 "<b>Su valoración:</b> es trabajo teórico significativo, pero «<b>no representa una amenaza para los algoritmos "
 "normalizados y desplegados</b>» de criptografía poscuántica basada en retículos, y «<b>los recursos necesarios "
 "para convertir esto en un ataque criptográfico práctico son enormes</b>». "
 "<b>Y su conclusión es literal:</b> «<b>nuestra recomendación a las organizaciones no cambia</b>», con foco en "
 "<b>2031</b> para los sistemas y servicios de máxima prioridad. "
 "<b>La declaración conjunta de tres organismos estadounidenses, del 2 de diciembre, empieza igual:</b> «nuestra "
 "valoración actual... es que los avances recientes <b>no presentan una amenaza inmediata y generalizada</b> a esa "
 "criptografía». "
 "<b>Pero el párrafo siguiente dice lo contrario en tono:</b> «corresponde a la industria y al Gobierno trabajar "
 "juntos para actualizar <b>con premura</b> nuestra infraestructura digital», y «a medida que las capacidades han "
 "avanzado, la Administración <b>ha acelerado adicionalmente</b> este esfuerzo». "
 "<b>Y el mismo día su agencia de seguridad nacional publicó por separado lo contrario del titular tranquilizador:</b> "
 "pide a los responsables de sistemas de seguridad nacional «<b>acelerar de inmediato</b>» la transición, y "
 "califica la situación de «<b>amenaza significativa</b>». "
 "<b>El organismo español coincide en el fondo</b>, en su nota del 4 de diciembre: las investigaciones «son "
 "principalmente teóricas y no representan una amenaza inmediata». "
 "<b>Pero también pide no relajarse:</b> llama a sus hitos «las <b>fechas propuestas</b>» y advierte de que ante "
 "una emergencia cuántica «pueden <b>necesitar ser adelantadas</b>», recomendando avanzar «<b>sin dilación</b>».",
 "<b>Porque el titular fácil es «las tres coinciden y ningún plazo se mueve», y la segunda mitad es falsa.</b> "
 "<b>Solo una de las tres dice que su recomendación no cambia</b>, y es la británica. "
 "<b>Estados Unidos dice expresamente que ha acelerado</b>, y su agencia de seguridad nacional pide aceleración "
 "inmediata para sus sistemas críticos. "
 "<b>Y el organismo español dice que las fechas pueden tener que adelantarse</b> y pide avanzar sin dilación. "
 "<b>En lo que sí coinciden las tres, y es lo que un cliente necesita oír, es en esto:</b> <b>ninguna ha retirado "
 "la recomendación de los dos algoritmos normalizados</b>, ni ha cambiado de recomendación algorítmica. "
 "<b>Eso es lo que hay que decirle a quien pregunte si tiene que rehacer su plan:</b> no, el plan algorítmico "
 "sigue siendo el mismo. "
 "<b>Lo que cambia es el ritmo, y según quién lo diga:</b> el británico mantiene 2031 para lo prioritario, el "
 "español 2030 para el riesgo alto, y Estados Unidos acelera sobre una orden ejecutiva de junio. "
 "<b>Para una entidad financiera española hay además un tercer encaje que esta edición documenta aparte</b>, y es "
 "el más exigible de todos: la Comisión ancló la preparación poscuántica en la gobernanza criptográfica de DORA, "
 "que ya está en vigor. "
 "<b>Y el equipo de respuesta sueco recogió el 3 de diciembre la actualización británica</b>, además de publicar "
 "el 30 de noviembre una pieza sobre ataques asistidos por IA y la importancia del trabajo básico de "
 "ciberseguridad.",
 'La declaración del servicio nacional británico de '
 '<a href="https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research" @L>1 de '
 'diciembre de 2026</a>. La declaración conjunta de tres organismos estadounidenses de '
 '<a href="https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-'
 'capabilities" @L>2 de diciembre de 2026</a>. Y la nota del organismo español de '
 '<a href="https://www.ccn.cni.es/index.php/es/actualidad-ccn/1419-el-ccn-pide-mantener-el-ritmo-de-la-transicion-'
 'postcuantica-los-avances-recientes-en-ia-no-cambian-el-riesgo-actual-pero-refuerzan-la-necesidad-de-planifica" '
 '@L>4 de diciembre de 2026</a>.',
 "<b>Corrección de una cifra que iba a publicarse mal.</b> "
 "<b>La declaración británica dice «2031», no «1 de enero de 2031»:</b> habla de «foco en <b>2031</b> para migrar "
 "los sistemas y servicios de máxima prioridad». "
 "<b>La fecha exacta, si existe, está en la guía de plazos que enlaza</b>, no en la declaración, de modo que hay "
 "que publicar «2031» o citar la guía. "
 "<b>Y un dato normativo estadounidense que este boletín no tenía fichado:</b> la orden ejecutiva <b>14412</b>, "
 "«asegurar la nación frente a ataques criptográficos avanzados», firmada en junio para acelerar la transición. "
 "<b>Lo que no se ha podido abrir, y por tanto no se fecha:</b> el aviso técnico que la declaración conjunta "
 "enlaza, «acciones inmediatas para avanzar hacia lo poscuántico». "
 "<b>Su ruta lo data el 1 de diciembre y el comunicado es del 2</b>, pero el documento no se ha abierto: <b>no se "
 "publica su fecha como verificada</b>."),

("thr", "CODESYS · El hallazgo industrial de la semana", False,
 "Un desbordamiento de escritura sin autenticar con ejecución remota de código en el entorno de ejecución que "
 "reempaquetan decenas de fabricantes de autómatas, publicado el 30 de noviembre por el coordinador alemán del "
 "fabricante, y <b>la agencia estadounidense no tiene aviso para él</b>",
 "<b>Es CVE-2026-127148</b>, publicado el 30 de noviembre de 2026 por el coordinador alemán que actúa como "
 "autoridad de numeración. "
 "<b>El mecanismo, literal del aviso del coordinador:</b> «múltiples vulnerabilidades en los productos afectados "
 "permiten a un <b>atacante remoto no autenticado ejecutar código arbitrario</b> enviando peticiones de servicio "
 "en línea especialmente diseñadas <b>a través del protocolo en línea de CODESYS</b>». "
 "<b>Y el detalle técnico del registro:</b> dos componentes del gestor de canales del entorno de ejecución "
 "«realizan una comprobación de longitud indebida al manejar paquetes de servicio en línea, lo que da lugar a una "
 "escritura fuera de límites». "
 "<b>Un aviso que un inventariador pasaría por alto:</b> «dentro del sistema de desarrollo, <b>el entorno de "
 "ejecución de simulación también está afectado</b>». "
 "<b>Las versiones corregidas son dos, según línea de producto</b>, y la lista de afectados incluye plataformas de "
 "autómatas de varios fabricantes y hasta paneles de operador. "
 "<b>Aritmética de puntuación que hay que separar, y es la segunda semana consecutiva:</b> el registro trae "
 "<b>9,3 en la versión 4.0 del baremo y 9,8 en la 3.1</b>, que son <b>dos baremos del mismo fallo</b>. "
 "<b>El servicio nacional irlandés imprime 9,3 sin decir el baremo</b>, que es el 4.0. "
 "<b>Quien escriba «9,3 en versión 3» se equivoca, y quien cite 9,8 también tiene razón, en otro baremo.</b> "
 "<b>Y nadie afirma explotación:</b> el enriquecimiento de la agencia estadounidense dice explotación «ninguna», "
 "automatizable «sí» e impacto técnico «total».",
 "<b>Porque es el entorno de ejecución que reempaquetan decenas de fabricantes de autómatas</b>, y por tanto "
 "afecta a una cadena de suministro industrial muy ancha que casi nadie tiene inventariada por ese nombre. "
 "<b>Un cliente industrial no compra CODESYS:</b> compra un autómata de un fabricante que lo lleva dentro, y por "
 "eso no aparece en su inventario de software. "
 "<b>Y el contraste de cobertura es, en sí, el dato publicable.</b> "
 "<b>Lo publicó el coordinador alemán el 30 de noviembre y el servicio irlandés el 4 de diciembre</b>, cuatro días "
 "después, para un fallo de 9,3 en el baremo nuevo. "
 "<b>Mientras la agencia estadounidense no ha publicado ningún aviso industrial para él</b>, el equipo francés "
 "ninguno con marca de control industrial en toda la ventana, y el organismo alemán nada visible en su canal. "
 "<b>Una coincidencia de superficie de inventario que para un responsable de tecnología operativa es lo que "
 "importa:</b> el único aviso industrial estadounidense de la ventana, del 1 de diciembre, es de un sistema "
 "operativo industrial de otro fabricante alemán, con dos fallos de 8,8 y 8,1. "
 "<b>Y esas plataformas son exactamente dos de las de la lista de afectados de CODESYS</b>, más sus paneles. "
 "<b>No se afirma relación entre las vulnerabilidades:</b> se afirma coincidencia de superficie, que es lo que "
 "obliga a mirar el mismo armario dos veces. "
 "<b>Y hay un hilo editorial que esta semana se repite tres veces:</b> credenciales y configuración de fábrica. "
 "<b>En los controladores de refrigeración heredados</b>, con credenciales documentadas en el manual. "
 "<b>En un motor de integración sanitaria</b>, cuyo fallo de 9,8 es por instalación por defecto sin configurar. "
 "<b>Y en el mismo producto, con contraseñas por defecto del almacén de claves.</b>",
 'El aviso del coordinador alemán del fabricante, <a href="https://www.certvde.com/en/advisories/VDE-2026-169/" '
 '@L>VDE-2026-169, de 30 de noviembre de 2026</a>, con las versiones corregidas y la lista de productos afectados. '
 'La ficha del servicio nacional irlandés es del 4 de diciembre.',
 "<b>Dos discrepancias sin resolver, y las dos se publican como tales.</b> "
 "<b>El número de productos afectados no cuadra:</b> el registro del identificador lista <b>26</b> y el servicio "
 "irlandés dice <b>29</b>. "
 "<b>Publicar «entre 26 y 29 según la fuente», o citar solo la cifra del fabricante</b>, pero no elegir una sin "
 "decirlo. "
 "<b>Y la de los controladores de refrigeración sigue abierta veinticuatro días después:</b> el mismo servicio "
 "irlandés dice «hasta la 5.3.2 incluida» y el fabricante, la agencia estadounidense y el investigador dicen "
 "<b>5.4.0</b>. "
 "<b>Sin documento nuevo que la resuelva</b>, y sin pieza nueva sobre refrigeración en ese servicio: las suyas "
 "siguen siendo las del 3 y el 13 de noviembre. "
 "<b>Regla general que sale de aquí y que vale para todo el boletín:</b> ante un 9,3 y un 9,8 sobre el mismo "
 "fallo, comprobar si son <b>dos baremos del mismo vector</b> antes de dar uno por erróneo. "
 "<b>Es la segunda semana consecutiva que ocurre</b>, y las dos veces con productos industriales."),
]

# ══════════ CORRECCIONES EDITORIALES ══════════
# AVISO IMPORTANTE, Y SIGUE SIN ARREGLARSE (detectado el 16/11/2026):
# `web.py` importa `BULOS` DOS VECES, en la línea 5 de `contenido.py` y en la
# línea 10 de `incidentes.py`, y gana la segunda. Consecuencia: ESTA LISTA NO SE
# RENDERIZA EN NINGÚN SITIO. La pestaña «Correcciones» del panorama europeo
# enseña en realidad los bulos del registro de incidentes.
# Se mantiene al día de todos modos, para que el día que se arregle no haya que
# reconstruirla, y las correcciones que TIENEN que llegar al lector van en
# `incidentes.py`, que es la lista que sí se renderiza en los dos sitios.
# El arreglo es renombrar una de las dos, por ejemplo a CORRECCIONES, y darle su
# propio bucle. Toca `web.py` y un lunes no toca maqueta.
BULOS = [
 ("«Suecia ha promulgado su ley de entidades críticas, así que España se queda sola con Bulgaria.»",
  "<b>Falso hoy, y este boletín estuvo a punto de publicarlo.</b> La promulgación es cierta y está verificada en "
  "el texto auténtico del boletín oficial sueco, el 3 de diciembre, con publicación el 4. <b>Pero promulgar no es "
  "notificar.</b> En el registro europeo de medidas nacionales, reverificado hoy con los tres predicados correctos "
  "y prueba de control, los ausentes de la directiva de entidades críticas siguen siendo <b>Bulgaria, España y "
  "Suecia</b>. La frase será cierta el día que Suecia notifique, previsiblemente no antes de enero, y hasta "
  "entonces lo correcto es decir que España sigue acompañada de dos."),
 ("«El cuadro sancionador de la soberanía digital es del Real Decreto-ley 7/2026, de 20 de marzo de 2026.»",
  "<b>Mal fechado por ocho meses.</b> El artículo 10 del Real Decreto 1032/2026 remite, en efecto, a esa norma, "
  "pero el régimen de infracciones, cuantías, órdenes y multas coercitivas <b>no existía el 20 de marzo</b>: el "
  "texto original solo preveía «la pérdida de los permisos de acceso y conexión y/o... penalizaciones... en los "
  "términos que reglamentariamente se determinen». Lo introdujo la disposición final quinta del <b>Real Decreto-ley "
  "41/2026, de 20 de noviembre</b>, publicado el 21 y en vigor el <b>22 de noviembre de 2026</b>. La forma correcta "
  "de citarlo es «la disposición adicional primera bis del Real Decreto-ley 7/2026, añadida por el Real "
  "Decreto-ley 41/2026»."),
 ("«El asunto del Tribunal de Justicia contra Francia por NIS2 es el C-1089/26.»",
  "<b>Corrección a la edición 014 de este boletín: ese asunto no existe.</b> Barridos uno a uno los avisos de "
  "recurso del tramo 1060 a 1099 del repositorio europeo, el C-1089/26 <b>no está</b>, y tampoco hay ningún "
  "asunto francés en ese tramo. Y el candidato que se apuntó también es falso: el C-1090/26 es una petición de "
  "decisión prejudicial danesa sobre el impuesto de ingredientes del chocolate. El paralelo que sí existe es el "
  "<b>C-1076/26, Comisión contra Irlanda</b>. La Comisión decidió el 8 de julio demandar a cuatro Estados y solo "
  "constan dos avisos publicados invocando NIS2, el español y el irlandés."),
 ("«La Comisión actualizó su página del artículo 50 el 1 de diciembre y escondió el plazo del día siguiente.»",
  "<b>Cierto en el hecho y falso en la conclusión.</b> La página de política sobre transparencia de contenido "
  "generado por IA declara última actualización del 1 de diciembre y tiene cero apariciones de «111», «2 "
  "December», «transitional» y «before 2 August». <b>Pero la Comisión sí publica el plazo en otros dos sitios "
  "suyos:</b> su cronología de implantación del Reglamento lo recoge expresamente para el 2 de diciembre de 2026, "
  "y su documento de preguntas frecuentes del artículo 50 lo llama «periodo de gracia limitado». Lo señalable no "
  "es ocultación: es que la página a la que llega quien busca ese tema no lo lleva."),
 ("«Las dos primeras normas europeas del Reglamento de Ciberresiliencia llevan retraso porque no están citadas en "
  "el Diario Oficial.»",
  "<b>Sobrevendido.</b> El cero de citas está medido y con control positivo: no hay ninguna decisión de ejecución "
  "que cite esas dos normas. <b>Pero su propio emisor no reclama presunción de conformidad para ellas:</b> la nota "
  "del comité europeo de normalización que las publicó el 19 de noviembre de 2026 no menciona cita en el Diario "
  "Oficial en ningún punto, y anuncia que lo que viene es la tercera parte de la serie y las primeras normas "
  "específicas de producto. No estaban destinadas a citarse, y la primera candidata es la de gestión de "
  "vulnerabilidades."),
 ("«Casi todas las altas del catálogo de explotadas de esta semana llegan al boletín ya vencidas.»",
  "<b>Falso, y la cifra real es más útil.</b> De las seis altas de la ventana, una venció hace cuatro días, "
  "<b>tres vencen hoy mismo</b> y dos siguen vivas con siete y diez días. «Casi todas vencidas» describe mal el "
  "83 % del lote. Lo cierto, y además más accionable, es que <b>la mitad de las altas se agota el día en que el "
  "lector abre el boletín</b>."),
 ("«Las cinco entradas del catálogo de explotadas con triaje forense negativo y plazo de tres días demuestran que "
  "el plazo no se deriva del triaje.»",
  "<b>La tesis es correcta y la cifra estaba equivocada por un orden de magnitud.</b> Son <b>59</b>, no cinco: las "
  "cinco eran las de una ventana concreta de noviembre y la edición pasada publicó una muestra como si fuera el "
  "total. Y el otro lado del cruce es más concluyente de lo que se dijo: las <b>127</b> entradas con triaje tienen "
  "<b>todas</b> ventana de tres días, sin una sola excepción. La formulación exacta es: el triaje implica el plazo "
  "corto, y el plazo corto no implica triaje."),
 ("«La frase del equipo de respuesta francés sobre el uso de un agente automatizado se refiere a las "
  "vulnerabilidades de Mitel sin identificador y sin parche.»",
  "<b>No, y confundirlo hace que el boletín se contradiga solo.</b> La frase está al final del bloque de "
  "publicación inicial de la alerta, justo después de enumerar los <b>cinco identificadores de noviembre</b>, que "
  "sí tienen correctivo y están en el catálogo de explotadas desde el 25 de noviembre. El lote sin identificador "
  "es del 2 de diciembre y se describe en un bloque distinto y posterior. Son dos lotes. Y la formulación es de "
  "<b>sospecha fundada</b>, «fuertes sospechas», no de constatación."),
 ("«La agencia estadounidense contradice a Danfoss: el fabricante dice que hay explotación activa y ella dice que "
  "no.»",
  "<b>La contradicción no existe: hablan de productos distintos.</b> El fabricante declara explotación activa de "
  "un fallo de credenciales por defecto en las series <b>heredadas</b>, el AK-SC 355 y el AK-SM 800. El aviso de "
  "la agencia, de 24 de noviembre, va de la serie <b>nueva</b>, el AK-SM 8xxA, y de un identificador distinto. "
  "Comprobado con control positivo en su repositorio de avisos: el identificador del aviso devuelve un acierto y "
  "el del fallo que el fabricante marca como explotado devuelve <b>cero</b>. No lo contradice: no dice nada de él. "
  "Y su frase de que no se le ha reportado explotación es <b>texto de plantilla</b>, la última de ocho notas de "
  "prácticas recomendadas, en plural dentro de un aviso de una sola vulnerabilidad."),
 ("«Las tres autoridades coinciden en lo poscuántico y ninguna mueve su calendario.»",
  "<b>La primera mitad es cierta y la segunda es falsa.</b> Las tres coinciden en que la investigación es teórica, "
  "que no amenaza a los dos algoritmos normalizados y que ninguna retira su recomendación. <b>Pero solo una dice "
  "que su recomendación no cambia</b>, la británica. La declaración conjunta estadounidense afirma en el mismo "
  "texto que la Administración «ha acelerado adicionalmente» el esfuerzo, y su agencia de seguridad nacional "
  "publicó el mismo día un aviso pidiendo «acelerar de inmediato» y hablando de «amenaza significativa». Y el "
  "organismo español llama a sus hitos «fechas propuestas» que «pueden necesitar ser adelantadas»."),
 ("«El hito de 2035 de la hoja de ruta poscuántica española cubre también el riesgo bajo.»",
  "<b>Matiz de la edición pasada, y es más flojo que eso.</b> El literal dice «completar la migración de los "
  "sistemas de riesgo medio y, <b>cuando sea viable</b>, de riesgo bajo, antes de finales de 2035». La condición "
  "cuelga del riesgo bajo, no del hito entero, de modo que el riesgo bajo entra condicionado y no sin condición."),
 ("«El registro de certificaciones del Esquema Nacional de Seguridad sube.»",
  "<b>No se publique como tendencia.</b> La serie de tres mediciones es 3.415, luego 3.422 el 30 de noviembre, y "
  "<b>3.314 hoy</b>: dos movimientos de signo contrario en tres semanas. Y la causa de la caída está localizada en "
  "un solo componente: las tres categorías <b>suben</b> cincuenta y cuatro y los perfiles de cumplimiento "
  "específico <b>bajan ciento sesenta y dos</b>. No es desgaste general de certificados."),
 ("«Las cifras de medidas de transposición notificadas bajaron porque el registro europeo reindexó.»",
  "<b>Es nuestra hipótesis, no un hecho del registro.</b> Las cifras de hoy, 302 de NIS2 y 220 de entidades "
  "críticas, están verificadas, y la edición pasada publicó 305 y 221. No hubo <b>ninguna notificación nueva</b> "
  "de esas dos directivas en la ventana, de modo que la diferencia no es un acto de transposición. Pero el "
  "registro europeo <b>no publica su histórico</b> y no declara en ninguna parte haber reindexado: hay que darlo "
  "como hipótesis y no como causa acreditada."),
 ("«La norma ISO de notificación de incidentes de IA se movió seis días antes de la edición pasada.»",
  "<b>Corrección propia: fueron trece.</b> El cambio de etapa de la ISO/IEC CD 25870 es del <b>17 de noviembre de "
  "2026</b>, verificado en el ciclo de vida de su ficha, y la edición pasada es del 30 de noviembre. Sigue en "
  "cierre de periodo de comentarios y con los pasos siguientes vacíos: no hay norma de formato a la vista."),
 ("«El Consejo del 1 de diciembre no adoptaría el paquete de ciberseguridad pero publicaría nota de prensa.»",
  "<b>Previsión propia fallida en su segunda mitad.</b> Lo primero se cumplió, porque fue punto vario de "
  "información de la presidencia. Lo segundo no: la página de resultados de la reunión <b>no menciona el paquete "
  "en absoluto</b>, su única nota de prensa es de servicios móviles por satélite, y en documentos de resultado solo "
  "hay lista de participantes y vídeo. Regla que sale de aquí: un punto vario de información de la presidencia no "
  "genera por sí mismo comunicación pública."),
]

# ══════════ COMPROBADO Y SIN NOVEDAD ══════════
SILENCIO = [
 ("BOE", "Revisados íntegramente por la interfaz de datos abiertos, con recorrido recursivo del árbol y "
  "validación por dos caminos independientes, los sumarios del 30 de noviembre al 6 de diciembre: <b>1.360 "
  "asuntos</b> en seis diarios, 266 el lunes 30, 258 el martes 1, 162 el miércoles 2, 225 el jueves 3, 213 el "
  "viernes 4 y 236 el sábado 5. El <b>6 de diciembre no hubo edición</b>, domingo, confirmado con reintento byte a "
  "byte y cuerpo estructurado que dice «La información solicitada no existe». <b>La validación doble es un test "
  "barato que conviene dejar en el método:</b> recolectar todo diccionario con identificador da 1.366 y recolectar "
  "solo bajo el nodo terminal da 1.360, y la diferencia de seis está identificada una a una, son los "
  "identificadores de los seis sumarios. <b>Si la diferencia entre los dos recorridos no es igual al número de "
  "ediciones de la ventana, hay un problema.</b> <b>Barrido sobre el texto íntegro de los 194 asuntos de las "
  "secciones I y III</b>, las dos normativas, 7,8 megabytes descargados sin un solo fallo. Resultado con límite de "
  "palabra: <b>cero en Instrucciones Técnicas de Seguridad, cero en NIS2, cero en entidades críticas, cero en "
  "DORA, cero en resiliencia operativa digital, cero en el Centro Criptológico Nacional, cero en INCIBE, cero en "
  "soberanía digital y cero en el Real Decreto 1032/2026.</b> «Ciberseguridad» aparece en dos documentos, uno real "
  "y uno incidental, que es un convenio colectivo cuya mención es una cláusula de gestión de emergencias. "
  "«Esquema Nacional de Seguridad» aparece en cuatro, uno real y tres incidentales, y uno de esos tres trae un "
  "dato sustantivo citable: un convenio que declara que «los datos objeto de tratamiento tienen la "
  "<b>categorización nivel BAJO</b>» del anexo I del Real Decreto 311/2022, que es una categorización declarada en "
  "el Boletín. <b>Y el dato que demuestra el método, medido sobre este corpus:</b> la raíz «dora» sin límite de "
  "palabra marca <b>101 de los 194 documentos</b>, el 52 %, y la raíz «nis» marca <b>183</b>, el 94 %, mientras "
  "<b>las dos dan cero con límite de palabra</b>. Las culpables, por frecuencia: trabajadoras con 697 apariciones, "
  "trabajadora con 515, reguladora con 98 y prestadoras con 50 para la primera; ministerio con 766, administración "
  "con 695 y administrativa con 359 para la segunda. Y «transpo» en crudo sobre un solo real decreto-ley da 115 "
  "coincidencias, de las que <b>99 son «transporte»</b>, frente a 12 del patrón seguro, todas reales. No se ha "
  "rankeado por frecuencia de «ciber», conforme al aviso del consorcio de investigación biomédica cuyas siglas "
  "coinciden."),
 ("Transposición y Cortes", "<b>Cero reales decretos-leyes nuevos en la ventana, con prueba de control "
  "positiva.</b> Listada íntegra la sección I de los seis diarios, asunto por asunto, 33 títulos: ninguno es real "
  "decreto-ley, de modo que la serie estatal <b>sigue en el 45/2026</b> y la cuenta no ha avanzado. El control: el "
  "mismo método sobre el sumario del 21 de noviembre detecta los dos que sí existen y el real decreto asociado, de "
  "modo que el método ve lo que hay. <b>Cero sesiones de la Diputación Permanente y cero convalidaciones "
  "nuevas</b>, también con control: el registro oficial de asuntos tramitados enumera cinco sesiones del periodo, "
  "la última del <b>26 de noviembre</b>, y su página de convocatorias dice literalmente que no hay ninguna "
  "convocada. Y no hay ningún real decreto-ley pendiente de convalidar, porque el último quedó convalidado ese "
  "día. <b>Los tres expedientes siguen caducados y sin movimiento</b>, verificados en la vista de detalle con el "
  "valor romano de legislatura y validando los tres campos que el método exige, encabezado, fecha de presentación "
  "y título: el 121/000088 de entidades críticas, presentado el 18 de marzo de 2026; el 121/000096 de gobernanza "
  "de la inteligencia artificial, del 28 de mayo; y el 121/000105 de digitalización del sector financiero, del 17 "
  "de julio. <b>Los tres con situación «Concluido - (Caducado)» desde el 6 de octubre de 2026</b> y su último hito "
  "en el boletín de la Cámara del 4 de noviembre, hace 33 días. Y un dato adicional citable: el expediente de "
  "entidades críticas iba por competencia legislativa plena en la Comisión de Interior, y su apoyo documental "
  "incluye un fichero titulado «Directiva Transpuesta»."),
 ("Consejo de Ministros", "Hubo reunión el <b>martes 1 de diciembre de 2026</b>, confirmada por el índice de "
  "referencias y no construyendo la dirección por patrón, que es la regla que este boletín tiene fichada desde que "
  "una errata en origen hizo desaparecer una reunión entera. <b>Barrido del vocabulario sobre la referencia "
  "completa, con límite de palabra:</b> ciberseguridad cero, NIS2 cero, DORA cero, entidades críticas cero, "
  "Esquema Nacional de Seguridad cero, Centro Criptológico Nacional cero, INCIBE cero, Real Decreto 1032/2026 "
  "cero, centros de datos cero, transposición cero e investidura cero. <b>Con prueba de control sobre el mismo "
  "documento:</b> «real decreto-ley» aparece dieciocho veces y «protección de datos» dos, de modo que el extractor "
  "lee el cuerpo y los patrones casan. La única aparición de «soberanía» es de comunicaciones militares, en un "
  "acuerdo marco de radios tácticas de alta frecuencia por 107.772.735,67 euros que «contribuirán a reforzar la "
  "capacidad, seguridad y soberanía de las comunicaciones de las Fuerzas Armadas». <b>Tres acuerdos adyacentes que "
  "pueden interesar a un cliente de administración digital:</b> un convenio del Instituto Nacional de Estadística "
  "con la Agencia Estatal de Administración Digital para servicios transversales de infraestructuras y puesto de "
  "trabajo por un importe máximo de 16.645.864,80 euros; una modificación de límites para que esa agencia tramite "
  "servicios de asistencia técnica y mantenimiento de administración digital; y modificaciones de límites "
  "plurianuales para la Agencia Española de Protección de Datos y para el ministerio competente, en inversiones "
  "reales. <b>Contraste independiente del Boletín, que es lo que pide el método:</b> barrida la fórmula «previa "
  "deliberación del Consejo de Ministros en su reunión del día» sobre el texto íntegro de las 194 normas, la única "
  "fecha que aparece es <b>el día 24 de noviembre</b>, en seis documentos, y cero del 1 de diciembre. Es "
  "coherente, porque lo aprobado el 1 de diciembre no se había publicado al cerrar la ventana."),
 ("CCN-CERT e INCIBE-CERT", "<b>Cero avisos del CCN-CERT en la ventana, con la mejor prueba de control "
  "posible:</b> el <b>selector de meses de la propia página no tiene cubo de diciembre de 2026</b> y salta de "
  "«Noviembre 2026 [3]» a «Julio 2026 [1]». No es una ausencia de resultados en un listado, es la ausencia del mes "
  "entero en el índice del propio organismo, y por tanto es un cero concluyente. Los tres de noviembre están "
  "identificados por título y fecha: una actualización crítica de un lenguaje de programación el 19, una "
  "vulnerabilidad crítica en el decodificador de un entorno de ejecución el 18, y una actualización de un servidor "
  "web el 12. <b>Pero el organismo sí publicó, en su otro portal</b>, cinco entradas en la ventana, lo que "
  "confirma por tercera vez la desincronización de sus dos canales. <b>Y la brecha entre ellos es hoy de 17 "
  "días:</b> la página de novedades del portal del Esquema Nacional de Seguridad tiene su elemento más reciente "
  "del <b>20 de noviembre</b>, mientras el portal del organismo publicó cinco cosas entre el 1 y el 4 de "
  "diciembre. <b>Hay que barrer los dos, siempre.</b> Y un detalle que lo complica: la página de novedades enlaza "
  "las entradas por un tercer dominio del mismo organismo, que deniega el acceso, mientras el que sí responde es "
  "otro. Son tres dominios con comportamiento distinto. <b>En el equipo de respuesta español sí hay avisos:</b> "
  "nueve en la ventana, entre el 1 y el 4 de diciembre, de productos de Mitel, Synology, Fortra, WatchGuard, "
  "Hewlett Packard Enterprise, PowerISO y una aplicación web, <b>y recoge el caso Mitel el 4 de diciembre</b>, que "
  "es la vía española de entrada de ese hallazgo. Dos cautelas: no se ha podido recorrer la paginación, de modo "
  "que <b>no se puede afirmar nada sobre lo que publicara el 30 de noviembre</b>, y el número de la ventana es «al "
  "menos nueve»."),
 ("Diario Oficial de la Unión Europea", "<b>156 registros en la ventana y cero actos de ciberseguridad</b>, con "
  "tres barridos independientes y control positivo en los tres. El reparto por día: 83 el 30 de noviembre, 34 el "
  "1 de diciembre, 24 el 2, 14 el 3 y uno el 4, y cero el sábado y el domingo. <b>Primer barrido, por título:</b> "
  "cero coincidencias de ciber, NIS2, entidades críticas, Reglamento de Ciberresiliencia, DORA o la agencia "
  "europea, y las únicas coincidencias aparentes eran «presupuesto rectificativo» de siete agencias, que es falso "
  "positivo de «rectificativo» y no corrección de errores. <b>Segundo, por grafo de citas:</b> cero actos de la "
  "ventana citan ninguna de las seis normas de nuestro perímetro, con <b>control positivo de catorce citas</b> al "
  "reglamento general de protección de datos y al de las instituciones. <b>Tercero, por título en inglés desde el "
  "1 de noviembre:</b> devuelve ocho actos de noviembre con vocabulario ciber, entre ellos las cuentas de dos "
  "organismos, dos de sanciones por ciberataques del 16 de noviembre, la guía de la Comisión sobre el Reglamento "
  "de Ciberresiliencia del 17, una resolución del Parlamento y la corrección de la norma técnica de las pruebas de "
  "penetración del 26, y <b>cero entre el 30 de noviembre y el 6 de diciembre</b>. <b>Reserva de alcance "
  "declarada:</b> el día 4 de diciembre está subindexado, con un solo registro frente a catorce el día anterior y "
  "cuatro decisiones adoptadas sin fecha de publicación asignada, de modo que el barrido es concluyente hasta el 3 "
  "y provisional para el 4. El contraste: la semana anterior completa da 204 registros."),
 ("Paquetes de infracción y asuntos judiciales", "<b>Cero paquetes de infracción nuevos en la ventana.</b> El "
  "último sigue siendo el de noviembre, de 19 de noviembre de 2026, y se ha comprobado con tres consultas "
  "distintas a la interfaz de búsqueda, las tres con el mismo resultado. <b>Con la prueba de control obligatoria, "
  "porque esta fuente devuelve cuerpo vacío con código de éxito para referencias inexistentes:</b> una referencia "
  "conocida devuelve 134.714 bytes y una inventada devuelve cero. <b>No se ha extrapolado numeración</b>, que es "
  "la trampa que ya costó una pasada: la numeración da saltos y un sondeo por tramos devuelve respuestas vacías "
  "indistinguibles de inexistencia. <b>Y por tanto cero expedientes nuevos sobre España en ciberseguridad por esa "
  "vía.</b> Corrección a la lista de referencias que este boletín usa para decidir si hay novedad: <b>falta un "
  "documento de 2026</b>, el del 25 de septiembre, que es una acción horizontal de cartas de emplazamiento por "
  "transposición tardía y no un paquete mensual. Leído íntegro: cero menciones de NIS2, de entidades críticas o de "
  "ciberseguridad, y España aparece siete veces, ninguna en nuestra materia. No cambia ninguna conclusión, pero la "
  "lista hay que completarla. <b>Y cero movimiento judicial en los dos asuntos españoles</b>, con control positivo "
  "sobre asuntos de 2021 a 2023 que devuelve sentencias, conclusiones, autos y resúmenes."),
 ("Consultas abiertas y plenarios", "<b>Cero consultas abiertas de resiliencia operativa digital en las tres "
  "autoridades europeas del sector financiero.</b> Hay cinco consultas abiertas en total y ninguna de DORA: dos de "
  "la autoridad bancaria, que cierran el 31 de diciembre y el 4 de enero y son de riesgo operacional de solvencia "
  "y de decisiones conjuntas prudenciales; una de la de mercados, sobre tokenización de garantías de entidades de "
  "contrapartida central, que cierra el 15 de enero; y dos de la de seguros, sobre procesos de venta de productos "
  "de inversión y sobre definiciones comunes de catástrofes naturales. <b>Y cero consultas abiertas del Comité "
  "Europeo de Protección de Datos, por declaración expresa de la fuente:</b> su página dice literalmente que «no "
  "hay actualmente ninguna consulta abierta para comentarios», con 48 cerradas listadas. Eso <b>corrige un aviso "
  "de método propio</b>: este boletín tenía escrito que ese listado no ordena por fecha y que había que ir ficha a "
  "ficha, y para el caso de cero consultas la declaración de la fuente basta. <b>Cero plenarios del Comité en la "
  "ventana:</b> el 125 fue el 10 de noviembre y el 126 es el 15 y 16 de diciembre, con el calendario completo del "
  "año como control. <b>Y cero designaciones nuevas de proveedores críticos, cero planes de vigilancia, cero "
  "recomendaciones y cero informes de vigilancia publicados</b> en la ventana: lo único es la conferencia, que "
  "<b>describe</b> actividad de vigilancia sin publicar ningún documento de resultados."),
 ("Mercado de valores español", "<b>Cero comunicaciones de ciberseguridad al mercado, y es el cero mejor sostenido "
  "del barrido.</b> Barridos los dos registros del supervisor del 23 de noviembre al 6 de diciembre: <b>168 "
  "asientos</b> de otra información relevante en diecisiete páginas, y trece de información privilegiada en dos. "
  "<b>Cero en todo el vocabulario, en español y en inglés</b>, con límite de palabra: ciber, ciberataque, "
  "incidente, resiliencia, brecha, ataque, intrusión, rescate, interrupción, el marco de pruebas de penetración, "
  "vulnerabilidad, suplantación, fraude, datos personales, y sus equivalentes ingleses. <b>Con prueba de control "
  "positivo superada, que es lo que hace válido el cero:</b> «2026» aparece 242 veces y «S.A» 120 en el bloque de "
  "resultados. <b>El agujero declarado de la edición pasada queda cerrado:</b> los cinco días que no se cubrieron "
  "están cubiertos ahora, y el domingo 29 de noviembre da cero con el sábado 28 dando un asiento, que funciona "
  "como control de que el portal sirve registros de fin de semana. <b>Y dos correcciones de método con efecto "
  "directo sobre los falsos ceros.</b> Primera: el portal <b>sirve el contenido en inglés si no se le pide "
  "español</b>, lo que fabricaría un cero perfecto para cualquier vocabulario español. Segunda: <b>no son diez "
  "páginas, son diecisiete</b>, y un barrido planificado para nueve habría perdido siete. La buena noticia es que "
  "funciona sin navegador y que el control de cierre de la serie es el error que devuelve la página siguiente a la "
  "última."),
 ("Dirección General de Seguros y Banco de España", "<b>Cero de ciberseguridad en las dos, con control "
  "positivo.</b> En la Dirección General de Seguros, dos publicaciones en la ventana por su interfaz de datos, "
  "ordenando por fecha de modificación como está fichado: unas pruebas selectivas el 4 de diciembre y la memoria "
  "estadística anual de entidades aseguradoras el 3. <b>Ninguna de ciberseguridad</b>, y las cuatro coincidencias "
  "aisladas del vocabulario son todas anteriores a la ventana. <b>Y la trampa remedida, peor que antes:</b> buscar "
  "«dora» sin límite de palabra da <b>16 coincidencias de las que 15 son falsas</b>, por «aseguradoras» y "
  "«gestoras», frente a siete de ocho en la medición anterior. En el Banco de España, cinco notas de prensa en la "
  "ventana, dos intervenciones públicas y tres publicaciones, y la única con relevancia ciber es el Informe de "
  "Estabilidad Financiera, que es asunto propio de esta edición. <b>Cero en los cuatro listados</b>, con control "
  "positivo superado en los cuatro y la trampa de «subgobernadora» reconfirmada, dos coincidencias en bruto y cero "
  "con límite de palabra. <b>Rutas muertas reconfirmadas, para quien venga:</b> tres rutas de notas informativas "
  "devuelven error, y las cuatro vivas conviene fichar."),
 ("Instituto estadounidense de normas y otros marcos", "<b>Una sola publicación en la ventana</b>, el segundo "
  "borrador del perfil de fabricación de semiconductores, que es asunto propio. <b>Cero en el resto, con "
  "control:</b> el listado completo ordenado por fecha, 101 filas, no tiene ninguna otra publicación de la "
  "ventana, y su página de novedades tiene una sola entrada en diciembre y seis en noviembre. <b>Cero retiradas y "
  "cero del marco de gestión de riesgos de inteligencia artificial.</b> Nada de criptografía poscuántica: su "
  "documento de transición se publicó en versión final el 27 de octubre. <b>Plazos vivos suyos, recalculados "
  "hoy:</b> dos cierran <b>hoy mismo</b>, dos el 18 de diciembre, uno el 20 de diciembre y el del perfil de "
  "semiconductores el 4 de marzo de 2027. <b>Y una incidencia que no se convirtió en cero:</b> dos de sus rutas "
  "devolvieron error de servidor al primer intento y respondieron al reintentar. <b>Un error transitorio no es "
  "ausencia de publicación.</b> En la entidad nacional de acreditación, un solo elemento en la ventana, del 30 de "
  "noviembre, sobre acreditación de ensayos de microplásticos en aguas de consumo, y cero de ciberseguridad, "
  "inteligencia artificial, ISO 27001, ISO 42001 o Esquema Nacional de Seguridad. <b>Y cero de los dos esquemas "
  "europeos de certificación</b>, con control de catorce elementos fechados en la página de novedades de la "
  "agencia europea y cero menciones de ninguno de los dos."),
]

counts = {k: 0 for k in SEC}
for it in ITEMS: counts[it[0]] = counts.get(it[0], 0) + 1
