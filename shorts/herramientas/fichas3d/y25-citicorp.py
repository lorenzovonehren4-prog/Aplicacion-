# y25: el rascacielos que soldaban en secreto (Citicorp, Nueva York, 1978). Prueba «La fórmula»: sin pregunta ni A/B.
ERA={'y25':'xx'}
INGENIO='y25'
VOCES={'y25':'MSMMMMNNMMMNMMM'}
PAUSAS={'y25':{0:.35,1:.3,3:.6,7:.3,8:.15,9:.15,11:.7,12:.35,13:.35}}
SONIDOS={'y25':{0:[('soldadores','quemador'),('paredes','martillo')],1:[('oficinistas','teclas')],3:[('estudiante','telefono')],5:[('vecinos','murmullo')],6:[('huracán','viento')],7:[('diez','marcha')],11:[('contra','reloj')],14:[('durmió','noche')]}}
EP('y25-citicorp','1978','LA TORRE DEL SECRETO','Soldaban un rascacielos EN SECRETO, de noche 🌩️',['The New Yorker (1995): The Fifty-Nine-Story Crisis, de Joe Morgenstern (copia de Duke University)','PBS, Building Big: Citicorp Center','NIST, Taking Measure: Blown Away, Revisiting a Famous Engineering Case','99% Invisible: Structural Integrity','Engineers Ireland: Citicorp Center Tower, how failure was averted'],[
("Cada noche, unos soldadores rompían las paredes de un rascacielos nuevo... y al amanecer, como si nada.",'oficina:noche','tajo1,tajo2','tajo 0 0','_sold -1.5 -1.5 30 normal señala #sale; _sold2 2.55 -1.3 -30 enojo golpea #sale','EN SECRETO'),
("¿Y a los oficinistas? Ni una palabra.",'oficina:dia','ofi1,ofi2','pared_dia 0 0; escritorio 0 .9; careta_olvidada .15 1.0 .8 @2.05','_ofi -1.45 -.5 25 normal; _ofi2 1.5 -.5 -25 duda piensa',''),
("Nueva York, mil novecientos setenta y ocho: una torre sobre cuatro patas... y ninguna en las esquinas.",'calle78d:dia','torre1,patas','torre_tarde 0 -14; sin_esquinas 0 -14; taxi -3 2 1 >6,0,0','','1978'),
("Su ingeniero estaba tranquilo... hasta que un estudiante hizo una pregunta.",'telefonos:sala','tel1,tel2','auriculares 0 0','_ing -1.35 0 20 alivio; _est 1.35 0 -20 duda piensa',''),
("Repasó las cuentas: un temporal fuerte podía tumbarla.",'interior:noche','cara5,cae5','papeles 0 0; mesa .55 .6; maqueta_cae .55 .7 1 @1.46','_ing -1.5 -.4 25 miedo tiembla','¡PODÍA CAER!'),
("A los vecinos les hablaron de simples refuerzos.",'calle78d:dia','calle6,calle6b','torre_tarde 0 -14; cartel_ref 0 -1','_porta -1.5 .6 25 alivio saluda; _vec 1.0 1.0 -20 duda; _vec2 2.4 .2 -20 normal','¿REFUERZOS?'),
("Con el arreglo a medias, apareció un huracán.",'corte_azul:dia','esq,map1','esq_medias 0 0 .92; mapa_viene 0 0 1 @60','','HURACÁN'),
("Había un plan secreto: vaciar diez calles a la redonda.",'sala_plan:sala','plan1,plan2','ciudad_mesa 0 0; carpeta 1.5 2.9 .8 @1.75','_porta -1.5 -3.2 20 miedo; _ing 1.5 -3.2 -20 alarma tapa','PLAN SECRETO'),
("¿Qué fallaba? El viento de esquina empuja dos caras a la vez.",'corte_azul:dia','esq9,pla9','viento_esquina 0 0; planta_viento 0 0 1 @60','','DE ESQUINA'),
("Y las uniones llevaban tornillos, no soldadura.",'corte_azul:dia','esq,uni','esq_tornillos 0 0 .92; union_tornillos 0 0 1 @60','','TORNILLOS'),
("Como en un abrigo: la costura aguanta... los botones saltan.",'corte_azul:dia','abr1,abr2','abrigo_cosido 0 0; abrigo_botones 0 0 1 @60','',''),
("Así que soldaban placas, contra reloj.",'oficina:noche','sol1,sol2','soldando 0 0','_sold -1.35 -1.45 30 normal señala; _sold2 2.75 -1.25 -30 normal señala','CONTRA RELOJ'),
("Y a última hora, el huracán giró hacia el mar.",'calle78:noche','map2,fest','mapa_gira 0 0 1 @60; torre_noche 0 -14','_ing -.75 1.2 15 alivio brazos; _sold 1.05 1 -15 risa brazos','¡GIRÓ!'),
("Hoy se calcula que el riesgo era menor.",'corte_azul:dia','hoy1,hoy2','tunel_hoy 0 0','','HOY'),
("Se supo diecisiete años después. La ciudad durmió al lado... sin saberlo.",'dormitorio:noche','rev,duerme','revista 0 0 1 @60; ciudad_duerme 0 0','_vec -1.35 .3 20 sorpresa @60','1995'),
])
