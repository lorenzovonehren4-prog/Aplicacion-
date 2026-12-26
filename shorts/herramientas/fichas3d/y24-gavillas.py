# y24: Hamaguchi Goryo y el tsunami de Hirogawa (1854 y 1946). Fórmula de INVESTIGACION.md: acción absurda, el porqué se guarda, final sin pregunta.
ERA={'y24':'japon'}
INGENIO='y24'
# M lleva la historia (11 de 15); P entra cuando se ve la fila de fuego y en el regreso del mar, hasta el final
VOCES={'y24':'MMMMMPMMMMMMPPP'}
PAUSAS={'y24':{0:.35,1:.25,2:.2,3:.25,4:.7,5:.25,6:.2,7:.35,8:.25,9:.2,10:.3,11:.45,12:.75,13:.4,14:.6}}
SONIDOS={'y24':{0:[('fuego','llama')],2:[('mar','ola')],3:[('hogueras','quemador')],4:[('nadie','latido')],7:[('salvaron','campana')],9:[('dique','pala')],10:[('piedra','roca')],12:[('vuelve','ola')]}}
EP('y24-gavillas','1854','FUEGO CONTRA EL MAR','Casi se ahoga en un tsunami… y corrió a quemar el arroz 🔥',['Agencia Meteorológica de Japón (JMA): Inamura no Hi y dique de Hiromura (jma.go.jp, páginas 2, 4 y 7)','Museo Inamura-no-Hi no Yakata, Hirogawa (town.hirogawa.wakayama.jp)','Prefectura de Wakayama: Hamaguchi Goryo','Gobierno de Japón, Highlighting Japan (marzo de 2015): Inamura no Hi','The Watchers: soy sauce maker, 1854 tsunami and the 1946 seawall','Biblioteca Nacional de la Dieta (ndl.go.jp): Hamaguchi Goryo'],[
("Este hombre acaba de salvarse de un tsunami, y lo primero que hace es correr a prenderle fuego al arroz.",'orilla:noche','sale,prende','ola_lejos 0 0; gotas -1.5 .2 1 @-1.1; prende 7.9 -.6; antorcha 6.62 1.15 1 @1.75','_goryo -1.5 0 10 miedo tiembla #sale; _goryo 5.2 1.0 30 alarma señala','¿AL ARROZ?'),
("Encendió un montón de paja, luego otro, y otro más.",'orilla:noche','fila1,fila2','trio 7 -2','_goryo 7.35 -1.4 180 normal corre',''),
("Estamos en Japón, en mil ochocientos cincuenta y cuatro. Es de noche, y el mar está entrando en el pueblo.",'aldea:noche','aldea1,aldea2','ola_calle 0 0','','1854','shake'),
("Las casas flotan, ¿y a él se le ocurre encender hogueras?",'anegado:noche','flota1,isla','islote 14 -3','_goryo 12.95 -1.7 20 normal apunta @1.5',''),
("Es que allá abajo, en lo negro, nadie sabía hacia dónde correr.",'anegado:noche','perdidos,perdidos2','farol_apaga .14 1.3 .62 @.75','_madre -.55 .2 25 miedo; _hijo .95 .9 -20 miedo; _viejo 1.9 -1.6 -50 alarma; _pesca -1.95 -1.5 -40 alarma tapa','¿HACIA DÓNDE?'),
("Y entonces la vieron: una fila de fuego que subía hasta el santuario.",'ladera:noche','caras,subida','fila_fuego 0 0','_madre -.95 5 180 sorpresa; _hijo .25 5.6 180 alivio; _pesca 1.45 4.8 180 sorpresa señala',''),
("Era como las lucecitas del suelo en un cine a oscuras.",'nada:noche','pasillo,pasillo2','cine_fuego 0 0','','POR AQUÍ'),
("Esa noche se salvaron más de nueve de cada diez personas.",'santuario:noche','santo1,santo2','faroles 0 -1.2','_madre -1.3 .8 15 alivio; _hijo -.1 1.4 0 risa salta; _pesca 1.35 .7 -15 alivio brazos; _viejo 2.3 -1.2 -20 alivio; _goryo -2.4 -1.3 20 alivio','9 DE CADA 10'),
("El cuento dice que quemó toda su cosecha, pero lo que pasó de verdad es mejor.",'estudio:sala','libro1,libro2','cuento 0 0','','ES UN CUENTO'),
("Goryo vendía salsa de soja, y con ese dinero levantó un dique frente al mar.",'costa:dia','paga,obra','barriles -2.05 -1.1; monedas 0 0; dique_sube 0 -17 2','_goryo2 -.75 .3 20 alivio señala; _peon 1.6 .4 -25 alivio; _peona 1.6 -7.2 200 normal; _peon -1.7 -7.4 160 normal','CON SALSA DE SOJA'),
("Primero estaba el viejo muro de piedra, después venían los pinos, y detrás, cinco metros de tierra.",'costa:dia','capas1,capas2','dique_capas 0 0','',''),
("Pero murió sin verlo frenar un tsunami.",'costa:tarde','cima,cima2','dique 0 0 2.4; sombrero .7 1.4 1 @7.7','_goryo3 .7 .2 195 normal @7.7 #marcha',''),
("Hasta que en mil novecientos cuarenta y seis, antes del amanecer, el mar vuelve.",'costa:noche','duerme,viene','dique_viene 0 0 2.4','','1946','shake'),
("Fuera del dique hubo muertos, pero detrás, la mayor parte del pueblo quedó a salvo.",'costa:noche','choca,abrigo','dique_choca 0 0','','','shake'),
("Noventa y dos años después, Goryo los había salvado otra vez.",'costa:tarde','amanece,amanece2','dique_luces 0 0 2.4','_nina2 -.55 3.2 170 normal @7.7; _madre2 1.1 2.8 190 alivio @7.7',''),
])
