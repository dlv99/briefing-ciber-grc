# -*- coding: utf-8 -*-
"""Contenido de la edición. Se reescribe entero cada lunes.
Reglas: nada de guiones largos ni medios, cifras calculadas, % directo.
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

# Desde el 16/11/2026 el recurso por NIS2 tiene número de asunto y cuantías
# públicas, así que este bloque deja de tener un hueco. Las cifras se calculan
# igual que las de CER y no se escriben a mano.
NIS2_ASUNTO = NIS2["asunto"]
NIS2_DIAS = R["nis2"]["dias"]
NIS2_EUR = R["nis2"]["tanto_alzado_eur"]
NIS2_MILL = R["nis2"]["tanto_alzado_millones"]
NIS2_DIARIO = eur(NIS2["diario"], 2)
NIS2_MINIMO = eur(NIS2["minimo"])
NIS2_COERC = eur(NIS2["coercitiva"], 2)
NIS2_SEMANA = eur(NIS2["diario"] * 7, 2)

# Los dos asuntos juntos, que es la cifra nueva de esta edición.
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

NUM        = 14
FECHA_ISO  = "2026-11-23"
FECHA_TXT  = "23 de noviembre de 2026"
PERIODO    = "del 16 al 22 de noviembre de 2026"

TITULAR = ("España ya tiene dos asuntos abiertos en Luxemburgo y no uno, porque el recurso por NIS2 salió del "
           "anonimato con sus cifras: 52,4 millones pedidos entre los dos y 68.258 euros más cada día, y la "
           "misma semana el Gobierno en funciones aprobó por real decreto la soberanía digital de los centros "
           "de datos que alojan sistemas ENS de categoría alta, que entró en vigor el domingo")

ENTRADA = ("El <b>16 de noviembre</b> se cerró el hueco que este boletín llevaba cinco ediciones declarando. La "
           "remisión de España al Tribunal de Justicia por <b>NIS2</b> se decidió el 8 de julio y durante meses "
           "no tuvo número de asunto ni importes: ya los tiene. Es el <b>asunto C-1080/26</b>, interpuesto el "
           "<b>1 de octubre</b>, con <b>34.129,20 euros diarios</b> a tanto alzado y una multa coercitiva de "
           "<b>204.201,60 euros diarios</b> desde la sentencia. Sumado al C-616/26 de entidades críticas, España "
           "acumula hoy <b>" + DOS_EUR + " euros</b> pedidos y la cifra sube <b>" + DOS_DIARIO + " euros cada "
           "día</b>. Y la semana trae el contraste más elocuente del año: con las Cortes disueltas, el "
           "<b>20 de noviembre</b> un Consejo de Ministros extraordinario aprobó el <b>Real Decreto 1032/2026</b>, "
           "que impone a los centros de datos requisitos de soberanía digital cuando alojan sistemas de "
           "<b>categoría ALTA del Esquema Nacional de Seguridad</b>, <b>sin umbral de potencia</b> y con el "
           "<b>titular del centro</b> como sujeto obligado; entró en vigor el <b>domingo 22</b>. Dos días antes, "
           "la <b>Diputación Permanente convalidó siete reales decretos-leyes de una sentada</b>. O sea: el "
           "vehículo normativo funciona de extremo a extremo en plena disolución, se usó ocho veces en una "
           "semana, y ninguna fue para transponer. En la Unión, la Comisión publicó en el Diario Oficial su "
           "<b>primera guía interpretativa del Reglamento de Ciberresiliencia</b> y llegaron las dos primeras "
           "normas europeas del CRA, que todavía <b>no dan presunción de conformidad</b>. Y el supervisor "
           "bancario puso por escrito lo que nadie quería leer: el <b>96 por ciento</b> de las entidades "
           "significativas tiene puntuación de riesgo medio-alto en riesgo operacional y de TIC, con las "
           "deficiencias atribuidas expresamente a <b>la implantación de DORA</b>.")

CLAVE_1 = ("La primera clave es la que cambia una conversación de consejo, y hay que llevarla con las dos cifras "
           "y con sus dos cautelas. Hasta esta semana el argumento del coste del incumplimiento español se "
           "sostenía sobre un solo asunto, el <b>C-616/26</b> de entidades críticas, y sobre una remisión por "
           "NIS2 de la que no se conocía ni el número. Ahora hay <b>dos recursos con cuantías leídas en el texto "
           "de sus avisos</b>, y las cifras son gemelas porque los componentes que dependen del Estado son los "
           "mismos: <b>" + CER_DIARIO + " euros diarios</b> a tanto alzado en cada uno y un mínimo de "
           "<b>" + CER_MINIMO + "</b> en cada uno. Lo que difiere es la multa coercitiva: <b>" + CER_COERC + "</b> "
           "diarios en entidades críticas y <b>" + NIS2_COERC + "</b> en NIS2, exactamente un diez por ciento "
           "más. <b>Ninguno de los dos avisos explica el cálculo</b>, no mencionan coeficiente de gravedad ni de "
           "duración, así que la diferencia se enuncia y no se interpreta. Primera cautela, y protege a quien "
           "repita el dato: el tanto alzado es <b>el importe más elevado de los dos</b>, nunca la suma del diario "
           "y del mínimo, y es <b>lo pedido por la Comisión, no lo impuesto</b>; solo el Tribunal fija el importe "
           "final y puede reducirlo. Segunda cautela, de literalidad fina: el aviso español de NIS2 cuenta los "
           "días «entre la fecha límite de transposición», mientras los de Irlanda y Francia dicen «el día "
           "siguiente a la expiración del plazo». Es un día de diferencia real, y aquí se publica la lectura "
           "conservadora. Y la pieza accionable: <b>el contador del tanto alzado se detiene al transponer, no al "
           "dictarse sentencia</b>, de modo que cada semana sin ley son <b>" + DOS_SEMANA + " euros</b> entre los "
           "dos asuntos que ya no se recuperan transponiendo después. Si llegan las dos condenas y el "
           "incumplimiento persiste, arrancan además <b>" + DOS_COERC + " euros diarios</b> de multas coercitivas, "
           "que es un régimen distinto y peor.")

CLAVE_2 = ("La segunda clave es una lección de método que esta semana se ha ganado en el pase de verificación, y "
           "conviene contarla porque evita un error que circula ya en varios resúmenes. La tentación era "
           "escribir que <b>Francia notificó quince medidas de NIS2 el 19 de julio de 2026 y aun así fue "
           "demandada el 1 de octubre</b>, con la moraleja de que notificar no sirve de nada. Es falso. Abiertas "
           "las quince fichas del registro europeo una a una, <b>ninguna de esas medidas es posterior al plazo "
           "de transposición</b>: la más reciente es de <b>agosto de 2023</b>, y entre ellas hay artículos del "
           "código de defensa francés, dos circulares, instrucciones interministeriales y las dos normas con las "
           "que Francia transpuso la <b>primera</b> NIS en 2018. Las quince llevan la declaración de "
           "transposición <b>vacía</b>. Lo que no detiene un recurso, por tanto, no es notificar: es notificar "
           "<b>textos preexistentes presentados como cobertura parcial</b>. Y el contraste lo cierra, porque "
           "existe el caso simétrico: la Comisión decidió el <b>8 de julio</b> demandar a cuatro Estados por "
           "NIS2, y solo se interpusieron tres recursos, porque <b>Países Bajos notificó el 16 de julio</b>, ocho "
           "días después de la decisión y antes de la interposición, tres medidas de las que dos son de julio de "
           "2026. Notificar transposición completa dentro de esa ventana <b>sí detiene el recurso</b>. Para un "
           "cliente español la lectura es doble y las dos valen: la ventana entre decisión e interposición es "
           "real y aprovechable, y maquillar la transposición con normas viejas no la cierra. Dicho lo que no se "
           "puede afirmar, y no se afirma: <b>el aviso del asunto francés no explica por qué se demanda a un "
           "Estado que notificó</b>. Directamente sostiene que no comunicó las disposiciones. No hay nada que "
           "deducir de ahí, y quien lo deduzca estará inventando.")

# (fecha texto, vivo, qué vence, a quién afecta)
PLAZOS = [
 ("23 nov 2026", True, "Vencen <b>hoy</b> cuatro plazos del catálogo estadounidense de vulnerabilidades "
  "explotadas, los cuatro dados de alta el 20 de noviembre con tres días naturales: CVE-2026-123890 en "
  "<b>VMware vCenter</b>, CVE-2026-76466 en <b>Cisco Expressway</b>, CVE-2026-129448 en <b>Apache Roller</b> y "
  "CVE-2025-42884 en <b>SAP NetWeaver</b>",
  "Cualquiera con vCenter, que es casi todo el mundo. Y conviene mirar la de SAP antes de descartarla por "
  "puntuación: es un <b>6,5 publicado en noviembre de 2025</b> al que el catálogo da tres días un año después"),
 ("24 nov 2026", True, "Vence el plazo del catálogo de explotadas para CVE-2026-20320 en <b>Cisco "
  "BroadWorks</b>, dado de alta el 10 de noviembre",
  "Operadores con BroadWorks. Va aquí porque es el desacuerdo abierto: <b>Cisco dejó escrito el 13 de noviembre "
  "que no tiene evidencia directa de explotación activa</b> y el catálogo lo mantiene"),
 ("25 nov 2026", True, "<b>Votación en el pleno del Riksdag</b> de la proposición 2025/26:303, que es la "
  "transposición sueca de entidades críticas, con entrada en vigor propuesta el 1 de enero de 2027",
  "Nadie en España directamente, pero si sale adelante <b>Suecia deja de estar a cero</b> y España se queda con "
  "Bulgaria en el grupo de los que no han notificado ni una medida"),
 ("29 nov 2026", True, "<b>Elecciones generales</b>, fijadas por el artículo 2 del Real Decreto 806/2026 de "
  "disolución y convocatoria",
  "Todo cliente que espere una norma española con rango de ley por vía ordinaria. El real decreto-ley, en "
  "cambio, sigue operativo: esta semana se han convalidado siete"),
 ("1 dic 2026", True, "Vence el plazo del catálogo de explotadas para CVE-2026-115731 en <b>Perforce Puppet "
  "Enterprise</b>, un 9,4 en versión 4.0 del propio fabricante",
  "Quien gestione configuración con Puppet Enterprise, que suele ser quien tiene el parque entero detrás"),
 ("2 dic 2026", True, "Vence el periodo transitorio del <b>artículo 111.4</b> del Reglamento de IA, añadido "
  "por el Reglamento (UE) 2026/1744: los sistemas generativos puestos en el mercado antes del 2 de agosto de "
  "2026 tienen que cumplir el <b>marcado legible por máquina del artículo 50.2</b>",
  "Cualquiera que haya puesto en el mercado un sistema de IA generativa de audio, imagen, vídeo o texto antes "
  "de agosto. Es ingeniería, no papeleo, y quedan nueve días"),
 ("2 dic 2026", True, "Empiezan a aplicarse las <b>prohibiciones nuevas del artículo 5</b> del Reglamento de "
  "IA, letras b bis) y b ter) y apartados 1 bis y 1 ter, según el artículo 113 en la redacción del Reglamento "
  "(UE) 2026/1744",
  "Quien distribuya o integre modelos generativos de imagen: el apartado 1 bis convierte <b>la ausencia de "
  "salvaguardias razonables</b> en práctica prohibida, con el tramo sancionador alto"),
 ("2 dic 2026", True, "Vence el plazo del catálogo de explotadas para CVE-2026-40217 en <b>BerriAI LiteLLM</b>",
  "Quien haya puesto una pasarela de modelos de lenguaje en producción. Es la primera entrada de "
  "infraestructura de IA del catálogo que llega con plazo"),
 ("4 dic 2026", True, "Cierra la manifestación de interés para <b>probar la plantilla de evaluación de impacto "
  "sobre los derechos fundamentales</b> del artículo 27 del Reglamento de IA, con acompañamiento de la Oficina "
  "de IA",
  "Responsables del despliegue de sistemas de alto riesgo del anexo III. Es gratis y es antes de que la "
  "plantilla sea obligatoria"),
 ("11 dic 2026", True, "Vence el hito del <b>artículo 35.2 del Reglamento de Ciberresiliencia</b> para que "
  "haya organismos notificados suficientes en la Unión. A dieciocho días, la propia página de política de la "
  "Comisión sigue diciendo que los listará «cuando estén disponibles»",
  "Fabricantes de producto con elementos digitales. Léase bien antes de venderlo: es obligación <b>de medios</b> "
  "y <b>de los Estados</b>, medida en <b>agregado de la Unión</b>, no un cupo por país. Pero para producto "
  "<b>crítico del anexo IV</b>, donde el organismo notificado es obligatorio, hoy no hay vía de tercero"),
 ("22 dic 2026", True, "Vence el mes de la <b>disposición transitoria segunda, apartado 4, del Real Decreto "
  "1032/2026</b> para solicitar el informe del Ministerio que suspende los plazos de los proyectos europeos de "
  "soberanía digital. <b>Aviso: es cómputo propio</b> de fecha a fecha conforme al artículo 30.4 de la Ley "
  "39/2015, no una fecha que el documento escriba",
  "Promotores de gigafactorías de IA y de supercomputadores. Y ojo al apartado 6 de esa misma disposición: ese "
  "régimen privilegiado <b>no exime del artículo 5</b>"),
 ("23 dic 2026", True, "<b>Sesiones constitutivas de las Cámaras</b>, a las diez horas, según el artículo 5 "
  "del Real Decreto 806/2026",
  "Es la frontera de lo posible por vía ordinaria: la transposición de NIS2 y de entidades críticas empieza de "
  "cero, con nuevo acuerdo del Consejo de Ministros, nueva publicación y nuevo plazo de enmiendas"),
 ("31 dic 2026", True, "Vence el primer hito de la hoja de ruta coordinada del <b>Grupo de Cooperación NIS</b> "
  "en criptografía postcuántica: hoja de ruta nacional establecida e inicio de la planificación y de los "
  "proyectos piloto de riesgo alto y medio",
  "Administraciones y entidades del ámbito del ENS. España cumple el primer elemento con seis semanas de "
  "margen, pero su propio calendario sitúa el segundo en mayo de 2027"),
 ("31 dic 2026", True, "Cierra la consulta EBA/CP/2026/18, normas técnicas de regulación sobre el marco de "
  "gestión del <b>riesgo operacional</b>",
  "Entidades de crédito. Es la vía por la que la pérdida por incidente llega al supervisor"),
 ("4 ene 2027", True, "Cierra la consulta EBA/CP/2026/19, normas técnicas de ejecución revisadas sobre "
  "decisiones conjuntas de requisitos prudenciales",
  "Grupos bancarios transfronterizos"),
 ("13 ene 2027", True, "Meta tiene que pedir consentimiento distinto y específico para la función de galería, "
  "explicar para qué sirve y cómo desactivarla, y mantenerla <b>desactivada por defecto incluso para quien ya "
  "la había autorizado</b>",
  "Cualquiera con aplicación móvil que pida permisos agrupados o active funciones por defecto: ese es el "
  "criterio que acaba de costar 805 millones"),
 ("15 ene 2027", True, "Cierran los comentarios al proyecto de <b>plantilla de evaluación de impacto sobre los "
  "derechos fundamentales</b> del artículo 27.5 del Reglamento de IA, abierto el 16 de noviembre",
  "Responsables del despliegue de alto riesgo y sus asesores. Lo que salga de aquí será <b>de uso "
  "obligatorio</b>, no un modelo orientativo"),
 ("30 ene 2027", False, "Entra en aplicación el <b>marco revisado de Solvencia II</b>",
  "Aseguradoras. Es la fecha que ordena su trimestre, por delante de cualquier hito de DORA"),
 ("finales ene 2027", False, "Lanzamiento de la <b>prueba de resistencia de toda la Unión de 2027</b> de la "
  "EBA, con publicación de escenarios",
  "Entidades de crédito participantes. Lleva por primera vez módulo climático y <b>sigue sin módulo ciber</b>"),
 ("feb 2027", False, "Recogida anual del <b>Cuestionario de Riesgo TI</b> del Banco Central Europeo, ampliada "
  "desde septiembre de 2026 por la carta al sector de 7 de julio",
  "Entidades significativas del Mecanismo Único de Supervisión. Es un plazo real y poco difundido: la prórroga "
  "está en la misma carta que fijó el 31 de octubre para los planes de IA"),
 ("12 feb 2027", False, "Meta tiene que comunicar al regulador italiano las medidas adoptadas, noventa días "
  "desde la resolución de 13 de noviembre",
  "Seguimiento del caso que ha roto la ventanilla única por la vía de privacidad electrónica"),
 ("13 feb 2027", False, "MTCH, la sociedad de Tinder, tiene que adecuar su herramienta de descarga de datos, "
  "tres meses desde la decisión de la autoridad irlandesa",
  "Cualquiera con un portal de autoservicio de derechos del artículo 15, que son casi todos los grandes"),
 ("22 feb 2027", False, "Vencen los <b>tres meses</b> de las disposiciones transitorias tercera y cuarta del "
  "Real Decreto 1032/2026: las solicitudes de acceso y conexión en tramitación y las suspendidas por concurso "
  "de capacidad que no acrediten los requisitos <b>se denegarán</b>, previo requerimiento y audiencia. Cómputo "
  "propio de fecha a fecha",
  "Promotores de centros de datos con solicitud viva. <b>No tome los plazos de la nota de prensa del "
  "Gobierno</b>, que dice seis meses para los expedientes en tramitación: el articulado dice tres"),
 ("24 may 2027", False, "Vencen los <b>seis meses</b> de la disposición transitoria quinta del Real Decreto "
  "1032/2026 para los proyectos con permisos otorgados y no conectados, <b>excluidos los requisitos del "
  "artículo 5</b>. Transcurridos, <b>caducan los permisos de acceso y conexión y se ejecutan las garantías "
  "depositadas</b>. Vence en sábado y se prorroga al primer día hábil",
  "Promotores con permiso otorgado y obra sin acoplar. Es el único plazo del real decreto con consecuencia "
  "patrimonial automática"),
 ("31 may 2027", False, "Primer hito de la <b>hoja de ruta nacional de criptografía postcuántica</b> del CCN: "
  "gobernanza, políticas, <b>inventario inicial de activos criptográficos</b> y clasificación de casos de uso, "
  "más los proyectos piloto de riesgo alto y medio <b>planificados</b>",
  "Sector público y privado. Y hay que decirlo con el documento delante: la hoja de ruta declara que <b>no crea "
  "por sí misma obligaciones jurídicas</b>, y en el ENS será exigible en la medida en que lo recoja su "
  "normativa reguladora"),
 ("22 nov 2027", False, "Vencen los <b>doce meses</b> de la disposición transitoria quinta del Real Decreto "
  "1032/2026 para que los proyectos con permisos otorgados y no conectados que vayan a alojar sistemas de "
  "categoría ALTA se adapten al <b>artículo 5.2</b> y presenten la declaración responsable del <b>5.5</b>",
  "Centros de datos con clientes del sector público. Asimetría deliberada que conviene conocer: incumplir esto "
  "<b>no caduca los permisos ni ejecuta garantías</b>, pasa al control posterior del artículo 5.6"),
 ("2 dic 2027", False, "Aplicación del alto riesgo del artículo 6.2 y del anexo III del Reglamento de IA, y "
  "con ello la obligación de evaluación de impacto sobre derechos fundamentales del artículo 27",
  "Quien vaya a ser responsable del despliegue de sistemas del anexo III"),
 ("11 dic 2027", False, "Aplicación general del <b>Reglamento de Ciberresiliencia</b>, artículo 71.2. Y ojo al "
  "artículo 69.3: las obligaciones del artículo 14 alcanzan a <b>todos los productos comercializados antes</b> "
  "de esa fecha, no solo a los nuevos. La guía de la Comisión de esta semana lo confirma en su apartado 210",
  "Todo fabricante, importador y distribuidor de producto con elementos digitales"),
 ("2 ago 2028", False, "Aplicación del alto riesgo del artículo 6.1 y del anexo I del Reglamento de IA",
  "Fabricantes de producto regulado que incorpore IA"),
 ("2 ago 2030", False, "Adecuación de los sistemas de IA de alto riesgo destinados a ser usados por "
  "autoridades públicas, artículo 111.2 en su nueva redacción",
  "Administraciones públicas y sus proveedores"),
 ("31 dic 2030", False, "Horizonte de la hoja de ruta del CCN para la migración postcuántica de los servicios "
  "y casos de uso de <b>riesgo alto</b>",
  "Sector público y privado. El documento lo llama horizonte y dice que se priorizará, no que se cumplirá"),
 ("31 dic 2035", False, "Horizonte de la hoja de ruta del CCN para la migración postcuántica de los sistemas "
  "de <b>riesgo medio</b> y, en lo técnica y económicamente viable, de los de <b>riesgo bajo</b>",
  "Sector público y privado"),
]

TITS = {
 "es":  "El recurso por NIS2 sale del anonimato con sus cifras y España pasa a tener dos asuntos en Luxemburgo, "
        "mientras un real decreto de soberanía digital de centros de datos entra en vigor el domingo",
 "eu":  "La Comisión publica en el Diario Oficial su primera guía del Reglamento de Ciberresiliencia, llegan "
        "las dos primeras normas europeas del CRA sin presunción de conformidad, y NIS2 está siendo modificada",
 "fin": "El supervisor bancario escribe que el 96 por ciento de las entidades significativas tiene riesgo "
        "medio-alto en TIC y culpa expresamente a la implantación de DORA, y la lista de proveedores críticos "
        "cumple 370 días sin actualizar",
 "std": "La ISO publica de verdad la 27028 el 11 de noviembre, diecisiete normas cambian de etapa en una semana "
        "y aparece la que dará formato a la notificación de incidentes de IA",
 "ai":  "La Oficina de IA saca a consulta la plantilla obligatoria de evaluación de impacto en derechos "
        "fundamentales, y dos obligaciones del Reglamento vencen el 2 de diciembre",
 "thr": "Un día cero de vCenter llevaba explotándose desde principios de septiembre y parchear la otra no "
        "protegía, y el fallo de Java resulta ser un problema de inventario y no de parcheo",
}

# (seccion, marcas, prioritario, titular, que_cambia, por_que, que_leer, aviso)
ITEMS = []

ITEMS += [

("es", f"Seguimiento del incumplimiento · a {FECHA_TXT}", True,
 f"El recurso por NIS2 ya tiene número de asunto y cuantías: España pasa a tener <b>dos</b> asuntos abiertos en "
 f"Luxemburgo, con {DOS_EUR} euros pedidos entre los dos y {DOS_DIARIO} euros más cada día",
 f"Este bloque va todas las semanas, se haya movido algo o no. Esta vez se ha movido, y es lo más importante que "
 f"ha dado desde que existe. El <b>16 de noviembre de 2026</b> el Diario Oficial publicó el aviso del "
 f"<b>asunto {NIS2_ASUNTO}, Comisión Europea contra Reino de España</b>, recurso interpuesto el <b>1 de octubre "
 f"de 2026</b> por incumplimiento del <b>artículo 41 de la Directiva (UE) 2022/2555</b>, con base en los "
 f"artículos 258 párrafo segundo y 260.3 del Tratado. Pide <b>{NIS2_DIARIO} euros diarios</b> a tanto alzado o "
 f"un mínimo de <b>{NIS2_MINIMO}</b>, el más elevado de los dos, y una multa coercitiva de "
 f"<b>{NIS2_COERC} euros diarios</b> desde la sentencia y hasta que España notifique la transposición. "
 f"Cronología del propio aviso: carta de emplazamiento del <b>27 de noviembre de 2024</b> y dictamen motivado "
 f"del <b>7 de mayo de 2025</b>. Con esto, el contador deja de tener un hueco: a día de hoy han pasado "
 f"<b>{NIS2_DIAS} días</b> desde que venció el plazo del 17 de octubre de 2024, lo que da <b>{NIS2_EUR} euros</b> "
 f"en NIS2 y <b>{CER_EUR} euros</b> en el <b>C-616/26</b> de entidades críticas, cuyas cifras se han "
 f"reverificado hoy en su propio aviso. <b>Total: {DOS_EUR} euros</b>, y el delta semanal pasa de "
 f"{CER_SEMANA} a <b>{DOS_SEMANA} euros</b>.",
 f"Porque es el argumento con el que se explica a un consejo por qué un real decreto-ley es probable, y esta "
 f"semana ha ganado exactamente el doble de fuerza. Las dos cautelas de siempre, que protegen a quien repita la "
 f"cifra: es <b>lo pedido por la Comisión, no lo impuesto</b>, y el tanto alzado es <b>el importe más elevado de "
 f"los dos</b>, no la suma del diario y del mínimo. Y la que convierte el dato en incentivo: <b>el contador se "
 f"detiene al transponer, no al dictarse sentencia</b>. Las dos comprobaciones obligatorias de cada lunes, "
 f"hechas y con prueba de control superada. Primera: <b>sigue sin haber sentencia, conclusiones ni auto</b> en "
 f"ninguno de los dos asuntos, barridos los once tipos documentales para los dos números y con prueba de "
 f"control sobre asuntos de 2021 a 2023 que sí devuelven sentencia, conclusiones y aviso de sentencia; el "
 f"registro del propio Tribunal da los dos como <b>pendientes</b> y con un único documento cada uno, su aviso de "
 f"recurso. Segunda, que ya no es pregunta: el barrido de los <b>1.321 avisos de asunto nuevo</b> publicados en "
 f"2026, de los que <b>49</b> son por incumplimiento con directiva indexada más dos sin indexar abiertos a mano, "
 f"devuelve ahora <b>tres</b> que invocan la Directiva 2022/2555, y no cero: los de Irlanda, España y Francia. "
 f"Y la comparación europea, que sitúa la cifra española: Irlanda {IE_DIARIO} diarios con mínimo de "
 f"{IE_MINIMO}, España {NIS2_DIARIO} con {NIS2_MINIMO}, Francia {FR_DIARIO} con {FR_MINIMO}. El aviso irlandés "
 f"aclara de paso una duda razonable: el mínimo es <b>una cifra fija por Estado</b>, no por directiva, y por eso "
 f"España repite el mismo mínimo en los dos asuntos. Lo estructural no ha cambiado: barrido el registro europeo "
 f"de medidas nacionales de ejecución, <b>305 medidas de NIS2 de 25 Estados</b> y <b>221 de entidades críticas "
 f"de 24</b>, y <b>España no aparece en ninguna de las dos</b>. Es el único Estado ausente de las dos listas a "
 f"la vez. La última notificación de NIS2 de cualquier Estado sigue siendo la de Hungría del 21 de octubre y la "
 f"de entidades críticas la de Dinamarca del 1 de octubre: <b>cero notificaciones nuevas en la ventana</b>. "
 f"Prueba de control del campo, porque un cero falso aquí sería grave: la misma consulta sobre la primera NIS de "
 f"2016 devuelve 225 medidas de 28 Estados <b>e incluye a España con una</b>, notificada en septiembre de 2018. "
 f"El cero español no es un artefacto.",
 'El aviso del asunto nuevo en el <a href="http://data.europa.eu/eli/C/2026/5893/oj" @L>Diario Oficial, serie C, '
 'C/2026/5893 de 16 de noviembre de 2026</a>, con las tres cifras leídas en su texto, y el del '
 '<a href="http://data.europa.eu/eli/C/2026/3986/oj" @L>C-616/26, C/2026/3986 de 3 de agosto</a>, reverificado '
 'hoy. Los dos asuntos paralelos, para la comparación: '
 '<a href="http://data.europa.eu/eli/C/2026/5892/oj" @L>C-1076/26, Irlanda</a> y '
 '<a href="http://data.europa.eu/eli/C/2026/5894/oj" @L>C-1089/26, Francia</a>.',
 "Tres cautelas de método y una de aritmética. La primera, sobre el alcance de los ceros judiciales: el "
 "repositorio europeo es concluyente para <b>documentos publicados</b>, pero <b>curia.europa.eu no es "
 "consultable de forma automatizada</b> y su calendario judicial deniega el acceso, de modo que <b>una vista o "
 "una fecha de sentencia señaladas y no publicadas no se verían desde aquí</b>. Queda declarado. La segunda, "
 "sobre literalidad: el aviso español de NIS2 computa los días «entre la fecha límite de transposición» y los "
 "de Irlanda y Francia «el día siguiente a la expiración del plazo». Es una divergencia real de un día en la "
 "redacción, y aquí se publica <b>la lectura conservadora</b>, la que da la cifra menor. La tercera, sobre "
 "fechas que no coinciden: la nota de prensa de la Comisión del 8 de julio data la carta de emplazamiento el "
 "<b>28</b> de noviembre de 2024 y el aviso del Diario Oficial dice <b>27</b>. Manda el aviso, que es la fuente "
 "procesal. Y la de aritmética, porque es la clase de detalle que se cuela: las dos multas coercitivas difieren "
 "en exactamente un diez por ciento, {CER_COERC} frente a {NIS2_COERC}, mientras el diario y el mínimo "
 "coinciden. <b>Ninguno de los dos avisos explica el cálculo</b>, no mencionan coeficiente de gravedad ni de "
 "duración. La diferencia se enuncia; no se interpreta."
 .replace("{CER_COERC}", CER_COERC).replace("{NIS2_COERC}", NIS2_COERC)),

("es", "Real Decreto 1032/2026 · Centros de datos y ENS", True,
 "El Gobierno en funciones impone por real decreto requisitos de soberanía digital a los centros de datos que "
 "alojen sistemas ENS de categoría alta, sin umbral de potencia, con el titular del centro como obligado, y lo "
 "pone en vigor el domingo",
 "El <b>20 de noviembre de 2026</b>, un <b>Consejo de Ministros extraordinario</b> aprobó el <b>Real Decreto "
 "1032/2026</b>, de requisitos de sostenibilidad energética, medioambiental y de resiliencia y soberanía digital "
 "de los centros de datos. Se publicó el 21 y, por su disposición final séptima, <b>entró en vigor el 22 de "
 "noviembre</b>. El interés está en su <b>artículo 5</b>. El disparador es alojar «sistemas de información de "
 "categoría ALTA conforme al anexo I del Real Decreto 311/2022», y el preámbulo lo acota a sistemas <b>del "
 "sector público</b>; los que traten información clasificada quedan fuera y se rigen por su normativa "
 "específica. El <b>sujeto obligado es el titular del centro de datos</b>, literalmente y a propósito: el resto "
 "de la norma se aplica a la entidad operadora o, en su defecto, al titular, y el artículo 5 va <b>siempre al "
 "titular</b>. Las condiciones del apartado 2: los <b>datos de contenido</b>, los derivados del uso del "
 "servicio, los registros de actividad que los incorporen y sus <b>réplicas y copias de seguridad</b> no pueden "
 "tratarse, almacenarse ni transferirse fuera de la Unión o del Espacio Económico Europeo, salvo régimen "
 "equivalente establecido por norma de la Unión; <b>metadatos y telemetría quedan expresamente fuera</b> de esa "
 "prohibición. Administración, soporte o mantenimiento desde terceros países <b>solo cuando sean técnicamente "
 "imprescindibles</b>, definido como que no puedan hacerse desde la Unión «con un nivel equivalente de "
 "funcionalidad, seguridad y continuidad», con traza de la operación y de la identidad de quien la realiza "
 "<b>conservada al menos cinco años</b> a disposición del Ministerio para la Transformación Digital y de la "
 "Función Pública, y sin copias persistentes fuera. Y medidas frente a solicitudes de acceso de autoridades de "
 "terceros países, por remisión al <b>artículo 48 del RGPD</b> para datos personales y al <b>artículo 32 del "
 "Reglamento (UE) 2023/2854</b> para los no personales, sin perjuicio del <b>artículo 46 bis de la Ley "
 "40/2015</b>.",
 "Porque es la primera norma española que convierte la categoría ALTA del ENS en una <b>obligación de "
 "localización de datos y de control de accesos remotos exigible al proveedor de alojamiento</b>, y no al "
 "organismo público titular del sistema. Y porque el detalle que decide el alcance es el que más se va a contar "
 "mal: <b>el artículo 5 no tiene umbral de potencia</b>. El resto del real decreto se aplica a centros de 10 MW "
 "o más y el artículo 13 a 500 kW o más, pero el artículo 2.1 arranca el párrafo con «<b>Sin perjuicio de lo "
 "previsto en el apartado 3 y en el artículo 5</b>», y la referencia del Gobierno lo dice sin rodeos: «se "
 "aplicarán con independencia de la potencia del centro, porque el riesgo no depende de su tamaño, sino de la "
 "criticidad de los sistemas públicos alojados». Dicho con precisión, porque «cualquier centro de datos» sería "
 "excesivo: el perímetro subjetivo lo fija el artículo 2.1, los centros que <b>hayan solicitado o vayan a "
 "solicitar</b> permisos de acceso y conexión conforme al Real Decreto 1183/2020, con las exclusiones del 2.4. "
 "Lo accionable, y es trabajo contractual inmediato: el <b>apartado 3</b> obliga a meter en los contratos la "
 "obligación del cliente de <b>comunicar que un sistema es de categoría ALTA</b> antes del alojamiento y ante "
 "cualquier modificación, y a <b>trasladar las condiciones a clientes, proveedores y subcontratistas "
 "directos</b>. Hay puerto seguro para lo ajeno al control propio, pero con condición: en esos casos hay que "
 "comunicarlo al Ministerio en <b>diez días</b> desde que se conoce, y «el incumplimiento que persista una vez "
 "transcurrido dicho plazo será imputable al sujeto obligado». Y hay un gatillo que cambia la planificación: "
 "las condiciones del apartado 2 <b>no son exigibles hasta que se comunique al sujeto obligado que alguno de sus "
 "sistemas es de categoría ALTA</b>.",
 'El <a href="https://www.boe.es/boe/dias/2026/11/21/pdfs/BOE-A-2026-24439.pdf" @L>Real Decreto 1032/2026 en el '
 'BOE</a>, y en particular su artículo 5 y las disposiciones transitorias tercera, cuarta y quinta, que son las '
 'que llevan los plazos. La <a href="https://www.lamoncloa.gob.es/consejodeministros/referencias/Paginas/2026/'
 '20261120-referencia-rueda-de-consejo-ministros-ext.aspx" @L>referencia del Consejo de Ministros '
 'extraordinario del 20 de noviembre</a>, útil para el encuadre político y <b>no para los plazos</b>.',
 "Cuatro avisos, y los cuatro salieron del pase de verificación. Uno: <b>sí hay régimen sancionador</b>, es el "
 "artículo 10, y no crea tipos propios sino que remite, y para soberanía digital remite específicamente al "
 "<b>Real Decreto-ley 7/2026, de 20 de marzo</b>. Quien vaya a hablar de cuantías tiene que ir a ese cuadro "
 "sancionador, que aquí no se ha leído, y mientras no lo lea no debe citar importes. Dos: <b>no tome los plazos "
 "de la nota de prensa</b>. La referencia del Gobierno dice que los proyectos «en tramitación» tienen seis "
 "meses, y el articulado dice tres para las solicitudes en tramitación y tres para las suspendidas por "
 "concurso; los seis meses son para los permisos otorgados y no conectados, que no están en tramitación. La "
 "nota está mal y el articulado manda. Tres: la exclusión de metadatos es <b>deliberadamente estrecha y viene "
 "con cláusula antielusión</b>. El artículo 3 limita la exclusión a los metadatos «relativos a la gestión "
 "técnica del servicio» y cierra diciendo que los datos de contenido conservan esa consideración «aunque se "
 "incorporen total o parcialmente a registros de actividad, metadatos o datos de telemetría, o se presenten "
 "como tales», y que <b>su cifrado no modifica dicha consideración</b>. No se puede reetiquetar contenido como "
 "telemetría ni cifrarlo para sacarlo de la Unión. Y cuatro: la palabra «extraordinario» <b>no aparece en el "
 "BOE</b>, que solo dice «su reunión del día 20 de noviembre de 2026»; el carácter extraordinario consta en la "
 "referencia de La Moncloa. Cítese de ahí."),

("es", "CCN · Criptografía postcuántica", False,
 "El Centro Criptológico Nacional publica la hoja de ruta nacional de transición postcuántica, con tres "
 "horizontes fechados, y cumple el hito europeo del 31 de diciembre con seis semanas de margen",
 "Publicada el <b>19 de noviembre de 2026</b> según el aviso del CCN-CERT. El documento solo se data a sí mismo "
 "como «noviembre de 2026», sin día. Fija tres horizontes: <b>antes del 31 de mayo de 2027</b>, gobernanza, "
 "políticas, <b>inventario inicial de activos criptográficos</b> y clasificación de los servicios o casos de uso "
 "del alcance, más los proyectos piloto de riesgo alto y medio <b>planificados</b>; <b>el 31 de diciembre de "
 "2030</b> como horizonte de migración de los casos de uso de <b>riesgo alto</b>; y <b>hasta el 31 de diciembre "
 "de 2035</b> la transición de los de <b>riesgo medio</b> y, «en la medida técnica y económicamente viable», "
 "también los de <b>riesgo bajo</b>. Se proyecta sobre sector público y privado, se coordina con el ENS, y "
 "distingue plano nacional, con coordinación sectorial, indicadores, <b>contratación pública</b> y capacidad de "
 "evaluación, de plano organizativo, con política criptográfica, inventario, riesgo cuántico, pilotos, migración "
 "y criptoagilidad. Sitúa el ordenador cuántico criptográficamente relevante «entre 2030 y 2035». Y se "
 "autocalifica: es «la hoja de ruta nacional inicial» en el sentido de la hoja de ruta coordinada del <b>Grupo "
 "de Cooperación NIS</b>, alineada con la Recomendación (UE) 2024/1101.",
 "Porque es el primer calendario postcuántico español fechado, y porque convierte «inventario criptográfico» en "
 "un entregable con fecha a dieciocho meses y mete la criptoagilidad en pliegos de contratación pública. El "
 "encaje europeo es el dato que lo sitúa: la hoja de ruta del Grupo de Cooperación NIS pide a los Estados, "
 "<b>antes del 31 de diciembre de 2026</b>, dos cosas, establecer la hoja de ruta nacional e iniciar la "
 "planificación y los proyectos piloto de riesgo alto y medio. España cumple la primera con seis semanas de "
 "margen. En la segunda, y esto hay que decirlo porque un supervisor lo verá, <b>su propio calendario desplaza "
 "la planificación de los pilotos a mayo de 2027</b>, cinco meses después del hito europeo. Es un dato, no un "
 "reproche: el hito europeo es de la hoja de ruta coordinada y no de un reglamento.",
 'El aviso y el documento en el <a href="https://www.ccn.cni.es/es/actualidad-ccn/1411-el-centro-criptologico-'
 'nacional-publica-la-hoja-de-ruta-de-la-transicion-a-la-criptografia-postcuantica-en-espana" @L>portal del '
 'CCN</a>. El resumen ejecutivo y el apartado 5 son los que llevan las fechas y la declaración de no '
 'obligatoriedad.',
 "Aviso que decide cómo se vende esto, y es lo que devolvió el pase adversarial. El documento <b>niega "
 "expresamente su propia fuerza obligatoria</b>: «esta Hoja de Ruta no crea por sí misma obligaciones "
 "jurídicas, ya que las expresiones de carácter prescriptivo que contiene describen buenas prácticas o "
 "actuaciones recomendadas, salvo cuando reproduzcan una obligación directamente exigible», y en el ENS «sus "
 "contenidos serán exigibles en la medida en que los recoja su normativa reguladora». Y el modo verbal importa: "
 "a 31 de mayo de 2027 las cosas «<b>deberían</b> estar establecidas», no deberán; 2030 es «horizonte» y «se "
 "priorizará». El propio apartado 5 remata que «los plazos son horizontes máximos de planificación y podrán "
 "anticiparse». Publicar los tres hitos como plazos exigibles sería convertir una recomendación en obligación, "
 "que es justo el error que este boletín persigue en otros."),

("es", "CCN-STIC 861 y 862 · ENS", False,
 "Dos guías nuevas del ENS para IA ofensiva y amenaza cuántica, con criterios verificables para veinticinco y "
 "veintiséis medidas del anexo II, y el propio CCN avisa de que no crean obligaciones nuevas",
 "Publicadas el <b>17 de noviembre de 2026</b>. La <b>CCN-STIC 861</b>, de criterios de aplicabilidad de las "
 "medidas del ENS frente a la <b>IA ofensiva</b>, concreta criterios verificables para <b>25 medidas del anexo "
 "II</b> y una matriz de <b>once escenarios de riesgo</b>, tomando como referencia el informe CCN-CERT BP/36. La "
 "<b>CCN-STIC 862</b>, ante la <b>amenaza cuántica</b>, trae criterios para <b>26 medidas</b>, matriz de once "
 "escenarios y un <b>procedimiento de priorización en cinco pasos</b>.",
 "Porque dan por fin un mapeo verificable para auditoría de ENS en las dos materias de las que todo el mundo "
 "habla y nadie sabe auditar, y porque la 862 es el aterrizaje operativo de la hoja de ruta postcuántica de dos "
 "días después. La precisión que evita vender humo, y la pone el propio CCN: <b>ninguna de las dos guías "
 "modifica el catálogo de medidas ni su régimen de exigibilidad</b>. No son medidas nuevas, son criterios de "
 "aplicabilidad de las que ya había. Quien las presente como obligaciones ENS nuevas se equivoca y, peor, "
 "pierde el argumento bueno, que es el contrario: permiten demostrar cumplimiento de lo que ya era exigible "
 "frente a una amenaza que el cliente percibe como nueva.",
 'La <a href="https://www.ccn.cni.es/es/actualidad-ccn/1407-dos-nuevas-guias-que-refuerzan-la-aplicacion-del-'
 'ens-frente-a-la-ia-ofensiva-y-la-amenaza-cuantica" @L>nota del CCN con los enlaces a las dos guías</a>.',
 ""),

("es", "CCN-STIC 801 y 805 · ENS", False,
 "Se actualizan las dos guías que todo cliente del ENS tiene firmadas, la de responsabilidades y funciones y la "
 "de política de seguridad, y las dos incorporan un anexo de integración con protección de datos e IA",
 "La <b>CCN-STIC 801</b>, de responsabilidades y funciones en el ENS, reorganiza las responsabilidades en "
 "bloques de <b>gobierno, supervisión y operación</b>, refuerza el papel del órgano de dirección y del "
 "Responsable de la Seguridad <b>con recomendación de una función de control independiente</b>, sitúa los "
 "comités como órganos de apoyo que no desplazan la responsabilidad última, y añade un <b>anexo de integración "
 "normativa sobre protección de datos e inteligencia artificial</b>. La <b>CCN-STIC 805</b>, de política de "
 "seguridad de la información, separa requisitos normativos, pautas y recomendaciones <b>identificando qué es "
 "obligatorio y qué recomendable</b>, refuerza gestión de riesgos y control, con mejora continua, terceros, "
 "auditorías y sanciones por incumplimiento, y precisa aprobación, difusión y contratación, <b>incluidos los "
 "límites de la aceptación de riesgos</b>.",
 "Porque son los dos documentos que cualquier cliente con ENS tiene aprobados y firmados, de modo que quien los "
 "tenga conforme a las versiones anteriores tiene trabajo de revisión encima de la mesa. Y porque el anexo de "
 "integración es munición directa: conecta el cuadro de responsabilidades del ENS con el estatuto del delegado "
 "de protección de datos que la AEPD publicó dos días después y con el Reglamento de IA, que es exactamente la "
 "pregunta que hace un comité de dirección cuando ve tres marcos a la vez.",
 'La <a href="https://www.ccn.cni.es/es/actualidad-ccn/1408-actualizadas-las-guias-sobre-politica-de-seguridad-'
 'de-la-informacion-y-responsabilidades-y-funciones-en-el-ens" @L>nota del CCN</a>, con los enlaces a las dos '
 'guías revisadas.',
 "Trampa de fecha en origen, y se declara porque es del tipo que ya ha costado una pasada: el listado y el "
 "campo del gestor de contenidos dicen «18 Noviembre 2026», y el <b>cuerpo del propio documento declara 19 de "
 "noviembre</b>. Por la regla del boletín manda el cuerpo. Dentro de la ventana en cualquier caso."),

("es", "CCN-STIC 890 · Perfil de cumplimiento", False,
 "El perfil de cumplimiento por el que entran al ENS las entidades locales y las pymes se amplía a entornos "
 "convergentes de tecnología de la información y de operación, y se declara alineado con NIS2 y con IEC 62443",
 "Publicado el <b>20 de noviembre de 2026</b>, hecho <b>en colaboración con el Centro de Ciberseguridad "
 "Industrial</b>. Amplía el alcance del Perfil de Cumplimiento Específico de Requisitos Fundamentales de "
 "Seguridad a entornos <b>IT, OT e IoT</b> convergentes. Parte de un análisis de amenazas que nombra "
 "ransomware, compromiso de cadena de suministro, accesos remotos no autorizados, explotación de "
 "vulnerabilidades y movimiento lateral entre redes, y <b>tiene en cuenta expresamente la Directiva NIS2 y la "
 "norma IEC 62443</b>. Define una Declaración de Aplicabilidad específica que selecciona y adapta medidas del "
 "ENS, con énfasis en inventario y ciclo de vida de activos, <b>segmentación de redes y separación de "
 "flujos</b>, identidad y accesos, protección de sistemas operacionales y dispositivos conectados, gestión de "
 "vulnerabilidades y cambios, continuidad, monitorización y <b>protección de la cadena de suministro</b>.",
 "Porque el primer escalón de conformidad del ENS, que es la vía por la que entran ayuntamientos y empresas "
 "pequeñas, ya cubre OT e IoT. Es el gancho directo para vender adecuación al ENS a un cliente industrial y a "
 "una entidad local con SCADA de agua, alumbrado o residuos, y lo es con dos referencias que el cliente "
 "reconoce, NIS2 e IEC 62443, sin tener que montarle un proyecto de norma internacional desde cero.",
 'La <a href="https://www.ccn.cni.es/es/actualidad-ccn/1412-el-ccn-amplia-el-alcance-del-perfil-de-cumplimiento-'
 'de-requisitos-fundamentales-de-seguridad-para-entornos-convergentes-it-ot" @L>nota del CCN</a>, con los '
 'enlaces a las guías 890, 890A y 890C.',
 "Inconsistencia interna del propio documento, declarada en lugar de resuelta: el cuerpo dice que actualiza el "
 "perfil «para Entidades Locales (<b>CCN-STIC 890</b>) y para Entidades de menor tamaño (CCN-STIC 890C)», "
 "mientras la lista de enlaces de la misma nota llama <b>890A</b> a la de entidades locales y <b>890</b> a la "
 "guía general. No se resuelve por el cuerpo: cítese cada número con su enlace."),

("es", "AEPD · Estatuto del delegado de protección de datos", False,
 "La Agencia publica el documento más citable del año para la pregunta de si el responsable de seguridad puede "
 "ser delegado de protección de datos, y lo pone por escrito: puede generar conflicto",
 "Publicado el <b>19 de noviembre de 2026</b>. Su naturaleza la declara el propio texto y es determinante: «no "
 "tiene carácter normativo ni crea obligaciones nuevas», interpreta las garantías de los <b>artículos 37 a 39 "
 "del RGPD y 34 a 37 de la LOPDGDD</b>. Se apoya en las sentencias del Tribunal de Justicia <b>Leistritz, "
 "X-FAB Dresden y KISA</b> y en una <b>sentencia de la Audiencia Nacional de 18 de marzo de 2026</b>, y responde "
 "a la acción coordinada europea sobre delegados. Exige designación formal, documentada, aprobada al más alto "
 "nivel y comunicada a la autoridad, a la plantilla y a los interesados, con <b>carta de misión</b> recomendada. "
 "Desarrolla la independencia en cuatro dimensiones: funcional, jerárquica, <b>económica, sin retribuciones "
 "variables que puedan condicionar su objetividad</b>, y organizativa. Precisa que «el RGPD no impone un modelo "
 "de informe ni una memoria anual» y que la garantía frente al cese «no equivale a una inamovilidad absoluta», "
 "aunque la LOPDGDD la refuerza para el delegado interno, que no puede ser removido ni sancionado salvo "
 "<b>dolo o negligencia grave</b>.",
 "Por la lista de puestos. La Agencia no establece incompatibilidades automáticas y pide análisis caso por "
 "caso, pero enumera los que <b>pueden</b> generar conflicto: alta dirección con funciones operativas, "
 "<b>responsable de seguridad de la información</b>, responsable del canal del informante, y responsables de "
 "datos o de <b>inteligencia artificial con poder de decisión</b>. Y los potencialmente compatibles si no "
 "deciden sobre fines y medios: asesoría jurídica, cumplimiento, auditoría interna y transparencia. Señala "
 "además como situaciones de riesgo la representación legal de la organización, el <b>delegado externo que actúa "
 "a la vez como encargado</b>, la acumulación excesiva de clientes y la insuficiencia de recursos. Dos cosas "
 "accionables esta semana: revisar si el delegado tiene retribución variable, que es un arreglo de contrato y de "
 "plan de incentivos, y revisar los despachos que prestan servicio de delegado externo siendo a la vez "
 "encargados del tratamiento.",
 'La <a href="https://www.aepd.es/prensa-y-comunicacion/notas-de-prensa/aepd-publica-el-estatuto-del-delegado-'
 'proteccion-datos-independencia-garantias" @L>nota de la AEPD</a> y el '
 '<a href="https://www.aepd.es/guias/estatuto-dpd-orientaciones-actuacion-independencia-garantias-conflictos.pdf"'
 ' @L>documento completo</a>. La Agencia anuncia dos complementos: buenas prácticas de conflictos de intereses '
 'y un análisis de la relación entre las funciones del delegado y las responsabilidades de IA.',
 ""),

("es", "Diputación Permanente · Convalidación", True,
 "Con las Cortes disueltas, la Diputación Permanente convalidó siete reales decretos-leyes en una sola sesión, "
 "y el mismo Consejo de Ministros que aprobó el real decreto de centros de datos aprobó dos más: el vehículo "
 "funciona de extremo a extremo y ninguno es de ciberseguridad",
 "El <b>18 de noviembre de 2026</b> la <b>Diputación Permanente del Congreso</b> acordó convalidar, «de "
 "conformidad con lo dispuesto en el artículo 86.2 de la Constitución», <b>siete reales decretos-leyes</b>, del "
 "30/2026 al 36/2026, publicados en el BOE del 20 de noviembre como siete resoluciones correlativas. Las "
 "materias: apoyo financiero a Ceuta, acción protectora de la Seguridad Social, víctimas del accidente "
 "ferroviario de Urda, la DANA de octubre, seguridad operacional ferroviaria, familias monoparentales y reforma "
 "del sistema de dependencia. Dos días después, el Consejo de Ministros extraordinario del <b>20 de "
 "noviembre</b> aprobó, además del Real Decreto 1032/2026, el <b>Real Decreto-ley 40/2026</b>, de impulso a la "
 "competitividad y la <b>soberanía tecnológica</b> en el ámbito científico, que crea la Comisión "
 "Interministerial de Ciencia, Tecnología e Innovación para la Autonomía Estratégica y define los proyectos "
 "estratégicos por referencia, entre otras materias, a la «protección de infraestructuras críticas, "
 "ciberseguridad» y la «resiliencia del Estado, continuidad de servicios esenciales».",
 "Porque cierra en fuente primaria la discusión sobre si se puede transponer estando disueltas las Cortes. El "
 "<b>artículo 21.5.b) de la Ley 50/1997</b> prohíbe al Gobierno en funciones «presentar proyectos de ley al "
 "Congreso de los Diputados o, en su caso, al Senado», y el 21.6 deja en suspenso las delegaciones "
 "legislativas. Pero <b>nada de eso alcanza al real decreto-ley ni al real decreto reglamentario</b>, y esta "
 "semana se ha visto el ciclo completo en funcionamiento: dictado por el Gobierno en funciones y convalidado "
 "por la Diputación Permanente, siete veces en una sesión, más dos reales decretos-leyes nuevos y un real "
 "decreto reglamentario dos días después. La lectura para un cliente, dicha sin estridencia porque el dato se "
 "sostiene solo: el instrumento existe, está probado, se ha usado ocho veces en una semana, y <b>ninguna de las "
 "ocho ha sido para transponer NIS2 ni entidades críticas</b>, mientras los dos contadores de Luxemburgo suman "
 "{DOS_DIARIO} euros al día. Que no se haya usado es una decisión, no un impedimento."
 .replace("{DOS_DIARIO}", DOS_DIARIO),
 'Las siete resoluciones de 18 de noviembre de 2026 en el <a href="https://www.boe.es/boe/dias/2026/11/20/" @L>'
 'BOE del 20 de noviembre</a>, con la misma fórmula del artículo 86.2 en las siete, y el '
 '<a href="https://www.boe.es/buscar/act.php?id=BOE-A-1997-25336" @L>artículo 21 de la Ley 50/1997, del '
 'Gobierno</a>, cuyo apartado 5 letra b) es el que cierra la vía del proyecto de ley.',
 ""),

("es", "AVPD · Vulnerabilidad y brecha", False,
 "La autoridad vasca es la única de las tres españolas que se pronunciaron sobre el fallo de Java en cuarenta y "
 "ocho horas que lo traduce a obligación del RGPD, y traza la frontera con precisión aprovechable",
 "El <b>19 de noviembre de 2026</b>, según los metadatos de la propia página, la Agencia Vasca de Protección de "
 "Datos publicó un aviso sobre <b>CVE-2026-114938</b>, la vulnerabilidad crítica del decodificador Base64 de "
 "OpenJDK, recomendando a responsables y encargados del sector público vasco revisar sus entornos Java y "
 "actualizar. El párrafo que importa dice que la vulnerabilidad <b>no es, por sí misma, una brecha de datos "
 "personales</b>, pero que si su explotación ha causado pérdida, alteración, destrucción, comunicación o acceso "
 "no autorizado a datos personales, <b>hay que analizar el riesgo para los derechos y libertades y, en su caso, "
 "notificar a la autoridad de control y comunicar a los afectados</b>. Está publicado solo en euskera.",
 "Porque es la doctrina más limpia y más reciente de una autoridad española sobre una frontera que se cruza mal "
 "en los dos sentidos, y se puede oponer tanto al cliente que notifica por defecto ante cualquier aviso de "
 "vulnerabilidad como al que no notifica nunca. Y porque el nexo que nadie está uniendo es llamativo: <b>tres "
 "autoridades españolas se pronunciaron sobre el mismo CVE en cuarenta y ocho horas</b>, el INCIBE-CERT con su "
 "aviso de productos de Oracle del 18, el CCN-CERT con el AV 05/26 del 18 y la autoridad vasca con este del 19, "
 "y <b>solo la vasca lo traduce a obligación de protección de datos</b>. Las otras dos se quedan en el parcheo.",
 'El <a href="https://www.avpd.eus/albistea/2026/zaurgarritasun-kritikoa-openjdkren-base64-deskodetzailean/'
 'webavpd01-content/eu/" @L>aviso de la Agencia Vasca de Protección de Datos</a>, en euskera. El dominio '
 'correcto es <b>www.avpd.eus</b>: el antiguo sirve la misma cáscara de aplicación para cualquier ruta y produce '
 'falsos positivos de fecha.',
 ""),
]

ITEMS += [

("eu", "Comunicación C/2026/6013 · Guía del CRA", True,
 "La Comisión publica en el Diario Oficial su primera guía interpretativa del Reglamento de Ciberresiliencia, y "
 "trae dos puntos que cambian planificación: el periodo de soporte no es un mínimo de cinco años y el deber de "
 "notificar ya alcanza al parque instalado",
 "Publicada el <b>17 de noviembre de 2026</b> en el Diario Oficial, serie C, como <b>C/2026/6013</b>, al amparo "
 "del <b>artículo 26.1 del Reglamento (UE) 2024/2847</b>. Es <b>no vinculante</b> y lo dice: «una interpretación "
 "autorizada del CRA solo puede darla el Tribunal de Justicia». Viene de la consulta pública del 3 de marzo al "
 "13 de abril de 2026 y de las preguntas frecuentes de diciembre de 2025. Cubre ámbito de aplicación y puesta a "
 "disposición en el mercado, el software como producto con elementos digitales, el software libre y de código "
 "abierto y la figura del administrador, las modificaciones sustanciales y los recambios, el periodo de "
 "soporte, los productos importantes y críticos, la evaluación de riesgos y la integración de componentes, el "
 "tratamiento remoto de datos, las obligaciones de notificación y gestión de vulnerabilidades, y la interacción "
 "con otra legislación.",
 "Por dos apartados concretos. El <b>126</b>, sobre periodo de soporte: el mínimo de cinco años del artículo "
 "13.8 «opera únicamente como salvaguardia», y si la vida útil esperada del producto es menor, el soporte es "
 "igual a esa vida útil. Es decir, una obligación <b>calibrada por producto</b> y no un plazo fijo, lo que "
 "obliga a documentar la vida útil esperada producto a producto en lugar de poner cinco años en todo el "
 "catálogo. Y el <b>210</b>, sobre notificación, que es el que más duele: el artículo 14 se aplica <b>desde el "
 "11 de septiembre de 2026 a todos los productos en ámbito, incluidos los puestos en el mercado antes del 11 de "
 "diciembre de 2027</b>, y <b>sigue aplicándose después de que acabe el periodo de soporte</b>, a diferencia de "
 "la gestión de vulnerabilidades del anexo I parte II. Traducido: el deber de notificar vulnerabilidades "
 "explotadas e incidentes graves por la plataforma única está vivo <b>ya</b> y sobre el parque instalado, no "
 "sobre el producto nuevo de 2027.",
 'La <a href="http://data.europa.eu/eli/C/2026/6013/oj" @L>Comunicación de la Comisión C/2026/6013, de 17 de '
 'noviembre de 2026</a>, con sus apartados 126 y 210, que son los dos que conviene llevar subrayados a una '
 'reunión de producto.',
 "Hallazgo negativo que merece decirse, porque es lo que un fabricante va a buscar primero: la guía <b>no "
 "menciona el artículo 35.2 ni la fecha del 11 de diciembre de 2026</b>. Barridos los 242.841 caracteres de "
 "texto, cero apariciones de esa fecha. El hito de los organismos notificados, que vence en dieciocho días, no "
 "se aborda en absoluto."),

("eu", "EN 40000-1-1 y EN 40000-1-2 · CRA", True,
 "Llegan las dos primeras normas europeas que dan soporte al Reglamento de Ciberresiliencia, y el matiz que "
 "separa un informe útil de un titular es que todavía no dan presunción de conformidad",
 "El <b>18 de noviembre de 2026</b> se publicaron las dos primeras normas europeas del CRA, desarrolladas bajo "
 "la petición de normalización <b>M/606</b> que la Comisión dirigió en febrero de 2025 a CEN, CENELEC y ETSI: "
 "<b>EN 40000-1-1</b>, de vocabulario de requisitos de ciberseguridad para productos con elementos digitales, y "
 "<b>EN 40000-1-2</b>, de principios, gestión de riesgos de producto y actividades de ciclo de vida. CEN y "
 "CENELEC lo anunciaron el 19 y hablan de «más de treinta normas en preparación».",
 "Porque es el primer ladrillo real del marco técnico del CRA, y porque el cliente que lo adopte ahora lo hace "
 "<b>como buena práctica y no como vía de presunción de conformidad</b>. Esa distinción es exactamente donde se "
 "equivocan las hojas de ruta de proveedor: son normas europeas publicadas por los organismos de "
 "normalización, pero <b>no están citadas en el Diario Oficial como normas armonizadas</b>, y sin esa cita no "
 "hay presunción de conformidad del artículo 27 del Reglamento. Comprobado contra el barrido completo de la "
 "ventana: las dos únicas decisiones de normas armonizadas publicadas son de drones y de aparatos de "
 "refrigeración, y ninguna es del CRA.",
 'La <a href="https://www.cencenelec.eu/news-events/news/2026/en-in-the-spotlight/2026-11-19-cra-standards-en-'
 '40000-1-1-and-en-40000-1-2/" @L>nota de CEN y CENELEC</a>, que es la fuente del hecho, y la '
 '<a href="https://digital-strategy.ec.europa.eu/en/news/first-european-standard-published-support-cyber-'
 'resilience-act" @L>nota de la Comisión</a>.',
 "Discrepancia de recuento entre las dos fuentes oficiales, que se publica sin resolver: la Comisión dice «la "
 "<b>primera</b> norma europea», en singular, y fecha la publicación «el 18 de noviembre»; el organismo que las "
 "publica dice <b>dos</b> y fecha su nota el 19. Son dos normas. Y un aviso de extracción para quien repita el "
 "ejercicio: el artículo de la Comisión <b>nombra las normas solo dentro de un enlace</b>, en el cuerpo visible "
 "dice «the first standard», de modo que un extractor de texto pierde los dos identificadores."),

("eu", "INF/26/2269 · Paquete de infracciones", True,
 "El paquete de infracciones de noviembre existió, llegó el 19, y no trae ni una decisión sobre NIS2, "
 "entidades críticas ni DORA: el cero es un cero con fecha y no un alivio",
 "Confirmado en fuente primaria: <b>INF/26/2269</b>, con fecha de evento y de publicación del <b>19 de "
 "noviembre de 2026</b>, «November infringements package: key decisions». Queda confirmada la cadencia que se "
 "venía anticipando desde el paquete del 1 de octubre. Extraídos los <b>66.721 caracteres</b> del cuerpo, once "
 "áreas de política, con cierre verificado en la sección 11: <b>cero</b> con límite de palabra para NIS, "
 "2022/2555, 2022/2557, 2022/2554, DORA, resiliencia de entidades críticas y la raíz de ciberseguridad. La "
 "única aparición de «cyber» es incidental, en la Directiva 2019/713 de fraude de medios de pago distintos del "
 "efectivo. Decisiones sobre España en el paquete, ninguna de ciberseguridad: carta de emplazamiento en pesca "
 "del Mediterráneo occidental, Directiva PIF por cobertura insuficiente de la malversación de fondos de la "
 "Unión, carta de emplazamiento en fiscalidad de fondos de pensiones y aseguradoras de vida, <b>dictamen "
 "motivado en DAC8</b>, falta de notificación de medidas de <b>MICA</b> con plazo vencido el 30 de junio de "
 "2025, y dictámenes motivados en <b>ESAP</b> y <b>MiFIR</b>.",
 "Porque lo que se le dice a un cliente no es «no hay riesgo», es «el expediente no se ha abierto todavía». "
 "España sigue siendo, junto con Irlanda, el único Estado sin ninguna medida de NIS2 notificada, y uno de los "
 "tres sin ninguna de entidades críticas, y la Comisión acaba de pasar un paquete entero sin tocar ninguna de "
 "las dos. La ventana de exposición no está cerrada: está abierta, y el próximo paquete es el candidato "
 "natural. Aviso para no inflar el recuento español de expedientes ciber: hay un asunto rumano de seguridad "
 "portuaria redactado con la expresión «la resiliencia de las infraestructuras críticas de la Unión frente a "
 "riesgos civiles no militares», y <b>no es de entidades críticas</b>, es derecho de protección marítima. No lo "
 "cuente como CER.",
 'El <a href="https://ec.europa.eu/commission/presscorner/api/documents?reference=INF%%2F26%%2F2269&language=en" '
 '@L>paquete INF/26/2269 por la interfaz de datos del canal de prensa de la Comisión</a>, que es la vía que sí '
 'sirve el contenido en limpio.',
 "Trampa nueva y de las caras, porque habría producido un cero falso perfecto. <b>La numeración de los paquetes "
 "de infracción da saltos y no se puede extrapolar.</b> Partiendo del 1760 del 1 de octubre, un sondeo de diez "
 "en diez entre 1860 y 1950 devolvió <b>diez respuestas correctas con cuerpo vacío</b>, indistinguibles de «no "
 "existe paquete»; el de noviembre es el <b>2269</b>, muy por encima de esa banda. La vía fiable de "
 "descubrimiento es el buscador de la interfaz por texto, que lo devolvió de inmediato con su referencia y su "
 "fecha. Regla que queda fijada: <b>ante un cuerpo vacío en ese canal, prueba de control obligatoria con una "
 "referencia conocida</b>, porque una referencia inexistente devuelve exactamente lo mismo que una consulta mal "
 "formada."),

("eu", "2026/0012(COD) · NIS2 en revisión", True,
 "NIS2 está siendo modificada por un procedimiento legislativo activo, con dictamen de comisión del 16 de "
 "noviembre y plenaria indicativa en marzo de 2027, y eso tiene que constar en cualquier hoja de ruta de "
 "adecuación que se entregue hoy",
 "El expediente es <b>2026/0012(COD)</b>, «modificación de la Directiva NIS2 en lo relativo a medidas de "
 "simplificación y alineamiento con el Reglamento de Ciberseguridad 2», propuesta COM(2026)0013 publicada el "
 "<b>14 de enero de 2026</b>, en estado «pendiente de decisión de comisión». <b>Dentro de la ventana</b>: "
 "dictamen de la comisión de Mercado Interior, PE797.654, con fecha de <b>16 de noviembre de 2026</b>. El resto "
 "del expediente: proyecto de informe de comisión del 24 de septiembre y enmiendas del 13 de octubre, con "
 "<b>fecha indicativa de sesión plenaria el 8 de marzo de 2027</b>. No viene solo: el <b>2026/0011(COD)</b>, el "
 "Reglamento de Ciberseguridad 2, propuesta COM(2026)0011 de 20 de enero de 2026, revisa en un mismo "
 "instrumento el mandato de ENISA y el marco europeo de certificación, con el eje declarado de «racionalizar, "
 "priorizar y codificar tareas a través de la legislación ciber».",
 "Porque es el hilo que faltaba y cambia cómo se redacta un entregable. La revisión del Reglamento de "
 "Ciberseguridad que se venía siguiendo <b>arrastra una modificación de la propia NIS2</b>, y cualquier hoja de "
 "ruta de adecuación que se entregue a un cliente ahora tiene que advertir que el texto base está en revisión "
 "con plenaria indicativa en marzo de 2027. Dicho con la misma claridad, porque el error de lectura sería "
 "peligroso: <b>es un argumento de secuenciación, no de aplazamiento</b>. La Directiva vigente sigue siendo "
 "exigible, los plazos de transposición están vencidos y hay tres Estados demandados por ello. Quien use la "
 "revisión para justificar no hacer nada se está construyendo la defensa de un incumplimiento.",
 'La <a href="https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2026%%2F0012%%28COD%%29" @L>ficha '
 'del procedimiento 2026/0012(COD)</a> y la del '
 '<a href="https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2026%%2F0011%%28COD%%29" @L>'
 '2026/0011(COD), el Reglamento de Ciberseguridad 2</a>.',
 "Dos avisos. Uno de alcance: <b>el cuerpo del dictamen de comisión no es alcanzable</b>, la ruta de documentos "
 "del Parlamento devuelve respuesta correcta con cuerpo de cero bytes, de modo que la fecha del 16 de noviembre "
 "la declara la ficha de procedimiento y el documento en sí <b>no está reconfirmado en fuente primaria esta "
 "semana</b>. Y uno de método, que corrige un falso negativo arrastrado: el observatorio legislativo del "
 "Parlamento <b>sí funciona por referencia exacta</b>, aunque ignore el filtro de texto, con dos condiciones, "
 "el anfitrión sin el prefijo seguro y los paréntesis y la barra codificados."),

("eu", "Reglamento (UE) 2026/2550 · Sanciones", False,
 "El Consejo incluye a NoName057(16) en la lista de sanciones ciber de la Unión, y la motivación nombra "
 "exactamente los sectores de los anexos de NIS2",
 "El <b>16 de noviembre de 2026</b>, el Reglamento de Ejecución (UE) <b>2026/2550</b> del Consejo, que ejecuta "
 "el Reglamento 2019/796, y la Decisión (PESC) <b>2026/2546</b>, que modifica la Decisión 2019/797, incluyen al "
 "grupo prorruso <b>NoName057(16)</b> como entrada número 12 del apartado de personas jurídicas, entidades y "
 "organismos. Alias registrados: 05716nnm, Nnm05716, NoName057 y NoName05716. Surgido en marzo de 2022, con el "
 "instrumental de denegación de servicio <b>DDoSia</b>. La motivación, en cita del propio acto, es que ha "
 "atacado «portales gubernamentales, servicios de inteligencia militar, partidos políticos y candidatos durante "
 "procesos electorales, el sector energético e industrial, infraestructuras de transporte, instalaciones de "
 "suministro de agua, <b>bancos, entidades financieras y servicios de pago en línea</b>, y servicios postales "
 "nacionales».",
 "Por dos razones distintas y las dos útiles. La primera es de cumplimiento inmediato y nadie la está contando: "
 "la congelación de fondos y la prohibición de puesta a disposición tienen efecto <b>desde la publicación</b>, "
 "de modo que la entrada entra en el cribado de sanciones y en las cláusulas de terceros. La segunda es de "
 "análisis de riesgo: la lista de sectores que el Consejo pone por escrito es <b>la misma lista de los anexos I "
 "y II de NIS2 y del ámbito de entidades críticas</b>, lo que convierte un acto de política exterior en "
 "material citable de amenaza informada para el análisis de riesgos de esos clientes. Un análisis de riesgo que "
 "cite un reglamento del Consejo pesa distinto en un comité que uno que cite un informe comercial.",
 'El <a href="http://data.europa.eu/eli/reg_impl/2026/2550/oj" @L>Reglamento de Ejecución (UE) 2026/2550</a> y '
 'la <a href="http://data.europa.eu/eli/dec/2026/2546/oj" @L>Decisión (PESC) 2026/2546</a>, las dos de 16 de '
 'noviembre de 2026.',
 ""),

("eu", "2025/0360(COD) · Digital Omnibus", False,
 "El mandato del Consejo sobre el Digital Omnibus convierte la ventanilla única de notificación de incidentes "
 "en un punto de entrada nacional por Estado, que es lo contrario de lo que se vendía",
 "El expediente <b>2025/0360(COD)</b>, de simplificación del marco legislativo digital, propuesta COM(2025)0837 "
 "de 19 de noviembre de 2025, sigue en «pendiente de decisión de comisión», con su último hito de calendario en "
 "las enmiendas en comisión del 27 de julio de 2026: <b>nada dentro de la ventana</b>. Lo tramitan "
 "conjuntamente las comisiones de Industria y de Libertades, con más de <b>1.750 enmiendas</b> presentadas. Lo "
 "relevante es el <b>mandato del Consejo, de 21 de octubre de 2026</b>, y en concreto su elemento de "
 "notificación de incidentes: <b>sustituye el punto único de entrada en la Unión que proponía la Comisión por "
 "un punto de entrada nacional en cada Estado miembro, más un punto de información a nivel de la Unión</b>. En "
 "paralelo, el proyecto de informe de los coponentes del Parlamento pide a la Comisión una plantilla común de "
 "notificación y orientaciones sobre armonización de las obligaciones de NIS2.",
 "Porque para un grupo con presencia en varios Estados <b>eso es lo contrario de una ventanilla única</b> y "
 "obliga a rehacer la hipótesis de diseño del proceso de notificación de incidentes. Quien haya dibujado el "
 "procedimiento interno asumiendo un punto único europeo tiene que volver a dibujarlo con tantos puntos como "
 "países de operación, más un punto de información que no sustituye a ninguno. Y de paso conviene dejar de "
 "tratar como pendiente el <b>2025/0359(COD)</b>, el Digital Omnibus de IA: está <b>concluido</b>, con acto "
 "final firmado el 8 de julio y publicado en el Diario Oficial el 24 de julio de 2026. Es el Reglamento (UE) "
 "2026/1744, el que mueve los plazos del 2 de diciembre.",
 'La <a href="https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2025%%2F0360%%28COD%%29" @L>ficha '
 'del procedimiento del Digital Omnibus</a>, con su cronología de hitos y sus documentos de comisión.',
 "Laguna declarada: el buscador de notas de prensa del Consejo con filtro de fechas <b>deniega el acceso</b>, de "
 "modo que la actividad del Consejo en la ventana <b>no está reconfirmada en fuente primaria esta semana</b>, y "
 "el propio mandato del 21 de octubre se tiene por el tren legislativo del Parlamento y no por la fuente del "
 "Consejo."),

("eu", "Artículo 35.2 del CRA · Organismos notificados", True,
 "A dieciocho días del hito del 11 de diciembre no hay ni un organismo notificado del Reglamento de "
 "Ciberresiliencia en toda la Unión, y esta vez el cero lo afirma la propia Comisión en su página de política",
 "La página de evaluación de la conformidad del CRA de la Comisión, con última actualización declarada del 31 de "
 "julio de 2026, dice que la base de datos de organismos notificados los listará «<b>incluido, cuando esté "
 "disponible, para el CRA</b>», y que el grupo de trabajo de organismos notificados del CRA tendrá «enlace "
 "disponible pronto». Es decir: <b>cero organismos notificados</b>, afirmado por la Comisión en su propia "
 "página, y no por ausencia de consulta. La cifra se arrastraba desde el 26 de octubre con una laguna "
 "declarada; ahora tiene una cita primaria distinta de la del censo.",
 "Porque el artículo 35.2 es obligación <b>de medios</b> y <b>de los Estados</b>, con la fórmula «se esforzarán "
 "por garantizar» y con umbral <b>agregado en la Unión</b> y no cupo por Estado, de modo que el 11 de diciembre "
 "no genera incumplimiento automático de nadie. Eso hay que decirlo o se sobrevende. Pero el efecto práctico sí "
 "es material y es el que hay que poner por escrito en un informe: los fabricantes de productos <b>críticos del "
 "anexo IV</b>, para los que la intervención de organismo notificado es obligatoria en todo caso, <b>no tienen "
 "hoy ninguna vía de tercero disponible en la Unión</b>. No es un retraso administrativo, es una imposibilidad "
 "material de certificar. Y conviene saber dónde está el cuello de botella real: ENISA publicó el 13 de "
 "noviembre, fuera de ventana, un análisis de brecha de los módulos B y H frente al marco de radio y al europeo "
 "de certificación, que es el insumo técnico con el que los organismos de evaluación se acreditan para poder "
 "ser notificados.",
 'La <a href="https://digital-strategy.ec.europa.eu/en/policies/cra-conformity-assessment" @L>página de '
 'evaluación de la conformidad del CRA de la Comisión</a>, que es la que declara el cero.',
 "Laguna que se mantiene y se declara por tercera semana: el censo europeo de organismos notificados devuelve "
 "respuesta correcta con una cáscara de aplicación para cualquier ruta, incluidas las de su interfaz de datos, "
 "y el contenido exige una clave incrustada en el frontal cuyo uso está bloqueado por la política de este "
 "entorno. <b>No se ha eludido ni se eludirá por iniciativa propia.</b> El cero que se publica se sostiene en "
 "la declaración de la Comisión, no en el censo."),
]

ITEMS += [

("fin", "SREP 2026 · Resultados agregados", True,
 "El supervisor bancario europeo pone por escrito que el 96 por ciento de las entidades significativas tiene "
 "puntuación de riesgo medio-alto en riesgo operacional y de TIC, y atribuye las deficiencias expresamente a la "
 "implantación de DORA",
 "Publicados el <b>19 de noviembre de 2026</b>. Las cifras, cotejadas en el cuerpo del documento y no en la "
 "nota: el <b>96 por ciento</b> de las entidades significativas recibió puntuación de riesgo medio-alto en "
 "riesgo operacional y de TIC, que es, junto con gobierno interno, la categoría peor puntuada; puntuación media "
 "de riesgo operacional y de TIC <b>2,99</b>, y <b>3,02</b> en el componente específico de riesgo de TIC. Un "
 "<b>16 por ciento</b> mejoró y un <b>13 por ciento</b> empeoró, por «crecientes pérdidas operacionales, "
 "deficiencias persistentes de control del riesgo, vulnerabilidades de TIC y ciberataques relacionados con "
 "<b>carencias en la implantación del Reglamento de Resiliencia Operativa Digital</b>, así como con riesgos de "
 "terceros». El reparto de las medidas cualitativas de riesgo operacional y de TIC es la hoja de ruta de "
 "cualquier plan de remediación: <b>continuidad de negocio 23 por ciento</b>, gobernanza de TIC 16, marco de "
 "gestión de riesgos y control interno 16, marco organizativo y de gobierno 13, operaciones de TIC 10 y "
 "<b>control del riesgo de terceros 10</b>. Peor perfil por modelo de negocio en TIC: gestoras de activos y "
 "depositarios.",
 "Porque es la primera vez que el supervisor europeo escribe, en un documento de resultados y no en un "
 "discurso, que el agujero está <b>en la implantación de DORA</b> y no en «ciberseguridad» en abstracto. Para "
 "un cliente con hallazgos de TIC abiertos, eso convierte un pendiente técnico en un riesgo de medida "
 "supervisora con nombre. Y el reparto del 23 por ciento en continuidad de negocio es el dato con el que se "
 "justifica un presupuesto de continuidad sin tener que recurrir a hipótesis: casi una de cada cuatro medidas "
 "cualitativas del supervisor en esta materia va a los acuerdos de continuidad. Contexto para no leer mal la "
 "tendencia: el total de medidas cualitativas nuevas cayó cerca del 50 por ciento frente a 2025, y es efecto de "
 "la reforma de la metodología del propio SREP, <b>no una mejora del riesgo</b>.",
 'Los <a href="https://www.bankingsupervision.europa.eu/activities/srep/2026/html/ssm.srep202611_'
 'aggregatedresults2026.en.html" @L>resultados agregados del SREP 2026</a>, y en particular su apartado 5.4, '
 'que es donde están las cifras buenas.',
 "Dos avisos de cita, y los dos importan porque el documento y su nota de prensa <b>no dicen lo mismo</b>. "
 "Primero: la nota de prensa <b>fue corregida el 20 de noviembre a las 17:15</b>, con aviso incrustado, y la "
 "cifra que cambió es precisamente la de ciber, de <b>92 a 96 por ciento</b>. Quien la capturó el 19 o la "
 "mañana del 20 está citando una cifra retirada. Segundo, y es peor: la nota afirma «96 por ciento de "
 "entidades significativas <b>revelando deficiencias</b> en ciberseguridad, gestión de riesgo de terceros y "
 "controles de riesgo de TIC», y el documento dice «96 por ciento de entidades significativas <b>con "
 "puntuación de riesgo medio-alto</b>». No es lo mismo: una puntuación de riesgo medio-alto no es una "
 "declaración de deficiencias en tres materias concretas. <b>Cítese el documento, apartado 5.4, no la glosa de "
 "la nota.</b>"),

("fin", "Prioridades supervisoras 2027-2029", True,
 "La segunda de las dos prioridades del supervisor bancario para los tres próximos años es íntegramente de "
 "tecnología, y trae dos campañas de inspección en el terreno, pruebas de penetración dirigidas por amenazas y "
 "una encuesta de preparación cuántica",
 "Publicadas el <b>19 de noviembre de 2026</b>. De las dos prioridades, la segunda es «reforzar la resiliencia "
 "operativa de los bancos y fomentar capacidades sólidas de TIC», con una lista de actividades planificadas que "
 "es, de hecho, un calendario de visitas: estrategia sistémica de remediación de hallazgos y medidas materiales "
 "de riesgo de TIC de ejercicios anteriores; <b>dos campañas de inspección in situ, una de gestión de "
 "ciberseguridad y otra de gestión de riesgo de terceros</b>; <b>pruebas de penetración dirigidas por amenazas "
 "conforme a los requisitos de DORA</b>; revisión dirigida de <b>gestión del cambio de TIC</b>, prorrogada "
 "desde 2026; revisión dirigida de las <b>dependencias de proveedores de servicios en nube</b>; <b>encuesta de "
 "preparación en computación cuántica</b> para medir la migración a criptografía postcuántica; y <b>análisis "
 "horizontal de los planes de acción sobre modelos de IA frontera</b> con seguimientos dirigidos, más diálogo "
 "estructurado con la industria y misiones piloto.",
 "Por una frase que no se está contando y que cambia la gestión del riesgo de terceros: el documento dice que "
 "el supervisor «<b>informará a los bancos pertinentes de los riesgos identificados por el supervisor principal "
 "en las recomendaciones enviadas a los proveedores terceros críticos de servicios de TIC</b>, para que los "
 "bancos aborden esos riesgos también en sus propios marcos de gestión de riesgo de terceros», con nota al pie "
 "al capítulo V sección II de DORA. Es la <b>primera confirmación escrita de que las recomendaciones del "
 "supervisor principal a los proveedores críticos van a bajar a las entidades por el canal del equipo conjunto "
 "de supervisión</b>. Traducido a plan de trabajo: hay que tener el marco de terceros preparado para recibir "
 "hallazgos que no se han generado en casa. Y el diagnóstico, literal, es el que conviene llevar a un comité: "
 "«su dependencia de unos pocos proveedores críticos, en particular proveedores de nube no pertenecientes a la "
 "Unión, agrava estos riesgos en un contexto de creciente concentración, baja sustituibilidad y capacidades "
 "limitadas de salida y migración».",
 'Las <a href="https://www.bankingsupervision.europa.eu/framework/supervisory-policy/html/ssm.supervisory_'
 'priorities202611.en.html" @L>prioridades supervisoras 2027-2029</a>, cuya segunda prioridad es la que lleva '
 'las ocho actividades.',
 ""),

("fin", "Lista de proveedores terceros críticos de TIC", True,
 "La lista anual del artículo 31.9 de DORA cumple 370 días sin actualizarse, y el cero está probado con la "
 "marca de tiempo del servidor y no con una búsqueda",
 "No es «no se ha encontrado». El fichero que las dos autoridades europeas que lo enlazan sirven hoy al público "
 "como lista de proveedores críticos <b>no ha sido tocado desde el 18 de noviembre de 2025</b>: marca de "
 "modificación del servidor de las 09:24 en el caso de la EBA y de las 09:38 en el de ESMA. A 23 de noviembre "
 "de 2026 han pasado <b>370 días</b>. El contenido del documento vigente, extraído y verificado uno a uno, son "
 "los mismos <b>19 proveedores</b> de hace un año, con el encabezado «de conformidad con el artículo 31, "
 "apartado 9». Las rutas del mismo fichero para septiembre, octubre y noviembre de 2026 devuelven «no "
 "encontrado», y ninguno de los tres canales de noticias de las autoridades anuncia lista nueva.",
 "Porque el registro de información del artículo 28.3 y la política de terceros del 28.2 se calibran según qué "
 "proveedores están designados como críticos. Si la lista no se renueva, un proveedor que haya cruzado los "
 "umbrales del Reglamento Delegado (UE) 2024/1502 durante 2026 <b>no está designado</b>, y la entidad no puede "
 "apoyarse en la supervisión del supervisor principal para él: la responsabilidad se queda íntegra en su propio "
 "marco. Y el contraste con el punto anterior cierra el argumento: el canal de bajada de recomendaciones ya "
 "existe y acaba de anunciarse, pero <b>el inventario de arriba está congelado</b>. La formulación defendible, "
 "y conviene no pasarse: «<b>periodicidad anual incumplida de hecho</b>», no «plazo vencido», porque el "
 "artículo 31.9 fija periodicidad y no fecha de calendario. Dato poco citado y útil para un proveedor que "
 "quiera despejar su situación sin esperar: la vía de adhesión voluntaria del <b>artículo 31.11</b> está "
 "abierta, exige solicitud motivada, las autoridades responden en <b>seis meses</b> y la tasa fija es de "
 "<b>50.000 euros</b> que deben acompañar a la solicitud.",
 'La <a href="https://www.eba.europa.eu/activities/direct-supervision-and-oversight/digital-operational-'
 'resilience-act/dora-oversight" @L>página de supervisión de DORA de la EBA</a>, desde la que se enlaza el PDF '
 'de la lista. El documento es el que lleva la cita correcta del artículo 31.9.',
 "Tres avisos. Uno de cita, reconfirmado y ahora acotado: las páginas de la EBA y de ESMA dicen en su cuerpo "
 "«de acuerdo con el <b>artículo 31.8</b> de DORA, las autoridades publican y actualizan la lista», y el PDF "
 "que ellas mismas enlazan dice <b>31.9</b>. El 31.8 es la facultad de <b>excluir</b> proveedores de la "
 "designación: citarlo para la obligación de publicar dice lo contrario de lo que se quiere decir. Dos, y es "
 "nuevo: <b>las tres copias de la misma página no son iguales</b>. La de EIOPA <b>no tiene el apartado de la "
 "lista en absoluto</b>, salta del manual de supervisión a la adhesión voluntaria, y aun así afirma en su "
 "cuerpo que «la lista se publica en los sitios web de las autoridades». Para verificar la lista hay que ir a "
 "la EBA o a ESMA; EIOPA no sirve, y por eso no comete el error de cita. Y tres, de método barato: la "
 "<b>marca de modificación de esos dos PDF es el detector más fiable</b> de que la lista de 2026 se ha "
 "publicado, porque no depende de que ninguna autoridad emita nota."),

("fin", "EBA · Informe de evaluación de riesgos de otoño", False,
 "Casi 5.500 incidentes graves de TIC notificados bajo DORA desde enero de 2025, de los que más de 4.000 son de "
 "bancos, y dos de cada tres bancos de la Unión prevén migrar a criptografía postcuántica antes de 2030",
 "Publicado el <b>19 de noviembre de 2026</b>. La cifra que vale el barrido: «desde que comenzó la notificación "
 "de incidentes relacionada con DORA en enero de 2025, se notificaron a la EBA cerca de <b>5.500 incidentes "
 "graves relacionados con las TIC</b> de entidades financieras, excluidos los reclasificados después como no "
 "graves, a cierre de septiembre de 2026. <b>Los bancos notificaron más de 4.000</b>». Las causas raíz "
 "predominantes en entidades de crédito en 2026 son <b>fallos de sistema y eventos externos</b>, no ataques. El "
 "resto, con su origen: cerca del <b>70 por ciento</b> de los bancos señala ciberriesgos y seguridad de los "
 "datos como fuente principal de riesgo operacional, y el fraude el <b>58 por ciento</b>, el nivel más alto "
 "desde que se encuesta. Un <b>67 por ciento</b> no sufrió en el segundo semestre de 2026 ningún ciberataque "
 "que resultara o pudiera resultar en incidente grave, frente al 42 del primer semestre de 2025, y la "
 "proporción con <b>once o más ataques bajó al 5 por ciento</b> desde el 11. Y el dato duro que faltaba: el "
 "<b>66 por ciento</b> de los bancos de la Unión y del Espacio Económico Europeo prevé migrar sus casos de uso "
 "críticos o de alto riesgo a criptografía postcuántica <b>antes de 2030</b>.",
 "Porque las dos cifras grandes sirven para desmontar dos tópicos en la misma reunión. La primera: de 5.500 "
 "incidentes graves notificados, la causa raíz predominante son <b>fallos de sistema y eventos externos</b>, no "
 "ciberataques, lo que significa que el régimen de notificación de DORA mide resiliencia operativa y no "
 "amenaza, y que quien haya montado su proceso de notificación solo en el equipo de seguridad lo tiene mal "
 "montado. La segunda: ese 66 por ciento de migración postcuántica antes de 2030 es el sustento de la encuesta "
 "de preparación cuántica que el supervisor acaba de anunciar para 2027, y también la referencia con la que "
 "medir si el calendario de un cliente va por detrás del de su sector. Dato de contexto aprovechable, citado "
 "por la EBA desde ENISA: en el sector financiero los incidentes se concentran en <b>acceso no autorizado, 46 "
 "por ciento</b>, y <b>denegación de servicio, 38,9</b>, seguidos de fraude y suplantación.",
 'El <a href="https://www.eba.europa.eu/publications-and-media/press-releases/eueea-banks-continue-display-'
 'resilience-amid-sovereign-debt-pressures-borrower-vulnerabilities-and" @L>informe de evaluación de riesgos de '
 'otoño de 2026 de la EBA</a>, con su figura 35, de causas raíz, y su figura 36, de migración postcuántica.',
 "Dos avisos de cifras que se van a mezclar y hay que separar. Uno: el informe de estabilidad financiera del "
 "Banco Central Europeo, publicado un día antes, usa las cifras de ciberataques del informe de riesgos de "
 "<b>junio</b> de 2026, y apuntan <b>en sentido contrario</b>: allí la proporción de bancos con once o más "
 "ataques <b>sube</b> del 7 al 11 por ciento, y aquí <b>baja</b> del 11 al 5. Quien tome el dato del informe de "
 "estabilidad creyendo que es el último escribirá que la concentración de ataques está empeorando, cuando el "
 "dato más reciente dice lo contrario. Úsese el informe de otoño y dígase el semestre. Y dos, una incoherencia "
 "interna del propio informe de otoño: en el mismo párrafo sobre el segundo semestre de 2026 escribe que la "
 "proporción «aumentó al 93 por ciento en el <b>segundo semestre de 2025</b>». El año no cuadra con la sección. "
 "No se cite ese 93 sin la advertencia."),

("fin", "BCE · Planes de acción frente a la IA ofensiva", False,
 "La presidenta del Consejo de Supervisión confirma ante el Parlamento Europeo que ya está revisando los planes "
 "que vencieron el 31 de octubre, y se compromete a devolver buenas prácticas al sector",
 "Declaración introductoria del <b>19 de noviembre de 2026</b>, literal: «en julio de este año pedimos a los "
 "consejeros delegados de los bancos significativos que desarrollaran planes de acción para abordar las "
 "amenazas de ciberseguridad potenciadas por IA. <b>Estamos revisando ahora los planes, que debían presentarse "
 "a finales de octubre, y compartiremos buenas prácticas con la industria</b>». Otras cifras nuevas de la misma "
 "intervención: «alrededor del <b>40 por ciento</b> de los incidentes notificados bajo DORA se originan en "
 "proveedores terceros»; «cerca de una cuarta parte de las medidas cualitativas que emitimos sobre riesgo "
 "operacional y de TIC afecta a debilidades en los acuerdos de continuidad de negocio»; «el número de "
 "ciberataques se ha duplicado aproximadamente desde 2022 y los ataques se han vuelto más severos»; y "
 "«prácticamente todos los bancos bajo nuestra supervisión usan herramientas de IA». Sobre la prueba de "
 "resistencia de ciberresiliencia de 2024, dice que hay indicios de que <b>los bancos rezagados invirtieron más "
 "en ciberresiliencia después del ejercicio</b>.",
 "Porque cierra el ciclo que este boletín viene siguiendo desde julio y porque ya no es «está evaluando»: hay "
 "<b>compromiso escrito de devolución de buenas prácticas al sector</b> y, por las prioridades 2027-2029, de "
 "análisis horizontal con seguimientos dirigidos. Es el próximo entregable supervisor con fecha abierta, y "
 "conviene que un cliente significativo sepa que su plan va a compararse con los de sus pares. Y el dato de los "
 "bancos rezagados es el mejor argumento disponible para justificar presupuesto después de un ejercicio: el "
 "propio supervisor dice que el ejercicio movió la inversión. Delimitación de competencias útil, de la misma "
 "intervención: el Banco Central Europeo <b>no es autoridad de protección del consumidor</b> y evalúa el fraude "
 "solo como síntoma de un problema subyacente de infraestructura de TIC o de controles internos.",
 'La <a href="https://www.bankingsupervision.europa.eu/press/speeches/date/2026/html/ssm.sp261119~e75c4ff195.en'
 '.html" @L>declaración introductoria de 19 de noviembre de 2026 ante el Parlamento Europeo</a>.',
 "Trampa de cifras del propio supervisor, con un día de diferencia, y van a chocar en cualquier informe. El "
 "informe de estabilidad financiera del <b>18</b> de noviembre dice que «alrededor de <b>una quinta parte</b> de "
 "los ciberincidentes que afectan a los bancos de la zona del euro se originan en proveedores terceros», y esta "
 "intervención del <b>19</b> dice <b>40 por ciento</b>. <b>No son contradictorias: son de ámbito distinto.</b> "
 "El informe habla de <b>ciberincidentes</b>, que son un subconjunto; la intervención, de <b>incidentes "
 "notificados bajo DORA</b>, que incluyen fallos de sistema y eventos externos, mayoritarios según la EBA. Al "
 "citar hay que decir cuál es cuál, porque «el 40 por ciento de los ciberincidentes viene de terceros» es falso "
 "y «el 20 por ciento de los incidentes DORA viene de terceros» también."),

("fin", "TIBER-ES · Guía nacional", False,
 "El supervisor europeo anuncia pruebas de penetración dirigidas por amenazas conforme a DORA para 2027, y la "
 "guía nacional española con la que se planificarían sigue sin tocarse desde 2022",
 "Verificado por marca de tiempo del servidor, no por lectura. El marco europeo <b>TIBER-EU</b> está intacto en "
 "su versión alineada con DORA del <b>11 de febrero de 2025</b>, y sus doce guías anexas siguen siendo las de "
 "2025: ninguna novedad en la ventana. Lo español es otra cosa: las dos guías de implantación de <b>TIBER-ES</b> "
 "que el Banco de España sirve hoy al público llevan marca de modificación de <b>17 de enero de 2022</b> la "
 "castellana y de <b>13 de mayo de 2022</b> la inglesa.",
 "Porque esas fechas son anteriores a tres cosas a la vez: a la aplicación de DORA el 17 de enero de 2025, a la "
 "norma técnica de pruebas de penetración dirigidas por amenazas, y a la propia actualización de TIBER-EU de "
 "febrero de 2025. Y porque el <b>19 de noviembre</b> el supervisor europeo acaba de anunciar esas pruebas como "
 "actividad supervisora para 2027-2029. Una entidad española que planifique su prueba con la guía nacional "
 "vigente está trabajando con un documento de hace casi cinco años. Dicho con cuidado, porque no es una "
 "afirmación de incumplimiento de nadie: es la fecha del fichero que se sirve, verificada en la cabecera de la "
 "respuesta, y es materia de nota al cliente y de pregunta al supervisor, no de reproche.",
 'El <a href="https://www.ecb.europa.eu/pub/pdf/other/ecb.tiber_eu_framework_2025~b32eff9a10.en.pdf" @L>marco '
 'TIBER-EU en su versión de febrero de 2025</a>, que es la vigente y la que está alineada con DORA.',
 ""),

("fin", "CNMV · Barrido de la ventana", False,
 "Barridos los dos registros de comunicaciones al mercado del 16 al 22 de noviembre, paginando hasta el final: "
 "cero comunicaciones de incidente ciber, y Amadeus sigue sin aparecer",
 "Recorridos íntegramente los dos registros con la ruta correcta y con la paginación empezando en cero: "
 "<b>121 registros únicos</b> en otra información relevante, repartidos en trece páginas, con 22 el día 16, 30 "
 "el 17, 17 el 18, 34 el 19 y 18 el 20, y cero el 21 y el 22, que son sábado y domingo; y <b>cuatro registros</b> "
 "en información privilegiada, de OHL, AYCO y LIWE, ninguno de materia tecnológica. Total: <b>125 registros</b> "
 "y <b>63 emisores distintos</b>. Cribado por límite de palabra sobre el bloque de resultados recortado: cero "
 "en ciber, cero en DORA, cero en incidente, cero en seguridad, cero en resiliencia, cero en brecha, cero en "
 "datos personales, cero en proveedor, cero en interrupción e indisponibilidad. <b>Amadeus IT Group no aparece "
 "ni una vez</b>, comprobado por dos vías, coincidencia por límite de palabra y extracción de la lista completa "
 "de emisores con registro en la ventana.",
 "Porque cierra el seguimiento abierto en la edición pasada y lo cierra con una afirmación completa: con el "
 "tramo del 1 al 16 de noviembre que se barrió la semana pasada y este del 16 al 22, <b>el silencio de Amadeus "
 "ante la CNMV queda verificado del 1 al 22 de noviembre de 2026</b>, mientras quince aerolíneas han ido "
 "notificando a sus pasajeros y a sus autoridades. Lo que no se puede afirmar, y no se afirma, es que eso "
 "incumpla nada: la apreciación de si el incidente constituye información privilegiada del artículo 17 del "
 "Reglamento (UE) 596/2014 corresponde al emisor y al supervisor. Lo afirmable es la asimetría. Dato colateral "
 "para quien siga el caso: <b>International Consolidated Airlines Group sí tiene registro en la ventana</b>, "
 "del 17 de noviembre, pero es exclusivamente de operaciones de su programa de recompra de acciones, sin "
 "ninguna referencia a Amadeus ni a incidente alguno. Eso no confirma ni desmiente que Iberia figure entre las "
 "afectadas: solo acredita que el grupo no lo ha comunicado al mercado.",
 'Los dos registros, por las rutas que sí sirven resultados: '
 '<a href="https://www.cnmv.es/portal/otra-informacion-relevante/resultado-oir?fechaDesde=16/11/2026&'
 'fechaHasta=22/11/2026&page=0" @L>otra información relevante</a> e '
 '<a href="https://www.cnmv.es/portal/informacion-privilegiada/resultado-ip?fechaDesde=16/11/2026&'
 'fechaHasta=22/11/2026&page=0" @L>información privilegiada</a>, con el parámetro de página empezando en cero.',
 "Dos falsos positivos medidos y un matiz de paginación, todos reconfirmados en esta pasada. Sobre el volcado "
 "bruto, <b>el pie y el menú del propio portal inyectan la raíz de ciber y la palabra seguridad</b>; tras "
 "recortar al bloque de resultados, la segunda cae a cero. Si un barrido devuelve coincidencias de ciber en la "
 "CNMV, está leyendo el menú. Y sobre la profundidad: la <b>única señal fiable es la línea de paginación del "
 "cuerpo</b>, que el registro de información privilegiada <b>no emite cuando hay una sola página</b>, de modo "
 "que su ausencia no es error; las páginas vacías devuelven más de 200 KB de menú, así que el tamaño del "
 "fichero no sirve para detectar el final."),
]

ITEMS += [

("std", "ISO/IEC 27028:2026", False,
 "La norma que da guía para usar los atributos de los controles del anexo A está publicada, y la fecha correcta "
 "es el 11 de noviembre: esta edición corrige la anterior",
 "Verificado abriendo la ficha real por su número de ficha y leyendo el bloque de ciclo de vida: la "
 "<b>ISO/IEC 27028:2026</b> alcanzó la etapa <b>60.60</b>, publicada, el <b>11 de noviembre de 2026</b>. Primera "
 "edición, 19 páginas, en el subcomité 27. La edición pasada dio la publicación por buena pero sin la fecha "
 "exacta, y la 010 llegó a publicar que estaba publicada cuando estaba en etapa 60.00 desde el 20 de octubre. "
 "Queda cerrada: etapa 60.00 el 20 de octubre, publicación el 11 de noviembre.",
 "Porque es la guía de uso de los atributos de los controles del anexo A de la 27002, que es la pieza que "
 "convierte una declaración de aplicabilidad en algo navegable por propiedades operativas en lugar de por lista "
 "plana. Para un cliente con sistema de gestión certificado es trabajo de mantenimiento, no de recertificación, "
 "pero es el tipo de trabajo que mejora una auditoría. Y conviene fijar la fecha porque es un arrastre "
 "declarado que ya ha dado un error publicado.",
 'La ficha de la norma en el espejo del catálogo, <b>ficha 61007</b>, que es la que sirve el ciclo de vida con '
 'fechas. Las fichas reales de las otras normas de referencia, para no volver a buscarlas: 82875 para la 27001, '
 '81230 para la 42001, 44545 para la 42005 y 44546 para la 42006.',
 "Trampa de fecha que vale repetir porque es un falso positivo perfecto y sigue viva: en el espejo del catálogo "
 "<b>la dirección por número de norma NO es la ficha</b>. La ruta con 42001 devuelve una norma de conos huecos "
 "de 2008 y la de 27000 una de vehículos de carretera de 1995, las dos con respuesta correcta. Página válida, "
 "norma equivocada. Hay que ir por número de ficha."),

("std", "ISO/IEC · Diecisiete cambios de etapa en la ventana", False,
 "Barridas 650 fichas de los dos subcomités, diecisiete normas cambiaron de etapa entre el 16 y el 22 de "
 "noviembre, y una de ellas es la que va a dar formato a la notificación de incidentes de IA",
 "Barrido exhaustivo de <b>650 fichas</b>, 556 del subcomité de seguridad de la información y 94 del de "
 "inteligencia artificial. Las cuatro troncales, verificadas una a una, <b>sin ningún movimiento</b>: la 27001 "
 "sigue en 60.60 desde 2022, la 42001 desde 2023, la 42005 y la 42006 desde 2025. De los diecisiete cambios, "
 "los que importan para gobernanza: la <b>ISO/IEC CD 25870</b>, «elementos de datos para notificar incidentes de "
 "sistemas de IA», cerró su plazo de comentarios el <b>17 de noviembre</b>; la <b>ISO/IEC TS 8200:2024</b>, de "
 "controlabilidad de sistemas de IA automatizados, pasó el <b>18 de noviembre</b> a etapa 90.92, norma a "
 "revisar, y el mismo día se aprobó su sustituta como proyecto nuevo; y dos pasaron a <b>bajo publicación</b>, "
 "la <b>11770-8</b>, de derivación de clave basada en contraseña, el 17, y la <b>28033-3</b>, de cifrado "
 "totalmente homomórfico, el 19.",
 "Por la 25870, que es la que nadie está mirando y la que va a importar: es la norma que dará formato a la "
 "notificación de <b>incidentes graves de sistemas de IA del artículo 73 del Reglamento de IA</b>. Quien esté "
 "montando hoy un procedimiento de notificación de incidentes de IA debería saber que el formato de los datos "
 "se está escribiendo ahora y que su plazo de comentarios acaba de cerrarse. Y la 8200 importa por lo "
 "contrario: la controlabilidad de sistemas automatizados es materia del <b>artículo 14</b> del Reglamento, de "
 "supervisión humana, y la norma que la cubría acaba de declararse a revisar con sustituta aprobada el mismo "
 "día. Quien la haya citado en un expediente de conformidad tiene que anotarlo.",
 'Las fichas son la <b>91804</b> para la 25870, la <b>83012</b> y la <b>95796</b> para el par de la 8200, la '
 '<b>87940</b> para la 11770-8 y la <b>87640</b> para la 28033-3. Arrastres a vigilar justo fuera de ventana: la '
 'ISO/IEC FDIS 27091, de protección de la privacidad en IA, ficha 56582, movida el 2 de noviembre.',
 "Ganancia de método que sustituye a la trampa documentada y que conviene fijar porque ahorra una pasada "
 "entera: existe un <b>canal por ficha</b> en el espejo del catálogo, con la ruta construida a partir de los "
 "dígitos del número de ficha rellenado a seis cifras, que devuelve en una línea la etapa, su fecha, el comité "
 "y la clasificación, más una marca temporal. Con él se barrieron las 650 fichas en una sola pasada y ninguna "
 "quedó sin fecha. Hasta ahora había que abrir el bloque de ciclo de vida ficha por ficha."),

("std", "NIST · Dos publicaciones en la ventana", False,
 "Un segundo borrador de identidades digitales móviles con plazo de comentarios hasta el 20 de diciembre, y un "
 "documento final cuya fecha solo se obtiene del historial",
 "Dos. La <b>SP 1800-42</b>, segundo borrador público, de identidades digitales y permiso de conducir móvil, "
 "con fecha declarada de <b>19 de noviembre de 2026</b> y plazo de comentarios hasta el <b>20 de diciembre de "
 "2026</b>; el centro de excelencia la ha dividido en dos volúmenes. Y la <b>NIST IR 8616</b>, final, de "
 "especificación legible por máquina de la norma de intercambio biométrico: su ficha declara solo «noviembre de "
 "2026», y el día, <b>16 de noviembre</b>, sale del historial del documento.",
 "Porque la de identidad móvil es el marco de referencia gratuito y citable para cualquier cliente que esté "
 "montando verificación de identidad con credenciales en el móvil, que es exactamente el proyecto que llega "
 "cuando alguien ha leído sobre suplantación con IA. Y la de biometría importa menos por su contenido que por "
 "lo que confirma de método: la trampa documentada funciona exactamente como estaba descrita.",
 'La <a href="https://csrc.nist.gov/pubs/sp/1800/42/2pd" @L>SP 1800-42, segundo borrador público</a> y la '
 '<a href="https://csrc.nist.gov/pubs/ir/8616/final" @L>NIST IR 8616, final</a>.',
 "Trampa documentada confirmada y operativa, con precisión nueva: para los documentos de las series de "
 "informes y de documentos de trabajo <b>el campo de fecha de publicación da solo el mes</b>, y el día sale del "
 "historial del documento. Añádase que <b>todos los canales de novedades del centro de recursos están "
 "muertos</b>, seis rutas probadas y las seis devuelven no encontrado, y que su página de novedades se renderiza "
 "en el cliente y en bruto no trae ni una fila. La vía que sirve es el buscador de publicaciones ordenado por "
 "fecha de publicación descendente, que sí viene en el documento."),
]

ITEMS += [

("ai", "Artículo 27 del Reglamento de IA · Plantilla de impacto", True,
 "La Oficina de IA saca a consulta la plantilla de evaluación de impacto sobre los derechos fundamentales, y el "
 "dato que decide el proyecto es que su uso va a ser obligatorio",
 "El <b>16 de noviembre de 2026</b> la Comisión abrió consulta sobre el proyecto de plantilla de evaluación de "
 "impacto sobre los derechos fundamentales. La ha elaborado la <b>Oficina de IA en virtud del artículo 27.5</b>, "
 "con aportación de la Agencia de Derechos Fundamentales. Una vez adoptada, <b>los responsables del despliegue "
 "tendrán que usarla</b> para preparar la evaluación y notificar el resultado a la autoridad de vigilancia del "
 "mercado conforme al artículo 27.3, y se montará además como herramienta automatizada en la plataforma de "
 "información única del Reglamento. Va acompañada de una nota explicativa sobre quiénes deben hacerla, cuándo y "
 "cómo se articula con las obligaciones del proveedor. Dos plazos nuevos, ninguno de los cuales estaba en el "
 "contador: comentarios públicos hasta el <b>15 de enero de 2027</b>, y <b>manifestación de interés para probar "
 "la plantilla hasta el 4 de diciembre de 2026</b>. La propia página declara que la obligación del artículo 27 "
 "se aplica «a partir del 2 de diciembre de 2027».",
 "Porque es la diferencia entre una evaluación de impacto hecha a medida y un formulario de uso obligatorio con "
 "notificación a la autoridad, y porque hay una ventana de doce meses para influir en él y de dos semanas para "
 "pilotarlo gratis con acompañamiento de la Oficina de IA. Para un cliente del anexo III, sobre todo del sector "
 "público, esto es lo que convierte el artículo 27 de concepto en entregable: a partir del 2 de diciembre de "
 "2027 la evaluación no es un documento interno, es un formulario que viaja a la autoridad de vigilancia del "
 "mercado. Y la recomendación práctica es de calendario: quien vaya a tener sistemas del anexo III en "
 "producción haría bien en pilotar la plantilla ahora, cuando el error no tiene coste, en lugar de descubrir sus "
 "campos cuando ya sea obligatoria.",
 'La <a href="https://digital-strategy.ec.europa.eu/en/news/commission-seeks-feedback-draft-template-fundamental'
 '-rights-impact-assessment-under-ai-act" @L>consulta de la Comisión sobre el proyecto de plantilla</a>, de 16 '
 'de noviembre de 2026, con los dos formularios, el de comentarios y el de manifestación de interés para '
 'probarla.',
 ""),

("ai", "Reglamento de IA · Los dos plazos del 2 de diciembre", True,
 "Las dos obligaciones que vencen en nueve días siguen vivas, verificadas al literal contra el reglamento que "
 "las movió, y una de las dos es ingeniería y no papeleo",
 "Reverificadas contra el texto del <b>Reglamento (UE) 2026/1744, de 8 de julio de 2026</b>, publicado el 24 de "
 "julio. La primera es el apartado nuevo del <b>artículo 111.4</b>: «los proveedores de sistemas de IA, "
 "incluidos los sistemas de IA de uso general, que generen contenido sintético de audio, imagen, vídeo o texto "
 "y se hayan introducido en el mercado antes del 2 de agosto de 2026 adoptarán las medidas necesarias para "
 "cumplir lo dispuesto en el artículo 50, apartado 2, <b>a más tardar el 2 de diciembre de 2026</b>». Su "
 "considerando 38 lo explica: es un periodo transitorio de cuatro meses. La segunda está en el <b>artículo "
 "113</b>, párrafo tercero, letra a) sustituida: las letras b bis) y b ter) del artículo 5.1 y los apartados "
 "1 bis y 1 ter «serán aplicables a partir del <b>2 de diciembre de 2026</b>».",
 "Porque son las dos únicas obligaciones del Reglamento de IA que vencen este año y porque se confunden con "
 "trabajo documental. La del 111.4 <b>no es papeleo</b>: el artículo 50.2 pide marcado legible por máquina del "
 "contenido sintético, que es ingeniería de producto sobre un sistema ya en el mercado, y quedan nueve días. La "
 "del artículo 5 es peor en consecuencia: el apartado 1 bis convierte <b>la ausencia de salvaguardias "
 "razonables</b> en práctica prohibida, que es el tramo sancionador alto del Reglamento, y afecta a quien "
 "distribuya o integre modelos generativos de imagen sin haber revisado qué salvaguardias trae el modelo que "
 "integra. Y una precisión de arrastre que conviene no contar al revés: el techo del <b>2 de agosto de 2030</b> "
 "del artículo 111.2 <b>ya estaba en el texto de 2024</b>; lo que el reglamento de julio cambió es el "
 "disparador, que pasa de fecha fija a la fecha de aplicación del capítulo III.",
 'El <a href="https://publications.europa.eu/resource/celex/32026R1744" @L>Reglamento (UE) 2026/1744</a>, cuyos '
 'puntos 39.b y 40.a son los que contienen el literal de los dos plazos. Fechas nuevas del mismo punto 40 que '
 'conviene incorporar: capítulo III secciones 1 a 3 el 2 de diciembre de 2027 para el alto riesgo del anexo '
 'III y el 2 de agosto de 2028 para el del anexo I, y artículos 102 a 110 aplicables desde el 27 de julio de '
 '2026.',
 ""),

("ai", "Comité de IA y Foro Consultivo", False,
 "Las dos instancias de gobernanza del Reglamento de IA se dotaron de reglamento interno en la misma semana, y "
 "el Foro somete a consulta dos materias que todavía no están en ninguna norma: agentes y acompañantes de IA",
 "Dos reuniones. El <b>18 de noviembre de 2026</b>, décima reunión del <b>Comité de IA</b> en Bruselas, "
 "presidida por la Presidencia irlandesa del Consejo, que <b>aprobó un reglamento interno nuevo</b> cuyo cambio "
 "destacado es que la presidencia pasa a ser <b>electiva con mandato de dos años</b>. Los Estados miembros "
 "presentaron su aplicación nacional del Reglamento, incluidas alfabetización en IA, espacios controlados de "
 "pruebas, <b>la designación de vigilancia del mercado</b> y el tratamiento de las prácticas prohibidas. Y el "
 "<b>16 de noviembre</b>, segunda reunión del <b>Foro Consultivo</b>, que eligió a sus dos copresidentas por "
 "dos años, una de visión no comercial y otra comercial, adoptó su reglamento interno, y recibió de la Oficina "
 "de IA información sobre sus actividades de <b>ejecución</b> y sobre el <b>Plan de Acción sobre Ciberseguridad "
 "e IA</b>. Las dos líneas de trabajo sometidas a consulta del Foro son <b>acompañantes de IA</b> y <b>agentes "
 "de IA</b>.",
 "Porque los dos reglamentos internos fijan quién manda y por cuánto tiempo en las dos instancias que van a "
 "interpretar el Reglamento en la práctica, y porque lo del Foro es la señal más temprana disponible de hacia "
 "dónde va la ejecución. Que las dos líneas de trabajo sean agentes y acompañantes de IA, materias que no "
 "tienen hoy régimen propio en el Reglamento, dice que es ahí donde la Oficina de IA ve el hueco. Para un "
 "cliente que esté desplegando agentes, eso es información de calendario: conviene documentar bien las "
 "decisiones de diseño ahora, porque la interpretación va a llegar y va a mirar hacia atrás. Dato de "
 "aplicación nacional que afecta a España: la designación de vigilancia del mercado se discutió en el Comité, y "
 "España sigue sin régimen sancionador porque su proyecto de ley orgánica de gobernanza de la IA está caducado.",
 'Las notas de la <a href="https://digital-strategy.ec.europa.eu/en/news/ai-board-holds-its-tenth-meeting" @L>'
 'décima reunión del Comité de IA</a> y de la '
 '<a href="https://digital-strategy.ec.europa.eu/en/news/ai-act-advisory-forum-holds-its-second-meeting" @L>'
 'segunda reunión del Foro Consultivo</a>.',
 "Trampa de extracción nueva y fácil de sufrir: las páginas de noticias de la dirección general sirven "
 "<b>contenido vecino si se parsea el primer bloque fechado</b>. Al pedir la nota de la segunda reunión del "
 "Foro, el primer bloque con fecha era la reunión inaugural de junio; al pedir otra, salió una nota de prensa "
 "distinta. Son los bloques de contenido relacionado y de elemento anterior y siguiente. Hay que anclar en el "
 "rótulo de artículo y su fecha de publicación, no en la primera fecha que aparezca."),

("ai", "Reglamento de Ejecución (UE) 2026/2487 · Areneros", False,
 "Arrastre de la edición anterior que hay que recoger: el reglamento de los espacios controlados de pruebas de "
 "IA se publicó dentro de la ventana pasada y no se recogió",
 "El <b>Reglamento de Ejecución (UE) 2026/2487 de la Comisión, de 10 de noviembre de 2026</b>, publicado en el "
 "Diario Oficial el <b>11 de noviembre</b>, establece las disposiciones de aplicación sobre establecimiento, "
 "desarrollo, puesta en práctica, funcionamiento y supervisión de los <b>espacios controlados de pruebas para "
 "la IA</b>, con base en el artículo 58.1 del Reglamento (UE) 2024/1689. Prevé acceso prioritario y apoyo "
 "regulatorio para pymes, empresas emergentes y pequeñas empresas de mediana capitalización. Entra en vigor a "
 "los veinte días de su publicación, es decir el <b>1 de diciembre de 2026</b>. La AESIA lo recogió en su canal "
 "el 12 de noviembre, y es su publicación más reciente.",
 "Porque se publicó el 11 de noviembre, dentro de la ventana de la edición pasada, y no figuró en ella. Se "
 "recoge aquí como arrastre declarado, que es la regla de este boletín: un asunto que se pasó no se omite, se "
 "publica con su fecha real y se dice que se pasó. Para un cliente importa por una razón concreta: cada Estado "
 "miembro debe tener al menos un espacio controlado de pruebas operativo, y este reglamento es el que fija "
 "cómo funciona el acceso. Con el proyecto de ley orgánica español caducado, es la pieza que sí tiene fecha.",
 'El <a href="https://publications.europa.eu/resource/celex/32026R2487" @L>Reglamento de Ejecución (UE) '
 '2026/2487</a>. Y en la misma línea, las '
 '<a href="https://publications.europa.eu/resource/celex/52026XC06005" @L>directrices de la Comisión sobre las '
 'obligaciones de transparencia del artículo 50</a>, C/2026/6005 de 12 de noviembre, que son las que importan '
 'para el plazo del 2 de diciembre.',
 ""),

("ai", "Sanciones · Meta, Tinder y la aseguradora francesa", False,
 "Semana de siete sanciones publicadas y ninguna decidida en la ventana, con una corrección de fecha a la "
 "edición anterior y una multa de cinco millones por guardar contraseñas en claro",
 "Las siete publicadas por el comité europeo entre el 17 y el 19 de noviembre, con su <b>fecha de decisión "
 "leída en cada ficha</b>: Meta Platforms Ireland, <b>805 millones</b> del regulador italiano, decisión del "
 "<b>13 de noviembre</b>; MTCH, la sociedad de Tinder, <b>11 millones</b> de la autoridad irlandesa, decisión "
 "del 13 de noviembre; dos noruegas, de 16 de octubre y 13 de noviembre; y tres italianas más, de 23 de "
 "septiembre, 7 de octubre y 20 de octubre. Aparte, la autoridad francesa publicó el <b>18 de noviembre</b> una "
 "sanción de <b>5 millones de euros</b> a una aseguradora de vida que no nombra, con deliberación del 12 de "
 "noviembre, por conservar en claro las contraseñas de más de <b>1.800.000 clientes</b>, compartir entre ocho "
 "personas las credenciales de una base con 1.300.000 asegurados y conservar datos del formulario de contacto "
 "más de diez años: artículos <b>32 y 5.1.e)</b> del RGPD. Y el <b>17 de noviembre</b>, <b>38 sanciones</b> por "
 "procedimiento simplificado dictadas desde junio, por un total de <b>302.800 euros</b>, de las que 23 vienen "
 "de reclamaciones, con una docena por cookies y otra docena por seguridad de los datos.",
 "Por tres cosas. La primera es la corrección: la edición pasada dio el Meta de 805 millones el 14 de "
 "noviembre, y la ficha del comité europeo declara <b>13 de noviembre</b> como fecha de decisión final; el 14 "
 "es la fecha en que el regulador italiano publicó su nota. Queda corregido. La segunda es la cadena de "
 "reducción de la sanción francesa, que es el dato de valor y casi nunca se publica: el ponente proponía <b>9 "
 "millones</b>, bajó a <b>7</b> tras las observaciones de la empresa y quedó en <b>5</b> en la formación "
 "restringida, sin requerimiento porque ya había corregido. Y la tercera es lo que sanciona: <b>contraseñas en "
 "claro y cuentas compartidas</b>, que son los dos hallazgos que salen en toda auditoría técnica y que todo el "
 "mundo trata como deuda menor. Cinco millones, y la autoridad decide publicar la deliberación «a efectos "
 "pedagógicos» pero <b>sin nombrar a la empresa</b>.",
 'Las fichas del comité europeo, una a una, que son las que llevan el campo de fecha de decisión final, y la '
 '<a href="https://www.cnil.fr/fr/conservation-des-mots-de-passe-sanction-5-millions-deuros" @L>nota de la '
 'autoridad francesa sobre la sanción de cinco millones</a>.',
 "Dos cautelas. Una de identidad: un medio francés sostiene que una aseguradora concreta confirmó ser la "
 "sancionada. <b>No verificado, y no se publica como hecho.</b> La deliberación en el repositorio legislativo "
 "francés devuelve denegación de acceso con reto del intermediario, de modo que de esa sanción <b>no hay "
 "forma de obtener ni nombre ni día exacto por fuente primaria</b>: el cuerpo de la nota solo dice «en "
 "noviembre de 2026». Y otra de método, que esta semana ha sido sistemática y no ocasional: <b>las siete fichas "
 "de siete tenían fecha de decisión fuera de la ventana</b>, repartidas entre el 23 de septiembre y el 13 de "
 "noviembre. Publicar la fecha del listado como fecha de la sanción habría metido siete cifras falsas de golpe."),

("ai", "AEPD y CEPD · Dos piezas de doctrina", False,
 "La Agencia archiva sus actuaciones sobre una plataforma por deferencia a la vía penal, y el comité europeo "
 "adopta unas directrices definitivas sin anunciarlas en ninguna parte",
 "Dos. El <b>16 de noviembre de 2026</b> la AEPD <b>archivó sus actuaciones sobre TikTok</b> tras la denuncia "
 "de la Fiscalía: informó el 11 de las actuaciones abiertas tras una investigación periodística sobre difusión "
 "de material de abuso sexual infantil; ese mismo día la Fiscal General designó a la Fiscal de Sala "
 "Coordinadora contra la Criminalidad Informática, que el <b>13</b> presentó denuncia ante el Tribunal de "
 "Instancia de Madrid pidiendo <b>secreto de actuaciones</b> y retirada urgente. La Agencia archiva «en "
 "atención a la preferencia del orden penal y para no interferir en una investigación cuyo secreto se ha "
 "solicitado», sin perjuicio de reabrir, y traslada la información <b>a la autoridad irlandesa, competente "
 "respecto de esa plataforma</b>, al comité europeo y a la Comisión. Y la segunda: las <b>Directrices 1/2024 "
 "sobre el tratamiento basado en el interés legítimo del artículo 6.1.f)</b> se adoptaron en versión definitiva "
 "el <b>10 de noviembre de 2026</b>, según declara la propia ficha del documento.",
 "Por dos usos distintos. El archivo de la AEPD es un precedente citable de <b>deferencia de la autoridad "
 "administrativa ante la vía penal</b>, útil para pedir la suspensión o el archivo de un procedimiento "
 "sancionador cuando hay causa penal abierta por los mismos hechos, y vuelve a dejar por escrito que frente a "
 "esa plataforma la competencia es irlandesa. Las directrices de interés legítimo, en su versión definitiva, son "
 "la base con la que se defiende o se tumba una base jurídica de interés legítimo, que es la que casi todo "
 "cliente usa para videovigilancia, prevención del fraude y seguridad de la información. Y aquí está el "
 "hallazgo de método: <b>no hay ninguna entrada sobre ellas en la página de noticias del comité europeo</b>. "
 "La nota del 11 de noviembre habla de otras tres cosas y no las menciona. El hecho afloró solo a través de una "
 "autoridad nacional. Conclusión operativa: <b>la página de noticias del comité no basta para barrer sus "
 "documentos</b>, hay que cruzarla con las autoridades nacionales.",
 'La <a href="https://www.aepd.es/prensa-y-comunicacion/notas-de-prensa/aepd-archiva-sus-actuaciones-sobre-'
 'tiktok-tras--ministerio-fiscal" @L>nota de archivo de la AEPD</a> y la '
 '<a href="https://www.edpb.europa.eu/documents/guideline/guidelines-12024-on-processing-of-personal-data-based-'
 'on-article-61f-gdpr_en" @L>ficha de las Directrices 1/2024 sobre interés legítimo</a>, que es donde consta la '
 'fecha de adopción de la versión definitiva.',
 "Laguna estructural declarada por cuarta semana, y es la más incómoda porque el boletín es español: <b>no es "
 "posible acotar ninguna resolución de la AEPD a una ventana semanal</b>. Su canal de resoluciones devuelve 100 "
 "entradas <b>sin marca de fecha en ninguna</b>, y la vista con fecha sirve diez elementos sin orden "
 "cronológico. Los ceros de resoluciones de la AEPD van <b>con reserva de caché</b>, y esta semana pesa más que "
 "otras: hay al menos dos notificaciones declaradas a la Agencia por entidades españolas y <b>ninguna "
 "verificada en la propia Agencia</b>."),
]

ITEMS += [

("thr", "CVE-2026-123890 · VMware vCenter", True,
 "Un día cero de vCenter llevaba explotándose desde principios de septiembre, el parche de la otra "
 "vulnerabilidad de julio no protegía, y el plazo del catálogo de explotadas vence hoy",
 "Publicado el <b>19 de noviembre de 2026</b> por el grupo de inteligencia de amenazas de Google y Mandiant. "
 "<b>CVE-2026-123890</b>, VMware vCenter, <b>9,8</b> según el fabricante: divulgación de clave de sesión sin "
 "autenticar sobre llamada a procedimiento remoto, por identificador de versión 1 predecible en el demonio de "
 "directorio, <b>puerto 2012</b>, que da sesión como administrador del dominio de inicio único. El actor, "
 "designado <b>ARMORY CASTLE</b> y antes conocido por otro identificador, «de presunto nexo con la República "
 "Popular China». Literal del informe: «explotó esta vulnerabilidad a <b>principios de septiembre de 2026</b> "
 "usando BONESAW, según evidencia forense». El fabricante la divulgó el <b>19 de noviembre</b>: <b>dos meses y "
 "medio de día cero</b>. El instrumental exfiltra la base del directorio, secuestra el servicio de testigos de "
 "seguridad, extrae la clave de firma, crea cuenta máquina y <b>forja aserciones de lenguaje de marcado de "
 "aserción de seguridad</b> para asignarse administración global. Afecta a vCenter 7.x y 8.x. El acceso inicial "
 "fue por un <b>segundo día cero</b>, en una herramienta de soporte remoto que está en el catálogo de "
 "explotadas desde el 16 de octubre, con salto por un <b>aparato Linux interno sin detección en el puesto</b>. "
 "CISA lo añadió al catálogo el <b>20 de noviembre</b> con plazo <b>hoy</b> y con triaje forense exigido.",
 "Porque es lo único de esta semana que un cliente tiene que atender hoy mismo, y porque trae el matiz que "
 "decide si el trabajo sirve: <b>parchear la vulnerabilidad de julio no protege de esta</b>. Mandiant la observó "
 "sobre un vCenter <b>ya parcheado</b> contra la otra. Quien haya cerrado el expediente de vCenter en verano lo "
 "tiene abierto. Lo accionable y en este orden: caza inmediata en los <b>puertos 2012, 9080 y 5480</b>, que son "
 "los que el actor reconoció con escáner; revisión de <b>creación de cuentas de administrador del inicio único</b> "
 "y de cuentas máquina en el directorio; y búsqueda de aserciones forjadas. Y la lección de arquitectura, que "
 "es la que vale para el año que viene: <b>el salto se dio por un aparato Linux interno sin agente de "
 "detección</b>. El inventario de lo que no lleva agente es, otra vez, el camino.",
 'El <a href="https://cloud.google.com/blog/topics/threat-intelligence/armory-castle-exploits-vsphere" @L>'
 'informe de Google y Mandiant de 19 de noviembre de 2026</a>, con indicadores y reglas de detección '
 'publicadas, y el aviso de seguridad del fabricante, VMSA-2026-0009, con publicación inicial del 19 y última '
 'actualización del 20.',
 "Discrepancia de otra clase que conviene nombrar bien, porque no es un desacuerdo sino un silencio: <b>el "
 "aviso del fabricante no menciona la explotación</b>. Dice solo que la vulnerabilidad le fue «comunicada "
 "privadamente», y no menciona el catálogo de explotadas ni a la agencia estadounidense; su única revisión fue "
 "para aclarar las versiones afectadas de las herramientas. La explotación la sostienen el investigador y el "
 "catálogo, no el fabricante."),

("thr", "CVE-2026-114938 · Java4Shell", True,
 "El fallo crítico del decodificador Base64 de OpenJDK es un problema de inventario y no de parcheo, porque "
 "exige cuatro condiciones a la vez y una de ellas se comprueba con un comando",
 "Aviso de OpenJDK del <b>17 de noviembre de 2026</b> y actualización acumulativa de Oracle del mismo día, con "
 "<b>655 parches</b>. <b>CVE-2026-114938</b>, puntuado <b>8,1</b> por el emisor. Naturaleza, según el aviso de "
 "Siemens: «escritura fuera de límites en el montículo» en el <b>decodificador Base64 acelerado por hardware</b> "
 "de la máquina virtual. Exige <b>las cuatro condiciones a la vez</b>: máquina virtual afectada; procesador x86 "
 "de 64 bits con el conjunto de instrucciones vectoriales de 512 bits de manipulación de bytes, tanto de Intel "
 "como de AMD; entrada Base64 no confiable que llegue a los métodos de decodificación; y que el decodificador "
 "lo haya compilado el compilador en tiempo de ejecución. Mitigación con dos fuentes independientes que "
 "coinciden, la del fabricante alemán y la del equipo de respuesta francés: desactivar el intrínseco de Base64, "
 "y en su caso limitar el nivel de instrucciones vectoriales. Alcance que <b>no está en el aviso de Oracle</b>: "
 "el equipo francés cita Keycloak, Jira, Confluence, Artifactory, Jenkins, Kafka, Solr y Elasticsearch, y el "
 "sueco añade que <b>no es solo Oracle</b>, también las distribuciones de Amazon, Eclipse, Microsoft, Azul, "
 "BellSoft, SAP y Red Hat.",
 "Porque el requisito del conjunto de instrucciones vectoriales convierte un parcheo masivo en un ejercicio de "
 "inventario: <b>se puede descartar una parte del parque con un solo comando</b> que lea las banderas del "
 "procesador, y comprobar el estado del intrínseco con otro que imprima las banderas finales de la máquina "
 "virtual. La mitigación es reversible y se puede aplicar hoy, pero <b>hay que reiniciar todas las máquinas "
 "virtuales</b>, y ahí está el trabajo real. Y el aviso que decide el alcance del proyecto: esto no es un "
 "parcheo de servidores de aplicaciones, es un parcheo de <b>todo lo que lleva Java empotrado</b>, que incluye "
 "el gestor de identidades, el repositorio de artefactos, el gestor de incidencias y el motor de búsqueda. "
 "Quien lo trate como «actualizar Oracle Java» se dejará la mitad.",
 'El aviso de OpenJDK de 17 de noviembre de 2026 y, para el alcance real y las dos mitigaciones, la alerta '
 'ALE-016 del equipo de respuesta francés, del 18 de noviembre, que es la que enumera los productos afectados '
 'y da los comandos de comprobación.',
 "Cinco posturas distintas sobre la misma vulnerabilidad, y se publican sin resolver porque el desacuerdo es "
 "real: el emisor y la mayoría de fabricantes dan <b>8,1</b>; un fabricante de cortafuegos da <b>9,2 y la "
 "califica de crítica</b>; el equipo de respuesta de las instituciones europeas la titula «de severidad "
 "<b>alta</b>»; el INCIBE-CERT y el CCN-CERT la llaman <b>crítica</b>; y la oficina federal alemana la "
 "clasifica como <b>alta</b> y no crítica. Quien necesite una sola etiqueta tendrá que elegirla él."),

("thr", "nginx · Diez vulnerabilidades y prueba de concepto pública", False,
 "Diez vulnerabilidades corregidas de una vez en el servidor web más extendido, con prueba de concepto pública "
 "para una de ellas y el cortafuegos de un gran fabricante entre los afectados",
 "Fecha tomada del cuerpo de la fuente primaria, el registro de cambios del propio proyecto: «cambios con "
 "nginx <b>1.31.9</b>, 18 de noviembre de 2026», con versión de mantenimiento <b>1.30.7</b>. Son <b>diez</b> "
 "vulnerabilidades. El equipo de respuesta francés publicó la alerta <b>ALE-017</b> el mismo 18 de noviembre y "
 "declara <b>prueba de concepto pública</b> para una de ellas. Contorneo documentado y con dos fuentes que "
 "coinciden: <b>desactivar HTTP/2</b>. Y el alcance que sorprende: <b>el sistema operativo de los cortafuegos "
 "de Palo Alto está afectado</b>, con el mismo contorneo en el cortafuegos y en su consola de gestión, y los "
 "productos de borde industrial de Siemens también, estos <b>sin corrección disponible</b>.",
 "Porque es el caso de esta semana en el que el contorneo es más barato que el parche y está respaldado por dos "
 "fuentes independientes, y porque el alcance va mucho más allá del servidor web: si no se puede parchear hoy, "
 "se desactiva HTTP/2, y hay que mirar el perímetro y no solo la granja web. Que el sistema del cortafuegos "
 "esté afectado es exactamente el tipo de dependencia que no aparece en un inventario de aplicaciones, y que "
 "los equipos de borde industrial estén afectados <b>y sin corrección</b> convierte esto en un asunto de "
 "segmentación y no de actualización.",
 'El <a href="https://nginx.org/en/CHANGES" @L>registro de cambios de nginx</a>, que es la fuente que fecha la '
 'versión en su cuerpo, y la alerta ALE-017 del equipo de respuesta francés del 18 de noviembre, que es la que '
 'declara la prueba de concepto pública y da el contorneo.',
 "Tres discrepancias sobre el mismo lote, y van juntas porque dibujan el problema. <b>Cuántas son:</b> el "
 "proyecto dice diez; cuatro fabricantes dicen cinco; el equipo francés y un fabricante de cortafuegos dicen "
 "dos. <b>Qué gravedad tienen:</b> el proyecto <b>no usa la palabra crítica para ninguna</b> y las reparte en "
 "tres mayores, cuatro medias y tres menores; tres fabricantes dan 8,1 con complejidad de ataque alta; uno la "
 "llama crítica con ejecución remota de código; y otro da 9,2. <b>Y a qué versiones afectan:</b> el proyecto "
 "declara rangos que arrancan en la versión 0.5.33 y 0.6.18, y dos fabricantes dan rangos que empiezan en la "
 "1.9.5 y la 1.31.0. Es decir, <b>dos fabricantes subestiman el alcance frente al emisor del software</b>. "
 "Quien vaya a decidir el perímetro de su parcheo con el aviso de su proveedor se va a dejar versiones fuera."),

("thr", "Catálogo de explotadas · Nueve altas y cero ransomware", False,
 "Nueve entradas nuevas en el catálogo estadounidense, ninguna con uso conocido en ransomware por tercera "
 "semana, y la que mejor explica por qué este boletín lo sigue sin filtrar por puntuación es un 6,5 del año "
 "pasado",
 "Versión del catálogo del <b>20 de noviembre de 2026</b>, con 1.790 entradas. Nueve altas en la ventana, "
 "<b>ninguna el 16 ni el 19</b>, y el catálogo no puede reflejar el 21 ni el 22 porque son fin de semana. Por "
 "fecha: el <b>17</b>, Perforce Puppet Enterprise; el <b>18</b>, Synology, BerriAI LiteLLM, Vanderbilt REDCap y "
 "Apache Axis; y el <b>20</b>, Apache Roller, VMware vCenter, SAP NetWeaver y Cisco Expressway. <b>Las nueve "
 "con uso en ransomware declarado como desconocido</b>, tercera semana consecutiva, y seis con triaje forense "
 "exigido. <b>Cuatro vencen hoy.</b>",
 "Por dos entradas que valen por sí solas el criterio del boletín de seguir el catálogo <b>con independencia de "
 "la puntuación</b>. La primera: <b>CVE-2025-42884</b>, SAP NetWeaver, inyección en el servicio de nombres y "
 "directorios de Java, <b>6,5</b>, publicada el 11 de noviembre de 2025, en el día de parches de SAP del año "
 "pasado. El catálogo la añade <b>un año y nueve días después</b> con plazo de tres días. Un 6,5 del año pasado "
 "manda sobre un 9,8 de esta semana que nadie está explotando. La segunda, de desplazamiento extremo: la "
 "entrada de Synology viene de un aviso de <b>noviembre de 2024</b>, en estado resuelto desde marzo de 2025, y "
 "el catálogo la añade <b>dos años y trece días después</b>. Y una tercera que no es de puntuación sino de "
 "ciclo de vida: <b>Apache Axis 1.x está en fin de vida y sin parche</b>, el catálogo dice literalmente "
 "«discontinúe su uso» y el equipo sueco recomienda migrar. Es el mismo patrón que ya salió con un producto de "
 "gestión retirado: hay entradas del catálogo que no se cierran parcheando.",
 'El <a href="https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json" @L>catálogo '
 'de vulnerabilidades explotadas en su fichero de datos</a>, que es la única vía que da fecha de alta, fecha de '
 'vencimiento y la marca de uso en ransomware por entrada.',
 ""),

("thr", "Cisco y el catálogo · Dos desacuerdos abiertos", False,
 "El desacuerdo de la semana pasada sigue sin moverse y ha nacido un segundo, esta vez con un 9,8 y con el "
 "fabricante diciendo por escrito que no tiene constancia de uso malicioso",
 "Dos, y conviene llevarlos juntos. El primero, ya conocido: <b>CVE-2026-20320</b>, en la plataforma de "
 "comunicaciones unificadas, <b>7,5</b>. El aviso es de agosto; su versión del <b>12 de noviembre</b> se "
 "actualizó «para reflejar explotación activa conocida» y la del <b>13</b> se corrigió para decir que la "
 "vulnerabilidad se añadió al catálogo y que <b>«Cisco no tiene evidencia directa de explotación activa»</b>. "
 "<b>Cisco no se ha vuelto a mover en la ventana</b> y el catálogo lo mantiene, con plazo mañana. El segundo es "
 "nuevo y es peor: <b>CVE-2026-76466</b>, en la pasarela de comunicaciones, <b>9,8</b>, cuyo aviso es del 21 de "
 "octubre, <b>nunca se ha revisado</b>, y dice literalmente hoy que «el equipo de respuesta de Cisco no tiene "
 "conocimiento de anuncios públicos ni de uso malicioso de la vulnerabilidad». El catálogo lo añadió el <b>20 "
 "de noviembre</b> con triaje forense y plazo <b>hoy</b>. Mismo patrón, pero esta vez el fabricante <b>ni ha "
 "tocado el aviso</b>.",
 "Porque son dos fuentes que se citan como si fueran una, y cuando discrepan hay que decidir con cuál se "
 "trabaja. La recomendación operativa es clara y no necesita resolver el desacuerdo: <b>el plazo del catálogo "
 "obliga a las agencias estadounidenses y no a una empresa española, pero la actualización se hace igual</b>, "
 "porque un 9,8 en una pasarela de comunicaciones con triaje forense exigido no mejora esperando a que el "
 "fabricante cambie el texto. Lo que sí hay que hacer es dejar constancia del desacuerdo en el expediente de "
 "gestión de vulnerabilidades, porque si un día hay que justificar por qué se actuó o por qué no, la "
 "contradicción entre las dos fuentes es precisamente la justificación.",
 'Los dos avisos del equipo de respuesta de Cisco, con su historial de versiones, y el fichero de datos del '
 'catálogo de explotadas, que es donde constan las dos fechas de alta y los dos plazos.',
 ""),

("thr", "CERTFR-2026-ALE-012 · Treinta y ocho días", False,
 "La alerta técnica de la campaña contra los controladores de refrigeración sigue sin tocarse desde el 16 de "
 "octubre, y es la tercera edición consecutiva que hay que decirlo",
 "Comprobadas las dos cosas, como exige el método aprendido: el historial de revisiones de la alerta sigue "
 "declarando <b>tres entradas</b>, del 12, 13 y <b>16 de octubre de 2026</b>, y el resumen <b>no empieza con "
 "ninguna marca de actualización</b>, que es la otra vía por la que una revisión no declarada se delata. El "
 "documento declara «fecha de la última versión: 16 de octubre de 2026», en el índice figura <b>sin el prefijo "
 "de actualizada</b>, y sigue como alerta en curso con cierre nulo. <b>Treinta y ocho días. Cinco semanas y "
 "media.</b> Mientras tanto, el equipo francés sí se ha movido en otras tres cosas: dos alertas nuevas el 18 de "
 "noviembre, la de Java y la de nginx, y <b>el cierre de la alerta de Citrix el 16 de noviembre</b>, que es el "
 "único cambio de estado verificable de ese fabricante en la ventana y viene del equipo de respuesta, no del "
 "fabricante.",
 "Porque abierta no es actualizada, y porque quien esté esperando a que el equipo de respuesta diga algo nuevo "
 "sobre la campaña del frío lleva más de cinco semanas esperando, incluidas las dos semanas posteriores a que "
 "Francia atribuyera la campaña a un Estado. La atribución política <b>no ha cambiado ni una recomendación "
 "técnica</b>. Para un cliente con cadena de frío, eso significa que la referencia técnica vigente es la del 16 "
 "de octubre y que no va a llegar nada mejor por esa vía: lo que hay de nuevo viene de investigadores privados "
 "y del regulador italiano.",
 'La alerta ALE-012 del equipo de respuesta francés, con su historial de revisiones, que es lo que hay que leer '
 'junto con el cuerpo del resumen. El equipo <b>no numera las versiones</b> de sus alertas: no existe una '
 'versión 3 que citar, lo citable es «última revisión del 16 de octubre».',
 "Rareza inversa a la ya documentada, y conviene anotarla porque completa el método: la alerta de Java "
 "<b>declara dos entradas en su historial, las dos del mismo día</b>, y no lleva marca de actualización en el "
 "título. La lección se mantiene en los dos sentidos: ni el historial ni el título bastan solos, hay que leer "
 "los dos y además el cuerpo del resumen."),

("thr", "Lo español de la semana en vulnerabilidades", False,
 "Veinticinco avisos del INCIBE-CERT en la ventana, y los cuatro que llevan producto español incluyen dos "
 "aplicaciones de registro de jornada, una de ellas sin solución del fabricante",
 "Veinticinco avisos publicados entre el 16 y el 22 de noviembre, con cero en sábado y domingo, que es cero "
 "verificado y no laguna. Los cuatro con producto o entidad española: el <b>16</b>, vulnerabilidades de "
 "referencia directa insegura a objetos en <b>myGESTIÓN y STEL Order</b>, importancia alta, dos productos de "
 "gestión en modo servicio, coordinadas por el INCIBE, que afectan a los <b>módulos de registro de jornada</b>, "
 "y en las que <b>STEL Order no tiene solución reportada por el momento</b>; el <b>17</b>, secuencias de "
 "comandos en sitios cruzados en Novanet Web; el <b>19</b>, <b>exposición de información sensible en el Campus "
 "Virtual de la UOC</b>, importancia media, también coordinada por el INCIBE; y el <b>20</b>, seis "
 "vulnerabilidades en <b>XOneManager</b>, importancia crítica, con etiqueta de día cero. Dos avisos de volumen "
 "notable el 19: Atlassian, con 318 combinaciones de producto y vulnerabilidad correspondientes a 143 "
 "identificadores, y equipos de red de un gran fabricante con 76 vulnerabilidades, 33 de ellas críticas.",
 "Porque son productos con base instalada española y no infraestructura global, y porque el de registro de "
 "jornada es el que puede acabar en una notificación de brecha de un cliente mañana. Una referencia directa "
 "insegura a objetos en un módulo de registro de jornada expone datos de personal de otra empresa, lo que toca "
 "a la vez el <b>artículo 32 del RGPD</b> y, para quien esté en ámbito, el <b>artículo 21.2.d) de NIS2</b> de "
 "seguridad en la cadena de suministro. Y el detalle que convierte el aviso en decisión: uno de los dos "
 "productos <b>no tiene parche</b>, de modo que la medida no es actualizar, es evaluar si se sigue usando. Lo "
 "del campus universitario va en la misma línea y añade el ángulo de quién notifica cuando el expuesto es el "
 "alumno.",
 'Los cuatro avisos en la <a href="https://www.incibe.es/incibe-cert/alerta-temprana/avisos" @L>alerta temprana '
 'del INCIBE-CERT</a>, que es la ruta que funciona; la que enlaza su propio menú devuelve error.',
 "Dos lagunas declaradas, las dos arrastradas. El <b>CCN-CERT</b> devuelve reto anti robot por tercera edición "
 "consecutiva, de modo que su índice de avisos y de guías <b>no está reconfirmado en fuente primaria esta "
 "semana</b> y no se puede descartar que haya publicado algo que no anunciara el CCN; eso sí, consta "
 "indirectamente que publicó el <b>AV 05/26</b> sobre el fallo de Java, porque lo acredita la tabla de un aviso "
 "de ENISA. Y la ficha del aviso de un fabricante español de equipos de medida eléctrica no se pudo abrir en "
 "cuatro intentos, de modo que su detalle tampoco está reconfirmado."),

("thr", "Siemens, Schneider y Rockwell · El silencio tras la imputación", False,
 "Dos semanas después de que Francia documentara que una unidad militar iraní tiene herramientas para equipos "
 "de control industrial de tres marcas, ninguna de las tres ha publicado nada propio al respecto",
 "El informe del centro de coordinación de crisis francés del 9 de noviembre documenta que la unidad imputada "
 "dispone <b>al menos desde junio de 2024</b> de guiones para escanear, acceder y controlar equipos de control "
 "industrial de <b>Schneider Electric, Siemens y Rockwell</b>, y que en abril de 2026 se la vio usando "
 "<b>Modbus sobre el puerto 502</b> para reconocimiento masivo. Comprobado qué han publicado los tres desde "
 "entonces. <b>Siemens</b>: tres avisos nuevos en la ventana, el 18, el 19 y el 20 de noviembre, y los tres son "
 "de Java y de nginx; <b>ni una mención a la campaña ni a Modbus</b>. Uno de ellos, de cinco vulnerabilidades "
 "en diez productos de borde industrial, declara que «actualmente no hay corrección disponible». "
 "<b>Schneider Electric</b>: su propia página de notificaciones tiene como última actualización el <b>10 de "
 "noviembre</b>, un uso después de liberar en una herramienta de diseño eléctrico. <b>Nada en la ventana: cero "
 "limpio.</b> <b>Rockwell</b>: su aviso vivo sobre actores atacando controladores expuestos es de julio, "
 "actualizado en septiembre, y se refiere a un aviso del FBI sobre agua y aguas residuales, <b>no a Irán</b>; "
 "nada en la ventana, y tampoco tiene aviso propio de Java ni de nginx cuando los otros sí.",
 "Porque es la pregunta que va a hacer cualquier cliente industrial esta semana, y la respuesta es que <b>no "
 "hay respuesta del fabricante</b>. Dicho con precisión, porque la tentación de leerlo como negligencia es "
 "fuerte y no está justificada: los tres aparecen en el informe como <b>fabricantes del equipo atacado</b>, no "
 "como responsables ni como vulnerables señalados, y la campaña <b>no tiene ni un identificador de "
 "vulnerabilidad asociado</b>. No hay nada que parchear, y por eso no hay aviso: un aviso de producto necesita "
 "un producto defectuoso. Lo accionable sigue siendo lo mismo de hace dos semanas y no depende de los "
 "fabricantes: <b>buscar Modbus expuesto en el puerto 502 en el propio perímetro</b>, que es media hora de "
 "trabajo y es la única técnica que el documento oficial describe, e inventariar equipos de las tres marcas.",
 'El informe CERTFR-2026-CTI-009 del centro de coordinación de crisis francés, del 9 de noviembre de 2026, y '
 'los canales propios de los tres fabricantes, que es donde consta el silencio. Para Siemens, la vía que sirve '
 'el índice completo es su canal de avisos en formato estructurado: su canal clásico está <b>congelado desde '
 'enero de 2026</b> y usarlo produce un falso «sin novedad».',
 "Dato de contexto que conviene tener para no sobreinterpretar: existe un informe posterior del mismo centro "
 "francés, el <b>CTI-010</b>, del 12 de noviembre, y <b>no trata de esta unidad</b>. Es un punto de situación de "
 "otra operación. Quien lo encuentre buscando continuación del caso del frío se llevará otra cosa."),
]

counts = {k: 0 for k in SEC}
for it in ITEMS: counts[it[0]] = counts.get(it[0], 0) + 1

# ATENCIÓN, DEFECTO CONOCIDO Y DECLARADO EN EL LEEME: web.py importa BULOS de este
# fichero y después vuelve a importar BULOS de incidentes.py, de modo que esta lista
# queda ensombrecida y NO se renderiza. La pestaña «Correcciones» enseña en realidad
# los bulos del registro de incidentes. Hasta que se arregle (y un lunes no toca
# maqueta), las correcciones que tienen que llegar al lector van en incidentes.py.
# Esta lista se mantiene al día de todos modos, para que el día en que se arregle el
# defecto no haya que reconstruirla.
BULOS = [
 ("«Francia notificó quince medidas de NIS2 y aun así fue demandada: notificar no sirve de nada.»",
  "<b>Falso tal cual, y es la corrección más importante de esta edición porque la afirmación es tentadora y "
  "circula.</b> Francia notificó quince medidas el 19 de julio de 2026 y fue demandada el 1 de octubre, eso es "
  "cierto. Pero abiertas las quince fichas del registro europeo una a una, <b>ninguna es posterior al plazo de "
  "transposición</b>: la más reciente es de agosto de 2023, y entre ellas hay artículos del código de defensa "
  "francés, circulares, instrucciones interministeriales y las dos normas con las que Francia transpuso la "
  "primera NIS en 2018. Las quince llevan la declaración de transposición vacía. Lo que no detiene un recurso "
  "no es notificar: es notificar <b>textos preexistentes como cobertura parcial</b>. Y existe el caso "
  "simétrico que lo demuestra: la Comisión decidió el 8 de julio demandar a <b>cuatro</b> Estados y solo "
  "interpuso <b>tres</b> recursos, porque Países Bajos notificó transposición el 16 de julio, ocho días "
  "después de la decisión."),
 ("«El Real Decreto 1032/2026 no tiene régimen sancionador.»",
  "<b>Sí lo tiene</b>, y esta corrección salió del pase de verificación antes de publicarse. Es su "
  "<b>artículo 10</b>, con rúbrica «Régimen sancionador». No crea tipos ni cuantías propias, porque no podría "
  "por reserva de ley, sino que <b>remite</b>: a la Ley 24/2013 del sector eléctrico, a la Ley 18/2014 para "
  "eficiencia energética e hídrica, y <b>para los requisitos de soberanía digital, al Real Decreto-ley 7/2026, "
  "de 20 de marzo</b>. Quien vaya a hablar de cuantías por incumplir el artículo 5 tiene que leer ese cuadro "
  "sancionador, que aquí no se ha leído, y mientras no lo lea no debe citar importes."),
 ("«Los proyectos de centro de datos en tramitación tienen seis meses para adaptarse.»",
  "<b>Lo dice la nota de prensa del Gobierno y el articulado dice otra cosa.</b> Las solicitudes en tramitación "
  "tienen <b>tres meses</b> por la disposición transitoria tercera, y las suspendidas por concurso de capacidad "
  "otros <b>tres</b> por la cuarta, con denegación de la solicitud si no acreditan. Los <b>seis meses</b> son "
  "de la disposición transitoria quinta y son para los proyectos con <b>permisos ya otorgados y no "
  "conectados</b>, que no están «en tramitación», y su consecuencia es la caducidad de los permisos y la "
  "ejecución de las garantías. Y hay un <b>doce meses</b> aparte, de la misma disposición quinta, para la "
  "adaptación al artículo 5. El articulado manda sobre la nota."),
 ("«La ISO publica la 27028» con fecha de octubre, y «el 96 por ciento de los bancos revela deficiencias».",
  "<b>Dos arrastres de fecha y de cita que se cierran aquí.</b> La 27028 alcanzó la etapa 60.00 el 20 de "
  "octubre y <b>se publicó el 11 de noviembre de 2026</b>: etapa 60.60, verificada en su ficha real. Y sobre el "
  "96 por ciento: la nota de prensa del supervisor bancario dice «entidades significativas <b>revelando "
  "deficiencias</b> en ciberseguridad, gestión de riesgo de terceros y controles de TIC», y el documento de "
  "resultados dice «entidades significativas <b>con puntuación de riesgo medio-alto</b>». No es lo mismo. "
  "Además, esa nota <b>fue corregida el 20 de noviembre a las 17:15</b> y la cifra que cambió fue precisamente "
  "esa, de 92 a 96. Cítese el documento, apartado 5.4."),
]

SILENCIO = [
 ("BOE", "Revisados íntegramente por la interfaz de datos abiertos, con recorrido recursivo del árbol, los "
  "sumarios del 16 al 22 de noviembre: <b>1.516 asuntos</b> repartidos en 273 el día 16, 288 el 17, 145 el 18, "
  "243 el 19, 282 el 20 y 285 el 21. El <b>22 de noviembre no hubo edición</b>, domingo, y su inexistencia está "
  "confirmada porque la interfaz devuelve ausencia de información y no un error de acceso. Control de cobertura "
  "superado: el recuento bruto de identificadores en el documento de cada día da exactamente los asuntos más "
  "uno, y el sobrante es el nodo del propio sumario, que no lleva título. La extracción no pierde ninguno. "
  "Resultado del barrido de raíces obligatorias: <b>dos coincidencias en toda la semana</b>, y ninguna es "
  "normativa de ciberseguridad, un contrato de software del Mando Conjunto del Ciberespacio el día 20 y un plan "
  "de estudios de un máster de inteligencia artificial el 21. <b>Cero en el Esquema Nacional de Seguridad, cero "
  "Instrucciones Técnicas de Seguridad nuevas o revisadas, cero en NIS2, cero en entidades críticas, cero en "
  "DORA, cero en el Reglamento de Ciberresiliencia, cero en infraestructuras críticas y cero en resiliencia "
  "operativa.</b> El Real Decreto 1032/2026 de centros de datos sí está, y es asunto propio de esta edición. "
  "Comprobado y descartado para que no se cuele como falso positivo: el <b>Real Decreto 1026/2026</b>, de "
  "servicio universal de telecomunicaciones, del 18 de noviembre, con sus 88.917 caracteres barridos, tiene "
  "<b>cero menciones a ciber, seguridad de las redes, seguridad de la información, ENS, protección de datos, "
  "resiliencia o integridad de red</b>. Y la trampa de método medida con números: la raíz «dora» sin límite de "
  "palabra da <b>36 falsos positivos</b> en la semana y <b>cero</b> con él."),
 ("Transposición y Cortes", "<b>Cero reales decretos-leyes de ciberseguridad</b>, y un dato que estrecha el "
  "pronóstico más que ningún otro de los últimos meses: no es falta de instrumento, es falta de decisión. El "
  "<b>18 de noviembre</b> la Diputación Permanente convalidó <b>siete</b> reales decretos-leyes de una sentada, "
  "del 30/2026 al 36/2026, y el <b>20 de noviembre</b> un Consejo de Ministros extraordinario aprobó <b>dos "
  "más</b>, el 40/2026 de soberanía tecnológica científica y el 41/2026 de derechos de emisión, además del real "
  "decreto de centros de datos. Ocho usos del instrumento en una semana y <b>ninguno para transponer</b>. "
  "<b>Cero proyectos de ley vivos</b>, reconfirmado en fuente primaria el estado de los tres expedientes que "
  "importan, los tres con «Resultado tramitación: Caducado» y la caducidad publicada en el boletín de la Cámara "
  "del 4 de noviembre: el <b>121/000088</b> de entidades críticas, el <b>121/000096</b> de gobernanza de la IA, "
  "que es el régimen sancionador español del Reglamento de IA, y el <b>121/000105</b> de digitalización del "
  "sector financiero, que arrastraba el encaje de DORA. <b>Ninguno registra movimiento en la ventana.</b> "
  "Calendario: elecciones el <b>29 de noviembre</b> y sesiones constitutivas el <b>23 de diciembre a las diez "
  "horas</b>. Y el precepto que cierra la vía ordinaria, leído literal: el artículo 21.5.b) de la Ley 50/1997 "
  "prohíbe al Gobierno en funciones «presentar proyectos de ley al Congreso de los Diputados o, en su caso, al "
  "Senado»."),
 ("CCN, INCIBE y ENS", "<b>Semana grande del CCN y hay que decirlo, porque contrasta con el cero normativo:</b> "
  "diez publicaciones en el mes según su propio selector, de las que <b>siete caen en la ventana</b> y cinco "
  "están en esta edición. Las dos que no: una actualización crítica de PHP el 19 y el <b>AV 05/26</b> del "
  "CCN-CERT sobre el fallo de Java el 18, que van en la sección de amenaza. Fuera de ventana, para que no se "
  "cuele como novedad: el AV 04/26 sobre Apache y las veinticinco guías nuevas y nueve actualizadas de empleo "
  "seguro de productos son todas del <b>12 de noviembre</b> y ya salieron en la edición pasada. "
  "<b>Instrucciones Técnicas de Seguridad: cero nuevas o revisadas</b>, verificado por dos vías "
  "independientes, el portal de normativa del ENS, que sigue listando exactamente las cuatro de siempre y "
  "declara su última modificación en febrero de 2026, y el barrido del BOE, porque una instrucción se aprueba "
  "por resolución publicada. Registro de certificaciones del ENS, leído hoy: el portal del ENS da <b>1.484 "
  "sistemas del sector público y 1.971 del privado, 3.455 en total</b>, y el registro de gobernanza del CCN da "
  "<b>3.415</b>, con 74 de categoría básica, 1.890 media, 1.046 alta y 405 por perfil de cumplimiento "
  "específico. <b>Discrepancia de cuarenta sistemas entre dos portales del mismo organismo leídos el mismo "
  "día</b>, y se publica a la vista. Pero esta semana la discrepancia tiene una explicación probable y es un "
  "hallazgo: la edición pasada dio 3.518 frente a 3.455, y <b>hoy el portal del ENS marca exactamente 3.455</b>, "
  "el número que hace una semana daba el registro. Es decir, el contador de portada parece ser una instantánea "
  "del registro con una semana de retraso. Si se confirma el lunes que viene, la regla operativa es <b>citar "
  "siempre el registro de gobernanza</b>. Dato que merece seguimiento aparte: el registro ha <b>bajado</b> de "
  "3.455 a 3.415 en una semana, lo que apunta a certificados vencidos sin renovar. Y una corrección a la "
  "instrucción de partida de este boletín: el portal de administración electrónica <b>no publica cifras de "
  "certificación del ENS</b>, su página es doctrinal; el portal con números es el de gobernanza del CCN."),
 ("Supervisores financieros", "<b>Semana cargada en el Mecanismo Único de Supervisión y casi vacía en el resto, "
  "y las dos cosas son dato.</b> Del lado del Banco Central Europeo y la supervisión bancaria, cinco piezas con "
  "sustancia y cuatro están en esta edición: resultados del SREP, prioridades 2027-2029, declaración ante el "
  "Parlamento y el informe de estabilidad financiera del 18, cuyo apartado especial sobre el nexo entre ciber e "
  "IA merece lectura por una frase que conviene llevar a un comité, «el sistema bancario de la zona del euro no "
  "ha experimentado un evento ciber sistémico hasta la fecha», y por las tres asimetrías que describe: acceso a "
  "modelos de frontera desarrollados mayoritariamente fuera de la Unión, ventaja estructural del atacante sobre "
  "el defensor «al menos a corto plazo», y brecha creciente entre bancos con aparato sofisticado y bancos con "
  "recursos limitados, con «el eslabón más débil de una red» como riesgo para la estabilidad del conjunto. "
  "<b>ESMA: un solo elemento en la ventana</b>, del 18 de noviembre, sobre responsabilidades de supervisión de "
  "proveedores de servicios de datos, y su única aparición de la palabra DORA está en el menú de navegación. "
  "<b>EIOPA: un solo elemento</b>, del 19, sobre actividad transfronteriza de fondos de pensiones de empleo, sin "
  "contenido de TIC. <b>EBA: cuatro elementos</b>, de los que solo el informe de riesgos tiene eje tecnológico. "
  "<b>Banco de España: cero</b>, cuatro elementos en la ventana y ninguno de ciberseguridad, verificado con "
  "límite de palabra; las 24 coincidencias de la cadena «dora» en su sitio son todas dentro de otras palabras, "
  "que es el mismo falso positivo ya medido. <b>Dirección General de Seguros: cero</b>, y esta vez con una ruta "
  "nueva que sí funciona, porque su sitio sirve plantillas sin resolver y su dominio habitual cortó la conexión "
  "en ocho intentos: su elemento más reciente es del 12 de noviembre. <b>Junta Europea de Riesgo Sistémico: "
  "cero</b>, con canal nuevo localizado, y su elemento más reciente es del 2 de octubre. <b>Boletín de "
  "Supervisión del BCE: fuera de ventana</b>, el número es del 11 de noviembre y ninguno de sus cuatro "
  "artículos es de TIC."),
 ("Fuentes que no se han podido alcanzar", "Se declaran una a una, porque ninguna equivale a «no hay nada». "
  "El <b>CCN-CERT</b>, con reto anti robot por tercera edición consecutiva: todo su contenido de la semana se ha "
  "obtenido y fechado desde el portal del CCN, que sirve las mismas notas y enlaza los documentos, pero <b>el "
  "índice de guías del CCN-CERT no se ha podido verificar directamente</b>, de modo que no se puede descartar "
  "una guía publicada que el CCN no haya anunciado. El <b>censo europeo de organismos notificados</b>, que "
  "devuelve una cáscara de aplicación para cualquier ruta y exige una clave incrustada en el frontal cuyo uso "
  "está bloqueado por la política de este entorno: <b>no se ha eludido ni se eludirá por iniciativa propia</b>. "
  "El <b>buscador de notas de prensa del Consejo</b> con filtro de fechas, que deniega el acceso. El "
  "<b>cuerpo del dictamen de comisión del Parlamento</b> sobre la modificación de NIS2, cuya ruta devuelve "
  "respuesta correcta con cero bytes. El <b>filtro por fechas de la base de dictámenes del Consejo de "
  "Estado</b>, que devuelve el formulario en blanco, de modo que su cero se afirma por materia ordenada por "
  "fecha y <b>sigue sin ser concluyente</b> porque la base lleva aproximadamente un mes de retraso: su dictamen "
  "más reciente sobre ciberseguridad es del 8 de octubre. La <b>deliberación de la sanción francesa de cinco "
  "millones</b> en el repositorio legislativo, con reto del intermediario. El <b>programa de trabajo del comité "
  "europeo de normalización de IA</b>, con error de servidor en tres rutas, y el sitio del propio comité, que "
  "<b>no resuelve en el sistema de nombres</b> siendo el enlace que ofrece la página oficial. Y las fichas de "
  "las autoridades <b>polaca, alemana federal, británica, irlandesa y danesa</b>, cuyos canales devuelven error "
  "o han cambiado de ruta. Añádase la laguna estructural ya conocida: <b>las resoluciones de la AEPD no se "
  "pueden acotar a una ventana semanal</b>, cuarta semana declarándolo."),
 ("Trampas de método de la semana", "Nueve, y seis son nuevas. Una, de las más caras: <b>la numeración de los "
  "paquetes de infracción da saltos y no se puede extrapolar</b>, un sondeo por la banda esperada devolvió diez "
  "respuestas correctas con cuerpo vacío, indistinguibles de inexistencia, y el paquete real estaba trescientos "
  "números más arriba. Regla que queda fijada: prueba de control obligatoria con una referencia conocida antes "
  "de aceptar un cuerpo vacío. Dos, <b>el predicado de país de las medidas nacionales de ejecución no "
  "vincula</b>: no da error, devuelve filas con el país vacío, que es exactamente como se fabrica un falso "
  "«España no aparece». Tres, <b>el observatorio legislativo del Parlamento sí funciona por referencia "
  "exacta</b>, lo que corrige el falso negativo de las dos ediciones anteriores, con dos condiciones, el "
  "anfitrión sin prefijo seguro y los caracteres codificados; y sus tablas tienen una columna habitualmente "
  "vacía que <b>desplaza las fechas una fila</b> si se parsea el texto aplanado. Cuatro, un <b>tercer patrón de "
  "cero ambiguo</b>, que se suma a los dos ya documentados: la ruta de documentos del Parlamento devuelve "
  "respuesta de aceptación con cero bytes, que no es error ni es contenido. Cinco, <b>las páginas de noticias "
  "de la dirección general de la Comisión sirven el artículo vecino</b> si se ancla en el primer bloque "
  "fechado, porque los bloques de contenido relacionado llevan sus propias fechas. Y seis, la ganancia que "
  "compensa varias pérdidas: existe un <b>canal por ficha en el espejo del catálogo de ISO</b> que devuelve "
  "etapa, fecha, comité y clasificación en una línea, con lo que se barrieron 650 fichas en una pasada y se "
  "mató la trampa de abrir el ciclo de vida una a una. Reconfirmadas sin cambio, por si alguien las había dado "
  "por resueltas: la <b>dirección por número de norma en el espejo de ISO no es la ficha</b> y devuelve normas "
  "equivocadas con respuesta correcta; <b>las fichas nacionales del comité europeo de protección de datos "
  "llevan fecha de decisión distinta de la del listado</b>, y esta semana fue sistemática, siete de siete; y "
  "<b>la fecha del listado no es la fecha del documento</b>, que ha vuelto a salir en el canal del equipo de "
  "respuesta sueco, cuyo propio cuerpo declara el 19 donde el canal fecha el 20."),
]
