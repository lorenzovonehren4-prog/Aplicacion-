ERA={'w31':'antigua','w32':'antigua','w33':'antigua','w34':'antigua','w35':'medieval','w36':'medieval','w37':'moderna','w38':'moderna','w39':'xix','w40':'xix'}
ALEGRE='w37 w38'
# Serie «¿A o B?»: cada historia ocupa dos fichas (impar = decisión, par = desenlace)
FA=['Arriano, Anábasis de Alejandro II.4 (Wikisource)','Plutarco, Vida de Alejandro 19 (LacusCurtius / Livius.org)','Wikipedia: Philip of Acarnania']
EP('w31-alejandro-copa-1','333 a. C.','LA COPA SOSPECHOSA','¿Medicina o veneno? Alejandro Magno decide: ¿A o B? 🍷',FA,[
("Un rey enfermo tiene ante él una copa: puede curarlo, o matarlo.",'interior:noche','amplio,cara','cama -2.6 -3.4; mesa .2 -1.8 .8; cubo .1 -1.6 .5 @1.15','capitan -1 0 20 alarma piensa; sabio 1.3 .2 -30 normal señala','¿CURA O VENENO?'),
("Es Alejandro Magno, hace más de dos mil trescientos años.",'campo:tarde','heroe,orbita','caballo -4 -5; tienda 4 -7; bandera 2.8 -3','capitan 0 0 0 normal señala','ALEJANDRO'),
("Tras bañarse en un río helado, cayó con una fiebre altísima.",'mar:dia','lado,grua','roca -4 -4; roca 4 -5 1.3','capitan 0 0 0 alarma brazos','AGUA HELADA'),
("Casi todos los médicos lo daban por perdido.",'interior:noche','cara,lado','cama 0 -2.6 1.1; lampara 3 -3 .8','sabio -1.8 .2 30 alarma; noble 0 .4 0 duda piensa; sabio 1.8 .2 -30 duda','SIN ESPERANZA'),
("Solo Filipo, su médico, ofreció un remedio.",'interior:sala','cerca,cara','mesa 1.2 -1.4 .8; cubo 1.2 -1.2 .5 @1.15','sabio -.8 .2 10 normal señala','FILIPO'),
("Entonces llegó una carta de su general Parmenión.",'desierto:tarde','lado,cara','caballo 1.6 -3; carta 0 -2.6 .8 @4.4','soldado 0 0 40 alarma corre','UNA CARTA'),
("Decía que el rey persa había sobornado a Filipo para envenenarlo.",'interior:noche','cerca,cara','carta 0 -2 1.1 @4.4; oro -3 -2 .7','capitan -1.3 0 20 sorpresa; sabio 1.6 -.6 -20 normal','¿ENVENENARLO?','shake'),
("¿Qué harías tú? ¿A, beber la copa, o B, rechazarla? Comenta tu letra y mira la parte dos.",'interior:noche','heroe,amplio','cama -3 -3.4; mesa 2.2 -1.6 .8; cubo 2.2 -1.4 .5 @1.15','','¿QUÉ HARÍAS?','AB=Beber la copa|Rechazar la copa'),
])
EP('w32-alejandro-copa-2','333 a. C.','EL ÚLTIMO TRAGO','Lo que hizo Alejandro con la copa (Parte 2) 🍷',FA,[
("Alejandro Magno, muy enfermo, duda: ¿su médico quiere curarlo, o envenenarlo?",'interior:noche','amplio,cara','cama -2.4 -3; carta 0 -2.4 .8 @4.6','capitan -1.2 0 25 duda piensa; sabio 1.3 .2 -30 normal','¿AMIGO O TRAIDOR?'),
("Tiene la copa delante, y en la mano, la carta que acusa a Filipo.",'interior:noche','cerca,cara','mesa 1.6 -1.6 .8; cubo 1.5 -1.4 .5 @1.15; carta -1.4 -1 .7 @4','capitan 0 0 0 alarma señala','LA ACUSACIÓN'),
("Según los autores antiguos, le entregó la carta al médico.",'interior:sala','lado,cara','carta 0 -.6 .8 @2.8','capitan -1.4 0 50 normal señala; sabio 1.4 0 -50 sorpresa','«LÉELA»'),
("Y mientras Filipo la leía, Alejandro bebió hasta el fondo.",'interior:noche','cara,orbita','carta 1.6 -.8 .7 @4; cubo -.2 .5 .4 @1.5','capitan -1 .2 10 alivio piensa; sabio 1.4 0 -20 alarma','SE LA BEBIÓ','shake'),
("Al principio empeoró: perdió la voz, y casi el sentido.",'interior:noche','baja,cerca','cama 0 -2.6 1.1; lampara 3 -3 .8','sabio -1.6 .4 40 alarma brazos; soldado 1.8 .2 -40 alarma','EMPEORA'),
("Parecía veneno. Pero pocos días después se levantó, y saludó a sus soldados.",'campo:dia','cara,grua','tienda -3 -6; tienda 4 -8; bandera 2.8 -3','capitan 0 -.4 0 alivio saluda; soldado -2 .8 150 alivio brazos; soldado 2 .8 210 alivio brazos','¡CURADO!'),
("La carta se equivocaba. Ese mismo año derrotó al rey persa en Issos.",'campo:tarde','heroe,lado','caballo -3 -4 1.1; polvo 3.6 -9 .8; bandera 2.8 -3','capitan 0 0 0 alivio señala','VICTORIA EN ISSOS'),
("¿Tú confiarías tanto en un amigo?",'interior:sala','heroe,amplio','carta -2.6 -1.4 .9 @3; interrogacion 2.6 -1','','¿CONFIARÍAS?'),
])
FT=['Procopio, Guerras I.24, trad. Dewing (LacusCurtius)','Encyclopaedia Romana, Univ. of Chicago: The Nika Riot','World History Encyclopedia: Empress Theodora','The Met: Hagia Sophia, 532-37']
EP('w33-teodora-1','532','EL IMPERIO EN LLAMAS','El emperador que iba a huir en barco: ¿A o B? 👑',FT,[
("Un emperador tiene los barcos listos para huir de su propia capital.",'playa:noche','amplio,cara','barco 0 -14 1.3; cofre -2.8 -1.6 .8','rey 0 0 0 alarma','LISTO PARA HUIR'),
("Constantinopla, año quinientos treinta y dos. Todo empezó en las carreras de carros.",'ciudad:dia','lado,grua','caballo -1 -3 1 >2.5,0,0; caballo -2 -5 1 >3,0,0','hombre -1.9 1 150 alivio brazos; mujer 1.9 1 210 alivio brazos','CONSTANTINOPLA'),
("Las dos aficiones rivales se unieron contra Justiniano.",'ciudad:tarde','cara,dron','bandera_azul -2.2 -3; bandera_verde 2 -3','hombre -1.4 .2 30 alarma brazos; campesino 1.4 .2 -30 alarma brazos','UNIDAS CONTRA ÉL'),
("Durante días ardió buena parte del centro.",'ciudad:noche','baja,dron','fuego -2 -5 1.8; fuego 2 -8 2; humo 0 -11 1.2','mujer 0 .4 60 alarma corre','LA CIUDAD ARDE','shake'),
("En el hipódromo, la multitud coronó a otro emperador.",'ciudad:tarde','cara,orbita','corona 0 -1 .7 @4.6; templo 0 -30','noble 0 -1 0 sorpresa; hombre -1.9 .8 150 alivio brazos; obrero 1.9 .8 210 alivio brazos','OTRO EMPERADOR'),
("Los consejeros de Justiniano hablaban de escapar por mar.",'interior:noche','lado,cara','mapa 0 -4 1 @4.4; cofre 3 -2 .7','noble -1.8 .4 35 alarma señala; rey 0 -.6 0 duda piensa; noble 1.8 .4 -35 alarma','ESCAPAR POR MAR'),
("Entonces tomó la palabra su esposa, Teodora, antigua actriz.",'interior:noche','cara,cerca','silla -2.8 -2.4 1.1','reina 0 .2 0 normal señala','TEODORA'),
("¿Qué harías tú? ¿A, huir en barco, o B, quedarte y luchar? Comenta tu letra y mira la parte dos.",'interior:noche','heroe,amplio','corona -3 -2 .6 @3; cofre 3 -2 .8','','¿QUÉ HARÍAS?','AB=Huir en barco|Quedarse y luchar'),
])
EP('w34-teodora-2','532','LA VOZ DE TEODORA','La emperatriz que no quiso huir (Parte 2) 👑',FT,[
("Justiniano duda: ¿huir de Constantinopla en barco, o quedarse mientras su pueblo se rebela?",'interior:noche','amplio,cara','mapa 0 -4 1 @4.6; cofre -3 -2 .8','rey 0 0 0 duda piensa','¿HUIR O QUEDARSE?'),
("Su esposa Teodora habló delante de todos.",'interior:noche','cara,orbita','silla -3 -3 1.1','reina 0 .2 0 normal señala; rey 1.9 -.8 -40 sorpresa','HABLA TEODORA'),
("Según el historiador Procopio, dijo que ahí estaban los barcos, pero que ella se quedaba.",'playa:noche','lado,cara','barco 0 -14 1.2; barco -8 -20','reina 0 0 0 normal brazos','«YO ME QUEDO»'),
("Para ella, quien ha reinado no puede vivir como fugitivo.",'interior:sala','cerca,heroe','corona 0 -1.6 .8 @4.6','reina -1 0 20 normal; rey 1.2 0 -20 duda','NADA DE HUIR'),
("Justiniano se quedó, y envió a sus generales al hipódromo.",'ciudad:tarde','baja,lado','bandera -2.2 -3','capitan 0 .4 0 normal señala; soldado -1.8 -.6 20 normal camina; soldado 1.8 -.6 -20 normal camina','LOS GENERALES'),
("La revuelta fue aplastada. Procopio habla de treinta mil muertos.",'ciudad:noche','lejos,dron','humo 0 -9 1.4; fuego 2 -8 1','rey 0 0 180 duda','30 000 MUERTOS','shake'),
("Sobre las cenizas levantó Santa Sofía, que todavía sigue en pie.",'ciudad:dia','subir,grua','templo 0 -30 1.4','obrero -1.6 .2 150 alivio señala; rey 1.4 .2 200 alivio','SANTA SOFÍA'),
("¿Teodora salvó el imperio, o fue demasiado lejos?",'interior:sala','heroe,amplio','corona -2.6 -1.4 .7 @2.6; interrogacion 2.6 -1','','¿TÚ QUÉ OPINAS?'),
])
FM=['World History Encyclopedia: Sir William Marshal','Medievalists.net: How young William Marshal was saved from being catapulted','Wikipedia: William Marshal, 1st Earl of Pembroke','The National Archives (UK): The Battle of Lincoln']
EP('w35-marshal-1','1152','EL NIÑO REHÉN','El rey, la catapulta y el niño rehén: ¿A o B? 🏰',FM,[
("Un rey amenaza con lanzar a un niño con una catapulta.",'campo:tarde','amplio,cara','castillo 0 -18 1.2; bandera -3.4 -4','rey -1.3 0 30 alarma señala; nino 1.2 .2 0 sorpresa','¿A UN NIÑO?'),
("Inglaterra, año mil ciento cincuenta y dos: el rey Esteban asedia un castillo.",'campo:dia','grua,lado','castillo 0 -14 1.3; tienda -5 -6; tienda 5 -6','rey 0 0 180 normal señala; soldado -1.9 .6 170 normal; soldado 1.9 .6 190 normal','EL ASEDIO'),
("Su dueño, Juan Marshal, pide una tregua.",'interior:sala','cara,lado','bandera_blanca -3 -3; mesa 2.6 -2.4 .8','noble 0 0 0 duda saluda','UNA TREGUA'),
("Como garantía entrega a su hijo Guillermo, de unos cinco años.",'campo:tarde','cara,orbita','castillo 0 -16 1.2','noble -1.7 0 40 duda señala; nino 0 .3 0 duda; rey 1.7 0 -40 normal','SU HIJO'),
("Pero usa la tregua para meter comida y soldados.",'campo:noche','lado,baja','castillo 0 -10 1.2; barril -3 -2; vaca 3.4 -3 .9 >-2,0,-2','soldado -1 0 150 normal camina; campesino 1.2 .4 200 alivio camina','LA TRAMPA'),
("El rey, furioso, exige la rendición, o el niño morirá.",'campo:tormenta','cara,baja','tienda -4 -6; bandera 3 -3','rey 0 0 0 alarma brazos','ULTIMÁTUM','shake'),
("Todo depende de su padre.",'interior:noche','cerca,cara','lampara 2.8 -3 .8','noble 0 0 0 alarma piensa','EL PADRE'),
("¿Qué harías tú? ¿A, rendir el castillo, o B, resistir? Comenta tu letra y mira la parte dos.",'campo:tarde','heroe,amplio','castillo 0 -18 1.2; bandera -4 -4','','¿QUÉ HARÍAS?','AB=Rendir el castillo|Resistir'),
])
EP('w36-marshal-2','1152','EL REY Y EL NIÑO','El rey no pudo con aquel niño (Parte 2) 🏰',FM,[
("Un padre debe elegir: entregar su castillo al rey, o arriesgar a su hijo rehén.",'campo:tarde','amplio,cara','castillo 0 -18 1.2','noble -1.4 0 25 alarma piensa; nino 1.2 .2 -10 duda','¿CASTILLO O HIJO?'),
("Juan Marshal no se rindió.",'interior:noche','cara,cerca','bandera -3 -3','noble 0 0 0 normal brazos','NO SE RINDE','shake'),
("Según la crónica familiar, dijo que tenía martillo y yunque para forjar hijos mejores.",'interior:noche','cerca,lado','fuego 2.8 -2 .8; mesa -2.6 -2 .8','noble 0 0 0 normal señala','«MEJORES»'),
("El rey Esteban ordenó preparar la catapulta.",'campo:tormenta','baja,cara','roca -3 -2 .8; roca 3.2 -2.4 1; castillo 0 -20 1.1','rey 0 0 0 alarma señala; soldado -1.9 -.8 30 alarma corre','LA CATAPULTA'),
("Pero, con el niño delante, no fue capaz.",'campo:tarde','cara,orbita','tienda -4 -6','rey -1.2 0 40 duda; nino 1.1 .2 -40 alivio saluda','NO PUDO'),
("Se cuenta que acabó jugando con él en su tienda.",'campo:tarde','cerca,cara','tienda 0 -5 1.6; perro -2.8 -1 .8','rey -1 0 40 alivio brazos; nino 1 .2 -40 alivio brazos','A JUGAR'),
("Aquel niño creció, gobernó Inglaterra como regente y, con unos setenta años, ganó la batalla de Lincoln.",'campo:dia','heroe,lado','caballo 3 -3 1.1; castillo 0 -18 1.1; bandera -3 -3','sabio 0 0 0 alivio señala; soldado -1.9 -.6 20 normal','REGENTE'),
("¿Su padre fue cruel, o sabía que el rey no se atrevería?",'campo:tarde','heroe,amplio','castillo 0 -18 1.2; interrogacion 2.8 -1','','¿CRUEL O LISTO?'),
])
FL=['Encyclopedia.com (Dict. of Scientific Biography): Le Gentil','IOP Spark: Le Gentil’s journey','Wikipedia: Guillaume Le Gentil','The Conversation: Transit of Venus, a tale of two expeditions']
EP('w37-le-gentil-1','1761','LA CITA CON VENUS','Cruzó el mundo por Venus y llegó tarde: ¿A o B? 🔭',FL,[
("Un astrónomo cruzó medio mundo para ver a Venus, y llegó tarde.",'playa:dia','amplio,cara','telescopio -2 -1.4; sol 0 -26 1 @5','cientifico 0 0 0 alarma','¡TARDE!'),
("Guillaume Le Gentil salió de Francia en mil setecientos sesenta.",'mar:dia','grua,lado','barco 0 -5 1.4 >4,0,0','','1760'),
("Quería ver a Venus pasar ante el Sol.",'espacio:noche','lejos,heroe','sol 0 -14 1.5 @-6; luna -5 -6 .3 @4 >10,0,0','','VENUS Y EL SOL'),
("Pero había guerra, y los ingleses tomaron su destino en la India.",'playa:tarde','baja,cara','castillo 0 -15; canon -3 -2 .8; explosion 4 -11 .6','soldado_azul -1.3 0 30 alarma señala; soldado_azul 1.4 -.2 -20 normal','PONDICHERRY','shake'),
("El gran día lo sorprendió en alta mar.",'mar:tarde','dron,amplio','barco 0 -6 1.3; sol 0 -30 1 @5','','EN ALTA MAR'),
("Con el barco moviéndose, no pudo medir bien.",'mar:tarde','baja,lado','barco 0 -4 1.5','' ,'IMPOSIBLE','shake'),
("El siguiente paso sería ocho años después. Luego, más de un siglo.",'interior:noche','cerca,cara','libro -2.4 -1.6 .8 @1; mesa 2.4 -2 .8','cientifico 0 0 0 duda piensa','OCHO AÑOS'),
("¿Qué harías tú? ¿A, volver a casa, o B, esperar ocho años? Comenta tu letra y mira la parte dos.",'playa:tarde','heroe,amplio','barco 0 -18 1.1; telescopio -3 -2','','¿QUÉ HARÍAS?','AB=Volver a casa|Esperar ocho años'),
])
EP('w38-le-gentil-2','1769','OCHO AÑOS ESPERANDO','Esperó ocho años a Venus… y llegó una nube (Parte 2) ☁️',FL,[
("Le Gentil perdió su cita con Venus. ¿Volver a casa, o esperar ocho años?",'playa:tarde','amplio,cara','barco 0 -18 1.1; telescopio -2.2 -1.4','cientifico 0 0 0 duda piensa','¿ESPERAR?'),
("Se quedó. Recorrió islas, dibujó mapas y estudió los vientos.",'selva:dia','lado,cara','mapa 2.4 -1.6 .8 @2.4','cientifico 0 0 20 alivio escribe','SE QUEDÓ'),
("Después levantó un observatorio en Pondicherry, en la India.",'playa:noche','subir,cara','torre 0 -8 .8; telescopio 2 -1','cientifico -.6 0 20 alivio señala','SU OBSERVATORIO'),
("Y llegó el gran día de mil setecientos sesenta y nueve.",'playa:dia','heroe,cerca','telescopio 1.4 -.4; sol 0 -28 1 @5','cientifico -.6 0 20 alivio brazos','EL GRAN DÍA'),
("Una nube tapó el Sol durante todo el paso.",'playa:tormenta','cara,baja','nube 0 -5 1.1; telescopio 1.8 -.6','cientifico 0 0 0 sorpresa','¡UNA NUBE!','shake'),
("Tardó más de dos años en volver a Francia.",'mar:tormenta','dron,lado','barco 0 -6 1.3 >3,0,0','','EL REGRESO'),
("Allí lo daban por muerto: sus parientes se repartían su herencia, y otro ocupaba su puesto.",'interior:sala','cara,lado','cofre 0 -2 .9; oro 0 -.8 .4','noble -1.9 .2 30 alivio; cientifico 0 .6 0 sorpresa brazos; mujer 1.9 .2 -30 sorpresa','«¡ESTÁ VIVO!»'),
("Recuperó su puesto, y se casó. ¿Tú habrías esperado?",'interior:sala','heroe,amplio','telescopio -2.6 -1.4; interrogacion 2.6 -1','','¿HABRÍAS ESPERADO?'),
])
FN=['Fridtjof Nansen, Farthest North, vol. II (Project Gutenberg)','Fram Museum: The First Fram Expedition 1893-1896','Wikipedia: Nansen’s Fram expedition','Wilson Center: A Journey to the North Pole, Then and Now']
EP('w39-nansen-1','1896','KAYAKS A LA DERIVA','Se les escapan los kayaks en el Ártico: ¿A o B? 🧊',FN,[
("Dos hombres ven alejarse sus kayaks en el Ártico, con todo lo que tienen.",'hielo:tarde','amplio,cara','barco 0 -7 .5 >2,0,-6','explorador -1.2 0 170 alarma brazos; explorador 1.2 .2 190 alarma señala','¡SE VAN!'),
("Son Nansen y Johansen, en junio de mil ochocientos noventa y seis.",'hielo:dia','cara,orbita','iceberg -6 -14','explorador -1.1 0 15 normal; marinero 1.1 0 -15 normal saluda','NANSEN Y JOHANSEN'),
("Habían intentado llegar al Polo Norte, sin conseguirlo.",'antartida:dia','lado,lejos','perro -2.6 -2 .8 >3,0,0; perro -4.4 -2.4 .8 >3,0,0; bandera 3 -4','explorador 0 0 90 duda camina','CASI EL POLO'),
("Pasaron el invierno en una cabaña diminuta.",'nieve:noche','cerca,cara','casa 0 -6 .8; fuego 2.4 -1.6 .5','explorador -1.2 0 40 duda; marinero 1 0 -30 duda','EL INVIERNO'),
("Ahora viajaban hacia el sur con dos kayaks atados.",'mar:dia','grua,lado','barco 0 -4 .5 >3,0,0; iceberg -7 -14; iceberg 7 -18','','HACIA EL SUR'),
("Bajaron a mirar el terreno, y la cuerda se soltó.",'hielo:dia','baja,lado','barco 1 -6 .5 >1.5,0,-5','explorador -1 0 30 normal señala; marinero 1 0 -10 normal','LA CUERDA','shake'),
("Comida, armas y ropa flotan hacia mar abierto.",'mar:tormenta','dron,lejos','barco 0 -5 .5 >1,0,-7; iceberg -6 -12','','TODO SE VA'),
("¿Qué harías tú? ¿A, nadar, o B, quedarte en el hielo? Comenta tu letra y mira la parte dos.",'hielo:tarde','heroe,amplio','barco 0 -12 .5; iceberg -7 -16','','¿QUÉ HARÍAS?','AB=Nadar tras ellos|Quedarse en el hielo'),
])
EP('w40-nansen-2','1896','EL SALTO AL HIELO','Nansen, el agua helada y una gran casualidad (Parte 2) 🧊',FN,[
("Los kayaks de Nansen se alejan en el Ártico. ¿Nadar en agua helada, o quedarse?",'hielo:tarde','amplio,cara','barco 0 -9 .5 >1,0,-5','explorador 0 0 170 alarma señala','¿NADAR O NO?'),
("Le dio su reloj a Johansen, se quitó algo de ropa, y saltó.",'hielo:dia','cara,baja','barco 1 -12 .5','explorador -1.2 0 170 alarma corre; marinero 1.3 .2 200 alarma brazos','¡SALTÓ!','shake'),
("El frío lo iba dejando sin fuerzas.",'mar:tormenta','cerca,lado','barco 2 -8 .5; iceberg -5 -12','explorador 0 0 0 alarma tumbado','SIN FUERZAS'),
("Alcanzó los kayaks, y logró subir, agotado.",'mar:dia','grua,cara','barco 0 -3 .6; iceberg 6 -14','','LO LOGRÓ'),
("Aquella noche cenaron dos aves, que él mismo había cazado.",'hielo:noche','cerca,cara','tienda -3 -4 .9; fuego 0 -.6 .5; pato 2.2 -1 .7','explorador -1.4 0 40 alivio; marinero 1.2 .2 -40 alivio','LA CENA'),
("Días después encontró por casualidad a otro explorador: el inglés Jackson.",'antartida:dia','cara,orbita','perro 3 -1.6 .8; casa 0 -9 .8','explorador -1.2 0 50 sorpresa saluda; hombre 1.2 0 -50 sorpresa saluda','¡JACKSON!'),
("Y su barco, el Fram, salió del hielo el mismo día que él llegó a Noruega.",'hielo:tarde','heroe,lejos','barco 0 -11 1.4 >2,0,2; iceberg -8 -18; iceberg 8 -20','','EL MISMO DÍA'),
("¿Tú habrías saltado?",'hielo:tarde','heroe,amplio','barco 0 -14 .5; interrogacion 2.6 -1','','¿SALTARÍAS?'),
])
