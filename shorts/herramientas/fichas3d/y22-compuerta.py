# Modo «ingenio», fórmula de los virales (sin A/B): y22, la compuerta de Fudai (Japón, 1972-2011).
ERA={'y22':'xx'}
INGENIO='y22'
# M lleva la historia; D, la carrera de los bomberos; B, las dos veces que llega el mar.
VOCES={'y22':'MMMMMBMDDBMMMMM'}
PAUSAS={'y22':{0:.35,1:.2,2:.25,3:.3,4:.6,5:.2,6:.15,7:.1,8:.3,9:.7,10:.25,11:.3,12:.45,13:.6,14:.6}}
SONIDOS={'y22':{0:[('tsunami','mar')],2:[('derroche','moneda')],3:[('años','martillo')],5:[('tiembla','boom')],6:[('luz','error')],7:[('cerrarla','reja')],8:[('árboles','roca')],12:[('agua','ola')],14:[('tumba','campana')]}}
EP('y22-compuerta','2011','LA COMPUERTA','Gastó una fortuna en una compuerta que nadie quería 🌊',['Associated Press (13-may-2011): How one Japanese village defied the tsunami (NBC News, Deseret News)','Nikkei (31-mar-2011): Fudai, sin casas inundadas; bomberos cerraron la compuerta a mano','Museos y lugares de la memoria del desastre, MLIT Tohoku: Compuerta de Fudai y monumento a Kotoku Wamura','Archivo del tsunami de la prefectura de Iwate','Tokachi Mainichi (2019): testimonio del bombero Masaru Tateusu'],[
("El tsunami ya venía, y la compuerta que nadie había querido se quedó sin luz, a medio cerrar.",'valle:tormenta','calle_baja,hueco','','_bom 1.35 21.2 165 miedo; _bom2 -.05 20.4 200 miedo','A MEDIO CERRAR'),
("Años antes, el alcalde Wamura se había empeñado en cerrar el valle con un muro de cinco pisos.",'valle:dia','alcalde,pisos','','_alc .1 24.4 20 normal apunta #solo1; _pesc 1.3 23.6 -20 duda #solo1','FUDAI, JAPÓN'),
("¿Cinco pisos, para un pueblito de pescadores? Muchos decían que era un derroche.",'puerto:dia','muelle,burlas','','_alcG -1.35 -.4 25 enojo; _pescG .7 1.1 -20 burla; _pesc2G 2.25 .3 -30 risa; _mujG -.3 -.9 15 burla','3.560 MILLONES~DE YENES'),
("Tardaron doce años en terminarla, y el mar siguió en calma.",'valle:dia','obra,calma','','_obr -1.6 20 160 normal señala #solo1; _obr2 1.5 19 190 normal #solo1','1972 – 1984'),
("El alcalde murió sin saber si su muro servía de algo.",'valle:tarde','espalda,banco','','_alcv .55 25.75 180 normal @.32 #solo1','1997'),
("Hasta que en dos mil once tiembla la tierra, y el mar se levanta.",'valle:tormenta','temblor,horizonte','','_muj -.15 23.2 15 miedo tiembla #solo1; _pesc 1.15 22.6 -15 alarma tiembla #solo1','11 DE MARZO','shake'),
("Las hojas de la compuerta empiezan a bajar, pero de pronto se corta la luz.",'valle:tormenta','frontal,panel','','_bomg 1.45 1.5 -30 alarma #solo2','SIN LUZ'),
("Entonces, tres bomberos corrieron a cerrarla a mano.",'valle:tormenta','pasarela,palanca','','_bom -1.3 1.2 90 alarma corre @15.15 #solo1; _bom2 .5 1.25 90 alarma corre @15.15 #solo1; _bom3 2.2 1.3 90 miedo corre @15.15 #solo1; _bomg -1.25 .9 40 enojo golpea @5 #solo2; _bomg2 2.15 .5 -30 miedo @5 #solo2','A MANO'),
("Y mientras huían, escucharon cómo se partían los árboles detrás de ellos.",'valle:tormenta','camion,pinos','','','¡CRAC!'),
("Venía una ola de unos veinte metros, y la compuerta sólo medía quince.",'alturas:dia','sube_ola,todo','','','','shake'),
("¿Y por qué quince? Porque los abuelos contaban que una ola ya había llegado hasta ahí.",'abuelos:noche','cuento,marca','','_abu -1.0 1.3 25 normal señala; _nin .75 1.9 -25 sorpresa; _nina2 1.75 1.2 -30 miedo','1896'),
("Pero el valle tiene forma de botella, y él le había puesto el corcho.",'botella:dia','entera,cuello','','','EL CORCHO'),
("Así que el agua la saltó, pero ya sin fuerza, y se paró antes de llegar a las casas.",'valle:tormenta','salto,freno','','_muj -.25 21.4 170 sorpresa #solo2; _nin2 .55 21.8 185 sorpresa #solo2; _pesc 1.3 21.2 190 alivio #solo2','SIN FUERZA'),
("En todo el pueblo faltó un solo vecino, que había ido a ver su barca.",'puerto:tarde','vacio,barca','','',''),
("Y los demás todavía visitan la tumba de Wamura, para darle las gracias.",'valle:tarde','tumba1,tumba2','','_muj -.78 33.3 60 triste @9; _nin2 -1.0 33.9 60 normal @9; _pesc2 1.2 33.2 -50 alivio @9; _abu2 1.62 34.0 -50 triste @9',''),
])
