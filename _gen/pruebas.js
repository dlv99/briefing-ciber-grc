// Batería de pruebas de la web generada. node pruebas.js <baseUrl> <fichero.html> <idAsuntoConHistoria|->
const { chromium } = require('playwright');
const [base, fich, AID = '-'] = process.argv.slice(2);
const R = []; let rojo = 0;
function ok(nombre, cond, extra = '') { R.push((cond ? 'OK   ' : 'ROJO ') + nombre + (extra ? '  [' + extra + ']' : '')); if (!cond) rojo++; }
(async () => {
  const b = await chromium.launch();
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
    ok(T('sin errores de consola'), errs.length === 0, errs.slice(0, 3).join(' || '));
    await ctx.close();
  }
  // sin JavaScript: todas las laminas a la vista
  if (AID !== '-') {
    const ctx = await b.newContext({ viewport: { width: 380, height: 820 }, javaScriptEnabled: false });
    const p = await ctx.newPage(); await p.goto(`${base}/${fich}`, { waitUntil: 'load' });
    const html = await p.content();
    ok('sin JavaScript: la historia no depende del guion para existir', html.includes('id="h-' + AID + '"') && !/class="hist js/.test(html));
    await ctx.close();
    // movimiento reducido
    const ctx2 = await b.newContext({ viewport: { width: 380, height: 820 }, reducedMotion: 'reduce' });
    const p2 = await ctx2.newPage(); await p2.goto(`${base}/${fich}#a-${AID}`, { waitUntil: 'load' }); await p2.waitForTimeout(600);
    const an = await p2.evaluate(a => { const h = document.getElementById('h-' + a); const x = h.querySelector('.lam.on > *'); return { anim: getComputedStyle(x).animationName, vis: getComputedStyle(x).opacity }; }, AID);
    ok('movimiento reducido: la lámina no se anima y se ve', an.anim === 'none' && an.vis === '1', JSON.stringify(an));
    await ctx2.close();
  }
  console.log(R.join('\n')); console.log(`\n${R.length} comprobaciones, ${rojo} en rojo`);
  await b.close(); process.exit(rojo ? 1 : 0);
})();
