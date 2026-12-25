// Escribe en functions/lib/ las dos funciones que sirven la maqueta en Cloudflare Pages.
//
// POR QUE HACE FALTA. En Cloudflare, el comando de construccion del sitio solo copia
// *.html, *.json, robots.txt y _headers (ver README, «Configuracion en Cloudflare
// Pages»), asi que lib/ no llega a publicarse alli. Es el mismo problema que ya
// tenian los iconos y el service worker, y se resuelve igual: una funcion de Pages
// por fichero, con el contenido dentro. En GitHub Pages lib/ se sirve tal cual.
//
// Si algun dia David anade `cp -r lib dist/` al comando de construccion, estas dos
// funciones sobran y se pueden borrar: un fichero estatico gana a una funcion.
//
// Uso: npm run funciones   (despues de `npm run modelos` y `npm run construye`)
import fs from 'node:fs';
import path from 'node:path';

const LIB = path.resolve('../../lib');
const FUN = path.resolve('../../functions/lib');
fs.mkdirSync(FUN, { recursive: true });
const CACHE = 'public, max-age=31536000, immutable'; // la direccion lleva ?v=huella, asi que puede guardarse para siempre

const js = fs.readFileSync(path.join(LIB, 'escena.min.js'), 'utf8');
fs.writeFileSync(path.join(FUN, 'escena.min.js.js'),
  '// La escena 3D del boletin (lib/escena.min.js). Lo escribe _gen/escena/funciones.mjs: no editar a mano.\n' +
  'const SRC = ' + JSON.stringify(js).replace(/\u2028/g, '\\u2028').replace(/\u2029/g, '\\u2029') + ';\n' +
  'export function onRequest() {\n' +
  '  return new Response(SRC, { headers: { "content-type": "text/javascript; charset=utf-8", "cache-control": "' + CACHE + '" } });\n' +
  '}\n');

const glb = fs.readFileSync(path.join(LIB, 'modelos.glb'));
fs.writeFileSync(path.join(FUN, 'modelos.glb.js'),
  '// Los modelos 3D del boletin (lib/modelos.glb, de Kenney, CC0). Lo escribe _gen/escena/funciones.mjs: no editar a mano.\n' +
  'const B64 = "' + glb.toString('base64') + '";\n' +
  'let BIN = null;\n' +
  'export function onRequest() {\n' +
  '  if (!BIN) { const t = atob(B64); BIN = new Uint8Array(t.length); for (let i = 0; i < t.length; i++) BIN[i] = t.charCodeAt(i); }\n' +
  '  return new Response(BIN, { headers: { "content-type": "model/gltf-binary", "cache-control": "' + CACHE + '" } });\n' +
  '}\n');

for (const f of fs.readdirSync(FUN)) console.log(path.join('functions/lib', f), (fs.statSync(path.join(FUN, f)).size / 1024).toFixed(0) + ' KB');
