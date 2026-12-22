# Modo «ingenio» (ver y01-y05.py). Piezas en herramientas/props/<id>.js
ERA={'y12':'xix','y13':'xx'}
INGENIO='y12 y13'
EP('y12-chicago-gatos','CHICAGO','LA CIUDAD QUE SUBIÓ','Levantaron un hotel entero… con la gente dentro 🏨',['WBEZ Chicago: Raising Chicago','Chicagology: 1855, Raising Chicago; Tremont House','Chicago Architecture History: Raising buildings to the new grade','ASCE: Ellis Sylvester Chesbrough'],[
("Levantan un hotel entero del suelo, con los huéspedes dentro.",'chicago:dia','hotel1,hotel2','hotel_sube 0 -4','mujer -2.7 -4.8 15 alivio saluda @3.6 #sube; _bigote 2.7 -4.8 -15 sorpresa brazos @3.6 #sube; hombre 0 -4.8 0 normal saluda @7.2 #sube','¡SUBE!'),
("¿Por qué? Porque Chicago era puro barro.",'chicago:tormenta','barro1,barro2','carro_barro .9 -3.4 .85; charco 0 .4','_bigote -.7 .4 0 alarma tapa @-.75; mujer -2.4 -2.6 40 duda','PURO BARRO'),
("Contaban que, si veías un sombrero en el lodo, debajo había un señor. Y su caballo.",'lodo:dia','lodo1,lodo2','lodo_tapa 0 0; caballo 0 0 1 @.5','_bigote .1 0 20 alivio saluda @1.9','SE CONTABA'),
("Y, sin alcantarillas, llegaba el cólera.",'chicago:tarde','sucio1,sucio2','agua_sucia 0 .3; barril 2.1 -1.8 .8','mujer -1.5 -1.3 30 alarma tapa; hombre .7 -1.9 -10 duda','CÓLERA'),
("Cavar no servía: estaban casi al nivel del lago.",'corte:dia','c1,c1b','zanja 0 0','','¡AGUA!'),
("Así que pusieron los tubos sobre la calle, y los taparon con tierra.",'corte:dia','c1,c1c','relleno 0 0','',''),
("Genial. Ahora, la puerta quedaba enterrada.",'chicago:dia','hundido1,hundido2','hotel_hundido 0 -4; tierra 0 -3.2','mujer 0 -4.7 0 alarma tapa @-1.75; hombre 2.7 -4.8 -15 duda @-1.75; _bigote -2.7 -2 30 sorpresa brazos','¿Y LA PUERTA?'),
("¿La solución? Subir los edificios. De ladrillo y todo.",'chicago:dia','plan1,plan2','hotel_quieto 0 -4; flecha_sube 0 -2.6','_jefe -1.3 -.4 20 normal señala; hombre 1.5 -.7 -25 sorpresa tapa','¿SUBIRLOS?'),
("Metían vigas debajo. Y, bajo las vigas, gatos de tornillo.",'corte:dia','c1,c1b','vigas_gatos 0 0','','GATOS'),
("Mucha vuelta, poca subida. Así, un hombre mueve toneladas.",'corte:dia','c1,gato2','gato 0 0','',''),
("A la señal, todos giraban a la vez, sólo un poco.",'chicago:dia','base1,base2','hotel_base 0 -4','_jefe -2.6 1 60 normal saluda','¡AHORA!'),
("Si uno iba por su cuenta, adiós pared.",'corte:dia','c1,c1b','pared_raja 0 0','','¡CRAC!','shake'),
("En mil ochocientos sesenta subieron media manzana, con seis mil gatos, en cinco días.",'chicago:tarde','manz1,manz2','manzana 0 -4','','6.000 GATOS'),
("Y las tiendas, abiertas, con gente comprando.",'chicago:dia','tienda1,tienda2','hotel_tienda 0 -4; pasarela 0 -2.6','mujer 0 -2.5 200 normal camina @1.75; _bigote 2.7 -4.8 -10 alivio saluda @1.75; hombre -2.7 -4.8 10 alivio saluda @1.75','ABIERTO'),
("¿Y las casas de madera? Rodando por la calle.",'chicago:dia','rueda1,rueda2','casa_rueda 0 -1.5','mujer -1.35 -2.3 10 alivio saluda @1.05 #casa; _jefe -3.3 1.2 50 normal señala','¡PASO!'),
("¿Dónde estarías? ¿A, dentro del hotel, o B, mirando de lejos? Comenta tu letra.",'chicago:dia','hotel1,hotel1','hotel_final 0 -4','mujer -2.7 -4.8 15 alivio saluda @1.6; _bigote 2.4 .6 -20 duda piensa','¿Y TÚ?','AB=Dentro del hotel|Mirando de lejos'),
])
EP('y13-barco-de-hielo','1943','EL BARCO DE HIELO','El portaaviones de hielo que casi construyen 🧊',['99% Invisible: Project Habbakuk','Atlas Obscura: Operation Habbakuk at Patricia Lake','CNN Style: Project Habbakuk','Journal of Glaciology (M. Perutz): Iceberg aircraft carrier','Military.com: The mammoth unsinkable ice ships of WWII'],[
("Construyen un barco de hielo, y lo disfrazan de caseta.",'lago:dia','lago1,lago2','barco_caseta 0 -3','_obrera -1.7 1.2 160 normal señala; _obrera 1.9 1 -30 alivio brazos','¡DE HIELO!'),
("Plena Segunda Guerra Mundial. Los submarinos alemanes hundían barco tras barco.",'mar13:tormenta','mar1,mar2','mercante_hunde 0 -6; periscopio -1.3 1.5','','1943','shake'),
("Y en medio del Atlántico, los aviones no llegaban.",'corte:dia','c1,c1b','mapa_hueco 0 0','','SIN AVIONES'),
("¿La idea de Geoffrey Pyke? Un portaaviones de hielo, de seiscientos metros. A Churchill le encantó.",'mar13:dia','gig1,gig2','gigante 1.5 -14','','600 METROS'),
("Un problema: al hielo le das un golpe, y se parte.",'taller:dia','golpe1,golpe2','hielo_parte .85 0; mazo_golpe -1.05 0','_pyke -1.05 0 0 normal golpea','¡CRAC!','shake'),
("Y encima, se derrite.",'taller:dia','derr1,derr2','barquito_derrite .5 0','_pyke -1.3 -.6 40 alarma tapa',''),
("Hasta que le echaron pulpa de madera: catorce partes de cada cien.",'taller:dia','mez1,mez2','mezcla .7 0','_sabia -1.4 -.3 50 normal señala; _pyke 2.4 -1.6 -40 duda piensa','14 % MADERA'),
("En el hielo solo, la grieta corre de lado a lado.",'corte:dia','c1,c1b','grieta_corre 0 0','','HIELO'),
("Con fibras dentro, choca, se desvía, y se frena.",'corte:dia','c1,c2','grieta_frena 0 0','','HIELO + MADERA'),
("Y al derretirse por fuera, las fibras hacen de abrigo.",'corte:dia','c1,c1b','abrigo 0 0','',''),
("Se cuenta que un jefe militar disparó al hielo normal, y saltó en pedazos.",'taller:dia','tiro1,tiro2','tiro_hielo 0 0','_oficial -1.5 0 90 normal señala','SE CUENTA','shake'),
("Luego, al otro. La bala rebotó, y casi le da a un almirante.",'taller:dia','tiro1,tiro3','tiro_rebota 0 0','_oficial -1.5 0 90 sorpresa señala; _almirante -.2 -2.6 10 alarma brazos','¡REBOTA!'),
("¿Y qué falló? Que enfriarlo pedía más acero que un barco de acero.",'corte:dia','c1,c1b','balanza 0 0','','DEMASIADO ACERO'),
("Y los aviones ya volaban más lejos. Cancelado.",'corte:dia','c1,c1b','mapa_cubre 0 0','','CANCELADO'),
("¿El de prueba? Dicen que tardó tres veranos en derretirse.",'lago:dia','lago2,lago1','caseta_derrite 0 -3; sol_grande 2.4 -30 1.3 @15','_obrera -1.7 1.2 160 normal; _pyke 1.9 1.2 200 normal','TRES VERANOS'),
("¿Tú subirías? ¿A, con buen abrigo, o B, ni con flotador? Comenta tu letra.",'mar13:dia','final,final','gigante_frente 0 -15; tempano 0 0','_abrigo -1.2 .2 15 alivio saluda; _flota 1.3 .2 -15 alarma tapa','¿SUBES?','AB=Con buen abrigo|Ni con flotador'),
])
