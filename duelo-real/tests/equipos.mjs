// Prueba de equipos: cuatro "celulares" juegan un 2 contra 2. Cada uno elige su ropa y se comprueba
// que el tiro le cae a la persona correcta, que no hay fuego amigo y que el daño cambia con la distancia.
// Uso: node tests/equipos.mjs [--shots]   (arranca wrangler dev solo si no está corriendo en :8787)
import { spawn } from 'node:child_process';
import { createRequire } from 'node:module';
import { mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const require = createRequire(import.meta.url);
let chromium;
try { ({ chromium } = require('playwright')); } catch { ({ chromium } = createRequire(join(process.execPath, '../../lib/node_modules/'))('playwright')); }
const raiz = join(dirname(fileURLToPath(import.meta.url)), '..');
// DUELO_URL=https://... prueba contra la versión publicada en vez de la local.
const URL0 = process.env.DUELO_URL || 'http://127.0.0.1:8787';
const SHOTS = process.argv.includes('--shots');
const capturas = join(raiz, 'tests/capturas');
if (SHOTS) mkdirSync(capturas, { recursive: true });

let fallos = 0;
const ok = (c, m) => { console.log((c ? '✔ ' : '✘ ') + m); if (!c) fallos++; };
const espera = ms => new Promise(r => setTimeout(r, ms));

async function servidorArriba() { try { return (await fetch(URL0 + '/')).ok; } catch { return false; } }
let wr = null;
if (!process.env.DUELO_URL && !(await servidorArriba())) {
  wr = spawn('npx', ['wrangler', 'dev', '--ip', '127.0.0.1', '--port', '8787'], { cwd: raiz, stdio: 'ignore', detached: true });
  for (let i = 0; i < 60 && !(await servidorArriba()); i++) await espera(500);
}
ok(await servidorArriba(), 'servidor arriba');

const browser = await chromium.launch({ args: ['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream', '--autoplay-policy=no-user-gesture-required'] });
const telefono = { viewport: { width: 844, height: 390 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true, permissions: ['camera', 'geolocation'], geolocation: { latitude: -12.1211, longitude: -77.0297 } };
const errores = [];
const shot = async (p, n) => { if (SHOTS) await p.screenshot({ path: join(capturas, n + '.png') }); };
const ev = (p, f, a) => p.evaluate(f, a);
async function hasta(p, f, a, ms = 8000) {
  const t0 = Date.now();
  while (Date.now() - t0 < ms) { if (await p.evaluate(f, a)) return true; await espera(100); }
  return false;
}
async function telefonoNuevo(n) {
  const p = await (await browser.newContext(telefono)).newPage();
  p.on('pageerror', e => errores.push(`${n}: ${e.message}`));
  p.on('console', m => { if (m.type() === 'error' && !/favicon|wakeLock|vibrate/i.test(m.text())) errores.push(`${n} consola: ${m.text()}`); });
  return p;
}
const [ana, beto, caro, dani] = await Promise.all(['Ana', 'Beto', 'Caro', 'Dani'].map(telefonoNuevo));
const todos = [ana, beto, caro, dani];

// --- Ana crea un 2 contra 2 ---
await ana.goto(URL0 + '/?prueba=1'); await ana.click('#seg-ok'); await ana.fill('#nombre', 'Ana');
await ana.click('[data-ir="s-modo"]');
await ana.click('[data-formato="2"]');
ok(await ev(ana, () => document.querySelector('[data-formato="2"]').classList.contains('on')), 'se elige 2 contra 2');
await shot(ana, 'e01-modo');
await ana.click('[data-modo="cerrado"]');
ok(await hasta(ana, () => /^\d{4}$/.test(document.querySelector('#sala-codigo').textContent) && DR.S.formato === 2), 'sala 2 contra 2 creada');
const codigo = await ana.textContent('#sala-codigo');
for (const [p, n] of [[beto, 'Beto'], [caro, 'Caro'], [dani, 'Dani']]) {
  await p.goto(`${URL0}/?prueba=1&sala=${codigo}`); await p.click('#seg-ok');
  await ev(p, n => { DR.G.nombre = n; }, n);
  await p.click('#unirse-ok');
  await hasta(p, () => DR.S.yo, null, 5000);
}
ok(await hasta(ana, () => DR.S.jugadores.length === 4), 'entran los 4 jugadores');
const equipos = {};
for (const [p, n] of [[ana, 'Ana'], [beto, 'Beto'], [caro, 'Caro'], [dani, 'Dani']]) equipos[n] = await ev(p, () => DR.S.miEquipo);
ok(equipos.Ana === equipos.Caro && equipos.Beto === equipos.Dani && equipos.Ana !== equipos.Beto, `equipos parejos ${JSON.stringify(equipos)}`);
const ids = {};
for (const [p, n] of [[ana, 'Ana'], [beto, 'Beto'], [caro, 'Caro'], [dani, 'Dani']]) ids[n] = await ev(p, () => DR.G.pid);
ok(await ev(ana, () => document.querySelectorAll('#jugadores .equipo').length === 2 && document.querySelectorAll('#jugadores li:not(.vacio)').length === 4), 'la sala muestra los dos equipos');
const quinto = await telefonoNuevo('Eva');
await quinto.goto(`${URL0}/?prueba=1&sala=${codigo}`); await quinto.click('#seg-ok'); await quinto.click('#unirse-ok');
ok(await hasta(quinto, () => document.querySelector('#toast').textContent.includes('llena')), 'un quinto recibe "sala llena (2 contra 2)"');
await quinto.close();
await ana.click('#equipo-btn');
ok(await hasta(ana, () => document.querySelector('#toast').textContent.includes('lleno')), 'no se puede cambiar a un equipo lleno');

// --- En equipos hay que elegir la ropa antes de Listo ---
await ana.click('#listo-btn');
ok(await hasta(ana, () => document.body.dataset.pantalla === 's-ropa'), 'sin ropa, Listo lleva a "Mi ropa"');
await ana.click('#paleta-arriba [data-c="#d62828"]');
await ana.click('#paleta-abajo [data-c="#111111"]');
ok(await ev(ana, () => DR.G.ropa.arriba === '#d62828' && DR.G.ropa.abajo === '#111111'), 'Ana elige rojo arriba y negro abajo');
await shot(ana, 'e02-ropa');
await ana.click('#ropa-ok');
ok(await hasta(beto, () => { const j = DR.S.jugadores.find(x => x.nombre === 'Ana'); return j && j.ropa && j.ropa.arriba === '#d62828'; }), 'los demás reciben la ropa de Ana');
await ev(beto, () => DR.ponerRopa('#1d4ed8', '#3b5b8a'));   // azul + jean
await ev(caro, () => DR.ponerRopa('#fcbf49', '#d8c3a0'));   // amarillo + beige
await ev(dani, () => DR.ponerRopa('#2a9d4b', '#111111'));   // verde + negro
ok(await hasta(ana, () => DR.S.perfiles.length === 3 && DR.S.perfiles.every(p => p.arriba && p.abajo)), 'Ana conoce la ropa de los otros 3');
await espera(300); await shot(ana, 'e03-sala');

// --- ¿Quién es quién? (sin la red, para casos difíciles) ---
const ambiguo = await ev(ana, () => {
  const W = 640, H = 480, h = VISION.histDeRopa('#1d4ed8');
  const d = VISION.personaSintetica(W, H, W / 2, H / 2, 0.6 * H, h, null);
  const r = VISION.identificar([d], [{ id: 'x', equipo: 'A', arriba: h }, { id: 'y', equipo: 'B', arriba: h }], 'A');
  return { quien: r[0].quien, duda: r[0].duda };
});
ok(!ambiguo.quien && ambiguo.duda, 'si dos de equipos distintos visten igual, no se adivina: "no seguro"');

// --- Todos listos → juego ---
for (const p of todos) await p.click('#listo-btn');
ok(await hasta(ana, () => DR.S.faseSrv === 'juego', null, 30000), 'empieza el 2 contra 2');
if (!(await ev(ana, () => DR.S.faseSrv === 'juego'))) for (const p of todos) console.log(await ev(p, () => JSON.stringify({ pant: document.body.dataset.pantalla, toast: document.querySelector('#toast').textContent, fase: DR.S.faseSrv, js: DR.S.jugadores.map(j => [j.nombre, j.equipo, j.listo, j.on]) })));
for (const p of todos) await hasta(p, () => DR.S.faseSrv === 'juego', null, 5000);
ok(await ev(ana, () => document.querySelectorAll('#enemigos .rival-vida').length === 2 && document.querySelectorAll('#amigos .amigo-vida').length === 1), 'HUD: 2 barras de enemigos y 1 de tu compañero');

const alto = 0.6, u = alto / 8;
const torso = 1.3 * u;
const hpDe = async n => ev([ana, beto, caro, dani][['Ana', 'Beto', 'Caro', 'Dani'].indexOf(n)], () => DR.S.hp);
const tiro = async p => ev(p, () => { DR.S.ultimo = 0; DR.S.recargando = null; if (DR.S.balas.pistola <= 0) DR.S.balas.pistola = 12; DR.disparar(); });

// 1) Caro (compañera) en la mira: el tiro no cuenta
await ev(ana, l => DR.personas(l), [{ dx: 0, dy: torso, alto, color: '#fcbf49', abajo: '#d8c3a0' }]);
await espera(300);
const marcaCaro = await ev(ana, () => VISION.dets.map(d => ({ quien: d.quien, rival: d.rival })));
ok(marcaCaro.length === 1 && marcaCaro[0].quien === ids.Caro && !marcaCaro[0].rival, `reconoce a Caro como compañera ${JSON.stringify(marcaCaro)}`);
await shot(ana, 'e04-companera');
await tiro(ana); await espera(600);
ok(await hpDe('Caro') === 100 && (await ana.textContent('#tiro-info')).includes('compañero'), 'disparar a tu compañera no le hace daño y avisa');

// 2) Beto en la mira y Dani al lado: solo Beto recibe el daño
await ev(ana, l => DR.personas(l), [{ dx: 0, dy: torso, alto, color: '#1d4ed8', abajo: '#3b5b8a' }, { dx: -0.3, dy: 0, alto, color: '#2a9d4b', abajo: '#111111' }]);
await espera(300);
const marca2 = await ev(ana, () => VISION.dets.map(d => ({ n: d.quien && DR.S.jugadores.find(j => j.id === d.quien).nombre, rival: d.rival })));
ok(marca2.length === 2 && marca2[0].n === 'Beto' && marca2[1].n === 'Dani' && marca2.every(x => x.rival), `reconoce a Beto y a Dani por su ropa ${JSON.stringify(marca2)}`);
await shot(ana, 'e05-dos-rivales');
await tiro(ana);
ok(await hasta(beto, () => DR.S.hp < 100), `el tiro le cae a Beto (${await hpDe('Beto')})`);
ok(await hpDe('Dani') === 100, 'Dani, que estaba al lado, no recibe daño');

// 3) Cambian de lugar: ahora Dani en la mira
await ev(ana, l => DR.personas(l), [{ dx: 0.3, dy: 0, alto, color: '#1d4ed8', abajo: '#3b5b8a' }, { dx: 0, dy: torso, alto, color: '#2a9d4b', abajo: '#111111' }]);
await espera(300);
const hpBeto = await hpDe('Beto');
await tiro(ana);
ok(await hasta(dani, () => DR.S.hp < 100), `ahora el tiro le cae a Dani (${await hpDe('Dani')})`);
ok(await hpDe('Beto') === hpBeto, 'Beto no recibe ese tiro');

// 4) Alguien que no juega (ropa naranja) en la mira: no cuenta
await ev(ana, l => DR.personas(l), [{ dx: 0, dy: torso, alto, color: '#f77f00', abajo: '#f4f4f4' }]);
await espera(300);
const hpD = await hpDe('Dani'), hpB2 = await hpDe('Beto');
await tiro(ana); await espera(600);
ok(await hpDe('Dani') === hpD && await hpDe('Beto') === hpB2, 'una persona que no juega no recibe ni pasa el daño');

// 5) El servidor tampoco acepta fuego amigo aunque se lo pidan
await ev(ana, id => NET.enviar({ t: 'impacto', obj: id, w: 'pistola', zona: 'cabeza', frac: 1, dist: 10 }), ids.Caro);
await espera(500);
ok(await hpDe('Caro') === 100, 'el servidor rechaza el fuego amigo');

// --- Daño según la distancia (lo calcula el servidor) ---
const danos = [];
await ev(ana, () => { window.__danos = []; NET.escuchar('vida', m => { if (m.por === DR.G.pid && m.dmg) window.__danos.push({ w: m.w, dist: m.dist, dmg: m.dmg }); }); });
async function dano(w, dist, quien = 'Beto') {
  await ev(ana, ([w, dist, id]) => NET.enviar({ t: 'impacto', obj: id, w, zona: 'cuerpo', frac: 1, dist }), [w, dist, ids[quien]]);
  await espera(450);
  const l = await ev(ana, () => window.__danos); return l.length ? l[l.length - 1].dmg : null;
}
// se reparten entre Beto y Dani para que ninguno caiga
const sub2 = await dano('subfusil', 2), sub25 = await dano('subfusil', 25);
const pis2 = await dano('pistola', 2, 'Dani'), pis15 = await dano('pistola', 15, 'Dani'), pis50 = await dano('pistola', 50, 'Dani');
danos.push({ sub2, sub25, pis2, pis15, pis50 });
ok(sub2 > sub25 * 2, `subfusil (cuadradita) pega más de cerca: ${sub2} a 2 m, ${sub25} a 25 m`);
ok(pis15 > pis2 && pis15 > pis50, `pistola pega más a media distancia: ${pis2} a 2 m, ${pis15} a 15 m, ${pis50} a 50 m`);
const curvaSniper = await ev(ana, () => [5, 30, 100].map(d => +DR.multRango('francotirador', d).toFixed(2)));
ok(curvaSniper[0] < curvaSniper[1] && curvaSniper[1] < curvaSniper[2], `sniper pega más cuanto más lejos ×${curvaSniper.join(' → ×')}`);

// --- Eliminar a todo el equipo rival gana la ronda ---
await ev(ana, l => DR.personas(l), [{ dx: 0, dy: 3.4 * u, alto, color: '#1d4ed8', abajo: '#3b5b8a' }]);
await espera(300);
for (let i = 0; i < 20 && await ev(beto, () => DR.S.vivo); i++) { await tiro(ana); await espera(320); }
ok(await hasta(beto, () => !DR.S.vivo), 'Beto queda eliminado');
ok(await hasta(beto, () => !document.querySelector('#eliminado').classList.contains('oculto')), 'Beto ve "Eliminado" mientras su equipo sigue');
ok(await ev(ana, () => DR.S.faseSrv === 'juego' && DR.S.puntos[0] === 0), 'la ronda sigue: queda Dani');
ok(await hasta(caro, () => document.querySelector('#feed').textContent.includes('Beto')), 'el registro de bajas muestra a Beto');
await shot(beto, 'e06-eliminado');
// un tiro de Beto (eliminado) ya no hace nada
await ev(beto, id => NET.enviar({ t: 'impacto', obj: id, w: 'pistola', zona: 'cabeza', frac: 1, dist: 10 }), ids.Ana);
await espera(400);
ok(await hpDe('Ana') === 100, 'un eliminado no puede disparar');
// Caro elimina a Dani
await ev(caro, l => DR.personas(l), [{ dx: 0, dy: 3.4 * u, alto, color: '#2a9d4b', abajo: '#111111' }]);
await espera(300);
await shot(caro, 'e07-caro');
for (let i = 0; i < 20 && await ev(dani, () => DR.S.vivo); i++) { await tiro(caro); await espera(320); }
ok(await hasta(ana, () => DR.S.puntos[0] === 1) && await hasta(beto, () => DR.S.puntos[1] === 1), 'sin nadie en pie en Bravo, la ronda es de Alfa (1–0)');
await espera(250); await shot(ana, 'e08-ronda');
ok(await hasta(beto, () => DR.S.faseSrv === 'juego' && DR.S.vivo, null, 12000), 'ronda 2: todos vuelven a la vida');
ok(await ev(beto, () => document.querySelector('#eliminado').classList.contains('oculto')), 'se quita el "Eliminado"');

ok(errores.length === 0, 'sin errores en la consola' + (errores.length ? ':\n  ' + errores.join('\n  ') : ''));
await browser.close();
if (wr) try { process.kill(-wr.pid); } catch { /* ya terminó */ }
console.log(fallos ? `\n${fallos} prueba(s) fallaron` : '\nTodo bien');
process.exit(fallos ? 1 : 0);
