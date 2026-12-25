// Prepara los modelos 3D de la escena. Se ejecuta a mano: `npm run modelos`.
//
// Los modelos son de Kenney (kenney.nl), licencia CC0, sacados de sus «starter kits»
// oficiales en GitHub (KenneyNL). Cada uno pinta sus caras con una textura paleta
// de 512 px. Aqui se HORNEA ese color en los vertices y se quita la textura, por
// dos razones: la politica de seguridad del sitio (CSP) no deja cargar imagenes
// desde blob:, que es como three.js abre las texturas de un .glb, y sin texturas
// los modelos pesan menos y se pintan en una sola pasada.
//
// Ademas marca con el atributo _GLOW las caras que son ventana o farola, para que
// la escena nocturna las encienda.
//
// Uso: node hornea.mjs <carpeta con los kits de Kenney> [--lista]
import { Document, NodeIO } from '@gltf-transform/core';
import { KHRMeshQuantization, KHRTextureTransform } from '@gltf-transform/extensions';
import { prune, quantize, weld } from '@gltf-transform/functions';
import { PNG } from 'pngjs';
import fs from 'node:fs';
import path from 'node:path';

const KITS = process.argv[2] || '/home/claude/ext';
const LISTA = process.argv.includes('--lista');
const SALIDA = path.resolve('../../lib/modelos.glb');

// nombre en la escena -> fichero de Kenney
// nombre en la escena -> [fichero de Kenney, que caras se encienden de noche]
//   'ventanas': las caras casi negras (cristales y puertas de los edificios)
//   'agua': los azules claros de la fuente
const MODELOS = {
  'edificio-a': ['Starter-Kit-City-Builder/models/building-small-a.glb', 'ventanas'],
  'edificio-b': ['Starter-Kit-City-Builder/models/building-small-b.glb', 'ventanas'],
  'edificio-c': ['Starter-Kit-City-Builder/models/building-small-c.glb', 'ventanas'],
  'edificio-d': ['Starter-Kit-City-Builder/models/building-small-d.glb', 'ventanas'],
  'garaje': ['Starter-Kit-City-Builder/models/building-garage.glb', 'ventanas'],
  'arboles': ['Starter-Kit-City-Builder/models/grass-trees.glb', ''],
  'fuente': ['Starter-Kit-City-Builder/models/pavement-fountain.glb', 'agua'],
  'camion': ['Starter-Kit-Racing/models/vehicle-truck-yellow.glb', ''],
  'bandera': ['Starter-Kit-3D-Platformer/models/flag.glb', ''],
};

const io = new NodeIO().registerExtensions([KHRTextureTransform]);
const lin = (c) => { c /= 255; return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); };

function brilla(regla, r, g, b) {
  if (regla === 'ventanas') return Math.max(r, g, b) < 84;
  if (regla === 'agua') return b > 215 && b > r + 30;
  return false;
}

const destino = new Document();
const buffer = destino.createBuffer();
const escena = destino.createScene('modelos');
const material = destino.createMaterial('pintura').setRoughnessFactor(0.85).setMetallicFactor(0);
const resumen = [];

for (const [nombre, [rel, regla]] of Object.entries(MODELOS)) {
  const doc = await io.read(path.join(KITS, rel));
  const raiz = doc.getRoot();
  const colores = new Map();
  const grupo = destino.createNode(nombre);
  escena.addChild(grupo);
  let tris = 0, encendidas = 0;

  const copia = (nodoOrigen, padreDestino) => {
    const n = destino.createNode(nodoOrigen.getName())
      .setTranslation(nodoOrigen.getTranslation()).setRotation(nodoOrigen.getRotation()).setScale(nodoOrigen.getScale());
    padreDestino.addChild(n);
    const malla = nodoOrigen.getMesh();
    if (malla) {
      const m2 = destino.createMesh(malla.getName());
      for (const p of malla.listPrimitives()) {
        const mat = p.getMaterial();
        const tex = mat && mat.getBaseColorTexture();
        const info = mat && mat.getBaseColorTextureInfo();
        const tt = info && info.getExtension('KHR_texture_transform');
        const off = tt ? tt.getOffset() : [0, 0], esc = tt ? tt.getScale() : [1, 1];
        const png = tex ? PNG.sync.read(Buffer.from(tex.getImage())) : null;
        const base = mat ? mat.getBaseColorFactor() : [1, 1, 1, 1];
        const pos = p.getAttribute('POSITION'), nor = p.getAttribute('NORMAL'), uv = p.getAttribute('TEXCOORD_0');
        const idx = p.getIndices();
        const n3 = idx ? idx.getCount() : pos.getCount();
        const P = new Float32Array(n3 * 3), N = new Float32Array(n3 * 3), C = new Float32Array(n3 * 3), G = new Float32Array(n3);
        const a = [0, 0, 0], u = [0, 0];
        for (let t = 0; t < n3; t += 3) {
          const vs = [0, 1, 2].map(k => idx ? idx.getScalar(t + k) : t + k);
          // color de la cara: el de la paleta en el centro de su triangulo de UV
          let r = 255, g = 255, b = 255;
          if (png && uv) {
            let cu = 0, cv = 0;
            for (const v of vs) { uv.getElement(v, u); cu += u[0] * esc[0] + off[0]; cv += u[1] * esc[1] + off[1]; }
            cu /= 3; cv /= 3; cu -= Math.floor(cu); cv -= Math.floor(cv);
            const x = Math.min(png.width - 1, Math.floor(cu * png.width)), y = Math.min(png.height - 1, Math.floor(cv * png.height));
            const o = (y * png.width + x) * 4; r = png.data[o]; g = png.data[o + 1]; b = png.data[o + 2];
          }
          const clave = [r, g, b].join(',');
          colores.set(clave, (colores.get(clave) || 0) + 1);
          const luz = brilla(regla, r, g, b) ? 1 : 0; encendidas += luz;
          vs.forEach((v, k) => {
            pos.getElement(v, a); P.set(a, (t + k) * 3);
            if (nor) { nor.getElement(v, a); N.set(a, (t + k) * 3); }
            C.set([lin(r) * base[0], lin(g) * base[1], lin(b) * base[2]], (t + k) * 3);
            G[t + k] = luz;
          });
          tris++;
        }
        const prim = destino.createPrimitive().setMaterial(material)
          .setAttribute('POSITION', destino.createAccessor().setType('VEC3').setArray(P).setBuffer(buffer))
          .setAttribute('NORMAL', destino.createAccessor().setType('VEC3').setArray(N).setBuffer(buffer))
          .setAttribute('COLOR_0', destino.createAccessor().setType('VEC3').setArray(C).setBuffer(buffer))
          .setAttribute('_GLOW', destino.createAccessor().setType('SCALAR').setArray(G).setBuffer(buffer));
        m2.addPrimitive(prim);
      }
      n.setMesh(m2);
    }
    for (const h of nodoOrigen.listChildren()) copia(h, n);
  };
  const escOrigen = raiz.getDefaultScene() || raiz.listScenes()[0];
  for (const h of escOrigen.listChildren()) copia(h, grupo);
  resumen.push(`${nombre.padEnd(15)} ${String(tris).padStart(5)} triángulos, ${String(encendidas).padStart(4)} encendidos, ${colores.size} colores`);
  if (LISTA) console.log(nombre, [...colores.entries()].sort((x, y) => y[1] - x[1]).map(([c, n]) => `${c}${brilla(regla, ...c.split(',').map(Number)) ? '*' : ''}×${n}`).join('  '));
}

// Soldar vertices repetidos y guardar posiciones, normales y colores en enteros:
// el fichero queda en la cuarta parte y GLTFLoader lo abre sin nada mas.
destino.createExtension(KHRMeshQuantization).setRequired(true);
await destino.transform(
  weld(),
  quantize({ quantizePosition: 14, quantizeNormal: 8, quantizeColor: 8, quantizeGeneric: 8 }),
  prune(),
);
fs.mkdirSync(path.dirname(SALIDA), { recursive: true });
await new NodeIO().registerExtensions([KHRMeshQuantization]).write(SALIDA, destino);
console.log(resumen.join('\n'));
console.log(`\n${SALIDA}: ${(fs.statSync(SALIDA).size / 1024).toFixed(1)} KB, ${Object.keys(MODELOS).length} modelos, sin texturas.`);
