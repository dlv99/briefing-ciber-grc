# -*- coding: utf-8 -*-
"""ASUNTO MODELO. No lo importa web.py: es el patron que hay que copiar.

Es el asunto de Shahid Kaveh de la edicion 018, reescrito el 25/12/2026 con las
reglas que David pidio ese dia al leerlo en el movil. La version publicada en la
018 se conserva en el historial del repositorio para comparar.

QUE CAMBIA RESPECTO DE COMO SE ESCRIBIA, punto por punto:

  1. NOVENO CAMPO. El asunto lleva un diccionario al final con «viene» (¿De donde
     viene?) y «hacer» (¿Que hago con esto?). En un asunto prioritario «viene» es
     obligatorio y el generador aborta si falta.
  2. TITULOS SUSTANTIVOS. «Personas sancionadas:», no «A quien anaden a la lista:».
     Si de verdad es una pregunta, entera y con sus dos signos.
  3. NOMBRES PROPIOS. Las tres personas van con nombre, apellido y cargo. «Numeros
     de orden 28, 29 y 30» no le dice nada a quien lee.
  4. JERGA TRADUCIDA EN EL SITIO. «Hacktivistas» y «sistemas de control industrial»
     se explican en la misma frase en que aparecen, y de los dos actos se dice para
     que sirve cada uno. PESC esta en siglas.py como sigla de solo globo, porque
     desplegada dentro de su parentesis oficial salia con doble parentesis.
  5. HILO CON LO PUBLICADO. «viene» enlaza la ficha del registro de incidentes con
     href="#i-<id>", que el generador ya sabe abrir.
  6. UNA SOLA CITA LITERAL, CORTA. El resto se cuenta con palabras propias y con las
     cifras exactas, y la fuente va enlazada en «¿Donde leerlo?».
  7. CIFRAS CONTADAS. Los dias entre fechas y el tamano de la lista salen de una
     cuenta o de contexto.py, no de memoria.
  8. «¿QUE HAGO CON ESTO?» SOLO CON RESPALDO. Cada accion remite a algo que dice una
     fuente abierta: el reglamento, el informe frances o el registro del boletin.

COMPROBACION: `python3 modelo_asunto.py` pasa las reglas de redaccion.py sobre este
asunto como si fuera de la edicion 019 y tiene que salir sin errores ni avisos.

FUENTES ABIERTAS EL 25/12/2026 (todas primarias salvo que se diga):
  - Decision (PESC) 2026/2747 y Reglamento de Ejecucion (UE) 2026/2748, en espanol,
    por el Cellar. Los dos anexos son identicos.
  - Reglamento (UE) 2019/796: articulos 1, 3, 8, 9 y 13, y su texto consolidado a
    16/11/2026, del que se contaron las 27 personas y las 12 entidades anteriores.
  - Decision (PESC) 2019/797 consolidada a 16/11/2026: articulos 4 y 10.
  - Nota de prensa del Consejo de 14/12/2026: «30 individuals and 13 entities».
  - Anuncio C/2026/6588, de 15/12/2026: revision «antes del 15 de enero de 2027».
  - Informe frances CERTFR-2026-CTI-009, de 9/11/2026, cinco paginas, TLP:CLEAR.
  - Declaracion del Ministerio de Exteriores frances de 9/11/2026.
  - Tesoro de Estados Unidos, nota jy2072 y accion de la OFAC de 2/2/2024.
  - Decision (PESC) 2026/588, de 16/3/2026: entrada de Emennet Pasargad.
"""
import datetime as _dt

from contexto import ctx, SC_PERSONAS, SC_ENTIDADES, SC_TANDAS, SC_TANDAS_2026


def _dias(a, b):
    f = lambda s: _dt.date(*(int(x) for x in s.split("-")))
    return (f(b) - f(a)).days


_ORD = {4: "cuarta", 5: "quinta", 6: "sexta", 7: "séptima", 8: "octava", 9: "novena",
        10: "décima"}
ATAQUE, ATRIBUCION_FR, SANCION_UE = "2026-10-12", "2026-11-09", "2026-12-14"
DIAS_FR_UE = _dias(ATRIBUCION_FR, SANCION_UE)        # de la atribucion francesa a la sancion
PAISES_PRENSA = 8   # Suecia, Belgica, Irlanda, Portugal, Estonia, Finlandia, Paises Bajos e
                    # Italia: los que recoge la ficha «refrigeracion» del registro (edicion 014)

MODELO = (
 "eu", "Sanciones europeas · Ciberataques · Irán", True,
 # Titular: una sola frase, con quien, que y por que. Empieza igual que el de la 018
 # para que el ancla del asunto, que sale de sus primeras letras, no cambie.
 "La Unión sanciona a la unidad <b>Shahid Kaveh</b> y a tres mandos de la Guardia Revolucionaria "
 "iraní por el sabotaje del frío de <b>700 supermercados franceses</b>",

 # ¿Qué ha cambiado? Los tres primeros puntos son los que se ven en el movil sin
 # desplegar: tienen que contar la noticia entera por si solos.
 "<b>Dos actos del Consejo:</b> la Decisión (PESC) 2026/2747, de política exterior, y el "
 "Reglamento de Ejecución (UE) 2026/2748, que es el que obliga a empresas y bancos; los dos son "
 "de <b>14 de diciembre de 2026</b> y rigen desde ese día. "
 "<b>Unidad sancionada:</b> Shahid Kaveh, que el Consejo describe como la unidad de operaciones "
 "cibernéticas ofensivas del mando ciberelectrónico de la Guardia Revolucionaria iraní. "
 "<b>Personas sancionadas:</b> Hamid Reza Lashgarian, jefe de ese mando, y los dos oficiales que "
 "dirigen la unidad, Mahdi Lashgarian y Reza Salarvand; este último manda el Grupo de "
 "Inteligencia 13, que es el que elige los objetivos. "
 "<b>Cinco seudónimos:</b> el Consejo escribe que la unidad «opera detrás de hacktivistas», es "
 "decir, que firma sus ataques como si fueran de activistas espontáneos, y nombra a "
 "CyberAv3ngers, Soldiers of Solomon, Mr Soul, Cyber Isnaad Front y CyberbanNews. "
 "<b>Daños en Francia:</b> corte del frío en <b>700 supermercados</b> y ataques a pequeñas "
 "centrales hidroeléctricas, con pérdida de existencias, daños económicos y <b>al menos quince "
 "incendios</b>. "
 "<b>Alcance declarado:</b> el anexo habla de campañas de sabotaje contra sistemas de control "
 "industrial, los equipos que gobiernan máquinas e instalaciones, dirigidas sobre todo contra "
 "Israel y Estados Unidos, y también contra Francia y otros países europeos que no nombra. "
 "<b>Medidas:</b> fondos congelados y prohibición de poner dinero o recursos a su disposición, "
 "para los cuatro; prohibición de entrar en la Unión, para las tres personas. "
 f"<b>Balance del régimen:</b> es la {_ORD[SC_TANDAS]} tanda de sanciones desde 2020 y la "
 f"{_ORD[SC_TANDAS_2026]} de 2026; la lista queda en <b>{SC_PERSONAS} personas y {SC_ENTIDADES} "
 "entidades</b>, con las tres primeras personas iraníes y la segunda entidad iraní, tras "
 "Emennet Pasargad en marzo.",

 # ¿Por qué te importa?
 "<b>Autoría por escrito:</b> una campaña que se seguía con avisos técnicos tiene ya autor en un "
 "acto jurídico de la Unión, y eso permite llevar un riesgo de tecnología operativa a un consejo "
 "sin discutir antes si aquello fue un ataque. "
 "<b>Aplicación directa en España:</b> el reglamento obliga desde el 14 de diciembre a cualquier "
 "persona o empresa de la Unión, sin esperar a ninguna norma nacional. "
 "<b>Extorsión y sanciones:</b> el anexo presenta los cinco seudónimos como la propia unidad, de "
 "modo que conviene tratar un pago a cualquiera de ellos como lo que el artículo 3 del "
 "reglamento prohíbe: poner fondos a disposición de un sancionado. "
 "<b>Coincidencia con la lista estadounidense:</b> Hamid Reza y Mahdi Lashgarian están "
 "sancionados por el Tesoro de Estados Unidos desde el <b>2 de febrero de 2024</b>, por los "
 "ataques a controladores Unitronics de redes de agua; Reza Salarvand no estaba en aquella lista. "
 "<b>Límites de la atribución:</b> la sostienen Francia y el Consejo; ninguna cadena afectada la "
 "ha comentado y los dos actos no explican cómo entraron los atacantes. "
 f"<b>Perímetro real:</b> los 700 supermercados son solo los franceses; el registro del boletín "
 f"recoge además tiendas afectadas en al menos otros {PAISES_PRENSA} países europeos, con cifras "
 "que las cadenas dieron a la prensa. "
 "<b>España:</b> ni los dos actos ni su anexo mencionan a España ni a ninguna entidad española.",

 # ¿Dónde leerlo? Primero la fuente primaria; después lo que da el contexto.
 'La <a href="https://publications.europa.eu/resource/celex/32026D2747" @L>Decisión (PESC) 2026/2747</a> y el '
 '<a href="https://publications.europa.eu/resource/celex/32026R2748" @L>Reglamento de Ejecución (UE) 2026/2748</a>, '
 'que llevan el mismo anexo. La '
 '<a href="https://www.consilium.europa.eu/en/press/press-releases/2026/12/14/cyber-attacks-council-lists-four-iranian-individuals-and-entity-over-recent-hacks-against-france-and-the-eu/" @L>nota del Consejo</a>, '
 'en inglés, que da el total de la lista. El '
 '<a href="https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-009.pdf" @L>informe francés de atribución</a>, de cinco páginas, y la '
 '<a href="https://uk.diplomatie.gouv.fr/fr/la-france-attribue-liran-les-cyberattaques-ciblant-des-controleurs-de-refrigeration-de-supermarches" @L>declaración del Ministerio de Exteriores francés</a> '
 'del 9 de noviembre. El '
 '<a href="https://publications.europa.eu/resource/celex/52026XG06588" @L>anuncio a los designados</a>, con el plazo para pedir revisión. Y la '
 '<a href="https://ofac.treasury.gov/recent-actions/20240202" @L>lista estadounidense del 2 de febrero de 2024</a>.',

 # Nota: lo que hay que saber para no equivocarse al citarlo.
 "<b>Dos traducciones del mismo órgano:</b> el Diario Oficial llama mando ciberelectrónico al "
 "órgano en la entrada de la unidad y centro electrónico y cibernético en las de las personas; "
 "es el mismo. "
 "<b>Alias compartido:</b> el alias que el Diario Oficial atribuye a Hamid Reza Lashgarian, Aria "
 "Sepehr Ayandehsazan, figura también entre los alias de Emennet Pasargad, la empresa iraní "
 "sancionada en marzo; los actos no explican la coincidencia. "
 "<b>Dos plazos:</b> los designados pueden pedir al Consejo que reconsidere su inclusión antes "
 "del <b>15 de enero de 2027</b>, y todas las medidas del régimen vencen el <b>18 de mayo de "
 "2027</b> si no se prorrogan.",

 {
  # ¿De dónde viene? Dos o tres frases: lo que hay que saber de antes.
  "viene":
   "<b>Sabotaje de octubre:</b> la noche del <b>11 al 12 de octubre de 2026</b> alguien fijó a "
   "alta temperatura el desescarche de los controladores de frío de unos 700 centros de la gran "
   'distribución francesa (<a href="#i-refrigeracion" @L>ficha del registro, abierta en la '
   'edición 009</a>). '
   "<b>Atribución francesa:</b> el <b>9 de noviembre</b> Francia señaló a Irán y a esta unidad y "
   f"anunció que pediría sanciones a sus socios; el Consejo las ha aprobado {DIAS_FR_UE} días "
   "después. "
   + ctx("sanciones-ciber-ue", corto=True),

  # ¿Qué hago con esto? Acciones con respaldo en una fuente, por tipo de lector.
  "hacer":
   "<b>Listas de cribado:</b> comprueba que tu herramienta de sanciones ha cargado las cuatro "
   "altas del 14 de diciembre, con el alias Shahid Kaveh Group, y añade a mano los cinco "
   "seudónimos si no los trae. "
   "<b>Plan de respuesta a incidentes:</b> pon la comprobación de sanciones antes de cualquier "
   "decisión sobre un pago de extorsión, y deja escrito quién la hace y contra qué listas. "
   "<b>Controladores de frío y de edificio:</b> localiza los que tengan la gestión abierta a "
   "internet o la contraseña de fábrica, que es el punto débil que describen la alerta francesa "
   "y los avisos de los fabricantes; en Francia lo que funcionó fue desconectarlos. "
   "<b>Puerto 502 a la vista:</b> busca en tu perímetro ese puerto abierto a internet; es el del "
   "protocolo industrial Modbus, y el informe francés atribuye a la unidad su uso para localizar "
   "equipos de Schneider Electric desde abril de 2026. "
   "<b>Cita para el comité:</b> si llevas el caso a dirección, cita el Reglamento de Ejecución "
   "(UE) 2026/2748 y el informe francés, no los titulares.",

  # El gráfico: la noticia para VERLA antes de leerla. Siete láminas que se pasan con
  # el dedo. Nada de lo que dicen es nuevo: cada dato está en el texto de arriba o en
  # la ficha del registro que el texto enlaza, y las cifras las comprueba el generador.
  "grafico": {
   "titulo": "El sabotaje del frío, en ocho láminas",
   "fuente": "Elaboración del boletín con los actos del Consejo, el informe francés y el registro de incidentes.",
   "laminas": [
    {"tipo": "portada", "icono": "copo",
     "antetitulo": "Sanciones europeas · 14 de diciembre de 2026",
     "titulo": "La Unión pone nombre al sabotaje del frío",
     "texto": "Una unidad de la Guardia Revolucionaria iraní y tres de sus mandos entran en la "
              "lista europea de sanciones por ciberataques."},
    {"tipo": "recorrido", "titulo": "¿Por dónde pasó el ataque?", "paradas": [
       {"pieza": "sede", "nombre": "La unidad",
        "texto": "Shahid Kaveh, de la Guardia Revolucionaria iraní. Firma con cinco seudónimos."},
       {"pieza": "internet", "nombre": "Internet",
        "texto": "Busca controladores con la gestión abierta a la red o con la contraseña de fábrica."},
       {"pieza": "controlador", "nombre": "El controlador",
        "texto": "La noche del 11 al 12 de octubre le fija el desescarche a alta temperatura."},
       {"pieza": "tienda", "nombre": "Los supermercados",
        "texto": "Unos 700 centros franceses sin frío, género perdido y al menos quince incendios."},
       {"pieza": "institucion", "nombre": "El Consejo",
        "texto": "El 14 de diciembre sanciona a la unidad y a tres mandos: fondos congelados y veto de entrada."},
       {"pieza": "empresa", "nombre": "Tu empresa",
        "texto": "Listas de cribado al día y ningún controlador de frío a la vista en internet."}]},
    {"tipo": "cifras", "titulo": "Los daños, en cuatro números", "cifras": [
       ("700", "supermercados franceses sin frío"),
       ("15", "incendios, como mínimo", "quince incendios"),
       (str(PAISES_PRENSA), "países más con tiendas afectadas, según la prensa"),
       (str(DIAS_FR_UE), "días entre la atribución francesa y la sanción")],
     "pie": "Las dos primeras, del anexo de los actos del Consejo."},
    {"tipo": "pasos", "titulo": "El sabotaje, paso a paso", "pasos": [
       ("pantalla", "Equipos a la vista",
        "Controladores de frío con la gestión abierta a internet o la contraseña de fábrica."),
       ("termometro", "Desescarche al máximo",
        "La noche del 11 al 12 de octubre alguien lo fija a alta temperatura."),
       ("fuego", "Género perdido y fuego",
        "Existencias echadas a perder y al menos quince incendios."),
       ("bandera", "Francia señala a Irán",
        "El 9 de noviembre atribuye el ataque a la unidad Shahid Kaveh."),
       ("mazo", "La Unión sanciona",
        "El 14 de diciembre congela fondos y veta la entrada.")]},
    {"tipo": "arbol", "titulo": "¿A quién sanciona la Unión?", "niveles": [
       {"nodos": [{"t": "Guardia Revolucionaria iraní"}]},
       {"etiqueta": "Mando ciberelectrónico",
        "nodos": [{"t": "Hamid Reza Lashgarian", "s": "Jefe del mando", "m": "Sancionado"}]},
       {"etiqueta": "Unidad Shahid Kaveh, sancionada",
        "nodos": [{"t": "Mahdi Lashgarian", "s": "Dirige la unidad", "m": "Sancionado"},
                  {"t": "Reza Salarvand", "s": "Dirige la unidad y el Grupo 13", "m": "Sancionado"}]},
       {"etiqueta": "Seudónimos con los que firma", "fichas": True,
        "nodos": [{"t": "CyberAv3ngers"}, {"t": "Soldiers of Solomon"}, {"t": "Mr Soul"},
                  {"t": "Cyber Isnaad Front"}, {"t": "CyberbanNews"}]}]},
    {"tipo": "mapa", "titulo": "¿Dónde hubo tiendas afectadas?",
     "leyenda": {"a": "Autoridades", "b": "La cadena, a la prensa"},
     "paises": {
       "FR": ("Unos 700 centros de la gran distribución, según las autoridades francesas.", "a"),
       "SE": ("Coop, 7 de sus 800 tiendas. ICA, varias tiendas de un formato.", "b"),
       "BE": ("Carrefour, 15 de sus 700 tiendas.", "b"),
       "IE": ("Musgrave, 13 tiendas.", "b"),
       "PT": ("Intermarché, 7 tiendas.", "b"),
       "EE": ("Selver, una tienda.", "b"),
       "FI": ("Kesko, las tiendas sin protección centralizada.", "b"),
       "NL": ("17 tiendas pequeñas.", "b"),
       "IT": ("Al menos cuatro tiendas de una cooperativa en Sicilia.", "b")}},
    {"tipo": "fechas", "titulo": "De la noche del ataque a la sanción", "fechas": [
       ("11-12 oct", "Sabotaje del frío en unos 700 centros franceses."),
       ("9 nov", "Francia atribuye el ataque a Irán y a Shahid Kaveh."),
       ("14 dic", "La Unión sanciona a la unidad y a tres mandos."),
       ("15 ene 2027", "Fin del plazo para pedir al Consejo que lo reconsidere."),
       ("18 may 2027", "Vencen las medidas si el Consejo no las prorroga.")]},
    {"tipo": "lista", "titulo": "¿Qué hago con esto?", "puntos": [
       "Comprueba que tu lista de sanciones ya trae las cuatro altas del 14 de diciembre.",
       "Pon la comprobación de sanciones antes de decidir cualquier pago de extorsión.",
       "Localiza controladores con la gestión abierta a internet o la contraseña de fábrica.",
       "Busca el puerto 502, el del protocolo Modbus, abierto a internet en tu perímetro."]},
   ]},
 },
)


if __name__ == "__main__":
    import redaccion, grafico
    _p = redaccion.partes(MODELO)
    grafico.valida(_p[8]["grafico"], redaccion.texto(_p[3]),
                   " ".join([_p[3], _p[8]["viene"], _p[4], _p[5], _p[8]["hacer"], _p[7]]))
    print("GRÁFICO: %d láminas, válido." % len(_p[8]["grafico"]["laminas"]))
    err, avi = redaccion.revisa(redaccion.DESDE, [MODELO])
    print(redaccion.informe(redaccion.DESDE, err, avi))
    print("días entre la atribución francesa y la sanción:", DIAS_FR_UE)
    raise SystemExit(1 if err else 0)
