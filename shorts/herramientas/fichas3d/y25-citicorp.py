# y25: el rascacielos que soldaban en secreto (Citicorp, Nueva York, 1978). Prueba «La fórmula»: sin pregunta ni A/B.
ERA={'y25':'xx'}
INGENIO='y25'
VOCES={'y25':'MSMMMMNNMMMNMMM'}
PAUSAS={'y25':{0:.35,1:.3,3:.6,7:.3,8:.15,9:.15,11:.7,12:.35,13:.35}}
SONIDOS={'y25':{0:[('soldadores','quemador'),('paredes','martillo')],1:[('oficinistas','teclas')],3:[('estudiante','telefono')],5:[('vecinos','murmullo')],6:[('huracán','viento')],7:[('diez','marcha')],11:[('contra','reloj')],14:[('durmió','noche')]}}
EP('y25-citicorp','1978','LA TORRE DEL SECRETO','Soldaban un rascacielos EN SECRETO, de noche 🌩️',['PBS, Building Big: Citicorp Center','NIST, Taking Measure: Blown Away, Revisiting a Famous Engineering Case','99% Invisible: Structural Integrity','Engineers Ireland: Citicorp Center Tower, how failure was averted'],[
("Cada noche, unos soldadores rompían las paredes de un rascacielos nuevo, y al amanecer lo dejaban como si nada.",'oficina:noche','tajo1,tajo2','tajo 0 0','_sold -1.5 -1.5 30 normal señala #sale; _sold2 1.85 -1.0 -30 enojo golpea #sale','EN SECRETO'),
("¿Y a los oficinistas que trabajaban ahí? No les dijeron ni una palabra.",'oficina:dia','ofi1,ofi2','pared_dia 0 0; escritorio 0 .9; careta_olvidada .05 1.0 .7 @1.98','_ofi -1.3 -.5 25 sorpresa; _ofi2 1.35 -.5 -25 duda piensa',''),
("Era mil novecientos setenta y ocho, en Nueva York. La torre se apoyaba en cuatro patas, y ninguna estaba en las esquinas.",'calle78d:dia','torre1,patas','torre_tarde 0 -14; sin_esquinas 0 -14; taxi -4.5 -4.5 1 >9,0,0','','1978'),
("Su ingeniero estaba tranquilo, hasta que un estudiante hizo una pregunta.",'telefonos:sala','tel1,tel2','auriculares 0 0','_ing -1.35 0 20 alivio; _est 1.35 0 -20 duda piensa',''),
("Entonces repasó las cuentas, y descubrió que un temporal fuerte podía tumbarla.",'interior:noche','cara5,cae5','papeles 0 0; mesa .55 .6; maqueta_cae .55 .7 1 @1.46','_ing -1.5 -.4 25 miedo tiembla','¡PODÍA CAER!'),
("Pero a los vecinos sólo les hablaron de unos simples refuerzos.",'calle78d:dia','calle6,calle6b','torre_tarde 0 -14; cartel_ref 0 -1','_porta -1.2 .6 25 alivio saluda; _vec 1.25 .8 -20 duda','¿REFUERZOS?'),
("Y con el arreglo a medias, apareció un huracán.",'corte_azul:dia','esq,map1','esq_medias 0 0 .92; mapa_viene 0 0 1 @60','','HURACÁN'),
("Había un plan secreto: vaciar diez calles a la redonda.",'sala_plan:sala','plan1,plan2','ciudad_mesa 0 0','_porta -1.5 -3.2 20 miedo #fuera; _ing 1.5 -3.2 -20 alarma tapa #fuera','PLAN SECRETO'),
("¿Qué estaba fallando? Que el viento de esquina empuja dos caras del edificio a la vez.",'corte_azul:dia','esq9,pla9','viento_esquina 0 0; planta_viento 0 0 1 @60','','DE ESQUINA'),
("Y las piezas estaban unidas con tornillos, en vez de soldadas.",'corte_azul:dia','esq,uni','esq_tornillos 0 0 .92; union_tornillos 0 0 1 @60','','TORNILLOS'),
("Es como un abrigo: la costura aguanta el jalón, pero los botones saltan.",'corte_azul:dia','abr1,abr2','abrigo_cosido 0 0; abrigo_botones 0 0 1 @60','',''),
("Por eso soldaban placas encima, contra reloj.",'oficina:noche','sol1,sol2','soldando 0 0','_sold -1.35 -1.45 30 normal señala; _sold2 2.75 -1.25 -30 normal señala','CONTRA RELOJ'),
("Y a última hora, el huracán giró hacia el mar.",'calle78:noche','map2,fest','mapa_gira 0 0 1 @60; torre_noche 0 -14','_ing -.75 1.2 15 alivio brazos; _sold 1.05 1 -15 risa brazos','¡GIRÓ!'),
("Hoy se calcula que el riesgo era menor de lo que creían.",'corte_azul:dia','hoy1,hoy2','tunel_hoy 0 0','','HOY'),
("Pero todo se supo diecisiete años después. La ciudad durmió al lado, sin saberlo.",'dormitorio:noche','rev,duerme','revista 0 0 1 @60; ciudad_duerme 0 0','_vec -1.4 .6 20 sorpresa @60',''),
])
