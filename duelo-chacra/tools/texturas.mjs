// Duelo en la Chacra: mete las texturas de assets/tex (JPG de Poly Haven, CC0, reducidas a 512 px)
// dentro de src/tex.js como data URI, para que el juego también abra con file:// (WebGL no acepta
// imágenes de file:// porque cuenta como otro origen). Uso: node duelo-chacra/tools/texturas.mjs
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const root = new URL('..', import.meta.url).pathname;
const dir = join(root, 'assets/tex');
const files = readdirSync(dir).filter(f => f.endsWith('.jpg')).sort();
let out = "'use strict';\n// Generado por tools/texturas.mjs: no editar a mano. Texturas de Poly Haven (CC0).\nconst TEX_DATA = {\n";
let total = 0;
for (const f of files) {
  const b = readFileSync(join(dir, f));
  total += b.length;
  out += `  ${JSON.stringify(f.replace('.jpg', ''))}: 'data:image/jpeg;base64,${b.toString('base64')}',\n`;
}
out += '};\n';
writeFileSync(join(root, 'src/tex.js'), out);
console.log(files.length + ' texturas, ' + Math.round(total / 1024) + ' KB');
