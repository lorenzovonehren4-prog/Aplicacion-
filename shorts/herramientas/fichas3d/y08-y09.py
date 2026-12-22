# Modo «ingenio»: hormigón romano con agua de mar (y08) y la cúpula de Brunelleschi (y09).
ERA={'y08':'antigua','y09':'medieval'}
INGENIO='y08 y09'
EP('y08-hormigon-romano','Roma','CEMENTO QUE SE CURA','Echaban ceniza de volcán al mar… y salía piedra 🌋',['University of Utah: Roman concrete (Marie Jackson)','American Mineralogist 2017: Phillipsite and Al-tobermorite in Roman marine concrete','Inside Science (AIP): Secrets of longevity, Roman concrete','ROMACONS, University of Victoria'],[
("Están tirando ceniza de volcán al mar, para levantar un puerto.",'costa:dia','obra1,obra2','muelle_obra 0 0','obrero -1.35 -1 0 normal normal @1.35; obrero 1.35 -1 0 normal normal @1.35',''),
("Parece absurdo. El agua salada destroza casi todo.",'costa:tormenta','roto1,roto2','muelle_viejo 0 0','','','shake'),
("Pero Roma comía trigo que llegaba en barco. Sin puertos, no había pan.",'costa:tormenta','nave1,nave2','nave 0 0','','SIN PAN'),
("Así que clavaron cajones de madera en el fondo, llenos de agua.",'bajomar:dia','caja1,caja2','cajon_baja 0 0','',''),
("Dentro echaron cal, ceniza volcánica y pedazos de roca.",'bajomar:dia','caja3,caja1','cajon_llena 0 0','',''),
("Y aquella papilla, en vez de deshacerse, se volvió piedra bajo el agua.",'bajomar:dia','caja1,caja2','cajon_fragua 0 0','','¡PIEDRA!'),
("Plinio, un romano, escribió que cada día era más fuerte. ¿Exageraba?",'interior:sala','frente,cara','mesa 0 .5; rollo 0 .6 1 @1.47','_plinio 0 -.7 0 normal escribe','¿EXAGERABA?'),
("Le cayeron encima dos mil años de olas.",'costa:tormenta','dique1,dique2','dique_olas 0 0','','2.000 AÑOS','shake'),
("El hormigón moderno lleva acero. En el mar se oxida, se hincha, y revienta.",'bajomar:dia','bloque1,bloque2','acero 0 0','','¡CRAC!'),
("El romano seguía entero. Los científicos sacaron un trozo, y miraron dentro.",'laboratorio:sala','frente,testigo','mesa 0 .6; testigo 0 .6 1 @1.47','cientifica -1.45 -.7 20 sorpresa; cientifico 1.45 -.7 -20 duda piensa',''),
("Mira: el agua del mar se cuela por una grieta.",'corte:dia','grieta1,grieta2','grieta_agua 0 0','','EL AGUA ENTRA'),
("Disuelve la ceniza, y de ese caldo empiezan a brotar cristales.",'corte:dia','grieta3,grieta4','grieta_brota 0 0','','CRISTALES'),
("Crecen, se entrelazan, y cosen la piedra por dentro.",'corte:dia','grieta1,grieta3','grieta_cose 0 0','',''),
("El mar, que debía destruirlo, lo estaba reforzando.",'costa:tarde','dique2,dique1','dique 0 0','hombre -.8 -.2 20 alivio brazos @2.3; soldado 1 -.2 -20 sorpresa normal @2.3',''),
("Eso sí, tarda más en endurecer. ¿Tu casa, A, romana, o B, moderna? Comenta tu letra.",'campo:dia','casas,casas','casas_ab 0 0','hombre 0 -.2 0 duda piensa','¿TU CASA?','AB=Romana, aunque tarde|Moderna y rápida'),
])
EP('y09-cupula-brunelleschi','1420','LA CÚPULA IMPOSIBLE','Lo echaron por loco… y levantó esta cúpula 🧱',['Museo Galileo: The dome structure (brunelleschi.imss.fi.it)','Princeton Engineering 2020: Double-helix of masonry','Vasari, Vidas: Filippo Brunelleschi (Project Gutenberg)','National Geographic: Il Duomo'],[
("Pone ladrillos inclinados sobre el vacío, y nada los sujeta por debajo.",'vacio:dia','borde1,borde2','ladrillo_pone 0 0','obrero 1 -6.6 0 alarma normal @.35',''),
("Florencia tenía una catedral con un agujero gigante en el techo.",'florencia:dia','duomo1,agujero','duomo_hueco 0 -16','',''),
("Lo normal era llenarlo de madera. Pero hacía falta un bosque.",'corte:dia','madera1,madera2','madera 0 0','','¿UN BOSQUE?'),
("Filippo Brunelleschi, un orfebre, dijo: yo la cierro sin eso.",'interior:sala','frente,cara','mesa 0 .7; maqueta .75 .8 1 @1.47','_brune -.75 -.6 20 alivio; sabio 1.75 -1 -30 duda; noble -2.1 -1.8 30 duda',''),
("Lo tomaron por loco. Según Vasari, lo sacaron a cuestas.",'interior:sala','lleva,lleva2','','_brune 1.3 .7 0 alarma tumbado @1.75 #lleva; obrero -.95 0 60 normal #lleva; obrero 1.15 0 60 normal #lleva; noble -2.2 -2.6 30 alivio señala; noble 2.2 -2.6 -30 alivio','¡FUERA!'),
("Se cuenta que retó a sus rivales a poner un huevo de pie.",'interior:sala','huevo1,huevo2','mesa 0 .8; huevo_rueda 0 .9 1 @1.47','noble -1.3 -.7 30 duda; sabio 1.3 -.7 -30 duda piensa',''),
("Nadie pudo. Él lo cascó contra la mesa, y listo.",'interior:sala','huevo2,huevo1','mesa 0 .8; huevo_pie 0 .9 1 @1.47','_brune 0 -.6 0 alivio; noble -1.9 -1.4 30 sorpresa; sabio 1.9 -1.4 -30 sorpresa','¡CRAC!'),
("Le dieron la obra. Primero, dos cúpulas, una dentro de otra.",'corte:dia','doble1,doble2','dos_cupulas 0 0','','DOS CÚPULAS'),
("La roja sostiene. La azul protege. Y el hueco ahorra peso.",'corte:dia','doble3,doble1','dos_peso 0 0','',''),
("Pero arriba, los ladrillos se inclinan. Con el mortero fresco, resbalan.",'corte:dia','resb1,resb2','resbala 0 0','','¡RESBALAN!','shake'),
("El truco: cada pocos ladrillos, puso uno de pie.",'corte:dia','espina1,espina2','espina_pie 0 0','','UNO DE PIE'),
("Aprietan a los tumbados, como sujetalibros, mientras el mortero seca.",'corte:dia','espina4,espina3','espina_aprieta 0 0','',''),
("Esta espina de pez sube en espiral, y cada vuelta sostiene la siguiente.",'corte:dia','crece1,crece2','cupula_crece 0 0','','ESPINA DE PEZ'),
("Dieciséis años después, estaba cerrada. Y ahí sigue.",'florencia:tarde','duomo2,duomo1','duomo_1436 0 -16','mujer -1.7 2 180 sorpresa brazos; hombre 1.6 2 180 sorpresa brazos; _brune 0 3 0 alivio','1436'),
("¿Le habrías dado la obra? ¿A, sí, o B, ni un ladrillo? Comenta tu letra.",'florencia:dia','final,final','duomo_final .95 -1 .25','_brune -1.75 .2 10 alivio brazos','¿SE LA DAS?','AB=Sí, me la juego|Ni un ladrillo'),
])
