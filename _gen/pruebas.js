// Batería de pruebas de la web generada. node pruebas.js <baseUrl> <fichero.html> <idAsuntoConHistoria|->
const { chromium } = require('playwright');
const [base, fich, AID = '-'] = process.argv.slice(2);
const R = []; let rojo = 0;
function ok(nombre, cond, extra = '') { R.push((cond ? 'OK   ' : 'ROJO ') + nombre + (extra ? '  [' + extra + ']' : '')); if (!cond) rojo++; }
(async () => {
  // Con PRUEBAS_PROXY se puede probar contra la web publicada desde un entorno que sale por un proxy
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'], ...(process.env.PRUEBAS_PROXY ? { proxy: { server: process.env.PRUEBAS_PROXY } } : {}) });
  for (const [w, h, movil] of [[380, 820, true], [1280, 900, false]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, isMobile: movil, hasTouch: movil });
    const p = await ctx.newPage(); const errs = [];
    p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    p.on('pageerror', e => errs.push('PAGEERROR ' + e.message));
    const T = s => `${w}px ${s}`;
    await p.goto(`${base}/${fich}`, { waitUntil: 'load' }); await p.waitForTimeout(600);
    ok(T('portada visible'), await p.evaluate(() => !document.getElementById('t-portada').hidden));
    ok(T('sin desbordamiento horizontal en portada'), await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    // pie: proxima edicion calculada
    const pie = await p.evaluate(() => { const f = [...document.querySelectorAll('footer p')].map(x => x.textContent).find(t => t.includes('Próxima edición')); return f || ''; });
    ok(T('pie con la próxima edición calculada'), /lunes \d+ de \w+ de 20\d\d/.test(pie) && !pie.includes('17 de agosto'), pie.trim());
    // ── incidentes
    await p.evaluate(() => go('incidentes')); await p.waitForTimeout(300);
    ok(T('sección de incidentes activada'), await p.evaluate(() => !document.getElementById('t-incidentes').hidden));
    for (const id of ['b-sec', 'b-tip', 'b-vec', 'b-niv', 'b-fec']) {
      await p.click('#' + id); await p.waitForTimeout(120);
      const ab = await p.evaluate(i => { const pop = document.getElementById(i.replace('b-', 'p-')); return pop && !pop.hidden; }, id);
      await p.keyboard.press('Escape'); await p.waitForTimeout(80);
      await p.evaluate(i => { const pop = document.getElementById(i.replace('b-', 'p-')); if (pop && !pop.hidden) document.getElementById(i).click(); }, id);
      ok(T('desplegable ' + id + ' responde'), ab);
    }
    const cuenta = async () => p.evaluate(() => {
      const vis = e => !e.hasAttribute('data-oculto') && !e.hidden;
      const f = [...document.querySelectorAll('#lista-inc .inc')].filter(vis).length;
      const t = [...document.querySelectorAll('tr[data-inc]')].filter(vis).length;
      const txt = document.getElementById('cuenta').textContent; const m = txt.match(/^(\d+)/);
      return { f, t, txt, n: m ? +m[1] : -1, total: document.querySelectorAll('[data-inc]').length };
    });
    let c0 = await cuenta();
    ok(T('contador inicial cuadra'), c0.f + c0.t === c0.n, JSON.stringify(c0));
    // filtro por sector: el primero disponible
    await p.click('#b-sec'); await p.waitForTimeout(100);
    const sec = await p.evaluate(() => { const o = document.querySelector('#p-sec .opt'); o.click(); return o.dataset.v; });
    await p.waitForTimeout(200);
    let c1 = await cuenta();
    const coh = await p.evaluate(s => [...document.querySelectorAll('[data-inc]')].every(e => (e.hasAttribute('data-oculto') || e.hidden) === (e.dataset.sector !== s) || e.hasAttribute('data-oculto') || e.hidden), sec);
    ok(T('filtro de sector: fichas y filas se ocultan a la vez y el contador cuadra'), c1.f + c1.t === c1.n && c1.n <= c0.n && coh, sec + ' ' + JSON.stringify(c1));
    await p.evaluate(() => { const l = document.getElementById('limpiar'); if (l && !l.hidden) l.click(); }); await p.waitForTimeout(200);
    // todo el historico
    await p.evaluate(() => { const pop = document.getElementById('p-fec'); if (pop.hidden) document.getElementById('b-fec').click(); });
    await p.waitForTimeout(100);
    await p.evaluate(() => document.querySelector('.per[data-p="all"]').click());
    await p.waitForFunction(() => document.querySelectorAll('[data-inc]').length > 100, null, { timeout: 15000 }).catch(() => {});
    await p.waitForTimeout(700);
    const hist = await p.evaluate(() => {
      const asc = sel => { const a = [...document.querySelectorAll(sel)].map(e => +e.dataset.ord); return a.every((x, i) => i === 0 || a[i - 1] <= x); };
      const errAv = document.getElementById('hidra-err');
      return { total: document.querySelectorAll('[data-inc]').length, decl: (typeof TOT_INC !== 'undefined' ? TOT_INC : -1), fichasAsc: asc('#lista-inc .inc'), filasAsc: asc('tr[data-inc]'), err: errAv && !errAv.hidden,
        sinProcesar: [...document.querySelectorAll('#lista-inc .inc')].filter(e => !e.getAttribute('data-pt')).length };
    });
    ok(T('todo el histórico carga el registro entero'), hist.total === hist.decl && !hist.err, JSON.stringify(hist));
    ok(T('data-ord ascendente en fichas y en filas'), hist.fichasAsc && hist.filasAsc);
    if (movil) ok(T('las fichas hidratadas también se ponen en puntos y se pliegan'), hist.sinProcesar === 0, 'sin procesar: ' + hist.sinProcesar);
    let c2 = await cuenta();
    ok(T('contador con todo el histórico cuadra'), c2.f + c2.t === c2.n, JSON.stringify(c2));
    ok(T('sin desbordamiento horizontal en incidentes'), await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    // ficha: preguntas con signos y plegado
    const fch = await p.evaluate(() => {
      const f = document.querySelector('#lista-inc .inc'); const dts = [...f.querySelectorAll('dt')].map(d => d.textContent);
      const bt = f.querySelector('.leer-todo'); const antes = f.classList.contains('plegado');
      if (bt) bt.click(); const desp = f.classList.contains('plegado'); if (bt) bt.click();
      return { dts, hayBoton: !!bt, antes, desp, det: !!document.querySelector('.act-l details') };
    });
    ok(T('ficha: los cuatro encabezados son preguntas con sus dos signos'), fch.dts.length >= 4 && fch.dts.every(t => /^¿.+\?$/.test(t.trim())), fch.dts.join(' | '));
    if (movil) ok(T('ficha: se pliega y se despliega'), fch.hayBoton && fch.antes && !fch.desp);
    ok(T('historial antiguo plegado en <details>'), fch.det);
    // enlace profundo a una ficha
    await p.goto(`${base}/${fich}#i-refrigeracion`, { waitUntil: 'load' }); await p.waitForTimeout(700);
    const dl = await p.evaluate(() => { const e = document.getElementById('i-refrigeracion'); if (!e) return { hay: false };
      const r = e.getBoundingClientRect(); return { hay: true, tab: !document.getElementById('t-incidentes').hidden, top: Math.round(r.top), hoy: !!e.querySelector('.hoy') }; });
    ok(T('enlace #i-refrigeracion abre incidentes y lleva a la ficha'), dl.hay && dl.tab && dl.top < 400 && dl.top > -50, JSON.stringify(dl));
    ok(T('la ficha de la campaña lleva «¿Dónde está hoy?»'), dl.hoy);
    // ── asunto con historia
    if (AID !== '-') {
      await p.goto(`${base}/${fich}#a-${AID}`, { waitUntil: 'load' }); await p.waitForTimeout(800);
      const hs = '#h-' + AID;
      const e0 = await p.evaluate(s => { const h = document.querySelector(s); if (!h) return null; return { js: h.classList.contains('js'), n: +h.dataset.n, on: h.querySelectorAll('.lam.on').length, c: h.querySelector('.hist-c').textContent, prevDis: h.querySelector('.prev').disabled }; }, hs);
      ok(T('historia montada'), e0 && e0.js && e0.on === 1 && e0.c.startsWith('1 /') && e0.prevDis, JSON.stringify(e0));
      await p.click(hs + ' .next'); await p.click(hs + ' .next'); await p.waitForTimeout(200);
      let c = await p.evaluate(s => document.querySelector(s + ' .hist-c').textContent, hs);
      ok(T('historia: el botón siguiente avanza'), c.startsWith('3 /'), c);
      await p.click(hs + ' .prev'); c = await p.evaluate(s => document.querySelector(s + ' .hist-c').textContent, hs);
      ok(T('historia: el botón anterior retrocede'), c.startsWith('2 /'), c);
      await p.focus(hs); await p.keyboard.press('ArrowRight'); c = await p.evaluate(s => document.querySelector(s + ' .hist-c').textContent, hs);
      ok(T('historia: flecha del teclado'), c.startsWith('3 /'), c);
      // tocar la mitad derecha de la lamina avanza
      const box = await (await p.$(hs + ' .hist-esc')).boundingBox();
      await p.mouse.click(box.x + box.width * 0.85, box.y + box.height * 0.5); await p.waitForTimeout(150);
      c = await p.evaluate(s => document.querySelector(s + ' .hist-c').textContent, hs);
      ok(T('historia: tocar a la derecha avanza'), c.startsWith('4 /'), c);
      // hasta el mapa y tocar un pais
      const idxMapa = await p.evaluate(s => [...document.querySelectorAll(s + ' .lam')].findIndex(l => l.classList.contains('lam-mapa')), hs);
      if (idxMapa >= 0) {
        const cur = +c.split(' ')[0] - 1; for (let k = cur; k < idxMapa; k++) await p.click(hs + ' .next');
        await p.waitForTimeout(200);
        const antes = await p.evaluate(s => document.querySelector(s + ' .mapa-n').textContent, hs);
        await p.click(hs + ' .lam-mapa button.pa.b'); await p.waitForTimeout(120);
        const m = await p.evaluate(s => ({ nota: document.querySelector(s + ' .mapa-n').textContent, c: document.querySelector(s + ' .hist-c').textContent }), hs);
        ok(T('mapa: tocar un país cambia la nota y no pasa de lámina'), m.nota !== antes && m.c.startsWith((idxMapa + 1) + ' /'), m.nota.slice(0, 50));
      }
      // ultima lamina: siguiente deshabilitado
      const n = e0.n; for (let k = 0; k < n; k++) await p.click(hs + ' .next', { force: true }).catch(() => {});
      const fin = await p.evaluate(s => ({ c: document.querySelector(s + ' .hist-c').textContent, dis: document.querySelector(s + ' .next').disabled }), hs);
      ok(T('historia: en la última, siguiente deshabilitado'), fin.c.startsWith(n + ' /') && fin.dis, JSON.stringify(fin));
      ok(T('historia: nada se sale de la tarjeta'), await p.evaluate(s => { const h = document.querySelector(s), r = h.getBoundingClientRect(); return [...h.querySelectorAll('.lam.on *')].every(x => { const q = x.getBoundingClientRect(); return q.width === 0 || (q.right <= r.right + 1 && q.left >= r.left - 1); }); }, hs));
      const alto = await p.evaluate(s => Math.round(document.querySelector(s).getBoundingClientRect().height), hs);
      if (movil) ok(T('historia: cabe en la pantalla del móvil'), alto <= 660, alto + ' px');
      // el boton de leer todo sigue pulsable
      if (movil) {
        const lt = await p.evaluate(a => { const art = document.getElementById('a-' + a), bt = art.querySelector('.leer-todo'); if (!bt) return null; bt.scrollIntoView({ block: 'center' }); const r = bt.getBoundingClientRect(); const el = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2); const antes = art.classList.contains('plegado'); bt.click(); return { encima: el === bt, antes, desp: art.classList.contains('plegado'), bloques: [...art.querySelectorAll('h4.ladillo')].map(h => h.textContent) }; }, AID);
        ok(T('«Leer todo el asunto» sigue pulsable y despliega'), lt && lt.antes && !lt.desp, JSON.stringify(lt && lt.bloques));
        ok(T('el asunto trae los cinco bloques en orden'), lt && lt.bloques.join('|') === '¿De dónde viene?|¿Qué ha cambiado?|¿Por qué te importa?|¿Qué hago con esto?|¿Dónde leerlo?', lt && lt.bloques.join('|'));
      }
      // enlace del contexto a la ficha del registro
      await p.goto(`${base}/${fich}#a-${AID}`, { waitUntil: 'load' }); await p.waitForTimeout(600);
      await p.evaluate(a => { const l = document.querySelector('#a-' + a + ' a[href="#i-refrigeracion"]'); l.click(); }, AID); await p.waitForTimeout(600);
      ok(T('el enlace de «¿De dónde viene?» lleva a la ficha del registro'), await p.evaluate(() => !document.getElementById('t-incidentes').hidden && location.hash === '#i-refrigeracion'));
    }
    // ── recorrido: la maqueta 3D
    if (AID !== '-' && await p.evaluate(s => !!document.querySelector(s + ' .rec'), '#h-' + AID)) {
      const hs = '#h-' + AID, rs = hs + ' .rec', lib = [];
      p.on('response', r => { if (/\/lib\//.test(r.url())) lib.push(r.status()); });
      await p.goto(`${base}/${fich}?v=${w}#a-${AID}`, { waitUntil: 'load' }); await p.waitForTimeout(900); // con consulta, para que recargue de verdad
      ok(T('recorrido: el motor 3D no se pide al abrir la página'), lib.length === 0, lib.join(','));
      const idx = await p.evaluate(s => [...document.querySelectorAll(s + ' .lam')].findIndex(l => l.classList.contains('lam-recorrido')), hs);
      for (let k = 0; k < idx; k++) await p.click(hs + ' .next');
      const altoAntes = await p.evaluate(s => Math.round(document.querySelector(s).getBoundingClientRect().height), hs);
      const t0 = Date.now();
      const montado = await p.waitForSelector(rs + '.rec3d', { timeout: 90000 }).then(() => true).catch(() => false);
      ok(T('recorrido: el 3D se monta al llegar a la lámina'), montado && lib.length === 2 && lib.every(x => x === 200), `${Date.now() - t0} ms, respuestas ${lib.join(',')}`);
      if (!montado) { console.log(R.join('\n')); console.log(`\n${R.length} comprobaciones, ${rojo} en rojo. El 3D no se montó y la batería se corta aquí.`); await b.close(); process.exit(1); }
      await p.waitForTimeout(1200);
      await p.evaluate(s => { const r = document.querySelector(s).getBoundingClientRect(); window.scrollBy(0, r.top - 92); }, hs); await p.waitForTimeout(300);
      const e1 = await p.evaluate(s => { const r = document.querySelector(s), c = r.querySelector('canvas'), d = JSON.parse(r.getAttribute('data-rec'));
        return { lienzo: c ? c.getBoundingClientRect().width : 0, chapas: r.querySelectorAll('.rec-ch').length, paradas: d.paradas.length, lista: getComputedStyle(r.querySelector('.rec-lista')).display,
          guia: r.querySelector('.rec-panel span').textContent, actual: r.__rec.actual(), coste: r.__rec.info(), brillo: r.__rec.conBrillo }; }, rs);
      ok(T('recorrido: lienzo, una chapa por parada y la lista de reserva oculta'), e1.lienzo > 250 && e1.chapas === e1.paradas && e1.lista === 'none' && e1.actual === -1, JSON.stringify({ lienzo: Math.round(e1.lienzo), chapas: e1.chapas }));
      ok(T('recorrido: un cuadro cuesta poco'), e1.coste.llamadas < 400 && e1.coste.triangulos < 40000, JSON.stringify(e1.coste) + ' brillo:' + e1.brillo);
      await p.click(rs + ' .rec-pest button[data-k="2"]'); await p.waitForTimeout(1800);
      const e2 = await p.evaluate(s => { const r = document.querySelector(s); return { t: r.querySelector('.rec-panel b').textContent, a: r.__rec.actual(), todo: !r.querySelector('.rec-todo').hidden, sel: r.querySelectorAll('.rec-pest button.sel').length }; }, rs);
      ok(T('recorrido: una pestaña lleva a su parada y cambia el texto'), e2.t.startsWith('3. ') && e2.a === 2 && e2.todo && e2.sel === 1, JSON.stringify(e2));
      await p.click(rs + ' .rec-todo'); await p.waitForTimeout(1800);
      const e3 = await p.evaluate(s => { const r = document.querySelector(s); return { a: r.__rec.actual(), g: r.querySelector('.rec-panel span').textContent, todo: r.querySelector('.rec-todo').hidden }; }, rs);
      ok(T('recorrido: «Toda la cadena» vuelve a la vista general'), e3.a === -1 && e3.g === e1.guia && e3.todo, JSON.stringify(e3));
      // tocar un edificio en el propio 3D: justo debajo de su chapa
      const ch = await p.evaluate(s => { const b = document.querySelectorAll(s + ' .rec-ch')[4].getBoundingClientRect(); return { x: b.left + b.width / 2, y: b.bottom + 30 }; }, rs);
      if (movil) await p.touchscreen.tap(ch.x, ch.y); else await p.mouse.click(ch.x, ch.y);
      await p.waitForTimeout(1800);
      const e4 = await p.evaluate(s => { const r = document.querySelector(s); return { a: r.__rec.actual(), t: r.querySelector('.rec-panel b').textContent, c: document.querySelector(s.replace(' .rec', '') + ' .hist-c').textContent }; }, rs);
      ok(T('recorrido: tocar un edificio de la maqueta lo elige'), e4.a === 4 && e4.t.startsWith('5. '), JSON.stringify(e4));
      ok(T('recorrido: tocar la maqueta no pasa de lámina'), e4.c.startsWith((idx + 1) + ' /'), e4.c);
      await p.click(rs + ' .rec-auto'); await p.waitForTimeout(5400);
      const e5 = await p.evaluate(s => { const r = document.querySelector(s); return { a: r.__rec.actual(), bt: r.querySelector('.rec-auto').textContent }; }, rs);
      await p.click(rs + ' .rec-auto'); await p.waitForTimeout(4700);
      const e6 = await p.evaluate(s => { const r = document.querySelector(s); return { a: r.__rec.actual(), bt: r.querySelector('.rec-auto').textContent }; }, rs);
      ok(T('recorrido: «Ver el recorrido» avanza solo y «Parar» lo detiene'), e5.a === 1 && e5.bt === 'Parar' && e6.a === 1 && e6.bt === 'Ver el recorrido', JSON.stringify([e5, e6]));
      await p.click(hs + ' .next'); await p.waitForTimeout(500);
      const f1 = await p.evaluate(s => document.querySelector(s).__rec.cuadros(), rs); await p.waitForTimeout(700);
      const f2 = await p.evaluate(s => document.querySelector(s).__rec.cuadros(), rs);
      await p.click(hs + ' .prev'); await p.waitForTimeout(800);
      const f3 = await p.evaluate(s => document.querySelector(s).__rec.cuadros(), rs);
      ok(T('recorrido: fuera de su lámina deja de pintar, y al volver sigue'), f2 === f1 && f3 > f2, `${f1} ${f2} ${f3}`);
      const med = await p.evaluate(s => { const h = document.querySelector(s).getBoundingClientRect(); return { alto: Math.round(h.height), scroll: document.documentElement.scrollWidth, ancho: innerWidth }; }, hs);
      ok(T('recorrido: sin desbordamiento' + (movil ? ' y la tarjeta cabe en la pantalla' : '')), med.scroll <= med.ancho && (!movil || med.alto <= 660), JSON.stringify(med));
      ok(T('recorrido: la tarjeta no cambia de alto al montarse el 3D'), med.alto === altoAntes, `${altoAntes} -> ${med.alto}`);
    }
    ok(T('sin errores de consola'), errs.length === 0, errs.slice(0, 3).join(' || '));
    await ctx.close();
  }
  // sin JavaScript: todas las laminas a la vista
  if (AID !== '-') {
    const ctx = await b.newContext({ viewport: { width: 380, height: 820 }, javaScriptEnabled: false });
    const p = await ctx.newPage(); await p.goto(`${base}/${fich}`, { waitUntil: 'load' });
    const html = await p.content();
    ok('sin JavaScript: la historia no depende del guion para existir', html.includes('id="h-' + AID + '"') && !/class="hist js/.test(html));
    if (html.includes('class="rec"')) ok('sin JavaScript: las paradas del recorrido están escritas en la página', /<ol class="rec-lista"><li><b>/.test(html));
    await ctx.close();
    // movimiento reducido
    const ctx2 = await b.newContext({ viewport: { width: 380, height: 820 }, reducedMotion: 'reduce' });
    const p2 = await ctx2.newPage(); await p2.goto(`${base}/${fich}#a-${AID}`, { waitUntil: 'load' }); await p2.waitForTimeout(600);
    const an = await p2.evaluate(a => { const h = document.getElementById('h-' + a); const x = h.querySelector('.lam.on > *'); return { anim: getComputedStyle(x).animationName, vis: getComputedStyle(x).opacity }; }, AID);
    ok('movimiento reducido: la lámina no se anima y se ve', an.anim === 'none' && an.vis === '1', JSON.stringify(an));
    const recSel = '#h-' + AID + ' .rec';
    if (await p2.$(recSel)) {
      const lib2 = []; p2.on('request', r => { if (/\/lib\//.test(r.url())) lib2.push(r.url()); });
      const idx = await p2.evaluate(a => [...document.querySelectorAll('#h-' + a + ' .lam')].findIndex(l => l.classList.contains('lam-recorrido')), AID);
      for (let k = 0; k < idx; k++) await p2.click('#h-' + AID + ' .next');
      await p2.waitForTimeout(2000);
      await p2.click(recSel + ' .rec-pest button[data-k="2"]'); await p2.waitForTimeout(300);
      const q = await p2.evaluate(s => { const r = document.querySelector(s), pl = r.querySelector('.rec-plano'); return { d3: r.classList.contains('rec3d'), plano: pl && getComputedStyle(pl).opacity === '1' && pl.getBoundingClientRect().height > 200, nodos: r.querySelectorAll('.rec-nodo').length, sel: r.querySelectorAll('.rec-nodo.sel').length, t: r.querySelector('.rec-panel b').textContent, alto: Math.round(r.closest('.hist').getBoundingClientRect().height) }; }, recSel);
      ok('movimiento reducido: el motor 3D ni se descarga; queda el plano, y las pestañas funcionan', lib2.length === 0 && !q.d3 && q.plano && q.nodos >= 3 && q.sel === 1 && q.t.startsWith('3. ') && q.alto <= 660, JSON.stringify(q) + ' pedidos:' + lib2.length);
    }
    await ctx2.close();
    // el motor no llega (red caida, fichero borrado): se queda la lista y no rompe nada
    const ctx3 = await b.newContext({ viewport: { width: 380, height: 820 } });
    const p3 = await ctx3.newPage(); const err3 = [];
    p3.on('pageerror', e => err3.push(e.message));
    await p3.route('**/lib/**', r => r.abort());
    await p3.goto(`${base}/${fich}#a-${AID}`, { waitUntil: 'load' }); await p3.waitForTimeout(600);
    if (await p3.$(recSel)) {
      const idx = await p3.evaluate(a => [...document.querySelectorAll('#h-' + a + ' .lam')].findIndex(l => l.classList.contains('lam-recorrido')), AID);
      for (let k = 0; k < idx; k++) await p3.click('#h-' + AID + ' .next');
      await p3.waitForTimeout(2500);
      await p3.evaluate(s => document.querySelector(s + ' .rec-nodo[data-k="3"]').dispatchEvent(new MouseEvent('click', { bubbles: true })), recSel); await p3.waitForTimeout(300);
      const q = await p3.evaluate(s => { const r = document.querySelector(s), pl = r.querySelector('.rec-plano'); return { d3: r.classList.contains('rec3d'), carg: r.classList.contains('rec-cargando'), plano: getComputedStyle(pl).opacity === '1', t: r.querySelector('.rec-panel b').textContent, alto: Math.round(r.closest('.hist').getBoundingClientRect().height), lienzos: r.querySelectorAll('canvas').length }; }, recSel);
      await p3.click('#h-' + AID + ' .next'); const c3 = await p3.evaluate(a => document.querySelector('#h-' + a + ' .hist-c').textContent, AID);
      ok('si el motor 3D no llega: queda el plano, sus nodos eligen parada, no sobra ningún lienzo y el carrusel sigue', !q.d3 && !q.carg && q.plano && q.t.startsWith('4. ') && q.alto <= 660 && q.lienzos === 0 && err3.length === 0 && c3.startsWith((idx + 2) + ' /'), JSON.stringify(q) + ' ' + c3 + ' ' + err3.join('|'));
    }
    await ctx3.close();
  }
  console.log(R.join('\n')); console.log(`\n${R.length} comprobaciones, ${rojo} en rojo`);
  await b.close(); process.exit(rojo ? 1 : 0);
})();
