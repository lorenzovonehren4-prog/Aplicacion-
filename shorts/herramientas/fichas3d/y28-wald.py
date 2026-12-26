# Modo «ingenio»: y28 Abraham Wald y los aviones que no volvieron (1943). Final con A/B.
ERA={'y28':'xx'}
INGENIO='y28'
VOCES={'y28':'MCMMMCMMMMSMMMM'}
PAUSAS={'y28':{0:.35,1:.25,2:.25,4:.2,6:.25,7:.55,8:.25,9:.35,10:.7,11:.45,12:.3,13:.35}}
SONIDOS={'y28':{0:[('blindarlo','martillo')],1:[('chiste','risa')],2:[('salen','avion')],3:[('imposible','error')],4:[('apuntan','pluma')],5:[('acero','cadena')],9:[('volando','aire')],12:[('clase','campana')],13:[('informes','papel')]}}
EP('y28-wald','1943','DONDE NO HAY AGUJEROS','Blindó el avión donde NO había agujeros ✈️',['American Mathematical Society: The Legend of Abraham Wald (Feature Column, 2016)','Center for Naval Analyses, CRC 432 (1980): reimpresión de los ocho informes de Wald de 1943 (DTIC ADA091073)','Mangel y Samaniego (1984): Abraham Wald\'s Work on Aircraft Survivability, Journal of the American Statistical Association','MacTutor, University of St Andrews: Abraham Wald'],[
("El bombardero volvió como un colador, y este hombre quiso blindarlo justo donde no había agujeros.",'hangar:dia','gan1,gan2','avion_gancho 0 -6','_wald 1.5 .9 -30 normal apunta','¿DONDE NO HAY?'),
("¿Cómo que donde no había? Sonaba a chiste.",'hangar:dia','jef1,jef2','avion_roto 0 -9','_gen -1.1 .3 20 risa; _cor 1.1 0 -20 burla señala',''),
("El problema era serio: cada día salen bombarderos, y muchos no vuelven.",'nubes_mar:tarde','for1,for2','formacion 0 0','','1943'),
("Y forrarlos enteros de acero era imposible, porque no podrían despegar.",'hangar:dia','pes1,pes2','avion_forrado -1.8 -6','_mec 2.7 1.8 -60 alarma empuja','¡PESA DEMASIADO!'),
("Así que apuntan cada balazo que traen: en las alas, en el fuselaje, en la cola.",'hangar:dia','cue1,cue2','avion_cuenta 0 -6','_mec 1.0 -.6 -30 normal escribe','UNO POR UNO'),
("Y los militares lo ven clarísimo: hay que poner acero donde hay más agujeros.",'corte:dia','pla1,pla2','plano_placas 0 0','_gen 1.75 3 -20 alivio señala @-1','¿ACERO AQUÍ?'),
("Pero Abraham Wald, un matemático que había huido de los nazis, se fijó en lo que faltaba.",'oficina:dia','wal1,wal2','tablero 1.9 -5.7 1 @5.6; escritorio .4 .6','_wald -.6 -.9 10 duda piensa','ABRAHAM WALD'),
("Se cuenta que señaló el motor, que estaba intacto, y pidió poner el acero ahí.",'hangar:dia','mot1,mot2','avion_motor 0 -6','_wald 1.25 1 -30 normal apunta; _gen 2.75 .1 -30 sorpresa','¡EL MOTOR!'),
("¿Por qué? Porque todos los aviones que estaban mirando habían vuelto.",'hangar:dia','fil1,fil2','fila 0 0','','VOLVIERON'),
("O sea que cada agujero quiere decir: aquí me dieron, y pude seguir volando.",'nubes_mar:dia','vue1,vue2','vuela_hoyo 0 0','','SIGUE VOLANDO'),
("¿Y los aviones tocados en el motor?",'nubes_mar:tormenta','cae1,cae2','cae 0 0','',''),
("Ésos no volvieron.",'hangar_noche:noche','fil1,fil1','fantasmas 0 0','','','' ),
("Es como preguntar en clase quién ha faltado: nadie va a levantar la mano.",'aula:dia','aul1,aul2','pupitres 0 0','_profe -1.15 -5 10 duda piensa @.8; nino -1.75 .5 10 normal; nina 0 -3 10 duda; _nino2 -2.4 -3 10 normal; _nina2 2.4 -3 -10 normal',''),
("De esa escena casi no hay pruebas, pero sus ocho informes sí existen, y se usaron hasta en Vietnam.",'oficina:dia','leg1,leg2','pruebas 0 0','',''),
("Ahora tú: un millonario dejó los estudios. ¿A, lo imitas, o B, preguntas por los que fracasaron? Comenta tu letra.",'hangar:dia','fin1,fin1','avion_blindado -.5 -9; caja 0 .6 .9; dinero 0 .8 .62 @1.1','_rico -1.3 1.4 20 alivio saluda; _wald 1.4 1.4 -20 duda piensa','¿TÚ QUÉ HACES?','AB=Lo imito|¿Y los que fallaron?'),
])
