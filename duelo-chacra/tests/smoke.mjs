// Duelo en la Chacra: prueba de humo. Abre el juego, revisa que no haya errores, prueba disparar,
// recoger, recargar, curarse y la explosión de un barril, y saca capturas desde varios puntos.
// Uso: node duelo-chacra/tests/smoke.mjs [--shots]
import { createRequire } from 'node:module';
import { mkdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const root = fileURLToPath(new URL('..', import.meta.url));
const shots = process.argv.includes('--shots');
const out = root + 'tests/capturas/';
if (shots) mkdirSync(out, { recursive: true });

const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH || undefined, args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
const errors = [];
page.on('pageerror', e => errors.push('pageerror: ' + e.message));
page.on('console', m => { if (m.type() === 'error') errors.push('console: ' + m.text()); });
await page.goto('file://' + root + 'index.html');
await page.waitForFunction(() => document.querySelector('#loading').hidden, null, { timeout: 60000 });
let fails = 0;
const ok = (c, msg) => { console.log((c ? '✔ ' : '✘ ') + msg); if (!c) fails++; };
const snap = async name => { if (shots) { await page.waitForTimeout(250); await page.screenshot({ path: out + name + '.png' }); } };
// avanza el juego con pasos fijos (el render por software va muy lento para esperar en tiempo real)
const step = ms => page.evaluate(s => DUELO.step(s), ms / 1000);

await page.waitForTimeout(800);
await snap('01-menu');
await page.click('[data-act=play]');
await page.waitForTimeout(600);
ok(await page.evaluate(() => DUELO.G.state === 'play'), 'empieza la partida');

const view = (x, y, z, yaw, pitch = 0) => page.evaluate(([x, y, z, yaw, pitch]) => { const P = DUELO.P; P.pos.set(x, y, z); P.vel.set(0, 0, 0); P.yaw = yaw; P.pitch = pitch; P.camY = y + P.eye; }, [x, y, z, yaw, pitch]);
await step(400);
await snap('02-casa-a');

// caminar hacia adelante
const before = await page.evaluate(() => DUELO.P.pos.x);
await page.keyboard.down('KeyW'); await step(900); await page.keyboard.up('KeyW');
const after = await page.evaluate(() => DUELO.P.pos.x);
ok(after > before + 1.5, 'camina hacia el frente (' + before.toFixed(1) + ' → ' + after.toFixed(1) + ')');

// disparar con la pistola
await view(-12, 0, -2, -Math.PI / 2, 0);
await step(200);
const mag0 = await page.evaluate(() => DUELO.WS.inv.pistola.mag);
await page.mouse.move(640, 360); await page.mouse.down(); await step(60); await page.mouse.up();
await step(250);
ok(await page.evaluate(() => DUELO.WS.inv.pistola.mag) === mag0 - 1, 'disparar gasta una bala');
await snap('03-centro');

// recarga automática al vaciar el cargador
await page.evaluate(() => { DUELO.WS.inv.pistola.mag = 1; });
await page.mouse.down(); await step(60); await page.mouse.up();
await step(2000);
ok(await page.evaluate(() => DUELO.WS.inv.pistola.mag) === 12, 'recarga sola al vaciar el cargador');

// recoger el rifle de su caja
await view(12, 0, -19.8, 0, -0.3);
await step(300);
const near = await page.evaluate(() => DUELO.ITEMS.near && DUELO.ITEMS.near.w);
ok(near === 'rifle', 'detecta la caja del rifle delante');
await snap('04-huerto-rifle');
await page.keyboard.press('KeyE');
await step(700);
ok(await page.evaluate(() => DUELO.WS.inv.rifle.owned && DUELO.WS.cur === 'rifle'), 'recoge el rifle y lo equipa');
await page.mouse.down({ button: 'right' }); await step(700);
await snap('05-rifle-mira');
await page.mouse.up({ button: 'right' });

// dianas: disparar a una
await page.evaluate(() => { const t = DUELO.ITEMS.targets[0]; const P = DUELO.P; P.pos.set(t.d.x - 6, 0, t.d.z - 1); const dx = t.d.x - P.pos.x, dz = t.d.z - P.pos.z; P.yaw = Math.atan2(-dx, -dz); P.pitch = Math.atan2(1.4 - P.eye, Math.hypot(dx, dz)); P.camY = P.eye; });
await step(300);
await page.evaluate(() => { DUELO.WS.inv.rifle.mag = 30; });
await page.mouse.down({ button: 'right' }); await step(600);
await page.mouse.down(); await step(900); await page.mouse.up();
await page.mouse.up({ button: 'right' });
await step(400);
ok(await page.evaluate(() => DUELO.G.stats.targets) >= 1, 'derriba una diana');
await snap('06-diana');

// subir al tanque y usar el francotirador
await view(22, 0, 18.6, Math.PI, 0);
await page.keyboard.down('KeyW'); await step(2600); await page.keyboard.up('KeyW');
const ty = await page.evaluate(() => DUELO.P.pos.y);
ok(ty > 5.8, 'sube la escalera del tanque (altura ' + ty.toFixed(2) + ')');
await page.evaluate(() => { const P = DUELO.P; P.pos.set(20.4, 6, 21.9); P.camY = 6 + P.eye; });
await step(200);
await page.keyboard.press('KeyE'); await step(700);
ok(await page.evaluate(() => DUELO.WS.cur === 'francotirador'), 'recoge el francotirador arriba del tanque');
await page.evaluate(() => { DUELO.P.yaw = Math.PI * 0.75; DUELO.P.pitch = -0.08; });
await snap('07-tanque');
await page.mouse.down({ button: 'right' }); await step(900);
await snap('08-mira-telescopica');
await page.mouse.up({ button: 'right' });

// barril explosivo: daño cerca
await page.evaluate(() => { const b = DUELO.ITEMS.barrels[0]; const P = DUELO.P; P.pos.set(b.x - 3, 0, b.z); P.camY = P.eye; P.yaw = -Math.PI / 2; DUELO.explodeBarrel(b); });
await step(250);
await snap('09-explosion');
const hp = await page.evaluate(() => DUELO.P.hp);
ok(hp < 100, 'la explosión de un barril quita vida (' + hp + ')');

// curarse con vendas
await page.evaluate(() => { DUELO.P.bandages = 2; DUELO.P.hp = Math.max(DUELO.P.hp, 50); DUELO.P.alive = true; });
const hp1 = await page.evaluate(() => DUELO.P.hp);
await page.keyboard.press('KeyQ'); await step(2400);
ok(await page.evaluate(() => DUELO.P.hp) > hp1, 'las vendas curan');

// dentro de la casa B, segundo piso
await view(25, 3, -1, Math.PI / 2, 0);
await step(400);
await snap('10-casa-b-piso2');
await view(-38, 1.2, 28, -Math.PI * 0.82, -0.05);
await step(400);
await snap('11-vista-general');
// 1 contra 1 con el bot
await page.evaluate(() => { if (document.pointerLockElement) document.exitPointerLock(); document.querySelector('#p-pause [data-act=quit]').click(); document.querySelector('[data-act=duel]').click(); });
await step(300);
ok(await page.evaluate(() => DUELO.G.mode === 'duelo' && DUELO.BOT.alive && DUELO.BOT.g.visible), 'empieza el duelo y aparece el bot');
ok(await page.evaluate(() => DUELO.findPath(29.5, -3.5, -28.5, 1.5).length > 0), 'el bot encuentra camino de su casa a la tuya');
const b0 = await page.evaluate(() => DUELO.BOT.pos.clone());
await step(3000);
const b1 = await page.evaluate(() => DUELO.BOT.pos.clone());
ok(Math.hypot(b1.x - b0.x, b1.z - b0.z) > 3, 'el bot se mueve por el mapa');
// a la vista y cerca: te dispara
await page.evaluate(() => { const B = DUELO.BOT, P = DUELO.P; P.hp = 100; P.alive = true; B.pos.set(-8, 0.06, 13); B.path = []; B.state = 'patrulla'; P.pos.set(-14, 0.06, 13.5); P.camY = P.eye; B.yaw = Math.PI / 2; });
let hurt = false;
for (let i = 0; i < 10 && !hurt; i++) { await page.evaluate(() => { const P = DUELO.P; P.pos.set(-14, 0.06, 13.5); DUELO.step(0.5); }); hurt = await page.evaluate(() => DUELO.P.hp < 100 || !DUELO.P.alive); }
ok(hurt, 'el bot te ve y te dispara');
await snap('12-duelo');
// tu disparo le quita vida y la baja suma al marcador
await page.evaluate(() => { const B = DUELO.BOT, P = DUELO.P; P.alive = true; P.hp = 100; const t = B.g.position; P.pos.set(t.x - 5, 0.06, t.z); P.yaw = Math.PI / 2 * -1; P.yaw = Math.atan2(-(t.x - P.pos.x), -(t.z - P.pos.z)); P.pitch = Math.atan2(1.2 - P.eye, 5); P.camY = P.eye + 0.06; B.on = false; DUELO.WS.inv.pistola.mag = 12; DUELO.WS.cur = 'pistola'; DUELO.WS.switchT = 0; DUELO.WS.cool = 0; });
await step(100);
const hp0 = await page.evaluate(() => DUELO.BOT.hp);
await page.evaluate(() => { DUELO.WS.cool = 0; DUELO.fire(); });
ok(await page.evaluate(h => DUELO.BOT.hp < h, hp0), 'tu disparo le quita vida al bot');
await page.evaluate(() => { const B = DUELO.BOT; B.on = true; while (B.alive) DUELO.hitBot(B.pos, 40, 2, 'body'); });
ok(await page.evaluate(() => DUELO.G.duel.me === 1 && document.querySelector('#sc-me').textContent === '1'), 'eliminar al bot suma un punto');
await page.evaluate(() => { DUELO.G.duel.me = 4; const B = DUELO.BOT; DUELO.step(4.5); while (B.alive) DUELO.hitBot(B.pos, 40, 2, 'body'); });
await page.waitForTimeout(1900);
ok(await page.evaluate(() => !document.querySelector('#ending').hidden && DUELO.G.state === 'end'), 'a las 5 bajas termina la partida');
await snap('13-fin');

const fps = await page.evaluate(() => DUELO.G.fps);
console.log('FPS en la prueba (render por software, no es la velocidad real): ' + fps);

ok(errors.length === 0, 'sin errores en la consola' + (errors.length ? ':\n  ' + errors.slice(0, 8).join('\n  ') : ''));
await browser.close();
console.log(fails ? fails + ' pruebas fallaron' : 'Todo bien');
process.exit(fails ? 1 : 0);
