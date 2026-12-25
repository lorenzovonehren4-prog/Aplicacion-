# Guía de Shorts virales (resumen del vídeo de mr miro, 17 canales y ~800 Shorts)

Idea central: no importa cómo se ve el vídeo, importa de qué trata. Los que cuentan una historia llegan a 10–36 M de vistas; los que solo explican cómo funciona algo, a ~200 mil.

1. **Nicho:** lo que a ti te interesaría ver horas. Un solo nicho y un solo estilo, para que YouTube aprenda a quién enseñarlo. Fijar el idioma del vídeo y subir los subtítulos como SRT.
2. **Tema:** abrir una brecha de curiosidad. Ganan tres tipos: algo corriente que causó algo enorme, alguien de quien todos se rieron y tenía razón, y alguien que encontró un truco o resquicio. El título también abre la brecha («El tarro antiguo que avisó a un imperio»). Evitar las historias famosas que todos conocen (la Torre Eiffel vendida dos veces: 4 mil y 24 mil vistas). Aprovechar la fecha (el Short de 6,8 M salió 5 días antes del Black Friday). Prueba del amigo: decirle «¿Sabías que…?»; si responde «¿Qué? ¿Cómo?», se hace; si responde «ah, vale», se descarta.
3. **Guion (6 pasos):** 1) empezar por lo más sorprendente, sin saludo; 2) decir quién y qué se juega en una frase; 3) mostrar el problema (alguien duda, se ríe o una regla lo hace imposible); 4) el giro que nadie ve venir; 5) la respuesta al final, como premio; 6) bucle: la última frase enlaza con la primera. Duración 35–60 s. Si una frase no hace avanzar la historia, se corta. Una historia, no «historia + lección». La imagen debe contar la historia con el sonido apagado.
4. **Estructuras:** «En este mundo…», «En este pueblo…», «¿Por qué…?», «El/La … que …», «¿Y si…?», antes frente a ahora. Se toma la receta, no el plato de otro.
5. **Cifras que importan:** de 100 que lo ven, cuántos se quedan (≈70 es buen comienzo; si es bajo, arreglar el primer segundo); porcentaje medio visto (≥100 % = repiten); y la gráfica de retención (donde cae, ahí se reescribe o se corta).

## Qué nos dice de nuestros datos (18-dic-2026)
- Los más vistos eran historias con giro; los menos vistos, temas «de museo» explicados. Coincide.
- Para la próxima tanda: gancho en la primera frase, giro, respuesta al final y última frase que enlace con la primera.

## Final del vídeo (añadido)
- **«Cárcel de vistas»:** YouTube enseña un vídeo nuevo a un grupo pequeño y, si gusta, a uno mayor. Hacia las 30 mil vistas muchos se atascan: para pasar hace falta gancho fuerte y que la gente vea hasta el final. En un canal nuevo, 200 vistas no significan que la idea sea mala; solo que aún no la vio suficiente gente. La misma idea hizo 357 mil en un canal y menos de 2 mil en otro.
- **El mejor profesor es tu propio canal:** ordenar por vistas, comparar los 3 mejores con los 3 peores (primer segundo, tema, título, duración, giro).
- **Hacerlo propio:** si se publica tal cual lo que genera una herramienta, los vídeos se parecen a los de todos y se arriesga la monetización (YouTube ha desmonetizado canales que hacen todos lo mismo). Poner personaje, ideas, voz y edición propios.
- **Mitos:** da igual subir desde el móvil o el PC; renderizar en buena calidad, no en el máximo; la hora de publicación no importa; publicar más Shorts no ayuda, la calidad sí; los hashtags importan muy poco; no te castigan por parar; un vídeo flojo no hunde el canal.

## Cómo se ve el vídeo (visto con Gemini, modelo ligero, 18-dic-2026)
- Gráficos de movimiento 2D sobre fondo blanco roto, con transiciones suaves, números que crecen y tarjetas flotantes.
- Palabras clave resaltadas en negro o con caja amarilla (p. ej. «POSSIBLE» a los 0:10). Cambio de imagen cada pocos segundos, al ritmo de la frase.
- Los ejemplos van dentro de maquetas de móvil vertical: avatares tipo Roblox, personajes de dibujos sencillos, escenarios 3D con planos de seguimiento y primeros planos.
- Cierre (13:50): cinco móviles con Shorts animados y las casillas Nicho, Tema, Guion, Estructuras, Estadísticas, Tuyo.

## Fórmula «ingenio» (22-dic-2026, vídeos de 100 K a 14 M vistos con Gemini)
Referencias que pasó el dueño: The Instinct That Makes You Crash (14 M), Why Samurai Feared The Flying Thunder (1,9 M), Cortó su disco de sierra (207 K), ¿Por qué disparaba a sus propias armaduras? (129 K).
1. Primera frase: alguien hace algo que parece absurdo o contraproducente (sin fecha ni presentación).
2. Lo que está en juego, en una frase.
3. Alguien se burla, no lo cree o hace lo contrario.
4. La cosa empeora dos o tres veces, con humor y comparaciones de la vida diaria.
5. Clímax visual: algo se rompe, cae o explota.
6. Corte por dentro (diagrama 3D) que enseña el mecanismo; ahí se resuelve el misterio.
7. Última frase corta que remata; en los nuestros, si encaja, A o B para comentar.
Unas 140-170 palabras, 50-60 s, un plano nuevo cada 1-3 s, sin narrador en pantalla y con un solo objeto protagonista. En el motor: `INGENIO='yNN'` en la ficha y piezas propias en `herramientas/props/<id>.js` (modelo: y01-otis).
Calendario: 4 al día del 23-dic al 5-ene; 2 al día hasta el 31-mar.

## Estudio de retención n.º 1 (22-dic-2026, 41 vídeos de YouTube Analytics, audienceWatchRatio)
Mediana del público que sigue mirando (más de 1 = repeticiones): seg. 1 → 1,25 · 3 → 1,17 · 5 → 1,06 · **8 → 0,75** · 12 → 0,62 · 20 → 0,52 · final → 0,30.
- La mayor fuga está entre los segundos 5 y 8: justo al acabar «¿Sabías que…?» y empezar «Fue en 1807, en tal sitio». Es una coincidencia fuerte, no una prueba; se comprueba comparando los vídeos v11-v16 (entrada antigua) con los siguientes.
- Los mejores (La mina del holandés 116 %, Phineas Gage 105 %, Gran Muralla 98 %, Cannas 85 %, Violet Jessop 84 %) son de peligro, supervivencia o mito desmentido. Los peores (Nintendo, Leonardo, vuelo 739, Halifax) son datos o descripciones.
- Las vistas casi no dependen todavía de la retención: muchos se quedan en unas 1.000. Meta para pasar ese techo: seg. 8 por encima de 1,0 y media por encima del 90 %.
Cambios desde v17: se quita «¿Sabías que», la primera frase ya es la acción, y la segunda no lleva fecha (va sólo en el rótulo).
Cómo repetirlo: YOUTUBE_QUERY_ANALYTICS con metrics=audienceWatchRatio, dimensions=elapsedVideoTimeRatio, filters=video==ID.

## Voz (23-dic-2026, elegida por el dueño)
- **Dúo: ella (voz D, Leda) y él (voz A, Puck) se turnan frase a frase**: `motor/voz_duo.py`. Con `--el`, sólo la voz A.
- **Las voces varían** (pedido del dueño, 25-dic-2026: «E y G igual con D y A, jugar con las cuatro, alguna 1, en otro 2»): D (Leda), A (Puck), E (Fenrir) y G (Charon). `REPARTO` en `motor/voz_duo.py` elige por el nombre una sola voz o dos que se turnan; las dos partes de una serie llevan las mismas; `"voz"` en `meta.json` (p. ej. `"ella+g"`) manda. En una prueba del LABORATORIO los dos grupos llevan las mismas voces, para no mezclar causas. F y H no se eligieron.
- La voz que no gustó (gemini-2.5-flash, Puck) medía 113 Hz de tono, con pausas de 0,2 s; la del vídeo favorito (y03-davy), 203 Hz y 0,42 s. Grave, plana y sin pausas no engancha.
- Toda toma pasa por `motor/revisar_voz.py`. Sin cupo NO se graba con otra voz: se espera (cupo gratis diario, se renueva a las 3:00 de Lima).

## Investigación de skills y reglas (23-dic-2026)
Skills nuevas en `.claude/skills/`: `viral-youtube-shorts` y `viral-hooks` (vyralcontent, licencia MIT, sólo textos). Sus cifras y las de los blogs no son oficiales y no coinciden entre sí: sirven de orientación, y manda la comparación con la mediana de nuestro canal.
**Qué coincide con nuestros datos y se aplica desde el lunes 28-dic:**
1. Primera frase de 5 a 10 palabras (las nuestras suelen pasar de 12). Una sola idea, con verbo fuerte.
2. Gancho triple en el primer fotograma: acción a medias, frase y rótulo de 3 a 5 palabras diciendo lo mismo. Debe entenderse sin sonido.
3. Giro o peligro nuevo entre los segundos 5 y 8: ahí es donde más gente perdemos.
4. Un plano nuevo cada 2-3 s y el truco resuelto antes del último cuarto.
5. Final en bucle: la última imagen y la última frase enlazan con la primera. Se prueba frente al final A/B.
6. Duración de 35 a 45 s como prueba, frente a los 50-60 s actuales.
**Dato a mirar cada semana:** «vistos frente a descartados» en Studio. Los blogs ponen el listón bueno en torno al 70 %; no hay cifra oficial.
**Reglas de YouTube (julio de 2026, según prensa y blogs; la página oficial no se pudo abrir desde aquí):** no se monetiza el contenido genérico, repetitivo o hecho en serie con plantilla, el manipulador, ni los personajes de IA que se presentan como expertos en salud, finanzas o leyes. Usar IA o voz sintética no está prohibido. Para nosotros:
- Variar escenarios, estructura, títulos y final; no publicar vídeos casi iguales.
- Cada vídeo con investigación, fuentes y un ángulo propio.
- En salud: narrador que informa y cita la fuente, nunca un «doctor» que da consejo.
Fuentes: tubefilter.com (13-jul-2026), techcrunch.com (20-jul-2026), vidiq.com, y para las cifras 1of10.com, contentmatch.io y everpop.app.

## Movimiento: lo aprendido de 5 herramientas de animación con Claude (23-dic-2026)

Revisadas a partir de las capturas del dueño. Licencias: HyperFrames (Apache 2.0) y ClaudeAnimationBase (MIT) se pueden usar; Lemo-Opuscar tiene código MIT pero guías CC BY-NC; **OneTake es sólo para uso no comercial: no usar en el canal**. «Collage B-Roll» no se localizó. No se copia código ni personajes: las ideas (principios clásicos de animación) están programadas en `motor/auto3d.js`.

Ya lo hace el motor solo:
- **Anticipación y rebote** en cada gesto: el personaje retrocede un poco, se pasa y se asienta. Cada brazo y cada personaje van con un pequeño retraso, nunca a la vez.
- **Reacción de susto:** cara normal, se encoge, se estira y entonces cambia la cara.
- **Cortes en movimiento:** la cámara no frena antes del corte; empuja hacia dentro al salir y sigue empujando al entrar.

Al escribir cada historia:
- **Una sola cosa por plano.** Primero la causa, después la reacción. Dos cosas a la vez = el espectador sólo ve una.
- **En cada plano tiene que cambiar algo** entre el primer y el último fotograma.
- **Acción rápida, significado lento:** el golpe dura poco, pero lo que significa se deja ver.
- **El sujeto ocupa al menos un tercio** de la altura en los momentos clave.
- **Un silencio corto antes del giro:** el primer sonido después es el más importante del vídeo.
- **El final repite la imagen del principio,** pero cambiada.

### claude-animated-shorts (mromidev, MIT): medido por su autor en 20 shorts virales

Misma técnica que la nuestra (dibujos 2D en un mundo 3D con three.js). Son medidas del autor de la skill, no nuestras. Repositorio: github.com/mromidev/claude-animated-shorts.

Ya en el motor: parpadeo cada 0,9-1,9 s (antes, cada 2,7), leve inclinación de cámara que cambia de lado en cada encuadre, y cámara que nunca se queda quieta.

Al escribir:
- **Estructura:** hecho absurdo en una frase → año y lugar → 3 o 4 golpes, cada uno mayor → el momento en que se rompe → frase seca doble («Por suerte… / Por desgracia…») → **una** idea explicada con algo de casa (un columpio, un balde) → la regla que dejó → remate que vuelve al principio.
- **La imagen llega con la palabra o justo antes** (0-3 fotogramas), nunca después.
- **No contar lo que ya se ve.**
- **Unos 6 movimientos de cámara cada 10 s**, suaves; el temblor, sólo en golpes y muy corto.
- **Trampas:** una cuerda sola detrás de una persona parece un ahorcado; un objeto cortado por el borde parece una mancha; las banderas tienen que ser las de la época.

### Medir y poner nota (del reel de @ashharrisprod que mandó el dueño, 25-dic-2026)
Usa la misma skill, con dos ideas que faltaban aquí:
- **Medir, no opinar.** Cortes secos: los de referencia tienen 0 o 1 por vídeo (medida del autor); los nuestros, entre 5 y 8 en 30 s y 19 en y03-davy (detector de ffmpeg, umbral 0,3; cuenta aproximada).
- **Nota de 0 a 10 al lado de la referencia**, antes de dar por buena una tanda: color, luz, contorno, texturas, personajes, profundidad y composición. Se pone un fotograma nuestro junto a uno de referencia, se arregla lo que saque menos de 6 y se repite. Lo que falle se arregla en el motor, no en un solo vídeo.

Primera revisión: el color era lo peor. Tres capas marrones a la vez (filtro sepia, borde café y luz amarilla) tapaban el azul del cielo.

**De @nsaraev.hq (25-dic-2026):** cuatro skills de stickman y mapas tipo Vox. Se tomaron las caras exageradas y el mapa animado, hechos en nuestro motor. `doorlessai/stickman-video-director` (MIT) no se pudo abrir desde aquí.

**Ya revisadas, no volver a mirarlas:** youtube-agent-skill (instalada como `yt-*`, idéntica a la última versión el 23-dic-2026) y «video-explicativo-animado» (Drive; dibujo plano más simple que el nuestro y sin licencia: no copiar código). De esta última, zonas que tapa la app en vertical: 160 px arriba, 340 abajo y 140 a la derecha; nada importante ahí. El volumen final ya sale a −14 LUFS desde `render.mjs` (medir el mp4, no `audio.wav`).

## Música al corte (de «Reels Factory», 23-dic-2026)
La captura mostraba un editor que corta al ritmo de la música. Aquí se hace al revés, porque manda la voz: `motor/sonido.py` (`rejilla`) estira el compás unas centésimas entre corte y corte, y cada cambio de escena cae en un golpe fuerte. Automático en todo audio que se mezcle desde ahora. Pendiente de medir si mejora la retención.
Revisados y no instalados: `aslanzubairaev/reels-factory` (graba a una persona hablando; no es seguro que sea el de la captura) y `Ootto-AI/claude-content-skills` (reels de Instagram).
