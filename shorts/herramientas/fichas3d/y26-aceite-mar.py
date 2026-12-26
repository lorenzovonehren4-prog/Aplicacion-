# Modo «ingenio»: y26, Benjamin Franklin y la cucharadita de aceite (1757-1773).
ERA={'y26':'moderna'}
INGENIO='y26'
ALEGRE='y26'
VOCES={'y26':'JJJCCJCJJJJCCJJ'}
PAUSAS={'y26':{0:.35,3:.25,6:.3,7:.75,8:.35,11:.3,12:.3}}
SONIDOS={'y26':{0:[('estanque','ola')],2:[('viento','viento')],4:[('tirado','beber')],6:[('viento','viento'),('devolvió','error')],8:[('espejo','idea')],11:[('calcetines','risa')],12:[('olas','ola')]}}
EP('y26-aceite-mar','1757','EL ACEITE Y EL ESTANQUE','Echó UNA cucharadita de aceite… y alisó el agua 🥄',['Founders Online (National Archives): Benjamin Franklin to William Brownrigg, 7 November 1773','Physics Today: Oil on troubled waters, Benjamin Franklin and the honor of Dutch seamen','Royal Society, Making Science: Of stilling the waves with oil (L&P/6/52)','Behroozi et al. (2007), American Journal of Physics: The calming effect of oil on water'],[
("Quiso calmar un estanque revuelto… con una cucharadita de aceite.",'orilla_i:dia','gancho1,gancho2','agua_furia 0 0; cuchara_gotea 0 0','_frank -1.55 0 25 enojo señala','¿CON ESO?'),
("Era Benjamin Franklin, el del rayo y la cometa.",'prado:tormenta','rayo1,rayo2','cometa 0 0','_frank -.5 0 20 sorpresa apunta','BEN FRANKLIN','shake'),
("Años antes, en el mar, el viento rizaba cada estela… menos dos.",'altamar:dia','flota1,flota2','estelas 0 0; navio_liso -2.5 -9 .8; navio_rizo 2.6 -13 .8; navio_liso2 .6 -30 .8; navio_rizo2 -8.5 -31 .8; navio_rizo3 9.5 -36 .8','','1757'),
("Preguntó, y el capitán lo miró con desprecio.",'cubierta18:dia','cub1,cub2','','_frank -1.25 .2 25 duda señala; _capi 1.2 0 -20 burla','¡BAH!'),
("¡Los cocineros! Habían tirado su agua grasienta.",'costado:dia','cos1,cos2','agua_grasa 0 0; imbornal 0 0; olla 0 0','_coci -.95 -2.0 20 alivio @2.75; _coci2 1.55 -2.1 -20 risa @2.75',''),
("No le hizo caso. Años después, en Londres, lo probó.",'orilla_d:dia','lon1,lon2','agua_grande 0 0; aceitera -.45 .35 1 @1.45','_frank 1.35 0 -25 duda señala','LONDRES'),
("Echó aceite donde la ola era más grande… ¡y el viento se lo devolvió!",'orilla_d:dia','dev1,dev2','agua_grande 0 0; mancha_vuelve 0 0; rachas 0 0','_frank 1.45 0 -25 sorpresa brazos','¡AL REVÉS!'),
("Cruzó al otro lado, donde nacen las olas. Una cucharadita.",'orilla_i:dia','cruza1,cruza2','agua_nace 0 0; cuchara_cae 0 0','_frank -1.55 0 25 duda señala',''),
("El agua se alisó: casi ocho canchas de tenis, como un espejo.",'orilla_i:dia','liso1,liso2','agua_alisa 0 0; cuchara_vacia 0 0; canchas 200 0','_frank -1.55 0 25 sorpresa señala','¡LISO!'),
("¿El truco? El viento se agarra a las arruguitas del agua.",'corte:dia','c1,c2','corte_agarra 0 0','','EL TRUCO'),
("El aceite se estira en una piel finísima, y las borra.",'corte:dia','c1,c3','corte_piel 0 0','','UNA PIEL'),
("Y el viento patina, como tú en calcetines sobre piso encerado.",'corte:dia','c1,sala1','corte_patina 0 0; salon 60 0','_chico 60 .4 25 sorpresa brazos #patina','¡RESBALA!'),
("¿Y en el mar? Las olas grandes ni se enteraron.",'altamar:dia','mar1,mar2','agua_mar 0 0; bote18 0 0','_marino -1.0 -.1 20 miedo #bote; _capi2 1.0 -.1 -20 sorpresa tapa #bote','NI CASO'),
("Aun así, paseaba con aceite escondido en el bastón.",'orilla_i:tarde','bas1,bas2','agua_paseo 0 0; baston 0 0','_frank -1.0 .3 20 alivio señala','EN EL BASTÓN'),
("¿Le creerías al capitán? ¿A, a la primera, o B, tras probarlo? Comenta tu letra.",'cubierta18:dia','final,final','','_frank -1.2 .3 20 duda piensa; _capi 1.2 .1 -20 burla','¿LE CREERÍAS?','AB=A la primera|Tras probarlo'),
])
