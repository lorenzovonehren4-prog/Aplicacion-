// Renderiza un short: node motor/render.mjs <carpeta> [salida.mp4] | node motor/render.mjs <carpeta> --fotos 1,5,9
import { createRequire } from 'node:module';
import { spawn, spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const { chromium } = createRequire(import.meta.url)('playwright');
const [dirArg, ...rest] = process.argv.slice(2);
const dir = path.resolve(dirArg);
const TL = JSON.parse(fs.readFileSync(path.join(dir, 'timeline.json'), 'utf8'));
const FPS = 30;
const browser = await chromium.launch();
async function abrir(b = browser) {
  const page = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.addInitScript(tl => { window.__TL__ = tl; }, TL);
  page.on('pageerror', e => { console.error('ERROR', e.message); process.exit(1); });
  await page.goto('file://' + path.join(dir, 'escena.html'));
  await page.waitForFunction(() => window.setT && window.ready);
  await page.evaluate(() => window.ready); return page;
}
const page = await abrir();
if (rest[0] === '--tomas') { fs.writeFileSync(path.join(dir, 'tomas.json'), JSON.stringify(await page.evaluate(() => window.__TOMAS || []))); await browser.close(); process.exit(0); }
if (rest[0] === '--cortes') { fs.writeFileSync(path.join(dir, 'cortes.json'), JSON.stringify(await page.evaluate(() => window.__CORTES || []))); await browser.close(); process.exit(0); }
if (rest[0] === '--fotos') {
  fs.mkdirSync(path.join(dir, 'fotos'), { recursive: true });
  for (const t of rest[1].split(',').map(Number)) {
    await page.evaluate(t => window.setT(t), t);
    await page.screenshot({ path: path.join(dir, 'fotos', `t${String(t.toFixed(2)).padStart(6, '0')}.jpg`), type: 'jpeg', quality: 80 });
  }
  await browser.close(); process.exit(0);
}
if (rest[0] === '--inicio') { // rehace sólo los 3 primeros segundos (--inicio 2: los 6 primeros, dos tramos) y los empalma con el resto del vídeo ya grabado
  const NT = Math.max(1, +rest[1] || 1);
  const v = path.join(dir, path.basename(dir) + '.mp4'), T = path.join(dir, '.ini'), HQ = await page.evaluate(() => !!window.__HQ); fs.mkdirSync(T, { recursive: true });
  const x = (...a) => new Promise((ok, mal) => spawn('ffmpeg', ['-v', 'error', '-y', ...a], { stdio: 'inherit' }).on('close', c => c ? mal(new Error('ffmpeg ' + c)) : ok()));
  for (let i = 0; i < 90 * NT; i++) { await page.evaluate(t => window.setT(t), i / FPS); await page.screenshot({ path: path.join(T, String(i).padStart(3, '0') + '.jpg'), type: 'jpeg', quality: HQ ? 97 : 92 }); }
  await browser.close(); const a = path.join(T, 'a.mp4'), b = path.join(T, 'b.mp4'), l = path.join(T, 'l.txt');
  await x('-framerate', String(FPS), '-i', path.join(T, '%03d.jpg'), '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-maxrate', '10M', '-bufsize', '20M', '-pix_fmt', 'yuv420p', a);
  await x('-ss', String(3 * NT), '-i', v, '-an', '-c', 'copy', b); fs.writeFileSync(l, `file '${a}'\nfile '${b}'`);
  await x('-f', 'concat', '-safe', '0', '-i', l, '-i', v, '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', path.join(T, 'v.mp4'));
  fs.renameSync(path.join(T, 'v.mp4'), v); fs.rmSync(T, { recursive: true }); console.log('inicio nuevo', dir); process.exit(0);
}
const out = path.resolve(rest[0] || path.join(dir, 'video.mp4'));
const HQ = await page.evaluate(() => !!window.__HQ);
// Se graba por tramos de 3 s en <carpeta>/.tramos: si el servidor se reinicia, al relanzar sigue donde quedó. PAR=páginas a la vez.
const n = Math.round(TL.total * FPS), LT = 90, TD = path.join(dir, '.tramos');
const huella = crypto.createHash('md5');
const js = d => fs.existsSync(d) ? fs.readdirSync(d).filter(f => /\.(js|html|css)$/.test(f)).sort().map(f => path.join(d, f)) : [];
const motor = path.dirname(new URL(import.meta.url).pathname), props = path.join(motor, '../herramientas/props', path.basename(dir) + '.js');
for (const f of [path.join(dir, 'timeline.json'), ...js(dir), ...js(motor), ...(fs.existsSync(props) ? [props] : [])]) huella.update(fs.readFileSync(f));
const H = huella.digest('hex'), sello = path.join(TD, 'huella');
if (!fs.existsSync(sello) || fs.readFileSync(sello, 'utf8') !== H) { fs.rmSync(TD, { recursive: true, force: true }); fs.mkdirSync(TD, { recursive: true }); fs.writeFileSync(sello, H); }
const cierra = p => new Promise((ok, mal) => p.on('close', c => c ? mal(new Error('ffmpeg ' + c)) : ok()));
const tramo = k => path.join(TD, String(k).padStart(3, '0') + '.mp4'), K = Math.ceil(n / LT), cola = [];
for (let k = 0; k < K; k++) if (!fs.existsSync(tramo(k))) cola.push(k);
async function obrero(pg) {
  while (cola.length) {
    const k = cola.shift(), tmp = tramo(k) + '.parte';
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-maxrate', '10M', '-bufsize', '20M', '-pix_fmt', 'yuv420p', '-f', 'mp4', tmp], { stdio: ['pipe', 'inherit', 'inherit'] });
    const fin = cierra(ff);
    for (let i = k * LT; i < Math.min(n, (k + 1) * LT); i++) {
      await pg.evaluate(t => window.setT(t), i / FPS);
      const buf = await pg.screenshot({ type: 'jpeg', quality: HQ ? 97 : 92 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    }
    ff.stdin.end(); await fin; fs.renameSync(tmp, tramo(k));
  }
}
const pags = [page]; for (let i = 1; i < Math.min(+process.env.PAR || 1, cola.length); i++) pags.push(await abrir(await chromium.launch()));
await Promise.all(pags.map(obrero)); await Promise.all(pags.map(p => p.context().browser().close()));
const lista = path.join(TD, 'lista.txt'); fs.writeFileSync(lista, Array.from({ length: K }, (_, k) => `file '${tramo(k)}'`).join('\n'));
// ganancia fija (el loudnorm dinámico subía el silencio de antes del giro y el golpe salía disparado) y AAC a 320k (a 192k se pasaba de 0 dB); el lowpass evita picos del AAC en los golpes secos (w22 llegó a +2,3 dB)
const med = spawnSync('ffmpeg', ['-hide_banner', '-i', path.join(dir, 'audio.wav'), '-af', 'ebur128', '-f', 'null', '-'], { encoding: 'utf8' }).stderr.match(/I:\s*(-?[\d.]+) LUFS/g).pop().match(/-?[\d.]+/)[0];
await cierra(spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lista, '-i', path.join(dir, 'audio.wav'), '-c:v', 'copy',
  '-af', `volume=${(-14.3 - med).toFixed(2)}dB,lowpass=f=15500,aresample=192000,alimiter=limit=0.72:level=0:attack=1:release=60`, '-ar', '48000', '-c:a', 'aac', '-b:a', '320k', '-movflags', '+faststart', out], { stdio: 'inherit' }));
fs.rmSync(TD, { recursive: true, force: true });
console.log('listo', out);
