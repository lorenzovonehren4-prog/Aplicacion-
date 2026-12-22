# Modo «ingenio» (ver y01-y05.py). Piezas en herramientas/props/<id>.js
ERA={'y06':'antigua','y07':'moderna'}
INGENIO='y06 y07'
EP('y06-hielo-desierto','PERSIA','HIELO EN EL DESIERTO','Fabricaba hielo en pleno desierto, sin electricidad 🧊',['Encyclopaedia Iranica: Yakčāl','PLEA 2017 (Pochee, Gunstone y Wilton): Passive ice making, UCL','Max Fordham: The Physics of Freezing at the Iranian Yakhchal'],[
("Tiró agua en medio del desierto, y se puso a esperar que fuera hielo.",'persia:tarde','echa,charco','cantaro_echa 0 0','_persa -1.35 0 90 normal señala',''),
("Cualquiera diría que el sol lo había vuelto loco.",'persia:dia','burla,burla2','charco 0 1; sol_grande 2.6 -14 1 @9.5','_persa -1 .2 0 alivio piensa; mujer 1.1 -.6 -25 sorpresa; hombre 2.4 -1.6 -30 duda',''),
("Era Persia, hace más de dos mil años. Sin electricidad, claro.",'persia:dia','lejos_p,cerca_p','camello -.8 -1; sol_grande 1.6 -16 1.3 @13','_persa 2 0 -20 normal','PERSIA'),
("Y al sol, el hielo dura menos que un helado.",'persia:dia','hielo1,hielo2','hielo_derrite 0 0; sol_grande 1.4 -12 1.2 @8.2','_persa -1.9 -1.4 35 alarma tapa',''),
("Así que levantaron un muro enorme, sólo para hacer sombra.",'persia:dia','muro1,muro2','muro_sube 0 -3; sol_grande 2.4 -12 1.3 @11.5','_persa -1.2 1.6 0 alivio saluda; obrero 1.5 -1 180 normal señala','EL MURO'),
("En las noches de invierno, llenaban un estanque muy poco profundo.",'persia:noche','est1,est2','muro 0 -3; estanque_llena 0 .6','_persa -1 -1.9 40 normal señala',''),
("El truco: con el cielo despejado, el agua pierde su calor hacia arriba.",'corte_noche:dia','corte1,corte2','corte_calor 0 0','','EL CALOR SE VA'),
("Tanto, que puede helarse con el aire por encima de cero.",'corte_noche:dia','corte3,corte4','corte_hiela 0 0','','¡HIELO!'),
("Antes del amanecer, rompían el hielo,",'persia:noche','rompe1,rompe2','muro 0 -4.5; estanque_rompe 0 .2; mazo_golpe 1.75 -.5','_persa 1.75 -.5 0 normal golpea','¡CRAC!','shake'),
("y a correr, que venía el sol.",'persia:tarde','corre1,corre2','bloque_corre 0 0; sol_grande -2.2 -16 1.2 @4','_persa 0 0 90 alarma corre; obrero -2 -1.4 90 alarma corre',''),
("Lo guardaban en una nevera de barro. Algunas, altas como un edificio de seis pisos.",'persia:dia','nev1,nev2','cupula 0 -13 2.3; bloque_hielo .55 1.2','_persa -.9 1.2 0 alivio saluda','SEIS PISOS'),
("Debajo había un pozo, con capas de hielo y de paja.",'corte:dia','pozo1,pozo2','nevera_llena 0 0','','EL POZO'),
("Muros de dos metros frenaban el calor, y el aire caliente salía por arriba.",'corte:dia','nevc1,nevc2','nevera_calor 0 0','',''),
("Meses después, en pleno verano, sacaban hielo. En el desierto.",'persia:dia','pues1,pues2','puesto 0 0; sol_grande 2.2 -14 1.3 @9.5','_persa -1.1 -1.1 0 alivio saluda; mujer 1.2 -1.1 0 sorpresa brazos; nino 2 1.2 -40 alivio brazos',''),
("¿Tú qué harías? ¿A, un postre helado, o B, venderlo carísimo? Comenta tu letra.",'persia:dia','final,final','cupula 0 -16 1.4; bloque_hielo 1.15 0','_persa -.75 0 0 alivio saluda','¿QUÉ HARÍAS?','AB=Un postre helado|Venderlo carísimo'),
])
EP('y07-puente-hierba','INCAS','EL PUENTE DE HIERBA','Cortan su propio puente cada año… a propósito 🌉',['Smithsonian Folklife Festival: Q\'eswachaka Bridge','Andina: así se realizó la renovación del Q\'eswachaka','MIT News: Inca bridges (John Ochsendorf)','Smithsonian Magazine: Incan engineering'],[
("Cada año, cortan su propio puente, y lo tiran al río. A propósito.",'canon:dia','corta,cae','puente_corta 0 0; hacha_golpe 4.8 1.6','_inca 4.8 1.6 0 normal golpea; _inca2 -4.8 1.8 40 normal','A PROPÓSITO','shake'),
("¿Y el nuevo? Lo hacen con hierba.",'puna:dia','hier1,hier2','ichu -1.7 .4 1.3; ichu 1.9 -.6 1.5; manojo 1.2 .35 1 @1.75','_inca2 0 0 0 alivio señala','¿HIERBA?'),
("La misma que comen las llamas.",'puna:dia','lla1,lla2','llama 0 0','',''),
("Los incas tenían quizá doscientos puentes así, por todos los Andes.",'canon:tarde','ancho,medio','puente_bien 0 0','_inca 0 0 90 normal camina #cruza; _inca2 4.6 1.9 -40 alivio saluda','LOS INCAS'),
("A los españoles les daba pánico: aquello se movía a cada paso.",'canon:tormenta','medio,susto','puente_meneo 0 0','_esp 0 0 0 alarma brazos #meneo; _esp -1.7 0 0 alarma tapa #meneo2','¡QUE SE MUEVE!'),
("Intentaron hacer uno de piedra sobre el Apurímac. Fue un fracaso.",'canon:dia','ancho,cae','arco_cae 0 0','_esp -4.5 1.9 40 alarma tapa; _esp 4.5 1.9 -40 alarma brazos','¿Y DE PIEDRA?','shake'),
("¿Y la hierba? Aguantando.",'canon:dia','medio,susto','puente_bien 0 0; llama_cruza 0 0','_inca 0 0 90 alivio camina #cruza2',''),
("¿El secreto? Una brizna sola se rompe con dos dedos.",'corte:dia','c1,c1b','brizna_rompe 0 0','','UNA BRIZNA'),
("Pero al torcerlas juntas, se aprietan, y ya no resbalan.",'corte:dia','c1,c2','tuerce 0 0','','LAS TUERCES'),
("Muchas cuerdas finas hacen una soga. Y varias sogas trenzadas, un cable.",'corte:dia','c3,c3b','niveles 0 0','',''),
("Así, el peso se reparte entre miles de briznas.",'corte:dia','c1,c1b','reparto 0 0','',''),
("Según las pruebas, sus cables aguantan unas siete toneladas. Un elefante.",'corte:dia','ele,ele2','elefante_cuelga 0 0','','7 TONELADAS'),
("Pero la hierba se pudre.",'corte:tormenta','c1,c2','cable_podrido 0 0','',''),
("Por eso, cada junio, cuatro comunidades del Perú tienden cuerdas nuevas, y sueltan las viejas.",'canon:dia','ancho,medio','puente_cambia 0 0','_inca 4.6 1.9 -70 normal señala; _inca2 -4.6 1.9 70 normal señala','CADA JUNIO'),
("En unos días, puente nuevo. El último de los incas.",'canon:tarde','medio,ancho','puente_nuevo 0 0','_inca -1 0 0 alivio brazos #baila; _inca2 1 0 0 alivio brazos #baila2; _inca -4.6 1.9 30 alivio saluda; _inca2 4.6 1.9 -30 alivio saluda',''),
("¿Tú cruzarías? ¿A, sin mirar abajo, o B, ni loco? Comenta tu letra.",'canon:dia','final,final','puente_nuevo 0 0','_inca 0 0 0 alivio saluda #medio','¿CRUZAS?','AB=Sí, sin mirar abajo|Ni loco'),
])
