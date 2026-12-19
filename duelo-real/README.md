# Duelo Real

1 contra 1 en la vida real con la cámara del celular, en línea. Creado por Von Ehren.

- **Espacio cerrado:** pistola, escopeta, subfusil.
- **Espacio abierto:** pistola, rifle con punto rojo, francotirador con mira, y radar GPS para ubicar al rival.
- 1 poción de +50 por partida. Gana quien gane 3 rondas.
- Pantalla de seguridad (fondo negro, letras blancas) cada vez que se abre.

## Armas (hechas en Blender)
`tools/armas_blender.py` modela las 5 armas con código en Blender: tamaño real, biseles, estrías, rieles, ranuras, miras, manos con guante y piezas que se mueven (corredera, cargador, corredera de la escopeta, cerrojo). Son diseños propios, sin marcas. Las exporta a `app/modelos/*.json` (formato compacto, ~15–25 mil triángulos cada una). En el juego llevan metal, polímero y goma con reflejos, luz que sigue a la de la cámara, balanceo al mover el celular, apuntar por la mira, casquillos y fogonazo.

```bash
python3 -m venv venv && venv/bin/pip install bpy==5.3.1
venv/bin/python tools/armas_blender.py            # todas
venv/bin/python tools/armas_blender.py -- rifle   # una
```

Se juega con el celular **en horizontal** (en Android se pone en pantalla completa y se bloquea el giro; en iPhone sale un aviso para girarlo).

## Cómo reconoce al rival
- **MediaPipe Pose** detecta hasta 3 personas en el mismo celular (la cámara no se graba ni se envía).
- **Foto del polo:** cada jugador guarda los colores de su polo y el juego solo cuenta como rival a quien lleve un polo parecido. A los demás les sale "No es tu rival".
- **El impacto** se calcula contra el esqueleto: cabeza (más daño), torso, brazos y piernas (menos daño). La distancia se estima por el tamaño del torso.
- **El servidor** decide el daño y frena los tiros más rápidos que el arma, o con armas que no son del modo.

## Probar en la compu
```bash
npm install
npm run dev        # http://127.0.0.1:8787
npm test           # dos "celulares" juegan una partida completa (tests/sala.mjs)
```

## Ponerlo en internet (Cloudflare, gratis)
1. Crea una cuenta en cloudflare.com (si eres menor de edad, con un adulto).
2. `npx wrangler login`
3. `npm run deploy` → te da una dirección `https://duelo-real.<tu-cuenta>.workers.dev`.

Hace falta HTTPS para la cámara, el GPS y la brújula: Cloudflare ya lo da. No funciona dentro de un Artifact de Claude porque ahí la cámara está bloqueada.

## Archivos
- `server/worker.js`: Worker + Durable Object `Sala` (salas de 4 números por WebSocket, vida, rondas, daño).
- `app/`: la página. `src/vision.js` (cámara, personas, polo, impacto), `src/juego.js` (pantallas y partida), `src/arma3d.js` (armas 3D de juguete con punta naranja), `src/net.js`, `src/geo.js`, `src/audio.js`.
- `scripts/preparar.mjs`: copia MediaPipe y baja los modelos (no van en git, pesan ~35 MB).

## App Store (después)
Se envuelve con Capacitor. Hace falta una cuenta de Apple Developer (99 USD al año; si eres menor de edad, a nombre de un adulto) y una Mac con Xcode o un servicio de compilación en la nube. Apple revisa con cuidado los juegos de apuntar a personas, y más con armas realistas: puede pedir cambios o rechazarlo (en Google Play es más fácil). Conviene enviarlo con clasificación por edad 12+ o 17+ y dejar clara la pantalla de seguridad.

## Fotos de las armas (menús)

Las fotos de estudio de `app/img/arma-*.webp` salen de los mismos modelos de Blender, renderizadas con Cycles y sin manos:

```bash
venv/bin/python tools/fotos_armas.py            # las 5
venv/bin/python tools/fotos_armas.py -- rifle   # una sola
```

## Controles en la partida

- **Izquierda: Mira.** Un toque entra y otro sale; si lo mantienes, apuntas mientras lo aprietas (en Ajustes se puede dejar solo "Mantener").
- **Derecha: Disparar.** Las automáticas disparan mientras lo mantienes. Al lado, ↻ recarga (con anillo de progreso).
- Al zurdo (Ajustes → Mano izquierda) se cambian de lado.

## Publicado en la nube

- Dirección: **https://duelo-real.duelo-real.workers.dev**
- Desde una sesión de Claude en la nube se publica con `npm run nube` (con `CLOUDFLARE_API_TOKEN` y
  `CLOUDFLARE_ACCOUNT_ID`): los archivos de `app/` se suben a Workers KV (`scripts/subir-kv.mjs`) y el
  Worker los sirve desde ahí (`wrangler.nube.toml`), porque allí la subida de `[assets]` de wrangler no funciona.
- Desde tu compu sirve el `npm run deploy` normal (usa `[assets]`).
