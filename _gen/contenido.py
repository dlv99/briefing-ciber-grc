# -*- coding: utf-8 -*-
"""Contenido de la edición. Se reescribe entero cada lunes.
Reglas: nada de guiones largos ni medios, cifras calculadas, % directo.

FORMATO DESDE LA EDICIÓN 016 (decisión de David del 03/12/2026): en
«¿Qué ha cambiado?», «¿Por qué te importa?», las notas, los recuadros, la
entradilla y los textos del mapa, CADA FRASE EMPIEZA POR UN TÍTULO CORTO EN
NEGRITA de dos a seis palabras, seguido de dos puntos y del detalle.

FORMATO DESDE LA EDICIÓN 019 (decisión de David del 25/12/2026). Lo comprueba
`redaccion.py` y `web.py` ABORTA si no se cumple. El ejemplo entero está en
`modelo_asunto.py`. En corto:
  1. El título en negrita de cada frase es un SUSTANTIVO («Personas
     sancionadas:») o una PREGUNTA COMPLETA con sus dos signos («¿Desde cuándo
     se aplica?»). «Qué se publicó y cuándo:» ya no vale.
  2. Noveno campo con "viene", "hacer", "grafico" y "cli".
  3. Todo asunto PRIORITARIO lleva "viene". Los tres de la portada llevan
     además "hacer" y "grafico".
  4. Los antecedentes que se repiten salen de `contexto.py` con `ctx("clave")`.

ESTA EDICIÓN, 019. Periodo del 21 al 27 de diciembre de 2026, la semana de
Navidad. Lo normativo español sale a cero verificado y lo europeo NO: el 22 de
diciembre se publicó la primera modificación sustantiva de la directiva de
entidades críticas. Tres asuntos de portada, los tres con gráfico, y el del
fabricante de controladores de frío con la maqueta en 3D.
"""
from contador import (CER, NIS2, NIS2_OTROS, dias, tanto_alzado, eur,
                      millones, resumen)
from contexto import ctx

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

# Cifras que se cuentan, nunca se escriben a mano.
def mil(n):
    """Separador de miles a la española: 8800 pasa a 8.800."""
    return format(int(n), ",").replace(",", ".")


BOE_ASUNTOS = 306 + 308 + 290 + 288 + 84 + 187     # sumarios del 21 al 26 de diciembre
BOE_DIAS = 6                                        # el 27 fue domingo y no hubo edición
DOUE_ACTOS = 96 + 34 + 61                           # actos del 21, 22 y 23 de diciembre
DOUE_DIAS_CERO = 4                                  # del 24 al 27 no hubo Diario Oficial
NIS2_MEDIDAS, CER_MEDIDAS = 305, 227
CNMV_REGISTROS = 74 + 5
KEV_ALTAS = 6
KEV_DISCREPANCIAS = 4
INCIBE_AVISOS = 7
AEPD_2026, AEPD_2025 = 8800, 2765
AEPD_VECES = round(AEPD_2026 / AEPD_2025, 1)
CAREL_PARCHE_DIAS = (__import__("datetime").date(2026, 12, 21)
                     - __import__("datetime").date(2026, 4, 10)).days
DGT_DIAS = (__import__("datetime").date(2026, 12, 28)
            - __import__("datetime").date(2026, 12, 21)).days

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
NUM        = 19
FECHA_ISO  = "2026-12-28"
FECHA_TXT  = "28 de diciembre de 2026"
PERIODO    = "del 21 al 27 de diciembre de 2026"

ENTRADA = (f"<b>Navidad no ha salido vacía, y el que no cerró por fiestas fue el calendario europeo:</b> el 22 de "
           f"diciembre se publicó la <b>primera modificación sustantiva</b> de la directiva de entidades críticas "
           f"desde que existe. "
           f"<b>Lo que eso le añade a España:</b> un <b>segundo reloj, el 12 de abril de 2028</b>, encima de un "
           f"incumplimiento que ya está en Luxemburgo y que hoy cumple <b>{CER_DIAS} días</b>. "
           f"<b>El asunto que de verdad para trabajo esta semana es español y sigue abierto hoy:</b> la Dirección "
           f"General de Tráfico lleva <b>{DGT_DIAS} días</b> con todos sus servicios por internet suspendidos y con "
           f"<b>los plazos de sus procedimientos parados</b>. "
           f"<b>El hallazgo técnico es un cuarto equipo de frío con explotación declarada por su propio "
           f"fabricante:</b> credenciales previsibles de una cuenta de servicio, y el parche llevaba "
           f"<b>{CAREL_PARCHE_DIAS} días publicado</b>. "
           f"<b>La cifra que obliga a corregirnos:</b> la Agencia Española de Protección de Datos publicó el 21 de "
           f"diciembre que ha recibido <b>más de {mil(AEPD_2026)}</b> notificaciones de brecha en 2026, no las más de "
           f"7.500 que imprimió esta casa hace siete días. "
           f"<b>Y lo español normativo sale a cero, verificado:</b> {mil(BOE_ASUNTOS)} asuntos de boletín oficial en "
           f"{BOE_DIAS} días y ni una disposición de ciberseguridad.")

CLAVE_1 = (f"<b>La directiva de entidades críticas se ha modificado por primera vez, y España ni siquiera ha "
           f"empezado a transponer la original.</b> "
           f"<b>Acto publicado:</b> la <b>Directiva (UE) 2026/2824</b>, de <b>16 de diciembre de 2026</b>, "
           f"publicada en el Diario Oficial el <b>22 de diciembre</b>. "
           f"<b>Categoría nueva:</b> crea en la directiva de entidades críticas la figura de <b>pequeña empresa de "
           f"mediana capitalización</b>, la que no es pyme, emplea a menos de <b>1.000 personas</b> y factura "
           f"hasta <b>200 millones de euros</b> o tiene un balance de hasta <b>172 millones</b>. "
           f"<b>Obligación que cambia:</b> la letra h) del artículo 4.2 pasa a exigir que la estrategia nacional "
           f"describa las medidas ya adoptadas para facilitar el cumplimiento del capítulo III <b>también</b> a "
           f"esas empresas, y no solo a las pymes. "
           f"<b>Dos relojes nuevos:</b> entra en vigor el <b>11 de enero de 2027</b> y hay que transponerla a más "
           f"tardar el <b>12 de abril de 2028</b>, con aplicación desde el <b>13 de abril de 2028</b>. "
           f"<b>España en el texto:</b> no aparece ni una vez, y tampoco ninguna entidad española, comprobado "
           f"sobre el texto íntegro en español. "
           f"<b>La lectura incómoda:</b> España acumula hoy <b>{CER_EUR} euros</b> pedidos por no transponer la "
           f"directiva base y ya tiene encima la fecha de la modificación.")

CLAVE_2 = ("<b>Corrección a la edición 018, y es de precisión sobre personas sancionadas, que es donde menos se "
           "puede fallar.</b> "
           "<b>Lo publicado:</b> que la Unión sancionó a la unidad <b>Shahid Kaveh</b> y a «tres personas que la "
           "dirigen». "
           "<b>Texto del anexo:</b> que <b>dos la dirigen</b>, Mahdi Lashgarian y Reza Salarvand, y que el "
           "tercero, <b>Hamid Reza Lashgarian</b>, no la dirige: <b>la supervisa</b> como jefe del mando "
           "ciberelectrónico de la Guardia Revolucionaria iraní, que es el órgano del que la unidad depende. "
           "<b>Importancia del matiz:</b> dirigir una unidad y mandar el órgano del que esa unidad cuelga son "
           "dos cosas distintas, y en un acto sancionador la descripción del cargo es parte del motivo de la "
           "inclusión. "
           "<b>Lo que no cambia:</b> los cuatro designados, las cuatro congelaciones de fondos, los tres vetos de "
           "entrada y las fechas de los dos actos del <b>14 de diciembre de 2026</b> son correctos tal como se "
           "publicaron. "
           "<b>Y una segunda corrección, de la misma edición y más gruesa:</b> escribimos que ninguna norma "
           "armonizada del Reglamento de IA había llegado al Diario Oficial. "
           "<b>Sí había llegado, y desde octubre:</b> la <b>EN 18286:2026</b>, citada por la Decisión de Ejecución "
           "(UE) 2026/2274, de 12 de octubre de 2026, publicada el <b>14 de octubre</b>. "
           "<b>Desarrollo:</b> en la sección de normas de esta misma edición, con lo que la presunción de "
           "conformidad significa de verdad.")

# ══════════ PLAZOS ══════════
# (fecha, vivo, qué vence, a quién alcanza, perfiles de cliente)
# «Vivo» es sesenta días o menos desde la fecha de la edición. El texto acaba en
# la agenda del lector, así que lleva la fecha escrita y nunca «mañana».
PLAZOS = [
    ('28 dic 2026', True, 'Vence el plazo de <b>cinco días</b> desde la sesión constitutiva para que los diputados de la XVI Legislatura <b>constituyan grupo parlamentario</b> en el Congreso', 'Quien espere cualquier iniciativa legislativa española. <b>Sin grupos constituidos no hay Junta de Portavoces, no se fija orden del día del Pleno y no se pueden presentar enmiendas</b>', 'todos', 'ES', 'Para que España tenga leyes de NIS2 y de entidades críticas, el Congreso tiene que ponerse en marcha, y los grupos parlamentarios son el primer paso. Sin ellos no se tramita ninguna ley. A ti no te obliga a nada: sirve para calcular cuándo puede llegar la norma.'),
    ('30 dic 2026', True, 'Vence el plazo del catálogo estadounidense de vulnerabilidades explotadas para <b>CVE-2024-25608</b> en Liferay Portal y DXP, <b>CVE-2024-3157</b> en Chromium, <b>CVE-2025-4123</b> en Grafana y <b>CVE-2025-54249</b> en Adobe Experience Manager', 'Quien tenga portal corporativo, cuadros de mando de observabilidad o gestor de contenidos de ese fabricante. <b>Las cuatro se dieron de alta el 16 de diciembre</b>', ['tic', 'adm', 'fin'], 'US', 'La agencia de ciberseguridad de Estados Unidos mantiene una lista de fallos que ya se usan en ataques reales y da a sus organismos una fecha para corregirlos. A una empresa española no la obliga, pero le dice qué arreglar primero.'),
    ('1 ene 2027', True, 'Vence el plazo del catálogo de explotadas para <b>CVE-2026-152070</b> y <b>CVE-2026-152079</b> en <b>Acronis Backup</b>', 'Quien tenga ese producto de copias de seguridad. <b>Es la herramienta con la que se recupera un incidente</b>, de modo que comprometerla quita la red de seguridad', 'todos', 'US', 'Misma lista estadounidense de fallos ya usados en ataques. Importa más de lo normal porque afecta a las copias de seguridad, lo que te salva si cifran tus sistemas.'),
    ('1 ene 2027', True, 'Entra en vigor la <b>ley sueca de entidades críticas</b>, notificada a la Comisión el 9 de diciembre de 2026 con seis medidas', 'Clientes con filial o actividad en Suecia. <b>Su diseño mete automáticamente en NIS2, y en la categoría esencial, a quien sea designado entidad crítica</b>, cosa que el perímetro español no hace', 'todos', 'SE', 'Suecia ya tiene la ley que España tiene pendiente para proteger servicios esenciales como la energía, el agua o el transporte. Solo te afecta si operas allí.'),
    ('11 ene 2027', True, 'Entra en vigor la <b>Directiva (UE) 2026/2824</b>, que modifica la directiva de entidades críticas y crea la categoría de <b>pequeña empresa de mediana capitalización</b>', 'Empresas designables como entidad crítica que no sean pyme pero tengan menos de 1.000 personas. <b>La transposición no vence hasta el 12 de abril de 2028</b>, así que lo de enero es la vigencia del acto, no la obligación nacional', ['ene', 'adm', 'fin'], 'EU', 'Europa retoca las reglas de las entidades críticas para tener en cuenta a empresas medianas que ya no son pymes. Empieza a existir como norma europea, pero cada país tiene hasta 2028 para aplicarla.'),
    ('12 ene 2027', True, 'Entra en vigor el <b>Real Decreto 1111/2026</b>, de seguridad general de los productos, que organiza la vigilancia del mercado en España y deroga el Real Decreto 1801/2003', 'Fabricantes, importadores y distribuidores de producto. <b>Es la maquinaria de inspección que acabará aplicando el Reglamento de Ciberresiliencia</b>, aunque el real decreto no nombre la ciberseguridad', ['ene', 'tic'], 'ES', 'España actualiza cómo se vigila que los productos a la venta sean seguros. Esa misma maquinaria de inspección servirá más adelante para los requisitos de ciberseguridad de los productos conectados.'),
    ('13 ene 2027', True, 'Primer <b>día de parches de SAP</b> de 2027, tras el del 8 de diciembre', 'Clientes con sistemas de ese fabricante. <b>Entre medias hay cinco semanas sin boletín ordinario</b>, que es la ventana más larga del año', ['ene', 'fin', 'tic'], '', 'SAP, el programa con el que muchas empresas llevan su contabilidad y sus compras, publica sus arreglos de seguridad un día fijo al mes. Ese día toca revisar y actualizar.'),
    ('15 ene 2027', True, 'Vence el plazo para que los cuatro designados el 14 de diciembre pidan al <b>Consejo</b> que reconsidere su inclusión en la lista de sanciones por ciberataques', 'Nadie en concreto por obligación propia. <b>Se publica porque una retirada cambiaría las listas de cribado</b> que las entidades obligadas tienen que mantener al día', ['fin'], 'EU', 'La Unión sancionó a una unidad iraní y a tres personas por ciberataques. Tienen derecho a pedir que se revise. Si alguno saliera de la lista, los bancos tendrían que actualizar sus controles.'),
    ('21 ene 2027', True, 'Cierra la <b>consulta pública de la agencia europea de ciberseguridad</b> sobre su documento técnico de defensa frente a amenazas potenciadas con inteligencia artificial', 'Quien quiera influir en el criterio técnico europeo. <b>Es la única consulta viva de esa agencia</b> a día de hoy', 'todos', 'EU', 'La agencia europea de ciberseguridad pide opiniones sobre cómo defenderse de ataques hechos con inteligencia artificial. Participar es voluntario.'),
    ('21 ene 2027', True, 'Vence el plazo de <b>treinta días</b> para convalidar los <b>Reales Decretos-leyes 47, 48 y 49/2026</b>, publicados el 22 de diciembre y pendientes de la Cámara nueva', 'Nadie por ciberseguridad, porque <b>ninguno de los tres lo es</b>. Se publica para dejar constancia de que el vehículo normativo rápido siguió existiendo y no se usó para transponer', 'todos', 'ES', 'El Gobierno puede aprobar leyes urgentes que el Congreso confirma o tumba en 30 días. Ninguna de estas tres trata de ciberseguridad. Se recogen porque esa vía rápida podría haberse usado para NIS2 y no se usó.'),
    ('8 mar 2027', False, 'Fecha indicativa de pleno del Parlamento Europeo para el expediente <b>2026/0012(COD)</b>, la directiva que modifica NIS2 por simplificación y para alinearla con el Reglamento de Ciberseguridad 2', 'Quien esté montando su cumplimiento de NIS2 sobre el texto de 2022. <b>La propuesta es la COM(2026) 13, de 14 de enero de 2026</b>, y sigue en espera de decisión de comisión', 'todos', 'EU', 'Europa quiere simplificar NIS2 cuando España aún no la ha aplicado. Si preparas tu cumplimiento, conviene saber que el texto puede cambiar.'),
    ('18 may 2027', False, 'Vencen las medidas del <b>régimen europeo de sanciones por ciberataques</b> si el Consejo no las prorroga', 'Entidades obligadas a cribar sanciones. <b>El Consejo las viene prorrogando cada mayo</b>, así que lo probable es la prórroga y no la caída', ['fin'], 'EU', 'La lista europea de sancionados por ciberataques caduca cada año si no se renueva. Lo habitual es que se renueve.'),
    ('11 dic 2027', False, 'Aplicación general del <b>Reglamento (UE) 2024/2847</b> de Ciberresiliencia, con el <b>artículo 69.3</b> alcanzando también a los productos comercializados antes de esa fecha', 'Quien fabrique, importe o distribuya producto con elementos digitales. <b>A 28 de diciembre no consta ni un organismo notificado</b> en los veintisiete, y el hito de medios del artículo 35.2 venció el 11 de diciembre de 2026', ['ene', 'tic'], 'EU', 'Desde ese día, cualquier producto con software o conexión que se venda en la Unión tiene que cumplir requisitos de ciberseguridad, desde una cámara hasta un programa.'),
    ('12 abr 2028', False, 'Vence la transposición de la <b>Directiva (UE) 2026/2824</b>, con aplicación desde el <b>13 de abril de 2028</b>', 'Estados miembros, y por arrastre las empresas designadas entidad crítica. <b>España todavía no ha transpuesto la directiva base de 2022</b>, de modo que acumula dos plazos a la vez', ['ene', 'adm', 'fin'], 'EU', 'Fecha límite para que cada país pase a su ley los cambios sobre entidades críticas. España llega con la norma anterior todavía sin aplicar.'),
]

# ══════════ TITULARES DE LAS TARJETAS DE PORTADA ══════════
TITS = {
 "es":  "La Dirección General de Tráfico encadena siete días con los servicios por internet suspendidos y los "
        "plazos de sus procedimientos parados, las Cortes se constituyen el 23 de diciembre sin desbloquear la "
        "transposición, y la Agencia de Protección de Datos cifra en más de 8.800 las notificaciones de brecha "
        "de 2026",
 "eu":  "La Unión modifica por primera vez la directiva de entidades críticas y le pone a España un segundo "
        "reloj para 2028, el Consejo autoriza a negociar el protocolo del convenio de la ONU contra la "
        "ciberdelincuencia, y el Comité de las Regiones pide ser consultado antes de que se active el régimen de "
        "proveedores de alto riesgo",
 "fin": "La Sala de Recurso de las autoridades europeas de supervisión confirma que un centro de datos es "
        "proveedor de servicios TIC a efectos de DORA, el Banco Central Europeo cuenta que los ciberincidentes "
        "que le notifican los bancos se han duplicado en 2026, y una procesadora de pagos italiana reconoce el "
        "robo de datos de tarjeta de unas 42.000 transacciones",
 "std": "La primera norma armonizada del Reglamento de IA lleva en el Diario Oficial desde octubre y este "
        "boletín dijo lo contrario hace siete días, y el subcomité de seguridad de la información cierra en "
        "Navidad cuatro consultas, entre ellas la de verificación de edad",
 "ai":  "El Supervisor Europeo de Protección de Datos publica el informe de salida del primer espacio controlado "
        "de pruebas de IA y entrega plantillas reutilizables, mientras la agencia española de supervisión de la "
        "IA financia capacidad de evaluación y sigue sin poder imponer una sola multa",
 "thr": "Un cuarto fabricante de controladores de frío declara por escrito que su vulnerabilidad se ha "
        "explotado y el parche llevaba 254 días publicado, el fabricante de un gestor de impresión adelanta el "
        "parche por ataques generados con inteligencia artificial, y el catálogo de explotadas discrepa de cuatro "
        "fabricantes",
}

# (seccion, marcas, prioritario, titular, que_cambia, por_que, que_leer, aviso)
# y, opcional, un noveno campo: {"viene":..., "hacer":..., "grafico":..., "cli":...}
ITEMS = []

# ─────────────────────────────── 01. ESPAÑA ───────────────────────────────
ITEMS += [

# ── PORTADA 1 ──────────────────────────────────────────────────────────────
("es", "Administración pública · Incidente abierto · España", True,
 f"La <b>Dirección General de Tráfico</b> encadena <b>{DGT_DIAS} días</b> con todos sus servicios por internet "
 f"suspendidos y con <b>los plazos de sus procedimientos parados</b>, y a día de hoy no ha dado fecha de "
 f"recuperación",

 # ¿Qué ha cambiado?
 "<b>Anuncio propio:</b> el <b>21 de diciembre de 2026</b>, a las 16:43, la Dirección General de Tráfico "
 "comunicó por su perfil en una red social que un incidente de ciberseguridad había interrumpido sus servicios. "
 "<b>Alcance declarado:</b> en un segundo mensaje dijo que había suspendido <b>la totalidad de los servicios que "
 "presta por internet</b> a ciudadanos y empresas, no solo una parte. "
 "<b>Servicios caídos:</b> la aplicación miDGT no sincroniza, de modo que <b>no muestra el permiso de "
 "conducir digital ni la documentación del vehículo</b>, y la sede electrónica no responde. "
 "<b>Trámites parados:</b> matriculaciones, transferencias y bajas de vehículos, en pleno cierre fiscal del año "
 "y en plena operación especial de Navidad. "
 "<b>Consecuencia jurídica:</b> desde el <b>22 de diciembre</b> amplía los términos y plazos y <b>suspende el "
 "cómputo de los plazos</b> de sus procedimientos, hasta que el servicio se restablezca «de forma segura». "
 f"<b>Situación a hoy:</b> el <b>26 de diciembre</b> seguía sin funcionar y a <b>{FECHA_TXT}</b> no hay fecha de "
 f"recuperación publicada. "
 "<b>Efecto sobre terceros:</b> según el sindicato CSIF, tampoco podían conectarse <b>gestorías, autoescuelas, "
 "aseguradoras ni estaciones de inspección técnica</b>. "
 "<b>Silencio de canal:</b> su sala de prensa <b>no dice una palabra</b> del incidente y su última nota es del "
 "18 de diciembre, de modo que el único canal propio donde consta es esa red social.",

 # ¿Por qué te importa?
 "<b>Precedente de plazos:</b> es la primera vez en el año que un organismo del Estado <b>para el reloj de sus "
 "propios procedimientos</b> por un incidente de ciberseguridad, y eso cambia el cálculo de cualquier trámite en "
 "curso. "
 "<b>Riesgo de cómputo:</b> el levantamiento de la suspensión también se anunciará por sus canales, así que "
 "quien tenga un plazo abierto <b>tiene que vigilar el anuncio</b> para saber cuándo se reanuda. "
 "<b>Dependencia en cascada:</b> el corte no se queda en la Administración, porque la gestoría, la autoescuela y "
 "la estación de inspección <b>trabajan contra sus sistemas</b> y se han quedado sin servicio sin ser parte. "
 "<b>Hueco normativo visible:</b> España sigue sin ley de NIS2, de modo que a un organismo así <b>no le aplica "
 "hoy el régimen de notificación de esa directiva</b>, sino el Esquema Nacional de Seguridad y la normativa de "
 "protección de datos. "
 "<b>Lo que no se sabe:</b> la Dirección General de Tráfico <b>no ha declarado el vector</b>, no ha dicho qué "
 "sistemas se vieron afectados y no ha confirmado ni descartado que se hayan llevado datos. "
 "<b>Cautela expresa:</b> circula que los atacantes habrían entrado el 6 de diciembre, atribuido a fuentes sin "
 "nombre, y también un robo de datos por la vía de una aplicación de cuerpos policiales. "
 "<b>Ninguna de las dos la sostiene el organismo:</b> no son publicables como hecho y aquí no se publican.",

 # ¿Dónde leerlo?
 'El <a href="https://x.com/DGTes/status/2135038574185623824" @L>mensaje del 21 de diciembre</a>, que es el '
 'único canal propio donde consta, y su '
 '<a href="https://www.dgt.es/comunicacion/notas-de-prensa/" @L>sala de prensa</a>, muda desde el 18 de '
 'diciembre, que se comprueba abriéndola. La '
 '<a href="https://sede.dgt.gob.es/es/" @L>sede electrónica</a>, para verificar el estado del servicio. Y la '
 '<a href="#i-dgt-dic" @L>ficha del registro de incidentes</a> de esta misma edición, con las etiquetas de '
 'confirmación del hecho y de la causa.',

 # Nota
 "<b>Lectura de canal:</b> la sala de prensa y la portada se pintan con guion de navegador, de modo que un "
 "barrido simple devuelve código 200 y páginas sin una sola palabra del incidente. "
 "<b>Eso no es silencio, es falso cero:</b> el silencio se ha comprobado abriendo el listado real de notas de "
 "prensa con navegador, y ahí sí consta que la última es del 18 de diciembre. "
 "<b>Corrección a nuestra propia nota del 21 de diciembre:</b> la Dirección General de Tráfico quedó descartada "
 "aquel día porque solo constaba por una mención en condicional en una enumeración periodística. "
 "<b>Hoy entra con hecho y causa oficiales:</b> lo anuncia el propio organismo y con fecha y hora propias.",

 {"cli": "todos",
  "viene":
   "<b>Antecedente de diciembre:</b> el <b>18 de diciembre</b> este boletín anotó que la Dirección General de "
   "Tráfico aparecía en una enumeración de prensa en condicional, sin declaración propia, y por eso <b>no "
   "entró</b> en el registro. "
   "<b>Cambio de estado:</b> el <b>21 de diciembre</b> el organismo lo anuncia él mismo, lo que convierte un "
   "descarte por falta de fuente en un alta con hecho y causa oficiales. "
   "<b>Contexto de la Administración:</b> la Agencia Española de Protección de Datos declaró el mismo 21 de "
   "diciembre que una de las ocho medidas a revisar es <b>garantizar la capacidad de detección y respuesta "
   "durante las vacaciones</b>.",
  "hacer":
   "<b>Plazos abiertos:</b> revisa qué expedientes tienes con esa Dirección General y anota que el cómputo está "
   "suspendido desde el 22 de diciembre, porque el reinicio se anunciará por sus canales y no por notificación "
   "individual. "
   "<b>Dependencias de tercero:</b> pregunta a tu gestoría y a tu flota si sus trámites están parados, que es "
   "donde el corte llega a una empresa que no es parte del incidente. "
   "<b>Documentación del vehículo:</b> si tu flota usa la aplicación miDGT como documentación, lleva el permiso "
   "y la ficha técnica en papel mientras no sincronice. "
   "<b>Revisión de tu propio supuesto:</b> si dependes de un servicio público para facturar o matricular, mete "
   "ese corte en tu análisis de impacto, porque hoy no tiene fecha de vuelta. "
   "<b>Guardias de fiestas:</b> contrasta tu plan de detección y respuesta de estas dos semanas con las ocho "
   "medidas que la Agencia publicó el 21 de diciembre.",
  "grafico": {
   "titulo": "Siete días sin servicios, en seis láminas",
   "fuente": "Elaboración del boletín con los mensajes propios de la Dirección General de Tráfico y su sala de prensa.",
   "laminas": [
    {"tipo": "portada", "icono": "alerta",
     "antetitulo": "España · 21 de diciembre de 2026",
     "titulo": "La Administración para su propio reloj",
     "texto": "Un incidente de ciberseguridad deja sin servicios por internet a la Dirección General de "
              "Tráfico y suspende el cómputo de los plazos de sus procedimientos."},
    {"tipo": "cifras", "titulo": "El corte, en cuatro números", "cifras": [
       (str(DGT_DIAS), "días sin servicios por internet"),
       ("16:43", "hora del primer aviso, el 21 de diciembre"),
       ("0", "notas de prensa propias sobre el incidente"),
       ("18 dic", "fecha de la última nota de su sala de prensa")],
     "pie": "Las cuatro salen de sus propios canales, comprobados el 28 de diciembre de 2026."},
    {"tipo": "pasos", "titulo": "¿Qué dejó de funcionar?", "pasos": [
       ("movil", "La aplicación no sincroniza",
        "miDGT deja de mostrar el permiso de conducir digital y la documentación del vehículo."),
       ("pantalla", "La sede no responde",
        "La sede electrónica queda sin servicio y con ella los trámites por internet."),
       ("camion", "Trámites de vehículos parados",
        "Matriculaciones, transferencias y bajas, en pleno cierre fiscal del año."),
       ("reloj", "Plazos suspendidos",
        "Desde el 22 de diciembre se amplían los términos y se suspende el cómputo.")]},
    {"tipo": "fechas", "titulo": "De la primera hora a hoy", "fechas": [
       ("18 dic", "Última nota de prensa de la sala de prensa, ajena al incidente."),
       ("21 dic", "Primer aviso propio, a las 16:43, en una red social."),
       ("22 dic", "Amplía términos y plazos y suspende el cómputo de sus procedimientos."),
       ("26 dic", "Sigue sin funcionar."),
       ("28 dic", "Sin fecha de recuperación publicada.")]},
    {"tipo": "lista", "titulo": "¿Qué no se sabe todavía?", "puntos": [
       "El vector: el organismo no ha declarado cómo entraron.",
       "Qué sistemas se vieron afectados, que tampoco ha dicho.",
       "Si se han llevado datos: no lo confirma ni lo descarta.",
       "Cuándo vuelve el servicio y cuándo se reanudan los plazos."]},
    {"tipo": "cita", "titulo": "Lo que sí dice, con sus palabras",
     "texto": "Suspende el cómputo de los plazos de sus procedimientos hasta que el servicio se restablezca "
              "«de forma segura», y lo comunicará por todos sus canales.",
     "autor": "Dirección General de Tráfico, 22 de diciembre de 2026"},
   ]},
 }),
]

ITEMS += [

# ── Bloque fijo del contador ───────────────────────────────────────────────
("es", f"Seguimiento del incumplimiento · a {FECHA_TXT}", True,
 f"España cierra el año con <b>{CER_DIAS} días</b> de incumplimiento, <b>{DOS_EUR} euros</b> pedidos en sus "
 f"dos demandas europeas, la de NIS2 y la de entidades críticas",

 f"<b>Carácter del bloque:</b> va todas las semanas, se haya movido algo o no, porque la cifra sube sola y es el "
 f"mejor argumento disponible para explicar por qué un real decreto-ley es probable. "
 f"<b>Días acumulados:</b> <b>{CER_DIAS}</b> desde que venció, el 17 de octubre de 2024, el plazo de "
 f"transposición de las dos directivas. "
 f"<b>Importes a día de hoy:</b> <b>{CER_EUR} euros</b> en el <b>C-616/26</b> de entidades críticas y "
 f"<b>{NIS2_EUR} euros</b> en el <b>{NIS2_ASUNTO}</b> de NIS2, para un total de <b>{DOS_EUR} euros</b>. "
 f"<b>Delta de la semana:</b> <b>{DOS_SEMANA} euros</b> que ya no se recuperan transponiendo después, porque el "
 f"contador del tanto alzado <b>se detiene al transponer</b> y no al dictarse sentencia. "
 f"<b>Salvedad obligatoria:</b> es <b>lo pedido por la Comisión</b> y no un importe impuesto, porque solo el "
 f"Tribunal fija la cuantía final y puede reducirla. "
 f"<b>Novedad de la semana, y no es ciber:</b> el <b>21 de diciembre</b> se publicaron dos recursos nuevos "
 f"contra España, el <b>C-1135/26</b> sobre requisitos mínimos de fondos propios y pasivos admisibles y el "
 f"<b>C-1169/26</b> por no ejecutar una sentencia de 2022. "
 f"<b>Lo que esos dos demuestran:</b> los dos piden exactamente <b>{CER_DIARIO} euros diarios</b> y el mismo "
 f"mínimo de <b>{CER_MINIMO}</b>, de modo que esa cifra <b>no es una severidad reservada a la "
 f"ciberseguridad</b>: es el baremo estándar de la Comisión para España. "
 f"<b>Estado del C-616/26:</b> sin sentencia, sin conclusiones y sin auto, verificado barriendo los documentos "
 f"publicados del asunto. "
 f"<b>Medidas notificadas:</b> <b>{NIS2_MEDIDAS}</b> de NIS2 y <b>{CER_MEDIDAS}</b> de entidades críticas, con "
 f"<b>cero notificaciones nuevas</b> en la ventana y España ausente de las dos listas.",

 f"<b>Argumento de calendario, reforzado esta semana:</b> con las Cámaras constituidas el 23 de diciembre y un "
 f"Gobierno en funciones, <b>la vía ordinaria sigue cerrada</b> hasta que haya investidura. "
 f"<b>Horizonte por ley ordinaria:</b> no antes del <b>segundo semestre de 2027</b>, con 2028 como caso central, "
 f"porque después de la investidura quedan Plan Anual Normativo, dictamen del Consejo de Estado y las dos "
 f"Cámaras. "
 f"<b>Horizonte por real decreto-ley:</b> <b>primer semestre de 2027</b> si hay Gobierno en enero o febrero, y "
 f"es la única palanca rápida que existe. "
 f"<b>Señal presupuestaria nueva:</b> el Consejo de Ministros del 21 de diciembre aprobó la <b>prórroga de los "
 f"Presupuestos para 2027</b>, de modo que no hay línea de gasto nueva para dotar la autoridad competente. "
 f"<b>Lo que no cambia con la multa coercitiva:</b> si llega sentencia, al tanto alzado se le suma "
 f"<b>{CER_COERC} euros diarios</b> en entidades críticas y <b>{NIS2_COERC}</b> en NIS2 hasta notificar. "
 f"<b>Comparación útil para un consejo:</b> Irlanda tiene <b>{IE_DIARIO} euros diarios</b> pedidos y Francia "
 f"<b>{FR_DIARIO}</b> en el {FR_ASUNTO}, de modo que el baremo español es el más alto de los tres.",

 'El <a href="https://publications.europa.eu/resource/celex/62026CN0616" @L>aviso del asunto C-616/26</a> y el '
 'del <a href="https://publications.europa.eu/resource/celex/62026CN1080" @L>asunto C-1080/26</a>, que son las '
 'fuentes de las cuantías. Los dos recursos nuevos, '
 '<a href="https://publications.europa.eu/resource/celex/62026CN1135" @L>C-1135/26</a> y '
 '<a href="https://publications.europa.eu/resource/celex/62026CN1169" @L>C-1169/26</a>, publicados el 21 de '
 'diciembre. Y el <a href="hilo-transposicion.html" @L>hilo completo de la transposición</a>, con todos los '
 'hitos fechados.',

 "<b>Cifras calculadas:</b> todos los importes de este bloque salen del módulo de contadores del generador a "
 "fecha de la edición, no se escriben a mano. "
 "<b>Dato que ya no es laguna:</b> el asunto de NIS2 contra España tiene número desde el 16 de noviembre de "
 "2026, de modo que la casilla que estuvo vacía cuatro meses está llena.",

 {"cli": "todos",
  "viene": ctx("transposicion-es") +
   " <b>Último movimiento verificado:</b> la única notificación reciente es <b>sueca</b>, con seis medidas de "
   "entidades críticas el <b>9 de diciembre de 2026</b>, que dejó a España acompañada solo por Bulgaria en esa "
   "lista."}),

# ── Cortes constituidas ────────────────────────────────────────────────────
("es", "Cortes Generales · XVI Legislatura · España", True,
 "Las <b>Cortes se constituyeron el 23 de diciembre</b> y eso <b>no desbloquea</b> la transposición: con "
 "Gobierno en funciones no cabe presentar proyectos de ley, y la única vía abierta es una proposición firmada "
 "por quince diputados",

 "<b>Sesión constitutiva:</b> el <b>23 de diciembre de 2026</b>, a las diez de la mañana, se constituyeron el "
 "Congreso y el Senado surgidos de las elecciones del 29 de noviembre, primera sesión de la XVI Legislatura. "
 "<b>Presidencia del Congreso:</b> <b>Cayetana Álvarez de Toledo</b>, elegida en primera votación con <b>186 "
 "votos</b>, por encima de la mayoría absoluta de 176. "
 "<b>Presidencia del Senado:</b> <b>Pedro Rollán</b>, con <b>156 votos</b>, que repite respecto de la "
 "legislatura anterior. "
 "<b>Composición del Senado:</b> <b>267</b> senadores adquirieron condición plena de los <b>269</b> que "
 "componen la Cámara, y faltan dos por designar por las asambleas de Madrid y Cataluña. "
 "<b>Plazo inmediato:</b> los grupos parlamentarios se constituyen en los <b>cinco días</b> siguientes, de modo "
 "que el plazo vence <b>hoy, 28 de diciembre de 2026</b>. "
 "<b>Cierre jurídico que decide el calendario:</b> con la Cámara constituida y el Gobierno en funciones, el "
 "<b>artículo 21.5.b) de la Ley 50/1997</b> le prohíbe presentar proyectos de ley hasta que haya Gobierno "
 "investido. "
 "<b>Vía que sí queda abierta:</b> una <b>proposición de ley</b>, que necesita la firma del diputado proponente "
 "más otros catorce y no depende del Gobierno. "
 "<b>Reloj de la investidura:</b> la Constitución no fija plazo para que el Rey proponga candidato, pero si "
 "pasan <b>dos meses desde la primera votación</b> sin investidura hay disolución automática y elecciones.",

 "<b>Respuesta al cliente que pregunta por la transposición:</b> la respuesta exacta a <b>¿cuándo llega la ley "
 "de NIS2?</b> ya no es «cuando se constituyan las Cortes», porque eso ya ha pasado y no ha bastado. "
 "<b>Lo que de verdad hace falta:</b> un Gobierno investido, o un real decreto-ley, o una proposición de ley de "
 "quince diputados, y ninguna de las tres tiene fecha. "
 "<b>Dato que conviene no confundir:</b> el expediente <b>121/000088 es la transposición de entidades "
 "críticas</b>, no la de NIS2, y de NIS2 <b>no ha habido nunca proyecto de ley</b> en la legislatura anterior. "
 "<b>Consecuencia práctica:</b> en la XVI Legislatura <b>todavía no puede existir proyecto de ley alguno</b>, ni "
 "de esto ni de nada, hasta que haya Gobierno. "
 "<b>Fuentes a vigilar:</b> el boletín oficial de cada día, donde aparecería un real decreto-ley, y "
 "el registro de iniciativas de la Cámara, donde aparecería una proposición. "
 "<b>Laguna declarada:</b> el listado de iniciativas y el boletín de las Cortes <b>no se han podido abrir</b> "
 "esta semana, porque se pintan con guion de navegador y devolvieron solo el aviso de galletas.",

 'La <a href="https://www.congreso.es/notas-de-prensa" @L>nota institucional del Congreso</a> del 23 de '
 'diciembre, con la votación y la Mesa completa, y la '
 '<a href="https://www.senado.es/web/actividadparlamentaria/actualidad/noticias/NoticiasDetalle/index.html?id=2026_12_23_SCONSTI" @L>nota del Senado</a> '
 'del mismo día. El '
 '<a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-20742" @L>Real Decreto de disolución y '
 'convocatoria</a>, que fijaba esa fecha y esa hora. Y el '
 '<a href="https://www.boe.es/buscar/act.php?id=BOE-A-1997-25336" @L>artículo 21 de la Ley 50/1997</a>, que es '
 'el que cierra la vía del proyecto de ley.',

 "<b>Cautela sobre el calendario:</b> que exista la vía de la proposición de ley <b>no significa que vaya a "
 "usarse</b>, y a día de hoy no consta ninguna registrada sobre esta materia. "
 "<b>Prueba de la laguna:</b> esa comprobación es justamente la que no se ha podido hacer, porque el registro "
 "de iniciativas no se ha podido abrir.",

 {"cli": "todos",
  "viene":
   "<b>Disolución de octubre:</b> el <b>6 de octubre de 2026</b> el Real Decreto 806/2026 disolvió las Cortes, "
   "convocó elecciones para el <b>29 de noviembre</b> y dejó caducado el expediente de entidades críticas. "
   "<b>Última actuación de la Cámara vieja:</b> el <b>22 de diciembre</b> su Diputación Permanente convalidó "
   "cinco reales decretos-leyes, <b>ninguno de ciberseguridad</b>, firmados aún por la presidenta anterior. "
   "<b>Lo que esto venía arrastrando:</b> " + ctx("transposicion-es", corto=True)}),
]

ITEMS += [

# ── AEPD: 8.800 notificaciones ─────────────────────────────────────────────
("es", "Protección de datos · Brechas notificadas · España", True,
 f"La Agencia Española de Protección de Datos cifra en <b>más de {mil(AEPD_2026)}</b> las notificaciones de "
 f"brecha de 2026, <b>{AEPD_VECES} veces</b> las de 2025, y publica <b>ocho medidas</b> que los responsables "
 f"deben revisar ya",

 f"<b>Documento publicado:</b> «Recomendaciones y recursos para proteger los datos personales ante la "
 f"intensificación de los ciberataques», con fecha en el cuerpo de <b>21 de diciembre de 2026</b>. "
 f"<b>Cifra de 2026:</b> <b>más de {mil(AEPD_2026)}</b> notificaciones de brecha de datos personales, frente a "
 f"<b>{mil(AEPD_2025)}</b> en 2025. "
 f"<b>Los dos meses peores:</b> <b>{mil(1576)}</b> notificaciones en octubre y <b>{mil(1767)}</b> en noviembre, "
 f"casi <b>siete veces</b> los mismos meses del año anterior, un <b>565 por ciento</b> más. "
 f"<b>Diagnóstico que invoca:</b> se apoya en el equipo de respuesta de las instituciones europeas, según el "
 f"cual el uso ofensivo de la inteligencia artificial aumenta capacidad, velocidad y escala, y <b>reduce el "
 f"tiempo de reacción</b>. "
 f"<b>Las ocho medidas:</b> corregir urgentemente las vulnerabilidades conocidas; reforzar autenticación y "
 f"control de accesos; revisar lo expuesto a internet; reducir los datos personales expuestos. "
 f"<b>Y las cuatro restantes:</b> comprobar la eficacia de las copias de seguridad; <b>revisar las garantías de "
 f"seguridad de los proveedores</b>; <b>garantizar la detección y respuesta durante las vacaciones</b>; y "
 f"preparar la protección de las personas ante una posible brecha. "
 f"<b>Sanciones de la ventana:</b> una sola resolución publicada, la <b>PA-00015-2026</b> del 22 de diciembre, "
 f"y es un <b>apercibimiento</b> por cámaras en garaje y trastero comunitarios, no una multa.",

 f"<b>La frase que vale un párrafo de informe:</b> la Agencia escribe que <b>sufrir un ciberataque no supone por "
 f"sí mismo haber incumplido</b> la normativa, y que lo determinante es la adecuación de las medidas y la "
 f"diligencia en la gestión. "
 f"<b>Uso ante una dirección:</b> es el criterio de enjuiciamiento del <b>artículo 32</b> del Reglamento "
 f"General de Protección de Datos dicho por la autoridad española y con fecha, justo antes del puente. "
 f"<b>Sirve para dos cosas opuestas:</b> para exigir al consejo que firme el plan de guardias de estas semanas, "
 f"y para <b>defender al cliente</b> que ya tenía medidas razonables cuando le entren. "
 f"<b>Acento de la Agencia:</b> en que la finalidad de las medidas no es solo cumplir sino proteger "
 f"de verdad a las personas, y en que eso exige <b>implicación directa de quien dirige</b> la organización. "
 f"<b>Lectura de proveedor:</b> dos de las ocho medidas apuntan a terceros, que es coherente con lo que esta "
 f"edición trae en el registro de incidentes. "
 f"<b>Cautela de serie:</b> la Agencia da <b>más de {mil(AEPD_2026)}</b> para 2026 y su propio informe mensual "
 f"da <b>{mil(8861)}</b> de enero a noviembre, con un <b>82 por ciento</b> de origen malintencionado. "
 f"<b>No son cifras contradictorias:</b> son cortes distintos y conviene citar el documento, no la nota.",

 'La <a href="https://www.aepd.es/prensa-y-comunicacion/notas-de-prensa/la-aepd-publica-recomendaciones-y-recursos-para-proteger-los" @L>nota de la Agencia</a> '
 'y, sobre todo, el '
 '<a href="https://www.aepd.es/documento/recomendaciones-recursos-proteccion-datos-personales.pdf" @L>documento '
 'con las ocho medidas</a>, que es el que lleva la fecha y las cifras. El '
 '<a href="https://www.aepd.es/documento/informe-brechas-noviembre-2026.pdf" @L>informe de brechas de '
 'noviembre</a>, con el corte mensual. Y la '
 '<a href="https://www.aepd.es/documento/pa-00015-2026.pdf" @L>resolución PA-00015-2026</a>, la única publicada '
 'en la ventana.',

 "<b>Corrección a la edición 018:</b> hace siete días esta casa imprimió «más de 7.500 notificaciones en doce "
 "meses», y la cifra que la Agencia publica el 21 de diciembre es <b>más de 8.800 en 2026</b>. "
 "<b>Reserva de caché, como siempre:</b> el canal de resoluciones sirve cien entradas <b>sin fecha de "
 "publicación</b>, de modo que el cero de sanciones de la ventana se apoya solo en el listado y puede crecer. "
 "<b>Prueba de ese retraso:</b> la única resolución de la ventana está firmada el 14 de diciembre y publicada "
 "el 22, ocho días después.",

 {"cli": "todos",
  "viene":
   "<b>Serie de la que viene:</b> en la edición 018 este boletín publicó, con fuente de la propia Agencia, que "
   "las notificaciones de brecha se habían <b>multiplicado por casi tres</b> y hablaba de más de 7.500 en doce "
   "meses. "
   "<b>Novedad posterior:</b> el <b>21 de diciembre</b> la Agencia publicó un documento propio con la "
   "cifra cerrada del año y con ocho medidas, que es lo que permite corregir al alza. "
   "<b>Contexto sectorial fechado:</b> su informe de noviembre declara <b>{n}</b> notificaciones ese mes, un 12 "
   "por ciento más que octubre.".replace("{n}", mil(1771))}),

# ── RD 1111/2026 ───────────────────────────────────────────────────────────
("es", "Vigilancia del mercado · Producto · España", False,
 "El <b>Real Decreto 1111/2026</b> monta la vigilancia del mercado de productos en España y <b>no nombra la "
 "ciberseguridad ni una vez</b>, pero es la maquinaria que acabará inspeccionando el Reglamento de "
 "Ciberresiliencia",

 "<b>Norma publicada:</b> el Real Decreto 1111/2026, de <b>22 de diciembre</b>, relativo a la seguridad general "
 "de los productos, publicado en el boletín oficial del <b>23 de diciembre de 2026</b>. "
 "<b>Contenido:</b> ejecuta en España el <b>Reglamento (UE) 2023/988</b>, designa autoridades de vigilancia del "
 "mercado, fija sus facultades y organiza la red de alerta nacional y el sistema estatal de comunicación de "
 "accidentes. "
 "<b>Norma derogada:</b> el Real Decreto 1801/2003, que era el marco anterior. "
 "<b>Entrada en vigor:</b> el <b>12 de enero de 2027</b>, a los veinte días de su publicación. "
 "<b>Lo que no dice, y es el dato:</b> sobre el texto íntegro hay <b>92 menciones</b> a vigilancia del mercado y "
 "<b>cero</b> a ciberseguridad, cero al Reglamento (UE) 2024/2847 y cero a producto conectado.",

 "<b>Interés pese al silencio:</b> el Reglamento de Ciberresiliencia se aplica en general desde el <b>11 de "
 "diciembre de 2027</b> y se inspecciona con autoridades de vigilancia del mercado, que son justo las que este "
 "real decreto organiza. "
 "<b>Respuesta concreta al cliente:</b> quien fabrique o importe producto con elementos digitales ya sabe <b>qué "
 "autoridad le va a inspeccionar</b>, aunque la norma no mencione la seguridad digital. "
 "<b>Cautela de alcance:</b> este real decreto <b>no crea</b> obligación alguna de ciberseguridad y no adelanta "
 "ninguna fecha del reglamento europeo. "
 "<b>Dato que sigue pendiente:</b> a 28 de diciembre no consta ni un organismo notificado del Reglamento de "
 "Ciberresiliencia en los veintisiete.",

 'El <a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-26919" @L>Real Decreto 1111/2026</a> en el '
 'boletín oficial, que es donde se comprueba lo que dice y lo que no. Y el '
 '<a href="https://publications.europa.eu/resource/celex/32023R0988" @L>Reglamento (UE) 2023/988</a>, la norma '
 'europea que ejecuta.',

 "<b>Cero de organismos notificados, con su matiz:</b> no se ha podido confirmar en el censo oficial esta "
 "semana, porque su buscador exige una clave incrustada en el navegador. "
 "<b>Lo que sí hay:</b> una nota de empresa del <b>17 de diciembre</b> que afirma que el censo no lista ningún "
 "organismo designado bajo ese reglamento, y es un tercero, no fuente primaria.",

 {"cli": ["ene", "tic"]}),
]

# ───────────────────────── 02. UNIÓN EUROPEA ─────────────────────────
ITEMS += [

# ── PORTADA 3 ──────────────────────────────────────────────────────────────
("eu", "Entidades críticas · Directiva modificada · Unión Europea", True,
 "La Unión <b>modifica por primera vez la directiva de entidades críticas</b>, crea la categoría de pequeña "
 "empresa de mediana capitalización y le pone a España un <b>segundo reloj para 2028</b>",

 "<b>Acto publicado:</b> la <b>Directiva (UE) 2026/2824</b> del Parlamento Europeo y del Consejo, de <b>16 de "
 "diciembre de 2026</b>, publicada en el Diario Oficial serie L el <b>22 de diciembre de 2026</b>. "
 "<b>Normas modificadas:</b> dos directivas a la vez, la <b>2014/65/UE</b> de mercados de instrumentos financieros y "
 "la <b>(UE) 2022/2557</b> de resiliencia de las entidades críticas. "
 "<b>Definición nueva:</b> al artículo 2 de la directiva de entidades críticas se le añaden dos puntos, el de "
 "<b>pequeña y mediana empresa</b> y el de <b>pequeña empresa de mediana capitalización</b>, abreviada PEMCA. "
 "<b>Umbrales exactos:</b> PEMCA es la empresa que no es microempresa ni pyme, emplea a <b>menos de 1.000 "
 "personas</b> y cuyo volumen de negocio anual no supera los <b>200 millones de euros</b> o cuyo balance anual "
 "no supera los <b>172 millones</b>. "
 "<b>Obligación que cambia:</b> la letra h) del <b>artículo 4, apartado 2</b> pasa a exigir que la estrategia "
 "nacional describa las medidas ya adoptadas para facilitar el cumplimiento del <b>capítulo III</b> también a "
 "esas empresas. "
 "<b>Destinatario de la letra h):</b> al <b>Estado miembro</b>, que es quien redacta la estrategia, no "
 "directamente a la empresa. "
 "<b>Relojes:</b> entra en vigor el <b>11 de enero de 2027</b>, hay que transponerla <b>a más tardar el 12 de "
 "abril de 2028</b> y se aplica <b>desde el 13 de abril de 2028</b>. "
 "<b>Revisión comprometida:</b> la Comisión informará sobre la aplicación de la definición y de las dos "
 "directivas modificadas <b>a más tardar el 12 de enero de 2032</b>.",

 "<b>Pregunta nueva para el cliente designable:</b> si no es pyme pero tiene menos de 1.000 personas, ahora "
 "<b>cae en una categoría con nombre propio</b> de la que cuelga una obligación de facilitación del Estado. "
 "<b>Razón para fijarlo ya:</b> España todavía no ha transpuesto la directiva base, de modo que el "
 "encuadre lo va a decidir la ley española cuando llegue, y llegar con el cálculo hecho es mejor que discutirlo "
 "después. "
 "<b>Método de cálculo:</b> por el punto 1 y los puntos 3 a 6 del anexo de la <b>Recomendación (UE) 2025/1099</b>, "
 "que es la que define la figura, y la pyme sigue definiéndose por la Recomendación 2003/361/CE. "
 "<b>Segundo reloj sobre un incumplimiento vivo:</b> España acumula hoy <b>" + CER_EUR + " euros</b> pedidos "
 "por no transponer la directiva original y ya tiene encima la fecha de la modificación. "
 "<b>Lo que esta directiva NO hace:</b> no cambia el perímetro de entidades críticas, no toca el capítulo III y "
 "<b>no crea ninguna obligación nueva de resiliencia</b> para la empresa. "
 "<b>España en el texto:</b> buscada palabra por palabra sobre el texto íntegro en español, <b>no aparece ni una "
 "vez</b>, ni España ni ninguna entidad española. "
 "<b>Encuadre honesto:</b> es una directiva de simplificación del paquete ómnibus, no una vuelta de tuerca, y "
 "así hay que contarlo.",

 'La <a href="https://publications.europa.eu/resource/celex/32026L2824" @L>Directiva (UE) 2026/2824</a> en '
 'español, que es la fuente de todo lo anterior y se lee en diez minutos. La '
 '<a href="https://publications.europa.eu/resource/celex/32022L2557" @L>Directiva (UE) 2022/2557</a>, para ver '
 'qué artículos quedan tocados. La '
 '<a href="https://publications.europa.eu/resource/celex/32025H1099" @L>Recomendación (UE) 2025/1099</a>, que es '
 'donde está el método de cálculo. Y la '
 '<a href="https://publications.europa.eu/resource/celex/32003H0361" @L>Recomendación 2003/361/CE</a>, la de la '
 'definición de pyme.',

 "<b>Dos definiciones distintas en el mismo acto:</b> en la directiva de mercados financieros la PEMCA se define "
 "por <b>capitalización de mercado</b>, y en la de entidades críticas por <b>plantilla, negocio y balance</b>. "
 "<b>Riesgo de mezclarlas:</b> citar el umbral de capitalización en un expediente de entidades críticas "
 "sería citar el artículo equivocado del mismo texto.",

 {"cli": ["ene", "adm", "fin"],
  "viene":
   "<b>Directiva base de 2022:</b> la Directiva (UE) 2022/2557 obliga a cada Estado a identificar entidades "
   "críticas y a adoptar una estrategia de resiliencia, y su plazo de transposición venció el <b>17 de octubre "
   "de 2024</b>. "
   "<b>Estado del censo:</b> a día de hoy hay <b>" + str(CER_MEDIDAS) + " medidas</b> notificadas por 25 Estados, y "
   "<b>España y Bulgaria</b> son los dos únicos ausentes. "
   "<b>Origen de la modificación:</b> del paquete de simplificación, con posición del Parlamento de 24 de "
   "noviembre de 2026 y decisión del Consejo de 11 de diciembre de 2026.",
  "hacer":
   "<b>Cálculo de encuadre:</b> si tu cliente no es pyme, cuenta plantilla, volumen de negocio y balance con el "
   "anexo de la Recomendación (UE) 2025/1099 y deja por escrito si entra en PEMCA o no. "
   "<b>Expediente de designación:</b> guarda ese cálculo con el resto de la documentación de designación, porque "
   "es el dato que la autoridad española pedirá cuando exista. "
   "<b>Dos fechas al calendario:</b> el 11 de enero de 2027 para la vigencia del acto y el 12 de abril de 2028 "
   "para la transposición, que son relojes distintos. "
   "<b>Lo que NO hay que hacer:</b> no cambies ni una medida del capítulo III por esta directiva, porque no "
   "toca ninguna obligación de resiliencia. "
   "<b>Vigilancia de la estrategia española:</b> cuando se publique el proyecto de ley, comprueba si su "
   "estrategia describe medidas de facilitación para pymes y para PEMCA, que es lo que la letra h) exige.",
  "grafico": {
   "titulo": "La primera reforma de entidades críticas, en cinco láminas",
   "fuente": "Elaboración del boletín con el texto íntegro de la Directiva (UE) 2026/2824 y el censo de medidas notificadas.",
   "laminas": [
    {"tipo": "portada", "icono": "ue",
     "antetitulo": "Diario Oficial · 22 de diciembre de 2026",
     "titulo": "Una categoría nueva de empresa",
     "texto": "La Unión modifica por primera vez la directiva de entidades críticas y crea la pequeña empresa "
              "de mediana capitalización."},
    {"tipo": "cifras", "titulo": "Los umbrales, en tres números", "cifras": [
       ("1.000", "personas: el techo de plantilla"),
       ("200 M", "de euros de negocio anual", "200 millones de euros"),
       ("172 M", "de euros de balance anual", "172 millones")],
     "pie": "Los tres salen del artículo 2 de la directiva modificada, en su texto en español."},
    {"tipo": "fechas", "titulo": "Los relojes que abre", "fechas": [
       ("16 dic 2026", "Fecha del acto, hecho en Estrasburgo."),
       ("22 dic 2026", "Publicación en el Diario Oficial serie L."),
       ("11 ene 2027", "Entrada en vigor, a los veinte días."),
       ("12 abr 2028", "Fecha límite para transponerla."),
       ("13 abr 2028", "Fecha desde la que se aplica.")]},
    {"tipo": "arbol", "titulo": "¿A quién alcanza la letra h)?", "niveles": [
       {"nodos": [{"t": "Estado miembro"}]},
       {"etiqueta": "Obligación de describir medidas",
        "nodos": [{"t": "Estrategia nacional de resiliencia", "s": "Artículo 4, apartado 2, letra h)"}]},
       {"etiqueta": "Destinatarios de la facilitación", "fichas": True,
        "nodos": [{"t": "Pymes designadas entidad crítica"},
                  {"t": "PEMCA designadas entidad crítica", "m": "Nuevo"}]}]},
    {"tipo": "lista", "titulo": "¿Qué no cambia?", "puntos": [
       "El perímetro de entidades críticas sigue siendo el mismo.",
       "El capítulo III no se toca: ninguna obligación nueva de resiliencia.",
       "España no aparece ni una vez en el texto de la directiva.",
       "La transposición de la directiva base de 2022 sigue sin hacerse."]},
   ]},
 }),
]

ITEMS += [

# ── Protocolo del Convenio contra la Ciberdelincuencia ─────────────────────
("eu", "Cooperación penal · Prueba electrónica · Unión Europea", True,
 "El Consejo <b>autoriza a la Comisión a negociar</b> en Naciones Unidas un protocolo complementario del "
 "Convenio contra la Ciberdelincuencia, y el propio acto admite que puede <b>afectar a normas comunes de la "
 "Unión</b>",

 "<b>Acto publicado:</b> la <b>Decisión (UE) 2026/2858</b> del Consejo, de <b>15 de diciembre de 2026</b>, "
 "publicada en el Diario Oficial serie L el <b>23 de diciembre de 2026</b>. "
 "<b>Objeto de la autorización:</b> la participación de la Unión en las negociaciones de un posible proyecto de <b>protocolo "
 "complementario</b> del Convenio de Naciones Unidas contra la Ciberdelincuencia. "
 "<b>El convenio:</b> el tratado adoptado por la Asamblea General en su Resolución 79/243, de <b>24 de "
 "diciembre de 2024</b>, sobre delitos cometidos mediante sistemas de información y sobre <b>transmisión de "
 "prueba en forma electrónica</b> de delitos graves. "
 "<b>Negociador de la Unión:</b> el artículo 2 nombra <b>negociadora de la Unión a la Comisión</b>, en consulta con el "
 "grupo de cooperación judicial en materia penal, designado comité especial. "
 "<b>Base jurídica:</b> los artículos 82.1, 82.2 y 83.1 del Tratado, en relación con el artículo 218, apartados "
 "3 y 4. "
 "<b>Garantía de datos:</b> el acto recoge el dictamen del <b>Supervisor Europeo de Protección de Datos de 29 de "
 "octubre de 2026</b>. "
 "<b>Estados no participantes:</b> <b>Irlanda y Dinamarca</b> no participan, por los Protocolos 21 y 22.",

 "<b>Lo que el propio acto admite:</b> su considerando segundo dice que el protocolo puede tocar <b>normas "
 "comunes de la Unión o alterar su alcance</b>, que es la razón jurídica de que negocie la Comisión y no cada "
 "Estado. "
 "<b>Punto de contacto con la empresa:</b> la transmisión transfronteriza de prueba electrónica es exactamente lo que "
 "aparece en un procedimiento de respuesta a incidentes cuando hay que entregar registros a una autoridad "
 "extranjera. "
 "<b>Revisión con tiempo:</b> las cláusulas de cooperación con autoridades que firmas con tus proveedores de "
 "nube y de seguridad gestionada, porque son las que se activarían. "
 "<b>Lo que NO es:</b> no hay obligación nueva hoy, no hay plazo y <b>no existe todavía ni el proyecto de "
 "protocolo</b>: lo que hay es un mandato para negociarlo. "
 "<b>Calendario de la negociación:</b> dos períodos de sesiones de diez días, en Viena y en Nueva York, sin "
 "fecha publicada en el acto.",

 'La <a href="https://publications.europa.eu/resource/celex/32026D2858" @L>Decisión (UE) 2026/2858</a> en '
 'español, con su considerando segundo y su artículo 2, que son los dos que importan. Y la '
 '<a href="https://documents.un.org/doc/undoc/gen/n24/431/02/pdf/n2443102.pdf" @L>Resolución 79/243</a> de la '
 'Asamblea General, que es el origen del convenio.',

 "<b>Cautela de alcance:</b> esto es política exterior de la Unión y no derecho aplicable a una empresa, y "
 "conviene no venderlo como una obligación.",

 {"cli": ["tic", "fin"],
  "viene":
   "<b>Convenio de 2024:</b> la Asamblea General de Naciones Unidas adoptó el Convenio contra la "
   "Ciberdelincuencia el <b>24 de diciembre de 2024</b>, tras años de negociación y con la Unión participando "
   "como tal. "
   "<b>Razón de la autorización:</b> cuando una negociación internacional puede afectar a normas "
   "comunes de la Unión, el Tratado exige que el Consejo autorice y designe negociador. "
   "<b>Marco anterior:</b> el marco europeo de prueba electrónica y los acuerdos de asistencia "
   "judicial, que son los que el protocolo podría solapar."}),

# ── Dictamen del Comité de las Regiones ────────────────────────────────────
("eu", "Reglamento de Ciberseguridad 2 · Proveedores de alto riesgo · Unión Europea", True,
 "El <b>Comité Europeo de las Regiones</b> pide ser consultado <b>antes</b> de que se activen las medidas contra "
 "proveedores de TIC de alto riesgo, y avisa de que muchos entes locales dependen de <b>un solo proveedor</b>",

 "<b>Documento publicado:</b> dictamen del Comité Europeo de las Regiones sobre la revisión de la "
 "ciberseguridad y el Reglamento de Redes Digitales, publicado en el Diario Oficial serie C el <b>23 de "
 "diciembre de 2026</b>. "
 "<b>Ponente:</b> el ponente <b>Zdeněk Hřib</b>, concejal de Praga. "
 "<b>Documentos dictaminados:</b> la <b>COM(2026) 11</b>, el Reglamento sobre la "
 "Ciberseguridad 2 que derogaría el Reglamento (UE) 2019/881; la <b>COM(2026) 13</b>, que modifica NIS2; y la "
 "<b>COM(2026) 16</b>, la Ley de Redes Digitales. "
 "<b>Primera petición:</b> una <b>prueba de proporcionalidad en el propio texto</b>, para que las medidas sobre "
 "cadena de suministro no obliguen a desmontar enteras las mitigaciones existentes y sustituirlas por otras. "
 "<b>Razón que da:</b> muchos entes locales operan <b>pilas tecnológicas integradas de un solo proveedor</b>, "
 "donde cambiar un componente exige reconfigurar todos los niveles de servicio. "
 "<b>Segunda petición:</b> ser consultado <b>antes de que se adopten</b> las medidas de mitigación previstas en "
 "el <b>artículo 103</b> del reglamento propuesto. "
 "<b>Tercera petición:</b> representación de los entes locales en los grupos de expertos que apoyen la "
 "<b>evaluación a escala de la Unión de proveedores de TIC de alto riesgo</b>, con intercambio de información "
 "una vez determinados.",

 "<b>Primera lectura institucional publicada:</b> es el primer documento del Diario Oficial que analiza el "
 "régimen de proveedores de alto riesgo del futuro Reglamento de Ciberseguridad 2. "
 "<b>El artículo 103 como palanca:</b> es el precepto del que colgarían las medidas que pueden obligar "
 "a <b>sustituir proveedores</b>, que es el supuesto más caro de todo el paquete. "
 "<b>Argumento ya escrito para el cliente con monocultivo:</b> el de proporcionalidad y períodos transitorios "
 "está publicado en el Diario Oficial y es citable en una alegación. "
 "<b>Lo que un dictamen no es:</b> no obliga, no fija plazos y no garantiza que el texto final lo recoja. "
 "<b>Corrección a este propio boletín:</b> veníamos diciendo que la revisión del Reglamento de Ciberseguridad "
 "<b>no era expediente propio</b> y que iba dentro del 2026/0012(COD). "
 "<b>Es expediente propio:</b> es el <b>2026/0011(COD)</b>, con la COM(2026) 11, y el 2026/0012(COD) es la "
 "directiva que modifica NIS2, con la COM(2026) 13 y <b>pleno indicativo el 8 de marzo de 2027</b>.",

 'El <a href="https://publications.europa.eu/resource/celex/52026IR0983" @L>dictamen del Comité de las '
 'Regiones</a> en español, donde están las tres peticiones y la referencia a los tres documentos de la Comisión. '
 'Y el <a href="https://publications.europa.eu/resource/celex/32019R0881" @L>Reglamento (UE) 2019/881</a>, el '
 'que quedaría derogado.',

 "<b>Estado de los dos expedientes:</b> los dos figuran en espera de decisión de comisión, con ponencia de la "
 "misma eurodiputada, y el único movimiento de la ventana es una reunión de transparencia del <b>22 de "
 "diciembre</b>. "
 "<b>No es un trámite legislativo:</b> y por eso no se cuenta como avance del expediente.",

 {"cli": ["adm", "tic"],
  "viene":
   "<b>Paquete de enero de 2026:</b> la Comisión publicó el <b>20 de enero de 2026</b> la propuesta de "
   "Reglamento sobre la Ciberseguridad 2 y el <b>14 de enero</b> la directiva que modifica NIS2 por "
   "simplificación. "
   "<b>Trámites posteriores:</b> el <b>Parlamento español</b> envió su contribución el 15 de abril de 2026, y la "
   "Cámara checa y el Senado francés emitieron dictámenes motivados en mayo y junio. "
   "<b>Razón del calendario:</b> porque el Comité de las Regiones es consultivo y su dictamen se "
   "publica cuando el expediente ya tiene opiniones de comisión."}),

# ── Paquete de infracción ──────────────────────────────────────────────────
("eu", "Procedimiento de infracción · Diciembre · Unión Europea", False,
 "El paquete de infracción de diciembre <b>no trae ni un expediente de ciberseguridad</b>, y de paso corrige una "
 "cuenta nuestra: los paquetes de 2026 fueron <b>ocho</b>, no siete",

 "<b>Paquete localizado:</b> el <b>INF/26/2491</b>, de <b>16 de diciembre de 2026</b>, que es el de diciembre y "
 "<b>cae cinco días antes</b> de la ventana de esta edición. "
 "<b>Contenido ciber:</b> cero, y es un cero medido. "
 "<b>Alcance de la medición:</b> sobre casi <b>85.000 caracteres</b> de texto no aparece la Directiva 2022/2555, "
 "ni la 2022/2557, ni el Reglamento 2022/2554, ni la palabra ciberseguridad en ninguna forma. "
 "<b>España en el paquete:</b> se menciona <b>21 veces</b> y ninguna por ciberseguridad. "
 "<b>Dentro de la ventana:</b> no hubo paquete, comprobado barriendo <b>129 referencias</b> consecutivas, todas "
 "con cuerpo vacío, con control positivo y negativo. "
 "<b>Corrección a nuestra propia lista:</b> veníamos publicando siete paquetes en 2026 y son <b>ocho</b>: "
 "faltaba este de diciembre.",

 "<b>Lectura del cero:</b> que la Comisión no ha abierto ni avanzado expediente de ciberseguridad por esta "
 "vía en diciembre, de modo que la presión sobre España sigue estando <b>en el Tribunal y no en la Comisión</b>. "
 "<b>Dato de método para quien lo repita:</b> los paquetes <b>no son mensuales</b> ni caen los días 1 y 2, y "
 "buscarlos en una ventana cerrada da vacío casi siempre.",

 'El <a href="https://ec.europa.eu/commission/presscorner/detail/en/inf_26_2491" @L>paquete de diciembre</a>, '
 'que es donde se comprueba el cero.',

 "<b>Lista corregida de 2026:</b> 30 de enero, 11 de marzo, 29 de abril, 4 de junio, 8 de julio, 1 de octubre, "
 "19 de noviembre y <b>16 de diciembre</b>. "
 "<b>Trampa que sigue viva:</b> consultar la interfaz con la referencia mal escrita devuelve <b>cuerpo vacío</b>, "
 "que es la misma señal que una referencia inexistente.",

 {"cli": "todos"}),
]

# ───────────────────── 03. SECTOR FINANCIERO ─────────────────────
ITEMS += [

("fin", "DORA · Sala de Recurso · Unión Europea", True,
 "La <b>Sala de Recurso</b> de las autoridades europeas de supervisión confirma que un <b>centro de datos es "
 "proveedor de servicios TIC</b> a efectos de DORA, y deja escrito que el registro de información <b>no es "
 "concluyente</b>",

 "<b>Decisión publicada:</b> la <b>BoA-D-2026-3</b>, de la Sala de Recurso conjunta de las tres autoridades "
 "europeas de supervisión, <b>138 páginas</b>, sobre la designación de InterXion HeadQuarters como proveedor "
 "tercero crítico de TIC. "
 "<b>Dos fechas que no son la misma:</b> la decisión está <b>fechada el 30 de noviembre de 2026</b> y se "
 "<b>publicó el 22 de diciembre</b>, veintidós días después. "
 "<b>Acto recurrido:</b> la decisión de designación <b>ESA DC 2025 05, de 11 de noviembre de 2025</b>, con "
 "vigilancia efectiva desde el <b>17 de noviembre de 2025</b>. "
 "<b>Fallo:</b> los <b>cuatro motivos rechazados por unanimidad</b>, recurso desestimado y designación "
 "confirmada en su integridad. "
 "<b>Doctrina primera, y es la que vale:</b> un centro de datos y la colocación <b>son servicios TIC</b> del "
 "artículo 3.21, porque el apelante opera de forma continuada un componente esencial de los sistemas con los que "
 "esos servicios se prestan. "
 "<b>Doctrina segunda:</b> el <b>registro de información es la fuente primaria y obligatoria</b> de la evaluación "
 "de criticidad, pero las autoridades <b>no pueden tratarlo como jurídicamente concluyente</b> ni eludir "
 "objeciones concretas sobre su exactitud. "
 "<b>Doctrina tercera:</b> el identificador <b>S07</b> del anexo III del Reglamento de Ejecución (UE) 2024/2956 "
 "es <b>taxonomía de reporte</b> y no definición sustantiva del concepto de servicio TIC. "
 "<b>Lo que la Sala NO resuelve, y lo dice:</b> reconoce <b>dos interpretaciones alternativas</b> del "
 "denominador usado para los umbrales y elude decidir, porque las autoridades aportaron cálculos alternativos "
 "que lo cumplían igual. "
 "<b>Defecto admitido:</b> hubo <b>insuficiencia inicial de motivación</b> sobre el denominador y la "
 "metodología de recuento, «subsanada durante el procedimiento de recurso».",

 "<b>Se acabó un argumento de proveedor:</b> el «yo solo alquilo espacio y electricidad» ya no sirve para "
 "negarse a firmar cláusulas de DORA, y hay una decisión de 138 páginas que lo dice. "
 "<b>Efecto en el expediente:</b> en cómo se cumplimenta el registro de información, en la calificación "
 "de funciones críticas o importantes y, por arrastre, en los <b>artículos 28 a 30</b> de los contratos. "
 "<b>Munición de negociación, y es la otra cara:</b> la metodología de designación tiene una <b>ambigüedad "
 "reconocida por la propia Sala</b> y un defecto de motivación admitido. "
 "<b>Aviso sobre el registro:</b> lo que una entidad declare en el suyo <b>se usa</b> en la evaluación, y "
 "discutirlo después exige objeciones concretas y materiales, no genéricas. "
 "<b>Límite competencial declarado:</b> la Sala puede revisar la aplicación del reglamento delegado, pero <b>la "
 "validez de los actos delegados y de ejecución queda fuera</b> de su competencia. "
 "<b>El giro que casi nadie contará:</b> en la lista anual del 16 de diciembre <b>Digital Realty Trust sustituye "
 "a InterXion HeadQuarters con efecto 2027</b>, dentro del mismo grupo. "
 "<b>Lo que sobrevive:</b> la entidad nombrada cambia, pero <b>la doctrina sobre centros de datos queda "
 "intacta</b> y se aplica a cualquier colocación.",

 'La <a href="https://www.esma.europa.eu/sites/default/files/2026-12/BoA-D-2026-3_Decision_InterXion_HeadQuarters_appeal_DORA.pdf" @L>decisión BoA-D-2026-3</a>, '
 'que es la fuente de todo lo anterior, y la '
 '<a href="https://www.esma.europa.eu/press-news/esma-news/joint-board-appeal-dismisses-interxion-headquarters-bvs-appeal-against-esas" @L>nota conjunta</a> '
 'del 22 de diciembre. La '
 '<a href="https://www.eba.europa.eu/sites/default/files/2026-12/06450422-44da-4ea2-893a-2326c9797c89/List%20of%20CTPPs.pdf" @L>lista de proveedores críticos</a>, '
 'donde se lee la sustitución. Y el '
 '<a href="https://publications.europa.eu/resource/celex/32024R1502" @L>Reglamento Delegado (UE) 2024/1502</a>, '
 'el de los criterios de designación.',

 "<b>Precisión sobre una fecha que este boletín venía dando corta:</b> decíamos que la lista se ancla el <b>18 de "
 "noviembre de 2025</b>, y son tres fechas distintas. "
 "<b>Las tres, del expediente:</b> la <b>decisión</b> de designación es del <b>11 de noviembre</b>, la "
 "<b>vigilancia</b> surte efecto el <b>17</b> y el <b>18</b> es la fecha de <b>publicación de la lista</b>. "
 "<b>Defecto de cita que sigue en la fuente:</b> la página de vigilancia de la autoridad bancaria cita el "
 "artículo <b>31(8)</b> y el propio documento de la lista cita el <b>31(9)</b>, que es el correcto. "
 "<b>Criterio del boletín:</b> se cita el del documento.",

 {"cli": ["fin", "tic"],
  "viene":
   "<b>Designación de 2025:</b> las tres autoridades europeas designaron por primera vez proveedores terceros "
   "críticos de TIC el <b>11 de noviembre de 2025</b>, con vigilancia efectiva desde el <b>17 de noviembre</b> y "
   "lista publicada el <b>18</b>. "
   "<b>Recurso de febrero:</b> uno de los designados recurrió el <b>14 de febrero de 2026</b>, y la Sala tardó "
   "<b>289 días</b> en resolver. "
   "<b>Estado de la lista hoy:</b> <b>19 proveedores</b> designados en la lista anual del <b>16 de diciembre de "
   "2026</b>, con la autoridad bancaria como vigilante principal."}),

("fin", "Supervisión bancaria · Ciberincidentes · Unión Europea", True,
 "Una miembro del Consejo de Supervisión del Banco Central Europeo cuenta que los ciberincidentes que le "
 "notifican los bancos <b>se han duplicado en 2026, de 45 a 90</b>, y que la revisión de los planes de "
 "ciberseguridad <b>sigue abierta</b>",

 "<b>Pieza publicada:</b> entrevista de <b>Anneli Tuominen</b>, miembro del Consejo de Supervisión, publicada el "
 "<b>21 de diciembre de 2026</b> y <b>realizada el 14</b>, según declara el propio documento. "
 "<b>Cifra principal:</b> los ciberincidentes notificados al Banco Central Europeo por los bancos pasan de "
 "<b>45 a 90</b> en 2026, con un pico marcado en el segundo semestre. "
 "<b>Cifra de terceros:</b> en torno al <b>40 por ciento</b> de todos los incidentes <b>operativos</b> "
 "notificados tiene origen en proveedores terceros. "
 "<b>Ejemplos que nombra:</b> las caídas de los servicios en la nube de Google en octubre y de Microsoft en "
 "noviembre. "
 "<b>Caso con importe:</b> cita una pérdida de <b>118 millones de euros</b> en Crédit Mutuel Arkéa, con "
 "combinación de pericia técnica, inteligencia artificial y criptoactivos. "
 "<b>Estado de la carta de julio:</b> sobre los planes de acción de ciberseguridad que el Banco pidió con plazo "
 "de octubre, dice que <b>siguen revisándolos</b> y que el panorama «sigue siendo desigual». "
 "<b>Línea supervisora que conviene leer entera:</b> sostiene que un banco debe mantener provisión de emergencia "
 "para servicios críticos como los pagos, aunque <b>pueda ser necesario suspender algunos servicios</b>. "
 "<b>Petición institucional:</b> pide una <b>autoridad europea específica para ciberataques sistémicos</b> y "
 "admite que la idea «no ha tenido mucho apoyo» hasta ahora. "
 "<b>Exposición a centros de datos:</b> cifra en <b>62.000 millones de euros</b>, el <b>1,2 por ciento</b> del "
 "crédito a empresas, la exposición directa de la banca europea a empresas relacionadas con inteligencia "
 "artificial, con <b>inspecciones in situ a principios de 2027</b>.",

 "<b>Dato con denominador, que es lo escaso:</b> «de 45 a 90» es una serie comparable, y eso lo hace citable en "
 "un consejo de administración de una forma en que no lo es un porcentaje suelto. "
 "<b>Para el expediente de terceros:</b> el 40 por ciento de origen en proveedores es el argumento directo para "
 "el capítulo de riesgo de terceros de DORA. "
 "<b>Lo que anticipa de supervisión:</b> las inspecciones in situ de principios de 2027 sobre exposición a "
 "centros de datos son un aviso de dónde va a mirar el supervisor. "
 "<b>Discrepancia que hay que resolver antes de reimprimir:</b> la edición 017 publicó «el 40 por ciento de los "
 "<b>incidentes graves notificados</b>», y aquí se dice «todos los incidentes <b>operativos</b>». "
 "<b>No es el mismo denominador:</b> la cifra coincide y la base no, de modo que o una de las dos atribuciones "
 "está mal citada o son dos mediciones distintas. "
 "<b>Criterio hasta aclararlo:</b> este boletín usa a partir de hoy el denominador de esta entrevista, que es "
 "fuente directa y fechada. "
 "<b>Cautela de género:</b> es una entrevista, no un acto ni un informe supervisor, y las opiniones "
 "institucionales que contiene no son medidas.",

 'La <a href="https://www.bankingsupervision.europa.eu/press/interviews/date/2026/html/ssm.in261221~7ac61f793e.en.html" @L>entrevista completa</a> '
 'en el canal del Mecanismo Único de Supervisión, donde constan las dos fechas. Y la '
 '<a href="https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.pr261221_1~3342f1c4a1.en.html" @L>actualización '
 'de la estrategia macroprudencial</a> del mismo 21 de diciembre, que mete por primera vez las ciberamenazas y '
 'la dependencia de proveedores comunes en ese lenguaje.',

 "<b>Dato de método:</b> los índices por fecha del Banco Central Europeo <b>devuelven cáscara</b>, con código "
 "200 y solo los filtros; los canales que funcionan son los de notas, publicaciones y discursos, y el de "
 "discursos del propio banco da <b>404</b>. "
 "<b>Lo que no se ha podido comprobar:</b> la discrepancia entre el índice y el título del Boletín de "
 "Supervisión, porque <b>no hay número nuevo</b> en la ventana.",

 {"cli": ["fin"],
  "viene":
   "<b>Carta de julio de 2026:</b> el Banco Central Europeo escribió a los consejeros delegados pidiendo planes "
   "de acción de ciberseguridad, con plazo de <b>31 de octubre de 2026</b>. "
   "<b>Seguimiento que este boletín abrió en la edición 012:</b> desde entonces no ha habido producto formal, y "
   "a día de hoy la revisión sigue abierta sin documento público. "
   "<b>Prioridades vigentes:</b> las de supervisión para 2027 a 2029 son las del <b>19 de noviembre de 2026</b> "
   "y no se han tocado."}),

("fin", "Pagos · Datos de tarjeta · Italia", True,
 "Una procesadora de pagos italiana reconoce el robo de datos de tarjeta de <b>unas 42.000 transacciones</b>, "
 "con <b>código de seguridad incluido</b> en algunos casos, cuatro días después del aviso del Banco de España "
 "sobre un caso español",

 "<b>Declaración de la entidad:</b> Nexi detectó el <b>10 de diciembre</b> un acceso no autorizado a uno de sus "
 "sistemas y ha determinado «con alto grado de certeza» que se robaron datos de transacciones de pago, "
 "<b>incluidos datos de tarjeta</b>. "
 "<b>Fecha de conocimiento público:</b> <b>21 de diciembre de 2026</b>, por entrada en su propio sitio. "
 "<b>Cifra y su procedencia:</b> datos de tarjeta de <b>unas 42.000 transacciones</b>, declarado por la propia "
 "entidad el <b>25 de diciembre</b>. "
 "<b>Lo que también se llevó:</b> en un número limitado de casos el <b>código de seguridad</b> de la tarjeta y, "
 "en un número aún menor, datos de contacto. "
 "<b>Matiz que pone la entidad:</b> con autenticación reforzada por aplicación y biometría, conocer esos datos "
 "<b>no basta</b> para completar las operaciones sujetas a esos protocolos. "
 "<b>Lo que ese matiz no dice:</b> no afirma que <b>todas</b> las transacciones afectadas estuvieran sujetas a "
 "esos controles. "
 "<b>Obligaciones declaradas:</b> notificó al <b>Garante italiano</b> y a las <b>redes de pago</b>, para que "
 "trabajen con los bancos emisores en salvaguardas adicionales. "
 "<b>Lo que no dice:</b> no revela cuántas tarjetas ni cuántos clientes, no dice qué sistema se vulneró y <b>no "
 "declara el vector</b>.",

 "<b>Gemelo europeo de un caso español:</b> es el mismo supuesto que la pasarela española de pagos, cuatro días "
 "después, pero con <b>código de seguridad declarado</b>, cosa que allí no se declaró. "
 "<b>Lo que arrastra del aviso del Banco de España:</b> el criterio del <b>16 de diciembre</b> a las emisoras de "
 "tarjetas se aplica igual, y en especial que <b>no haber detectado fraude no basta</b> para ahorrarse el aviso "
 "al titular. "
 "<b>Dimensión de la entidad:</b> opera en más de veinticinco países y gestiona del orden de <b>140 millones de "
 "tarjetas</b>, también para bancos que emiten con marca propia. "
 "<b>Pregunta concreta para un cliente emisor:</b> si alguna de tus tarjetas se procesa por esa entidad, pide "
 "por escrito si están entre las 42.000 transacciones y si hay código de seguridad afectado. "
 "<b>Límite del dato:</b> 42.000 son <b>transacciones</b>, no tarjetas ni personas, y confundirlo infla la cifra "
 "sin fuente. "
 "<b>Laguna declarada:</b> <b>no se ha localizado</b> la dirección de la entrada en el canal propio de la "
 "entidad, de modo que su literal consta por transcripción de dos medios.",

 'La <a href="https://www.reuters.com/legal/government/hackers-stole-payment-data-cyber-incident-italys-nexi-company-blog-says-2026-12-25/" @L>pieza de agencia</a> '
 'con la cifra declarada el 25 de diciembre, y el '
 '<a href="https://en.ilsole24ore.com/art/nexi-has-detected-unauthorised-access-to-one-of-our-systems-AJO0GvwC" @L>literal '
 'reproducido</a> de la declaración de la entidad. Las '
 '<a href="https://www.bde.es/f/webbe/GAP/Secciones/SalaPrensa/NotasInformativas/26/presbe2026-120.pdf" @L>orientaciones '
 'del Banco de España</a> del 16 de diciembre, que son el criterio aplicable. Y la '
 '<a href="#i-nexi" @L>ficha del registro</a>, con las etiquetas de confirmación.',

 "<b>Procedencia de la cifra:</b> las 42.000 transacciones las da <b>la entidad</b>, no un regulador ni un "
 "tercero, y así va etiquetada en el registro. "
 "<b>Lo que no consta:</b> ni el Garante italiano ni ninguna otra autoridad ha publicado nada sobre el caso a "
 "28 de diciembre.",

 {"cli": ["fin"],
  "viene":
   "<b>Antecedente español de diciembre:</b> el <b>16 de diciembre de 2026</b> el Banco de España publicó "
   "orientaciones a las emisoras de tarjetas a raíz del incidente de la pasarela española de pagos y de la "
   "posible exposición de datos de tarjeta. "
   "<b>Preceptos invocados:</b> el <b>artículo 19.3 de DORA</b> y el <b>artículo 34</b> del Reglamento General de "
   "Protección de Datos, y esperaba clasificación del incidente conforme al artículo 18 de DORA. "
   "<b>Obligación menos citada de aquel documento:</b> conservar <b>registro de la fecha</b> en que se conoció la "
   "afectación y de los motivos para informar o no a cada titular."}),

("fin", "TIBER-ES · Pruebas de penetración · España", False,
 "La guía española de pruebas basadas en amenazas sigue <b>congelada en enero de 2022</b> y sigue diciendo que "
 "someterse es <b>voluntario</b>, dos años después de que DORA lo hiciera obligatorio para algunas entidades",

 "<b>Comprobación realizada:</b> la guía de implantación de TIBER-ES declara en su portada <b>enero de 2022</b> y "
 "la cabecera del fichero da como última modificación el <b>17 de enero de 2022</b>. "
 "<b>Antigüedad del documento:</b> <b>1.806 días</b> sin tocarse a fecha de esta edición. "
 "<b>Texto vigente de la página:</b> que cualquier institución puede someterse a una prueba TIBER-ES "
 "<b>de manera voluntaria</b>. "
 "<b>Lo que no menciona:</b> ni una referencia a las pruebas de penetración dirigidas por amenazas obligatorias "
 "del <b>artículo 26 de DORA</b>, ni al <b>Reglamento Delegado (UE) 2025/1190</b>. "
 "<b>Resto de la ventana:</b> cero notas del Banco de España sobre ciberseguridad, cero circulares nuevas y cero "
 "movimiento en el marco, del 21 al 27 de diciembre.",

 "<b>Efecto sobre una entidad designada:</b> que el documento nacional de referencia no refleja el régimen "
 "obligatorio, de modo que el alcance y la metodología hay que sacarlos <b>del reglamento delegado</b> y no de "
 "la guía. "
 "<b>Efecto en el pliego:</b> al redactar el pliego de un equipo rojo regulatorio, porque la guía de 2022 describe un "
 "ejercicio voluntario con otro encaje de responsabilidades. "
 "<b>Cautela necesaria:</b> que la guía no esté actualizada <b>no significa</b> que el Banco de España no esté "
 "aplicando el régimen europeo, solo que no lo ha publicado ahí. "
 "<b>Lo que sí es un hecho:</b> la fecha del documento y la del fichero, que se comprueban en un minuto.",

 'La <a href="https://www.bde.es/wbe/es/punto-informacion/contenidos/normativa-guias-recomendaciones/tiber-es/" @L>página '
 'del marco TIBER-ES</a> y su '
 '<a href="https://www.bde.es/f/webbde/INF/MenuHorizontal/Servicios/TIBER-ES/Guia_implantacion_Tiber.pdf" @L>guía '
 'de implantación</a>, con su fecha de portada. Y el '
 '<a href="https://publications.europa.eu/resource/celex/32025R1190" @L>Reglamento Delegado (UE) 2025/1190</a>, '
 'que es el que fija de verdad los requisitos.',

 "<b>Método de medición:</b> por la fecha declarada en el cuerpo del documento y por la cabecera de "
 "última modificación del fichero, que coinciden.",

 {"cli": ["fin"]}),
]

# ─────────────────── 04. NORMAS Y MARCOS DE REFERENCIA ───────────────────
ITEMS += [

("std", "Reglamento de IA · Norma armonizada · Unión Europea", True,
 "La <b>primera norma armonizada</b> del Reglamento de IA lleva en el Diario Oficial <b>desde el 14 de octubre</b>, "
 "da presunción de conformidad y es de <b>sistema de gestión de la calidad</b>, es decir, del artículo 17",

 "<b>Acto que la publica:</b> la <b>Decisión de Ejecución (UE) 2026/2274</b> de la Comisión, de <b>12 de octubre "
 "de 2026</b>, publicada en el Diario Oficial serie L el <b>14 de octubre de 2026</b>. "
 "<b>Norma citada en su anexo:</b> la <a href=\"https://jtc21.eu/en-18286-becomes-the-first-harmonised-standard-under-the-eu-ai-act/\"><b>EN 18286:2026</b></a>, «Inteligencia artificial, sistema de gestión de la "
 "calidad para los fines reglamentarios de la Ley de IA de la Unión». "
 "<b>Texto del artículo 1:</b> que la referencia de esa norma armonizada, elaborada en apoyo del Reglamento "
 "(UE) 2024/1689, <b>se publica en el Diario Oficial</b>. "
 "<b>Origen del encargo:</b> de la petición de normalización <b>C(2025) 3871, de 23 de junio de 2025</b>, "
 "a los organismos europeos de normalización sobre sistemas de IA de alto riesgo. "
 "<b>Efecto jurídico, por el considerando 6:</b> la conformidad con una norma armonizada da <b>presunción de "
 "conformidad desde la fecha de publicación</b> de la referencia. "
 "<b>Precepto con el que conecta:</b> con el <b>artículo 40</b> del Reglamento de IA, que es el que establece esa "
 "presunción. "
 "<b>Base de la decisión:</b> el artículo 10, apartado 6, del Reglamento (UE) 1025/2012 de normalización "
 "europea.",

 "<b>Presunción de conformidad, en claro:</b> si sigues esta norma, se da por hecho que cumples esa parte de la ley. "
 "Quien diga lo contrario tiene que demostrarlo. Se parece a pasar la ITV. "
 "<b>Lo que no es:</b> inmunidad. Si aparece un fallo real, te pueden sancionar igual. "
 "<b>Si fabricas una IA de alto riesgo:</b> monta tu sistema de calidad, el del artículo 17, con esta norma. Puedes usar "
 "otro, pero entonces te toca a ti demostrar que vale. "
 "<b>Si ya tienes ISO 9001 o ISO/IEC 42001:</b> no empiezas de cero. La norma trae tablas que la comparan con las dos. "
 "<b>Lo que no cubre:</b> riesgos, datos, supervisión humana y ciberseguridad. Para esas partes <b>todavía no hay "
 "norma reconocida</b>. "
 "<b>Nos equivocamos en la edición 018:</b> dijimos el 21 de diciembre que no había ninguna norma de este tipo en el "
 "Diario Oficial. Llevaba allí desde el 14 de octubre.",

 'La <a href="https://publications.europa.eu/resource/celex/32026D2274" @L>Decisión de Ejecución (UE) '
 '2026/2274</a> en español, con su anexo y su considerando 6, que es donde está el efecto jurídico. El '
 '<a href="https://publications.europa.eu/resource/celex/32024R1689" @L>Reglamento (UE) 2024/1689</a>, para leer '
 'los artículos 17 y 40. Y el '
 '<a href="https://publications.europa.eu/resource/celex/32012R1025" @L>Reglamento (UE) 1025/2012</a>, el de la '
 'normalización europea. El comité que la hizo la explica gratis, en inglés: '
 '<a href="https://jtc21.eu/en-18286-becomes-the-first-harmonised-standard-under-the-eu-ai-act/" @L>qué cubre la '
 'EN 18286</a>. El texto de la norma es de pago.',

 "<b>Cuidado con el nombre:</b> es una norma <b>EN</b> del sistema europeo de normalización, no una ISO, y no "
 "tiene equivalente ISO publicado con ese número. "
 "<b>Normas que vienen detrás:</b> el comité europeo JTC 21 prepara las de gestión de riesgos, evaluación de la "
 "conformidad, datos, sesgos, registro de actividad, transparencia, supervisión humana, exactitud, robustez y "
 "ciberseguridad. Varias se están rehaciendo tras la consulta pública. "
 "<b>Números nuevos:</b> en noviembre cambió la numeración. Ciberseguridad, por ejemplo, pasa a ser la EN 18229-8. "
 "Si ves otra lista, mira su fecha.",

 {"cli": ["tic", "adm", "san"],
  "viene":
   "<b>Petición de 2025:</b> la Comisión encargó a los organismos europeos de normalización, por decisión de "
   "<b>23 de junio de 2025</b>, las normas de apoyo a los sistemas de IA de alto riesgo. "
   "<b>Fallo anterior:</b> durante más de un año no se publicó ninguna referencia, y de ahí la afirmación "
   "repetida de que no había norma armonizada. "
   "<b>Cambio del 14 de octubre de 2026:</b> la publicación de la referencia de la primera, que es el hecho "
   "que da la presunción de conformidad."}),

("std", "ISO/IEC · Consultas cerradas · Normalización", False,
 "El subcomité de seguridad de la información cerró <b>cuatro consultas en plena Navidad</b>, entre ellas la de "
 "<b>verificación de edad</b>, y en gestión de IA no se movió nada",

 "<b>Alcance del barrido:</b> las <b>157 fichas</b> del catálogo del subcomité de gestión de inteligencia "
 "artificial y de los documentos en desarrollo del de seguridad de la información, una a una, que es la única "
 "vía con fechas. "
 "<b>Eventos en la ventana:</b> cinco, todos del subcomité de seguridad de la información y <b>todos de cierre "
 "de periodo de comentarios</b>. "
 "<b>Los dos cierres del 27 de diciembre:</b> la <b>ISO/IEC 27566-2</b>, de sistemas de verificación de edad, y "
 "la <b>ISO/IEC TS 27568</b>, de seguridad y privacidad de gemelos digitales. "
 "<b>Los dos del 26 de diciembre:</b> la <b>ISO/IEC 25456</b>, de detección de ataques por inyección de datos "
 "biométricos, y la <b>ISO/IEC 27505</b>, de privacidad en interfaces cerebro ordenador. "
 "<b>El quinto, del 22 de diciembre:</b> el borrador de trabajo de la <b>ISO/IEC 7709</b> sobre tratamiento de "
 "datos de múltiples fuentes. "
 "<b>Gestión de IA:</b> <b>cero eventos</b> en la ventana en las 94 fichas de ese subcomité. "
 "<b>Las normas de cabecera, sin movimiento:</b> la 27001, la 42001, la 42005 y la 42006 siguen en etapa de "
 "publicada y sin revisión sistemática iniciada.",

 "<b>Efecto del cierre:</b> que el texto queda fijado y <b>ya no admite comentario</b>, de modo que "
 "quien quería influir en la 27566-2 de verificación de edad ha perdido la ventana. "
 "<b>Razón del foco:</b> porque es la que va a dar la referencia técnica de verificación de edad que "
 "después exigirán por su lado las normas europeas de servicios digitales. "
 "<b>Para un cliente que esté montando verificación de edad:</b> conviene pedir ya el borrador al organismo "
 "nacional de normalización, porque el contenido técnico está cerrado. "
 "<b>Cautela de calendario:</b> cerrar comentarios <b>no es publicar</b>, y entre una cosa y otra suele pasar "
 "cerca de un año. "
 "<b>Dato fijado que conviene repetir:</b> la <b>ISO/IEC 27028:2026</b> sí está publicada, con etapa final el "
 "<b>11 de noviembre de 2026</b>, 19 páginas, y si una fuente dice lo contrario la equivocada es ella.",

 'Las fichas de catálogo de la <a href="https://committee.iso.org/standard/90011" @L>ISO/IEC 27566-2</a>, la '
 '<a href="https://committee.iso.org/standard/80400" @L>ISO/IEC TS 27568</a>, la '
 '<a href="https://committee.iso.org/standard/90473" @L>ISO/IEC 25456</a> y la '
 '<a href="https://committee.iso.org/standard/90717" @L>ISO/IEC 27505</a>, que es donde están las fechas de '
 'etapa. Y la de la <a href="https://committee.iso.org/standard/61007" @L>ISO/IEC 27028:2026</a>, ya publicada.',

 "<b>Aviso de método actualizado:</b> las fichas del espejo del catálogo <b>ya devuelven redirección</b> con "
 "cuerpo vacío, de modo que sin seguir la redirección se pierde la ficha entera. "
 "<b>Trampa que no se reproduce por esa vía:</b> con redirección seguida y cabeceras de navegador, la dirección "
 "por número de ficha resuelve a la norma correcta. "
 "<b>Alcance declarado del barrido:</b> del subcomité de seguridad de la información solo se han recorrido sus "
 "documentos <b>en desarrollo</b>, de modo que un cambio de etapa sobre una norma ya publicada no se habría "
 "visto.",

 {"cli": ["tic", "san"]}),
]

# ──────────── 05. REGLAMENTO DE IA, DATOS Y SANCIONES ────────────
ITEMS += [

("ai", "Espacio controlado de pruebas · Alto riesgo · Unión Europea", True,
 "El Supervisor Europeo de Protección de Datos publica el <b>informe de salida</b> del primer espacio controlado "
 "de pruebas de IA y entrega <b>plantillas reutilizables</b>, con un sistema de <b>selección de personal</b> como "
 "cobaya",

 "<b>Documento publicado:</b> el informe de salida del proyecto piloto de espacio controlado de pruebas de IA del "
 "Supervisor Europeo de Protección de Datos, con fecha declarada por el propio documento de <b>21 de diciembre "
 "de 2026</b>. "
 "<b>Base jurídica del ejercicio:</b> el <b>artículo 57.3</b> del Reglamento de IA, que es la primera vez que se "
 "lleva a la práctica. "
 "<b>Participante:</b> la <b>Comisión Europea</b>, con su aplicación de emparejamiento de empleo, un sistema "
 "de apoyo a reclutadores clasificado de <b>alto riesgo por el anexo III, punto 4.a)</b>. "
 "<b>Duración:</b> <b>nueve meses</b>, de marzo a noviembre de 2026. "
 "<b>Doble papel del supervisor:</b> actuó a la vez como <b>autoridad de vigilancia del mercado</b> del "
 "Reglamento de IA y como autoridad de control de protección de datos de las instituciones europeas. "
 "<b>Cinco líneas de trabajo:</b> sesgos del artículo 10, sistema de gestión de riesgos del artículo 9, "
 "supervisión humana de los artículos 14 y 26.2, <b>evaluación de impacto en derechos fundamentales</b> del "
 "artículo 27 y protección de datos. "
 "<b>Entregables que se pueden reutilizar:</b> una <b>plantilla de política de supervisión humana</b> del "
 "artículo 14 hecha por el supervisor, y del participante una metodología de prueba de sesgos contrafactual, una "
 "plantilla de registro de riesgos y <b>dos borradores de evaluación de impacto</b>. "
 "<b>Primer problema que nombra:</b> parte de la documentación estaba sin terminar, porque los "
 "requisitos de alto riesgo <b>aún no son aplicables</b> y faltaban normas armonizadas en que apoyarlos. "
 "<b>Segundo problema:</b> el participante era a la vez proveedor y responsable del despliegue, de modo "
 "que costaba separar y aplicar los dos conjuntos de obligaciones. "
 "<b>Tercer problema:</b> la dificultad de encontrar <b>base jurídica para tratar currículos reales</b> con fines de prueba.",

 "<b>Lo que esto le da a un consultor:</b> el primer relato público y firmado por una autoridad de cómo se "
 "construye un expediente de alto riesgo <b>mientras se construye</b>, con plantillas que se pueden adaptar. "
 "<b>Importancia del caso de uso:</b> la selección de personal del anexo III es <b>el primer supuesto de alto "
 "riesgo</b> con el que se va a topar la mediana empresa española. "
 "<b>Lección de organización, dicha por el supervisor:</b> trabajar en silos <b>no funciona</b>, porque los "
 "requisitos de alto riesgo están muy interrelacionados y dan resultados no concluyentes. "
 "<b>Lección de datos:</b> hay que meter a la autoridad de protección de datos <b>desde el principio</b> cuando "
 "hay datos personales, y hacer una comprobación de preparación antes de empezar. "
 "<b>El cuello de botella que señala:</b> la <b>base jurídica para probar con datos personales reales</b>, que es "
 "justo donde se atasca cualquier piloto de un cliente. "
 "<b>Límites que el propio informe se pone:</b> <b>no hubo evaluación general de conformidad</b> del sistema, ni "
 "con el Reglamento de IA ni con la norma de protección de datos, y varios aspectos quedaron sin conclusión. "
 "<b>Y uno institucional:</b> un espacio controlado del artículo 57.3 sigue siendo una <b>posibilidad</b> para "
 "ese supervisor, no una obligación.",

 'El <a href="https://www.edps.europa.eu/data-protection/our-work/publications/reports/2026-12-21-edps-ai-regulatory-sandbox-pilot-project-exit-report-regulatory-learnings-and-preliminary-recommendations" @L>informe '
 'de salida</a>, con su fecha y sus entregables. El '
 '<a href="https://publications.europa.eu/resource/celex/32024R1689" @L>Reglamento (UE) 2024/1689</a>, para los '
 'artículos 9, 10, 14, 27 y 57. Y el '
 '<a href="https://publications.europa.eu/resource/celex/32026R2487" @L>Reglamento de Ejecución (UE) '
 '2026/2487</a>, de 10 de noviembre de 2026, que fija las reglas de los espacios controlados.',

 "<b>Trampa de fecha evitada:</b> el informe es del <b>21 de diciembre</b> y la nota de prensa que lo anuncia es "
 "del <b>22</b>, de modo que publicarlo como del 22 sería fechar por el listado y no por el documento. "
 "<b>Segundo documento del mismo supervisor en la ventana:</b> el <b>Dictamen 44/2026</b>, de <b>22 de diciembre "
 "de 2026</b>, sobre la refundición del reglamento de la guardia europea de fronteras y costas. "
 "<b>Trampa de nombre de fichero, de regalo:</b> el fichero de su nota de prensa empieza por «2026_11» y el "
 "documento es de diciembre: <b>el nombre del fichero no es fecha</b>.",

 {"cli": ["adm", "tic", "san"],
  "viene":
   "<b>Definición del espacio controlado:</b> un entorno en el que una autoridad acompaña a un proveedor "
   "mientras desarrolla un sistema de IA, con reglas fijadas por el <b>Reglamento de Ejecución (UE) 2026/2487, "
   "de 10 de noviembre de 2026</b>. "
   "<b>Antecedente de este piloto:</b> el supervisor europeo lo arrancó en <b>marzo de 2026</b> con la propia "
   "Comisión como participante, y duró hasta noviembre. "
   "<b>Situación en España:</b> la agencia española de supervisión de la IA está financiando capacidad técnica "
   "para su propio espacio controlado, según el convenio que aprobó el 21 de diciembre de 2026."}),

("ai", "AESIA · Capacidad de evaluación · España", False,
 "La agencia española de supervisión de la IA aprueba un convenio de <b>480.000 euros</b> para construir "
 "capacidad de evaluación de modelos, y sigue <b>sin poder imponer una sola multa</b>",

 "<b>Objeto del acuerdo:</b> el Consejo Rector de la Agencia Española de Supervisión de la Inteligencia Artificial "
 "refrendó <b>el lunes 21 de diciembre de 2026</b> un convenio con la Universidade de Santiago de Compostela. "
 "<b>Fecha del anuncio:</b> por nota propia del <b>22 de diciembre de 2026</b>, que es la fecha que lleva el "
 "cuerpo del documento. "
 "<b>Importe y reparto:</b> <b>480.000 euros</b> en total, de los que <b>300.000</b> los pone la agencia y "
 "<b>180.000</b> el centro de investigación en especie, como dedicación de personal. "
 "<b>Duración:</b> <b>dos años</b>, ejecutado a través del centro singular de investigación en tecnologías "
 "inteligentes de esa universidad. "
 "<b>Cuatro líneas:</b> alfabetización en IA con foco en sanitario y jurídico; apoyo al laboratorio de ideas y "
 "al <b>espacio controlado de pruebas</b>; <b>evaluación de grandes modelos de lenguaje</b> en sesgos, derechos "
 "fundamentales, cultura y desinformación; y una herramienta de análisis de contenido generado con IA.",

 "<b>Respuesta a la pregunta del cliente:</b> a <b>¿quién en España puede mirar mi modelo?</b> la respuesta hoy "
 "es que la agencia puede <b>evaluar y acompañar</b>, no sancionar. "
 "<b>Lo que sigue sin existir:</b> el régimen sancionador nacional del Reglamento de IA, porque el expediente de "
 "la ley orgánica que se lo daba figura <b>concluido y caducado desde el 6 de octubre de 2026</b>. "
 "<b>Obstáculo constitucional:</b> el <b>artículo 86.1 de la Constitución</b> impide usar un real "
 "decreto-ley para esa materia, y la vía del proyecto de ley está cerrada hasta que haya Gobierno investido. "
 "<b>Dato de la ventana que lo refuerza:</b> se convalidaron <b>cinco reales decretos-leyes</b> el 22 de "
 "diciembre y <b>ninguno</b> toca esto. "
 "<b>Interés del convenio:</b> a quien quiera entrar en el espacio controlado español, porque conviene "
 "saber quién va a hacer la evaluación técnica. "
 "<b>Laguna declarada:</b> el expediente <b>121/000096 no se ha podido reverificar</b> esta semana, porque el "
 "registro de la Cámara devolvió acceso denegado. "
 "<b>Alcance de la afirmación:</b> solo que el dato fijado no se ha podido reconfirmar, no que haya cambiado ni "
 "que siga igual.",

 'La <a href="https://aesia.digital.gob.es/es/actualidad/20261222-aesia-reafirma-compromiso-innovacion-nuevo-convenio-colaboracion-usc" @L>nota '
 'de la agencia</a>, con el importe, el reparto y las cuatro líneas. Y el '
 '<a href="https://publications.europa.eu/resource/celex/32026R2487" @L>Reglamento de Ejecución (UE) '
 '2026/2487</a>, en el que se apoya la línea de espacio controlado.',

 "<b>Dos fechas que no se mezclan:</b> el acuerdo del Consejo Rector es del <b>lunes 21</b> y la nota es del "
 "<b>22</b>, porque el propio cuerpo dice «este lunes» y el 22 fue martes. "
 "<b>Aviso de dominio:</b> la dirección antigua de la agencia sirve el contenido de la nueva <b>sin fechas en el "
 "documento</b>, de modo que hay que ir a la dirección canónica o se pierde la datación.",

 {"cli": ["san", "adm", "tic"]}),
]

# ─────────────────── 06. AMENAZA Y EXPOSICIÓN ───────────────────
ITEMS += [

# ── PORTADA 2 ──────────────────────────────────────────────────────────────
("thr", "Controladores de frío · Explotación declarada · Industria", True,
 f"Otro fabricante de <b>controladores de frío</b> declara por escrito que su vulnerabilidad <b>se ha "
 f"explotado</b>, y el parche llevaba <b>{CAREL_PARCHE_DIAS} días publicado</b> cuando lo contó",

 f"<b>Aviso publicado:</b> CAREL publicó el <b>21 de diciembre de 2026 a las 16:00</b>, hora central europea, el "
 f"aviso de seguridad <b>26073</b>, actualizado a versión 1.1 el <b>22 de diciembre</b>. "
 f"<b>Productos afectados:</b> los supervisores <b>boss, boss one, boss micro y boss mini</b>, que son los equipos que "
 f"gobiernan y vigilan instalaciones de refrigeración y de climatización. "
 f"<b>Naturaleza del fallo:</b> una <b>cuenta de servicio privilegiada incorporada</b> al producto usa credenciales "
 f"<b>previsibles</b>, catalogado como uso de credenciales débiles. "
 f"<b>Identificador y gravedad:</b> <b>CVE-2026-149358</b>, con puntuación <b>9,3</b> de la versión 4.0 del "
 f"sistema de puntuación, calculada incluyendo métricas de amenaza. "
 f"<b>Capacidad que da:</b> obtener acceso administrativo al supervisor, leer los datos de supervisión y <b>cambiar "
 f"su configuración</b>, incluidos consignas, programaciones y alarmas, con posible interrupción de la "
 f"supervisión de las plantas. "
 f"<b>La frase que importa, y es del fabricante:</b> escribe que la explotación de esta vulnerabilidad <b>«se "
 f"observó en noviembre de 2026»</b> y que es consciente de que en algunos casos <b>ha sido explotada</b>. "
 f"<b>Reflejo en el vector:</b> en el propio vector de puntuación, cuyo valor de explotación está marcado "
 f"como <b>atacada</b>, que es el grado máximo. "
 f"<b>El dato que convierte esto en un asunto de gestión:</b> el parche existe desde el <b>10 de abril de "
 f"2026</b> para tres de los productos, y desde el <b>26 de mayo de 2026</b> para el cuarto. "
 f"<b>O sea, {CAREL_PARCHE_DIAS} días:</b> no era un parche ausente, era un parche <b>no aplicado</b>. "
 f"<b>Quienes lo han recogido:</b> el equipo de respuesta italiano con su alerta del <b>21 de diciembre</b> y "
 f"el equipo de respuesta francés con un aviso del <b>22 de diciembre</b>.",

 f"<b>Mitigación que el propio fabricante señala:</b> el riesgo <b>baja mucho</b> si el producto no es "
 f"directamente accesible desde internet y si se ha configurado siguiendo sus guías de seguridad. "
 f"<b>Razón de la noticia:</b> es el <b>mismo punto débil</b> que los tres avisos anteriores de esta "
 f"familia de equipos, y sigue siendo exposición y credenciales, no una cadena de fallos sofisticada. "
 f"<b>Vínculo que NO se establece:</b> ni el fabricante ni los dos equipos de respuesta que lo han recogido "
 f"relacionan esta vulnerabilidad con la campaña que este boletín sigue desde la edición 009. "
 f"<b>Y tampoco atribuyen:</b> nadie dice quién explotó qué, de modo que aquí no se atribuye. "
 f"<b>Ausencia que sí es publicable:</b> a <b>{FECHA_TXT}</b> esta vulnerabilidad <b>no está</b> en el catálogo "
 f"estadounidense de vulnerabilidades explotadas, pese a que el fabricante declara explotación. "
 f"<b>Ni en el catálogo europeo:</b> la base europea de vulnerabilidades tampoco la recoge como explotada, "
 f"comprobado por su propio buscador. "
 f"<b>Lectura para distribución e industria:</b> que un equipo que nadie considera "
 f"informático puede ser hoy el activo con la puntuación más alta de todo su inventario. "
 f"<b>Comprobación de log que recomienda el fabricante:</b> revisar los registros buscando <b>accesos "
 f"privilegiados inesperados</b>, en especial desde direcciones desconocidas, antes y después de actualizar. "
 f"<b>Advertencia del propio aviso:</b> un registro limpio <b>no descarta</b> un compromiso.",

 'El <a href="https://cmslr.carel.com/documents/d/global/202673_security_advisory" @L>aviso 26073 del '
 'fabricante</a>, seis páginas, que es donde están la frase de explotación, el vector y las fechas de los '
 'parches. El <a href="https://www.acn.gov.it/portale/csirt-italia/alert-e-bollettini" @L>alerta del equipo de '
 'respuesta italiano</a> del 21 de diciembre, y el '
 '<a href="https://www.cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-1750/" @L>aviso del equipo francés</a> del 22. Y la '
 '<a href="#i-refrigeracion" @L>ficha del registro</a> de la campaña del frío, abierta en la edición 009, para '
 'ver qué está vinculado y qué no.',

 "<b>Lectura de la puntuación:</b> el <b>9,3</b> incluye métricas de amenaza, de modo que es una puntuación con "
 "el estado real de explotación dentro y no solo la gravedad teórica. "
 "<b>Versión no afectada:</b> el propio aviso dice que la <b>serie 2.x</b> de esos productos no está afectada. "
 "<b>Laguna declarada de la semana:</b> el canal del fabricante danés de controladores <b>no se ha podido "
 "abrir</b>, con acceso denegado, de modo que las dos preguntas abiertas desde la edición 016 siguen sin "
 "respuesta. "
 "<b>Detalle de las altas:</b> si ha salido la versión 5.5.x prometida y si se ha retirado la opción de desactivar el modo "
 "estricto.",

 {"cli": ["ene", "adm", "tic"],
  "viene": ctx("frio-controladores") +
   " <b>Lo que este aviso añade:</b> es el primero de esta familia de equipos en el que <b>el propio "
   "fabricante</b> declara por escrito explotación observada, y no un equipo de respuesta nacional.",
  "hacer":
   "<b>Inventario que casi nadie tiene:</b> pide a mantenimiento la lista de supervisores de frío y de "
   "climatización con marca, modelo y versión, porque ese inventario suele vivir fuera del de sistemas. "
   "<b>Exposición a internet:</b> busca en tu perímetro los interfaces de gestión de esos equipos publicados, "
   "que es la condición que el propio fabricante dice que multiplica el riesgo. "
   "<b>Versión concreta:</b> comprueba si estás por debajo del paquete de servicio 1.15.0, y en el modelo mini "
   "por debajo de su corrección de mayo de 2026. "
   "<b>Registros antes de actualizar:</b> conserva y revisa los registros del equipo buscando accesos "
   "privilegiados desde direcciones desconocidas, tal como pide el aviso. "
   "<b>Contrato con el frigorista:</b> deja por escrito quién aplica el parche, porque estos equipos los "
   "gestiona por telemetría un mantenedor externo y ahí es donde se queda la actualización sin hacer. "
   "<b>Cuenta de servicio:</b> pregunta si existen más cuentas privilegiadas incorporadas de fábrica en el resto "
   "de tu equipamiento industrial, que es el patrón de fondo.",
  "grafico": {
   "titulo": "Un parche de abril contado en diciembre, en seis láminas",
   "fuente": "Elaboración del boletín con el aviso 26073 del fabricante y los avisos de los equipos de respuesta italiano y francés.",
   "laminas": [
    {"tipo": "portada", "icono": "frigorifico",
     "antetitulo": "Aviso propio · 21 de diciembre de 2026",
     "titulo": "La cuenta que venía de fábrica",
     "texto": "Una cuenta de servicio privilegiada con credenciales previsibles en los supervisores de "
              "refrigeración, y el fabricante dice que se ha explotado."},
    {"tipo": "recorrido", "titulo": "¿Por dónde pasa este fallo?", "paradas": [
       {"pieza": "internet", "nombre": "Internet",
        "texto": "El interfaz de gestión del supervisor, publicado a la red: es la condición que dispara el riesgo."},
       {"pieza": "controlador", "nombre": "El supervisor",
        "texto": "Una cuenta privilegiada de fábrica con credenciales previsibles da acceso administrativo."},
       {"pieza": "fabrica", "nombre": "La instalación",
        "texto": "Se pueden leer datos y cambiar consignas, programaciones y alarmas de la planta."},
       {"pieza": "tienda", "nombre": "El negocio",
        "texto": "Interrupción de la supervisión del frío y de la climatización, que es el daño material."},
       {"pieza": "empresa", "nombre": "Tu empresa",
        "texto": "Inventario de supervisores, nada de gestión abierta a internet y parche aplicado por contrato."}]},
    {"tipo": "cifras", "titulo": "El aviso, en tres números", "cifras": [
       ("9,3", "de puntuación, con amenaza incluida"),
       (str(CAREL_PARCHE_DIAS), "días entre el parche y el aviso"),
       ("4", "modelos de supervisor afectados", "boss, boss one, boss micro y boss mini")],
     "pie": "Las tres salen del aviso 26073 del propio fabricante."},
    {"tipo": "fechas", "titulo": "La cronología que incomoda", "fechas": [
       ("10 abr 2026", "Se publica el paquete de servicio que corrige el fallo."),
       ("26 may 2026", "Corrección para el cuarto modelo, el mini."),
       ("nov 2026", "El fabricante observa explotación de la vulnerabilidad."),
       ("21 dic 2026", "Publica el aviso, con identificador y puntuación."),
       ("22 dic 2026", "Lo recogen los equipos de respuesta italiano y francés.")]},
    {"tipo": "lista", "titulo": "¿Qué no dice el aviso?", "puntos": [
       "Quién explotó la vulnerabilidad: no hay atribución alguna.",
       "Cuántos equipos se vieron afectados ni en qué países.",
       "Que tenga relación con la campaña del frío de octubre.",
       "Y un registro limpio no descarta un compromiso, dice el propio aviso."]},
   ]},
 }),
]

ITEMS += [

("thr", "Gestor de impresión · Ataques con IA · Explotación dirigida", True,
 "El fabricante de un <b>gestor de impresión</b> adelanta el parche y pide sacar el servidor de internet, porque "
 "hay <b>explotación dirigida</b> con ataques de varios pasos <b>generados con inteligencia artificial</b>",

 "<b>Publicación:</b> el equipo de respuesta francés abrió la alerta <b>CERTFR-2026-ALE-025</b> el "
 "<b>24 de diciembre de 2026</b>, y el fabricante publicó su propio aviso ese mismo día. "
 "<b>Producto afectado:</b> PaperCut NG y MF, el gestor de impresión corporativa. "
 "<b>Declaración del fabricante:</b> que se están desarrollando y usando contra ese producto <b>ataques complejos "
 "de varios pasos generados con inteligencia artificial</b>, y que es consciente de <b>explotación dirigida</b> "
 "de servidores alcanzables desde internet. "
 "<b>Fuentes de su información:</b> con grupos de inteligencia de seguridad y con el laboratorio de "
 "investigación de seguridad de Anthropic. "
 "<b>Lo que falta:</b> <b>identificador CVE asignado</b>, de modo que la vulnerabilidad no tiene aún "
 "número público. "
 "<b>Parche:</b> versiones <b>26.0.8 y 25.0.15</b>, con publicación anunciada para el <b>29 de diciembre</b> en "
 "horario australiano, es decir, el <b>28 de diciembre a las 23:00</b> en hora universal. "
 "<b>Medida mientras tanto:</b> sacar el servidor de internet. "
 "<b>Motivo del adelanto, en palabras del fabricante:</b> que el ataque está <b>deliberadamente programado para "
 "esta época del año</b>, aprovechando la poca dotación de personal. "
 "<b>Dato técnico que da:</b> que en <b>24 a 48 horas</b> hay automatismos haciendo ingeniería inversa de los "
 "parches y convirtiéndolos en armas.",

 "<b>Valor del caso:</b> es un fabricante poniendo por escrito que el calendario del "
 "atacante <b>se ajusta al calendario de vacaciones de la víctima</b>, y eso es un argumento de guardias, no de "
 "parcheo. "
 "<b>Coincidencia que refuerza el punto:</b> es exactamente la séptima de las ocho medidas que la Agencia "
 "Española de Protección de Datos publicó el <b>21 de diciembre</b>, la de garantizar detección y respuesta "
 "durante las vacaciones. "
 "<b>Ventana de parcheo que se encoge:</b> si en 24 a 48 horas hay automatismos armando el parche, la ventana "
 "entre publicar la corrección y sufrir el ataque <b>deja de medirse en semanas</b>. "
 "<b>Medida sin parche:</b> la medida que el propio fabricante da es sacar el servidor de internet, "
 "y es aplicable hoy sin esperar a nada. "
 "<b>Cautela importante:</b> la atribución a ataques generados con IA <b>la hace el fabricante</b>, no una "
 "autoridad, y no hay informe técnico público que la respalde. "
 "<b>Segunda cautela:</b> sin identificador asignado <b>no se puede cribar</b> por catálogo ni por escáner, y eso "
 "es un problema práctico de inventario. "
 "<b>Dato de contexto:</b> es el segundo ataque asistido con IA contra ese mismo producto en pocos meses, según "
 "el propio fabricante.",

 'La <a href="https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-025/" @L>alerta CERTFR-2026-ALE-025</a> del '
 '24 de diciembre y el aviso del propio fabricante en su '
 '<a href="https://www.papercut.com/kb/Main/SecurityBulletins/" @L>página de boletines de seguridad</a>, que es '
 'donde constan las versiones y la hora de publicación del parche.',

 "<b>Esta entrada cambia sola:</b> el parche estaba anunciado para el 28 de diciembre a las 23:00 en hora "
 "universal, de modo que al leer esto puede existir ya, y con él su identificador. "
 "<b>Recomendación de lectura:</b> comprobar la página de boletines del fabricante antes de actuar, porque es la "
 "única que va a llevar el número definitivo.",

 {"cli": "todos",
  "viene":
   "<b>Precedente de agosto de 2026:</b> el mismo producto sufrió un ataque asistido con inteligencia artificial, "
   "según declara el propio fabricante en este aviso. "
   "<b>Aviso europeo de diciembre:</b> el <b>18 de diciembre de 2026</b> la agencia europea de ciberseguridad, la "
   "red de equipos de respuesta y la oficina europea de policía firmaron que los marcos ofensivos con IA <b>ya se "
   "han usado en la Unión</b>. "
   "<b>Aportación del caso:</b> es la primera pieza posterior en la que <b>un fabricante concreto</b> "
   "lo dice sobre su propio producto y con fecha."}),

("thr", "Entrega de parches · Hyper-V · Microsoft", True,
 "Durante <b>quince días</b> el parche de una vulnerabilidad crítica <b>con explotación confirmada</b> no se "
 "ofreció a los sistemas Hyper-V, y el fabricante lo reconoce en una revisión del <b>23 de diciembre</b>",

 "<b>Publicación:</b> la revisión <b>2.2</b> del aviso de <b>CVE-2026-142748</b>, con fecha <b>23 de "
 "diciembre de 2026</b>, dentro de la ventana de esta edición. "
 "<b>Literal del aviso:</b> que el fabricante ha corregido un problema que <b>impedía que las "
 "actualizaciones de seguridad de diciembre de 2026 se ofrecieran a los sistemas Hyper-V</b>. "
 "<b>Duración:</b> desde el día de parches del <b>8 de diciembre</b> hasta el <b>23</b>, es decir, "
 "<b>quince días</b>. "
 "<b>Naturaleza del fallo:</b> ejecución remota de código <b>sin autenticar</b>, con puntuación base <b>9,8</b> "
 "y etiqueta de explotada. "
 "<b>Inicio de la explotación conocida:</b> la revisión 2.1 del <b>9 de diciembre</b> ya hablaba de evidencia "
 "fiable de ataques observados. "
 "<b>Alcance:</b> no se limita a una tecnología web concreta, y las versiones modernas de la plataforma de "
 "desarrollo <b>no están afectadas</b>. "
 "<b>Lado europeo:</b> la base europea de vulnerabilidades la tiene actualizada el <b>22 de diciembre</b>, con "
 "una probabilidad de explotación de <b>99,84</b> sobre cien y explotación declarada desde el 9 de diciembre.",

 "<b>El fallo no es la vulnerabilidad, es la entrega:</b> durante quince días un administrador diligente, con "
 "parcheo automático y sin un solo error en su proceso, <b>se quedó sin el parche</b> en sus anfitriones de "
 "virtualización. "
 "<b>Gravedad del fallo de entrega:</b> porque el cuadro de mando decía verde, de modo que no había señal "
 "alguna que investigar. "
 "<b>Comprobación de hoy:</b> si tus anfitriones Hyper-V tienen aplicada la actualización de diciembre, "
 "porque si se apoyaron solo en el canal automático <b>es probable que no</b>. "
 "<b>Nota para el procedimiento:</b> que «ofrecido por el canal de actualización» y «aplicado» no son lo "
 "mismo, y que el inventario tiene que medir lo segundo. "
 "<b>Dato de contexto para dimensionarlo:</b> esta vulnerabilidad es la que el aviso conjunto europeo del 18 de "
 "diciembre vinculaba a una campaña activa. "
 "<b>Cautela de lectura:</b> el fabricante no dice <b>cuántos</b> sistemas se quedaron sin la actualización ni "
 "en qué regiones, y eso no se puede estimar.",

 'El <a href="https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748" @L>aviso de la '
 'vulnerabilidad</a>, cuyo historial de revisiones es donde consta el problema de entrega y su fecha. Y la '
 '<a href="https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-149816" @L>entrada europea</a>, con la fecha de '
 'actualización y la probabilidad de explotación.',

 "<b>Trampa de método, y es nueva:</b> el fichero mensual de vulnerabilidades del fabricante declara "
 "<b>1.270</b> entradas revisadas en diciembre y veinte meses «actualizados» en la ventana, casi todo ingesta de "
 "terceros. "
 "<b>Modo de evitar el falso positivo:</b> filtrando por la etiqueta de explotada y leyendo el historial "
 "<b>por vulnerabilidad</b>: solo cuatro la llevan, y solo esta se revisó dentro de la ventana.",

 {"cli": "todos",
  "viene":
   "<b>Día de parches de diciembre:</b> el <b>8 de diciembre de 2026</b> el fabricante publicó la actualización "
   "mensual que incluía la corrección de esta vulnerabilidad. "
   "<b>Explotación declarada al día siguiente:</b> la revisión del <b>9 de diciembre</b> ya hablaba de evidencia "
   "fiable de ataques observados. "
   "<b>Aviso conjunto europeo:</b> el <b>18 de diciembre</b> la agencia europea de ciberseguridad y la red de "
   "equipos de respuesta la citaron dentro de una campaña activa."}),

("thr", "Catálogo de explotadas · Discrepancias · Vulnerabilidades", True,
 f"El catálogo estadounidense de vulnerabilidades explotadas sumó <b>{KEV_ALTAS} altas</b> con plazos de "
 f"<b>tres días</b> que vencieron en Navidad, y sigue <b>discrepando de los fabricantes</b>: esta semana en "
 f"<b>{KEV_DISCREPANCIAS} casos</b>",

 f"<b>Altas de la ventana:</b> <b>{KEV_ALTAS}</b>, dos el 22 de diciembre y cuatro el 23, con plazo de "
 f"<b>tres días</b> cada una. "
 f"<b>Detalle de las altas:</b> una plataforma de inteligencia artificial de gestión de servicios y el sistema operativo "
 f"móvil de Apple el día 22; y dos de un gestor de activos audiovisuales y dos de un gestor de contenidos "
 f"veterano, el día 23. "
 f"<b>Vencimientos:</b> el <b>25 y el 26 de diciembre</b>, es decir, en Navidad y en fin de semana. "
 f"<b>Razón del plazo de tres días:</b> por la directiva operativa vinculante que rige el catálogo, y no "
 f"por una decisión caso por caso. "
 f"<b>Cero del 24 al 27:</b> y es <b>cero de publicación, no de criterio</b>, porque el catálogo no se ha vuelto "
 f"a publicar desde el 23 de diciembre. "
 f"<b>Dos de las cuatro discrepancias:</b> la vulnerabilidad de los supervisores de frío y la del gestor de "
 f"impresión, las dos con explotación declarada por su propio fabricante. "
 f"<b>Las otras dos:</b> una de firma del protocolo de ficheros compartidos, que el equipo de respuesta italiano "
 f"etiqueta como explotada, y una de un gestor de acceso web con conocimiento de explotación según el equipo "
 f"francés. "
 f"<b>Rasgo común:</b> en los cuatro casos <b>quien declara la explotación es el fabricante o un equipo "
 f"de respuesta</b>, y ninguna está en el catálogo. "
 f"<b>Caso que se ha excluido con criterio:</b> el de un fabricante de cortafuegos que habla de <b>intentos "
 f"sospechosos</b> de explotación y dice que <b>sigue sin confirmar</b>: eso no cuenta.",

 f"<b>Efecto en la tabla de plazos:</b> con vencimientos de tres días, el catálogo <b>ya no deja cola</b>, de "
 f"modo que la tabla sirve para pasado mañana y no para quince días. "
 f"<b>Plazos vivos:</b> solo <b>seis</b> plazos entre el 28 de diciembre y el 15 de enero, y el último "
 f"es del <b>1 de enero de 2027</b>. "
 f"<b>Consecuencia operativa:</b> quien use ese catálogo como cola de trabajo tiene que mirarlo <b>a diario</b>, "
 f"porque mirarlo el lunes ya llega tarde. "
 f"<b>Lo que significan las discrepancias:</b> que un cliente que cribe su inventario <b>solo</b> contra ese "
 f"catálogo se pierde cuatro vulnerabilidades con explotación declarada esta misma semana. "
 f"<b>Dato que agrava el anterior:</b> la base europea de vulnerabilidades tiene <b>ocho</b> entradas en su "
 f"apartado de explotadas y replica al catálogo estadounidense, así que no cubre el hueco. "
 f"<b>Serie que se consolida:</b> en la edición 018 la discrepancia fue de <b>cinco de treinta y siete</b> altas "
 f"y aquí es de <b>{KEV_DISCREPANCIAS} sobre {KEV_ALTAS}</b>, con una ventana de altas mucho menor. "
 f"<b>Lectura de la comparación:</b> lo comparable es el <b>numerador</b>, no el porcentaje, porque las "
 f"ventanas son de tamaño muy distinto.",

 'El <a href="https://www.cisa.gov/known-exploited-vulnerabilities-catalog" @L>catálogo de vulnerabilidades '
 'explotadas</a>, que se descarga entero y se comprueba por su versión de catálogo. Y la '
 '<a href="https://euvd.enisa.europa.eu/" @L>base europea de vulnerabilidades</a>, con su apartado de '
 'explotadas, para ver el hueco.',

 "<b>Método de medición:</b> descargando el catálogo completo dos veces y comparando su huella, con versión de "
 "catálogo <b>2026.12.23</b> y <b>1.867</b> entradas. "
 "<b>Diferencia menor, anotada:</b> el equipo francés fecha el alta de la vulnerabilidad del sistema móvil el "
 "<b>21</b> y el catálogo declara el <b>22</b>. "
 "<b>Criterio:</b> vale la del catálogo, que es quien fija el plazo.",

 {"cli": "todos",
  "viene":
   "<b>Definición del catálogo:</b> la lista estadounidense de vulnerabilidades con explotación confirmada, que "
   "fija plazos obligatorios para la Administración federal y que este boletín usa como cola de parcheo "
   "priorizada. "
   "<b>Cambio de ritmo medido:</b> los plazos pasaron de quince días a <b>tres</b> por una directiva operativa "
   "vinculante, lo que acortó toda la cola. "
   "<b>Antecedente de la discrepancia:</b> la edición 018 ya publicó que el catálogo no recogía cinco de las "
   "treinta y siete altas que los fabricantes declaraban explotadas."}),

("thr", "INCIBE-CERT · Avisos críticos · España", False,
 f"El equipo de respuesta español publicó <b>{INCIBE_AVISOS} avisos en tres días hábiles</b> y <b>los siete de "
 f"severidad crítica</b>, tres de ellos sobre herramientas de la propia función de tecnología y seguridad",

 f"<b>Publicación:</b> <b>{INCIBE_AVISOS}</b> avisos del <b>21 al 23 de diciembre de 2026</b>, todos con "
 f"severidad <b>5, crítica</b>, y <b>cero</b> del 24 al 27. "
 f"<b>Los del 21:</b> trece vulnerabilidades en productos de HPE, incluida su controladora de gestión remota, y "
 f"uso de semilla predecible en productos de ConnectWise. "
 f"<b>Los del 22:</b> cinco vulnerabilidades en el paquete PHP de Synology e invalidación incorrecta de sesión en "
 f"el repositorio de artefactos de Sonatype. "
 f"<b>Los del 23:</b> vulnerabilidades en una plataforma de inferencia de NVIDIA, etiquetada como <b>cadena de "
 f"suministro</b>, una condición de carrera en Grafana y un fallo de mayúsculas en el gestor de bases de datos "
 f"documentales de MongoDB. "
 f"<b>Y una actualización el 23:</b> de un aviso de Broadcom publicado el 18 de diciembre. "
 f"<b>Prueba de control, porque siete críticos seguidos huele raro:</b> la página siguiente del listado mezcla "
 f"severidades alta, media y crítica, de modo que el listado <b>no está filtrado</b> y que los siete sean "
 f"críticos es un hecho.",

 f"<b>Rasgo común de tres de los siete:</b> Grafana, el repositorio de artefactos y la herramienta de "
 f"gestión remota son <b>herramientas de la propia función de tecnología y seguridad</b>. "
 f"<b>Gravedad del objetivo:</b> son las que un equipo usa para vigilar, construir y recuperar, "
 f"y comprometerlas quita la capacidad de responder. "
 f"<b>Encaje con el resto de la edición:</b> es exactamente el escenario del que avisa la Agencia Española de "
 f"Protección de Datos el mismo <b>21 de diciembre</b>, con detección reducida por vacaciones y proveedores de "
 f"gestión remota comprometibles. "
 f"<b>Orden de parcheo defendible:</b> primero lo que está publicado a internet, después las herramientas de la "
 f"propia función de seguridad, y después el resto. "
 f"<b>Dato que acompaña:</b> el equipo de respuesta del centro criptológico <b>no publicó ni un aviso ni una "
 f"alerta</b> en la ventana, con el último aviso del 16 de diciembre.",

 'El <a href="https://www.incibe.es/incibe-cert/alerta-temprana/avisos" @L>listado de avisos del equipo de '
 'respuesta español</a>, con su paginación, que es donde se comprueban las fechas y las severidades. Y la '
 '<a href="https://www.ccn.cni.es/es/actualidad-ccn" @L>actualidad del centro criptológico</a>, que es la ruta '
 'que sí responde.',

 "<b>Novedad de método que conviene registrar:</b> tras seis ediciones denegando el acceso, el dominio del "
 "equipo de respuesta del centro criptológico <b>respondió</b> esta semana. "
 "<b>Causa del desbloqueo:</b> un modo de conexión distinto, de modo que <b>ya no es fuente inalcanzable</b> y la "
 "laguna que se arrastraba desde la edición 013 se cierra.",

 {"cli": "todos"}),
]

# ══════════ BULOS (los que llegan al lector viven en incidentes.py) ══════════
# web.py importa BULOS dos veces y gana la de incidentes.py, así que las
# correcciones que tienen que ver los lectores se escriben allí. Esta lista se
# escribe y no se renderiza: está pendiente de arreglo en la plantilla.
BULOS = []

# ══════════ FE DE ERRORES ══════════ (ESTILO.md, punto 5)
# (fecha de la corrección, edición en la que salió, qué decíamos, qué es lo correcto). Se vacía cada lunes.
ERRATAS = []

# ══════════ COMPROBADO Y SIN NOVEDAD ══════════
SILENCIO = [
 ("BOE", f"Revisados por la interfaz de datos abiertos, con recorrido recursivo del árbol, los sumarios del 21 al "
  f"26 de diciembre: <b>{mil(BOE_ASUNTOS)} asuntos únicos</b> en <b>{BOE_DIAS} ediciones</b>. El <b>27 de "
  f"diciembre no hubo edición</b>, domingo, con la interfaz devolviendo error explícito. <b>Cero asuntos</b> de "
  f"ciberseguridad, Esquema Nacional de Seguridad, Real Decreto 311/2022, Real Decreto 1032/2026, instrucciones "
  f"técnicas de seguridad, entidades críticas, NIS2, soberanía digital o centros de datos. <b>Prueba de control "
  f"del recorrido:</b> el recorrido recursivo devuelve {mil(BOE_ASUNTOS)} y uno que parase en el primer nivel "
  f"habría devuelto 659, de modo que se perderían 804 asuntos. <b>Y la trampa de siempre, medida:</b> la "
  f"subcadena «dora» casa <b>46 veces</b> en la ventana, y con límite de palabra son <b>cero</b>: treinta y "
  f"cinco de esas cuarenta y seis son «registradora». <b>Lo único publicado que toca de lejos</b> son el Real "
  f"Decreto 1111/2026 de seguridad general de los productos y tres formalizaciones de un acuerdo marco de "
  f"ciberseguridad del Ministerio de Defensa, que van como asunto y como nota, no como silencio."),
 ("Consejo de Ministros", "Una sola reunión en la ventana, el <b>lunes 21 de diciembre</b>, verificada contra el "
  "índice oficial de referencias, que en diciembre solo lista cuatro fechas: 1, 9, 15 y 21. Barrido el sumario "
  "íntegro de los dieciséis departamentos: <b>cero</b> apariciones de ciber, cero de NIS, cero de Esquema "
  "Nacional, cero de inteligencia artificial, cero de protección de datos y cero de centros de datos. Las ocho "
  "apariciones de «crítica» son todas de Memoria Democrática. <b>Lo único digital</b> son 300.000 euros de "
  "contribución de la Agencia Estatal de Administración Digital a un consorcio europeo. <b>Y el dato de "
  "calendario:</b> se aprobó la <b>prórroga de los Presupuestos para 2027</b>, de modo que no hay línea de gasto "
  "nueva para dotar la autoridad competente de NIS2. <b>No se aprobó el Plan Anual Normativo de 2027</b>, ni en "
  "esta reunión ni en la ventana, y un Gobierno en funciones no lo aprueba."),
 ("CCN y CCN-CERT", "Un solo asunto en la ventana, del <b>22 de diciembre</b>, y no es normativo: el vídeo de la "
  "inauguración de las XX Jornadas STIC. <b>Cero guías CCN-STIC nuevas o actualizadas</b> del 21 al 27, y "
  "<b>cero avisos y cero alertas</b> del equipo de respuesta, con el último aviso del 16 de diciembre y la "
  "última alerta del 10. <b>Material aprovechable de ese asunto</b>, citado textualmente en la propia nota: el "
  "subdirector general del centro deja fijado que el lema de IA ofensiva y amenaza cuántica <b>marcará también "
  "la agenda de 2027</b>, y un senador chileno invitado sostiene que un ransomware de 2021 a un organismo "
  "español «no se salvó en 2021, se salvó en 2010, cuando el Esquema Nacional dejó de ser una recomendación». "
  "<b>Es la mejor munición del trimestre</b> para justificar ante un consejo por qué el presupuesto de "
  "adecuación se gasta años antes del incidente."),
 ("Diario Oficial de la Unión Europea", f"<b>{DOUE_ACTOS} actos</b> publicados en la ventana, contados uno a uno "
  f"por la vista diaria: 96 el 21, 34 el 22 y 61 el 23. <b>{DOUE_DIAS_CERO} días sin edición</b>, del 24 al 27, "
  f"y es un cero documentado por el propio contrato de la fuente. De los cincuenta actos de la serie L, "
  f"<b>revisados uno a uno</b>, los únicos de ciberseguridad son la Directiva (UE) 2026/2824 y la Decisión (UE) "
  f"2026/2858, las dos con asunto propio en esta edición. <b>Y el aviso de método más caro de la semana, que es "
  f"nuestro:</b> el predicado de fecha de publicación que este boletín venía usando para barrer el Diario "
  f"Oficial devolvió <b>un acto</b> para esta ventana cuando hubo <b>{DOUE_ACTOS}</b>. <b>Lo peligroso es que su "
  f"prueba de control parecía sana</b>, con cifras plausibles para las dos semanas anteriores. <b>Queda "
  f"retirado del barrido semanal</b>: la vía fiable es la vista diaria acto por acto, y las consultas de grafo "
  f"se reservan para metadatos puntuales."),
 ("Transposición de NIS2 y de entidades críticas", f"<b>Cero medidas nacionales notificadas</b> en la ventana, "
  f"ni de una directiva ni de la otra, con filtro explícito de fecha tipada y <b>prueba de control superada</b>: "
  f"la misma consulta ampliada a noviembre y diciembre devuelve cero en NIS2 pero encuentra las <b>seis medidas "
  f"suecas del 9 de diciembre</b>, de modo que el filtro sí encuentra cosas. Fotografía a hoy: "
  f"<b>{NIS2_MEDIDAS} medidas de NIS2</b> y <b>{CER_MEDIDAS} de entidades críticas</b>, las dos de 25 Estados, "
  f"con <b>España e Irlanda</b> ausentes en la primera y <b>Bulgaria y España</b> en la segunda. <b>Corroborado "
  f"por dos fuentes distintas</b>, que coinciden en las dos cifras. <b>Trampa nueva para la lista:</b> el "
  f"predicado de país por origen de autoría devuelve <b>cero falso con código 200</b> en las dos directivas; el "
  f"bueno es el de Estado que ejecuta."),
 ("Tribunal de Justicia", "<b>Cero asuntos nuevos de ciberseguridad.</b> Los nueve avisos de recurso publicados "
  "en la ventana se han <b>abierto uno a uno</b>: dos son recursos contra España, de mercados financieros y de "
  "ejecución de sentencia, y los otros siete son peticiones prejudiciales sin una sola mención a NIS2, a "
  "entidades críticas ni a DORA. <b>El C-616/26 sigue sin sentencia, sin conclusiones y sin auto</b>, verificado "
  "barriendo los documentos publicados de los tres asuntos relevantes. <b>Laguna declarada:</b> el sitio del "
  "Tribunal <b>no es consultable de forma automatizada</b>, de modo que una vista señalada y no publicada no se "
  "vería; se afirma que no hay documento publicado, no que no haya señalamiento."),
 ("ENISA", "<b>Cero publicaciones y cero noticias</b> fechadas en la ventana, con la fecha comprobada en el "
  "cuerpo de los dos últimos elementos de cada listado, los dos del <b>18 de diciembre</b>. <b>Lo que sí hay y "
  "es un plazo vivo:</b> una <b>consulta pública abierta</b> sobre su documento técnico de defensa frente a "
  "amenazas potenciadas con inteligencia artificial, que <b>cierra el 21 de enero de 2027</b> y es la única viva "
  "de esa agencia. Va a la tabla de plazos de esta edición. <b>Matiz sobre ese documento:</b> es un borrador en "
  "consulta que solo declara «diciembre de 2026» sin día, de modo que <b>no se puede fechar</b> en la ventana."),
 ("EBA, ESMA, EIOPA y JERS", "Siete notas de la autoridad bancaria en la ventana y <b>una sola de tecnología</b>, "
  "que es la decisión de la Sala de Recurso y va como asunto. Tres de la de mercados, ninguna con sustancia "
  "nueva de DORA más allá de recapitular la lista de proveedores críticos. Una de la de seguros, la misma de la "
  "Sala de Recurso, y <b>cero propia en ciberriesgo</b>. <b>La Junta Europea de Riesgo Sistémico, cero</b>, con "
  "nueve notas en todo 2026 y la última del 3 de diciembre; su alerta sobre modelos de IA frontera sigue siendo "
  "la del 7 de julio de 2026. <b>Preguntas y respuestas de la autoridad bancaria: cero</b> publicadas entre el "
  "21 y el 27, con el último lote del 18 de diciembre. <b>Lista de proveedores críticos: cero movimiento</b>, "
  "con la cabecera del fichero inalterada desde el 16 de diciembre."),
 ("CNMV", f"<b>{CNMV_REGISTROS} registros barridos</b> en la ventana, 74 de otra información relevante con "
  f"números correlativos y sin huecos, y 5 de información privilegiada. <b>Cero con léxico de incidente</b>, "
  f"aplicando límite de palabra sobre veintiún términos y recortando al bloque de resultados. <b>Las 98 "
  f"coincidencias brutas de «ciber» son todas navegación</b> del propio portal y ninguna está en los resultados. "
  f"Tres días consecutivos a cero, del 25 al 27, que es un cero legítimo por festivo y fin de semana. <b>Y una "
  f"diferencia de comportamiento que hay que apuntar:</b> en otra información relevante la señal de fin de "
  f"paginación es un <b>error 400</b>, y en información privilegiada <b>no</b>: ahí las páginas siguen "
  f"devolviendo código 200 con el bloque de resultados vacío, de modo que un barrido que espere el 400 pagina "
  f"sin fin."),
 ("Banco de España y DGSFP", "<b>Cero notas de ciberseguridad y cero circulares nuevas</b> del Banco de España "
  "en la ventana. Las orientaciones sobre protección de la clientela ante ciberincidentes siguen siendo las del "
  "<b>16 de diciembre</b>, con la cabecera del fichero inalterada, es decir, <b>sin continuación</b>. La "
  "Dirección General de Seguros publica su última novedad el <b>18 de diciembre</b> y <b>cero</b> sobre seguros "
  "de ciberriesgo en todo el cuarto trimestre, barridas sus cuarenta novedades más recientes. <b>Aviso de "
  "método:</b> su página de novedades devuelve código 200 con los marcadores de plantilla sin resolver, y las "
  "fechas de su interfaz vienen en hora universal a las 23:00 del día anterior, de modo que quien lea el campo "
  "en bruto <b>se desplaza un día</b>."),
 ("NIST, CEPD y SEPD", "<b>NIST, cero</b> publicaciones y cero anuncios en la ventana, verificado por tres "
  "canales independientes, con lo más reciente del 14 y el 18 de diciembre. <b>Comité Europeo de Protección de "
  "Datos, cero</b> documentos, cero noticias y <b>cero consultas vivas</b>, esto último comprobado abriendo "
  "<b>las 48 fichas</b> de su listado una a una, porque ese listado no ordena por fecha. <b>Aviso de método "
  "actualizado:</b> su sección de noticias nacionales <b>ya no existe</b> y redirige al flujo único, aunque la "
  "cautela de leer la fecha de decisión final en cada ficha sigue en pie. <b>Sanciones de autoridades europeas "
  "publicadas en la ventana: cero</b>, con las últimas del 15 y el 17 de diciembre. Del Supervisor Europeo sí "
  "hay dos documentos, los dos con asunto o nota en esta edición."),
 ("Fabricantes", "<b>Siemens, cero avisos nuevos</b> y uno actualizado el 21 de diciembre, verificado por su "
  "canal estructurado completo con 898 entradas, no por su canal clásico, que lleva <b>congelado desde el 22 de "
  "enero de 2026</b> y produce un falso «sin novedad». <b>Schneider Electric, cero</b>, comprobadas las "
  "revisiones de sus cinco avisos más recientes. <b>Fortinet, cero</b>, con el último del 14 de diciembre. "
  "<b>SAP, cero por calendario</b>: su último día de parches de 2026 fue el 8 de diciembre y el siguiente es el "
  "13 de enero de 2027. <b>Cisco, una sola entrada</b> y es una revisión menor de disponibilidad, con trece "
  "revisiones sin cerrar. <b>Laguna declarada:</b> Citrix devuelve código 200 con una cáscara de guion idéntica "
  "en sus tres rutas, de modo que <b>no se ha podido enumerar nada</b> y no se afirma que no publicara."),
 ("CERT-FR", "<b>Ocho avisos</b> en la ventana, frente a <b>treinta y siete</b> en la semana 50: la bajada de "
  "Navidad es real y es un resultado válido. La alerta de la campaña del frío <b>quedó cerrada el 1 de diciembre "
  "de 2026</b>. La de un fabricante de telefonía corporativa tuvo su tercera revisión el <b>21 de diciembre</b>, "
  "con indicadores de compromiso aprovechables. <b>Trampa que hay que apuntar al revés de como la teníamos:</b> "
  "esa alerta se revisó el 21 y <b>no lleva el prefijo de actualización</b> en el índice, de modo que ese "
  "prefijo sirve para encontrar y <b>no para descartar</b>: hay que leer siempre el array de revisiones."),
]

# ══════════ RESUMEN EN AUDIO ══════════
# Texto plano, para el oído: frases cortas, sin siglas sin desplegar, sin
# enlaces ni números de expediente, y solo con lo que ya dice la edición.
GUION = """Briefing Ciber Gobierno, Riesgo y Cumplimiento. Edición diecinueve, lunes veintiocho de diciembre de
dos mil veintiséis. Resumen de la semana del veintiuno al veintisiete de diciembre.

Empiezo por lo que sigue abierto hoy. La Dirección General de Tráfico lleva siete días con todos sus servicios
por internet suspendidos. Lo anunció ella misma el veintiuno de diciembre por la tarde. Desde el veintidós ha
ampliado los términos y ha suspendido el cómputo de los plazos de sus procedimientos. No ha dado fecha de
recuperación. La aplicación del permiso de conducir digital no sincroniza. Las matriculaciones, las
transferencias y las bajas de vehículos están paradas. Y el corte no se queda en la Administración: según el
sindicato, tampoco podían conectarse las gestorías, las autoescuelas, las aseguradoras ni las estaciones de
inspección técnica. La Dirección General no ha dicho cómo entraron. Tampoco ha confirmado ni descartado que se
hayan llevado datos. Su sala de prensa no dice una palabra del incidente.

Segundo asunto. Otro fabricante de controladores de frío ha reconocido por escrito que su vulnerabilidad se ha
explotado. Son los supervisores que gobiernan las instalaciones de refrigeración y de climatización. El fallo es
una cuenta de servicio privilegiada que viene de fábrica con credenciales previsibles. La puntuación de gravedad
es de nueve coma tres sobre diez. El fabricante dice que observó explotación en noviembre. Y aquí está el dato
que convierte esto en un asunto de gestión y no de parcheo: el parche existe desde el diez de abril. Es decir,
llevaba más de doscientos cincuenta días publicado cuando se contó. No era un parche ausente. Era un parche no
aplicado. Nadie, ni el fabricante ni los dos equipos de respuesta que lo han recogido, lo relaciona con la
campaña contra los supermercados franceses. Así que aquí tampoco se relaciona.

Tercer asunto, y es europeo. El veintidós de diciembre se publicó la primera modificación de la directiva de
entidades críticas desde que existe. Crea una categoría nueva de empresa: la que no es pequeña ni mediana, pero
emplea a menos de mil personas. Para esas empresas, cuando sean designadas entidad crítica, el Estado tendrá que
describir qué medidas ha tomado para facilitarles el cumplimiento. Entra en vigor el once de enero. Hay que
transponerla antes del doce de abril de dos mil veintiocho. España no ha transpuesto todavía la directiva
original, de modo que ahora acumula dos plazos a la vez. Y la cifra de ese incumplimiento sigue subiendo sola
cada día.

Cuatro cosas más, en corto. La Agencia Española de Protección de Datos ha publicado que ha recibido más de ocho
mil ochocientas notificaciones de brecha este año, frente a dos mil setecientas sesenta y cinco el año pasado. Y
deja escrita una frase que sirve para defender a un cliente: sufrir un ciberataque no supone por sí mismo haber
incumplido la normativa.

Las Cortes se constituyeron el veintitrés de diciembre, y eso no desbloquea la transposición. Con un Gobierno en
funciones no se pueden presentar proyectos de ley.

En el sector financiero, la Sala de Recurso de las autoridades europeas de supervisión ha confirmado que un
centro de datos es proveedor de servicios de tecnología a efectos de la norma de resiliencia operativa digital.
Se acabó el argumento de que uno solo alquila espacio y electricidad.

Y dos correcciones nuestras, porque toca. Dijimos que ninguna norma armonizada del reglamento de inteligencia
artificial había llegado al Diario Oficial. Había llegado, y desde octubre. Y dijimos que la Unión había
sancionado a tres personas que dirigen una unidad iraní. En realidad dos la dirigen y el tercero la supervisa.

Eso es todo por esta semana."""

# ══════════ TITULAR DE PORTADA ══════════
# Cada uno corto y claro, en su propia línea, y pinchable hasta el asunto que lo
# desarrolla. _ancla() ABORTA si el titular lleva a un asunto que no existe.
def _ancla(sec, fragmento):
    for it in ITEMS:
        if it[0] == sec and fragmento in it[3]:
            return (sec, it[3])
    raise SystemExit("TITULAR: ningún asunto de la sección %r contiene %r" % (sec, fragmento))

TITULAR = [
 ("Tráfico lleva siete días con los servicios por internet caídos y los plazos parados",
  *_ancla("es", "encadena <b>")),
 ("Un fabricante de controladores de frío declara que su vulnerabilidad se ha explotado",
  *_ancla("thr", "declara por escrito que su vulnerabilidad")),
 ("La Unión modifica por primera vez la directiva de entidades críticas",
  *_ancla("eu", "modifica por primera vez la directiva de entidades críticas")),
 ("La Agencia de Protección de Datos cifra en más de 8.800 las brechas notificadas en 2026",
  *_ancla("es", "las notificaciones de "))
,
 ("Un centro de datos es proveedor de servicios TIC a efectos de DORA",
  *_ancla("fin", "centro de datos es proveedor")),
 ("La primera norma armonizada del Reglamento de IA llevaba publicada desde octubre",
  *_ancla("std", "primera norma armonizada")),
 ("Las Cortes se constituyen el 23 de diciembre y no desbloquean la transposición",
  *_ancla("es", "Cortes se constituyeron el 23 de diciembre")),
]

# El archivo histórico guarda una cadena, de modo que se calcula, no se escribe.
TITULAR_TXT = " · ".join(t[0] for t in TITULAR)

counts = {k: 0 for k in SEC}
for it in ITEMS: counts[it[0]] = counts.get(it[0], 0) + 1
