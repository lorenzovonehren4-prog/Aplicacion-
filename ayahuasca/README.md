# Ayahuasca: la casona en 3D (borrador)

Página de presentación con un recorrido 3D para el celular. Proyecto aparte: no forma parte del portal de juegos.

**Estado:** el recorrido ya usa la casa real (segundo piso). Los cuartos salen de un dibujo, fotos y explicaciones; las medidas son aproximadas. Tienda, depósito, bar y asientos van vacíos porque faltan fotos. La fachada, el jardín, el patio y la cocina son supuestos. En el cuarto de las máscaras hay seis, cada una sobre su sofá: la del marco amarillo (`m5`) es provisional, una copia recoloreada de la morada, hasta tener su foto.

El segundo piso es una cuadrícula de 3 × 3. Arriba: cocina, botellas (con el balcón afuera) y máscaras. Al medio: pasillo de la cocina con palos y tienda, barra y bar. El cuarto de las máscaras es un rectángulo largo que baja hasta el bloque del medio. Abajo: trepador, vitrinas y asientos. La cocina sólo se abre al pasillo que sale de la barra; a las máscaras se entra directo por la puerta izquierda del lado derecho de la barra; la otra lleva al bar.

- `blender/plano.py`: la distribución (cuartos, muros, puertas, muebles, máscaras y ruta), en metros. Aquí se corrige; al correrlo desde esta carpeta escribe `plano.json`.
- `blender/fotos.py <fotos> <carpeta>/fotos`: saca texturas de las fotos reales. Ni las fotos ni esas texturas se suben: el repositorio es público.
- `blender/texturas.py <carpeta>`: dibuja capitoné, tejidos, puertas, barandas y licores.
- `blender/aerea.py <carpeta> <salida.png> [muestras] [tamaño %]` y `blender/rotulos.py`: vista aérea sin techo, con números y nombres (`rotulos.json`).
- `blender/bajar.py <carpeta>`: baja cinco materiales CC0 de Poly Haven.
- `blender/base.py` (materiales, formas y luces), `blender/muebles.py` (cada mueble, mirando las fotos; `tapizado` hace los cojines y puffs con ribete, parches, puntos y bandas de tejido), `blender/cocina.py` (la cocina, inventada).
- `blender/casa.py <carpeta> <salida>`: levanta la casa y, con `blender/hornea.py`, hornea la luz y la exporta. Con `--fotos 24 --cuarto barra,palos` sólo saca fotos de los ambientes; con `--vistas "x,y,z,giro,mira,campo;…"`, desde donde uno quiera; `--reves 1` pinta de rojo las caras al revés. El horneado bueno: `--muestras 224 --muestrasMapa 144`. Necesita `bpy` 5.2, scipy y Pillow con Python 3.13.
- `blender/tarjetas.py <fotos> <salida>`: pasa esas fotos a `.webp` para la página.
- `blender/luz.py <salida>`: limpia el mapa de luz.
- `armar.mjs <salida> <archivo.html> <carpeta con node_modules>`: junta todo en un solo HTML. Necesita `three`, `esbuild`, `@fontsource/yeseva-one` y `@fontsource-variable/figtree`.
- `pruebas/recorrido.mjs <archivo.html> <capturas> [logica|celular|compu]`: prueba el recorrido.

En la web sólo se dibuja lo que se alcanza a ver desde donde uno está (`ve` en `casa.json`), y la resolución baja sola si el celular va lento.

**Falta:** la foto de la sexta máscara, fotos de la cocina, de los cuartos vacíos, de la fachada y del patio; una medida real para ajustar el tamaño; las notas de la arquitecta (`remodelacion` en `plano.py`); el primer piso, la terraza y la decoración de afuera.
