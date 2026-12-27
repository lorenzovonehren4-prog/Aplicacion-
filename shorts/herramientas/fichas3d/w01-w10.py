ERA={'w01':'antigua','w02':'antigua','w03':'antigua','w04':'japon','w05':'antigua','w06':'japon','w07':'medieval','w08':'medieval','w09':'japon','w10':'medieval'}
ALEGRE='w02 w03 w08'
EP('w01-eclipse-guerra','585 a.C.','LA GUERRA Y EL ECLIPSE','El Sol se apagó y la guerra terminó 🌑',['Wikipedia: Eclipse of Thales','EBSCO Research Starters: Battle Is Stopped by Solar Eclipse','Astronomy.com: May 28, 585 B.C.E.'],[
("Una guerra terminó porque el Sol se apagó en plena batalla.",'campo:noche','amplio,cara','sol 0 -32 1.2; luna 0 -29 .95 @2.4','soldado -1.6 0 160 alarma; soldado_azul 1.6 0 200 alarma señala','¡SIN SOL!'),
("Llevaban cinco años peleando, y ninguno de los dos podía ganar. Hasta que el cielo decidió por ellos.",'desierto:tarde','dron,lado','bandera -3 -3; bandera_azul 3 -3','soldado -1.4 0 40 duda; soldado_azul 1.4 0 -40 duda','5 AÑOS'),
("Eran los medos y los lidios, y en el sexto año volvieron a chocar.",'campo:dia','baja,amplio','sol 0 -32 1.2; luna 7 -29 .95 @2.4 >-4,0,0; bandera -4 -4; bandera_azul 4 -4','soldado -2 .4 80 alarma corre; soldado_azul 2 .4 -80 alarma corre','585 a.C.','shake'),
("Y entonces, en pleno día, todo se puso oscuro.",'campo:noche','subir,lejos','sol 0 -32 1.3; luna 3 -29 1 @2.6 >-3,0,0','soldado -1.5 0 180 sorpresa; soldado_azul 1.5 0 180 sorpresa','DE NOCHE'),
("Los soldados se quedaron mirando al cielo, y según Heródoto, los dos ejércitos quisieron la paz cuanto antes.",'campo:tarde','cara,orbita','bandera_blanca 0 -3 1.2','soldado -1.4 0 40 alivio saluda; soldado_azul 1.4 0 -40 alivio saluda','LA PAZ'),
("¿Y cómo la sellaron? Casando a los hijos de los dos reyes.",'interior:sala','amplio,cara','corona 0 -2 .7 @3.6','rey -2.2 -.8 30 alivio; hombre -.7 .6 25 alivio; mujer .7 .6 -25 alivio; rey 2.2 -.8 -30 alivio','UNA BODA'),
("Dicen que un sabio, Tales de Mileto, ya había predicho el eclipse, pero muchos historiadores lo dudan.",'playa:noche','cerca,lado','luna 4 -24; mesa -2.4 -1.6; libro -2.4 -1.6 .7 @1.9','sabio .6 0 -15 normal señala','¿TALES LO SABÍA?'),
("¿Y tú, qué harías si el día se apagara de golpe?",'ciudad:noche','heroe,amplio','templo 0 -30 1.4; interrogacion 2.6 -1','','¿QUÉ HARÍAS?'),
])
EP('w02-jerjes-mar','480 a.C.','EL REY CONTRA EL MAR','Castigó al mar con 300 latigazos 🌊',['Heródoto, Historias 7.33-35 (Perseus)','Encyclopaedia Iranica: Herodotus vii','World History Encyclopedia: Xerxes I'],[
("Este rey se enojó tanto con el mar, que mandó darle trescientos latigazos.",'playa:tormenta','amplio,cara','ola 0 -14 .8','rey 0 0 180 alarma señala; obrero -2 .4 180 duda','300 LATIGAZOS','shake'),
("Y es que el mar le había arruinado la invasión más grande de su vida: quería conquistar Grecia.",'desierto:dia','grua,cara','bandera -3 -3; bandera 3 -3','rey 0 .4 0 normal señala; soldado -1.8 -.8 0; soldado 1.8 -.8 0','JERJES'),
("Para cruzar de Asia a Europa, mandó construir unos puentes sobre el agua. Y parecía buena idea.",'mar:dia','dron,lado','barco -6 -8 .8; barco 0 -8 .8; barco 6 -8 .8','','EL PUENTE'),
("Pero llegó una tormenta, y los destrozó.",'mar:tormenta','baja,lejos','ola 0 -13 .9; barco -5 -6 .8 >-3,-3,0; barco 5 -6 .8 >3,-3,0; nube 0 -16','','DESTROZADO','shake'),
("Entonces Jerjes, el rey de Persia, ordenó azotar el agua y tirarle unos grilletes. Así lo cuenta Heródoto.",'playa:tarde','lado,cara','barco 0 -18','obrero -1.6 .4 180 duda señala; obrero 1.6 .4 180 duda señala; rey 0 -.8 0 alarma','¡CASTIGO!'),
("El mar, claro, ni se enteró. Pero alguien sí lo pagó: a los encargados del puente les cortaron la cabeza.",'interior:tormenta','cara,cerca','corona 0 -3 .8 @3.8','rey 0 -.8 0 alarma señala; obrero -1.6 .8 150 alarma; obrero 1.6 .8 210 alarma','LOS CULPABLES'),
("Después lo intentó otra vez, uniendo cientos de barcos, y su ejército cruzó durante siete días.",'mar:dia','dron,amplio','barco -9 -7 .9; barco -4.5 -7 .9; barco 0 -7 .9; barco 4.5 -7 .9; barco 9 -7 .9; sol 8 -34','','CRUZARON'),
("Y cuando quiso volver, se cuenta que una tormenta ya le había roto los puentes. Otra vez el mar.",'playa:tarde','heroe,amplio','barco 0 -20','','OTRA VEZ'),
])
EP('w03-estatua-juicio','TEÁGENES','LA ESTATUA ASESINA','Juzgaron a una estatua por asesinato 🗿',['Pausanias, Descripción de Grecia 6.11 (Perseus)','Perseus Project: Theagenes of Thasos','The Spectator: Ancient and modern (2002)'],[
("En la antigua Grecia, una estatua mató a un hombre, y la llevaron a juicio.",'interior:sala','amplio,cara','campeon 0 -3.4 1','noble -2 .4 150 alarma señala; hombre 2 .4 210 alarma','¿CULPABLE?'),
("Toda la isla adoraba esa estatua, porque era de un campeón olímpico. Toda, menos un hombre.",'ciudad:dia','grua,lado','campeon 0 -4 1.3; templo 0 -30 1.4','mujer -1.8 .6 160 alivio brazos; hombre 1.8 .6 200 alivio brazos','TEÁGENES'),
("Cuando el campeón murió, ese enemigo iba cada noche a azotar su estatua. Y una noche, lo pagó.",'ciudad:noche','lado,cara','campeon 0 -3.4 1.1; luna 4 -30','hombre -1.6 .2 140 alarma señala','CADA NOCHE'),
("La estatua se le cayó encima.",'ciudad:noche','baja,cerca','campeon 0 -3 1 @5 >0,-5,0; polvo 0 -5 .6','hombre 0 .8 0 alarma','¡CAYÓ!','shake'),
("Sus hijos la denunciaron por asesinato, y la declararon culpable. ¿El castigo? Tirarla al mar. Pero ahí no acaba.",'mar:dia','amplio,lado','barco -4 -8 1; campeon 1.4 -5 .8 @3 >0,-6,0','','AL MAR'),
("Después la tierra dejó de dar cosechas, y el oráculo les dijo que tenían que traerla de vuelta.",'desierto:tarde','cara,orbita','roca -3 -2 .8; cubo 2.6 -1 .8','campesino -1.2 0 25 alarma; mujer 1.2 0 -25 duda','SIN COSECHAS'),
("Cuenta Pausanias que unos pescadores la sacaron con sus redes, y que acabaron adorándola como a un dios.",'playa:dia','subir,cara','campeon 0 -4 1.1; barco -4 -16','marinero -1.8 .6 160 sorpresa señala; marinero 1.8 .6 200 alivio brazos','¡UN DIOS!'),
("¿Y tú, la habrías declarado culpable?",'ciudad:tarde','heroe,amplio','campeon -.4 -6 1.2; interrogacion 2.6 -1','','¿CULPABLE?'),
])
EP('w04-bueyes-fuego','279 a.C.','LOS BUEYES DE FUEGO','Mil bueyes en llamas salvaron una ciudad 🔥',['Sima Qian, Shiji: biografía de Tian Dan (ctext.org)','Wikipedia: Tian Dan'],[
("Esta ciudad estaba rodeada, y se salvó con mil bueyes y mucho fuego.",'campo:noche','amplio,cara','bueyguerra 0 -3 1.15; muro 0 -12 1.4','','¿BUEYES?','shake'),
("No les quedaba casi nada: de todo su reino, sólo resistían dos ciudades.",'montana:tarde','grua,lado','muro -5 -10 1.2; muro 5 -10 1.2; pagoda 0 -16 1.1','samurai 0 0 0 duda','SOLO DOS'),
("Y el general que la defendía, Tian Dan, tuvo una idea muy rara.",'campo:dia','dron,cara','muro 0 -9 1.3; bandera_azul -3 -4','samurai 0 0 0 duda piensa','TIAN DAN'),
("Pintó dragones de colores en más de mil bueyes, y les ató cuchillos en los cuernos. Y faltaba lo más loco.",'ciudad:tarde','cara,lado','vaca 0 -3 1.2; vaca 2.6 -6 1.1; vaca -2.6 -6 1.1','samurai -1.8 .4 40 normal señala; campesino 1.8 .4 -40 sorpresa','DRAGONES'),
("De noche, les prendió fuego a unos juncos que llevaban atados a la cola.",'campo:noche','cerca,baja','bueyguerra .4 -3 1.2; muro 0 -11 1.3','campesino -2.2 1 60 alarma','FUEGO'),
("Los enemigos se despertaron, y vieron unos monstruos en llamas que corrían hacia ellos, así que huyeron.",'campo:noche','lado,amplio','bueyguerra -3 -3 1.15 >4,0,0; bueyguerra -6 -6 1.1 >5,0,0; bueyguerra 0 -8 1.1 >4,0,0; carpa 5 -5','samurai 1.8 .8 60 alarma corre','¡HUYAN!','shake'),
("Según el historiador Sima Qian, después de esa noche, el reino recuperó más de setenta ciudades.",'ciudad:dia','subir,cara','pagoda 0 -28 1.6; bandera -3 -4; bandera 3 -4','samurai 0 0 0 alivio brazos','70 CIUDADES'),
("Setenta ciudades. Y todo empezó en una, con mil bueyes y mucho fuego.",'campo:tarde','heroe,amplio','bueyguerra -2.4 -3.4 .95','','MIL BUEYES'),
])
EP('w05-pirro-teja','272 a.C.','EL REY Y LA TEJA','Venció a Roma y lo derribó una teja 🏠',['Plutarco, Vida de Pirro 32-34 (Perseus / LacusCurtius)','World History Encyclopedia: Pyrrhus','Wikipedia: Battle of Argos'],[
("Este rey le había ganado a Roma, y lo derribó una teja.",'ciudad:tarde','amplio,cara','teja 0 0 .8 @5.4 >0,-1.6,0; casa -5 -5','rey 0 0 0 alarma','¿UNA TEJA?','shake'),
("Sus enemigos le tenían pánico, porque llevaba elefantes a la guerra.",'campo:dia','grua,lado','elefante -4 -7 1.1; elefante 4 -9 1.1; bandera 0 -4','rey 0 .4 0 normal señala','ELEFANTES'),
("Pero Pirro ganaba perdiendo a muchísimos de sus hombres. Por eso, cuando ganar te sale carísimo, se dice victoria pírrica.",'campo:tarde','cara,lejos','bandera 2.6 -2; polvo -4 -7 .7','rey 0 0 0 duda; soldado -1.9 -.6 0 duda tumbado','PIRRO'),
("Una noche, entró con su ejército en la ciudad de Argos. Y todo salió mal.",'ciudad:noche','baja,amplio','elefante -.6 -7 1; luna 3 -30','soldado -1.5 .8 0 normal camina; soldado 1.5 .8 0 normal camina','ARGOS'),
("Su elefante más grande se cayó en la puerta, y ya no podían salir.",'ciudad:noche','cerca,orbita','elefante -.4 -4 1.2; muro -7 -7; muro 7 -7','soldado -1.4 1 150 alarma; soldado 1.4 1 210 alarma brazos','ATRAPADOS','shake'),
("En plena pelea, Pirro atacó a un soldado, sin saber que la madre del soldado lo estaba viendo desde un tejado.",'ciudad:dia','lado,cara','casa -4.4 -5 1.1','rey 1.7 0 -80 alarma señala; soldado_azul .1 0 80 alarma; mujer -2 -.9 60 alarma','SU MADRE'),
("Entonces ella agarró una teja, y se la tiró a la cabeza. Pirro cayó, y ahí murió. Así lo cuenta Plutarco.",'ciudad:tormenta','baja,cerca','teja 0 -.4 .8 @7 >0,-5.6,0; corona 1.8 .6 .5 @.3','rey 0 0 0 alarma tumbado; mujer -2 -.9 50 sorpresa','LA TEJA','shake'),
("¿Y para ti, quién ganó esa batalla: el ejército, o la madre?",'ciudad:tarde','heroe,amplio','corona 0 -2 1 @2.4; interrogacion 2.6 -1','','¿QUIÉN GANÓ?'),
])
EP('w06-elixir-xu-fu','219 a.C.','EL MAR DEL ELIXIR','3000 jóvenes al mar por un rey que temía morir ⛵',['Wikipedia: Xu Fu','History.com: Qin Shi Huang y Xu Fu','South China Morning Post: Xu Fu'],[
("Este emperador mandó miles de jóvenes al mar, para no morirse nunca.",'playa:tarde','amplio,cara','barco 0 -12 1.4; barco -8 -20','nino -1.4 0 15 duda; nina 1.4 0 -15 duda','PARA NO MORIR'),
("Tenía todo el oro de China, pero le aterraba la muerte.",'interior:noche','cara,cerca','oro -3 -2 .8; cofre 3 -2 .9','rey 0 0 0 alarma','QIN SHI HUANG'),
("Entonces un mago, Xu Fu, le dijo que había unas islas donde vivían inmortales.",'mar:tarde','amplio,lado','monte -7 -22; monte 6 -26; monte 0 -34; humo -4 -14 1.4; humo 4 -16 1.6','monje -1.4 .2 35 normal señala; rey 1.4 .2 -35 sorpresa','LOS INMORTALES'),
("Y el emperador le creyó. Le dio barcos y, según las crónicas, tres mil chicos y chicas.",'mar:dia','dron,lado','barco -5 -8 1; barco 1 -6 1.1; barco 6 -11 1; barco -2 -16','','3000'),
("Pero Xu Fu volvió con las manos vacías. ¿Su excusa? Que un pez gigante no los dejaba pasar.",'mar:tormenta','cara,amplio','cachalote -1 -4 1.1 >1,0,0; barco 4 -12 .9','','¿UN PEZ?'),
("Así que el emperador le dio arqueros. Xu Fu zarpó otra vez, y nunca regresó. ¿Adónde se fue?",'mar:tarde','lado,lejos','barco 0 -6 1.2 >4,0,-18; sol -4 -34','','NUNCA VOLVIÓ'),
("Una leyenda dice que se quedó a vivir tranquilo en Japón.",'playa:dia','cara,orbita','pagoda 0 -12 1.1; casa -5 -8','monje 0 0 0 alivio saluda','¿EN JAPÓN?'),
("El emperador murió buscando no morirse. Y el otro, si la leyenda es cierta, vivió feliz.",'playa:noche','heroe,amplio','barco -2 -14; luna 4 -28','','SE FUE'),
])
EP('w07-fuego-griego','AÑO 670','EL FUEGO GRIEGO','El arma que ardía en el agua y se perdió 🔥',['World History Encyclopedia: Greek Fire','Wikipedia: Greek fire','HistoryNet: The Lost Secret of Greek Fire'],[
("Hubo un fuego que ardía encima del agua, y hoy nadie sabe cómo se hacía.",'mar:noche','amplio,cerca','fuego -2.6 -3 1.4; fuego 1 -5 1.8; fuego 3.6 -3 1.2; barco 0 -13 1.2','','ARDE EL MAR'),
("Y apareció justo a tiempo, porque una flota enorme amenazaba Constantinopla.",'mar:tarde','dron,lejos','castillo 0 -24 1.6; barco -6 -9; barco 0 -7; barco 6 -9','','LA AMENAZA'),
("Según las crónicas, un refugiado llamado Calínico trajo la receta secreta. Y mira lo que hacía.",'interior:noche','cara,cerca','mesa 0 -1.8; barril 3 -2 .8; carta 0 -1.8 .7 @2.2','sabio -1.4 0 35 normal señala; rey 1.4 0 -35 sorpresa','CALÍNICO'),
("Los bizantinos lanzaban el fuego con unos tubos, y el mar se llenaba de llamas.",'mar:tormenta','lado,baja','barco -3.6 -6 1.1; fuego .8 -6 1 >1.5,0,0; fuego 3.4 -6 1.5; barco 6.4 -9 1','','¡FUEGO!','shake'),
("Así que la flota enemiga ardió, y la ciudad se salvó.",'playa:noche','amplio,lado','barco 0 -14 1.2; fuego 0 -12 2; humo 1 -15 1.2','soldado -1.5 .4 160 alivio brazos; soldado 1.5 .4 200 alivio brazos','A SALVO'),
("Siglos después, los búlgaros capturaron los tubos y hasta el líquido, pero les faltaba algo: no sabían usarlo.",'campo:dia','cara,orbita','barril -2.6 -2; barril 2.6 -2; barril 0 -3.4','vikingo -1.2 .4 25 duda piensa; vikingo 1.2 .4 -25 duda','¿CÓMO SE USA?'),
("Y guardaron tan bien el secreto, que al final también lo perdieron ellos.",'interior:noche','cerca,cara','cofre 0 -1.6 1.1; libro -2.4 -1.6 .8 @.4','monje 1.8 .2 -40 alarma','PERDIDO'),
("¿Y tú, qué secreto te llevarías a la tumba?",'mar:noche','heroe,amplio','fuego -2.4 -5 1.2; interrogacion 2.4 -1','','¿TU SECRETO?'),
])
EP('w08-weinsberg','1140','MARIDOS A CUESTAS','Salieron del castillo con el marido a cuestas 🏰',['Wikipedia: Siege of Weinsberg','D. L. Ashliman, Univ. de Pittsburgh: The Women of Weinsberg'],[
("Estas mujeres salvaron a sus maridos cargándolos en la espalda.",'campo:dia','amplio,cerca','acuestas 0 0 1; castillo 0 -16 1.4','','¡A CUESTAS!'),
("Su castillo estaba rodeado, y afuera esperaba el ejército del rey.",'campo:tarde','dron,lado','castillo 0 -15 1.5; carpa -5 -5; carpa 5 -5; bandera 3 -3','rey 0 .4 180 normal señala','1140'),
("Cuando ya no pudieron resistir más, los hombres se prepararon para morir.",'interior:noche','cara,cerca','rejas 0 -4.5 1','soldado -1.4 0 25 alarma; mujer 0 -.9 0 alarma; hombre 1.4 0 -25 alarma','SIN SALIDA'),
("Pero el rey hizo una promesa rara: las mujeres podían irse, y llevarse lo que pudieran cargar.",'campo:dia','lado,cara','castillo 0 -15 1.4; bandera_blanca 3 -3','rey -1.4 0 40 normal saluda; mujer 1.4 0 -40 duda piensa','LA PROMESA'),
("Todos pensaban que iban a sacar joyas y ropa. ¿Y qué sacaron?",'campo:tarde','cerca,orbita','cofre -1.6 -1.4; oro 1.7 -1.2 .8; castillo 0 -16 1.4','','¿JOYAS?'),
("Se abrieron las puertas, y cada una llevaba a su marido encima.",'campo:dia','subir,baja','castillo 0 -13 1.5; acuestas -2.6 -2 .9; acuestas 0 .2 .9; acuestas 2.6 -2 .9','','¡SORPRESA!','shake'),
("Se cuenta que el rey cumplió su palabra. Quizá sea una leyenda, pero ese castillo alemán todavía se llama Fidelidad de las Esposas.",'campo:tarde','cara,lejos','castillo 0 -15 1.5','rey 0 0 0 alivio brazos','¿LEYENDA?'),
("Perdieron el castillo. Pero lo más valioso salió por la puerta, cargado en la espalda.",'campo:tarde','heroe,amplio','acuestas -2.2 -2.4 .9; castillo 0 -18 1.3','','LO MÁS VALIOSO'),
])
EP('w09-viento-divino','1281','EL VIENTO DIVINO','El verdadero origen de la palabra kamikaze 🌀',['World History Encyclopedia: The Mongol Invasions of Japan','Archaeology Magazine: Khubilai Khan Fleet','The Conversation: The original kamikaze'],[
("El primer kamikaze no fue un piloto. Fue una tormenta.",'mar:tormenta','amplio,baja','ola 0 -12 1; barco -3 -5 1; barco 4 -7 1; nube 0 -15','','UNA TORMENTA','shake'),
("Los mongoles ya habían atacado Japón una vez, y tuvieron que retirarse.",'playa:tarde','grua,lado','barco -5 -16; barco 1 -14 1.2; barco 7 -18','samurai -1.5 .4 160 alarma; samurai 1.5 .4 200 alarma señala','1274'),
("Pero los japoneses sabían que iban a volver, así que levantaron una muralla de kilómetros junto al mar.",'playa:dia','lado,amplio','muro -5 -5; muro 0 -5; muro 5 -5; roca 2.8 -1 .6','samurai 0 .6 0 normal señala; campesino -1.8 -.4 40 duda','LA MURALLA'),
("Y volvieron. Siete años después, apareció una flota gigantesca, con miles de barcos.",'mar:dia','dron,amplio','barco -8 -8; barco -3 -6; barco 3 -7; barco 8 -9; barco -6 -16; barco 0 -15; barco 6 -17','','1281'),
("Los samuráis aguantaron durante semanas, y de noche hasta asaltaban los barcos. Hasta que el cielo cambió.",'playa:noche','baja,cara','barco 0 -13 1.2; luna 5 -28','samurai -1.8 .4 160 normal corre; samurai 0 0 0 alarma; samurai 1.8 .4 200 normal corre','DE NOCHE'),
("Llegó un tifón, y destrozó la flota.",'mar:tormenta','lejos,baja','ola 0 -11 1.1; barco -4 -5 1 >-3,-4,0; barco 0 -6 1 >0,-4,0; barco 4 -5 1 >3,-4,0; nube -4 -15; nube 4 -15','','EL TIFÓN','shake'),
("A ese viento lo llamaron kamikaze, que significa viento divino. Y hoy todavía encuentran esos barcos en el fondo del mar.",'fondo:dia','cara,lado','barco 0 -5 1.1; pez 0 -2 .8; barril -3 -2 .7','','VIENTO DIVINO'),
("¿Y tú qué crees que salvó a Japón: el viento, o la muralla?",'playa:tarde','heroe,amplio','muro -3 -9; interrogacion 2.6 -1','','¿VIENTO O MURO?'),
])
EP('w10-rey-cristal','CARLOS VI','EL REY DE CRISTAL','El rey que creía que podía romperse 👑',['JSTOR Daily: The French King Who Believed He Was Made of Glass','Wikipedia: Charles VI of France','History Today: Ball of the Burning Men'],[
("Este rey de Francia creía que su cuerpo era de cristal, y que se podía romper.",'interior:sala','amplio,cara','corona 0 -2.6 .8 @3.8','rey 0 0 0 alarma; noble -2.2 -.6 40 duda','¡DE CRISTAL!'),
("Y eso que al principio la gente lo quería mucho. Lo coronaron con once años. Entonces, ¿qué pasó?",'ciudad:dia','grua,cara','castillo 0 -30 1.6; bandera_azul -3 -4; bandera_azul 3 -4','rey 0 0 0 alivio saluda','CARLOS VI'),
("Un día, cruzando un bosque, atacó a sus propios hombres, porque creyó que eran traidores.",'campo:tarde','lado,baja','caballo -2.6 -4 1; polvo 3 -6 .5','rey 0 0 50 alarma señala; soldado 1.8 .4 -120 alarma corre; soldado -2 -.8 60 sorpresa','¡TRAIDORES!','shake'),
("Meses después, en un baile, una antorcha les prendió fuego a los disfraces.",'interior:noche','amplio,cerca','fuego -2.8 -2 .9; fuego 2.8 -2 .9; humo 0 -4 .6','noble -1.3 .2 30 alarma brazos; noble 1.3 .2 -30 alarma brazos','EL BAILE','shake'),
("Murieron cuatro bailarines, y el rey se salvó porque su tía lo tapó con la falda.",'interior:noche','cara,orbita','humo -3.4 -4 .6','rey -.7 0 15 alarma; mujer .8 .2 -30 alarma','SU TÍA'),
("Con el tiempo empezó a creer que era de cristal, y le daba terror que lo tocaran.",'interior:tormenta','cerca,cara','silla 2.4 -1.4; cama -2.8 -2.6','rey 0 0 0 alarma','NO ME TOQUEN'),
("Se cuenta que hasta se puso varillas de hierro en la ropa, para no romperse.",'interior:sala','lado,cara','mesa -2.8 -2.4','rey -.8 0 20 duda; noble 1.4 .2 -40 sorpresa señala','HIERRO'),
("Reinó cuarenta y dos años. Y se cuenta que no dejaba que nadie lo tocara, por si se rompía.",'ciudad:noche','heroe,amplio','castillo 0 -30 1.6; corona -1.6 -1 .8 @2.4','','NO TOCAR'),
])
VUELTA='w02 w04 w06 w08 w10'
