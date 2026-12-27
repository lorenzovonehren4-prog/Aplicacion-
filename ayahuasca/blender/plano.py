# genera plano.json con la distribución explicada por el usuario (dibujo + fotos)
import json, math
D=lambda en,t='puerta',w=1.2,h=3.1,z=0,**k: dict(en=en,w=w,h=h,z=z,tipo=t,**k)
def cu(id,nombre,corto,caja,z,ir,texto,mira=0,**k): return dict(id=id,nombre=nombre,corto=corto,caja=caja,z=z,ir=ir,mira=mira,texto=texto,**k)
cuartos=[
 cu('jardin','Jardín y escaleras','Jardín',[-14.2,-16,14.2,-2.75],[-2.4,4.6],[0,-12.6,0],'Dos escaleras curvas suben desde el jardín hasta la galería de la casona.',.06,aire=1),
 cu('galeria','Galería de entrada','Galería',[-4.75,-2.75,4.75,0],[0,4.3],[3.9,-2.2,58],'Al terminar de subir hay dos asientos y una paredcita. A la izquierda está el cuarto trepador; a la derecha, la entrada al salón de las vitrinas.',0),
 cu('trepador','Cuarto trepador','Trepador',[-10.75,-2.75,-4.75,3.2],[0,4.3],[-7.45,1.95,150],'El sofá morado trepa por la pared. Alrededor, el cuarto pasa del fucsia al terracota.',0),
 cu('palos','Salón de los palos','Palos',[-10.75,3.2,-4.75,11.47],[0,4.3],[-7.75,9.8,180],'Mitad verde y mitad azul. Una división de palos ondulados deja ver el cuarto trepador.',0),
 cu('vitrinas','Salón de las vitrinas','Vitrinas',[-4.75,0,4.75,5.2],[0,4.3],[-3.2,2.6,-90],'A un lado, veinticuatro vitrinas con pompones, semillas, sifones, tejidos y santos. Al otro, una pared entera de periódicos.',0),
 cu('barra','Barra central','Barra',[-4.75,5.2,4.75,14.6],[0,7.6],[3.7,6,38],'El corazón de la casa: una barra cuadrada bajo flecos de todos los colores, en un salón de doble altura con ventanas redondas.',.1),
 cu('botellas','Salón de las botellas','Botellas',[-4.75,14.6,4.75,19.9],[0,4.3],[3.05,17.25,90],'Ciento sesenta y ocho garrafones a contraluz, del morado al azul. Enfrente, frascos con telas de colores. Afuera está el balcón.',.02),
 cu('pasocina','Pasillo de la cocina','Pasillo',[-14.2,11.47,-4.75,14.8],[0,4.3],[-5.6,13.1,72],'Sale de la barra. A la derecha está la puerta de la cocina.',0,paso=1),
 cu('cocina','Cocina','Cocina',[-14.2,14.8,-4.75,22.2],[0,4.3],[-5.6,16.5,52],'Está escondida: se entra por el pasillo que sale de la barra, a la derecha. Por ahora es imaginada, porque faltan sus fotos.',-.08),
 cu('pasmasc','Pasillo de las máscaras','Pasillo',[4.75,11.3,12.6,14.6],[0,4.3],[5.6,12.8,-62],'Sale de la barra por la puerta de la izquierda y lleva al cuarto de las máscaras.',0,paso=1),
 cu('mascaras','Cuarto de las máscaras','Máscaras',[4.75,14.6,12.6,22.2],[0,4.3],[7.9,15.4,-8],'Seis máscaras sobre paredes negras, dos por pared, cada una encima de sus asientos. La del marco amarillo es provisional: falta su foto.',.04),
 cu('balcon','Balcón','Balcón',[-4.75,19.9,4.75,22.2],[0,4.3],[3.4,20.5,62],'El balcón de madera calada, con sus mesitas, mira hacia el patio de abajo.',-.12,aire=1),
 cu('tienda','Tienda','Tienda',[-14.2,9,-10.75,11.47],[0,4.3],[-12.4,10.2,90],'Vacía por ahora: faltan las fotos.',0,vacio=1),
 cu('deposito','Depósito de la tienda','Depósito',[-14.2,6.9,-10.75,9],[0,4.3],[-12.5,8.1,180],'Vacío por ahora: faltan las fotos.',0,vacio=1),
 cu('bar','Entrada al bar','Bar',[4.75,5.2,12.6,11.3],[0,4.3],[6,8.2,-90],'Es la puerta de la derecha. Vacía por ahora: faltan las fotos.',0,vacio=1),
 cu('asientos','Asientos del bar','Asientos',[4.75,-2.75,12.6,5.2],[0,4.3],[8.7,4.2,180],'Vacíos por ahora: faltan las fotos.',0,vacio=1),
 cu('patio','Patio de abajo','Patio',[-14.2,22.2,12.6,31],[-2.4,4.6],None,'',0,aire=1)]
m=lambda q,de,a,alto,*v,**k: dict(de=de,a=a,z=0,alto=alto,vanos=list(v),**k)
muros=[
 m('',[-10.75,-2.75],[-4.75,-2.75],4.3,D(3,'balcon',1.5)), m('',[-10.75,-2.75],[-10.75,11.47],4.3,D(2.7,'ventana',1.5,2.55,.6),D(12.95,'paso',1.4)),
 m('',[-4.75,-2.75],[-4.75,5.2],4.3,D(1.35)), m('',[-4.75,5.2],[-4.75,14.6],7.6,D(4.7),D(7.55),D(1.9,'oculo',.96,.96,5.4),D(4.7,'oculo',.96,.96,5.4),D(7.5,'oculo',.96,.96,5.4)),
 m('',[-10.75,3.2],[-4.75,3.2],4.3,D(3,'paso',1.25,3.4,0,forma='palos',ancho=5.3,alfeizar=.95)),
 m('',[-4.75,0],[4.75,0],4.3,D(1.35),D(4.75,'ventana',1.7,2.25,.85,abierta=1),D(8.15)),
 m('',[-4.75,5.2],[4.75,5.2],7.6,D(1.35),D(4.75,'ventana',1.7,2.25,.85,abierta=1),D(8.15),D(1.9,'oculo',.96,.96,5.4),D(4.75,'oculo',.96,.96,5.4),D(7.6,'oculo',.96,.96,5.4)),
 m('',[4.75,0],[4.75,5.2],4.3), m('',[4.75,5.2],[4.75,14.6],7.6,D(1.85),D(7.55),D(1.9,'oculo',.96,.96,5.4),D(4.7,'oculo',.96,.96,5.4),D(7.5,'oculo',.96,.96,5.4)),
 m('',[-4.75,14.6],[4.75,14.6],7.6,D(1.7,'puerta',1.5),D(4.75,'ventana',1.7,2.25,.85,abierta=1),D(7.8,'puerta',1.5),D(1.9,'oculo',.96,.96,5.4),D(4.75,'oculo',.96,.96,5.4),D(7.6,'oculo',.96,.96,5.4)),
 m('',[-14.2,14.8],[-4.75,14.8],4.3,D(8.05)), m('',[-14.2,14.8],[-14.2,22.2],4.3), m('',[-4.75,14.6],[-4.75,22.2],4.3), m('',[-14.2,22.2],[-4.75,22.2],4.3,D(7.75,'ventana',1.4,2.1,1.12)),
 m('',[-4.75,19.9],[4.75,19.9],4.3,D(1.4),D(4.75,'ventana',1.5,2.3,.85),D(8.1)),
 m('',[-14.2,6.9],[-14.2,14.8],4.3), m('',[-14.2,6.9],[-10.75,6.9],4.3), m('',[-14.2,11.47],[-4.75,11.47],4.3), m('',[-14.2,9],[-10.75,9],4.3,D(1.72,'paso',1.1)), m('',[12.6,-2.75],[12.6,14.6],4.3), m('',[4.75,-2.75],[12.6,-2.75],4.3,D(3.95,'balcon',1.5)), m('',[4.75,-2.75],[4.75,0],4.3), m('',[4.75,5.2],[12.6,5.2],4.3,D(3.95,'paso',3.2,3.2)),
 m('',[4.75,11.3],[12.6,11.3],4.3), m('',[4.75,14.6],[4.75,22.2],4.3,D(6.5,'puerta',.95)), m('',[4.75,22.2],[12.6,22.2],4.3,D(4.4,'ventana',1.4,2.55,.6)), m('',[12.6,14.6],[12.6,22.2],4.3,D(4.9,'ventana',1.2,2.55,.6)), m('',[4.75,14.6],[12.6,14.6],4.3,D(3.25,'puerta',1.5))]
mb=[]
def pon(t,q,x,y,g=0,**k): mb.append(dict(t=t,q=q,en=[x,y],giro=g,**k))
def puffs(q,x0,y0,dx,dy,cs,t='cubo',**k):
  for i,c in enumerate(cs): pon(t,q,round(x0+dx*i,2),round(y0+dy*i,2),0 if dx else 90,tela=c,r=.2,**k)
# trepador: fucsia y terracota, muebles dorados
pon('trepador','trepador',-10.5,.2,90,tela='#5a1f45',marco='oro',asiento='Sofá trepador',ojo=1.2,ve=-90,dx=.55)
for y in (-1.4,.15,1.65): pon('mesa','trepador',-9.2,y,90,color='oro',r=.3)
puffs('trepador',-8.55,-1.6,0,.46,['#a3215f','#b0245a']); puffs('trepador',-8.55,-.1,0,.46,['#4a1d40','#5b2250']); puffs('trepador',-8.55,1.35,0,.46,['#b8263f','#c02a45'])
pon('sofa','trepador',-5,1.25,-90,w=2.15,tela='#a8481f',marco='oro',asiento='Sofá terracota',ve=90)
for y in (.8,1.7): pon('mesa','trepador',-6.12,y,90,color='oro',r=.3)
puffs('trepador',-6.78,.8,0,.5,['#6d1f33','#9a3b22','#d1712a']); pon('silla','trepador',-5.95,2.4,0,tela='#d47a26',marco='oro',r=.25); pon('tina','trepador',-6.1,-.2,180,tela='#6b1a22',marco='oro',r=.3)
# palos: verde y azul, muebles plateados
pon('sofa','palos',-5,6.25,-90,w=2.15,tela='#1f6b4c',marco='plata',asiento='Sofá verde',ve=90)
for y in (5.8,6.7): pon('mesa','palos',-6.12,y,90,color='plata',r=.3)
puffs('palos',-6.78,5.75,0,.5,['#2f7a55','#14564d','#6e7a35']); pon('tina','palos',-6.1,4.7,180,tela='#2f6b35',marco='plata',r=.3); pon('silla','palos',-6,7.5,0,tela='#5c7a3a',marco='plata',r=.25)
pon('sofa','palos',-10.5,6.25,90,w=2.15,tela='#1c2f78',marco='plata',asiento='Sofá azul',ve=-90)
for y in (5.8,6.7): pon('mesa','palos',-9.38,y,90,color='plata',r=.3)
puffs('palos',-8.72,5.75,0,.5,['#1f3f7d','#22509a','#2f7186']); pon('silla','palos',-9.4,4.7,180,tela='#2f6c80',marco='plata',r=.25); pon('silla','palos',-9.4,7.75,0,tela='#2f5f90',marco='plata',r=.25)
# vitrinas y periódicos: cuero naranja y butacas negras
for s,sx in ((1,1.25),(-1,-1.25)):
  pon('cuero','vitrinas',sx,.27,180,w=2.15,asiento='Sofá de cuero, '+('junto a las vitrinas' if s>0 else 'junto a los periódicos'),ve=0); pon('cuero','vitrinas',sx,4.93,0,w=2.15)
  for y in (1.5,3.7):
    for d in (-.45,.45): pon('mesa','vitrinas',sx+d,y,0,color='gris',r=.3)
    pon('ala','vitrinas',s*2.75,y,-90*s,tela='#17171a',marco='negroBrillo',r=.36,**({'asiento':'Butaca negra frente a '+('los periódicos' if s>0 else 'las vitrinas'),'ve':90*s} if y<2 else {}))
  for y in (2.13,3.07): puffs('vitrinas',sx-.5,y,.5,0,['#17171a']*3,liso=1)
# barra
for i in range(4):
  for x,y,g in ((-1.35+.9*i,7.5,0),(-1.35+.9*i,12.3,180),(-2.4,8.55+.9*i,-90),(2.4,8.55+.9*i,90)): pon('banco','barra',round(x,2),round(y,2),g,r=.2,**({'asiento':'Banco de la barra','ve':0,'ojo':1.35} if (i==1 and y==7.5) else {}))
# botellas y frascos. Cada puff copia uno de las fotos: tapa, costado, ribete (vivo) y adorno
def pf(q,x,y,g,tapa,lado,vivo,adorno,pata,**k): pon('puff',q,x,y,g,tapa=tapa,lado=lado,vivo=vivo,adorno=adorno,pata=pata,r=.2,**k)
pon('sofa','botellas',0,19.62,0,w=2.3,tela='#3aa9bd',marco='lima',asiento='Sofá turquesa',ve=150); pon('sofa','botellas',0,14.88,180,w=2.3,tela='#c41e5c',marco='naranja',asiento='Sofá fucsia',ve=30)
for y in (18.4,16.1):
  for d in (-.45,.45): pon('mesa','botellas',d,y,0,color='miel',r=.3)
pon('ala','botellas',1.55,18.4,-90,tela='#1b2a63',marco='turquesa',r=.36,asiento='Butaca azul frente a las botellas',ve=90); pon('tina','botellas',-1.55,18.4,90,tela='#c9b51e',marco='turquesa',r=.3); pon('ala','botellas',-1.55,16.1,90,tela='#c4501c',marco='morado',r=.36); pon('tina','botellas',1.55,16.1,-90,tela='#5b1f50',marco='rosa',r=.3)
AM,TU,AZ,MO,RO,NA='#d6cb1c','#45b3d0','#1f449c','#6a2c66','#cf2d6e','#d4551c'
for i,(a,b,c,d,p,k) in enumerate(((AM,AM,'#2f9a78','medallon','lima',dict(tejido='andinoM')),('andinoM','andinoM',AM,'','miel',{}),(TU,TU,'#7fd0e2','banda','turquesa',dict(tejido='andinoA')),(AZ,AZ,'#5fc3de','puntos','turquesa',dict(tejido='andinoA')))): pf('botellas',round(-.78+.52*i,2),17.72,0,a,b,c,d,p,**k)
for i,(a,b,c,d,p,k) in enumerate(((MO,MO,MO,'banda','rosa',dict(tejido='andinoR',corre=.1)),(RO,'andinoR','#e2609a','medallon','rosa',dict(tejido='andinoR')),(RO,RO,'#e2609a','puntos','rosa',dict(tejido='andinoR')),('andinoN',NA,NA,'','naranja',{}))): pf('botellas',round(-.78+.52*i,2),16.82,0,a,b,c,d,p,**k)
# máscaras: blanco y negro. Un juego de asientos debajo de cada máscara
NG='#17171a'
def zona(x,y,g,w,vivo,cs,asiento,ve,mesas,**k):   # sofá contra la pared, mesas y puffs al frente
  c,n=round(math.cos(math.radians(g))),round(math.sin(math.radians(g))); f=lambda u,v:(round(x+c*u-n*v,2),round(y+n*u+c*v,2))
  pon('sofa','mascaras',x,y,g,w=w,tela='#141416',marco='blancoM',vivo=vivo,asiento=asiento,ve=ve)
  for u in mesas: pon('mesa','mascaras',*f(u,-1.14),g,color='blancoM',lisa=1,r=.3)
  for i,(tapa,lado,viv,ador,k2) in enumerate(cs): pf('mascaras',*f((i-(len(cs)-1)/2)*.54,-1.8),g,tapa,lado,viv,ador,'negroM',**k2)
pa=lambda c,b=None: ('parche',dict(c1=b or c,**({'c2':c} if b else {})))   # parche de un color, o cuadro b con otro c adentro
zona(5.01,16.5,90,1.5,'#3aa9c9',[('#35a7bd',NG,'#9ad8dc',*pa('#d8d23a',NG)),('#1d4f8e',NG,'#4ab8d8',*pa('#4ab8d8',NG))],'Sofá bajo la máscara azul',-90,[0])
zona(5.01,18.75,90,1.9,'#e0662a',[(NG,'#d8d42a','#4ac4d8',*pa('#4ac4d8')),(NG,'#1d3f8e','#4ac4d8',*pa('#4ac4d8')),(NG,NG,'#4ac4d8','puntos',dict(tejido='andinoA',vivo2='#4ac4d8'))],'Sofá bajo la máscara verde',-90,[-.45,.45])
zona(12.35,17.75,-90,1.9,'#c8246e',[(NG,NG,'#d84aa0','puntos',dict(tejido='andinoR',vivo2='#d84aa0')),(NG,'#d4186f','#e8a05a',*pa('#e8923a')),(NG,'#e0641c','#d8187a',*pa('#d84a9a'))],'Sofá bajo la máscara naranja',90,[-.45,.45])
zona(12.35,15.8,-90,1.6,'#3aa9c9',[('#d83a8c',NG,'#e8923a',*pa('#e8923a',NG)),('#dd4a22',NG,'#d8187a',*pa('#e04a9a',NG))],'Sofá bajo la máscara amarilla',90,[0])
pon('sofa','mascaras',6.95,21.95,0,w=1.4,tela='#141416',marco='blancoM',vivo='#d42a22',asiento='Sofá bajo la máscara roja',ve=180); pon('mesa','mascaras',8.05,21.35,90,color='blancoM',lisa=1,r=.3)
pon('silla','mascaras',11.15,18.95,0,tela='#17171a',marco='blancoM',franja='andinoR',r=.25); pon('silla','mascaras',11.15,16.86,180,tela='#17171a',marco='blancoM',franja='andinoR',r=.2); pon('silla','mascaras',9.85,20.75,90,tela='#17171a',marco='blancoM',franja='andinoA',r=.25)
pon('esquinero','mascaras',12.35,21.95,0,asiento='Esquinero bajo la máscara morada',ve=165); pon('mesa','mascaras',11,20.62,0,color='blancoM',r=.3)
for x,t,l,(ad,k2) in ((10.55,'#8a46b0',NG,pa('#e0357f',NG)),(11.1,NG,'#5b2a80',pa('#e0357f','#b06ad0')),(11.65,'#8a46b0',NG,pa('#e0357f',NG))): pf('mascaras',x,19.95,0,t,l,'#e0357f',ad,'negroM',**k2)
# galería, balcón
pon('tina','galeria',-.75,-.62,0,tela='#8c1f2c',marco='nogal',r=.32); pon('tina','galeria',.75,-.62,0,tela='#8c1f2c',marco='nogal',r=.32,asiento='Asiento de la galería',ve=180)
for x,y in ((-3.3,21.25),(-1,21.25),(1.3,21.25)):
  pon('redonda','balcon',x,y,0,r=.35); pon('tijera','balcon',x-.62,y,90,r=.22); pon('tijera','balcon',x+.62,y,-90,r=.22,**({'asiento':'Mesa del balcón','ve':20} if x==-1 else {}))
plantas=[['galeria',-4.3,-.65,0],['galeria',4.3,-.65,0],['pasocina',-13.6,12.1,0],['pasocina',-13.6,14.2,0],['pasmasc',12,11.9,0],['pasmasc',12,14,0],['balcon',2.75,21.75,0],['balcon',-4.25,20.45,0]]+[['patio',x,y,-2.4] for x,y in ((-12,29.6),(-6,30),(1,29.8),(7,30),(11.5,28))]+[['jardin',x,y,-2.4] for x,y in ((-4.2,-3.6),(4.2,-3.6),(-8,-3.7),(9,-4),(-12,-6))]
# dos por pared, cada una centrada sobre su sofá. En el video: balcón (roja, ventana, morada), lado del bar (naranja y un foco sin máscara: ahí va la provisional) y lado de las botellas (azul, verde)
mascaras=[['m0',6.95,21.97,0],['m1',11.35,21.97,0],['m2',12.37,17.75,-90],['m5',12.37,15.8,-90],['m4',4.98,16.5,90],['m3',4.98,18.75,90]]
S=[0,-6,2.2,3.7]
seg=[]
for s in (-1,1):
  for r in (S[2],S[3]):
    for i in range(6):
      p=[]
      for k in (i,i+1): a=math.radians(90+s*(150-20*k)); p.append([round(S[0]-0+r*math.cos(a),3),round(S[1]+r*math.sin(a),3)])
      seg.append(dict(de=p[0],a=p[1],z=round(-2.4+.4*i,2),z2=round(-2.4+.4*(i+1),2),alto=.85))
arr=[]
for i in range(4):
  p=[]
  for k in (i,i+1): a=math.radians(60+15*k); p.append([round(2.2*math.cos(a),3),round(-6+2.2*math.sin(a),3)])
  arr.append(dict(de=p[0],a=p[1],z=0,z2=0,alto=.85))
val=lambda a,b: dict(de=a,a=b,z=0,z2=0,alto=.85)
vallas=seg+arr+[val([-4.6,-2.65],[-1.9,-2.65]),val([1.9,-2.65],[4.6,-2.65]),val([-4.55,22.1],[4.55,22.1])]
suelos=[dict(caja=[-10.75,-2.75,-4.75,11.47],z=0),dict(caja=[-4.75,-2.75,4.75,22.2],z=0),dict(caja=[-14.2,14.6,-4.75,22.2],z=0),dict(caja=[4.75,14.6,12.6,22.2],z=0),dict(caja=[4.75,-2.75,12.6,14.6],z=0),dict(caja=[-14.2,11.47,-4.75,14.8],z=0),dict(caja=[-14.2,6.9,-10.75,11.47],z=0),dict(caja=[-13.4,-15.4,13.4,-3],z=-2.4),dict(arco=[*S,60,120],z=0),dict(arco=[*S,120,240],z=0,z2=-2.4),dict(arco=[*S,-60,60],z=-2.4,z2=0)]
rec=lambda q,ve,*p: dict(q=q,ve=ve,p=list(p))
recorrido=[rec('jardin',0,[0,-12.6],[0,-10.4]),rec('galeria',0,[1.5,-9.2],[2.9,-7.3],[2.95,-5.6],[2.3,-4],[1.2,-3],[0,-1.7]),rec('vitrinas',-90,[2.6,-1.4],[3.4,-.8],[3.4,.9],[3.6,2.6],[0,2.6],[-.6,2.6]),rec('vitrinas',90,[1.4,2.6]),
 rec('barra',20,[3.6,2.6],[3.4,4.4],[3.4,6]),rec('mascaras',-8,[3.6,8],[3.6,12.75],[4.75,12.75],[6.6,12.85],[8,13.3],[8,14.6],[8,15.7],[8.1,16.8]),rec('balcon',0,[8,19],[7.7,20.3],[5.8,20.85],[4.75,21.1],[3.9,20.75],[.2,20.4]),rec('botellas',90,[3.35,20.4],[3.35,19.2],[3,17.25]),
 rec('cocina',62,[3.05,15.6],[3.05,14],[3.2,13.25],[-3.2,13.25],[-3.9,12.75],[-4.75,12.75],[-6.15,13.1],[-6.15,14.8],[-6.1,16.6]),rec('palos',165,[-6.15,14.8],[-6.15,13.1],[-4.75,12.75],[-3.9,12.4],[-3.6,9.9],[-4.75,9.9],[-7.75,9.9]),rec('trepador',110,[-7.75,4],[-7.75,2.4],[-7.6,1])]
# lo que tapa el paso: [x0,y0,x1,y1,radio] (paredes de exhibición, barra y sofás)
bloques=[[4.3,.4,4.3,4.8,.26],[-4.3,.4,-4.3,4.8,.26],[-4.35,15.1,-4.35,19.4,.22],[4.35,15.8,4.35,18.7,.16]]+[[x0,y0,x1,y1,.3] for x0,y0,x1,y1 in ((-1.65,8.25,1.65,8.25),(-1.65,11.55,1.65,11.55),(-1.65,8.25,-1.65,11.55),(1.65,8.25,1.65,11.55))]+[[10.8,21.7,12.3,21.7,.3],[12.1,20.55,12.1,21.7,.3]]+[[-12.9,21.63,-7.35,21.63,.33],[-12.9,15.35,-9.05,15.35,.33],[-8.45,15.38,-7.75,15.38,.36],[-13.72,16.7,-13.72,19.6,.26],[-11.2,18.55,-8.5,18.55,.62]]
for b in mb:
  if b['t'] in ('sofa','cuero','trepador'):
    g=math.radians(b['giro']); w=(b.get('w') or 4.4)/2-.25; x,y=b['en']; f=lambda px,py: [round(x+math.cos(g)*px-math.sin(g)*py,2),round(y+math.sin(g)*px+math.cos(g)*py,2)]; bloques.append(f(-w,-.45)+f(w,-.45)+[.3])
json.dump(dict(grosor=.45,bloques=bloques,escalera=S,cuartos=cuartos,muros=[{k:v for k,v in x.items()} for x in muros],suelos=suelos,vallas=vallas,muebles=mb,plantas=[dict(q=q,en=[x,y,z],r=.28) for q,x,y,z in plantas],mascaras=mascaras,aranas=[[-1.3,2.6],[1.3,2.6]],recorrido=recorrido),open('plano.json','w'),ensure_ascii=False,indent=0,separators=(',',':'))
print(len(mb),'muebles',len(muros),'muros')
