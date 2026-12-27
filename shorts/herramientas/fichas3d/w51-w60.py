ERA={'w51':'xix','w52':'antigua','w53':'moderna','w54':'xx','w55':'xix','w56':'xix','w57':'xx','w58':'xx','w59':'xx','w60':'xix'}
ALEGRE='w51 w53 w55 w58 w60'
EP('w51-ratas-hanoi','1902','COLAS POR DINERO','Pagaban por cada cola de rata y salió fatal 🐀',['Wikipedia: Great Hanoi Rat Massacre','Atlas Obscura: Hanoi Rat Massacre 1902','Saigoneer: Michael Vann on the colonial rat hunt'],[
("Esta ciudad pagaba por cada cola de rata, y cada vez había más ratas.",'ciudad:noche','amplio,cara','rata 0 .6 1.5 >1.5,0,0; rata -2.6 -2 1.2 >2,0,0; rata 2.4 -3 1.2 >-2,0,0','policia -1.8 -1.6 25 alarma','¡RATAS!'),
("El gobierno tenía miedo de la peste, así que mandó gente a cazarlas en las alcantarillas.",'cueva:noche','lado,cerca','rata 0 -2.4 1.2 >3,0,0; rata -2 -4 1 >3,0,0','obrero -1.3 .2 30 miedo; obrero 1.4 -.4 -30 duda','HANÓI'),
("En un solo día mataron más de veinte mil, y no alcanzaba.",'ciudad:tarde','dron,baja','rata -2 -2 1.1 >2,0,0; rata 1.6 -3 1.1 >-2,0,0; rata 0 -6 1 >2,0,0; barril 3 -4','policia 0 .6 0 alarma','20 000 EN UN DÍA','shake'),
("Entonces ofrecieron una moneda a quien trajera una cola.",'interior:sala','cerca,cara','mesa 0 -1.8; colas -.5 -1.8 .9 @1.55; moneda 1.3 -1.6 .5 @2.2','hombre 1.6 .5 -30 normal señala; campesino -1.6 .5 30 sorpresa','UNA MONEDA'),
("Llegaban montones de colas, y todo parecía un éxito. Pero algo no cuadraba.",'interior:tarde','grua,cara','mesa 0 -1.8; colas 0 -1.8 1.3 @1.55','hombre -1.5 .4 30 risa brazos; policia 1.6 .2 -30 alivio','¡FUNCIONA!'),
("Alguien vio ratas vivas, corriendo sin cola. ¿Por qué no las mataban?",'ciudad:dia','lejos,lado','ratasincola 0 -.6 1.5 >3,0,0; ratasincola -3 -2.4 1.1 >3,0,0','policia 1.6 -1.6 -25 sorpresa; mujer -1.8 -2 25 miedo','¿SIN COLA?'),
("Las soltaban para que tuvieran más crías. Y en las afueras, encontraron criaderos de ratas.",'campo:dia','cerca,cara','jaula 0 -1.8 1.1; rata -.8 -1.8 .8 @.3; rata .9 -1.8 .8 @.3','campesino -2 .6 30 burla; policia 2 .5 -30 enojo','EL NEGOCIO'),
("Cancelaron el premio. ¿Tú también habrías criado ratas?",'campo:tarde','heroe,amplio','rata 1.5 0 1.4; interrogacion 0 -3','campesino -1.8 0 20 burla','¿Y TÚ?'),
])
EP('w52-cesar-piratas','75 a. C.','EL REHÉN MANDÓN','Los piratas pidieron poco por él y se ofendió 🏴‍☠️',['Livius: Plutarch, Caesar and the pirates','History.com: Julius Caesar and the pirates','Plutarch, Life of Caesar (LacusCurtius)'],[
("Unos piratas capturaron a este joven, y él se ofendió, porque pedían muy poco por él.",'mar:dia','amplio,cara','barco 0 -11 1','cesar 0 .4 0 enojo brazos; pirata -2.2 -.6 30 sorpresa; pirata 2.2 -.6 -30 burla','EL REHÉN'),
("Querían veinte talentos de plata, y él les dijo que valía cincuenta.",'mar:tarde','cerca,cara','cofre 1.9 -1.6 .8; oro -1.9 -1.4 .6','cesar -.8 .4 30 burla señala; pirata 1.4 .2 -30 sorpresa','20 → 50'),
("Mientras llegaba el rescate, les daba órdenes, y los mandaba callar para poder dormir.",'playa:noche','lado,lejos','fuego 2.4 -3 .8; palma -4 -6','cesar -1 .4 30 enojo señala; pirata 1.2 .2 -30 miedo; pirata 2.6 -.8 -30 duda','¡SILENCIO!'),
("Les leía sus poemas, y si no aplaudían, los llamaba ignorantes.",'playa:tarde','cara,orbita','roca -3 -4 .8; palma 4 -6','cesar 0 .6 0 enojo brazos; pirata -2.2 -.6 30 duda; pirata 2.2 -.6 -30 burla','POESÍA'),
("Y les prometió, medio en broma, que un día los iba a ejecutar. Acuérdate de esa promesa.",'mar:tarde','baja,cara','bandera -3 -4','cesar 0 .5 0 burla señala; pirata -2 -.6 30 risa; pirata 2 -.6 -30 risa','LA PROMESA'),
("Ellos se rieron. Después de treinta y ocho días, llegó el rescate, y lo soltaron.",'playa:dia','grua,cara','cofre 0 -1.6 1; oro 1.8 -1.8 .7','pirata -1.6 .3 30 risa brazos; pirata 1.7 .3 -30 risa','38 DÍAS'),
("Entonces él volvió con barcos, los atrapó, y cumplió su palabra. Era Julio César.",'mar:tormenta','heroe,cerca','barco -3 -10 1; barco 4 -14 1','cesar 0 .4 0 normal señala; romano -2 -.6 25 enojo; romano 2 -.6 -25 enojo','JULIO CÉSAR','shake'),
("Así lo cuenta Plutarco. Pidieron veinte por él, y les salió carísimo.",'mar:tarde','heroe,amplio','','pirata -1.8 0 20 miedo','CARÍSIMO'),
])
EP('w53-diez-dias','1582','LOS DÍAS BORRADOS','Se acostaron el 4 y despertaron el 15 📅',['Wikipedia: Gregorian calendar','Atlas Obscura: When the Pope Made 10 Days Disappear','Catholic Answers: Teresa of Avila and the 10 lost days'],[
("Millones de personas se acostaron un cuatro de octubre, y se despertaron el día quince.",'interior:noche','amplio,cara','calendario 0 -2.6 1.05; cama 3 -1.6 .8','hombre -1.7 .5 25 sorpresa brazos','4 → 15'),
("Y nadie durmió de más. Les habían borrado diez días del calendario. ¿Por qué?",'interior:sala','cerca,cara','calendario 0 -1.8 1.15','mujer 1.9 .5 -30 miedo; campesino -1.9 .5 30 sorpresa','¿Y ESOS DÍAS?'),
("El error venía de la antigua Roma: su año duraba unos once minutos de más.",'interior:tarde','orbita,cerca','mesa 0 -1.8; relojito 0 -1.8 1.2 @1.55','sabio -1.7 .4 30 duda señala','11 MINUTOS'),
("Parece poco, pero siglo tras siglo, se juntaron diez días enteros.",'campo:noche','lejos,cara','telescopio 1.4 -1.6; luna -4 -22','sabio -.8 .4 40 alarma piensa','10 DÍAS'),
("Así que el papa Gregorio trece dio la orden de saltárselos.",'interior:sala','heroe,cara','libro 1.9 -1.6 .8 @1.2; mesa 1.9 -1.6 .8','papa -.4 .3 15 normal señala; monje -2.3 -.6 35 sorpresa','GREGORIO XIII'),
("Santa Teresa murió justo esa noche, y al día siguiente ya era quince.",'campo:noche','grua,cerca','tumba 0 -2 1.3; luna 4 -22','monje -1.9 .4 30 triste','ESA NOCHE'),
("Inglaterra no quiso. Tardó ciento setenta años, y tuvo que borrar once.",'ciudad:dia','lado,cara','reloj 0 -30 1.4; periodico 0 -2.4 .7','noble -1.8 .5 30 enojo; noble 1.8 .4 -30 duda','INGLATERRA, 1752'),
("¿Y si tu cumpleaños caía en esos diez días?",'interior:tarde','heroe,amplio','calendario 1.4 -3.4 .9; interrogacion -1.6 -3','nino -1.8 0 20 triste','¿TU CUMPLEAÑOS?'),
])
EP('w54-poon-lim','1942','SOLO EN EL MAR','133 días solo en una balsa 🌊',['Guinness World Records: Longest time adrift at sea, alone','Wikipedia: Poon Lim','Marine Trust: Poon Lim'],[
("Este hombre pasó ciento treinta y tres días solo, en una balsa, en medio del océano.",'mar:dia','amplio,cara','balsa 0 -7 1.4','','133 DÍAS'),
("Y no nadaba bien, así que se ató una cuerda a la muñeca, por si se caía.",'mar:tormenta','cerca,baja','balsa 0 -3 1.15; ola 3 -13 1','','LA CUERDA','shake'),
("Un submarino había hundido su barco, y le quedaban galletas y algo de agua. ¿Y después?",'mar:noche','lejos,orbita','submarino -3 -10 1; fuego 3.4 -14 1.4; balsa .6 -3 .9','','TORPEDEADO'),
("Cuando se acabaron, sacó el resorte de su linterna, y lo dobló para hacer un anzuelo.",'mar:tarde','cerca,lado','balsa 0 -3 1.2','','UN ANZUELO'),
("Bebía agua de lluvia, y pescaba. Hasta se comió un tiburón.",'mar:dia','dron,cerca','pez -2.4 -1.6 1.2 >2,0,0; balsa .6 -4 1.1','','¡TIBURÓN!'),
("Vio pasar barcos y aviones, pero nadie lo rescató. ¿Cómo salió de ahí?",'mar:dia','grua,lejos','vapor -3 -17 1 >5,0,0; balsa 0 -3 1; bimotor 3 -16 .7 @7 >-6,0,0','','NADIE PARÓ'),
("Unos pescadores lo encontraron cerca de Brasil. Y se bajó caminando.",'playa:dia','lado,cara','bote 2.6 -5 .9; palma -4 -6','marinero 0 .4 0 alivio brazos; campesino -2 -.4 30 sorpresa','BRASIL'),
("Ciento treinta y tres días en medio del mar. Y ni siquiera nadaba bien.",'playa:tarde','heroe,amplio','palma -4 -6','marinero -1.8 0 20 alivio','133 DÍAS'),
])
EP('w55-nellie-bly','1889','72 DÍAS','La vuelta al mundo con una sola maleta 🌍',['Smithsonian: Nellie Bly\'s record-breaking trip','PBS American Experience: Around the World in 72 Days','Heinz History Center: Nellie Bly'],[
("Esta periodista dio la vuelta al mundo sola, con una sola maleta.",'ciudad:dia','amplio,cara','maleta 1.7 .2 .8','viajera 0 .4 0 risa brazos','UNA MALETA'),
("Su jefe le había dicho que eso sólo lo podía hacer un hombre.",'interior:sala','cara,cerca','mesa 1.2 -1.6','hombre 1.4 .2 -30 burla señala; viajera -1.3 .3 30 enojo','«IMPOSIBLE»'),
("Y ella quería ganarle a un personaje de novela, que tardó ochenta días.",'interior:tarde','cerca,cara','mesa 0 -1.8; libro 0 -1.8 1.1 @1.5','viajera -1.7 .4 30 normal señala','80 DÍAS'),
("En Francia se desvió para conocer a Julio Verne, el autor del libro.",'interior:sala','lado,cara','libro 2.6 -2 .8 @1; silla -3 -2','sabio 1.1 .2 -30 alivio saluda; viajera -1.1 .2 30 alivio saluda','JULIO VERNE'),
("Y siguió en barco y en tren: Egipto, Ceilán, Hong Kong y Japón. Pero no iba sola en esto.",'mapamundi:dia','amplio,dron','','','LA RUTA','MAPA=-74,40.7,Nueva York>-1.4,50.9,Inglaterra>32.3,30,Egipto>79.9,6.9,Ceilán>114.2,22.3,Hong Kong>139.7,35.5,Japón'),
("En Hong Kong se entera de algo: otra periodista le está haciendo una carrera, al revés. ¿Quién ganó?",'ciudad:tarde','cerca,cara','periodico 1.7 -.8 .8','viajera -.8 .4 20 sorpresa','¡UNA RIVAL!','shake'),
("Nellie Bly llegó en setenta y dos días, y le ganó por cuatro.",'ciudad:dia','heroe,grua','tren 0 -9 1; bandera_eeuu -3 -3','viajera 0 .4 0 risa brazos; mujer -2.2 -1 30 alivio saluda; hombre 2.2 -1 -30 sorpresa','¡72 DÍAS!'),
("¿Tú qué meterías en una sola maleta?",'ciudad:tarde','heroe,amplio','maleta 1.7 -1; interrogacion 0 -3.4','viajera -1.8 0 20 burla','¿QUÉ LLEVAS?'),
])
EP('w56-grau','1879','LA CARTA DE GRAU','Hundió un barco y salvó a sus enemigos ⚓',['El Peruano: Combate naval de Iquique','Infobae Perú: Caballero de los Mares','Currículum Nacional de Chile: cartas de Miguel Grau y Carmela Carvajal','Wikipedia: Battle of Iquique'],[
("Este marino hundió un barco enemigo, y después mandó sus botes a salvar a la tripulación.",'mar:tormenta','amplio,cara','huascar 0 -11 1','grau 0 .4 0 alarma señala','¡A LOS BOTES!'),
("Porque, según contó uno de sus oficiales, en el agua ya no eran enemigos.",'mar:tarde','lado,cerca','bote 0 -3.4 1; huascar 1 -14 .8','','YA NO ERAN ENEMIGOS'),
("Perú y Chile estaban en guerra, y pelearon frente a Iquique.",'mar:dia','dron,baja','huascar -2.4 -9 .9 >2,0,0; barco 3 -11 .9','','IQUIQUE','shake'),
("El capitán chileno, Arturo Prat, había muerto peleando en el barco peruano. ¿Y qué hizo el peruano?",'mar:tarde','cerca,lejos','huascar 0 -10 1; bandera_blanca -3 -3','marinero -1.4 .2 25 triste; marinero 1.5 .2 -25 triste','ARTURO PRAT'),
("Miguel Grau hizo algo inesperado: le escribió a la viuda.",'interior:noche','cara,cerca','mesa 0 -1.8; carta 0 -1.8 .9 @2.2; lampara 3.2 -2.6','grau -1.6 .4 30 triste escribe','UNA CARTA'),
("Le mandó la espada de su esposo, y le dijo que había sido muy valiente.",'interior:sala','grua,cara','mesa 0 -1.8; carta -.6 -1.8 .8 @2.2; cofre 1.1 -1.8 .5 @1.5','mujer 0 .7 0 triste','LA ESPADA'),
("Ella le dio las gracias. Y a él, hasta hoy, lo llaman el Caballero de los Mares.",'mar:tarde','heroe,cara','huascar 0 -12 1; sol 5 -30','grau 0 .4 0 normal saluda','EL CABALLERO'),
("Meses después, Grau también murió en combate. En el mismo mar.",'mar:tarde','heroe,amplio','huascar -2 -14 .8','grau -1.8 0 20 duda','EL MISMO MAR'),
])
EP('w57-tacoma','1940','EL PUENTE DE GOMA','El puente que se retorcía con el viento 🌉',['Washington State DOT: Tacoma Narrows Bridge history','ASCE: Professor Farquharson\'s Dog','HistoryLink: Tacoma Narrows Bridge collapse'],[
("Este puente se retorcía con el viento, como si fuera de goma.",'mar:dia','amplio,baja','colgante 0 -9 1.1 @1.8','','SE RETUERCE','shake'),
("Y había un hombre arriba, con el perro de su hija dentro del coche.",'mar:dia','cerca,lado','colgante 1 -5 1.1 @.8','','UN COCHE ARRIBA'),
("El puente tenía cuatro meses, y se movía tanto, que la gente lo cruzaba por diversión.",'campo:dia','cara,grua','colgante 0 -11 .9 @.8','hombre -1.4 .4 25 risa brazos; mujer 1.4 .4 -25 risa','4 MESES'),
("Pero ese día empezó a girar de lado a lado.",'mar:tormenta','orbita,cerca','colgante 0 -7 1 @1','','65 KM/H','shake'),
("El hombre salió, y se arrastró hasta la orilla. Pero Tubby, el perro, no se quiso bajar. ¿Quién iba a volver por él?",'campo:tormenta','cara,cerca','coche 2 -4 1; perro 1.6 -.4 .8','hombre -1.2 .5 20 miedo corre','TUBBY'),
("Volvió un profesor, y el perro, muerto de miedo, lo mordió.",'campo:tormenta','lado,cara','perro 1.2 -.2 1; coche 3.6 -4 1','sabio -1.2 .4 30 sorpresa brazos','LO INTENTÓ'),
("El puente se cayó, y sólo murió Tubby. Desde entonces, los puentes se prueban con viento.",'interior:sala','cerca,cara','mesa 0 -2; colgante 0 -2 .24 @1.6','ingeniero -1.7 .4 30 triste; ingeniero 1.7 .4 -30 duda','LA LECCIÓN'),
("¿Tú habrías vuelto por él?",'campo:tarde','heroe,amplio','perro 1.4 0 1; interrogacion 0 -3.4','hombre -1.8 0 20 triste','¿VOLVERÍAS?'),
])
EP('w58-gato-espia','AÑOS 60','EL GATO ESPÍA','La CIA gastó millones en un gato espía 🐱',['Smithsonian: Acoustic Kitty','History.com: CIA spy cat','Wikipedia: Acoustic Kitty','Boundary Stones (WETA): the federal government\'s cat'],[
("Este gato le costó millones a la CIA, porque lo querían convertir en espía.",'interior:noche','amplio,cara','gato 0 .4 1.7; mesa 3 -3','hombre -1.8 -.6 25 normal piensa','AGENTE GATO'),
("Le pusieron un micrófono en la oreja, y una antena escondida en el pelo.",'laboratorio:sala','cerca,cara','mesa .6 -1.8; gato .6 -1.8 1 @1.5','cientifico -1.6 .4 30 normal señala','UN MICRÓFONO'),
("La idea era que se sentara cerca de unos espías, en un parque, y lo grabara todo.",'campo:dia','lado,cara','gato 0 .9 .9; arbol -4 -6','hombre -1.5 -.8 30 duda; hombre 1.6 -.8 -30 duda','EN EL PARQUE'),
("Porque, ¿quién va a sospechar de un gato?",'campo:tarde','cerca,orbita','gato 0 0 1.5; arbol 4 -7','','¿SOSPECHOSO?'),
("Pero había un problema, que conoce cualquiera que tenga gato: no hacía caso.",'interior:sala','cara,lado','gato 1.4 .4 1.2 >1.2,0,0; silla -3 -2','cientifico -1.2 .4 30 enojo señala','NO HACE CASO'),
("¿Y cómo terminó? Se cuenta que, en la primera prueba, el gato cruzó la calle, y lo atropelló un taxi.",'ciudad:tarde','lejos,cerca','coche 2.8 -4 1; gato -1.2 -.4 1 >1.5,0,0','hombre -2.2 -1.6 30 miedo','LA LEYENDA'),
("Pero un técnico dijo que no: el gato vivió, y lo cancelaron porque no se podía entrenar.",'interior:noche','cara,cerca','gato 1.4 .3 1.2; mesa 0 -2.6','sabio -1.2 .4 25 alivio brazos','CANCELADO'),
("Millones de dólares, y el gato hizo lo que hacen todos los gatos: lo que le dio la gana.",'interior:tarde','heroe,amplio','gato 1.6 .2 1.3','nina -1.8 0 20 risa','UN GATO'),
])
EP('w59-globo-fuga','1979','LA FUGA EN GLOBO','Cosieron un globo en casa para escapar 🎈',['Wikipedia: East Germany balloon escape','Bundesarchiv: Spektakuläre Fluchtversuche','TIME: The Great Balloon Escape','Damn Interesting: Up in the Air'],[
("Este globo lo cosieron dos familias en su casa, para escapar de su país.",'campo:noche','amplio,cara','globoparches 0 -6 1.1','','HECHO EN CASA'),
("Si los descubrían, iban a la cárcel. Y en la frontera había guardias y minas.",'campo:noche','lado,cara','muro 0 -8 1; torre -3 -11 .7','soldado -1.5 .3 25 enojo; soldado 1.5 .3 -25 enojo','LA FRONTERA'),
("Compraban la tela de a poco, en ciudades distintas, para que nadie sospechara.",'ciudad:dia','cerca,cara','maleta 1.7 0 .8','hombre 0 .4 0 miedo; mujer -1.8 -.6 25 duda','LA TELA'),
("Una familia lo intenta primero, pero el globo se moja en una nube, y cae antes de cruzar.",'montana:noche','baja,lejos','globoparches 0 -7 1 @3 >0,-2.4,0; nube 3 -9 1 @6','','FALLÓ','shake'),
("Y la policía encontró el globo, y los empezó a buscar. Ya no había marcha atrás.",'campo:dia','cara,lado','perro 2.6 .2 1; arbol -4 -7','policia -1.2 .3 25 enojo señala; policia 1.3 .3 -25 enojo','LOS BUSCAN'),
("Entonces cosieron otro más grande, y una noche subieron los ocho, cuatro eran niños.",'montana:noche','grua,cerca','globoparches 0 -7 1.2 @.6 >0,2.4,0; luna -4 -24','','OCHO PERSONAS'),
("Cayeron a oscuras. ¿De qué lado estaban? Un policía les dijo: están en el oeste.",'campo:noche','cara,heroe','arbol -4 -7','hombre -1.4 .4 25 risa brazos; mujer .2 -.4 0 risa brazos; policia 1.8 .4 -30 alivio señala','¡LIBRES!'),
("¿Tú te habrías subido?",'campo:noche','heroe,amplio','globoparches 1 -8 .9; interrogacion -1.4 -3','nino -1.8 0 20 miedo','¿SUBIRÍAS?'),
])
EP('w60-rey-hielo','1806','EL REY DEL HIELO','Quería vender hielo en el Caribe y se rieron 🧊',['Smithsonian: The Ice King Cometh','National Geographic: Frederic Tudor, King of Ice','PBS NewsHour: the icy backstory','Wikipedia: Frederic Tudor'],[
("Todos se rieron de este hombre, porque quería vender hielo en el Caribe.",'playa:dia','amplio,cara','hielos 2 -2 .8; palma -4 -6','hombre 0 .4 0 enojo; mercader -2.2 -.8 30 risa','¿HIELO?'),
("Y al principio tenían razón: el hielo llegó, y nadie se lo compró.",'playa:tarde','cerca,cara','hielos 0 -2 1','hombre -2 .5 30 triste; mujer 2 .4 -30 burla','NADIE COMPRA'),
("Se llenó de deudas, y lo metieron a la cárcel varias veces. ¿Y cómo lo arregló?",'cueva:noche','cara,lado','rejas 0 1.4 1','hombre 0 -.4 0 triste','A LA CÁRCEL'),
("Cortaba hielo de los lagos, y lo tapaba con aserrín para que no se derritiera.",'nieve:dia','grua,cerca','hielos 1.2 -1.8 1; pino -4 -6 1.2','obrero -1.5 .4 30 normal señala','ASERRÍN'),
("Y a los bares se lo regalaba, hasta que la gente se acostumbró a las bebidas frías.",'interior:noche','cerca,cara','mesa 0 -1.8; hielos -.7 -1.8 .4 @1.55; taza 1 -1.7 .9 @1.55','hombre 1.7 .4 -30 risa señala; mercader -1.7 .4 30 alivio','GRATIS'),
("Entonces hizo lo imposible: mandó un barco de hielo hasta la India.",'mapamundi:dia','amplio,dron','','','BOSTON → CALCUTA','MAPA=-71,42.3,Boston>-25,-5>18,-37>75,-5>88.4,22.5,Calcuta'),
("Cuatro meses cruzando el calor, y al llegar, todavía quedaban unas cien toneladas.",'playa:dia','orbita,cara','barco -3.4 -12 .9; hielos 0 -2 1.2','mercader 2 .5 -30 sorpresa brazos; hombre -2 .5 30 risa brazos','100 TONELADAS'),
("Frederic Tudor murió rico. Y seguro que más de uno de los que se rieron, acabó pidiendo la bebida con hielo.",'playa:tarde','heroe,amplio','hielos 1.6 -2 .8','hombre -1.8 0 20 burla','CON HIELO'),
])
CONTADOR={'w54': {'de': [1, 1], 'a': [6, 133], 'texto': 'Día', 'u': ''}}
VUELTA='w52 w54 w56 w58 w60'
