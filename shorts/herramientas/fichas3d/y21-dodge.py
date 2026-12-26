# y21: Wag Dodge y el incendio de Mann Gulch (Montana, 5-ago-1949). Murieron 13: tono sobrio, sin chistes ni A/B. Se graba con «La fórmula» de INVESTIGACION.md.
ERA={'y21':'xx'}
INGENIO='y21'
# M lleva la historia; P (épico) en la persecución y cuando el fuego pasa; B (tráiler) sólo en el momento más grande.
VOCES={'y21':'MMMPPMMMBMMMMPM'}
PAUSAS={'y21':{0:.35,1:.2,2:.25,3:.1,4:.3,5:.3,6:.35,7:.3,8:.8,9:.65,10:.2,11:.25,12:.3,13:.4,14:.6}}
SONIDOS={'y21':{0:[('fósforo','llama')],3:[('saltó','quemador')],4:[('correr','marcha')],5:[('quemó','llama')],8:[('encima','boom')],9:[('murieron','campana')],13:[('rodearon','quemador')],14:[('humo','viento')]}}
EP('y21-dodge','1949','EL FÓSFORO','El fuego lo alcanzaba… y sacó un FÓSFORO 🔥',['US Forest Service: Mann Gulch, Missoula Smokejumpers history','USFS Missoula Fire Sciences Laboratory: Mann Gulch History','NWCG: Staff Ride to the Mann Gulch Fire','National Fallen Firefighters Foundation: Mann Gulch'],[
("Un muro de fuego está a punto de alcanzarlo... y lo que hace este hombre es sacar un fósforo.",'frente:dia','abre1,abre2','muro_cerca 0 -8; fosforo_mano 0 .1; pavesas 0 0','_dodge 0 0 12 alarma piensa','¿UN FÓSFORO?'),
("Se llama Wag Dodge, y tiene quince bomberos a su cargo.",'frente:dia','quince1,quince2','muro_lejos 0 -20; quince 0 -3; pavesas 0 0','_dodge 0 3.6 14 alarma señala','15 HOMBRES'),
("Es mil novecientos cuarenta y nueve, en Montana. Han saltado en paracaídas para apagar un incendio.",'valle:dia','aire1,aire2','avioneta 0 -14; saltos 0 -6; caida 0 3.4 1 @5.2','_dodge 0 3.4 14 normal brazos @5.2 #caida','1949'),
("Pero de pronto el fuego saltó más abajo, y les cerró el camino al río.",'barranco:dia','barr1,barr2','cierra 0 -12; pavesas 0 0','_dodge -1.25 .8 24 alarma señala; _h1 1.75 -.6 190 alarma; _h2 .75 -2.3 170 alarma brazos','¡SIN SALIDA!'),
("Sólo podían correr cuesta arriba, y las llamas subían más rápido que ellos.",'ladera:dia','corre1,corre2','persigue 0 -.6','_dodge 2.3 .2 90 alarma corre @1.03 #sube; _h1 .9 -1.1 90 miedo corre @.4 #sube; _h2 -.5 .7 90 miedo corre @-.22 #sube; _h3 -1.8 -.5 90 alarma corre @-.81 #sube',''),
("Entonces Dodge hizo algo que parecía una locura: se detuvo, y quemó la hierba que tenía delante.",'ladera:dia','para1,para2','persigue_lejos -1 -3; siembra 1.9 1.0 1 @.86','_dodge .5 .4 40 enojo señala @.22; _h2 -2 -1.6 90 miedo corre @-.9 #sube; _h3 -3.6 -2.2 90 alarma corre @-1.62 #sube','¿QUÉ HACE?'),
("Les gritó que se metieran ahí con él, pero nadie entendió para qué.",'ladera:dia','llama1,llama2','persigue_lejos -2.6 -4; mancha 1.7 -.4 1 @.76','_dodge 1.7 -.4 -20 alarma saluda @.76; _h1 -1.9 1.8 90 duda corre @-.86 #sube; _h2 -3.7 2.2 90 miedo corre @-1.66 #sube','¡AQUÍ!'),
("Así que entró solo en la ceniza, y se tumbó boca abajo.",'ceniza:dia','entra1,entra2','muro_lejos 0 -15; anillo 0 0; se_tumba 1.45 .9','_dodge 0 .6 15 miedo camina #hasta_media',''),
("Y el incendio le pasó por encima.",'ceniza:dia','encima1,encima2','muro_encima 0 0; tendido 1.45 .9; pavesas 0 0','','','shake'),
("Trece de sus compañeros murieron. Sólo otros dos se salvaron, por una grieta entre las rocas.",'cumbre:tarde','cruces1,grieta1','grieta 40 0','',''),
("¿Y por qué Dodge no se quemó? Porque el fuego, para avanzar, necesita algo que quemar.",'corte:dia','sec1,sec2','seccion 0 0; pregunta 0 .6','',''),
("Imagina una fila de fósforos: si quitas unos cuantos del medio, la llama no puede pasar.",'corte_mesa:dia','mesa1,mesa2','fila 0 0','',''),
("Eso hizo Dodge: quemó su trozo de hierba antes de que llegara el incendio.",'corte_alto:dia','alto1,alto2','desde_arriba 0 0','','UN HUECO'),
("Así que las llamas lo rodearon, y siguieron de largo.",'ceniza_sola:dia','rodea1,rodea2','rodea 0 0; tendido 1.45 .4; pavesas 0 0','',''),
("Cuando se fue el humo, Dodge se levantó vivo. Lo había salvado un fósforo.",'quemado:dia','fin1,fin2','humo_abre 0 0; se_levanta 1.45 .3; fosforo_final 0 .4','_dodge 0 .3 12 triste piensa #desde_levanta',''),
])
