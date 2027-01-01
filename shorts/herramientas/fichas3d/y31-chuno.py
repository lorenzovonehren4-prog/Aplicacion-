# Modo «ingenio»: y31, el chuño (papa liofilizada andina) y las dos papas de Tambo Viejo.
# Datos (1-ene-2027, leídos en resúmenes de búsqueda; las páginas no abren desde aquí): dos chuños en una vasija empotrada en el piso, excavación de 2024, Tambo Viejo, valle de Acarí;
# unos 500 años; sólo se hace por encima de unos 3600 m, así que habrían bajado en caravana de llamas. «Hasta 20 años» es lo que dicen los expertos citados por BBC Mundo.
ERA={'y31':'moderna'}
INGENIO='y31'
PAUSAS={'y31':{0:.35,1:.3,2:.2,3:.45,4:.3,5:.25,7:.25,9:.35,10:.3,11:.3,12:.35,13:.4}}
SONIDOS={'y31':{2:[('encontró','idea')],6:[('helada','aire')],9:[('pisan','ola')],12:[('bajaron','marcha')]}}
EP('y31-chuno','ANDES','LA PAPA QUE DURA 20 AÑOS','Pisan sus propias papas… ¡y les duran 20 años! 🥔',['Archaeology Magazine, 16-jun-2026: Preserved Potatoes Discovered in Inca Site in Southern Peru','Valdez y Bettcher (2026), Journal of Field Archaeology: Inka Freeze-Dried Potatoes from Tambo Viejo, Acarí Valley, Perú','BBC Mundo: Chuño, el secreto milenario de los Andes para lograr que una papa dure 20 años','Wikipedia: Chuño'],[
("Esta familia está pisando toda su cosecha de papas. ¡Descalza, y sobre el hielo!",'puna:dia','pies1,fam1','pisa 0 0; pila 14 0','_ma 12.5 .8 10 risa brazos @.95 #salta; _pa 15.5 .8 -10 normal brazos @.95 #salta2; _hi 14 1.0 0 sorpresa brazos @.95 #salta3','¿LAS PISAN?'),
("Parece una locura, pero así una papa puede durar hasta veinte años.",'puna:dia','dura1,dura2','dura 0 0','','') ,
("Y hay una prueba. En dos mil veinticuatro, unos arqueólogos cavaban en la costa del Perú, y encontraron una vasija enterrada.",'costa:dia','exc1,exc2','excava 0 0','_ar -2.1 -1.3 25 normal golpea; arqueologo 2.2 -1.5 -25 sorpresa','PERÚ, 2024'),
("Adentro había dos papas. ¡De hace quinientos años!",'hoyo:dia','hoyo1,hoyo2','dos 0 0','_ar -.2 -2.2 0 sorpresa brazos @5.35',''),
("Pero ahí había un misterio: en la costa esas papas no se pueden hacer. Hace demasiado calor.",'costa:dia','cal1,cal2','calor 0 0','_ar -2.3 -1.6 20 duda piensa','¿CALOR?'),
("Se hacen aquí arriba, en los Andes, a casi cuatro mil metros.",'puna:noche','alt1,alt2','altura 0 0','_pa 1.7 -.6 -15 normal',''),
("De noche cae la helada, y el agua que hay dentro de la papa se vuelve hielo.",'corte:noche','p1,p2','hiela 0 0','',''),
("Ese hielo la pincha por dentro, como miles de agujas.",'corte:noche','pc,p2','pincha 0 0','','¡AGUJAS!'),
("Después sale el sol, el hielo se derrite, y la papa queda blanda, como una esponja mojada.",'corte:dia','p1,p2','derrite 0 0','',''),
("¡Y entonces la pisan! Así toda el agua se escapa por los agujeros.",'corte:dia','ap1,ap2','aplasta 0 0','','¡FUERA AGUA!','shake'),
("Lo repiten varios días: hielo, sol y pies. Hasta que queda seca, y ligera como un corcho.",'puna:dia','cic,bal','ciclo 0 0; balanza 14 0','',''),
("Y como ya no tiene agua, casi nada la puede pudrir.",'corte:dia','bi1,bi2','bichos 0 0','','SIN AGUA'),
("Así que aquellas dos papas bajaron de la montaña hasta el mar, seguramente en una caravana de llamas.",'camino:tarde','car1,car2','caravana 0 0','_llamero 5.5 .9 60 normal camina >1.15,0,0',''),
("Se llama chuño, y todavía se come. Se remoja, se cocina, ¡y a la mesa!",'puna:tarde','so1,so2','sopa 0 0','_ma -1.9 -1.2 15 risa @1.1; _pa 1.9 -1.2 -15 alivio @1.1; _hi 0 -1.3 0 sorpresa brazos @1.25','CHUÑO'),
("¿Y tú? ¿A, pruebas la papa de quinientos años, o B, te quedas con las papas fritas? Comenta tu letra.",'puna:tarde','fin,fin','elige 0 0','_tu 0 -.8 0 duda piensa','¿CUÁL?','AB=La de 500 años|Las papas fritas'),
])
