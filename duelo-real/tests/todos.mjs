// Prueba de todos contra todos: cuatro "celulares", cada uno por su cuenta. Se comprueba que hacen falta
// al menos 3, que todos son rivales, el "Quedan N en pie", que gana el último en pie y el podio final.
// Uso: node tests/todos.mjs [--shots]   (arranca wrangler dev solo si no está corriendo en :8787)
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
const todos = [ana, beto, caro, dani], N = ['Ana', 'Beto', 'Caro', 'Dani'];
const ROPA = { Ana: ['#d62828', '#111111'], Beto: ['#1d4ed8', '#3b5b8a'], Caro: ['#fcbf49', '#d8c3a0'], Dani: ['#2a9d4b', '#111111'] };

// --- Inicio tipo app → Jugar → Todos contra todos ---
await ana.goto(URL0 + '/?prueba=1'); await ana.click('#seg-ok'); await ana.fill('#nombre', 'Ana');
ok(await ev(ana, () => document.body.classList.contains('con-barra') && getComputedStyle(document.querySelector('#barra')).display === 'flex'), 'el inicio tiene la barra de arriba');
ok(await ev(ana, () => document.querySelector('#barra-nombre').textContent === 'ANA' || document.querySelector('#barra-nombre').textContent === 'Ana'), 'la barra muestra tu nombre');
await shot(ana, 't01-inicio');
await ana.click('#barra [data-tab="s-arsenal"]');
ok(await ev(ana, () => document.body.dataset.pantalla === 's-arsenal' && document.querySelector('#barra [data-tab="s-arsenal"]').classList.contains('on')), 'la pestaña Arsenal abre el arsenal');
await ana.click('#barra [data-tab="s-menu"]');
await ana.click('.btn-jugar');
ok(await ev(ana, () => document.body.dataset.pantalla === 's-tipo'), 'Jugar abre "Elige el modo"');
await shot(ana, 't02-tipo');
await ana.click('.tipo.todos');
ok(await ev(ana, () => document.body.dataset.pantalla === 's-modo' && DR.G.formato === 'todos' && /Todos contra todos/.test(document.querySelector('#modo-elegido').textContent)), 'se elige Todos contra todos');
await ana.click('[data-modo="cerrado"]');
ok(await hasta(ana, () => /^\d{4}$/.test(document.querySelector('#sala-codigo').textContent) && DR.S.libre), 'sala de todos contra todos creada');
const codigo = await ana.textContent('#sala-codigo');
const entrar = async (p, n) => {
  if (p !== ana) { await p.goto(`${URL0}/?prueba=1&sala=${codigo}`); await p.click('#seg-ok'); await ev(p, n => { DR.G.nombre = n; }, n); await p.click('#unirse-ok'); await hasta(p, () => DR.S.yo, null, 5000); }
  await ev(p, r => DR.ponerRopa(r[0], r[1]), ROPA[n]);
};
await entrar(ana, 'Ana'); await entrar(beto, 'Beto');
ok(await hasta(ana, () => DR.S.jugadores.length === 2), 'entra Beto');
const equipos = {};
for (const [p, n] of [[ana, 'Ana'], [beto, 'Beto']]) equipos[n] = await ev(p, () => DR.S.miEquipo);
ok(equipos.Ana !== equipos.Beto, `cada uno va por su cuenta ${JSON.stringify(equipos)}`);
ok(await ev(ana, () => document.querySelector('#equipo-btn').hidden && document.querySelector('#jugadores').classList.contains('libre')), 'sin botón de equipo y con una sola lista');
await ana.click('#listo-btn'); await beto.click('#listo-btn');
await espera(1500);
ok(await ev(ana, () => DR.S.faseSrv === 'sala' && /Falta/.test(document.querySelector('#sala-nota').textContent)), 'con 2 no empieza: "Faltan 1"');
await entrar(caro, 'Caro'); await entrar(dani, 'Dani');
ok(await hasta(ana, () => DR.S.jugadores.length === 4 && DR.S.perfiles.every(p => p.arriba)), 'entran Caro y Dani con su ropa');
const ids = {};
for (let i = 0; i < 4; i++) ids[N[i]] = await ev(todos[i], () => DR.G.pid);
await espera(300); await shot(ana, 't03-sala');

for (const p of [caro, dani]) await p.click('#listo-btn');
for (const p of [ana, beto]) if (!(await ev(p, () => DR.S.listo))) await p.click('#listo-btn');
ok(await hasta(ana, () => DR.S.faseSrv === 'juego', null, 90000), 'con 4 listos empieza la partida');
if (!(await ev(ana, () => DR.S.faseSrv === 'juego'))) for (const p of todos) console.log(await ev(p, () => JSON.stringify({ pant: document.body.dataset.pantalla, toast: document.querySelector('#toast').textContent, fase: DR.S.faseSrv, js: DR.S.jugadores.map(j => [j.nombre, j.listo, j.on]) })));
for (const p of todos) await hasta(p, () => DR.S.faseSrv === 'juego', null, 5000);
ok(await ev(ana, () => document.querySelectorAll('#enemigos .rival-vida').length === 3 && document.querySelectorAll('#amigos .amigo-vida').length === 0), 'HUD: 3 rivales y ningún compañero');

const alto = 0.6, u = alto / 8, torso = 1.3 * u;
await ev(ana, l => DR.personas(l), [{ dx: 0, dy: torso, alto, color: ROPA.Caro[0], abajo: ROPA.Caro[1] }]);
await espera(300);
const marca = await ev(ana, () => VISION.dets.map(d => ({ quien: d.quien, rival: d.rival })));
ok(marca.length === 1 && marca[0].quien === ids.Caro && marca[0].rival, `Caro es rival y se la reconoce por la ropa ${JSON.stringify(marca)}`);
await shot(ana, 't04-mira');

// el servidor elimina con tiros a la cabeza
async function eliminar(de, a) {
  for (let i = 0; i < 12 && await ev(todos[N.indexOf(a)], () => DR.S.vivo); i++) {
    await ev(todos[N.indexOf(de)], id => NET.enviar({ t: 'impacto', obj: id, w: 'pistola', zona: 'cabeza', frac: 1, dist: 15 }), ids[a]);
    await espera(380);
  }
}
await eliminar('Ana', 'Beto');
ok(await hasta(beto, () => !DR.S.vivo && /Quedan 3 en pie/.test(document.querySelector('#eliminado-q').textContent)), 'Beto eliminado ve "Quedan 3 en pie"');
await shot(beto, 't05-eliminado');
await eliminar('Caro', 'Dani');
ok(await ev(ana, () => DR.S.faseSrv === 'juego'), 'la ronda sigue con 2 en pie');
await eliminar('Ana', 'Caro');
ok(await hasta(ana, () => DR.S.puntos[0] === 1), 'Ana, última en pie, gana la ronda');
ok(await hasta(beto, () => DR.S.puntos[1] === 1 && DR.S.puntos[0] === 0), 'Beto ve 0 – 1 (contra la que va mejor)');
await espera(250); await shot(beto, 't06-ronda');

// dos rondas más para Ana → fin con podio
for (let r = 2; r <= 3; r++) {
  ok(await hasta(ana, () => DR.S.faseSrv === 'juego' && DR.S.vivo, null, 12000), `ronda ${r}`);
  for (const p of todos) await hasta(p, () => DR.S.vivo, null, 4000);
  for (const n of ['Beto', 'Caro', 'Dani']) await eliminar('Ana', n);
}
ok(await hasta(ana, () => !document.querySelector('#fin').classList.contains('oculto'), null, 6000), 'termina la partida');
ok(await ev(ana, () => document.querySelector('#fin-t').textContent === '¡Ganaste!' && document.querySelector('#podio .p1.yo b').textContent === 'Ana'), 'Ana gana y está en el 1.º del podio');
ok(await hasta(beto, () => document.querySelector('#fin-t').textContent === 'Perdiste' && document.querySelectorAll('#podio .puesto').length === 3 && document.querySelectorAll('#podio .resto li').length === 1), 'Beto pierde y ve el podio de 3 + el 4.º');
await espera(400); await shot(ana, 't07-podio'); await shot(beto, 't08-podio-pierde');

ok(errores.length === 0, 'sin errores en la consola' + (errores.length ? ':\n  ' + errores.join('\n  ') : ''));
await browser.close();
if (wr) try { process.kill(-wr.pid); } catch { /* ya terminó */ }
console.log(fallos ? `\n${fallos} prueba(s) fallaron` : '\nTodo bien');
process.exit(fallos ? 1 : 0);
