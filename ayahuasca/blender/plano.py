# genera plano.json con la distribución explicada por el usuario (dibujo + fotos)
import json
D=lambda en,t='puerta',w=1.2,h=3.1,z=0,**k: dict(en=en,w=w,h=h,z=z,tipo=t,**k)
def cu(id,nombre,corto,caja,z,ir,texto,mira=0,**k): return dict(id=id,nombre=nombre,corto=corto,caja=caja,z=z,ir=ir,mira=mira,texto=texto,**k)
cuartos=[
 cu('jardin','Jardín y escaleras','Jardín',[-14.2,-16,14.2,-2.75],[-2.4,4.6],[0,-12.6,0],'Dos escaleras curvas suben desde el jardín hasta la galería de la casona.',.06,aire=1),
 cu('galeria','Galería de entrada','Galería',[-4.75,-2.75,4.75,0],[0,4.3],[0,-2.1,0],'Al terminar de subir hay dos asientos y una paredcita. A la izquierda está el cuarto trepador; a la derecha, la entrada al salón de las vitrinas.',0),
 cu('trepador','Cuarto trepador','Trepador',[-10.75,-2.75,-4.75,2.6],[0,4.3],[-6.9,1.9,150],'El sofá morado trepa por la pared. Alrededor, el cuarto pasa del fucsia al terracota.',0),
 cu('palos','Salón de los palos','Palos',[-10.75,2.6,-4.75,8.35],[0,4.3],[-7.25,7.3,180],'Mitad verde y mitad azul. Una división de palos ondulados deja ver el cuarto trepador.',0),
 cu('vitrinas','Salón de las vitrinas','Vitrinas',[-4.75,0,4.75,5.2],[0,4.3],[-3.2,2.6,-90],'A un lado, veinticuatro vitrinas con pompones, semillas, sifones, tejidos y santos. Al otro, una pared entera de periódicos.',0),
 cu('barra','Barra central','Barra',[-4.75,5.2,4.75,14.6],[0,7.6],[3.7,6,38],'El corazón de la casa: una barra cuadrada bajo flecos de todos los colores, en un salón de doble altura con ventanas redondas.',.1),
 cu('pasillo','Pasillo del fondo','Pasillo',[-4.75,14.6,4.75,19.8],[0,4.3],[0,15.3,0],'De aquí se va a las máscaras, a las botellas y al balcón.',0),
 cu('mascaras','Cuarto de las máscaras','Máscaras',[4.75,14.6,12.6,22.2],[0,4.3],[8.5,20.4,-128],'Máscaras de colores sobre paredes negras, cada una con su marco y su luz.',.06,partes=[[4.75,14.6,7.6,16.85],[7.6,14.6,12.6,22.2]]),
 cu('botellas','Salón de las botellas','Botellas',[-14.2,14.6,-4.75,22.2],[0,4.3],[-6.3,17.2,90],'Ciento sesenta y ocho garrafones a contraluz, del morado al azul. Enfrente, frascos con telas de colores.',.02),
 cu('balcon','Balcón','Balcón',[-4.75,19.8,7.6,22.2],[0,4.3],[-1,20.4,0],'El balcón de madera calada mira hacia el patio de abajo.',-.12,partes=[[-4.75,19.8,7.6,22.2],[4.75,16.85,7.6,19.8]],aire=1),
 cu('cocina','Cocina','Cocina',[-14.2,11.47,-4.75,14.6],[0,4.3],None,'',0,vacio=1),
 cu('pasotienda','Pasillo de la tienda','Pasillo',[-14.2,8.35,-4.75,11.47],[0,4.3],None,'',0,vacio=1),
 cu('tienda','Tienda','Tienda',[-14.2,5.5,-10.75,8.35],[0,4.3],None,'',0,vacio=1),
 cu('bar','Entrada al bar','Bar',[4.75,5.2,12.6,14.6],[0,4.3],None,'',0,vacio=1),
 cu('asientos','Asientos del bar','Asientos',[4.75,-2.75,12.6,5.2],[0,4.3],None,'',0,vacio=1),
 cu('patio','Patio de abajo','Patio',[-14.2,22.2,12.6,31],[-2.4,4.6],None,'',0,aire=1)]
m=lambda q,de,a,alto,*v,**k: dict(de=de,a=a,z=0,alto=alto,vanos=list(v),**k)
muros=[
 m('',[-10.75,-2.75],[-4.75,-2.75],4.3,D(3,'balcon',1.5)), m('',[-10.75,-2.75],[-10.75,8.35],4.3,D(2.7,'ventana',1.5,2.55,.6),D(9.75,'ventana',1.1,2.55,.6)),
 m('',[-4.75,-2.75],[-4.75,5.2],4.3,D(1.35)), m('',[-4.75,5.2],[-4.75,14.6],7.6,D(1.85),D(4.7),D(7.55,'cerrada'),D(1.9,'oculo',.96,.96,5.4),D(4.7,'oculo',.96,.96,5.4),D(7.5,'oculo',.96,.96,5.4)),
 m('',[-10.75,2.6],[-4.75,2.6],4.3,D(3,'paso',1.25,3.4,0,forma='palos',ancho=5.3,alfeizar=.95)),
 m('',[-10.75,8.35],[-4.75,8.35],4.3,D(3,'vidriera',1.3)),
 m('',[-4.75,0],[4.75,0],4.3,D(1.35),D(4.75,'balcon',1.6),D(8.15)),
 m('',[-4.75,5.2],[4.75,5.2],7.6,D(1.35),D(4.75,'vidriera',1.5),D(8.15),D(1.9,'oculo',.96,.96,5.4),D(4.75,'oculo',.96,.96,5.4),D(7.6,'oculo',.96,.96,5.4)),
 m('',[4.75,0],[4.75,5.2],4.3), m('',[4.75,5.2],[4.75,14.6],7.6,D(1.85,'cerrada'),D(4.7,'paso',1.6),D(7.55,'cerrada'),D(1.9,'oculo',.96,.96,5.4),D(4.7,'oculo',.96,.96,5.4),D(7.5,'oculo',.96,.96,5.4)),
 m('',[-4.75,14.6],[4.75,14.6],7.6,D(1.7,'paso',1.6,3.2),D(4.75,'paso',1.6,3.2),D(7.8,'paso',1.6,3.2),D(1.9,'oculo',.96,.96,5.4),D(4.75,'oculo',.96,.96,5.4),D(7.6,'oculo',.96,.96,5.4)),
 m('',[-14.2,14.6],[-4.75,14.6],4.3,D(1.4,'cerrada'),D(8.05,'cerrada')), m('',[-14.2,14.6],[-14.2,22.2],4.3), m('',[-4.75,14.6],[-4.75,22.2],4.3,D(4.2,'paso',1.4)),
 m('',[-14.2,22.2],[-4.75,22.2],4.3,D(1.4,'balcon'),D(4.72,'ventana',1.5,2.3,.85),D(8.05,'balcon')),
 m('',[-14.2,5.5],[-14.2,14.6],4.3), m('',[-14.2,5.5],[-10.75,5.5],4.3), m('',[-14.2,11.47],[-4.75,11.47],4.3), m('',[-14.2,8.35],[-10.75,8.35],4.3,D(1.72,'paso',2)), m('',[12.6,-2.75],[12.6,14.6],4.3), m('',[4.75,-2.75],[12.6,-2.75],4.3), m('',[4.75,-2.75],[4.75,0],4.3), m('',[4.75,5.2],[12.6,5.2],4.3,D(3.95,'paso',3.2,3.2)),
 m('',[4.75,14.6],[4.75,16.85],4.3,D(1.2,'paso',1.4)), m('',[4.75,16.85],[7.6,16.85],4.3),
 m('',[7.6,16.85],[7.6,22.2],4.3), m('',[7.6,22.2],[12.6,22.2],4.3,D(2.5,'ventana',1.5,2.55,.6)), m('',[12.6,14.6],[12.6,22.2],4.3), m('',[4.75,14.6],[12.6,14.6],4.3)]
mb=[]
def pon(t,q,x,y,g=0,**k): mb.append(dict(t=t,q=q,en=[x,y],giro=g,**k))
def puffs(q,x0,y0,dx,dy,cs,t='cubo',**k):
  for i,c in enumerate(cs): pon(t,q,round(x0+dx*i,2),round(y0+dy*i,2),0 if dx else 90,tela=c,r=.2,**k)
# trepador: fucsia y terracota, muebles dorados
pon('trepador','trepador',-10.5,-.1,90,tela='#5a1f45',marco='oro',asiento='Sofá trepador',ojo=1.2,ve=-90,dx=.55)
for y in (-1.7,-.15,1.35): pon('mesa','trepador',-9.2,y,90,color='oro',r=.3)
puffs('trepador',-8.55,-1.9,0,.46,['#a3215f','#b0245a']); puffs('trepador',-8.55,-.4,0,.46,['#4a1d40','#5b2250']); puffs('trepador',-8.55,1.05,0,.46,['#b8263f','#c02a45'])
pon('sofa','trepador',-5,.95,-90,w=2.15,tela='#a8481f',marco='oro',asiento='Sofá terracota',ve=90)
for y in (.5,1.4): pon('mesa','trepador',-6.12,y,90,color='oro',r=.3)
puffs('trepador',-6.78,.5,0,.5,['#6d1f33','#9a3b22','#d1712a']); pon('silla','trepador',-5.95,2.05,0,tela='#d47a26',marco='oro',r=.25); pon('tina','trepador',-6.1,-.5,180,tela='#6b1a22',marco='oro',r=.3)
# palos: verde y azul, muebles plateados
pon('sofa','palos',-5,5.05,-90,w=2.15,tela='#1f6b4c',marco='plata',asiento='Sofá verde',ve=90)
for y in (4.6,5.5): pon('mesa','palos',-6.12,y,90,color='plata',r=.3)
puffs('palos',-6.78,4.55,0,.5,['#2f7a55','#14564d','#6e7a35']); pon('tina','palos',-6.1,3.5,180,tela='#2f6b35',marco='plata',r=.3); pon('silla','palos',-6,6.3,0,tela='#5c7a3a',marco='plata',r=.25)
pon('sofa','palos',-10.5,5.05,90,w=2.15,tela='#1c2f78',marco='plata',asiento='Sofá azul',ve=-90)
for y in (4.6,5.5): pon('mesa','palos',-9.38,y,90,color='plata',r=.3)
puffs('palos',-8.72,4.55,0,.5,['#1f3f7d','#22509a','#2f7186']); pon('silla','palos',-9.4,3.5,180,tela='#2f6c80',marco='plata',r=.25); pon('silla','palos',-9.4,6.55,0,tela='#2f5f90',marco='plata',r=.25)
# vitrinas y periódicos: cuero naranja y butacas negras
for s,sx in ((1,1.25),(-1,-1.25)):
  pon('cuero','vitrinas',sx,.27,180,w=2.15,asiento='Sofá de cuero, '+('junto a las vitrinas' if s>0 else 'junto a los periódicos'),ve=0); pon('cuero','vitrinas',sx,4.93,0,w=2.15)
  for y in (1.5,3.7):
    for d in (-.45,.45): pon('mesa','vitrinas',sx+d,y,0,color='gris',r=.3)
    pon('ala','vitrinas',s*2.75,y,-90*s,tela='#17171a',marco='negroBrillo',r=.36,**({'asiento':'Butaca negra frente a '+('los periódicos' if s>0 else 'las vitrinas'),'ve':90*s} if y<2 else {}))
  for y in (2.13,3.07): puffs('vitrinas',sx-.5,y,.5,0,['#151517']*3)
# barra
for i in range(4):
  for x,y,g in ((-1.35+.9*i,7.5,0),(-1.35+.9*i,12.3,180),(-2.4,8.55+.9*i,-90),(2.4,8.55+.9*i,90)): pon('banco','barra',round(x,2),round(y,2),g,r=.2,**({'asiento':'Banco de la barra','ve':0,'ojo':1.35} if (i==1 and y==7.5) else {}))
# botellas y frascos
pon('sofa','botellas',-9.5,21.92,0,w=2.3,tela='#3aa9bd',marco='lima',asiento='Sofá turquesa',ve=150); pon('sofa','botellas',-9.5,14.88,180,w=2.3,tela='#c41e5c',marco='naranja',asiento='Sofá fucsia',ve=30)
for y in (20.68,16.12):
  for d in (-.45,.45): pon('mesa','botellas',-9.5+d,y,0,color='miel',r=.3)
pon('ala','botellas',-7.95,20.68,-90,tela='#1b2a63',marco='turquesa',r=.36,asiento='Butaca azul frente a las botellas',ve=90); pon('tina','botellas',-11.05,20.68,90,tela='#c9b51e',marco='turquesa',r=.3); pon('ala','botellas',-11.05,16.12,90,tela='#c4501c',marco='morado',r=.36); pon('tina','botellas',-7.95,16.12,-90,tela='#5b1f50',marco='rosa',r=.3)
for y,cs in ((20.0,[('#c9c02a','boton','lima'),('#d9d6e6','andinoM','miel'),('#46b4d2','andinoA','turquesa'),('#1d3a86','boton','turquesa')]),(16.8,[('#6b2360','andinoR','rosa'),('#c72a6b','andinoR','rosa'),('#cf2f74','boton','rosa'),('#cf5a24','andinoM','naranja')])):
  for i,(c,a,p) in enumerate(cs): pon('puff','botellas',round(-10.28+.52*i,2),y,0,tela=c,adorno=a,pata=p,r=.2)
# máscaras: blanco y negro
for y,b in ((16.35,'#e0662a'),(18.95,'#3aa9c9')):
  pon('sofa','mascaras',12.35,y,-90,w=2,tela='#141416',marco='blancoM',vivo=b,**({'asiento':'Sofá bajo las máscaras','ve':90} if y<17 else {}))
  for d in (-.45,.45): pon('mesa','mascaras',11.2,y+d,90,color='blancoM',lisa=1,r=.3)
  for i,c in enumerate((['#c8246e','#d9622a','#c8246e'] if y<17 else ['#3aa9c9','#1f4f9a','#c9d02a'])): pon('puff','mascaras',10.52,round(y-.52+.52*i,2),90,tela=c,adorno='cuadro',pata='negroM',r=.2)
pon('sofa','mascaras',7.86,19.35,90,w=1.9,tela='#141416',marco='blancoM',vivo='#c8246e',asiento='Sofá frente a las máscaras',ve=-90)
for d in (-.42,.42): pon('mesa','mascaras',9,19.35+d,90,color='blancoM',lisa=1,r=.3)
for i,c in enumerate(['#c8246e','#d9622a']): pon('puff','mascaras',9.66,round(19.1+.52*i,2),90,tela=c,adorno='cuadro',pata='negroM',r=.2)
pon('esquinero','mascaras',12.35,21.95,0,r=.9)
# galería, balcón
pon('tina','galeria',-.75,-.62,0,tela='#8c1f2c',marco='nogal',r=.32); pon('tina','galeria',.75,-.62,0,tela='#8c1f2c',marco='nogal',r=.32,asiento='Asiento de la galería',ve=180)
for x,y in ((-2.6,21.2),(2.4,21.2),(6.2,20.3)):
  pon('redonda','balcon',x,y,0,r=.35); pon('tijera','balcon',x-.62,y,90,r=.22); pon('tijera','balcon',x+.62,y,-90,r=.22,**({'asiento':'Mesa del balcón','ve':20} if x==-2.6 else {}))
plantas=[['galeria',-4.3,-.65,0],['galeria',4.3,-.65,0],['pasillo',-4.2,19.1,0],['pasillo',4.2,15.2,0],['balcon',5.3,19,0],['balcon',7,21.7,0],['balcon',-4.2,21.7,0]]+[['patio',x,y,-2.4] for x,y in ((-12,29.6),(-6,30),(1,29.8),(7,30),(11.5,28))]+[['jardin',x,y,-2.4] for x,y in ((-4.2,-3.6),(4.2,-3.6),(-8,-3.7),(9,-4),(-12,-6))]
# dos por pared: al frente, la del balcón (con la ventana en medio) y la del lado de las botellas; falta la foto de la sexta
mascaras=[['m4',12.37,18.95,-90],['m3',12.37,16.35,-90],['m2',8.55,21.97,0],['m1',11.65,21.97,0],['m0',7.83,20.1,90],['falta',7.83,18,90]]
S=[0,-6,2.2,3.7]
seg=[]
import math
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
vallas=seg+arr+[val([-4.6,-2.65],[-1.9,-2.65]),val([1.9,-2.65],[4.6,-2.65]),val([-4.5,22.1],[7.4,22.1])]
suelos=[dict(caja=[-10.75,-2.75,-4.75,8.35],z=0),dict(caja=[-4.75,-2.75,4.75,22.2],z=0),dict(caja=[-14.2,14.6,-4.75,22.2],z=0),dict(caja=[4.75,14.6,12.6,22.2],z=0),dict(caja=[4.75,-2.75,12.6,14.6],z=0),dict(caja=[-14.2,8,-4.75,14.6],z=0),dict(caja=[-14.2,5.5,-10.75,8.35],z=0),dict(caja=[-13.4,-15.4,13.4,-3],z=-2.4),dict(arco=[*S,60,120],z=0),dict(arco=[*S,120,240],z=0,z2=-2.4),dict(arco=[*S,-60,60],z=-2.4,z2=0)]
rec=lambda q,ve,*p: dict(q=q,ve=ve,p=list(p))
recorrido=[rec('jardin',0,[0,-12.6],[0,-10.4]),rec('galeria',0,[1.5,-9.2],[2.9,-7.3],[2.95,-5.6],[2.3,-4],[1.2,-3],[0,-1.7]),rec('vitrinas',-90,[2.6,-1.4],[3.4,-.8],[3.4,.9],[3.6,2.6],[0,2.6],[-.6,2.6]),rec('vitrinas',90,[1.4,2.6]),
 rec('barra',20,[3.6,2.6],[3.4,4.4],[3.4,6]),rec('mascaras',-110,[3.6,8],[3.6,13],[3.05,14.6],[3.4,15.8],[5.6,15.8],[8.2,15.8],[9,17.05]),rec('balcon',0,[8.2,15.8],[5.6,15.8],[3.4,15.8],[1.4,19],[0,20.6]),rec('botellas',90,[-3.2,20.3],[-3.2,18.8],[-6,18.8],[-6.4,17.2],[-8,17.2]),
 rec('palos',150,[-6.4,17.2],[-6,18.8],[-3.2,18.8],[-3.05,16],[-3.05,14],[-3.6,12],[-3.6,7.4],[-4.75,7.05],[-7.25,7.05]),rec('trepador',110,[-7.25,3.4],[-7.25,1.9],[-7.15,.8])]
json.dump(dict(grosor=.45,escalera=S,cuartos=cuartos,muros=[{k:v for k,v in x.items()} for x in muros],suelos=suelos,vallas=vallas,muebles=mb,plantas=[dict(q=q,en=[x,y,z],r=.28) for q,x,y,z in plantas],mascaras=mascaras,aranas=[[-1.3,2.6],[1.3,2.6]],recorrido=recorrido),open('plano.json','w'),ensure_ascii=False,indent=0,separators=(',',':'))
print(len(mb),'muebles',len(muros),'muros')
