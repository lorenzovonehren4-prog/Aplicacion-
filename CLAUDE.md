# Anonymous Games (portal)

Portal que junta los juegos del repositorio. Todo el texto en español. Sin compilación: scripts clásicos (no módulos) para que también abra con `file://`.

- `index.html`: estructura fija (intro, cabecera con los botones de arriba a la derecha: about:blank, sonido y perfil; `#view`, panel del perfil, avisos).
- El botón about:blank (`openBlank` en `portal.js`) abre una pestaña `about:blank` titulada "Classes" con el portal en un iframe. El usuario lo llama "el botón de siempre": tiene que estar arriba a la derecha.
- Juegos: `formula-3d/` (Ápice GP; el portal usa `formula-3d/apice-gp.html`, ver README para rearmarlo), `karting/`, `codigo-rojo/`, `cornisa/`, `combi-rush/`, `fuga-urbana/`, `sazon-tycoon/`, `modo-carrera-futbol/`, `tower-defense/`, `escalada/`, `mind-escape/`, `ultimo-disparo/` (francotirador 3D: 30 misiones, armería; prueba en `ultimo-disparo/tests/smoke.mjs`), `brujula-politica/` (test de ideología de 60 preguntas, un solo archivo; portadas con `node portal/tools/portada-brujula.mjs`, prueba en `portal/tests/brujula.mjs`).
- `portal/games.js`: `GAMES` (catálogo; `box` es la carátula con logo que usa el estante del inicio, se rearma con `node portal/tools/caratulas.mjs`; el fondo es una foto real en plena partida de `portal/tools/fotos/`, que saca `node portal/tools/fotos.mjs [id]` con una cámara de portada), `SOON` (fichas "Próximamente"), `CATS` (categorías). `progress()` de cada juego lee su guardado en `localStorage` (`kartodromo-save-v1`, `codigorojo_v1`, `cornisa_v1`, `sazon_tycoon_v1`, `combirush_v1`, `fuga-urbana-v1`, `mcf_save_v1`/`mcf_hall_v1`, `reino-en-guardia-perfil-v1`, `dontlookup.v1`, `mindEscape_progress`, `ultimo_disparo_v1`, `brujula_politica_v1`; Ápice GP usa IndexedDB y no se lee): si un juego cambia su formato, actualizar esa función.
- `portal/portal.js`: rutas por ancla simple (`#inicio`, `#biblioteca`, `#logros`, `#juego-<id>`; el visor de Claude sólo deja pasar anclas así), inicio como menú de consola (`renderDash`, `setSel`, estante `.shelf` de `.gcard`, mando en `padLoop`), `renderLibrary`, `renderAch`, vistas como plantillas de texto, perfil `P` (clave `anonymousGames_v1`), niveles (`levelOf`), insignias (`ACH`, `checkAch`), sonido (`SFX`, Web Audio), reproductor (`startGame` mete el juego en un `iframe`; `stopGame` lo quita al salir).
- `portal/portal.css`: tokens en `:root`, adaptable a 320 px, respeta `prefers-reduced-motion`.
- Nada de `alert()`/`confirm()`: avisos con `toast()`, confirmaciones con doble toque.
- No tocar los juegos para integrarlos: el portal sólo los enmarca y lee su guardado.

Se publica como Artifact de Claude (no GitHub Pages): `node portal/tools/artifact.mjs <carpeta>` arma la página y el mapa de archivos.

- Mientras se juega, `body.playing` apaga el fondo animado y el desenfoque de la cabecera para dejarle la máquina al juego.
- Kartódromo, Combi Rush y Modo Carrera Fútbol tienen resolución dinámica (`adaptResolution`): bajan píxeles si van a menos de ~45 FPS.

Pruebas: `CHROMIUM_PATH=... node portal/tests/portal.mjs --shots` y `node portal/tests/botones.mjs` (todos los botones) (capturas en `portal/tests/capturas/`, ignoradas por git).

## Taxi Mundi (`taxi-mundi/`)

Juego 3D de taxi para computadora, con su propia página (no está en el portal). Un solo mundo abierto: playa art déco, París, Roma, Andes y autódromo. Scripts clásicos con espacio de nombres `TM`.

- `src/mapa.js` (trazos de calles y alturas), `mundo.js` (edificios, casas, choques), `grafica.js` (three.js: niveles de detalle, oclusión, reflejos, luz), `vehiculos.js` (física, tráfico, rutas, piloto), `juego.js` (taxi, carreras, policía, economía, cámara; guardado `taxi_mundi_v1`), `red.js` (amigos con la capacidad `room`, sólo `presence`), `frases.js` (todo lo que se dice en voz alta: pasajeros `TIPOS`, central `LOLA`, reparto `ELENCO`), `sonido.js` (toca las grabaciones de `src/audio/`), `interfaz.js`, `tutorial.js` (lección de 11 pasos `PASOS` y consejos de primera vez `CONS`), `extras.js` (metas del día, fantasma y modo foto), `camaras.js` (7 vistas en `TM.CAMARAS`, interior del carro y vistas del garaje), `servicios.js` (tanque, gasolineras, grúa y talleres), `gps.js` (maniobras `TM.maniobras`, voz, hora de llegada, límite de velocidad y destinos del mapa) y `principal.js` (bucle, teclado, clima). `camaras.js`, `servicios.js` y `gps.js` amplían `TM.Juego` y `TM.Interfaz` envolviendo sus funciones: cargan después de ambos; ojo con repetir nombres de campos (`ui.lT` ya existe).
- Gasolineras y talleres: la lista es `TM.SERVICIOS` (`mapa.js`); `mundo.js` aplana el lote, abre la vereda y los deja en `W.serv` con `P(u,v,y)` (coordenadas del lote, +v hacia la calle). El garaje abierto en un taller usa `J.sitio`; en casa queda vacío.
- Gasolina: no se gasta en carreras, en la lección ni de pasajero, y sin ella el carro sigue despacio (nunca se queda bloqueado). `gps.sv` marca una parada de servicio: manda sobre el viaje y luego el GPS sigue con el pasajero.
- Carros: los nuevos van siempre al final de `TM.CARROS`, porque en línea viaja su posición en la lista. `PRESTA` (`sonido.js`) dice qué motor usa cada uno; `MEZCLA` (`vehiculos.js`), cuáles circulan en cada ciudad.
- `src/modelos.js` no se edita a mano: sale de Blender con `tools/atlas.py` y `tools/exporta.py`, que junta `autos.py`, `autos2.py`, `servicio.py` (gasolinera, taller, interior del carro) y demás; `tools/revisa.py` busca caras al revés (las de árboles son normales) (necesita `bpy`, `pillow` y las alturas reales de Machu Picchu).
- Fluidez: `calienta()` sube todo a la tarjeta gráfica antes de jugar; `ponEscala()` baja píxeles sin recrear nada y el bucle la ajusta solo; con `op.qa` también baja la calidad. Para pruebas: `?q=0|1|2` fija la calidad y `?frio=1` salta el calentamiento.
- Sonido: `src/audio/` no se edita a mano. `efectos.js` se abre durante la carga; `voz_lola.js`, `voces.js` y cada radio `r_<ciudad>.js` se traen después con `TM.trae`. Cada lazo trae 0.2 s de sobra a cada lado y se repite sólo el centro (el relleno del MP3 no se oye).
- Motores: 9 lazos por carro, sacados de un acelerón real con `tools/motores.py`. Todos tienen los mismos ciclos y una sola fuente (`M.giro`) les marca el paso: si se mueve la velocidad de uno solo, se desfasan y suena falso.
- Rearmar el audio: `tools/musica.py` (radios, banco FluidR3 GM), `tools/voces.py` (Kokoro-82M; graba sólo las frases nuevas) y luego `tools/audios.py` (recorta grabaciones CC0/CC BY de FSD50K y escribe `creditos.js`, que se muestra en Opciones). Una frase cambiada sin regrabar sale sólo como texto; la prueba `ayuda` lo detecta.
- Una función de sombreador que use `fwidth` va en `FS_MOD`, no en `COMUN`. La reverberación se crea con la frecuencia del contexto: Chrome rechaza otra.
- Guardado: `tut` (lección vista), `lic` (premio cobrado), `tips` (consejos ya mostrados), `met` (metas del día), `autos[k].g` (tanque, de 0 a 1; sin valor = lleno), `op.cam` y `op.gpsv`. El fantasma va aparte, en `taxi_mundi_fantasma_v1`. Las pruebas ponen `S.tut = 1` para entrar directo.
- Yaw 0 mira a −Z; se maneja por la derecha; los materiales van en el alfa del color (`LISO`, `METAL`, `NEON`, `PINTURA`…).
- Lo que llega de otros jugadores se valida en `red.js` y entra con `textContent`.
- La página publicada declara dos capacidades: `room` (amigos) y `downloads` (guardar fotos).
- Pruebas: `for p in manejo taxi carreras garaje leccion ayuda extras servicios gps camaras; do node taxi-mundi/tests/juego.mjs $p & done; wait` (de a 4 a la vez), `node taxi-mundi/tests/en_linea.mjs` (dos jugadores con sala falsa) y `node taxi-mundi/tests/sonido.mjs [carpeta]` (graba el audio fuera de línea, motor por motor, y mide niveles). `manejo` revisa además que ningún edificio tape una calle.
