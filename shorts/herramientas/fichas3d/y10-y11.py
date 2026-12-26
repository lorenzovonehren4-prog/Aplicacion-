# Modo «ingenio» (ver y01-y05.py). Piezas en herramientas/props/<id>.js
# y10: la carta de Guericke (1657) habla de 12 caballos; la versión de su libro y la más citada, de 16 (ocho por lado). Magdeburgo, 1657: Museo Galileo, DESY y Knapp (2020). En Ratisbona (1654) mostró su bomba.
ERA={'y10':'moderna','y11':'xix'}
INGENIO='y10 y11'
EP('y10-magdeburgo','GUERICKE','LA BOLA IMPOSIBLE','16 caballos contra una bola vacía… y ganó la bola 🐴',['Museo Galileo: Magdeburg hemispheres','DESY: The hemispheres of Magdeburg','Knapp (2020), Vakuum in Forschung und Praxis: Guerickes Versuch','Jousten (Wiley-VCH): The History of Vacuum Science'],[
("Dieciséis caballos están tirando de esta bola para abrirla, y no pueden. Y eso que está vacía.",'prado:dia','bola,todos','tiro_fuerte 0 0','_mozo 2.2 -2.6 -30 alarma brazos; _mozo2 -2.1 -2.7 30 alarma tapa','¡NO SE ABRE!','shake'),
("Eran dos medias esferas de cobre, sin cerrojo y sin pegamento.",'taller:sala','mesa1,mesa2','medias_junta 0 0','','¿TRUCO?'),
("Todo empezó porque el alcalde de Magdeburgo, Otto von Guericke, quería fabricar… nada.",'prado:dia','otto1,otto2','','_otto 0 0 0 alivio saluda','GUERICKE'),
("O sea, un hueco sin aire. Y muchos sabios decían que eso era imposible.",'taller:sala','sabios1,sabios2','frasco 0 .5 .8','_sabio -1.55 -.4 35 alivio señala; _sabio2 1.55 -.4 -35 duda tapa','¿FABRICAR NADA?'),
("Primero probó a vaciar un barril de agua, pero el aire se colaba por la madera.",'taller:sala','bar1,bar2','barril_fuga 0 0','_otto -2 -.9 40 duda piensa','FALLO 1'),
("Después probó con una esfera de cobre, y ¡crac!, se arrugó como una lata pisada.",'taller:sala','bar1,bar2','esfera_crac 0 0','_otto -2 -.9 40 alarma tapa','FALLO 2','shake'),
("Así que hizo dos mitades más gruesas, las juntó, y les sacó el aire.",'taller:sala','bar1,bar2','bombea 0 0','_otto -2 -.9 40 alivio señala',''),
("Y en mil seiscientos cincuenta y siete enganchó los caballos, ocho por cada lado.",'prado:dia','fila,todos2','tiro_calma 0 0','_otto 0 2.2 0 alivio saluda','1657'),
("Tiraban, resoplaban… ¡y nada!",'prado:dia','cab1,bola2','tiro_fuerte 0 0','_mozo 2.2 -2.6 -30 alarma brazos','',''),
("¿Cuál es el secreto? Que el aire siempre está empujando. Si la bola tiene aire dentro, se compensa.",'corte:dia','c1,c2','corte_equilibrio 0 0','','EL AIRE EMPUJA'),
("Pero si la vacías, por dentro ya casi nada empuja.",'corte:dia','c2,c1','corte_vacia 0 0','','SIN AIRE'),
("Y por fuera, el aire la aprieta con unas dos toneladas.",'corte:dia','c3,c3b','corte_pesa 0 0','','2 TONELADAS'),
("Luego abrió la válvula, y el aire volvió a entrar…",'corte:dia','c2,c1','corte_abre 0 0','','LA VÁLVULA'),
("y entonces, hasta un niño podía separarlas.",'prado:dia','nin1,nin2','medias_nino 0 0','_nino 1.75 .2 -90 alivio #tira; _mozo -2.3 -1.6 40 sorpresa tapa; _otto 2.6 -2 -25 alivio saluda',''),
("¿Y tú, qué le engancharías? ¿A, un tractor, o B, dos elefantes? Comenta tu letra.",'prado:dia','final,final','tiro_calma 0 0','_otto 0 1.7 0 alivio saluda','¿QUÉ USARÍAS?','AB=Un tractor|Dos elefantes'),
])
EP('y11-freno-aire','WESTINGHOUSE','EL FRENO DE AIRE','Se rompe el freno… y el tren se para solo 🚂',['ASME Landmark 273: Westinghouse Automatic Air Brake','Wabtec: Mission, Stop a Train','ExplorePAHistory: George Westinghouse','Wikipedia: Railway air brake'],[
("A este tren se le acaba de romper la manguera del freno… y el tren se para solo.",'via:dia','mang,frena','tren_manguera 0 0','','¡SE ROMPIÓ!','shake'),
("¿Pero no debería quedarse sin frenos?",'via:dia','maq1,maq2','loco_marcha 0 0','_maq -2.15 .7 25 alarma brazos @1.9',''),
("Mira, durante años, para frenar un tren, unos hombres tenían que correr por los techos,",'via:dia','techo1,techo2','tren_carga 0 0','_fren -1.6 0 90 alarma corre @4.95 #salto; _fren2 -6.2 0 90 alarma corre @4.95','LOS GUARDAFRENOS'),
("girando una rueda en cada vagón. Con lluvia, y con el tren en marcha.",'via:tormenta','rueda1,rueda2','tren_carga 0 0','_fren -1.95 0 90 alarma señala @4.95',''),
("Un trabajo tranquilo, vamos.",'via:tormenta','techo3,techo3','tren_carga 0 0','_fren2 -2.6 0 0 alarma brazos @4.95 #resbala',''),
("Entonces, en mil ochocientos sesenta y nueve, George Westinghouse propuso frenar con aire.",'via:dia','geo1,geo2','loco_quieta -1.2 -3.4','_geo .4 0 0 alivio saluda','1869'),
("Se cuenta que en el primer viaje había un carro cruzado en la vía, y el tren paró a unos pasos.",'via_fija:dia','carro1,carro2','tren_llega 0 0; carro 5 0','_carretero 5.2 2.4 -60 alarma brazos','¡EL CARRO!','shake'),
("Pero tenía una trampa: para apretar las ruedas, había que mandar aire por un tubo.",'corte:dia','d1,d2','directo_frena 0 0','','EL DE 1869'),
("¿Y si el tubo se rompía? Te quedabas sin frenos.",'corte:dia','d1,d2','directo_roto 0 0','','SIN FRENOS'),
("Así que tres años después le dio la vuelta a la idea: puso en cada vagón su propio depósito de aire.",'corte:dia','d1,d2','auto_carga 0 0','','EL DE 1872'),
("Ahora el tubo va siempre lleno, y mientras empuja, una válvula deja las ruedas libres.",'corte:dia','d2,d1','auto_libre 0 0','','LLENO = LIBRE'),
("Pero si el aire se escapa, la válvula baja, y el depósito aprieta el freno.",'corte:dia','d1,d2','auto_frena 0 0','','VACÍO = FRENO','shake'),
("¿Se rompe la manguera? Frena. ¿Se suelta un vagón? También frena.",'via:dia','suelto1,suelto2','tren_suelto 0 0','','¡SOLO!'),
("Y más de un siglo después, los trenes todavía usan esa idea.",'via:tarde','mod1,mod2','tren_moderno 0 0','',''),
("¿Y tú, qué trabajo eliges? ¿A, maquinista, o B, correr por los techos? Comenta tu letra.",'via:dia','final,final','tren_carga 0 0','_fren -2.4 0 40 alivio saluda @4.95','¿CUÁL ELIGES?','AB=Maquinista|Correr por los techos'),
])
