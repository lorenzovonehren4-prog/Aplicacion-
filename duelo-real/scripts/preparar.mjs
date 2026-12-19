// Copia MediaPipe desde node_modules y baja los modelos de detección de personas.
// No se guardan en git porque pesan ~35 MB. Correr antes de "npm run dev" o "npm run deploy".
import { cpSync, existsSync, mkdirSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const raiz = join(dirname(fileURLToPath(import.meta.url)), '..');
const mp = join(raiz, 'node_modules/@mediapipe/tasks-vision');
const dest = join(raiz, 'app/vendor/mediapipe');
if (!existsSync(mp)) { console.error('Falta @mediapipe/tasks-vision: corre "npm install" primero.'); process.exit(1); }
mkdirSync(dest, { recursive: true });
cpSync(join(mp, 'vision_bundle.mjs'), join(dest, 'vision_bundle.mjs'));
for (const f of ['vision_wasm_internal.js', 'vision_wasm_internal.wasm', 'vision_wasm_nosimd_internal.js', 'vision_wasm_nosimd_internal.wasm'])
  cpSync(join(mp, 'wasm', f), join(dest, f));
console.log('MediaPipe copiado');

const modelos = {
  'pose_landmarker_lite.task': 'https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/latest/pose_landmarker_lite.task',
  'pose_landmarker_full.task': 'https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_full/float16/latest/pose_landmarker_full.task',
};
mkdirSync(join(raiz, 'app/models'), { recursive: true });
for (const [nombre, url] of Object.entries(modelos)) {
  const f = join(raiz, 'app/models', nombre);
  if (existsSync(f)) { console.log(nombre, 'ya está'); continue; }
  const r = await fetch(url);
  if (!r.ok) { console.error('No se pudo bajar', nombre, r.status); process.exit(1); }
  writeFileSync(f, Buffer.from(await r.arrayBuffer()));
  console.log(nombre, 'bajado');
}
