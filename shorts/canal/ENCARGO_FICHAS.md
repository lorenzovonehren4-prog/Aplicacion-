# Encargo: 10 fichas de shorts de historia (español neutro, canal de historia)
Escribe UN solo archivo (el que te indique el encargo) en /home/user/Aplicacion-/shorts/herramientas/fichas3d/. No toques ningún otro archivo, no uses git, no generes audio ni renders.
Lee antes: shorts/canal/GUIA_VIRAL.md y, como modelo de formato, shorts/herramientas/fichas3d/v31-v40.py. Temas ya usados (no repetir ninguno, ni con otro nombre): canal/temas_usados.txt
Principio del archivo: `ERA={'wNN':'antigua|medieval|japon|moderna|xix|xx',...}` (moderna = siglos XV-XVIII) y `ALEGRE='wNN wNN'` (los de tono ligero). Luego 10 llamadas EP(...).
EP('wNN-slug','TITULO CORTO (año o nombre, max 10 caracteres)','SUBTITULO (max 22)','Título de YouTube con gancho (max 60) + 1 emoji',['fuente 1','fuente 2'],[ 8 escenas ])
Escena: ('frase narrada','set:luz','cam1,cam2','obj x z [escala] [@altura] [>dx,dy,dz]; ...','personaje x z [giro] [cara] [gesto]; ...','ROTULO','shake' opcional)
- luz: dia tarde noche tormenta sala(interiores) espacio. cam: amplio cara orbita grua baja dron lado heroe lejos cerca subir (dos distintas por escena).
- set: ciudad campo mar playa desierto nieve selva montana interior antartida luna hielo laboratorio bunker cueva fondo espacio calle_nueva
- obj y personajes: sólo los de los modelos y los que acepte el validador (lista P y PRE en motor/auto3d.js).
- cara: normal alarma duda alivio sorpresa **enojo burla risa triste miedo** (exageradas; usar al menos dos por historia, y siempre `burla` o `risa` cuando alguien se burla). gesto: saluda señala brazos piensa escribe camina corre tumbado. También **cae** (en el aire; con cámara `aire,aire` y el objeto `rafagas 0 0`, sin mostrar nunca el golpe), **empuja**, **tiembla** y **salta**. El momento más fuerte de la historia se tiene que VER, no sólo contar.
- Personajes en x de -2.2 a 2.2 y z de -1 a 1; separados al menos 1.3; objetos grandes detrás (z<-5), pequeños al lado. Escena vertical: lo importante cerca de x=0. Las ciudades son un callejón de 7 de ancho: torres o templos en z=-30 con x cerca de 0.
Guion: 75-95 palabras en total. Frase 1 = gancho que se entiende solo, con el dato más raro; tensión y un giro hacia la escena 6-7; última frase = pregunta corta que haga comentar. Frases cortas; números y años escritos con letras en la narración (cifras en el rótulo). Rótulo de 1 a 3 palabras.
Rigor: comprueba cada historia con WebSearch en al menos dos fuentes fiables; pon en `fuentes` sólo las que hayas consultado. Si algo es leyenda, dilo en la narración («se cuenta», «según la leyenda»). Nada de líderes vivos ni opinión política. Sin anacronismos: `avion` es un reactor moderno; `biplano` es para 1903-1930; `coche`, `tren`, `radio` sólo en su época. Lo dibujado debe corresponder a la frase.
Termina con: cd /home/user/Aplicacion-/shorts && python3 herramientas/validar3d.py <tu archivo> → debe decir «10 ok».
Informe final: máximo 10 líneas con la lista id–tema y cualquier dato que no hayas podido confirmar.

# SERIE «¿A o B?» (sólo si tu encargo lo pide)
Cada historia REAL ocupa DOS fichas seguidas: parte 1 (id impar) y parte 2 (id par). Elige historias en las que una persona tuvo que decidir algo muy difícil y el desenlace sorprende.
- Parte 1: 75-90 palabras. Cuenta hasta el momento exacto de la decisión, sin revelar qué pasó. Escena 8: frase narrada tipo «¿Qué harías tú? ¿A, …, o B, …? Comenta tu letra y mira la parte dos.»; rótulo '¿QUÉ HARÍAS?'; y el séptimo campo es 'AB=opción A|opción B' (cada opción de máximo 24 caracteres, ambas razonables).
- Parte 2: 70-90 palabras. Frase 1 recuerda la situación y la duda en una sola frase, de modo que se entienda sin haber visto la 1; luego qué se decidió de verdad, consecuencias y giro; termina con pregunta corta. Título de YouTube acabado en «(Parte 2)» y el de la 1 en «¿A o B?».
- Slugs: wNN-tema-1 y wMM-tema-2. Nada sobre autolesiones ni suicidio; nada gráfico.

## Mapa animado (25-dic-2026)
Para un viaje, una invasión o «¿dónde fue?»: set `mapamundi:dia`, sin objetos ni personajes, y en el séptimo campo `MAPA=lon,lat,Nombre>lon,lat,Nombre*France,Peru` (los países pintados van con su nombre en inglés, como en `motor/mundo.js`). La ruta se dibuja sola y la cámara la sigue. Un punto intermedio sin nombre curva la ruta; con un solo punto, señala un lugar. Como mucho uno por vídeo, nunca en la primera ni en la última escena. Las fronteras son las de hoy: no decir que son las de la época, y no pintar territorios en disputa.

## Escenas de mar (25-dic-2026)
Con personajes, el motor pone solo una cubierta de barco bajo sus pies; si la frase dice que están en el agua («al agua», «náufragos», «nadaba», «ahogaba»), los mete en el agua. Con «tiburones» en la frase, `pez` se dibuja como aleta.

## Sitios, posturas y objetos en la mano (automático)

- `interior` ya no es siempre el mismo cuarto: `motor/cuartos.js` elige hospital, tribunal, trono, taberna, camarote, taller, oficina, dormitorio, estudio, granero o salón **según las palabras de la frase**, los objetos y los personajes. Si sale el que no toca, cambia una palabra de la frase o añade la regla en `CUARTOS.tema`. (Antigua y Japón conservan su interior propio.)
- `ciudad` alterna callejón y plaza (`motor/lugares.js`): mercado y fuente (medieval/moderna), templo y columnas (antigua), comercios con escaparate (xix/xx). Un objeto grande al fondo (z < -10, tamaño ≥ .9) abre hueco en la plaza para que se vea.
- `campo` tiene colinas con contorno, camino, valla y robles; las nubes son nítidas.
- Los personajes se inclinan hacia quien tienen al lado (o se apartan si la cara es de miedo) y, si no llevan gesto, cruzan los brazos, explican con la mano o sostienen su objeto (bastón, cetro, lanza, fusil, horca, pico, martillo, libro, libreta, tablilla, frasco, plano, bolsa o catalejo). Con cara triste o de susto, las manos van libres.

## Montaje automático (`motor/cortes.js`)

- Cada frase se reparte en 2-4 tomas (una cada ~1,5 s): grupo, **plano detalle del objeto en el momento en que la voz lo nombra**, cara y contrapicado. En la primera frase el detalle entra a partir de 1,3 s.
- Por eso, **pon en la escena el objeto que nombra la frase**. Las palabras que lo activan están en `VOZ` (si falta una, añádela). Sin coincidencia se enseña el primer objeto con interés; los de relleno (`NO`) no salen solos.
- Los objetos se ven enormes: si uno es feo de cerca, hay que redibujarlo en `motor/objetos.js` o `motor/animales.js`.
- Animales en tinta: caballo, alce, vaca, buey (la `vaca` de Japón), perro, cabra, cerdo, oveja, oso, osito, rata, elefante, pato, pollo y paloma. Caminan si llevan movimiento (`>x,y,z`).
- Nuevos: `grada` (estadio con público), `relojito` (reloj de mesa), `sello` (escudo de madera), `tumba` con flores.
- `tanda3d.sh` escribe `tomas.json` y `sonido.py` pone un soplo en cada corte y un toque cuando aparece el objeto.

## Objetos de época (`motor/historia.js`, 26-dic-2026)

- México: canoa, chinampa. Comida: pasteles, sal, dulces, papas, taza, copa. Viaje: camello, carpa, trineo, moto, lancha, billete, carbon. Montaña: cumbre, oxigeno. Ciencia: prisma, manzana, jupiter, jeringa, eter, adn, virus, mosquito, bobina (torre de Tesla), cometa, morse, telefono, computadora, braille, punzon. Guerra y cárcel: arco, rejas, grilletes, mascara, ruina. Otros: tanque (Houdini), esclusa, capsula, paracaidista, vesubio, columna, chorro, trofeo, montgolfier.
- Añadidos para w01–w50: bote, kayak, cachalote, remolino, petrolera, inodoro, skylab, catapulta, teja, campeon (estatua de mármol; `estatua` usa la misma), bueyguerra, acuestas (mujer cargando a su marido), murcielago, unicornio, periodico, multa, visado, tycho (cabeza con nariz de metal), brillo (resplandor verde, no roba el plano), transito (Venus por el Sol), yunque, colgado (alpinista en la cuerda, sin gente delante), maletero.
- El motor abre 1,2 s encima de aquello de lo que habla el gancho: si dice «este hombre/rey…», la cara del personaje con la emoción más fuerte de la escena 1; si nombra una cosa, esa cosa. Poner siempre en la escena 1 al protagonista o la cosa, con cara fuerte (alarma, enojo, sorpresa, miedo, risa).
- Lo que dice el gancho se tiene que VER en la primera escena. La carpa y el barril roban el plano: no ponerlos si lo importante es la gente.
- Metro: `anden 0 -5.6` tapa el fondo entero (set `campo:dia`), con `loco` o `electrico` en z=-7.2.
- La carpa de circo (`tienda`) no sirve para expediciones: usar `carpa`. Enfermedades: `virus` si es virus, `bacteria` sólo si es bacteria.
- `python3 herramientas/cambia.py cambios.json` cambia escenas sin tocar el texto ni la voz; `reescribe.py` cambia el texto.

## Segunda frase (recomendado; el 1-ene-2027 se vio que no explica la caída)
Nada de «Se llamaba…», «Era…», «Fue en mil…» en la frase 2: ahí se va más de la mitad de la gente que perdemos. La frase 2 sube la apuesta (qué peligro hay, qué salió mal, por qué parece imposible). El nombre, el año y el lugar van en `big` (rótulo). El nombre se dice cuando la historia ya engancha, en la 3 o después.

### Objetos y personajes añadidos con w51–w60

- Objetos: `calendario` (octubre de 1582: se tachan solos del 5 al 14; no sirve para otras fechas), `balsa` (ya lleva un náufrago pescando; no poner otra persona), `colgante` (puente que se retuerce, con coche), `hielos` (bloques con aserrín), `maleta`, `globoparches` (globo de retales con cuatro personas), `colas`, `jaula`, `huascar` (monitor peruano).
- Animales: `gato`, `ratasincola`.
- Personajes: `viajera` (vestido y sombrero, xix), `grau`. En `antigua`, `pirata` ya no lleva tricornio.
- En el mar, las palabras «náufrago», «ahogar» o «nadar» quitan la cubierta y meten a los personajes en el agua.

### Portadas (idea del dueño, 27-dic-2026: «depende del tema»)

- `node herramientas/portada.mjs <episodio>` lee la escena de `herramientas/portadas.json` y deja `<episodio>/portada.jpg` (1080×1920, sin texto).
- Receta: arriba, enorme, lo que da miedo o asombro; abajo, el protagonista de cerca con la cara `grito`; colores que chocan y rayos detrás (`rayos`, colores en `cielo`).
- Según el tema: peligro (volcán, ola, invasor) → `caramala` o el personaje gigante (`malo`); invento o animal → la cosa gigante con su truco a la vista; historia seria o de respeto (Grau) → sin monstruo ni caricatura, la emoción de la cara y el objeto clave. Nunca `caramala` sobre personas reales ni en tragedias recientes.
- Escena en `portadas.json`: `cosas` = [objeto, x, y, z, ancho, alto, giro] (se encajan solas; lo gigante va en y≈4.8, z=-3), `gente` admite tamaño (`noble@.9`). `original: 1.1` usa ese segundo del propio vídeo sin textos: va bien en las historias «y», que ya abren fuerte. Vigilar gorras y cascos de otra época.
- La portada enseña algo que sale en el vídeo. No copiar el gallo ni los monstruos de otros canales.
- YouTube admite portada propia en Shorts (9:16, con límite diario).

## Animales y revisión
- Deja aire entre personas y animales: persona a un lado (x ±1,8) y animal al otro, o animal al fondo (z −5) entre dos personas separadas (x ±2). Ratas a escala 0,8–1,1; `validar3d.py` no debe dar ningún AVISO.
- El giro de la historia se ve en pantalla (la rata con la cola vendada), no sólo se dice.
- Revisión obligatoria a tamaño grande por un segundo agente (director exigente, dos rondas) antes de grabar.
