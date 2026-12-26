# Modo «ingenio»: acción absurda → burla o miedo → desastre → corte por dentro que lo explica. Unas 150 palabras.
ERA={'y01':'xix'}
INGENIO='y01'
EP('y01-otis','1854','EL SALTO DE OTIS','Mandó cortar la cuerda de su propio ascensor 🪓',['Guinness World Records: First safety elevator','Scientific American: How Otis\'s Early Systems Worked','PBS: Elisha Otis'],[
("Este hombre se subió a un ascensor, y mandó cortar la única cuerda que lo sostenía.",'palacio:dia','hombre,hacha','elev 0 0; repisa 2.1 0 1 @8; hacha_golpe 2.3 0 1 @8.15','_otis 0 0 0 normal normal @4.6; obrero 2.3 0 -30 duda normal @8.15',''),
("Abajo, la gente se tapaba los ojos para no mirar.",'palacio:dia','publico,frente','','mujer -1.3 4 180 alarma tapa; hombre .1 4.4 180 alarma; mujer 1.5 4.1 180 sorpresa tapa; noble -.7 6.4 180 sorpresa; obrero .9 6.6 180 alarma; hombre 2.4 6.8 180 sorpresa; obrero -2.3 6.5 180 alarma',''),
("Fue en Nueva York, en mil ochocientos cincuenta y cuatro. En esa época los montacargas se caían sin avisar.",'palacio:tormenta','general,abajo','elev_cae_viejo 0 0','obrero 0 0 0 alarma brazos #viejo; hombre -2.6 3 150 alarma','1854'),
("Bastaba con que la cuerda estuviera vieja, y adiós.",'corte:dia','frente,detalle','cuerda_vieja 0 0','',''),
("Elisha Otis había inventado un freno para eso, pero casi nadie se lo compraba.",'interior:sala','frente,cara','mesa 0 -1.6','_otis -1 0 20 duda; noble 1.4 0 -20 duda','NADIE LO QUIERE'),
("Así que cargó una plataforma con cajas, se puso encima, y pidió que lo subieran bien alto.",'palacio:dia','general,abajo','elev_sube 0 0','_otis 0 0 0 alivio saluda #sube; hombre -2 4.4 180 sorpresa; mujer 2 4.4 180 sorpresa',''),
("Entonces, arriba, un hombre levantó el hacha.",'palacio:dia','hacha,picado','elev 0 0; repisa 2.1 0 1 @8; hacha_quieta 2.3 0 1 @8.15','_otis 0 0 0 normal normal @4.6; obrero 2.3 0 -30 alarma apunta @8.15',''),
("Y de un solo golpe, partió la cuerda.",'palacio:dia','hacha,hombre','elev_corta 0 0; repisa 2.1 0 1 @8; hacha_golpe 2.3 0 1 @8.15','_otis 0 0 0 sorpresa brazos #cae; obrero 2.3 0 -30 alarma golpea @8.15','¡ZAS!','shake'),
("La multitud gritó. Pero la plataforma cayó unos centímetros, y se frenó en seco.",'palacio:dia','abajo,publico','elev_freno 0 0','_otis 0 0 0 normal normal #freno; mujer -1.5 4.4 180 alarma brazos; hombre 1.4 4.4 180 alarma brazos; noble 0 6 180 sorpresa; mujer -2.3 6.6 180 alarma; obrero 2.2 6.6 180 sorpresa',''),
("Todo a salvo, señores, dijo Otis, tan tranquilo.",'palacio:dia','hombre,general','elev_freno 0 0','_otis 0 0 0 alivio saluda #freno','TODO A SALVO'),
("¿Cuál era el truco? Que arriba llevaba un muelle, y la cuerda tensa lo mantenía doblado.",'corte:dia','corte1,corte2','freno_tenso 0 0','','EL MUELLE'),
("Pero si la cuerda se rompe, el muelle se abre de golpe, y clava dos ganchos en los dientes de los rieles.",'corte:dia','corte1,corte2','freno_abre 0 0','','¡CLAC!'),
("Y lo mejor es que cuanto más pesa la carga, más fuerte se agarra.",'corte:dia','corte2,corte1','freno_peso 0 0','',''),
("Sin ese hachazo, quizá hoy no tendríamos rascacielos.",'calle_nueva:tarde','ciudad,ciudad','rascacielos 0 0','_otis 0 0 0 alivio brazos',''),
("¿Y tú, te habrías subido? ¿A, sí, o B, ni loco? Comenta tu letra.",'palacio:dia','final,final','elev 0 0','_otis 0 0 0 alivio saluda #alto','¿TE SUBES?','AB=Sí, confío en él|Ni loco'),
])
