// La lamina «recorrido»: una maqueta 3D nocturna que se explora tocando.
//
// DECISION DE DAVID DEL 25/12/2026. Mando cuatro reels como referencia: una web
// inmersiva, un tren que se recorre vagon a vagon («elige tu vagon»), un juego
// hecho con Unreal y otro que pedia usar tres herramientas: Playwright para ver
// lo que se construye, las Three.js Skills de CloudAI-X y los modelos de Kenney.
// Unreal no sale a una web; lo que si corre en el movil, dentro de la pagina y
// sin servidor, es WebGL. Esto es eso: three.js r188, modelos de Kenney (CC0) y
// las reglas de esas skills (Timer en lugar de Clock, PCFShadowMap, sombras
// congeladas en escena estatica, bloom con renderer.setEffects, relleno con
// RoomEnvironment, tope de densidad de pixeles).
//
// El patron es el del reel del tren: vista general desde arriba, se toca una
// parada, la camara entra, se pasa a las vecinas y se vuelve a la vista general.
//
// NO se carga nunca al abrir la pagina. grafico.py lo importa solo cuando la
// lamina entra en pantalla y solo si el lector no ha pedido reducir movimiento.
// Si algo falla (sin WebGL, sin red), la lamina se queda con su lista de texto.
//
// Se empaqueta con `npm run construye` en lib/escena.min.js. Los modelos salen
// de hornea.mjs.
import {
  ACESFilmicToneMapping, BoxGeometry, BufferGeometry, Color, ConeGeometry,
  CylinderGeometry, DirectionalLight, DoubleSide, ExtrudeGeometry, IcosahedronGeometry, Float32BufferAttribute, Fog, Group,
  HalfFloatType, HemisphereLight, Mesh, MeshBasicMaterial, MeshStandardMaterial, PCFShadowMap,
  PerspectiveCamera, PMREMGenerator, PointLight, Raycaster, RingGeometry, Scene, Shape,
  SphereGeometry, Timer, TorusGeometry, Vector2, Vector3, WebGLRenderer,
} from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';

const FONDO = 0x0a1626;
const ORO = new Color().setRGB(1.0, 0.74, 0.36);

// Las piezas que puede pedir una parada. grafico.py tiene la misma lista y aborta
// si contenido.py pide una que no existe.
export const PIEZAS = ['sede', 'internet', 'controlador', 'tienda', 'institucion', 'empresa', 'fabrica', 'plaza'];

const suave = (k) => (k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2);

// Las paradas van en anillo, mirando hacia fuera, alrededor de una plaza. Asi la
// camara puede ponerse delante de cualquiera sin que otra se le cruce, y pasar de
// una a otra es dar la vuelta a la manzana. La primera queda arriba a la izquierda
// y el orden sigue las agujas del reloj.
function anillo(n) {
  const R = Math.max(2.5, 2.3 / (2 * Math.sin(Math.PI / n)) + 1.4);
  const paso = (Math.PI * 2) / n;
  const out = [];
  for (let i = 0; i < n; i++) {
    const a = (Math.PI * 4) / 3 - i * paso;
    out.push({ a, p: new Vector3(Math.sin(a) * R, 0, Math.cos(a) * R) });
  }
  out.R = R;
  return out;
}

export async function monta(cont, datos, opc = {}) {
  const hueco = cont.querySelector('.rec-lienzo');
  const chapas = cont.querySelector('.rec-chapas');
  const paradas = datos.paradas;
  const N = paradas.length;

  // Los modelos, lo primero: si no llegan, no se ha creado nada que haya que deshacer
  const gltf = await new GLTFLoader().loadAsync(datos.modelos);

  let renderer;
  let conBrillo = true;
  try {
    renderer = new WebGLRenderer({ antialias: true, powerPreference: 'high-performance', outputBufferType: HalfFloatType });
  } catch (e) {
    conBrillo = false;
    renderer = new WebGLRenderer({ antialias: true });
  }
  const dpr = Math.min(window.devicePixelRatio || 1, 2);
  renderer.setPixelRatio(dpr);
  renderer.toneMapping = ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = PCFShadowMap;
  const lienzo = renderer.domElement;
  lienzo.setAttribute('aria-hidden', 'true');
  hueco.appendChild(lienzo);

  const escena = new Scene();
  escena.background = new Color(FONDO);
  escena.fog = new Fog(FONDO, 16, 34);
  const pmrem = new PMREMGenerator(renderer);
  escena.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  escena.environmentIntensity = 0.2;
  pmrem.dispose();

  const camara = new PerspectiveCamera(30, 1, 0.1, 80);

  // ── luces: luna fria con sombra, relleno de cielo y un foco calido que sigue a la parada
  escena.add(new HemisphereLight(0x8fb1ff, 0x0a1220, 0.5));
  const luna = new DirectionalLight(0xc3d6ff, 2.1);
  luna.position.set(-7, 11, 5);
  luna.castShadow = true;
  luna.shadow.mapSize.set(1024, 1024);
  luna.shadow.normalBias = 0.02;
  luna.shadow.bias = -0.0002;
  escena.add(luna);
  const foco = new PointLight(0xffc27a, 0, 7.5, 2);
  escena.add(foco);

  // ── material de los modelos: color por vertice y ventanas que se encienden
  const brillo = { value: 1.25 };
  function pintura(tinte, luz = [1.0, 0.66, 0.30], fuerza = 1) {
    const m = new MeshStandardMaterial({ vertexColors: true, flatShading: true, roughness: 0.82, metalness: 0 });
    if (tinte) m.color.set(tinte);
    m.onBeforeCompile = (sh) => {
      sh.uniforms.uBrillo = brillo;
      sh.uniforms.uLuz = { value: new Color().setRGB(luz[0] * fuerza, luz[1] * fuerza, luz[2] * fuerza) };
      sh.vertexShader = sh.vertexShader
        .replace('#include <common>', '#include <common>\nattribute float _glow;\nvarying float vLuz;')
        .replace('#include <begin_vertex>', '#include <begin_vertex>\nvLuz = _glow;');
      sh.fragmentShader = sh.fragmentShader
        .replace('#include <common>', '#include <common>\nvarying float vLuz;\nuniform float uBrillo;\nuniform vec3 uLuz;')
        .replace('#include <emissivemap_fragment>',
          '#include <emissivemap_fragment>\ntotalEmissiveRadiance += uLuz * vLuz * uBrillo;');
    };
    return m;
  }
  const mat = pintura();
  const matAzul = pintura(0x6f8dff);
  const matAgua = pintura(null, [0.25, 0.62, 1.0], 0.45); // el agua de la fuente brilla en frio y poco

  const biblio = {};
  for (const g of gltf.scene.children) biblio[g.name] = g;

  function pon(padre, nombre, o = {}) {
    const g = biblio[nombre].clone(true);
    g.traverse((m) => {
      if (!m.isMesh) return;
      m.material = o.tinte ? matAzul : nombre === 'fuente' ? matAgua : mat;
      m.castShadow = o.sombra !== false;
      m.receiveShadow = true;
    });
    const s = o.s || 1;
    g.scale.setScalar(s);
    g.position.set(o.x || 0, o.y || 0, o.z || 0);
    g.rotation.y = o.ry || 0;
    padre.add(g);
    return g;
  }

  const luzMat = (hex, fuerza) => {
    const c = new Color(hex);
    return new MeshBasicMaterial({ color: c.multiplyScalar(fuerza) });
  };
  const oscuro = new MeshStandardMaterial({ color: 0x1b2a41, roughness: 0.7, metalness: 0.1 });
  const vivos = []; // cosas que se mueven: (t) => void

  function caja(padre, w, h, d, x, y, z, material) {
    const m = new Mesh(new BoxGeometry(w, h, d), material);
    m.position.set(x, y, z); m.castShadow = true; m.receiveShadow = true; padre.add(m);
    return m;
  }

  // La nube y el humo van hechos a mano: la nube de Kenney es un bloque de plataformas
  // y, vista de lejos, no se lee como nube.
  const matNube = new MeshStandardMaterial({ color: 0xdfe9ff, flatShading: true, roughness: 0.9, emissive: 0x5d8fe0, emissiveIntensity: 0.35 });
  function nubeDe(padre, s) {
    const n = new Group();
    [[0, 0, 0, 0.42], [0.42, -0.05, 0.05, 0.3], [-0.42, -0.06, -0.04, 0.32], [0.14, 0.2, -0.08, 0.3], [-0.16, 0.14, 0.12, 0.26]].forEach(([x, y, z, r]) => {
      const m = new Mesh(new IcosahedronGeometry(r, 1), matNube);
      m.position.set(x, y, z); n.add(m);
    });
    n.scale.setScalar(s); padre.add(n);
    return n;
  }

  const PIEZA = {
    sede(g) {
      pon(g, 'edificio-b', { s: 1.45, ry: -0.35 });
      const baliza = new Mesh(new SphereGeometry(0.07, 12, 8), luzMat(0xff3b30, 2.4));
      baliza.position.set(0.02, 2.62, -0.2); g.add(baliza);
      const mastil = new Mesh(new CylinderGeometry(0.015, 0.02, 0.5, 6), oscuro);
      mastil.position.set(0.02, 2.36, -0.2); g.add(mastil);
      vivos.push((t) => { baliza.visible = (t * 1.4) % 1 < 0.6; });
    },
    internet(g) {
      const nube = nubeDe(g, 1.35);
      const aro = new Mesh(new TorusGeometry(0.95, 0.012, 6, 48), luzMat(0x58c7ff, 1.3));
      aro.rotation.x = Math.PI / 2; aro.position.y = 0.09; g.add(aro);
      const puntos = [];
      for (let k = 0; k < 5; k++) {
        const p = new Mesh(new SphereGeometry(0.045, 8, 6), luzMat(0x7fd6ff, 1.8));
        g.add(p); puntos.push(p);
      }
      vivos.push((t) => {
        nube.position.y = 1.25 + Math.sin(t * 1.1) * 0.07;
        puntos.forEach((p, k) => {
          const a = t * 0.9 + (k * Math.PI * 2) / 5;
          p.position.set(Math.cos(a) * 0.95, 0.5 + Math.sin(t * 1.7 + k) * 0.28, Math.sin(a) * 0.95);
        });
      });
    },
    controlador(g) {
      pon(g, 'garaje', { s: 1.45, x: -0.2, z: -0.25, ry: 0 });
      caja(g, 0.36, 0.66, 0.24, 0.78, 0.33, 0.62, oscuro);
      const pantalla = new Mesh(new BoxGeometry(0.24, 0.17, 0.02), luzMat(0xff5a36, 1.6));
      pantalla.position.set(0.78, 0.47, 0.75); g.add(pantalla);
      const piloto = new Mesh(new SphereGeometry(0.03, 8, 6), luzMat(0x4dff9a, 1.6));
      piloto.position.set(0.68, 0.24, 0.75); g.add(piloto);
      vivos.push((t) => { pantalla.material.color.setRGB(1.9, 0.25 + 0.45 * Math.sin(t * 3) ** 2, 0.12); });
    },
    tienda(g) {
      pon(g, 'edificio-d', { s: 1.5, x: -0.3, z: -0.2 });
      pon(g, 'camion', { s: 0.3, x: 0.82, z: 0.5, ry: 0.5 });
      for (let k = 0; k < 2; k++) {
        caja(g, 0.42, 0.34, 0.2, -0.62 + k * 0.5, 0.17, 0.82, oscuro);
        const frio = new Mesh(new BoxGeometry(0.34, 0.22, 0.02), luzMat(0x4fd8ff, 1.4));
        frio.position.set(-0.62 + k * 0.5, 0.19, 0.93); g.add(frio);
        vivos.push((t) => { let a = 0.5 + 0.5 * Math.sin(t * 1.6 + k * 1.7); a = a * a * (3 - 2 * a); a = a * a * (3 - 2 * a); frio.material.color.setRGB(0.2 + 1.6 * a, 1.15 - 0.9 * a, 1.6 - 1.45 * a); });
      }
    },
    institucion(g) {
      pon(g, 'edificio-c', { s: 1.42, x: -0.15, z: -0.15 });
      for (let k = 0; k < 3; k++) caja(g, 1.9 - k * 0.22, 0.07, 0.3, -0.15, 0.035 + k * 0.07, 0.86 - k * 0.1, oscuro);
      pon(g, 'bandera', { s: 1.05, x: 0.9, z: 0.55, ry: Math.PI / 2, tinte: true });
    },
    empresa(g) {
      pon(g, 'edificio-a', { s: 1.5, ry: 0.2 });
      const f = new Shape();
      f.moveTo(0, 0.34); f.lineTo(0.27, 0.24); f.lineTo(0.27, -0.02);
      f.quadraticCurveTo(0.24, -0.26, 0, -0.38); f.quadraticCurveTo(-0.24, -0.26, -0.27, -0.02);
      f.lineTo(-0.27, 0.24); f.closePath();
      const escudo = new Mesh(new ExtrudeGeometry(f, { depth: 0.07, bevelEnabled: false }),
        new MeshStandardMaterial({ color: 0xe3c27a, roughness: 0.35, metalness: 0.7, emissive: 0xe3a040, emissiveIntensity: 0.55 }));
      escudo.position.set(0, 2.0, 0); escudo.scale.setScalar(0.8); g.add(escudo);
      vivos.push((t) => { escudo.rotation.y = t * 0.8; escudo.position.y = 2.0 + Math.sin(t * 1.3) * 0.05; });
    },
    fabrica(g) {
      pon(g, 'garaje', { s: 1.5, x: -0.15 });
      for (let k = 0; k < 2; k++) {
        const ch = new Mesh(new CylinderGeometry(0.11, 0.14, 1.5 + k * 0.3, 10), oscuro);
        ch.position.set(0.5 + k * 0.34, 0.75 + k * 0.15, -0.5); ch.castShadow = true; g.add(ch);
      }
      const humo = nubeDe(g, 0.5); humo.position.set(0.66, 1.9, -0.5);
      vivos.push((t) => { humo.position.y = 1.9 + ((t * 0.18) % 0.5); humo.scale.setScalar(0.5 + ((t * 0.18) % 0.5) * 0.4); });
    },
    plaza(g) {
      pon(g, 'fuente', { s: 1.5 });
      pon(g, 'arboles', { s: 0.75, x: -0.78, z: -0.72 });
    },
  };

  // ── suelo, parcelas y ruta
  const sitio = anillo(N);
  const R = sitio.R;
  const pos = sitio.map((x) => x.p);
  const radio = R + 2.45;
  const suelo = new Mesh(new CylinderGeometry(radio, radio * 1.03, 0.4, 64),
    new MeshStandardMaterial({ color: 0x0f1d33, roughness: 0.95 }));
  suelo.position.y = -0.2; suelo.receiveShadow = true; escena.add(suelo);
  const borde = new Mesh(new TorusGeometry(radio, 0.012, 6, 96), luzMat(0x5f7396, 0.5));
  borde.rotation.x = Math.PI / 2; borde.position.y = 0.01; escena.add(borde);

  const losa = new MeshStandardMaterial({ color: 0x1a2c47, roughness: 0.9 });
  const grupos = [], aros = [], cajasToque = [];
  paradas.forEach((pa, i) => {
    const g = new Group();
    g.position.copy(pos[i]);
    g.rotation.y = sitio[i].a; // de cara hacia fuera
    caja(g, 2.3, 0.08, 2.3, 0, 0.04, 0, losa).castShadow = false;
    const interior = new Group(); interior.position.y = 0.08; g.add(interior);
    (PIEZA[pa.pieza] || PIEZA.empresa)(interior);
    const aro = new Mesh(new RingGeometry(1.5, 1.545, 64), new MeshBasicMaterial({ color: ORO.clone().multiplyScalar(1.15), transparent: true, opacity: 0 }));
    aro.rotation.x = -Math.PI / 2; aro.position.y = 0.03; g.add(aro); aros.push(aro);
    // farolas: dos por parcela, solo la luz (el brillo las hace farola)
    for (const sx of [-1, 1]) {
      const poste = new Mesh(new CylinderGeometry(0.018, 0.024, 0.62, 6), oscuro);
      poste.position.set(sx * 1.08, 0.39, 1.08); g.add(poste);
      const luz = new Mesh(new SphereGeometry(0.05, 10, 8), luzMat(0xffc27a, 1.5));
      luz.position.set(sx * 1.08, 0.72, 1.08); g.add(luz);
    }
    const toque = new Mesh(new BoxGeometry(2.4, 3, 2.4), new MeshBasicMaterial());
    toque.position.set(0, 1.5, 0); toque.visible = false; toque.userData.i = i; g.add(toque); cajasToque.push(toque);
    escena.add(g); grupos.push(g);
  });

  // la plaza del centro y un parque en el hueco entre la ultima parada y la primera
  pon(escena, 'fuente', { s: N <= 3 ? 1.15 : 1.6 });
  if (N >= 5) for (let k = 0; k < 3; k++) {
    const a = 0.5 + (k * Math.PI * 2) / 3;
    pon(escena, 'arboles', { s: 0.8, x: Math.sin(a) * 1.5, z: Math.cos(a) * 1.5, ry: a });
  }
  const hueco0 = sitio[0].a + Math.PI / N;
  pon(escena, 'arboles', { s: 1.2, x: Math.sin(hueco0) * (R + 0.9), z: Math.cos(hueco0) * (R + 0.9), ry: hueco0 });

  // la ruta: un arco dorado por fuera, de la primera parada a la ultima, con pulsos que lo recorren
  const Rr = R + 1.62, a0 = sitio[0].a + 0.3, a1 = sitio[N - 1].a - 0.3;
  const enRuta = (k, o) => { const a = a0 + (a1 - a0) * k; return o.set(Math.sin(a) * Rr, 0.05, Math.cos(a) * Rr); };
  const M = 160, vs = [], idx = [];
  const pt = new Vector3();
  for (let k = 0; k <= M; k++) {
    const a = a0 + ((a1 - a0) * k) / M;
    for (const r of [Rr + 0.055, Rr - 0.055]) vs.push(Math.sin(a) * r, 0.05, Math.cos(a) * r);
    if (k < M) { const o = k * 2; idx.push(o, o + 1, o + 2, o + 1, o + 3, o + 2); }
  }
  const geoRuta = new BufferGeometry();
  geoRuta.setAttribute('position', new Float32BufferAttribute(vs, 3));
  geoRuta.setIndex(idx);
  escena.add(new Mesh(geoRuta, new MeshBasicMaterial({ color: ORO.clone().multiplyScalar(0.95), side: DoubleSide })));
  const pulsos = [];
  for (let k = 0; k < 3; k++) {
    const p = new Mesh(new SphereGeometry(0.075, 12, 8), luzMat(0xffe2a8, 2.2));
    escena.add(p); pulsos.push(p);
  }
  // punta de flecha al final: dice hacia donde va el relato
  const geoPunta = new ConeGeometry(0.17, 0.36, 3);
  geoPunta.rotateX(Math.PI / 2); // la punta mira a +Z, que es hacia donde apunta lookAt
  const punta = new Mesh(geoPunta, luzMat(0xe3c27a, 1.1));
  enRuta(1, pt); punta.position.set(pt.x, 0.07, pt.z);
  enRuta(1.03, pt); punta.lookAt(pt.x, 0.07, pt.z);
  escena.add(punta);

  // sombras: la maqueta no se mueve, asi que se calculan una vez
  const sc = luna.shadow.camera;
  sc.left = -radio; sc.right = radio; sc.top = radio; sc.bottom = -radio; sc.near = 1; sc.far = 40;
  sc.updateProjectionMatrix();
  luna.shadow.autoUpdate = false;
  luna.shadow.needsUpdate = true;

  if (conBrillo) {
    try {
      renderer.setEffects([new UnrealBloomPass(new Vector2(256, 256), 0.32, 0.5, 1.0)]);
    } catch (e) { conBrillo = false; }
  }

  // ── chapas con el numero de cada parada, en HTML encima del lienzo
  const botones = paradas.map((pa, i) => {
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'rec-ch'; b.textContent = String(i + 1);
    b.setAttribute('aria-label', 'Parada ' + (i + 1) + ': ' + pa.nombre);
    b.addEventListener('click', (e) => { e.stopPropagation(); opc.alElegir && opc.alElegir(i); });
    chapas.appendChild(b);
    return b;
  });

  // ── camara, en polares alrededor de la plaza: ir de una parada a otra es rodearla
  const vista = { a: 0, r: 1, y: 1, ma: 0, mr: 0, my: 0 };
  const desde = { ...vista }, hasta = { ...vista };
  let t0 = -1, dur = 1.25, actual = -1, ancho = 1, alto = 1;

  function encuadre(i, o) {
    const aspecto = ancho / alto;
    if (i < 0) {
      const fv = (camara.fov * Math.PI) / 180, fh = 2 * Math.atan(Math.tan(fv / 2) * aspecto);
      const d = (radio * 0.9) / Math.sin(Math.min(fv, fh) / 2), el = 0.74;
      o.a = 0.42; o.r = d * Math.cos(el); o.y = 0.3 + d * Math.sin(el);
      o.ma = o.a; o.mr = 0; o.my = 0.3;
    } else {
      o.a = sitio[i].a + 0.36; o.r = R + (aspecto < 1.25 ? 7.3 : 6.4); o.y = 3.2;
      o.ma = sitio[i].a; o.mr = R + 0.25; o.my = 1.05;
    }
  }
  const corto = (a, b) => { let d = (b - a) % (Math.PI * 2); if (d > Math.PI) d -= Math.PI * 2; if (d < -Math.PI) d += Math.PI * 2; return a + d; };

  function ve(i, alInstante) {
    actual = i;
    Object.assign(desde, vista);
    encuadre(i, hasta);
    if (desde.mr < 0.01) desde.ma = hasta.ma; // desde el centro, cualquier angulo vale: se evita un giro inutil
    if (hasta.mr < 0.01) hasta.ma = desde.ma;
    hasta.a = corto(desde.a, hasta.a); hasta.ma = corto(desde.ma, hasta.ma);
    if (alInstante) { Object.assign(vista, hasta); t0 = -1; } else { t0 = reloj.getElapsed(); }
    botones.forEach((b, k) => b.classList.toggle('sel', k === i));
    cont.classList.toggle('rec-dentro', i >= 0);
  }

  const reloj = new Timer();
  reloj.connect(document);
  const v3 = new Vector3();
  let cuadro = 0, activo = false, roto = false;

  function pinta(forzar) {
    reloj.update();
    const t = reloj.getElapsed();
    const moviendo = t0 >= 0;
    cuadro++;
    if (forzar !== true && !moviendo && cuadro % 2) return; // en reposo, a media cadencia
    if (moviendo) {
      const k = Math.min(1, (t - t0) / dur), e = suave(k);
      for (const c of ['a', 'r', 'y', 'ma', 'mr', 'my']) vista[c] = desde[c] + (hasta[c] - desde[c]) * e;
      if (k >= 1) { t0 = -1; Object.assign(vista, hasta); opc.alLlegar && opc.alLlegar(actual); }
    }
    // respiracion: un vaiven lento alrededor de lo que se mira; a mitad de un viaje la camara se levanta un poco
    const kk = moviendo ? Math.min(1, (t - t0) / dur) : 0;
    const va = vista.a + Math.sin(t * 0.33) * (actual < 0 ? 0.06 : 0.045);
    camara.position.set(Math.sin(va) * vista.r, vista.y + Math.sin(kk * Math.PI) * 0.7, Math.cos(va) * vista.r);
    camara.lookAt(Math.sin(vista.ma) * vista.mr, vista.my, Math.cos(vista.ma) * vista.mr);

    for (const f of vivos) f(t);
    pulsos.forEach((p, k) => { enRuta((t * 0.075 + k / 3) % 1, v3); p.position.set(v3.x, 0.12, v3.z); });
    grupos.forEach((g, k) => { const m = k === actual ? 1.07 : 1; g.scale.setScalar(g.scale.x + (m - g.scale.x) * 0.1); });
    aros.forEach((a, k) => {
      const meta = k === actual ? 0.95 : 0;
      a.material.opacity += (meta - a.material.opacity) * 0.12;
      a.visible = a.material.opacity > 0.02;
    });
    if (actual >= 0) { const q = sitio[actual]; foco.position.set(Math.sin(q.a + 0.3) * (R + 2.4), 2.6, Math.cos(q.a + 0.3) * (R + 2.4)); foco.intensity += (9 - foco.intensity) * 0.08; } else { foco.intensity += (0 - foco.intensity) * 0.1; }

    renderer.render(escena, camara);

    // chapas: proyectar la cima de cada parada a la pantalla
    botones.forEach((b, k) => {
      v3.set(pos[k].x, 3.3, pos[k].z).project(camara);
      const fuera = v3.z > 1 || Math.abs(v3.x) > 1.05 || Math.abs(v3.y) > 1.05;
      b.style.display = fuera ? 'none' : '';
      if (!fuera) b.style.transform = 'translate(' + ((v3.x * 0.5 + 0.5) * ancho).toFixed(1) + 'px,' + ((-v3.y * 0.5 + 0.5) * alto).toFixed(1) + 'px) translate(-50%,-50%)';
    });
  }

  function mide() {
    const r = hueco.getBoundingClientRect();
    if (r.width < 8 || r.height < 8) return;
    ancho = r.width; alto = r.height;
    renderer.setSize(ancho, alto, false);
    lienzo.style.width = '100%'; lienzo.style.height = '100%';
    camara.aspect = ancho / alto; camara.updateProjectionMatrix();
    encuadre(actual, hasta);
    if (t0 < 0) Object.assign(vista, hasta);
  }
  const obs = new ResizeObserver(mide);
  obs.observe(hueco);
  mide();
  ve(-1, true);

  // ── tocar una parada en el propio 3D
  const rayo = new Raycaster(), dedo = new Vector2();
  let bajo = null;
  lienzo.addEventListener('pointerdown', (e) => { bajo = [e.clientX, e.clientY]; });
  lienzo.addEventListener('pointerup', (e) => {
    if (!bajo || Math.hypot(e.clientX - bajo[0], e.clientY - bajo[1]) > 10) { bajo = null; return; }
    bajo = null;
    const r = lienzo.getBoundingClientRect();
    dedo.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
    rayo.setFromCamera(dedo, camara);
    const hit = rayo.intersectObjects(cajasToque, false)[0];
    if (hit) opc.alElegir && opc.alElegir(hit.object.userData.i);
    else if (actual >= 0) opc.alElegir && opc.alElegir(-1);
  });
  lienzo.addEventListener('webglcontextlost', (e) => { e.preventDefault(); roto = true; renderer.setAnimationLoop(null); opc.alFallar && opc.alFallar(); });

  // compilar los programas antes del primer cuadro, para que no haya tiron al entrar
  try { await renderer.compileAsync(escena, camara); } catch (e) { /* sigue sin precompilar */ }
  pinta(true);

  return {
    paradas: N,
    conBrillo,
    ve,
    actual: () => actual,
    activa(si) {
      if (roto || si === activo) return;
      activo = si;
      renderer.setAnimationLoop(si ? pinta : null);
    },
    // Lo que cuesta un cuadro, sumando todas las pasadas (sombra, escena y brillo)
    info() {
      renderer.info.autoReset = false; renderer.info.reset(); luna.shadow.needsUpdate = true; pinta(true);
      const r = { llamadas: renderer.info.render.calls, triangulos: renderer.info.render.triangles, geometrias: renderer.info.memory.geometries, texturas: renderer.info.memory.textures, cuadros: cuadro, activo };
      renderer.info.autoReset = true;
      return r;
    },
    cuadros: () => cuadro,
    destruye() {
      renderer.setAnimationLoop(null); obs.disconnect(); reloj.dispose();
      escena.traverse((o) => { if (o.geometry) o.geometry.dispose(); if (o.material) [].concat(o.material).forEach((m) => m.dispose()); });
      renderer.dispose(); lienzo.remove(); botones.forEach((b) => b.remove());
    },
  };
}
