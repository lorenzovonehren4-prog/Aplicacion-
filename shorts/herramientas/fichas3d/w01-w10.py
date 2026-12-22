ERA={'w01':'antigua','w02':'antigua','w03':'antigua','w04':'japon','w05':'antigua','w06':'japon','w07':'medieval','w08':'medieval','w09':'japon','w10':'medieval'}
ALEGRE='w02 w03 w08'
EP('w01-eclipse-guerra','585 a.C.','LA GUERRA Y EL ECLIPSE','El Sol se apagó y la guerra terminó 🌑',['Wikipedia: Eclipse of Thales','EBSCO Research Starters: Battle Is Stopped by Solar Eclipse','Astronomy.com: May 28, 585 B.C.E.'],[
("¿Sabías que una guerra terminó porque el Sol se apagó en plena batalla?",'campo:noche','amplio,cara','sol 0 -32 1.2; luna 0 -29 .95 @2.4','soldado -1.6 0 160 alarma; soldado_azul 1.6 0 200 alarma señala','¡SIN SOL!'),
("Medos y lidios llevaban cinco años de guerra, sin un ganador.",'desierto:tarde','dron,lado','tienda -5 -6; tienda 5 -6; bandera -3 -3; bandera_azul 3 -3','soldado -1.4 0 40 duda; soldado_azul 1.4 0 -40 duda','5 AÑOS'),
("En el sexto año, volvieron a chocar en el campo de batalla.",'campo:dia','baja,amplio','sol 0 -32 1.2; luna 7 -29 .95 @2.4 >-4,0,0; bandera -4 -4; bandera_azul 4 -4','soldado -2 .4 80 alarma corre; soldado_azul 2 .4 -80 alarma corre','585 a.C.','shake'),
("Y de pronto, el día se volvió noche.",'campo:noche','subir,lejos','sol 0 -32 1.3; luna 3 -29 1 @2.6 >-3,0,0','soldado -1.5 0 180 sorpresa; soldado_azul 1.5 0 180 sorpresa','DE NOCHE'),
("Según Heródoto, los dos ejércitos dejaron de luchar y quisieron la paz cuanto antes.",'campo:tarde','cara,orbita','bandera_blanca 0 -3 1.2','soldado -1.4 0 40 alivio saluda; soldado_azul 1.4 0 -40 alivio saluda','LA PAZ'),
("La sellaron con una boda entre los hijos de los dos reyes.",'interior:sala','amplio,cara','corona 0 -2 .7 @3.6','rey -2.2 -.8 30 alivio; hombre -.7 .6 25 alivio; mujer .7 .6 -25 alivio; rey 2.2 -.8 -30 alivio','UNA BODA'),
("Se cuenta que el sabio Tales lo había predicho. Muchos historiadores lo dudan.",'playa:noche','cerca,lado','luna 4 -24; mesa -2.4 -1.6; libro -2.4 -1.6 .7 @1.9','sabio .6 0 -15 normal señala','¿TALES LO SABÍA?'),
("¿Qué harías tú si el día se apagara de golpe?",'ciudad:noche','heroe,amplio','templo 0 -30 1.4; interrogacion 2.6 -1','','¿QUÉ HARÍAS?'),
])
EP('w02-jerjes-mar','480 a.C.','EL REY CONTRA EL MAR','Castigó al mar con 300 latigazos 🌊',['Heródoto, Historias 7.33-35 (Perseus)','Encyclopaedia Iranica: Herodotus vii','World History Encyclopedia: Xerxes I'],[
("¿Sabías que un rey castigó al mar con trescientos latigazos?",'playa:tormenta','amplio,cara','ola 0 -14 .8','rey 0 0 180 alarma señala; obrero -2 .4 180 duda','300 LATIGAZOS','shake'),
("Era Jerjes, rey de Persia, y quería invadir Grecia con un ejército enorme.",'desierto:dia','grua,cara','tienda -5 -5; tienda 5 -6; bandera -3 -3; bandera 3 -3','rey 0 .4 0 normal señala; soldado -1.8 -.8 0; soldado 1.8 -.8 0','JERJES'),
("Para pasar de Asia a Europa, mandó tender puentes sobre el estrecho.",'mar:dia','dron,lado','barco -6 -8 .8; barco 0 -8 .8; barco 6 -8 .8','','EL PUENTE'),
("Pero una tormenta los destrozó.",'mar:tormenta','baja,lejos','ola 0 -13 .9; barco -5 -6 .8 >-3,-3,0; barco 5 -6 .8 >3,-3,0; nube 0 -16','','DESTROZADO','shake'),
("Según Heródoto, Jerjes ordenó azotar el agua, y arrojarle unos grilletes.",'playa:tarde','lado,cara','barco 0 -18','obrero -1.6 .4 180 duda señala; obrero 1.6 .4 180 duda señala; rey 0 -.8 0 alarma','¡CASTIGO!'),
("El mar ni se enteró. Pero los encargados del puente pagaron con la cabeza.",'interior:tormenta','cara,cerca','corona 0 -3 .8 @3.8','rey 0 -.8 0 alarma señala; obrero -1.6 .8 150 alarma; obrero 1.6 .8 210 alarma','LOS CULPABLES'),
("Después unieron cientos de barcos, y el ejército cruzó durante siete días.",'mar:dia','dron,amplio','barco -9 -7 .9; barco -4.5 -7 .9; barco 0 -7 .9; barco 4.5 -7 .9; barco 9 -7 .9; sol 8 -34','','CRUZARON'),
("¿Tú también le has gritado a algo que no puede oírte?",'playa:tarde','heroe,amplio','interrogacion 2.6 -1; barco 0 -20','','¿Y TÚ?'),
])
EP('w03-estatua-juicio','TEÁGENES','LA ESTATUA ASESINA','Juzgaron a una estatua por asesinato 🗿',['Pausanias, Descripción de Grecia 6.11 (Perseus)','Perseus Project: Theagenes of Thasos','The Spectator: Ancient and modern (2002)'],[
("¿Sabías que en la antigua Grecia juzgaron a una estatua por asesinato?",'interior:sala','amplio,cara','estatua 0 -3.4 1','noble -2 .4 150 alarma señala; hombre 2 .4 210 alarma','¿CULPABLE?'),
("Representaba a Teágenes, campeón olímpico de la isla de Tasos.",'ciudad:dia','grua,lado','estatua 0 -4 1.3; templo 0 -30 1.4','mujer -1.8 .6 160 alivio brazos; hombre 1.8 .6 200 alivio brazos','TEÁGENES'),
("Cuando murió, un enemigo iba cada noche a azotar su estatua.",'ciudad:noche','lado,cara','estatua 0 -3.4 1.1; luna 4 -30','hombre -1.6 .2 140 alarma señala','CADA NOCHE'),
("Hasta que la estatua se le cayó encima.",'ciudad:noche','baja,cerca','estatua 0 -3 1 @5 >0,-5,0; polvo 0 -5 .6','hombre 0 .8 0 alarma','¡CAYÓ!','shake'),
("Los hijos del muerto la denunciaron. ¿La condena? Tirarla al mar.",'mar:dia','amplio,lado','barco -4 -8 1; estatua 1.4 -5 .8 @3 >0,-6,0','','AL MAR'),
("Entonces la tierra dejó de dar cosechas, y el oráculo exigió su regreso.",'desierto:tarde','cara,orbita','roca -3 -2 .8; cubo 2.6 -1 .8','campesino -1.2 0 25 alarma; mujer 1.2 0 -25 duda','SIN COSECHAS'),
("Cuenta Pausanias que unos pescadores la sacaron en sus redes. Y acabaron adorándola como a un dios.",'playa:dia','subir,cara','estatua 0 -4 1.1; barco -4 -16','marinero -1.8 .6 160 sorpresa señala; marinero 1.8 .6 200 alivio brazos','¡UN DIOS!'),
("¿Tú la habrías declarado culpable?",'ciudad:tarde','heroe,amplio','estatua -.4 -6 1.2; interrogacion 2.6 -1','','¿CULPABLE?'),
])
EP('w04-bueyes-fuego','279 a.C.','LOS BUEYES DE FUEGO','Mil bueyes en llamas salvaron una ciudad 🔥',['Sima Qian, Shiji: biografía de Tian Dan (ctext.org)','Wikipedia: Tian Dan'],[
("¿Sabías que una ciudad sitiada se salvó con mil bueyes y mucho fuego?",'campo:noche','amplio,cara','vaca .4 -2 1.2; fuego -2 -2 .5 @1.2; muro 0 -10 1.4','','¿BUEYES?','shake'),
("En la antigua China, al reino de Qi solo le quedaban dos ciudades.",'montana:tarde','grua,lado','muro -5 -10 1.2; muro 5 -10 1.2; pagoda 0 -16 1.1','samurai 0 0 0 duda','SOLO DOS'),
("En una de ellas, Jimo, resistía Tian Dan, rodeado de enemigos.",'campo:dia','dron,cara','muro 0 -9 1.3; tienda -5 -3; tienda 5 -3; bandera_azul -3 -4','samurai 0 0 0 duda piensa','RODEADOS'),
("Pintó dragones en más de mil bueyes, y les ató armas a los cuernos.",'ciudad:tarde','cara,lado','vaca 0 -3 1.2; vaca 2.6 -6 1.1; vaca -2.6 -6 1.1','samurai -1.8 .4 40 normal señala; campesino 1.8 .4 -40 sorpresa','DRAGONES'),
("De noche, les prendió fuego a unos juncos atados a la cola.",'campo:noche','cerca,baja','vaca .6 -2 1.2; fuego -1.8 -2 .5 @1.2; muro 0 -9 1.3','campesino -2.2 1 60 alarma','FUEGO'),
("Los enemigos despertaron, y vieron monstruos ardiendo que corrían hacia ellos.",'campo:noche','lado,amplio','vaca -4 -3 1.2 >5,0,0; fuego -6.2 -3 .5 @1.2 >5,0,0; vaca -7 -6 1.2 >6,0,0; fuego -9.2 -6 .5 @1.2 >6,0,0; tienda 5 -5','samurai 1.8 .8 60 alarma corre','¡HUYAN!','shake'),
("Según el historiador Sima Qian, Qi recuperó después más de setenta ciudades.",'ciudad:dia','subir,cara','pagoda 0 -28 1.6; bandera -3 -4; bandera 3 -4','samurai 0 0 0 alivio brazos','70 CIUDADES'),
("¿Te parece un plan genial, o cruel?",'campo:tarde','heroe,amplio','vaca -2.4 -3 1; interrogacion 2.4 -1','','¿GENIAL O CRUEL?'),
])
EP('w05-pirro-teja','272 a.C.','EL REY Y LA TEJA','Venció a Roma y lo derribó una teja 🏠',['Plutarco, Vida de Pirro 32-34 (Perseus / LacusCurtius)','World History Encyclopedia: Pyrrhus','Wikipedia: Battle of Argos'],[
("¿Sabías que a un rey que había vencido a Roma lo derribó una teja?",'ciudad:tarde','amplio,cara','roca 0 0 .3 @6 >0,-2.2,0; casa -5 -5','rey 0 0 0 alarma','¿UNA TEJA?','shake'),
("Era Pirro, y llevaba elefantes a la guerra.",'campo:dia','grua,lado','elefante -4 -7 1.1; elefante 4 -9 1.1; bandera 0 -4','rey 0 .4 0 normal señala','PIRRO'),
("Ganaba perdiendo tantos hombres, que aún decimos «victoria pírrica».",'campo:tarde','cara,lejos','bandera 2.6 -2; polvo -4 -7 .7','rey 0 0 0 duda; soldado -1.9 -.6 0 duda tumbado','VICTORIA PÍRRICA'),
("Una noche entró en la ciudad de Argos.",'ciudad:noche','baja,amplio','elefante -.6 -7 1; luna 3 -30','soldado -1.5 .8 0 normal camina; soldado 1.5 .8 0 normal camina','ARGOS'),
("Su elefante más grande cayó en la puerta, y bloqueó la salida.",'ciudad:noche','cerca,orbita','elefante -.4 -4 1.2; muro -7 -7; muro 7 -7','soldado -1.4 1 150 alarma; soldado 1.4 1 210 alarma brazos','ATRAPADOS','shake'),
("En plena lucha, Pirro atacó a un soldado. Pero su madre miraba desde un tejado.",'ciudad:dia','lado,cara','casa -4.4 -5 1.1','rey 1.7 0 -80 alarma señala; soldado_azul .1 0 80 alarma; mujer -2 -.9 60 alarma','SU MADRE'),
("Cuenta Plutarco que ella le lanzó una teja a la nuca. Pirro cayó, y allí murió.",'ciudad:tormenta','baja,cerca','roca 0 -.4 .35 @7 >0,-6.8,0; corona 1.8 .6 .5 @.3','rey 0 0 0 alarma tumbado; mujer -2 -.9 50 sorpresa','LA TEJA','shake'),
("¿Quién ganó aquella batalla: el ejército o una madre?",'ciudad:tarde','heroe,amplio','corona 0 -2 1 @2.4; interrogacion 2.6 -1','','¿QUIÉN GANÓ?'),
])
EP('w06-elixir-xu-fu','219 a.C.','EL MAR DEL ELIXIR','3000 jóvenes al mar por un rey que temía morir ⛵',['Wikipedia: Xu Fu','History.com: Qin Shi Huang y Xu Fu','South China Morning Post: Xu Fu'],[
("¿Sabías que un emperador envió miles de jóvenes al mar, para no morir nunca?",'playa:tarde','amplio,cara','barco 0 -12 1.4; barco -8 -20','nino -1.4 0 15 duda; nina 1.4 0 -15 duda','PARA NO MORIR'),
("Era Qin Shi Huang, el primero de China. Le aterraba la muerte.",'interior:noche','cara,cerca','oro -3 -2 .8; cofre 3 -2 .9','rey 0 0 0 alarma','QIN SHI HUANG'),
("El mago Xu Fu le habló de unas islas donde vivían inmortales.",'interior:sala','lado,cara','mapa 0 -4 .9 @3.6','monje -1.4 .2 35 normal señala; rey 1.4 .2 -35 sorpresa','LOS INMORTALES'),
("El emperador le dio barcos y, según las crónicas, tres mil chicos y chicas.",'mar:dia','dron,lado','barco -5 -8 1; barco 1 -6 1.1; barco 6 -11 1; barco -2 -16','','3000'),
("Volvió sin elixir. Dijo que un pez gigante cerraba el paso.",'fondo:noche','cara,amplio','pez 0 -7 2.4','','¿UN PEZ?'),
("El emperador le dio arqueros. Xu Fu zarpó, y nunca regresó.",'mar:tarde','lado,lejos','barco 0 -6 1.2 >4,0,-18; sol -4 -34','','NUNCA VOLVIÓ'),
("Una leyenda dice que Xu Fu se quedó a vivir en Japón.",'playa:dia','cara,orbita','pagoda 0 -12 1.1; casa -5 -8','monje 0 0 0 alivio saluda','¿EN JAPÓN?'),
("¿Fracasó, o fue la mejor huida de la historia?",'playa:noche','heroe,amplio','barco -2 -14; interrogacion 2.6 -1; luna 4 -28','','¿HUIDA?'),
])
EP('w07-fuego-griego','AÑO 670','EL FUEGO GRIEGO','El arma que ardía en el agua y se perdió 🔥',['World History Encyclopedia: Greek Fire','Wikipedia: Greek fire','HistoryNet: The Lost Secret of Greek Fire'],[
("¿Sabías que hubo un fuego que ardía sobre el agua, y nadie sabe hoy cómo hacerlo?",'mar:noche','amplio,cerca','fuego -2.6 -3 1.4; fuego 1 -5 1.8; fuego 3.6 -3 1.2; barco 0 -13 1.2','','ARDE EL MAR'),
("Hacia el año seiscientos setenta, una flota árabe amenazaba Constantinopla.",'mar:tarde','dron,lejos','castillo 0 -24 1.6; barco -6 -9; barco 0 -7; barco 6 -9','','LA AMENAZA'),
("Según las crónicas, un refugiado llamado Calínico trajo una receta secreta.",'interior:noche','cara,cerca','mesa 0 -1.8; barril 3 -2 .8; carta 0 -1.8 .7 @2.2','sabio -1.4 0 35 normal señala; rey 1.4 0 -35 sorpresa','CALÍNICO'),
("Los bizantinos la disparaban con tubos, y el mar se cubría de llamas.",'mar:tormenta','lado,baja','barco -3.6 -6 1.1; fuego .8 -6 1 >1.5,0,0; fuego 3.4 -6 1.5; barco 6.4 -9 1','','¡FUEGO!','shake'),
("La flota ardió, y la ciudad resistió.",'playa:noche','amplio,lado','barco 0 -14 1.2; fuego 0 -12 2; humo 1 -15 1.2','soldado -1.5 .4 160 alivio brazos; soldado 1.5 .4 200 alivio brazos','A SALVO'),
("Siglos después, los búlgaros capturaron los tubos y el líquido. No les sirvió: faltaba el secreto.",'campo:dia','cara,orbita','barril -2.6 -2; barril 2.6 -2; barril 0 -3.4','vikingo -1.2 .4 25 duda piensa; vikingo 1.2 .4 -25 duda','¿CÓMO SE USA?'),
("Lo guardaron tan bien, que hasta ellos lo perdieron.",'interior:noche','cerca,cara','cofre 0 -1.6 1.1; libro -2.4 -1.6 .8 @.4','monje 1.8 .2 -40 alarma','PERDIDO'),
("¿Qué secreto te llevarías tú a la tumba?",'mar:noche','heroe,amplio','fuego -2.4 -5 1.2; interrogacion 2.4 -1','','¿TU SECRETO?'),
])
EP('w08-weinsberg','1140','MARIDOS A CUESTAS','Salieron del castillo con el marido a cuestas 🏰',['Wikipedia: Siege of Weinsberg','D. L. Ashliman, Univ. de Pittsburgh: The Women of Weinsberg'],[
("¿Sabías que unas mujeres salvaron a sus maridos llevándolos a cuestas?",'campo:dia','amplio,cara','muneco 0 -.75 .75 @1.4; castillo 0 -16 1.4','mujer 0 0 0 alivio','¡A CUESTAS!'),
("Alemania, mil ciento cuarenta. El rey Conrado Tercero sitiaba el castillo de Weinsberg.",'campo:tarde','dron,lado','castillo 0 -15 1.5; tienda -5 -5; tienda 5 -5; bandera 3 -3','rey 0 .4 180 normal señala','1140'),
("Se acabó la resistencia, y los hombres esperaban la muerte.",'interior:noche','cara,cerca','barril -3 -2 .8','soldado -1.4 0 25 alarma; mujer 0 -.9 0 alarma; hombre 1.4 0 -25 alarma','SIN SALIDA'),
("El rey prometió dejar salir a las mujeres, con lo que pudieran cargar.",'campo:dia','lado,cara','castillo 0 -15 1.4; bandera_blanca 3 -3','rey -1.4 0 40 normal saluda; mujer 1.4 0 -40 duda piensa','LA PROMESA'),
("Todos esperaban ver joyas y ropa.",'campo:tarde','cerca,orbita','cofre -1.6 -1.4; oro 1.7 -1.2 .8; castillo 0 -16 1.4','','¿JOYAS?'),
("Pero se abrieron las puertas, y cada una cargaba a su marido.",'campo:dia','subir,baja','castillo 0 -13 1.5; muneco -1.8 -.75 .75 @1.4; muneco 0 .05 .75 @1.4; muneco 1.8 -.75 .75 @1.4','mujer -1.8 0 0 alivio; mujer 0 .8 0 alivio; mujer 1.8 0 0 alivio','¡SORPRESA!','shake'),
("Se cuenta que el rey cumplió su palabra. Muchos sospechan que es leyenda, pero el castillo aún se llama Fidelidad de las Esposas.",'campo:tarde','cara,lejos','castillo 0 -15 1.5','rey 0 0 0 alivio brazos','¿LEYENDA?'),
("Y tú, ¿a quién habrías cargado?",'campo:tarde','heroe,amplio','cofre -2.4 -1; interrogacion 2.6 -1; castillo 0 -18 1.3','','¿A QUIÉN?'),
])
EP('w09-viento-divino','1281','EL VIENTO DIVINO','El verdadero origen de la palabra kamikaze 🌀',['World History Encyclopedia: The Mongol Invasions of Japan','Archaeology Magazine: Khubilai Khan Fleet','The Conversation: The original kamikaze'],[
("¿Sabías que el primer kamikaze no fue un piloto, sino una tormenta?",'mar:tormenta','amplio,baja','ola 0 -12 1; barco -3 -5 1; barco 4 -7 1; nube 0 -15','','UNA TORMENTA','shake'),
("En mil doscientos setenta y cuatro, Kublai Kan atacó Japón, y tuvo que retirarse.",'playa:tarde','grua,lado','barco -5 -16; barco 1 -14 1.2; barco 7 -18','samurai -1.5 .4 160 alarma; samurai 1.5 .4 200 alarma señala','1274'),
("Los japoneses sabían que volvería. Levantaron kilómetros de muralla junto al mar.",'playa:dia','lado,amplio','muro -5 -5; muro 0 -5; muro 5 -5; roca 2.8 -1 .6','samurai 0 .6 0 normal señala; campesino -1.8 -.4 40 duda','LA MURALLA'),
("En mil doscientos ochenta y uno llegó una flota gigantesca, con miles de barcos.",'mar:dia','dron,amplio','barco -8 -8; barco -3 -6; barco 3 -7; barco 8 -9; barco -6 -16; barco 0 -15; barco 6 -17','','1281'),
("Los samuráis aguantaron semanas, y hasta asaltaban los barcos de noche.",'playa:noche','baja,cara','barco 0 -13 1.2; luna 5 -28','samurai -1.8 .4 160 normal corre; samurai 0 0 0 alarma; samurai 1.8 .4 200 normal corre','DE NOCHE'),
("Entonces llegó un tifón, y destrozó la flota.",'mar:tormenta','lejos,baja','ola 0 -11 1.1; barco -4 -5 1 >-3,-4,0; barco 0 -6 1 >0,-4,0; barco 4 -5 1 >3,-4,0; nube -4 -15; nube 4 -15','','EL TIFÓN','shake'),
("Lo llamaron kamikaze: viento divino. Hoy los arqueólogos encuentran aquellos barcos bajo el mar.",'fondo:dia','cara,lado','barco 0 -5 1.1; pez 0 -2 .8; barril -3 -2 .7','','VIENTO DIVINO'),
("¿Qué salvó a Japón: el viento o la muralla?",'playa:tarde','heroe,amplio','muro -3 -9; interrogacion 2.6 -1','','¿VIENTO O MURO?'),
])
EP('w10-rey-cristal','CARLOS VI','EL REY DE CRISTAL','El rey que creía que podía romperse 👑',['JSTOR Daily: The French King Who Believed He Was Made of Glass','Wikipedia: Charles VI of France','History Today: Ball of the Burning Men'],[
("¿Sabías que un rey de Francia creía que su cuerpo era de cristal?",'interior:sala','amplio,cara','corona 0 -2.6 .8 @3.8','rey 0 0 0 alarma; noble -2.2 -.6 40 duda','¡DE CRISTAL!'),
("Era Carlos Sexto, coronado con once años.",'ciudad:dia','grua,cara','castillo 0 -30 1.6; bandera_azul -3 -4; bandera_azul 3 -4','rey 0 0 0 alivio saluda','CARLOS VI'),
("Pero en mil trescientos noventa y dos, atacó a sus propios hombres. Los creyó traidores.",'campo:tarde','lado,baja','caballo -2.6 -4 1; polvo 3 -6 .5','rey 0 0 50 alarma señala; soldado 1.8 .4 -120 alarma corre; soldado -2 -.8 60 sorpresa','¡TRAIDORES!','shake'),
("Meses después, en un baile, una antorcha prendió los disfraces.",'interior:noche','amplio,cerca','fuego -2.8 -2 .9; fuego 2.8 -2 .9; humo 0 -4 .6','noble -1.3 .2 30 alarma brazos; noble 1.3 .2 -30 alarma brazos','EL BAILE','shake'),
("Murieron cuatro bailarines. Al rey lo salvó la falda de su tía.",'interior:noche','cara,orbita','humo -3.4 -4 .6','rey -.7 0 15 alarma; mujer .8 .2 -30 alarma','SU TÍA'),
("Con el tiempo, creyó ser de cristal, y temía romperse.",'interior:tormenta','cerca,cara','silla 2.4 -1.4; cama -2.8 -2.6','rey 0 0 0 alarma','NO ME TOQUEN'),
("Se cuenta que llevaba varillas de hierro en la ropa, por si alguien lo tocaba.",'interior:sala','lado,cara','mesa -2.8 -2.4','rey -.8 0 20 duda; noble 1.4 .2 -40 sorpresa señala','HIERRO'),
("Reinó cuarenta y dos años. ¿Quién crees que mandaba de verdad?",'ciudad:noche','heroe,amplio','castillo 0 -30 1.6; corona -1.6 -1 .8 @2.4; interrogacion 2.6 -1','','¿QUIÉN MANDABA?'),
])
