# Laboratorio: algo mejor cada semana
Pedido del dueño (23-dic-2026): «indaga, prueba, pero que cada semana hayas usado y aprendido algo mejor».

## Reglas
- En cada estudio, mirar primero `engagedViews / views` (cuántos se quedan) y después la curva, que sólo cuenta a los que se quedaron.
1. **Una prueba por semana**, en 4 de las 8 historias; las otras 4 siguen igual. Si se cambian varias cosas a la vez no se sabe cuál funcionó.
2. Se escribe **antes** qué se espera que mejore y con qué dato se mide (retención media, % que sigue a los 8 s, vistas a los 7 días).
3. Se compara a la misma edad (7 días publicados). Con menos de 5 vídeos o 300 vistas por grupo se apunta «sin datos todavía» y se sigue juntando; no se inventa un ganador.
4. Veredicto: **se queda** (pasa a `RECETA_LAMPARA.md`), **fuera** o **repetir**.
5. Los arreglos evidentes (algo mal dibujado, un sonido molesto) se aplican a todos sin prueba y se apuntan como «mejora fija».
6. Todo gratis. Nada se instala sin leerlo entero y ver su licencia.
7. Si una semana no se aprendió nada útil, se dice.

## Diario
| Semana | Qué se probó | De dónde salió | Qué se espera | Resultado |
|---|---|---|---|---|
| 28-dic-2026 | La fórmula de los más vistos: acción absurda, burla, explicación al 70 %, final de golpe sin A/B | Escucha de 10 shorts (`INVESTIGACION.md`) | Más gente después del segundo 8 | pendiente |

## Mejoras fijas (sin medir)
- 23-dic-2026: voz a dúo (la eligió el dueño); gestos con impulso y parpadeo; cámara que no frena en los cortes; golpes de música en cada cambio de escena.

- 25-dic-2026: acabado de cine (`motor/cine.js`), de una lista de 15 técnicas que mandó el dueño: enfoque de cámara, sombras de contacto, rayos de luz, desgaste, viento en hierba y hojas, árboles con ramas, palmeras nuevas, agua con reflejos y color más vivo. Se carga solo en todo episodio nuevo; `cine:false` en el episodio lo apaga. Tarda más en grabar: 30 s de vídeo en 6 min.

- 25-dic-2026: color limpio (sin sepia, sombras azuladas) y cámara que barre de un encuadre al otro, con fundido de 0,24 s entre escenas, en vez de cortes secos. Sale de comparar nuestros fotogramas con los de claude-animated-shorts.

- 25-dic-2026: cinco caras exageradas (enojo, burla, risa, triste, miedo) y mapa de papel con ruta animada. Idea de un reel de @nsaraev.hq que mandó el dueño; el código es nuestro.

- 25-dic-2026: puesta en escena (`motor/plano.js`), los dos puntos flojos frente a la referencia: primerísimo plano de la cara que más siente en la segunda mitad de las escenas alternas, marcos desenfocados en primer término (hojas, pino, cortina, cabo, roca, rejas, farol; farol, cortina y rejas nunca en épocas antiguas), interiores con pared de color vivo y luz de ventana o lámpara, y marcas de cómic (!, ?, #!) al empezar la reacción. Comparar su retención con la de los grabados antes.

- 25-dic-2026: objetos detallados (`motor/objetos.js`: barco, casa, castillo, muro, tienda, fuego dibujado, muebles, cofre, barril, banderas que ondean, ola que se enrosca), cubierta de barco, aleta de tiburón y gestos de acción (cae, empuja, tiembla, salta). Orden de trabajo que pidió el dueño: primero la imagen, hasta que se parezca a las referencias, y la voz al final.

## Ideas en espera (elegir una por semana; añadir las que salgan el domingo)
1. Primer fotograma: empezar por el momento de más peligro, frente a empezar por la acción normal.
2. Duración: 40 s frente a 60 s con la misma historia.
3. Silencio de medio segundo justo antes del golpe final.
4. Un mismo personaje que se burla en todos los vídeos, para que el canal se reconozca.
5. Final que enlaza con la primera frase, frente a final cortado.
6. Pregunta en comentario fijado frente a pregunta hablada.
7. Título con el acto absurdo frente a título con pregunta.
8. Rótulos: sólo 3 por vídeo, frente a uno por escena.
9. Primer plano de la cara en la burla.
10. Hora de publicación: 12:30 frente a 19:30 con vídeos parecidos.
11. «¿Podría UN(A) … moderno(a) cambiar …?»: lo hace @HypotheticallyVid (visto el 25-dic-2026, lo mandó el dueño). De sus 38 shorts, uno tiene 6,8 M y el segundo 0,27 M; casi todos los demás, entre 30.000 y 100.000. Sus tres mejores: el truco de una rebaja falsa, un F-16 en Pearl Harbor y agua de grifo cara. Para nosotros: una versión propia con historia de verdad (p. ej. batalla real + un solo invento de otra época), diciendo claro qué es hipótesis.
12. El truco escondido en algo que todos compran (precios, rebajas), contado con su origen histórico. Mismo canal: su vídeo de 6,8 M va de eso.
13. Serie «cómo lo hacían sin tecnología» y serie Perú, frente a los temas sueltos (ver INVESTIGACION, 27-dic-2026): medir vistas a los 7 días contra la mediana del canal.

### 25 dic 2026 · Tercera vuelta de dibujo (comparado cuadro a cuadro con las referencias)

- Diferencias que se veían al ponerlos al lado: todos los interiores eran el mismo cuarto, texturas sucias, fondos sin línea, personajes rígidos y rótulos demasiado grandes.
- Cambios: 13 tipos de cuarto elegidos por la frase, plaza y campo nuevos, línea negra también en los fondos (se calcula con la profundidad en `cine.js`), menos suciedad y desenfoque, rótulos un 20 % más pequeños, cuerpos que se inclinan y objetos en la mano.
- Falta medir: si sube el porcentaje de gente que se queda, comparar con los de la vuelta anterior.

### 25 dic 2026 · Montaje al ritmo de la voz

- Al mirar las referencias seguidas se ve que cada corte enseña una idea distinta; lo nuestro dejaba una frase de 5 s casi en la misma toma y con medio cuadro de suelo.
- Ahora hay un corte cada ~1,5 s y el objeto sale cuando se nombra. Primer vídeo: `v35-atenas-1896`. A medir: retención en los segundos 3-10 frente a los anteriores.

### 25 dic 2026 · Voces por historia y sonidos reales

- Voces: diez propias, diseñadas con Qwen3-TTS (licencia Apache 2.0, vale para vídeos con ingresos). No copian a nadie. El dueño aprobó misterio, energía y épico, y descartó la de mujer; las demás se le enviaron el 25 dic y falta su opinión.
- Medir siempre el tono con `librosa.pyin`: las primeras tomas de noticias, deportes y abuelo salieron entre 280 y 360 Hz (agudas para un hombre). Se arregló pidiendo «barítono, voz muy grave» al principio de la descripción.
- Sonidos: 51 muestras CC0 en `motor/muestras/` (origen en `LICENCIA.md`). `lista.json` dice qué palabra dispara cada una; máximo dos por frase. Al escribir una ficha nueva, mirar la línea «sonidos» que imprime `motor/sonido.py` y corregir las que no peguen con la escena.
- Cierre en tres golpes: escena, objeto en grande, y Cronos entra con la pregunta.
- A medir: retención frente a los vídeos de una sola voz.

### 25 dic 2026 · Diez agentes, un viral cada uno (y21-y30)

- Prueba adelantada («La fórmula»): y21-y25 terminan cerrando la escena, sin pregunta (la pregunta va en el comentario fijado); y26-y30 terminan con A o B. Lo demás, igual: voces, pausas y sonidos dirigidos en la ficha.
- Se espera: que y21-y25 se vean hasta el final un poco más y y26-y30 tengan más comentarios. Mirar los segundos finales de la curva y los comentarios por cada mil vistas.

## 26-dic-2026 · El dueño rechaza la voz de y21, y23 y y26 («increíble el video, pero los audios no», aburrida, no se entiende, no explica bien)
- Medido en y21 (whisper): 10 de 151 palabras dudosas. Causas: voz sintetizada frase por frase, hasta tres narradores en un mismo vídeo, tomas elegidas por exagerar el tono y guion telegráfico.
- Prueba: UN narrador, guion entero de corrido (Gemini TTS, 10 peticiones al día por modelo), frases con «entonces, porque, así que» que dicen quién, dónde y por qué. Dudosas: 6-8 de unas 185.
- Hasta que el dueño elija narrador: no grabar más vídeos con la voz de Qwen ni publicar y21, y23, y26 con la voz actual. Guion reescrito de ejemplo: `canal/guion_nuevo_y21.json`.
- **Elegido: narrador 2 (Algenib), solo y de corrido.** `motor/voz_sola.py` lo hace para todos. Una toma más actuada subía el tono de 147 a 189 Hz y ya no parecía el mismo: no se usa. Los efectos bajan 6 dB más bajo la voz (antes unos 3).
- Openverse (api.openverse.org) ya está permitido en la red, pero sin registro limita las búsquedas y el cupo parece compartido: pidió esperar entre 1,5 y 23 h. No insistir; buscar pocos sonidos y de uno en uno.
- En la mezcla final de y21 (con música y efectos): 8 dudosas de 191. El dueño: «Haz lo mejor… Confía en ti» → se publica con este narrador. Orden de salida en la tarea diaria: primero y21 a y30 y los de Perú; los 57 con voces anteriores se reescriben y regraban a unas 8 por día (`herramientas/graba_fila.sh`).

## 26-dic-2026: estudio de retención n.º 2 (56 vídeos con curva) — se nos va la gente al empezar la SEGUNDA frase
Idea traída por el dueño (inicio / medio / final con fugas). Mediana del público que sigue mirando: seg. 1 → 1,25 · 3 → 1,17 · 4 → 1,16 · 5 → 1,06 · 6 → 0,93 · 8 → 0,72 · 10 → 0,63 · 15 → 0,54 · 20 → 0,46 · 30 → 0,40.
- De toda la gente que se pierde: 9 % en los segundos 0-3, **55 % entre el 3 y el 10**, 27 % en el medio y 6 % en el último 10 %. El gancho aguanta y el final no es el problema.
- La caída más fuerte empieza en el segundo 4 o 5 en 47 de 56 vídeos: es cuando acaba el gancho y empieza «Se llamaba…», «Era…», «Fue en mil…». Coincide en casi todos, pero aún no está probado que sea la causa: se comprueba con esta tanda.
- **(CORREGIDO el 1-ene-2027: la causa no era la segunda frase, ver «La caída del segundo 4».)** Queda como gusto, no como regla: la segunda frase nunca presenta. Avanza: peligro, consecuencia o rareza. Nombre, año y lugar van en el rótulo. `validar3d.py` avisa si no se cumple.
- Hecho: 21 historias recortadas con `herramientas/recorta.py` (sin gastar voz), 8 reescritas para narrar el 27-dic; pausa tras la primera frase de 0,14 s como mucho; más cambios de imagen en las frases 2 y 3; cierre medio segundo más corto.
- Se mide: público en el segundo 8 (ahora 0,72; meta 0,95) en v11-v50, a los 7 días de publicarse.

## 26-dic-2026: arranque en acción, profundidad, cámara viva y luz de la hora (idea traída por el dueño: reel «5 frases para Claude»)
Lo que se vio en v24, v25 y v19: los primeros 4-5 segundos eran una sola toma de gente parada, lejos y con la cámara casi quieta. Cambios en el motor (sirven para todas las fichas v y w, sin tocarlas; las historias con cámara propia, y21-y30, no cambian):
- **Acción:** `auto3d.js` abre con la cara o la cosa de la que habla el gancho, ya en movimiento y con la cámara encima, y corta a la escena en la palabra más cercana al segundo 1,2. «Este hombre…» abre con la cara; «este volcán…» o «el alfabeto…», con la cosa.
- **Profundidad:** en toda toma abierta hay algo borroso muy cerca (`PLANO.marco`: hojas, hielo, columna, toldo, vela, frascos, ventanilla) y cosas que vuelan junto al lente (`PLANO.vuelo`: hojas, copos, gotas, arena, chispas).
- **Cámara:** todas las tomas giran y avanzan más, con un pulso leve de cámara en mano (`cortes.js`).
- **Luz:** de tarde, sol bajo y grande; de noche, luna, su reflejo en el mar y un charco de luz cálida (`HORA`).
- **Material:** ya se nota en madera, piedra y tela; los personajes no se cambian porque ese diseño lo eligió el dueño.
- Se mide junto con el estudio n.º 2: público en los segundos 3 y 8, a los 7 días de publicarse. Van juntos, así que no se sabrá cuál de los cambios ayudó más.

## 27-dic-2026: estudio n.º 3 — la mitad pasa de largo ANTES de que cuente la curva
Datos de YouTube Analytics (56 vídeos, hasta el 23-dic). `engagedViews / views` = de cada 100 personas a las que les salió, cuántas se quedaron a mirar.
- **Techo:** 38 de 56 vídeos se paran entre 950 y 1.310 vistas, casi todas el primer día: el feed los prueba con unas 1.000 personas y no los empuja. El 96 % de las vistas viene del feed de Shorts.
- **Se quedan:** de 24 % a 61 %; la mediana es 48 %. Los diez primeros en 3D de tinta (v01-v10) están todos entre 53 % y 61 %; los antiguos, casi todos entre 36 % y 50 %. No es prueba limpia: también cambiaron el día y los temas.
- **Corrige el estudio n.º 2:** allí se dijo «el gancho aguanta», pero la curva de retención sólo cuenta a los que se quedaron. El primer problema es el primer instante.
- Acabar el vídeo no basta: h25 (116 % visto) e i02 (105 %) también se quedaron en unas 1.000, con 48 % y 44 % quedándose.
- **Lo que se vio en los primeros cuadros:** todos los antiguos (y v01-v10) empezaban con un fundido desde negro. Los nuevos ya abren con color.
- Público: 60 % tiene de 25 a 44 años; México 31 %, EE. UU. 14 %, Argentina 8 %, Perú 8 %.

### Experimento del arranque (portada en movimiento)
- `node herramientas/portada.mjs <ep> --abre` y `bash herramientas/inicio_fila.sh <ep>…`: el primer segundo es la portada viva (lo gigante, la cara gritando, la cámara encima) y corta a la escena en la palabra. Se rehacen sólo 3 segundos y se empalman.
- **Con portada:** v11 v13 v15 v17 v19 v22 v24 v26 v28 v31 v34 v36 v43 v46. **Sin portada:** v12 v14 v16 v18 v20 v23 v25 v27 v30 v32 v35 v39 v44 v47. Se publican alternados (orden en SUBIR.md). y19 e y20 también la llevan, porque abrían con gente de espaldas o sin nadie; no cuentan para la comparación.
- Se mide: `engagedViews / views` a los 4 días, mediana de cada grupo. Gana si saca 5 puntos o más; si gana, la llevan todos los w. Con menos de 5 vídeos por grupo no se decide.
- **Meta:** pasar de 55 % a 65 % que se quedan.

### Cambios del 27-dic-2026 (ideas del dueño)
- **Subida y golpe** en el primer corte y en la revelación: en todos los vídeos por publicar, con y sin portada, para no estropear el experimento del arranque. Se compara con lo publicado antes (y21, y18, y17, y26 no lo llevan).
- **Bucles abiertos:** reescritos los guiones sin voz (12 v y 40 w). **Luz de cine** (`EP.aire`): en todos los que faltan por grabar. Como van juntos, sólo se podrá decir si el paquete mejora la curva a partir del segundo 8, no cuál de los dos lo hizo.

### Experimento n.º 3: final que vuelve al principio (preparado el 27-dic-2026)
- **Con vuelta** (`VUELTA` en la ficha: la última frase recuerda la primera y la imagen repite la escena 0, sin Cronos): v29 v37 v40 v42 v48 v50 w02 w04 w06 w08 w10 w12 w14 w16 w18 w20 w22 w24 w26 w28 w30 w52 w54 w56 w58 w60.
- **Con pregunta final**, como siempre: v21 v33 v38 v41 v45 v49 y los w impares de w01 a w29 y de w51 a w59. Los de dos partes (w31–w50) no cuentan.
- La pregunta que se quitó está en `canal/preguntas.json`: va en la **descripción** al subirlo, para no perderla.
- Medir a los 4 días: porcentaje medio visto y curva del último 15 %. Gana la vuelta si el porcentaje medio sube 5 puntos o más. Mirar también comentarios, porque quitar la pregunta puede bajarlos.

### Atmósfera pintada (27-dic-2026, idea del dueño: reel de velaunivisuals)
- `motor/atmosfera.js`: humo, explosiones y polvo con textura (antes eran bolas), brasas en el fuego, cielo con nubes pintadas, aurora en el hielo, nevada con viento, niebla baja y estela en las chimeneas de barco. Comparación en `canal/muestra-atmosfera.png`.
- Se activa si `escena.html` carga ese archivo; `gen3d.py` ya lo pone. Lo llevan w18 y w20–w60. Los ya grabados siguen igual: regenerarlos no hace falta. Grabar tarda un 5 % más.
- Va con todos los w que faltan, así que se compara con w01–w19 (misma luz de cine, sin atmósfera) a los 4 días: porcentaje que se queda y porcentaje medio visto.
- Siguiente paso posible: objetos con más detalle (rocas, hielo y montañas todavía son formas lisas).

### Medidor de edición (27-dic-2026, idea del dueño: reel de «claude-eyes»)
- `herramientas/mide_estilo.py <episodio|vídeo.mp4>`: planos, segundos por plano, plano más largo, primer corte y tramos quietos. Acertó 21 de 21 cambios de escena conocidos. `graba_fila.sh` lo pasa solo al terminar cada vídeo. Sirve también para cualquier referencia que esté en disco.
- Medidos 92 vídeos sin subir (mediana): v = un plano cada 1,7 s y primer corte en 1,2 s · w = 2,0 s y 1,4 s · y = 3,9 s y 4,9 s. **Los y son los que menos cortan justo en los segundos 3-10, donde se va la gente** (2 cortes, frente a 5 en los v). Son planos largos con acción dentro, a propósito, así que se compara antes de tocarlos: retención en el segundo 8 de y contra v, a los 7 días.
- **Fallo encontrado y arreglado:** la pantalla «¿Qué harías? A / B» se quedaba quieta 5-8 s (w31-w49 impares). Ahora cada tarjeta entra cuando la voz la nombra, con cuatro tomas y las dos latiendo mientras pide la letra.

### Paisaje pintado (27-dic-2026, el dueño pidió comparar nuestra calidad con la de otros canales)
- Comparado en su captura (y26 Franklin frente a un short de ferrocarril en 3D y uno de dibujo plano): personaje, rótulo y acción aguantan; perdíamos en el **mundo** (árboles de bolas, césped liso, montañas vacías, cielo sin detalle) y en el **gancho escrito** («BEN FRANKLIN» sólo pone el nombre; el otro pregunta «¿Y si … la tenía?»).
- `motor/paisaje.js`: árboles con hojas, pinos, montañas de roca con nieve, piedras, matas con flores, laderas, bosque lejano y nubes de algodón. Lo llevan w18 y w20-w60, y todo lo nuevo (`gen3d.py`). Grabar tarda un 3 % más. Personajes tumbados centrados (salían sin cabeza en w46).
- Las historias con decorado propio (`herramientas/props/*.js`) reciben `PS`: usar `PS.arbol()`, `PS.pino()`, `PS.monte(r,h,color,nieve)`, `PS.roca()`, `PS.arbusto()` y `new MeshLambertMaterial({map:PS.pasto('#7cc04e')})` en vez de esferas y conos.
- ~~Regla para el rótulo del primer plano: pregunta o peligro~~. **Retirada el 1-ene-2027: no estaba probada** (ver «Los primeros 4 segundos»).
- Ciudad y coches: hechos el 1-ene-2027 (`PS.avenida`, `PS.edificio`, `PS.coche(viejo,color)`, `PS.farola`).

### Los primeros 4 segundos (1-ene-2027)
- Mirados 36 shorts de 6 canales (3 muy vistos y 3 flojos de cada uno). Muestra pequeña: orienta, no demuestra.
- Rótulo grande con título: 8 de 18 muy vistos y 6 de 18 flojos. **No se ve diferencia.** En los 3 canales de historias animadas, 7 de 9 muy vistos no llevan rótulo, sólo la palabra que se dice.
- Lo que sí cambia en esos 3 canales: la acción ya está en marcha (8 de 9 contra 5 de 9) y hay más cortes (2,2 contra 1,3).
- Primera frase de los muy vistos: **alguien hace algo físico y absurdo con un objeto**, con número («le hizo 2000 agujeros a un puente nuevo»). La de los flojos da la fecha o describe un estado («En 1960, cuatro soldados…»).
- **Prueba en marcha:** 22 historias `w` empiezan SIN rótulo amarillo y 20 CON él (lista `SINTITULO` en `herramientas/gen3d.py`; las dos partes de una historia van en el mismo grupo). Se espera que sin rótulo se vaya menos gente en los 3 primeros segundos. Se mide con audienceWatchRatio en el segundo 3 y el % visto, con al menos 5 vídeos o 300 vistas por grupo.

### Números del estilo de referencia (1-ene-2027, fotos del tutorial que mandó el dueño)
- Según el tutorial (10 shorts medidos por su autor; no lo hemos comprobado): contorno de la cabeza 2,3 % en el lado de la luz y 7,5 % en la sombra; parpadeo de 2 fotogramas; movimiento de cámara de 1,1 s; plano de 2,7 s.
- Nosotros teníamos 5,4 % igual por todos lados, parpadeo de 3, y cámara a velocidad constante. Ahora: línea fina arriba a la izquierda y gruesa abajo a la derecha, parpadeo de 2, **los ojos miran primero y la cabeza los sigue**, y la cámara arranca y frena suave en ~1,1 s y luego sigue muy despacio.
- Nuestros planos son más cortos (1,7-2,0 s). No se tocan hasta tener datos de retención.
- OpenChatCut (editor de vídeo): no se pudo abrir desde aquí; no hace falta, montamos con nuestro motor.

### Por qué nos quedamos en ~1.000 vistas (1-ene-2027, 69 vídeos con más de 100 vistas; datos en `canal/datos-1ene2027.json`)
- **Casi todos se paran entre 900 y 1.300 vistas**, se vean al 43 % o al 116 %. Las vistas no siguen al % visto (correlación 0,04) y sí algo a **cuántos se quedan en vez de pasar de largo** (`engagedViews / views`, correlación 0,47). Es una relación, no una prueba de causa.
- De cada 100 personas a las que les aparece un short nuestro, **se quedan 49**. Ese es el número a subir; mirarlo siempre en el estudio semanal.
- El estilo tinta retiene más al aparecer: `v` e `y` 55 %, estilos antiguos 41-49 %.
- Los mejores al aparecer: y26 aceite en el mar 65 %, y27 rizo 63 %, v08 rayos X 61 %, y23 sismo 58 %, y30 sal 58 %. Los peores: ketchup 24 %, novela del Titanic 31 %, penicilina 32 % (estilo antiguo, abren con un objeto quieto o un nombre).
- Los `y` duran 57 s de media y se ven 27,6 s; los `v` duran 34 s y se ven 17,9 s. La duración no espanta al aparecer.
- La gente se va sobre todo entre los segundos 4 y 11, en los dos formatos.
- **A probar después de la prueba del rótulo:** que el primer fotograma ya enseñe la cosa imposible en movimiento (y26: el mar que se alisa; y27: el vagón dando la vuelta).
- Comentarios: casi cero en todo el canal. La serie A/B (w31-w50) es la primera que los pide de verdad.
- Público: México 31 %, EE. UU. 13 %, Argentina 9 %, Perú 8 %; 6 de cada 10 tienen de 25 a 44 años.
- **Cola de grabación (1-ene):** hechos y revisados w18, w20-w26 y w28; en marcha w30-w34, w37 y w38; después, con las escenas ya revisadas, w27, w29, w35, w36, w39-w46, w48, w50, w53, w54 y w57-w59. Sin voz todavía (cupo): w47, w49, w51, w52, w55, w56 y w60.
- **Lo que mejoró más las escenas al revisarlas:** que el objeto haga lo que dice la frase en ese momento (el puente cae al decir «cayó», la nube tapa el Sol, el caza vuela al lado del bombardero) y que el lugar se reconozca solo (Big Ben, San Basilio, Santa Sofía). Antes salía un objeto genérico quieto. En los guiones nuevos, pedirlo desde la ficha.
- **Arranque con la cosa en marcha (1-ene-2027):** mirados los 3 primeros segundos de 67 vídeos por publicar. Los `y` arrancan con acción; en los `v` y `w` muchos abrían con una cara tranquila o un objeto quieto. Rehechos 7 (v12, v14, v16, v18, w06, w13, w16): los dos escaladores en la punta con el viento, la mano que suelta la sal, el avión que se mete en la nube, lo que contaba Marco Polo en globos, el barco que se parte contra las rocas, la marinera que gira y sale con bigote, y el emperador (antes salía un niño en su lugar). Se guardan en `herramientas/arranques.json` y se graban en unos minutos con `node motor/render.mjs <ep> --inicio 2` (sólo los 6 primeros segundos).
- **Comparación:** v11, v13, v15 y v43 llevan la portada con Cronos gritando en el primer segundo; v12, v14, v16 y v18 llevan la acción. Mirar cuánta gente se queda (`engagedViews / views`) en unos y en otros a los 7 días de publicados.

### La caída del segundo 4 no la causa el guion (1-ene-2027, 62 vídeos con curva)
- La curva empieza a bajar a los **4,2 s de media (desviación 0,4)** en casi todos, tenga el vídeo 30 o 72 segundos. Comparada con el momento en que empieza la segunda frase (16 vídeos con tiempos exactos): **correlación 0,0**. Parece cosa de cómo se mide o de cómo la gente pasa los shorts. No volver a diseñar para «salvar el segundo 4».
- Lo que sí cambia de un vídeo a otro es **cuántos siguen en el segundo 12** (34 % a 71 % de los que había en el 3,5). Usar esa cifra (`r12`) y los segundos vistos.
- 55 comienzos puntuados a ciegas (pregunta abierta, mismo tema, mito, peligro, acción, visual, famoso): **ninguno predice** r12 ni los segundos vistos (la mayor, acción, −0,27, al revés de lo que creíamos). No inventar reglas de guion con esto.
- Por formato (se quedan al aparecer / siguen en el 12 / segundos vistos):

| | se quedan | r12 | segundos |
|---|---|---|---|
| `y` ingenio, 42-73 s (6) | 59 % | 0,55 | 29,0 |
| `v` biografía rápida, 32-38 s (10) | 55 % | 0,43 | 18,1 |
| estilos antiguos (46) | 46 % | 0,52 | 24,9 |

- El `v` atrae, pero es el que peor aguanta; a igual duración, los otros llegan a 0,51. El `y` es el único bueno en las tres. Son 6 vídeos, con otra voz y otras fechas: indicio, no prueba.
- **Decisión:** las historias nuevas se hacen en formato `y` (un objeto raro, cómo funciona por dentro). Los `v` y `w` ya hechos se publican intercalados con `y`. Se revisa cuando haya 12 `y` publicados.

## Sonido nuevo: músicos de verdad (1-ene-2027)
El dueño insistió: «busca mejores sonidos… busca igualar esos sonidos». Escuchadas tres referencias de millones de vistas: instrumentos acústicos (guitarra, acordeón, pizzicato, percusión ligera, unos 120 BPM), la música cambia de ánimo con la historia y hay de 7 a 14 efectos, cada uno pegado a algo que se ve. Lo nuestro era música sintetizada por código y unos 6 efectos.
- **Música:** 53 piezas CC0 tocadas por músicos en `motor/musica/` (`motor/piezas.py` las monta: tema → misterio en las dos escenas antes del secreto → silencio → tema). Se eligen por historia en `herramientas/musica.json` ([tema, misterio, final]) o solas según el tema. Si no hay catálogo, toca `motor/orquesta.py` (notas sueltas de VSCO-2, CC0, y MuseScore).
- **Medida:** el modelo local CLAP puntúa «grabación de músicos tocando instrumentos» de 0 a 1. Música vieja 0,00; orquesta programada 0,76-0,89; las piezas grabadas casi todas 0,9-1,0 (la más baja elegida, 0,80). Sólo mide la música suelta.
- **Lo que no quedó claro:** Gemini, oyendo la mezcla entera, se contradijo (llamó sintetizador a un acordeón real; antes y ahora empatados). El modelo grande se quedó sin cupo. Decide el dueño de oído y luego r12 en YouTube.
- **Efectos:** 86 grabaciones CC0 de FSD50K elegidas entre unos 9 candidatos por sonido. En `herramientas/sonidos.json` van a mano, palabra por palabra (15-25 por vídeo); en los demás, si una escena queda muda, suena lo que se ve.
- **Prueba:** comparar r12 de los publicados desde el 2-ene con los de antes.
- **Ojo:** si YouTube avisa de derechos por una pieza, quitarla del catálogo y pasar `remezcla.sh`.
- **Voz con la mezcla nueva** (palabras que entiende Whisper): primero salió peor que antes (puente inca 93,0 %) y costó encontrar por qué. Por capas, en el puente: voz sola 96,0; voz + música 97,5; con efectos 93,0. La música a 15 dB no estorba; los efectos sí, porque en las consonantes flojas (s, f) el programa creía que no había voz y los subía. Ahora aguantan bajados toda la palabra (unos 14 dB) y suenan enteros en los huecos: 96,0, igual que la voz sola.
- **Ojo al medir:** el audio sacado de un mp4 va a 48 kHz y el de `audio.wav` a 44,1; hay que remuestrear con la frecuencia real. Con la equivocada, el vídeo viejo sonaba un 9 % más lento y parecía más claro.

## Sombra larga y suelo con piedritas (1-ene-2027)
Sale de un reel de @soymati_ia que mandó el dueño («¿tus personajes se ven pegados?»), que mide los vídeos de Ricks Clips. Sus tres consejos y cómo estamos:
- **La sombra:** el muñeco es plano y su sombra larga sobre el suelo 3D es lo que lo mete en el mundo. La nuestra caía hacia atrás y apenas se veía. Ahora, al aire libre, el sol va detrás y a un lado, y una luz baja de frente rellena. En interiores y calles estrechas no cambia. `E.sol=0` lo apaga.
- **El suelo:** cientos de piedritas 3D con su propia sombra (arena, tierra, campo, nieve, montaña). No en los decorados a medida de los `y`: su suelo no es plano y quedaban flotando.
- **Mídelo:** dice «casi sin cortes y la cámara se mueve el 99 %». El nuestro: el fondo se mueve el 98-100 % del tiempo (el puente inca, 79 %). Lo de «casi sin cortes» lo dice el reel; no lo hemos medido, y choca con los 36 shorts que miramos (los más vistos cortan más). No se tocan los cortes.
- **La historia:** algo raro → todos se burlan → una pista → tenía razón. Orden para los guiones nuevos. La burla sin fuente se narra, no se cita.
- **Regrabados con esto** (además llevan el sonido nuevo): los de la lista de abajo. Los demás siguen con la imagen anterior; en el experimento del arranque, tenerlo en cuenta al comparar.

## Animales dibujados de nuevo y director exigente (1-ene-2027)
- Queja del dueño: «ratas mal hechas, personajes pegados con los animales». Causa: todos los animales compartían un cuerpo de tubo, y el vídeo se aprobó mirando miniaturas.
- `motor/animales.js`: cada animal tiene cuerpo de una pieza, patas que se doblan, trazo fino a la luz y grueso a la sombra, ojos que parpadean y miran, y sombra de contacto. La rata tiene dos posturas (sentada y corriendo).
- `motor/cortes.js`: en los planos de una persona desaparece el animal (o la otra persona) que la taparía o saldría cortado; el plano general se abre hasta que cabe el ancho real del animal; el plano de un animal va sin gente encima.
- `herramientas/validar3d.py` avisa si hay una persona pegada a un animal, animales encimados o ratas gigantes.
- Los vídeos v y w viejos ya cargan `paisaje.js` y `atmosfera.js`: al volver a grabarlos ganan colinas, árboles y cielo nuevos.
- 2-ene: camello nuevo (dos jorobas, carga); fuera el narrador o el testigo delante del gigante en las portadas vivas de v11 y v15 (se tapaban).
- **2-ene, personas y fondos** (sale de comparar las capturas del dueño: los dos shorts de tinta, @aiwithcb v1.4 y el tutorial de la tele). Lo que nos faltaba:
  - Personas (`motor/tinta.js`): barba que sale de la cara, con mechones y bigote, y la boca por encima (antes era una máscara pintada); melena en dos caídas que deja ver el cuello; solapas, bolsillos, botones, cenefas, remiendos, cadena de reloj, correaje y charreteras según el traje; arrugas en los mayores, tizne en los obreros, pecas; costuras y remaches en sombreros; una sola línea limpia en la cabeza.
  - Fondos (`motor/paisaje.js`): nieve blanca con sombras azules, montículos y huellas (parecía cemento); arena con ondas y dunas; cumbre con crestas (era una pirámide). Jeringa redibujada (parecía una espada).
  - Los vídeos ya grabados llevan el dibujo anterior: **no usar `--inicio` en ellos**, porque el arranque no casaría con el resto; se regraban enteros.
  - Segunda vuelta (mismo día): playa con orilla de espuma que va y viene, arena mojada y conchas (el mar enseñaba manchas de arena); avión bimotor, lápida y bacterias dibujados a tinta (`motor/paisaje.js`); charcos con reflejo en las calles de noche, menos en la Antigüedad; losas de noche más oscuras y menos neblina (el suelo salía quemado en blanco).
  - Las láminas pintadas (`THREE.Sprite`) deben llevar `userData.caja=1`: sin eso la cámara no las mide y las corta.
- **Norma:** antes de grabar se miran los fotogramas a tamaño grande y los revisa un segundo agente como director de animación exigente, dos rondas, con nota por área y comparando con las referencias del dueño. En las ratas: animales de 2 a 8, composición de 4 a 6 antes del último arreglo.
- Por medir: retención de w51 frente a los demás w cuando se publique.

## ¿Se puede poner nota a un vídeo antes de subirlo? (1-ene-2027, idea del dueño: reel «Predictor de Viralidad»)
- El «cerebro» de esos reels se parece al modelo TRIBE v2 de Meta: predice actividad cerebral, no vistas, y su licencia (CC BY-NC) no permite uso comercial. No se usa.
- Hecho: `herramientas/nota.py` mide los 5 primeros segundos (luz, color, detalle, movimiento, cortes, volumen) y aprende de los 66 vídeos del canal con dato de «se quedan a mirar».
- **Resultado: todavía no sirve.** Probado con vídeos que no vio, falla por 5,6 puntos; decir siempre la media falla por 5,9. Entre los antiguos no acierta (−0,20) y entre los nuevos, 0,24 con sólo 17 vídeos. Lo único que distingue es estilo viejo o nuevo.
- Por tanto **no se decide nada con esa nota**. Se repite `python3 herramientas/nota.py --aprende` en el estudio de los lunes, con datos nuevos; se usará cuando el acierto entre vídeos del estilo nuevo pase de 0,5 con 40 vídeos o más.
- Lo que sí vale del reel: mirar el vídeo por tramos (segundos 0, 3, 6, 10, 15, 20) antes de publicar. Ya se hace con la hoja de fotogramas grande.
- **Segundo intento, como las skills de «virality predictor»** (leída `mergedmediateam/virality-analyzer`, MIT: usa Higgsfield de pago, 16 s como máximo): `herramientas/juez.py` enseña los 4 primeros segundos a Gemini (gratis, `MODELO_J=gemini-3.1-flash-lite`) y pide cuántos se quedarían.
- Comparado con la gente real (66 vídeos): en total 0,03; antiguos −0,08; estilo nuevo 0,47 con 17 vídeos (la nota de «imagen», 0,55). Puede ser casualidad: se miraron 15 números y son pocos vídeos.
- **Prueba limpia:** predicciones guardadas ANTES de publicar en `canal/juez_prediccion.json` (13 vídeos). Cuando tengan 4 días y 300 vistas, comparar con «se quedan». Hasta entonces no decide nada. Aviso: las da muy juntas (28 a 35) y casi siempre critica lo mismo («animación barata, tono infantil»).

## Materiales de verdad (2-ene-2027) — «se ven raros los 3D»
Comparando en grande con las capturas del dueño (calle y despacho de tonos apagados, tren de acero, «Same prompt + 15 keywords», tutorial de la tele) salían tres causas, todas del acabado y no de un objeto suelto:
1. **Línea negra en todo.** En las referencias sólo la lleva el personaje. Ahora el mundo no lleva contorno (ni por objeto ni por profundidad); personajes, animales y láminas sí.
2. **Superficies inventadas** (rayas y manchas al azar). Ahora `motor/materiales.js` trae 17 materiales reales CC0 de Poly Haven (detalle neutro + relieve) y `motor/mate.js` los tiñe con el color de la ficha: marrón = veta de madera, dorado y gris azulado = metal con brillo, suelos de pasto, arena, nieve, adoquín, losa, tabla; paredes de ladrillo, piedra, tablón y yeso. Suelos grandes con dos escalas mezcladas para que no se note la repetición.
3. **Color chillón y trastos delante del lente.** Saturación final 0,84 (0,72 de noche), mundo apagado un 30 % para que destaque el personaje, sin cortinas/postes borrosos ni hojas y motas flotando, cinco veces menos piedritas.
Además, cantos redondeados en las cajas (`MAT.caja`).
`EP.mate=false` en una ficha vuelve a los colores anteriores de los objetos. Los `y` ya grabados no se tocan.
- Al revisar los cuatro primeros: fuera todo lo borroso delante del lente; andén con losas y sin hierba; caminos de tierra; cuarto nuevo `celda` (piedra, ventanita con barrotes, cadenas y paja) cuando la frase habla de cárcel, así que ya no hace falta poner `rejas` en la ficha.

## Barrido de cámara en vez de cortes (2-ene-2027)

- El dueño volvió a mandar el reel de @soymati_ia («casi sin cortes, la cámara se mueve el 99 %»). Medido esta vez: los `y` cortan cada 9-13 s (y30, y27) y los `v`/`w` cada 2-2,5 s (v15, v43, w59); la cámara ya se mueve el 99-100 % en todos. Los `v` son los que peor aguantan hasta el segundo 12 (0,43 frente a 0,55). Indicio, no prueba: también cambian tema, voz y duración.
- **Prueba:** `E.barrido=1` (en `motor/cortes.js`): dentro de una escena la cámara viaja de un encuadre al siguiente en 0,62 s en vez de cortar. Entre escenas sigue igual.
- **Sin barrido (control):** v43 v15 v11 v22 v45 v13 v34 w59 w51. **Con barrido:** todos los demás `v` (desde v11) y `w`. Publicarlos alternados, uno con y uno sin. Se compara r12 y segundos vistos con 8 de cada uno.
- Nuevas piezas: `paredon` (pared de roca con nieve y cuerda), personaje `enmascarado` y antifaz de terciopelo, colcha apagada, celda de cárcel.

