# Ayahuasca: la casona en 3D (borrador en pausa)

Página de presentación con un recorrido 3D para el celular. Proyecto aparte: no forma parte del portal de juegos.

**Estado:** en pausa hasta tener los planos y las fotos reales. La distribución, los colores, los muebles, las losetas, el vitral y los tapices son inventados.

- `plano.json`: cuartos, muros, puertas, escaleras, muebles, luces y ruta de la visita, en metros. Es lo que se corrige con los planos reales.
- `blender/bajar.py <carpeta>`: baja muebles y materiales CC0 de Poly Haven.
- `blender/casa.py <carpeta> <salida>`: levanta la casa, hornea la luz y exporta (`--solo-fotos` saca fotos de prueba; `--reusa` no repite el mapa de luz). Necesita `bpy` 5.2 y Pillow con Python 3.13.
- `blender/luz.py <salida>`: limpia el mapa de luz.
- `armar.mjs <salida> <archivo.html> <carpeta con node_modules>`: junta todo en un solo HTML. Necesita `three`, `esbuild`, `@fontsource/yeseva-one` y `@fontsource-variable/figtree`.
- `pruebas/recorrido.mjs <archivo.html> <capturas> [logica|celular|compu]`: prueba el recorrido.

**Falta:** las fotos de prueba de Blender salen bien, pero la exportación a la web no se ha completado y la página y su prueba nunca se han ejecutado. Las fotos de los ambientes (`foto-*.png`) hay que pasarlas a `.webp` antes de `armar.mjs`.
