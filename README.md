# Briefing Ciber-GRC · España y UE

Boletín semanal sobre gobernanza, riesgo, cumplimiento y regulación de ciberseguridad
en España y la Unión Europea. Se publica cada lunes por la mañana.

- **Web**: Cloudflare Pages, desplegada automáticamente desde la rama `main` de este
  repositorio (migrada desde Netlify el 21-09-2026 con una copia exacta de lo publicado).
- **Última edición**: 015, 30 de noviembre de 2026
- **Ediciones publicadas**: 15

## Cómo funciona

Cada lunes una tarea programada investiga el periodo, verifica cada fecha y cada plazo
contra su fuente primaria, genera el sitio con `_gen/web.py` (ver `_gen/LEEME.md`) y lo
sube a este repositorio. Todo lo que llega a `main` (push o subida por la web de GitHub)
se publica solo en Cloudflare Pages en uno o dos minutos. Los push a otras ramas generan
una previsualización con URL propia, sin tocar producción.

`ediciones.json` es el manifiesto del histórico: la tarea lo lee para reconstruir el
archivo, porque cada ejecución arranca sin memoria de las anteriores.

## Estructura

```
index.html             última edición semanal, con pestañas por tema y archivo
ed-YYYY-MM-DD.html     permalink de cada edición semanal
ediciones.json         manifiesto del histórico semanal
vulnerabilidades.html  boletín DIARIO de vulnerabilidades críticas
vul-YYYY-MM-DD.html    permalink de cada edición diaria
vulnerabilidades.json  manifiesto del histórico diario
404.html               página de error personalizada
robots.txt             bloquea la indexación
_headers               cabeceras de seguridad (CSP, Permissions-Policy, HSTS…)
_gen/                  generadores: NO se publican
```

## Las dos cadencias

| | Semanal | Diario |
|---|---|---|
| Qué | Normativa, plazos, incidentes | Vulnerabilidades críticas y explotadas |
| Cuándo | Lunes por la mañana | Todos los días a las 07:23 |
| Entrada | `/` | `/vulnerabilidades` |
| Generador | `_gen/web.py` | `_gen/vuln.py` |
| Manifiesto | `ediciones.json` | `vulnerabilidades.json` |

La navegación de la edición semanal lleva un enlace «Vulnerabilidades» a la derecha, y la
página diaria lleva otro de vuelta al semanal, así que se puede saltar de una a otra.

### Cómo se genera la diaria

La tarea diaria escribe un fichero de datos con lo del día y ejecuta el generador:

```
python3 _gen/vuln.py _gen/vuln-datos/AAAA-MM-DD.json
```

Eso escribe `vulnerabilidades.html` (la edición del día, que es la que enlaza el correo),
`vul-AAAA-MM-DD.html` (su permalink) y añade la entrada al manifiesto. El formato del
fichero de datos es el de `_gen/vuln-datos/2026-12-03.json`: cabecera, cuatro cifras del
panel, los grupos de filtro, las fichas con `res` / `apl` / `imp` (cómo resolverlo, a qué
aplica, importancia), los plazos, las discrepancias y las fuentes no alcanzadas.

La página no carga ninguna imagen ni ningún recurso externo salvo las tipografías de
Google Fonts, que ya permite la CSP de `_headers`.

El sitio lleva `noindex`: es accesible para quien tenga el enlace, pero no aparece en buscadores.

## Aplicación instalable en el móvil

El sitio se instala como aplicación (PWA) desde `https://briefing-ciber-grc.pages.dev`:
en Android, menú de Chrome y «Instalar aplicación»; en iPhone, Safari, «Compartir» y
«Añadir a pantalla de inicio». Abre en pantalla completa con su icono, arranca en el
briefing semanal y tiene accesos directos a las vulnerabilidades de hoy.

`manifest.json` (raíz) lo escribe `python3 _gen/pwa.py`, y `web.py` y `vuln.py` meten en la
cabecera de cada página lo que hace falta. Como el build solo copia `*.html` y `*.json`,
los iconos van incrustados en base64 (`_gen/pwa-iconos.json`), no como ficheros PNG. El logo
(sello oficial dorado con un candado, sobre azul marino; elegido por David el 3/12/2026) es
propio, dibujado con PIL.

La marca (azul marino `#0f2b46` y oro `#d4af6a`) vive en `_gen/pwa.py` y la meten los dos
generadores: cabecera azul con el sello en SVG (nunca `<img>`, la página diaria exige cero
imágenes), icono de la pestaña, color del tema, pantalla de arranque y botón «Descárgate la
aplicación». El botón sale siempre salvo con la aplicación ya instalada o si el lector lo
cierra: instala con un toque si el navegador lo ofrece, si no muestra los pasos según el
dispositivo, y desde GitHub Pages lleva a Cloudflare, que es donde se puede instalar.

### Instalación con un toque y avisos en el móvil

- `functions/sw.js.js` sirve el service worker en `/sw.js`, y `functions/icono-192.png.js` e
  `icono-512.png.js` los iconos en PNG. Son Pages Functions: se despliegan desde `functions/`
  aunque el build solo copie `*.html` y `*.json`. Con el service worker, Chrome en Android
  ofrece instalar con un toque.
- Ya instalada, el botón pasa a «Activar avisos»: pide permiso y suscribe el móvil.
- Los avisos los manda la Edge Function `briefing-push` de Supabase (proyecto `cissp-study`,
  esquema propio `briefing_push`, no expuesto en la API). Un `pg_cron` la llama cada 10 minutos:
  lee `vulnerabilidades.json` y `ediciones.json` publicados y, si hay edición nueva diaria o
  semanal, avisa una sola vez a cada suscripción. Las claves VAPID las genera la propia función
  y no salen de la base de datos. No hay que tocar las tareas programadas: basta con publicar.
- **Darse de baja:** en Perfil, con los avisos activos, «Desactivar»; y en cada notificación, el
  botón «No recibir más». Los dos llaman a `/baja` de la función, que borra la suscripción, y
  desuscriben el móvil.
- La CSP de `_headers` permite `connect-src` a esa función.

### Modo aplicación en el móvil

Por debajo de 700 px, `pwa.MOVIL` convierte la web en una app de periódico (en el ordenador no
cambia nada):

- **Cabecera fina y fija** con el sello, el título y la sección en la que estás. La tira de
  pestañas de arriba se oculta: sigue en la página y es la que cambia de sección por debajo.
- **Barra inferior con cinco botones:** Inicio (portada semanal), Secciones (panel con todas
  las secciones de la página y enlaces a la otra), Hoy (vulnerabilidades), Guardados y Perfil.
- **Guardados:** estrella en cada asunto (`article[id^=a-]`), incidente (`.inc[id]`) y ficha
  diaria (`.ficha`, a la que se le da `id="f-<producto>"`). Se guardan en `localStorage`
  (`briefing-favoritos`) con el enlace permanente de su edición (`/ed-AAAA-MM-DD#id` o
  `/vul-AAAA-MM-DD#id`, por eso la diaria lleva `<meta name="edicion-iso">`), así que siguen
  funcionando cuando sale la edición siguiente. Abrir `#a-…`, `#i-…` o `#f-…` lleva a la
  sección y resalta el elemento.
- **Perfil:** mis tecnologías (abre los filtros de la diaria; `#filtros` también), avisos,
  instalar, tamaño del texto (`briefing-letra`, zoom sobre `main`) y vaciar guardados.
- Portada semanal recortada con «Seguir leyendo»; en la diaria, filtros plegados y fichas cortas.
- **Asuntos semanales en puntos:** cada párrafo largo (`article > p`, `aside.why p`, `p.warn`) se
  parte por frases en una lista con viñeta del color de la sección, y el asunto se pliega en el
  titular y los tres primeros puntos con «Leer todo el asunto». El corte solo se hace fuera de
  negritas, enlaces y abreviaturas, y la prueba compara el texto de cada asunto con el del
  ordenador: tiene que ser idéntico.
- **Título y detalle:** en el móvil, todo párrafo largo de la página (también mapa, plazos y
  portada) se parte en puntos; si un punto empieza por una frase en negrita, esa frase sale como
  título y el resto como detalle. Por eso la tarea semanal escribe cada frase con su título corto
  en negrita delante. Si hay más de cuatro puntos, se ven tres y «Ver N puntos más».
- **Diaria en el móvil:** el titular se parte en una noticia por punto; los textos de cada ficha
  («cómo resolverlo», «a qué aplica», «importancia») y la línea de cifras van en puntos; y
  «Filtrar por tecnología» abre un panel inferior con cada grupo desplegable, «Ver todo otra vez»,
  «Solo lo urgente» y «Ver N de M». Los nodos de los filtros se mueven al panel y vuelven a su
  sitio al cerrar, así que la lógica de la página no cambia.
- **Panel de secciones con iconos en color**, los mismos de la navegación de escritorio
  (`SEM_SECCIONES` en `pwa.py` para la diaria, que no tiene esas pestañas).

Ojo: `#barra` es un `<nav>` y las páginas tienen reglas para `nav`; por eso lleva `top:auto` y
`margin:0`, y la tira de pestañas se oculta con `nav[role="tablist"]`.

## Configuración en Cloudflare Pages

| Ajuste | Valor |
|---|---|
| Production branch | `main` |
| Framework preset | `None` |
| Build command | `mkdir -p dist && cp *.html *.json robots.txt _headers dist/` |
| Build output directory | `dist` |

El build command solo copia los archivos del sitio a `dist/`, para que `_gen/` y este
README no se sirvan en la web (en GitHub Pages los ocultaba Jekyll; en Netlify se subía
solo el sitio). Si algún día el sitio necesita otro tipo de archivo (por ejemplo
`_redirects` o imágenes), añádelo a ese comando.

Las URL limpias (`/ed-2026-08-24` sin `.html`) funcionan de serie, igual que en Netlify.
No hace falta `_redirects`.

## Cabeceras

`_headers` reproduce las cabeceras que servía Netlify (misma sintaxis en Cloudflare Pages).
Si activas *Web Analytics* de Cloudflare en el proyecto, la CSP bloqueará el beacon: añade
`https://static.cloudflareinsights.com` a `script-src` y `https://cloudflareinsights.com`
a `connect-src`.
