// Junta todo en un solo archivo: node armar.mjs <carpeta horneada> <salida.html> [carpeta con node_modules]
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const [h, out, nm = '..'] = process.argv.slice(2).map(p => path.resolve(p)), aqui = path.dirname(new URL(import.meta.url).pathname), rq = createRequire(path.join(nm || path.resolve(aqui, '..'), 'x.js')), esbuild = rq('esbuild');
const b64 = f => fs.readFileSync(f).toString('base64'), lee = f => fs.readFileSync(path.join(aqui, 'src', f), 'utf8'), fuente = n => `data:font/woff2;base64,${b64(path.join(nm, 'node_modules', n))}`;
const js = (await esbuild.build({ entryPoints: [path.join(aqui, 'src/app.js')], bundle: true, minify: true, write: false, format: 'iife', target: 'es2021', nodePaths: [path.join(nm, 'node_modules')] })).outputFiles[0].text;
const css = lee('estilo.css').replace('/*F1*/', () => fuente('@fontsource/yeseva-one/files/yeseva-one-latin-400-normal.woff2')).replace('/*F2*/', () => fuente('@fontsource-variable/figtree/files/figtree-latin-wght-normal.woff2'));
const img = {}; for (const f of fs.readdirSync(h)) if (f.endsWith('.webp')) img[f.replace(/^t-/, '').replace('.webp', '')] = 'data:image/webp;base64,' + b64(path.join(h, f));
// las medidas reales viven en privado/ y no se suben
const P = JSON.parse(fs.readFileSync(path.join(aqui, 'privado/plano.json')));
const plano = Object.fromEntries(['grosor', 'cuartos', 'muros', 'suelos', 'vallas', 'bloques', 'muebles', 'plantas', 'recorrido', 'web'].map(k => [k, P[k]]));
const datos = { plano, casa: JSON.parse(fs.readFileSync(path.join(h, 'casa.json'))), img, bin: b64(path.join(h, 'casa.bin')) };
const html = lee('index.html').replace('/*CSS*/', () => css).replace('<!--DATOS-->', () => `<script>window.DATOS=${JSON.stringify(datos).replace(/</g, '\\u003c')}</script>\n<script>${js.replace(/<\/script/gi, '<\\/script')}</script>`);
fs.writeFileSync(out, html); console.log(out, (html.length / 1e6).toFixed(1), 'MB');
