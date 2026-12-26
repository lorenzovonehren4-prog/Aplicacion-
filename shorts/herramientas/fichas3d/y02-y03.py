# Modo «ingenio»: y02 barcos dazzle (1917) e y03 lámpara de Davy (1815).
ERA={'y02':'xx','y03':'xix'}
INGENIO='y02 y03'
EP('y02-dazzle','1917','EL BARCO A RAYAS','Pintaron sus barcos para que se vieran MÁS 🦓',['Smithsonian Magazine: When the British Wanted to Camouflage Their Warships, They Made Them Dazzle','Aston University / i-Perception (2025): Dazzle camouflage study','Amusing Planet: Dazzle Camouflage, Hiding in Plain Sight'],[
("Los submarinos estaban cazando a estos barcos, y a ellos se les ocurrió pintarlos con rayas chillonas.",'mar:dia','pintor,costado','pintando 0 -3.2 1.7; andamio 0 0 1 @.75; brocha 2.0 .3 1 @3.3; brocha -.5 .3 1 @3.3','marinero 1.1 0 10 alivio saluda @.85; obrero -1.4 0 10 alivio saluda @.85',''),
("Se veían desde lejísimos, así que parecía una locura.",'mar:dia','lejano,zoom','rayado 0 -14 1; bote 0 5 1 @-.5','_oficial 0 5.0 180 sorpresa brazos @.05',''),
("Era mil novecientos diecisiete, en plena guerra, y Alemania hundía barcos británicos a diario.",'mar:tormenta','ataque,impacto','hundido 0 0; submarino_u 1.5 6.5 .8','','1917','shake'),
("¿Y por qué no pintarlos de gris? Porque no bastaba: el cielo cambia de color, y el humo los delata.",'mar:dia','camuf,lejano','cielos 0 0; gris_humo 0 -3 .85','','NI ASÍ'),
("Entonces el pintor Norman Wilkinson pensó al revés: si no puedes esconder un barco, confunde al que lo mira.",'interior:sala','taller,modelo','caballete 1.15 -.9; mesa 1.1 .9 .72; maqueta 1.1 .9 .2 @1.15','_wilk -1.2 .4 25 alivio señala','¡CONFUNDE!'),
("¿Y para eso lo hacía más visible? Sonaba a broma.",'interior:sala','taller,corona','mesa 1.3 .7 .72; maqueta 1.3 .7 .2 @1.15','_oficial -1.7 0 20 duda piensa; _oficial .1 -.6 -10 duda; _wilk 1.7 -.7 -20 normal',''),
("Se cuenta que lo probó con el rey: le puso un barquito delante de un periscopio, y le preguntó hacia dónde iba.",'interior:sala','taller,modelo','mesa 1.15 .3 .8; prueba 1.15 .3 .8 @1.2; periscopio -.6 .5','_jorge -1.6 .6 40 duda','¿ADÓNDE VA?'),
("El rey dijo que al sur, pero el barquito iba casi al este.",'interior:sala','corona,tapete','fallo 0 0 1 @20; periscopio -.1 .3','_jorge -1.2 .4 20 sorpresa brazos','¡FALLÓ!'),
("¿Por qué funciona? Porque el torpedo es lento, y hay que apuntar adonde el barco va a estar.",'corte:dia','plano,plano2','punteria 0 0','','EL TRUCO'),
("Así que el capitán mira unos segundos, y adivina el rumbo por la forma del casco.",'mar:dia','ojo1,ojo2','mira 0 7 1 @3; rumbo_claro 0 -8 .85','',''),
("Pero las rayas rompen esa forma, y ya no sabes si el barco viene o se va.",'mar:dia','ojo1,ojo2','mira 0 7 1 @3; rumbo_lio 0 -8 .85','',''),
("Y con unos grados de error, el torpedo pasa de largo.",'mar:dia','aire,proa','esquiva 0 0','','¡FALLA!'),
("Al final pintaron más de dos mil barcos.",'mar:tarde','flota,flota2','rayado 0 2 .62; rayado2 -4.2 -7 .62; rayado3 4 -9 .62; rayado4 -.6 -18 .62','','+2.000 BARCOS'),
("¿Pero de verdad funcionó? Todavía se discute. Un estudio de dos mil veinticinco dice que engañaban, pero poco.",'corte:dia','plano,plano2','medida 0 0','',''),
("¿Y tú, en cuál navegarías? ¿A, en el gris, o B, en el de rayas? Comenta tu letra.",'mar:dia','final,final','gris -2.3 -6 .5; rayado 2.3 -6 .5; bote 0 4.6 1 @-.5','marinero 0 4.6 0 duda saluda @.05','¿EN CUÁL?','AB=El gris|El de rayas'),
])
EP('y03-davy','1815','LA LLAMA DE DAVY','Bajó una LLAMA a una mina llena de gas 🔥',['Royal Institution: Humphry Davy\'s miners\' safety lamp','Pitt Rivers Museum (Oxford): Miner\'s lamp','National Coal Mining Museum: Davy Lamp','Lancaster University: Davy\'s work on the lamp'],[
("Bajó a una mina llena de gas explosivo, con una llama encendida.",'mina:sala','baja1,cara1','gas 0 -1; lampara_davy .95 .6 .62 @.35','_min -.45 0 15 normal','¡GAS!'),
("Una chispa podía volarlo todo.",'mina:sala','techo,tunel','gas_mucho 0 -2; chispa_cae -.9 1.2 .9 @1.5','_min -1.7 .8 20 alarma; _min2 1.3 0 -15 alarma tapa',''),
("En mil ochocientos doce, una explosión en la mina inglesa de Felling mató a noventa y dos personas.",'pozo_mina:tarde','exterior,boca','pozo_explota 0 -6.2 1 @.6','mujer -2 1.6 170 alarma; obrero 1.8 1.8 190 alarma','1812','shake'),
("¿Y con qué se alumbraban? Con velas.",'mina:sala','mano,tunel','gas_poco 0 -1; vela .72 .5 .75 @1.05','_min 0 0 15 duda',''),
("O con una rueda que soltaba chispas. Sí, chispas.",'mina:sala','chispa,baja1','gas 0 -2; rueda .55 .9 .75 @1.3','_min2 -.75 0 25 normal señala','¿CHISPAS?'),
("Peor: un hombre envuelto en trapos mojados gateaba con una vela en un palo, para quemar el gas.",'mina:sala','raso,penit','gas_poco 0 -1.5; palo_vela .85 1.4 1 @.8','_peni 2.0 .9 10 alarma tumbado','A PROPÓSITO'),
("¡Bum! Lo llamaban el penitente.",'mina:sala','raso,penit','bum 0 0','_peni 2.0 1.5 10 sorpresa tumbado','¡BUM!','shake'),
("Pidieron ayuda a un químico famoso: Humphry Davy.",'laboratorio:sala','lab,quimico','mesa 0 -1.7; frascos 0 -1.6 1 @1.45; carta .15 .9 .5 @1.5','_cura -1.3 0 25 duda; _davy 1.3 0 -20 normal piensa',''),
("Su idea: dejar la llama encendida, y rodearla con una malla de alambre.",'laboratorio:sala','pieza,grande','monta -.4 0 1.15 @.2','_davy 1.6 -.9 -20 alivio señala','LA MALLA'),
("¿Una lámpara con agujeros, contra el gas? Sonaba a chiste.",'mina:sala','baja1,chiste','gas_poco 0 -2; lampara_davy 0 1 .8 @.1','_min2 -1.45 0 25 duda piensa; _min 1.45 0 -20 duda','¿AGUJEROS?'),
("Enero de mil ochocientos dieciséis: la bajan a la mina, y nada explota.",'mina:sala','tunel,cara1','gas 0 -1; lampara_davy 1.05 .8 .42 @.62; lampara_davy -1.0 -.6 .42 @.62','_min 0 .3 15 alivio; _min2 -2 -1 20 alivio; _cura 2.1 -1.4 -20 sorpresa','NADA'),
("¿El truco? El gas entra por los agujeros, y arde dentro.",'corte:dia','plano,plano2','malla_entra 0 0','','EL TRUCO'),
("Pero al salir, el metal le roba el calor: afuera ya no enciende nada.",'corte:dia','plano,plano2','malla_frena 0 0','','SE ENFRÍA'),
("Y encima avisaba: con gas, la llama crecía y se ponía azul.",'mina:sala','grande,grande2','gas_cerca 0 0; azul 0 0 1.35 @.4','','¡PELIGRO!'),
("No era perfecta: con corrientes fuertes podía fallar.",'mina:sala','grande2,grande','gas_poco 0 -2; rota 0 0 1.35 @.4','',''),
("¿Tú con qué bajarías? ¿A, con la lámpara, o B, a oscuras? Comenta tu letra.",'mina:sala','final,final','cajon .2 5 1; lampara_davy 1.35 5.2 .72 @1.1','_min -.6 5 10 duda @1.1','¿CON QUÉ BAJAS?','AB=La lámpara de Davy|A oscuras'),
])
