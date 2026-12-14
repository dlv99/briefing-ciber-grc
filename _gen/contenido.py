# -*- coding: utf-8 -*-
"""Contenido de la edición. Se reescribe entero cada lunes.
Reglas: nada de guiones largos ni medios, cifras calculadas, % directo.

FORMATO DESDE LA EDICIÓN 016 (decisión de David del 03/12/2026): en
«¿Qué ha cambiado?», «¿Por qué te importa?», las notas, los recuadros, la
entradilla y los textos del mapa, CADA FRASE EMPIEZA POR UN TÍTULO CORTO EN
NEGRITA de dos a seis palabras, seguido de dos puntos y del detalle. Una idea
por frase y frases de unas cuarenta palabras como mucho.

AVISO PARA QUIEN VENGA: la decisión dice que «en el móvil la web convierte cada
frase en un punto con su título encima y el detalle debajo». Comprobado otra vez
hoy: `web.py` SIGUE SIN TENER ese troceado. No existe ninguna función que parta
por `<b>...</b>:`. El formato se ha escrito como manda la decisión, de modo que
sale como prosa encabezada en negrita, que ya se lee mucho mejor que el texto
corrido, pero la conversión en puntos hay que implementarla en `web.py` y un
lunes no toca maqueta. Sigue en las decisiones que necesita David.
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
NUM        = 17
FECHA_ISO  = "2026-12-14"
FECHA_TXT  = "14 de diciembre de 2026"
PERIODO    = "del 8 al 13 de diciembre de 2026"

ENTRADA = ("<b>El dato que este boletín llevaba cinco ediciones esperando ya está confirmado:</b> Suecia notificó a "
           "la Comisión seis medidas de entidades críticas el <b>9 de diciembre de 2026</b>, dos semanas después de "
           "aprobar su ley. "
           "<b>Consecuencia para España:</b> en entidades críticas <b>ya se puede decir que se ha quedado sola con "
           "Bulgaria</b>, y hasta esta semana no se podía decir. "
           "<b>Pero el matiz importa y es favorable al cliente:</b> Suecia notifica con su asunto C-529/26 todavía "
           "abierto, igual que hicieron Francia y Países Bajos en julio, de modo que <b>notificar no hace "
           "desaparecer el asunto de forma automática</b>. "
           "<b>El segundo hallazgo es europeo y es de calendario:</b> el hito del artículo 35.2 del Reglamento de "
           "Ciberresiliencia venció el <b>11 de diciembre</b> con <b>cero organismos notificados</b> en toda la "
           "Unión. "
           "<b>Y la Comisión lo documentó sin decirlo:</b> ese mismo día publicó unas preguntas frecuentes cuya "
           "pregunta 23 solo tiene sentido si el hito no se ha cumplido, y la responde cerrando la salida. "
           "<b>El tercero es una corrección nuestra, y es gorda:</b> hace siete días publicamos que el asunto "
           "C-1089/26 contra Francia <b>no existía</b>. "
           "<b>Existe, y lo hemos leído entero:</b> recurso interpuesto el 1 de octubre de 2026 por no transponer "
           "NIS2, con 62.546,40 euros diarios pedidos a tanto alzado. "
           "<b>Y lo que más escuece:</b> el dato correcto estaba desde el 23 de noviembre dentro de nuestro propio "
           "módulo de cálculo, que es la fuente que el boletín usa para no escribir cifras a mano. "
           "<b>Y el cuarto es español y llevaba seis meses publicado sin que nadie lo contara:</b> <b>MAGERIT v4</b>, "
           "que sustituye a la versión de 2012 y mete por primera vez inteligencia artificial, criptografía "
           "postcuántica y cadena de suministro en la metodología de análisis de riesgos del sector público.")

CLAVE_1 = ("<b>España se ha quedado sola con Bulgaria, y ha hecho falta que lo haga Suecia.</b> "
           "<b>Qué ha pasado exactamente:</b> Suecia notificó el <b>9 de diciembre de 2026</b> seis medidas "
           "nacionales de entidades críticas, tres leyes y tres reglamentos, todas publicadas en su boletín oficial. "
           "<b>El recuento verificado hoy:</b> <b>227 medidas de entidades críticas de 25 Estados</b>, con Bulgaria "
           "y España como únicos ausentes, y <b>305 medidas de NIS2 de 25 Estados</b>, con España e Irlanda como "
           "únicos ausentes. "
           "<b>Por qué no se podía decir antes:</b> la semana pasada este boletín avisó de que hasta que Suecia "
           "notificase no se podía afirmar que España estuviera sola, y esa cautela era correcta. "
           "<b>El contraargumento que hay que tener preparado:</b> Suecia notifica con su asunto C-529/26 abierto, y "
           "los de Francia y Países Bajos de julio <b>siguen sin archivo visible</b> en el Diario Oficial. "
           "<b>Lo que eso significa para un consejo:</b> notificar no tumba el asunto ni mañana ni "
           "automáticamente, pero es lo único que detiene el contador del tanto alzado. "
           "<b>Y la aritmética española a día de hoy:</b> {dias} días de incumplimiento y <b>{eur} euros</b> pedidos "
           "entre los dos asuntos, {diario} euros más cada día.").format(
               dias=CER_DIAS, eur=DOS_EUR, diario=DOS_DIARIO)

CLAVE_2 = ("<b>La segunda clave es la corrección a lo que este boletín publicó hace siete días, y van cuatro "
           "ediciones seguidas con corrección.</b> "
           "<b>Lo que publicamos:</b> que el asunto «C-1089/26, Francia» <b>no existe</b>, que barrimos uno a uno "
           "los avisos de recurso del tramo 1060 a 1099 y que el número no correspondía a nada. "
           "<b>Lo que es verdad:</b> el C-1089/26 existe, es <b>Comisión Europea contra República Francesa</b>, "
           "recurso interpuesto el <b>1 de octubre de 2026</b> por no adoptar las disposiciones necesarias para "
           "cumplir la Directiva 2022/2555, y está publicado en el Diario Oficial serie C del 16 de noviembre. "
           "<b>Cómo se ha verificado:</b> abriendo el texto íntegro del aviso en el repositorio europeo, donde "
           "constan la petición de <b>{fr_diario} euros diarios</b> a tanto alzado con mínimo de {fr_minimo} y "
           "<b>{fr_coerc} euros diarios</b> de multa coercitiva. "
           "<b>Y aquí está la lección de método, que es peor que el error:</b> el dato correcto llevaba desde el 23 "
           "de noviembre escrito en <b>nuestro propio módulo de contadores</b>, con el número de asunto, la "
           "referencia del Diario Oficial y las tres cuantías. "
           "<b>Qué falló:</b> un barrido por tramos de numeración dio un falso negativo y <b>no se contrastó contra "
           "la fuente que el propio boletín ya tenía fichada</b>. "
           "<b>La regla que queda:</b> antes de publicar que algo no existe, hay que mirar si el propio generador ya "
           "dice lo contrario, porque una corrección mal hecha destruye más confianza que el error que pretendía "
           "arreglar. "
           "<b>Lo que no cambia:</b> la lectura de fondo de aquella clave sigue en pie con el número corregido, "
           "porque la Comisión decidió el 8 de julio demandar a cuatro Estados y <b>solo constan tres avisos "
           "publicados</b>, el español, el irlandés y el francés; el neerlandés sigue sin aparecer.").format(
               fr_diario=FR_DIARIO, fr_minimo=FR_MINIMO, fr_coerc=FR_COERC)

# ══════════ PLAZOS ══════════
# (fecha, vivo, que vence, a quien le toca)
PLAZOS = [
 ("14 dic 2026", True,
  "<b>Hoy</b> lee la <b>Asamblea Nacional francesa</b> las conclusiones de la comisión mixta paritaria sobre el "
  "proyecto de resiliencia de las infraestructuras críticas y refuerzo de la ciberseguridad",
  "Cualquier grupo con filial en Francia. Si sale adelante hoy y mañana en el Senado, Francia cierra la "
  "transposición de las dos directivas y <b>sus dos asuntos ante el Tribunal de Justicia pierden objeto "
  "material</b>, dejando a España más expuesta en la comparación"),
 ("14 dic 2026", True,
  "Vence el plazo del catálogo estadounidense de vulnerabilidades explotadas para <b>CVE-2026-140097</b> en "
  "<b>Vite</b>, dado de alta el 11 de diciembre con tres días",
  "Quien tenga canalizaciones de construcción de interfaz con Vite. Plazo de tres días, no de catorce, por el "
  "régimen de la directiva operativa vinculante estadounidense"),
 ("15 dic 2026", True,
  "<b>Mañana</b> lee el <b>Senado francés</b> las mismas conclusiones, en procedimiento acelerado, de modo que tras "
  "esta votación el texto queda adoptado definitivamente",
  "Lo mismo, y con una tarea concreta: <b>la ventanilla única de notificación ha caído del texto</b> y hay que "
  "corregir cualquier manual que la diera por buena"),
 ("23 dic 2026", True,
  "Vence el plazo del catálogo de explotadas para <b>CVE-2026-23871</b> en <b>WhatsApp</b> y <b>CVE-2026-144435</b> "
  "en <b>F5 AI Guardrails</b>, los dos con plazo al día 23",
  "Flotas con mensajería corporativa y quien haya desplegado barandillas de IA de ese fabricante. El segundo es el "
  "primer producto de protección de modelos que entra en el catálogo"),
 ("23 dic 2026", True,
  "Se constituyen las <b>Cortes Generales</b>, tras la disolución del 6 de octubre de 2026",
  "Cualquiera que espere la transposición española. No es un plazo material, es <b>el hito que devuelve al Gobierno "
  "la posibilidad de presentar proyectos de ley</b>. Hasta entonces el real decreto-ley es el único vehículo "
  "posible, y a 14 de diciembre no hay sesión de la Diputación Permanente convocada"),
 ("24 dic 2026", True,
  "Vence el plazo del catálogo de explotadas para <b>CVE-2026-0342</b> en <b>PAN-OS</b>, elusión de firma en el "
  "ensamblado SAML",
  "Quien tenga cortafuegos de ese fabricante con federación de identidad. Es elusión de autenticación en el "
  "perímetro, que es el patrón de la semana"),
 ("26 dic 2026", True,
  "Vence el plazo que un grupo extorsionador ha fijado públicamente para <b>publicar los datos de Nestlé</b>",
  "Nadie en concreto, y por eso va con esta advertencia: <b>es un plazo de atacante, no una obligación</b>. Se "
  "publica porque es la fecha en que se sabrá si las cifras reclamadas eran reales, no porque obligue a nada"),
 ("8 ene 2027", True,
  "Cierra a las <b>22.00</b> la consulta pública de la Comisión sobre el proyecto de directrices de las dos "
  "prácticas prohibidas que el Omnibus de IA añadió al artículo 5 del Reglamento de IA",
  "Proveedores y desplegadores de sistemas de IA generativos. Es <b>la única consulta digital abierta</b> de la "
  "Comisión, y es la primera vez que somete a consulta la interpretación de una prohibición del artículo 5"),
 ("8 ene 2027", True,
  "Cierra la audiencia pública de la <b>Comisión Nacional del Mercado de Valores</b> sobre el proyecto de circular "
  "que modifica el modelo de notificación de acciones propias",
  "Cotizadas españolas. <b>No es un asunto de ciberseguridad</b> y se publica diciéndolo, porque es la única "
  "producción normativa del supervisor español de mercados en la ventana"),
 ("29 ene 2027", True,
  "Cierran los comentarios al borrador de la <b>revisión 1 de la SP 800-38A</b> del instituto estadounidense de "
  "normas, sobre modos de operación de cifrado por bloques",
  "Quien mida criptografía contra referencias de ese instituto. Lo sustantivo: <b>la aprobación del modo ECB queda "
  "limitada</b> a los casos que otras normas suyas permitan expresamente, lo que da munición para marcarlo como no "
  "conforme salvo excepción justificada"),
 ("12 feb 2027", True,
  "Cierran los comentarios a los borradores <b>IR 8605 e IR 8605A</b> del instituto estadounidense de normas, "
  "superposiciones de control para sistemas de inteligencia avanzada",
  "Quien ya use el catálogo de controles SP 800-53 o el Esquema Nacional de Seguridad por correspondencia. <b>Aviso "
  "de terminología que hay que dar o se cita mal:</b> donde pone «SI systems» el propio instituto aclara que SI es "
  "superinteligencia, <b>no</b> es una errata por IA"),
 ("12 feb 2027", True,
  "Cierra la convocatoria de aportaciones de la <b>Autoridad Europea de Valores y Mercados</b> sobre la eficacia del "
  "requisito de cuenta activa",
  "Entidades con compensación en contrapartidas centrales de terceros países. <b>Tampoco es DORA</b>, y conviene "
  "decirlo: es concentración de compensación, aunque el vocabulario de dependencia y sustituibilidad sea el mismo"),
 ("1T 2027", True,
  "El <b>Banco Central Europeo</b> celebrará un segundo taller con todas las entidades significativas y publicará "
  "observaciones de alto nivel sobre los planes de acción frente a amenazas habilitadas por IA",
  "Entidades significativas, que entregaron esos planes a <b>finales de octubre de 2026</b> y cuyo contenido está "
  "siendo comparado ahora entidad por entidad y de forma horizontal. <b>Es una fecha de exposición, no de "
  "cumplimiento</b>, y el trimestre no está acotado a un día concreto"),
 ("4 mar 2027", False,
  "Cierran los comentarios al <b>segundo borrador del IR 8546</b>, perfil del marco de ciberseguridad para "
  "fabricación de semiconductores",
  "Cadena de suministro de microelectrónica. Conviene saber que en esta revisión el propio instituto ha aclarado que "
  "el perfil es <b>voluntario y no regulatorio</b> y ha retirado las tablas de criticidad"),
 ("8 mar 2027", False,
  "Sesión plenaria indicativa del expediente <b>2026/0012(COD)</b>, que modifica NIS2 con medidas de simplificación "
  "y la alineación con el Reglamento de Ciberseguridad",
  "Todo sujeto de NIS2. <b>Y es el dato que cierra la conversación con un cliente que quiera esperar:</b> la fase "
  "sigue en espera de decisión de comisión, el último documento es del 16 de noviembre, y el trílogo no empezaría "
  "antes de marzo de 2027"),
 ("may 2027", False,
  "Vence el plazo de seis meses que la autoridad francesa de protección de datos ha dado a la <b>hacienda "
  "francesa</b> para ponerse en conformidad, contado desde el requerimiento del 26 de noviembre de 2026",
  "Nadie fuera de Francia, pero es el plazo que convierte el requerimiento en algo más que un comunicado: <b>la "
  "autoridad ha anunciado que verificará el cumplimiento</b> al vencer"),
 ("2 dic 2027", False,
  "Se aplican las obligaciones de alto riesgo de los casos de uso del <b>anexo III</b> del Reglamento de IA, tras la "
  "ampliación acordada en el Omnibus de IA",
  "Quien tenga sistemas de los ocho ámbitos del anexo III. Es la fecha que de verdad manda ahora, por encima del "
  "2 de agosto de 2026 de aplicación general"),
 ("11 dic 2027", False,
  "Aplicación general del <b>Reglamento de Ciberresiliencia</b>",
  "Fabricantes de productos con elementos digitales. <b>Y el aviso de esta semana la hace más dura:</b> la Comisión "
  "acaba de poner por escrito que <b>no habrá pasarela</b> si no hay organismo notificado con el alcance necesario"),
 ("2 ago 2028", False,
  "Se aplican las obligaciones de alto riesgo del <b>anexo I</b> del Reglamento de IA, productos con evaluación de "
  "conformidad sectorial",
  "Fabricantes de producto regulado que incorporen IA. Transición ampliada y confirmada en la página oficial de la "
  "Comisión"),
]

# Una línea por sección, corta y concreta (decisión de David del 14/12/2026:
# los titulares, más concisos y claros).
TITS = {
 "es":  "MAGERIT se actualiza después de catorce años, el cuadro sancionador de los centros de datos llega a cinco "
        "millones, y el Centro Criptológico publica seis guías en tres días",
 "eu":  "Suecia notifica y España se queda sola con Bulgaria, el plazo de organismos notificados del Reglamento de "
        "Ciberresiliencia vence sin un solo organismo, y Francia tumba la ventanilla única",
 "fin": "Casi la mitad de la banca significativa va corta en DORA, según el supervisor, mientras la lista de "
        "proveedores críticos cumple 391 días sin tocar",
 "std": "Arranca la norma que dirá cómo se documenta un ejercicio de equipo rojo sobre IA, y una norma de máquinas "
        "se convierte en el puente con el marcado CE",
 "ai":  "La autoridad francesa publica los seis fallos encadenados del ataque a su propia hacienda, y España sigue "
        "sin poder imponer las multas del Reglamento de IA",
 "thr": "Tres vulnerabilidades de Microsoft explotadas a la vez, elusión de autenticación en la consola de Fortinet, "
        "y dos discrepancias entre el catálogo y el fabricante",
}

# (seccion, marcas, prioritario, titular, que_cambia, por_que, que_leer, aviso)
ITEMS = []

ITEMS += [

("es", f"Seguimiento del incumplimiento · a {FECHA_TXT}", True,
 f"España pasa a ser, en entidades críticas, <b>uno de los dos únicos Estados ausentes</b> de la lista de "
 f"transposición, y sus dos asuntos de Luxemburgo acumulan ya {DOS_EUR} euros pedidos, {DOS_DIARIO} euros más cada "
 f"día",
 f"<b>Este bloque va todas las semanas:</b> se haya movido algo o no, porque la cifra sube sola y es el mejor "
 f"argumento disponible para explicar por qué un real decreto-ley es probable. "
 f"<b>A día de hoy, {CER_DIAS} días:</b> desde que venció el 17 de octubre de 2024 el plazo de transposición de las "
 f"dos directivas. "
 f"<b>Eso da {CER_EUR} euros en el C-616/26</b> de entidades críticas y <b>{NIS2_EUR} euros en el "
 f"{NIS2_ASUNTO}</b> de NIS2, para un total de <b>{DOS_EUR} euros</b>. "
 f"<b>El delta de la semana son {DOS_SEMANA} euros</b> que ya no se recuperan transponiendo después. "
 f"<b>El movimiento de la ventana es sueco y son seis medidas:</b> tres leyes y tres reglamentos de entidades "
 f"críticas notificados el <b>9 de diciembre de 2026</b>, todos con su referencia en el boletín oficial sueco. "
 f"<b>Recuento verificado hoy:</b> <b>305 medidas de NIS2 de 25 Estados</b>, faltando España e Irlanda, y <b>227 de "
 f"entidades críticas de 25</b>, faltando ya solo Bulgaria y España. "
 f"<b>Cero notificaciones nuevas de NIS2</b> en la ventana: el recuento se queda clavado en 305. "
 f"<b>Prueba de control superada</b> sobre la primera directiva de seguridad de las redes, que devuelve 225 medidas "
 f"de 28 Estados <b>e incluye a España con una</b>, de modo que la consulta ve a España cuando España está.",
 f"<b>Porque es el argumento que se lleva a un consejo</b> para explicar por qué la vía rápida es probable, y esta "
 f"semana el argumento cambia de forma. "
 f"<b>Lo que cambia:</b> hasta el viernes pasado España compartía ausencia con Bulgaria y Suecia; desde el 9 de "
 f"diciembre <b>la comparten solo dos Estados</b>, y uno de ellos es España. "
 f"<b>El matiz que hay que llevar preparado, porque juega a favor:</b> Suecia notificó con su asunto C-529/26 "
 f"abierto, y los asuntos de Francia y Países Bajos de julio <b>siguen sin archivo visible</b>. "
 f"<b>Qué se deduce de eso:</b> notificar no tumba el asunto de forma automática ni inmediata, pero es lo único que "
 f"detiene el contador del tanto alzado. "
 f"<b>Las dos cautelas de siempre:</b> es <b>lo pedido por la Comisión, no lo impuesto</b>, y el tanto alzado es "
 f"<b>el importe más elevado de los dos</b>, nunca la suma del diario y del mínimo. "
 f"<b>Primera comprobación obligatoria, hecha:</b> sigue sin haber sentencia, conclusiones ni auto en ninguno de los "
 f"dos asuntos, con prueba de control sobre siete asuntos de 2021 a 2023 que sí devuelven sentencias, conclusiones y "
 f"autos. "
 f"<b>Segunda comprobación, también hecha:</b> cero avisos judiciales publicados en el Diario Oficial en toda la "
 f"ventana, con la indexación verificada día a día. "
 f"<b>La comparación europea sitúa la cifra española:</b> Irlanda {IE_DIARIO} diarios con mínimo de {IE_MINIMO}, "
 f"España {NIS2_DIARIO} con {NIS2_MINIMO}, Francia {FR_DIARIO} con {FR_MINIMO}. "
 f"<b>Y el dato que sigue siendo el más fuerte:</b> cero asuntos que invoquen DORA en toda la serie histórica, con "
 f"el predicado vivo porque devuelve nueve asuntos para las dos directivas.",
 'El aviso del <a href="http://data.europa.eu/eli/C/2026/5893/oj" @L>asunto C-1080/26, Diario Oficial serie C, '
 'C/2026/5893 de 16 de noviembre de 2026</a>, y el del '
 '<a href="http://data.europa.eu/eli/C/2026/3986/oj" @L>C-616/26, C/2026/3986 de 3 de agosto</a>. '
 'El aviso francés que corregimos hoy: '
 '<a href="https://publications.europa.eu/resource/celex/62026CN1089" @L>C-1089/26, Comisión contra República '
 'Francesa, CELEX 62026CN1089</a>. '
 'Y el paralelo irlandés: '
 '<a href="http://data.europa.eu/eli/C/2026/5892/oj" @L>C-1076/26, Comisión contra Irlanda</a>.',
 "<b>Tres correcciones, y las tres afectan a cifras que este boletín publicó.</b> "
 "<b>La primera es la de la clave segunda y es la grave:</b> el asunto C-1089/26 contra Francia <b>existe</b>, "
 "contra lo que publicamos hace siete días. "
 "<b>La segunda es de recuento:</b> la edición pasada dio <b>302 medidas de NIS2 y 220 de entidades críticas</b>, y "
 "los números correctos de aquella semana eran <b>305 y 221</b>. "
 "<b>Cómo se comprueba sin histórico:</b> 221 más las 6 suecas del 9 de diciembre dan exactamente las 227 de hoy, y "
 "NIS2 sigue en 305 sin ninguna notificación nueva. "
 "<b>Qué era entonces aquella bajada:</b> un artefacto transitorio de indexación, no un reajuste permanente, y "
 "tampoco una reindexación declarada, porque <b>el registro europeo sigue sin publicar su histórico</b>. "
 "<b>La tercera es una trampa de consulta nueva que casi publica una oleada falsa:</b> usar un máximo agregado sobre "
 "la fecha de notificación con una cláusula opcional devuelve <b>falsos positivos masivos</b>, y llegó a dar el 9 de "
 "diciembre como última notificación para una docena de Estados en las tres directivas a la vez. "
 "<b>La forma fiable:</b> filtro explícito sobre la fecha tipada, nunca el agregado con cláusula opcional. "
 "<b>Y una laguna de alcance que se mantiene:</b> el buscador de jurisprudencia del Tribunal no es consultable de "
 "forma automatizada y su calendario judicial responde con denegación, de modo que <b>una vista o una sentencia "
 "señaladas y no publicadas no se verían desde aquí</b>."),
]

ITEMS += [

("es", "Soberanía digital · Centros de datos · Régimen sancionador", True,
 "Leído entero el cuadro sancionador de la soberanía digital de los centros de datos: <b>hasta 5.000.000 de "
 "euros</b>, multas coercitivas reiterables de hasta 100.000, <b>cascada contractual a clientes, proveedores y "
 "subcontratistas directos</b>, y una grieta de metadatos que todo hiperescalador va a invocar",
 "<b>Pendiente número uno cerrado, y esta vez con el articulado delante:</b> la disposición final quinta del Real "
 "Decreto-ley 41/2026 añadió al Real Decreto-ley 7/2026 una disposición adicional primera bis con el régimen "
 "completo. "
 "<b>Quién responde:</b> el titular del centro de procesamiento de datos, y <b>solo dentro de su ámbito de control "
 "directo o contractual</b>, no de los sistemas o decisiones de sus clientes sobre los que no tenga acceso ni "
 "control, salvo que conociera el incumplimiento y no actuara. "
 "<b>Qué queda fuera del todo:</b> los sistemas que tratan información clasificada. "
 "<b>Los seis deberes esenciales:</b> medios personales y materiales en la Unión o el Espacio Económico Europeo; "
 "tratamiento, almacenamiento y transferencia exclusivamente en ese ámbito de los datos de los sistemas de categoría "
 "<b>alta</b>; condiciones reglamentarias para el soporte desde terceros países con trazabilidad; medidas frente a "
 "solicitudes de acceso de autoridades de terceros Estados contrarias al Derecho de la Unión; <b>cascada contractual "
 "a clientes, proveedores y subcontratistas directos</b>; y presentación de declaraciones responsables. "
 "<b>Las medidas, antes de la multa:</b> orden de corrección en plazo, <b>limitación del alojamiento de nuevos "
 "sistemas de categoría alta</b> mientras persista el incumplimiento, y migración ordenada de los afectados, previa "
 "audiencia del titular y del responsable de cada sistema. "
 "<b>Las cuantías:</b> hasta <b>5.000.000</b> las muy graves, hasta <b>1.000.000</b> las graves y hasta "
 "<b>100.000</b> las leves, graduadas por volumen de negocios, número y naturaleza de los sistemas, duración y "
 "medidas correctoras. "
 "<b>Y dos definiciones que evitan discusiones:</b> reiterado son dos o más episodios distintos en doce meses, sin "
 "que las operaciones técnicas de una misma transferencia cuenten por separado, y persistente es no cesar en el "
 "plazo del requerimiento.",
 "<b>Porque ya se puede citar cuantía delante de un cliente</b>, que es lo que cambia la conversación comercial. "
 "<b>Quién recibe cláusulas nuevas:</b> el obligado es el titular del centro de datos, pero la cascada del apartado "
 "2.e) llega a clientes, proveedores y subcontratistas directos, de modo que <b>cualquier proveedor que aloje "
 "sistemas de categoría alta del sector público va a ver contratos modificados</b>. "
 "<b>La grieta que hay que anticipar:</b> quedan fuera los <b>metadatos y la telemetría que no incluyan "
 "contenido</b>, y esa es exactamente la línea por la que va a discutirse todo. "
 "<b>La tarea que no es del proveedor sino del cliente:</b> el deber del apartado 2.b) corre <b>desde que se "
 "comunica la categoría</b> al centro, así que sin esa comunicación no nace la obligación. Es una tarea del "
 "responsable del sistema, no del hiperescalador. "
 "<b>Y la declaración responsable ya es exigible aunque no haya modelo:</b> la disposición final sexta dice "
 "expresamente que la falta de aprobación de los modelos <b>no afecta a la exigibilidad</b>, y que hasta entonces se "
 "presentan por medios electrónicos con el contenido del artículo 5. "
 "<b>No se puede esperar al modelo oficial.</b> "
 "<b>Lo que cierra la duda de fondo:</b> el real decreto-ley <b>está convalidado</b>, de modo que el régimen no "
 "puede decaer. "
 "<b>Y el no bis in idem está escrito:</b> el apartado 10 lo declara expresamente frente a la normativa de "
 "ciberseguridad y de protección de datos cuando haya identidad de sujeto, hecho y fundamento.",
 'El <a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24438" @L>Real Decreto-ley 41/2026, de 20 de '
 'noviembre</a>, cuya disposición final quinta introduce el régimen, en vigor desde el 22 de noviembre. '
 'El <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2026-24439" @L>Real Decreto 1032/2026</a>, texto '
 'consolidado, que sigue declarando como única actualización la del 21 de noviembre. '
 'Y el <a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-25024" @L>acuerdo de convalidación de la '
 'Diputación Permanente, de 26 de noviembre de 2026</a>.',
 "<b>Dos matices que corrigen lo que este boletín dio por bueno hace siete días, y el segundo es de precisión.</b> "
 "<b>El primero, sobre el corchete:</b> dijimos que había un corchete de redacción <b>sin cerrar</b>. "
 "<b>Está abierto y cerrado:</b> el apartado 9 dice literalmente que corresponderá a la persona titular de "
 "«[la Secretaría de Estado competente del Ministerio para la Transformación Digital y de la Función Pública]» "
 "dictar las órdenes, incoar los procedimientos y resolverlos. "
 "<b>Por qué el matiz importa:</b> no es una errata tipográfica de apertura, es un <b>marcador de redacción "
 "completo publicado dentro de una norma con rango de ley</b>, y eso es más grave, no menos. "
 "<b>El segundo, y es el estado a día de hoy:</b> comprobado el bloque de referencias posteriores del propio real "
 "decreto-ley, <b>la única es la convalidación</b> y <b>no hay corrección de erratas</b>. "
 "<b>Consecuencia práctica:</b> el marcador ha quedado consolidado en el ordenamiento y <b>sigue sin saberse con "
 "certeza qué órgano sanciona</b>, a la espera de una corrección de errores o de la normativa de estructura del "
 "departamento. "
 "<b>Y lo que tampoco ha salido:</b> cero órdenes de desarrollo de los modelos de declaración responsable en los "
 "cinco diarios oficiales de la ventana."),

("es", "Centro Criptológico Nacional · Seis guías en tres días", False,
 "El Centro Criptológico publica <b>cuatro guías de desarrollo seguro con anexos por lenguaje</b>, una de binarios "
 "de GNU/Linux, una de pruebas de fuzzing y ejecución simbólica, y una guía de plataforma de nube privada con "
 "<b>modelo de responsabilidad compartida escrito</b>",
 "<b>9 de diciembre, serie 400:</b> la CCN-STIC 481 de buenas prácticas de codificación segura, con <b>anexos "
 "independientes para C, C++, JavaScript, Rust y Ada</b>; la 482 de ciclo de vida de desarrollo de software seguro; "
 "la 483 de seguridad en binarios de GNU/Linux; y la 484 de buenas prácticas de fuzzing y ejecución simbólica. "
 "<b>11 de diciembre:</b> la CCN-STIC 441, hecha con el centro de sistemas del Ministerio de Defensa, con las "
 "medidas técnicas de seguridad de una plataforma de nube privada en su versión 9.1 para alinearla con el Real "
 "Decreto 311/2022. "
 "<b>Lo que trae la 441 y es lo valioso:</b> identifica controles por componente, define el <b>modelo de "
 "responsabilidad compartida entre fabricante, operador de la infraestructura y organismo titular</b>, detalla "
 "mecanismos de verificación y generación de evidencias por dominios del Esquema Nacional de Seguridad, y añade un "
 "apartado de requisitos adicionales para sistemas que manejan información clasificada como Difusión Limitada. "
 "<b>Y una cautela que el propio documento pone:</b> la guía <b>no define la acreditación</b> de un sistema "
 "completo.",
 "<b>Porque por fin hay referencia nacional citable para desarrollo seguro</b>, y hasta ahora había que apoyarse en "
 "marcos de terceros. "
 "<b>Dónde encaja:</b> en las medidas de explotación y de desarrollo de software del Anexo II del Esquema Nacional "
 "de Seguridad, y en la exigencia de desarrollo seguro que un cliente de NIS2 o de DORA tiene que acreditar en su "
 "cadena de suministro. "
 "<b>Por qué pesa más que una guía cualquiera:</b> es doctrina del organismo que <b>luego audita</b>. "
 "<b>El uso comercial de la 441, que es el mejor:</b> el modelo de responsabilidad compartida escrito por el Centro "
 "Criptológico es exactamente el reparto que hay que trasladar al contrato con el integrador o con el proveedor de "
 "nube privada. "
 "<b>Y encaja con lo anterior:</b> junto al régimen de soberanía digital de los centros de datos, el par guía "
 "técnica más norma sancionadora empieza a dar la pareja que faltaba para una conversación completa. "
 "<b>Lo que no se puede hacer todavía:</b> citar el contenido literal de las guías, porque solo se ha leído la nota "
 "del propio organismo.",
 'La nota de las <a href="https://www.ccn.cni.es/es/actualidad-ccn/1420-nuevas-guias-sobre-codificacion-y-desarrollo-'
 'de-software-seguro" @L>cuatro guías de codificación y desarrollo seguro, 9 de diciembre de 2026</a>. '
 'Y la de la <a href="https://www.ccn.cni.es/es/actualidad-ccn/1422-nueva-guia-ccn-stic-sobre-las-medidas-tecnicas-'
 'aplicables-en-la-plataforma-vmware-cloud-para-el-manejo-de-informacion-oclasificada" @L>CCN-STIC 441, 11 de '
 'diciembre de 2026</a>.',
 "<b>Ruta nueva que resuelve seis ediciones de laguna, y conviene fijarla.</b> "
 "<b>Lo que fallaba:</b> el portal del equipo de respuesta lleva seis ediciones denegando el acceso automatizado a "
 "su canal de noticias, y eso ya es patrón y no incidencia. "
 "<b>Lo que funciona:</b> el <b>portal institucional del Centro Criptológico</b> sí se alcanza y publica tanto los "
 "avisos del equipo de respuesta como los anuncios de guías, con la fecha declarada en el cuerpo de cada nota. "
 "<b>Laguna que se estrecha pero no desaparece:</b> el repositorio de los documentos sigue en la parte privada, de "
 "modo que las guías <b>quedan confirmadas por la nota y no leídas en el documento</b>. Cuatro intentos al "
 "repositorio, denegados. "
 "<b>Y una laguna nueva que hay que declarar:</b> el registro de entidades certificadas del Esquema Nacional de "
 "Seguridad no se ha alcanzado en seis intentos, entre reto anti robot y rutas denegadas, de modo que <b>esta "
 "edición no trae total ni tendencia de certificaciones</b>."),

("es", "Cortes Generales · Corrección a la ficha del expediente", False,
 "Corrección de arrastre: el expediente <b>121/000088 no es la transposición de NIS2</b>, es la de entidades "
 "críticas, y <b>de NIS2 no hay ni ha habido nunca proyecto de ley</b> en esta legislatura",
 "<b>Lo que dice la ficha oficial, literalmente:</b> «Proyecto de Ley de protección y resiliencia de las entidades "
 "críticas», comisión competente Interior, competencia legislativa plena, presentado el 18 de marzo de 2026 y "
 "calificado el 24. "
 "<b>Su tramitación completa:</b> publicación del 24 al 27 de marzo, enmiendas del 27 de marzo al 6 de octubre, y "
 "<b>concluido y caducado desde el 6 de octubre de 2026</b>, con la caducidad publicada en el boletín de las Cortes "
 "de 4 de noviembre. "
 "<b>La fotografía del conjunto no se ha movido:</b> siguen siendo <b>115 proyectos de ley</b> en la XV "
 "Legislatura, el más reciente presentado el 23 de septiembre de 2026, y los visibles con resultado de caducado. "
 "<b>Por qué no puede haber ninguno nuevo:</b> desde el 6 de octubre de 2026, por la disolución de las Cámaras, "
 "ejerce funciones la Diputación Permanente, y <b>a 14 de diciembre no hay sesión convocada</b>. "
 "<b>El cuadro de plazos de enmiendas está congelado</b> con fecha de actualización del 2 de octubre de 2026 y no "
 "contiene ni una aparición de la palabra ciber.",
 "<b>Porque cambia qué se le puede enseñar a un cliente que pregunte por el texto español.</b> "
 "<b>En entidades críticas hay de dónde partir:</b> existe texto publicado, el informe de la ponencia de 27 de marzo "
 "de 2026, y un cliente puede leer qué le iba a caer. "
 "<b>En NIS2 no hay nada que reintroducir:</b> no existe borrador parlamentario, de modo que cualquier predicción "
 "sobre el contenido de la futura ley española de NIS2 <b>es especulación, no lectura de un texto</b>. "
 "<b>Y la consecuencia de calendario:</b> nada se moverá antes del 23 de diciembre, y después hará falta que el "
 "Gobierno vuelva a presentar el proyecto desde cero. "
 "<b>Lo que sí sigue siendo cierto:</b> la obligación de NIS2 y de entidades críticas <b>no depende de la "
 "transposición española</b>, porque llega por contrato desde matrices y clientes de los veinticinco Estados que sí "
 "la tienen notificada.",
 'La ficha oficial del expediente en el <a href="https://www.congreso.es/es/proyectos-de-ley" @L>listado de '
 'proyectos de ley de la XV Legislatura</a>, y el estado de la '
 '<a href="https://www.congreso.es/es/sesiones-de-la-diputacion-permanente" @L>Diputación Permanente</a>.',
 "<b>La trampa de legislatura sigue viva y conviene repetirla, porque produce un falso negativo perfecto.</b> "
 "<b>La legislatura en curso es la XV</b>, y el valor de formulario del propio Congreso es 15. "
 "<b>Qué pasa si se pide la XVI:</b> devuelve <b>la cáscara de la página sin datos y con código de respuesta "
 "correcto</b>, de modo que parece que el expediente no existe. "
 "<b>Y dos lagunas declaradas de esta ventana:</b> el boletín de las Cortes devuelve denegación en dos intentos "
 "directos y también su versión en documento, de modo que la referencia a la caducidad <b>consta en la ficha de la "
 "iniciativa pero el boletín no se ha abierto</b>; y el Senado devuelve denegación en un intento, de modo que "
 "<b>nada se puede afirmar sobre su actividad en la ventana</b>."),
]

ITEMS += [

("es", "MAGERIT v4 · Análisis de riesgos · Metodología", True,
 "<b>MAGERIT v4 existe, sustituye a una versión de 2012 y casi nadie se ha enterado:</b> la edición electrónica "
 "declara <b>junio de 2026</b>, el fichero accesible se subió el <b>4 de diciembre</b> y la prensa sectorial lo "
 "descubrió el <b>10</b>",
 "<b>Qué es:</b> la <b>versión 4.0</b> de la metodología de análisis y gestión de riesgos de los sistemas de "
 "información, <b>92 páginas</b>, elaborada y coordinada por la <b>Agencia Estatal de Administración Digital</b> y "
 "editada por el Ministerio para la Transformación Digital y de la Función Pública, con NIPO 230-26-008-4 y también "
 "en inglés. "
 "<b>A qué sustituye:</b> a la versión 3 de <b>octubre de 2012</b>. Son <b>catorce años</b>, y la v3 es anterior al "
 "Esquema Nacional de Seguridad vigente, a NIS2, a DORA, al Reglamento de Ciberresiliencia y al Reglamento de IA. "
 "<b>Cambio de forma:</b> pasa de <b>tres libros a un solo documento con anexos</b>, con los criterios de "
 "valoración, la declaración de aplicabilidad, los grafos de ataque y los consejos prácticos como anexos A a D. "
 "<b>Cambio de fondo, y es el que importa:</b> la <b>vulnerabilidad pasa a ser elemento central</b> del análisis, "
 "con factores de riesgo, escenarios de riesgo e indicadores separados de <b>riesgo inherente y riesgo "
 "residual</b>. "
 "<b>Tres productos de salida:</b> el Análisis del Riesgo, el <b>Plan de Tratamiento del Riesgo</b> y la "
 "<b>Declaración de Aplicabilidad</b>. "
 "<b>Y cinco tareas operativas, T0 a T4</b>, que explican paso a paso cómo identificar vulnerabilidades relevantes, "
 "elaborar escenarios, valorar el riesgo inherente y el residual y seleccionar medidas proporcionadas. "
 "<b>Ámbitos nuevos que la v3 no tenía:</b> sistemas de <b>inteligencia artificial</b>, <b>criptografía "
 "postcuántica</b> y <b>vulnerabilidades de la cadena de suministro</b> con dependencias de terceros. "
 "<b>Licencia:</b> Creative Commons de reconocimiento, no comercial y compartir igual.",
 "<b>Porque es la metodología que el Esquema Nacional de Seguridad da por supuesta</b> cuando exige análisis de "
 "riesgos, y llevaba catorce años congelada. "
 "<b>Lo que cambia en un proyecto de adecuación:</b> que la <b>Declaración de Aplicabilidad deja de ser una pieza "
 "prestada de la norma 27001</b> y pasa a ser un producto propio de la metodología, lo que alinea por fin los dos "
 "mundos en los que trabaja un cliente del sector público. "
 "<b>Lo que cambia en la conversación comercial:</b> que un análisis de riesgos hecho con la v3 ya no cubre lo que "
 "un cliente tiene encima, porque <b>la v3 no habla de IA, ni de poscuántica, ni de cadena de suministro</b>, que "
 "son exactamente los tres frentes del año. "
 "<b>La tarea concreta de enero:</b> revisar si los análisis de riesgos entregados en 2026 siguen la v3 y decidir "
 "si se rehacen, porque la diferencia no es cosmética: el modelo de vulnerabilidades y escenarios <b>no es el "
 "mismo</b>. "
 "<b>Y la pregunta que va a hacer todo cliente, que hay que saber responder con honestidad:</b> si la herramienta "
 "del Centro Criptológico que implementa MAGERIT ya soporta la versión 4. <b>No está verificado y no se afirma.</b>",
 'La ficha oficial en el <a href="https://administracionelectronica.gob.es/pae_Home/pae_Documentacion/'
 'pae_Metodolog/pae_Magerit.html" @L>Portal de Administración Electrónica</a>, y el documento completo, '
 '<a href="https://administracionelectronica.gob.es/content/dam/pae/pae-home/documentos/documentacion/'
 'metodologias-y-guias/mageritv4/20260706_MAGERIT_v4_ES_03r_acc_corregido.pdf" @L>MAGERIT versión 4.0, 92 páginas, '
 'NIPO 230-26-008-4</a>. '
 'Para comparar, la <a href="https://administracionelectronica.gob.es/content/dam/pae/pae-home/documentos/'
 'documentacion/metodologias-y-guias/mageritv3/2012_Magerit_v3_libro1_metodo_es_NIPO_630-12-171-8.pdf" @L>versión 3, '
 'libro I, de octubre de 2012</a>.',
 "<b>Cuatro fechas distintas para el mismo documento, y es la mejor trampa de datación del trimestre.</b> "
 "<b>Una:</b> el cuerpo del documento declara <b>edición electrónica de junio de 2026</b>. "
 "<b>Dos:</b> los metadatos del fichero dan creación el <b>7 de julio de 2026</b>, que es además la fecha que lleva "
 "el nombre del fichero. "
 "<b>Tres:</b> esos mismos metadatos dan última modificación el <b>19 de octubre de 2026</b>. "
 "<b>Cuatro:</b> la cabecera del servidor dice que el fichero se subió el <b>4 de diciembre de 2026</b>, y el "
 "nombre lleva el sufijo de corregido, de modo que lo del 4 de diciembre es <b>una reposición accesible del mismo "
 "documento</b>. "
 "<b>Y cinco, si se cuenta a la prensa:</b> la cobertura sectorial es del <b>10 de diciembre</b>. "
 "<b>Cuál vale:</b> la del cuerpo, junio de 2026, según la regla de este boletín. "
 "<b>Por tanto, y hay que decirlo así:</b> esto <b>no es una novedad de la ventana</b>, es un hallazgo tardío de un "
 "documento de junio, y entra porque el boletín no lo había recogido y porque la reposición del fichero y la "
 "cobertura caen a cuatro días y dentro de la ventana. "
 "<b>Una errata en el propio documento oficial, de paso:</b> el campo de título y los metadatos dicen «Metodología "
 "de Análisis y Gestión <b>del</b> Riesgos», mientras la portada dice «de Riesgos». "
 "<b>Y una laguna declarada:</b> la ficha del portal <b>no publica fecha</b>, de modo que no se puede saber cuándo "
 "se enlazó por primera vez. El archivo histórico de internet está bloqueado en este entorno y no se ha podido "
 "datar de forma independiente."),
]

ITEMS += [

("eu", "Transposición · Entidades críticas · Suecia notifica", True,
 "Suecia notifica <b>seis medidas de entidades críticas el 9 de diciembre</b> y España se queda sola con Bulgaria, "
 "pero lo hace <b>con su propio asunto ante el Tribunal de Justicia todavía abierto</b>",
 "<b>Las seis medidas, todas del mismo día:</b> tres leyes y tres reglamentos, con sus referencias en el boletín "
 "oficial sueco, notificadas a la Comisión el <b>9 de diciembre de 2026</b>. "
 "<b>Cuándo se aprobó la ley:</b> el 25 de noviembre, por aclamación, de modo que entre aprobar y notificar han "
 "pasado dos semanas. "
 "<b>El recuento queda así:</b> <b>227 medidas de entidades críticas de 25 Estados</b>, con <b>Bulgaria y España</b> "
 "como únicos ausentes. "
 "<b>En NIS2 no se ha movido nada:</b> 305 medidas de 25 Estados, con España e Irlanda ausentes y cero "
 "notificaciones nuevas en la ventana. "
 "<b>Y el dato que impide la lectura fácil:</b> Suecia notifica con el asunto C-529/26 abierto, igual que hicieron "
 "Francia con el C-481/26 y Países Bajos con el C-509/26 en julio de 2026, y <b>los dos siguen sin archivo "
 "visible</b> en el Diario Oficial.",
 "<b>Porque es la frase que un cliente va a oír mal contada y conviene tenerla exacta.</b> "
 "<b>Lo que se puede decir desde esta semana:</b> que España es, en entidades críticas, <b>uno de los dos únicos "
 "Estados</b> sin medidas notificadas. "
 "<b>Lo que no se puede decir:</b> que esté sola, porque Bulgaria sigue ahí, ni que notificar sea inútil. "
 "<b>El contraargumento doble, y sirve en las dos direcciones:</b> a quien diga que notificar ya no sirve de nada se "
 "le responde que es lo único que detiene el tanto alzado; a quien diga que notificando mañana el asunto se cae "
 "mañana se le responde que hay tres Estados que notificaron y siguen demandados. "
 "<b>Y lo que no cambia para el cliente:</b> la obligación material le llega igual por contrato desde las matrices y "
 "los clientes de los Estados que sí han transpuesto, con independencia de lo que haga el legislador español.",
 'El registro de medidas nacionales de ejecución se consulta en el '
 '<a href="https://publications.europa.eu/webapi/rdf/sparql" @L>punto de acceso de datos enlazados del repositorio '
 'europeo</a>, con el predicado de ejecución y la fecha de notificación tipada. '
 'El aviso del asunto sueco: '
 '<a href="https://publications.europa.eu/resource/celex/62026CN0529" @L>C-529/26, Comisión contra Suecia</a>.',
 "<b>Tres trampas de consulta, y la tercera es nueva y casi publica una oleada que no existe.</b> "
 "<b>Una, el predicado:</b> hay que usar el de ejecución, porque el de transposición <b>devuelve cero</b>. "
 "<b>Dos, el identificador tipado:</b> poner el CELEX como literal llano devuelve cero <b>también para la norma de "
 "control</b>; la forma que funciona es el filtro por contenido sobre la variable. "
 "<b>Tres, y es el hallazgo de la semana:</b> un máximo agregado sobre la fecha de notificación combinado con una "
 "cláusula opcional devuelve <b>falsos positivos masivos</b>, y llegó a dar el 9 de diciembre como última "
 "notificación de una docena de Estados en las tres directivas a la vez. "
 "<b>Cómo se detectó:</b> cruzando dos consultas y comprobando un Estado concreto, que devolvió sus dos fechas "
 "reales de 2024. "
 "<b>La forma fiable:</b> filtro explícito sobre la fecha tipada, nunca el agregado con cláusula opcional. "
 "<b>Y una laguna de alcance que hay que declarar:</b> las designaciones nacionales de entidades críticas y las "
 "estrategias nacionales <b>no pasan por el Diario Oficial</b> y exigirían veintisiete diarios oficiales, de modo "
 "que no se barren y <b>no se afirma ningún cero sobre ellas</b>."),

("eu", "Reglamento de Ciberresiliencia · Artículo 35.2 · Hito vencido", True,
 "El hito que obligaba a los Estados a tener un número suficiente de organismos notificados <b>venció el 11 de "
 "diciembre con cero organismos acreditados</b>, y la Comisión publicó ese mismo día unas preguntas frecuentes que "
 "responden que la ausencia de organismo <b>no crea ninguna exención</b>",
 "<b>Qué venció:</b> el artículo 35.2 del Reglamento (UE) 2024/2847 fijaba el 11 de diciembre de 2026 como la fecha "
 "en que los Estados <b>se esforzarán por garantizar</b> que haya organismos notificados suficientes en la Unión. "
 "<b>Qué hay:</b> cero. La página de evaluación de la conformidad del propio Reglamento <b>se actualizó el 11 de "
 "diciembre</b> y en esa versión sigue diciendo, en futuro, que el censo listará los organismos notificados del "
 "Reglamento <b>una vez estén disponibles</b>, y que el enlace al grupo de trabajo de esos organismos <b>estará "
 "disponible pronto</b>. "
 "<b>Y la novedad documental, publicada el mismo día del hito:</b> dieciocho páginas y veintiocho preguntas sobre el "
 "régimen de evaluación de la conformidad. "
 "<b>La pregunta 23 es la noticia:</b> qué debe hacer un fabricante si no hay organismo notificado disponible para "
 "la categoría, el procedimiento o el alcance técnico que necesita. "
 "<b>Y la respuesta cierra la salida:</b> la ausencia de organismo notificado con el alcance o la capacidad "
 "requeridos <b>no crea una exención de ese requisito</b>, y el Reglamento <b>no prevé una vuelta al control interno "
 "solo porque no haya capacidad</b> de organismos notificados. Lo único que le queda al fabricante es poner el "
 "problema en conocimiento de su autoridad notificante nacional y de la Comisión. "
 "<b>La pregunta 8 apunta a España:</b> cómo proceder si la autoridad notificante <b>todavía no está designada</b>, "
 "cuando el capítulo IV, incluido el artículo 36, se aplica desde el 11 de junio de 2026.",
 "<b>Porque convierte una fecha de calendario en una decisión de negocio para cualquier fabricante.</b> "
 "<b>Quién está obligado a tercera parte:</b> los productos críticos del anexo IV en todo caso, y los productos "
 "importantes cuando no se apliquen normas armonizadas. "
 "<b>Qué pasa si no hay organismo con el alcance necesario:</b> que a partir de la fecha de aplicación general el "
 "producto <b>no se puede poner legalmente en el mercado</b>, y la Comisión acaba de poner por escrito que no habrá "
 "pasarela. "
 "<b>La tarea concreta de esta semana:</b> reservar ya la ruta de conformidad, porque la escasez de capacidad no "
 "excusa y la cola la van a formar todos a la vez. "
 "<b>Un matiz operativo que la pregunta 9 confirma y que casi nadie tiene en cuenta:</b> la autoridad notificante "
 "<b>no está obligada a habilitar notificación para toda categoría de producto o módulo</b>, y es el organismo quien "
 "define el alcance que solicita. <b>Que exista un organismo notificado no garantiza que exista uno con el alcance "
 "que tu producto necesita.</b> "
 "<b>Y la corrección de la edición 015 sigue vigente:</b> para el anexo IV la autoevaluación está excluida, pero el "
 "organismo notificado <b>no es la única vía</b>, porque existe la certificación europea, hoy también inoperativa y "
 "pendiente de acto delegado.",
 'Las <a href="https://digital-strategy.ec.europa.eu/en/library/frequently-asked-questions-implementation-conformity-'
 'assessment-regime-under-cyber-resilience-act" @L>preguntas frecuentes sobre el régimen de evaluación de la '
 'conformidad del Reglamento de Ciberresiliencia, 11 de diciembre de 2026</a>, y la '
 '<a href="https://digital-strategy.ec.europa.eu/en/policies/cra-conformity-assessment" @L>página de evaluación de '
 'la conformidad</a>, actualizada el mismo día del hito.',
 "<b>El cero de organismos notificados va como inferencia sólida de fuente primaria, no como recuento directo, y hay "
 "que decirlo así.</b> "
 "<b>En qué se apoya:</b> en dos documentos de la propia Comisión fechados <b>el día exacto del vencimiento</b>, uno "
 "de los cuales sigue redactando el censo en futuro. "
 "<b>Por qué es más fuerte que la semana pasada:</b> entonces la inferencia se apoyaba en una página del 23 de "
 "noviembre; ahora, en una que la Comisión tocó el 11 de diciembre. "
 "<b>Laguna declarada, y es la de siempre:</b> el recuento directo en el censo europeo <b>no se ha podido hacer</b>. "
 "Cinco intentos: el punto de acceso de búsqueda exige una clave que no se tiene, los dos frontales sirven la "
 "cáscara de la aplicación, y el intento de leer el paquete de la aplicación pública <b>quedó bloqueado por la "
 "política de seguridad del entorno y no se eludió</b>. "
 "<b>Consecuencia honesta:</b> tampoco se ejecutó la prueba de control obligatoria, porque la interfaz rechaza toda "
 "llamada antes de evaluar la legislación. "
 "<b>Y la decisión que sigue sobre la mesa de David desde la edición 012:</b> autorizar el acceso al censo, o "
 "aceptar que este dato se publique siempre como inferencia. "
 "<b>Dato que sí queda fijado:</b> la página matriz del Reglamento <b>no se ha tocado tras el hito</b> y sigue con "
 "fecha de 23 de noviembre."),

("eu", "Francia · Comisión mixta paritaria · Acuerdo y votación", True,
 "Hubo acuerdo el <b>10 de diciembre</b>, se vota <b>hoy y mañana</b>, y el texto final <b>deja caer la ventanilla "
 "única de notificación</b>: avisar a la agencia nacional francesa <b>no cuenta</b> como avisar a la autoridad de "
 "protección de datos",
 "<b>Qué pasó:</b> la comisión mixta paritaria sobre el proyecto de resiliencia de las infraestructuras críticas y "
 "refuerzo de la ciberseguridad se reunió en la Asamblea Nacional el <b>jueves 10 de diciembre de 2026</b> y alcanzó "
 "acuerdo. "
 "<b>Calendario de votación:</b> Asamblea Nacional <b>hoy, 14 de diciembre</b>, y Senado <b>mañana, 15</b>. Con el "
 "procedimiento acelerado activado desde el origen, tras esas dos lecturas el texto queda adoptado definitivamente, "
 "a reserva del Consejo Constitucional. "
 "<b>Lo que cae, y es lo accionable:</b> verificado sobre el texto definitivo y no sobre la tabla comparativa, la "
 "expresión «ventanilla única» <b>aparece cero veces</b>. Lo que queda en el artículo 17 es una obligación de "
 "<b>información entre autoridades</b>, no de ventanilla. "
 "<b>Han desaparecido</b> tanto la cláusula de notificación reputada como la de plazos reputados satisfechos. "
 "<b>Lo que sobrevive de soberanía:</b> la estrategia nacional pasa a ser de ciberseguridad <b>y de soberanía "
 "digital</b>, con promoción del software libre y de los estándares abiertos, exigencias en la contratación pública, "
 "un fondo de apoyo a entidades locales, e informe bienal al Parlamento. "
 "<b>Y el artículo 14 queda en facultativo:</b> las entidades <b>podrán</b> tener en cuenta el riesgo ligado al "
 "origen de los productos cuando el fabricante esté controlada directa o indirectamente por una autoridad pública de "
 "un Estado no miembro. "
 "<b>Lo que cae por sobretransposición o por contravenir el Derecho de la Unión:</b> el almacenamiento soberano con "
 "criterio de nacionalidad, la extensión de la formación de los órganos de dirección a la soberanía digital, el "
 "análisis de riesgos obligatorio para elegir software de código no accesible, y la transparencia y auditabilidad "
 "con reexamen anual.",
 "<b>Porque hay que corregir manuales esta semana, antes de que la ley se promulgue.</b> "
 "<b>La consecuencia operativa exacta:</b> una filial francesa de un cliente sigue teniendo <b>dos notificaciones y "
 "dos relojes</b>. "
 "<b>El reloj de ciberseguridad:</b> 24 horas de alerta inicial, 72 horas de notificación intermedia con evaluación "
 "de gravedad e indicadores cuando los haya, informe final al mes o informe de avance si el incidente sigue abierto, "
 "y <b>24 horas en vez de 72</b> para los prestadores cualificados de servicios de confianza. "
 "<b>El reloj de protección de datos, en paralelo:</b> las 72 horas del artículo 33 del Reglamento General de "
 "Protección de Datos ante la autoridad francesa. "
 "<b>Cualquier manual que diera por buena la ventanilla única francesa hay que corregirlo.</b> "
 "<b>Y el régimen de entidades locales se ha endurecido:</b> la comisión mixta se quedó con la redacción de la "
 "Asamblea, de modo que <b>todas las comunidades de aglomeración son entidades esenciales sin condición de "
 "umbral</b>, frente al umbral de 30.000 habitantes que sí se mantiene para municipios. Entran además los centros de "
 "gestión de la función pública territorial y los servicios departamentales de bomberos.",
 'El <a href="https://www.senat.fr/rap/l26-266/l26-266.html" @L>informe de la comisión mixta paritaria, número 266 '
 '(2026-2027) del Senado y 3611 de la Asamblea, depositado el 10 de diciembre de 2026</a>, y el '
 '<a href="https://www.senat.fr/leg/pjl26-267.html" @L>texto definitivo, número 267</a>. '
 'El expediente completo, en el <a href="https://www.senat.fr/dossier-legislatif/pjl24-033.html" @L>Senado</a>.',
 "<b>Trampa de fecha detectada en una fuente nacional, y es el mismo cruce de marcadores de siempre.</b> "
 "<b>Qué rotula el expediente de la Asamblea:</b> la etapa de comisión mixta paritaria como «martes 24 de noviembre "
 "de 2026, acuerdo». "
 "<b>Qué es el 24 de noviembre en realidad:</b> la <b>convocatoria</b> de la comisión y el depósito en el Senado del "
 "texto modificado. "
 "<b>Cuál es la fecha del acuerdo:</b> el <b>10 de diciembre</b>, como declara el cuerpo del informe. "
 "<b>Y dos cosas más del expediente que conviene saber.</b> "
 "<b>El artículo 16 bis está suprimido</b>, el de acceso a comunicaciones cifradas, y un vicepresidente dejó "
 "constancia en acta de que los servicios del Primer Ministro advirtieron de que <b>el Gobierno podría no someter el "
 "texto a las cámaras si se restablecía</b>. El compromiso de salida es que el informe bienal incluya las medidas "
 "para proteger el cifrado. "
 "<b>Y el comité de seguimiento desapareció</b>, con buena parte de los parámetros remitidos a decreto en Consejo de "
 "Estado, algo que el mismo vicepresidente criticó en acta. "
 "<b>Laguna menor:</b> el orden del día del Senado devuelve denegación en un intento, de modo que la fecha del 15 se "
 "toma del expediente legislativo, que es fuente primaria equivalente y está actualizado a hoy."),

("eu", "Diario Oficial · Infracciones · Expedientes en curso", False,
 "Diciembre sale vacío: <b>104 actos publicados en la ventana y cero de ciberseguridad</b>, cero avisos judiciales, "
 "y <b>ningún paquete de infracción</b> en lo que va de mes",
 "<b>Barrido íntegro de las series L y C del 8 al 13 de diciembre:</b> 104 actos únicos, los 104 identificados, "
 "incluidos quince sin traducir al español que se resolvieron uno a uno y once correcciones de errores identificadas "
 "por su acto base. "
 "<b>Resultado:</b> cero actos sobre NIS2, entidades críticas, Reglamento de Ciberresiliencia, DORA, Reglamento de "
 "Ciberseguridad o la agencia europea. Los quince sin traducir son aditivos de piensos, contaminantes alimentarios, "
 "cuotas pesqueras y laboratorios de referencia. "
 "<b>Paquetes de infracción: ninguno en diciembre.</b> El último es el de <b>19 de noviembre de 2026</b>, y la "
 "cadencia verificada de 2026 son <b>siete paquetes</b>, el 30 de enero, el 11 de marzo, el 29 de abril, el 4 de "
 "junio, el 8 de julio, el 1 de octubre y el 19 de noviembre. "
 "<b>Dos actos que rozan el ámbito sin serlo, y conviene tenerlos fichados:</b> la recomendación del Consejo de 4 de "
 "diciembre sobre principios comunes en materia de espacios controlados de pruebas, publicada el 11; y el "
 "nombramiento de cuatro jueces del Tribunal de Justicia, de 9 de diciembre, que afecta a la capacidad del tribunal "
 "donde están los asuntos españoles.",
 "<b>Porque un cero con barrido detrás vale como resultado y ahorra una conversación.</b> "
 "<b>Qué significa para un cliente:</b> esta semana no hay nada nuevo que incorporar a un plan de adecuación por la "
 "vía del Diario Oficial. "
 "<b>Y el expediente español de DORA sigue sin escalar:</b> la carta de emplazamiento de 8 de julio de 2026 por el "
 "capítulo VII y el artículo 53 <b>sigue sin dictamen motivado</b>, y el paquete de noviembre, leído entero, no "
 "contiene ninguna mención de DORA. "
 "<b>Son algo más de cinco meses</b>, y la ventana natural de escalada es el paquete de diciembre o el de enero. "
 "<b>Contexto que impide cerrar el mes:</b> en 2025 sí hubo paquete de diciembre, el día 11, de modo que no haberlo "
 "a 14 de diciembre de 2026 <b>no cierra diciembre</b>. "
 "<b>Y la modificación de NIS2 no se ha movido:</b> fase en espera de decisión de comisión, último documento del 16 "
 "de noviembre, y plenaria indicativa en marzo de 2027.",
 'El <a href="https://oeil.secure.europarl.europa.eu/oeil/en/procedure-file?reference=2026%%2F0012(COD)" @L>'
 'expediente 2026/0012(COD) de modificación de NIS2 y alineación con el Reglamento de Ciberseguridad</a>. '
 'Y el <a href="https://ec.europa.eu/commission/presscorner/api/files/document/print/en/inf_26_2269/INF_26_2269_EN.pdf"'
 ' @L>paquete de infracción de 19 de noviembre de 2026, INF/26/2269</a>.',
 "<b>Tres avisos de método, dos de ellos correcciones a lo que este boletín tenía fichado.</b> "
 "<b>Uno, la lista de paquetes estaba incompleta:</b> teníamos seis y son <b>siete</b>; faltaba el del 19 de "
 "noviembre, que la edición 014 ya había recogido pero que no llegó a la ficha de método. "
 "<b>Dos, el formato de la consulta a la sala de prensa importa y produce falsos negativos:</b> la referencia va "
 "<b>con barras y con el parámetro de idioma</b>; con guiones bajos o sin idioma devuelve <b>cuerpo vacío, que es la "
 "misma señal que una referencia inexistente</b>. Un formato mal puesto se lee como ausencia. "
 "<b>Tres, la revisión del Reglamento de Ciberseguridad no es expediente propio:</b> va dentro del 2026/0012(COD). "
 "<b>Y dos lagunas declaradas:</b> el estado procedimental exacto del Omnibus Digital no se ha podido fijar en tres "
 "intentos, de modo que <b>no hay indicio de movimiento pero tampoco está comprobado</b>; y dieciséis de los "
 "veintiún avisos de asunto nuevo publicados <b>hoy mismo</b>, fuera ya de la ventana, no se han abierto uno a uno. "
 "<b>Los cinco que sí se abrieron son peticiones prejudiciales</b>, y es ahí donde aparecería un recurso de DORA o "
 "el cuarto de NIS2. Pendiente concreto para la próxima edición."),
]

ITEMS += [

("fin", "Banco Central Europeo · Supervisión · DORA", True,
 "El vicepresidente del Consejo de Supervisión dice que <b>casi la mitad de las entidades significativas ha "
 "progresado de forma insuficiente en DORA</b>, justo en dependencia de terceros y continuidad operativa, y que "
 "<b>alrededor del 40 por ciento de los incidentes graves notificados tienen origen en proveedores terceros</b>",
 "<b>Dos documentos y una semana:</b> un discurso del 9 de diciembre y una entrevista publicada el 10, realizada el "
 "2. Conviene citar las dos fechas de la entrevista. "
 "<b>La cifra dura de la entrevista:</b> casi la mitad de las entidades con progreso insuficiente en la implantación "
 "de DORA, <b>en particular en dependencia de proveedores terceros y en continuidad operativa</b>. "
 "<b>Y la segunda:</b> el riesgo operacional y de tecnologías de la información es la <b>segunda categoría más "
 "relevante</b> del proceso de revisión supervisora tras el riesgo de crédito, y <b>el número de medidas pendientes "
 "ha aumentado</b>. "
 "<b>Lo concreto del discurso, que es la hoja de ruta de 2027.</b> "
 "<b>Cartas a los consejeros delegados:</b> en julio de 2026 se pidieron planes de acción sobre amenazas habilitadas "
 "por IA, con entrega a <b>finales de octubre</b>, y se están analizando ahora <b>entidad por entidad y de forma "
 "horizontal</b>. "
 "<b>Terceros:</b> alrededor del 40 por ciento de los incidentes graves notificados bajo DORA tiene origen en "
 "proveedores terceros, y algunos afectan a varias entidades a la vez; cita nominalmente una interrupción de nube en "
 "octubre y una caída de otro hiperescalador en noviembre. "
 "<b>Criptografía:</b> introduce la <b>agilidad criptográfica</b> como objetivo supervisor, no solo la migración "
 "poscuántica, y declara que <b>ya se ha empezado a interactuar con las entidades</b> para entender su grado de "
 "preparación. "
 "<b>Crédito:</b> en 2027 habrá inmersiones específicas e inspecciones in situ sobre <b>financiación de centros de "
 "datos</b>, con foco en exposiciones a hiperescaladores.",
 "<b>Porque es la primera cuantificación pública del incumplimiento de DORA en la banca significativa, y la pone en "
 "boca del vicepresidente del Consejo de Supervisión.</b> "
 "<b>Para qué sirve esa frase:</b> es citable literalmente ante un consejo para justificar el refuerzo de gestión de "
 "terceros y de continuidad, que son las dos áreas señaladas y las dos más caras de arreglar. "
 "<b>Lo que un director de seguridad de entidad significativa ya sabe:</b> que su plan de octubre está siendo "
 "comparado con el del resto del sector, que en el primer trimestre de 2027 se publicarán las debilidades comunes, y "
 "que la preparación poscuántica <b>ha pasado de recomendación a objeto de interacción supervisora activa</b>. "
 "<b>El dato del 40 por ciento es el argumento presupuestario</b> para gestión de riesgo de terceros, y viene del "
 "propio supervisor, no de un informe de mercado. "
 "<b>Y lo que se espera de las entidades, dicho por él:</b> presupuestos plurianuales creíbles con indicadores de "
 "seguimiento, estrategias de contingencia y de salida creíbles incluida la dependencia de subcontratistas, y "
 "hojas de ruta concretas de transición criptográfica.",
 'El <a href="https://www.bankingsupervision.europa.eu/press/speeches/date/2026/html/ssm.sp261209~f9285d8a10.en.html"'
 ' @L>discurso de 9 de diciembre de 2026</a> y la '
 '<a href="https://www.bankingsupervision.europa.eu/press/interviews/date/2026/html/ssm.in261209~4b3031feee.en.html"'
 ' @L>entrevista publicada el 10 de diciembre</a>. '
 'Las <a href="https://www.bankingsupervision.europa.eu/framework/supervisory-policy/html/'
 'ssm.supervisory_priorities202611.en.html" @L>prioridades supervisoras 2027-2029</a>, de 19 de noviembre de 2026.',
 "<b>Un aviso de datación y un cero con prueba de control, que es lo que distingue un barrido de una impresión.</b> "
 "<b>Las prioridades supervisoras 2027-2029 ya estaban publicadas:</b> son del <b>19 de noviembre</b>, anteriores a "
 "la ventana, y dentro del 8 al 13 de diciembre <b>no hay ninguna actualización</b> de prioridades ni del ciclo de "
 "revisión supervisora. Se citan como contexto del discurso, no como novedad. "
 "<b>El cero que sí tiene prueba detrás:</b> cero preguntas y respuestas de las autoridades europeas de supervisión, "
 "incluidas las de DORA, entre el 1 y el 13 de diciembre, con dos controles que devuelven once resultados en "
 "noviembre y once en octubre. <b>El filtro funciona y el cero es real.</b> "
 "<b>Y más ceros con la fuente respondiendo:</b> ninguna nota de prensa del mecanismo único de supervisión en la "
 "ventana, ninguna sanción nueva, ningún boletín de supervisión porque es trimestral y el último es del 11 de "
 "noviembre, y nada de la junta europea de riesgo sistémico. "
 "<b>Laguna declarada:</b> el sitio de la dirección general de seguros y fondos de pensiones <b>no se ha alcanzado "
 "en cinco intentos</b>, con conexión reiniciada y errores de pasarela. No reconfirmado en fuente primaria esta "
 "semana. Mitigación parcial: el boletín oficial de los cinco días hábiles se revisó íntegro y no contiene ninguna "
 "circular suya, de modo que <b>una norma habría salido, pero una nota publicada solo en su web no se puede "
 "descartar</b>."),

("fin", "DORA · Proveedores terceros críticos · 391 días", True,
 "La lista anual de proveedores terceros críticos de tecnologías de la información cumple <b>391 días sin "
 "actualizar</b>, con los mismos 19 proveedores designados, y la propia página de las autoridades europeas <b>cita "
 "mal su propio artículo</b>",
 "<b>Qué hay:</b> un único fichero de lista enlazado en la página de vigilancia, con <b>19 proveedores "
 "designados</b> y cero altas y cero bajas. "
 "<b>La fecha, y aquí hay que ser preciso porque el documento no la declara:</b> el cuerpo del fichero es una página "
 "con un párrafo y una lista alfabética, <b>sin fecha y sin número de referencia</b>. "
 "<b>Los dos únicos atributos datables del propio documento</b> son la cabecera de última modificación del servidor y "
 "los metadatos internos del fichero, los dos del <b>18 de noviembre de 2025</b>. "
 "<b>Y la triangulación independiente que cierra el asunto:</b> la nota de prensa de las autoridades europeas que "
 "publicó la lista <b>declara esa misma fecha en su cuerpo</b>. "
 "<b>Resultado:</b> <b>391 días</b> a 14 de diciembre de 2026, y 390 al cierre de la ventana. "
 "<b>Qué dice DORA:</b> que la lista se publique y se actualice <b>anualmente</b>, de modo que el ciclo anual está "
 "vencido de hecho.",
 "<b>Porque la lista es el disparador del régimen de vigilancia y de la tasa de vigilancia</b>, y si no se mueve, no "
 "se mueve el perímetro. "
 "<b>Qué significa para un director de seguridad:</b> que el registro de información y el mapa de dependencias se "
 "siguen calibrando contra una foto de noviembre de 2025, y que <b>cualquier proveedor que haya ganado peso "
 "sistémico durante 2026 sigue fuera de la vigilancia directa</b>. "
 "<b>Qué significa para cumplimiento:</b> que no hay designación nueva que obligue a revisar contratos del artículo "
 "30 este trimestre, lo que es una buena noticia de carga de trabajo y una mala de cobertura de riesgo. "
 "<b>Y el contraste con el apartado anterior es el titular del bloque:</b> el supervisor dice el 10 de diciembre que "
 "casi la mitad de la banca va corta justo en terceros, mientras <b>la lista que delimita ese riesgo lleva más de un "
 "año quieta</b>. "
 "<b>Nada nuevo en el nivel 2:</b> la tabla de requisitos de DORA del supervisor de valores no incorpora ningún acto "
 "nuevo, y la tasa fija de adhesión voluntaria sigue en 50.000 euros.",
 'La <a href="https://www.esma.europa.eu/sites/default/files/2025-11/List_of_designated_CTPPs.pdf" @L>lista de '
 'proveedores terceros críticos designados</a> y la '
 '<a href="https://www.esma.europa.eu/dora-oversight" @L>página de vigilancia de DORA</a>. '
 'La <a href="https://www.eba.europa.eu/publications-and-media/press-releases/european-supervisory-authorities-'
 'designate-critical-ict-third-party-providers-under-digital" @L>nota de designación de 18 de noviembre de 2025</a>, '
 'que es la que fija la fecha en su cuerpo.',
 "<b>Una corrección propia y un defecto de cita que está en la fuente oficial, no en el boletín.</b> "
 "<b>La corrección:</b> la edición pasada dio «unos 384 días», que equivale a anclar en el 25 de noviembre de 2025. "
 "<b>El ancla buena es el 18 de noviembre</b>, triangulada por tres vías, de modo que la cuenta iba <b>siete días "
 "corta</b>. "
 "<b>El defecto de cita, y es de las autoridades europeas:</b> la página de vigilancia atribuye al <b>artículo "
 "31(8)</b> el deber de publicar y actualizar anualmente la lista, mientras <b>el propio fichero de la lista invoca "
 "correctamente el 31(9)</b>. La fuente oficial se contradice consigo misma. "
 "<b>Cómo se cita:</b> el <b>31(9)</b> del documento, nunca el 31(8) de la página, porque el 31(8) es la lista de "
 "exclusiones de la designación y <b>dice lo contrario de lo que se quiere decir</b>. "
 "<b>Y hay un segundo defecto de cita fichado:</b> la página de DORA de la autoridad bancaria abre llamando al "
 "Reglamento «2023/2554» cuando el número correcto es <b>2022/2554</b>. "
 "<b>Laguna menor y honesta:</b> se sondearon diez rutas posibles por si existiera una versión más reciente no "
 "enlazada, y <b>ocho devolvieron limitación de peticiones</b>, de modo que el sondeo es inconcluyente. No invalida "
 "el hallazgo: la página oficial enlaza un solo fichero y es el de noviembre de 2025."),

("fin", "TIBER-ES · Pruebas basadas en amenazas · Estado de situación", False,
 "La guía española de pruebas de penetración basadas en amenazas sigue declarando <b>enero de 2022</b> en su "
 "portada y describiendo las pruebas como <b>voluntarias</b>, y en todo el sitio del Banco de España <b>no hay una "
 "sola ruta ni fichero con DORA o con pruebas de penetración dirigidas</b>",
 "<b>Qué dice la página oficial del marco español:</b> que cualquier institución financiera o infraestructura de "
 "mercado que opere en España puede someterse a una prueba <b>de manera voluntaria</b>. "
 "<b>Qué no dice:</b> no menciona DORA, ni el artículo 26, ni el Reglamento Delegado (UE) 2025/1190, ni la "
 "designación obligatoria de entidades. "
 "<b>Qué declara la guía de implementación en vigor:</b> «Enero, 2022» en portada, y sus metadatos internos dan "
 "creación el 11 de enero de 2022. Es decir, <b>la guía operativa española es anterior a la aplicación de DORA</b>. "
 "<b>Cómo se ha comprobado el negativo, que es lo que le da valor:</b> búsqueda estructural sobre los mapas del "
 "sitio del Banco de España, el de páginas en español, el de inglés y el de ficheros, con <b>cero rutas y cero "
 "ficheros</b> que contengan DORA o pruebas dirigidas como segmento. "
 "<b>Aviso de método imprescindible:</b> la búsqueda textual ingenua devuelve decenas de <b>falsos positivos</b>, "
 "porque la cadena casa dentro de palabras como subgobernadora, acreditadoras y píldora. Con límite de segmento de "
 "ruta, cero. "
 "<b>Y no hay publicación alguna</b> de designación de entidades obligadas a estas pruebas.",
 "<b>Porque una entidad española designada no tiene hoy guía nacional actualizada a la que agarrarse.</b> "
 "<b>Con qué tiene que trabajar:</b> con el Reglamento Delegado 2025/1190 y con las guías del Banco Central Europeo "
 "directamente, mientras la guía española en vigor sigue describiendo un esquema voluntario de 2022. "
 "<b>La tarea concreta para cumplimiento:</b> recoger esa laguna documental <b>por escrito en el expediente de la "
 "prueba</b>, porque es la clase de desajuste que un supervisor pregunta y nadie tiene documentado. "
 "<b>Por qué importa ahora y no dentro de un año:</b> porque las prioridades supervisoras comprometen expresamente "
 "la continuación de la campaña de inspecciones sobre gestión de ciberseguridad <b>y pruebas de penetración basadas "
 "en amenazas conforme a los requisitos de DORA</b>. "
 "<b>Y la iniciativa poscuántica ibérica sigue sin grupo de trabajo:</b> el memorando con el Banco de Portugal es "
 "del 23 de octubre de 2026 y prevé constituir un grupo con la industria para sus fases segunda y tercera, pero "
 "<b>en la ventana no hay noticia de que se haya constituido</b>.",
 'La <a href="https://www.bde.es/wbe/es/entidades-profesionales/supervisadas/normativa-guias-recomendaciones/tiber-es/"'
 ' @L>página de TIBER-ES del Banco de España</a> y su '
 '<a href="https://www.bde.es/f/webbde/INF/MenuHorizontal/Servicios/TIBER-ES/Guia_implantacion_Tiber.pdf" @L>guía de '
 'implantación, enero de 2022</a>. '
 'El <a href="https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=OJ:L_202501190" @L>Reglamento Delegado (UE) '
 '2025/1190, de 13 de febrero de 2025</a>, normas técnicas de pruebas de penetración dirigidas.',
 "<b>Dos avisos de alcance, y el segundo es una errata en un documento oficial.</b> "
 "<b>El alcance de lo que se afirma:</b> la frase «no existe página de DORA o de pruebas dirigidas en el Banco de "
 "España» es <b>una conclusión de búsqueda estructural exhaustiva sobre los tres mapas oficiales del sitio</b>, que "
 "es lo más fuerte que se puede sostener sin un índice interno. No es un cero de buscador. "
 "<b>Cobertura por numeración, que es la prueba que más vale:</b> se recorrió la serie completa de notas "
 "informativas del Banco de España por numeración, que existe hasta la 116 del 3 de diciembre, con la 117 y la 118 "
 "devolviendo ausencia. <b>No hay ninguna nota informativa entre el 8 y el 13 de diciembre.</b> "
 "<b>Y la errata encontrada de paso:</b> una de esas notas, el comunicado de la Comisión Ejecutiva, declara en su "
 "cuerpo «Madrid, 27 de noviembre de <b>2027</b>». Es un error de año en el propio documento oficial. "
 "<b>Laguna de la ventana:</b> la serie L del Diario Oficial no se ha podido enumerar día a día, seis intentos, "
 "porque el frontal devuelve un reto de cortafuegos y la vista diaria ignora el parámetro de fecha. El número del 11 "
 "de diciembre sí se leyó entero y no contiene nada de DORA. <b>La conclusión de que no hay actos nuevos de nivel 2 "
 "es muy probable pero no está cerrada en el Diario Oficial.</b>"),

("fin", "EIOPA y supervisor de valores · IA de frontera y ciberseguro", False,
 "La autoridad europea de seguros dedica uno de los cuatro focos de su informe de estabilidad financiera a <b>los "
 "modelos de IA de frontera y el riesgo cíber</b>, y avisa de la <b>acumulación de siniestros de ciberseguro por "
 "proveedor común</b>",
 "<b>Qué se publica:</b> el informe de estabilidad financiera de diciembre, con fecha declarada de <b>9 de diciembre "
 "de 2026</b>. "
 "<b>Qué analiza el capítulo:</b> cómo los modelos de IA de frontera aumentan velocidad, escala y sofisticación de "
 "las amenazas, y a la vez ayudan a detectar y responder. "
 "<b>El punto que importa al sector asegurador:</b> la dependencia compartida de proveedores de software y "
 "tecnología <b>puede exponer a varias entidades a la misma interrupción y generar reclamaciones de ciberseguro "
 "simultáneas</b>. "
 "<b>Y qué examina además:</b> las implicaciones para las operaciones de las aseguradoras, para la <b>suscripción "
 "de ciberriesgo</b>, y si los marcos de gestión de riesgos actuales aguantan. "
 "<b>Del supervisor de valores, lo único de la ventana con plazo:</b> una convocatoria de aportaciones de <b>11 de "
 "diciembre</b> sobre la eficacia del requisito de cuenta activa, con el objetivo declarado de reducir la dependencia "
 "excesiva de contrapartidas centrales de terceros países.",
 "<b>Porque es la pieza de la semana para el lado asegurador, que suele quedarse fuera del briefing.</b> "
 "<b>El cruce que hay que entender:</b> el punto de acumulación de siniestros de ciberseguro por proveedor común es "
 "exactamente el riesgo que DORA mira desde el lado de la entidad y que la aseguradora mira desde el lado del "
 "balance. "
 "<b>Dicho en corto:</b> si tu cliente tiene póliza de ciberriesgo, <b>su propio proveedor crítico puede ser el que "
 "active el siniestro agregado de su asegurador</b>, y entonces la capacidad de la póliza deja de estar disponible "
 "justo cuando hace falta. "
 "<b>Lo que eso cambia en una renovación:</b> conviene preguntar por sublímites y por tratamiento de eventos "
 "sistémicos de proveedor, no solo por límite y franquicia. "
 "<b>Y sobre la convocatoria del supervisor de valores, una advertencia para no inflar:</b> <b>no es un asunto de "
 "DORA</b>, es concentración de compensación, aunque el vocabulario de concentración, sustituibilidad y dependencia "
 "de un proveedor no europeo sea idéntico y el lector lo vaya a cruzar.",
 'La nota del <a href="https://www.eiopa.europa.eu/european-insurers-are-well-positioned-face-future-challenges-'
 'market-and-liquidity-risks-cross-border-2026-12-09_en" @L>informe de estabilidad financiera de la autoridad '
 'europea de seguros, 9 de diciembre de 2026</a>. '
 'Y la <a href="https://www.esma.europa.eu/press-news/esma-news/esma-seeks-market-input-assess-effectiveness-active-'
 'account-requirement" @L>convocatoria de aportaciones sobre el requisito de cuenta activa, 11 de diciembre de '
 '2026</a>, con cierre el 12 de febrero de 2027.',
 "<b>Dos ceros españoles con la paginación agotada, que es la forma honesta de darlos.</b> "
 "<b>Otra información relevante:</b> barrida la ventana completa, <b>las ocho páginas</b>, confirmando página 8 de 8, "
 "con <b>78 registros únicos</b>, dos el 8 de diciembre, dieciocho el 9, cuarenta y tres el 10 y quince el 11. "
 "<b>Cero coincidencias</b> con el filtro de palabra sobre ciberseguridad, incidente, rescate, brecha, filtración, "
 "indisponibilidad, interrupción del servicio, acceso no autorizado y datos personales. "
 "<b>Información privilegiada:</b> una sola página, cuatro registros, todos del 10 de diciembre, <b>y ningún "
 "incidente de ciberseguridad de emisor español</b>. "
 "<b>Y el falso positivo recurrente queda confirmado otra vez:</b> la cadena «dora» casa dentro de «DISTRIBUIDORA», "
 "y esa compañía aparece en la ventana con una comunicación sobre refinanciación de deuda. <b>El límite de palabra "
 "la descarta correctamente.</b> "
 "<b>Laguna declarada:</b> el fichero del informe de estabilidad financiera no se ha descargado, porque la nota no "
 "expone enlace directo; la reseña del capítulo procede del cuerpo de la nota y no del informe. Un intento."),
]

ITEMS += [

("std", "ISO/IEC · Dos cambios de etapa y una corrección", True,
 "Frenazo de calendario con <b>solo dos cambios de etapa en toda la ventana</b>, y arranca el borrador de comité de "
 "la norma que dirá <b>cómo se hace y cómo se documenta un ejercicio de equipo rojo sobre sistemas de IA</b>",
 "<b>El contraste, para que se vea que no es un fallo de búsqueda:</b> la semana del 1 al 5 de diciembre tuvo "
 "diecinueve cambios de etapa; del 8 al 13 hubo <b>dos</b>, los dos el viernes 11, y se han comprobado las "
 "<b>677 fichas</b> de los dos subcomités, una a una. "
 "<b>El cambio que importa:</b> la especificación técnica 42119-7, séptima parte de pruebas y evaluación de IA, "
 "dedicada a <b>equipo rojo</b>, registrada como borrador de comité el <b>11 de diciembre</b> y con la consulta "
 "iniciada el 14. "
 "<b>Qué va a cubrir, según su resumen oficial:</b> definiciones y terminología, identificación de riesgos, "
 "objetivos y vectores de ataque, metodologías de planificación y ejecución, <b>documentación y reporte de "
 "hallazgos</b>, e integración del ejercicio en el ciclo de vida del sistema de IA. "
 "<b>El otro cambio:</b> cierre de votación de la quinta parte de la 9798, sobre mecanismos de autenticación de "
 "entidad con técnicas de conocimiento cero. Relevancia baja para gobierno, alta para quien diseñe identidad "
 "digital. "
 "<b>Lo que NO se ha movido, comprobado ficha a ficha:</b> la 42001 y la 42006 siguen publicadas sin cambio, la guía "
 "de implantación de la 42001 sigue en etapa preparatoria, y la norma que dará formato a la <b>notificación de "
 "incidentes de IA sigue atascada</b> en cierre de comentarios sin avanzar.",
 "<b>Porque es la primera pieza normativa internacional que va a decir cómo se hace y cómo se documenta un "
 "ejercicio de equipo rojo de IA.</b> "
 "<b>A quién le sirve directamente:</b> a quien tenga que evidenciar el artículo 55 del Reglamento de IA, la "
 "evaluación adversarial de modelos de uso general con riesgo sistémico, y a quien esté montando controles bajo la "
 "norma de sistemas de gestión de IA. "
 "<b>Qué señala el calendario:</b> que el subcomité está cerrando la familia de pruebas de IA por partes, porque la "
 "parte 3 de verificación y validación ya se publicó el 2 de diciembre. "
 "<b>Qué no se puede hacer todavía:</b> dar fecha de cierre de comentarios. <b>El campo está vacío en la ficha</b>, "
 "y aunque el calendario habitual de un borrador de comité sean de ocho a doce semanas, <b>eso no está declarado y "
 "no se inventa</b>. "
 "<b>Y la guía de aplicación de la 27001 sigue en voto de doce semanas</b> desde el 2 de diciembre, con la fecha de "
 "cierre tampoco publicada en su ficha.",
 'La ficha de la <a href="https://committee.iso.org/standard/91240.html" @L>ISO/IEC CD TS 42119-7, equipo rojo sobre '
 'sistemas de IA</a>, y la de la '
 '<a href="https://committee.iso.org/standard/89516.html" @L>ISO/IEC DIS 9798-5</a>. '
 'La <a href="https://committee.iso.org/standard/85919.html" @L>ISO/IEC DIS 27003</a>, en voto desde el 2 de '
 'diciembre.',
 "<b>Corrección a un aviso que este boletín venía arrastrando desde la edición 010, y ahora se cierra al revés.</b> "
 "<b>Qué decíamos:</b> que la 27028 <b>no está publicada</b> y que está en etapa 60.00 desde el 20 de octubre de "
 "2026, con la instrucción de corregir a quien dijera lo contrario. "
 "<b>Qué dice hoy la ficha oficial:</b> <b>ISO/IEC 27028:2026</b>, orientación sobre el uso de los atributos de "
 "control de seguridad de la información, estado publicado, etapa 60.60. "
 "<b>Las fechas del ciclo de vida:</b> 60.00 el 20 de octubre y <b>60.60 el 11 de noviembre de 2026</b>. "
 "<b>Por qué importa el matiz:</b> deja de ser borrador en cola de publicación y pasa a ser <b>norma citable en una "
 "Declaración de Aplicabilidad</b> y en el diseño de taxonomías de control. "
 "<b>Y el aviso de método se invierte:</b> ya no hay que corregir a quien diga que está publicada, hay que corregir a "
 "quien siga diciendo que no lo está. "
 "<b>Ruta que funciona y conviene fijar:</b> el espejo de comités sirve el catálogo <b>con cabeceras de "
 "navegador</b>; sin ellas devuelve error, y el sitio principal deniega todo acceso automatizado. "
 "<b>Y la trampa de las fichas muy vendidas sigue sin reproducirse:</b> el enlace corto sirve hoy la ficha correcta. "
 "Se mantiene el aviso, pero marcado como no reproducible."),

("std", "NIST · Tres publicaciones y dos plazos vivos", False,
 "Se publica la versión final del <b>Marco de Privacidad 1.1</b>, arrancan los borradores de <b>superposiciones de "
 "control para sistemas de inteligencia avanzada</b> con comentarios hasta el 12 de febrero, y la revisión de los "
 "modos de cifrado por bloques <b>limita la aprobación del modo ECB</b>",
 "<b>8 de diciembre, versión final:</b> el Marco de Privacidad 1.1, con el día exacto confirmado en el historial del "
 "documento y no solo en el campo de mes, que para esta serie da únicamente el mes. "
 "<b>Qué trae:</b> alineación con el marco de ciberseguridad 2.0, un apéndice de prácticas de gestión de riesgo de "
 "privacidad, otro de definición de niveles, una guía de uso y una hoja de ruta. "
 "<b>11 de diciembre, dos borradores públicos iniciales:</b> el IR 8605 establece la metodología, con definición de "
 "alcance, evaluación nocional de riesgo, correspondencia de riesgo a control, adaptación y mantenimiento continuo; "
 "y el IR 8605A propone un conjunto inicial de controles del catálogo SP 800-53 <b>para sistemas predictivos</b>, "
 "con volúmenes futuros anunciados para generativos y agénticos. "
 "<b>9 de diciembre, borrador de la revisión 1 de la SP 800-38A:</b> <b>la aprobación del modo ECB queda limitada</b> "
 "a los casos que otras normas o guías del instituto permitan expresamente, se incorpora al cuerpo el apéndice de "
 "las tres variantes de robo de texto cifrado, se aclaran los requisitos de vectores de inicialización y bloques de "
 "contador, y se añade guía sobre la importancia de la autenticación.",
 "<b>Porque dos de las tres abren plazo y una cambia política criptográfica con consecuencias prácticas.</b> "
 "<b>El Marco de Privacidad 1.1, para qué sirve:</b> para quien ya tenga montado el marco de ciberseguridad 2.0, es "
 "la vía de menor fricción para construir el programa de privacidad con <b>la misma gramática de funciones, "
 "categorías y perfiles</b>, y para cruzarlo con el Reglamento General de Protección de Datos sin inventar un marco "
 "propio. Sirve además como referencia informativa en una 27701. "
 "<b>Las superposiciones de control, para qué sirven:</b> son lo más cercano que hay hoy a un <b>catálogo de "
 "controles accionable</b> para IA avanzada, con parámetros ajustados, explicación de qué riesgo cubre cada control "
 "y guía de aplicación por etapa del ciclo de vida, pensado para repartir responsabilidad a lo largo de la cadena de "
 "suministro. "
 "<b>La restricción del modo ECB, para qué sirve:</b> da munición para marcarlo como <b>no conforme salvo excepción "
 "justificada</b> en un inventario criptográfico, y toca a validaciones, a proveedores y a cualquier auditoría que "
 "mida criptografía contra estas referencias. "
 "<b>Y encaja con lo que pide el supervisor bancario</b>, que esta misma semana ha puesto la agilidad criptográfica "
 "como objetivo supervisor.",
 'El <a href="https://csrc.nist.gov/pubs/cswp/40/nist-privacy-framework-11/final" @L>Marco de Privacidad 1.1, CSWP '
 '40, final, 8 de diciembre de 2026</a>. '
 'Los borradores <a href="https://csrc.nist.gov/pubs/ir/8605/ipd" @L>IR 8605</a> e '
 '<a href="https://csrc.nist.gov/pubs/ir/8605/a/ipd" @L>IR 8605A</a>, con comentarios hasta el 12 de febrero de '
 '2027. '
 'Y la <a href="https://csrc.nist.gov/pubs/sp/800/38/a/r1/ipd" @L>revisión 1 de la SP 800-38A</a>, con comentarios '
 'hasta el 29 de enero de 2027.',
 "<b>Un aviso de terminología que, si se pasa por alto, hace citar mal el documento entero.</b> "
 "<b>Qué escribe el instituto:</b> «SI systems» y «Control Overlays for SI Systems». "
 "<b>Qué significa SI:</b> la propia sección de novedades del instituto lo aclara: es <b>superinteligencia</b>. "
 "<b>Lo que NO es:</b> una errata por IA. <b>No se traduce como sistemas de IA sin matizar</b>, porque cambia el "
 "alcance del documento. "
 "<b>Y una fecha localizada que cierra un pendiente:</b> el segundo borrador del perfil para fabricación de "
 "semiconductores declara comentarios hasta el <b>4 de marzo de 2027</b>, de modo que es plazo abierto pero "
 "<b>lejano</b>, no vivo. Su publicación fue el 2 de diciembre, no en esta ventana, y del webinario del 10 de "
 "diciembre <b>no se publicó material nuevo</b> en la ventana. "
 "<b>Cobertura del barrido, para que el cero valga:</b> revisadas las cien entradas más recientes de borradores y "
 "las veinticinco de publicaciones finales, ordenadas por fecha descendente. "
 "<b>Y un recordatorio de redacción que sigue vigente:</b> las dos organizaciones internacionales de acreditación "
 "cesaron el 1 de enero de 2026 y son ahora una sola, cuyo sitio <b>todavía no está en servicio</b> y sirve una "
 "página de próximo lanzamiento. Sus documentos siguen válidos por dos resoluciones de 2025. <b>No se escribe "
 "«documentos obligatorios» con el nombre antiguo.</b>"),

("std", "CEN-CENELEC · Seguridad de máquinas · El puente que faltaba", False,
 "Se publica la <b>EN 50742:2026</b>, protección frente a corrupción en seguridad de máquinas, y es <b>el puente "
 "concreto entre la ciberseguridad industrial y el marcado CE</b>",
 "<b>Qué es y cuándo:</b> norma publicada el <b>11 de diciembre de 2026</b>, desarrollada por el comité técnico "
 "correspondiente, que cubre hardware, software, datos e interfaces relevantes para la seguridad <b>a lo largo de "
 "todo el ciclo de vida de la máquina</b>, desde el desarrollo hasta el desmantelamiento. "
 "<b>Lo que dice el propio texto y es la clave:</b> que <b>se citará en el Diario Oficial como norma armonizada que "
 "da presunción de conformidad</b> con los requisitos esenciales del Reglamento de Máquinas (UE) 2023/1230, anexo "
 "III, apartados 1.1.9 y 1.2.1 letras a) y f). "
 "<b>Y la segunda publicación de la ventana, de gobernanza:</b> el 8 de diciembre los socios de la red europea de "
 "infraestructura de calidad firman un memorando de entendimiento revisado, que reúne normalización, acreditación, "
 "metrología, vigilancia de mercado y evaluación de la conformidad.",
 "<b>Porque traduce ciberseguridad industrial a una obligación que un fabricante ya entiende: el marcado CE.</b> "
 "<b>A quién le aplica:</b> a cualquier cliente industrial o de tecnología de operación que fabrique o integre "
 "maquinaria conectada, es decir robots industriales, líneas automatizadas, máquinas herramienta, mantenimiento "
 "remoto y actualizaciones de software. "
 "<b>Qué resuelve:</b> es la vía de conformidad para la parte de ciberseguridad <b>con impacto en seguridad "
 "física</b>, que es el hueco que quedaba entre las normas de seguridad industrial y las de ciberseguridad. "
 "<b>Dicho de otro modo:</b> es el enlace entre el mundo de la norma de ciberseguridad industrial y el expediente "
 "técnico del marcado CE, y eso convierte una recomendación en un requisito de puesta en el mercado. "
 "<b>El reloj que manda no es el de la norma:</b> es el del Reglamento de Máquinas. "
 "<b>Y el memorando de la red de calidad, por qué fijarse:</b> anticipa cómo se va a coordinar la cadena de norma, "
 "acreditación, certificación y vigilancia de mercado para los reglamentos nuevos, que es exactamente el cuello de "
 "botella que esta semana ha dejado al descubierto el hito de organismos notificados. <b>No cambia ningún requisito "
 "hoy.</b>",
 'La nota de la <a href="https://www.cencenelec.eu/news-events/news/2026/en-in-the-spotlight/2026-12-11-en-50742-2026/"'
 ' @L>EN 50742:2026, 11 de diciembre de 2026</a>, y la del '
 '<a href="https://www.cencenelec.eu/news-events/news/2026/press-releases/2026-12-08-eqin-cen-clc-mou/" @L>memorando '
 'de la red europea de infraestructura de calidad, 8 de diciembre de 2026</a>.',
 "<b>Comprobado y sin novedad en el comité de normas armonizadas del Reglamento de IA, y el cero tiene método "
 "detrás.</b> "
 "<b>Cómo se ha comprobado:</b> por la interfaz de contenidos del propio sitio del comité, no por el listado visual. "
 "<b>Resultado:</b> la última entrada es del <b>24 de noviembre de 2026</b>, y en la ventana no hay borradores "
 "nuevos, ni consultas abiertas, ni actualización del calendario de entrega de normas armonizadas. "
 "<b>Contexto verificado fuera de ventana, por si hay que citarlo:</b> la <b>EN 18286</b> es la primera norma "
 "armonizada del Reglamento de IA, y la Comisión confirma su cita en el Diario Oficial con fecha de biblioteca del "
 "19 de octubre de 2026."),
]

ITEMS += [

("ai", "Autoridad francesa · Requerimiento a su propia hacienda", True,
 "La autoridad francesa de protección de datos publica el requerimiento a la <b>administración tributaria "
 "francesa</b> con <b>los seis fallos encadenados del ataque</b>, y es el mejor material de concienciación y de "
 "justificación presupuestaria del trimestre",
 "<b>Qué es, y qué no es:</b> es un requerimiento formal de puesta en conformidad tras una intrusión. <b>No es una "
 "multa y no lleva importe.</b> Que no se confunda. "
 "<b>Las fechas, y la que cuenta no es la de prensa:</b> la decisión <b>MED-2026-199 es de 26 de noviembre de "
 "2026</b>; la deliberación <b>MEDP-2026-001, de 3 de diciembre</b>, es la que decide hacerlo público; y la "
 "publicación es del <b>10 de diciembre</b>. "
 "<b>Los seis fallos, todos declarados por la autoridad.</b> "
 "<b>Uno:</b> los agentes podían acceder a aplicaciones del ministerio desde <b>ordenadores personales</b>, y el "
 "atacante instaló programa espía en esos equipos. "
 "<b>Dos:</b> el espía capturó identificadores y contraseñas profesionales, y el atacante tomó el control de varias "
 "cuentas. "
 "<b>Tres:</b> el acceso remoto a dos portales carecía de protección adecuada <b>por ausencia de autenticación "
 "multifactor</b>. "
 "<b>Cuatro:</b> algunos agentes veían datos a los que no debían acceder, y el atacante llegó a ellos por las "
 "cuentas comprometidas. "
 "<b>Cinco:</b> la aplicación de contactos electrónicos <b>no separaba los servicios locales</b>, lo que permitió "
 "alcanzar datos a escala nacional. "
 "<b>Seis:</b> algunas consultas no quedaban trazadas y <b>ninguna alerta señaló actividad anómala</b>, de modo que "
 "el ataque pasó inadvertido. "
 "<b>Lo que la fuente no menciona:</b> phishing, vulnerabilidad sin parche y participación de terceros.",
 "<b>Porque es público, está escrito por un regulador y la cadena es exactamente la que todos tememos.</b> "
 "<b>Cuántos de los seis son controles básicos:</b> cinco. Equipo personal sin control, robo de credenciales, acceso "
 "remoto sin segundo factor, permisos de más y red plana son cosas que <b>cualquier auditoría de la norma 27001 o "
 "del Esquema Nacional de Seguridad mide</b>. "
 "<b>A qué cliente se le enseña primero:</b> al que tenga teletrabajo desde equipo propio o dispositivo personal "
 "tolerado, porque ese es el primer eslabón de la cadena y aquí está documentado por una autoridad. "
 "<b>Y fija doctrina que conviene conocer:</b> la autoridad ata el incumplimiento no solo al deber de seguridad del "
 "Reglamento General de Protección de Datos, sino <b>también a la política estatal francesa de seguridad de los "
 "sistemas de información</b>. Es decir, una norma interna de la administración se convierte en criterio de la "
 "autoridad de control. "
 "<b>Qué viene después:</b> seis meses para la puesta en conformidad y <b>verificación anunciada</b> al vencer el "
 "plazo, lo que lo distingue de un comunicado sin consecuencias.",
 'El <a href="https://www.cnil.fr/fr/mise-en-demeure-dgfip" @L>requerimiento a la administración tributaria '
 'francesa, decisión MED-2026-199 de 26 de noviembre de 2026, publicado el 10 de diciembre</a>.',
 "<b>Esto ha corregido un vector en el registro de incidentes, y conviene explicar por qué se corrige.</b> "
 "<b>Qué había:</b> la entrada de esta entidad vive en el registro desde la edición 003 con <b>vector sin "
 "determinar</b>, porque entonces nadie lo había publicado. "
 "<b>Qué pasa ahora:</b> pasa a <b>equipo de un empleado comprometido, credenciales y falta de autenticación de "
 "varios factores</b>, los tres declarados por el regulador con palabras propias. "
 "<b>La regla que lo gobierna:</b> el vector se corrige <b>cuando la fuente lo publica</b>, porque el filtro tiene "
 "que ser fiable, y la prosa antigua no se toca. "
 "<b>Y lo que no se ha tocado:</b> ni un hecho, ni una cifra, ni una fuente, ni una etiqueta de confirmación. Solo "
 "la casilla y su nota de corrección. "
 "<b>Dato que cierra un pendiente de la edición pasada:</b> la casilla de falta de doble factor se añadió el 7 de "
 "diciembre y se dejó <b>deliberadamente vacía</b>, porque la única atribución disponible entonces no estaba "
 "sostenida por la fuente principal. <b>Esta semana la llena un regulador, que es como debía llenarse.</b>"),

("ai", "Autoridad francesa · Dos herramientas de criterio", False,
 "La autoridad francesa publica, con el instituto de investigación, el regulador de plataformas y la agencia "
 "nacional de ciberseguridad, una <b>librería de código abierto para auditar si un modelo memoriza datos "
 "personales</b>, y unas preguntas frecuentes finales sobre cuándo se aplica el régimen de decisiones automatizadas",
 "<b>8 de diciembre, la herramienta:</b> primera versión de una librería normalizada y de código abierto para "
 "auditar el riesgo de que un modelo de IA <b>memorice y filtre datos personales</b>. Cubre cinco etapas de "
 "auditoría, desde la conexión al modelo hasta la generación del informe. "
 "<b>Quién la firma:</b> la autoridad de protección de datos junto al instituto nacional de investigación en "
 "informática, el regulador de plataformas digitales <b>y la agencia nacional de ciberseguridad</b>. "
 "<b>11 de diciembre, el criterio:</b> preguntas frecuentes publicadas <b>como guía final y no como borrador</b>, "
 "sobre cuándo un resultado algorítmico cuenta como decisión y cuándo una decisión exclusivamente automatizada queda "
 "restringida.",
 "<b>Porque un regulador te está dando el instrumento con el que él mismo podría medirte.</b> "
 "<b>Qué hacer con la librería:</b> si tu cliente entrena o ajusta modelos con datos personales, esto entra en la "
 "evaluación de impacto <b>como evidencia técnica</b>, y conviene pasarlo antes de que lo pase un inspector. "
 "<b>Por qué la firma conjunta importa:</b> es la primera herramienta avalada a la vez por una autoridad de "
 "protección de datos <b>y por una autoridad nacional de ciberseguridad</b>, lo que la hace difícil de descartar "
 "como criterio. "
 "<b>Qué resuelve la guía del artículo 22:</b> la pregunta que más veces aparece en un análisis de brecha de IA, que "
 "es si una puntuación de riesgo, un filtro de currículos o un motor de decisión caen dentro del régimen de "
 "decisiones automatizadas. "
 "<b>Y por qué es la bisagra:</b> el artículo 22 es la articulación entre el Reglamento General de Protección de "
 "Datos y el Reglamento de IA, y la guía llega <b>la misma semana</b> en que las autoridades neerlandesa y sueca "
 "publican material sobre lo mismo. <b>Hay convergencia de criterio europeo en marcha.</b>",
 'La <a href="https://www.cnil.fr/fr/paname" @L>librería de auditoría de memorización, 8 de diciembre de 2026</a>, y '
 'las <a href="https://www.cnil.fr/fr/decisions-automatisees-quelles-regles" @L>preguntas frecuentes sobre el ámbito '
 'del artículo 22, 11 de diciembre de 2026</a>.',
 "<b>Lo que hicieron las demás autoridades en la ventana, porque el conjunto dibuja la convergencia.</b> "
 "<b>La autoridad sueca, cuatro publicaciones:</b> una serie de orientaciones sobre el papel del delegado de "
 "protección de datos, la confirmación judicial de una decisión del comité europeo, <b>un informe de orientación "
 "para el uso seguro de IA agnóstica de modelo</b> y la aprobación de normas corporativas vinculantes de un grupo. "
 "<b>Cuál de las cuatro es la útil:</b> la de IA agnóstica de modelo, porque aborda el patrón real de las empresas, "
 "que es <b>cambiar de proveedor de modelo sin rehacer el cumplimiento</b>, y ese es el punto ciego de casi todas "
 "las políticas de IA. "
 "<b>La autoridad neerlandesa, tres:</b> y la accionable es la del 10 de diciembre, que declara públicamente que "
 "administración y empresas <b>ignoran a quien pide acceso a sus datos</b>. Cuando una autoridad dice eso en "
 "público, lo siguiente suele ser una acción coordinada: conviene revisar tiempos de respuesta del canal de derechos "
 "antes de que los revisen. "
 "<b>Nivel de confirmación, dicho con honestidad:</b> para estas siete publicaciones la fecha procede del canal "
 "oficial de cada autoridad, pero <b>el cuerpo de cada documento no se ha abierto uno a uno</b>. Confirmación "
 "media."),

("ai", "España y comité europeo · El vacío sancionador sigue", False,
 "Décima semana sin vehículo normativo: <b>cero disposiciones sobre inteligencia artificial en todo el boletín "
 "oficial de la ventana</b>, la agencia española de supervisión opera y contrata pero no resuelve, y el comité "
 "europeo declara por escrito que <b>no tiene ninguna consulta abierta</b>",
 "<b>El cero español, con barrido recursivo detrás:</b> revisados los sumarios del 8 al 12 de diciembre, <b>862 "
 "asuntos únicos</b>, con el domingo 13 sin edición. <b>Ni una sola disposición</b> sobre inteligencia artificial ni "
 "sobre la autoridad española de protección de datos. "
 "<b>Lo único de la agencia de supervisión de IA en el boletín</b> es un anuncio de formalización de contrato de "
 "servicios auxiliares de su sede, del 9 de diciembre. Opera y gasta, pero no resuelve ni sanciona. "
 "<b>Su canal propio:</b> última entrada del 3 de diciembre, y nada entre el 8 y el 13. "
 "<b>El contexto que sigue sin ser contradicho por ninguna fuente primaria:</b> la ley orgánica que le daba "
 "competencias formales <b>caducó el 6 de octubre de 2026</b>, lo que se llevó por delante los artículos que "
 "habilitaban el régimen sancionador, de modo que <b>hoy ninguna autoridad española puede imponer las multas de los "
 "artículos 99 y siguientes del Reglamento de IA</b>. "
 "<b>Y el obstáculo estructural:</b> el artículo 86.1 de la Constitución impide arreglarlo por real decreto-ley. "
 "<b>Del comité europeo de protección de datos:</b> su documento más reciente es del 2 de diciembre, su última "
 "noticia del 25 de noviembre, y su página de consultas <b>declara literalmente que no hay ninguna abierta</b>, con "
 "cuarenta y ocho cerradas.",
 "<b>Porque es el hueco más grande del cumplimiento español y lleva diez semanas sin moverse.</b> "
 "<b>Qué significa en la práctica:</b> que el Reglamento de IA es plenamente aplicable en España y que, sin embargo, "
 "<b>no hay autoridad nacional con potestad para sancionar</b> por sus artículos sancionadores. "
 "<b>Lo que eso NO significa:</b> que no haya obligación. La obligación existe, es europea y es exigible; lo que "
 "falta es el brazo sancionador nacional. <b>Un cliente que lea esto como vía libre lo está leyendo mal.</b> "
 "<b>Por qué no se arregla rápido:</b> porque el vehículo rápido está vedado por la Constitución y el ordinario "
 "exige unas Cámaras constituidas, cosa que no ocurrirá antes del 23 de diciembre. "
 "<b>Y lo que un consultor debe anticipar:</b> cuando el proyecto se reintroduzca, lo hará desde cero, de modo que "
 "<b>el periodo sin régimen sancionador va a ser largo y conviene documentarlo</b> en los informes de brecha, porque "
 "es exactamente la clase de detalle que un órgano de dirección pregunta.",
 'El <a href="https://www.aesia.gob.es/es/actualidad" @L>canal de actualidad de la agencia española de supervisión '
 'de la inteligencia artificial</a>. '
 'Y las <a href="https://www.edpb.europa.eu/public-consultations_en" @L>consultas públicas del comité europeo de '
 'protección de datos</a>, que declaran cero abiertas.',
 "<b>Tres avisos de método sobre fuentes de protección de datos, y uno es una ruta que estaba mal fichada.</b> "
 "<b>Uno, la autoridad española es alcanzable y el cero va con reserva de caché.</b> Sus tres canales funcionan; lo "
 "que falla es <b>cualquier cadena de consulta</b> en sus vistas, que devuelve denegación. Novedad útil: la vista de "
 "resoluciones <b>sirve las fechas en el cuerpo del listado si se accede sin ningún parámetro</b>, y las más "
 "recientes son del 1 y el 2 de diciembre, <b>todas de procedimientos de derechos y ninguna sancionadora</b>. "
 "<b>Dos, la ruta de consultas del comité europeo:</b> la que este boletín tenía fichada devuelve ausencia; la buena "
 "es la corta, sin prefijo. "
 "<b>Tres, el formato de fecha de la interfaz del boletín oficial:</b> va <b>sin guiones</b>; con guiones devuelve "
 "error. "
 "<b>Y dos lagunas declaradas, con intentos:</b> la autoridad británica no se ha reconfirmado, con todas sus rutas "
 "de canal devolviendo ausencia o error y sus vistas cargando por programa, de modo que <b>un indicio de que no hay "
 "actuación en diciembre no se da por confirmado</b>; y la autoridad polaca devolvió conexión cortada en cinco "
 "rutas, con solo su boletín alcanzable, que es mensual y no recoge todas las decisiones. "
 "<b>Las autoridades de los Länder alemanes no se han barrido</b> y no se afirma ningún cero sobre ellas."),

("ai", "Mercados digitales · Dos nubes designadas", False,
 "La Comisión designa <b>los servicios en la nube de Amazon y de Microsoft</b> bajo el Reglamento de Mercados "
 "Digitales, y es un dato de dependencia de proveedor que un cliente financiero va a tener que cruzar con DORA",
 "<b>Qué ha pasado y cuándo:</b> el <b>8 de diciembre de 2026</b> la Comisión designa los servicios en la nube de "
 "esas dos compañías bajo el Reglamento de Mercados Digitales. "
 "<b>Qué abre la designación:</b> el bloque de obligaciones de ese Reglamento, entre las que están las relativas a "
 "<b>portabilidad de datos y a condiciones de cambio de proveedor</b>. "
 "<b>Y una pieza de la misma semana que conviene tener fichada:</b> el 11 de diciembre hubo acuerdo político sobre "
 "las Carteras Empresariales Europeas. "
 "<b>Nivel de confirmación, dicho con precisión:</b> la fecha procede del listado oficial de noticias de la "
 "Comisión, y <b>el cuerpo del documento de designación no se ha abierto</b>. Confirmación media.",
 "<b>Porque es el primer apoyo regulatorio sólido para una conversación que hasta ahora era solo contractual.</b> "
 "<b>Qué se puede hacer con esto:</b> apoyar las cláusulas de salida y de portabilidad en un contrato de nube, que "
 "es justo lo que el supervisor bancario ha pedido esta misma semana al reclamar <b>estrategias de contingencia y de "
 "salida creíbles</b>. "
 "<b>El cruce exacto:</b> la designación bajo mercados digitales da palanca de portabilidad, y el artículo 28 de "
 "DORA exige estrategias de salida. <b>Son dos normas distintas apuntando al mismo problema</b>, y conviene citarlas "
 "juntas. "
 "<b>Lo que no cambia:</b> la designación <b>no reduce la concentración</b>, solo facilita salir. La dependencia "
 "sigue donde estaba. "
 "<b>Y por qué llega en buen momento:</b> porque el mismo supervisor acaba de decir que alrededor del 40 por ciento "
 "de los incidentes graves notificados tiene origen en proveedores terceros, y porque en 2027 habrá revisión "
 "específica de dependencias de proveedores de servicios en la nube.",
 'La <a href="https://digital-strategy.ec.europa.eu/en/news/commission-designates-amazons-and-microsofts-cloud-'
 'services-under-digital-markets-act" @L>designación de los servicios en la nube de Amazon y Microsoft bajo el '
 'Reglamento de Mercados Digitales, 8 de diciembre de 2026</a>.',
 "<b>Dos cosas más de la Comisión en la ventana, y una tiene dinero detrás.</b> "
 "<b>El desafío europeo de ciberseguridad con IA, del 11 de diciembre:</b> <b>15 millones de euros</b> del programa "
 "de trabajo de ciberseguridad para escalar soluciones europeas, orientado a <b>remediación de vulnerabilidades "
 "asistida por IA</b>, con un consorcio europeo y apoyo del centro de competencia, de la agencia europea y del "
 "centro común de investigación. "
 "<b>La cautela:</b> <b>no declara criterios de elegibilidad ni fecha límite</b>, y no tiene nota de prensa propia: "
 "aparece dentro del boletín diario de la Comisión. No se inventa plazo. "
 "<b>El informe de riesgos de manipulación de modelos, del 9 de diciembre:</b> define <b>diez escenarios de "
 "riesgo</b>, identifica los índices de referencia existentes para cada uno, añade evaluaciones nuevas y publica "
 "resultados para tres modelos comerciales. "
 "<b>Matiz honesto que hay que dar:</b> la ficha <b>no lo vincula formalmente a la Oficina Europea de IA</b> ni al "
 "código de buenas prácticas, de modo que no se le atribuye. "
 "<b>Y del taller de evaluaciones embebidas cuya expresión de interés cerraba el 9 de diciembre: no se ha publicado "
 "nada después.</b> Ni acta, ni lista de seleccionados, ni agenda, ni prórroga."),
]

ITEMS += [

("thr", "Microsoft · Tres identificadores con explotación activa", True,
 "El martes de parches trae <b>un racimo de tres identificadores en la canalización de ASP.NET y en el servidor "
 "web</b>, dos de ellos con explotación declarada por el fabricante, y <b>uno con uso conocido en campañas de "
 "rescate</b>",
 "<b>No es uno, son tres, y conviene separarlos.</b> "
 "<b>El primero, CVE-2026-142748:</b> inyección de código en la compilación en tiempo de ejecución de ASP.NET, "
 "<b>crítico, 9,8, sin autenticación y sin interacción</b>. Parche el 8 de diciembre y <b>explotación declarada el "
 "9</b>, con el literal del fabricante diciendo que a esa fecha tenía evidencia fiable de ataques observados. "
 "<b>Es la única de las once altas del catálogo estadounidense de la semana marcada con uso conocido en campañas de "
 "rescate.</b> Las versiones modernas de la plataforma <b>no están afectadas</b>, y el fabricante avisa de que las "
 "aplicaciones y marcos de terceros que usen esa canalización también lo están. "
 "<b>El segundo, CVE-2026-105519:</b> resolución incorrecta de rutas equivalentes en el servidor web, <b>crítico, "
 "8,1, publicado fuera de banda el 10 de diciembre</b> y revisado el 11 y el 12. Divulgado públicamente y explotado, "
 "con la condición de tener autenticación por formularios o autorización por URL. "
 "<b>El tercero, CVE-2026-145705:</b> revelación de información en la pila HTTP, importante, 7,5, del 8 de "
 "diciembre, <b>sin explotación</b>. "
 "<b>Las cifras del boletín, verificadas sobre el documento de 21,9 MB del propio fabricante:</b> <b>2.557 entradas "
 "totales</b>, <b>1.335 con valoración de explotabilidad</b> de las que 1.327 se publicaron el día 8, y <b>109 "
 "críticas</b>.",
 "<b>Porque la instrucción que hay que ejecutar no está en el parche, y casi nadie la tiene en su procedimiento.</b> "
 "<b>Cuál es:</b> <b>rotar las claves de máquina</b> de los servidores, además de parchear y reiniciar. "
 "<b>Por qué hace falta:</b> porque en incidentes anteriores sobre este servidor web los atacantes recuperaron el "
 "acceso con claves válidas <b>pese al parche</b>, de modo que parchear sin rotar deja la puerta abierta. "
 "<b>Y reiniciar es obligatorio</b> para que la rotación surta efecto. "
 "<b>Quién tiene que mirarlo:</b> todo el que tenga servidores con la funcionalidad vulnerable habilitada, "
 "aplicaciones propias que usen compilación en tiempo de ejecución, y <b>productos de terceros que la usen por "
 "debajo</b>, que es la parte difícil de inventariar. "
 "<b>Qué hacer esta semana:</b> parchear, reiniciar, rotar claves de máquina y después buscar indicios de acceso "
 "previo, en ese orden. "
 "<b>Y una medida complementaria que no sustituye al parche:</b> reglas de cortafuegos de aplicación, que el equipo "
 "de respuesta español recoge expresamente como complemento y no como alternativa.",
 'El <a href="https://api.msrc.microsoft.com/cvrf/v3.0/document/2026-Dec" @L>documento de divulgación de '
 'vulnerabilidades de diciembre de 2026 del fabricante</a>, leído íntegro. '
 'Y el <a href="https://www.ccn.cni.es/es/actualidad-ccn/1421-ccn-cert-al-12-26-explotacion-activa-de-vulnerabilidad-'
 'en-microsoft-net-framework-asp-net" @L>aviso AL 12/26 del equipo de respuesta español, 10 de diciembre de 2026, '
 'nivel crítico</a>, que es la fuente de la instrucción de rotar claves de máquina.',
 "<b>Dos correcciones a cifras que circulan y una atribución mal puesta que conviene arreglar.</b> "
 "<b>La cifra que circula es «1.329 vulnerabilidades y 30 críticas».</b> "
 "<b>Las verificadas son 1.335 con valoración del fabricante y 109 críticas.</b> El número de críticas <b>no es 30, "
 "es 109</b>, y la diferencia no es menor cuando alguien prioriza con ella. "
 "<b>La atribución:</b> la instrucción de rotar las claves de máquina <b>no es de Microsoft</b>. Búsqueda por "
 "expresión regular sobre las 2.557 entradas: <b>cero menciones</b>. "
 "<b>Quién la pide, en realidad, y son tres fuentes distintas para tres identificadores distintos:</b> el equipo de "
 "respuesta español para el primero, el equipo francés para el segundo, y un fabricante industrial para el tercero, "
 "este último con una frase que vale para los tres: <b>instalar la actualización de seguridad no invalida las "
 "credenciales ni las claves criptográficas ya comprometidas</b>. "
 "<b>Y una precisión de fechas:</b> el parche del primero es del 8 y <b>la explotación se declaró el 9</b>, no el "
 "mismo día."),

("thr", "Fuera de ciclo · Exchange y gestión de interfaces", True,
 "Dos avisos no esperaban al martes y los dos tienen explotación declarada: una <b>suplantación en el correo web de "
 "Exchange</b>, y una crítica en la <b>gestión de interfaces de programación en la nube para la que no hay parche "
 "que descargar</b>",
 "<b>El de Exchange, CVE-2026-145693:</b> suplantación por guion entre sitios en el correo en la web, <b>crítico, "
 "9,3</b>, publicado el 6 de diciembre y revisado el 10, ya dentro de la ventana. <b>Explotación detectada.</b> "
 "<b>Y la trampa de despliegue que hay que decir:</b> instalar la actualización acumulativa de la edición de "
 "suscripción <b>no protege</b>; hay que instalar después la actualización de diciembre. "
 "<b>El equipo francés abrió alerta propia el 7 de diciembre.</b> "
 "<b>El de gestión de interfaces en la nube, CVE-2026-139934:</b> <b>crítico, 9,8</b>, publicado el 3 de diciembre y "
 "marcado como explotado. "
 "<b>Y lo que lo hace distinto de todo lo demás:</b> <b>no hay parche descargable</b>, porque el fabricante remedió "
 "la plataforma por su cuenta el 19 de noviembre. "
 "<b>Lo que sí exige al cliente:</b> <b>rotar credenciales y secretos</b> del servicio y también los del almacén de "
 "claves referenciados por él, con notificación de estado de servicio del 24 de noviembre y número de seguimiento "
 "propio. Las modalidades más recientes y la de consumo <b>no están afectadas</b>.",
 "<b>Porque los dos rompen el supuesto de que parchear cierra el incidente.</b> "
 "<b>En el primero:</b> quien aplique solo la acumulativa se queda expuesto creyendo que está al día, y esa es "
 "exactamente la clase de error que no se detecta hasta que alguien audita versiones. "
 "<b>En el segundo, y es más incómodo:</b> el fabricante ya arregló su plataforma, de modo que <b>no hay nada que "
 "instalar y, sin embargo, hay trabajo que hacer</b>. Si el cliente no rota credenciales y secretos, el arreglo del "
 "proveedor no le sirve de nada. "
 "<b>La pregunta concreta para un director de seguridad:</b> cómo se entera su organización de un aviso que llega "
 "por el <b>canal de estado de servicio del proveedor</b> y no por el boletín mensual, porque ese canal casi nunca "
 "está integrado en el proceso de gestión de vulnerabilidades. "
 "<b>Y el patrón que se repite tres veces esta semana:</b> parchear no basta, hay que rotar. Vale para el racimo de "
 "ASP.NET, para este y para el servidor web.",
 'El <a href="https://api.msrc.microsoft.com/cvrf/v3.0/document/2026-Dec" @L>documento de divulgación de diciembre '
 'de 2026</a> recoge los tres identificadores del racimo; los dos de este apartado se publicaron fuera de ciclo, el '
 'del correo el 6 de diciembre y el de la nube el 3.',
 "<b>Laguna declarada y por qué no es crítica.</b> "
 "<b>Qué no se ha podido leer:</b> la entrada del blog del centro de respuesta del fabricante sobre la actualización "
 "fuera de banda del servidor web, que devuelve denegación de cortafuegos y error por la vía alternativa. "
 "<b>Por qué no es grave:</b> porque el <b>registro estructurado de divulgación del propio fabricante es fuente "
 "primaria</b> y se ha leído entero, y porque el equipo francés resume ese blog en su alerta. "
 "<b>Y un aviso de datación menor sobre otra pieza de la semana:</b> una crítica de una herramienta de asistencia "
 "declara en la página del fabricante el <b>10 de diciembre</b> y no el 11 como figuraba en un listado, y además "
 "<b>requiere autenticación</b>, cosa que el titular de severidad no deja ver. No está en el catálogo de explotadas, "
 "pero ese producto ya ha entrado tres veces en 2026."),

("thr", "Perímetro · Gestión, correo y acceso remoto", True,
 "Tres elusiones en el perímetro con explotación declarada: <b>la consola de gestión de Fortinet</b> encontrada "
 "explotada en entorno real, <b>ejecución como superusuario en la pasarela de correo de Cisco</b>, y una inyección "
 "en el portal de acceso remoto de F5",
 "<b>Fortinet, CVE-2026-147577:</b> elusión de autenticación en la interfaz de gestión de su consola central y de su "
 "analizador, <b>crítica, 9,6</b>, publicada el <b>9 de diciembre</b>. El fabricante declara explotación conocida y "
 "que <b>se encontró explotada en el entorno real</b> en la consola de gestión. "
 "<b>Qué versiones:</b> afectadas las ramas 8.0.1 a 8.0.2 y la 7.6.8; <b>las ramas 7.4 y 7.2 no están afectadas</b>; "
 "corregido en 8.0.3 y 7.6.9. "
 "<b>Cisco, CVE-2026-131530:</b> inyección de código en su pasarela de correo seguro, con correo manipulado que "
 "lleva código en las cabeceras, atacante no autenticado y <b>ejecución como superusuario</b>. "
 "<b>Y es el caso de manual de por qué el catálogo entra con independencia de la puntuación:</b> el fabricante lo "
 "puntúa <b>6,5</b> por fórmula y le asigna sin embargo una calificación de impacto <b>crítica</b>, diciendo "
 "expresamente que es crítica <b>y no media como indica la puntuación</b>. Corregido en la versión 3.13.3-118 del "
 "motor antispam. "
 "<b>F5, CVE-2026-145717:</b> inyección en el portal de acceso remoto cuando está aprovisionado y con perfil de "
 "escritorio virtual configurado. "
 "<b>Los tres entraron en el catálogo estadounidense</b> el 9 y el 10 de diciembre, con plazos del 12 y el 13, ya "
 "vencidos.",
 "<b>Porque los tres son el mismo patrón y el patrón es el que peor se vigila: la elusión de autenticación en el "
 "aparato que gobierna a los demás.</b> "
 "<b>Lo que hace peor al de Fortinet:</b> no es un cortafuegos, es <b>la consola que administra los cortafuegos</b>, "
 "de modo que comprometerla da acceso a la configuración de todo el parque. "
 "<b>Y el detalle de versiones es la trampa:</b> que las ramas 7.4 y 7.2 no estén afectadas significa que <b>el "
 "parque más antiguo está a salvo y el más moderno no</b>, que es lo contrario de lo que todo el mundo asume al "
 "priorizar. "
 "<b>Lo que hay que llevarse del de Cisco:</b> <b>no se prioriza por puntuación</b>. Si el propio fabricante dice "
 "que su fórmula se queda corta, la fórmula se queda corta. Un correo entrante que ejecuta como superusuario en la "
 "pasarela que filtra todo el correo es tan grave como suena. "
 "<b>La tarea concreta:</b> inventariar qué consolas de gestión están expuestas, con qué rama, y si su interfaz de "
 "administración es alcanzable desde fuera.",
 'El aviso <a href="https://www.fortiguard.com/psirt/FG-IR-26-290" @L>FG-IR-26-290 de Fortinet, 9 de diciembre de '
 '2026</a> y el <a href="https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-'
 'code-inj-8zUTerfW" @L>aviso de Cisco sobre su pasarela de correo seguro, 9 de diciembre de 2026</a>. '
 'El catálogo completo, en el <a href="https://www.cisa.gov/sites/default/files/feeds/known_exploited_'
 'vulnerabilities.json" @L>fichero de vulnerabilidades explotadas conocidas, versión 2026.12.11</a>.',
 "<b>Dos precisiones de datación y una laguna de fabricante.</b> "
 "<b>Los avisos de Fortinet son del 9, no del 10:</b> nueve avisos publicados el 9 de diciembre, de los que "
 "<b>tres se actualizaron el 10</b>. Quien tome la fecha del listado se equivoca de día. "
 "<b>Y el que nadie mira de ese mismo ciclo:</b> una crítica de <b>9,8</b> con recorrido de rutas no autenticado y "
 "ejecución de órdenes en un componente de agrupación, que el fabricante marca <b>sin explotación conocida</b> y que "
 "por eso no sale en ningún titular. "
 "<b>La laguna:</b> el aviso propio de F5 <b>no se ha podido leer</b>, porque su portal se sirve vacío. Dos "
 "intentos. El identificador queda sostenido por el catálogo estadounidense y por el equipo francés, <b>no por el "
 "fabricante</b>, y así hay que citarlo. "
 "<b>Y tres fabricantes más de la ventana, solo con parche:</b> dos boletines de Citrix del 10 de diciembre más uno "
 "específico del racimo de ASP.NET, con diecisiete identificadores y <b>ninguna alta en el catálogo, cosa "
 "inhabitual</b>; catorce publicaciones de un fabricante industrial, con <b>dos revisadas el 10 para corregir el "
 "estado de corrección de una familia de autómatas</b>, de modo que quien planificó con la versión del día 8 tiene "
 "el estado equivocado; y tres avisos de otro fabricante industrial, uno de los cuales <b>comparte identificador con "
 "una nota de un fabricante de programas de gestión</b>, lo que significa que uno de los dos está mal. <b>Ese "
 "identificador no se publica hasta resolverlo.</b>"),

("thr", "Dos discrepancias publicables · Catálogo contra fabricante", False,
 "El catálogo estadounidense da por explotada una vulnerabilidad de un servidor de integración continua <b>y el "
 "fabricante dice no tener constancia</b>, y en los controladores de refrigeración resulta que <b>la atribución de "
 "explotación nunca fue del fabricante</b>",
 "<b>La primera, el servidor de integración continua:</b> el catálogo lo da de alta el 10 de diciembre con plazo el "
 "13, y el aviso del fabricante dice que <b>en el momento de publicar el aviso no tiene constancia de explotación "
 "activa</b>. "
 "<b>Las dos cosas pueden ser ciertas a la vez</b>, porque la declaración del fabricante está acotada al momento de "
 "publicar. <b>Lo que no se puede escribir es que el fabricante confirme explotación.</b> "
 "<b>Qué permite el fallo:</b> que un atacante no autenticado suplante un agente de compilación, <b>acceda a los "
 "secretos de compilación</b> y manipule artefactos. Afecta a <b>todas</b> las versiones instaladas en local y se "
 "corrige en tres ramas. "
 "<b>La segunda es una corrección nuestra, en los controladores de refrigeración.</b> "
 "<b>Qué veníamos publicando:</b> que había discrepancia entre un identificador del que <b>el propio fabricante "
 "declaraba explotación activa</b> y su ausencia del catálogo. "
 "<b>Qué es verdad:</b> los dos registros que ese fabricante asigna como autoridad de numeración <b>no llevan "
 "declaración de explotación ni marca de madurez</b>, que consta como no definida. <b>La atribución de explotación "
 "es del catálogo estadounidense, no del fabricante.</b> "
 "<b>Lo que sí hay, verificado sobre el catálogo íntegro de 1.826 entradas:</b> tres identificadores de la serie "
 "nueva dados de alta el 25 de noviembre, con plazos del 28 de noviembre y del <b>9 de diciembre ya vencido</b>, y "
 "<b>el crítico sin parche no está en el catálogo</b>, con el aviso de la agencia estadounidense diciendo "
 "expresamente que no consta explotación pública conocida.",
 "<b>Porque sigue habiendo una historia publicable, pero es otra, y contarla bien es la diferencia entre un dato y "
 "un bulo propio.</b> "
 "<b>Cuál es la historia:</b> un fabricante lleva <b>veinticuatro días prometiendo en futuro</b> un parche para una "
 "vulnerabilidad crítica sin autenticación en controladores de supermercado, mientras tres vulnerabilidades suyas "
 "están en el catálogo de explotadas <b>con plazo federal ya vencido</b>. "
 "<b>Lo que sigue en futuro, con el registro actualizado el 1 de diciembre:</b> que la vulnerabilidad <b>se "
 "abordará</b> en la próxima versión y que <b>se retirará</b> la opción de desactivar el modo estricto. A 14 de "
 "diciembre, las dos siguen siendo promesas. "
 "<b>Y la regla de fondo sigue intacta:</b> <b>ninguna autoridad ha vinculado la campaña contra la distribución "
 "alimentaria con ningún identificador</b>. "
 "<b>Para un cliente con parque de frío, qué hacer:</b> comprobar versión, porque estar en una rama antigua no basta, "
 "y no esperar al parche prometido para segmentar y quitar de internet la interfaz de gestión.",
 'El <a href="https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json" @L>catálogo de '
 'vulnerabilidades explotadas conocidas, versión 2026.12.11, 1.826 entradas</a>. '
 'Y el registro del identificador crítico sin parche del fabricante de controladores, en la '
 '<a href="https://www.cve.org/CVERecord?id=CVE-2026-129713" @L>base del programa de numeración</a>, actualizado el '
 '1 de diciembre de 2026.',
 "<b>La alerta francesa de la campaña del frío está cerrada, y hay que leer bien su fórmula de cierre.</b> "
 "<b>Estado verificado:</b> cerrada el <b>1 de diciembre de 2026</b>, con cuatro revisiones, última versión "
 "declarada de esa misma fecha, <b>campo de identificadores todavía vacío</b> y riesgo sin especificar por el "
 "editor. <b>Trece días sin tocarse y nada en la ventana.</b> "
 "<b>La cautela que evita un error nuestro:</b> la fórmula de cierre es <b>de plantilla</b> y habla de «la "
 "vulnerabilidad correspondiente» en una alerta cuyo campo de identificadores está vacío. <b>Eso no se convierte en "
 "atribución.</b> "
 "<b>Dato de contexto:</b> el equipo francés cerró además cinco alertas el 7 de diciembre, incluidas dos que la "
 "edición 014 dio como abiertas. Hizo limpieza general. "
 "<b>Y un aviso de método que se confirma por tercera vez:</b> para un fabricante que es su propia autoridad de "
 "numeración, <b>el registro del identificador es la fuente fiable</b>, y esta vez ha sido la única, porque sus tres "
 "rutas de avisos propios siguen denegando el acceso. Cuatro intentos con dos captadores. "
 "<b>Laguna que hay que declarar y que afecta a un titular de la semana pasada:</b> el supuesto día cero de "
 "validación de certificados en una biblioteca criptográfica embebida <b>no está confirmado y no se publica</b>. El "
 "índice del proyecto responde y trae ciento ocho avisos de 2026, <b>ninguno de diciembre</b>, y el candidato más "
 "próximo por descripción es del lote de noviembre."),

("thr", "Nube y soberanía · Once horas de almacenamiento caído", False,
 "Interrupción de <b>Azure Storage el domingo 13 de diciembre</b>, once horas largas, por un fallo del agente de "
 "host con indicios de corrupción de memoria, <b>con la causa cibernética expresamente descartada</b> y sin que el "
 "registro nombre una sola región",
 "<b>Qué pasó y cuándo:</b> entre aproximadamente las <b>17.20 UTC del 13 de diciembre y las 04.30 UTC del 14</b>, "
 "falló un subconjunto de infraestructura de almacenamiento en varias regiones, con operaciones fallidas, latencia y "
 "disponibilidad intermitente, <b>arrastrando además a máquinas virtuales y a servicios de base de datos</b>. "
 "<b>La causa declarada:</b> el agente de host terminaba o no arrancaba, <b>con indicios de corrupción de "
 "memoria</b>; el cambio concreto que lo provocó sigue bajo investigación. "
 "<b>El proveedor descarta expresamente la causa cibernética.</b> "
 "<b>La contención:</b> <b>pausar toda la actividad de despliegue</b> a las 19.20 UTC. "
 "<b>Y el detalle que más enseña:</b> la recuperación se retrasó por <b>dificultades iniciales con las herramientas "
 "y los permisos de recuperación</b>, de modo que a las 20.11 solo se había mitigado el <b>7 por ciento</b>, y el "
 "97,8 por ciento no llegó hasta las 00.28 del día siguiente. "
 "<b>Informe preliminar prometido</b> dentro de las 72 horas desde la mitigación completa, es decir hacia el 17 de "
 "diciembre.",
 "<b>Porque el fallo no fue de red ni de una región: fue del agente común a muchas regiones, propagado por la propia "
 "actividad de despliegue.</b> "
 "<b>Por qué eso es peor que una caída regional:</b> porque la arquitectura multirregión, que es la respuesta "
 "estándar a la concentración de proveedor, <b>no protege de un componente que es idéntico en todas las "
 "regiones</b>. "
 "<b>Para qué sirve este caso:</b> es material directo para la conversación de concentración de proveedor en DORA y "
 "para un ejercicio de continuidad, porque permite preguntar algo muy concreto: si su proveedor tarda cinco horas en "
 "pasar del 7 al 98 por ciento, <b>qué hace su negocio durante esas cinco horas</b>. "
 "<b>Y la lección de las herramientas de recuperación:</b> que el retraso venga de permisos y herramientas de "
 "recuperación, y no del fallo original, es exactamente lo que le pasa a cualquier organización que no ha probado su "
 "plan. <b>Si le pasa a un hiperescalador, le va a pasar a su cliente.</b> "
 "<b>Lo que NO se puede afirmar, y es importante:</b> el registro dice «varias regiones» y <b>no nombra ni una "
 "sola</b>. <b>No hay confirmación de impacto en regiones europeas ni en entidades financieras.</b> Contraste útil: "
 "el informe de otra caída de septiembre sí enumeraba treinta y tres regiones con once europeas entre ellas.",
 'El historial de estado del servicio publica el incidente con identificador <b>YG6T-SK8</b>; el informe preliminar '
 'estaba prometido para dentro de las 72 horas desde la mitigación completa, de modo que <b>hay que volver a '
 'mirarlo hacia el 17 de diciembre</b>.',
 "<b>Dos ceros con la fuente respondiendo y un expediente europeo parado.</b> "
 "<b>Los otros dos hiperescaladores, comprobados y sin novedad:</b> el fichero de incidentes de uno responde y da "
 "<b>cero incidentes desde el 1 de diciembre</b>, confirmando además que el de octubre fue el <b>20 de octubre de "
 "2026, de 06.00 a 12.08 UTC, en una sola región europea y con severidad media</b>, sin continuación en noviembre ni "
 "diciembre. El canal del tercero responde y su entrada más reciente es del <b>15 de septiembre de 2026</b>. "
 "<b>El expediente de la ley europea de nube y de IA no se ha movido en la ventana:</b> el último hito es el informe "
 "de situación del Consejo de <b>26 de noviembre de 2026</b>, con textos de compromiso de la Presidencia sobre "
 "niveles de garantía de soberanía, criterios de orden público y extensión de las reglas de contratación a ciertas "
 "entidades privadas. <b>Es texto en negociación y no vinculante</b>, y la ficha del expediente no registra ningún "
 "paso entre el 8 y el 13 de diciembre. "
 "<b>Y las dos iniciativas de nube soberana europea:</b> nada en la ventana, con la precisión de que la declaración "
 "de una de ellas que circula está fechada en <b>junio de 2026</b> en su propio cuerpo. <b>No haber encontrado "
 "anuncio no equivale a afirmar que no exista.</b> "
 "<b>Laguna declarada:</b> la vista del historial de estado muestra diciembre y septiembre de 2026 y <b>ninguna "
 "entrada de noviembre</b>, de modo que <b>no se puede afirmar nada sobre la caída de noviembre</b> que el "
 "supervisor bancario cita en su discurso."),
]

# ══════════ BULOS (los que llegan al lector viven en incidentes.py) ══════════
BULOS = []

# ══════════ COMPROBADO Y SIN NOVEDAD ══════════
SILENCIO = [
 ("BOE", "Revisados íntegramente por la interfaz de datos abiertos, con recorrido recursivo del árbol, los sumarios "
  "del 8 al 12 de diciembre: <b>862 asuntos únicos</b>. El <b>13 de diciembre no hubo edición</b>, domingo, "
  "confirmado por la propia interfaz con cuerpo estructurado que dice que la información solicitada no existe. "
  "<b>Cero asuntos</b> de ciberseguridad, Esquema Nacional de Seguridad, entidades críticas, NIS2, soberanía digital "
  "o centros de datos. <b>Cero instrucciones técnicas de seguridad</b> y <b>cero órdenes de desarrollo</b> del Real "
  "Decreto 1032/2026. Las únicas correcciones de errores de rango real decreto son de consumidores "
  "electrointensivos y de subvenciones a fundaciones de partidos, <b>ninguna de las normas vigiladas</b>. "
  "<b>Recordatorio de ruta:</b> el formato de fecha de la interfaz va sin guiones; con guiones devuelve error."),
 ("Consejo de Ministros", "Una sola reunión en la ventana, el <b>miércoles 9 de diciembre</b>, porque el martes 8 "
  "fue festivo y no hubo. Barrida la referencia íntegra, <b>60.678 caracteres</b>: cero apariciones de ciber, cero "
  "de NIS, cero de Esquema Nacional, <b>cero reales decretos-leyes nuevos y cero convalidaciones</b>. Lo más cercano "
  "es contratación y no normativa: dos autorizaciones de Defensa, un campo de pruebas por 70.702.637,95 euros y un "
  "centro de proceso de datos propio para su centro de inteligencia artificial por 50.000.000 a veinticuatro meses. "
  "<b>Décima semana consecutiva sin vehículo normativo de ciberseguridad.</b> <b>Cautela que hay que mantener:</b> "
  "la referencia publicada viene <b>truncada en origen</b>, de modo que el cero vale para lo publicado y no "
  "necesariamente para lo acordado."),
 ("INCIBE-CERT", "Alcanzado tras reintentos y con <b>17 avisos</b> en la ventana, concentrados en tres días: dos el "
  "11 de diciembre, cinco el 10 y diez el 9, con cero el 8, el 12 y el 13. El aviso anterior al bloque es del 4 de "
  "diciembre. <b>Ninguno es normativo.</b> <b>Huella de error confirmada y actualizada:</b> de los intentos, uno "
  "devolvió redirección, otro devolvió <b>71.225 bytes con código correcto</b>, que es la cáscara sin contenido, y "
  "solo el de más de 300 KB trajo el listado. <b>Un fallo al primer intento no significa que no haya avisos.</b> "
  "<b>Y el patrón ha empeorado en el segundo barrido de la semana:</b> once intentos, con <b>cuatro redirecciones "
  "vacías de cero bytes</b> y tres agotamientos de tiempo, sin superar nunca los 250 KB. En ese pase concreto queda "
  "como <b>no reconfirmado en fuente primaria esta semana</b>."),
 ("Consejo de Estado", "Base de dictámenes alcanzada. Declara en su propia cabecera que cubre dictámenes aprobados "
  "<b>hasta el 23 de noviembre de 2026</b>, de modo que la ventana del 8 al 13 de diciembre <b>queda fuera de su "
  "cobertura por construcción</b> y cualquier dictamen de esta semana sobre un proyecto de real decreto de "
  "ciberseguridad sería invisible aquí. <b>El retraso real medido hoy es de 21 días</b>, no de un mes como decía la "
  "ficha de método. <b>Su cero nunca es concluyente.</b>"),
 ("Agencia europea de ciberseguridad", "Alcanzado el índice de noticias, de modo que <b>esto es un cero y no una "
  "laguna</b>. La entrada más reciente es del <b>7 de diciembre</b>, un día antes de la ventana, y la siguiente del "
  "3. <b>Nada entre el 8 y el 13.</b> Lo único publicado en la ventana es un análisis de mercado de cortafuegos del "
  "10 de diciembre, con <b>los tres marcadores temporales coincidentes</b>, que esta vez no se cruzan. Su hallazgo "
  "aprovechable: los componentes certificados de alta seguridad, hoy considerados producto de nicho, <b>ganarán "
  "importancia a medida que se implanten NIS2 y el Reglamento de Ciberresiliencia</b>, y exige gestionar la "
  "vigilancia del borde de red <b>como unidad lógica</b> junto al resto de medidas, no como aparatos sueltos."),
 ("Oficina Europea de IA", "Página propia alcanzada, con última actualización declarada del <b>25 de noviembre de "
  "2026</b>. <b>Sin novedad propia en la ventana:</b> lo único fechado dentro que aparece en ella son piezas de la "
  "Comisión en general. <b>Y el cero más concreto:</b> del taller de evaluaciones embebidas de modelos de uso "
  "general con riesgo sistémico, cuya expresión de interés cerraba el 9 de diciembre, <b>no se ha publicado nada "
  "después</b>: ni acta, ni lista de seleccionados, ni agenda, ni prórroga. <b>Una sola consulta digital abierta</b> "
  "en todo el listado oficial, de ocho, con las otras siete cerradas. <b>Y el código de buenas prácticas de IA de "
  "uso general</b> declara última actualización del 7 de diciembre, un día antes de la ventana."),
 ("Autoridades de protección de datos", "<b>Cero sanciones con importe en toda la ventana</b>, en ninguna de las "
  "autoridades alcanzadas. La única actuación de seguridad es el requerimiento francés, que <b>no lleva importe</b> "
  "porque es un requerimiento y no una sanción. Las sanciones italianas con importe son del <b>1 y el 3 de "
  "diciembre</b>, inmediatamente anteriores, y la multa irlandesa de once millones es del 13 de noviembre. "
  "<b>Ninguna entra.</b> El agregador europeo de noticias nacionales, que es donde desembocan, <b>no tiene ni una "
  "entrada de diciembre de 2026</b>: la más reciente es del 19 de noviembre. Alcanzados y sin novedad en la ventana: "
  "la autoridad danesa, cuya última resolución es del 27 de noviembre, <b>incluida la de uso no intencionado de "
  "datos personales en IA, que es de esa fecha y no de la ventana</b>; la irlandesa, cuya última publicación es del "
  "4 de diciembre; el garante italiano, con una sola publicación que es una comparecencia y no una sanción; la "
  "autoridad federal alemana, con una sola entrada que es un encuentro institucional; y la autoridad catalana, con "
  "última noticia del 3 de diciembre <b>en su dominio nuevo</b>. <b>La autoridad letona no ha resuelto:</b> su "
  "expediente sobre la posible fuga de una operadora de telecomunicaciones, abierto de oficio desde el 13 de "
  "noviembre, <b>sigue sin decisión, sin multa y sin resultado publicado</b>."),
 ("SonicWall", "Método de la interfaz de su equipo de respuesta validado contra avisos existentes y barrido el "
  "rango completo de identificadores del periodo. <b>El último publicado es de 27 de noviembre</b> y el de fecha más "
  "reciente de 1 de diciembre; del siguiente en adelante devuelven registro vacío con la marca de no publicado. "
  "<b>Nada en la ventana.</b>"),
 ("Fabricantes sin barrer", "<b>Hueco declarado, y no es un cero.</b> Tres fabricantes de los que la ficha de "
  "método vigila no se han buscado en fuente primaria por tiempo: un gestor de red, un fabricante de servidores y un "
  "fabricante de cortafuegos. <b>No figuran en los avisos del equipo francés de la ventana ni en las altas del "
  "catálogo estadounidense</b>, lo que <b>no equivale a decir que no publicaran nada</b>. Queda abierto para la "
  "próxima edición."),
 ("Siete avisos alemanes", "<b>Laguna declarada en siete entradas a la vez.</b> Los canales propios de siete "
  "entidades alemanas y polacas dadas de alta esta semana <b>no se han abierto uno a uno</b>: todas constan por un "
  "blog de fuente abierta que cita correos y avisos de las propias entidades. <b>No es un cero, es una laguna</b>, y "
  "se dice porque siete entradas de la misma tanda comparten la misma debilidad de fuente."),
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
 ("Suecia notifica y España se queda sola con Bulgaria en entidades críticas",
  *_ancla("eu", "Suecia notifica <b>seis medidas")),
 ("El plazo de organismos notificados del Reglamento de Ciberresiliencia vence sin un solo organismo",
  *_ancla("eu", "venció el 11 de diciembre con cero organismos acreditados")),
 ("Francia tumba la ventanilla única: avisar a la agencia nacional no cuenta como avisar a la autoridad de datos",
  *_ancla("eu", "deja caer la ventanilla única")),
 ("El supervisor bancario dice que casi la mitad de la banca va corta en DORA",
  *_ancla("fin", "casi la mitad de las entidades significativas ha progresado")),
 ("MAGERIT se actualiza después de catorce años, y casi nadie se ha enterado",
  *_ancla("es", "MAGERIT v4")),
 ("Tres vulnerabilidades de Microsoft explotadas en la misma semana, una usada para pedir rescate",
  *_ancla("thr", "racimo de tres identificadores")),
]

# El archivo histórico guarda una cadena, de modo que se calcula, no se escribe.
TITULAR_TXT = " · ".join(t[0] for t in TITULAR)

counts = {k: 0 for k in SEC}
for it in ITEMS: counts[it[0]] = counts.get(it[0], 0) + 1
