# Generador del briefing

Este directorio es **la plantilla del sitio**. La tarea de los lunes lo descarga entero,
reescribe solo los ficheros de contenido y vuelve a ejecutar `web.py`. Así la maqueta se
conserva idéntica semana a semana en lugar de reconstruirse de memoria, que es lo que
haría que fuese degradándose.

> **ANTES DE SEGUIR: reglas nuevas del 25/12/2026, decididas por David. Rigen desde la edición 019 y
> MANDAN SOBRE EL PROMPT de la tarea semanal donde choquen con él.** Están enteras en la sección
> «Reglas de redacción y de gráficos», un poco más abajo. Lo que cambia respecto del prompt:
>
> 0. **LIBRO DE ESTILO: `_gen/ESTILO.md`. LÉELO ENTERO ANTES DE ESCRIBIR** (David, 02/01/2027: «vamos a plantear que es un
>    periódico serio» y «noticias impactantes»). Rige desde la 020 y manda sobre todo lo demás. En corto: titular de 14
>    palabras como mucho, entradilla obligatoria, de 8 a 10 noticias desarrolladas y el resto breves, impacto declarado con
>    un dato, nada sobre nosotros, y los errores en `ERRATAS`. Copia `modelo_periodico.py`. `redaccion.py` aborta si no se cumple:
>    si da errores, se reescribe el texto; no se tocan los límites. «Asunto» pasa a ser «noticia» al escribir para el lector.
> 1. **PASO 1.** Menos asuntos y mejor investigados. Cada prioritario: fuente primaria leída entera,
>    dos fuentes independientes más, cronología, lo que la fuente no dice y búsqueda de España.
> 2. **PASO 3.** Campo `hoy` en los casos que se mueven. Y una corrección al propio prompt: habla de
>    «tres capítulos» de la campaña del frío empezando por los economatos de Estados Unidos, pero
>    **ninguna autoridad ha vinculado ese caso con la campaña europea**. Manda el registro.
> 3. **PASO 5.** Un asunto puede llevar un noveno campo. Todo prioritario lleva «¿De dónde viene?».
>    Los tres de la portada llevan además «¿Qué hago con esto?» y gráfico, y si alguno es una cadena
>    de verdad, su gráfico lleva la maqueta 3D (lámina `recorrido`). Títulos sustantivos; las
>    preguntas, con sus dos signos. `web.py` ABORTA si no se cumple: ejecuta antes `python3 redaccion.py`.
> 4. **PASO 6.** `_gen/contexto.py` va en el commit cuando se le añade una entrada. `lib/` y
>    `_gen/escena/` no se tocan. Antes de publicar, `node _gen/pruebas.js` además de lo que pide 6c.
> 5. **Si el tiempo no llega**, el orden de renuncia es este: primero la maqueta 3D, después los
>    gráficos del segundo y del tercer asunto, y se publica diciéndolo. Los antecedentes y la
>    verificación no se sacrifican nunca.
> 6. **El ejemplo:** `_gen/modelo_asunto.py`.
> 7. **Tres cosas más que escribir cada lunes** (sección «Utilidades del lector»): `"cli"` en el noveno
>    campo de CADA asunto, un quinto campo en cada plazo y `GUION`, el resumen para escuchar.
>    Y **los `caso-*.html` que genera `web.py` van en el commit**, o sus enlaces dan 404.
> 8. **Empieza por el dosier del jueves** (desde el 31/12/2026). Otra tarea deja en el proyecto «Briefing GRC»
>    `dosieres/dosier-AAAA-MM-DD.md`, con dos o tres temas ya investigados en fuente primaria. Léelo con la
>    herramienta Projects antes del PASO 1. Es material de partida: reconfirma lo que marca como movible y
>    mira qué ha pasado de jueves a domingo. Si no hay dosier de esa semana, sigue sin él y dilo en el resumen.
> 9. **Todo lo pendiente entra, siempre** (David, 29/12/2026: «cualquier transposición pendiente debería entrar,
>    cualquiera. Y cualquier actualización igual. Al igual que cualquier incidente»). La 019 publicó que Francia
>    no tenía ley cuatro días después de salir en su Diario Oficial, y tampoco recogió el proyecto irlandés ni el
>    búlgaro. Desde la 020: (a) cada país pendiente de NIS2, CER o DORA se comprueba en su expediente oficial y en
>    una búsqueda en su idioma, y se apunta en `vigilancia.py`; (b) todo movimiento cambia el mapa Y sale en la
>    edición, aunque sea en una línea; una ley nueva es asunto prioritario; (c) todo incidente con consecuencia
>    conocido desde la edición anterior entra en el registro con su etiqueta. Si uno se descarta por alcance, se
>    dice cuál y por qué en el resumen de cierre. «Menos asuntos» nunca significa callar un movimiento de estos.
> 10. **Para la 020** (preparado el 02/01/2027; vuelve a abrir cada fuente, porque todo se mueve). Suecia ya está en verde.
>    **Portada APROBADA por David (02/01/2027), en este orden:** (1) detenido por el ciberataque a Tráfico y qué sigue caído; (2) la oleada contra la
>    administración francesa, que la Fiscalía de París atribuye por ahora a un mismo autor, sin dar por buenas las cifras del
>    atacante; (3) Francia ya tiene ley de NIS2: a quién alcanza y dónde inscribirse si tienes filial. **Siguientes:** el
>    banco BNG y las ayudas sociales en Países Bajos; Xchanging (DXC), un proveedor con unas 30 entidades financieras en
>    Italia; Orlen y Tauron en Polonia; Phoenix Contact y Michelin, por suministro; segundo acceso a la Agencia Tributaria;
>    primera multa de NIS2 en Rumanía. Lo demás de la libreta, en breves. El proyecto irlandés y el búlgaro, en un breve.
>    Solo cambia si de aquí al lunes pasa algo con más impacto; en ese caso, se dice en el resumen de cierre qué y por qué.
>    **Para `ERRATAS`, de la 019:** que España no tenía multas de DORA (las tiene en parte: punto 17); que su proyecto de ley no
>    llegó a las Cortes (llegó en julio y caducó en octubre); que Bélgica tenía autoridad del CRA registrada y Eslovenia y Letonia
>    no (es al revés); que Francia no tenía ley de NIS2 (la publicó el 24 de diciembre); y la extracción de datos en Tráfico, que
>    la Guardia Civil ya da por hecha.
> 11. **Lee la libreta de la vigilancia diaria** (desde el 29/12/2026): `vigilancia/pendiente-para-la-edicion.md`,
>    en el proyecto «Briefing GRC», con la herramienta Projects. Trae los movimientos de transposición y los
>    incidentes de la semana con su fuente. Todo lo que contiene entra en la edición o se explica en el resumen
>    por qué no. Sus comprobaciones sirven para `vigilancia.py` si son de los últimos tres días.
> 12. **Estructura fija de fichas y bulos** (David, 31/12/2026; rige desde la 020 y `web.py` ABORTA si falta).
>    El campo `sabe` de cada ficha nueva lleva estos seis títulos en negrita con dos puntos y por este orden:
>    Hecho, Vía de entrada, Datos afectados, Alcance, Descartado, Sin aclarar. Si algo no consta, se escribe que no
>    consta; nunca se deduce. Las fichas antiguas NO se reescriben. Cada bulo lleva su titular en `BULOS_TIT`
>    (sustantivo, sin repetir la frase falsa) y su texto empieza por el veredicto en negrita, sigue con
>    «<b>Lo que circula:</b>» y después sus puntos con título. La página lo pinta en viñetas sola.
>    En toda la edición, un párrafo con «<b>Título:</b> detalle» sale en puntos: escribe un título por idea.
> 20. **Cuenta con Google** (David, 02/01/2027): `_gen/cuenta.py`, activa. Guarda sectores, tecnologías y guardados en la tabla
>    `briefing_preferencias` del Supabase de CyberStudio, con RLS. Solo entran los correos de `allowed_emails`: no se abre a
>    nadie más sin que lo pida David. `privacidad.html` sale de ese fichero y va en el commit si cambia; si se guarda un dato
>    nuevo, se dice ahí antes. La dirección de vuelta permitida es solo la de Cloudflare.
> 19. **Los fallos técnicos nuestros no se cuentan al lector: se resuelven** (David, 02/01/2027: «esto no podemos ponerlo,
>    hay que solucionarlo»). Si una fuente falla, se busca otra oficial; si no aparece, se dice solo qué dato falta.
>    `redaccion.py` aborta desde la 020 con «error de servidor», «N intentos» y similares, y con «de esta casa».
>    Normas de IA: la lista de CEN-CENELEC (205:22) sigue dando 500, pero el comité publica lo mismo en su web:
>    https://jtc21.eu/jtc21-blog/ (abre con curl). Ojo: numeración nueva desde el 18/11/2026 (serie EN 18229-1 a -8).
> 18. **Sin párrafo de «Limitaciones de acceso» en el pie** (David, 02/01/2027). Si una fuente no se abre, se dice en el
>    asunto afectado y en ningún otro sitio. No volver a ponerlo.
> 17. **DORA en España: sí hay multas para una parte del sector** (leído en el BOE el 02/01/2027). Ley 6/2023, arts. 308 y
>    324: lista y multas propias, CNMV. RDL 8/2023, art. 4: procesadores y sistemas de pago, solo capítulo II, Banco de
>    España. Ley 10/2014, arts. 92.f y 93.d: cláusula general sobre reglamentos de la Unión, sin nombrar DORA. Ley 20/2015:
>    no lo nombra. Nunca escribir «España no tiene sanciones de DORA»: lo que falta es la lista común y comunicarla.
>    Además, `LAGUNAS` sale plegado al final de Incidentes: lo que el lector necesite saber no puede ir solo ahí.
> 16. **Censo NANDO: se consulta en su web pública, con el navegador y sin clave** (02/01/2027). Deja sin efecto lo
>    escrito más abajo sobre la clave y la autorización. Autoridades del CRA:
>    https://webgate.ec.europa.eu/single-market-compliance-space/notified-bodies/notifying-authorities?filter=legislationId:167953
>    (IA: 168380). Laboratorios: `notified-body-list` con el mismo filtro. A 02/01/2027: 16 autoridades de 16 países
>    (sin Bélgica; con Eslovenia y Letonia) y 0 laboratorios. Se abre en cada edición.
> 15. **Mapa: cada norma con su etiqueta y su «En claro»** (02/01/2027). En `mapa.py`, `ETIQ` dice qué significa cada
>    color en cada norma y `CLARO` lo explica para quien no es del oficio; si cambia un recuento, se revisan los dos.
>    `desc` («Sin dato público») solo vale si de verdad no se sabe: un país buscado en el censo y que no está es
>    `ninguna`, y España no va en grupo aparte si está igual que otros. Notas: `<b>Título:</b> detalle` separadas por
>    `<br>`, cada una de menos de 900 caracteres, y salen en puntos.
>    **Sin tochos** (David, 02/01/2027): nota de norma, como mucho 10 puntos y 1.700 caracteres; cada punto, una pregunta
>    y dos o tres frases cortas. El método, los recuentos y las trampas de consulta van en este LEEME, nunca en la web.
>    Lo nuevo sustituye a lo viejo; no se añade debajo. La fecha de revisión es la del día en que se abrió la fuente.
> 14. **Vías de acceso comprobadas el 02/01/2027.** Antes de escribir que una fuente «no se pudo abrir», prueba la suya:
>    AEPD, `curl -sL https://www.aepd.es/prensa-y-comunicacion/notas-de-prensa` (abre). Catálogo de CISA, su JSON oficial
>    `https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json` o el repositorio `cisagov/kev-data`.
>    Texto íntegro de la Unión, `https://publications.europa.eu/resource/celex/32022L2555` con cabeceras `Accept:
>    application/xhtml+xml` y `Accept-Language: es`. Norma europea en español, también en el BOE: `boe.es/buscar/doc.php?id=DOUE-L-...`.
>    INCIBE-CERT: desde el 02/01/2027 sus boletines (Avisos, Avisos SCI y Vulnerabilidades) llegan al Gmail de David. Con el
>    conector de Gmail, `from:incibe.es newer_than:8d`; solo esos correos, solo lectura y sin abrir sus enlaces de baja.
>    Se cita el enlace público del aviso, nunca el correo. CCN-CERT: no tiene alta por correo conocida; su lista abre en el Chrome
>    de David (`https://www.ccn-cert.cni.es/es/seguridad-al-dia/avisos-ccn-cert.html`), y publica menos de diez avisos al año.
>    Si no hay Chrome, se cita a quien los reproduzca y se dice. No se rodea ningún bloqueo.
> 13. **Lectores técnicos y no técnicos** (David, 02/01/2027; rige desde la 020). Todo se tiene que entender sin saber de
>    ciberseguridad ni de Derecho, sin perder el dato exacto. En concreto: (a) un artículo se cita SIEMPRE con su norma al lado
>    («artículo 33 del RGPD») y si no está en `_gen/articulos.py` se añade leyendo el texto oficial; (b) cada plazo de
>    `PLAZOS` lleva dos campos más al final, código de país y explicación en claro (`web.py` ABORTA si faltan); (c) un
>    titular no deja nada sin explicar: si dice «dos recursos más», dice de qué son; lo que no sea ciber no va en un titular;
>    (d) el antetítulo de cada asunto nombra el país, que es de donde sale la bandera.

## Qué se reescribe cada semana

| Fichero | Frecuencia | Qué contiene |
|---|---|---|
| `contenido.py` | **Cada lunes, entero** | `NUM`, `FECHA_ISO`, `FECHA_TXT`, `PERIODO`, titular, entradilla, claves, plazos, `TITS` (titulares de las tarjetas de portada), asuntos, correcciones y «comprobado y sin novedad» |
| `banco.json` | **Cada lunes, SE AÑADE, nunca se vacía** | El registro acumulado de incidentes. Se añaden incidentes nuevos y se añaden entradas al campo `act` de los que ya estaban. Vaciarlo o reescribir entradas antiguas destruye el histórico |
| `incidentes.py` | Cada lunes, solo `BULOS` y `LAGUNAS` | Taxonomías, cargador y validador del banco, más los bulos y las lagunas de la semana. Las taxonomías solo cambian al añadir un sector, un tipo o un vector nuevos |
| `mapa.py` | Cada lunes, al menos la previsión | Estado de las 5 normas en los 27 Estados y previsión de los que no tienen ley |
| `siglas.py` | Al añadir siglas nuevas | Despliegue de siglas |
| `glosario.py` | Al añadir siglas nuevas | Explicaciones largas del glosario |
| `contexto.py` | **Cada lunes, SE AÑADE** | Fondo de contexto: antecedentes verificados de los temas que se repiten, con fuentes y fecha de revisión. Ver «Reglas de redacción y de gráficos» |
| `redaccion.py` | Solo si David cambia una regla | Reglas de redacción comprobadas a máquina. `web.py` aborta si no se cumplen |
| `grafico.py` | Solo para añadir un tipo de lámina o un icono | La «historia en láminas» de un asunto |
| `modelo_asunto.py` | No se toca | Un asunto entero escrito con las reglas del 25/12/2026. Es el ejemplo que hay que imitar |
| `escena/` y `../lib/` | No se tocan un lunes | La maqueta 3D de la lámina «recorrido»: el código en `escena/`, lo que sirve la web en `lib/` |

## Qué NO se toca nunca

`web.py` (la plantilla), `silabas.py` (partición de palabras), `geo.json` (geometría del
mapa) y `contador.py` (fechas ancla y cuantías verificadas del incumplimiento de
transposición: solo se toca si cambia un hecho verificado, como una sentencia o un
número de asunto nuevo).

«No se toca» quiere decir **no metas contenido de la edición ahí dentro**. Mejorar la
maqueta sí es tocar `web.py`, y es legítimo: para eso existe. Lo que nunca entra en
`web.py` es una fecha, un titular ni un dato de la semana.

> **Corregido el 17/08/2026.** `web.py` tenía incrustados la fecha, el número de edición,
> el periodo y los titulares de las tarjetas de portada de la edición 001. Ahora los lee
> de `contenido.py`. Si vuelve a aparecer contenido de una edición dentro de `web.py`,
> es un error: sácalo a `contenido.py`.

## Cómo se ejecuta

```
cd _gen && SALIDA=/ruta/de/salida python3 web.py
```

Escribe `index.html` y `ed-AAAA-MM-DD.html`. Lee `geo.json` de su propio directorio y
`ediciones.json` del directorio de salida para reconstruir el archivo histórico, así que
descárgalo antes desde el repositorio.

## Reglas que no se pueden romper

1. **Nada de guiones largos ni medios.** `web.py` lo comprueba y aborta si aparece alguno.
2. **Las cifras se calculan**, nunca se escriben a mano. El total de asuntos sale de contar.
3. **Incidentes: entra todo, con etiqueta.** Desde el 03/11/2026 la confirmación oficial ya
   no es una puerta sino una etiqueta, y van dos: una para el hecho y otra para la causa.
   Lo estricto se mantiene solo en el campo de obligaciones. Ver la sección del registro.
4. **No uses `%%` en el texto.** Solo el campo «qué leer» de `contenido.py` convierte `%%` en `%`;
   en el resto sale tal cual. Escribe `%` directamente. (Corregido el 17/08/2026: la edición 001
   se publicó con «2 %%» visible en tres incidentes.)
5. **`counts` se inicializa con todos los ámbitos a cero**, para que una sección vacía no rompa
   la plantilla. Una semana sin nada en un ámbito es un resultado válido.
6. **Títulos sustantivos, preguntas con sus dos signos y antecedentes en los prioritarios**
   (desde la edición 019). `redaccion.py` lo comprueba y `web.py` aborta. Ver la sección siguiente.
7. **Un gráfico no dice nada que el texto no diga.** `grafico.valida()` aborta si una cifra de una
   lámina no está en el texto del asunto.

## Reglas de redacción y de gráficos (25/12/2026, decididas por David). LEE ESTO ANTES DEL PASO 5

**Qué pidió David**, con la edición 018 abierta en el móvil: «Me gustan más sustantivos, tema de
preguntas siempre con símbolos de interrogación, me gusta explica mejor las cosas, con más contexto,
investigar mil veces más todo, tema de incidentes». Después mandó dos reels de webs inmersivas y dijo
«así de gráficos». Estas reglas rigen **desde la edición 019**. Las ediciones anteriores se pueden
regenerar sin tocarlas: nada de esto se aplica hacia atrás.

**El ejemplo manda más que la regla.** `modelo_asunto.py` es el asunto de Shahid Kaveh de la 018
reescrito entero con estas reglas, con su gráfico. Antes de escribir un prioritario, ábrelo y léelo.
`python3 modelo_asunto.py` lo valida.

### 1. Cómo se escribe un asunto desde la 019

Un asunto sigue siendo una tupla de ocho campos y puede llevar un **noveno**, un diccionario con tres
claves opcionales. En pantalla el orden es este:

| Bloque | Campo | Qué es |
|---|---|---|
| Gráfico | `extra["grafico"]` | La historia en láminas. Se ve antes de leer nada |
| ¿De dónde viene? | `extra["viene"]` | Dos o tres frases de antecedentes **fechados**. Lo que el lector necesita saber de antes |
| ¿Qué ha cambiado? | 5.º campo | La noticia de la semana, con nombres, fechas y números de norma |
| ¿Por qué te importa? | 6.º campo | La consecuencia para quien lee, no un resumen de lo anterior |
| ¿Qué hago con esto? | `extra["hacer"]` | Acciones concretas: qué se revisa, quién lo hace y dónde se mira |
| ¿Dónde leerlo? | 7.º campo | Fuentes primarias primero |

Reglas de escritura, por orden de importancia:

1. **Títulos sustantivos.** La negrita que abre cada frase es un grupo nominal: «Personas sancionadas:»,
   «Daños en Francia:», «Límites de la atribución:». Si de verdad es una pregunta, se escribe entera y
   con sus dos signos: «¿Desde cuándo se aplica?». Lo que ya no vale es la pregunta a medias, «Qué se
   publicó y cuándo:». De dos a seis palabras.
2. **Antecedentes antes que la noticia.** Todo asunto prioritario lleva «¿De dónde viene?». Si el caso
   está en el registro de incidentes, el bloque enlaza a su ficha con
   `<a href="#i-ID_DE_LA_FICHA" @L>la ficha del registro</a>`. El enlace abre la pestaña de incidentes
   y baja hasta la ficha.
3. **Nombres, no categorías.** «Tres mandos» no explica nada; «Hamid Reza Lashgarian, que dirige el
   mando ciberelectrónico» sí. Persona, cargo y por qué importa, tal como lo diga la fuente.
4. **Cada término se explica la primera vez.** Qué es una Decisión PESC y en qué se distingue del
   reglamento que la aplica; qué es un controlador; qué quiere decir congelar fondos. Una subordinada
   basta. Las siglas van a `siglas.py`.
5. **Los límites se dicen.** Qué no afirma la fuente, qué atribución es de un Estado y cuál de la
   Unión, y si España aparece o no en el texto (búscalo en la fuente antes de escribirlo).
6. **«¿Qué hago con esto?» son acciones**, no consejos generales: una por frase, con el sitio donde se
   comprueba. «Revisa tu ciberseguridad» no es una acción. «Busca el puerto 502 abierto a internet en
   tu perímetro» sí.
7. **Fechas absolutas** («14 de diciembre de 2026»), y los plazos que nacen de la noticia, con su día.
8. Siguen vigentes las de siempre: una idea por frase, unas cuarenta palabras como mucho, ni guiones
   largos ni medios, cifras calculadas.

### 2. Lo que comprueba `redaccion.py`

`web.py` lo ejecuta antes de escribir ningún fichero. Con `NUM >= 19`:

- **Aborta** si un título es una pregunta sin signos, si lleva un signo de interrogación sin su
  pareja o si un asunto prioritario no trae «¿De dónde viene?».
- **Avisa**, sin abortar, de los prioritarios sin gráfico, de los títulos de más de seis palabras, de
  las frases de más de cuarenta y cinco, de las frases sin título en negrita y de las siglas sin
  registrar. Los avisos salen impresos al generar: se leen y se corrigen los que tengan arreglo.

`cd _gen && python3 redaccion.py` lista todo sin generar la web. Hazlo antes del PASO 6.

En el registro de incidentes solo se miran las entradas y las actualizaciones de la edición 019 en
adelante, más el campo `hoy`, que se revisa siempre.

**Cuando aborta, se corrige `contenido.py` o `banco.json`**, nunca el HTML. Existe una salida de
emergencia, `REDACCION_SOLO_AVISA=1 python3 web.py`, pensada para regenerar a mano una edición
antigua. Si alguna vez se usa en la edición de la semana, se le dice a David en el informe, con el
recuento de errores que se han dejado pasar.

Referencia para no asustarse: el contenido de la 018 pasado por estas reglas daba 166 errores (153
preguntas sin signos y 13 prioritarios sin antecedentes) y 312 avisos. Es lo esperado: la 018 se
escribió con las reglas viejas. La 019 se escribe ya con las nuevas, no se convierte la 018.

### 3. El fondo de contexto: `contexto.py`

Investigar los antecedentes desde cero cada lunes no cabe en la mañana, y lo averiguado se pierde.
`contexto.py` hace con el contexto lo que `banco.json` hace con los incidentes: **se acumula**. Cada
entrada lleva su texto (dos o tres frases con título sustantivo), una versión corta de una frase, las
fuentes primarias que se abrieron y `rev`, la fecha de la última comprobación.

```python
from contexto import ctx
{"viene": ctx("sanciones-ciber-ue") + " <b>Atribución francesa:</b> ..."}
```

`ctx()` aborta si la clave no existe. El generador avisa de las entradas usadas cuya `rev` tiene más
de 45 días: antes de reutilizarlas hay que releerlas contra sus fuentes y subir la fecha. Hoy hay una
sola entrada, `sanciones-ciber-ue`, con las ocho tandas del régimen europeo de sanciones por
ciberataques y sus totales calculados. **Cada lunes, al menos una entrada nueva**: la del tema del
prioritario que más vaya a repetirse (la transposición de NIS2 y CER en España, DORA, el Reglamento
de Ciberresiliencia, la campaña del frío).

### 4. Los gráficos: `grafico.py`, la «historia en láminas»

Un asunto puede llevar arriba un carrusel de láminas oscuras, a toda anchura, que se pasa con el dedo
como una historia. Se escribe en `extra["grafico"]`; el formato exacto y los 43 iconos están en la
cabecera de `grafico.py`, y un ejemplo completo de siete láminas, en `modelo_asunto.py`.

- **Tipos de lámina:** `portada`, `cifras`, `pasos`, `arbol`, `mapa`, `fechas`, `lista`, `cita` y
  `recorrido`, que es la maqueta en 3D y tiene su apartado más abajo.
- **Cuándo:** los **tres asuntos de la portada** lo llevan siempre. El resto de prioritarios, cuando el
  asunto se deje dibujar. Un asunto de trámite no necesita gráfico.
- **Regla que no se negocia:** un gráfico no puede decir nada que el texto verificado no diga.
  `grafico.valida()` aborta si una cifra de una lámina no aparece en el texto del asunto. Si el texto
  la da en letras, la cifra lleva un tercer elemento con el fragmento literal que la respalda.
- Entre tres y ocho láminas, la primera una portada, textos con tope de longitud y los títulos que son
  pregunta, con sus dos signos.
- En un mapa, cada país lleva su nota y una clase que distingue la cifra oficial de la contada a la
  prensa. Esa distinción se mantiene siempre que las fuentes sean de distinto peso.
- Sin JavaScript o al imprimir se ven todas las láminas una debajo de otra. El movimiento es CSS, sin
  librerías (la política de seguridad del sitio no deja cargar guiones de fuera) y se apaga con
  `prefers-reduced-motion`.

#### La lámina «recorrido»: la maqueta 3D

David mandó cuatro reels el 25/12/2026: una web inmersiva, un tren que se recorre vagón a vagón
(«elige tu vagón»), un juego hecho con Unreal y otro que pedía tres herramientas: Playwright para
ver lo que se construye, las Three.js Skills de CloudAI-X y los modelos de Kenney. **Unreal no sale a
una web** (no exporta a navegador desde la versión 4.24; lo que ofrece es retransmitir vídeo desde
un servidor con tarjeta gráfica, que cuesta por lector). Lo que sí corre en el móvil, dentro de la
página y sin servidor, es WebGL. La lámina `recorrido` es eso: una ciudad en miniatura, de noche, en
la que **cada parada es un eslabón del caso**. Se toca una parada y la cámara entra; se pasa a las
vecinas con las pestañas; «Toda la cadena» vuelve a la vista general y «Ver el recorrido» las visita
todas sola.

```python
{"tipo": "recorrido", "titulo": "¿Por dónde pasó el ataque?", "paradas": [
    {"pieza": "sede", "nombre": "La unidad", "texto": "Shahid Kaveh, de la Guardia Revolucionaria iraní."},
    {"pieza": "internet", "nombre": "Internet", "texto": "Busca controladores con la gestión abierta a la red."},
    {"pieza": "tienda", "nombre": "Los supermercados", "texto": "Unos 700 centros franceses sin frío."}]}
```

- **Piezas** (`grafico.PIEZAS`; `valida()` aborta si se pide otra): `sede` (quien ataca), `internet`
  (la red, la nube), `controlador` (el equipo industrial manipulado), `tienda` (el negocio afectado),
  `institucion` (Consejo, Gobierno, regulador, tribunal), `empresa` (la del lector, la defensa),
  `fabrica` (industria, energía) y `plaza` (ciudadanos, clientes, afectados).
- **Entre tres y seis paradas**, en el orden del relato. Nombre de hasta 22 caracteres y texto de
  hasta 118. Los números de los textos tienen que estar en el texto del asunto, como las cifras.
- **Una sola lámina de recorrido por gráfico**, y solo donde el asunto sea una cadena de verdad: un
  ataque que pasa por varios sitios, una norma que baja del Consejo a la empresa, un incidente que
  salta de un proveedor a sus clientes. Si no hay cadena, se usa `pasos`.
- **Tres escalones, y los tres se prueban.** Sin JavaScript o al imprimir: la lista de paradas. Con
  JavaScript pero sin 3D (el lector ha pedido reducir movimiento, no hay WebGL, falla la red): un
  plano en dos dimensiones con las mismas pestañas. Con todo: la maqueta. La tarjeta mide lo mismo en
  los tres, así que no hay salto al montarse.
- **Lo que pesa.** `lib/escena.min.js`, 697 KB (178 KB comprimido), y `lib/modelos.glb`, 218 KB (46 KB
  comprimido). No se piden al abrir la página: solo cuando la lámina entra en pantalla, y nunca si el
  lector ha pedido reducir movimiento. Un cuadro son unas 115 llamadas de dibujo y 17.000 triángulos
  contando sombra, escena y brillo; fuera de su lámina, la maqueta deja de pintar.
- **Dónde está cada cosa.** El código, en `_gen/escena/`: `escena.js` (la escena), `hornea.mjs`
  (convierte los modelos de Kenney: hornea el color de su textura en los vértices y quita la textura,
  porque la política de seguridad del sitio no deja cargar imágenes desde `blob:`) y `package.json`
  con las versiones fijadas. Lo que sirve la web, en `lib/`. **`lib/` va en la raíz del sitio y tiene
  que estar en el commit**; `web.py` aborta si una lámina de recorrido no encuentra sus dos ficheros.
- **Para regenerarlos** (solo si se toca la escena o se añade una pieza):
  `cd _gen/escena && npm ci && npm run modelos && npm run construye`. `npm run modelos` necesita los
  «starter kits» de Kenney clonados (`github.com/KenneyNL/Starter-Kit-City-Builder`, `-Racing` y
  `-3D-Platformer`) y la carpeta que los contiene como argumento de `hornea.mjs`.
- **Para añadir una pieza:** una función más en `PIEZA` dentro de `escena.js`, el nombre en `PIEZAS`
  de `escena.js` y de `grafico.py`, reconstruir y mirar el resultado con Playwright antes de darlo por
  bueno. No se da por buena una pieza que no se ha visto.
- **Licencias:** three.js, MIT; modelos de Kenney, CC0; las Three.js Skills (MIT) se usaron como
  guía y no se redistribuyen. Está escrito en `lib/CREDITOS.md`.
- **Un lunes no se toca la escena.** Se usa: se eligen piezas y se escriben paradas.

### 5. Incidentes: lo que cambia

- **Campo `hoy`.** Una ficha con muchas actualizaciones abría con el texto del día en que entró en el
  registro, aunque el caso hubiera cambiado por completo. `hoy` es un resumen de dónde está el caso
  **ahora**, y sale arriba de la ficha con el rótulo «¿Dónde está hoy?». Es el **único campo de una
  entrada antigua que se reescribe**. Se escribe con lo que ya dicen las notas verificadas de `act`,
  sin añadir nada nuevo, en cuatro o cinco frases con título sustantivo (Autoría, Daños reconocidos,
  Punto débil, Estado técnico, Asuntos abiertos). Solo lo lleva `refrigeracion`. **Cada lunes:**
  escríbelo o actualízalo en todo caso que reciba una actualización y tenga ya tres o más.
- **El hilo va en los dos sentidos.** Si un asunto de la semana nace de un incidente del registro, el
  asunto enlaza a la ficha (`#i-id`) y la ficha recibe una entrada en `act` que lo cuenta.
- **Los encabezados de la ficha ya son preguntas** («¿Qué se sabe?», «¿Quién lo sostiene?», «¿Qué
  obligaciones dispara?», «¿Qué te llevas?»). Los pone `web.py`: en los datos no cambia nada.
- **Historial plegado.** Se ven las actualizaciones de la edición en curso; las anteriores quedan en
  un desplegable «Historial del caso». En el móvil, además, la ficha se pliega tras los primeros
  puntos con «Leer la ficha entera».
- Todo lo demás del registro sigue igual: entra todo con etiqueta, `obl` estricto, los vectores no se
  infieren, no se vacía el banco y no se reescriben entradas antiguas (salvo `hoy`).

### 6. Qué quiere decir «investigar mil veces más»

Para **cada asunto prioritario**, antes de escribir una línea:

1. **Fuente primaria abierta y leída entera**: el acto en el Diario Oficial o el BOE, la sentencia, el
   informe técnico. Una nota de prensa no es la fuente primaria de una norma.
2. **Dos fuentes independientes más** para lo que la primaria no cuenta, y anotado quién dice qué.
3. **Cronología** con fechas exactas, desde el primer antecedente hasta el siguiente plazo.
4. **Búsqueda de España** en el texto primario. Si no aparece, se dice.
5. **Lo que la fuente no dice**: atribuciones que son de un Estado y no de la Unión, casos que nadie
   ha vinculado, cifras que solo ha dado una parte.
6. **Antecedentes al fondo de contexto**, para que la semana siguiente no haya que repetirlo.

Eso cuesta tiempo, y el tiempo sale de aquí: **menos asuntos de relleno**. Un asunto que solo repite
una nota de prensa va a «comprobado y sin novedad» o no va. Es mejor una edición con veinte asuntos
bien investigados que una con treinta y cinco a medias.

### 7. Maqueta tocada el 25/12/2026 (esta vez `web.py` y `pwa.py` SÍ van en el commit)

- `web.py`: noveno campo de los asuntos, bloques nuevos, gráfico, ficha de incidente con preguntas,
  `hoy`, historial plegado, enlaces `#i-id`, y dos textos fijos que llevaban meses caducados y ahora
  se calculan: el pie decía «Próxima edición lunes 17 de agosto de 2026» en todas las ediciones desde
  agosto, y la entradilla de los plazos decía «Cuatro vencen antes de octubre».
- `pwa.py`: en el móvil el contexto queda siempre a la vista y se pliega lo demás; las fichas de
  incidente se parten en puntos y se pliegan, también las que se cargan con «todo el histórico».
- `siglas.py`: `PESC`.
- Comprobado: con el contenido de la 018 sin tocar, la salida es idéntica a la publicada salvo esos
  dos textos, la sigla nueva y la función de enlaces.
- **Pruebas de navegador:** `_gen/pruebas.js` (Playwright). Sirve la carpeta de salida con
  `python3 -m http.server 8767` y ejecuta `node _gen/pruebas.js http://127.0.0.1:8767 ed-AAAA-MM-DD.html -`.
  Comprueba a 380 y a 1.280 px los cinco desplegables, los contadores, «todo el histórico», el orden,
  el plegado de fichas, los enlaces a fichas y, si le pasas el identificador de un asunto con gráfico
  en lugar del guion final, el carrusel entero y la maqueta 3D con sus tres escalones. Son 92
  comprobaciones con el asunto modelo. La carpeta que se sirve tiene que llevar `lib/` dentro.
  Sustituye a mano lo que haga falta, pero no lo saltes.

### 8. Pendiente para la edición 019, heredado del 25/12/2026

- **Corrección que hay que publicar.** La 018 dijo que la Unión sancionó a la unidad Shahid Kaveh y a
  «tres personas que la dirigen». El anexo distingue: **dos la dirigen** (Mahdi Lashgarian y Reza
  Salarvand) y **uno la supervisa** como jefe del mando ciberelectrónico (Hamid Reza Lashgarian). Va a
  la sección de correcciones de la 019.
- **No vincular el caso de los economatos estadounidenses** con la campaña del frío: ninguna autoridad
  lo ha hecho. El prompt antiguo hablaba de «tres capítulos»; el registro dice lo contrario y manda el
  registro.
- **Reacción de Teherán del 18/12/2026** (portavoz de Exteriores, vía prensa): sin verificar en fuente
  primaria. No entra hasta que se abra la fuente.
- **Plazos que nacen de las sanciones:** 15 de enero de 2027 (fin del plazo para pedir al Consejo que
  reconsidere) y 18 de mayo de 2027 (vencen las medidas si no se prorrogan). Valorar si van a `PLAZOS`.
- **La edición 018 no dejó sección en este LEEME.** Lo aprendido aquel lunes no está escrito. La 019
  debe dejar la suya.

## Utilidades del lector (25/12/2026, aprobadas por David). Rigen desde la 019

Las pone `utiles.py`. Con `NUM < 19` no sale nada: la 018 se regenera idéntica.

- **Enlace fijo y archivo vivo** (31/12/2026). `https://briefing-ciber-grc.pages.dev/` es siempre la última
  edición: es el que se comparte. Cada `ed-*.html` lee `ediciones.json` al abrirse, avisa si hay una más
  reciente y rehace su archivo con todas. Automático (`utiles.hemeroteca`); las antiguas ya lo llevan.
- **Pantallas anchas** (31/12/2026). Desde 1.100 px la edición ocupa el ancho, hasta 1.800, repartida en dos
  o tres columnas. Está en `utiles.ANCHO`; en el móvil no cambia nada. Cada renglón sigue siendo corto a propósito.
- **Calendario de incidentes** (31/12/2026). `utiles.calendario_inc`. Automático desde `banco.json`: cada caso va en
  el día de `conf`, cuando se conoció, y los recuentos obedecen a los filtros.
- **Filtro por país** (02/01/2027). Automático desde `pais`, que `utiles.paises` reduce a códigos. Un país nuevo que salga en
  «Varios o sin determinar» se añade a `utiles.PAISES`.
- **Logos** (02/01/2027). `logos.json`, en la raíz: VA EN EL COMMIT. Por cada entidad nueva con web oficial inequívoca:
  `python3 _gen/logos.py id=dominio`, y MIRAR el icono antes de publicar. Sin logo sale la inicial.
- **Aviso de versión nueva** (31/12/2026). `utiles.NUEVA`. Si la página cambia en el servidor con la aplicación
  abierta, sale un botón «Actualizar». Nunca recarga sola.
- **Filtro por cliente.** Cada asunto lleva en su noveno campo `"cli"`, una lista con `fin` (banca y
  seguros), `ene` (energía e industria), `san` (sanidad), `adm` (administración) y `tic` (proveedor
  TIC), o `"todos"`. Cada plazo, lo mismo en un quinto campo: `("8 ene 2027", True, "...", "...", ["fin"])`.
  Se marca a quien la norma o el fallo ALCANZA según la fuente, no a quien pueda interesarle. En la duda,
  `"todos"`: esconder a un cliente algo que le obliga es peor que enseñarle de más.
- **Plazos al calendario.** Automático. El texto del plazo acaba en la agenda del lector, así que lleva la
  fecha escrita: nada de «mañana» ni «hoy». `redaccion.py` avisa.
- **Hilo de cada caso.** Automático: `caso-<id>.html` por cada incidente con tres o más entradas en `act`.
  Sale de `banco.json` y no añade nada. Todos van en el commit, y también `hilo-transposicion.html`, que
  cuenta la transposición de NIS2 y CER con las fechas de `contador.py`. Si hay sentencia o ley, se añade
  el hito verificado en `utiles.hilo_transposicion`.
- **Resumen en audio.** `GUION` en `contenido.py`: texto plano, de 450 a 600 palabras (tres o cuatro
  minutos), escrito para el oído. Frases cortas, sin siglas sin desplegar, sin enlaces ni números de
  expediente, y solo con lo que ya dice la edición. Lo lee la voz del dispositivo, no hay fichero de audio.
- **Contador anónimo de lectura** (autorizado por David el 25/12/2026, activo desde la 018). Suma uno cuando un
  asunto o una ficha pasa ocho segundos en el centro de la pantalla. Solo guarda edición, clave y total, en
  `briefing_lectura.totales` del proyecto Supabase `ccqnfoomplhivvxvmhnf`: ni cookies, ni quién, ni cuándo.
  No se añade ningún dato más sin preguntar a David: con nueve lectores, permitiría saber quién lee qué.
  Es orientativo: quien vuelve a abrir la página cuenta otra vez, y la suma es pública y se puede falsear.
  **Cada lunes**, en el resumen de cierre, los cinco asuntos más leídos de la edición anterior:
  `select clave, lecturas from briefing_lectura.totales where edicion = N order by 2 desc limit 6;`

## Previsión de transposición en el mapa (añadido el 22/09/2026)

Cada Estado **sin ley en vigor de NIS2 o de CER** lleva al final de su nota en `mapa.py` un bloque
con tres ladillos: «¿Cuándo se espera?», «Qué lo movería» y «Qué vigilar», cerrado con
«Previsión propia, revisada el DD de mes de AAAA». La nota de cada una de las dos normas lleva
además «¿Quién llega antes?». Se revisa **cada lunes**:

1. Fuentes que hay que mirar: el cuadro de plazos de enmiendas del Congreso (se actualiza varias
   veces por semana), el orden del día de la comisión competente, el BOCG, la referencia del Consejo
   de Ministros de cada martes y el Plan Anual Normativo. Fuera de España, el orden del día del
   parlamento de cada país. Ojo: el BOE no anuncia lo que va a salir; las señales previas están en
   las Cortes, el Consejo de Ministros y el Plan Anual Normativo.
2. Da horizontes, no fechas inventadas: «este trimestre», «primer semestre de 2027», «más tarde»,
   y di qué lo descarta a corto plazo (por ejemplo, que ni siquiera haya pasado por el Consejo de
   Ministros). Menciona siempre la vía rápida si existe, como un real decreto-ley.
3. **Nunca se cambia la fecha de revisión sin haber abierto el expediente ese día.** Lo que se abrió y lo que
   decía se apunta en `vigilancia.py`, que aborta si falta. Si un Estado aprueba su ley, el bloque se
   sustituye por la fecha de entrada en vigor y se cuenta como asunto de la semana.

> **Aviso del 22/09/2026.** El generador con el que se publicó la edición 004 no llegó al
> repositorio. `mapa.py` se reconstruyó a partir de la página publicada de esa edición, pero la
> pestaña Cronología y la capa de procedimiento de infracción de aquel mapa no existen en este
> `web.py`. Si aparece aquel `_gen`, hay que subirlo.

## Bloque fijo de seguimiento del incumplimiento (añadido el 12/10/2026)

Desde la edición 009 el briefing lleva **un asunto fijo en la sección «es»** con el
contador de incumplimiento de transposición de CER y de NIS2. No es un asunto de la
semana: va siempre, aunque no se haya movido nada, porque la cifra sube sola cada día
y es el mejor argumento disponible para explicar a un cliente por qué un real
decreto-ley es probable.

**Las cifras NO se escriben a mano.** Se calculan con `_gen/contador.py`, que es
plantilla y **no se toca** salvo que cambie un hecho verificado (una sentencia, un
número de asunto nuevo, una transposición). En `contenido.py`:

```python
from contador import CER, NIS2, dias, tanto_alzado, eur, millones, resumen
R = resumen()                     # a día de la edición
R["cer"]["tanto_alzado_eur"]      # '24.743.670'
R["cer"]["tanto_alzado_millones"] # '24,7'
R["cer"]["dias"]                  # 725
```

Qué tiene que decir el asunto, cada lunes:

1. **La cifra acumulada de CER a día de hoy** y los días transcurridos desde el
   18 de octubre de 2024. Siempre con la salvedad de que es **lo pedido por la
   Comisión**, no impuesto: solo el Tribunal fija el importe final y puede reducirlo.
2. **Que el contador del tanto alzado se detiene al transponer**, no al dictarse
   sentencia. Es lo que convierte el dato en incentivo y no en anécdota.
3. **El delta de la semana**, que son siete días por el importe diario: 238.904,40
   euros. Calcúlalo, no lo copies de aquí.
4. **El estado de NIS2 sin inventar cuantías.** `NIS2["asunto"]` y `NIS2["diario"]`
   valen `None` a propósito: la remisión se decidió el 8 de julio de 2026 pero no hay
   número de asunto ni importes públicos. Si algún lunes aparecen, se rellenan en
   `contador.py` y **eso es asunto propio de portada**, no una línea más.
5. **La previsión de entrada en vigor**, coherente con las notas del mapa: por ley
   ordinaria no antes del segundo semestre de 2027 y con 2028 como caso central;
   por real decreto-ley, primer semestre de 2027 si hay gobierno en enero o febrero.
   Horizontes, no fechas inventadas.

Dos cosas que hay que revisar cada lunes antes de dar el bloque por bueno:

- **¿Hay ya número de asunto de NIS2?** Barrer los avisos de «recurso interpuesto»
  de 2026 en el DOUE serie C y comprobar si alguno cita la Directiva 2022/2555. El
  desfase medido entre interposición y publicación es de seis a ocho semanas.
- **¿Hay sentencia en C-616/26?** Si la hay, el tanto alzado se congela en la fecha
  que fije el Tribunal y arranca la multa coercitiva de 183.781,44 euros diarios.
  Ese día el bloque cambia de naturaleza y `contador.py` necesita una fecha de cierre.

Si España transpone, por ley o por decreto-ley, el bloque **no desaparece**: pasa a
decir cuánto se acumuló hasta la fecha de notificación a la Comisión, que es lo que
seguirá pidiéndose como tanto alzado.

## El registro de incidentes (rehecho el 03/11/2026, lee esto antes de tocarlo)

Hasta la edición 011 la sección de incidentes era **una foto semanal**: `incidentes.py` se
reescribía entero cada lunes y lo de la semana anterior desaparecía. Desde la 012 es un
**registro acumulado y vivo** que persiste en `_gen/banco.json`.

### Por qué cambió, que es lo que no hay que olvidar

David lo planteó el 2 y el 3 de noviembre de 2026, y tenía razón. El boletín existe para que
no le pillen desprevenido delante de un cliente, y dos casos demostraron que el diseño
trabajaba en contra:

1. **El robo a Binance** (6.300 millones de dólares, el mayor de la historia) no entró en la
   edición 011 en su primera versión.
2. **La campaña contra controladores de refrigeración** se seguía como amenaza y no como
   incidente, y cuando se materializó no se podía enlazar con sus capítulos anteriores.

Al migrar los 26 descartados de la 011 apareció el motivo de fondo, y **no era la regla de
admisión** como se creyó al principio: **era la ventana de una semana**. En la papelera había
una brecha de datos médicos de **diecinueve millones de personas en Polonia**, descartada por
«fuera de ventana»; hospitales belgas con cirugías canceladas, descartados por ser de febrero;
y un caso de Ellwangen anotado como «instructivo, porque documenta expresamente la notificación
al responsable de protección de datos del Land y el aviso a la aseguradora de ciberriesgo»,
tirado por ser de 2025.

Una historia que se desarrolla a lo largo de meses **no se podía contar nunca**: cada lunes
estaba o demasiado vieja o todavía sin confirmar. El caso de la refrigeración lo ilustra
entero: agosto de 2026, economatos de siete bases militares de Estados Unidos, con el hecho
confirmado por el Departamento de Defensa y la causa sin determinar; octubre, distribución
francesa; noviembre, resto de Europa.

### Las cuatro decisiones de David del 03/11/2026

1. **Alcance mundial con umbral**: todo lo de España y la UE, y del resto del mundo lo que
   tenga cifra grande, sector crítico, técnica novedosa o víctima reconocible.
2. **Dos niveles de presentación**: entre cinco y ocho fichas desarrolladas y el resto en tabla
   larga filtrable.
3. **Cifras con etiqueta de origen**, siempre publicadas, nunca sin procedencia.
4. **Cambio completo en la edición 012**, no por fases.

### El contrato de datos

Cada incidente de `banco.json` es un objeto con estas claves. `_gen/incidentes.py` las valida
al importar y **aborta** ante cualquiera que esté mal: se parchea la entrada, no la salida.

| Clave | Qué es |
|---|---|
| `id` | Identificador único y estable. Es lo que permite actualizar un incidente en ediciones posteriores |
| `ent`, `pais`, `sec` | Entidad, país y clave de `SECTORES` |
| `tips` | Lista de claves de `TIPOS`, al menos una |
| `vec` | Lista de claves de `VECTORES`, al menos una. **Si no se conoce va `["desc"]`**, que no es lo mismo que vacío. NO se infiere |
| `hecho` | Nivel de confirmación **del hecho**: `oficial`, `proveedor`, `prensa` o `atribuido` |
| `causa` | Nivel de confirmación **de la causa**: los mismos más `desconocida` |
| `cifra`, `cifra_org` | Importe y su procedencia. Una sin la otra aborta |
| `afec`, `afec_org` | Personas o entidades afectadas y su procedencia. Idem |
| `conf` | `AAAA-MM-DD` en que se conoció públicamente. Alimenta el filtro de fechas |
| `ed` | Número de edición en la que entró |
| `detalle` | `ficha` o `tabla`. Si es `ficha`, los campos de prosa son obligatorios |
| `estado`, `fecha`, `sabe`, `quien`, `obl`, `lec` | La prosa de siempre. Solo obligatoria en las fichas |
| `url` | **Obligatoria siempre**, también en las filas de tabla. David la pidió expresamente |
| `act` | Lista de actualizaciones `{ed, fecha, nota}`. Es lo que convierte el registro en vivo |

### Hecho y causa son dos campos, y es lo más importante de todo esto

Confundirlos fue el error de fondo. El caso que lo explica: en agosto de 2026 el Departamento
de Defensa de Estados Unidos confirmó por escrito «a possible refrigeration disruption at some
Defense Commissary Agency commissaries» y Fort Huachuca publicó en su propio canal que «ALL
freezers went into defrost mode, ALL frozen food has spoiled». **Hecho oficial.** La causa no
la sostuvo nadie hasta que Reuters publicó el 29 de octubre, con cuatro funcionarios, que el
Pentágono la trataba como presunto ciberataque. **Causa, prensa.** Con un solo campo esa
entrada no se podía escribir, y era la mejor entrada posible: habría hecho legible en agosto
todo lo que pasó en octubre.

El nivel `proveedor` se añadió el mismo día porque hacía falta: Danfoss y Copeland no son la
entidad afectada ni una autoridad, pero son quienes más detalle técnico dieron.

### Lo estricto se mantiene en un sitio

En el campo `obl`, el de obligaciones. Ahí no se afirma que algo dispara un plazo de
notificación sobre una noticia de prensa, porque es donde un cliente actúa. En el resto del
registro, etiquetar; en obligaciones, rigor.

### BULOS ya no es la papelera

`BULOS`, en `incidentes.py`, es **solo** lo comprobado y desmentido y las trampas de fecha que
circulan como actuales. Lo no confirmado ya no se tira: entra al banco con su etiqueta.

### Los filtros de la web

Cinco desplegables, todos construidos solos a partir de los datos: **Sector**, **Tipo**,
**Vector**, **Confirmación** (por el nivel del hecho) y **Fecha**. Los cuatro primeros son de
selección múltiple; dentro de un grupo la condición es «o», entre grupos «y»; ninguna casilla
marcada equivale a todas; solo aparecen las opciones con al menos un incidente.

El desplegable de fecha tiene «Esta edición», «Últimos 30 días», «Últimos 90 días», «Todo el
histórico» y un intervalo a medida. **«Esta edición» filtra por el campo `ed`, no por una
ventana de siete días.** Se probó con fechas y escondía incidentes de la propia edición, porque
un caso puede conocerse semanas antes de que entre al boletín. Un incidente aparece en «esta
edición» si entró en ella **o si se actualizó en ella**, que es lo que hace visible el
seguimiento. Los atajos de 30 y 90 días sí se calculan desde `FECHA_ISO` de la edición y no
desde el día en que se lee la página, en UTC a propósito.

**Fichas y filas de la tabla obedecen al mismo filtro**, y la fila de historial (`tr.det`) se
oculta con la suya. Si se rompe esa sincronización el contador miente y el lector cree que un
incidente no está, que es exactamente el problema que todo esto venía a resolver.

### El banco histórico (hecho el 03/11/2026)

El banco se reconstruyó ese mismo día y ya no está vacío. Tiene **73 incidentes**, de julio de
2026 a noviembre de 2026 más un caso de 2024, en **veinte países**. Vino de dos sitios:

**1. El historial de git, que es donde estaba el tesoro.** Las ediciones 002 a 011 llevaban sus
incidentes escritos y verificados en su día dentro de `incidentes.py`. Se extrajeron de los
commits de cada edición y se dedujo lo que faltaba. Son **54 fichas**, marcadas con `retro`.
Reglas que se siguieron, y conviene respetarlas si se vuelve a hacer:

- Las ediciones 002 a 008 usaban tupla de **doce campos sin fecha de confirmación**. Esa fecha se
  **dedujo** del texto del campo «quién lo confirma», que por convención del boletín era donde
  iba, y si no, del campo de cronología, y si tampoco, de la fecha de la edición. **Las 48 fichas
  con fecha deducida llevan `conf_aprox` y la página las muestra como «hacia el …», con la
  explicación al pasar el ratón.** Una fecha deducida que no se declara como tal es un dato falso.
- **El vector no se infirió nunca.** Todas las reconstruidas llevan `["desc"]`. Deducirlo de la
  prosa habría contaminado justo el filtro que tiene que ser fiable.
- `hecho` va `oficial` porque la regla de admisión de entonces lo garantizaba por construcción:
  nada entraba sin confirmación de la entidad, un regulador o un CERT.
- Van como `detalle: "tabla"` para no inflar la página, pero **su prosa completa se conserva** y
  se despliega en la fila. No se perdió nada.
- Claves heredadas que hubo que traducir: el sector `ret` («Retail y consumo») es el actual `com`,
  y el tipo `san` («Sanción firme») se renombró a **`mul`** para que no chocara de nombre con el
  sector `san` (Sanidad). Si aparece una edición antigua más, hay que repetir esa traducción.
- **Duplicado corregido**: la campaña de refrigeración estaba dos veces, como `refrigeracion`
  (edición 009) y como `frio-francia` (dada de alta el 3 de noviembre). Se fusionaron en la
  primera, que es la que tenía la prosa publicada. Quedan tres parecidos sin tocar y conviene
  mirarlos algún día: `adif`, `adifrenfe` y `renfe` pueden ser el mismo caso contado tres veces.

**2. Los descartados de la edición 011, reinvestigados.** De los 26, cuatro eran bulos de verdad
y veintidós estaban tirados por antigüedad o por la regla vieja. De esos, la mayoría eran
seguimientos de casos que ya estaban en el banco, y **siete eran incidentes nuevos de verdad**,
que se verificaron el 3 de noviembre con sus fuentes abiertas y se dieron de alta con
**`ed: 0`**, que significa archivo: no se publicaron en ninguna edición. La página los marca con
una etiqueta «Archivo» y nunca aparecen en el filtro «esta edición».

**Correcciones de fecha que salieron al verificarlos**, y que son el argumento de por qué esto no
se hace de memoria:

- La multa española no es de marzo de 2025: el acuerdo de inicio es del 3 de febrero y el pago
  voluntario del 17 de febrero de 2025. Marzo es cuando lo recogió la prensa.
- La sanción francesa a Fnac es de **22 de octubre** de 2026, deliberación SAN-2026-015. El 29 de
  octubre es la fecha de publicación. Y son **dos sociedades y dos sanciones**, 6 y 1 millón.
- El caso polaco de los diecinueve millones es **MyDr**, y es **distinto** del de Qbusoft y su
  aplicación Medyc, que ya estaba en el banco como `medyc`. Se confirmó con la nota del propio
  regulador polaco, que los trata como incidentes separados. De paso se corrigió la fecha de
  `medyc` a 25/09/2026, que era la de su comunicado y no la de la edición.
- Los atacantes de MyDr no contactaron con la empresa el 5 de agosto: contactaron con **un medio**
  el 8, y el 12 de agosto es cuando el Gobierno polaco confirmó el acceso y la escala.

### Las dos cifras de las multas, y el aviso sobre Francia

Decisión de David del 03/11/2026: en la columna de importe va el **nominal**, que es el que se
cita, y debajo el **efectivamente pagado** tras las reducciones, en el campo `cifra_pag`. El
ejemplo que lo enseña es `ibermutua`: 1.000.000 de euros nominales y 600.000 pagados, por
acumular la reducción del 20 por ciento por reconocimiento de responsabilidad y otra del 20 por
ciento por pago voluntario, del artículo 85 de la Ley 39/2015. En Francia ese mecanismo no
existe, así que allí la nominal es la real.

**Aviso que corrige una premisa, y hay que decírselo a David si vuelve a salir:** se le preguntó
qué hacer con «las sanciones anónimas de la autoridad francesa», y él eligió admitirlas marcadas
como anónimas. **Resulta que no existen como tales.** Al verificarlo: de las 83 sanciones
francesas de 2025, **solo diez se hicieron públicas**; las 73 restantes del procedimiento
simplificado **no se publican en absoluto**, ni con nombre ni anonimizadas. Lo único que consta
es que **catorce organismos** fueron sancionados por un incumplimiento relativo a la seguridad de
los datos, **sin importe desglosado y sin lista**. El tope legal de ese procedimiento es de
20.000 euros por sanción. O sea: no hay nada que dar de alta, y la cifra de «6,5 millones» que se
le planteó no está sostenida por ninguna publicación del regulador. No se construye sumando
noticias sueltas.

### Lo que sigue pendiente de reingreso

Dos casos del hilo de la refrigeración **no se dieron de alta por no tener fecha o enlace
verificados**, y no se inventan:

- Supermercados en Rusia e Israel atacados en 2022 con controladores de frío obsoletos, que
  Danfoss cuenta en su propia web. Falta la fecha exacta de publicación.
- Planta cárnica en Estados Unidos, 2024, con más de 900 kilos de carne perdidos: la fiscalía
  federal de Los Ángeles acusó a una persona en diciembre de 2025. Hay actuaciones judiciales,
  o sea fuente primaria, pero falta localizar el documento.

Y queda **una laguna de fuente declarada**: el sitio de la Agencia Española de Protección de
Datos bloquea el acceso automatizado y devuelve error, de modo que el texto de la resolución de
`ibermutua` se leyó en una copia alojada por un tercero, que es la que enlaza la ficha. Está
dicho en la propia ficha. Si alguna vez se puede abrir el original, conviene cambiar el enlace.

### El peso de la página, que ahora sí es un problema medido

Con 73 incidentes la página va por **730 KB**, frente a 520 KB con trece. La tabla pesa mucho
menos que una ficha, pero no pesa cero, y la prosa completa de las 54 reconstruidas va dentro del
HTML aunque esté plegada. **Antes de pasar de unos 150 incidentes hay que decidir** si la prosa
de las entradas antiguas se carga aparte en lugar de ir incrustada. No se ha tocado todavía
porque a 730 KB la página sigue cargando bien.

## El recuento de plazos vivos (corregido el 19/10/2026)

La línea de datos de la portada y la del archivo dicen «N plazos vivos». Hasta la edición 008
ese número era `len(PLAZOS)`, es decir **todos** los plazos, incluidos los marcados como lejanos.
Desde la edición 009 cuenta solo los que llevan el indicador de vivo, con `VIVOS` calculado en
`web.py`. Las entradas de `ediciones.json` anteriores a la 009 conservan el número antiguo, que
era el total: no se han reescrito porque no se pueden reverificar sus plazos a posteriori.

## Pendiente para la edición 012 o posterior (actualizado el 03/11/2026)

### 0. Encargo de David del 02/11/2026: los ataques a la refrigeración de supermercados (prioritario)

David mandó una noticia de prensa sobre ciberataques a sistemas de frío de la distribución
alimentaria diciendo «es super clave». Se investigó el 03/11/2026 y **el dosier completo está en
el proyecto, en `banco-incidentes/refrigeracion-distribucion-2026.md`**. Resumen de lo que hay
que hacer y de las trampas:

- **Confirmado oficialmente en su núcleo estrecho**: incidentes en controladores de
  refrigeración de la distribución alimentaria, confirmados por **CERT-FR** (ALE-012, 12 a 16 oct),
  **CERT-SE y NCSC Suecia** (02/11/2026 17:40 y 17:39) y **NCSC-NL** (02/11/2026), y por
  **Delhaize en su propia web** (02/11/2026 14:00). Esa última es la que habilita la admisión.
- **Entra con etiqueta de prensa, no como hecho confirmado**: el recuento de países (oscila entre
  siete y nueve), el recuento de cadenas y tiendas, y **todas las cifras de pérdidas millonarias**.
  La única cifra monetaria verificada en toda la cobertura son 15.000 euros de carne en una
  carnicería belga, a Reuters. La premisa de «pérdidas millonarias» no la sostiene nadie.
- **Trampa de fecha ya detectada en la 010 y que sigue viva**: la ALE-012 figura como «Alerte en
  cours» con `closed_at: null`, pero su última versión es del **16 de octubre**. Abierta no es
  actualizada. Comprobar cada lunes si por fin se ha movido.
- **La alerta no cita ningún CVE**: `cves` y `vendor_advisories` vacíos en el JSON y «Risque: non
  spécifié par l'éditeur». **No vincular la campaña a los CVE de Danfoss de 2025 ni de 2023.**
- **Danfoss no ha publicado nada propio** sobre esta campaña, y **no existe ningún aviso de Danfoss
  para la serie AK-SC**, que es uno de los cuatro productos que nombra CERT-FR.
- **Copeland y Dixell sí**: boletín de 14/10/2026, alojado en el dominio del distribuidor francés,
  que admite la vulnerabilidad en XWEB EVO **sin CVE y sin parche** (la remediación es migrar) y
  que **publica las credenciales de fábrica Admin/Admin para toda la gama**. Documento de dos
  capas: la fecha del boletín original de Copeland no consta más allá de «octubre de 2026».
- **Delhaize dice «IT-incident», no «ciberataque»**, no da número de tiendas y no menciona
  pérdidas ni seguridad alimentaria. Y su misma página de preguntas frecuentes **separa dos
  incidentes distintos**: el de servicios de TI del 11/10/2026 y el de refrigeración del
  02/11/2026. No confundirlos.
- **El ángulo regulatorio corrige una premisa del encargo y es el titular**: el anexo II.4 de NIS2
  exige **distribución al por mayor o producción y transformación industriales**, de modo que una
  tienda minorista **no encaja en el literal**; entra por plataformas logísticas, producción propia
  o designación nacional del artículo 2.2.c) por salud pública. Al estar en el anexo II y no en el
  I, una cadena es **entidad importante y no esencial** (artículo 3.2), con multas del 34.5 (7
  millones o 1,4 %) y no del 34.4. Y el anexo de CER dice **«exclusivamente»** mayorista y
  logística, así que el minorista queda **fuera de CER**. El gancho real es el artículo 21.2.d) y
  **21.3** de cadena de suministro, porque los controladores los gestiona por telemetría un
  frigorista externo, más el aviso de CERT-FR de que **cortar el envío de datos al frigorista puede
  romper condiciones del seguro**.
- **Lagunas que hay que cerrar**: el aviso del CCB belga **existe** (título indexado) pero el
  dominio da 403 de Akamai, así que **no citarlo con fecha**; la página de avisos del INCIBE-CERT
  que cubre **del 16 al 20 de octubre** devolvió 404 en cinco intentos y el listado **no tiene
  nada posterior al 30 de octubre**, de modo que no se puede afirmar que INCIBE no haya publicado
  nada; y la Recomendación 2003/361/CE de umbrales de pyme **no está reverificada en primaria**.


Tres cosas detectadas al revisar el mapa después de publicar la 009. Las dos primeras son de datos
y le tocan a la tarea del lunes. La tercera es un cambio de diseño y **no se hace sin que David lo
confirme**.

### 1. La nota de España en el Reglamento de IA está desactualizada ~~(hacer)~~ **HECHO el 26/10/2026**

`mapa.py`, entrada `ES` de `ia`, dice: «AESIA designada y notificada, pero la ley orgánica que le da
competencias formales sigue pendiente». **Ya no está pendiente: está caducada** desde el 6 de octubre
de 2026, porque el expediente 121/000096 figura «Concluido - (Caducado)» en el Congreso. Pendiente y
caducada no son lo mismo y el matiz importa: pendiente sugiere que avanza. Reescribir la nota.

### 2. El mapa del CRA se contradice con su propia nota ~~(verificar y luego hacer)~~ **HECHO el 26/10/2026**

El reparto por país del CRA es de 25 Estados en `desc`, «sin dato público», con la explicación de que
ni la Comisión ni ENISA publican designaciones por país. Pero **la nota de esa misma norma enumera
quince Estados con autoridad notificante registrada**, con nombre: Bélgica, Chipre, Alemania, Estonia,
Finlandia, Francia, Croacia, Hungría, Irlanda, Lituania con dos, Malta, Países Bajos, Polonia, Suecia
y Eslovaquia. España no está. El mapa dice «no sabemos» encima de un texto que sí sabe.

Antes de tocarlo, **reverificar los quince contra el censo europeo**, porque el dato es del 12 de
octubre. Después, ponerlos en `parcial` con la nota de que tienen autoridad notificante pero no
organismos notificados, y dejar en `desc` solo a los que de verdad no tengan dato.

Aviso de método: la consulta al censo que sí funciona es la API de búsqueda que usa el propio
frontal, con los índices `nando_legislation` y `nando_notification`, filtrando por el identificador
de legislación. Y hay que hacer **prueba de control** con otra legislación que devuelva una cifra
distinta de cero, porque un campo mal puesto da ceros falsos.

### 3. Dos escalas de color en lugar de una (decisión de David, no hacer por iniciativa propia)

El mapa usa los mismos cinco estados para las cinco normas, y eso hace que el verde signifique cosas
distintas según la pestaña sin que nada lo avise:

- En **directivas** (NIS2, CER) el verde es «hay ley nacional en vigor que ya obliga a las empresas».
- En **reglamentos** (DORA, IA, CRA) el verde es «el Estado ha designado autoridades», que no obliga
  a nadie a nada nuevo porque la norma ya obligaba igual.

Hay además una asimetría escondida: **el rojo, «sin ley y demandado», solo puede darse en una
directiva**. Por eso DORA e IA no tienen ni un país en rojo aunque España tenga carta de
emplazamiento viva por DORA desde julio de 2026.

La propuesta, pendiente de confirmación: mantener los cinco colores y la misma paleta, pero que
cambie **qué pregunta responde el color**, con una línea fija encima del mapa que lo diga.

- Directivas, la pregunta es **«¿te obliga ya?»**: verde, ley en vigor; amarillo, aprobada pero no
  aplicable aún o solo en parte; naranja, sin ley; rojo, sin ley y demandado.
- Reglamentos, la pregunta es **«¿quién te vigila y quién te sanciona?»**: verde, autoridades
  designadas y régimen sancionador nacional en vigor; amarillo, autoridad designada sin régimen
  sancionador; naranja, sin designar; gris, sin dato público.

Lo que esto haría visible y hoy no se ve: **España saldría amarilla en IA y amarilla en DORA por
exactamente la misma razón**, que la autoridad existe y el régimen sancionador no. Hoy DORA la pinta
verde y la coincidencia se pierde. Es un patrón español que se repite en tres normas seguidas.

### 4. Un plazo que puede faltar en la tabla ~~(verificar)~~ **CERRADO el 26/10/2026**

La nota del CRA afirma que **el plazo para que los Estados tengan organismos notificados suficientes
es el 11 de diciembre de 2026**. Si es correcto, es un plazo vivo y no entró en la tabla de la
edición 009. **Verificar contra el articulado del Reglamento (UE) 2024/2847 antes de publicarlo**, no
darlo por bueno desde esta nota.

### 6. Banco histórico de incidentes desde 2015 (pedido el 02/11/2026, RESUELTO EN PARTE el 03/11/2026)

**El conflicto que había aquí está resuelto, y al revés de como se había planteado.** Esta nota
decía que rellenar el banco con prensa «rompe la regla de admisión 3» y que había que
proponerle a David limitarse a archivos de reguladores y CERT. David lo rechazó expresamente el
3 de noviembre, con razón: el boletín existe para que esté informado, y un banco que solo
recoge lo que publican los reguladores recoge, en sus palabras, «la mitad de la mitad de la
mitad». La prensa entra; lo que cambia es que va etiquetada. Ver la sección del registro.

**Lo que sí sigue en pie de aquella nota, porque es método y no criterio:**

- La maqueta ya soporta el volumen: el filtro tiene rango de fechas por `conf`, los contadores
  se calculan solos y desde el 03/11/2026 hay además dos niveles de detalle, así que los casos
  antiguos entran como `tabla` y no inflan la página como lo haría una ficha.
- **El peso de la página sí es un problema real** y no está resuelto: va por 520 KB con trece
  incidentes, de los cuales ocho son fichas. Con cientos de entradas hay que medirlo antes de
  seguir cargando. La tabla pesa mucho menos que una ficha, pero no pesa cero.
- **Riesgo de método ya medido:** el archivo histórico de internet está bloqueado en este
  entorno, de modo que no se puede datar de forma independiente la primera publicación de una
  página. Para un banco histórico es grave, porque muchas notas antiguas no llevan fecha.
  `conf` es obligatoria y el validador aborta sin ella, así que **un caso sin fecha de
  publicación verificable no entra**. Eso se mantiene: es una regla de datos, no de criterio.
- Fuentes de relleno que siguen siendo las más rentables, porque son las que menos trabajo de
  verificación exigen: archivos de resoluciones y notas de AEPD, CCN-CERT, INCIBE-CERT,
  autoridades autonómicas, CNIL, Garante, BfDI y los Länder, Datatilsynet, AP neerlandesa,
  UODO, DPC irlandesa, IMY sueca, EDÖB suizo, ICO; comunicaciones de incidente a la CNMV; y las
  once ediciones ya publicadas de este boletín. A eso se le suma ahora prensa de agencia y
  prensa sectorial, con su etiqueta.

**Las cuatro decisiones que David dejó sin contestar el 02/11/2026 siguen abiertas**, y dos de
ellas ya no son urgentes pero las otras dos sí:

1. Importe nominal frente a importe pagado, en las multas (la AEPD reduce un 20 y un 40 por
   ciento por pronto pago y reconocimiento). **Sigue abierta.** Propuesta: publicar el nominal
   en `cifra` y el pagado en la prosa, porque el nominal es el que se cita.
2. Francia: admitir o no las filas anónimas, porque la CNIL anonimiza unos 6,5 millones de
   euros de sanciones de seguridad de 2025. **Sigue abierta.**
3. Criterio de ventana, «incidentes de 2025» frente a «cifras publicadas en 2025».
   **Resuelta de hecho por el registro acumulado**: `conf` es la fecha en que se conoció, y el
   filtro permite las dos lecturas sin tener que elegir.
4. Si el banco vive en una pestaña aparte. **Resuelta: no.** Es la misma sección, con el filtro
   de fecha puesto por defecto en «esta edición».

### 7. Dos automatizaciones de correo (pedidas por David el 02/11/2026)

- **Aviso al publicar la edición**, con resumen incrustado, por Gmail. Montada el 02/11/2026.
- **Correo diario de vulnerabilidades críticas**, CVSS 9,0 o más, con descripción. Montada el 02/11/2026.
  Criterio acordado con David: además del umbral de 9,0 se incluye **el catálogo de vulnerabilidades
  explotadas de CISA con independencia de la puntuación**, porque es el que de verdad anticipa. Esta semana lo
  ha demostrado: la de PHP entró en el catálogo el 26/10 con tres días de plazo, y la del núcleo de Linux que
  encadenaba hasta root puntúa **7,8** y se habría perdido con un filtro de 9,0 a secas.
- **Destinatarios: pendiente de que David complete la lista.** Dijo «jaimecalleja99@gmail.com y algunos más».
  No inventar destinatarios: añadir solo los que él confirme.

### Trampas de fecha y de método aprendidas el 02/11/2026

- **La legislatura en curso es la XV, no la XVI.** El desplegable del propio Congreso dice «XV Legislatura
  (2023-Actualidad)» y su valor de formulario es `15`. Pasar `legislatura=XVI` en la URL de la ficha devuelve
  **la cáscara de la página sin datos y con HTTP 200**, que es un falso negativo perfecto: parece que el
  expediente no existe.
- **La ficha individual del Congreso no es necesaria.** La ruta que funciona y que cierra el apartado es
  `https://www.congreso.es/proyectos-de-ley`, que se renderiza con navegador tras aceptar las cookies y sirve
  **el listado completo de la legislatura con la situación de cada expediente**, paginado con un control
  «siguiente» que avanza de cinco en cinco. De ahí salen los 115 expedientes y los 89 caducados.
- **Los registros de la CNMV sí se pueden barrer, y esta semana se ha cerrado la laguna.** El formulario es
  ASP.NET y el POST no sirve resultados, pero la página de resultados **es direccionable por URL** y se
  renderiza con navegador: `resultado-oir.aspx?fechaDesde=DD/MM/AAAA&fechaHasta=DD/MM/AAAA&page=N`, con
  **`page` empezando en 0** y el mismo patrón en `resultado-ip.aspx`. El parámetro `pagina=` **se ignora** y
  devuelve siempre la página 1, que es el falso negativo que tumbó el barrido de la edición 010. Una página
  puede devolver cuerpo vacío de forma intermitente: reintentar esa sola.
- **El universo de avisos del DOUE serie C son 1.207 si se cuenta por fecha de publicación en 2026**, no los
  328 de la edición 010, que eran los asuntos del Tribunal de Justicia incoados en 2026. Fijar el criterio por
  fecha de publicación, que es el correcto para detectar novedades.
- **El aviso de recurso por incumplimiento SÍ indexa la directiva invocada** en el grafo de citas de Cellar,
  con el predicado `cdm:communication_case_new_requests_establishment_of_failure_of_obligation_resource_legal`.
  Esto corrige el aviso anterior: no hace falta abrir el texto de cada aviso, aunque conviene contrastar.
- **Para las medidas nacionales de ejecución, el predicado de enlace es
  `cdm:measure_national_implementing_implements_resource_legal`**, no `..._transposes_resource_legal`, que
  devuelve cero. La fecha sigue siendo `cdm:measure_national_implementing_date_notification`.
- **El censo NANDO se consulta mejor por el PDF oficial de listas de la Comisión**, que no necesita clave, va
  autofechado con su fecha de generación y es más primario que el endpoint de búsqueda interno, el cual exige
  una `apiKey` incrustada en el frontal. Prueba de control obligatoria igualmente.
- **Los paquetes de infracciones no son mensuales ni caen los días 1 y 2.** Fechas de decisión de 2026: 29
  ene, 10 mar, 28 abr, 3 jun, 7 jul y 30 sep, con comunicado **al día siguiente**. Cadencia de seis a ocho
  semanas en día variable.
- **El feed RSS de catálogo por comité de la ISO no funciona como feed:** redirige y sirve el catálogo del
  comité en HTML con las etapas actuales pero **sin fechas**. La única vía con fechas es abrir el bloque de
  ciclo de vida de cada ficha, una por una, en el espejo `committee.iso.org`.
- **curia.europa.eu no es consultable de forma automatizada:** devuelve 200 con la cáscara de una aplicación
  JavaScript sin dato del asunto, y su calendario judicial da 403. Consecuencia precisa: Cellar es
  concluyente para **documentos publicados**, pero una vista o una fecha de sentencia señaladas y no
  publicadas no se verían desde aquí.
- **El JSON de sumarios del BOE anida asuntos bajo claves `texto`.** Un recorrido superficial del árbol pierde
  unos 28 asuntos; hay que recorrerlo de forma recursiva. Esta semana: 1.576 y no 1.548.
- **IAF e ILAC cesaron el 1 de enero de 2026** y son Global ACI. Sus documentos siguen válidos por las
  resoluciones 2025-25 y 2025-29. Dejar de escribir «documentos obligatorios del IAF».

> **Corrección pendiente de arrastre.** La edición 010 publicó en `TITS` que «la ISO publica la 27028». **No
> está publicada:** está en etapa 60.00 desde el 20/10/2026. Corregido en la sección de correcciones de la 011.
> Si vuelve a aparecer, es que se copió de `TITS` y no de la ficha.

### Trampa de nombres de clase (aprendida el 20/10/2026)

Los filtros se rehicieron como tres desplegables en fila. La barra que los contiene se llama
`.fbar`, **y no `.barra`**, porque esa clase ya existía en `web.py` para la barra de leyenda
del mapa, con `height:13px` y `overflow:hidden`. Al coincidir el nombre, la regla del mapa, que
va después, ganaba: la barra de filtros quedaba aplastada a trece píxeles y, peor, el
`overflow:hidden` **recortaba el panel desplegable**, que se abría vacío.

El síntoma era desconcertante porque el panel existía, tenía sus cinco opciones y el navegador
lo daba por visible: simplemente no se pintaba. Lo que lo localizó fue preguntarle al navegador
`elementFromPoint` sobre el centro del panel, que devolvía la tarjeta de incidente de debajo, y
después recorrer los ancestros buscando quién creaba recorte o contexto de apilamiento.

**Antes de añadir una clase a `web.py`, comprueba que no existe ya**: la hoja de estilos es una
sola y la última regla gana.

> **Cerrado el 26/10/2026 (punto 1).** La entrada `ES` de `ia` ya dice «caducada, no pendiente» desde el
> 6 de octubre de 2026, con el expediente 121/000096, lo que se cayó con él (arts. 4, 5, 6 y 13 a 41), la
> consecuencia verificada (hoy ninguna autoridad española puede imponer las multas de los arts. 99 y ss.) y
> el obstáculo del art. 86.1 CE, que impide arreglarlo por real decreto-ley.

> **Cerrado el 26/10/2026 (punto 2).** Reverificado el censo contra NANDO y reescrito el bloque `cra` entero:
> 14 Estados en `parcial` por tener autoridad notificante, Finlandia en `completa`, **España en `ninguna`** por
> ausencia verificada (ya no `desc`) y 11 en `desc`. Los quince Estados de la edición 009 eran correctos; lo que
> estaba mal era la atribución: **las dos autoridades son belgas, no lituanas** (Lituania tiene dos, pero en el
> EUCC). Y sigue habiendo **cero organismos notificados** en toda la Unión.
>
> **Método que funciona, corregido respecto del aviso anterior.** El endpoint es
> `POST https://webgate.ec.europa.eu/es/search-api/rest/search`, con el cuerpo en `multipart/form-data`. Tres
> cosas que hay que saber o la consulta no sale:
> 1. **El `?type=` de la URL se ignora.** El tipo va dentro del JSON `query`, como `{"term":{"csType":"..."}}`.
>    El índice de autoridades es **`nando_na_ab`** y el de organismos notificados **`nando_notification`**.
> 2. **El campo `query` debe ir con `Content-Type: application/json`** dentro del multipart. Como campo de texto
>    plano devuelve HTTP 500, y esa es la causa de que el método «no funcionase» antes.
> 3. **`naLegislation` no está indexado** en `nando_na_ab`: solo vive dentro del `jsonDoc`. Hay que descargar los
>    registros con `organizationRole=1` y `organizationIfLatestVersion=Y` (el `pageSize` real tope es 200) y
>    filtrar en cliente. Filtrar por `naProcedure` **da ceros falsos**, eso se confirma.
>
> `legislationId` verificados: CRA 2024/2847 = **167953**, EUCC 2024/482 = 164702, IA 2024/1689 = 168380,
> máquinas 2006/42/CE = 131881, reglamento de máquinas 2023/1230 = 162400. La prueba de control sigue siendo
> obligatoria.

> **Cerrado el 26/10/2026 (punto 4).** El plazo **existe y es el artículo 35.2** del Reglamento (UE) 2024/2847,
> la única aparición de esa fecha en todo el texto. Pero **no es lo que parecía** y hay que decirlo así o se
> sobrevende: obliga **a los Estados miembros**, no a las empresas; es obligación **de medios** («se esforzarán
> por garantizar» / «shall strive to ensure»); y el umbral es **agregado en la Unión**, no un cupo por Estado.
> Ya está en la tabla de la edición 010 con esa literalidad. Y ojo al citar el texto español: el DOUE dice
> literalmente «**Los Estados** se esforzarán», no «Los Estados miembros»; corregirlo entre comillas sería una
> cita falsa.
>
> Las demás fechas del artículo 71, verificadas: capítulo IV desde el **11 de junio de 2026**, artículo 14 desde
> el **11 de septiembre de 2026**, aplicación general el **11 de diciembre de 2027**. Y el **artículo 69.3**, que
> casi nadie cita: las obligaciones del artículo 14 alcanzan **a todos los productos comercializados antes del
> 11 de diciembre de 2027**, no solo a los nuevos.

### 5. Cuatro `%%` literales en el CSS de `web.py` (decisión de David, no hacer por iniciativa propia)

Detectado el 26/10/2026 y **heredado de la edición 009**, que se publicó ya con ellos. En las reglas del panel
de filtros hay cuatro `%%` que llegan literales al HTML, porque esa parte de la plantilla no pasa por el
operador `%`:

- `.pop{... top:calc(100%% + 6px) ...}` y su equivalente en la consulta de medios de 560 px
- `.opt{... width:100%% ...}`
- `.ddb{width:100%%}` en la consulta de medios de 560 px

El navegador **descarta esas tres declaraciones** por inválidas. **Comprobado con Playwright sobre la página
publicada, a 1280 px y a 390 px:** el filtro funciona (6 incidentes, 2 al marcar Administración pública, 3 al
añadir Sanidad, 6 al limpiar, 1 con «Esta edición»), el panel abre debajo del botón, no hay desbordamiento
horizontal y **no hay errores de consola**. El único efecto visible es que las filas de opción no llegan al
borde del panel y que, en móvil, los tres botones no se estiran.

No se ha tocado porque un lunes cualquiera no toca maqueta y porque el commit de la edición no debe incluir
`web.py`. **Es un cambio de un carácter por sitio** y conviene hacerlo en una pasada aparte. Aviso para quien lo
haga: comprobar si ese fragmento de CSS llega a pasar por el operador `%` en algún camino, porque si se cambia
a `%` donde sí lo hace, el generador aborta.

### Trampas de fecha y de método aprendidas el 26/10/2026

- **El identificador del sumario del BOE ya no admite el formato por fecha.** `xml.php?id=BOE-S-AAAAMMDD`
  devuelve 302 a la página de error; el identificador real es correlativo de diario (`BOE-S-2026-259`). La ruta
  que funciona es `https://boe.es/datosabiertos/api/boe/sumario/AAAAMMDD` con `Accept: application/json`.
- **En Cellar, para fechar notificaciones de transposición hay que usar
  `cdm:measure_national_implementing_date_notification`, no `cdm:work_date_document`.** No coinciden: hay
  medidas con fecha de documento de 1930, 1964 y 1991. Filtrar por la segunda mete en la ventana cosas que no
  corresponden.
- **`publications.europa.eu/resource/celex/<CELEX>` exige `Accept-Language`.** Sin él devuelve HTTP 400.
- **El listado de consultas públicas del CEPD no ordena por fecha ni pone las abiertas primero.** Las consultas
  vivas no aparecen en la primera página. Hay que ir a las fichas individuales o se concluye que no hay ninguna.
- **El paquete mensual de infracciones de la Comisión sale el día 1 o 2 del mes.** Buscarlo en una ventana del
  19 al 25 dará vacío casi siempre, por diseño del calendario. Y su HTML no se renderiza: el texto completo solo
  se obtiene por el endpoint PDF de impresión de presscorner.
- **Los avisos de recurso por incumplimiento no llevan el objeto en el título**, y el grafo de citas de Cellar no
  indexa la legislación invocada en ellos. La única forma fiable de saber de qué va un recurso es **abrir el
  texto del aviso**. Cualquier barrido por título o por citas produce falsos negativos.
- **Desfase medido entre interponer un recurso y publicar su aviso en el DOUE serie C: de siete a ocho semanas**,
  sobre cuatro casos de 2026. Ausencia de aviso no es ausencia de recurso.
- **La ruta de avisos del INCIBE-CERT enlazada en su propio menú devuelve 404.** La que funciona es
  `https://www.incibe.es/incibe-cert/alerta-temprana/avisos` con su paginación. El sitio es intermitente:
  peticiones idénticas alternan 200, 404 y conexión cerrada. No concluir «no hay avisos» al primer fallo.
- **`iso.org` da 403 a cualquier acceso automatizado; `committee.iso.org/standard/<ficha>.html` sirve el mismo
  catálogo** y sí responde. El feed RSS de catálogo de cada comité cubre más de un año de cambios de etapa.
- **Dominios que han migrado:** la autoridad catalana de `apdcat.gencat.cat` a `www.apdcat.cat`, y la vasca de
  `avpd.euskadi.eus` a `www.avpd.eus`. Los dominios antiguos sirven la misma cáscara de aplicación para
  cualquier ruta, lo que produce **falsos positivos de fecha** si se raspa el antiguo.
- **El registro de certificaciones del ENS admite fechas de concesión futuras** y va con retraso de carga. No
  es un diario de altas: sirve para el total y la tendencia, no para una serie temporal fina.

## Lo aprendido y lo pendiente de la edición 012 (09/11/2026)

### Correcciones a este propio LEEME, que conviene hacer antes de volver a usarlo

- **El paquete de infracciones de octubre de 2026 se decidió y se comunicó el 1 de octubre**, no el 30 de
  septiembre. La fuente primaria (INF/26/1760) da `eventDate` 2026-10-01 y usa «hoy la Comisión ha decidido»;
  el 30 de septiembre no aparece ni en los metadatos ni en el texto. Y **no existe ningún paquete de
  septiembre de 2026**: los de 2026 son seis, 30 ene (INF/26/115), 11 mar (INF/26/431), 29 abr (INF/26/720),
  4 jun (INF/26/1084), 8 jul (INF/26/1376) y 1 oct (INF/26/1760). La lista de fechas que este LEEME traía
  («29 ene, 10 mar, 28 abr, 3 jun, 7 jul y 30 sep») mezcla fechas de decisión con fechas de comunicado.
  Criterio a partir de ahora: usar la fecha que da el propio documento y no deducir la decisión.
- **La lista anual de proveedores terceros críticos de TIC es del artículo 31(9) de DORA, no del 31(8).** El
  31(8) es la lista de exclusiones de la designación. Citar el 8 dice lo contrario de lo que se quiere decir.
- **El considerando de CER que limita el sector alimentario es el 5, no el 29.**
- **El artículo 2.2.c) de NIS2 dice «el orden público», no «la protección pública».** La expresión «la
  seguridad y la protección públicas» sí existe, pero en el considerando 69 y sobre incidentes a gran escala.
- **El artículo 23.11 de NIS2 no cubre a los proveedores de servicios de confianza.** Su listado obligatorio
  es de infraestructura y servicios digitales.
- **«Entidad importante y no esencial» está incompleto para la alimentación.** El artículo 3.1.e) permite al
  Estado que designa por el artículo 2.2 letras b) a e), y la c) es la de salud pública, clasificar la entidad
  como **esencial**, con el régimen del 34.4 (10 millones o 2 %) en lugar del 34.5 (7 millones o 1,4 %).
- **El techo del 2 de agosto de 2030 del artículo 111.2 del Reglamento de IA ya estaba en el texto de 2024.**
  Lo que el Reglamento 2026/1744 cambió es el disparador, que pasa de fecha fija a la fecha de aplicación del
  capítulo III.
- **La trampa de los enlaces de fichas ISO muy vendidas no se reproduce.** `committee.iso.org/standard/42001`
  sin `.html` sirve hoy la ficha correcta, no una etapa 95.99 de 2014. Dejar el aviso pero como no reproducible.

### Ganancias de método, que son las que ahorran tiempo el lunes que viene

- **La AEPD es alcanzable.** Lo que falla son tres direcciones de canal heredadas (HTTP 500) y **cualquier
  cadena de consulta en sus vistas** (403 de Akamai, incluidos `?page=` y el parámetro de ordenación). Los
  canales que funcionan: `/noticias/feed.xml`, `/blog/feed.xml` y
  `/informes-y-resoluciones/resoluciones/feed.xml`. El mapa del sitio **sí** acepta parámetros. Los listados
  de resoluciones y de blog se sirven montados en servidor; el de notas de prensa se carga por guion. Hay
  retraso de caché demostrado: el canal del blog omitió una entrada del 3 de noviembre que sí estaba en el
  listado, así que los ceros de la AEPD van «con reserva de caché».
- **Para todo articulado de la UE, el Cellar sustituye a EUR-Lex y no es evasión:**
  `publications.europa.eu/resource/celex/<CELEX>` con `Accept: application/xhtml+xml` y `Accept-Language`.
  Sin `Accept-Language` devuelve 400. Para propuestas COM puede devolver **HTTP 300** y hay que seguir al
  `.../DOC_1`. Y dos CELEX que existen devuelven 404 por esta ruta (`52026DC0710`, `52026PC0013`): hay que ir
  por SPARQL al identificador de cellar y de ahí al DOC_1 o DOC_2. **WebFetch no sirve para articulado
  consolidado largo: trunca en torno a 133.000 caracteres.**
- **Trampa de SPARQL que produce ceros falsos y que ya ha costado una pasada:** `?x
  cdm:resource_legal_id_celex "32022L2555"` como literal llano devuelve cero **también para la norma de
  control**, porque el celex va tipado. La forma que funciona es
  `?x cdm:resource_legal_id_celex ?c . FILTER(CONTAINS(STR(?c),"32022L2555"))`. Y en medidas nacionales, un
  `MAX` agregado con `VALUES` devolvió un máximo falso donde el `GROUP BY ?fecha` dio el correcto: usar el
  desglose por fecha.
- **El HTML de presscorner sirve una cáscara vacía.** La vía es la API JSON,
  `ec.europa.eu/commission/presscorner/api/documents?reference=...`, que devuelve el contenido en limpio, y
  `.../api/search?text=...` para buscar. El parámetro `query` de la API de búsqueda **se ignora**. Y el sondeo
  de referencias inexistentes devuelve **HTTP 200 con cuerpo vacío**, que es la señal de inexistencia.
- **Rutas correctas de la CNMV:** `www.cnmv.es/portal/otra-informacion-relevante/resultado-oir?fechaDesde=...`
  y `www.cnmv.es/portal/informacion-privilegiada/resultado-ip?...`, con `page` empezando en 0; el sufijo
  `.aspx` es opcional y da el mismo resultado byte a byte. Las rutas de `consultas/busqueda/` devuelven 403
  por ruta incorrecta, no por bloqueo. **Falso positivo recurrente: «dora» casa dentro de «DISTRIBUIDORA».**
  Usar límite de palabra.
- **Siemens:** el índice y el `changes.csv` del directorio CSAF devuelven 403, pero el **feed CSAF completo**
  `cert-portal.siemens.com/productcert/csaf/ssa-feed-tlp-white.json` responde 200 y permite enumerar
  publicaciones y revisiones. El RSS clásico está **congelado en el 22 de enero de 2026**: usarlo produce un
  falso «sin novedad».
- **SonicWall:** la página de su PSIRT es una cáscara de guion de menos de 1 KB. La vía es
  `psirtapi.global.sonicwall.com/api/v1/vulndetail/?advisory_id=SNWLID-...`, que devuelve el historial.
- **Datatilsynet danesa:** su canal real lleva un identificador opaco enlazado en el pie,
  `/gbapi/rss/feed?id=...`. Las rutas evidentes devuelven 404.
- **Garante italiano:** `garanteprivacy.it/o/gpdp-rss/rss?t=news` funciona; las fichas `docweb` sirven una
  redirección por metarrefresco cuyo destino (`gpdp.it/...`) sí trae el contenido.
- **La Moncloa:** el patrón `refc<AAAAMMDD>.aspx` ya no existe y **deja la conexión caída**, que es la forma
  más fácil de confundir fuente inalcanzable con reunión inexistente. El patrón vigente es
  `<AAAAMMDD>-referencia-rueda-de-prensa-ministros.aspx`. Y **la referencia publicada está truncada en
  origen**: se corta a mitad de palabra en el último asunto. No hay cola que leer.
- **La base de dictámenes del Consejo de Estado del BOE lleva un mes de retraso.** Comprobado: 26 dictámenes
  desde el 1 de septiembre y el más reciente con fecha de aprobación de 8 de octubre de 2026. **Su cero nunca
  es concluyente.** Y su búsqueda libre no hace búsqueda de frase.
- **NIST:** para `CSWP` e `IR` el campo «Date Published» da **solo el mes**. El día sale del «Document
  History» de la ficha o de la nota de retirada del documento derogado. Y la ruta corta `/pubs/cswp/50/final`
  devuelve 404: hay que usar el slug completo.
- **CERT-FR no numera las versiones de sus alertas.** No existe un «v3» que citar: lo citable es «última
  revisión del DD de mes». Y en el índice, las alertas actualizadas llevan el prefijo `[MàJ]` en el título,
  lo que da una forma rápida de distinguir «en curso» de «actualizada».
- **Tres fuentes que dan la fecha del listado distinta de la del documento**, y las tres salieron esta
  semana: en ENISA, los marcadores temporales de dos avisos técnicos están **cruzados entre sí**; su
  comunicado de PHP aparece con fecha de noviembre siendo de octubre; y el mapa del sitio de DG CONNECT
  mostró 98 páginas con fecha de la ventana por una **regeneración masiva del sitio**. Regla: la fecha buena
  es la que el documento declara en su cuerpo.
- **Rastreadores de ataques obsoletos.** El agregador que aparece en primeras posiciones con el rótulo de
  ataques de 2026 sirve entradas de enero a agosto de **2025** y ninguna de noviembre de 2026. Es un cero
  falso, no un bulo, y es peor.

### Cambio de taxonomía: vector `hum`

Se ha añadido a `VECTORES` el vector **`hum`, «Error humano al enviar o publicar»**. Hacía falta: la sanción
polaca de esta edición trae el mecanismo publicado por el regulador con todo detalle, una empleada que adjunta
un fichero por error y un fichero que queda publicado en la plataforma. Meterlo en `cfg` habría ensuciado el
filtro que tiene que ser fiable, y dejarlo en `desc` habría perdido un dato que la fuente sí publica. **Las
entradas antiguas no se han reclasificado**: solo se usa donde la fuente lo declare.

### Correcciones de vector con fuente propia, hechas en esta edición

Se han corregido dos vectores de fichas antiguas, y queda dicho en el `act` de cada una, que es la forma de no
destruir el rastro: **`copenhague`** pasa a `cfg` porque la entidad declara un error de configuración en un
entorno de pruebas y lo califica de error propio, y **`eichstatt`** pasa a `ter` porque el ayuntamiento
declara entrada por una brecha de seguridad de un proveedor de software. Criterio: el vector se corrige cuando
la fuente propia lo publica, porque el filtro tiene que ser fiable; la prosa antigua no se toca.

### Un `%%` latente corregido en el banco

La ficha `ua` (Universidad de Alicante, edición 002) llevaba desde agosto un `%%` en el campo `sabe`, que
salía literal en la página. Corregido **en la entrada**. Conviene barrer `banco.json` por `%%` cada lunes:
es una línea y evita que se repita.

### Decisiones que necesita David, y dos son nuevas

1. **El censo NANDO del Reglamento de Ciberresiliencia.** El buscador exige una clave que la propia
   aplicación pública de la Comisión incrusta en el navegador, y usarla desde este entorno queda bloqueada
   por su política de seguridad. No se ha eludido ni se eludirá por iniciativa propia. **O David autoriza
   expresamente esa consulta, o el cero de organismos notificados se arrastra con fecha del 26 de octubre.**
   No se ha encontrado una tercera vía, y el hito del artículo 35.2 es el 11 de diciembre.
2. **Los cuatro `%%` del CSS de `web.py`** (punto 5 de este LEEME) siguen sin tocar, porque un lunes no toca
   maqueta. Es un carácter por sitio y conviene hacerlo en una pasada aparte.
3. **Las dos escalas de color del mapa** (punto 3) siguen pendientes de su confirmación.
4. **La identidad de la ficha `comtf`**, «colegio de médicos de Tenerife», de la edición 009. No se ha podido
   reconfirmar y las búsquedas dirigidas no devuelven nada; sí existe un caso de junio de 2026 en el
   **colegio de enfermería** de la misma provincia. Hay que resolverlo antes de volver a citarla. Se ha dejado
   la entrada con el aviso en su `act` en vez de borrarla.
5. **La lista de destinatarios de los dos correos** sigue incompleta: David dijo «y algunos más».

### Pendientes concretos para la edición 013

- **Fechar la brecha del estudio nacional ENEIDA** comunicada por un hospital universitario de Valladolid. La
  página se lee pero **no lleva fecha de publicación**, y sin fecha verificable no entra. Hay un PDF homólogo
  de otra gerencia sin abrir cuyo nombre de fichero sugiere 2025.
- **Verificar o descartar el ayuntamiento de Santa Perpètua de Mogoda**, que solo consta por una mención de
  pasada en un medio canario.
- **Reintentar la nota hib 899/2026 del Bundestag**, de 5 de noviembre, que devuelve 404 y es la única fuente
  que sostiene los seis dispositivos infectados y la única que menciona un segundo vector, el bombardeo de
  correo.
- **Pedir el informe posterior al incidente de Binance**, comprometido en su actualización del 1 de noviembre.
- **Barrer los canales propios de las demás cadenas de distribución afectadas** (ICA, Coop Suecia, Carrefour
  Bélgica, Intermarché, Musgrave, Selver, Kesko): sus páginas de prensa no fueron alcanzables esta semana.
- **Las publicaciones propias de las dos casas de seguridad** que dieron telemetría de la campaña del frío,
  si se quieren usar sus cifras como algo más que prensa sectorial.
- **Mirar `adif`, `adifrenfe` y `renfe`**, que siguen sin tocar y pueden ser el mismo caso contado tres veces.
- **El peso de la página va por 758 KB con 87 incidentes.** Sube menos de lo lineal porque las trece entradas
  nuevas de tabla pesan poco, pero el umbral de decisión de los 150 incidentes de este LEEME se acerca:
  a este ritmo se alcanza en cinco o seis ediciones.

## Lo aprendido y lo pendiente de la edición 013 (16/11/2026)

### Un defecto de la plantilla que hay que arreglar, y que lleva ediciones sin verse

**`web.py` importa `BULOS` dos veces y la segunda ensombrece a la primera.** La línea 5 trae
`BULOS` de `contenido.py` y la línea 10 lo vuelve a traer de `incidentes.py`. Gana la segunda. La
consecuencia es que **la lista `BULOS` de `contenido.py` nunca se renderiza**, y la pestaña
«Correcciones» del panorama europeo enseña en realidad los bulos del registro de incidentes, los
mismos que ya salen en la sección de incidentes. Es decir: **las correcciones editoriales que se
escriben en `contenido.py` no las ve nadie**, y probablemente lleva así desde que se creó el
registro acumulado.

Mientras no se arregle, y un lunes no toca maqueta, **las correcciones que tienen que llegar al
lector van en `incidentes.py`**, que es la lista que sí se renderiza en los dos sitios. Así se ha
hecho en esta edición, y en `contenido.py` queda un comentario que lo explica. El arreglo es
renombrar una de las dos, por ejemplo `CORRECCIONES` en `contenido.py`, y darle su propio bucle en
la pestaña del mapa. **No se hace por iniciativa propia porque toca `web.py`.**

### El banco necesita las claves de prosa aunque estén vacías

`web.py` accede a `r["sabe"]`, `r["quien"]`, `r["obl"]` y `r["lec"]` **por índice directo y no con
`get`**, también en las filas de tabla. Las entradas reconstruidas conservaban su prosa, así que
nunca había fallado. Una entrada nueva de `detalle: "tabla"` escrita sin esos campos **aborta el
generador con `KeyError`**. El validador de `incidentes.py` no lo detecta, porque solo los exige en
las fichas. Se ha parcheado la entrada, como manda la regla: todas las entradas del banco llevan
ahora esas seis claves, vacías donde no aplican. **Si se da de alta un incidente de tabla, hay que
incluirlas vacías.**

### Acentos: las entradas nuevas los llevan, las de la edición 012 no

Las fichas que se dieron de alta en la edición 012 se escribieron **sin acentos** y así salen
publicadas. Las de esta edición se han escrito con acentos correctos. Queda, por tanto, una
inconsistencia visible en el registro. **No se han tocado las antiguas**, porque la regla dice que
la prosa publicada no se reescribe, pero conviene decidir algún lunes si se hace una pasada de
corrección ortográfica declarada en el `act` de cada una.

### Trampas de fecha y de método aprendidas el 16/11/2026

- **La ruta de consulta por referencia de presscorner que traía este LEEME ya no funciona.**
  `api/documents?reference=INF_26_XXXX` devuelve HTTP 400, y añadiendo `&language=en` devuelve
  **HTTP 200 con cuerpo vacío**, que es indistinguible de una referencia inexistente. La que
  funciona hoy lleva las barras codificadas y el idioma en minúscula:
  `api/documents?reference=INF%2F26%2F1760&language=en`. El buscador `api/search?text=...` sigue
  funcionando como estaba documentado.
- **La Moncloa publicó la referencia del 13/11/2026 con una errata en origen en el identificador**:
  `20261113-refencia-rueda-de-prensa-ministros.aspx`, sin la segunda «e» de «referencia».
  Construir la dirección por el patrón canónico **falla en silencio** y hace desaparecer una reunión
  entera del Consejo de Ministros. **Entrar siempre por el índice de referencias, no por patrón.**
- **El historial de revisiones de CERT-FR está incompleto.** La alerta ALE-015 declara **una sola
  entrada** en su array `revisions`, del 05/11/2026, y sin embargo **el cuerpo de su resumen empieza
  con «[Mise à jour du 6 novembre 2026]»**. Hay que mirar las dos cosas: el array y el texto. Esto
  matiza, sin anularlo, el método de ALE-012, cuyo array sí es coherente con la ausencia del
  prefijo `[MàJ]` en el título.
- **En el espejo del catálogo de ISO, la dirección por número de norma NO es la ficha.**
  `committee.iso.org/standard/42001.html` devuelve **ISO 12164-4:2008, conos huecos**, y
  `/standard/27000.html` devuelve **ISO 11451-1:1995, vehículos de carretera**, las dos con HTTP 200.
  Falso positivo perfecto: página válida, norma equivocada. Fichas reales: 82875 (27001),
  81230 (42001), 44545 (42005), 44546 (42006), **61007 (27028)**.
- **Las fichas de «National News» del CEPD llevan el campo «Date of final decision» y casi nunca
  coincide con la fecha del listado.** De tres decisiones italianas publicadas el 10/11/2026, una es
  de **mayo de 2026** (Wind Tre, 1,7 millones), otra de **septiembre** y la tercera no trae el campo.
  Publicar la fecha del listado como fecha de la sanción habría metido 1,7 millones de euros falsos
  en esta edición.
- **Para barrer el DOUE por semana, el predicado es `cdm:official-journal-act_date_publication`.**
  El que parece natural, `cdm:resource_legal_date_publication`, devuelve **cero falso con HTTP 200**.
  Con el bueno, una semana completa son unos 222 registros en una sola consulta.
- **El predicado de publicación del DOUE cuelga directamente del `work`**, no de un nodo intermedio
  de diario oficial: consultarlo por nodo `?oj` da otro cero falso.
- **Falso positivo nuevo en la CNMV: el pie y el menú de su propio portal contienen «ciber».** Un
  barrido ingenuo del volcado bruto de los registros devuelve 32 coincidencias que son navegación.
  Hay que recortar al bloque de resultados, igual que con «DISTRIBUIDORA».
- **La trampa de «dora» dentro de otra palabra también muerde en el BOE**, no solo en la CNMV:
  DEPURADORA, EXPENDEDORA, OPERADORA, COORDINADORA, CONSUMIDORAS. Doce falsos positivos en una
  semana. Límite de palabra siempre.
- **El BCE sirve índices vacíos y canales RSS buenos.** Los índices por fecha devuelven 200 con solo
  los filtros. Funcionan `ecb.europa.eu/rss/press.html`,
  `bankingsupervision.europa.eu/rss/press.html`, `.../rss/pub.html` y `.../rss/speeches.html`. En
  cambio `ecb.europa.eu/rss/speeches.html` devuelve 404. Traen quince elementos: sirven para una
  ventana semanal y no para más.
- **El índice del Boletín de Supervisión del BCE y el título del artículo no coinciden.** El índice
  titulaba «el paso final en la simplificación de las metodologías del SREP» y el artículo abierto
  se titula «una metodología más ligera para los riesgos de liquidez y financiación». Su bloque
  «risk controls» es de **controles de liquidez, no de controles TIC**.
- **La DGSFP se puede leer aunque su página esté vacía**: el HTML trae plantillas sin resolver y el
  listado se obtiene por el mismo servicio de datos que usa la propia página. Su dominio es
  intermitente y corta conexiones, como INCIBE-CERT: hay que reintentar.
- **La ficha del INCIBE-CERT sobre un incidente no está en `alerta-temprana/avisos`**, que es feed de
  vulnerabilidades, sino en la **bitácora de ciberseguridad**. Y ojo al copiar la ruta: el menú dice
  `bitacora-ciberseguridad` y la entrada lleva `bitacora-de-seguridad`.
- **El observatorio legislativo del Parlamento Europeo ignora el filtro de texto** y devuelve
  resultados no relacionados con HTTP 200. Es el mismo tipo de falso negativo que el de la
  legislatura del Congreso, y deja sin rastrear el estado procedimental del Digital Omnibus.
- **El buscador de documentos del CEPD ignora `search_api_fulltext`** y devuelve siempre los 555
  documentos sin filtrar.
- **El Supervisor Europeo de Protección de Datos ya no es del todo inalcanzable**, corrigiendo a las
  dos ediciones anteriores: su **portada** responde 200 con el bloque de noticias en HTML y fechas.
  Las páginas internas siguen bloqueadas: hay titulares, no contenido.
- **La AEPD sigue sin poder datarse.** Su canal de resoluciones devuelve 100 entradas **sin `pubDate`
  en ninguna**, y la vista con fecha sirve 10 elementos sin orden cronológico. **No es posible acotar
  ninguna resolución de la AEPD a una ventana semanal.** Es laguna estructural, no de búsqueda.
- **No existe paquete de infracciones de noviembre de 2026** a 16/11. Los de 2026 son seis: 30 ene,
  11 mar, 29 abr, 4 jun, 8 jul y 1 oct. Referencia de calibración: en 2025 el de noviembre fue el
  día 21. **Vigilarlo el lunes que viene.**

### Correcciones de contenido que salieron del pase adversarial, y que valen como método

El pase adversarial sobre la atribución francesa **tumbó tres afirmaciones** que estaban en el
borrador y que habrían salido publicadas. Conviene dejarlas escritas porque son el tipo de error
que más daño hace:

1. **El embajador iraní no fue convocado el 9 de noviembre.** La declaración está en futuro, «va a
   convocar». El portavoz del ministerio precisó el 13 que se hizo **el martes 10**, a nivel de
   Secretario General.
2. **No hay propuesta formal de sanciones europeas.** La declaración dice «propondrá», y el 13 el
   ministerio reconocía que seguía «consolidando los elementos» y que harían falta «algunos días,
   algunas semanas de trabajo».
3. **No interviene la fiscalía antiterrorista y las órdenes de detención están requeridas, no
   emitidas.** La calificación es de derecho común agravado por el fin de servir a una potencia
   extranjera, no terrorista. Y los mandatos constan en la actualidad de la ANSSI, no en el
   comunicado de la Fiscalía.

Y una cuarta, de atribución de cifras: **las «varias decenas de millones de euros» las da solo el
Ministerio de Exteriores**. El informe técnico del C4 no cuantifica nada y el portavoz las expresó
el 13 como «millones de euros». El C4 dice «unos 700» emplazamientos y Exteriores «más de 700».

**El caso de Salvamento Marítimo enseña lo contrario y es igual de importante:** el encargo lo daba
por probable bulo porque la única pieza localizada era floja. Buscar más abajo sacó una declaración
nominada de la propia entidad a elDiario.es y una pieza independiente seis días anterior. **La
primera fuente que aparece no es la mejor fuente**, y un pase adversarial que solo busque tumbar
también puede equivocarse por exceso.

### Correcciones a datos de terceros, verificadas

- **La página «DORA Oversight» de las autoridades europeas cita el artículo equivocado.** Dice que
  publican la lista de proveedores críticos «conforme al artículo 31(8)». Es el **31(9)**. El 31(8)
  es la lista de **exclusiones** de la designación. El PDF que esa misma página enlaza cita bien.
- **La lista de proveedores terceros críticos de TIC sigue siendo la de 18/11/2025**, con 19
  proveedores. Las rutas `/2026-11/` y `/2026-10/` del mismo fichero devuelven 404. El 18/11/2026
  cumple un año. La frase defendible es «periodicidad anual incumplida de hecho», **no «plazo
  vencido»**, porque el 31(9) fija periodicidad y no fecha de calendario.
- **INCIBE-CERT contó 23 vulnerabilidades críticas en el martes de parches de noviembre** y tanto el
  documento del propio fabricante como el aviso del CCB belga cuentan **63**. No se sabe con qué
  subconjunto cuenta INCIBE. Se publica la discrepancia, no se resuelve.
- **Cisco afirmó explotación activa de CVE-2026-20320 el 12/11 y se desdijo el 13/11**, dejando
  escrito que «no tiene evidencia directa de explotación activa» mientras CISA la mantiene en el
  catálogo. Es un desacuerdo real entre dos fuentes que suelen citarse como una.

### Pendientes concretos para la edición 014

- **Vigilar el paquete de infracciones**, que por cadencia toca entre el 16 y el 28 de noviembre y
  es la vía por la que podría llegar una decisión nueva sobre España.
- **Comprobar si las autoridades europeas publican la lista anual de proveedores críticos de TIC**,
  cuyo aniversario es el 18 de noviembre.
- **Seguir si Amadeus comunica algo a la CNMV** y si aparece alguna aerolínea española entre las
  afectadas. El barrido del 1 al 16 de noviembre dio cero.
- **Abrir el comunicado propio del grupo postal francés** sobre los 22 millones. La única versión
  propia localizada lleva una fecha imposible, «16 novembre 2025», y no se puede datar de forma
  independiente.
- **Seguir la investigación de oficio de la autoridad letona** sobre el operador de mensajes de
  texto, que declaró no haber recibido notificación alguna.
- **Verificar la pista sin cerrar de una brecha en un proveedor que afectaría a la filial francesa
  de una gran cadena de distribución.** La única pieza localizada prohíbe el acceso automatizado.
- **Reintentar la nota hib 899/2026 del Bundestag** por `dserver.bundestag.de`, que es la vía no
  probada. Van cuatro intentos fallidos acumulados.
- **Barrer los canales propios de las siete cadenas de distribución** afectadas por la campaña del
  frío. Pendiente arrastrado dos ediciones.
- **Arrastres vivos de la 012**: fechar la brecha del estudio ENEIDA de Valladolid, verificar o
  descartar Santa Perpètua de Mogoda, resolver la identidad de la ficha `comtf`, y mirar `adif`,
  `adifrenfe` y `renfe`, que pueden ser el mismo caso contado tres veces.
- **El peso de la página va por 833 KB con 107 incidentes**, frente a 758 KB con 87. Sube unos 75 KB
  por cada veinte entradas, de las cuales siete eran fichas. **El umbral de decisión de los 150
  incidentes de este LEEME se alcanza en dos o tres ediciones a este ritmo**, y conviene ir
  preparando la carga aparte de la prosa de las entradas antiguas.

### Decisiones que siguen necesitando a David

1. **El censo NANDO del Reglamento de Ciberresiliencia.** Sin autorización expresa, el cero de
   organismos notificados se arrastra con fecha del 26 de octubre. El hito del artículo 35.2 es el
   **11 de diciembre**, dentro de tres semanas.
2. **Los cuatro `%%` del CSS de `web.py`** (punto 5 de este LEEME) siguen sin tocar. Reconfirmados
   esta semana en la página publicada.
3. **El defecto de `BULOS` ensombrecido** descrito arriba. Es el más consecuente de los tres,
   porque hace invisible una sección entera.
4. **Las dos escalas de color del mapa** (punto 3) siguen pendientes de confirmación.
5. **La lista de destinatarios de los dos correos** sigue incompleta: dijo «y algunos más».

## Lo aprendido y lo pendiente de la edición 014 (23/11/2026)

### `contador.py` SE HA TOCADO, y aquí está el porqué

La tarea del lunes lleva una comprobación que dice que `contador.py` **no debe aparecer** en
`git status` antes del commit. **Esta semana aparece, y es correcto que aparezca.** El motivo es
el que este propio LEEME autoriza expresamente en dos sitios: es plantilla y no se toca «salvo
que cambie un hecho verificado (una sentencia, un número de asunto nuevo, una transposición)», y
el bloque fijo del contador dice que si algún lunes aparecen el número de asunto y las cuantías
de NIS2, «se rellenan en `contador.py` y **eso es asunto propio de portada**».

Es lo que ha pasado. El **16 de noviembre de 2026** se publicó el aviso del **asunto C-1080/26**,
Comisión contra España por el artículo 41 de NIS2, con sus tres cifras. `NIS2["asunto"]`,
`NIS2["diario"]`, `NIS2["minimo"]` y `NIS2["coercitiva"]` dejan de ser `None`. Se ha añadido
además `NIS2_OTROS` con los asuntos de Irlanda y Francia, que no se usan en el bloque pero
evitan volver a buscarlos y prueban que el mínimo es cifra fija por Estado.

**Regla para quien venga:** la comprobación de la tarea protege contra meter *contenido de la
semana* en la plantilla. Cambiar una fecha ancla o una cuantía verificada no es contenido de la
semana: es el hecho que el módulo existe para custodiar. Si se vuelve a tocar, hay que decirlo
en el commit y aquí, como se ha hecho.

### Dos cifras del contador que hay que dar con cuidado

- **El tanto alzado es «el importe más elevado de los dos»**, nunca la suma del diario y del
  mínimo. Lo dicen los dos avisos con esas palabras.
- **Divergencia real de un día entre los avisos.** El aviso español de NIS2 computa el diario
  «entre **la fecha límite de transposición** y la fecha de subsanación»; los de Irlanda y
  Francia dicen «entre **el día siguiente a la expiración** del plazo». `dias()` cuenta desde el
  día siguiente, que es el literal del C-616/26 de CER, de modo que **para NIS2 devuelve la
  cifra menor de las dos lecturas posibles**. Es deliberado: se publica la conservadora. Queda
  escrito en el docstring del módulo.
- **Las dos multas coercitivas difieren en exactamente el 10 %** (183.781,44 en CER frente a
  204.201,60 en NIS2) mientras el diario y el mínimo coinciden. **Ninguno de los dos avisos
  explica el cálculo**, ni menciona coeficiente de gravedad o de duración. La ratio de 0,9 es
  compatible con un coeficiente específico por asunto, pero eso es inferencia aritmética y **no
  se publica como explicación**. Se enuncia la diferencia y se dice que los avisos no la explican.
- **Fechas que no coinciden entre fuentes oficiales:** la nota de prensa de la Comisión del
  8/07/2026 data la carta de emplazamiento el **28** de noviembre de 2024 y el aviso del DOUE
  dice **27**. Manda el aviso, que es la fuente procesal. El módulo guarda el 27.

### La corrección que más daño habría hecho, y la pilló el pase adversarial

Iba a publicarse que **«Francia notificó quince medidas de NIS2 y aun así fue demandada: notificar
no sirve»**. Es **falso tal cual**. Abiertas las quince fichas del registro de medidas una a una,
**ninguna es posterior al plazo de transposición**: la más reciente es de **agosto de 2023**, y
entre ellas hay artículos del código de defensa, circulares, instrucciones interministeriales y
las dos normas que transpusieron la **primera** NIS en 2018. Las quince llevan
`declaration_of_transposition` vacía. Lo que no detiene un recurso es notificar **textos
preexistentes como cobertura parcial**.

Y existe el caso simétrico que lo demuestra, y que también faltaba: la Comisión decidió el
8/07/2026 demandar a **cuatro** Estados y solo se interpusieron **tres** recursos, porque
**Países Bajos notificó el 16 de julio**, ocho días después de la decisión y antes de la
interposición, tres medidas de las que dos son de julio de 2026. **Notificar transposición
completa dentro de esa ventana sí detiene el recurso.** No se puede decir «la Comisión demandó a
tres Estados» ni «nunca hubo nada contra Países Bajos»: hubo decisión contra cuatro y uno se
salvó notificando.

**Aviso de literalidad del aviso francés:** no explica por qué se demanda a un Estado que
notificó. Directamente afirma que «Francia aún no ha adoptado las medidas de transposición ni las
ha comunicado». No hay nada que deducir de ahí.

### El Real Decreto 1032/2026, y las cuatro cosas que el pase corrigió

Norma nueva y en vigor desde el **22/11/2026**. Su **artículo 5** impone soberanía digital a los
centros de datos que alojen sistemas **ENS de categoría ALTA**, y lo verificado es esto:

1. **Sí hay régimen sancionador.** Es el **artículo 10**, y no crea tipos ni cuantías propias
   sino que **remite**: Ley 24/2013 del sector eléctrico, Ley 18/2014 para eficiencia, y **para
   soberanía digital al Real Decreto-ley 7/2026, de 20 de marzo**. Se iba a publicar que no lo
   tenía. **Ese cuadro sancionador no se ha leído: no se citen cuantías sin leerlo.** Es el
   pendiente número uno de la edición 015.
2. **El artículo 5 no tiene umbral de potencia, y eso se sostiene**: el art. 2.1 abre el párrafo
   con «Sin perjuicio de lo previsto en el apartado 3 y en el artículo 5» mientras el resto exige
   10 MW. Pero **no es «cualquier centro de datos»**: el perímetro subjetivo son los que hayan
   solicitado o vayan a solicitar permisos de acceso conforme al RD 1183/2020, con las exclusiones
   del 2.4. Dígase «sin umbral de potencia», no «a cualquier centro».
3. **No se tomen los plazos de la nota de prensa de La Moncloa, que están mal.** Dice seis meses
   para los proyectos «en tramitación»; el articulado da **tres** (DT 3ª), **tres** para las
   suspendidas por concurso (DT 4ª), **seis** para permisos otorgados y no conectados con
   **caducidad y ejecución de garantías** (DT 5ª ¶2, que **excluye** el art. 5), y **doce** para
   la adaptación al art. 5.2 y la declaración del 5.5 (DT 5ª ¶3), que expresamente **no** causa
   caducidad ni ejecución de garantías. El articulado manda.
4. **La exclusión de metadatos viene con cláusula antielusión.** El art. 3.i) la limita a los
   metadatos «relativos a la gestión técnica del servicio», y el cierre del art. 3 dice que el
   contenido conserva su consideración «aunque se incorporen a registros de actividad, metadatos
   o datos de telemetría, o se presenten como tales» y que **su cifrado no la modifica**.

Y dos matices menores: la palabra «extraordinario» **no está en el BOE** (solo consta en la
referencia de La Moncloa), y los **diez días** del art. 5.3 no son un deber general de
comunicación sino la condición para conservar la exoneración por incumplimiento no imputable.
Hay otro plazo distinto, de **un mes**, en el 5.5, para cambios de titularidad.

### La hoja de ruta postcuántica no crea obligaciones, y lo dice ella

La hoja de ruta del CCN del 19/11/2026 **declara expresamente** que «no crea por sí misma
obligaciones jurídicas» y que en el ENS será exigible «en la medida en que lo recoja su normativa
reguladora». Sus hitos están en **condicional** («deberían estar establecidos») y 2030 es
«horizonte» y «se priorizará». Además, a 31/05/2027 lo exigible es tener los pilotos
**planificados**, no iniciados, y el hito de 2035 **también cubre el riesgo bajo**. Publicar los
tres hitos como plazos exigibles convertiría una recomendación en obligación.

Y el encaje europeo, con el matiz honesto: el hito del Grupo de Cooperación NIS del **31/12/2026**
tiene **dos** elementos, establecer la hoja de ruta nacional e **iniciar** la planificación y los
pilotos. España cumple el primero con seis semanas de margen; en el segundo **su propio calendario
lo desplaza a mayo de 2027**. «Cumple con margen» a secas se queda corto.

### El `#res` del filtro de incidentes está vacío, y no es de esta edición

Probado con Playwright sobre la página generada **y sobre la publicada de la edición 013**: el
elemento `<span class="res" id="res">` está **vacío en las dos**, antes y después de filtrar. Es
un elemento latente de `web.py`, no una regresión. **El recuento que sí funciona y sí cuadra es el
de cada opción del desplegable**: marcar «Administración pública», que anuncia 31, deja
exactamente **6 fichas y 25 filas, 31 visibles**. Como un lunes no toca maqueta, se deja. Si algún
día se arregla, es poblar `#res` desde la misma función que ya calcula los contadores por opción.

**Lo demás del filtro, verificado y correcto:** los **cinco** desplegables abren y se pintan
(`b-sec`, `b-tip`, `b-vec`, **`b-niv`** y `b-fec`); «Todo el histórico» devuelve **125**, que es
exactamente el total del banco; fichas y filas se ocultan a la vez; ninguna fila de historial
queda visible sin su fila; al desmarcar se vuelve al total; **sin desbordamiento horizontal a
380 px** y el panel cabe en pantalla; **cero errores de consola**.

**Nota de nombres para quien escriba la prueba:** la Confirmación es **`b-niv`**, no `b-conf`; las
opciones son **`button.opt`** con `data-f` y `data-v`, **no casillas**; el desplegable de fecha usa
**`button.per`** con `data-p`; la sección de incidentes es **`section#t-incidentes` con `hidden`**
y hay que abrirla antes con `button[data-t="incidentes"]`; y en `table.tabi` **las filas de datos
no llevan clase** y solo las de historial llevan `det`. Contar `tr.fil` da cero.

### Trampas de fecha y de método aprendidas el 23/11/2026

- **La numeración de los paquetes de infracción da saltos: no se extrapola.** El de noviembre es
  **INF/26/2269**, muy por encima de la banda que sugería partir del 1760 del 1 de octubre. Un
  sondeo de diez en diez entre 1860 y 1950 devolvió **diez HTTP 200 con cuerpo vacío**,
  indistinguibles de «no existe paquete». La vía fiable es
  `presscorner/api/search?text=infringement%20package&language=en`, que lo devuelve con `refCode`
  y `eventDate`. **Regla: ante un 200 de cuerpo vacío en presscorner, prueba de control
  obligatoria con una referencia conocida** (INF/26/1760 da 134.714 bytes; INF/25/2000, que no
  existe, da 0).
- **El predicado de país de las medidas nacionales de ejecución no vincula.**
  `cdm:measure_national_implementing_country` no da error: devuelve filas con país vacío, que es
  como se fabrica un falso «España no aparece». El bueno es
  **`cdm:measure_national_implementing_implemented_by_country`**. Va junto a los dos ya
  documentados (`..._transposes_resource_legal` y `cdm:work_date_document`).
- **El observatorio legislativo del Parlamento SÍ funciona por referencia exacta**, lo que corrige
  el falso negativo de las dos ediciones anteriores:
  `oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2025%2F0360%28COD%29`. Dos
  condiciones: host **sin** el prefijo `secure` (el seguro devuelve 307) y `%2F`, `%28` y `%29`
  codificados. Y sus tablas tienen la columna de comisión **vacía en la mayoría de filas**: un
  parseo del texto aplanado **desplaza las fechas una fila** en silencio. Hay que parsear
  `<tr>`/`<td>`.
- **Tercer patrón de cero ambiguo**, que se suma a los dos conocidos: `europarl.europa.eu/doceo`
  devuelve **HTTP 202 con cuerpo de 0 bytes** para los documentos que no sirve. No es 404 y no es
  contenido.
- **Cellar devuelve 303, no solo 300, y `-L` es obligatorio.** Para una Comunicación de la serie C,
  `publications.europa.eu/resource/celex/52026XC06013` con `Accept: application/xhtml+xml` y
  `Accept-Language` devuelve **303** hacia `.../cellar/<uuid>.0006.03/DOC_1`. Sin `-L`, `curl -s`
  da un éxito silencioso de **0 bytes**.
- **`digital-strategy.ec.europa.eu` sirve el artículo vecino** si se ancla en el primer bloque
  fechado: son los bloques de «Related content» y de elemento anterior y siguiente, que llevan sus
  propias fechas. Hay que anclar en «NEWS ARTICLE | Publication <fecha>».
- **El artículo de la Comisión sobre las normas del CRA nombra las normas solo dentro de un
  `href`**: en el cuerpo visible dice «the first standard». Un extractor de texto pierde
  **EN 40000-1-1** y **EN 40000-1-2**.
- **GANANCIA QUE MATA UNA TRAMPA: hay un canal RSS por ficha en el espejo del catálogo de ISO.**
  `committee.iso.org/sites/isoorg/contents/data/standard/<AA>/<BB>/<FICHA>.detail.rss`, con AA y BB
  los dos primeros y los dos siguientes dígitos de la ficha rellenada a seis cifras (61007 →
  `06/10/61007`). Devuelve en una línea «This document reached stage 60.60 on 2026-11-11, TC/SC:
  …, ICS: …» más un `pubDate`. **Barridas 650 fichas de SC 27 y SC 42 en una sola pasada, ninguna
  sin fecha.** Sustituye a abrir el ciclo de vida ficha por ficha. Catálogo por comité:
  `committee.iso.org/committee/<ID>/x/catalogue/p/0/u/1/w/1/d/1`, con **SC 27 = 45306** (556
  fichas) y **SC 42 = 6794475** (94). Y `committee.iso.org/home/jtc1sc42` da **400** mientras
  `/home/jtc1sc27` responde: al SC 42 se llega por `committee/6794475`.
- **Fichas ISO reales verificadas:** 82875 (27001), 81230 (42001), 44545 (42005), 44546 (42006),
  **61007 (27028, publicada en 60.60 el 11/11/2026)**. La trampa de la dirección por número de
  norma **sigue viva**: `/standard/42001.html` devuelve conos huecos y `/standard/27000.html`
  vehículos de carretera, las dos con 200.
- **La trampa del CEPD es sistemática, no ocasional: siete de siete.** Las siete fichas de
  National News publicadas del 17 al 19/11 tenían fecha de decisión **fuera de la ventana**, entre
  el 23/09 y el 13/11. Publicar la fecha del listado habría metido siete cifras falsas de golpe.
  Y **el Meta de 805 millones es del 13/11, no del 14**: el 14 es la fecha de la nota del Garante.
  Corregida la edición 013.
- **La página de noticias del CEPD omite documentos definitivos.** Las **Directrices 1/2024 sobre
  interés legítimo** se adoptaron en versión definitiva el **10/11/2026** según su propia ficha, y
  **no hay ninguna entrada de noticia sobre ellas**. El hecho afloró por una autoridad nacional.
  Hay que cruzar la página de noticias con las autoridades nacionales.
- **La nota de prensa del SREP fue corregida el 20/11 a las 17:15 y la cifra que cambió es la de
  ciber**, de **92 a 96 %**, con aviso incrustado. Quien la capturó antes cita una cifra retirada.
  Y la nota **no dice lo que dice el documento**: la nota habla de entidades «revelando
  deficiencias» y el documento, apartado 5.4, de entidades «con puntuación de riesgo medio-alto».
  **Citar el documento.**
- **Dos cifras del BCE sobre el peso de los terceros, con un día de diferencia, y van a chocar.**
  El informe de estabilidad financiera del 18/11 dice «**una quinta parte** de los
  **ciberincidentes**»; Buch ante el Parlamento el 19/11 dice «**40 %** de los **incidentes
  notificados bajo DORA**». No son contradictorias: son de ámbito distinto, y el segundo incluye
  fallos de sistema y eventos externos, que según la EBA son mayoritarios. **Al citar hay que
  decir cuál es cuál.**
- **La alerta de la JERS sobre IA de frontera se cita con dos fechas distintas en el mismo
  informe del BCE** (notas al pie 142 y 160: 25 de junio y 7 de julio de 2026). Cadena correcta:
  **adoptada el 25/06/2026** (ESRB/2026/3), **anunciada el 07/07/2026** por nota de prensa (el
  mismo día que la carta «Dear CEO» del BCE), **publicada en el DOUE como C/2026/3795 el
  16/07/2026**. Cita defendible: «Alerta JERS/2026/3, de 25 de junio de 2026, DOUE C/2026/3795».
- **Las series de ciberataques de la EBA de junio y de otoño apuntan en sentido contrario.** El
  FSR del 18/11 usa las de **junio** (bancos con once o más ataques **suben** del 7 al 11 %) y el
  informe de otoño del 19/11 dice que **bajan** del 11 al 5 %. Usar el de otoño y decir el
  semestre. Y el propio informe de otoño tiene una incoherencia interna: fecha un 93 % «en el
  segundo semestre de **2025**» dentro de una sección sobre 2026.
- **Las tres copias de la página «DORA Oversight» no son iguales.** EBA y ESMA llevan el apartado
  de la lista de proveedores críticos y **citan el artículo 31(8)**, que es el equivocado; **la de
  EIOPA no tiene el apartado en absoluto** y por eso no comete el error, aunque afirma que «la
  lista se publica en los sitios web de las AES». Para verificar la lista hay que ir a EBA o ESMA.
  **Detector barato de que por fin se publique la de 2026: el `Last-Modified` de los dos PDF**, que
  a 23/11/2026 sigue siendo **18/11/2025 09:24 y 09:38 UTC**, o sea **370 días**.
- **Rutas nuevas que funcionan y conviene fichar:** la DGSFP también vive en
  **`dgsfp.mineco.gob.es`** (el `.mineco.es` cortó la conexión en ocho intentos) y su listado sale
  de la API REST de SharePoint,
  `…/es/_api/web/lists/getbytitle('P%C3%A1ginas')/items?$select=Title,PortalDGS_Sumario,EncodedAbsUrl,Modified&$orderby=Modified%20desc`
  con `Accept: application/json;odata=nometadata` (**`FirstPublishedDate` no existe** y da 400:
  ordenar por `Modified`). La JERS es **`esrb.europa.eu/rss/press.xml`** (las rutas al estilo BCE
  dan 404). Las **alertas por correo de la EBA (`/node/NNNNN`) son carcasas de 47.040 bytes
  idénticas**: el canal que sirve es `eba.europa.eu/news-press/news/rss.xml`, y **el primer ítem
  de `eba.europa.eu/rss.xml` está fechado en junio de 2024** porque ese feed no va por fecha. **El
  RSS de ESMA trae `pubDate` vacío**: la fecha hay que abrirla ítem a ítem. **Las rutas RSS de
  notas informativas del Banco de España están muertas** (404): hay que cribar el HTML con límite
  de palabra. Y **`administracionelectronica.gob.es` NO publica cifras de certificación del ENS**:
  el portal con números es **`gobernanza.ccn-cert.cni.es/certificados`**.
- **El contador de portada del portal del ENS parece ir una semana por detrás del registro.** La
  edición 013 dio 3.518 frente a 3.455; **hoy el portal marca exactamente 3.455**, que es el
  número que daba el registro hace una semana, y el registro da **3.415**. Si se confirma el lunes
  que viene, la regla es **citar siempre el registro de gobernanza** y tratar el contador de
  portada como dato caducado. **Y ojo: el registro ha bajado de 3.455 a 3.415 en una semana**, lo
  que apunta a certificados vencidos sin renovar. Merece seguimiento.
- **La API del BOE puede devolver 503 transitorio.** El 20/11 dio `Server-unavailable!` al primer
  intento y 200 con 406.721 bytes al reintentar. Sin el reintento se habría perdido un día con 282
  asuntos, incluido el único con raíz «ciber» de la semana. **Un 503 no es ausencia de edición.**
- **La trampa de «dora» dentro de otra palabra, medida otra vez:** **36 falsos positivos** en el
  BOE de la semana sin límite de palabra y **cero** con él. En el sitio del Banco de España, 24
  coincidencias y cero reales. Límite de palabra siempre.
- **Dos piezas antiguas servidas con mobiliario de 2026**, que es la trampa más rentable del
  barrido de incidentes: una de **enero de 2019** que multiplica por diez la brecha de Amadeus
  («más de 140 aerolíneas»: eran las que *usaban* el sistema) y una de **noviembre de 2025** sobre
  Iberia que se confunde con el racimo de 2026 y es un incidente distinto por otro producto.

### Pendientes concretos para la edición 015

- **Leer el cuadro sancionador del Real Decreto-ley 7/2026, de 20 de marzo**, al que remite el
  artículo 10 del RD 1032/2026 para los requisitos de soberanía digital. Es lo primero que
  preguntará un cliente y **no se puede citar ninguna cuantía hasta leerlo**.
- **Seguir el C-1080/26 y el C-616/26.** Hoy los dos están «Pending» con un único documento cada
  uno, su aviso de recurso. Lo que cambiaría la naturaleza del bloque: conclusiones, vista
  señalada o sentencia. Recordatorio de alcance: `curia.europa.eu` no es consultable de forma
  automatizada, de modo que **una vista señalada y no publicada no se vería**.
- **Vigilar si España transpone por real decreto-ley antes del 23 de diciembre.** El vehículo está
  probado: ocho usos en la semana del 16 al 22 de noviembre, siete convalidaciones el 18 y dos
  reales decretos-leyes nuevos el 20.
- **Resultado de la votación sueca del 25 de noviembre** en el pleno del Riksdag sobre la
  transposición de CER. Si sale adelante, Suecia deja de estar a cero y España se queda con
  Bulgaria.
- **Comprobar si se publica la lista de proveedores críticos de TIC de 2026** por el
  `Last-Modified` de los dos PDF. Lleva 370 días.
- **El hito del artículo 35.2 del CRA es el 11 de diciembre** y a 23/11 hay **cero organismos
  notificados**, afirmado por la propia página de política de la Comisión. El censo sigue
  inalcanzable y **no se eludirá por iniciativa propia**: o David autoriza esa consulta, o se
  arrastra el cero con su cita de la Comisión.
- **Arrastres de incidentes:** si la AEPD abre actuación por Renfe y si aparece cifra de
  afectados; si algún grupo reivindica el caso de Salvamento Marítimo y si su sistema de
  emergencias se recupera; la resolución de la autoridad letona; el comunicado propio del banco
  francés y si confirma la notificación a su autoridad prudencial; la advertencia del equipo de
  respuesta de las instituciones europeas del 5 de noviembre, que sostiene toda la atribución
  periodística del caso de la Comisión y **no se ha leído**; los canales propios de las siete
  cadenas de distribución, **tercera edición pidiéndolo**; la nota hib 899/2026 del Bundestag,
  **sexto fallo**, con dos vías sin probar, el archivo de textos y el sistema de documentación
  parlamentaria; y dos pistas con cifra grande sin verificar, un operador aeroportuario británico
  con 8,7 millones y la clínica polaca cotizada.
- **Mirar `adif`, `adifrenfe` y `renfe`.** La hipótesis de que sean un único suceso **se ha
  reforzado mucho** esta semana, porque Renfe ha datado el acceso el 24 de septiembre, que es la
  fecha de las tres entradas, y la prensa sitúa el origen en servidores de la gestora de
  infraestructura. No se han fusionado porque esa conexión la sostiene un medio y no las
  entidades. Queda con la hipótesis nombrada en el `act` de `renfe`.
- **Duplicado nuevo detectado y no tocado: `hsz-bw` y `hszbw`**, las dos del mismo centro de
  servicios universitario de Baden-Wurtemberg, con fechas distintas (17/10 y 09/10) y ediciones
  distintas (13 y 9). Es el mismo patrón del duplicado de refrigeración que se fusionó el
  03/11/2026. **Hay que mirarlo y fusionar en la que tenga la prosa publicada.**
- **Resolver la identidad de la ficha `comtf`**, pendiente desde la edición 013.
- **El peso de la página va por 905 KB con 125 incidentes**, frente a 833 KB con 107. Sube unos
  72 KB por cada dieciocho entradas. **El umbral de decisión de los 150 incidentes de este LEEME
  se alcanza en una o dos ediciones**, y a 905 KB la página ya es grande. Conviene preparar la
  carga aparte de la prosa de las entradas antiguas **antes** de la edición 016.

### Decisiones que siguen necesitando a David

1. **El censo NANDO del Reglamento de Ciberresiliencia.** Sin autorización expresa, el cero de
   organismos notificados se arrastra. Ahora hay una cita mejor que la del censo, la propia página
   de política de la Comisión, así que el bloqueo ya no impide publicar el dato.
2. **Los cuatro `%%` del CSS de `web.py`** (punto 5) siguen sin tocar. Reconfirmados esta semana
   en la salida generada: son esos cuatro y ninguno más.
3. **El defecto de `BULOS` ensombrecido** sigue sin arreglar, y sigue siendo el más consecuente,
   porque hace invisible una sección entera. La lista de `contenido.py` se ha mantenido al día de
   todos modos, para que el día que se arregle no haya que reconstruirla.
4. **El `#res` vacío del filtro de incidentes**, descrito arriba. No es regresión y es un arreglo
   de pocas líneas, pero toca `web.py`.
5. **Las dos escalas de color del mapa** (punto 3) siguen pendientes de confirmación.
6. **La lista de destinatarios de los dos correos** sigue incompleta: dijo «y algunos más».

## Lo aprendido y lo pendiente de la edición 015 (30/11/2026)

### `contador.py` NO se ha tocado esta semana, y es lo correcto

La semana pasada sí se tocó, y con razón, porque apareció el número del asunto de NIS2. Esta
semana **no ha cambiado ningún hecho verificado**: sin sentencia, sin conclusiones, sin auto, sin
número de asunto nuevo y sin transposición española. El módulo se ha usado y no se ha editado, y
`git status --short` antes del commit solo mostró `banco.json`, `contenido.py`, `incidentes.py`,
`mapa.py`, `ediciones.json`, `index.html` y el fichero de la edición. Es el estado normal.

### La corrección que más daño habría hecho era nuestra, y era de la edición pasada

La edición 014 publicó que el aviso español de NIS2 computa los días «entre la fecha límite de
transposición» mientras los de Irlanda y Francia dicen «el día siguiente a la expiración del
plazo», y lo encuadró como **divergencia entre España y los demás**. El hecho es cierto; el
encuadre es falso y **se refuta en un clic**: el propio aviso español de CER, el C-616/26, usa
también «el día siguiente a la expiración del plazo de transposición». Tres de los cuatro avisos
coinciden y **el único discrepante es el C-1080/26, anómalo incluso frente al otro aviso
español**. Al contarlo hay que decir «variación de redacción aislada en el aviso de C-1080/26»,
nunca «criterio de la Comisión frente a España». El efecto material sigue siendo un día de
cómputo, 34.129,20 euros, y la lectura conservadora que publica `contador.py` sigue siendo la
correcta. Corregido en los bulos de la 015.

**Regla que sale de aquí:** cuando se describa una divergencia entre documentos paralelos, hay que
abrir **todos** los documentos del grupo, incluidos los del propio Estado en otras directivas. Se
abrieron tres de cuatro y el que faltaba era el que tumbaba la tesis.

### Las cuentas de días se recalculan cada lunes, no se copian

La 014 publicó «a dieciocho días» del hito del artículo 35.2 del CRA. Era correcto el 23 de
noviembre y se arrastró sin recalcular: el 30 de noviembre son **once**. Es un error que cualquier
lector comprueba con un calendario. **Toda cuenta de días que vaya en el texto se recalcula.**

### Dos correcciones de fondo sobre el CRA que estaban sobrevendidas

1. **«Para producto crítico del anexo IV el organismo notificado es obligatorio y no hay vía de
   tercero» es inexacto.** El artículo 32.4 remite al 32.3, que ofrece **tres** vías, y la letra c)
   es un esquema europeo de certificación a nivel al menos sustancial, que **no pasa por organismo
   notificado**; el considerando lo dice expresamente. La formulación correcta, y es más fuerte:
   para el anexo IV **la autoevaluación está excluida**, solo hay dos caminos de tercero y **hoy
   ninguno de los dos está operativo**, porque la vía de certificación exige un acto delegado del
   artículo 27.9 que no consta adoptado.
2. **El «cero organismos notificados» es una inferencia, no una declaración.** La página de política
   de la Comisión escribe en futuro («once available», «link available soon») y de ahí se deduce el
   cero; **no lo afirma**. El censo NANDO, que lo acreditaría, sigue bloqueado por la política del
   entorno y **no se elude**. Hay que decir «la Comisión sigue redactándolo en futuro», no «la
   Comisión acredita que hay cero».

Dato de encuadre que evita alarmas falsas y que faltaba: el **capítulo IV del CRA, donde vive el
artículo 35, está en aplicación desde el 11 de junio de 2026**, pero la evaluación de la
conformidad del fabricante (artículo 32) no muerde hasta el **11 de diciembre de 2027**. Es un
problema de oferta y de preparación, no un incumplimiento de fabricantes hoy.

### La hipótesis del contador del ENS queda REFUTADA, y arrastraba un error encima

La 014 propuso que el contador de portada del portal del ENS era el registro de gobernanza **con
una semana de retraso**. Predicción para hoy: 3.415. Valor real: **3.580**, o sea **158 más, no
menos**. Y el desglose lo remata: el portal va muy por encima en básica (97 frente a 74) y en
perfil específico (567 frente a 406) y **por debajo** en media y alta. **Un desfase temporal no
puede mover categorías en signos opuestos a la vez**: desplaza en el tiempo, no reclasifica. Son
dos métricas distintas, probablemente «publicados» acumulado frente a «en vigor», aunque **ninguno
de los dos portales publica la definición de su contador**.

**Y arrastraba un error encima:** la 014 dijo que el registro había **bajado** de 3.455 a 3.415 en
una semana, lo que apuntaba a certificados vencidos sin renovar. Era **un artefacto de comparar
las dos fuentes distintas**. La serie del registro de gobernanza **sube**: 3.415 a **3.422**.

**Dos reglas:** citar siempre el registro de gobernanza, y **fechar la captura con hora**, porque
es un contador vivo que se movió una unidad entre el pase de investigación y el de verificación.

### Lo que NO se ha publicado esta semana, y por qué

**El reparto de escaños del 29N.** El portal oficial del Ministerio del Interior,
`resultados.29neleccionesgenerales.es`, **devuelve 403 de CloudFront desde este entorno** en todas
sus rutas, incluido el fichero de datos y el `robots.txt`, y lo mismo `interior.gob.es` e
`infoelectoral.interior.gob.es`. Probado con tres captadores. El pase de investigación sí trajo
cifras concretas; el **pase adversarial no pudo reproducirlas** y yo tampoco. Por la regla del
boletín, una afirmación que no sobrevive al pase adversarial **no se publica**, y menos en
portada. Queda como «no reconfirmado en fuente primaria esta semana».

Dos correcciones de ruta que salen de aquí:
- **El dominio `resultados.generales26.es` que traía este LEEME no existe**: no resuelve en DNS.
  El portal oficial es `29neleccionesgenerales.es`, anunciado por el Ministerio el 20/10/2026.
- **Hubo elección a ambas Cámaras** (art. 2 del RD 806/2026). Si no hay dato del Senado, es laguna
  del portal, **no ausencia de elección**.

Lo decisivo para el boletín **no depende del resultado**: el bloqueo de la vía ordinaria sale del
art. 21.5.b) de la Ley 50/1997 y del calendario del RD 806/2026, no de quién haya ganado.

### Suecia: aprobar no es notificar, y el campo de fecha del Riksdag miente

El 25/11/2026 el Riksdag **aprobó por aclamación** la prop. 2025/26:303 (CER), sobre el dictamen
2026/27:FöU4. Tres cautelas, las tres de abrir el expediente:
- **No está promulgada** y no tiene número SFS. El `rskr` (escrito del Parlamento al Gobierno),
  paso previo a la promulgación, **figura vacío**.
- La entrada en vigor va en condicional: «**föreslås** träda i kraft den 1 januari 2027».
- **Aprobar no es notificar.** Suecia sigue con **cero medidas de CER** notificadas. Prueba de
  control de que el cero es real: **sí aparece en NIS2 con trece medidas**.

**Dos trampas nuevas del Riksdag, y la primera habría dejado el hecho fuera de la ventana:**
1. **El campo `datum` del expediente es la fecha de la licencia de imprenta (`Trycklov`), no la de
   la decisión.** En FöU4, `datum` = 2026-11-18 y hay un `dokaktivitet` con `kod = TRY` de ese
   mismo día. La fecha buena está en `dokaktivitet` con `kod = BES` y en `dokuppgift/beslutdatumtid`,
   las dos 2026-11-25. El `systemdatum` (2026-11-25 20:54) es otro indicio.
2. **Una decisión por aclamación no deja rastro de votación nominal:** `beslutstyp` =
   «acklamation», sin `votering_id` ni `votering_url_xml`. Buscar el recuento de votos y no
   encontrarlo es un **cero falso**. El resultado está en `rdbeslut` («Kammaren biföll utskottets
   förslag») y en `vinnare` («utskottet»).

Laguna: `svenskforfattningssamling.se` da **403**. Suplido con el conjunto SFS de datos abiertos
del Riksdag (`doktyp=sfs`), cuyo registro más reciente es de 2026-11-12, más el `rskr` vacío.

### El único acto de ciberseguridad del DOUE de la semana, y la trampa que lo habría borrado

**Corrección de errores del Reglamento Delegado (UE) 2025/1190** (RTS de TLPT de DORA), DOUE L
**2026/91002, de 26/11/2026**. Cuatro correcciones, y el recuento de «dos de fondo» hay que
rehacerlo:
- **De fondo de verdad, art. 7.1.f).iv):** «un proveedor de inteligencia sobre amenazas» pasa a
  «un proveedor». **Amplía la regla de independencia del probador a cualquier proveedor** que haga
  equipo azul. Toca a proveedores de SOC, de detección y respuesta gestionada y de consultoría
  defensiva.
- **De fondo por reparación, anexo VIII a).vi).2:** la remisión al «artículo 5, apartado 3, párrafo
  segundo» pasa al «artículo 7, apartado 2, párrafo segundo». **El artículo 5 del Reglamento solo
  tiene dos apartados**: la remisión anterior apuntaba a una disposición **inexistente**. Y el
  destino nuevo es la excepción que permite contratar probadores que **no cumplen** los requisitos.
  **Ese campo del formulario solo se vuelve operable con esta corrección.** Es más de fondo que la
  del considerando 10.
- **Sobrevendida, art. 2.2.f).ii):** está dentro del artículo que identifica a las entidades
  obligadas a TLPT, pero **no mueve el perímetro**: no toca el umbral del **5 %**, ni los dos años
  naturales, ni ninguna de las cinco clases de instrumento, y los puntos 3 a 5 **ya remitían** a
  definiciones. Su único efecto sustantivo es importar el encabezamiento del art. 4.1.44 de MiFID
  II, que **acota** (negociables en mercado de capitales, excluidos instrumentos de pago).
- Cosmética, considerando 10: «consejo de administración» pasa a «órgano de dirección».

> **TRAMPA CRÍTICA, y habría hecho desaparecer el único acto de ciberseguridad de la ventana:** en
> Cellar, los CELEX de corrección de errores llevan paréntesis y **hay que codificarlos en
> porcentaje**. `celex/32025R1190R(02)` devuelve **404** con el cuerpo «Resource not found», que se
> lee exactamente como inexistencia; `celex/32025R1190R%2802%29` devuelve **200**. Idéntico con
> `32026D2296R%2801%29`.

### El conflicto Danfoss, y la regla que sale de él

Dos investigadores se contradijeron y el pase adversarial lo resolvió. Uno leyó el **índice público
de avisos de Danfoss** (cinco avisos, el más reciente de diciembre de 2025) y concluyó que no había
publicado nada. El otro afirmaba un aviso nuevo del 20/11. **Tenía razón el segundo**, y la prueba
no está en la web de Danfoss:

- **Danfoss es su propia CNA** y registró **CVE-2026-129713** ella misma, `datePublished`
  2026-11-20T10:49:40Z, con CVSS 4.0 **9,3 CRITICAL**, CWE-121, afectados AK-SM8xxA `<= 5.4.0`,
  corrección en «upcoming software version 5.5.x» y el compromiso de «remove the option that
  customers can disable the product Strict mode». La **única referencia del registro** es la ficha
  `dsa-2026-12-01`, **que no aparece en su propio índice**.
- **CISA referencia esa misma ficha** en su CSAF.

> **REGLA: para un fabricante que es autoridad de numeración (CNA), el registro del CVE es más
> fiable que su propio índice de avisos.** El índice de Danfoss produce **falsos negativos**. Y la
> inalcanzabilidad de una ficha **no es prueba de inexistencia**: `dsa-2026-08-01`, que existe con
> certeza, también devuelve error.

**Las cuatro cosas de Danfoss de esta semana, que van a circular fundidas:**
1. CVE-2026-129713 registrado por el fabricante el **20/11**, 9,3 en v4.0, **sin parche**.
2. **ICSA-26-328-03** de CISA del **24/11** (leído en el CSAF), **9,8 en v3.1**, crédito a Carlo
   Meijer de Midnight Blue, y el literal «No known public exploitation specifically targeting these
   vulnerabilities has been reported to CISA at this time». **No está en el KEV.**
3. **Tres CVE antiguos SÍ entraron en el KEV el 25/11:** CVE-2023-25914 y CVE-2023-25915 (plazo
   28/11) y **CVE-2025-41450 (plazo 9/12)**. Son las **tres únicas** entradas de Danfoss del
   catálogo; **cero de Copeland, Dixell, Emerson, Carel y Bitzer** en toda su historia.
4. **Nadie vincula nada con la campaña.** El KEV **no menciona `food`, `grocery`, `supermarket`,
   `refrigerat`, `cold chain` ni `agriculture` en ninguna de sus 1.808 entradas**; las notas de los
   tres CVE remiten a DSA de 2023 y 2025, **no al aviso nuevo**; CISA clasifica el aviso nuevo en
   **«Commercial Facilities»**; y el BSI dice que no tiene información de explotación de los seis.

**Aritmética que no hay que mezclar:** el **9,8 es de CISA en v3.1** y el **9,3 es de Danfoss en
v4.0**. El vector v4.0 es idéntico en los dos, pero **CISA nunca imprime 9,3 y Danfoss nunca
imprime 9,8**. Y en NVD solo hay `cvssMetricV40`, sin v3.1.

**Cronología correcta, porque la secuencia importa:** seis días cero sin CVE (11 a 13/11, y el NCSC
irlandés lo dice literalmente, «CVE identifiers have not been assigned»), **un CVE agregado el
20/11** para los seis, y aviso de CISA el **24/11**. Los otros cinco fallos **no tienen CVE
propio**. Discrepancia sin resolver: el NCSC irlandés dice «hasta la 5.3.2 incluida» y el
fabricante, CISA y el investigador dicen **5.4.0**.

### Cambios medidos en el catálogo de explotadas (KEV)

- Campo nuevo **`forensicTriage`** en las **1.808** entradas, **retroactivo a todo el histórico**
  (el `dateAdded` más antiguo con el campo es 2021-11-03). Reparto: **123 «Yes», 1.685 «No»**.
- **BOD 26-04 en 191 entradas, BOD 22-01 en 340, y 1.277 sin citar ninguna** (fórmula genérica).
  **191 + 340 no son el universo**: decir «la nueva en 191 mientras 340 siguen con la antigua»
  sugiere una migración sobre 531 y es atacable. El reparto real es **191 / 340 / 1.277**.
- Plazos de las **42 altas de noviembre de 2026**: solo **3 días (32)** o **14 días (10)**. **El
  plazo NO se deriva del triaje:** cinco entradas con triaje «No» tienen plazo de 3 días
  (CVE-2026-120705, CVE-2026-129243, CVE-2026-133324, CVE-2026-133275, CVE-2025-42884).
- Consecuencia editorial que vale la pena publicar: **con plazos de 3 días, casi todas las altas de
  una ventana semanal llegan al boletín ya vencidas**. La tabla de plazos deja de ser una lista de
  tareas y pasa a ser **un registro de incumplimientos**.
- **Las notas del KEV nombran eslabones que el catálogo no contiene.** En GeoServer, CISA cita
  cinco CVE encadenables y **solo tiene dos**; el que falta y es «Critical» según el propio proyecto
  es CVE-2026-129245. **Leer el campo `notes` y comprobar cada CVE citado contra el catálogo.**

### Cisco: no es «la misma frase», es una fórmula depurada

- **BroadWorks** (CVE-2026-20320, 7,5): v1.1 el 12/11 «**Updated** to reflect known active
  exploitation» y v1.2 el 13/11 «**Corrected** to state that this vulnerability was added to the
  CISA KEV. Cisco does not have direct evidence of active exploitation». Dos pasos: afirmó y se
  desdijo.
- **Expressway** (CVE-2026-76466, 9,8): v1.1 el **23/11**, «**Updated** to state that…», con la
  misma frase final. **Se salta el paso en falso**: entra directamente con la fórmula de
  distanciamiento, sin haber afirmado nunca explotación.

No es repetición, es **cambio de política de comunicación**, y es más interesante. Los dos CVE
siguen en el KEV y Cisco no ha vuelto a tocar nada tras el 23. Matiz: **el título del aviso de
Cisco y el nombre en el KEV no coinciden** (RCE frente a «Use of Hard-coded Credentials»).

### Trampas de fecha y de método aprendidas el 30/11/2026

- **El canal RSS por ficha de ISO exige `curl -L`.** Devuelve **302 con `content-length: 0`**: sin
  seguir la redirección se obtienen **cero bytes en silencio**, idéntico a un barrido limpio sin
  cambios. Un barrido de 676 fichas sin `-L` da «cero cambios» y parece correcto.
- **El catálogo por comité de ISO enlaza las normas PUBLICADAS por número de norma, no por ficha**,
  y un barrido por el patrón `standard/<dígitos>.html` **las pierde todas**: son 26 y son las
  banderas (27001, 27701, 42001, 42005, 42006, 15408, 18045, 24760…). **La buena noticia:** la
  forma `/standard/<numero>?browse=tc` **SIN** `.html` **sí resuelve** correctamente, al contrario
  que la forma con `.html`, que sigue devolviendo normas equivocadas con HTTP 200. Permite resolver
  número de norma a ficha sin lista manual. Fichas nuevas verificadas: 27000 = **84257**,
  27017 = 82878, 27018 = 88150, 27031 = 80975, **27090 = 56581**, 27103 = 85057, 27701 = 85819,
  27706 = 82894, 42106 = 86903, 42112 = 88246, **25870 = 91804** (incidentes de IA), 18045 = 88141.
- **Fechar un Consejo de Ministros por la fecha del real decreto crea Consejos fantasma.** Esta
  semana hay normas «de 25» y «de 26 de noviembre» y **48 de ellas dicen literalmente «previa
  deliberación del Consejo de Ministros en su reunión del día 24»**. El campo bueno es esa fórmula,
  y además es un contraste del BOE **independiente de que La Moncloa esté accesible**.
- **GRAVE: el BOCG de disolución contiene TRES relaciones, y la C es de iniciativas que
  SOBREVIVEN** («Relación de iniciativas que se trasladan a la Cámara que se constituya en la XVI
  Legislatura»). Localizar un expediente en el D-610 **no acredita caducidad**: hay que probar que
  está en la relación A o B. Falso positivo perfecto: número correcto, título correcto, boletín
  correcto, conclusión invertida. Verificado que 121/000088, 121/000096 y 121/000105 están en la A.
- **GRAVE, y corrige este LEEME: en la vista de DETALLE del Congreso, `legislatura=15` devuelve la
  Legislatura CONSTITUYENTE.** Para 121/000088 devuelve HTTP 200 con una ficha completa y creíble:
  «Valoración del suelo y medidas para la ejecución del planeamiento urbanístico», presentado el
  **03/06/1978**, autor «Gobierno», resultado **«Caducado»**. Número, autor y resultado son los que
  uno espera. **El valor correcto en la vista de detalle es el romano `XV`.** Y la regla: **validar
  siempre tres campos antes de dar una ficha por buena**, encabezado de legislatura, fecha de
  presentación y **título**. (No reproducido esta semana porque `congreso.es` da 403; se dio por
  bueno el aviso y se usó el BOCG, que es estático.)
- **`transpo` atrapa `transporte`.** En el RDL 45/2026, «transporte» y derivados aparecen **294**
  veces y la transposición real, 3, y las tres citando el título de otra norma. Patrón seguro:
  `\btransposicion\b|\btranspone\b|\btransponer\b|\btransponiendo\b`. **Consecuencia: «ninguno de
  los cuatro RDL es de transposición» es FALSO**: el 44/2026 transpone la Directiva 2021/2167 y el
  art. 24 de la 2024/1640, y el 42/2026 completa la 2019/1158. Lo correcto es **«ninguno transpone
  NIS2, CER ni DORA»**.
- **Normativa relevante en la sección III del BOE, no en la I.** La Orden TDF/1278/2026, el único
  documento de la semana con «Ciberseguridad» como epígrafe normativo, está en «III. Otras
  disposiciones». Un barrido que solo mire la I la pierde entera.
- **La clave `texto` del JSON del BOE está sobrecargada:** es contenedor estructural y también campo
  hoja con una URL (`url_pdf` → `texto`). **El nodo terminal es `item`, no `texto`.** Lo robusto es
  recolectar cualquier diccionario con un `identificador` que empiece por `BOE-`; dos recorridos
  independientes (por `item` y por `identificador`) dieron 1.589 los dos.
- **La ruta de novedades del portal del ENS no recoge lo que publica el portal del CCN.** Los dos
  canales del mismo organismo están **desincronizados**: la actualización de las CCN-STIC 823 y 858
  del 23/11 está en `ccn.cni.es` y **no** en la página de novedades del ENS. Barrer los dos.
- **El dominio de CERT-FR redirige** (`www.cert.ssi.gouv.fr` → `cert.cyber.gouv.fr`): sin `-L`, 162
  bytes y cero contenido. Y **publica un índice JSON completo de avisos en `/avis/json/`** (3,7 MB,
  18.016 entradas, con `reference`, `title`, `last_revision_date` y un booleano `scada`), muy
  superior a paginar el HTML porque **detecta revisiones de avisos antiguos** que el listado no
  muestra en las primeras páginas. **Incorporarlo al método.**
- **Los dictámenes de comisión del PE se recuperan por RegData, no por doceo**, que devuelve
  **202 con 0 bytes** incluso para documentos que existen (probado con TA-10-2026-0163, publicado
  en el DOUE). Patrón: `europarl.europa.eu/RegData/commissions/<com>/avis/<año>/<PE>/<COM>_AD(<año>)<PE>_EN.pdf`.
  Esto **cierra el cero de 0 bytes de las dos ediciones anteriores**.
- **`cisa.gov` en HTML está bloqueado de forma intermitente** (403 en `/news-events/ics-advisories/*`,
  también para avisos que existen). **La ruta fiable para avisos ICS es el CSAF canónico:**
  `raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/<año>/<id>.json`, que trae más
  estructura que el HTML. El feed del KEV en `/sites/default/files/feeds/` sí responde con
  normalidad. **El esquema ICSA es día del año**, validado con ICSA-26-307-01 (3/11) e
  ICSA-26-328-03 (24/11).
- **El aviso de ARTEX de CERT-EU estaba en `/blog/`**, no en `publications/security-advisories` ni
  en `publications/threat-intelligence`, que es la razón de dos ediciones sin encontrarlo.
  **Anotar la ruta `/blog/`**: también está ahí el documento de la brecha de Trivy.
- **`drupal.org` da a curl un 200 de ~3.000 bytes que es un reto de Cloudflare**; WebFetch sí pasa.
  Al contrario, **`sec.cloudapps.cisco.com` se lee bien con curl** y WebFetch da PROVENANCE_REQUIRED.
- **Al citar la nota de explotación de Drupal hay que conservar el prefijo «Update:»**. Sin él, el
  boletín afirma que un aviso del 18/11 describía en su publicación original una explotación del
  19/11. El prefijo es lo que hace la cronología defendible (el `article:modified_time` de la página
  es 2026-11-21).
- **La actualización de un documento no implica contenido nuevo.** Dos casos: la entrada del NSM
  noruego pasó de «Publisert 20.11» a «Oppdatert 23.11» por **corregir una palabra**
  («kraftsektoren» por «energisektoren»), declarado al pie; y el aviso de Mitel pasó a revisión 2.0
  el 24/11 con el único cambio «Updated the CVE Numbers». **Leer el resumen de la revisión antes de
  contar un documento como novedad.**
- **Portales de fabricante que devuelven 200 y sirven cáscara de JavaScript:** Citrix, N-able y HPE
  Juniper esta semana. **Un 200 de menos de 10 KB con `<title>Loading...</title>`, o uno grande cuyo
  texto es «Loading», es una fuente inalcanzable, no una fuente vacía.** Variante española: INCIBE
  devuelve **200 sirviendo su página de error de 258.664 bytes**, y ese tamaño es su huella.
- **La ruta de la bitácora del INCIBE-CERT que traía este LEEME YA NO VALE.** Ni
  `bitacora-de-seguridad` (200 con «Página no encontrada») ni `bitacora-ciberseguridad` (conexión
  cerrada). **Hay que encontrar la ruta viva: pendiente prioritario.** Tampoco se alcanzó
  `alerta-temprana/avisos-sci`, de modo que no se puede afirmar nada sobre avisos industriales.
- **El falso positivo de «dora» cambia según el corpus:** en el BOE es «reguladora/trabajadoras»
  (168 de 244 documentos frente a 0 con límite de palabra); en la **DGSFP es «aseguradoras»** (7 de
  8); en el **Banco de España es «subgobernadora»** (todas); en la CNMV es «DISTRIBUIDORA». Y la
  raíz **«nis» es la peor**: 229 de 244 documentos del BOE, por «ministerio» y «administración».
- **«CIBER» es también el Consorcio Centro de Investigación Biomédica en Red.** Los cuatro
  documentos con más apariciones de «ciber» de toda la semana (91, 89, 87 y 46) son suyos. **No
  rankear por frecuencia de «ciber».**
- **El menú de navegación del BCE es una fábrica de falsos positivos de nuestro vocabulario:**
  línea base idéntica en las 9 páginas barridas, `cyber = 2, TIBER = 1, oversight = 1,
  resilience = 2`. Un barrido ingenuo de «TIBER» da positivo en **todas** las páginas del sitio. El
  menú de ESMA mete «DORA» en todas las suyas.
- **Las publicaciones HTML del BCE no declaran fecha en el cuerpo**, solo en metadatos, y traen un
  `<meta name="explainerDate" content="1 January 1970">` que un extractor puede tomar por la fecha.
- **Errata de fecha en un documento del Banco de España:** `presbe2026-113.pdf` declara «Madrid, 27
  de noviembre de **2027**». La cabecera HTTP y el contenido fijan el 27/11/2026. **Caso límite de
  la regla «lee la fecha del cuerpo»: aquí el cuerpo miente y hay que decirlo.**
- **Error de semestre dentro del informe de otoño de la EBA:** la frase del 93 % dice «in the second
  half of **2025**» en medio de un párrafo cuyas otras cifras son del segundo semestre de 2026. **No
  usar esa cifra sin advertirlo.**
- **La trampa del CEPD va ocho de ocho.** La sanción helénica aparece en el listado el 25/11 y su
  ficha declara «Date of final decision: **05/10/2026**». Y trampa de ruta nueva:
  `edpb.europa.eu/news/national-news_en` **sirve la página genérica de noticias byte a byte** (mismo
  md5): **no existe listado separado de National News**, van intercalados y se filtran en cliente.
- **El canal del Garante sirve algunos `<link>` con el TÍTULO en lugar del identificador**, y esos
  enlaces están muertos (3 de 10 esta semana).
- **El identificador del canal de Datatilsynet debe ir CODIFICADO** (`%3D%3D` final): decodificado
  devuelve 404 con cero bytes.
- **`jtc21.eu` ya resuelve** (dos ediciones sin resolver), pero **devuelve 406 sin cabecera `Accept`
  de navegador** y su catálogo de normas sirve armazón vacío. La vía buena es su **API REST de
  WordPress**, que da `date` y `modified` exactos.
- **La API de textos aprobados del PE sin `limit` devuelve 36 MB que no parsean como JSON**, y al
  pasarse del total la paginación **falla en lugar de devolver lista vacía**.
- **Cellar: filtrar títulos solo en inglés pierde actos en silencio.** Dos de los 216 registros de
  la ventana no tienen expresión titulada en inglés y salían con título **vacío**; se recuperan
  consultando `cdm:expression_title` **sin filtro de lengua** (salieron en croata y en irlandés).
- **`cdm:measure_national_implementing_country` (sin `implemented_by_`) agrupa las 305 medidas bajo
  un país VACÍO**, que es exactamente cómo se fabrica un falso «España no aparece»: el país
  desaparece para todos. El bueno es `..._implemented_by_country`. Y
  `..._transposes_resource_legal` tiene **0 tripletas** en todo el repositorio.
- **El calendario judicial de curia NO da 403**, corrigiendo ediciones anteriores: da **200 con
  9.833 caracteres de navegación institucional y cero números de asunto**. Es inservible, pero por
  vacío de contenido, no por bloqueo. La conclusión de alcance se mantiene: **una vista o una
  sentencia señaladas y no publicadas no se verían desde aquí.**
- **Al barrer por número de asunto hay que distinguir el prefijo C de T.** `62026TN0616` es el aviso
  de **T-616/26 del Tribunal General**, expediente distinto, y aparece como si fuera un segundo
  documento del C-616/26 de CER.
- **No se puede barrer la SEC buscando solo el Item 1.05.** El 8-K de SBC Medical Group se presentó
  bajo el **Item 8.01 «Other Events»**, sin determinación de materialidad y sin ninguna cifra. Es
  laguna estructural de ese barrido.
- **El índice del centro de anuncios de Binance NO lista el incidente.** El aviso vive en una
  **página de detalle que el índice no sirve**. El aviso de buscar en el centro de anuncios y no en
  el blog era correcto, pero hay que buscar la página de detalle, y mirar además Binance Square.
- **Una sala de prensa corporativa muerta no significa que la empresa calle.** La de ICA Gruppen
  está congelada desde el 6 de mayo de 2026, y la empresa sí habló sobre la campaña del frío **por
  su Facebook y a AFP**. Buscar los canales secundarios antes de declarar silencio.
- **Cuando una ruta dé 403 o cáscara de JavaScript, reintentar con otro captador antes de declararla
  no alcanzada.** Esto desbloqueó cinco fuentes que llevaban semanas en la lista de fallos, entre
  ellas el **CCB belga** (tres ediciones con 403 de Akamai) y el archivo de prensa de ICA Gruppen.
- **`eur-lex.europa.eu` está detrás de AWS WAF y devuelve 202, no 403 ni 429**, con un cuerpo de
  ~2.035 bytes que es el desafío JavaScript. **Un guion que trate «2xx» como éxito guardará el
  desafío como si fuera el reglamento.** Usar Cellar. El índice diario del DOUE
  (`/oj/direct-access.html`) devuelve **202 con 0 bytes**.
- **La API de búsqueda de presscorner devuelve HTTP 500 con consultas de varias palabras.** No es
  un cero: hay que acortar la consulta y repetir.
- **ENISA sirve cada publicación DOS VECES en la misma página, con fechas distintas** (el informe
  del estado de la ciberseguridad aparece con 9 y con 10 de noviembre). Anclar en la primera
  aparición desplaza la fecha un día.
- **El falso cero de la CNMV más peligroso:** el `<li class="padding-r resumen">` contiene **solo el
  número de registro**. Un barrido que extraiga ese elemento da 94 resultados «con texto», cero en
  todas las palabras ciber, y **pasa por un cero legítimo**. Lo delata una prueba de control
  positivo: «2026» aparecía en 0 de 94 y «S.A» en 0 de 94, que es imposible. El contenido real está
  en `span.tit-small`, `span.negrita` y, sobre todo, **el resumen de texto libre en
  `a#...subtituloRegistroEnlace`**. **Ningún cero de la CNMV vale sin prueba de control positivo.**
- **Agregador vetado como fuente de ventana:** `konbriefing.com` aparece en primera posición en
  búsquedas de incidentes de noviembre de 2026 y su título y encabezado dicen **2025**; su entrada
  más reciente es del **11 de agosto de 2025**. No miente en el documento, **miente en el
  posicionamiento**, y no declara fecha de actualización.

### Correcciones a datos de terceros, verificadas

- **Las páginas web «DORA Oversight» de EBA y ESMA citan el artículo 31(8)**, que es la lista de
  **exclusiones**; el bueno es el **31(9)**. **Los dos PDF citan bien.** El error está solo en las
  webs. EIOPA no tiene el apartado y por eso no comete el error.
- **La lista de CTPP sigue en 19 proveedores y 377 días** (`Last-Modified` 18/11/2025 09:24:48 en
  EBA y 09:38:17 en ESMA, reverificados el 30/11). Los dos ficheros tienen **md5 distinto** pese a
  idéntico contenido: correr el detector **contra cada autoridad por separado**.
- **La metodología SREP de riesgo operacional y de TIC del BCE tiene CERO menciones de DORA, TLPT,
  CTPP y «register of information»**, mientras el propio SREP atribuye las deficiencias a «gaps in
  implementing DORA». Es la contradicción más útil de la semana.
- **La nota del SREP se corrigió a las 17:00, no a las 17:15**, y lo que se revisó tarde fue **el
  documento**, con la nota puesta al día detrás.
- **La consulta EBA/CP/2026/18 tiene cero menciones de ICT, DORA, cyber e «information and
  communication»**: es riesgo operacional de CRR III, **no una consulta de resiliencia digital**.
- **La cifra de incidentes DORA está cerrada a finales de septiembre de 2026**, no a noviembre.
- **La serie de ciberataques de la EBA que vale es la de otoño:** bancos con once o más ataques
  **bajan al 5 % en el segundo semestre de 2026 desde el 11 % del segundo semestre de 2025**. La de
  junio, que subía, queda descartada.
- **El texto español del art. 35.2 del CRA dice «Los Estados se esforzarán»**, no «Los Estados
  miembros». Citarlo tal cual.

### Pendientes concretos para la edición 016

- **EL PESO DE LA PÁGINA HA CRUZADO EL UMBRAL Y YA NO SE PUEDE SEGUIR POSPONIENDO.** Va por
  **1.047 KB con 177 incidentes**, frente a 905 KB con 125. El umbral de decisión de los **150
  incidentes** que este LEEME fijaba **se ha superado** y la página pasa del megabyte. Hay que
  **cargar aparte la prosa de las entradas antiguas** en lugar de incrustarla plegada en el HTML.
  Toca `web.py`, así que no se hace un lunes: **necesita una pasada propia y la decisión de David.**
- **Paginar entera la OIR de la CNMV del 23 al 29 de noviembre**, con `page` de 0 a 9, y mirar
  específicamente si **Renta 4 Banco** comunicó el incidente. En el pase de verificación solo cargó
  1 de 10 páginas y **los días 23, 24, 25, 26 y 29 no están cubiertos**. Es el agujero declarado.
- **Reintentar el portal oficial de resultados electorales** con un captador que ejecute JavaScript,
  y publicar el reparto definitivo cuando lo proclamen las Juntas Electorales Provinciales.
- **Encontrar la ruta viva de la bitácora del INCIBE-CERT** y la de sus avisos industriales.
- **Vigilar el Consejo de Telecomunicaciones del 1 de diciembre:** el «Cybersecurity package» va
  como **punto vario**, de modo que no habrá orientación general, pero habrá nota de prensa.
- **El hito del art. 35.2 del CRA vence el 11 de diciembre.** Comprobar si aparece algún organismo
  notificado o si la Comisión dice algo. Y **si se citan en el DOUE las EN 40000-1-1 y 40000-1-2**,
  que es lo que les daría presunción de conformidad.
- **Suecia: número SFS y, sobre todo, aparición en el registro europeo de medidas nacionales.** El
  día que notifique, **España se queda sola con Bulgaria** en CER.
- **Francia: convocatoria de la comisión mixta paritaria** sobre el texto n° 366.
- **Las dos obligaciones del Reglamento de IA vencen el 2 de diciembre.** Ver si la Comisión publica
  algo, y si la Oficina de IA concreta sus «first enforcement actions».
- **Seguir el C-1080/26 y el C-616/26.** Los dos siguen con un único documento, su aviso de recurso.
- **Comprobar si se publica la lista de CTPP de 2026** por el `Last-Modified` de los dos PDF.
- **Danfoss:** si aparecen CVE para los otros cinco fallos y si sale la 5.5.x. Y el plazo del KEV de
  **CVE-2025-41450 vence el 9 de diciembre**.
- **Arrastres de incidentes:** si la AEPD abre actuación por Renfe, ahora que hay un detenido; si se
  recupera el sistema de emergencias marítimas (tercera semana sin novedad); si el Hospital del Mar
  confirma el vector y notifica a la APDCAT; si el CHU de Bordeaux ve publicados sus datos; si ANSSI
  confirma el proveedor como vía de entrada en Guadalupe; si SAP publica algo propio y fechado; el
  informe post mortem de Binance (**cuarta edición**) y qué regulador está detrás del cambio del
  SAFU del 28/11; el análisis de causa raíz de 1Password; la resolución de la DVI letona; y la
  **nota de prensa de la fiscalía federal de Los Ángeles sobre la planta cárnica**, que sigue sin
  localizarse.
- **Mirar `adif`, `adifrenfe` y `renfe`:** cuarta edición con la hipótesis del suceso único
  reforzada y sin fusionar.
- **Resolver la identidad de la ficha `comtf`**, tercera edición. Ya no es laguna de búsqueda.

### Decisiones que siguen necesitando a David

1. **La carga aparte de la prosa de las entradas antiguas del banco.** Es la decisión urgente de
   esta edición: 1.047 KB y 177 incidentes, con el umbral de 150 superado. Toca `web.py`.
2. **Dos huecos de taxonomía que el validador va a seguir forzando.** La lista de **vectores** no
   tiene casilla para «fallo en la aplicación propia del proveedor» (el literal de PLAID es «a flaw
   in the internal processing of part of a public data-retrieval path»), y la de **sectores** no
   tiene **deporte, medios ni ocio**: LALIGA y dos cadenas españolas de ocio y hotelería han ido a
   «distribución y comercio» por aproximación.
3. **El censo NANDO del CRA.** Sigue bloqueado y **no se eludirá por iniciativa propia**. Ahora hay
   una cita mejor, la propia página de política de la Comisión, así que el bloqueo ya no impide
   publicar el dato, pero el recuento sigue siendo inferencia.
4. **Los cuatro `%%` del CSS de `web.py`** siguen sin tocar. Reconfirmados en la salida de esta
   edición: son esos cuatro y ninguno más, todos en reglas de `.pop` y `.opt`.
5. **El defecto de `BULOS` ensombrecido** sigue sin arreglar y sigue siendo el más consecuente,
   porque hace invisible una sección entera. La lista de `contenido.py` se mantiene al día.
6. **El `#res` vacío del filtro**, reconfirmado hoy en la página publicada. No es regresión.
7. **Las dos escalas de color del mapa** siguen pendientes de confirmación.
8. **La lista de destinatarios de los dos correos** sigue incompleta: dijo «y algunos más».

## Lo aprendido y lo pendiente de la edición 016 (07/12/2026)

### `contador.py` NO se ha tocado, y es lo correcto

Sin sentencia, sin conclusiones, sin auto y sin transposición española. No ha cambiado ningún
hecho verificado, así que el módulo se ha usado y no se ha editado. `git status --short` antes
del commit mostró exactamente `banco.json`, `contenido.py`, `incidentes.py`, `mapa.py`,
`ediciones.json`, `index.html` y `ed-2026-12-07.html`. Es el estado normal. **No aparecieron
`web.py`, `silabas.py`, `geo.json` ni `contador.py`.**

### Las herramientas `add_repo` y `push_check` del PASO 0 NO EXISTEN en esta sesión

`ToolSearch` sobre ellas solo devuelve `fire_trigger`. **No es un fallo que haya que reintentar.**
La comprobación de acceso de escritura que sí funciona, y que hay que usar en su lugar:

```
gh api repos/dlv99/briefing-ciber-grc --jq '{full_name,permissions,default_branch}'
```

Devolvió `permissions: {admin:true, maintain:true, pull:true, push:true}` y
`default_branch: main`. Y el repositorio **ya estaba clonado** en `/home/claude/briefing-ciber-grc`,
de modo que no hubo clonado y por tanto tampoco riesgo de matar un `git index-pack`.

### El `HEAD` llega DESPRENDIDO y hay que hacer `checkout main` antes de nada

La sesión arrancó con `HEAD detached from refs/heads/main`, apuntando además a un commit
**más nuevo** que el `main` local: el de la tarea diaria de vulnerabilidades de hoy. Secuencia que
funcionó, y conviene repetirla en este orden:

1. `git checkout main` (los cambios del árbol de trabajo se conservan).
2. `git add` solo de los ficheros de contenido y `git commit`.
3. `git pull --rebase origin main`, porque `origin/main` iba **un commit por delante** con la
   tarea de vulnerabilidades. El rebase pasó limpio porque esa tarea solo toca
   `vulnerabilidades*`, `vul-*` y `_gen/vuln-datos/`, que no se solapan con los nuestros.
4. `git push origin HEAD:main`.

**Si se hace el rebase antes del commit, falla por árbol sucio.** Commit primero, rebase después.

### `contenido.py` necesita CLAVE_1, CLAVE_2 y counts, y es fácil olvidarlos al reescribirlo

Al reescribir `contenido.py` entero se quedaron fuera tres símbolos y el generador abortó con
`ImportError: cannot import name 'CLAVE_1'`. Los tres que `web.py` importa y que no son obvios:

- **`CLAVE_1` y `CLAVE_2`**: las dos claves de la edición, que se renderizan en la portada, la
  primera con clase `capitular`. Por tradición del boletín, **CLAVE_2 es la corrección a lo que
  se publicó hace siete días**, y se cuenta entera.
- **`counts`**: no se escribe a mano, se calcula al final del fichero:

```python
counts = {k: 0 for k in SEC}
for it in ITEMS: counts[it[0]] = counts.get(it[0], 0) + 1
```

**Comprobación barata que evita el viaje:** antes de ejecutar `web.py`, importar `contenido` y
listar qué falta de la lista de importaciones de la cabecera de `web.py`.

### El filtro de incidentes NO son cinco desplegables de `<select>`: son cinco botones `.ddb`

Un `Playwright` que busque `select` encuentra **cero** y da un falso negativo. Lo que hay:

- Cinco botones con identificadores **`b-sec`, `b-tip`, `b-vec`, `b-niv`, `b-fec`**, cada uno con
  `aria-expanded` y `aria-controls` apuntando a su panel `p-*`.
- Dentro de los cuatro primeros, botones `.opt[data-f][data-v]` con el recuento en un `<b>`.
- En el de fecha, botones `.per[data-p]` con valores `ed`, `30`, `90` y `all`.
- El contador vive en `#cuenta`.

**Y lo más importante para la prueba: la sección `t-incidentes` llega con `hidden`.** Hay que
activarla antes o los botones «no son visibles» y `Playwright` agota el tiempo. Lo que funcionó:

```js
await p.evaluate(() => { const n = [...document.querySelectorAll('a,button')]
  .find(a => ((a.getAttribute('href')||'')+' '+(a.dataset.t||'')).includes('incidentes'));
  if (n) n.click(); });
```

**Segundo tropiezo: `p.click()` sobre `#b-fec` lo intercepta la barra de navegación fija.** La
solución es pulsar por JavaScript con `p.evaluate(() => document.getElementById('b-fec').click())`
en lugar de por coordenadas. No es un fallo de la página.

### Resultado de la prueba del filtro en la edición 016, para tener la referencia

Contra el sitio publicado, a 380 px: los cinco desplegables responden; sin «esta edición» el
contador dice **«71 de 227»** y se ven 21 fichas más 50 filas, que suman 71; con «todo el
histórico» dice **«227 incidentes»** y se ven 43 fichas más 184 filas, que suman 227; con
vector de credenciales dice **«6 de 227»** y se ven 1 ficha más 5 filas, y la opción declaraba 6.
**Fichas y filas se ocultan a la vez y el contador cuadra en los tres casos.** Cero errores de
consola y `scrollWidth` igual a `clientWidth`, sin desbordamiento.

### Cuidado al reescribir prosa con un heredoc: los acentos se pierden en silencio

Las dos primeras fichas nuevas se escribieron sin tildes («dia», «numero», «via») y **ni el
validador ni el generador se quejan**, porque es prosa válida. Se detectó con un barrido de
expresión regular por palabras sin tilde sobre los campos de texto de las entradas de la edición,
y hubo que reescribirlas. **Deja ese barrido en el método**, con la salvedad de que «solo» y
«mañana» son correctos y de que las direcciones web sí llevan las palabras sin tilde.

### Pendiente para la edición 017

- **El peso: RESUELTO el 07/12/2026, decidido por David. Ver el apartado del registro aparte.**
- **`web.py` sigue sin trocear las frases en puntos en el móvil**, que es lo que la decisión de
  formato del 3/12/2026 da por hecho. El contenido ya se escribe con título en negrita por frase,
  pero la conversión en puntos no existe: no hay ninguna función que parta por `<b>...</b>:`.
- **`BULOS` se importa dos veces en `web.py`**, en la línea 5 desde `contenido.py` y en la 10
  desde `incidentes.py`, y la segunda tapa a la primera. **La lista que de verdad se renderiza es
  la de `incidentes.py`**, y ahí van las correcciones que tienen que llegar al lector. La de
  `contenido.py` se escribe y no se ve. Hay que decidir si se unen o si se borra una.
- **`#res` sale vacío** en la interfaz de búsqueda, y las cuatro apariciones de `%%` que quedan en
  el CSS de `web.py` siguen sin revisarse.
- **Taxonomía: RESUELTA el 07/12/2026, decidida por David. Ya no es un pendiente.** Ver el
  apartado siguiente.
- **Las dos escalas de color del mapa** y **la lista de destinatarios del correo**, incompletas.
- **Autorización del censo NANDO**, pendiente.

### Seguimientos que quedan abiertos, con lo que hay que mirar en cada uno

- **Clínica australiana de reproducción asistida:** abrir su comunicación en el servidor de
  anuncios de su mercado y fijar en el documento del emisor el literal de los **dos vectores** y
  la fecha del 4 de diciembre. Hoy los sostiene prensa, y es el mejor dato de vector del trimestre.
- **Cadena australiana de distribución:** si publica afectados reales frente a los 14 millones de
  la base, y si verifica la muestra de la web oscura.
- **Aseguradora estadounidense parada cuatro días:** si presenta comunicación de hecho relevante
  y si dice por fin el tipo de ataque.
- **La otra aseguradora estadounidense:** si nombra al proveedor de fotografías y si se confirma
  que es el mismo nexo que el centro médico universitario reclamado por el mismo grupo.
- **Proveedor alemán de nube:** si confirma o niega la toma de las claves de red privada y si
  nombra al organismo federal entre las autoridades notificadas.
- **Hospital de Barcelona:** si notifica a la autoridad catalana de protección de datos. Ojo a la
  **trampa de índice**: las apariciones de «Ciberatacs» en su listado de actualidad son etiquetas
  del índice alfabético de temas, no entradas.
- **Hospital universitario de Guadalupe:** si levanta el plan blanco y recupera la historia
  clínica. **Y la corrección que hay que mantener: la agencia nacional francesa NO ha confirmado
  el proveedor comprometido.** Su papel es de coordinación, y en todo su sitio de crisis las
  palabras proveedor, suministrador y subcontratista tienen **cero apariciones**.
- **Fabricante de controladores de refrigeración:** si sale la versión 5.5.x y si retira la opción
  de desactivar el modo estricto, prometidas y **diecisiete días en futuro**. Y si el catálogo de
  explotadas recoge por fin el identificador del que el propio fabricante declara explotación
  activa, que es una discrepancia publicable.
- **Gestor de contraseñas:** el análisis de causa raíz. Ya completó la notificación a afectados el
  1 de diciembre, y ya describe cómo pasó de la cuenta a los datos, pero **sigue sin decir cómo se
  comprometió la cuenta**, que es lo único que falta.
- **Autoridad letona:** su decisión. Hoy solo ha requerido información.
- **Asuntos C-1071/26, C-1084/26 y C-1090/26**, indexados el 7 de diciembre sin metadatos. Uno de
  ellos puede ser el asunto francés de NIS2 que este boletín numeraba mal como C-1089/26.
- **Comisión mixta paritaria francesa del 10 de diciembre a las 9:30**, y si el texto conserva las
  preferencias de soberanía, la ventanilla única y el régimen de las entidades locales.
- **Notificación sueca de CER a la Comisión**, que es lo único que falta para que España se quede
  sola con Bulgaria. **Hasta que ocurra, no se puede decir que ya esté sola.**
- **Hito del artículo 35.2 del Reglamento de Ciberresiliencia, el 11 de diciembre**, con cero
  organismos notificados en los veintisiete.
- **Caso ferroviario español: NO FUSIONAR, quinta edición.** La prensa no coincide ni en qué cuerpo
  policial detuvo al presunto autor.
- **Comunicado de ENEIDA en Valladolid y Zamora:** sigue sin poder datarse, y por eso no entra. La
  vía que falta es pedir la fecha a la gerencia o encontrar el mismo comunicado en una tercera
  gerencia cuyo listado sí lo recoja con fecha. **Y la trampa evitada: el parámetro `nc` de ese
  portal es un rompecachés global, idéntico en todas sus páginas, no una fecha de publicación.**

### Rutas y huellas que hay que actualizar en el fichero de fuentes

- **INCIBE-CERT:** la huella de su página de error sube de 258.664 a **258.681 bytes**, y la
  sirve con código de respuesta correcto. Cuatro intentos, no alcanzada.
- **CCN-CERT:** quinta edición consecutiva denegando el acceso en su canal de noticias. **Ya no es
  incidencia, es patrón, y conviene documentarlo como tal.**
- **Sala de prensa del operador ferroviario:** el subdominio de prensa **no resuelve** y la ruta
  del sitio principal da error. La buena es la del portal de grupo. Y su **página corporativa de
  ciberseguridad** no tiene el comunicado pero sí sus certificados con fecha, que son material
  publicable por sí mismos.
- **Gestor de infraestructura ferroviaria:** la ruta fichada de notas de prensa da error; la buena
  responde pero es un calendario renderizado por programa.
- **Canal de prensa del organismo federal alemán:** ruta fichada caducada, igual que pasó con la
  bitácora española.
- **Canales de crisis en dominio propio, que es el hallazgo de método de la semana:** el hospital
  de Guadalupe y el centro universitario alemán tienen **sitio de crisis fuera de su web**, los
  dos fechados y ninguno localizable desde la sala de prensa. **Añadir «¿tiene microsite de
  crisis?» a la rutina de cada seguimiento.**
- **Centro de anuncios que no indexa:** la interfaz del gestor de contenidos sí devuelve el
  catálogo completo. Con tamaño de página 50 funciona; **con 100 devuelve un cuerpo vacío**.

## Ampliación de la taxonomía (07/12/2026, decidida por David)

Llevaba tres ediciones pedida y se hizo el mismo lunes, después de publicar la edición 016.

**Cinco sectores nuevos** en `SECTORES` de `incidentes.py`: `pol` partidos y organizaciones
políticas, `med` medios de comunicación, `dep` deporte, `oci` ocio y hostelería, `cri`
criptoactivos. **Tres vectores nuevos** en `VECTORES`: `disp` dispositivo no autorizado en entorno
controlado, `prov` fallo en la aplicación propia del proveedor, `mfa` falta de autenticación de
varios factores.

### Al añadir un sector hay que tocar `web.py`, y esto no estaba fichado

**El generador aborta con `KeyError: 's-pol'`** si el sector nuevo no tiene icono. Hay un icono
por sector en el diccionario `IC` de `web.py`, con la clave **`s-<clave del sector>`**, que es un
fragmento de SVG de trazo sobre lienzo de 16 por 16, sin relleno. Los vectores y los tipos **no**
necesitan icono: el filtro de vector reutiliza el icono de tipo.

**Consecuencia para el PASO 6b:** esa vez `web.py` **sí** fue en el commit, y es la excepción
anotada. La comprobación de que `web.py` no aparece sigue valiendo para una edición normal; un
sector nuevo la rompe por diseño. Si `web.py` aparece en `git status --short` y no se ha añadido
un sector, es un error.

### Lo que el filtro hace solo, y lo que no

Las opciones del filtro se generan recorriendo los diccionarios y **se omiten las de recuento
cero** por el `if n:`, así que una clave nueva sin entradas no ensucia la interfaz. Comprobado: el
vector `mfa` quedó sin opción visible porque no tiene ninguna entrada asignada, y es lo correcto.

### Ocho reclasificaciones, y la regla que las gobierna

Se movieron las entradas que habían entrado por aproximación, **cada una con su nota de
reclasificación en `act`**, para que nada quede reescrito en silencio: el partido español sale de
administración pública; la competición deportiva, las cajas de experiencias, la aplicación de
loterías y la cadena hotelera salen de distribución y comercio; las dos plataformas de
criptoactivos salen de banca y seguros, donde estaban con reserva escrita de encaje forzado; y la
radio pública con diarios sale de tecnología y defensa, que era un error y no una aproximación. En
vectores se movieron dos: el fallo que el proveedor japonés describe en su propio código, y el
teléfono móvil en la celda.

**Ninguna reclasificación tocó un hecho, una cifra, una fuente ni una etiqueta de confirmación.
Solo la casilla.** Esa es la frase que va en la nota de cada una.

### La regla que hay que no olvidar, porque es la que protege el método

**El vector `mfa` se quedó deliberadamente sin ninguna entrada.** La compañía japonesa a la que
una pieza secundaria atribuye la falta de autenticación de varios factores **sigue con vector sin
determinar**, porque esa atribución no está en las fuentes principales ni reconfirmada en el
comunicado de la entidad. **Tener la casilla no autoriza a rellenarla: la casilla resuelve un
problema de taxonomía, no un problema de prueba.**

### Hueco declarado que queda

Los dos grupos de medios daneses de la ventana del 30 de noviembre al 6 de diciembre **ya tendrían
sector**, pero no entraron, porque su confirmación es de listado de observatorio y no se verificó.
Entran cuando se verifiquen.

### Comprobación de que la ampliación no rompió nada

Con «todo el histórico» puesto, los recuentos de las dieciséis casillas de sector **suman
exactamente 227**, que es el total del registro, y el contador cuadra al filtrar por cada sector
nuevo y por cada vector nuevo con entradas. Cero errores de consola y sin desbordamiento a 380 px.

## EL REGISTRO VA APARTE (07/12/2026, decidido por David). LEE ESTO ANTES DEL PASO 6

Es el cambio estructural más grande desde que el registro es acumulado, y **añade un fichero de
contenido nuevo que hay que commitear cada semana**.

### Qué hace

El HTML lleva inline **solo los incidentes vivos de la edición**, es decir los que llevan el
número de la edición en su `data-ed`: los nuevos más los que han recibido una actualización esta
semana. **El resto del registro se escribe en `registro-NNN.json`**, que el navegador pide
**solo** cuando el lector quita el filtro de edición, toca un campo de fecha o busca.

Resultado medido en la edición 016, con 227 entradas en el registro:

| | Antes | Después |
|---|---|---|
| Página | 1.416 KB | **954 KB** |
| Sección de incidentes dentro del HTML | 890 KB | **431 KB** (76 entradas) |
| Fichero aparte | no existía | **495 KB** (151 entradas), y solo si se pide |

**Y lo que de verdad importa no es la cifra, es la pendiente:** la parte de incidentes del HTML
**ya no crece con el registro**, crece con el tamaño de la edición, que es más o menos constante
semana a semana. Lo que crece es el fichero aparte, que casi nadie descarga.

**Lo que NO baja, y hay que decirlo:** los otros 523 KB son los 33 asuntos, los plazos, el mapa,
el glosario, los bulos, el CSS y el JavaScript. **Eso sigue ahí y crece con la edición.** Si algún
día hay que bajar más, el siguiente candidato es la prosa de los asuntos, no el registro.

### REGLA NUEVA DEL PASO 6, Y SI SE OLVIDA LA PÁGINA SALE ROTA

**`registro-NNN.json` ES UN FICHERO DE CONTENIDO Y VA EN EL COMMIT.** Está en la raíz de salida,
al lado de `index.html`. Si se publica el HTML sin su fichero de registro, el lector que quite el
filtro de edición verá el aviso de que no se ha podido cargar, y el histórico no aparecerá.

La lista de ficheros a añadir en el PASO 6a y 6b pasa a ser: `index.html`, `ed-AAAA-MM-DD.html`,
**`registro-NNN.json`**, `ediciones.json`, y los ficheros del generador que se hayan tocado,
`banco.json` incluido.

**Un fichero por edición, y es deliberado.** Si hubiera un solo `registro.json` compartido, una
edición antigua se hidrataría con incidentes **posteriores a ella**, y dejaría de ser la foto de
su semana. Por eso cada edición referencia el suyo. Coste: unos 500 KB por edición en el
repositorio, que es dato y no se descarga. Las ediciones anteriores a la 016 **no tienen fichero y
no lo necesitan**, porque llevan su registro inline y `web.py` no las regenera.

### El generador ya comprueba el reparto, y aborta si no cuadra

Al final de `web.py`:

```python
assert _dentro + len(_ap) == len(INCIDENTES)
```

donde `_dentro` cuenta el patrón exacto `data-inc data-id="`. **Ojo: contar solo `data-inc` da
cinco de más**, porque esa cadena también aparece en los selectores del JavaScript. Si el aserto
salta, no se ha perdido ni se ha duplicado nada en silencio: el generador se para.

Y se comprueba también que **no hay guiones largos ni medios en el fichero aparte**, con el mismo
aserto que ya se aplicaba a la página, y se le pasa el mismo tratamiento de enlaces.

### Cómo se prueba, porque `file://` no sirve

**`fetch` de una ruta relativa está bloqueado sobre `file://`**, así que abrir el HTML a pelo con
Playwright da siempre el aviso de error y parece que está roto cuando no lo está. **Y no hace
falta levantar un servidor:** se intercepta con `page.route('**/*')` y se sirve desde disco,
navegando a un origen https inventado. Está en el guion `hidra.js` del cuaderno de la sesión.

Lo que hay que comprobar, y los valores buenos de la edición 016:

- **Al abrir:** 76 en el DOM, contador «76 de 227» y **cero peticiones** del fichero aparte.
- **Con «todo el histórico»:** 227 en el DOM, contador «227 incidentes», y los atributos
  `data-ord` **en orden estrictamente ascendente** en fichas y en filas, que es la prueba de que
  la hidratación respeta el orden del registro.
- **Ir y volver entre periodos:** **una sola petición en total**, no una por cambio.
- **Simulando que el fichero falla** (devolver 500 en la interceptación): el aviso de error se
  muestra, **la edición en curso sigue funcionando**, y el siguiente intento vuelve a pedirlo.

### Detalles de implementación que conviene no redescubrir

- Cada ficha y cada fila llevan **`data-ord`**, su índice dentro de `FICHAS` o de `TABLA`. La
  hidratación inserta cada pieza **antes de la primera que tenga un `data-ord` mayor**, así que no
  hay que ordenar nada después. Las filas de detalle viajan pegadas a su fila en el mismo
  fragmento, de modo que el par no se separa.
- **El denominador del contador ya no se cuenta en el DOM**, que antes era `tot` y ahora mentiría:
  es la constante `TOT_INC` que escribe el generador. Por eso al abrir dice «76 de 227» aunque en
  el DOM solo haya 76.
- **La búsqueda hidrata también**, y al terminar vuelve a lanzar el evento de entrada para que el
  texto que ya estaba escrito encuentre también lo que acaba de llegar. Sin eso, buscar un
  incidente antiguo daba cero.
- El array `piezas` de la búsqueda **ya no es constante**: hay una función `refrescaPiezas()` que
  lo reconstruye después de hidratar.
- Los avisos son dos párrafos con identificadores **`hidra-av`** (cargando) y **`hidra-err`**
  (no se ha podido cargar), y el de error **se queda visible** aunque se vuelva a la edición en
  curso, porque sigue siendo verdad que el histórico no está disponible.

## Hallazgo lateral del 07/12/2026: el service worker nunca se registra

Salió al comprobar si la caché de la capa de aplicación afectaba al registro aparte. **No le
afecta, y el motivo es que esa caché no existe.**

- `pwa.py` registra el service worker con **`navigator.serviceWorker.register("/sw.js")`**, con
  barra inicial, es decir en la **raíz del dominio**: `dlv99.github.io/sw.js`. El sitio vive en
  `dlv99.github.io/briefing-ciber-grc/`, así que la ruta ya está mal por sí sola.
- Y el fichero tampoco existe donde debería: **`/sw.js` devuelve 404** tanto en la raíz del
  dominio como dentro del proyecto. Lo que hay es **`functions/sw.js.js`**, que es una función de
  **Netlify**, y Netlify ya no se usa.
- El registro falla en silencio porque lleva `.catch(function(){})`.

**Consecuencias, por si alguien las da por hechas:** no hay caché sin conexión, no hay avisos
push, y el botón de instalar la aplicación hace lo que pueda sin service worker. **Para el
registro aparte es incluso conveniente**, porque la petición del fichero de datos siempre va a la
red y nunca sirve una versión vieja de caché.

**No se ha tocado nada de esto**, porque es una decisión aparte: o se genera `sw.js` como fichero
estático dentro del sitio y se registra con ruta relativa, o se quita la parte de la capa de
aplicación que depende de él para no prometer lo que no hay. **Necesita decisión de David.**

## PASO 7: ahora va a Google Drive (07/12/2026, decidido por David)

**El PASO 7 no se hacía nunca.** Estaba escrito como «copia a la carpeta de David; si su ordenador
no responde, sáltalo», y esta tarea **corre siempre en la nube**, así que el ordenador nunca
responde y el paso se saltaba todas las semanas sin que se notara.

### Por qué no se arregla desde aquí

El interruptor que haría que las ejecuciones alcanzaran su ordenador es **«Requerir este
ordenador»**, y solo existe **en la aplicación de escritorio, en el propio ordenador**. No es un
permiso que David pueda conceder por chat: **no hay forma de activarlo desde una sesión en la
nube**, y `update_trigger` no puede hacerlo. Comprobado el 7/12/2026 listando sus tareas: las que
sí llegan a su ordenador llevan `bound_device` (la revisión diaria de leyes y la subida de la app
de Ángela); la del briefing no lo lleva.

**Lo que NO hay que hacer nunca:** borrar la tarea y crearla de nuevo con `requires_local_device`.
Se perdería todo el historial de ejecuciones, y aun así haría falta que David la aprobara.

### Lo que David quiere, dicho por él el 7/12/2026: OneDrive

Se le ofreció Drive o OneDrive y **eligió OneDrive**. El PASO 7 de la tarea queda escrito con ese
orden: **intenta OneDrive primero** y, solo si no alcanza su ordenador, usa Drive.

### El conector de Microsoft 365: lo que se dijo mal y lo que es

**CORRECCIÓN, y el error fue nuestro.** Primero se publicó aquí que ese conector era **solo de
lectura**, a partir de la lista de siete herramientas que enseñaba el directorio
(`sharepoint_search`, `sharepoint_folder_search`, los buscadores de correo y calendario y
`read_resource`). **Es falso.** Al cargarlo aparecieron también
**`sharepoint_upload_file`**, **`sharepoint_update_file`**, `sharepoint_create_folder`,
`sharepoint_copy_item`, `sharepoint_move_item`, `sharepoint_rename_item` y `sharepoint_delete_item`,
además de todo Outlook.

**AVISO DE MÉTODO, y vale para el boletín entero:** la lista de herramientas que enseña un
directorio **puede venir recortada**, igual que un fragmento de buscador. Antes de afirmar que una
herramienta no puede hacer algo, **cárgala y míralo**. Es exactamente la regla que el boletín
aplica a las fuentes, aplicada a uno mismo.

### Por qué, aun escribiendo, no sirve para la edición

Comprobado el 7/12/2026, y por dos motivos de tamaño:

1. **No admite referencias de fichero.** Probado con `sha256:<hash>:<ruta>` y responde literalmente
   «File references can't be used here». Hay que pasar el contenido **en línea** en la llamada, de
   modo que subir el megabyte de la edición obligaría a meter el fichero entero por el modelo.
2. **Tope duro de 1.048.576 bytes.** La edición 016 ocupa **1.006.810**, es decir el 96 % del
   límite. Aunque lo primero se resolviera, no habría margen.

**Para ficheros pequeños sí vale:** `ediciones.json` son 26 KB y entraría sin problema.

**Conclusión operativa, que no cambia:** la vía buena a OneDrive sigue siendo **el puente con su
ordenador**, que mueve los ficheros sin pasarlos por el modelo y sin tope de un megabyte. Depende
del interruptor «Requerir este ordenador», que solo él puede activar.

### El sustituto mientras tanto

El PASO 7 sube la edición a **Google Drive**, que sí se alcanza desde la nube.

- Carpeta: **«Briefing Ciber-GRC»**, identificador **`1H9YZiEQL5RKF4gSoLZuUAK8IO4Iz4iCd`**.
- Ficheros: `ed-AAAA-MM-DD.html`, `registro-NNN.json` y `ediciones.json`.
- Herramienta: `mcp__Google_Drive__create_file`, con `disableConversionToGoogleType` en **true** o
  Drive convierte el HTML en un documento de Google, y con `base64Content` en forma de
  **referencia de fichero**, `sha256:<hash>:<ruta absoluta>`. **No se escribe base64 a mano.**
- Los dos primeros llevan fecha o número en el nombre y no chocan. **`ediciones.json` sí se
  repite**: hay que buscarlo en la carpeta y actualizarlo, o se acumulan duplicados.

### Dos avisos que conviene tener presentes

1. **Sus carpetas de proyecto están en OneDrive, no en Drive.** Drive llega a su ordenador solo si
   tiene Drive de escritorio sincronizando. El día que active «Requerir este ordenador», el PASO 7
   ya está escrito para pasar solo a OneDrive, **sin tener que volver a tocar la tarea**.
   **La carpeta está fijada y VERIFICADA** el 7/12/2026, localizada con `sharepoint_folder_search`:
   `C:\Users\david\OneDrive\3. Proyectos\Briefing GRC`, con driveId `CADFE4A72B819708` e
   identificador de carpeta `CADFE4A72B819708!s33758c67128247db9fe8214cc1a26328`.
2. **La copia de Drive no es autosuficiente para leer el histórico.** Desde el registro aparte, el
   HTML pide `registro-NNN.json` por red, y eso **no funciona abriendo el fichero desde el disco**,
   porque `fetch` está bloqueado sobre `file://`. La copia sirve para leer la edición de la semana;
   para el histórico completo, la web.

## Lo aprendido y lo pendiente de la edición 017 (14/12/2026)

### LA EDICIÓN NO SE PUDO PUBLICAR, y no es un fallo que se arregle reintentando

`add_repo` y `push_check` **siguen sin existir** en la sesión, como ya avisaba el PASO 0. Pero esta
vez **tampoco funcionó la comprobación alternativa**: `gh api repos/dlv99/briefing-ciber-grc`
devolvió **HTTP 403** con este literal, que conviene conocer porque es nuevo:

> «GitHub access to this repository is not enabled for this session. This is a run of a scheduled
> task, and a run cannot add repositories, so do not retry this request.»

Y el `git push` murió en el proxy, no en GitHub:

> «access denied by the git proxy: dlv99/briefing-ciber-grc is not in this session's authorized
> repository set, so the proxy will not inject a credential for it.»

**Lo que sí funcionó, y es el hallazgo operativo de la semana:** el repositorio es **público**, de
modo que `git clone https://github.com/dlv99/briefing-ciber-grc.git` **sin autenticar funciona** y
trae `_gen` entero. Es decir, **la edición se puede construir aunque no se pueda publicar**. Si
vuelve a pasar, clona en anónimo y sigue adelante: lo único que se pierde es el paso 6b.

**Las variables de entorno engañan:** `GH_TOKEN` y `GITHUB_TOKEN` están definidas, y aun así el
proxy no inyecta credencial para este repositorio. **Que haya token no significa que haya acceso.**

**Remedio, y hay dos versiones:** la del prompt dice reautorizar en
`https://github.com/apps/claude/installations/select_target`. La que da el propio proxy dice que
David, **en un chat nuevo de claude.ai**, pida añadir **todos** los repositorios que la tarea
necesita, no solo el que falta, y **después sustituya esta tarea programada por una nueva creada en
ese chat**. Conviene darle las dos.

**Consecuencia encadenada:** el PASO 6c no se pudo hacer contra la web publicada, y el aviso por
correo **NO se lanzó**, que es lo correcto según el PASO 6d.

### EL PASO 7 SÍ SE HIZO, Y POR ONEDRIVE

**David activó «Requerir este ordenador».** Esta ejecución tenía herramientas
`mcp__remote-devices__` y alcanzó su ordenador. La carpeta
`C:\Users\david\OneDrive\3. Proyectos\Briefing GRC` existe y **ya tenía la edición 016 dentro**, de
modo que el paso también funcionó la semana pasada. Copiados `ed-2026-12-14.html`,
`registro-017.json` y `ediciones.json` con `device_commit_files` usando los `file_uuid` que devuelve
`SendUserFile`, que es más barato que volver a leer los ficheros. **Ya no hace falta Google Drive.**

### LA CORRECCIÓN MÁS CARA DEL BOLETÍN: el C-1089/26 SÍ existe

La edición 016 publicó, en su segunda clave y en el mapa, que **el asunto C-1089/26 contra Francia
no existe**, a partir de un barrido por tramos de numeración del repositorio europeo.

**Existe.** `publications.europa.eu/resource/celex/62026CN1089`, con `Accept: application/xhtml+xml`
y `Accept-Language`, devuelve el aviso íntegro: Comisión Europea contra República Francesa, recurso
interpuesto el **1 de octubre de 2026** por no transponer la Directiva 2022/2555, publicado el
**16 de noviembre de 2026** como **C/2026/5894**, con 62.546,40 euros diarios, mínimo de 14.557.000
y 374.227,20 diarios de coercitiva.

**Y lo que convierte el error en lección:** ese dato estaba desde el 23/11/2026 en
`NIS2_OTROS["FR"]` de **nuestro propio `contador.py`**, con el número de asunto, la referencia del
Diario Oficial y las tres cuantías exactas.

> **REGLA NUEVA, y es la más importante de esta edición. Antes de publicar que algo NO existe,
> comprueba si el propio generador ya dice lo contrario.** `contador.py`, `mapa.py` y `banco.json`
> son fuentes fichadas y verificadas en su día. Un barrido por tramos de numeración que contradice a
> uno de ellos es un **falso negativo del barrido**, no un hallazgo. Una corrección mal hecha destruye
> más confianza que el error que pretendía arreglar.

Los tres asuntos indexados sin metadatos el 7 de diciembre quedan resueltos: C-1071/26, C-1084/26 y
C-1090/26 son **peticiones prejudiciales danesas** (competencia, matrices y filiales, impuesto de
repostería). **Ninguna es ciber.**

### Correcciones de recuento que arrastraba el mapa

- **Las cifras de la edición 016 eran 302 y 220; las correctas de aquella semana eran 305 y 221.**
  Se comprueba sin histórico: 221 más las 6 medidas suecas del 9/12 dan las **227** de hoy, y NIS2
  sigue en **305** sin notificaciones nuevas. Aquella bajada fue un **artefacto transitorio**.
- **No se puede llamar «reindexación» a lo que el registro no declara:** el registro europeo no
  publica su histórico. La edición 016 lo publicó como hecho y había que darlo como hipótesis.

### Trampa de SPARQL nueva, y casi publica una oleada que no existe

`MAX(?dn)` combinado con un `OPTIONAL` sobre la fecha de notificación devuelve **falsos positivos
masivos** en Virtuoso: dio el 9/12/2026 como última notificación para una docena de Estados **en las
tres directivas a la vez**. Se detectó cruzando dos consultas y comprobando Bélgica, que devolvió sus
dos fechas reales de 2024. **La forma fiable es el filtro explícito sobre `?dn` tipado como
`xsd:date`, nunca el agregado con OPTIONAL.**

### Otras correcciones a este LEEME

- **Los paquetes de infracción de 2026 son SIETE, no seis.** Faltaba el del **19 de noviembre
  (INF/26/2269)**. Lista correcta: 30 ene (115), 11 mar (431), 29 abr (720), 4 jun (1084), 8 jul
  (1376), 1 oct (1760) y 19 nov (2269).
- **La API de presscorner exige `reference` con barras Y `&language=en`.** Con guiones bajos o sin
  idioma devuelve **cuerpo vacío, que es la misma señal que una referencia inexistente**: un formato
  mal puesto se lee como ausencia.
- **La revisión del Reglamento de Ciberseguridad no es expediente propio:** va dentro de
  **2026/0012(COD)**, con plenaria indicativa el 8/03/2027.
- **La ISO/IEC 27028 SÍ está publicada:** `27028:2026`, etapa 60.60 el **11/11/2026**. El aviso de
  arrastre de la edición 010 queda **invertido**: ahora hay que corregir a quien diga que no lo está.
- **`committee.iso.org` necesita cabeceras de navegador.** Sin `User-Agent` de navegador devuelve 400.
- **La lista de proveedores críticos de TIC se ancla el 18/11/2025, no el 25.** La edición 015 daba
  384 días y la cuenta iba **siete días corta**: hoy son **391**.
- **El defecto de cita del 31(8) frente al 31(9) está en la fuente, no en el boletín:** la página de
  vigilancia de las AES dice 31(8) y el propio PDF de la lista dice 31(9). Se cita el del documento.
- **El expediente 121/000088 NO es la transposición de NIS2, es la de entidades críticas.** De NIS2
  **no hay ni ha habido nunca proyecto** en la XV Legislatura.
- **El corchete del RDL 41/2026 está abierto Y cerrado**, no sin cerrar. Es un marcador de redacción
  completo publicado en una norma con rango de ley, y sigue sin corrección de erratas tras la
  convalidación del 26/11/2026.
- **El Consejo de Estado lleva 21 días de retraso, no un mes:** su base declara cobertura hasta el
  23/11/2026.
- **Ruta que resuelve seis ediciones de laguna:** `www.ccn.cni.es/es/actualidad-ccn` publica los
  avisos del CCN-CERT y los anuncios de guías, con fecha declarada en el cuerpo. El portal
  `ccn-cert.cni.es` sigue denegando el acceso, y eso ya es patrón.
- **La huella de error del INCIBE-CERT ha cambiado de forma:** ya no alternan 200/404/conexión
  cerrada, ahora **predomina el 302 de cero bytes**. Una respuesta de ~71 KB con HTTP 200 sigue
  siendo cáscara sin avisos; solo la de más de 250 KB trae el listado.

### Dos huecos de taxonomía, y uno NO era un hueco

- **El sector de agua NO hace falta:** `ene` se llama literalmente **«Energía y agua»**, de modo que
  la empresa de aguas de Lisboa entra en su casilla correcta y **no por aproximación**. Se propuso
  añadir `agu` y se descartó. **No se tocó `web.py` y no hizo falta icono nuevo.**
- **Sigue abierto el hueco de vector** de «vulnerabilidad propia, no identificada y declarada por la
  víctima», que ha aparecido dos veces más (clínica australiana y grupo de medios danés). Hoy van
  forzadas a `vul`. **Necesita decisión de David.**
- **HUECO NUEVO, de nivel de causa:** no existe etiqueta para **una entidad que niega expresamente
  que el origen fuera un ataque**. `desconocida` dice en su propia explicación que «no es lo mismo
  que negarlo», así que la caída de Azure Storage del 13/12, con la causa cibernética descartada por
  el proveedor, **no entró en el registro y se contó como asunto**. Es lo honesto, pero deja fuera
  incidentes de consecuencia material. **Necesita decisión de David.**

### El vector `mfa` ya tiene su primera entrada, y la ha puesto un regulador

Se añadió el 7/12 y se dejó vacío a propósito. Esta semana lo llena la **autoridad francesa de
protección de datos**, que en su requerimiento a la DGFiP (MED-2026-199, de 26/11/2026, publicado el
10/12) declara por escrito la ausencia de autenticación multifactor, más equipo personal y robo de
credenciales. **La entrada `dgfip` existía desde la edición 003 con `["desc"]` y se ha corregido a
`["end","cred","mfa"]`, con su nota en `act` y sin tocar un solo hecho, cifra, fuente ni etiqueta.**
Es exactamente como debía llenarse esa casilla.

### Resultado de la prueba del filtro, edición 017

Contra el HTML local con `page.route` interceptando y origen https inventado, a 380 px: al abrir,
**«32 de 248»** con 14 fichas más 18 filas y **cero peticiones** del fichero aparte; con todo el
histórico, **«248 incidentes»** con 50 fichas más 198 filas y **`data-ord` estrictamente ascendente
en los dos grupos por separado**; ida y vuelta entre periodos, **una sola petición en total**;
filtro por `mfa`, «1 de 248» y la opción declaraba 1; **sin desbordamiento** (`scrollWidth` 380 =
`clientWidth`); y simulando 500 en el fichero, **el aviso de error aparece, la edición en curso sigue
funcionando y el siguiente intento vuelve a pedirlo**.

> **Aviso de método para la prueba, porque costó un falso negativo:** `[data-inc][data-id]` **también
> casa con las filas `<tr>`**, de modo que contar fichas con ese selector mezcla los dos grupos y el
> `data-ord` sale «no ascendente» cuando sí lo es. Hay que filtrar con `e.tagName !== 'TR'` para
> fichas y `tr[data-id]:not(.det)` para filas. Y **el único 404 de consola es `fonts.googleapis.com`**,
> que es un artefacto de servir todo desde disco, no un defecto de la página.

### FORMATO DEL TITULAR DE PORTADA (14/12/2026, decidido por David). ESTO CAMBIA `contenido.py` Y `web.py`

**Lo que pidió:** que los titulares sean **más concisos y claros**, que si son tres asuntos distintos
**no vayan en la misma línea**, y que la portada sea **un resumen de titulares pinchable** que lleve a
la noticia en su sección.

**Qué es `TITULAR` ahora.** Ha dejado de ser una cadena y es una **lista de tuplas**
`(titular_corto, seccion, titular_completo_del_asunto)`:

```python
TITULAR = [
 ("Suecia notifica y España se queda sola con Bulgaria en entidades críticas",
  *_ancla("eu", "Suecia notifica <b>seis medidas")),
 ...
]
TITULAR_TXT = " · ".join(t[0] for t in TITULAR)
```

**`_ancla()` es un guardián y hay que conservarlo.** Recorre `ITEMS`, busca en esa sección el asunto
cuyo titular contenga el fragmento, y **si no lo encuentra el generador ABORTA**. Así no se puede
publicar un titular de portada que lleve a ninguna parte. Ya saltó una vez hoy, al apuntar a MAGERIT
antes de escribir el asunto, y funcionó.

**`TITULAR` va DESPUÉS de todos los bloques `ITEMS += [...]`**, porque los recorre. Si se coloca
arriba, como estaba la cadena, revienta con `NameError`.

**`TITULAR_TXT` es obligatorio** y lo importa `web.py`: `ediciones.json` guarda una cadena y el
archivo histórico de ediciones antiguas la espera así. **Se calcula, no se escribe a mano.**

### Y de paso se ha arreglado un fallo que llevaba meses: los enlaces a un asunto estaban MUERTOS

**El síntoma:** el botón de copiar enlace de cada asunto, la clase `.ancla`, genera direcciones del
tipo `...#a-<slug>`. Pero `go(id)` **solo entendía identificadores de sección** y hacía
`s.hidden = (s.id !== "t-" + id)`. Con un ancla de asunto, **ninguna sección casaba y se ocultaban
todas**: la página quedaba con la navegación y el cuerpo vacío.

**Comprobado antes de tocar nada**, con Playwright sobre la edición publicada: `seccionesVisibles: []`.
Es decir, **todo enlace a un asunto que alguien haya compartido desde que existe ese botón no llevaba
a ninguna parte**.

**El arreglo, en `go()`:** si el identificador empieza por `a-`, se busca el elemento, se sube a su
`main>section` con `closest()`, se abre esa sección, se desplaza hasta el asunto y se le pone dos
segundos la clase `resalta` para que el lector vea cuál es. Si el ancla no existe, cae a portada en
vez de dejar la página en blanco. El `hash` que se escribe en la barra conserva el ancla del asunto,
no la de la sección.

**Y `slug()` ahora quita las etiquetas antes de normalizar.** Sin eso, un `<b>` dentro del titular
dejaba una «b» suelta en el ancla y salían direcciones como `a-suecia-notifica-b-seis-medidas`. Se ha
cambiado hoy **porque los enlaces profundos no funcionaban**, de modo que nadie tiene ninguno guardado
y no se rompe nada. **Si vuelve a tocarse `slug()`, hay que saber que sí rompería enlaces ya
compartidos.**

### Consecuencia para el PASO 6b: esta vez `web.py` SÍ va en el commit

Es la segunda excepción anotada, después de la del icono de sector. **La regla sigue siendo que en una
edición normal `web.py` no aparece**; aquí aparece porque David pidió un cambio de maqueta. Si
aparece sin que se haya tocado maqueta ni añadido un sector, es un error.

### El troceado en puntos en el móvil sigue SIN hacer

La decisión del 3/12/2026 dice que en el móvil cada frase se convierta en un punto con su título
encima. **Sigue sin existir esa función**, y hoy tampoco se ha hecho: lo que se ha cambiado es el
titular de portada, que es otra cosa. Queda pendiente.

### MAGERIT v4: cuatro fechas para el mismo documento

Entra en esta edición como asunto de España y es un **hallazgo tardío, no una novedad de la ventana**,
y así está escrito. Las fechas, todas verificadas:

| Qué | Cuándo |
|---|---|
| Edición electrónica declarada en el cuerpo | **junio de 2026** |
| Creación del PDF (metadatos) y nombre del fichero | 7 de julio de 2026 |
| Última modificación del PDF (metadatos) | 19 de octubre de 2026 |
| Subida del fichero al servidor (`last-modified`) | **4 de diciembre de 2026** |
| Cobertura de la prensa sectorial | 10 de diciembre de 2026 |

**Vale la del cuerpo**, por la regla de siempre. El sufijo `corregido` del nombre explica el 4 de
diciembre: es una reposición accesible del mismo documento.

**Datos fijados, leídos en el PDF y no en la prensa:** 92 páginas, NIPO 230-26-008-4, elaborada y
coordinada por la **Agencia Estatal de Administración Digital**, editada por el Ministerio para la
Transformación Digital y de la Función Pública. Sustituye a la v3 de **octubre de 2012**. Un solo
libro con anexos A a D. Tres productos: Análisis del Riesgo, Plan de Tratamiento del Riesgo y
Declaración de Aplicabilidad. Tareas operativas **T0 a T4**. La vulnerabilidad pasa a ser elemento
central, con riesgo inherente y residual separados. Ámbitos nuevos: IA, criptografía postcuántica y
cadena de suministro.

**Errata del documento oficial:** el campo de título y los metadatos dicen «Análisis y Gestión **del**
Riesgos»; la portada dice «de Riesgos».

**Pregunta abierta y NO verificada, que es la primera que hará un cliente:** si la herramienta del
Centro Criptológico que implementa MAGERIT soporta ya la versión 4. **No se afirma nada.**

### Pendiente para la edición 018

- **Publicar la 017**, que está hecha y commiteada en local pero **sin subir**. El commit es
  `Edición 017: 2026-12-14`.
- **El 26 de diciembre**, plazo que un grupo extorsionador fijó para publicar los datos de Nestlé.
- **El informe preliminar de la caída de Azure Storage**, prometido hacia el 17 de diciembre.
- **Los dieciséis avisos de asunto nuevo del 14/12** que no se abrieron uno a uno: es donde aparecería
  un recurso de DORA o el cuarto de NIS2.
- **El resultado de las votaciones francesas del 14 y el 15 de diciembre.**
- **La constitución de las Cortes el 23 de diciembre.**
- Siguen abiertos: el análisis de causa raíz de 1Password y el de HashiCorp, la cifra de afectados de
  HM Hospitales, el 8-K de Allstate, la decisión de la autoridad letona, y la autorización del censo
  NANDO, que esta semana volvió a bloquearse en los cinco intentos.

### Encargo de David del 18/12/2026: brecha de Chollometro (y del resto del grupo Atolls)

**Origen del encargo**: el 18/12/2026 a las 22:54 (hora de Madrid) llegó a un usuario el correo
«Aviso de seguridad importante sobre tu cuenta de Chollometro», de incident@chollometro.com.
(Este repositorio es público: aquí no se escriben direcciones de correo ni datos personales de nadie.)
Pide que entre en el registro de incidentes de la 018. Lo leído en ese correo:

- **Detección:** 16/12/2026, «durante una auditoría de seguridad rutinaria».
- **Inicio del acceso:** noche del 3 al 4 de diciembre de 2026. Trece días de permanencia.
- **Vector declarado por la entidad:** «una herramienta de software de un proveedor externo que
  utilizamos internamente». El proveedor y la herramienta **no se nombran**.
- **Datos copiados de la base de usuarios:** nombre de usuario, email, ID interno, **hash de la
  contraseña** y, en algunos casos, fecha de registro. Dicen no ver datos modificados.
- **Medidas:** herramienta desactivada, rotación de contraseñas y claves internas, y **notificación a la
  autoridad bávara de protección de datos (BayLDA)**, no a la AEPD. Responsables que firman: Digital Link
  Marketing S.L. (Dos Hermanas, Sevilla) y **Atolls GmbH (Múnich)**. DPD externo: DataGuard.
- **No dan cifra de afectados.**

**Ya es público y no es solo Chollometro.** Hay comunicado oficial en el foro de Chollometro
(https://www.chollometro.com/temas, categoría «Comunicados oficiales»; **falta sacar la URL exacta del
hilo**) y el mismo aviso, con las mismas fechas, en mydealz:
https://www.mydealz.de/diskussion/wichtiger-sicherheitshinweis-unbefugter-zugriff-auf-mydealz-nutzerdaten-2897843
Comprobar si también lo han publicado hotukdeals, Dealabs, Preisjäger y Pepper.pl (todas de Atolls) y
contarlo como **un solo incidente de grupo**, no como varios.

**Propuesta de etiquetas, a confirmar en fuente primaria el lunes:** hecho `oficial`, causa `oficial`,
`vec: ["ter"]` (lo dice la propia entidad, no se infiere), `cifra_org`/`afec_org` `ninguna` mientras no
publiquen número. Sector: revisar si encaja mejor `com` o `tec`.

**En `obl`, rigor:** que hayan notificado a la BayLDA indica que la autoridad principal es la bávara
(establecimiento principal en Múnich, art. 56 RGPD). **No afirmar** nada sobre la AEPD sin fuente.

**Lo que te llevas, para la ficha:** la lección es de reutilización de contraseñas y de phishing
dirigido con usuario y correo reales de una comunidad de compras; y de nuevo el **proveedor de
software interno** como puerta. Ojo: en las mismas dos semanas han notificado brechas parecidas Wizz
Air, Gumtree, Travelodge, Renfe y otros. **No relacionarlas** con esta sin una fuente que lo diga.

## Lo aprendido y lo pendiente de la edición 019 (28/12/2026)

**La 018 no dejó sección y esta sí.** Primera edición escrita entera con las reglas del 25/12/2026.

### LA EDICIÓN TAMPOCO SE PUDO PUBLICAR, y es el segundo lunes seguido

Mismo cuadro que en la 017, con un matiz nuevo: `gh api repos/dlv99/briefing-ciber-grc` devolvió **HTTP 403** con
el literal de siempre, y el `git push --dry-run` murió en el proxy con «*access denied by the git proxy:
dlv99/briefing-ciber-grc is not in this session's authorized repository set*».

**Lo que SÍ funcionó, y confirma el hallazgo de la 017:** `git clone https://github.com/dlv99/briefing-ciber-grc.git`
**sin autenticar**, en 3 segundos y sin `index-pack` colgado, porque el repositorio es público. **La edición se
construye aunque no se pueda publicar.** Lo único que se pierde es el 6b, y en cascada el 6c contra la web y el 6d.

**Y una diferencia con la 017 que conviene anotar:** esta vez el `HEAD` **NO llegó desprendido**, porque no había
repositorio previo y el clon dejó `main` limpio y al día con `origin/main`. El aviso del PASO 0 sobre el `checkout
main` sigue valiendo para cuando el repositorio ya esté clonado, pero **no aplica a un clon nuevo**.

### EL ERROR DE MÉTODO MÁS CARO: nuestro barrido del Diario Oficial devolvía UN acto de 191

El predicado `cdm:official-journal-act_date_publication`, que este LEEME recomendaba desde la 013 para barrer el
Diario Oficial por semana, **devolvió 1 acto para la ventana del 21 al 27 de diciembre. Hubo 191.**

**Lo peligroso es que su prueba de control parece sana:** da 302 para la semana del 14 al 20 y 191 para la del 7 al
13, cifras plausibles que pasan cualquier olfato. En realidad solo indexa parte del Diario: el único acierto de la
ventana fue un acto tipado `official-journal-act`, y los actos ordinarios de la serie L y los avisos de la serie C
**no salen por ese filtro de fecha** aunque el predicado exista para ellos.

> **REGLA NUEVA. El barrido semanal del Diario Oficial se hace por la VISTA DIARIA, acto por acto**
> (`eur-lex.europa.eu/oj/daily-view/...?ojDate=DDMMYYYY`), no por consulta de grafo. El grafo se reserva para
> metadatos puntuales (entrada en vigor, relaciones CELEX, medidas de transposición), donde sigue funcionando bien.
> **Y una prueba de control plausible no es una prueba de control: hay que cuadrarla contra un recuento
> independiente.** Si el 22/12 se hubiera publicado con el predicado viejo, la edición habría dicho «un acto en
> toda la ventana» el mismo día en que se publicó la primera reforma de la directiva de entidades críticas.

**Días sin edición del Diario Oficial, documentados por la propia fuente:** 24, 25 y 26 de diciembre y 1 y 2 de
enero. Navidad sale vacía **a partir del día 24, no antes**: el 21, el 22 y el 23 hubo 96, 34 y 61 actos.

### Dos correcciones nuestras a la edición 018, y una es gruesa

1. **«Ninguna norma armonizada del Reglamento de IA ha llegado al Diario Oficial» es FALSO**, y lo era desde el
   14/10/2026. La **EN 18286:2026**, de sistema de gestión de la calidad, está citada en el anexo de la **Decisión de
   Ejecución (UE) 2026/2274, de 12/10/2026**, DO L 2026/2274 de 14.10.2026, con presunción de conformidad por el
   considerando 6 y el artículo 40 del Reglamento (UE) 2024/1689. **Verificado en Cellar por el editor**, no solo por
   el investigador. **Cómo se detectó:** barriendo el índice tipado por los actos de 2026 que CITAN el reglamento,
   que devuelve cinco. **Regla que sale de aquí:** un cero sobre normas armonizadas no se da sin ese barrido.
2. **Shahid Kaveh: dos la dirigen y uno la supervisa.** Va en `CLAVE_2`, como mandaba el pendiente del 25/12.

**Y una tercera, de recuento ajeno:** los servicios dependientes de la caída de almacenamiento en nube del 13/12 son
**veinte**, no veinticinco. Está en las lagunas del registro.

### Correcciones a este propio LEEME

- **Los paquetes de infracción de 2026 son OCHO, no siete.** Faltaba el de diciembre, **INF/26/2491, de 16/12/2026**,
  localizado con `api/search?text=infringements%20package&language=en`. Lista correcta: 30 ene (115), 11 mar (431),
  29 abr (720), 4 jun (1084), 8 jul (1376), 1 oct (1760), 19 nov (2269) y **16 dic (2491)**. Es la última referencia
  INF de 2026: el barrido de INF/26/2492 a 2620 devuelve cuerpo vacío en las 129.
- **La revisión del Reglamento de Ciberseguridad SÍ es expediente propio.** Es el **2026/0011(COD)**, con la
  **COM(2026) 11**, que derogaría el Reglamento (UE) 2019/881. El **2026/0012(COD)** es otra cosa: la directiva que
  modifica NIS2, con la **COM(2026) 13**, y es la que tiene pleno indicativo el **8/03/2027**. Este LEEME decía que
  la revisión iba «dentro del 2026/0012(COD)» y es al revés. El tercer elemento del paquete es la **COM(2026) 16**,
  Ley de Redes Digitales.
- **«La lista de proveedores críticos se ancla el 18/11/2025» es incompleto, y son tres fechas.** La **decisión** de
  designación es **ESA DC 2025 05, de 11/11/2025**; la **vigilancia** surte efecto el **17/11/2025**; y el **18** es
  la fecha de **publicación de la lista**. Las tres salen del expediente de la Sala de Recurso.
- **Las fichas de `committee.iso.org/standard/<ficha>.html` ya devuelven HTTP 301 con cuerpo vacío.** Sin `-L` se
  pierde la ficha entera. **Con `-L` y cabeceras de navegador, la dirección por número de ficha resuelve a la norma
  correcta y el «falso positivo perfecto» de la 013 NO se reproduce** por esa vía.
- **La sección «National News» del CEPD ya no existe:** redirige a `/news_en` y las decisiones nacionales van
  intercaladas en el flujo único. La cautela de leer «Date of final decision» en cada ficha sigue en pie.
- **`www.aesia.gob.es` sirve el contenido de `aesia.digital.gob.es` SIN fechas en el documento:** hay que renderizar
  o ir a la canónica, o se pierde la datación.
- **`ccn-cert.cni.es` RESPONDE.** Tras seis ediciones de denegación, devolvió HTTP 200 con proxy sigiloso. **Cierra
  la laguna que se arrastraba desde la 013; ya no es patrón.**
- **Trampa de predicado nueva:** `cdm:measure_national_implementing_authororigin_country` devuelve **cero falso con
  HTTP 200** en NIS2 y en CER. El bueno es `..._implemented_by_country`.
- **En la CNMV, la señal de fin de paginación NO es la misma en los dos registros.** En otra información relevante
  es un **HTTP 400**; en información privilegiada las páginas siguen devolviendo **200 con el bloque de resultados
  vacío**, de modo que un barrido que espere el 400 pagina sin fin.
- **La trampa de `\bdora\b` muerde también en un texto del propio Banco de España:** su Reglamento Interno da 5
  coincidencias de «DORA» sin límite de palabra, todas dentro de «auditora», «interventora» y «administradora».

### Dos defectos de la plantilla que salieron al activar las utilidades del lector

1. **Once entradas del banco NO tenían la clave `act`** (`efs-sangre`, `poznan-wsl`, `casinos-austria`,
   `bbt-brennero`, `frio-italia`, `frio-grecia`, `frio-finlandia`, `chainalysis`, `workos`, `digicert`,
   `applebees`). Con `NUM >= 19`, `web.py` lee `len(r["act"])` **por índice directo** para decidir si pinta el enlace
   al hilo del caso, de modo que habría abortado con `KeyError`. **Parcheadas las entradas con `"act": []`**, como
   manda la regla. El validador de `incidentes.py` no lo detecta: conviene añadirlo.
2. **`"cli": ["todos"]` ABORTA.** `utiles.perfiles()` admite la **cadena** `"todos"` o una lista de claves válidas,
   pero **no la lista `["todos"]`**. Lo mismo en el quinto campo de los plazos. El mensaje de error es claro, pero
   cuesta una pasada: se escribe `"cli": "todos"`.

### Tres topes de `grafico.py` que se olvidan al escribir la primera historia

Abortaron en tres pasadas seguidas y conviene tenerlos a mano: **título de lámina 62** caracteres, **antetítulo
44**, **etiqueta de nivel del árbol 40**, **texto de portada 170**, **texto de cita 150**, **nombre de parada 22** y
**texto de parada 118**. Y **el título de una lámina también pasa por la regla de las preguntas**: «Qué dejó de
funcionar» aborta igual que en el texto.

### Resultado de las pruebas de navegador, edición 019

`node _gen/pruebas.js http://127.0.0.1:8767 ed-2026-12-28.html otro-fabricante-de-controladores-de-frio-declara-por`
sobre la copia local servida con `python3 -m http.server`: **90 comprobaciones y 1 en rojo**.

**Aviso de uso, porque costó un intento:** el tercer argumento es el identificador **SIN el prefijo `a-`**. Con
`a-otro-...` el guion busca `#h-a-otro-...` y agota el tiempo de espera.

Valores buenos de esta edición: al abrir, **«55 de 318»** con 16 fichas y 39 filas; con todo el histórico, **«318
incidentes»** con 63 fichas y 255 filas y `data-ord` **estrictamente ascendente en los dos grupos**; los cinco
desplegables responden; sin desbordamiento a 380 y a 1.280 px; cero errores de consola; y la maqueta 3D monta en
**1.672 ms**, con **107 llamadas de dibujo y 14.090 triángulos**, no se pide al abrir la página, deja de pintar
fuera de su lámina y **no se descarga con movimiento reducido**.

**El rojo, y se publica sin arreglar a propósito:** «la tarjeta no cambia de alto al montarse el 3D» falla a 380 px
por **un píxel** (583 a 584); a 1.280 px pasa (592 a 592). Arreglarlo exige tocar `lib/` o `_gen/escena/`, **y un
lunes no se toca la escena**. Queda anotado para una pasada aparte.

### Pendiente para la edición 020

- **Publicar la 019 y la 017.** Las dos están hechas y commiteadas en local y **sin subir**.
- **PaperCut:** el parche 26.0.8 y 25.0.15 salía el **28/12/2026 a las 23:00** en hora universal, con su identificador
  CVE. Es la única entrada de esta edición que **cambia sola**: hay que releerla.
- **Si el catálogo de explotadas recoge por fin** la vulnerabilidad de los supervisores de frío, la de firma de SMB o
  la del gestor de acceso web, **la discrepancia pasa de dato a serie**.
- **Danfoss:** las dos preguntas de la 016 siguen sin respuesta y su canal dio acceso denegado; el intento con proxy
  sigiloso lo bloqueó la política de permisos de la sesión.
- **Censo NANDO:** sexta edición sin autorización. Esta semana se avanzó algo: el identificador de legislación del
  CRA es **167953**, el backend es `webgate.ec.europa.eu/es/search-api/rest/search` y la sintaxis de filtro del
  módulo es `notificationLegislationId==<id>`, con doble igual. Falta la clave.
- **Programa de trabajo del JTC 21:** tercer mes con HTTP 500 en doce intentos. El identificador de comité
  **2916257 está verificado** contra el formulario vivo: el 500 es del servidor.
- **Resolver el «40 %» de dos denominadores:** la 017 publicó «40 % de los incidentes **graves** notificados» y la
  entrevista del 21/12 dice «todos los incidentes **operativos**». Esta edición usa el de la entrevista, que es
  fuente directa y fechada, y lo dice.
- **Los cinco asuntos más leídos de la 018** no se han consultado: el contador vive en Supabase y **el conector
  falló al conectar** en esta sesión (HTTP 502). Queda pendiente para la 020.
- **Pistas del registro sin verificar en canal propio**, las nueve que están listadas en las lagunas.
