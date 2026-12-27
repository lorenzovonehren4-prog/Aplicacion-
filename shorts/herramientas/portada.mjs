// Portada de un episodio: node herramientas/portada.mjs <episodio> [salida.jpg]. Lee la escena de herramientas/portadas.json
import { createRequire } from 'node:module'; import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const { chromium } = createRequire(import.meta.url)('playwright'); const R = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const [ep, sal] = process.argv.slice(2), P = JSON.parse(fs.readFileSync(path.join(R, 'herramientas/portadas.json')))[ep]; if (!P) throw new Error('sin portada: ' + ep);
const d = path.join(R, '.portada-' + ep); fs.mkdirSync(d, { recursive: true });
const e = { set: P.set, luz: P.luz, cam: ['portada', 'portada'], obj: P.obj.map(o => [...o, null].slice(0, 6)), gente: P.gente, big: '', shake: false };
fs.writeFileSync(path.join(d, 'ep.js'), 'window.EP=' + JSON.stringify({ estilo: 'tinta', modo: 'ingenio', era: P.era || 'xix', titulo: '', sub: '', hot: 'zzz', portada: P, escenas: [e] }));
const js = ['three.min', 'tres', 'mundo', 'mascota', 'cine', 'plano', 'objetos', 'cuartos', 'lugares', 'cortes', 'animales', 'historia', 'tinta'].map(x => `<script src="../motor/${x}.js"></script>`).join('');
fs.writeFileSync(path.join(d, 'escena.html'), `<!doctype html><meta charset="utf-8"><style>.tx,#tag{display:none!important}</style><body>${js}<script src="ep.js"></script><script src="../motor/auto3d.js"></script><script src="../motor/portada.js"></script>`);
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.addInitScript(t => { window.__TL__ = t; }, { total: 4, segs: [{ t: P.texto || 'a', pal: [0], dur: 3.8, start: 0, id: 's0' }] });
p.on('pageerror', x => { console.error('ERROR', x.message); process.exit(1); });
await p.goto('file://' + path.join(d, 'escena.html')); await p.waitForFunction(() => window.setT && window.ready); await p.evaluate(() => window.ready);
await p.evaluate(t => window.setT(t), P.t || 1.2); const o = path.resolve(sal || path.join(R, ep, 'portada.jpg')); await p.screenshot({ path: o, type: 'jpeg', quality: 93 }); await b.close(); fs.rmSync(d, { recursive: true }); console.log(o);
