// Portada de un episodio: node herramientas/portada.mjs <episodio> [salida.jpg]. Lee la escena de herramientas/portadas.json
import { createRequire } from 'node:module'; import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const { chromium } = createRequire(import.meta.url)('playwright'); const R = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const [ep, sal] = process.argv.slice(2), P = JSON.parse(fs.readFileSync(path.join(R, 'herramientas/portadas.json')))[ep]; if (!P) throw new Error('sin portada: ' + ep);
const pr0 = x => fs.existsSync(path.join(R, 'herramientas/props', x + '.js'));
const d = path.join(R, '.portada-' + ep); fs.mkdirSync(d, { recursive: true });
const J = P.esc || 0, TL = pr0(ep) || P.original ? JSON.parse(fs.readFileSync(path.join(R, ep, 'timeline.json'))) : { total: 4, segs: [{ t: P.texto || 'a', pal: [0], dur: 3.8, start: 0, id: 's0' }] };
const e = { set: P.set, luz: P.luz, cam: ['portada', 'portada'], obj: [['rayos', 0, 12, -40, 1.6], ...(P.cosas || []).map((c, i) => ['cosa' + i, c[1], c[2], c[3], 1]), ...(P.obj || []).filter(o => o[0] !== 'rayos')].map(o => [...o, null].slice(0, 6)), gente: P.gente, big: '', shake: false };
// P.original: segundo del propio vídeo que hace de portada (sin textos); P.zoom=[escala,x%,y%]
if (P.original) fs.copyFileSync(path.join(R, ep, 'ep.js'), path.join(d, 'ep.js')); else fs.writeFileSync(path.join(d, 'ep.js'), 'window.EP=' + JSON.stringify({ estilo: 'tinta', modo: 'ingenio', era: P.era || 'xix', titulo: '', sub: '', hot: 'zzz', portada: { ...P, t: P.t || TL.segs[J].start + 1.2 }, escenas: TL.segs.map((x, i) => i === J ? e : { set: 'espacio', luz: 'dia', cam: ['portada', 'portada'], obj: [], gente: [], big: '' }) }));
const pr = fs.existsSync(path.join(R, 'herramientas/props', ep + '.js')) ? `<script src="../herramientas/props/${ep}.js"></script>` : '';
const js = ['three.min', 'tres', 'mundo', 'mascota', 'cine', 'plano', 'objetos', 'cuartos', 'lugares', 'cortes', 'animales', 'historia', 'tinta'].map(x => `<script src="../motor/${x}.js"></script>`).join('');
fs.writeFileSync(path.join(d, 'escena.html'), `<!doctype html><meta charset="utf-8"><style>.tx,#tag{display:none!important}body{overflow:hidden}canvas{filter:saturate(${P.sat || 1}) contrast(${P.sat ? 1.06 : 1});transform:scale(${(P.zoom || [1])[0]});transform-origin:${(P.zoom || [1, 50, 50])[1]}% ${(P.zoom || [1, 50, 50])[2]}%}</style><body>${js}<script src="ep.js"></script>${pr}<script src="../motor/auto3d.js"></script>${P.original ? '' : '<script src="../motor/portada.js"></script>'}`);
if (sal === '--abre') { // la portada pasa a ser el primer segundo del vídeo
  fs.rmSync(d, { recursive: true }); if (P.original) throw new Error('portada sacada del propio vídeo: no hace falta');
  fs.writeFileSync(path.join(R, ep, 'abre.js'), `EP.portada=${JSON.stringify({ ...P, t: .4 })};EP.abre=${JSON.stringify(e)};`);
  const f = path.join(R, ep, 'escena.html'), h = fs.readFileSync(f, 'utf8'), a = '<script src="../motor/auto3d.js"></script>';
  if (!h.includes('abre.js')) fs.writeFileSync(f, h.replace(a, '<script src="abre.js"></script><script src="../motor/portada.js"></script>' + a)); console.log('abre', ep); process.exit(0); }
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.addInitScript(t => { window.__TL__ = t; }, TL);
p.on('pageerror', x => { console.error('ERROR', x.message); process.exit(1); });
await p.goto('file://' + path.join(d, 'escena.html')); await p.waitForFunction(() => window.setT && window.ready); await p.evaluate(() => window.ready);
await p.evaluate(t => window.setT(t), P.original || P.t || (TL.segs[J].start + 1.2)); const o = path.resolve(sal || path.join(R, ep, 'portada.jpg')); await p.screenshot({ path: o, type: 'jpeg', quality: 93 }); await b.close(); fs.rmSync(d, { recursive: true }); console.log(o);
