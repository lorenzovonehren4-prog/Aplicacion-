# Modo «ingenio»: y29, la muralla de carretas de Jan Žižka (Kutná Hora, 21-22 de diciembre de 1421). Piezas en herramientas/props/y29-carretas.js
# Dato de «ciego»: perdió el segundo ojo en el sitio de Rabí, verano de 1421. La forma en círculo es la del recurso en general; en Kutná Hora la forma exacta no consta.
ERA={'y29':'medieval'}
INGENIO='y29'
VOCES={'y29':'PPPCDPPSPPPPDPP'}
PAUSAS={'y29':{0:.35,1:.45,2:.2,3:.25,4:.1,5:.2,6:.35,7:.6,8:.2,9:.2,10:.3,11:.7,12:.3,13:.4,14:.5}}
SONIDOS={'y29':{0:[('Encadenan','cadena')],3:[('chiste','risa')],4:[('cargan','marcha')],5:[('frenan','roca')],7:[('noche','noche')],9:[('Disparan','flecha'),('cadenas','cadena')],12:[('Sueltan','reja'),('disparando','disparo')]}}
EP('y29-carretas','1421','LA MURALLA CON RUEDAS','Un general CIEGO y una muralla de carretas 🛞',['Encyclopædia Britannica (1911): Žižka, John','Wikipedia: Battle of Kutná Hora; Battle of Nebovidy; Jan Žižka; Wagon fort','EBSCO Research Starters: Battle of Kutná Hora','World History Encyclopedia: Hussite Wars; Hussite Wagenburg','WarHistory.org: Hussite Wars, Warfare'],[
("Estos campesinos encadenan sus carretas en círculo, mientras un ejército de caballeros galopa hacia ellos.",'bohemia:dia','gan1,gan2','gancho 0 0','',''),
("Y el general que les da las órdenes es ciego.",'bohemia:dia','cie1,cie2','ciego_gira 0 0','_nino 1.5 .3 -40 normal señala','<span style="display:inline-block;padding-top:.24em;font-size:124px">JAN <span style="position:relative">Z<span style="position:absolute;left:0;right:0;top:-.62em;font-size:.6em;text-align:center">v</span></span>I<span style="position:relative">Z<span style="position:absolute;left:0;right:0;top:-.62em;font-size:.6em;text-align:center">v</span></span>KA</span>'),
("Estamos en Bohemia, en mil cuatrocientos veintiuno. El rey trae un ejército mucho más grande.",'bohemia:tarde','rey1,rey2','ejercito 0 0','','1421'),
("¿Y quién está enfrente? Unos campesinos, con palos y carretas. Parecía un chiste.",'bohemia:dia','cam1,cam2','granja 0 0; burlones 13 0','',''),
("Entonces los caballeros bajan las lanzas, ¡y cargan!",'bohemia:dia','car1,car2','carga 0 0','','¡A LA CARGA!','shake'),
("Pero al llegar a las tablas, los caballos se frenan en seco.",'bohemia:dia','fre1,fre2','frenazo 0 0','',''),
("Cargan otra vez, y otra más, ¡y nadie logra entrar!",'bohemia:dia','arr1,arr2','circulo_dia 0 0','','¡NADIE ENTRA!'),
("Cae la noche, y ahora el círculo está rodeado.",'bohemia_n:noche','noc1,noc2','circulo_noche 0 0','','RODEADOS'),
("¿Cómo aguantaban? Es que por dentro, cada carreta era un fuerte, con unos veinte hombres.",'corte:dia','c1,c2','corte_carreta 0 0','',''),
("Disparan por las aberturas, mientras las cadenas cierran cada hueco.",'corte:dia','tir1,cad1','corte_tiro 0 0; corte_cadena 12 0','',''),
("Es como un corral al revés: los animales se quedan afuera.",'corte:dia','cor1,cor2','corral 0 0','','AL REVÉS'),
("Pero esa muralla tenía algo que ningún castillo tiene: ruedas.",'bohemia_n:noche','rue1,rue2','fortaleza -15 -5; con_ruedas 0 0','',''),
("¡Así que sueltan las cadenas, y salen rodando y disparando por el campamento enemigo!",'bohemia_n:noche','sal1,sal2','salida 0 0','','¡FUERA!','shake'),
("Y dos semanas después, el que huía era el rey.",'bohemia:dia','huy1,huy2','huida 0 0','',''),
("¿Y tú, dónde te metes? ¿A, en la carreta, o B, en la armadura? Comenta tu letra.",'bohemia:tarde','fin1,fin1','final_ab 0 0','','¿DÓNDE?','AB=En la carreta|En la armadura'),
])
