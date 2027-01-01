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
Voz: **un solo narrador por vídeo, grabado de corrido** con `motor/voz_sola.py` (Algenib, elegido por el dueño el 26-dic-2026; Gemini TTS gratis, 10 tomas al día por modelo). Nada de mezclar voces ni grabar frase por frase: lo rechazó («aburrido, no se explica bien»). Guion como se le cuenta a un amigo: frases enteras con quién, dónde y por qué («Entonces Dodge hizo algo que parecía una locura…»), unidas con «entonces, pero, porque, así que»; nada de telegrama. Ejemplo: `canal/guion_nuevo_y21.json`.
Sonido: `voz_sola.py` mide cuándo empieza cada palabra (`pal` en guion.json); subtítulos y efectos caen ahí. Cada muestra se coloca por donde empieza a oírse y baja bajo la voz (ideas de las skills Earshot y Real SFX que mandó el dueño). Pocos efectos y con sentido.
Temas que encajan: inventos y trucos que salvaron vidas, engaños de guerra, construcciones imposibles, accidentes que cambiaron una norma. No repetir los de `canal/temas_usados.txt`, y añadir ahí los nuevos.
Datos: dos fuentes por historia; lo dudoso va como «se cuenta».

## De dónde salen las historias (rutina semanal)
- **Domingo:** se investigan los shorts de historia más vistos y se escriben 8 propuestas en `canal/INVESTIGACION.md`.
- **Lunes:** se parte de esas propuestas (y de los cambios que haya pedido el dueño). Si el archivo no existe o tiene más de 7 días, investigar antes de escribir.
- Se toman el tema, la estructura y el ritmo, y se mejoran: dato mejor comprobado, truco enseñado por dentro, primera frase más fuerte. Nunca se copian guiones, frases, personajes, imágenes ni audio de otros canales.

## Pruebas de cada semana
De cada 8 historias, 4 siguen esta receta tal cual y 4 llevan **la única prueba de la semana**, que se elige y se apunta en `LABORATORIO.md`. En la ficha se marca cuál es cuál. La del 28-dic-2026 es «La fórmula» de `INVESTIGACION.md`. Antes de grabar, pasar la lista `viral-youtube-shorts/assets/shorts-vvsa-checklist.md`.

**Antes de escribir:** leer en `GUIA_VIRAL.md` las secciones «Movimiento» y «claude-animated-shorts».

## Orden de la historia (añadido el 1-ene-2027)
**Algo raro** (ya en marcha en el primer segundo) → **todos se burlan** → **una pista** que se ve en pantalla → **tenía razón**. Si no hay fuente de que se burlaran, se narra («nadie le hizo caso» sólo si consta) o se cambia por «nadie lo entendía».

