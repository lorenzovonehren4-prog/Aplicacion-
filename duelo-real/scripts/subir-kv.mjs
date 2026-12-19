// Sube cada archivo de app/ a Workers KV (clave = ruta relativa). Lo usa `npm run nube`.
// Necesita CLOUDFLARE_API_TOKEN y CLOUDFLARE_ACCOUNT_ID en el entorno.
import { readFileSync, readdirSync, statSync } from 'node:fs';
import { join, relative } from 'node:path';
import { fileURLToPath } from 'node:url';

const raiz = fileURLToPath(new URL('../app/', import.meta.url));
const conf = readFileSync(new URL('../wrangler.nube.toml', import.meta.url), 'utf8');
const ns = conf.match(/binding = "ARCHIVOS"\s*\nid = "([0-9a-f]+)"/)[1];
const cuenta = process.env.CLOUDFLARE_ACCOUNT_ID, token = process.env.CLOUDFLARE_API_TOKEN;
if (!cuenta || !token) { console.error('Faltan CLOUDFLARE_ACCOUNT_ID o CLOUDFLARE_API_TOKEN'); process.exit(1); }

const archivos = [];
(function recorrer(d) {
  for (const n of readdirSync(d)) {
    const p = join(d, n);
    if (statSync(p).isDirectory()) recorrer(p);
    else if (!n.startsWith('__') && !n.startsWith('.')) archivos.push(p);
  }
})(raiz);

const base = `https://api.cloudflare.com/client/v4/accounts/${cuenta}/storage/kv/namespaces/${ns}/values/`;
let total = 0;
for (const p of archivos) {
  const clave = relative(raiz, p).split('\\').join('/');
  const datos = readFileSync(p);
  for (let intento = 1; ; intento++) {
    const r = await fetch(base + encodeURIComponent(clave), {
      method: 'PUT', headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/octet-stream' }, body: datos,
    });
    if (r.ok) break;
    if (intento >= 3) { console.error(`✘ ${clave}: ${r.status} ${await r.text()}`); process.exit(1); }
  }
  total += datos.length;
  console.log(`✓ ${clave} (${(datos.length / 1024).toFixed(0)} KB)`);
}
console.log(`${archivos.length} archivos, ${(total / 1048576).toFixed(1)} MB en KV`);
