# Modo «ingenio», fórmula de los virales (sin A/B): y22, la compuerta de Fudai (Japón, 1972-2011).
ERA={'y22':'xx'}
INGENIO='y22'
# M lleva la historia; D, la carrera de los bomberos; B, las dos veces que llega el mar.
VOCES={'y22':'MMMMMBMDDBMMMMM'}
PAUSAS={'y22':{0:.35,1:.2,2:.25,3:.3,4:.6,5:.2,6:.15,7:.1,8:.3,9:.7,10:.25,11:.3,12:.45,13:.6,14:.6}}
SONIDOS={'y22':{0:[('tsunami','mar')],2:[('derroche','moneda')],3:[('años','martillo')],5:[('tiembla','boom')],6:[('luz','error')],7:[('cerrarla','reja')],8:[('árboles','roca')],12:[('agua','ola')],14:[('tumba','campana')]}}
EP('y22-compuerta','2011','LA COMPUERTA','Gastó una fortuna en una compuerta que nadie quería 🌊',['Associated Press (13-may-2011): How one Japanese village defied the tsunami (NBC News, Deseret News)','Nikkei (31-mar-2011): Fudai, sin casas inundadas; bomberos cerraron la compuerta a mano','Museos y lugares de la memoria del desastre, MLIT Tohoku: Compuerta de Fudai y monumento a Kotoku Wamura','Archivo del tsunami de la prefectura de Iwate','Tokachi Mainichi (2019): testimonio del bombero Masaru Tateusu'],[
("El tsunami ya venía, y la compuerta que nadie quiso se quedó sin luz... a medio cerrar.",'valle:tormenta','calle_baja,hueco','','_bom .95 21.6 165 miedo; _bom2 -1.0 20.6 200 miedo','A MEDIO CERRAR'),
("Años antes, el alcalde Wamura se empeñó en cerrar el valle con un muro de cinco pisos.",'valle:dia','alcalde,pisos','','_alc -.62 24.4 20 normal apunta #solo1; _pesc 1.0 23.4 -20 duda #solo1','FUDAI, JAPÓN'),
("¿Cinco pisos, para un pueblo de pescadores? Lo llamaron derroche.",'puerto:dia','muelle,burlas','','_alcG -1.35 -.4 25 enojo; _pescG .75 1.1 -20 burla; _pesc2G 2.25 .3 -30 risa; _mujG 1.6 -1.2 -15 burla','3.560 MILLONES~DE YENES'),
("Tardaron doce años en terminarla... y el mar siguió en calma.",'valle:dia','obra,calma','','_obr -1.6 20 160 normal señala #solo1; _obr2 1.5 19 190 normal #solo1','1972 – 1984'),
("Wamura murió sin saber si servía.",'valle:tarde','espalda,banco','','_alcv .55 27.2 180 normal #solo1','1997'),
("Dos mil once: tiembla la tierra, y el mar se levanta.",'valle:tormenta','temblor,horizonte','','_muj -.75 23.2 15 miedo tiembla #solo1; _pesc .8 22.4 -15 alarma tiembla #solo1','11 DE MARZO','shake'),
("Las hojas bajaban... y se cortó la luz.",'valle:tormenta','frontal,panel','','_bom 1.55 .4 -25 alarma #solo2','SIN LUZ'),
("¡Tres bomberos corrieron a cerrarla a mano!",'valle:tormenta','pasarela,palanca','','_bom -1.3 1.2 90 alarma corre @15.15 #solo1; _bom2 .5 1.25 90 alarma corre @15.15 #solo1; _bom3 2.2 1.3 90 miedo corre @15.15 #solo1; _bomg -1.25 .9 40 enojo golpea @5 #solo2; _bomg2 2.15 .5 -30 miedo @5 #solo2','A MANO'),
("Al huir, oyeron detrás los árboles partirse.",'valle:tormenta','camion,pinos','','','¡CRAC!'),
("Venía una ola de veinte metros. La compuerta medía quince.",'alturas:dia','sube_ola,todo','','','20 m > 15 m','shake'),
("¿Por qué quince? Porque los abuelos contaban que una ola ya había llegado hasta ahí.",'abuelos:noche','cuento,marca','','_abu -1.0 1.3 25 normal señala; _nin .75 1.9 -25 sorpresa; _nina2 1.75 1.2 -30 miedo','1896'),
("El valle es una botella... y él le puso el corcho.",'botella:dia','entera,cuello','','','EL CORCHO'),
("El agua la saltó sin fuerza, y se paró antes de las casas.",'valle:tormenta','salto,freno','','_muj -1.05 20.6 170 sorpresa #solo2; _nin2 .15 20.9 185 sorpresa #solo2; _pesc 1.15 20.5 190 alivio #solo2','SE PARÓ'),
("En el pueblo faltó un solo vecino, que había ido a ver su barca.",'puerto:tarde','vacio,barca','','',''),
("Los demás visitan la tumba de Wamura... para darle las gracias.",'valle:tarde','tumba1,tumba2','','_muj -1.0 33.6 60 triste @9; _nin2 -1.75 34.3 60 normal @9; _pesc2 1.62 33.5 -50 alivio @9; _abu2 2.3 34.2 -50 normal @9',''),
])
