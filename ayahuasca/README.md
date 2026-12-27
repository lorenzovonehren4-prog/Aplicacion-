# Ayahuasca: la casona en 3D (borrador)

Página de presentación con un recorrido 3D para el celular. Proyecto aparte: no forma parte del portal de juegos.

**Estado:** revisando la distribución con una vista aérea. Los cuartos salen de un dibujo, fotos y explicaciones; las medidas son aproximadas. Cocina, tienda, bar y asientos van vacíos porque faltan fotos. La fachada y el patio son supuestos.

- `blender/plano.py`: la distribución (cuartos, muros, puertas, muebles, máscaras y ruta), en metros. Aquí se corrige; al correrlo desde esta carpeta escribe `plano.json`.
- `blender/fotos.py <fotos> <carpeta>/fotos`: saca texturas de las fotos reales. Ni las fotos ni esas texturas se suben: el repositorio es público.
- `blender/texturas.py <carpeta>`: dibuja capitoné, tejidos, puertas, barandas y licores.
- `blender/aerea.py <carpeta> <salida.png> [muestras] [tamaño %]` y `blender/rotulos.py`: vista aérea sin techo, con números y nombres (`rotulos.json`).
- `blender/bajar.py <carpeta>`: baja muebles y materiales CC0 de Poly Haven.
- `blender/casa.py <carpeta> <salida>`: levanta la casa, hornea la luz y exporta (`--solo-fotos` saca fotos de prueba; `--reusa` no repite el mapa de luz). Necesita `bpy` 5.2 y Pillow con Python 3.13.
- `blender/luz.py <salida>`: limpia el mapa de luz.
- `armar.mjs <salida> <archivo.html> <carpeta con node_modules>`: junta todo en un solo HTML. Necesita `three`, `esbuild`, `@fontsource/yeseva-one` y `@fontsource-variable/figtree`.
- `pruebas/recorrido.mjs <archivo.html> <capturas> [logica|celular|compu]`: prueba el recorrido.

**Falta:** `casa.py`, `src/` y la prueba todavía son de la casa inventada de antes; hay que pasarlos a este plano. las fotos de prueba de Blender salen bien, pero la exportación a la web no se ha completado y la página y su prueba nunca se han ejecutado. Las fotos de los ambientes (`foto-*.png`) hay que pasarlas a `.webp` antes de `armar.mjs`.
