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

## Voz (23-dic-2026, lo pidió el dueño: voz, pausas y tono influyen mucho)
- Voz actuada con `motor/voz_actuada.py` (Gemini TTS gratis, voz Puck): una sola toma del guion entero, cortada por frases, con las pausas de la interpretación en `gap`. En Otis el tono varía entre frases 2,6 semitonos frente a 1,1 de la voz anterior.
- Toda toma pasa por `motor/revisar_voz.py` (transcribe y compara cada frase). Los modelos 3.8 leían las instrucciones en voz alta: no usarlos con este formato.
- `herramientas/tanda3d.sh` lo hace solo; sin cuota o si falla, usa la voz de Edge y lo dice en el registro («voz Edge»).
- Para comparar en el estudio semanal: v11-v16 llevan la voz anterior.
