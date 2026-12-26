# Modo «ingenio»: y30, el truco de la sal y el corcho en la Ley Seca (años 20). Termina CON pregunta.
# Viral de referencia (tema y estructura): youtube.com/shorts/P5-jNUtyRO4. Mejora: el mecanismo real llevaba sal Y corcho.
ERA={'y30':'xx'}
INGENIO='y30'
VOCES={'y30':'MMEEECCMMMMMMCM'}
PAUSAS={'y30':{0:.35,2:.1,3:.1,4:.35,6:.25,8:.65,9:.3,11:.4,12:.3}}
SONIDOS={'y30':{0:[('hundió','ola')],1:[('noche','noche')],3:[('acercan','mar')],4:[('fondo','ola')],5:[('encuentran','puerta')],7:[('orilla','mar')],8:[('horas','reloj')],11:[('deshace','aire')],12:[('gana','idea')]}}
EP('y30-sal','AÑOS 20','EL SACO QUE SUBÍA SOLO','Hundía su propia fortuna en el mar… a propósito 🧂',['Seattle Times (Lucile McDonald, 1961), recogido por Saltwater People Historical Society: sal gruesa y corcho en los sacos de botellas, Puget Sound','Power & Motoryacht: The Rumrunners (con un historiador de la Guardia Costera de EE. UU.)','Cape Cod Life: Cape Cod Rum Runners (entrevista a Bud Cummings, Eastham Historical Society)','CBC / Dutch Thompson: Rum-running in P.E.I.\'s Bygone Days','The Mob Museum: Rum-running'],[
("Este contrabandista cortó la cuerda, y hundió su fortuna en el mar. ¡A propósito!",'mar_noche:noche','popa,popa2','corta 0 0','_contra -.15 -.6 20 burla señala @1.0','¿A PROPÓSITO?'),
("Son los años veinte. En Estados Unidos el alcohol está prohibido, y lo traen escondido, de noche.",'mar_noche:noche','cartel,flota','cartel -14 0; flota 0 0','_senor -12.25 .6 -25 triste @.35','LEY SECA'),
("Pero de pronto se enciende un foco: ¡son los guardacostas!",'mar_noche:noche','frente1,patru','lancha_f 0 0; patrulla_f 0 -17; haz_f 0 0','_contra -.62 .1 10 alarma @.75; _socio .72 -.2 -10 miedo @.75; _guarda 1.15 -13.6 0 enojo señala @2.55','¡UN FOCO!'),
("Escapan con el motor a fondo, ¡pero se acercan cada vez más!",'mar_noche:noche','caza1,caza2','persigue 0 0','_contra -.62 1.5 10 alarma @.75 #bote; _socio .72 1.2 -10 miedo @.75 #bote',''),
("Entonces sueltan los sacos con todas las botellas, ¡y se van al fondo!",'corte_mar:noche','sup1,fon1','hunde 0 0','','¡AL FONDO!'),
("Los guardias registran la lancha, ¿y qué encuentran? Una cuerda, y caras de inocentes.",'mar_noche:noche','reg1,reg2','lancha_l 0 0; pared 0 -4.6; caja_vacia .55 .75 .95 @2.2; aureola 2.55 0 1 @4.35; aureola 4.35 -.1 1 @4.35; cuerda_mano 3.45 .7 1 @2','_jefe -1.45 .1 25 enojo señala @.85; _contra 2.55 0 0 alivio @.85; _socio 4.35 -.1 -10 normal @.85',''),
("Sin botellas no hay pruebas. Pero tampoco hay negocio, ¿verdad?",'mar_noche:noche','jefe1,negocio','lancha_l 0 0; pared -14 -3; cubierta_g -14 0; esposas -13.35 1.25 1 @1.62; bocadillo .1 -.6 1 @5.6','_jefe -14.35 0 15 enojo @.4; _guarda -12.4 -.6 -20 duda @.4; _contra -1.1 .1 15 triste @.85; _socio 1.25 0 -15 duda piensa @.85',''),
("Pues nadie se va: todos se quedan esperando en la orilla.",'orilla:noche','espalda,caras','farol -.05 2.1','_contra -1.25 1.6 170 normal; _socio 1.2 1.5 190 normal',''),
("Pasan las horas y no ocurre nada. Hasta que, de repente, sube un saco. ¡Y luego otro!",'orilla:tarde','espalda,agua1','amanece 0 0; salen 0 0','_contra -1.25 1.6 170 normal; _socio 1.2 1.5 190 normal',''),
("¿Cuál es el truco? Que adentro de cada saco también iban sal y corcho.",'corte_alba:tarde','saco1,saco2','abre 0 0','',''),
("La sal pesa mucho, y hunde el saco. El corcho tira hacia arriba, pero no puede.",'corte_alba:tarde','sal1,corcho1','tira 0 0','',''),
("Hasta que el mar deshace la sal, igual que el azúcar en el café.",'corte_alba:tarde','sal2,taza','deshace 0 0; cafe 16 0','',''),
("Entonces gana el corcho, y el saco sube solito.",'corte_alba:tarde','sube1,sube2','gana 0 0','','¡ARRIBA!'),
("Aunque a veces fallaba, y el saco acababa en la playa.",'playa_dia:dia','cangrejo,vecina','varado .15 1; cangrejo 1.5 2.4','_vecina -1.45 -2.2 25 sorpresa brazos; _nino 1.95 -1.5 -20 risa señala',''),
("Ahora el guardacostas eres tú. ¿A, registras la lancha, o B, vigilas el mar? Comenta tu letra.",'mar_noche:tarde','final,final','lancha_fin -2.35 -2.2 .62; burbujas 2.2 .8; muelle 0 4.2','_guarda 0 4 0 duda piensa @.5; _contra -2.35 -2.6 10 burla @.5','¿QUÉ HACES?','AB=Registrar la lancha|Vigilar el mar'),
])
