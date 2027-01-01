# Ayahuasca: la casona en 3D (borrador)

Página de presentación con un recorrido 3D para el celular. Proyecto aparte: no forma parte del portal de juegos.

**Estado:** el recorrido usa las medidas del plano de arquitectura (segundo piso) y los muebles medidos en las fotos. Tienda y depósito van vacíos porque faltan fotos. Los acabados de la fachada, el jardín, el patio, la cocina y el salón del bar son supuestos. En el cuarto de las máscaras hay seis, cada una sobre su sofá: la del marco amarillo (`m5`) es provisional, una copia recoloreada de la morada, hasta tener su foto.

El segundo piso es una cuadrícula de 3 × 3. Arriba: cocina, botellas (con el balcón afuera) y máscaras. Al medio: pasillo de la cocina con palos y tienda, barra y bar. El cuarto de las máscaras es un rectángulo largo que baja hasta el bloque del medio. Abajo: trepador, vitrinas y asientos. La cocina sólo se abre al pasillo que sale de la barra; a las máscaras se entra directo por la puerta izquierda del lado derecho de la barra; la otra lleva al bar.

- `privado/plano.py` → `privado/plano.json`: la distribución con las medidas reales (cuartos, muros, puertas, muebles, luces, máscaras y ruta), en metros. **No se sube** (`.gitignore`): el repositorio es público. Sin ese archivo la casa no se arma.
- `blender/plano.py` y `plano.json`: la distribución anterior, aproximada, en el formato viejo. Sólo la usa `blender/aerea.py`.
- `blender/fotos.py <fotos> <carpeta>/fotos`: saca texturas de las fotos reales. Ni las fotos ni esas texturas se suben: el repositorio es público.
- `blender/texturas.py <carpeta>`: dibuja capitoné, tejidos, puertas, barandas y licores.
- `blender/aerea.py <carpeta> <salida.png> [muestras] [tamaño %]` y `blender/rotulos.py`: vista aérea sin techo, con números y nombres (`rotulos.json`).
- `blender/bajar.py <carpeta>`: baja cinco materiales CC0 de Poly Haven.
- `blender/base.py` (materiales, formas y luces), `blender/muebles.py` (cada mueble, mirando las fotos; `tapizado` hace los cojines y puffs con ribete, parches, puntos y bandas de tejido), `blender/cocina.py` (la cocina, con medidas del plano y acabados inventados).
- `blender/casa.py <carpeta> <salida>`: levanta la casa y, con `blender/hornea.py`, hornea la luz y la exporta. Con `--fotos 24 --cuarto barra,palos` sólo saca fotos de los ambientes; con `--vistas "x,y,z,giro,mira,campo;…"`, desde donde uno quiera; `--reves 1 --fotos 2` pinta de rojo las caras al revés. El horneado bueno: `--muestras 112 --muestrasMapa 112 --rayos 26000` (unos 20 minutos). Necesita `bpy` 5.2, scipy y Pillow con Python 3.13.
- `blender/tarjetas.py <fotos> <salida>`: pasa esas fotos a `.webp` para la página.
- `blender/luz.py <salida> [1|2]`: limpia la luz de muros y muebles (2, más fuerte, para un horneado rápido) y rellena lo que quedó dentro de un muro.
- `armar.mjs <salida> <archivo.html> <carpeta con node_modules>`: junta todo en un solo HTML. Necesita `three`, `esbuild`, `@fontsource/yeseva-one` y `@fontsource-variable/figtree`.
- `pruebas/recorrido.mjs <archivo.html> <capturas> [logica|celular|compu]`: prueba el recorrido.

El botón «Ver cómo se armó» (`armarse` en `src/app.js`) repite la onda que pasa del plano a la maqueta y a los materiales reales; también sale la primera vez que se entra por el jardín.

En la web sólo se dibuja lo que se alcanza a ver desde donde uno está (`ve` en `casa.json`), y la resolución baja sola si el celular va lento.

**Falta:** la foto de la sexta máscara, fotos de la cocina, de los cuartos vacíos, de la fachada y del patio; las notas de la arquitecta (`remodelacion` en `privado/plano.py`); el primer piso, la terraza y la decoración de afuera.
