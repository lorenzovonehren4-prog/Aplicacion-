ERA={'w31':'antigua','w32':'antigua','w33':'antigua','w34':'antigua','w35':'medieval','w36':'medieval','w37':'moderna','w38':'moderna','w39':'xix','w40':'xix'}
ALEGRE='w37 w38'
# Serie «¿A o B?»: cada historia ocupa dos fichas (impar = decisión, par = desenlace)
FA=['Arriano, Anábasis de Alejandro II.4 (Wikisource)','Plutarco, Vida de Alejandro 19 (LacusCurtius / Livius.org)','Wikipedia: Philip of Acarnania']
EP('w31-alejandro-copa-1','333 a. C.','LA COPA SOSPECHOSA','¿Medicina o veneno? Alejandro Magno decide: ¿A o B? 🍷',FA,[
("Este rey está enfermo, y tiene delante una copa que lo puede curar, o lo puede matar.",'interior:noche','amplio,cara','cama -2.6 -3.4; mesa .2 -1.8 .8; copa .1 -1.6 .7 @1.15','capitan -1 0 20 alarma piensa; sabio 1.3 .2 -30 normal señala','¿CURA O VENENO?'),
("Y no es cualquier rey. Es Alejandro Magno, en plena guerra contra Persia.",'campo:tarde','heroe,orbita','caballo -4 -5; carpa 4 -7; bandera 2.8 -3','capitan 0 0 0 normal señala','ALEJANDRO'),
("Se bañó en un río helado, y le dio una fiebre altísima.",'mar:dia','lado,grua','roca -4 -4; roca 4 -5 1.3','capitan 0 0 0 alarma brazos','AGUA HELADA'),
("Estaba tan mal, que casi todos los médicos lo daban por perdido.",'interior:noche','cara,lado','cama 0 -2.6 1.1; lampara 3 -3 .8','sabio -1.8 .2 30 alarma; noble 0 .4 0 duda piensa; sabio 1.8 .2 -30 duda','SIN ESPERANZA'),
("Sólo uno, Filipo, se atrevió a prepararle un remedio.",'interior:sala','cerca,cara','mesa 1.2 -1.4 .8; copa 1.2 -1.2 .7 @1.15','sabio -.8 .2 10 normal señala','FILIPO'),
("Pero justo entonces llegó una carta de uno de sus generales.",'desierto:tarde','lado,cara','caballo 1.6 -3; carta 0 -2.6 .8 @4.4','soldado 0 0 40 alarma corre','UNA CARTA'),
("Y decía que el rey persa le había pagado a Filipo para envenenarlo.",'interior:noche','cerca,cara','carta 0 -2 1.1 @4.4; oro -3 -2 .7','capitan -1.3 0 20 sorpresa; sabio 1.6 -.6 -20 normal','¿ENVENENARLO?','shake'),
("¿Tú qué harías? ¿A, tomarte la copa, o B, rechazarla? Comenta tu letra, y mira la parte dos.",'interior:noche','heroe,amplio','cama -3 -3.4; mesa 2.2 -1.6 .8; copa 2.2 -1.4 .7 @1.15','','¿QUÉ HARÍAS?','AB=Beber la copa|Rechazar la copa'),
])
EP('w32-alejandro-copa-2','333 a. C.','EL ÚLTIMO TRAGO','Lo que hizo Alejandro con la copa (Parte 2) 🍷',FA,[
("Alejandro Magno tiene una copa delante, y una carta que dice que está envenenada.",'interior:noche','amplio,cara','cama -3 -3.4; carta -1 -2.6 .7 @4.6; copa .1 -.6 .9 @.6','capitan -1.2 0 25 duda piensa; sabio 1.3 .2 -30 normal','¿VENENO?'),
("El que se la preparó es Filipo, su médico, y está ahí mismo, esperando.",'interior:noche','cerca,cara','mesa 1.6 -1.6 .8; copa 1.5 -1.4 .7 @1.15; carta -1.4 -1 .7 @4','capitan 0 0 0 alarma señala','FILIPO'),
("Entonces, según los autores antiguos, le dio la carta para que la leyera.",'interior:sala','lado,cara','carta 0 -.6 .8 @2.8','capitan -1.4 0 50 normal señala; sabio 1.4 0 -50 sorpresa','«LÉELA»'),
("Y mientras Filipo la leía, Alejandro se tomó la copa entera.",'interior:noche','cara,orbita','carta 1.6 -.8 .7 @4; copa .3 .4 .6 @1.4','capitan -1 .2 10 alivio piensa; sabio 1.4 0 -20 alarma','SE LA BEBIÓ','shake'),
("Al principio empeoró. Perdió la voz, y casi se desmayó.",'interior:noche','baja,cerca','cama 0 -2.6 1.1; lampara 3 -3 .8','sabio -1.6 .4 40 alarma brazos; soldado 1.8 .2 -40 alarma','EMPEORA'),
("Todos pensaron que era veneno. Pero pocos días después se levantó, y salió a saludar a sus soldados.",'campo:dia','cara,grua','carpa -3 -6; carpa 4 -8; bandera 2.8 -3','capitan 0 -.4 0 alivio saluda; soldado -2 .8 150 alivio brazos; soldado 2 .8 210 alivio brazos','¡CURADO!'),
("La carta estaba equivocada. Y ese mismo año, Alejandro derrotó al rey persa.",'campo:tarde','heroe,lado','caballo -3 -4 1.1; polvo 3.6 -9 .8; bandera 2.8 -3','capitan 0 0 0 alivio señala','VICTORIA EN ISSOS'),
("¿Tú confiarías tanto en un amigo?",'interior:sala','heroe,amplio','carta -2.6 -1.4 .9 @3; interrogacion 2.6 -1','','¿CONFIARÍAS?'),
])
FT=['Procopio, Guerras I.24, trad. Dewing (LacusCurtius)','Encyclopaedia Romana, Univ. of Chicago: The Nika Riot','World History Encyclopedia: Empress Theodora','The Met: Hagia Sophia, 532-37']
EP('w33-teodora-1','532','EL IMPERIO EN LLAMAS','El emperador que iba a huir en barco: ¿A o B? 👑',FT,[
("Este emperador tiene los barcos listos para escapar de su propia ciudad.",'playa:noche','amplio,cara','barco 0 -14 1.3; cofre -2.8 -1.6 .8','rey 0 0 0 alarma','LISTO PARA HUIR'),
("Y todo empezó por unas carreras de caballos, en Constantinopla.",'ciudad:dia','lado,grua','caballo -1 -3 1 >2.5,0,0; caballo -2 -5 1 >3,0,0','hombre -1.9 1 150 alivio brazos; mujer 1.9 1 210 alivio brazos','CONSTANTINOPLA'),
("Había dos hinchadas que se odiaban, pero ese día se unieron contra él.",'ciudad:tarde','cara,dron','bandera_azul -2.2 -3; bandera_verde 2 -3','hombre -1.4 .2 30 alarma brazos; campesino 1.4 .2 -30 alarma brazos','UNIDAS CONTRA ÉL'),
("Durante días quemaron buena parte del centro.",'ciudad:noche','baja,dron','fuego -2 -5 1.8; fuego 2 -8 2; humo 0 -11 1.2','mujer 0 .4 60 alarma corre','LA CIUDAD ARDE','shake'),
("Y en el hipódromo, la gente coronó a otro emperador.",'ciudad:tarde','cara,orbita','corona 0 -1 .7 @4.6; templo 0 -30','noble 0 -1 0 sorpresa; hombre -1.9 .8 150 alivio brazos; obrero 1.9 .8 210 alivio brazos','OTRO EMPERADOR'),
("Los consejeros de Justiniano le decían que escapara por mar.",'interior:noche','lado,cara','mapa 0 -4 1 @4.4; cofre 3 -2 .7','noble -1.8 .4 35 alarma señala; rey 0 -.6 0 duda piensa; noble 1.8 .4 -35 alarma','ESCAPAR POR MAR'),
("Pero entonces habló su esposa, Teodora, que antes había sido actriz.",'interior:noche','cara,cerca','silla -2.8 -2.4 1.1','reina 0 .2 0 normal señala','TEODORA'),
("¿Tú qué harías? ¿A, escapar en barco, o B, quedarte y luchar? Comenta tu letra, y mira la parte dos.",'interior:noche','heroe,amplio','corona -3 -2 .6 @3; cofre 3 -2 .8','','¿QUÉ HARÍAS?','AB=Huir en barco|Quedarse y luchar'),
])
EP('w34-teodora-2','532','LA VOZ DE TEODORA','La emperatriz que no quiso huir (Parte 2) 👑',FT,[
("El emperador quería escapar, y su esposa lo dejó sin palabras delante de todos.",'interior:noche','amplio,cara','silla -3 -3 1.1','reina -1.2 .2 25 normal señala; rey 1.4 0 -30 sorpresa','TEODORA'),
("Afuera, el pueblo se había rebelado, y ya había coronado a otro.",'ciudad:noche','cara,orbita','fuego -3 -6 1.4; fuego 3 -8 1.6; bandera_azul -2.4 -3','hombre -1.5 .4 30 alarma brazos; obrero 1.5 .4 -30 alarma brazos','LA REVUELTA'),
("Según el historiador Procopio, Teodora le dijo: ahí están los barcos, pero yo me quedo.",'playa:noche','lado,cara','barco 0 -14 1.2; barco -8 -20','reina 0 0 0 normal brazos','«YO ME QUEDO»'),
("Porque para ella, alguien que ha reinado no puede vivir escondido.",'interior:sala','cerca,heroe','corona 0 -1.6 .8 @4.6','reina -1 0 20 normal; rey 1.2 0 -20 duda','NADA DE HUIR'),
("Así que Justiniano se quedó, y mandó a sus generales al hipódromo.",'ciudad:tarde','baja,lado','bandera -2.2 -3','capitan 0 .4 0 normal señala; soldado -1.8 -.6 20 normal camina; soldado 1.8 -.6 -20 normal camina','LOS GENERALES'),
("Aplastaron la revuelta, y fue terrible. Procopio habla de treinta mil muertos.",'ciudad:noche','lejos,dron','humo 0 -9 1.4; fuego 2 -8 1','rey 0 0 180 duda','30 000 MUERTOS','shake'),
("Y donde todo se había quemado, levantó Santa Sofía, que hoy sigue en pie.",'ciudad:dia','subir,grua','templo 0 -30 1.4','obrero -1.6 .2 150 alivio señala; rey 1.4 .2 200 alivio','SANTA SOFÍA'),
("¿Tú qué crees: Teodora salvó el imperio, o fue demasiado lejos?",'interior:sala','heroe,amplio','corona -2.6 -1.4 .7 @2.6; interrogacion 2.6 -1','','¿TÚ QUÉ OPINAS?'),
])
FM=['World History Encyclopedia: Sir William Marshal','Medievalists.net: How young William Marshal was saved from being catapulted','Wikipedia: William Marshal, 1st Earl of Pembroke','The National Archives (UK): The Battle of Lincoln']
EP('w35-marshal-1','1152','EL NIÑO REHÉN','El rey, la catapulta y el niño rehén: ¿A o B? 🏰',FM,[
("Este rey amenaza con lanzar a un niño con una catapulta.",'campo:tarde','amplio,cara','castillo 0 -20 1.2; catapulta 0 -3.4 1','rey -1.3 0 30 alarma señala; nino 1.2 .2 0 sorpresa','¿A UN NIÑO?'),
("Quiere que el papá del niño le entregue su castillo, y lo tiene rodeado.",'campo:dia','grua,lado','castillo 0 -14 1.3; carpa -5 -6; carpa 5 -6','rey 0 0 180 normal señala; soldado -1.9 .6 170 normal; soldado 1.9 .6 190 normal','EL ASEDIO'),
("El papá, Juan Marshal, le había pedido una tregua.",'interior:sala','cara,lado','bandera_blanca -3 -3; mesa 2.6 -2.4 .8','noble 0 0 0 duda saluda','UNA TREGUA'),
("Y como garantía, le entregó a su hijo Guillermo, que tenía unos cinco años.",'campo:tarde','cara,orbita','castillo 0 -16 1.2','noble -1.7 0 40 duda señala; nino 0 .3 0 duda; rey 1.7 0 -40 normal','SU HIJO'),
("Pero era una trampa, porque usó la tregua para meter comida y soldados.",'campo:noche','lado,baja','castillo 0 -10 1.2; barril -3 -2; vaca 3.4 -3 .9 >-2,0,-2','soldado -1 0 150 normal camina; campesino 1.2 .4 200 alivio camina','LA TRAMPA'),
("El rey se puso furioso, y le dijo que se rindiera, o el niño iba a morir.",'campo:tormenta','cara,baja','carpa -4 -6; catapulta 3.4 -4 .9','rey 0 0 0 alarma brazos','ULTIMÁTUM','shake'),
("Así que ahora todo depende del papá.",'interior:noche','cerca,cara','lampara 2.8 -3 .8','noble 0 0 0 alarma piensa','EL PADRE'),
("¿Tú qué harías? ¿A, entregar el castillo, o B, resistir? Comenta tu letra, y mira la parte dos.",'campo:tarde','heroe,amplio','castillo 0 -18 1.2; bandera -4 -4','','¿QUÉ HARÍAS?','AB=Rendir el castillo|Resistir'),
])
EP('w36-marshal-2','1152','EL REY Y EL NIÑO','El rey no pudo con aquel niño (Parte 2) 🏰',FM,[
("Este papá tenía que elegir: entregar su castillo, o arriesgar la vida de su hijo.",'campo:tarde','amplio,cara','castillo 0 -18 1.2','noble -1.4 0 25 alarma piensa; nino 1.2 .2 -10 duda','¿CASTILLO O HIJO?'),
("Y eligió el castillo.",'interior:noche','cara,cerca','bandera -3 -3','noble 0 0 0 normal brazos','NO SE RINDE','shake'),
("Según la crónica de la familia, dijo que tenía el martillo y el yunque para hacer hijos mejores.",'interior:noche','cerca,lado','fuego 2.8 -2 .8; mesa -2.6 -2 .8','noble 0 0 0 normal señala','«MEJORES»'),
("Entonces el rey mandó preparar la catapulta.",'campo:tormenta','baja,cara','catapulta 0 -2.6 1.1; castillo 0 -20 1.1','rey -2 .4 40 alarma señala; soldado 2.2 .2 -30 alarma','LA CATAPULTA'),
("Pero cuando tuvo al niño delante, no fue capaz.",'campo:tarde','cara,orbita','carpa -4 -6','rey -1.2 0 40 duda; nino 1.1 .2 -40 alivio saluda','NO PUDO'),
("Se cuenta que hasta acabó jugando con él en su tienda.",'campo:tarde','cerca,cara','carpa 0 -5 1.6; perro -2.8 -1 .8','rey -1 0 40 alivio brazos; nino 1 .2 -40 alivio brazos','A JUGAR'),
("Y ese niño, Guillermo Marshal, llegó a gobernar Inglaterra como regente, y con unos setenta años todavía ganó una batalla.",'campo:dia','heroe,lado','caballo 3 -3 1.1; castillo 0 -18 1.1; bandera -3 -3','sabio 0 0 0 alivio señala; soldado -1.9 -.6 20 normal','REGENTE'),
("¿Tú qué crees: su papá fue cruel, o sabía que el rey no se iba a atrever?",'campo:tarde','heroe,amplio','castillo 0 -18 1.2; interrogacion 2.8 -1','','¿CRUEL O LISTO?'),
])
FL=['Encyclopedia.com (Dict. of Scientific Biography): Le Gentil','IOP Spark: Le Gentil’s journey','Wikipedia: Guillaume Le Gentil','The Conversation: Transit of Venus, a tale of two expeditions']
EP('w37-le-gentil-1','1761','LA CITA CON VENUS','Cruzó el mundo por Venus y llegó tarde: ¿A o B? 🔭',FL,[
("Este astrónomo cruzó medio mundo para ver a Venus, y llegó tarde.",'playa:dia','amplio,cara','telescopio -2 -1.4; sol 0 -26 1 @5','cientifico 0 0 0 alarma','¡TARDE!'),
("Se subió a un barco en Francia más de un año antes, para no perdérselo.",'mar:dia','grua,lado','barco 0 -5 1.4 >4,0,0','','1760'),
("Quería ver cómo Venus pasaba por delante del Sol, que es algo rarísimo.",'espacio:noche','lejos,heroe','sol 0 -14 1.5 @-6; luna -5 -6 .3 @4 >10,0,0','','VENUS Y EL SOL'),
("Pero había guerra, y los ingleses tomaron la ciudad de la India a la que iba.",'playa:tarde','baja,cara','castillo 0 -15; canon -3 -2 .8; explosion 4 -11 .6','soldado_azul -1.3 0 30 alarma señala; soldado_azul 1.4 -.2 -20 normal','PONDICHERRY','shake'),
("Así que el gran día lo agarró en medio del mar.",'mar:tarde','dron,amplio','barco 0 -6 1.3; sol 0 -30 1 @5','','EN ALTA MAR'),
("Y como el barco se movía tanto, no pudo medir nada bien.",'mar:tarde','baja,lado','barco 0 -4 1.5','' ,'IMPOSIBLE','shake'),
("La siguiente oportunidad era en ocho años. Y después de esa, había que esperar más de un siglo.",'interior:noche','cerca,cara','libro -2.4 -1.6 .8 @1; mesa 2.4 -2 .8','cientifico 0 0 0 duda piensa','OCHO AÑOS'),
("¿Tú qué harías? ¿A, volver a casa, o B, esperar ocho años? Comenta tu letra, y mira la parte dos.",'playa:tarde','heroe,amplio','barco 0 -18 1.1; telescopio -3 -2','','¿QUÉ HARÍAS?','AB=Volver a casa|Esperar ocho años'),
])
EP('w38-le-gentil-2','1769','OCHO AÑOS ESPERANDO','Esperó ocho años a Venus… y llegó una nube (Parte 2) ☁️',FL,[
("Este astrónomo esperó ocho años para ver a Venus, y le salió todavía peor.",'playa:tarde','amplio,cara','nube 0 -5 1; telescopio -2.2 -1.4','cientifico 0 0 0 alarma','8 AÑOS'),
("En ese tiempo recorrió islas, dibujó mapas y estudió los vientos.",'selva:dia','lado,cara','mapa 2.4 -1.6 .8 @2.4','cientifico 0 0 20 alivio escribe','SE QUEDÓ'),
("Y hasta construyó un observatorio en la India, sólo para ese día.",'playa:noche','subir,cara','torre 0 -8 .8; telescopio 2 -1','cientifico -.6 0 20 alivio señala','SU OBSERVATORIO'),
("Por fin llegó la mañana que estaba esperando.",'playa:dia','heroe,cerca','telescopio 1.4 -.4; sol 0 -28 1 @5','cientifico -.6 0 20 alivio brazos','EL GRAN DÍA'),
("Y una nube tapó el Sol, justo mientras pasaba Venus.",'playa:tormenta','cara,baja','nube 0 -5 1.1; telescopio 1.8 -.6','cientifico 0 0 0 sorpresa','¡UNA NUBE!','shake'),
("Después tardó más de dos años en volver a Francia.",'mar:tormenta','dron,lado','barco 0 -6 1.3 >3,0,0','','EL REGRESO'),
("Y cuando llegó, lo daban por muerto. Su familia se estaba repartiendo la herencia, y otro tenía su puesto.",'interior:sala','cara,lado','cofre 0 -2 .9; oro 0 -.8 .4','noble -1.9 .2 30 alivio; cientifico 0 .6 0 sorpresa brazos; mujer 1.9 .2 -30 sorpresa','«¡ESTÁ VIVO!»'),
("Al final recuperó el puesto, y se casó. ¿Tú habrías esperado esos ocho años?",'interior:sala','heroe,amplio','telescopio -2.6 -1.4; interrogacion 2.6 -1','','¿HABRÍAS ESPERADO?'),
])
FN=['Fridtjof Nansen, Farthest North, vol. II (Project Gutenberg)','Fram Museum: The First Fram Expedition 1893-1896','Wikipedia: Nansen’s Fram expedition','Wilson Center: A Journey to the North Pole, Then and Now']
EP('w39-nansen-1','1896','KAYAKS A LA DERIVA','Se les escapan los kayaks en el Ártico: ¿A o B? 🧊',FN,[
("Estos dos hombres ven cómo se alejan sus kayaks en el Ártico, con todo lo que tienen.",'hielo:tarde','amplio,cara','kayak 0 -7 1 >2,0,-6','explorador -1.2 0 170 alarma brazos; explorador 1.2 .2 190 alarma señala','¡SE VAN!'),
("Están solos, y nadie en el mundo sabe dónde están.",'hielo:dia','cara,orbita','iceberg -6 -14','explorador -1.1 0 15 normal; marinero 1.1 0 -15 normal saluda','NANSEN Y JOHANSEN'),
("Habían intentado llegar al Polo Norte, y no lo consiguieron.",'antartida:dia','lado,lejos','perro -2.6 -2 .8 >3,0,0; perro -4.4 -2.4 .8 >3,0,0; bandera 3 -4','explorador 0 0 90 duda camina','CASI EL POLO'),
("Así que pasaron todo el invierno en una cabaña diminuta.",'nieve:noche','cerca,cara','casa 0 -6 .8; fuego 2.4 -1.6 .5','explorador -1.2 0 40 duda; marinero 1 0 -30 duda','EL INVIERNO'),
("Y ahora iban hacia el sur, con los dos kayaks atados.",'mar:dia','grua,lado','kayak 0 -4 1 >2,0,0; iceberg -7 -14; iceberg 7 -18','','HACIA EL SUR'),
("Pero se bajaron un momento a mirar el terreno, y la cuerda se soltó.",'hielo:dia','baja,lado','kayak 1 -6 1 >1.5,0,-5','explorador -1 0 30 normal señala; marinero 1 0 -10 normal','LA CUERDA','shake'),
("La comida, las armas y la ropa se están yendo hacia el mar abierto.",'mar:tormenta','dron,lejos','kayak 0 -5 1 >1,0,-6; iceberg -6 -12','','TODO SE VA'),
("¿Tú qué harías? ¿A, nadar, o B, quedarte en el hielo? Comenta tu letra, y mira la parte dos.",'hielo:tarde','heroe,amplio','kayak 0 -12 1; iceberg -7 -16','','¿QUÉ HARÍAS?','AB=Nadar tras ellos|Quedarse en el hielo'),
])
EP('w40-nansen-2','1896','EL SALTO AL HIELO','Nansen, el agua helada y una gran casualidad (Parte 2) 🧊',FN,[
("Sus kayaks se van en el Ártico, y si no los alcanza, los dos se mueren.",'hielo:tarde','amplio,cara','kayak 0 -8 1 >1,0,-5','explorador 0 0 170 alarma señala','¿NADAR O NO?'),
("Entonces Nansen le dio su reloj a su compañero, se quitó algo de ropa, y saltó al agua helada.",'hielo:dia','cara,baja','kayak 1 -11 1','explorador -1.2 0 170 alarma corre; marinero 1.3 .2 200 alarma brazos','¡SALTÓ!','shake'),
("Con cada brazada, el frío lo dejaba con menos fuerza.",'mar:tormenta','cerca,lado','kayak 2 -8 1; iceberg -5 -12','explorador 0 0 0 alarma tumbado','SIN FUERZAS'),
("Pero llegó a los kayaks, y logró subirse, agotado.",'mar:dia','grua,cara','kayak 0 -3 1.05; iceberg 6 -14','','LO LOGRÓ'),
("Y esa noche cenaron dos aves que él mismo cazó en el camino de vuelta.",'hielo:noche','cerca,cara','carpa -3 -4 .9; fuego 0 -.6 .5; pato 2.2 -1 .7','explorador -1.4 0 40 alivio; marinero 1.2 .2 -40 alivio','LA CENA'),
("Días después, se encontró por pura casualidad con otro explorador, un inglés.",'antartida:dia','cara,orbita','perro 3 -1.6 .8; casa 0 -9 .8','explorador -1.2 0 50 sorpresa saluda; hombre 1.2 0 -50 sorpresa saluda','¡JACKSON!'),
("Y su barco, que llevaba casi tres años atrapado en el hielo, quedó libre el mismo día que él llegó a Noruega.",'hielo:tarde','heroe,lejos','barco 0 -11 1.4 >2,0,2; iceberg -8 -18; iceberg 8 -20','','EL MISMO DÍA'),
("¿Tú habrías saltado?",'hielo:tarde','heroe,amplio','kayak 0 -12 1; interrogacion 2.6 -1','','¿SALTARÍAS?'),
])
