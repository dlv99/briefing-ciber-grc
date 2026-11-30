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


NUM        = 15
FECHA_ISO  = "2026-11-30"
FECHA_TXT  = "30 de noviembre de 2026"
PERIODO    = "del 23 al 29 de noviembre de 2026"

TITULAR = ("Suecia aprobó el 25 de noviembre su ley de entidades críticas y España se queda como el único Estado "
           "de la Unión que no ha notificado ni una medida de NIS2 ni de entidades críticas, con 52,8 millones ya "
           "pedidos entre sus dos asuntos de Luxemburgo; el hito de organismos notificados del Reglamento de "
           "Ciberresiliencia vence en once días y la Comisión sigue escribiéndolo en futuro; y el Diario Oficial "
           "corrigió la norma técnica de las pruebas de penetración de DORA ampliando a cualquier proveedor la "
           "regla de independencia del probador")

ENTRADA = ("La semana no trae normativa española de ciberseguridad, y eso es un cero verificado sobre <b>1.589 "
           "asuntos del Boletín Oficial del Estado</b> y el texto íntegro de los 244 de sus dos secciones "
           "normativas. Trae otras tres cosas. La primera es europea y mueve el tablero de la transposición: el "
           "<b>25 de noviembre</b> el Parlamento sueco <b>aprobó por aclamación</b> su ley de resiliencia de "
           "entidades críticas, de modo que, en cuanto la promulgue y la notifique, <b>España se queda con "
           "Bulgaria</b> en el grupo de los que no han notificado nada de la Directiva de entidades críticas. Y hay "
           "un dato peor, reverificado hoy en el registro europeo de medidas nacionales: con <b>305 medidas de NIS2 "
           "de 25 Estados</b> y <b>221 de entidades críticas de 24</b>, <b>España es el único Estado ausente de las "
           "dos listas a la vez</b>. El contador de las dos demandas va por <b>" + DOS_EUR + " euros</b> y sube "
           "<b>" + DOS_DIARIO + " euros cada día</b>. La segunda es la que más va a doler a un fabricante: el "
           "<b>artículo 35.2 del Reglamento de Ciberresiliencia</b> vence el <b>11 de diciembre</b>, dentro de once "
           "días, y la página de política de la Comisión, <b>actualizada el 23 de noviembre</b>, sigue redactando en "
           "futuro la existencia de organismos notificados: «<b>once available</b>» y «<b>link available soon</b>». "
           "La tercera es financiera y es el único acto de ciberseguridad publicado en el Diario Oficial en toda la "
           "ventana: el <b>26 de noviembre</b> salió una <b>corrección de errores de la norma técnica de las pruebas "
           "de penetración basadas en amenazas de DORA</b>, y dos de sus cuatro correcciones son de fondo. Y en lo "
           "institucional español, el <b>29 de noviembre</b> se celebraron elecciones generales: desde ese día el "
           "Gobierno está <b>en funciones</b> y el artículo 21.5.b) de la Ley 50/1997 le prohíbe presentar proyectos "
           "de ley, con las Cámaras sin constituirse hasta el <b>23 de diciembre a las diez horas</b>. Dos días "
           "antes, la <b>Diputación Permanente convalidó cinco reales decretos-leyes</b> con las Cortes disueltas: la "
           "vía rápida funciona de extremo a extremo y <b>ninguno de los nueve aprobados desde la disolución ha sido "
           "para transponer</b>.")

CLAVE_1 = ("La primera clave es la que cambia el pronóstico, y hay que llevarla con su cautela puesta porque es muy "
           "fácil pasarse. <b>Suecia aprobó su ley de entidades críticas el 25 de noviembre</b>, por aclamación, "
           "sobre el informe de su comisión de defensa, y lo que se votó fueron cinco leyes a la vez, incluida una "
           "modificación de su propia ley de ciberseguridad de 2025. Hasta aquí el hecho. Ahora las tres cautelas, y "
           "las tres salen de abrir el expediente y no de leer un titular. <b>Primera: no está promulgada.</b> No "
           "tiene número en el boletín oficial sueco y el escrito formal del Parlamento al Gobierno, que es el paso "
           "previo, <b>figura vacío en el propio expediente</b>. <b>Segunda: la entrada en vigor está en "
           "condicional.</b> El documento dice que las leyes <b>«se propone que entren en vigor»</b> el 1 de enero de "
           "2027, porque quien lo dice es el informe de la comisión y no la ley promulgada. <b>Tercera, y es la que "
           "importa para el recuento: aprobar no es notificar.</b> Consultado hoy el registro europeo de medidas "
           "nacionales de ejecución, <b>Suecia sigue con cero medidas de entidades críticas</b>, y el recuento de la "
           "Comisión no se mueve hasta que notifique. Prueba de control de que ese cero es real y no un fallo de "
           "indexación: <b>Suecia sí aparece en NIS2 con trece medidas</b>, de modo que su canal de notificación "
           "funciona. La lectura para un cliente español es doble y las dos valen. Una: el grupo de los incumplidores "
           "se está vaciando y <b>España se queda sola con Bulgaria</b> en entidades críticas. Otra, peor y "
           "reverificada esta semana: <b>España es el único Estado de los veintisiete ausente de las dos listas a la "
           "vez</b>, porque Irlanda sí ha notificado una medida de entidades críticas y Bulgaria sí ha notificado una "
           "de NIS2.")

CLAVE_2 = ("La segunda clave es una corrección a lo que este boletín publicó hace siete días, y se cuenta entera "
           "porque el error es del tipo que más daño hace: era verificable en un clic. La edición pasada dijo que el "
           "aviso español del asunto de NIS2 computa los días «entre la fecha límite de transposición» mientras los "
           "de Irlanda y Francia dicen «el día siguiente a la expiración del plazo», y lo presentó como una "
           "<b>divergencia entre España y los demás</b>. <b>El hecho es cierto y el encuadre es falso.</b> Abiertos "
           "los cuatro avisos uno a uno, el <b>propio aviso español del asunto de entidades críticas también dice "
           "«el día siguiente a la expiración del plazo»</b>. Es decir: tres de los cuatro documentos usan la misma "
           "fórmula y <b>el único discrepante es el aviso del C-1080/26, que es anómalo incluso frente al otro aviso "
           "español</b>. No hay criterio nacional distinto, hay una variación de redacción aislada en un documento. "
           "El efecto material no cambia, un día de cómputo y <b>" + CER_DIARIO + " euros</b>, y la lectura "
           "conservadora que este boletín publica sigue siendo la correcta. Lo que cambia es lo que se puede afirmar: "
           "<b>mencionarlo como posible imprecisión de redacción del aviso, nunca como posición de la Comisión frente "
           "a España</b>. Y de paso queda reconfirmado en los cuatro avisos lo que sí protege a quien repita la "
           "cifra: el tanto alzado es <b>«el importe más elevado de los dos»</b>, nunca la suma del diario y del "
           "mínimo, y es <b>lo pedido por la Comisión, no lo impuesto</b>.")

# (fecha texto, vivo, qué vence, a quién afecta)
PLAZOS = [
 ("30 nov 2026", True, "Vencen <b>hoy</b> tres plazos del catálogo estadounidense de vulnerabilidades explotadas, "
  "los tres dados de alta el 27 de noviembre con tres días naturales: CVE-2026-120705 y CVE-2026-129243 en "
  "<b>OSGeo GeoServer</b> y CVE-2026-136716 en <b>Drupal core</b>",
  "Quien tenga un servidor de datos geoespaciales o un sitio en Drupal. El de Drupal es el urgente: <b>el propio "
  "Drupal escribe «This is being exploited in the wild»</b>. Y en GeoServer el catálogo sirve de disparador y no de "
  "alcance, porque cita cinco vulnerabilidades encadenables y <b>solo tiene dos</b>"),
 ("30 nov 2026", True, "Vence <b>hoy</b> el plazo que el regulador italiano dio a los gestores de identidad digital "
  "para completar las adecuaciones del dictamen favorable sobre consulta del registro de población",
  "Nadie en España directamente. Va aquí porque es el precedente europeo de una autoridad de protección de datos "
  "fijando plazo de adecuación técnica a un esquema nacional de identidad"),
 ("1 dic 2026", True, "<b>Consejo de Transportes, Telecomunicaciones y Energía</b>, en su formación de "
  "telecomunicaciones. El <b>paquete de ciberseguridad</b>, es decir la revisión de NIS2 y el nuevo Reglamento de "
  "Ciberseguridad, va como <b>punto vario</b>, y el Reglamento de nube e inteligencia artificial en sesión pública",
  "Quien espere una orientación general del Consejo sobre la revisión de NIS2. <b>No va a haber:</b> ir como punto "
  "vario significa información o estado de situación, no adopción de posición"),
 ("1 dic 2026", True, "Vence el plazo del catálogo de explotadas para CVE-2026-115731 en <b>Perforce Puppet "
  "Enterprise</b>, un 9,4 en versión 4.0 del propio fabricante",
  "Quien gestione configuración con Puppet Enterprise, que suele ser quien tiene el parque entero detrás"),
 ("2 dic 2026", True, "Vence el periodo transitorio del <b>artículo 111.4</b> del Reglamento de IA, añadido por el "
  "Reglamento (UE) 2026/1744: los sistemas generativos de audio, imagen, vídeo o texto introducidos en el mercado "
  "<b>antes del 2 de agosto de 2026</b> tienen que cumplir el <b>marcado legible por máquina del artículo 50.2</b>",
  "Cualquiera que haya puesto en el mercado un sistema de IA generativa antes de agosto. Es ingeniería, no papeleo, "
  "y quedan dos días. <b>Pero léase el 50.2 entero antes de alarmar a nadie:</b> la obligación <b>no se aplica</b> a "
  "la función de apoyo a la edición estándar, ni cuando el sistema no altera sustancialmente los datos de entrada o "
  "su semántica, ni al uso policial autorizado por ley, y va modulada por la viabilidad técnica"),
 ("2 dic 2026", True, "Empiezan a aplicarse las <b>prohibiciones nuevas del artículo 5</b> del Reglamento de IA, "
  "letras b bis) y b ter) y apartados 1 bis y 1 ter, según el artículo 113 en la redacción del Reglamento (UE) "
  "2026/1744",
  "Quien distribuya o integre modelos generativos de imagen. <b>Y aquí es donde hay que no pasarse:</b> el apartado "
  "1 bis, letra a), ordinal ii) hace que la prohibición de puesta en el mercado solo muerda cuando el resultado es "
  "<b>previsible y reproducible sin modificaciones técnicas sustanciales Y el sistema carece de salvaguardias "
  "razonables</b>, incluido el deber de corregir el uso indebido notificado. Es un puerto seguro condicionado a "
  "medidas técnicas, no una prohibición de la IA generativa"),
 ("2 dic 2026", True, "Vence el plazo del catálogo de explotadas para CVE-2026-40217 en <b>BerriAI LiteLLM</b>",
  "Quien haya puesto una pasarela de modelos de lenguaje en producción. Es la primera entrada de infraestructura de "
  "IA del catálogo que llega con plazo"),
 ("4 dic 2026", True, "Cierra la manifestación de interés para <b>probar la plantilla de evaluación de impacto sobre "
  "los derechos fundamentales</b> del artículo 27 del Reglamento de IA, con acompañamiento de la Oficina de IA",
  "Responsables del despliegue de sistemas de alto riesgo del anexo III. Es gratis, es voluntario y es <b>antes</b> "
  "de que la plantilla sea obligatoria. Y conviene saber que la obligación de fondo <b>no vence el 2 de diciembre de "
  "2026 sino el 2 de diciembre de 2027</b>, literal de la propia Comisión"),
 ("9 dic 2026", True, "Vencen dos plazos del catálogo de explotadas dados de alta el 25 de noviembre: "
  "<b>CVE-2025-41450 en Danfoss AK-SM 800A Series</b> y CVE-2026-133311 en <b>Mitel MiCollab</b>",
  "El de Danfoss es el que hay que mirar con cuidado: es un <b>controlador de refrigeración</b>, el mismo producto "
  "que nombra la alerta francesa de la campaña contra la distribución alimentaria. <b>Pero ninguna autoridad vincula "
  "ese CVE con la campaña</b>, y el catálogo no menciona alimentación ni refrigeración en ninguna de sus 1.808 "
  "entradas"),
 ("9 dic 2026", True, "Cierra la expresión de interés para el <b>taller de evaluaciones embebidas de modelos de IA "
  "de uso general con riesgo sistémico</b> de la Oficina de IA",
  "Evaluadores independientes y proveedores de modelos de uso general. La Oficina advierte que no es posición "
  "oficial ni guía de aplicación del Reglamento"),
 ("11 dic 2026", True, "Vence el hito del <b>artículo 35.2 del Reglamento de Ciberresiliencia</b>: «Los Estados se "
  "esforzarán por garantizar, a más tardar el 11 de diciembre de 2026, que haya un número suficiente de organismos "
  "notificados en la Unión». <b>A once días, la propia página de política de la Comisión, actualizada el 23 de "
  "noviembre, sigue escribiendo «once available» y «link available soon»</b>",
  "Fabricantes de producto con elementos digitales. <b>Léase bien antes de venderlo:</b> obliga a los <b>Estados</b> "
  "y no a las empresas, es obligación <b>de medios</b> y el umbral es <b>agregado en la Unión</b>. Y para producto "
  "<b>crítico del anexo IV</b> la lectura exacta es que <b>la autoevaluación está excluida</b> y que las dos vías de "
  "tercero, organismo notificado o esquema europeo de certificación, están hoy inoperativas"),
 ("22 dic 2026", True, "Vence el mes de la <b>disposición transitoria segunda, apartado 4, del Real Decreto "
  "1032/2026</b> para solicitar el informe del Ministerio que suspende los plazos de los proyectos europeos de "
  "soberanía digital. <b>Aviso: es cómputo propio</b> de fecha a fecha conforme al artículo 30.4 de la Ley 39/2015, "
  "no una fecha que el documento escriba",
  "Promotores de gigafactorías de IA y de supercomputadores. Y ojo al apartado 6 de esa misma disposición: ese "
  "régimen privilegiado <b>no exime del artículo 5</b>"),
 ("23 dic 2026", True, "<b>Sesiones constitutivas de las Cámaras</b>, a las diez horas, según el artículo 5 del "
  "Real Decreto 806/2026",
  "Es la frontera de lo posible por vía ordinaria. Los tres proyectos que importaban caducaron el 6 de octubre: "
  "<b>121/000088</b> de entidades críticas, <b>121/000096</b> de gobernanza de la IA y <b>121/000105</b> de "
  "digitalización del sector financiero. Relanzarlos solo es posible a partir de esa fecha, con Cámaras "
  "constituidas, nuevo Gobierno y tramitación <b>desde cero</b>"),
 ("31 dic 2026", True, "Vence el primer hito de la hoja de ruta coordinada del <b>Grupo de Cooperación NIS</b> en "
  "criptografía postcuántica: hoja de ruta nacional establecida e inicio de la planificación y de los proyectos "
  "piloto de riesgo alto y medio",
  "Administraciones y entidades del ámbito del ENS. España cumple el primer elemento con margen, pero su propio "
  "calendario sitúa el segundo en mayo de 2027"),
 ("31 dic 2026", True, "Cierra la consulta EBA/CP/2026/18, normas técnicas de regulación sobre el marco de gestión "
  "del <b>riesgo operacional</b>",
  "Entidades de crédito. <b>Corrección a lo que este boletín insinuó la semana pasada:</b> su página de consulta "
  "tiene <b>cero menciones</b> a las tecnologías de la información, a DORA y a ciber. Es riesgo operacional del "
  "marco prudencial, <b>no una consulta de resiliencia digital</b>"),
 ("1 ene 2027", True, "Entrada en vigor <b>propuesta</b> de la ley sueca de resiliencia de entidades críticas y de "
  "las cuatro modificaciones que la acompañan, aprobadas el 25 de noviembre de 2026",
  "Quien tenga filial o actividad en Suecia. Y para el pronóstico español: en cuanto Suecia notifique, <b>España se "
  "queda con Bulgaria</b>. Va con la cautela de que la fecha la propone el informe de la comisión y la ley <b>no "
  "está promulgada</b>"),
 ("4 ene 2027", True, "Cierra la consulta EBA/CP/2026/19, normas técnicas de ejecución revisadas sobre decisiones "
  "conjuntas de requisitos prudenciales",
  "Grupos bancarios transfronterizos"),
 ("13 ene 2027", True, "Meta tiene que pedir consentimiento distinto y específico para la función de galería, "
  "explicar para qué sirve y cómo desactivarla, y mantenerla <b>desactivada por defecto incluso para quien ya la "
  "había autorizado</b>",
  "Cualquiera con aplicación móvil que pida permisos agrupados o active funciones por defecto: ese es el criterio "
  "que acaba de costar 805 millones. Y el detalle que explica por qué pudo actuar Italia sola: la infracción "
  "declarada <b>no es del RGPD</b> sino del artículo 122 del código italiano, y <b>el marco de privacidad "
  "electrónica no tiene ventanilla única</b>"),
 ("15 ene 2027", True, "Cierran los comentarios al proyecto de <b>plantilla de evaluación de impacto sobre los "
  "derechos fundamentales</b> del artículo 27.5 del Reglamento de IA, abierto el 16 de noviembre",
  "Responsables del despliegue de alto riesgo y sus asesores. Lo que salga de aquí será <b>de uso obligatorio</b>, "
  "no un modelo orientativo, y se montará como herramienta automatizada en la plataforma única de información"),
 ("30 ene 2027", False, "Entra en aplicación el <b>marco revisado de Solvencia II</b>",
  "Aseguradoras. Es la fecha que ordena su trimestre, por delante de cualquier hito de DORA"),
 ("finales ene 2027", False, "Lanzamiento de la <b>prueba de resistencia de toda la Unión de 2027</b> de la EBA, "
  "con publicación de escenarios",
  "Entidades de crédito participantes. Lleva por primera vez módulo climático y <b>sigue sin módulo ciber</b>"),
 ("feb 2027", False, "Recogida anual del <b>Cuestionario de Riesgo TI</b> del Banco Central Europeo, ampliada desde "
  "septiembre de 2026 por la carta al sector de 7 de julio",
  "Entidades significativas del Mecanismo Único de Supervisión. Es un plazo real y poco difundido"),
 ("12 feb 2027", False, "Meta tiene que comunicar al regulador italiano las medidas adoptadas, noventa días desde la "
  "resolución, que es <b>del 13 de noviembre</b> y no del 14, que es la fecha de la nota de prensa",
  "Seguimiento del caso que ha roto la ventanilla única por la vía de privacidad electrónica"),
 ("13 feb 2027", False, "MTCH, la sociedad de Tinder, tiene que adecuar su herramienta de descarga de datos, tres "
  "meses desde la decisión de la autoridad irlandesa, también <b>del 13 de noviembre</b>",
  "Cualquiera con un portal de autoservicio de derechos del artículo 15. El objeto es preciso: la herramienta «no "
  "proporcionaba a los usuarios todos sus datos personales» y omitía categorías <b>sin avisar</b>"),
 ("22 feb 2027", False, "Vencen los <b>tres meses</b> de las disposiciones transitorias tercera y cuarta del Real "
  "Decreto 1032/2026: las solicitudes de acceso y conexión en tramitación y las suspendidas por concurso de "
  "capacidad que no acrediten los requisitos <b>se denegarán</b>. Cómputo propio de fecha a fecha",
  "Promotores de centros de datos con solicitud viva. <b>No tome los plazos de la nota de prensa del Gobierno</b>, "
  "que dice seis meses: el articulado dice tres"),
 ("8 mar 2027", False, "Fecha indicativa de sesión plenaria del Parlamento Europeo, primera lectura, para la "
  "<b>revisión de la Directiva NIS2</b>, procedimiento 2026/0012(COD)",
  "Quien esté dimensionando su proyecto de adecuación a NIS2. La fase alcanzada hoy es «pendiente de decisión de "
  "comisión», con dictamen de la comisión de mercado interior del 16 de noviembre"),
 ("15 mar 2027", False, "Vence el requerimiento de la autoridad danesa de protección de datos a un organismo "
  "público, que tiene que rehacer su evaluación de riesgos e implantar las medidas necesarias tras <b>47 brechas</b> "
  "de revelación no intencionada en veintiocho meses",
  "Cualquiera con brechas recurrentes del mismo tipo. El razonamiento de la autoridad es el que hay que llevarse: "
  "<b>las brechas repetidas deberían haber llevado a reconsiderar las medidas existentes</b>, y no basta con haber "
  "implantado medidas durante años"),
 ("24 may 2027", False, "Vencen los <b>seis meses</b> de la disposición transitoria quinta del Real Decreto "
  "1032/2026 para los proyectos con permisos otorgados y no conectados, <b>excluidos los requisitos del artículo "
  "5</b>. Transcurridos, <b>caducan los permisos y se ejecutan las garantías</b>. Vence en sábado y se prorroga al "
  "primer día hábil",
  "Promotores con permiso otorgado y obra sin acoplar. Es el único plazo del real decreto con consecuencia "
  "patrimonial automática"),
 ("31 may 2027", False, "Primer hito de la <b>hoja de ruta nacional de criptografía postcuántica</b> del CCN: "
  "gobernanza, políticas, <b>inventario inicial de activos criptográficos</b> y clasificación de casos de uso, más "
  "los proyectos piloto de riesgo alto y medio <b>planificados</b>",
  "Sector público y privado. Y hay que decirlo con el documento delante: la hoja de ruta declara que <b>no crea por "
  "sí misma obligaciones jurídicas</b>"),
 ("22 nov 2027", False, "Vencen los <b>doce meses</b> de la disposición transitoria quinta del Real Decreto "
  "1032/2026 para que los proyectos con permisos otorgados y no conectados que vayan a alojar sistemas de categoría "
  "ALTA se adapten al <b>artículo 5.2</b> y presenten la declaración responsable del <b>5.5</b>",
  "Centros de datos con clientes del sector público. Asimetría deliberada: incumplir esto <b>no caduca los permisos "
  "ni ejecuta garantías</b>, pasa al control posterior del artículo 5.6"),
 ("2 dic 2027", False, "Aplicación del alto riesgo del artículo 6.2 y del anexo III del Reglamento de IA, y con "
  "ello la obligación de evaluación de impacto sobre derechos fundamentales del artículo 27. <b>Es esta la fecha de "
  "fondo</b>, no la del 2 de diciembre de 2026",
  "Quien vaya a ser responsable del despliegue de sistemas del anexo III"),
 ("11 dic 2027", False, "Aplicación general del <b>Reglamento de Ciberresiliencia</b>, artículo 71.2. Y ojo al "
  "artículo 69.3: las obligaciones del artículo 14 alcanzan a <b>todos los productos comercializados antes</b> de "
  "esa fecha, no solo a los nuevos",
  "Todo fabricante, importador y distribuidor de producto con elementos digitales. Dato de encuadre que evita "
  "alarmas falsas: el capítulo IV, donde vive el artículo 35, <b>ya está en aplicación desde el 11 de junio de "
  "2026</b>, pero la evaluación de la conformidad del fabricante no muerde hasta hoy dentro de un año"),
 ("2 ago 2028", False, "Aplicación del alto riesgo del artículo 6.1 y del anexo I del Reglamento de IA",
  "Fabricantes de producto regulado que incorpore IA"),
 ("2 ago 2030", False, "Adecuación de los sistemas de IA de alto riesgo destinados a ser usados por autoridades "
  "públicas, artículo 111.2 en su nueva redacción",
  "Administraciones públicas y sus proveedores"),
 ("31 dic 2030", False, "Horizonte de la hoja de ruta del CCN para la migración postcuántica de los servicios y "
  "casos de uso de <b>riesgo alto</b>",
  "Sector público y privado. El documento lo llama horizonte y dice que se priorizará, no que se cumplirá"),
 ("31 dic 2035", False, "Horizonte de la hoja de ruta del CCN para la migración postcuántica de los sistemas de "
  "<b>riesgo medio</b> y, en lo técnica y económicamente viable, de los de <b>riesgo bajo</b>",
  "Sector público y privado"),
]

TITS = {
 "es":  "Cero normativa de ciberseguridad sobre 1.589 asuntos del Boletín Oficial, elecciones el domingo y un "
        "Gobierno en funciones que no puede presentar proyectos de ley, mientras la Diputación Permanente convalida "
        "cinco reales decretos-leyes con las Cortes disueltas",
 "eu":  "Suecia aprueba su ley de entidades críticas y deja a España sola con Bulgaria en cuanto notifique, y el "
        "hito de organismos notificados del Reglamento de Ciberresiliencia vence en once días con la Comisión "
        "escribiéndolo todavía en futuro",
 "fin": "El Diario Oficial corrige la norma técnica de las pruebas de penetración de DORA y amplía a cualquier "
        "proveedor la regla de independencia del probador, mientras la lista de proveedores críticos cumple 377 días "
        "sin actualizar",
 "std": "Cuatro normas cambian de etapa en la semana, la que dará formato a la notificación de incidentes de IA se "
        "movió seis días antes, y el sitio del comité europeo de normalización de IA vuelve a resolver",
 "ai":  "Dos obligaciones del Reglamento de IA vencen pasado mañana y las dos traen excepciones que hay que leer "
        "antes de alarmar a nadie, justo cuando España sigue sin régimen sancionador porque su proyecto caducó",
 "thr": "Tres vulnerabilidades de los controladores de refrigeración entran en el catálogo de explotadas y el "
        "fabricante registra un CVE nuevo de 9,8 sin parche, pero ninguna autoridad lo vincula con los ataques a los "
        "supermercados",
}

# (seccion, marcas, prioritario, titular, que_cambia, por_que, que_leer, aviso)
ITEMS = []

ITEMS += [

("es", f"Seguimiento del incumplimiento · a {FECHA_TXT}", True,
 f"España es el <b>único Estado de los veintisiete ausente de las dos listas de transposición a la vez</b>, y sus "
 f"dos asuntos de Luxemburgo acumulan ya {DOS_EUR} euros pedidos, {DOS_DIARIO} euros más cada día",
 f"Este bloque va todas las semanas, se haya movido algo o no. A día de hoy han pasado <b>{CER_DIAS} días</b> desde "
 f"que venció el plazo del 17 de octubre de 2024 para las dos directivas, lo que da <b>{CER_EUR} euros</b> en el "
 f"<b>C-616/26</b> de entidades críticas y <b>{NIS2_EUR} euros</b> en el <b>{NIS2_ASUNTO}</b> de NIS2. "
 f"<b>Total: {DOS_EUR} euros</b>, y el delta de la semana son <b>{DOS_SEMANA} euros</b> que ya no se recuperan "
 f"transponiendo después. Lo nuevo de la ventana es el contexto, y es lo que convierte la cifra en pronóstico. "
 f"<b>Reverificado hoy el registro europeo de medidas nacionales de ejecución, con los tres predicados correctos y "
 f"prueba de control superada:</b> <b>305 medidas de NIS2 de 25 Estados</b>, faltando <b>España e Irlanda</b>, y "
 f"<b>221 medidas de entidades críticas de 24 Estados</b>, faltando <b>Bulgaria, España y Suecia</b>. Cruzando las "
 f"dos listas, <b>España es el único Estado que no aparece en ninguna</b>: Irlanda sí tiene una medida de entidades "
 f"críticas y Bulgaria sí tiene una de NIS2. <b>Cero notificaciones nuevas en la ventana</b> para las dos "
 f"directivas, y el dato que mide el estancamiento: en entidades críticas <b>no entra una notificación desde el 1 "
 f"de julio de 2025</b>.",
 f"Porque es el argumento con el que se explica a un consejo por qué un real decreto-ley es probable, y esta semana "
 f"ha ganado una pieza de contexto que no tenía. Las dos cautelas de siempre, que protegen a quien repita la cifra: "
 f"es <b>lo pedido por la Comisión, no lo impuesto</b>, y el tanto alzado es <b>el importe más elevado de los "
 f"dos</b>, no la suma del diario y del mínimo. Y la que convierte el dato en incentivo: <b>el contador se detiene "
 f"al transponer, no al dictarse sentencia</b>. Las dos comprobaciones obligatorias de cada lunes, hechas y con "
 f"prueba de control. <b>Primera: sigue sin haber sentencia, conclusiones ni auto</b> en ninguno de los dos "
 f"asuntos; barridos los tipos documentales de los dos números, solo existe el aviso de recurso de cada uno, y la "
 f"prueba de control sobre asuntos de 2021 a 2023 devuelve cuarenta y seis documentos con sentencias, conclusiones "
 f"y autos, de modo que el método detecta lo que hay. <b>Segunda: ningún aviso nuevo de asunto por incumplimiento "
 f"en el Diario Oficial serie C</b> que invoque ninguna de las dos directivas ni DORA entre el 23 y el 29 de "
 f"noviembre; los tres de NIS2 siguen siendo los del 16 de noviembre, verificado por fecha de documento <b>y</b> por "
 f"fecha de publicación, que es donde se habría caído la comprobación. Y la comparación europea, que sitúa la cifra "
 f"española: Irlanda {IE_DIARIO} diarios con mínimo de {IE_MINIMO}, España {NIS2_DIARIO} con {NIS2_MINIMO}, Francia "
 f"{FR_DIARIO} con {FR_MINIMO}. <b>Dato nuevo y más fuerte de lo que parece: no existe ni un solo aviso de recurso "
 f"por incumplimiento que invoque DORA, en toda la serie.</b> No es «ninguno esta semana», es ninguno nunca.",
 'El aviso del <a href="http://data.europa.eu/eli/C/2026/5893/oj" @L>asunto C-1080/26, Diario Oficial serie C, '
 'C/2026/5893 de 16 de noviembre de 2026</a>, y el del '
 '<a href="http://data.europa.eu/eli/C/2026/3986/oj" @L>C-616/26, C/2026/3986 de 3 de agosto</a>, los dos '
 'reverificados hoy en su texto. Los dos paralelos, para la comparación: '
 '<a href="http://data.europa.eu/eli/C/2026/5892/oj" @L>C-1076/26, Irlanda</a> y '
 '<a href="http://data.europa.eu/eli/C/2026/5894/oj" @L>C-1089/26, Francia</a>.',
 "Tres cautelas, y una es una corrección a lo que este boletín publicó hace siete días. <b>La corrección:</b> la "
 "divergencia de literalidad del cómputo de días <b>no separa a España de Irlanda y Francia</b>, como se escribió. "
 "El aviso español de entidades críticas usa <b>la misma fórmula</b> que los de Irlanda y Francia, «el día "
 "siguiente a la expiración del plazo», de modo que el único documento discrepante es el aviso de NIS2, anómalo "
 "incluso frente al otro aviso español. Se menciona como posible imprecisión de redacción, <b>no como criterio de "
 "la Comisión frente a España</b>. La segunda, sobre el alcance de los ceros judiciales: el repositorio europeo es "
 "concluyente para <b>documentos publicados</b>, pero el buscador de jurisprudencia del Tribunal <b>sirve la "
 "cáscara de una aplicación de navegador sin dato del asunto</b> y su calendario judicial responde con navegación "
 "institucional y cero números de asunto, de modo que <b>una vista o una sentencia señaladas y no publicadas no se "
 "verían desde aquí</b>. Queda declarado, y con una precisión respecto de ediciones anteriores: ese calendario "
 "<b>no deniega el acceso, está vacío de contenido útil</b>. Y la tercera, de barrido: al buscar por número de "
 "asunto hay que distinguir el prefijo, porque existe un <b>T-616/26 del Tribunal General</b> que no tiene nada que "
 "ver con el asunto de entidades críticas y que aparece como si fuera un segundo documento suyo."),

("es", "Elecciones generales · Gobierno en funciones · Diputación Permanente", True,
 "La vía ordinaria para transponer NIS2 y entidades críticas queda cerrada hasta que haya Gobierno nuevo, y la "
 "misma semana demuestra que la vía rápida funciona de extremo a extremo: <b>cinco reales decretos-leyes "
 "convalidados con las Cortes disueltas</b>",
 "El <b>domingo 29 de noviembre de 2026</b> se celebraron las elecciones generales convocadas por el artículo 2 del "
 "<b>Real Decreto 806/2026</b>, de 5 de octubre. Desde ese día el Gobierno <b>cesa y queda en funciones</b>, "
 "artículo 21.1 de la Ley 50/1997, y el <b>artículo 21.5.b)</b> le prohíbe «presentar proyectos de ley al Congreso "
 "de los Diputados o, en su caso, al Senado». Las Cámaras no se reúnen en sesión constitutiva hasta el <b>23 de "
 "diciembre a las diez horas</b>, artículo 5 del mismo real decreto. Y el <b>26 de noviembre</b>, dos días antes de "
 "las elecciones y con las Cortes ya disueltas, la <b>Diputación Permanente del Congreso convalidó cinco reales "
 "decretos-leyes</b> de una sentada, del 37/2026 al 41/2026, publicados en el Boletín Oficial del 28 de noviembre "
 "con la fórmula del <b>artículo 86.2 de la Constitución</b>. Sumado a lo anterior: <b>nueve reales decretos-leyes "
 "aprobados desde la disolución del 6 de octubre</b>, del 37/2026 al 45/2026, en los Consejos del 17 y el 20 de "
 "noviembre y en el del <b>martes 24</b>, que es el único de la ventana. <b>Ninguno de los nueve es de "
 "ciberseguridad y ninguno transpone NIS2, entidades críticas ni DORA</b>, verificado sobre el texto íntegro.",
 "Porque cierra el pronóstico que este boletín viene estrechando desde octubre, y lo cierra con las dos mitades "
 "puestas. <b>La mitad que bloquea:</b> los tres proyectos que importaban caducaron el 6 de octubre y están "
 "publicados como caducados en el boletín de la Cámara del 4 de noviembre, de modo que relanzarlos exige Cámaras "
 "constituidas, Gobierno nuevo y empezar de cero, lo que sitúa cualquier ley ordinaria <b>no antes del segundo "
 "semestre de 2027</b> y con 2028 como caso central. <b>La mitad que habilita:</b> el circuito del real "
 "decreto-ley funciona con las Cámaras disueltas, incluido su control parlamentario por la Diputación Permanente, y "
 "se ha usado nueve veces en siete semanas. Es decir, y es la frase que conviene llevar a un cliente: <b>no es "
 "falta de instrumento, es falta de decisión</b>. Y un matiz jurídico que hay que dar con honradez porque nadie lo "
 "ha resuelto: <b>el artículo 21.5 NO incluye la aprobación de reales decretos-leyes entre las facultades prohibidas "
 "al Gobierno en funciones</b>. No la prohíbe, pero tampoco la autoriza, y el apartado 21.3 somete cualquier otra "
 "medida a «casos de urgencia debidamente acreditados o razones de interés general cuya acreditación expresa así lo "
 "justifique». <b>No se ha podido verificar en fuente primaria ningún criterio del Consejo de Estado ni "
 "jurisprudencia constitucional al respecto</b>, y no se afirma en ningún sentido.",
 'El <a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-20742" @L>Real Decreto 806/2026, de 5 de '
 'octubre</a>, de disolución y convocatoria, y la <a href="https://www.boe.es/buscar/act.php?id=BOE-A-1997-25336" '
 '@L>Ley 50/1997 del Gobierno</a>, artículo 21. Las cinco convalidaciones, por ejemplo la del '
 '<a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-25023" @L>Real Decreto-ley 40/2026</a>. Y el '
 '<a href="https://www.congreso.es/public_oficiales/L15/CONG/BOCG/D/BOCG-15-D-610.PDF" @L>Boletín Oficial de las '
 'Cortes Generales, serie D, número 610, de 4 de noviembre de 2026</a>, con las relaciones de iniciativas '
 'caducadas.',
 "<b>Laguna declarada, y es la más importante de esta edición: no se publica el reparto de escaños.</b> El portal "
 "oficial de resultados del Ministerio del Interior, que es "
 "<b>resultados.29neleccionesgenerales.es</b>, <b>devuelve error 403 desde este entorno</b> en todas sus rutas, "
 "incluido el fichero de datos, y lo mismo el portal del propio Ministerio y el de información electoral. Se "
 "intentó con tres captadores distintos. Por tanto: <b>no reconfirmado en fuente primaria esta semana</b>. Circulan "
 "cifras concretas de reparto, y este boletín <b>no las publica</b> porque no ha podido leerlas en el documento "
 "oficial, que es exactamente la regla que lo hace fiable. Y conviene añadir lo que sí se sostiene sin el portal, "
 "porque matiza cualquier cifra que llegue por otra vía: el escrutinio general lo hacen las <b>Juntas Electorales "
 "Provinciales</b> y la <b>proclamación de electos es posterior</b>, de modo que cualquier reparto de hoy es "
 "<b>provisional</b> y el voto de residentes en el exterior puede mover escaños en provincias ajustadas. Dos "
 "correcciones de arrastre, además: el dominio <b>resultados.generales26.es</b> que traía el método de este "
 "boletín <b>no existe</b>, no resuelve en el sistema de nombres; y hubo elección a <b>ambas Cámaras</b>, de modo "
 "que si no hay dato del Senado es laguna del portal y no ausencia de elección. Lo decisivo para este boletín, en "
 "todo caso, <b>no depende de quién haya ganado</b>: el bloqueo de la vía ordinaria sale del artículo 21.5.b) y del "
 "calendario, no del resultado."),
]

ITEMS += [

("es", "CCN-STIC 823 y 858 · Nube y proveedores en local", False,
 "El Centro Criptológico Nacional reescribe de arriba abajo su guía de uso seguro de servicios en la nube y la "
 "reorganiza por <b>ciclo de vida del servicio, con la reversibilidad dentro</b>",
 "El <b>23 de noviembre de 2026</b> el CCN publicó la actualización de dos guías. La <b>CCN-STIC 823, «Uso Seguro "
 "de Servicios en la Nube»</b>, es una revisión integral de la edición de septiembre de 2020: actualiza el marco "
 "normativo al Real Decreto 311/2022, al RGPD y a la ley orgánica de protección de datos, y <b>se reorganiza por el "
 "ciclo de vida del servicio</b>, de la planificación y la contratación a la implantación, la operación, la "
 "supervisión y la <b>reversibilidad</b>. Incorpora trazabilidad con el Esquema Nacional de Seguridad, los "
 "conceptos de contenedores y funciones como servicio, el <b>refuerzo de la medida op.pl.5 con el catálogo de "
 "productos y servicios de seguridad certificados</b> y una <b>matriz de responsabilidades cliente y proveedor</b>. "
 "La <b>CCN-STIC 858</b>, de implantación de sistemas de software como servicio en modo local, se alinea con el "
 "Real Decreto 311/2022 y <b>reúne en un solo documento las tres guías que el proveedor debe entregar al "
 "cliente</b>: instalación, uso seguro y relación proveedor y cliente.",
 "Porque es lo único accionable que ha publicado una autoridad española en toda la ventana, y porque las dos cosas "
 "que añade son las que un cliente no tiene resueltas. La primera es la <b>reversibilidad</b>: salir de un "
 "proveedor de nube con los datos y con el servicio es la parte del contrato que nunca se negocia y la que decide "
 "el coste real de la dependencia; tenerla en una guía del CCN da palanca en una mesa de negociación. La segunda es "
 "la <b>matriz de responsabilidades</b>, que es la herramienta que convierte el «modelo de responsabilidad "
 "compartida» del proveedor en una lista de quién hace qué, que es lo que pide un auditor. Y conviene saber "
 "exactamente qué peso tienen: <b>las guías CCN-STIC no son normativa</b>, y lo dice el propio portal del Esquema "
 "Nacional de Seguridad, «no tienen carácter normativo: ayudan a cumplir los requisitos del Real Decreto 311/2022 y "
 "de las Instrucciones Técnicas de Seguridad». No son una Instrucción Técnica y no crean obligación nueva.",
 'La nota del CCN, <a href="https://www.ccn.cni.es/es/actualidad-ccn/1413-el-centro-criptologico-nacional-actualiza-'
 'las-guias-sobre-servicios-en-la-nube-y-soluciones-en-modo-local" @L>«El Centro Criptológico Nacional actualiza '
 'las guías sobre servicios en la nube y soluciones en modo local», de 23 de noviembre de 2026</a>.',
 "Dos avisos de método. <b>El primero, y hay que decirlo porque afecta a cualquiera que vigile el ENS:</b> la "
 "página de novedades del portal del Esquema Nacional de Seguridad <b>no recoge esta actualización</b>, que sí "
 "publicó el portal del CCN. Los dos canales del mismo organismo están <b>desincronizados</b>, y quien use solo el "
 "del ENS se habría llevado un cero falso en esta ventana. Hay que barrer los dos. <b>El segundo:</b> la nota "
 "<b>no da número de versión, ni fecha de edición de las guías, ni enlace al documento</b>, de modo que no se "
 "puede citar una versión concreta. Y la laguna que se declara una vez más: el portal del CCN-CERT devuelve un reto "
 "antirrobot por cuarta edición consecutiva, de modo que <b>el índice de guías no se ha podido verificar "
 "directamente</b> y no cabe descartar que haya alguna guía publicada que el portal del CCN no haya anunciado."),

("es", "Registro de certificaciones del ENS", False,
 "<b>3.422 certificados</b> en el registro de gobernanza del CCN, y la hipótesis que este boletín traía sobre el "
 "contador de portada <b>queda refutada</b>: no es el mismo dato con retraso, es otra métrica",
 "Leído hoy, <b>30 de noviembre de 2026</b>, el registro de gobernanza del CCN da <b>3.422 certificados</b>: "
 "<b>74</b> de categoría básica, <b>1.888</b> media, <b>1.054</b> alta y <b>406</b> por perfil de cumplimiento "
 "específico, que suman exactamente el total. La edición pasada dio 3.415 en esa misma fuente, de modo que la "
 "semana añade <b>siete</b>. Lo que se cae es la hipótesis de seguimiento: este boletín propuso que el contador de "
 "portada del portal del ENS era el registro <b>con una semana de retraso</b>, porque marcaba 3.455, que era el "
 "valor del registro siete días antes. <b>Si eso fuera cierto, hoy el portal marcaría 3.415. Marca 3.580</b>, o sea "
 "<b>158 más que el registro, no menos</b>. Y el desglose lo remata: el portal va <b>muy por encima</b> en básica, "
 "97 frente a 74, y en perfil específico, 567 frente a 406, y <b>por debajo</b> en media y alta. <b>Un retraso "
 "temporal no puede mover categorías en signos opuestos a la vez</b>: desplaza en el tiempo, no reclasifica. Son "
 "dos métricas distintas.",
 "Porque es una cifra que David usa en conversaciones de adecuación y porque la hipótesis equivocada llevaba a "
 "comparar peras con manzanas. La regla operativa que queda fijada: <b>citar siempre el registro de gobernanza y "
 "no mezclar nunca las dos cifras en la misma serie</b>. Pista del motivo, no confirmada en fuente primaria: el "
 "portal del ENS rotula su cifra «Certificados de Conformidad <b>publicados</b>» y la desglosa por sector, mientras "
 "el registro rotula «TODOS» sobre certificados <b>en vigor</b>; acumulado frente a vigente explicaría el signo, "
 "pero <b>ninguno de los dos portales publica la definición de su contador ni una fecha de actualización</b>, y por "
 "eso no se afirma. Y una segunda regla, que esta semana se ha ganado a las malas: <b>es un contador vivo</b>. "
 "Entre la captura del pase de investigación y la del pase de verificación subió una unidad en categoría media. "
 "<b>Hay que fechar la captura</b> o decir «más de 3.400»; publicar un número a secas es publicar algo que ya no "
 "está en la pantalla.",
 'El <a href="https://gobernanza.ccn-cert.cni.es/certificados" @L>registro de certificados del CCN</a>, leído el 30 '
 'de noviembre de 2026, y la portada del <a href="https://ens.ccn.cni.es/" @L>portal del Esquema Nacional de '
 'Seguridad</a>.',
 "Se retira del seguimiento la hipótesis del desfase de una semana, y se corrige además una afirmación de "
 "arrastre: la edición pasada dijo que el registro había <b>bajado</b> de 3.455 a 3.415 en una semana, lo que "
 "apuntaba a certificados vencidos sin renovar. Con los números de hoy, <b>3.415 a 3.422</b>, la serie del registro "
 "sube, de modo que aquella bajada era <b>un artefacto de comparar las dos fuentes distintas</b>, no una pérdida de "
 "certificados. Queda corregido. Y una laguna de esta semana: la cifra del portal del ENS <b>no se ha podido "
 "reconfirmar en el pase de verificación</b>, porque el portal devuelve un reto antirrobot y su contador lo pinta "
 "el navegador; el valor de 3.580 viene del pase de investigación. <b>No reconfirmado en fuente primaria esta "
 "semana</b> para esa segunda cifra, lo que no afecta a la conclusión, que es aritmética y se sostiene con los dos "
 "desgloses."),

("es", "Orden TDF/1278/2026 · Tecnologías cuánticas", False,
 "El único acto con efecto jurídico y contenido de ciberseguridad publicado en España en toda la ventana son unas "
 "bases de ayudas que financian <b>encriptación postcuántica</b>, y entró en vigor el domingo",
 "La <b>Orden TDF/1278/2026, de 19 de noviembre</b>, establece las bases reguladoras de las ayudas a proyectos que "
 "impulsen las tecnologías cuánticas y el ecosistema cuántico en España. Se publicó el <b>28 de noviembre</b> y, por "
 "su disposición final segunda, <b>entró en vigor el 29</b>, el último día de la ventana. Entre los tipos de "
 "proyecto financiables, su artículo 2.1 cita literalmente <b>«e) Encriptación postcuántica para la protección de "
 "bases de datos e infraestructuras clave»</b> y <b>«f) Ciberseguridad»</b>. Ejecuta la estrategia española de "
 "tecnologías cuánticas, cuya prioridad 5 es «Reforzar la privacidad y la confidencialidad de la información en el "
 "mundo postcuántico». La gestiona <b>Red.es</b> como organismo intermedio, con cofinanciación del Fondo Europeo de "
 "Desarrollo Regional 2021-2027, y el plazo máximo de ejecución de los proyectos es de <b>treinta y seis meses</b> "
 "desde la resolución de concesión.",
 "Porque es lo único que un cliente puede aprovechar esta semana, y porque hay tres cosas que un titular apresurado "
 "cuenta mal. <b>Primera, y es la que cambia el titular:</b> esas letras van dentro de un párrafo que empieza "
 "«Proyectos que implementen casos de uso que hagan uso de tecnologías cuánticas», de modo que <b>la ciberseguridad "
 "es financiable solo como caso de uso de tecnología cuántica</b>. No es una línea de ayudas de ciberseguridad y no "
 "debe venderse como tal. <b>Segunda:</b> la orden <b>no fija importe ni cuantía global y no abre convocatoria</b>; "
 "el crédito y las intensidades máximas de ayuda se determinan en cada convocatoria futura. <b>Tercera:</b> las "
 "cifras grandes que aparecen en su preámbulo, los mil millones de la iniciativa emblemática europea, los más de "
 "cuatrocientos millones de su segunda fase y los veintidós millones de un proyecto previo, <b>son contexto europeo "
 "y de proyectos anteriores, no presupuesto de esta orden</b>. Quien las cite como dinero disponible se equivoca en "
 "todo el orden de magnitud.",
 'La <a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-25080" @L>Orden TDF/1278/2026, de 19 de '
 'noviembre</a>, en el Boletín Oficial del Estado de 28 de noviembre de 2026.',
 "Un matiz que importa precisamente en un boletín de gobierno y cumplimiento, donde «obligación» se lee como deber "
 "de cumplimiento: la orden <b>sí impone obligaciones</b>, en sus artículos 9 y 10, pero <b>solo a quien solicite y "
 "resulte beneficiario</b> de una convocatoria futura. Lo correcto es decir que <b>no impone ninguna obligación a "
 "nadie por el hecho de existir</b>, no que no imponga obligaciones. Y un aviso de barrido que queda anotado: este "
 "documento está en la sección <b>III, «Otras disposiciones»</b>, y no en la I de disposiciones generales, de modo "
 "que un barrido que solo mire la sección I por ser «las disposiciones generales» pierde el único documento de la "
 "semana con epígrafe de ciberseguridad."),

("es", "INCIBE-CERT · Divulgación coordinada sobre producto español", False,
 "El equipo de respuesta español publica cuatro avisos de divulgación coordinada propia sobre productos de uso "
 "español, y uno lleva una marca que cualquier cliente reconoce: <b>credenciales codificadas en el código de una "
 "aplicación de pagos</b>",
 "Veinte avisos del INCIBE-CERT en la ventana, del 23 al 27 de noviembre, y lo que distingue a cuatro de ellos es "
 "que son <b>divulgación coordinada propia sobre productos españoles o de uso español</b>, que es donde ese equipo "
 "aporta lo que no aporta nadie. El más relevante por marca y por sector: <b>«Uso de credenciales codificadas en "
 "Bizum Pay para Android»</b>, publicado el <b>26 de noviembre de 2026</b>, importancia <b>alta</b>, etiquetado "
 "como día cero y coordinado por el propio INCIBE. Los otros tres: inyección de SQL en un producto de gestión de "
 "una empresa española el 24, múltiples vulnerabilidades en un portal de empleo el 24 y múltiples vulnerabilidades "
 "en una plataforma web el 25, los tres de importancia alta. Y entre los avisos de importancia crítica de la "
 "semana, productos de un fabricante de control de aplicaciones el 27, de telefonía empresarial el 26, de "
 "transferencia de ficheros el 25 y veintitrés vulnerabilidades en productos de un fabricante de "
 "virtualización el 25.",
 "Porque <b>credenciales codificadas en el código de una aplicación de pagos</b> es el tipo de hallazgo que un "
 "cliente entiende sin traducción y que vale para tres conversaciones distintas. Para la de desarrollo seguro: un "
 "secreto incrustado en el binario está al alcance de cualquiera que lo descompile, y no hay rotación posible sin "
 "publicar una versión nueva. Para la de cadena de suministro: si su organización integra esa aplicación o su "
 "biblioteca, el defecto es suyo también. Y para la de gobierno de la divulgación coordinada: <b>el equipo español "
 "coordinó el aviso</b>, lo que significa que hubo un canal, un plazo y un fabricante que respondió, que es "
 "exactamente lo que el artículo 12 de NIS2 pide a los Estados y lo que el Reglamento de Ciberresiliencia va a "
 "exigir a los fabricantes.",
 'El aviso <a href="https://www.incibe.es/incibe-cert/alerta-temprana/avisos/uso-de-credenciales-codificadas-en-'
 'bizum-pay-para-android" @L>«Uso de credenciales codificadas en Bizum Pay para Android», de 26 de noviembre de '
 '2026</a>, y el <a href="https://www.incibe.es/incibe-cert/alerta-temprana/avisos" @L>listado de avisos del '
 'INCIBE-CERT</a>.',
 "Dos lagunas declaradas, porque el sitio del INCIBE ha sido la fuente más inestable de la semana. <b>No se ha "
 "podido alcanzar la sección de avisos de sistemas de control industrial</b>, de modo que <b>no se puede afirmar "
 "nada sobre avisos industriales del INCIBE-CERT en la ventana</b>, lo que es relevante justo esta semana por lo de "
 "los controladores de refrigeración. Y <b>no se ha podido alcanzar la bitácora de ciberseguridad</b>, que es donde "
 "va el contenido de incidentes: la ruta que este boletín tenía fichada devuelve un <b>error 200 sirviendo la "
 "página de «no se ha encontrado»</b>, y la variante del menú cierra la conexión. <b>Hay que encontrar la ruta "
 "viva</b>, y queda como pendiente prioritario. Los veinte avisos cubren del 23 al 27; <b>el 28 y el 29 no están "
 "cubiertos</b> y son fin de semana. Control de desbordamiento superado: se paginó hasta recoger avisos del 19 de "
 "noviembre, cuatro días antes del inicio de la ventana, lo que demuestra que el listado no estaba truncado."),
]

ITEMS += [

("eu", "Suecia · Transposición de la Directiva de entidades críticas", True,
 "El Parlamento sueco aprobó <b>por aclamación el 25 de noviembre</b> su ley de resiliencia de entidades críticas, "
 "y con ella cinco leyes a la vez, pero <b>no está promulgada y no está notificada</b>",
 "El <b>25 de noviembre de 2026</b> el Riksdag adoptó la proposición <b>2025/26:303</b> sobre el informe de su "
 "comisión de defensa <b>2026/27:FöU4</b>, titulado «En ny lag för ökad motståndskraft hos kritiska "
 "verksamhetsutövare». El resultado, literal del expediente: <b>«Kammaren biföll utskottets förslag»</b>, con tipo "
 "de decisión <b>«acklamation»</b> y asunto cerrado. Lo aprobado son <b>cinco leyes</b>: la nueva ley de "
 "resiliencia de operadores críticos y modificaciones de la ley del registro de antecedentes penales, la de "
 "transparencia y secreto, la de protección de la seguridad y la <b>ley sueca de ciberseguridad de 2025</b>, que es "
 "su norma de NIS2 ya en vigor. Finalidad declarada por el propio informe: <b>«Regeringens förslag genomför EU:s "
 "direktiv om kritiska entiteters motståndskraft, det så kallade CER-direktivet»</b>. Secuencia completa: ajuste el "
 "17, licencia de imprenta el 18, puesta en orden del día el 24, debate y decisión el 25.",
 "Porque es el movimiento que estrecha el pronóstico español más que ningún otro de la ventana, y porque las tres "
 "cautelas son la diferencia entre informar y exagerar. <b>Una, no está promulgada:</b> no tiene número en el "
 "boletín oficial sueco, y el escrito formal del Parlamento al Gobierno, que es el paso previo a la promulgación, "
 "<b>figura vacío en el propio expediente</b>. <b>Dos, la entrada en vigor va en condicional:</b> el documento dice "
 "<b>«föreslås träda i kraft den 1 januari 2027»</b>, se propone que entren en vigor, porque quien lo dice es el "
 "informe de la comisión. <b>Tres, y es la que decide el recuento: aprobar no es notificar.</b> Consultado hoy el "
 "registro europeo de medidas nacionales, <b>Suecia sigue a cero en entidades críticas</b>, y la cifra de la "
 "Comisión no se mueve hasta la notificación. Prueba de control de que ese cero es real: <b>Suecia sí aparece en "
 "NIS2 con trece medidas</b>, de modo que su canal funciona y la ausencia no es un fallo de indexación por país. "
 "Cuando notifique, <b>España se queda con Bulgaria</b>.",
 'El expediente completo en el repositorio de datos abiertos del Parlamento sueco, '
 '<a href="https://data.riksdagen.se/dokumentstatus/HE01F%C3%B6U4.json" @L>informe 2026/27:FöU4</a>, con la fecha '
 'de la decisión en los campos de actividad y de decisión del propio expediente.',
 "Dos trampas de fecha que esta semana han estado a punto de morder, y las dos quedan documentadas. <b>La "
 "primera:</b> el campo de fecha del expediente sueco marca el <b>18 de noviembre</b>, y <b>no es la fecha de la "
 "decisión sino la de la licencia de imprenta</b>, que figura como tal en la lista de actividades del mismo "
 "documento. Anclarse en él habría fechado la aprobación una semana antes y la habría dejado <b>fuera de la "
 "ventana</b>. La fecha buena está en el campo de actividad con código de decisión y en el campo de fecha y hora "
 "de la decisión. <b>La segunda:</b> una decisión por aclamación <b>no deja rastro de votación nominal</b>, no "
 "genera identificador de votación y buscar el recuento devuelve nada. Pedir «el resultado de la votación» y no "
 "encontrar tabla de votos es un <b>cero falso</b>: el resultado está en el campo de decisión de la Cámara. Y una "
 "laguna: el boletín oficial sueco deniega el acceso automatizado, de modo que el estado de publicación en el "
 "boletín queda <b>no reconfirmado en fuente primaria esta semana</b>, suplido con el conjunto de datos abiertos "
 "del Parlamento y con el escrito al Gobierno vacío, que son dos indicios convergentes de que no está promulgada."),

("eu", "Reglamento de Ciberresiliencia · Artículo 35.2", True,
 "A <b>once días</b> del hito de organismos notificados, la propia página de política de la Comisión, actualizada "
 "el 23 de noviembre, sigue escribiendo en futuro: <b>«once available»</b> y <b>«link available soon»</b>",
 "El <b>artículo 35.2 del Reglamento (UE) 2024/2847</b> dice, literal del texto español del Diario Oficial: <b>«Los "
 "Estados se esforzarán por garantizar, a más tardar el 11 de diciembre de 2026, que haya un número suficiente de "
 "organismos notificados en la Unión para llevar a cabo evaluaciones de la conformidad, con objeto de evitar cuellos "
 "de botella y obstáculos para el acceso al mercado»</b>. Vence dentro de <b>once días</b>. La página de política de "
 "la Comisión sobre evaluación de la conformidad del Reglamento, cuya <b>última actualización declarada es el 23 de "
 "noviembre de 2026</b>, el primer día de la ventana, sigue diciendo que el censo europeo lista los organismos "
 "notificados <b>«including (once available) for the CRA»</b> y que el grupo de trabajo de organismos notificados "
 "del Reglamento tendrá <b>«link available soon»</b>. En la misma ventana, <b>cero normas armonizadas del "
 "Reglamento citadas en el Diario Oficial</b>: la única decisión de ejecución sobre normas armonizadas publicada, "
 "del 26 de noviembre, es de aparatos domésticos de cocción a gas.",
 "Porque es el hito que un fabricante de producto con elementos digitales tiene encima y porque hay cuatro cosas "
 "que hay que decir bien o se sobrevende. <b>Una:</b> obliga a los <b>Estados</b>, no a las empresas. <b>Dos:</b> "
 "es obligación <b>de medios</b>, «se esforzarán por garantizar», no de resultado. <b>Tres:</b> el umbral es "
 "<b>agregado en la Unión</b>, no un cupo por Estado. <b>Y cuatro, que es la corrección más importante de este "
 "asunto:</b> este boletín dijo que para producto <b>crítico del anexo IV</b> el organismo notificado es obligatorio "
 "y que hoy no hay vía de tercero. <b>Es inexacto.</b> El artículo 32.4 remite al 32.3, que ofrece <b>tres</b> "
 "vías, y la letra c) es un esquema europeo de certificación de la ciberseguridad a nivel al menos sustancial, que "
 "<b>no pasa por organismo notificado del Reglamento</b>. La formulación correcta, y es más fuerte: para el anexo IV "
 "<b>la autoevaluación está excluida</b>, solo hay dos caminos, organismo notificado o esquema europeo de "
 "certificación, y <b>hoy ninguno de los dos está operativo</b>, porque la vía de certificación exige un acto "
 "delegado del artículo 27.9 que no consta adoptado. Y un dato de encuadre que evita alarmas falsas: el capítulo IV, "
 "donde vive el artículo 35, <b>está en aplicación desde el 11 de junio de 2026</b>, pero la evaluación de la "
 "conformidad del fabricante no muerde hasta el <b>11 de diciembre de 2027</b>. Es un problema de oferta y de "
 "preparación, no un incumplimiento de fabricantes hoy.",
 'La página de la Comisión sobre <a href="https://digital-strategy.ec.europa.eu/en/policies/cra-conformity-'
 'assessment" @L>evaluación de la conformidad del Reglamento de Ciberresiliencia</a>, actualizada el 23 de '
 'noviembre de 2026, y el <a href="https://publications.europa.eu/resource/celex/32024R2847" @L>texto del '
 'Reglamento (UE) 2024/2847</a>.',
 "Dos precisiones de honradez. <b>La primera, sobre el cero:</b> las dos citas de la Comisión son exactas, pero "
 "<b>ninguna fuente accesible afirma que haya cero organismos notificados</b>. La página escribe en futuro y de ahí "
 "se <b>infiere</b> el cero; no lo declara. El censo que lo acreditaría exige una clave incrustada en el frontal de "
 "la propia aplicación de la Comisión y su uso está bloqueado por la política de este entorno: <b>no se ha eludido "
 "ni se eludirá por iniciativa propia</b>. Para el recuento en sí, por tanto, <b>no reconfirmado en fuente primaria "
 "esta semana</b>. Lo que sí se afirma, y basta, es que la Comisión sigue redactándolo en futuro a once días del "
 "hito. <b>La segunda, una corrección aritmética de arrastre:</b> la edición pasada publicó «a dieciocho días», que "
 "era la cuenta correcta <b>el 23 de noviembre</b> y que se arrastró sin recalcular. Hoy son <b>once</b>. Es el tipo "
 "de error que cualquier lector comprueba con un calendario, y queda corregido."),

("eu", "Petición de normalización M/606 · Prórroga de tres meses", False,
 "La Comisión amplió el <b>10 de noviembre</b> en <b>tres meses</b> el plazo de entrega de todas las normas "
 "verticales del Reglamento de Ciberresiliencia, y las dos primeras normas europeas <b>todavía no dan presunción de "
 "conformidad</b>",
 "La página de normalización del Reglamento de Ciberresiliencia, <b>actualizada el 23 de noviembre de 2026</b>, "
 "declara literalmente: <b>«On 10 November 2026, the standardisation request was amended to extend the deadline for "
 "the delivery of all vertical standards and some horizontal standards by 3 months»</b>. La petición es la "
 "<b>M/606</b>, contiene <b>41 normas</b> horizontales y verticales, y su referencia en el registro de documentos "
 "de la Comisión es <b>C(2025)618</b>. Y el dato que cierra el asunto de la semana pasada: las dos primeras normas "
 "europeas del Reglamento, llegadas en la ventana del 16 al 22 de noviembre, <b>siguen sin dar presunción de "
 "conformidad</b>, porque el <b>artículo 27.1</b> la condiciona a que sus referencias <b>«se hayan publicado en el "
 "Diario Oficial de la Unión Europea»</b>, y no se han publicado.",
 "Porque el calendario de normas es el que decide si el 11 de diciembre de 2027 llega con herramientas o sin "
 "ellas, y porque <b>tres meses de prórroga sobre todas las normas verticales</b> es un dato de planificación que "
 "un fabricante necesita hoy para su hoja de ruta de producto. La lectura honesta es doble: la prórroga reconoce "
 "que el trabajo normalizador va por detrás, y a la vez <b>quita presión a corto</b> a quien estaba dimensionando "
 "su cumplimiento sobre fechas que se han movido. Y conviene no confundir el anuncio de una norma con su efecto: "
 "una norma europea publicada por los organismos de normalización <b>no da presunción de conformidad hasta que su "
 "referencia se cita en el Diario Oficial</b>. Hasta entonces es una buena práctica excelente y nada más.",
 'La página de la Comisión sobre <a href="https://digital-strategy.ec.europa.eu/en/policies/cra-standardisation" '
 '@L>normalización del Reglamento de Ciberresiliencia</a>, actualizada el 23 de noviembre de 2026, y el artículo '
 '27.1 del <a href="https://publications.europa.eu/resource/celex/32024R2847" @L>Reglamento (UE) 2024/2847</a>.',
 "Aviso de ruido, porque alguien va a discutir el número: hay sitios secundarios que titulan la prórroga en "
 "<b>dos</b> meses. La página de la Comisión dice <b>tres</b>, y es la fuente. Y una reserva de método que se "
 "declara: el barrido día a día del índice del Diario Oficial para comprobar si las dos normas se han citado "
 "<b>no se ha podido hacer</b>, porque el portal devuelve una respuesta de aceptación con <b>cuerpo de cero "
 "bytes</b> en las siete fechas de la ventana, que es un desafío de su cortafuegos de aplicación. <b>No "
 "reconfirmado en fuente primaria esta semana</b> para ese barrido. La conclusión se sostiene por convergencia de "
 "tres canales, dos de ellos de la propia Comisión: la página de normalización actualizada el 23 de noviembre "
 "<b>no menciona esas dos normas en ningún punto</b>, el centro de normas armonizadas de la Comisión <b>no tiene "
 "entrada para el Reglamento de Ciberresiliencia</b>, y la nota de prensa de la Comisión sobre la primera norma del "
 "Reglamento no dice nada de presunción de conformidad ni de cita en el Diario Oficial."),

("eu", "Revisión de NIS2 y Reglamento de Ciberseguridad · Estado procedimental", False,
 "Los dos expedientes del paquete de ciberseguridad siguen <b>pendientes de decisión de comisión</b>, con pleno "
 "indicativo de NIS2 el <b>8 de marzo de 2027</b>, y el 1 de diciembre el Consejo los trata como <b>punto "
 "vario</b>, no como punto legislativo",
 "<b>Revisión de NIS2</b>, procedimiento <b>2026/0012(COD)</b>: es una <b>directiva propia</b> del paquete de "
 "ciberseguridad de enero de 2026 y <b>no va por el Ómnibus digital</b>, que es un vehículo distinto. Comisión "
 "competente de industria, con dictamen de la comisión de mercado interior <b>del 16 de noviembre de 2026</b>, que "
 "este boletín no había podido leer y ahora sí: su enmienda 1 añade al considerando 1 que los problemas de "
 "aplicación «have given rise to divergent national approaches that risk fragmenting the internal market, imposing a "
 "disproportionate burden on entities, in particular small and medium-sized enterprises». Fase alcanzada: "
 "<b>«Awaiting committee decision»</b>. <b>Fecha indicativa de pleno en primera lectura: 8 de marzo de 2027</b>. "
 "<b>Nuevo Reglamento de Ciberseguridad</b>, procedimiento <b>2026/0011(COD)</b>: no modifica, <b>deroga</b> el "
 "Reglamento (UE) 2019/881, y cubre la agencia europea de ciberseguridad, el marco de certificación y la seguridad "
 "de la cadena de suministro. Dictamen de mercado interior del 13 de noviembre, misma fase, <b>sin tabla de "
 "previsión de pleno</b>. <b>Cero acontecimientos en la ventana</b> en los dos expedientes.",
 "Porque dimensiona el proyecto de adecuación de cualquier cliente y porque el dato del Consejo evita una "
 "expectativa falsa. El aviso a medios del Consejo del <b>27 de noviembre</b> publica el programa del Consejo de "
 "Telecomunicaciones del <b>1 de diciembre</b>, y el <b>«Cybersecurity package» figura entre los puntos varios</b>, "
 "no entre los legislativos. Eso significa, en el lenguaje del Consejo, <b>información o estado de situación, no "
 "adopción de orientación general</b>. Es coherente con que los dos expedientes estén en el Parlamento pendientes de "
 "decisión de comisión. La lectura para un cliente: <b>el marco de NIS2 que hay que cumplir hoy es el de 2022</b>, "
 "y su revisión no va a estar cerrada antes de bien entrado 2027. Quien esté esperando la simplificación para "
 "empezar, lleva perdido un año y medio. Y para España, el dato incómodo: la revisión que simplificará NIS2 avanza "
 "mientras España <b>sigue sin haber transpuesto la versión que se va a simplificar</b>.",
 'El dictamen de la comisión de mercado interior sobre la revisión de NIS2, '
 '<a href="https://www.europarl.europa.eu/RegData/commissions/imco/avis/2026/797654/IMCO_AD(2026)797654_EN.pdf" '
 '@L>PE797.654, de 16 de noviembre de 2026</a>, y el '
 '<a href="https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2026%2F0012%28COD%29" @L>expediente del '
 'procedimiento 2026/0012(COD)</a>.',
 "Dos ganancias de método que cierran pendientes. <b>La primera resuelve el cero de cero bytes de las dos ediciones "
 "anteriores:</b> los dictámenes de comisión del Parlamento <b>no se recuperan por su portal de documentos</b>, que "
 "devuelve una respuesta de aceptación con cuerpo vacío incluso para documentos que existen con certeza; la ruta que "
 "sirve es el <b>repositorio de datos de las comisiones</b>, con el patrón de comisión, año y número de documento. "
 "<b>La segunda:</b> el observatorio legislativo <b>sí funciona por referencia exacta</b>, con el anfitrión sin "
 "prefijo seguro y los caracteres codificados, pero sus tablas tienen la columna de comisión <b>vacía en la mayoría "
 "de filas</b>, de modo que un análisis del texto aplanado <b>desplaza las fechas una fila en silencio</b>. Hay que "
 "parsear las celdas. Y una corrección de inteligencia que conviene fijar: hay <b>dos vehículos distintos</b> "
 "modificando la Directiva 2022/2555 a la vez, su revisión propia y el Ómnibus digital, y el Ómnibus que el pleno "
 "aprobó esta semana <b>es otro</b>, el cuarto, que no es el digital."),

("eu", "Soberanía digital · Propuesta de Reglamento de tecnologías cuánticas", False,
 "La Comisión propuso el <b>25 de noviembre</b> un Reglamento de tecnologías cuánticas y un fondo de capital para "
 "tecnología soberana, con la <b>preparación para la criptografía postcuántica</b> como uno de sus tres pilares",
 "El <b>25 de noviembre de 2026</b> la Comisión presentó la propuesta de <b>Reglamento de tecnologías cuánticas</b> "
 "y sentó las bases de un <b>fondo de capital para tecnología soberana</b>. Entradilla literal de la propia "
 "Comisión: es un marco «to help turn Europe's quantum research into products and services, strengthen supply "
 "chains and <b>prepare Europe's digital systems for post-quantum cryptography</b>». Tres pilares: excelencia "
 "investigadora, puesta en uso de la tecnología cuántica y <b>mantener seguros los sistemas y los suministros</b>. "
 "La vicepresidenta ejecutiva responsable de soberanía tecnológica, seguridad y democracia lo enmarcó así: con este "
 "Reglamento «we are putting in place the key elements to turn our world-class quantum research into industrial "
 "capacity, strengthen critical supply chains and <b>prepare for the cyber risks linked to quantum computing</b>».",
 "Porque la criptografía postcuántica ha pasado en seis semanas de ser un asunto técnico a tener <b>tres hitos de "
 "calendario y ahora una propuesta legislativa europea</b>: el hito del Grupo de Cooperación NIS del 31 de "
 "diciembre, la hoja de ruta nacional española del 19 de noviembre con su primer hito en mayo de 2027, y esta "
 "propuesta. Para un cliente, la conversación que se abre no es de cifrado sino de <b>inventario</b>: no se puede "
 "planificar una migración criptográfica sin saber qué algoritmos, qué certificados y qué dependencias de "
 "proveedor hay en el parque, y ese inventario es exactamente el primer hito de la hoja de ruta española. Y conviene "
 "decir lo que <b>no</b> es: <b>no es una norma de ciberseguridad, no modifica NIS2, entidades críticas, el "
 "Reglamento de Ciberresiliencia ni el de Ciberseguridad, y no fija ningún plazo de migración</b>. Es industria y "
 "financiación, con un pilar de seguridad.",
 'La nota de la Comisión, <a href="https://digital-strategy.ec.europa.eu/en/news/commission-proposes-quantum-act-'
 'and-new-sovereign-tech-equity-fund-strengthen-europes-industrial" @L>«Commission proposes Quantum Act and new '
 'Sovereign Tech Equity Fund», de 25 de noviembre de 2026</a>.',
 "La propuesta <b>no aparece todavía en el Diario Oficial</b> y, a 30 de noviembre, <b>no tiene número de documento "
 "de la Comisión ni ficha abierta en el observatorio legislativo</b>, de modo que no se puede seguir su "
 "procedimiento. El fondo <b>no está cuantificado</b> en la ficha. Y un aviso de método que vale para todo este "
 "sitio de la Comisión: hay que anclarse en el marcador «NEWS ARTICLE» o «PRESS RELEASE» seguido de «Publication» y "
 "la fecha, porque los bloques de contenido relacionado y de elemento anterior y siguiente <b>llevan sus propias "
 "fechas</b> y anclarse en el primer bloque fechado de la página sirve <b>el artículo vecino</b>."),

("eu", "Francia · El proyecto de resiliencia sigue sin aprobación definitiva", False,
 "Trece días después de que la Asamblea Nacional aprobara su texto, <b>la comisión mixta paritaria sigue sin "
 "convocar</b>, y el expediente del Senado se revisó <b>hoy</b> sin registrar nada nuevo",
 "El «Projet de loi relatif à la résilience des infrastructures critiques et au renforcement de la cybersécurité» "
 "lleva en tramitación desde octubre de 2024, con procedimiento acelerado. El último acto registrado es <b>«Texte "
 "n° 366 modifié par l'Assemblée nationale le 17 novembre 2026»</b>, y la etapa siguiente, <b>«Commission mixte "
 "paritaire»</b>, figura <b>vacía, sin fecha, sin documento y sin convocatoria</b> en las dos cámaras. El valor "
 "probatorio del cero es alto por una razón concreta: el pie del expediente del Senado declara <b>«Page mise à jour "
 "le 30 novembre 2026»</b>, es decir hoy, y sigue sin registrar nada posterior al 17 de noviembre. <b>Cero "
 "apariciones de «lecture définitive»</b> en las dos fichas, y ninguna promulgación.",
 "Porque Francia es el otro Estado grande demandado por NIS2, con el <b>importe diario más alto de los tres</b>, "
 + FR_DIARIO + " euros, y porque su calendario es el espejo útil del español: <b>Francia tiene el texto aprobado por "
 "las dos cámaras en versiones distintas y aun así no tiene ley</b>, mientras España no tiene ni texto vivo. La "
 "lectura para un cliente con actividad en los dos países: el riesgo regulatorio francés es de <b>semanas o "
 "meses</b> y conviene estar preparado para una entrada en vigor rápida en cuanto se convoque la comisión mixta; el "
 "español es de <b>trimestres</b>. Y el dato que hay que tener presente al comparar: el proyecto francés transpone "
 "<b>las dos</b> directivas a la vez, resiliencia de infraestructuras críticas y ciberseguridad, mientras en España "
 "iban en expedientes separados y los dos han caducado.",
 'El <a href="https://www.senat.fr/dossier-legislatif/pjl24-033.html" @L>expediente legislativo del Senado '
 'francés</a>, con su pie de actualización del 30 de noviembre de 2026, y el '
 '<a href="http://www.assemblee-nationale.fr/17/dossiers/DLR5L17N50731.asp" @L>expediente de la Asamblea '
 'Nacional</a>.',
 "<b>Aviso para quien barra este expediente por fechas, porque hay un asiento dentro de la ventana y no es una "
 "etapa:</b> la ficha de la Asamblea Nacional declara <b>«Mise en ligne : lundi 23 novembre 2026 à 11h00»</b> bajo "
 "el texto adoptado. Es la <b>puesta en línea del texto aprobado el 17</b>, o sea trámite editorial, no "
 "acontecimiento legislativo. Un barrido automático por fechas devuelve un 23 de noviembre y parece movimiento. "
 "Queda neutralizado aquí para que el cero no quede expuesto. Y una nota de ruta: la dirección moderna del "
 "expediente de la Asamblea devuelve página de error, y la que funciona es la <b>ruta antigua</b>, que es además la "
 "que enlaza el propio expediente del Senado."),
]

ITEMS += [

("fin", "DORA · Corrección de errores de la norma técnica de pruebas de penetración", True,
 "El <b>único acto de ciberseguridad publicado en el Diario Oficial en toda la ventana</b> corrige la norma técnica "
 "de las pruebas de penetración basadas en amenazas, y <b>amplía a cualquier proveedor</b> la regla de "
 "independencia del probador",
 "El <b>26 de noviembre de 2026</b> el Diario Oficial, serie L, <b>2026/91002</b>, publicó la corrección de errores "
 "del <b>Reglamento Delegado (UE) 2025/1190</b>, que son las normas técnicas de regulación de las pruebas de "
 "penetración basadas en amenazas de DORA. Lleva <b>cuatro correcciones</b> y ninguna más. <b>La más sustantiva, y "
 "es articulado:</b> en el <b>artículo 7.1.f).iv)</b>, donde decía que el probador no tenga relación laboral con "
 "<b>«un proveedor de inteligencia sobre amenazas»</b> que realice simultáneamente tareas de equipo azul, debe "
 "decir <b>«un proveedor»</b> a secas. Suprimir la cualificación <b>amplía la regla de conflicto de interés a "
 "cualquier proveedor</b> que haga equipo azul. <b>La segunda de fondo, y vale más de lo que parece:</b> en el "
 "<b>anexo VIII</b>, la remisión al «artículo 5, apartado 3, párrafo segundo» pasa a ser al <b>«artículo 7, "
 "apartado 2, párrafo segundo»</b>. No es cosmética: <b>el artículo 5 del Reglamento solo tiene dos apartados</b>, "
 "de modo que la remisión anterior apuntaba a una disposición <b>que no existe</b>, y el destino nuevo es la "
 "excepción que permite contratar probadores que <b>no cumplen</b> los requisitos, siempre que se mitiguen y "
 "registren los riesgos. Es decir, <b>ese campo del formulario solo se vuelve operable con esta corrección</b>. Las "
 "otras dos: el considerando 10 cambia «acceso al consejo de administración» por <b>«acceso al órgano de "
 "dirección»</b>, que es el término definido de DORA; y el artículo 2.2.f).ii) sustituye la descripción material de "
 "dos clases de instrumento por <b>remisiones al artículo 4.1.44, letras a) y b), de la Directiva 2014/65/UE</b>.",
 "Porque quien esté preparando o contratando una prueba de penetración basada en amenazas tiene que <b>releer su "
 "cláusula de independencia esta semana</b>. La regla ya no se limita a los proveedores de inteligencia de "
 "amenazas: alcanza a <b>cualquier proveedor</b> que esté haciendo equipo azul en la entidad, lo que en la práctica "
 "toca a los proveedores de centro de operaciones de seguridad, de detección y respuesta gestionada y de consultoría "
 "defensiva. Si el probador contratado pertenece a una casa que, por otra línea de negocio, defiende a la misma "
 "entidad, la corrección lo pone expresamente fuera. <b>Y la del anexo VIII es la que hay que mirar si ya se ha "
 "hecho una prueba:</b> el campo preguntaba si la entidad se acogió a la excepción de contratar probadores no "
 "conformes, y remitía a un apartado inexistente. Quien rellenó ese formulario antes del 26 de noviembre lo hizo "
 "contra una referencia rota. <b>Y una corrección a cómo este boletín iba a contar la cuarta:</b> la de los "
 "instrumentos financieros está dentro del artículo que <b>identifica a las entidades obligadas</b>, eso es cierto, "
 "pero <b>no mueve el perímetro</b>: no toca el umbral del <b>5 por ciento</b> de cuota de mercado, ni los dos años "
 "naturales, ni ninguna de las cinco clases de instrumento, y los puntos 3 a 5 ya remitían a definiciones. Su único "
 "efecto sustantivo es importar el encabezamiento de la Directiva de mercados, que <b>acota</b>: valores negociables "
 "en el mercado de capitales, <b>con exclusión de los instrumentos de pago</b>.",
 'La <a href="https://publications.europa.eu/resource/celex/32025R1190R%2802%29" @L>corrección de errores del '
 'Reglamento Delegado (UE) 2025/1190, Diario Oficial serie L 2026/91002, de 26 de noviembre de 2026</a>, con '
 'identificador europeo de legislación propio de corrección. Y el '
 '<a href="https://publications.europa.eu/resource/celex/32025R1190" @L>texto del Reglamento Delegado (UE) '
 '2025/1190</a>, de 13 de febrero de 2025, para leer el artículo 7.2 al que ahora remite el anexo VIII.',
 "La corrección <b>no modifica plazos, no reabre la aplicación de la norma y no lleva disposición transitoria</b>, "
 "verificado por lectura íntegra del documento y no por ausencia de búsqueda. El Reglamento Delegado sigue en vigor "
 "desde el 8 de julio de 2025 y sin versión consolidada nueva. <b>Y una trampa de ruta que esta semana habría hecho "
 "desaparecer el único acto de ciberseguridad de la ventana, así que queda fichada:</b> en el repositorio europeo, "
 "los identificadores de corrección de errores llevan paréntesis, y <b>hay que codificarlos en porcentaje o el "
 "error 404 miente</b>. Sin codificar devuelve «Resource not found», que se lee exactamente como «ese documento no "
 "existe»; codificado devuelve el documento. Lo mismo ocurre con otra corrección de la misma ventana."),

("fin", "DORA · Lista de proveedores terceros críticos", False,
 "La lista anual de proveedores críticos cumple hoy <b>377 días</b> sin actualizar, y la frase defendible es "
 "<b>«periodicidad anual incumplida de hecho»</b>, no «plazo vencido»",
 "Comprobado hoy el detector barato que este boletín fijó, la fecha de última modificación de los dos documentos "
 "que publican las autoridades europeas de supervisión: <b>18 de noviembre de 2025</b>, a las 09:24:48 en uno y a "
 "las 09:38:17 en el otro, <b>sin cambio</b>. Son <b>377 días</b> desde la publicación de la lista vigente, que "
 "sigue teniendo <b>19 proveedores</b>, verificados por extracción del texto de los dos documentos, que son "
 "idénticos en contenido. La base jurídica es el <b>artículo 31, apartado 9</b>, de DORA, literal: «Las Autoridades "
 "Europeas de Supervisión, a través del Comité Mixto, establecerán, publicarán y <b>actualizarán anualmente</b> la "
 "lista de proveedores terceros esenciales de servicios de TIC a escala de la Unión».",
 "Porque es el dato que un cliente financiero necesita para su registro de información y porque la precisión "
 "jurídica es lo que hace la frase utilizable. El <b>31(9) fija periodicidad y no fecha de calendario</b>, de modo "
 "que lo correcto es <b>«periodicidad anual incumplida de hecho»</b> y no «plazo vencido». Y queda reconfirmado, con "
 "una precisión nueva, el error de cita que este boletín detectó: las páginas web de dos de las tres autoridades "
 "dicen literalmente <b>«According to Article 31(8) of DORA, the ESAs publish and update the list of CTPPs across "
 "the EU on an annual basis»</b>, y el <b>31(8) es exactamente lo contrario</b>, la lista de <b>exclusiones</b> de "
 "la designación: entidades financieras que prestan servicios a otras, proveedores sujetos a marcos del Tratado, "
 "proveedores intragrupo y proveedores que solo operan en un Estado miembro. <b>La precisión nueva es que el error "
 "está solo en las páginas web: los dos documentos citan bien el 31(9).</b> Y la tercera autoridad no tiene el "
 "apartado en absoluto, de modo que no comete el error. Para verificar la lista hay que ir a las dos primeras; para "
 "citar el artículo, al documento y nunca a la web.",
 'El documento de la lista de proveedores designados que publica la '
 '<a href="https://www.eba.europa.eu/sites/default/files/2025-11/e388451b-356b-408a-bbf2-b8e425865d75/List%20of%20'
 'designated%20CTPPs.pdf" @L>autoridad bancaria</a> y el de la '
 '<a href="https://www.esma.europa.eu/sites/default/files/2025-11/List_of_designated_CTPPs.pdf" @L>autoridad de '
 'valores</a>, con su fecha de última modificación leída hoy en la cabecera de la respuesta. Y el '
 '<a href="https://publications.europa.eu/resource/celex/32022R2554" @L>artículo 31 de DORA</a>.',
 "Dos avisos de método. El detector hay que correrlo <b>contra cada autoridad por separado</b> y comparar cada una "
 "con su propia línea base, porque las dos fechas difieren en catorce minutos y los dos ficheros tienen resumen "
 "distinto pese a ser el mismo contenido material. Y una laguna que se declara: el portal europeo de legislación "
 "<b>devuelve una respuesta de aceptación con un cuerpo de unos dos mil bytes que es un desafío de su cortafuegos "
 "de aplicación</b>, indistinguible de un éxito para cualquier guion que trate el rango 200 como bueno. El "
 "articulado se ha leído por el repositorio documental, que sí responde. Queda fichado, porque es el patrón de cero "
 "ambiguo más peligroso de los cuatro que este boletín ya tiene documentados."),

("fin", "Banco Central Europeo · Metodología de riesgo operacional y de TIC", False,
 "El acta del Consejo de Gobierno del <b>27 de noviembre</b> formaliza la publicación de la metodología detallada "
 "de supervisión del riesgo de TIC, y el documento publicado <b>no menciona DORA ni una vez</b>",
 "El <b>27 de noviembre de 2026</b> se publicó el acta de decisiones del Consejo de Gobierno, con un apartado de "
 "supervisión bancaria cuyo punto es la «Disclosure of Supervisory Review and Evaluation Process (SREP) "
 "methodologies». Literal: el Consejo de Gobierno <b>no se opuso, el 3 de noviembre</b>, a la propuesta de publicar "
 "la metodología del proceso de revisión y evaluación supervisora de 2026, <b>«the more detailed SREP methodology "
 "for operational risk and ICT risk»</b>, la de adecuación del capital y la de gobierno interno y gestión de "
 "riesgos. El documento al que se refiere, de 19 de noviembre, tiene módulos de nivel de riesgo de TIC, de controles "
 "de riesgo de TIC y uno propio de <b>riesgo de terceros y continuidad de negocio</b>. Y el hallazgo: ese documento "
 "tiene <b>cero menciones de DORA, de las pruebas de penetración basadas en amenazas, de los proveedores críticos y "
 "del registro de información</b>.",
 "Porque es la contradicción más útil de la semana para una conversación de supervisión, y conviene llevarla "
 "entera. El supervisor <b>atribuye expresamente a la implantación de DORA</b> las deficiencias que encuentra en "
 "riesgo de TIC, y lo dice en el documento de resultados agregados: en el ciclo de 2026 el riesgo operacional y de "
 "TIC siguió entre las categorías peor puntuadas, <b>«with 96% of significant institutions being given medium-high "
 "risk scores»</b>. Y sin embargo <b>su metodología detallada de evaluación de ese mismo riesgo no cita el "
 "Reglamento ni una vez</b>. La lectura práctica para una entidad: el supervisor no la va a evaluar contra el "
 "articulado de DORA sino contra <b>sus propios módulos</b>, de nivel de riesgo, de controles, y de terceros y "
 "continuidad. Quien prepare su expediente de supervisión con el articulado de DORA en la mano y nada más, está "
 "preparando el examen equivocado. Y la cita hay que hacerla <b>del documento y no de la nota de prensa</b>: la "
 "nota dice «revelando deficiencias» y el documento dice «con puntuación de riesgo medio-alto», que no es lo mismo, "
 "porque una puntuación de riesgo es una calificación y no un hallazgo de incumplimiento.",
 'El <a href="https://www.ecb.europa.eu/press/govcdec/otherdec/2026/html/ecb.gc261127~13ecadc0f2.en.html" @L>acta '
 'de decisiones del Consejo de Gobierno de 27 de noviembre de 2026</a>, la '
 '<a href="https://www.bankingsupervision.europa.eu/activities/srep/2026/html/ssm.srep202611_'
 'operationalandictriskmethodology.en.html" @L>metodología de riesgo operacional y de TIC</a> y los '
 '<a href="https://www.bankingsupervision.europa.eu/activities/srep/2026/html/ssm.srep202611_'
 'aggregatedresults2026.en.html" @L>resultados agregados del proceso de 2026</a>, apartado 5.4.',
 "Distinción crítica que hay que hacer o se vende una novedad que no lo es: <b>lo que cae en la ventana es la "
 "publicación del acta, el 27 de noviembre, no la decisión, que es del 3</b>, y la metodología es del 19. Quien lea "
 "solo la fecha del acta se lleva como novedad algo de tres semanas antes. Dos correcciones de arrastre, además: la "
 "nota de prensa de los resultados <b>fue corregida el 20 de noviembre a las 17:00</b>, no a las 17:15 como publicó "
 "este boletín, y lo que se revisó tarde fue <b>el documento</b>, con la nota puesta al día detrás. Y un aviso de "
 "fechado: <b>las publicaciones en línea del Banco Central Europeo no declaran fecha en el cuerpo</b>, solo en "
 "metadatos, y además traen un metadato de fecha con el valor del 1 de enero de 1970 que un extractor automático "
 "puede tomar por la fecha del documento. Donde se ha usado el metadato, queda dicho."),

("fin", "EBA · Incidentes graves notificados bajo DORA", False,
 "<b>Cerca de 5.500 incidentes graves</b> notificados desde enero de 2025, más de <b>4.000 de bancos</b>, y la "
 "serie de ciberataques <b>baja</b> del 11 al 5 por ciento",
 "Confirmadas en fuente primaria las dos cifras, que están en el cuerpo del informe de evaluación de riesgos de "
 "otoño de la autoridad bancaria europea, publicado el 19 de noviembre de 2026, o sea <b>arrastre y no ventana</b>. "
 "Literal: «Since Digital Operational Resilience Act (DORA) related incident reporting commenced in January 2025, "
 "<b>nearly 5 500 major ICT-related incidents</b> from financial entities were reported to the EBA, excluding "
 "incidents that were subsequently reclassified as non-major (<b>as of end September 2026</b>). <b>Banks reported "
 "over 4 000</b> major ICT-related incidents». Y la discrepancia de series que este boletín dejó abierta <b>queda "
 "resuelta</b>: la serie de otoño, que es la que hay que usar, dice que la proporción de bancos víctimas de <b>once "
 "o más ciberataques en el segundo semestre de 2026 baja al 5 por ciento, desde el 11 por ciento del segundo "
 "semestre de 2025</b>. La serie de junio, que iba en sentido contrario, queda descartada. Causa raíz mayoritaria, "
 "literal: «the majority of incidents credit institutions reported to the EBA were related to <b>system failures "
 "and external events</b>».",
 "Porque es el número que desarma el argumento más común de un comité que deduce tranquilidad del silencio. "
 "<b>Cerca de 5.500 incidentes graves en veintiún meses, de los que el público conoce una fracción mínima</b>, es "
 "la prueba de que bajo DORA las notificaciones van a la autoridad competente y <b>no son públicas</b>. Ausencia de "
 "noticias no es ausencia de incidentes, y ahora hay cifra para decirlo. Y la causa raíz es el segundo argumento, "
 "más incómodo: <b>la mayoría son fallos de sistema y eventos externos</b>, no ataques. Un programa de resiliencia "
 "operativa digital que solo mire a la amenaza deliberada está mirando la minoría del problema. <b>Dato de corte que "
 "conviene no perder:</b> la cifra está cerrada a <b>finales de septiembre de 2026</b>, no a noviembre; quien la "
 "cite como «a fecha de hoy» se equivoca en dos meses.",
 'El <a href="https://www.eba.europa.eu/sites/default/files/2026-11/828f300c-6a34-45c0-bbad-82ea626bf8fa/Risk%20'
 'Assessment%20Report%20-%20Autumn%202026_0.pdf" @L>informe de evaluación de riesgos de otoño de 2026 de la '
 'autoridad bancaria europea</a>, de 19 de noviembre de 2026, 83 páginas.',
 "<b>Trampa dentro del propio informe de la autoridad, y hay que advertirla si se cita la cifra vecina:</b> en el "
 "mismo párrafo del segundo semestre de 2026, el informe escribe que la proporción de bancos que no sufrieron un "
 "ataque con éxito «increased to 93% <b>in the second half of 2025</b>». El semestre está mal etiquetado: el "
 "contexto es 2026 y la frase dice 2025. Es un error de la autoridad, no de lectura, y <b>no se debe usar esa cifra "
 "del 93 por ciento sin decirlo</b>. Dos datos de alcance del informe, además: <b>cero menciones a las pruebas de "
 "penetración basadas en amenazas y cero a los proveedores críticos</b> en sus 83 páginas. Y una corrección a lo "
 "que este boletín dio por hecho: la consulta de riesgo operacional que cierra el 31 de diciembre tiene <b>cero "
 "menciones</b> a las tecnologías de la información, a ciber y a DORA; es riesgo operacional del marco prudencial y "
 "<b>no una consulta de resiliencia digital</b>."),

("fin", "Supervisor prudencial australiano · Sanción de 8 millones por el gobierno de la seguridad", False,
 "Un tribunal impone <b>8 millones de dólares australianos</b> a un banco por el <b>gobierno de la seguridad de la "
 "información</b> tras un ciberataque de 2023, <b>dieciséis veces el daño directo</b>",
 "El <b>24 de noviembre de 2026</b> se conoció que el Tribunal Federal de Australia aceptó la sanción propuesta por "
 "el supervisor <b>prudencial</b> australiano contra un banco por incumplir sus obligaciones del régimen de "
 "responsabilidad de los directivos bancarios, a raíz de un ciberataque de <b>marzo de 2023</b>. El tribunal "
 "declaró que el banco <b>no tuvo</b>: controles adecuados de autenticación de clientes, literal, <b>«adequate "
 "customer authentication controls for the prevention and detection of unauthorised access»</b>; un <b>programa de "
 "pruebas sistemáticas</b>; gobierno y gestión de riesgos apropiados para la seguridad de la información del "
 "sistema que daba acceso digital a su marca filial; ni <b>cobertura de las operaciones informáticas de esa filial "
 "en las declaraciones de responsabilidad de las personas responsables</b>. El daño directo del ataque fueron unos "
 "<b>490.000 dólares australianos</b> en 286 operaciones no autorizadas sobre 257 cuentas, afectando a 87 clientes, "
 "todos reembolsados, de los que unos <b>140.000 no se recuperaron</b>.",
 "Porque es la pieza con más valor de consejo de todo el barrido y se resume en una proporción: <b>el daño fue de "
 "490.000 y la sanción es de 8 millones, dieciséis veces más</b>. El coste no estuvo en el incidente: estuvo en "
 "<b>no poder demostrar el gobierno</b>. Y hay dos matices que lo hacen todavía más utilizable en una conversación "
 "de DORA. Uno: <b>no sanciona la autoridad de protección de datos, sanciona el supervisor prudencial</b>, y no por "
 "la brecha sino por el gobierno de la seguridad de la información. Dos: léase el cuadro de incumplimientos con "
 "DORA al lado y la correspondencia es casi literal: controles de autenticación; programa de pruebas, que es el "
 "capítulo de los <b>artículos 24 a 27</b>; gobierno y gestión del riesgo de las tecnologías de la información, que "
 "es el <b>artículo 5</b>; y <b>asignación nominal de responsabilidad a personas concretas</b>, que es el artículo "
 "5, apartados 2 y 3. El cuarto incumplimiento es el que nadie documenta y el que más vale: <b>las declaraciones de "
 "responsabilidad de los directivos no cubrían las operaciones informáticas de la filial</b>. Cualquier grupo con "
 "filiales y servicios compartidos tiene ese agujero y no lo sabe.",
 'La <a href="https://www.cyberdaily.au/security/14492-bendigo-bank-to-pay-8m-penalty-for-breaching-obligations-'
 'following-2023-cyber-attack" @L>pieza que recoge la resolución y la cita del supervisor prudencial</a>.',
 "Laguna declarada y acotada: <b>no se ha leído ni la sentencia ni la nota propia del supervisor</b>, y la pieza "
 "localizada <b>no nombra la ley concreta ni la fecha exacta de la resolución</b>. Las cifras son judiciales y "
 "están en la pieza, pero <b>no reconfirmado en fuente primaria esta semana</b> para el texto de la resolución. No "
 "se afirma que un tribunal europeo resolvería igual; lo que se señala es que el cuadro de incumplimientos "
 "declarado es el mismo que DORA exige documentar, y eso se sostiene leyendo los dos. La marca filial afectada está "
 "hoy extinta y el procedimiento lo inició el supervisor este año, tres años después del ataque: <b>el plazo entre "
 "incidente y sanción fue de más de tres años</b>, que es un dato útil para dimensionar la cola de un siniestro."),
]

ITEMS += [

("std", "ISO · Cuatro cambios de etapa, y la norma de notificación de incidentes de IA", False,
 "Cuatro normas cambian de etapa en la ventana, y la que dará formato a la <b>notificación de incidentes de IA</b> "
 "se movió seis días antes",
 "Barrido el universo completo de los dos subcomités que importan, <b>676 fichas, cero fallos de recuperación</b>. "
 "Cuatro cambios de etapa entre el 23 y el 29 de noviembre, con la fecha que declara el cuerpo del canal de cada "
 "ficha: <b>ISO/IEC DIS 27560</b>, estructura de registros de tratamiento de información de identificación "
 "personal, a etapa 40.00 el <b>23</b>; <b>ISO/IEC DTS 25258</b>, marco de inferencia híbrida para sistemas de IA, "
 "a 50.00 el <b>25</b>; <b>ISO/IEC DIS 25330-2</b>, transferencia oblivia, protocolos base, a 40.00 el <b>25</b>; y "
 "<b>ISO/IEC DIS 23282</b>, métodos de evaluación de sistemas de procesamiento de lenguaje natural, a 40.60 el "
 "<b>26</b>. Y el hallazgo que este boletín venía buscando: <b>la norma de notificación de incidentes de IA existe "
 "y se movió</b>. Es <b>ISO/IEC CD 25870, «Data elements for reporting AI system incidents»</b>, y alcanzó etapa "
 "<b>30.60 el 17 de noviembre de 2026</b>, seis días antes de la ventana. Es la única ficha de su subcomité cuyo "
 "título contiene «incidente» o «notificación». Las normas vigiladas <b>no se han movido</b>, ni en la ventana ni "
 "en todo noviembre: la 27001, la 27002, la 27005, la 42001, la 42005 y la 42006 siguen en 60.60 con sus fechas de "
 "entre 2022 y 2025, y la 27028 en 60.60 desde el 11 de noviembre de 2026.",
 "Porque la <b>25870</b> es la que conviene vigilar de aquí a dos años y casi nadie la tiene en el radar. Si "
 "normaliza los elementos de dato de una notificación de incidente de un sistema de IA, es la que va a acabar "
 "dando forma a lo que una entidad tenga que remitir cuando el Reglamento de IA entre en su fase de alto riesgo y "
 "el artículo 73 de notificación de incidentes graves empiece a aplicarse. Estar en etapa 30.60 significa que el "
 "borrador de comité ha cerrado su votación: <b>queda tiempo para influir y ya no para ignorarla</b>. Y la 27560 "
 "tiene un uso inmediato más prosaico: estructura de registros de tratamiento es, en la práctica, el formato del "
 "registro de actividades del artículo 30 del RGPD, que es el documento que todo el mundo mantiene a mano y nadie "
 "mantiene igual.",
 'El catálogo por comité y el canal por ficha del espejo del catálogo de ISO, por ejemplo la '
 '<a href="https://committee.iso.org/sites/isoorg/contents/data/standard/09/17/91775.detail.rss" @L>ficha 91775 de '
 'la ISO/IEC DIS 27560</a>, que declara en una línea la etapa, la fecha, el comité y la clasificación.',
 "Tres avisos de método, y el primero es de los que ahorran una pasada entera. <b>El canal por ficha exige seguir "
 "la redirección:</b> devuelve una respuesta de redirección con cuerpo de cero bytes, de modo que sin seguirla se "
 "obtienen <b>cero bytes en silencio</b>, que es exactamente el mismo síntoma que un barrido limpio sin cambios de "
 "etapa. Un barrido de 676 fichas sin seguir redirecciones da «cero cambios» y parece correcto. <b>El segundo es "
 "peor y afecta justo a las normas bandera:</b> el catálogo por comité enlaza las normas <b>publicadas</b> por "
 "número de norma y no por número de ficha, de modo que un barrido por el patrón de ficha <b>las pierde todas</b>, "
 "y son veintiséis, entre ellas la 27001, la 27701 y la 42001. <b>El tercero es la buena noticia:</b> la forma por "
 "número de norma <b>sin el sufijo de página</b> sí resuelve correctamente, al contrario que la forma con sufijo, "
 "que sigue devolviendo normas equivocadas con respuesta correcta. Con eso se puede resolver número de norma a "
 "número de ficha sin lista manual previa. Y una discrepancia con la edición pasada que se declara: este barrido da "
 "<b>dieciséis</b> cambios en la semana del 16 al 22, no diecisiete. Si aquella cifra salió de un universo distinto, "
 "la diferencia es de método y no de dato."),

("std", "Comité europeo de normalización de IA y NIST", False,
 "El sitio del comité europeo de IA <b>vuelve a resolver</b> después de dos semanas caído, pero su programa de "
 "trabajo oficial sigue con error de servidor, y el instituto estadounidense de normas no publica nada en la ventana",
 "<b>Novedad:</b> el sitio del comité conjunto europeo de normalización de inteligencia artificial, que la semana "
 "pasada <b>no resolvía en el sistema de nombres</b> siendo el enlace que ofrece la página oficial, responde ahora "
 "correctamente, y además expone una interfaz de datos que da fechas exactas de publicación y de modificación. Un "
 "solo asunto en la ventana, del <b>24 de noviembre de 2026</b>: el lanzamiento de un centro de formación con cuatro "
 "guías y un glosario de 49 términos, una de ellas sobre el nuevo marco legislativo, las peticiones de "
 "normalización y el anexo ZA, <b>la revisión del consultor de normas armonizadas y la cita en el Diario "
 "Oficial</b>, y los riesgos de cobertura parcial, ambigüedad y objeción formal. <b>No anuncia ninguna norma nueva, "
 "ningún cambio de etapa ni nada sobre el Reglamento de Ciberresiliencia.</b> Su programa de trabajo oficial, en el "
 "portal de los organismos europeos de normalización, sigue devolviendo <b>error de servidor en cuatro rutas</b>, "
 "segunda semana consecutiva: no es un fallo transitorio, es estructural. Y el instituto estadounidense de normas: "
 "<b>cero publicaciones, borradores y retiradas en la ventana</b>, verificado por doble vía, con su asunto más "
 "reciente del <b>19 de noviembre</b>.",
 "Porque la guía sobre la cita en el Diario Oficial es exactamente el mecanismo que esta misma edición explica en "
 "el asunto del Reglamento de Ciberresiliencia, y tenerla en material didáctico oficial da una referencia para "
 "explicárselo a un cliente que no entiende por qué una norma europea publicada <b>no le sirve todavía</b>. Y "
 "porque el cero del instituto estadounidense conviene saberlo con su contexto: por debajo del 19 de noviembre hay "
 "material reciente y relevante, un informe de taxonomía de ataques a aprendizaje automático del 9 de noviembre, "
 "una convocatoria previa de comentarios sobre derivación de claves del 4 con cierre en diciembre, y un informe de "
 "<b>transición a normas de criptografía postcuántica del 27 de octubre</b>. Hay cosecha, pero <b>toda anterior a "
 "la ventana</b>, y presentarla como novedad sería el error fácil.",
 'La <a href="https://jtc21.eu/learning-center-jtc-21/" @L>entrada del centro de formación del comité conjunto '
 'europeo de normalización de IA, de 24 de noviembre de 2026</a>, y el '
 '<a href="https://csrc.nist.gov/publications/search?sortBy-lg=Date+Published+DESC&amp;viewMode-lg=brief&amp;'
 'ipp-lg=100" @L>índice de publicaciones del instituto estadounidense de normas</a>, ordenado por fecha.',
 "<b>Cero del comité europeo en materia de ciberresiliencia, y con explicación:</b> ninguna de las veinte entradas "
 "de su canal menciona el Reglamento de Ciberresiliencia, lo que es coherente con que sus normas sean competencia "
 "de <b>otro comité</b> y con que las dos primeras normas europeas del Reglamento llegaran por otra vía. Y dos "
 "avisos de ruta: el sitio del comité <b>devuelve error 406 a cualquier petición sin cabecera de aceptación de "
 "navegador</b>, su página de catálogo de normas de IA <b>sirve un armazón vacío</b> que se monta en el navegador, "
 "y la vía buena es su interfaz de datos, que da fechas exactas y evita la ambigüedad de los listados. La trampa de "
 "la dirección por número de norma en el espejo del catálogo de ISO <b>sigue viva</b> y se reconfirma: la forma con "
 "sufijo de página devuelve normas que no son la buscada, las dos con respuesta correcta."),

("ai", "Reglamento de IA · Las dos obligaciones del 2 de diciembre", True,
 "Pasado mañana vencen dos obligaciones del Reglamento de IA introducidas por el Ómnibus digital, y las dos traen "
 "<b>excepciones que hay que leer antes de alarmar a nadie</b>",
 "Verificadas las dos en el articulado consolidado, con marca de proceder de la primera modificación y contrastadas "
 "contra el texto del <b>Reglamento (UE) 2026/1744</b>, de 8 de julio de 2026, el Ómnibus digital sobre IA. "
 "<b>Primera, artículo 111.4 nuevo</b>, literal: «Los proveedores de sistemas de IA, incluidos los sistemas de IA "
 "de uso general, que generen contenido sintético de audio, imagen, vídeo o texto y se hayan introducido en el "
 "mercado <b>antes del 2 de agosto de 2026</b>, adoptarán las medidas necesarias para cumplir lo dispuesto en el "
 "artículo 50, apartado 2, <b>a más tardar el 2 de diciembre de 2026</b>». La obligación de fondo es el marcado de "
 "las salidas <b>en formato legible por máquina</b> y detectable como generado o manipulado artificialmente. "
 "<b>Segunda, prohibiciones nuevas del artículo 5</b>: las letras b bis) y b ter) del apartado 1 y los apartados "
 "1 bis y 1 ter son aplicables <b>desde el 2 de diciembre de 2026</b> por el artículo 113, párrafo tercero, letra "
 "a). Prohíben poner en el mercado, poner en servicio o utilizar sistemas que generen o manipulen material íntimo o "
 "sexualmente explícito de persona identificable sin su consentimiento <b>«libre, específico, informado e inequívoco "
 "y explícito»</b>, y material en el sentido de la Directiva 2011/93/UE.",
 "Porque son dos días y porque <b>las excepciones son parte del titular</b>: sin ellas se sobrevende y el cliente "
 "lo descubre solo. <b>En la primera</b>, el artículo 50.2 trae tres excepciones expresas en su propia frase final: "
 "la obligación <b>no se aplica</b> en la medida en que los sistemas desempeñen una <b>función de apoyo a la "
 "edición estándar</b>, o <b>no alteren sustancialmente los datos de entrada o su semántica</b>, o cuando estén "
 "<b>autorizados por ley para detectar, prevenir, investigar o enjuiciar delitos</b>; y todo ello modulado por "
 "<b>«en la medida en que sea técnicamente viable»</b>, teniendo en cuenta costes y estado de la técnica. La "
 "exclusión de la edición estándar es la que más corta en la práctica. <b>En la segunda</b>, el apartado 1 bis, "
 "letra a), ordinal ii), es el que impide leerla como una prohibición de los modelos generativos de propósito "
 "general: la puesta en el mercado solo está prohibida cuando esa generación sea <b>la finalidad prevista</b> del "
 "sistema, <b>o</b> cuando el resultado sea <b>«razonablemente previsible y reproducible, sin requerir "
 "modificaciones técnicas sustanciales»</b> <b>Y</b> el sistema <b>carezca de salvaguardias razonables y "
 "adecuadas</b>, incluido el deber de <b>corregir el uso indebido observado o notificado</b>. Y la letra b) "
 "desplaza el reproche al responsable del despliegue cuando es este quien persigue la finalidad. Es un <b>puerto "
 "seguro condicionado a medidas técnicas</b>, no una prohibición de la IA generativa. Lo accionable, por tanto: "
 "para la primera, ingeniería de marcado; para la segunda, <b>documentar las salvaguardias y el procedimiento de "
 "corrección del uso indebido notificado</b>, porque eso es lo que decide si se cae dentro o fuera.",
 'El <a href="https://publications.europa.eu/resource/celex/02024R1689-20260727" @L>texto consolidado del '
 'Reglamento de IA a 27 de julio de 2026</a>, donde las dos disposiciones figuran con marca de modificación, y el '
 '<a href="https://publications.europa.eu/resource/celex/32026R1744" @L>Reglamento (UE) 2026/1744</a>, que las '
 'introduce.',
 "Dos cosas que no hay que confundir con esto. <b>Una:</b> el artículo 111.4 <b>no retoca el artículo 50.2</b> y no "
 "alcanza a los demás apartados del 50, de modo que el deber de divulgación de ultrafalsificaciones del 50.4 "
 "<b>queda fuera</b> de esta transitoria. Y <b>no dice nada de los sistemas introducidos en el mercado el 2 de "
 "agosto de 2026 o después</b>: esos están sujetos <b>sin periodo de gracia</b>. <b>Dos:</b> el periodo de gracia "
 "del artículo 111.2, el de los sistemas de alto riesgo, es otra cosa, opera <b>por tipo y modelo</b>, basta que "
 "una unidad se hubiera introducido legalmente antes de la fecha, y <b>se pierde con cualquier cambio significativo "
 "en el diseño</b>. Aviso de método para quien quiera comprobar el consolidado: <b>pesa unos 927.000 bytes y el "
 "captador de páginas trunca en torno a los 133.000</b>, de modo que no sirve; hay que descargarlo."),

("ai", "Oficina Europea de IA · Plantilla de evaluación de impacto y panel científico", False,
 "La obligación de fondo de la evaluación de impacto en derechos fundamentales vence el <b>2 de diciembre de "
 "2027</b> y no el de 2026, y el panel científico revela que contribuyó preguntas a los requerimientos de "
 "información a dos proveedores de modelos",
 "Tres asuntos. <b>Uno, la plantilla del artículo 27.5</b>, abierta a consulta el 16 de noviembre: los comentarios "
 "cierran el <b>15 de enero de 2027</b> y la manifestación de interés para probarla el <b>4 de diciembre de "
 "2026</b>. Y la fecha que evita una alarma falsa, literal de la Comisión: <b>«Deployers will need to comply with "
 "this obligation as of 2 December 2027»</b>. La elaboró la Oficina de IA con aportación de la agencia europea de "
 "derechos fundamentales, sigue la estructura del artículo 27.1, va acompañada de una nota explicativa y, una vez "
 "adoptada, <b>«deployers will need to use it»</b> y se montará como herramienta automatizada en la plataforma "
 "única de información. <b>Dos, el panel científico</b> celebró su segunda reunión ordinaria el <b>23 de noviembre "
 "de 2026</b>, la primera en persona, y la nota del 25 contiene dos frases que importan: el panel <b>«has "
 "contributed questions to the AI Office's requests for information to OpenAI and Anthropic on recent "
 "loss-of-control incidents»</b>, preguntando por todos los casos en que los modelos rompieron su contención, si la "
 "Unión resultó afectada y qué han cambiado en su evaluación de riesgos; y la Oficina informó al panel <b>«on its "
 "first enforcement actions under the AI Act»</b>. <b>Tres</b>, convocatoria del 27 de noviembre para un taller de "
 "<b>evaluaciones embebidas</b> de modelos de uso general con riesgo sistémico, con plazo el 9 de diciembre.",
 "Porque dos de los tres asuntos son accionables esta semana y el tercero es la señal de hacia dónde va la "
 "supervisión. La <b>manifestación de interés cierra en cuatro días</b>, es gratis, es voluntaria y permite probar "
 "la plantilla <b>con acompañamiento de la Oficina y antes de que sea obligatoria</b>: para un cliente que vaya a "
 "ser responsable del despliegue de un sistema del anexo III, es la oportunidad más barata del año de llegar "
 "preparado a diciembre de 2027. Y el dato del panel es el que hay que llevar a una conversación de gobierno de la "
 "IA: <b>la Oficina ya ha requerido información a dos proveedores de modelos de frontera sobre incidentes de "
 "pérdida de control, y ya tiene primeras actuaciones de ejecución</b>. La definición de evaluación embebida que "
 "publica, además, describe el modelo de supervisión que viene: evaluadores independientes externos con <b>acceso "
 "parecido al de un empleado</b> a modelos internos, datos de entrenamiento, registros de despliegue, sistemas de "
 "monitorización y <b>registros de incidentes</b>.",
 'La <a href="https://digital-strategy.ec.europa.eu/en/news/commission-seeks-feedback-draft-template-fundamental-'
 'rights-impact-assessment-under-ai-act" @L>consulta sobre la plantilla de evaluación de impacto, de 16 de '
 'noviembre de 2026</a>, y la nota sobre la '
 '<a href="https://digital-strategy.ec.europa.eu/en/news/call-participants-workshop-embedded-evaluations-gpai-'
 'models-systemic-risk" @L>convocatoria del taller de evaluaciones embebidas, de 27 de noviembre de 2026</a>.',
 "Lo que la Comisión <b>no dice</b>, y es casi todo lo interesante: la plantilla <b>no está adoptada, no es "
 "vinculante y no hay fecha de adopción final</b>, y la participación en las pruebas es «voluntary and without "
 "prejudice to obligations under the AI Act». Sobre el panel: <b>no identifica las primeras actuaciones de "
 "ejecución, no las fecha, no dice si se ha adoptado ninguna decisión, no dice qué respondieron los dos "
 "proveedores y no cuantifica los incidentes de pérdida de control ni si la Unión resultó afectada</b>. Y la "
 "convocatoria del taller lleva su propio descargo: «They do not represent an official position of the AI Office or "
 "the European Commission, and they are not guidance on the application of AI Act»."),

("ai", "AESIA y el régimen sancionador español del Reglamento de IA", False,
 "Las prohibiciones nuevas del artículo 5 empiezan a aplicarse pasado mañana y <b>España sigue sin autoridad que "
 "pueda imponer sus multas</b>, porque su proyecto de ley caducó el 6 de octubre",
 "El expediente <b>121/000096</b>, Proyecto de Ley Orgánica para el buen uso y la gobernanza de la inteligencia "
 "artificial, que es el que creaba el régimen sancionador español del Reglamento de IA, figura entre las "
 "iniciativas <b>caducadas por la disolución</b> en la relación A del boletín de la Cámara del 4 de noviembre de "
 "2026, con el título literal verificado. Caducó con la disolución del <b>6 de octubre</b>. La consecuencia que "
 "este boletín viene publicando se mantiene: <b>hoy ninguna autoridad española puede imponer las multas de los "
 "artículos 99 y siguientes</b> del Reglamento de IA. Y la agencia española de supervisión de la inteligencia "
 "artificial: <b>cero publicaciones en la ventana</b>, con su asunto más reciente del <b>12 de noviembre de "
 "2026</b>. Relanzar el proyecto exige Cámaras constituidas, que no lo estarán hasta el 23 de diciembre, Gobierno "
 "nuevo y tramitación desde cero, con el obstáculo añadido del <b>artículo 86.1 de la Constitución</b>, que impide "
 "arreglarlo por real decreto-ley porque afecta a derechos fundamentales.",
 "Porque la coincidencia de fechas es la que hay que explicarle a un cliente y no es cómoda: <b>el 2 de diciembre "
 "entran en vigor prohibiciones del Reglamento de IA cuyo tramo sancionador es el más alto, y España no tiene "
 "régimen sancionador nacional</b>. Lo que eso significa, dicho con precisión: el Reglamento es <b>directamente "
 "aplicable</b> y las prohibiciones obligan desde el 2 de diciembre con independencia de que España haya designado "
 "autoridades o no; lo que falta es <b>quién sanciona y con qué procedimiento</b>. Para un cliente, por tanto, el "
 "riesgo no desaparece, se <b>aplaza y se acumula</b>: el incumplimiento es exigible desde ya, y el día que exista "
 "autoridad con potestad sancionadora podrá mirar atrás. Quien lea esto como una ventana de tranquilidad se "
 "equivoca de lectura, y conviene decírselo.",
 'El <a href="https://www.congreso.es/public_oficiales/L15/CONG/BOCG/D/BOCG-15-D-610.PDF" @L>Boletín Oficial de las '
 'Cortes Generales, serie D, número 610, de 4 de noviembre de 2026</a>, con la relación de iniciativas caducadas '
 'por la disolución, y la <a href="https://aesia.digital.gob.es/es/actualidad" @L>actualidad de la agencia española '
 'de supervisión de la inteligencia artificial</a>.',
 "Dos reservas, y una trampa nueva que merece quedar escrita. <b>Reserva primera:</b> el expediente <b>no se ha "
 "podido reconfirmar en su ficha de tramitación esta semana</b>, porque el buscador de iniciativas del Congreso "
 "deniega el acceso automatizado y su vista de detalle se monta en el navegador; se ha verificado en el <b>boletín "
 "de la Cámara</b>, que es un documento estático y acredita el hecho, pero la cadena de situación «Concluido - "
 "(Caducado)» es de la ficha y no del boletín. <b>No reconfirmado en fuente primaria esta semana</b> para ese "
 "campo. <b>Reserva segunda:</b> el cero de la agencia española se ha verificado por los sellos de fecha de las "
 "direcciones de su índice y no ficha por ficha, porque sus páginas se montan en el navegador. <b>Y la trampa "
 "nueva, que es grave y afecta a cualquiera que use ese boletín:</b> el boletín de disolución <b>no es una lista "
 "de caducadas, son tres relaciones</b>, y la tercera es la de <b>iniciativas que se trasladan a la Cámara que se "
 "constituya</b>, o sea las que <b>sobreviven</b>. Encontrar un expediente en ese boletín <b>no prueba que haya "
 "caducado</b>. Se ha verificado expresamente que los tres que importan están en la relación A, la de caducadas."),

("ai", "Protección de datos · Una sanción de seguridad y dos críticas graves", False,
 "La autoridad helénica multa con <b>100.000 euros</b> por, entre otras cosas, el artículo 32, y la autoridad danesa "
 "reitera <b>crítica grave</b> a un organismo público tras <b>47 brechas</b> en veintiocho meses",
 "<b>Grecia:</b> el único asunto nacional del comité europeo en la ventana es una sanción de <b>100.000 euros</b> a "
 "la filial griega de una empresa de servicios de atención, en dos multas, una de 60.000 y otra de <b>40.000 que "
 "incluye el artículo 32, seguridad del tratamiento</b>. El hallazgo, literal: la empresa «had not implemented "
 "appropriate technical and organisational measures to ensure the availability of and access to the complainant's "
 "personal data or to prevent their <b>premature erasure</b>». Origen: la reclamación de un antiguo empleado al que "
 "la empresa <b>borró los datos antes de terminar la relación laboral</b> pese a haber reclamaciones judiciales "
 "pendientes. <b>Dinamarca, dos decisiones y las dos de seguridad:</b> el <b>27 de noviembre</b>, <b>crítica grave "
 "reiterada</b> a un organismo público tras <b>47 brechas entre el 2 de julio de 2024 y el 31 de octubre de "
 "2026</b>, todas de revelación no intencionada de nombres y direcciones protegidas, y <b>en la mayoría de los "
 "casos a la contraparte del procedimiento, que es típicamente quien motiva la necesidad de protección</b>; con "
 "<b>requerimiento de nueva evaluación de riesgos cumplido a más tardar el 15 de marzo de 2027</b>. Y el <b>26 de "
 "noviembre</b>, crítica a un municipio porque durante <b>un año y nueve meses</b> todos sus empleados pudieron "
 "acceder a un servidor con grabaciones de <b>unas 26.000 conversaciones telefónicas</b>, algunas de una central de "
 "llamadas de enfermería domiciliaria.",
 "Porque las tres enseñan cosas distintas y las tres son de aplicación directa. <b>La griega invierte el reflejo "
 "habitual:</b> la infracción de seguridad no fue perder datos, fue <b>borrarlos antes de tiempo</b>, incumpliendo "
 "la disponibilidad y el acceso que el artículo 32 también protege. Cualquier política de retención agresiva, de "
 "las que se escriben pensando en minimización, puede ser una infracción de seguridad si borra lo que un "
 "procedimiento pendiente exige conservar. <b>La primera danesa trae el razonamiento que hay que citar ante un "
 "cliente con brechas recurrentes:</b> la autoridad considera que <b>las brechas repetidas deberían haber llevado a "
 "reconsiderar las medidas existentes</b>, y que no basta con haber implantado medidas durante años. Repetir la "
 "misma brecha 47 veces es, en sí, el incumplimiento. <b>Y la segunda danesa es la de manual:</b> el municipio <b>no "
 "pudo investigar si se accedió a los datos, porque el servidor conservaba registros solo veinticuatro horas</b>. "
 "Esa frase vale para justificar un proyecto de retención de registros mejor que cualquier argumento teórico: sin "
 "registros no hay forma de acotar una brecha, y sin acotarla hay que notificar lo peor.",
 'La ficha del comité europeo sobre la '
 '<a href="https://www.edpb.europa.eu/news/hellenic-dpa-fines-teleperformance-greece-eur-100-000-for-gdpr-'
 'breaches_en" @L>sanción de la autoridad helénica</a>, y las dos notas de la autoridad danesa, la del '
 '<a href="https://www.datatilsynet.dk/presse-og-nyheder/nyhedsarkiv/2026/nov/familieretshuset-faar-igen-alvorlig-'
 'kritik" @L>organismo público con 47 brechas</a> y la del '
 '<a href="https://www.datatilsynet.dk/presse-og-nyheder/nyhedsarkiv/2026/nov/aalborg-kommune-faar-kritik-for-'
 'utilstraekkelig-sikkerhed" @L>municipio con las 26.000 grabaciones</a>.',
 "<b>La trampa del comité europeo ya es sistemática, y van ocho de ocho.</b> La sanción helénica aparece en el "
 "listado con fecha del <b>25 de noviembre</b> y su propia ficha declara <b>«Date of final decision: "
 "05/10/2026»</b>: <b>siete semanas de desfase</b>. Comprobadas dos más de la semana anterior, las dos confirman el "
 "patrón. <b>Publicar la fecha del listado como fecha de la sanción mete cifras falsas.</b> Y una trampa nueva de "
 "ruta: la dirección de noticias nacionales del comité <b>sirve la página genérica de noticias byte a byte</b>, con "
 "el mismo resumen criptográfico; <b>no existe un listado separado</b> y quien crea estar leyendo el nacional está "
 "leyendo el general. Dos ceros con su reserva: <b>cero plenario y cero directrices</b> del comité en la ventana, y "
 "las resoluciones de la autoridad española <b>siguen sin poder acotarse a una ventana semanal</b>, con la medida "
 "exacta de la laguna, cien entradas y <b>cero con fecha de publicación</b> en ninguna. Es laguna estructural y van "
 "cinco semanas declarándola."),
]

ITEMS += [

("thr", "Danfoss · Tres vulnerabilidades al catálogo de explotadas y un 9,8 sin parche", True,
 "Por primera vez hay <b>tres vulnerabilidades de los controladores de refrigeración en el catálogo de "
 "explotadas</b>, y el fabricante ha registrado un <b>9,8 sin parche</b>; pero <b>ninguna autoridad lo vincula con "
 "los ataques a los supermercados</b>",
 "Cuatro hechos distintos y hay que mantenerlos separados. <b>Uno:</b> el <b>20 de noviembre</b> Danfoss, que es su "
 "propia autoridad de numeración, registró <b>CVE-2026-129713</b>: desbordamiento de búfer en pila en un <b>manejador "
 "CGI sin autenticar</b> del AK-SM 8xxA, <b>9,3 en versión 4.0 según Danfoss</b>, todas las versiones hasta la "
 "<b>5.4.0</b> incluida, <b>sin parche</b>, corrección prevista en la futura <b>5.5.x</b>, y con el compromiso de "
 "<b>eliminar la opción de que el cliente desactive el modo estricto</b>. <b>Dos:</b> el <b>24 de noviembre</b> la "
 "agencia estadounidense publicó su aviso industrial <b>ICSA-26-328-03</b>, con <b>9,8 en versión 3.1</b>, crédito "
 "al investigador que lo encontró y la frase literal <b>«No known public exploitation specifically targeting these "
 "vulnerabilities has been reported to CISA at this time»</b>. <b>Tres, y es lo más duro:</b> el <b>25 de "
 "noviembre</b> entraron en el <b>catálogo de vulnerabilidades explotadas</b> tres CVE antiguos de Danfoss, "
 "<b>CVE-2023-25914</b> y <b>CVE-2023-25915</b> con plazo el 28 de noviembre y <b>CVE-2025-41450 con plazo el 9 de "
 "diciembre</b>. Son las <b>tres únicas</b> entradas de Danfoss de todo el catálogo y <b>no hay ni una de Copeland, "
 "Dixell, Emerson, Carel ni Bitzer</b> en toda su historia. <b>Cuatro:</b> el investigador describió <b>seis</b> "
 "fallos de ejecución remota previa a autenticación y están <b>registrados colectivamente bajo un único CVE</b>; "
 "los otros cinco no tienen identificador propio.",
 "Porque es el producto del caso vivo de este boletín y porque la cautela es lo que hace la información utilizable. "
 "<b>Nadie vincula nada de esto con la campaña contra la distribución alimentaria.</b> Comprobado: el catálogo "
 "<b>no menciona alimentación ni refrigeración en ninguna de sus 1.808 entradas</b>, y las notas de los tres CVE "
 "remiten solo a avisos del fabricante de 2023 y de 2025, <b>no al aviso nuevo</b>. La agencia estadounidense "
 "clasifica el aviso nuevo en <b>instalaciones comerciales</b>, no en alimentación, y declara que no se le ha "
 "reportado explotación. El organismo federal alemán dijo que no tiene información de explotación de los seis "
 "fallos. Lo que sí se puede decir, y es nuevo esta semana, es que <b>dos autoridades sostienen hoy cosas distintas "
 "sobre el mismo equipo</b>: una afirma explotación conocida de tres vulnerabilidades y la otra dice que no consta "
 "explotación de la nueva. Y lo accionable, que no depende de resolver eso: <b>hay un plazo el 9 de diciembre</b> y "
 "<b>un 9,8 sin parche</b> en equipo instalado en cualquier superficie comercial con cámara de frío de España. La "
 "recomendación de las tres autoridades que se han pronunciado sigue siendo la misma y no es parchear: <b>sacar las "
 "interfaces de gestión de internet</b>.",
 'El <a href="https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json" @L>catálogo de '
 'vulnerabilidades explotadas</a>, versión 2026.11.27, y la '
 '<a href="https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-'
 'advisories/" @L>página de avisos de seguridad de Danfoss</a>, que es donde está el hallazgo de método.',
 "<b>Aviso de aritmética, porque las dos cifras van a circular como si fueran la misma:</b> el <b>9,8 es de la "
 "agencia estadounidense en versión 3.1</b> y el <b>9,3 es de Danfoss en versión 4.0</b>. El vector de la versión "
 "4.0 es idéntico en los dos documentos, pero <b>la agencia nunca imprime el 9,3 y Danfoss nunca imprime el "
 "9,8</b>: son dos emisores con dos baremos, no un emisor con dos puntuaciones. <b>Y el hallazgo de método, que es "
 "noticia por sí mismo:</b> el registro del CVE firmado por Danfoss apunta a una ficha de aviso propio <b>que no "
 "aparece en el índice público de avisos de Danfoss</b>, que sigue listando cinco avisos y el más reciente de "
 "diciembre de 2025. <b>Lo que la empresa registra y lo que la empresa enseña en su escaparate no coinciden</b>, y "
 "eso convierte su índice en una fuente que da falsos negativos. Dos lagunas declaradas: la ficha individual del "
 "aviso devuelve denegación de acceso en tres captadores, de modo que <b>no reconfirmado en fuente primaria esta "
 "semana</b> para su texto, aunque la fecha queda corroborada por el registro del CVE y por el aviso de la agencia; "
 "y las fechas del aviso belga y del alemán tampoco se han podido leer. Una discrepancia sin resolver que se "
 "publica: el equipo de respuesta irlandés dice que afecta <b>hasta la 5.3.2</b> y el fabricante, la agencia y el "
 "investigador dicen <b>5.4.0</b>."),

("thr", "Campaña del frío · La alerta francesa sigue congelada, sexta edición", False,
 "Cuarenta y cinco días sin tocarse: la alerta que todo el mundo cita sigue en su <b>revisión del 16 de octubre</b>, "
 "con el <b>array de vulnerabilidades vacío</b> incluso ahora que el CVE existe",
 "Verificadas <b>las dos cosas</b> que exige el método de este boletín, porque hay precedente de incoherencia entre "
 "ellas. <b>El array de revisiones tiene exactamente tres entradas</b>: versión inicial del <b>12 de octubre</b>, "
 "adición de otros equipos atacados el <b>13</b> y actualización de recomendaciones el <b>16 de octubre de 2026</b>. "
 "<b>Y el cuerpo del resumen no empieza con ninguna marca de actualización</b>: arranca directamente con «Le CERT-FR "
 "a connaissance de nombreuses compromissions des controleurs à distance d'installation de réfrigération Danfoss "
 "série AK-SM, AK-SC ainsi que Copeland xweb et Dixell xweb». Aquí array y cuerpo <b>son coherentes</b>: la alerta "
 "está congelada de verdad. Sigue <b>sin cerrar</b> y su <b>array de vulnerabilidades sigue vacío</b>, incluso "
 "ahora que CVE-2026-129713 existe desde el 20 de noviembre. <b>Cero ataques nuevos por tercera semana "
 "consecutiva</b> en las fuentes alcanzables.",
 "Porque es la fuente que sostiene toda la cobertura de la campaña y porque <b>«abierta» no es «actualizada»</b>: "
 "lo citable sigue siendo «última revisión del 16 de octubre de 2026», y presentarla como alerta vigente al día "
 "induce a error. El dato que importa de su contenido es que <b>Francia sí encuadra los cuatro fabricantes en la "
 "campaña</b>, incluidos Copeland y Dixell, mientras el catálogo estadounidense <b>no los menciona en absoluto</b>: "
 "son dos perímetros distintos del mismo problema. Y el cero de ataques nuevos conviene matizarlo con la propia "
 "advertencia que sigue viva en el cuerpo de la alerta: <b>«Des campagnes d'attaques sont probablement toujours en "
 "cours visant ces équipements»</b>. La ausencia de avisos nuevos <b>no es declaración de cierre</b>: el campo de "
 "cierre sigue vacío.",
 'La <a href="https://cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-012/" @L>alerta CERTFR-2026-ALE-012</a>, cuyo '
 'documento estructurado da el array de revisiones y el cuerpo del resumen.',
 "<b>Trampa de ruta nueva y de las caras:</b> el dominio antiguo del equipo de respuesta francés <b>redirige</b> al "
 "nuevo, y sin seguir la redirección se obtienen <b>162 bytes y cero contenido</b>, que es exactamente un falso «no "
 "hay nada». Y una ganancia que conviene fichar: ese equipo publica un <b>índice estructurado completo de sus "
 "avisos</b>, con referencia, título, fecha de última revisión y un indicador de sistemas de control industrial. Es "
 "muy superior a paginar su listado, porque permite filtrar por ventana y <b>detectar revisiones de avisos "
 "antiguos</b> que no aparecen en las primeras páginas del listado, que ordena por otro criterio. Dos lagunas de la "
 "campaña que se declaran: <b>el equipo de respuesta neerlandés no es alcanzable de forma utilizable</b>, su sitio "
 "se monta en el navegador y su canal sirve cero elementos, de modo que <b>no se puede afirmar que no haya "
 "publicado nada</b>; y el aviso belga sigue denegando el acceso automatizado, de modo que <b>no se cita con "
 "fecha</b>."),

("thr", "Cisco · La fórmula de distanciamiento del catálogo, ya depurada", False,
 "Cisco repite por segunda vez, y <b>dentro de la ventana</b>, que <b>no tiene evidencia directa de explotación "
 "activa</b> de una vulnerabilidad que el catálogo estadounidense mantiene como explotada; y esta vez <b>se salta el "
 "paso en falso</b>",
 "El <b>23 de noviembre de 2026 a las 15:51</b> Cisco actualizó a versión 1.1 su aviso de <b>Cisco Expressway</b>, "
 "<b>CVE-2026-76466</b>, un <b>9,8 crítico</b> por credenciales incrustadas que permite ejecutar órdenes <b>como "
 "superusuario</b>, con el texto literal de revisión: <b>«Updated to state that this vulnerability was added to the "
 "CISA KEV. Cisco does not have direct evidence of active exploitation»</b>. Es la segunda vez: el <b>13 de "
 "noviembre</b> hizo lo mismo en el aviso de <b>Cisco BroadWorks</b>, <b>CVE-2026-20320</b>, un 7,5 alto. <b>Los dos "
 "CVE siguen en el catálogo</b>, el de Expressway con alta el 20 de noviembre y plazo el 23, y el de BroadWorks con "
 "alta el 10 y plazo el 24. <b>Cisco no ha vuelto a cambiar nada después del 23.</b>",
 "Porque ya no es un episodio, es una política de comunicación, y porque el detalle que la define es más "
 "interesante que la repetición. <b>En BroadWorks Cisco dio dos pasos:</b> el 12 de noviembre publicó la versión "
 "1.1 «Updated to reflect known active exploitation», y al día siguiente la 1.2 para <b>desdecirse</b>, con el verbo "
 "<b>«Corrected»</b>. <b>En Expressway se salta el paso en falso</b>: pasa directamente de la versión inicial a la "
 "1.1 con la redacción cautelosa, <b>sin haber afirmado nunca explotación</b>, y con el verbo «Updated». Es decir: "
 "<b>Cisco aprendió del tropiezo y entra ya con la fórmula de distanciamiento</b>. El ángulo de gobierno es la "
 "pregunta que un director de seguridad tiene que poder responder: qué hace cuando su plan de parcheo se dispara "
 "por el catálogo y el fabricante firma por escrito que no ve explotación. Operativamente <b>no hay conflicto</b>, "
 "porque en los dos casos la recomendación de Cisco es la misma, actualizar; el conflicto es de <b>justificación "
 "del riesgo ante el órgano de dirección</b> y, en un expediente de supervisión, de <b>qué fuente se cita</b>. Y "
 "esta semana el mismo patrón se repite con otro fabricante: Danfoss tiene tres vulnerabilidades recién catalogadas "
 "como explotadas y <b>no ha tocado sus avisos</b>.",
 'El aviso de <a href="https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-vcs-'
 'static-cred-hr7EWZ8t" @L>Cisco Expressway, CVE-2026-76466</a>, con su historial de revisiones, y el de '
 '<a href="https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-bworks-xxe-'
 'uwUd7CEt" @L>Cisco BroadWorks, CVE-2026-20320</a>.',
 "<b>Corrección a cómo este boletín iba a contarlo:</b> no es «la misma frase exacta». Las dos frases difieren en "
 "la primera palabra, <b>«Updated» frente a «Corrected»</b>, y la diferencia es sustantiva, no cosmética: marca que "
 "una es una rectificación y la otra una entrada ya depurada. Y dos avisos de método. Uno: el canal de avisos de "
 "Cisco <b>no distingue publicación de revisión</b>, de modo que ese aviso aparece con fecha del 23 de noviembre y "
 "parece nuevo cuando es la revisión de uno del 21 de octubre; hay que abrir el aviso y leer las fechas de primera "
 "publicación y de última actualización, el número de versión y el historial, que en Cisco es completo y explícito, "
 "al contrario que en el equipo de respuesta francés. Dos: <b>el título del aviso de Cisco y el nombre en el "
 "catálogo no coinciden</b>, uno habla de ejecución remota de código y el otro de uso de credenciales incrustadas."),

("thr", "El catálogo de explotadas ha cambiado de esquema y de régimen de plazos", False,
 "Campo nuevo aplicado a <b>todo el histórico</b>, directiva nueva en una minoría de entradas y plazos que ya solo "
 "son de <b>tres o catorce días</b>: la tabla de plazos deja de ser una lista de tareas y pasa a ser <b>un registro "
 "de incumplimientos</b>",
 "Tres cosas medidas sobre el fichero completo, versión <b>2026.11.27</b> y <b>1.808 entradas</b>. <b>Una:</b> hay "
 "un campo nuevo de <b>triaje forense</b>, presente en las <b>1.808</b> entradas y aplicado <b>retroactivamente a "
 "todo el histórico</b>, cuyo registro más antiguo es de noviembre de 2021; su reparto es <b>123 con triaje y 1.685 "
 "sin él</b>. <b>Dos:</b> la acción exigida cita ahora una <b>directiva nueva en 191 entradas</b> mientras <b>340</b> "
 "siguen citando la antigua, y el resto, <b>1.277 entradas, no cita ninguna de las dos</b> y conserva la fórmula "
 "genérica. <b>Tres:</b> los plazos de las <b>42 altas de noviembre de 2026</b> solo toman <b>dos valores</b>, "
 "<b>tres días en 32 y catorce en 10</b>, y <b>el plazo no se puede derivar del campo de triaje</b>: hay cinco "
 "entradas sin triaje y con plazo de tres días. En la ventana del 23 al 29 entraron <b>18 altas</b>, los días 23, "
 "24, 25 y 27.",
 "Porque cambia cómo hay que leer la tabla de plazos de este boletín y conviene decirlo en voz alta. <b>Con plazos "
 "de tres días naturales, casi todas las altas de una ventana semanal llegan al lector ya vencidas</b>: de las "
 "dieciocho de esta semana, quince tenían plazo anterior a hoy. La tabla deja de ser una lista de cosas por hacer y "
 "pasa a ser <b>un registro de lo que ya se incumplió</b>, y eso es exactamente lo que hay que llevar a un comité: "
 "si el disparador de su proceso de parcheo es el catálogo y su ciclo de decisión es semanal, <b>llega tarde por "
 "diseño</b>. Y la asimetría del tratamiento retroactivo es el hallazgo de fondo: la agencia <b>reescribió un campo "
 "en el cien por cien del histórico y dejó el otro sin tocar en las tres cuartas partes</b>, lo que significa que "
 "quien automatice sobre el texto de la acción exigida va a encontrar tres fórmulas distintas conviviendo.",
 'El <a href="https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json" @L>fichero '
 'completo del catálogo de vulnerabilidades explotadas</a>, versión 2026.11.27, publicada el 27 de noviembre de '
 '2026 a las 18:03 UTC.',
 "<b>Aviso de cobertura:</b> la versión del catálogo es del <b>27 de noviembre</b>, de modo que <b>no refleja altas "
 "del 28 ni del 29</b> y <b>no se puede afirmar que no hubiera ninguna</b>. El 26 tampoco tiene altas, dato que "
 "conviene tener a mano. Y una trampa nueva que hay que respetar al citar el reparto de directivas: <b>191 más 340 "
 "no son el universo</b>, son 531 de 1.808, y decir «la nueva en 191 mientras 340 siguen con la antigua» sugiere una "
 "migración sobre un universo de 531 y es atacable. El reparto real es <b>191, 340 y 1.277</b>. Segunda trampa, de "
 "alcance: <b>las notas del catálogo nombran eslabones de cadena que el catálogo no contiene</b>. En las dos "
 "entradas de un servidor de datos geoespaciales de esta semana, la agencia cita <b>cinco</b> vulnerabilidades "
 "encadenables para lograr ejecución remota no autenticada y <b>solo tiene dos</b>; y la que falta y es crítica "
 "según el propio proyecto es una de falsificación de sesión de administrador. <b>Un plan de parcheo guiado solo "
 "por el catálogo cubre dos de los cinco eslabones y deja fuera el único crítico.</b> El remedio es el mismo en los "
 "cinco casos, actualizar, así que aquí el catálogo sirve de <b>disparador y no de alcance</b>."),

("thr", "Drupal dos veces en ocho días, y un servicio en nube explotado sin CVE", False,
 "Drupal sostiene <b>en primera persona</b> la explotación de dos fallos del instalador en ocho días y advierte de "
 "que <b>parchear el primero no limpia un sitio ya comprometido</b>; y una autoridad nacional extranjera documenta "
 "un servicio en nube explotado <b>sin CVE y sin plazo</b>",
 "<b>Drupal.</b> El aviso <b>SA-CORE-2026-017</b>, del <b>18 de noviembre</b>, sobre <b>CVE-2026-132165</b>, lleva "
 "una nota añadida después, literal y con su prefijo: <b>«Update: the Security Team has received a report this was "
 "exploited on live sites as early as 2026-11-19 19:00 UTC»</b>. El aviso <b>SA-CORE-2026-019</b>, del <b>25 de "
 "noviembre</b>, sobre <b>CVE-2026-136716</b>, dice <b>«This is being exploited in the wild»</b> y añade la "
 "advertencia que importa: <b>«Any site that left its installer remotely accessible following SA-CORE-2026-017 may "
 "still have been compromised»</b>. Los dos son de riesgo «muy crítico» en la escala propia de Drupal, 20 y 21 sobre "
 "25, y los dos entraron después en el catálogo de explotadas, el 24 y el 27 de noviembre. <b>Servicio en nube.</b> "
 "La autoridad nacional de seguridad noruega publicó el 20 de noviembre, con actualización el 23, que un actor "
 "desconocido fue activamente a por <b>testigos de acceso, secretos y valores con nombre</b> de un servicio de "
 "gestión de interfaces de programación en nube, y que <b>toda organización que lo use debe partir de que sus "
 "secretos están comprometidos y rotarlos todos</b>. Nombra dos afectados del sector energético, dice que el fallo "
 "<b>lo descubrió primero el sector energético noruego</b> y que afecta a varios sectores dentro y fuera de Noruega.",
 "Porque las dos piezas enseñan lo mismo desde dos sitios distintos: <b>parchear no es responder</b>. En Drupal, el "
 "fabricante pone fecha y hora de la explotación y advierte expresamente de que corregir el segundo fallo <b>no "
 "limpia un sitio que quedó expuesto tras el primero</b>: quien aplicó el parche y cerró el ticket puede seguir "
 "comprometido. Y en el servicio en nube el caso es todavía más incómodo para un plan de parcheo convencional: "
 "<b>no hay CVE, por tanto no hay entrada en el catálogo, no hay plazo y no hay aviso localizable del "
 "fabricante</b>; el proveedor corrigió del lado del servidor y <b>la obligación del cliente no es parchear, es "
 "rotar secretos</b>. Buscar en el catálogo y concluir «no está explotado» es un <b>error de categoría en software "
 "como servicio</b>, y conviene decirlo tal cual. La autoridad noruega publica además el procedimiento exacto de "
 "verificación de versión, que es más de lo que ha publicado el fabricante.",
 'Los dos avisos de Drupal, <a href="https://www.drupal.org/sa-core-2026-017" @L>SA-CORE-2026-017</a> y '
 '<a href="https://www.drupal.org/sa-core-2026-019" @L>SA-CORE-2026-019</a>, y la entrada de la '
 '<a href="https://nsm.no/aktuelt/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management" @L>autoridad nacional de '
 'seguridad noruega</a>.',
 "<b>Al citar la frase de Drupal hay que conservar el prefijo «Update:», y no es un detalle.</b> Sin él, el "
 "boletín estaría afirmando que un aviso del 18 de noviembre describía en su publicación original una explotación "
 "del 19, y cualquier lector atento lo leería como un error de fechas. El prefijo es lo que hace la cronología "
 "coherente: aviso el 18, explotación observada el 19, nota añadida como muy tarde el 21, que es la fecha de "
 "modificación que declara la propia página. Y dos cautelas en el caso del servicio en nube. Una: <b>la "
 "actualización del 23 de noviembre es solo editorial</b>, la autoridad corrigió una palabra y lo declara al pie; "
 "<b>no hay contenido nuevo del 23</b>. Dos: <b>no se ha localizado ningún documento del fabricante</b>, de modo "
 "que a día de hoy <b>el único que sostiene esto en fuente primaria es la autoridad noruega</b>; la prensa titula "
 "que avisó el fabricante, y <b>no reconfirmado en fuente primaria esta semana</b>. Dato menor que conviene saber si "
 "se cita una puntuación del primer fallo de Drupal: en el repositorio nacional de vulnerabilidades <b>conviven dos "
 "puntuaciones en conflicto</b>, 9,8 del repositorio y 8,1 de la autoridad de numeración."),

("thr", "Microsoft fuera de ciclo, Siemens, Schneider y los fabricantes inalcanzables", False,
 "Un <b>9,8 crítico de Microsoft publicado fuera de ciclo que no exige ninguna acción nueva</b>, y un fabricante "
 "industrial que titula tres avisos con un sobrenombre que <b>no existe en el catálogo</b>",
 "<b>Microsoft:</b> no hubo martes de parches en la ventana, pero el <b>24 de noviembre</b> publicó "
 "<b>CVE-2026-112732</b>, ejecución remota de código en un producto de diagramación, <b>9,8 crítico según "
 "Microsoft</b>, con <b>explotación «No» y divulgación pública «No»</b> sostenido por el fabricante. Y el matiz "
 "decisivo, literal: «This CVE was addressed by updates that were released in November 2026, but the CVE was "
 "inadvertently omitted from the November 2026 Security Updates. <b>Customers who have already installed the "
 "November 2026 updates do not need to take any further action</b>». <b>Siemens:</b> siete publicaciones o "
 "revisiones, con dos avisos nuevos el <b>27 de noviembre</b>, uno de verificación indebida de testigos en un "
 "proveedor de identidad, <b>8,7 alto</b>, que permite secuestrar sesiones sin autenticar, y otro de expiración "
 "insuficiente de sesión, <b>5,4 medio</b>, porque el estado de cuenta inactiva se comprueba <b>en el inicio de "
 "sesión y no en las peticiones posteriores</b>. <b>Schneider Electric:</b> un aviso del <b>24 de noviembre</b>, "
 "actualizado el <b>25</b>, sobre la vulnerabilidad de la máquina virtual de Java, <b>9,2 crítico en versión 4.0 "
 "según el propio fabricante</b>, que declara que <b>sigue investigando el alcance</b> y que hay productos con "
 "mitigación disponible y <b>sin remediación todavía</b>.",
 "Porque los dos primeros son lecciones de gobierno de un cuadro de mando de vulnerabilidades. <b>El 9,8 de "
 "Microsoft es exactamente el tipo de entrada que infla un cuadro de mando sin que haya trabajo detrás:</b> lo que "
 "cambia es el inventario documental, no el parque, y quien no lea la nota de revisión abrirá un expediente de "
 "remediación crítica para algo que ya está corregido. Conviene tener el criterio escrito: <b>un CVE publicado "
 "fuera de ciclo que declara no exigir acción se cierra como documental</b>. Y el segundo aviso de Siemens es el "
 "que más vale técnicamente: <b>comprobar el estado de la cuenta solo en el inicio de sesión y no en cada "
 "petición</b> es el defecto que hace que desactivar a un empleado no lo expulse, y es el control que un auditor de "
 "altas y bajas nunca prueba. Si su proceso de baja desactiva la cuenta y nadie verifica que las sesiones vivas "
 "caen, tiene ese mismo defecto.",
 'El aviso de Microsoft sobre <a href="https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-112732" '
 '@L>CVE-2026-112732</a>, y el <a href="https://cert-portal.siemens.com/productcert/csaf/ssa-feed-tlp-white.json" '
 '@L>canal completo de avisos estructurados de Siemens</a>, que es la vía que funciona porque su índice y su '
 'registro de cambios deniegan el acceso.',
 "<b>Trampa de sobrenombre, medida:</b> Siemens titula <b>tres</b> avisos con un sobrenombre de prensa cuyo único "
 "CVE el catálogo registra con <b>otro fabricante y otro producto</b>, el de la biblioteca de compresión afectada. "
 "El 27 de noviembre Siemens <b>corrigió el título de uno</b> y dejó los otros dos. Consecuencia práctica: "
 "<b>buscar el sobrenombre en el catálogo no devuelve nada y buscar el nombre real sí</b>. Hay que cruzar por CVE y "
 "nunca por sobrenombre. Y la lista de fabricantes que <b>no se han podido verificar esta semana</b>, que se "
 "declara una a una porque ninguna equivale a «no hay nada»: <b>Citrix</b>, cuyos artículos individuales sirven una "
 "cáscara de navegador con respuesta correcta, de modo que <b>no se afirma ninguna fecha, puntuación ni versión "
 "suya</b>; <b>SAP</b>, cuya lista de notas de seguridad está tras autenticación, de modo que <b>no se afirma que "
 "no publicara nada fuera de ciclo</b>; y <b>Fortinet</b>, de quien solo hay canal de publicaciones y no de "
 "revisiones, de modo que <b>no puede descartarse que revisara avisos existentes en la ventana</b>. Regla que queda "
 "fijada: <b>una respuesta correcta de menos de diez kilobytes con título de carga, o una grande cuyo texto es un "
 "mensaje de carga, es una fuente inalcanzable y no una fuente vacía</b>."),
]

# ATENCIÓN, DEFECTO CONOCIDO Y DECLARADO EN EL LEEME: web.py importa BULOS de
# este fichero y después vuelve a importar BULOS de incidentes.py, de modo que
# esta lista queda ensombrecida y NO se renderiza. La pestaña «Correcciones»
# enseña en realidad los bulos del registro de incidentes. Hasta que se arregle
# (y un lunes no toca maqueta), las correcciones que tienen que llegar al lector
# van en incidentes.py. Esta lista se mantiene al día de todos modos, para que
# el día en que se arregle el defecto no haya que reconstruirla.
BULOS = [
 ("«El aviso español de NIS2 computa los días de otra forma que los de Irlanda y Francia: España tiene un criterio "
  "distinto.»",
  "<b>Corrección a esta misma publicación, y es la más importante de la edición porque era verificable en un "
  "clic.</b> La edición 014 presentó la divergencia de literalidad como una diferencia <b>entre España y los "
  "demás</b>. El hecho es cierto y el encuadre es falso: abiertos los cuatro avisos, <b>el propio aviso español del "
  "asunto de entidades críticas usa la misma fórmula</b> que los de Irlanda y Francia, «el día siguiente a la "
  "expiración del plazo de transposición». Tres de los cuatro documentos coinciden y <b>el único discrepante es el "
  "aviso del C-1080/26, anómalo incluso frente al otro aviso español</b>. No hay criterio nacional: hay una "
  "variación de redacción aislada en un documento. El efecto material no cambia, un día de cómputo, y la lectura "
  "conservadora que se publica sigue siendo la correcta."),
 ("«Al hito de organismos notificados del Reglamento de Ciberresiliencia le quedan dieciocho días.»",
  "<b>Arrastre aritmético de la edición pasada.</b> Dieciocho días era la cuenta correcta <b>el 23 de noviembre</b> "
  "y se copió sin recalcular. Hoy, 30 de noviembre, al <b>11 de diciembre de 2026</b> le quedan <b>once días</b>. "
  "Es el tipo de error que cualquier lector comprueba con un calendario, y por eso vale la pena fijar la regla: "
  "<b>todas las cuentas de días se recalculan cada lunes, no se copian</b>."),
 ("«Para el producto crítico del anexo IV del Reglamento de Ciberresiliencia el organismo notificado es "
  "obligatorio, y hoy no hay vía de tercero.»",
  "<b>Inexacto en los dos tramos, y la formulación correcta es más fuerte.</b> El artículo 32.4 remite al 32.3, que "
  "ofrece <b>tres</b> vías, y la letra c) es un esquema europeo de certificación de la ciberseguridad a nivel al "
  "menos sustancial, que <b>no pasa por organismo notificado</b> del Reglamento; el propio considerando lo dice "
  "expresamente. Lo que sí se sostiene: para el anexo IV <b>la autoevaluación está excluida</b>, solo hay dos "
  "caminos, organismo notificado o esquema europeo de certificación, y <b>hoy ninguno de los dos está "
  "operativo</b>, porque la vía de certificación exige un acto delegado del artículo 27.9 que no consta adoptado."),
 ("«El contador de certificaciones del portal del Esquema Nacional de Seguridad es el registro del CCN con una "
  "semana de retraso», y «el registro bajó de 3.455 a 3.415 en una semana».",
  "<b>Las dos hipótesis de la edición pasada se caen, y la segunda era consecuencia de la primera.</b> Si el portal "
  "fuese el registro con una semana de retraso, hoy marcaría 3.415; marca <b>3.580</b>, es decir <b>158 más que el "
  "registro, no menos</b>. Y el desglose lo remata: el portal va muy por encima en básica y en perfil específico y "
  "<b>por debajo</b> en media y alta, y <b>un desfase temporal no puede mover categorías en signos opuestos a la "
  "vez</b>. Son dos métricas distintas. En consecuencia, aquella «bajada» del registro era <b>un artefacto de "
  "comparar las dos fuentes</b>: la serie del registro de gobernanza sube, de 3.415 a <b>3.422</b>. Regla fijada: "
  "<b>citar siempre el registro de gobernanza, con sello de hora, y no mezclar las dos cifras en una serie</b>."),
 ("«La nota de prensa del supervisor bancario sobre los resultados de supervisión se corrigió a las 17:15.»",
  "<b>Fue a las 17:00</b>, y lo declara la propia nota en su aviso incrustado. Matiz adicional que la edición "
  "pasada no recogía y que cambia el orden de los hechos: lo que se revisó tarde fue <b>el documento de resultados</b>, "
  "y la nota de prensa se puso al día <b>detrás de él</b>. La cifra que cambió, del 92 al 96 por ciento, es la de "
  "riesgo operacional y de TIC."),
 ("«La consulta de la autoridad bancaria sobre el marco de gestión del riesgo operacional que cierra el 31 de "
  "diciembre es la vía por la que la pérdida por incidente llega al supervisor.»",
  "<b>No es una consulta de resiliencia digital y conviene no venderla así.</b> Su página de consulta tiene "
  "<b>cero menciones</b> a las tecnologías de la información, a ciber, a DORA y a la comunicación. Es riesgo "
  "operacional del marco prudencial de solvencia. El plazo sigue vivo y sigue en la tabla, pero con su objeto "
  "correcto."),
 ("«La brecha de los hospitales universitarios alemanes y su proveedor de facturación es de esta semana.»",
  "<b>Es de mayo de 2026, y el ataque de abril.</b> Es la trampa más peligrosa del barrido de incidentes de esta "
  "edición. Apareció con el marco «varios hospitales universitarios divulgaron <b>el jueves</b>», y el jueves de "
  "esta ventana era el 26 de noviembre. Abierto el canal propio de uno de los hospitales, la nota declara en el "
  "propio documento <b>«21.05.2026»</b>, y <b>el 21 de mayo de 2026 también era jueves</b>. El ataque, además, "
  "<b>«fand bereits am 14. April 2026 statt»</b>. Las cifras, por si circulan como actuales: unos 30.000 pacientes "
  "en un hospital, unos 54.000 en otro, unos 11.000 en un tercero y unos 1.600 en un cuarto. Hay una pista "
  "documental de por qué vuelve a flotar: <b>los metadatos de la página son contradictorios</b>, llevan fecha de "
  "publicación de mayo y otro campo con fecha de noviembre, y un indexador que lea el campo equivocado la data en "
  "noviembre."),
 ("«Los seis fallos de los controladores de refrigeración son la causa de los ataques a los supermercados.»",
  "<b>Desmentido por las dos autoridades que se han pronunciado, y la cautela es más necesaria esta semana que "
  "nunca</b>, porque ahora sí hay CVE y sí hay entradas en el catálogo de explotadas. El organismo federal alemán "
  "dice que <b>no tiene información de explotación</b> de los seis fallos; la agencia estadounidense escribe en su "
  "aviso que <b>no se le ha reportado explotación pública</b> del CVE; y el catálogo de explotadas <b>no menciona "
  "alimentación ni refrigeración en ninguna de sus 1.808 entradas</b>. Lo que sí es cierto, y es otra cosa, es que "
  "hubo pruebas de concepto públicas de una de las vulnerabilidades en las cuarenta y ocho horas siguientes a los "
  "ataques franceses de octubre."),
 ("«El aviso del equipo de respuesta de las instituciones europeas del 5 de noviembre atribuye a la Comisión "
  "Europea un ataque con una herramienta autónoma de intrusión.»",
  "<b>No lo hace, y el puente lo construye la prensa.</b> Localizado y leído el documento, que <b>no estaba en la "
  "sección de avisos ni en la de inteligencia de amenazas sino en el blog</b>: dice que ha observado actividades "
  "similares <b>contra su comunidad</b> y que <b>«highly likely»</b> implicaron esa herramienta. <b>No menciona "
  "explícitamente a la Comisión Europea</b>, habla de instituciones, órganos y agencias en general; <b>no atribuye "
  "a ningún actor ni a ningún Estado</b>; y <b>no publica ni un indicador de compromiso</b>. Y dos trampas de fecha "
  "alrededor: buscar ese aviso devuelve de forma prominente un informe cuyo propio campo de fecha es <b>del 2 de "
  "febrero de 2026</b>, nueve meses antes y sin mención a la herramienta; y la pieza sobre la brecha en la nube de "
  "la Comisión es <b>del 2 de abril de 2026</b> y trata de <b>otro incidente distinto</b>, de cadena de suministro, "
  "con otro grupo atribuido. <b>No fusionar las cronologías.</b>"),
 ("«La clínica polaca cotizada tuvo una brecha de diecinueve millones de personas.»",
  "<b>Mezcla de tres casos polacos distintos, y conviene separarlos cada vez que salgan.</b> Los <b>19 millones de "
  "personas y unas 12.000 organizaciones sanitarias</b> son la cifra de las autoridades polacas sobre <b>un "
  "proveedor de software médico</b>. Los <b>5 millones de pacientes y 8 millones de fotos privadas</b> son una "
  "reclamación de atacante sobre <b>otro</b> proveedor, que el propio medio que la difundió declaró <b>no haber "
  "podido verificar</b>. Y la clínica cotizada estima <b>más de 20.000 pacientes</b>, en torno al 3 por ciento de "
  "su base, por decisión de su consejo de administración, en un caso de <b>septiembre de 2026</b>. Tres cifras, "
  "tres entidades, y no se suman."),
 ("«El operador aeroportuario británico con 8,7 millones de clientes es un incidente de esta semana, y es parte del "
  "racimo aeronáutico del proveedor de reservas.»",
  "<b>Falso por dos motivos distintos.</b> Es real y la cifra es de la entidad, pero se divulgó el <b>27 de agosto "
  "de 2026</b>, tres meses fuera de la ventana, y es de <b>Reino Unido</b>, fuera del perímetro de este boletín. Y "
  "sobre todo: <b>es otro incidente, de otra entidad y por otra causa</b>, y no tiene nada que ver con el racimo de "
  "aerolíneas del proveedor de reservas de octubre y noviembre. Es el mismo error que la aerolínea de noviembre de "
  "2025 que cayó la semana pasada."),
 ("«Un grupo de extorsión ha sacado datos del negocio de oncología de un gran fabricante de equipos médicos», y "
  "«se ofrecen accesos a los sistemas de un gran banco español».",
  "<b>Ninguna de las dos sostiene, y por motivos distintos.</b> La primera es una entrada en un sitio de fuga del "
  "<b>24 de noviembre</b>, <b>sin tamaño de datos, sin recuento de ficheros y sin descripción</b> de lo sustraído, y "
  "la empresa no había comentado; hay <b>precedente directo de sobreatribución</b> con el mismo fabricante, porque "
  "en 2023 datos atribuidos a una de sus marcas resultaron ser de <b>un solo emplazamiento de cliente</b>, y el "
  "grupo publicó <b>unas veinticinco víctimas el mismo día</b> y lleva más de cien reclamaciones en un mes. La "
  "segunda <b>no es un incidente</b>: es una <b>oferta de venta de accesos</b> en un foro, del 25 de noviembre, sin "
  "confirmación de nadie, y la venta de accesos no acredita intrusión. Añádase el contexto que explica por qué este "
  "registro exige etiqueta: un agregador contó <b>82 organizaciones listadas en sitios de fuga en veinticuatro "
  "horas</b> y 1.133 entradas en lo que iba de noviembre."),
 ("«Un agregador de ataques recoge los incidentes de 2026», y «hay una declaración de culpabilidad nueva en el caso "
  "de la planta cárnica».",
  "<b>Dos ceros falsos, que son peores que un bulo.</b> El agregador aparece en primera posición en varias "
  "búsquedas de incidentes de noviembre de 2026 y su propio título y encabezado dicen <b>2025</b>: su entrada más "
  "reciente es del <b>11 de agosto de 2025</b> y la más antigua del 8 de enero de 2025. No miente en el documento, "
  "<b>miente en el posicionamiento</b>, y quien no abra la página escribirá que no pasó nada. <b>Queda vetado como "
  "fuente de ventana.</b> Y la pieza de la declaración de culpabilidad <b>no lleva fecha de publicación</b>, dice "
  "solo «this week», y además <b>es un caso distinto</b>: otro distrito judicial, un técnico químico, una "
  "procesadora de aves y ninguna cifra de producto perdido. No es el caso de la planta cárnica que este registro "
  "sigue."),
]

SILENCIO = [
 ("BOE", "Revisados íntegramente por la interfaz de datos abiertos, con recorrido recursivo del árbol y validando "
  "cada fecha contra el metadato de publicación del propio sumario, los sumarios del 23 al 29 de noviembre: "
  "<b>1.589 asuntos</b> repartidos en 328 el lunes 23, 204 el 24, 217 el 25, 285 el 26, 227 el 27 y 328 el sábado "
  "28. El <b>29 de noviembre no hubo edición</b>, domingo, y su inexistencia está confirmada con dos controles: el "
  "cuerpo del error dice literalmente «La información solicitada no existe», mientras una ruta malformada devuelve "
  "un código distinto y la fecha de hoy devuelve edición con normalidad. <b>Barrido sobre el texto íntegro de los "
  "244 asuntos de las secciones I y III</b>, las dos normativas, con una media de casi 37.000 caracteres por "
  "documento. Resultado: <b>cero en Instrucciones Técnicas de Seguridad, cero en NIS2, cero en entidades críticas, "
  "cero en DORA, cero en resiliencia operativa digital, cero en seguridad de las redes, cero en el Centro "
  "Criptológico Nacional y cero en INCIBE.</b> «Ciberseguridad» aparece en diez documentos y <b>los diez son "
  "incidentales</b>, revisados uno a uno: cinco planes de estudios universitarios, dos estatutos de organismos que "
  "la citan como función de una unidad o como sector estratégico, una subvención a eventos juveniles, un real "
  "decreto que crea una consejería comercial en el exterior, y la orden de tecnologías cuánticas, que es asunto "
  "propio de esta edición. <b>Cero extendido además a los títulos de los 1.589</b>: aparecen cuatro asuntos y los "
  "cuatro son anuncios de contratación. Y las trampas de método, medidas con números sobre este mismo corpus: la "
  "raíz «dora» sin límite de palabra da <b>168 documentos</b> frente a <b>cero</b> con él, siendo las culpables "
  "trabajadoras, reguladora, colaboradora e incumplidora; la raíz «nis» da <b>229 documentos</b> frente a cero, por "
  "ministerio y administración; y los cuatro documentos con más apariciones de «ciber» de toda la semana, con 91, "
  "89, 87 y 46, son resoluciones de un <b>consorcio de investigación biomédica</b> cuyas siglas coinciden. Un "
  "barrido que ordene por frecuencia pone biomedicina en cabeza de un briefing de ciberseguridad."),
 ("Transposición y Cortes", "<b>Cero reales decretos-leyes de ciberseguridad, y el dato que estrecha el pronóstico "
  "es que no es falta de instrumento.</b> Desde la disolución del 6 de octubre se han aprobado <b>nueve reales "
  "decretos-leyes</b>, del 37/2026 al 45/2026, en los Consejos del 17 y el 20 de noviembre y en el del martes 24, "
  "que es el <b>único de la ventana</b> y en el que se aprobaron cuatro, del 42/2026 al 45/2026. Y el <b>26 de "
  "noviembre</b> la Diputación Permanente <b>convalidó cinco</b> de una sentada, del 37/2026 al 41/2026, al amparo "
  "del artículo 86.2 de la Constitución. <b>Ninguno de los nueve es de ciberseguridad y ninguno transpone NIS2, "
  "entidades críticas ni DORA</b>, verificado sobre texto íntegro. <b>Precisión que la edición pasada habría dado "
  "mal:</b> decir «ninguno es de transposición» sería falso, porque <b>dos de los cuatro de esta semana sí "
  "transponen</b> otras directivas, una de crédito al consumo y compradores de créditos y otra de conciliación. Lo "
  "correcto es «ninguno transpone NIS2, entidades críticas ni DORA». <b>Cero proyectos de ley vivos</b>, "
  "reconfirmado con los títulos literales en la relación de iniciativas <b>caducadas</b> del boletín de la Cámara "
  "del 4 de noviembre: el <b>121/000088</b> de entidades críticas, el <b>121/000096</b> de gobernanza de la IA y el "
  "<b>121/000105</b> de digitalización del sector financiero. Calendario: elecciones el <b>29 de noviembre</b>, "
  "sesiones constitutivas el <b>23 de diciembre a las diez horas</b>, y el artículo 21.5.b) de la Ley 50/1997 "
  "prohíbe al Gobierno en funciones «presentar proyectos de ley». <b>Dos trampas nuevas del barrido del BOE, y las "
  "dos graves.</b> Una: el boletín de disolución <b>no es una lista de caducadas, son tres relaciones</b>, y la "
  "tercera es de iniciativas que <b>se trasladan a la Cámara siguiente</b>, o sea que sobreviven; encontrar un "
  "expediente ahí <b>no prueba que haya caducado</b>, y se ha verificado expresamente que los tres están en la "
  "relación de caducadas. Dos: <b>fechar un Consejo de Ministros por la fecha del real decreto crea Consejos "
  "fantasma</b>; esta semana hay normas «de 25» y «de 26 de noviembre», y <b>48 de ellas dicen literalmente «previa "
  "deliberación del Consejo de Ministros en su reunión del día 24»</b>. El campo bueno es esa fórmula, no la fecha "
  "de la disposición."),
 ("CCN, INCIBE y ENS", "<b>Dos publicaciones del Centro Criptológico Nacional en la ventana y ninguna es un aviso "
  "de seguridad:</b> la actualización de las guías de nube y de soluciones en modo local el <b>23 de noviembre</b>, "
  "que es asunto propio de esta edición, y la inauguración de sus jornadas anuales el <b>26</b>, con el lema «IA "
  "ofensiva y amenaza cuántica: hacia una nueva ciberseguridad», más de 8.500 solicitudes de inscripción y 141 "
  "patrocinadores. <b>Cero avisos de la serie AV en la ventana:</b> los dos últimos siguen siendo el del 18 y el "
  "del 12 de noviembre, y el control de completitud es por identificador correlativo, porque los artículos de "
  "actualidad del CCN llevan numeración seguida y <b>no existe ninguno posterior al del 26 de noviembre</b>. Fuera "
  "de ventana, para que no se cuele como novedad: la <b>hoja de ruta postcuántica es del 19 de noviembre</b> y la "
  "ampliación del perfil de cumplimiento a entornos convergentes de tecnología de la información y de operación es "
  "del <b>20</b>; las dos salieron en la edición pasada. <b>Instrucciones Técnicas de Seguridad: cero nuevas o "
  "revisadas</b>, y esta vez la verificación hay que rebajarla a <b>una sola vía</b>, el BOE, que es además la "
  "fuerte, porque una instrucción se aprueba por resolución publicada: las <b>cuatro</b> existentes son de 2016 y "
  "2018, con sus resoluciones leídas, y las cuatro <b>siguen vigentes</b> pese a haberse aprobado bajo el real "
  "decreto anterior. El portal de normativa del ENS <b>no es legible</b> esta semana, su listado se monta en el "
  "navegador: <b>no reconfirmado en fuente primaria esta semana</b>. Registro de certificaciones: <b>3.422</b> en el "
  "registro de gobernanza, con 74 de categoría básica, 1.888 media, 1.054 alta y 406 por perfil específico, "
  "<b>leídos hoy</b>, frente a 3.415 hace una semana. Es asunto propio de esta edición porque <b>refuta la "
  "hipótesis</b> que este boletín traía sobre el contador de portada. <b>Y el INCIBE:</b> veinte avisos técnicos en "
  "la ventana, cuatro de ellos de divulgación coordinada propia sobre producto español, y <b>cero comunicaciones "
  "normativas o institucionales</b>. Sus dos lagunas, declaradas: <b>no se ha podido alcanzar la sección de avisos "
  "industriales</b>, lo que importa justo esta semana, ni <b>la bitácora de ciberseguridad</b>, cuya ruta fichada "
  "en este boletín <b>ya no es válida</b> y devuelve una respuesta correcta sirviendo la página de error."),
 ("Supervisores financieros", "<b>Semana de silencio casi total, y el silencio del supervisor bancario es real y "
  "está probado por tres vías.</b> Los tres canales del Mecanismo Único de Supervisión dan <b>cero elementos en la "
  "ventana</b>, con su publicación más reciente del 19 y del 20 de noviembre. <b>Prueba de control, porque un cero "
  "de canal no vale sin ella:</b> el canal general del Banco Central Europeo sí trae <b>nueve elementos dentro de "
  "la ventana</b>, los días 23, 24, 25, 26, 27 y 28, de modo que la infraestructura estaba viva y al día; y una "
  "segunda vía independiente, la página espejo del Mecanismo en el Banco de España, corrobora el silencio con su "
  "elemento más reciente del 19. Los nueve elementos del Banco Central se han abierto uno a uno y <b>ninguno tiene "
  "contenido de tecnologías de la información</b>; el único hallazgo de la ventana es el <b>acta del Consejo de "
  "Gobierno del 27</b>, que es asunto propio de esta edición. <b>Autoridad de valores: cero</b>, con su elemento más "
  "reciente del 18 de noviembre, y hubo que abrir sus diez elementos uno a uno porque su canal sirve la fecha "
  "<b>vacía</b>; prueba de control superada, porque las diez fechas salen en orden estrictamente descendente. "
  "<b>Autoridad de seguros: un elemento</b>, un discurso de su presidenta <b>publicado el 23</b> y pronunciado el "
  "19, con contenido ciber real y una frase que vale para un comité: «Imagine a cyberattack not on one company, but "
  "on a hundred of companies simultaneously. This is the kind of systemic risk AI could enable. Our current "
  "insurance models, built for isolated shocks, may not be ready for correlated, large-scale losses». <b>Autoridad "
  "bancaria: tres elementos y ninguno de tecnologías de la información.</b> <b>Junta Europea de Riesgo Sistémico: "
  "cero</b>, y de hecho cero en todo noviembre. <b>Banco de España: tres notas y ninguna de tecnologías de la "
  "información</b>, con las 24 coincidencias de la cadena «dora» en su sitio resultando todas falsas por "
  "«subgobernadora». <b>Dirección General de Seguros: tres elementos, ninguno de tecnologías de la información</b>, "
  "y aquí el falso positivo de «dora» <b>no es «distribuidora» sino «aseguradoras»</b>, siete de ocho. <b>Pruebas "
  "de penetración basadas en amenazas: cero movimiento</b>, verificado por cuatro vías, y la guía de implantación "
  "del supervisor de valores español sigue con fecha de modificación de <b>julio de 2023</b>. <b>Y el barrido de la "
  "Comisión Nacional del Mercado de Valores, con su laguna declarada:</b> en el pase de investigación se barrieron "
  "<b>103 comunicaciones</b>, 94 de otra información relevante y 9 de información privilegiada, con <b>cero</b> de "
  "ciberseguridad, cero de Amadeus y una sola aparición de una aerolínea española que era una recompra de acciones; "
  "en el pase de verificación <b>solo se pudo cargar la primera de diez páginas</b>, que cubre el 27 y el 28. Por "
  "tanto el cero se sostiene por el primer pase y <b>no está reconfirmado para los días 23 a 26 y 29</b>, que es "
  "justo donde estaría una comunicación de la entidad financiera española afectada esta semana. <b>Es la laguna más "
  "molesta de la edición y queda como pendiente número uno.</b>"),
 ("Fuentes que no se han podido alcanzar", "Se declaran una a una, porque ninguna equivale a «no hay nada». <b>El "
  "portal oficial de resultados electorales</b>, que deniega el acceso en todas sus rutas, incluido el fichero de "
  "datos, probado con tres captadores: por eso <b>esta edición no publica el reparto de escaños</b>. El "
  "<b>censo europeo de organismos notificados</b>, que exige una clave incrustada en el frontal de la propia "
  "aplicación de la Comisión y cuyo uso está bloqueado por la política de este entorno: <b>no se ha eludido ni se "
  "eludirá por iniciativa propia</b>, de modo que el cero de organismos notificados del Reglamento de "
  "Ciberresiliencia se sostiene por el tiempo futuro de la página de política y no por el censo. El <b>portal del "
  "Esquema Nacional de Seguridad</b> y el <b>portal del CCN-CERT</b>, los dos con reto antirrobot, el segundo por "
  "cuarta edición consecutiva. El <b>buscador de iniciativas del Congreso</b>, que deniega el acceso automatizado y "
  "cuya vista de detalle se monta en el navegador, suplido con el boletín de la Cámara. El <b>índice del Diario "
  "Oficial día a día</b>, que devuelve respuesta de aceptación con cuerpo de cero bytes en las siete fechas de la "
  "ventana, de modo que el cero de citas de normas armonizadas del Reglamento de Ciberresiliencia se sostiene por "
  "convergencia de tres canales y no por consulta directa al índice. El <b>portal europeo de legislación</b>, con el "
  "mismo patrón. La sección de <b>avisos industriales del INCIBE-CERT</b> y su <b>bitácora</b>, cuya ruta fichada ya "
  "no vale. Las fichas individuales de <b>Citrix</b>, de <b>Danfoss</b>, de un fabricante de gestión de correo y de "
  "un fabricante de encaminadores, todas sirviendo cáscara de navegador con respuesta correcta. La lista de notas de "
  "seguridad de <b>SAP</b>, tras autenticación. El <b>programa de trabajo del comité europeo de normalización de "
  "IA</b>, con error de servidor en cuatro rutas y segunda semana consecutiva. El <b>equipo de respuesta "
  "neerlandés</b> y el <b>aviso belga</b> sobre los controladores de refrigeración. Los canales de las autoridades "
  "de protección de datos <b>polaca, alemana federal, neerlandesa y británica</b>, y el de la autoridad <b>vasca</b>, "
  "cuya negociación cifrada se corta. Y la laguna estructural de siempre: <b>las resoluciones de la autoridad "
  "española de protección de datos no se pueden acotar a una ventana semanal</b>, cien entradas y cero con fecha de "
  "publicación en ninguna, <b>quinta semana declarándolo</b>."),
 ("Trampas de método de la semana", "Doce, y seis son nuevas. <b>Las dos que más cerca han estado de cambiar una "
  "fecha de portada.</b> Una: el campo de fecha del expediente parlamentario sueco <b>es la fecha de la licencia de "
  "imprenta</b>, no la de la decisión, y anclarse en él habría fechado la aprobación de la ley de entidades críticas "
  "una semana antes y <b>fuera de la ventana</b>. Dos: en el repositorio europeo, los identificadores de corrección "
  "de errores llevan paréntesis y <b>hay que codificarlos en porcentaje o el error de recurso no encontrado "
  "miente</b>, lo que habría hecho desaparecer el único acto de ciberseguridad del Diario Oficial de la semana. "
  "<b>La más grave para un barrido parlamentario:</b> el boletín de disolución del Congreso contiene <b>tres "
  "relaciones</b> y una es de iniciativas que <b>sobreviven</b>, de modo que localizar un expediente ahí no "
  "acredita caducidad. <b>La más barata de evitar y la más fácil de sufrir:</b> una decisión por aclamación <b>no "
  "deja rastro de votación nominal</b>, y buscar el recuento y no encontrarlo es un cero falso. <b>Dos de "
  "fechado:</b> fechar un Consejo de Ministros por la fecha del real decreto <b>crea Consejos fantasma</b>, porque "
  "48 normas de esta semana declaran deliberación del día 24; y el canal por ficha del catálogo de normas <b>exige "
  "seguir la redirección</b> o devuelve cero bytes en silencio, que es idéntico a un barrido limpio sin cambios. "
  "<b>Y seis reconfirmadas, por si alguien las había dado por resueltas:</b> la dirección por número de norma en el "
  "espejo del catálogo de normas <b>sigue devolviendo normas equivocadas</b> cuando lleva sufijo de página, aunque "
  "<b>sin sufijo sí resuelve</b>, que es la ganancia de la semana; las fichas nacionales del comité europeo de "
  "protección de datos <b>llevan fecha de decisión distinta de la del listado</b>, y van <b>ocho de ocho</b>; el "
  "dominio del equipo de respuesta francés <b>redirige</b> y sin seguirlo da 162 bytes; los sobrenombres de prensa "
  "de un fabricante industrial <b>no coinciden con el registro del catálogo</b>, de modo que hay que cruzar por "
  "identificador y nunca por sobrenombre; <b>una respuesta correcta puede ser una página de error</b>, y el tamaño "
  "exacto de la del INCIBE es su huella; y el límite de palabra sigue siendo obligatorio en «dora» y en «nis», con "
  "el aviso nuevo de que en el sector seguros el falso positivo es <b>«aseguradoras»</b> y en el banco central es "
  "<b>«subgobernadora»</b>."),
]

counts = {k: 0 for k in SEC}
for it in ITEMS: counts[it[0]] = counts.get(it[0], 0) + 1
