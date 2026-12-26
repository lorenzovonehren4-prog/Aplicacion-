# Modo «ingenio» (ver y01-y05.py). Piezas en herramientas/props/<id>.js
ERA={'y12':'xix','y13':'xx'}
INGENIO='y12 y13'
EP('y12-chicago-gatos','CHICAGO','LA CIUDAD QUE SUBIÓ','Levantaron un hotel entero… con la gente dentro 🏨',['WBEZ Chicago: Raising Chicago','Chicagology: 1855, Raising Chicago; Tremont House','Chicago Architecture History: Raising buildings to the new grade','ASCE: Ellis Sylvester Chesbrough'],[
("Esta gente está levantando un hotel entero del suelo, con los huéspedes adentro.",'chicago:dia','hotel1,hotel2','hotel_sube 0 -4','mujer -2.7 -4.8 15 alivio saluda @3.6 #sube; _bigote 2.7 -4.8 -15 sorpresa brazos @3.6 #sube; hombre 0 -4.8 0 normal saluda @7.2 #sube','¡SUBE!'),
("¿Y por qué? Porque la ciudad de Chicago era puro barro.",'chicago:tormenta','barro1,barro2','carro_barro .9 -3.4 .85; charco 0 .4','_bigote -.7 .4 0 alarma tapa @-.75; mujer -2.4 -2.6 40 duda','PURO BARRO'),
("La gente bromeaba con que, si veías un sombrero en el lodo, debajo había un señor. Y debajo, su caballo.",'lodo:dia','lodo1,lodo2','lodo_tapa 0 0; caballo 0 0 1 @.5','_bigote .1 0 20 alivio saluda @1.9','SE CONTABA'),
("Y como no había alcantarillas, llegaba el cólera.",'chicago:tarde','sucio1,sucio2','agua_sucia 0 .3; barril 2.1 -1.8 .8','mujer -1.5 -1.3 30 alarma tapa; hombre .7 -1.9 -10 duda','CÓLERA'),
("Tampoco servía cavar, porque estaban casi al nivel del lago.",'corte:dia','c1,c1b','zanja 0 0','','¡AGUA!'),
("Así que pusieron los tubos encima de la calle, y los taparon con tierra.",'corte:dia','c1,c1c','relleno 0 0','',''),
("Genial, pero ahora la puerta de tu casa quedaba enterrada.",'chicago:dia','hundido1,hundido2','hotel_hundido 0 -4; tierra 0 -3.2','mujer 0 -4.7 0 alarma tapa @-1.75; hombre 2.7 -4.8 -15 duda @-1.75; _bigote -2.7 -2 30 sorpresa brazos','¿Y LA PUERTA?'),
("¿Y cuál fue la solución? Subir los edificios, con ladrillo y todo.",'chicago:dia','plan1,plan2','hotel_quieto 0 -4; flecha_sube 0 -2.6','_jefe -1.3 -.4 20 normal señala; hombre 1.5 -.7 -25 sorpresa tapa','¿SUBIRLOS?'),
("Metían vigas por debajo, y debajo de las vigas, unos gatos de tornillo.",'corte:dia','c1,c1b','vigas_gatos 0 0','','GATOS'),
("Das muchas vueltas y sube muy poquito, pero así un solo hombre mueve toneladas.",'corte:dia','c1,gato2','gato 0 0','',''),
("Entonces, a la señal, todos giraban a la vez, sólo un poco.",'chicago:dia','base1,base2','hotel_base 0 -4','_jefe -2.6 1 60 normal saluda','¡AHORA!'),
("Porque si uno iba por su cuenta, adiós pared.",'corte:dia','c1,c1b','pared_raja 0 0','','¡CRAC!','shake'),
("En mil ochocientos sesenta subieron media manzana, con seis mil gatos, en cinco días.",'chicago:tarde','manz1,manz2','manzana 0 -4','','6.000 GATOS'),
("Y las tiendas seguían abiertas, con gente comprando.",'chicago:dia','tienda1,tienda2','hotel_tienda 0 -4; pasarela 0 -2.6','mujer 0 -2.5 200 normal camina @1.75; _bigote 2.7 -4.8 -10 alivio saluda @1.75; hombre -2.7 -4.8 10 alivio saluda @1.75','ABIERTO'),
("¿Y las casas de madera? Ésas se las llevaban rodando por la calle.",'chicago:dia','rueda1,rueda2','casa_rueda 0 -1.5','mujer -1.35 -2.3 10 alivio saluda @1.05 #casa; _jefe -3.3 1.2 50 normal señala','¡PASO!'),
("¿Y tú, dónde estarías? ¿A, adentro, o B, mirando de lejos? Comenta tu letra.",'chicago:dia','hotel1,hotel1','hotel_final 0 -4','mujer -2.7 -4.8 15 alivio saluda @1.6; _bigote 2.4 .6 -20 duda piensa','¿Y TÚ?','AB=Dentro del hotel|Mirando de lejos'),
])
EP('y13-barco-de-hielo','1943','EL BARCO DE HIELO','El portaaviones de hielo que casi construyen 🧊',['99% Invisible: Project Habbakuk','Atlas Obscura: Operation Habbakuk at Patricia Lake','CNN Style: Project Habbakuk','Journal of Glaciology (M. Perutz): Iceberg aircraft carrier','Military.com: The mammoth unsinkable ice ships of WWII'],[
("Estos hombres están construyendo un barco de hielo, y lo disfrazan de caseta para que nadie lo sepa.",'lago:dia','lago1,lago2','barco_caseta 0 -3','_obrera -2.3 1.2 160 normal señala; _obrera 2.4 1 -30 alivio brazos','¡DE HIELO!'),
("Es que era plena guerra mundial, y los submarinos alemanes hundían un barco tras otro.",'mar13:tormenta','mar1,mar2','mercante_hunde 0 -6; periscopio -1.3 1.5','','1943','shake'),
("Y en medio del Atlántico, los aviones no llegaban para defenderlos.",'corte:dia','c1,c1b','mapa_hueco 0 0','','SIN AVIONES'),
("Entonces a Geoffrey Pyke se le ocurrió un portaaviones de hielo, de seiscientos metros. Y a Churchill le encantó.",'mar13:dia','gig1,gig2','gigante 1.5 -14','','600 METROS'),
("Pero había un problema: si golpeas el hielo, se parte.",'taller:dia','golpe1,golpe2','hielo_parte .85 0; mazo_golpe -1.05 0','_pyke -1.05 0 0 normal golpea','¡CRAC!','shake'),
("Y encima, se derrite.",'taller:dia','derr1,derr2','barquito_derrite .5 0','_pyke -1.3 -.6 40 alarma tapa',''),
("Hasta que le echaron pulpa de madera: catorce partes de cada cien.",'taller:dia','mez1,mez2','mezcla .7 0','_sabia -1.4 -.3 50 normal señala','14 % MADERA'),
("¿Por qué? Porque en el hielo solo, la grieta corre de lado a lado.",'corte:dia','c1,c1b','grieta_corre 0 0','','HIELO'),
("Pero si tiene fibras adentro, la grieta choca, se desvía, y se frena.",'corte:dia','c1,c2','grieta_frena 0 0','','HIELO + MADERA'),
("Y cuando se derrite por fuera, las mismas fibras le hacen de abrigo.",'corte:dia','c1,c1b','abrigo 0 0','',''),
("Se cuenta que un jefe militar le disparó a un bloque de hielo normal, y lo hizo añicos.",'taller:dia','tiro1,tiro2','tiro_hielo 0 0','_oficial -1.5 0 90 normal señala','SE CUENTA','shake'),
("Luego le disparó al otro, y la bala rebotó, y casi le da a un almirante.",'taller:dia','tiro1,tiro3','tiro_rebota 0 0','_oficial -1.5 0 90 sorpresa señala; _almirante .4 -2.6 5 alarma brazos','¡REBOTA!'),
("¿Y por qué no se construyó? Según un científico del equipo, enfriarlo pedía más acero que un barco de acero.",'corte:dia','c1,c1b','balanza 0 0','','DEMASIADO ACERO'),
("Además, los aviones ya volaban más lejos. Así que lo cancelaron.",'corte:dia','c1,c1b','mapa_cubre 0 0','','CANCELADO'),
("¿Y el barco de prueba? Dicen que tardó tres veranos en derretirse.",'lago:dia','lago2,lago1','caseta_derrite 0 -3; sol_grande 2.4 -30 1.3 @15','_obrera -1.7 1.2 160 normal; _pyke 1.9 1.2 200 normal','TRES VERANOS'),
("¿Y tú, te subirías? ¿A, con un buen abrigo, o B, ni con flotador? Comenta tu letra.",'mar13:dia','final,final','gigante_frente 0 -15; tempano 0 0','_abrigo -1.2 .2 15 alivio saluda @.3; _flota 1.3 .2 -15 alarma tapa @.3','¿SUBES?','AB=Con buen abrigo|Ni con flotador'),
])
