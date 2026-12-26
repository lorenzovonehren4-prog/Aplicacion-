# Fórmula viral: y23, el sismoscopio de Zhang Heng (presentado en el año 132; el temblor de Longxi se fecha en 134 o 138, por eso no se dice el año).
# Viral de referencia: «La antigua vasija que advirtió a un imperio» (Ricks Clips, 37 M). Se toman tema y ritmo; aquí va la versión de la crónica (Hou Han Shu, cap. 59).
ERA={'y23':'antigua'}
INGENIO='y23'
VOCES={'y23':'EMMMMMCMMMMMEMB'}
PAUSAS={'y23':{0:.35,1:.35,5:.3,6:.3,7:.45,11:.35,12:.2,13:.7}}
SONIDOS={'y23':{0:[('tragó','campana')],3:[('sapos','rata')],6:[('desconfiaron','murmullo')],7:[('noticia','viento')],11:[('palanca','cadena'),('cae','moneda')],12:[('puertas','puerta'),('galope','marcha')],13:[('temblado','roca')]}}
EP('y23-sismo-dragones','AÑO 132','LA VASIJA DE DRAGONES','El dragón avisó del terremoto… y nadie lo creyó 🐉',['Feng y Yu (2006), Acta Seismologica Sinica: Zhang Heng\'s seismometer and Longxi earthquake in AD 134','The China Project: China\'s Renaissance man (Zhang Heng)','Atlas Obscura: Zhang Heng Seismoscope'],[
("Este dragón escupió una bola, un sapo se la tragó, y eso sólo podía significar una cosa: ¡terremoto!",'patio:dia','gancho,susto','vaso_gancho 0 -3.5','_sab1 -1.6 1.6 20 sorpresa brazos; _sab2 1.6 1.5 -20 sorpresa brazos; _guar .1 .6 0 alarma','¡TERREMOTO!'),
("Pero en el palacio nadie había sentido nada, ni un temblorcito.",'patio:dia','calma,taza','vaso 0 -5.4 .9; cuencos 0 1.4','_sab1 -1.75 .9 40 duda; _sab2 1.8 .8 -40 duda','¿NADA?'),
("Esto pasó en China, hace casi mil novecientos años. Un astrónomo de la corte había inventado esta vasija enorme.",'patio:dia','presenta,heroe2','vaso 0 -3.5','_zh 1.45 1.4 -30 alivio señala','ZHANG HENG'),
("Tenía ocho dragones, cada uno con una bola en la boca, y debajo, ocho sapos esperando.",'patio:dia','ronda1,ronda2','vaso_salta 0 -3.5','',''),
("Cada dragón miraba hacia un lado del mundo, para señalar de dónde venía el temblor.",'patio:dia','arriba,arriba2','vaso_dir 0 -1 .8; rosa 0 -1 .82','','¿DÓNDE?'),
("Y aquel día escupió el del oeste, aunque nadie sintió nada.",'patio:dia','sapo,nadie','vaso_lento 0 -3.5','_guar -1.6 1.2 20 duda brazos; _sab3 1.55 1.4 -20 duda piensa','OESTE'),
("Los sabios de la capital desconfiaron, y pensaron que la vasija estaba rota.",'patio:dia','sabios,rota','vaso_caida 0 -3.5','_sab1 -1.6 1.8 25 burla; _sab3 0 1.1 10 duda piensa; _sab2 1.6 1.8 -25 risa señala','¿ROTA?'),
("Pasó un día, luego otro, y no llegaba ninguna noticia.",'patio:tarde','dias1,dias2','vaso_caida 0 -3.5; dias 0 0','_zh 1.35 1.8 -15 triste',''),
("¿Y cómo pudo notarlo la vasija? La original se perdió, así que aún se discute.",'corte:dia','plano,plano2','perdida 0 0','','¿QUÉ NOTÓ?'),
("Pero se cree que adentro colgaba una pesa, como una lámpara del techo.",'corte:dia','corte1,casa1','corte_quieto 0 0; casa_quieta 14 0','_tu 12.9 .3 15 normal','UNA PESA'),
("Cuando llega un temblor muy débil, tú ni lo notas, pero la lámpara se mece un poquito.",'corte:dia','casa2,casa3','casa_vibra 0 0','_tu -1.1 .3 15 normal','TIC, TAC'),
("Entonces la pesa empuja una palanca, el dragón abre la boca, ¡y cae la bola!",'corte:dia','meca1,meca2','corte_mueve 0 0','',''),
("Días después se abrieron las puertas, y entró un mensajero al galope.",'portal:tarde','puerta1,puerta2','jinete 0 0','','DÍAS DESPUÉS'),
("Traía una noticia: muy lejos, hacia el oeste, la tierra había temblado.",'patio:tarde','noticia,lejos_o','vaso_caida 0 -5.5; oeste -45 0','_mens -.1 1.8 0 alarma señala; _sab1 -1.9 .9 30 sorpresa; _sab2 1.8 .8 -30 sorpresa',''),
("El dragón tenía razón. Y cuentan que todos se quedaron con la boca abierta.",'patio:tarde','final1,final2','vaso_fin 0 -3.5','_zh -.7 -.4 -20 alivio; _sab3 1.2 -1.6 -30 sorpresa','¡TENÍA RAZÓN!'),
])
