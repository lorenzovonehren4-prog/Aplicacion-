# Duelo Real

1 contra 1 en la vida real con la cámara del celular, en línea. Creado por Von Ehren.

- **Espacio cerrado:** pistola, escopeta, subfusil.
- **Espacio abierto:** pistola, rifle con punto rojo, francotirador con mira, y radar GPS para ubicar al rival.
- 1 poción de +50 por partida. Gana quien gane 3 rondas.
- Pantalla de seguridad (fondo negro, letras blancas) cada vez que se abre.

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
Se envuelve con Capacitor. Hace falta una cuenta de Apple Developer (99 USD al año; si eres menor de edad, a nombre de un adulto) y una Mac con Xcode o un servicio de compilación en la nube. Apple revisa con cuidado los juegos de apuntar a personas: por eso las armas son de estilo juguete, con punta naranja.
