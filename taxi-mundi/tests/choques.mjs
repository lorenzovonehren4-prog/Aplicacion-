// Choques: zona golpeada, opción real / sólo se ve / apagado, reparar, piezas y tráfico.   node tests/choques.mjs   (FOTOS=1 guarda capturas)
import * as B from './base.mjs';
const s = await B.servidor(), b = await B.abre(); let mal = 0; const ok = (c, t) => { console.log((c ? 'bien  ' : 'FALLA ') + t); if (!c) mal++; };
const p = await B.pagina(b, s.url, { w: 960, h: 540, q: '?q=' + (process.env.CALIDAD || 0), init: () => { } });

// una pared despejada en Roma y una función que estrella el carro a v m/s con el giro pedido
await p.evaluate(() => {
  const J = TM.J, W = J.W; Object.assign(J.S.op, { tips: 0, poli: 0, clima: 0, hora: 'dia' }); J.S.tut = J.S.vio = 1; J.ui.jugar();
  window.co = (s, f) => { for (let t = 0; t < s; t += 1 / 60) { f && f(t); J.paso(1 / 60); J.ui.cuadro(1 / 60); } };
  const lanza = (q, v, giro) => { const fx = -q.s, fz = q.c, y = J.yo; y.dn = null; y.pzS = 0; J.pzs.length = 0; const di = q.f + (Math.abs(Math.sin(giro)) > .9 ? 1.8 : 7); y.en(q.x + fx * di, q.z + fz * di, Math.atan2(fx, fz) + giro); y.vx = -fx * v; y.vz = -fz * v; let hu = 0; co(1.6, () => { J.traf.a.length = 0; hu = Math.max(hu, J.humos.length); }); return hu; };
  window.pared = W.cajas.filter(q => q.ed && q.a > 6 && Math.hypot(q.x + 1000, q.z - 700) < 260).find(q => { lanza(q, 12, 0); const D = J.yo.dn; return D && D[0] > .15 && Math.abs(D[0] - D[1]) < .06; });
  window.estrella = (v, giro = 0) => { if (J.S.act != 'sedan') { J.S.autos.sedan = { c: '#5fc4f0', d: {}, m: {} }; J.cambia('sedan'); } J.yo.dn = null; J.anotaDano(); const hu = lanza(pared, v, giro), y = J.yo; return { D: y.dn ? [...y.dn] : null, pz: J.pzs.length, hu, g: J.golpes(), da: J.S.autos.sedan.da, $: J.precioDano() }; };
});
ok(await p.evaluate(() => !!pared), 'hay una pared donde probar');

const v = await p.evaluate(() => [2, 9, 17, 28].map(q => estrella(q)));
ok(!v[0].D && v[0].g == 0, 'un toquecito a 7 km/h no hace nada');
ok(v[1].g > .01 && v[1].g < v[2].g && v[2].g < v[3].g && v[3].D[0] > .8, 'más velocidad, más daño: ' + v.map(q => Math.round(q.g * 100) + ' %').join(', '));
ok(v[1].pz == 0 && v[3].pz >= 2, `a 100 km/h se sueltan ${v[3].pz} piezas`);
ok(v[3].D[2] < .02 && v[3].D[3] < .02, 'de frente no se abolla atrás');
ok(Array.isArray(v[2].da) && v[2].da.length == 8 && v[2].da[0] > 20, 'el daño queda guardado en su carro');
const L = await p.evaluate(() => [Math.PI / 2, -Math.PI / 2, Math.PI].map(a => estrella(16, a).D));
ok(L[0] && L[1] && (L[0][4] > .15) != (L[0][5] > .15) && (L[0][4] > .15) != (L[1][4] > .15), 'cada costado se abolla por su lado');
ok(L[2] && L[2][2] > .2 && L[2][0] < .05, 'de reversa se abolla atrás');

// cuánto corre sano y golpeado, en la autopista más larga
const corre = await p.evaluate(() => {
  const J = TM.J, y = J.yo, W = J.W, e = W.E.filter(e => e.tipo == 'autopista').sort((a, b) => b.len - a.len)[0], en = J.entrada, T = [1, 1, 1, 1, 1, 1, 1, 1];
  const vel = (D, modo) => { J.S.op.dano = modo; const c = W.sec(e, e.s0 + 5, TM.carril(e, 1, 1)), o = {}; TM.enTramo(e, e.s0 + 5, o); y.en(c[0], c[2], Math.atan2(-o.dx, -o.dz), c[1]); y.dn = D && Float32Array.from(D); let mx = 0;
    J.entrada = () => { const m = W.cercaPista(y.x, y.z), a = Math.atan2(-m.dx, -m.dz) - y.rot, k = Math.atan2(Math.sin(a), Math.cos(a)); Object.assign(y.inp, { ac: 1, fr: 0, gi: Math.max(-1, Math.min(1, k * 3 + (m.u - TM.carril(m.e, 1, 1)) * .05)), ma: 0, ni: 0 }); };
    co(9, () => { J.traf.a.length = 0; mx = Math.max(mx, y.rap); }); return mx * 3.6; };
  const r = [vel(null, 2), vel(T, 2), vel(T, 1)]; J.entrada = en; y.dn = null; J.S.op.dano = 2; return r; });
ok(corre[1] < corre[0] * .93 && corre[1] > corre[0] * .5, `destrozado corre ${corre[1].toFixed(0)} km/h y sano ${corre[0].toFixed(0)}: más lento, pero nunca se queda`);
ok(Math.abs(corre[2] - corre[0]) < 4, 'con «Sólo se ve» maneja igual que sano');
const jala = await p.evaluate(() => { const J = TM.J, y = J.yo, W = J.W, e = W.E.filter(e => e.tipo == 'autopista').sort((a, b) => b.len - a.len)[0]; J.K = {}; const r = [0, 1].map(i => { const c = W.sec(e, e.len / 2, TM.carril(e, 1, 1)), o = {}; TM.enTramo(e, e.len / 2, o); y.en(c[0], c[2], Math.atan2(-o.dx, -o.dz), c[1]); y.vx = o.dx * 15; y.vz = o.dz * 15; y.dn = new Float32Array(8); y.dn[i] = .9; co(.2, () => { J.traf.a.length = 0; }); return y.gira; }); y.dn = null; return r; });
ok(jala[0] > .004 && jala[1] < -.004, 'el carro se jala hacia el lado golpeado');

// opciones
const o = await p.evaluate(() => { const J = TM.J, r = {}, t = () => document.querySelector('.caja').textContent, b = n => [...document.querySelectorAll('.caja button')].find(x => x.textContent == n).click(); estrella(17); J.ui.opciones(); r.hay = /Daño en los choques/.test(t()); b('Sólo se ve'); r.ve = [J.S.op.dano, /gratis/.test(t()), !!J.yo.dn, J.precioDano()]; b('Apagado'); r.no = [J.S.op.dano, J.yo.dn, J.S.autos.sedan.da === undefined]; J.ui.cierra(); const a = estrella(28); r.no.push(a.D, a.pz); J.ui.opciones(); b('Real'); r.si = J.S.op.dano; J.ui.cierra(); return r; });
ok(o.hay && o.ve[0] == 1 && o.ve[1] && o.ve[2] && o.ve[3] === 0, 'Opciones: «Sólo se ve» deja las abolladuras y arreglar es gratis');
ok(o.no[0] === 0 && o.no[1] === null && o.no[2] && o.no[3] === null && o.no[4] == 0, 'Opciones: «Apagado» lo deja como nuevo y ya no se daña');
ok(o.si == 2, 'Opciones: se puede volver a «Real»');

// reparar
const R = await p.evaluate(() => { const J = TM.J, r = {}, bt = () => document.querySelector('.arreglo button'); r.$ = estrella(28).$; J.ui.cuadro(1); r.tab = [!J.ui.daE.hidden, J.ui.daZ[0].getAttribute('class')]; r.f = (J.ui.accion() || {}).t; J.S.plata = 1000; J.ui.garaje(0); r.t = bt().textContent; bt().click(); r.ya = [J.S.plata, J.yo.dn, J.S.autos.sedan.da === undefined, bt()]; J.ui.cierra(); estrella(28); J.S.plata = 30; J.ui.garaje(0); bt().click(); r.poco = [J.S.plata, J.yo.dn]; J.ui.cierra(); J.ui.cuadro(1); r.oc = J.ui.daE.hidden; return r; });
ok(R.$ >= 100 && R.$ <= 330 && R.tab[0] && R.tab[1] == 'z3', `chocar a 100 km/h cuesta $${R.$} y el tablero marca la zona en rojo`);
ok(/taller/.test(R.f), 'F ofrece ir al taller');
ok(R.t.includes('$') && R.ya[0] == 1000 - R.$ && R.ya[1] === null && R.ya[2] && !R.ya[3], 'el garaje lo repara y lo cobra: ' + R.t);
ok(R.poco[0] == 0 && R.poco[1] === null && R.oc, 'sin plata suficiente se arregla con lo que haya');

// le pegas de lado a un carro del tráfico
const T = await p.evaluate(() => {
  const J = TM.J, y = J.yo, W = J.W, e = W.E.filter(e => e.sw && !e.uni && e.car > 1 && !e.muros.length).sort((a, b) => b.len - a.len)[0], n0 = J.traf.nacer, en = J.entrada, c = W.sec(e, e.len / 2, TM.carril(e, 1, 1)), o = {}; TM.enTramo(e, e.len / 2, o); const rot = Math.atan2(-o.dx, -o.dz), ux = Math.cos(rot), uz = -Math.sin(rot);
  J.traf.nacer = () => { }; J.traf.a.length = 0; const q = new TM.Auto(W, 'bambino', { e, s: e.len / 2, dir: 1, k: 1, vv: 0, giro: null, ganas: 1, ox: 0, oz: 0, or: 0, esp: 0, roto: 1 }); q.en(c[0], c[2], rot, c[1]); J.traf.a.push(q);
  y.dn = null; y.en(c[0] - ux * 6, c[2] - uz * 6, rot - Math.PI / 2, c[1]); y.vx = ux * 17; y.vz = uz * 17; let gi = 0, sac = 0; J.entrada = () => Object.assign(y.inp, { ac: 0, fr: 1, gi: 0, ma: 0, ni: 0 }); co(2.5, () => { gi = Math.max(gi, Math.abs(q.rv)); sac = Math.max(sac, y.sa ? Math.abs(y.sa.p) + Math.abs(y.sa.r) : 0); });
  const f = D => D && [...D].map(v => +v.toFixed(2)), r = { D: f(q.dn), yo: f(y.dn), gi, sac, roto: q.roto, sigue: 0 }; J.entrada = en; for (let t = 0; t < 30 && !r.sigue; t += 1 / 30) { J.traf.paso(1 / 30, { x: q.x + 20, z: q.z, rot: 0 }, { x: q.x, z: q.z + 20, fx: 0, fz: 1 }, [], t); if (q.vv > 2 || q.muere) r.sigue = t; } J.traf.nacer = n0; return r; });
ok(T.D && Math.max(T.D[4], T.D[5]) > .2 && T.yo && T.yo[0] + T.yo[1] > .2, `los dos carros se dañan donde se tocaron: ${T.D} / ${T.yo}`);
ok(T.sac > .01, 'la carrocería se sacude'); ok(T.roto > 3 && T.sigue > 2, `el otro se queda con intermitentes y a los ${T.sigue.toFixed(0)} s sigue`);

const raro = await p.evaluate(() => [TM.daDe([1, 2]), TM.daDe('x'), TM.daDe({ length: 8 }), [...TM.daDe([500, -4, NaN, 'a', 50, null, {}, 1])].map(v => +v.toFixed(2)).join()]);
ok(raro[0] === null && raro[1] === null && raro[2] === null && raro[3] == '1,0,0,0,0.5,0,0,0.01', 'un daño mal escrito no entra');
if (process.env.FOTOS) { await p.evaluate(() => estrella(24, .4)); await B.foto(p, 'choque'); await p.evaluate(() => TM.J.ui.garaje(0)); await B.foto(p, 'arreglo'); await p.evaluate(() => { TM.J.ui.cierra(); estrella(24, .4); TM.J.cam.m = 2; TM.J.camYa = 1; }); await B.corre(p, .2); await B.foto(p, 'grieta'); await p.evaluate(() => TM.J.ui.opciones()); await B.foto(p, 'opc_dano'); }
ok(!p.errores.length, 'sin errores de consola ' + p.errores.slice(0, 3).join(' | '));
await b.close(); s.cierra(); console.log(mal ? mal + ' fallas' : 'Todo bien'); process.exit(mal ? 1 : 0);
