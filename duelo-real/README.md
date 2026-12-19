# Duelo Real

1 contra 1, 2 contra 2 o 3 contra 3 en la vida real con la cámara del celular, en línea. Creado por Von Ehren.

- **Espacio cerrado:** pistola, escopeta, subfusil.
- **Espacio abierto:** pistola, rifle con punto rojo, francotirador con mira, y radar GPS para ubicar al rival.
- 1 poción de +50 por partida. Gana el equipo que gane 3 rondas (una ronda se gana cuando no queda nadie en pie del otro equipo). Sin fuego amigo.
- **Daño según la distancia:** la pistola pega más a media distancia (5–25 m), el subfusil y la escopeta de cerca, el rifle a media y larga, y el sniper cuanto más lejos. La tabla está en `ARMAS` de `server/worker.js` (y una copia para mostrarla en `RANGO` de `app/src/juego.js`).
- Pantalla de seguridad (fondo negro, letras blancas) cada vez que se abre.

## Armas (hechas en Blender)
`tools/armas_blender.py` modela las 5 armas con código en Blender: tamaño real, biseles, estrías, rieles, ranuras, miras, manos con guante y piezas que se mueven (corredera, cargador, corredera de la escopeta, cerrojo). Son diseños propios, sin marcas. Las exporta a `app/modelos/*.json` (formato compacto, ~15–25 mil triángulos cada una). En el juego llevan metal, polímero y goma con reflejos, luz que sigue a la de la cámara, balanceo al mover el celular, apuntar por la mira, casquillos y fogonazo.

```bash
python3 -m venv venv && venv/bin/pip install bpy==5.3.1
venv/bin/python tools/armas_blender.py            # todas
venv/bin/python tools/armas_blender.py -- rifle   # una
```

Se juega con el celular **en horizontal** (en Android se pone en pantalla completa y se bloquea el giro; en iPhone sale un aviso para girarlo).

## Cómo sabe a quién le diste
- **MediaPipe Pose** detecta hasta 3 personas en el mismo celular (la cámara no se graba ni se envía).
- **De lejos (aire libre):** la cámara graba en 1280×720 y se alternan dos detectores: uno mira toda la imagen y otro solo el centro con zoom (2,5× o el zoom de la mira), que es donde apuntas. Así se ve a alguien a 20–30 m que en la imagen completa mide pocos píxeles.
- **Luz de afuera:** los colores se comparan también solo por tono (el sol baja la saturación) y, durante la partida, el juego aprende cómo se ve la ropa de cada uno con la luz real. En 1 contra 1, si hay una sola persona a la vista se exige menos parecido.
- **Mi ropa:** cada jugador elige el color de arriba y de abajo (16 colores) y, si quiere, saca la foto del polo, que da el color exacto con la luz del lugar. En equipos es obligatorio antes de Listo.
- **Quién es quién** (`VISION.identificar`): cada persona de la cámara se compara con la ropa de todos los jugadores (torso y pantalón). Se reparte de la mejor pareja a la peor sin repetir, con seguimiento entre cuadros. Si el parecido es bajo, o si se parece casi igual a alguien del otro equipo, no se nombra a nadie ("No seguro"): el tiro no cuenta antes que darle a la persona equivocada.
- **El impacto** se calcula contra el esqueleto de todas las personas: cabeza (más daño), torso, brazos y piernas (menos daño). Si dos se tapan, cuenta la de adelante. Solo se manda al servidor si es un enemigo seguro; a un compañero le sale "¡Es tu compañero!".
- **El servidor** decide el daño (arma, distancia, zona) y frena el fuego amigo, los tiros más rápidos que el arma, los de un eliminado y las armas que no son del modo.

## Probar en la compu
```bash
npm install
npm run dev        # http://127.0.0.1:8787
npm test           # 1 contra 1 completo (tests/sala.mjs) y 2 contra 2 con 4 celulares (tests/equipos.mjs)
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
- La mira (color lima por defecto, se cambia en Ajustes) tiene borde negro para verse con sol y se pone roja con un rival en la mira. Cada tiro dice qué pasó: "¡Le diste!", "Fallaste · más a la derecha", "No veo a nadie", o quién te dio a ti. Arriba, un indicador dice si el juego te ve a tu rival.


- **Izquierda: Mira.** Un toque entra y otro sale; si lo mantienes, apuntas mientras lo aprietas (en Ajustes se puede dejar solo "Mantener").
- **Derecha: Disparar.** Las automáticas disparan mientras lo mantienes. Al lado, ↻ recarga (con anillo de progreso).
- Al zurdo (Ajustes → Mano izquierda) se cambian de lado.

## Publicado en la nube

- Dirección: **https://duelo-real.duelo-real.workers.dev**
- Desde una sesión de Claude en la nube se publica con `npm run nube` (con `CLOUDFLARE_API_TOKEN` y
  `CLOUDFLARE_ACCOUNT_ID`): los archivos de `app/` se suben a Workers KV (`scripts/subir-kv.mjs`) y el
  Worker los sirve desde ahí (`wrangler.nube.toml`), porque allí la subida de `[assets]` de wrangler no funciona.
- Desde tu compu sirve el `npm run deploy` normal (usa `[assets]`).
