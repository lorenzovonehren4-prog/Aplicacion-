# Receta «lámpara» — el vídeo favorito del dueño (y03-davy, 23-dic-2026)
Copiar el estilo, nunca la historia. Modelo: `herramientas/fichas3d/y02-y03.py` (ficha) y `herramientas/props/y03-davy.js` (decorados y objetos).
14 a 16 frases, 55 a 63 s, unas 150 palabras:
1. **Acción imposible, ya empezada** («Bajó a una mina llena de gas explosivo, con una llama encendida»). Sin saludo, sin fecha, sin «¿sabías que».
2. **El peligro en una frase corta** («Una chispa podía volarlo todo»).
3. **El hecho real que lo prueba**, con fecha y cifra comprobadas.
4. **Lo absurdo de antes**: dos o tres soluciones que daban risa o miedo, con un golpe de sonido («¡Bum! Lo llamaban el penitente»).
5. **Aparece quien lo resuelve** y su idea, que suena a chiste.
6. **La prueba**: funciona.
7. **El truco por dentro**: corte del objeto, dos o tres planos, una causa por frase, con flechas y colores.
8. **Honestidad**: en qué fallaba.
9. **Pregunta con A o B** y «Comenta tu letra».
Imagen: estilo tinta, objeto protagonista grande construido a medida, luz con contraste (oscuro + una fuente cálida), dos planos por frase, rótulo amarillo de una o dos palabras.
Voz: `motor/voz_qwen.py` (gratis, local, sin cupo). La lista de voces está en `motor/voces/voces.json`; en `canal/reparto_voces.json` se escribe una letra por frase, elegida por lo que cuenta la historia (noticias → N, misterio → M o S, épico → P o B, humor → C o J, deporte → D, antiguo → A). Mezclar dos o tres, nunca al azar. Ella misma comprueba cada frase.
Temas que encajan: inventos y trucos que salvaron vidas, engaños de guerra, construcciones imposibles, accidentes que cambiaron una norma. No repetir los de `canal/temas_usados.txt`, y añadir ahí los nuevos.
Datos: dos fuentes por historia; lo dudoso va como «se cuenta».

## De dónde salen las historias (rutina semanal)
- **Domingo:** se investigan los shorts de historia más vistos y se escriben 8 propuestas en `canal/INVESTIGACION.md`.
- **Lunes:** se parte de esas propuestas (y de los cambios que haya pedido el dueño). Si el archivo no existe o tiene más de 7 días, investigar antes de escribir.
- Se toman el tema, la estructura y el ritmo, y se mejoran: dato mejor comprobado, truco enseñado por dentro, primera frase más fuerte. Nunca se copian guiones, frases, personajes, imágenes ni audio de otros canales.

## Pruebas de cada semana
De cada 8 historias, 4 siguen esta receta tal cual y 4 llevan **la única prueba de la semana**, que se elige y se apunta en `LABORATORIO.md`. En la ficha se marca cuál es cuál. La del 28-dic-2026 es «La fórmula» de `INVESTIGACION.md`. Antes de grabar, pasar la lista `viral-youtube-shorts/assets/shorts-vvsa-checklist.md`.

**Antes de escribir:** leer en `GUIA_VIRAL.md` las secciones «Movimiento» y «claude-animated-shorts».
