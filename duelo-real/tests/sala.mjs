// Prueba de punta a punta: dos "celulares" (dos pestañas de Chromium con cámara falsa) juegan una
// partida completa contra el servidor local (wrangler dev).
// Uso: node tests/sala.mjs [--shots]   (arranca wrangler dev solo si no está corriendo en :8787)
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
const ctxA = await browser.newContext(telefono), ctxB = await browser.newContext({ ...telefono, geolocation: { latitude: -12.1213, longitude: -77.0295 } });
const A = await ctxA.newPage(), B = await ctxB.newPage();
const errores = [];
for (const [n, p] of [['A', A], ['B', B]]) {
  p.on('pageerror', e => errores.push(`${n}: ${e.message}`));
  p.on('console', m => { if (m.type() === 'error' && !/favicon|wakeLock|vibrate/i.test(m.text())) errores.push(`${n} consola: ${m.text()}`); });
}
const shot = async (p, n) => { if (SHOTS) await p.screenshot({ path: join(capturas, n + '.png') }); };
const ev = (p, f, a) => p.evaluate(f, a);
async function hasta(p, f, a, ms = 8000) {
  const t0 = Date.now();
  while (Date.now() - t0 < ms) { if (await p.evaluate(f, a)) return true; await espera(100); }
  return false;
}

// --- Seguridad y menú ---
await A.goto(URL0 + '/?prueba=1');
ok(await A.isVisible('#s-seguridad'), 'pantalla de seguridad al entrar');
const fondo = await ev(A, () => getComputedStyle(document.querySelector('#s-seguridad')).backgroundColor);
const letra = await ev(A, () => getComputedStyle(document.querySelector('#s-seguridad h1')).color);
ok(fondo === 'rgb(0, 0, 0)' && letra === 'rgb(255, 255, 255)', `seguridad en negro con letras blancas (${fondo}, ${letra})`);
await shot(A, '01-seguridad');
await A.click('#seg-ok');
ok(await A.isVisible('#s-menu'), 'menú visible');
ok((await A.textContent('.credito')).includes('Von Ehren'), 'crédito "Creado por Von Ehren" en el menú');
await A.fill('#nombre', 'Ana');
await shot(A, '02-menu');

// --- Crear sala (espacio cerrado) ---
await A.click('[data-ir="s-tipo"]'); await A.click('[data-formato="1"]');
await shot(A, '03-modo');
await A.click('[data-modo="cerrado"]');
ok(await hasta(A, () => /^\d{4}$/.test(document.querySelector('#sala-codigo').textContent) && document.querySelectorAll('#jugadores li.yo').length === 1), 'sala creada con código');
const codigo = await A.textContent('#sala-codigo');

// --- B se une por enlace ---
await B.goto(`${URL0}/?prueba=1&sala=${codigo}`);
await B.click('#seg-ok');
ok(await B.isVisible('#s-unirse') && (await B.inputValue('#codigo')) === codigo, 'el enlace abre "Unirme" con el código');
await B.fill('#nombre', 'Beto').catch(() => {});
await ev(B, () => { DR.G.nombre = 'Beto'; });
await B.click('#unirse-ok');
ok(await hasta(A, () => document.querySelectorAll('#jugadores li:not(.vacio)').length === 2), 'A ve a los 2 jugadores');
ok(await hasta(B, () => document.querySelector('#jugadores').textContent.includes('Ana')), 'B ve a Ana');

// sala llena y código inexistente
const C = await (await browser.newContext(telefono)).newPage();
await C.goto(`${URL0}/?prueba=1&sala=${codigo}`); await C.click('#seg-ok'); await C.click('#unirse-ok');
ok(await hasta(C, () => document.querySelector('#toast').textContent.includes('llena')), 'un tercero recibe "sala llena"');
await C.goto(`${URL0}/?prueba=1&sala=0001`); await C.click('#seg-ok'); await C.click('#unirse-ok');
ok(await hasta(C, () => document.querySelector('#toast').textContent.includes('no existe')), 'código inexistente avisa');
await C.close();

// --- Fotos del polo (A rojo, B azul) ---
await ev(A, () => DR.ponerPolo(220, 30, 30));
await ev(B, () => DR.ponerPolo(30, 60, 220));
ok(await hasta(A, () => DR.S.rivalPolo && DR.S.rivalPolo.length === 27), 'A recibió el polo de B');
await shot(A, '04-sala');

// --- MediaPipe carga en el navegador (con la cámara falsa) ---
const mp = await A.evaluate(async () => {
  try {
    await VISION.cargar('normal');
    await VISION.camara(document.querySelector('#cam'), 'environment');
    await new Promise(r => setTimeout(r, 800));
    const d = VISION.detectar();
    return { ok: true, delegado: VISION.delegado, dets: d ? d.length : -1 };
  } catch (e) { return { ok: false, err: String(e) }; }
});
ok(mp.ok && mp.dets >= 0, `reconocimiento de personas carga y corre (${JSON.stringify(mp)})`);

// --- Listo los dos → cuenta → ¡ya! ---
await A.click('#listo-btn');
await B.click('#listo-btn');
ok(await hasta(A, () => document.body.dataset.pantalla === 's-juego'), 'empieza la partida (A en el juego)');
ok(await hasta(B, () => DR.S.faseSrv === 'cuenta'), 'cuenta regresiva');
await espera(400); await shot(A, '05-cuenta');
ok(await hasta(A, () => DR.S.faseSrv === 'juego', null, 8000), '¡YA! (ronda en juego)');
ok(await ev(A, () => document.querySelectorAll('#ranuras .ranura').length) === 4, 'barra con 3 armas + poción');
ok(await hasta(A, () => ['pistola', 'escopeta', 'subfusil'].every(n => ARMA3D.cargadas[n] && ARMA3D.cargadas[n].g.children.length >= 2), null, 10000), 'modelos de Blender cargados (pistola, escopeta, subfusil)');
ok(await ev(A, () => getComputedStyle(document.querySelector('#girar')).display) === 'none', 'en horizontal no sale el aviso de girar');

// --- Reconocimiento del rival por el polo ---
// A ve dos personas: una roja (no es el rival) a la izquierda y una azul (B) al centro, con el torso en la mira.
const alto = 0.6, u = alto / 8;
await ev(A, l => DR.personas(l), [{ dx: -0.3, dy: 0, alto, color: [220, 30, 30] }, { dx: 0, dy: 1.3 * u, alto, color: [30, 60, 220] }]);
await espera(300);
const marca = await ev(A, () => VISION.dets.map(d => ({ rival: d.rival, p: +d.parecido.toFixed(2) })));
ok(marca.length === 2 && !marca[0].rival && marca[1].rival, `marca al rival por el color del polo ${JSON.stringify(marca)}`);
await shot(A, '06-juego-rival');

// --- Disparos de pistola al cuerpo ---
const hpAntes = await ev(B, () => DR.S.hp);
await ev(A, () => DR.disparar());
ok(await hasta(B, h => DR.S.hp < h, hpAntes), `B pierde vida con un tiro al cuerpo (${hpAntes} → ${await ev(B, () => DR.S.hp)})`);
const balas = await ev(A, () => DR.S.balas.pistola);
ok(balas === 11, 'gasta una bala (11/12)');
// cadencia: dos tiros seguidos al instante solo cuentan uno
await ev(A, () => { DR.S.ultimo = 0; DR.disparar(); DR.disparar(); });
ok(await ev(A, () => DR.S.balas.pistola) === 10, 'la cadencia frena el tiro doble');

// tiro a alguien que NO es el rival (persona roja en la mira) → no hace daño
await ev(A, l => DR.personas(l), [{ dx: 0, dy: 1.3 * u, alto, color: [220, 30, 30] }]);
await espera(300);
const hpB = await ev(B, () => DR.S.hp);
await ev(A, () => { DR.S.ultimo = 0; DR.disparar(); });
await espera(600);
ok(await ev(B, () => DR.S.hp) === hpB, 'tiro a otra persona (otro polo) no cuenta');

// tiro fuera del cuerpo (rival a un lado de la mira)
await ev(A, l => DR.personas(l), [{ dx: 0.35, dy: 0, alto, color: [30, 60, 220] }]);
await espera(300);
await ev(A, () => { DR.S.ultimo = 0; DR.disparar(); });
await espera(600);
ok(await ev(B, () => DR.S.hp) === hpB, 'tiro que no toca el cuerpo no cuenta');
ok((await A.textContent('#tiro-info')).includes('derecha'), `al fallar te dice hacia dónde corregir: "${await A.textContent('#tiro-info')}"`);
await ev(A, () => DR.personas([]));
await espera(300);
await ev(A, () => { DR.S.ultimo = 0; DR.disparar(); });
ok((await A.textContent('#tiro-info')).includes('No veo a nadie'), 'sin nadie en la mira lo avisa');
ok((await A.textContent('#estado-vision')).includes('Buscando'), 'el estado dice "Buscando rival"');
ok(await ev(A, () => { const m = getComputedStyle(document.querySelector('#mira i')); return m.backgroundColor === 'rgb(182, 255, 0)' && m.boxShadow.includes('rgba(0, 0, 0'); }), 'mira color lima con borde negro (se ve con sol)');

// --- Poción ---
await ev(B, () => DR.S.cura && document.querySelector('#b-pocion').click());
ok(await hasta(B, h => DR.S.hp > h, hpB), 'la poción cura');
await ev(B, () => document.querySelector('#b-pocion').click());
await espera(500);
ok(await ev(B, () => !DR.S.cura && document.querySelector('#b-pocion').disabled), 'solo hay 1 poción por partida');

// --- Tiros a la cabeza hasta ganar la ronda ---
await ev(A, l => DR.personas(l), [{ dx: 0, dy: 3.4 * u, alto, color: [30, 60, 220] }]);
await espera(300);
async function rafagaHastaBaja() {
  for (let i = 0; i < 20; i++) {
    const fase = await ev(A, () => DR.S.faseSrv);
    if (fase !== 'juego') return fase;
    await ev(A, () => { DR.S.ultimo = 0; DR.S.recargando = null; if (DR.S.balas.pistola <= 0) DR.S.balas.pistola = 12; DR.disparar(); });
    await espera(320);
  }
  return ev(A, () => DR.S.faseSrv);
}
await rafagaHastaBaja();
ok(await hasta(A, () => DR.S.puntos[0] === 1), 'tiros a la cabeza: Ana gana la ronda 1');
ok(await hasta(B, () => !DR.S.vivo), 'Beto queda fuera en esa ronda');
await shot(A, '07-ronda');

// --- Rondas 2 y 3 → fin de partida ---
for (let r = 2; r <= 3; r++) {
  ok(await hasta(A, () => DR.S.faseSrv === 'juego', null, 12000), `empieza la ronda ${r}`);
  await rafagaHastaBaja();
}
ok(await hasta(A, () => !document.querySelector('#fin').classList.contains('oculto'), null, 6000), 'pantalla final');
ok(await hasta(A, () => document.querySelector('#fin-t').textContent === '¡Ganaste!') && await hasta(B, () => document.querySelector('#fin-t').textContent === 'Perdiste'), 'A gana 3–0, B pierde');
await shot(A, '08-fin');

// --- Espacio abierto: armas y radar ---
await ev(A, () => document.querySelector('#fin-salir').click());
await ev(B, () => document.querySelector('#fin-salir').click());
await A.click('[data-ir="s-tipo"]'); await A.click('[data-formato="1"]'); await A.click('[data-modo="abierto"]');
ok(await hasta(A, () => /^\d{4}$/.test(document.querySelector('#sala-codigo').textContent) && DR.S.modo === 'abierto'), 'sala de espacio abierto');
const cod2 = await A.textContent('#sala-codigo');
await B.click('[data-ir="s-unirse"]'); await B.fill('#codigo', cod2); await B.click('#unirse-ok');
ok(await hasta(A, () => DR.S.jugadores.length === 2), 'B entra a la sala abierta');
await A.click('#listo-btn'); await B.click('#listo-btn');
ok(await hasta(A, () => DR.S.faseSrv === 'juego', null, 12000), 'partida abierta en juego');
ok(JSON.stringify(await ev(A, () => DR.S.armas)) === '["pistola","rifle","francotirador"]', 'armas de espacio abierto');
ok(await ev(A, () => VISION.lejos === true), 'al aire libre se activa el detector de lejos (zoom al centro)');
await ev(A, () => document.querySelector('[data-slot="2"]').click());
await espera(200);
ok(await ev(A, () => getComputedStyle(document.querySelector('#mira')).display !== 'none' && !document.querySelector('#mira').classList.contains('tele')), 'el sniper sin apuntar también tiene mira');
await ev(A, () => document.querySelector('[data-slot="0"]').click());
// arma que no es de este modo: el servidor la ignora
const hp3 = await ev(B, () => DR.S.hp);
await ev(A, () => NET.enviar({ t: 'impacto', obj: DR.S.el.id, w: 'escopeta', zona: 'cuerpo', frac: 1, dist: 3 }));
await espera(500);
ok(await ev(B, () => DR.S.hp) === hp3, 'el servidor rechaza armas de otro modo (escopeta en abierto)');
// francotirador con mira
await ev(A, () => document.querySelector('[data-slot="2"]').click());
await ev(A, l => DR.personas(l), [{ dx: 0, dy: 1.3 * 0.15 / 8, alto: 0.15, color: [30, 60, 220] }]);
await A.click('#b-mira');
await espera(400);
ok(await ev(A, () => document.querySelector('#mira-tele').classList.contains('on')), 'mira telescópica del sniper');
ok(await ev(A, () => ARMA3D.cargadas.francotirador && ARMA3D.cargadas.rifle) , 'modelos de rifle y sniper cargados');
await shot(A, '09-sniper');
await ev(A, () => { DR.S.ultimo = 0; DR.disparar(); });
ok(await hasta(A, () => document.querySelector('#estado-vision').textContent.includes('a la vista')), `estado: "${await A.textContent('#estado-vision')}"`);
ok(await hasta(B, h => DR.S.hp < h, hp3, 20000), `sniper a lo lejos hace daño (${hp3} → ${await ev(B, () => DR.S.hp)})`);
await A.click('#b-mira');
ok(await hasta(A, () => /Rival a \d+ m/.test(document.querySelector('#radar-txt').textContent), null, 8000), `radar GPS: "${await A.textContent('#radar-txt')}"`);
await espera(300); await shot(A, '10-radar');
// apuntar con el rifle: se usa el punto rojo del arma
await ev(A, () => document.querySelector('[data-slot="1"]').click());
await espera(500); await A.click('#b-mira'); await espera(700);
ok(await ev(A, () => document.querySelector('#mira').classList.contains('ads')), 'apuntar con el rifle usa la mira del arma');
await shot(A, '11-rifle-mira');
await A.click('#b-mira'); await espera(400); await shot(A, '12-rifle');
// el detector de lejos corre de verdad sobre la cámara (sin personas falsas)
const lejos = await A.evaluate(async () => {
  DR.personas(null);
  await VISION.camara(document.querySelector('#cam'), 'environment', true);
  for (let i = 0; i < 40 && !VISION.lmZ; i++) await new Promise(r => setTimeout(r, 150));
  await new Promise(r => setTimeout(r, 500));
  let n = 0; for (let i = 0; i < 6; i++) { if (VISION.detectar()) n++; await new Promise(r => setTimeout(r, 60)); }
  return { lmZ: !!VISION.lmZ, n, alto: VISION.video.videoHeight };
});
ok(lejos.lmZ && lejos.n === 6, `el detector de lejos corre sobre la cámara en HD ${JSON.stringify(lejos)}`);
// en vertical sale "Gira tu celular"
await A.setViewportSize({ width: 390, height: 844 }); await espera(300);
ok(await ev(A, () => getComputedStyle(document.querySelector('#girar')).display) === 'flex', 'en vertical pide girar el celular');
await shot(A, '13-girar');
await A.setViewportSize({ width: 844, height: 390 });

ok(errores.length === 0, 'sin errores en la consola' + (errores.length ? ':\n  ' + errores.join('\n  ') : ''));
await browser.close();
if (wr) try { process.kill(-wr.pid); } catch { /* ya terminó */ }
console.log(fallos ? `\n${fallos} prueba(s) fallaron` : '\nTodo bien');
process.exit(fallos ? 1 : 0);
