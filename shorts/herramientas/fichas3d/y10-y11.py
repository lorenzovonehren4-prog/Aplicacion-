# Modo «ingenio» (ver y01-y05.py). Piezas en herramientas/props/<id>.js
# y10: la carta de Guericke (1657) habla de 12 caballos; la versión de su libro y la más citada, de 16 (ocho por lado). Magdeburgo, 1657: Museo Galileo, DESY y Knapp (2020). En Ratisbona (1654) mostró su bomba.
ERA={'y10':'moderna','y11':'xix'}
INGENIO='y10 y11'
EP('y10-magdeburgo','GUERICKE','LA BOLA IMPOSIBLE','16 caballos contra una bola vacía… y ganó la bola 🐴',['Museo Galileo: Magdeburg hemispheres','DESY: The hemispheres of Magdeburg','Knapp (2020), Vakuum in Forschung und Praxis: Guerickes Versuch','Jousten (Wiley-VCH): The History of Vacuum Science'],[
("Dieciséis caballos tiran de una bola vacía para abrirla. Y no pueden.",'prado:dia','bola,todos','tiro_fuerte 0 0','_mozo 2.2 -2.6 -30 alarma brazos; _mozo2 -2.1 -2.7 30 alarma tapa','¡NO SE ABRE!','shake'),
("Eran dos medias esferas de cobre. Sin cerrojo ni pegamento.",'taller:sala','mesa1,mesa2','medias_junta 0 0','','¿TRUCO?'),
("El alcalde de Magdeburgo, Otto von Guericke, quería fabricar… nada.",'prado:dia','otto1,otto2','','_otto 0 0 0 alivio saluda','GUERICKE'),
("Un hueco sin aire. Muchos sabios decían que era imposible.",'taller:sala','sabios1,sabios2','frasco 0 .5 .8','_sabio -1.55 -.4 35 alivio señala; _sabio2 1.55 -.4 -35 duda tapa','¿FABRICAR NADA?'),
("Primero, probó a vaciar un barril de agua. El aire se coló por la madera.",'taller:sala','bar1,bar2','barril_fuga 0 0','_otto -2 -.9 40 duda piensa','FALLO 1'),
("Después, una esfera de cobre. ¡Crac! Se arrugó, como una lata pisada.",'taller:sala','bar1,bar2','esfera_crac 0 0','_otto -2 -.9 40 alarma tapa','FALLO 2','shake'),
("Así que hizo dos mitades más gruesas, y sacó el aire.",'taller:sala','bar1,bar2','bombea 0 0','_otto -2 -.9 40 alivio señala',''),
("En mil seiscientos cincuenta y siete, enganchó los caballos. Ocho por lado.",'prado:dia','fila,todos2','tiro_calma 0 0','_otto 0 2.2 0 alivio saluda','1657'),
("Tiraban, resoplaban… ¡y nada!",'prado:dia','cab1,bola2','tiro_fuerte 0 0','_mozo 2.2 -2.6 -30 alarma brazos','',''),
("¿El secreto? El aire siempre empuja. Con aire dentro, se compensa.",'corte:dia','c1,c2','corte_equilibrio 0 0','','EL AIRE EMPUJA'),
("Pero si la vacías, dentro ya casi nada empuja.",'corte:dia','c2,c1','corte_vacia 0 0','','SIN AIRE'),
("Y fuera, el aire aprieta con unas dos toneladas.",'corte:dia','c3,c3b','corte_pesa 0 0','','2 TONELADAS'),
("Luego abrió la válvula. El aire volvió a entrar…",'corte:dia','c2,c1','corte_abre 0 0','','LA VÁLVULA'),
("y entonces, hasta un niño podía separarlas.",'prado:dia','nin1,nin2','medias_nino 0 0','_nino 1.75 .2 -90 alivio #tira; _mozo -2.3 -1.6 40 sorpresa tapa; _otto 2.6 -2 -25 alivio saluda',''),
("¿Qué le engancharías? ¿A, un tractor, o B, dos elefantes? Comenta tu letra.",'prado:dia','final,final','tiro_calma 0 0','_otto 0 1.7 0 alivio saluda','¿QUÉ USARÍAS?','AB=Un tractor|Dos elefantes'),
])
EP('y11-freno-aire','WESTINGHOUSE','EL FRENO DE AIRE','Se rompe el freno… y el tren se para solo 🚂',['ASME Landmark 273: Westinghouse Automatic Air Brake','Wabtec: Mission, Stop a Train','ExplorePAHistory: George Westinghouse','Wikipedia: Railway air brake'],[
("Se rompe la manguera del freno… y el tren se para solo.",'via:dia','mang,frena','tren_manguera 0 0','','¡SE ROMPIÓ!','shake'),
("¿No debería quedarse sin frenos?",'via:dia','maq1,maq2','loco_marcha 0 0','_maq -2.15 .7 25 alarma brazos @1.9',''),
("Durante años, para frenar, unos hombres corrían por los techos,",'via:dia','techo1,techo2','tren_carga 0 0','_fren -1.6 0 90 alarma corre @4.95 #salto; _fren2 -6.2 0 90 alarma corre @4.95','LOS GUARDAFRENOS'),
("girando una rueda en cada vagón. Con lluvia, y en marcha.",'via:tormenta','rueda1,rueda2','tren_carga 0 0','_fren -1.95 0 90 alarma señala @4.95',''),
("Un oficio tranquilo, vamos.",'via:tormenta','techo3,techo3','tren_carga 0 0','_fren2 -2.6 0 0 alarma brazos @4.95 #resbala',''),
("En mil ochocientos sesenta y nueve, George Westinghouse propuso frenar con aire.",'via:dia','geo1,geo2','loco_quieta -1.2 -3.4','_geo .4 0 0 alivio saluda','1869'),
("Se cuenta que, en el primer viaje, había un carro cruzado en la vía. Paró a unos pasos.",'via_fija:dia','carro1,carro2','tren_llega 0 0; carro 5 0','_carretero 5.2 2.4 -60 alarma brazos','¡EL CARRO!','shake'),
("Pero tenía trampa. Para apretar las ruedas, había que mandar aire por un tubo.",'corte:dia','d1,d2','directo_frena 0 0','','EL DE 1869'),
("¿Y si el tubo se rompía? Adiós, frenos.",'corte:dia','d1,d2','directo_roto 0 0','','SIN FRENOS'),
("Tres años después, le dio la vuelta: cada vagón, con su propio depósito de aire.",'corte:dia','d1,d2','auto_carga 0 0','','EL DE 1872'),
("El tubo va siempre lleno, y mientras empuja, una válvula deja las ruedas libres.",'corte:dia','d2,d1','auto_libre 0 0','','LLENO = LIBRE'),
("Si el aire se escapa, la válvula baja, y el depósito aprieta el freno.",'corte:dia','d1,d2','auto_frena 0 0','','VACÍO = FRENO','shake'),
("¿Manguera rota? Frena. ¿Vagón suelto? También frena.",'via:dia','suelto1,suelto2','tren_suelto 0 0','','¡SOLO!'),
("Más de un siglo después, los trenes aún usan esa idea.",'via:tarde','mod1,mod2','tren_moderno 0 0','',''),
("¿Qué trabajo eliges? ¿A, maquinista, o B, correr por los techos? Comenta tu letra.",'via:dia','final,final','tren_carga 0 0','_fren -2.4 0 40 alivio saluda @4.95','¿CUÁL ELIGES?','AB=Maquinista|Correr por los techos'),
])
