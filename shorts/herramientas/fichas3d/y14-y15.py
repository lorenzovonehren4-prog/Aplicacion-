# Modo «ingenio» (ver y01-y05.py). Piezas en herramientas/props/<id>.js
ERA={'y14':'xx','y15':'xx'}
INGENIO='y14 y15'
EP('y14-moais-caminan','RAPA NUI','LAS ESTATUAS QUE ANDABAN','Hicieron caminar una estatua de 4 toneladas 🗿',['Lipo y Hunt (2025), Journal of Archaeological Science: The walking moai hypothesis','Nature (2012): Easter Island statues walked','Scientific American: Easter Island Statues Might Have Been Walked','NOVA (PBS): Paro, el mayor moái erigido'],[
("Estas personas ataron una estatua de cuatro toneladas, y la hicieron caminar.",'isla:dia','anda1,anda2','camina_replica 0 0','_joven -2.5 1.3 90 alarma señala #izq; _mujer -3.5 2.3 100 normal señala #izq; _gorro 2.5 1.3 -90 alarma señala #der; hombre 3.5 2.3 -100 normal señala #der',''),
("Y la llevaban de pie, como cuando mueves una refrigeradora.",'interior:sala','nev1,nev2','nevera 0 0','_joven -2 .5 80 alarma señala #nev','¿UNA NEVERA?'),
("La idea viene de Rapa Nui, la isla de Pascua, en medio del Pacífico.",'mar:dia','isla1,isla2','isla_lejos 0 0','','RAPA NUI'),
("Ahí hay casi mil moáis, y alguno pesa como doce elefantes.",'isla:dia','pesa1,pesa2','moai -2 0 1; elefantes 1.55 0','','12 ELEFANTES'),
("¿Y cómo llegaron hasta la costa? Pues la tradición de la isla dice que caminando.",'isla:tarde','solos1,solos2','moais_solos 0 0','_rapa 2.5 3 -20 alivio señala','CAMINANDO'),
("Muchos expertos no lo creían. Pensaban que los llevaron echados, sobre troncos.",'isla:dia','tron1,tron2','tumbado 0 .8','_rapa 3 .8 -90 alarma señala #tronco; arqueologo -1 -2 10 duda piensa','¿SOBRE TRONCOS?'),
("Pero junto a los caminos había moáis rotos, como si se hubieran caído mientras andaban.",'isla:tormenta','cae1,cae2','moai_cae 0 0','','¡CRAC!','shake'),
("Y ésos tienen algo raro: están inclinados hacia adelante.",'corte:dia','c1,c1b','perfil 0 0','','INCLINADOS'),
("Así, el propio peso los empuja, y la base redondeada los deja girar.",'corte:dia','c2,c2b','base 0 0','','LA BASE'),
("Entonces tiras de un lado, y el otro da un pasito. Tiras del otro, y da otro pasito.",'corte:dia','c1,c3','balanceo 0 0','','PASITO A PASITO'),
("Y con una cuerda atrás lo sujetan, para que no se caiga de cara.",'corte:dia','c1,c4','freno 0 0','_rapa -2.05 0 90 alarma señala #atras','EL FRENO'),
("Los arqueólogos Hunt y Lipo hicieron una réplica, y lo probaron.",'isla:dia','repl1,repl2','replica 0 -1','arqueologo -1.9 1.2 25 alivio señala; _joven 1.9 1.2 -25 normal piensa',''),
("Y dieciocho personas la movieron cien metros en cuarenta minutos.",'isla:dia','alto1,anda2','camina_replica 0 0; marcas 0 0','_joven -2.5 1.3 90 alarma señala #izq; _mujer -3.5 2.3 100 normal señala #izq; hombre -4.4 3.2 100 normal señala #izq; _gorro 2.5 1.3 -90 alarma señala #der; hombre 3.5 2.3 -100 normal señala #der; _mujer 4.4 3.2 -100 normal señala #der; _joven -.6 -4.6 0 normal señala #va; _gorro .7 -5.4 0 normal señala #va','100 METROS'),
("¿Entonces ya está resuelto? No. Esto prueba que se podía hacer, no que lo hicieran así.",'isla:tarde','duda1,duda2','moai -1.75 -1 .72; tumbado_quieto 1.75 -1 .52; interrogacion .9 -1.4 .7 @3','arqueologo -.1 1 -10 duda piensa','HIPÓTESIS'),
("¿Y tú, qué crees? ¿A, que caminaron, o B, que los arrastraron? Comenta tu letra.",'isla:dia','anda1,anda2','moai 0 -1.5 .74','_rapa -1.9 0 20 alivio saluda; arqueologo 1.9 0 -20 duda piensa','¿QUÉ CREES?','AB=Caminaron|Los arrastraron'),
])
EP('y15-bomba-saltarina','1943','LA BOMBA QUE REBOTABA','La bomba que rebotaba en el agua como una piedra 🌊',['University of Cambridge (Hugh Hunt): how they made a bomb bounce','RAF Museum: The Dams Raid','RAF Benevolent Fund: A washtub, a catapult and some marbles','PBS Secrets of the Dead: Barnes Wallis','History.co.uk: The forgotten victims of the Dambusters raid'],[
("Este avión soltó una bomba sobre el agua, y la bomba se fue dando saltos.",'lago:tarde','lan1,lan2','lanza 0 0','','','shake'),
("Igual que una piedra cuando la lanzas en un lago.",'orilla:dia','pie1,pie2','piedra_salta 0 0','nino -1.5 .3 75 alivio señala',''),
("Era mil novecientos cuarenta y tres, y el objetivo eran las presas de Alemania.",'lago:noche','pre1,pre2','','','1943'),
("Pero darles desde muy alto era casi imposible.",'lago:noche','llu1,llu2','lluvia 0 0','',''),
("¿Y con un torpedo? Tampoco, porque había redes debajo del agua.",'corte:dia','d1,d2','corte_torpedo 0 0','','LAS REDES'),
("Entonces el ingeniero Barnes Wallis se puso a lanzar canicas en un barreño, en su jardín.",'campo:dia','bar1,bar2','barreno 0 .6','_wallis -.2 -1.7 5 alivio señala','¿CANICAS?'),
("Y el jefe de los bombarderos dijo que era un disparate.",'interior:sala','jefe1,jefe2','mesa_plano 0 1 .62','_jefe 1.05 -.6 -15 alarma brazos; _wallis -1.15 -.6 20 duda','¡UN DISPARATE!'),
("De hecho, la primera, que era redonda, se rompió al tocar el agua.",'lago:dia','rom1,rom2','rompe 0 0','','¡CRAC!'),
("Pero el cilindro que llevaba adentro siguió botando.",'orilla:dia','bot1,bot2','bota_lago 0 0','_wallis -1.75 .8 15 alivio brazos',''),
("¿Cuál era el truco? Que un motor la hacía girar hacia atrás, quinientas vueltas por minuto.",'corte:dia','g1,g2','giro 0 0','','HACIA ATRÁS'),
("Y ese giro la ayudaba a botar por encima de las redes.",'corte:dia','d1,d1b','corte_bote 0 0','',''),
("Cuando chocaba, el mismo giro la pegaba al muro, y la hacía bajar.",'corte:dia','d3,d3b','corte_baja 0 0','','SE PEGA'),
("A nueve metros de profundidad explotaba, y el agua empujaba todo el golpe contra la presa.",'corte:dia','d4,d4b','corte_estalla 0 0','','9 METROS'),
("Aquella noche de mayo, dos presas se rompieron.",'valle:noche','val1,val2','presa_rompe 0 0','','','shake'),
("Pero el agua mató a más de mil doscientas personas, y muchas eran prisioneras, obligadas a trabajar ahí.",'calma:tarde','vel1,vel2','velas 0 0','','EL PRECIO'),
("¿Y para ti, qué pesa más? ¿A, el ingenio, o B, el precio? Comenta tu letra.",'orilla:tarde','bot1,bot2','bomba_quieta 1.1 .2','_wallis -.9 .2 10 duda piensa','¿QUÉ PESA MÁS?','AB=El ingenio|El precio'),
])
