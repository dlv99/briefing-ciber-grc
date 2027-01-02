# Libro de estilo (David, 02/01/2027). Rige desde la edición 020

«Vamos a plantear que es un periódico serio.» Manda sobre el LEEME y sobre el prompt de la tarea semanal donde choquen.
`redaccion.py` comprueba lo que se puede medir y **aborta** si no se cumple. El ejemplo que hay que copiar: `modelo_periodico.py`.

## 1. Qué es noticia
Impacto es el dato, no el adjetivo. Una noticia entra en portada si puede contestar con un hecho comprobado al menos a una:
- **Personas:** ¿cuánta gente lo nota y en qué?
- **Dinero:** ¿cuánto cuesta, a quién?
- **Servicio:** ¿qué ha dejado de funcionar, desde cuándo?
- **Plazo u obligación:** ¿qué hay que hacer y antes de qué día?
- **Sanción o detención:** ¿quién responde?
- **Primera vez:** ¿qué cambia para siempre?

Esa respuesta se escribe en el campo `impacto` del asunto (no se publica: es para decidir el orden). Si no sale en una frase con
un dato, no es portada. Un «no ha pasado nada» no es noticia nunca. La portada abre con lo que más gente nota, no con lo jurídico.
Prohibido el sensacionalismo: «brutal», «bombazo», «impactante», «escándalo», «pánico», «caos». Una cifra que solo da el atacante
no va en un titular.

## 2. Cómo se escribe
- **Titular:** quién y qué. Como mucho 14 palabras, sin dos noticias en una. Presente, voz activa, sin siglas que no conozca un lector de calle.
- **Entradilla (`entrada`):** una o dos frases, 45 palabras como mucho. Quien lea solo eso, se entera.
- **Orden:** lo importante primero. Qué ha pasado, por qué te importa, qué hacer. El detalle jurídico, al final de «¿Qué ha cambiado?».
- **Largo:** 450 palabras de objetivo, 600 de máximo por noticia desarrollada.
- **Atribución:** siempre quién lo dice («según la Guardia Civil»). Si dos fuentes se contradicen, se dicen las dos.
- **Opinión aparte:** lo que pensamos nosotros va en `analisis`, que sale marcado como «Análisis». En el resto, solo hechos.

## 3. Cuántas
De 8 a 10 noticias desarrolladas. Todo lo demás, **breve** (`"breve": True`): titular, entradilla de hasta 60 palabras y fuente.
Un breve no es callar: la regla de que todo movimiento entra (LEEME, punto 9) se cumple con un breve.
`TITS` (tarjetas de portada): 30 palabras como mucho. `ENTRADA`: 70. `CLAVE_1` y `CLAVE_2`: 90 cada una, y ninguna es una corrección.

## 4. No hablamos de nosotros
El lector no compra el periódico para leer sobre el periódico. Fuera de la noticia: ediciones pasadas, «este boletín», métodos,
lagunas, recuentos de lo revisado, webs que no abren. Si falta un dato clave, se dice el dato que falta: «La DGT no ha dado fecha».
`SILENCIO` («Comprobado y sin novedad»): una frase por fuente, sin método.

## 5. Fe de errores
Un error se corrige en la noticia y se cuenta **una vez**, en `ERRATAS` de `contenido.py`: `(fecha, edición, qué decíamos, qué es
lo correcto)`. Sale en la pestaña Correcciones. Nunca en la portada ni en un titular. Solo si el error cambia lo que alguien tenga
que hacer, la noticia lleva además una línea. Los bulos son cosas falsas que dicen otros, no errores nuestros.

## 6. Antes de publicar
Última lectura de cada noticia desarrollada contra su fuente: nombres, cargos, cifras, fechas y quién lo dice. Y una prueba: leer en
voz alta titular y entradilla. Si hay que explicarlos, se reescriben.

## 7. A quién afecta (`cli`)
Desde el 02/01/2027 el lector elige uno o varios sectores en la portada y ve solo lo suyo. El filtro sirve si se etiqueta con
criterio: uno o dos sectores por noticia, los que tienen que **hacer o decidir** algo. «todos» solo cuando de verdad alcanza a
cualquier empresa. «Le puede interesar» no basta. Iconos y colores, en `ICO_CLI` de `utiles.py`.
