# Gasolinera, taller y el interior del carro (para la cámara del conductor).
from casa import *
OSC='#352c42'; CONC='#d9cfe2'
GAS=celda(0,7,1,.25,.002); TAL=celda(0,7.75,1,.25,.002)
def surtidor(m,x,y,q):
    m.box(x-.42,y-.3,.3,x+.42,y+.3,1.75,'#ffffff',PINTURA); m.box(x-.46,y-.34,1.75,x+.46,y+.34,1.95,'#fff6ee'); m.box(x-.46,y-.34,.22,x+.46,y+.34,.34,OSC)
    for s in(-1,1):
        yy=y+s*.305; P=[(x-.3*s,yy,1.18),(x+.3*s,yy,1.18),(x+.3*s,yy,1.62),(x-.3*s,yy,1.62)]; P=P if s<0 else P; m.f(P if s<0 else P,'#241f2e'); R=[(x-.25*s,yy+s*.006,1.42),(x+.25*s,yy+s*.006,1.42),(x+.25*s,yy+s*.006,1.57),(x-.25*s,yy+s*.006,1.57)]; m.f(R,'#8ff5d8',NEON)
        if q:
            for k,c in((-1,'#ffd23f'),(0,'#ff6f91'),(1,'#5fc9b8')): m.box(x+k*.17-.05,min(yy,yy+s*.03),1.22,x+k*.17+.05,max(yy,yy+s*.03),1.34,c)
            m.box(x+.43*s-.05,yy-.06,.95,x+.43*s+.07,yy+.06,1.3,OSC); m.tubo([(x+.48*s,yy,1.0),(x+.62*s,yy+s*.08,.62),(x+.6*s,yy+s*.06,.48),(x+.46*s,yy,.72)],.028,OSC,n=5)
def gasolinera(q):
    """Frente hacia -Y. Terreno de 24 x 16 m: una isla larga con tres surtidores y carril a cada lado; tienda al fondo."""
    m=M(); m.box(-12,-8,0,12,8,.12,CONC,top='#cdc3da')
    m.box(-6,-2.3,.12,6,-.9,.3,'#fff6ee',top='#efe4ee')
    for s in(-1,1): m.cyl((s*6,-1.6,.12),.7,.18,12,'#fff6ee')
    for x in(-3,0,3): surtidor(m,x,-1.6,q)
    for s in(-1,1): m.cyl((s*4.9,-1.6,.3),.2,4.4,12,'#ffffff'); m.cyl((s*4.9,-1.6,.3),.24,.9,12,'#ffffff',PINTURA); m.cyl((s*6.3,-1.6,.3),.07,.75,8,'#ffd23f')
    # marquesina
    m.box(-8.4,-7,4.7,8.4,3.4,5.5,'#ffffff',PINTURA,top='#efe4ee',skip='-z'); m.quad((-8.4,3.4,4.7),(8.4,3.4,4.7),(8.4,-7,4.7),(-8.4,-7,4.7),'#fff1ec')
    for a,b in(((-8.47,-7.07,4.64),(8.47,-6.95,4.76)),((-8.47,3.35,4.64),(8.47,3.47,4.76)),((-8.47,-7.07,4.64),(-8.35,3.47,4.76)),((8.35,-7.07,4.64),(8.47,3.47,4.76))): m.box(*a,*b,'#fff0b8',NEON)
    m.box(-8.5,-7.1,5.5,8.5,3.5,5.66,'#ffffff')
    for x in(-5.4,0,5.4):
        for y in(-4.6,1.2): m.quad((x-1.1,y+.35,4.69),(x+1.1,y+.35,4.69),(x+1.1,y-.35,4.69),(x-1.1,y-.35,4.69),'#fff3d6',NEON)
    m.box(-2.5,-7.16,4.56,2.5,-7.0,5.84,OSC); m.quad((-2.4,-7.17,4.62),(2.4,-7.17,4.62),(2.4,-7.17,5.78),(-2.4,-7.17,5.78),'#ffffff',NEON,GAS,ao=0)
    # tienda
    m.box(-9,4.7,.12,3.4,8,3.7,'#fff1ec',top='#e9dcea'); m.box(-9.2,4.5,3.7,3.6,8.1,4.05,'#ffffff',PINTURA)
    m.quad((-8.6,4.68,.16),(-3.0,4.68,.16),(-3.0,4.68,2.96),(-8.6,4.68,2.96),'#ffffff',VENTANA,celda(0,2,2,1)); m.quad((-2.6,4.68,.16),(3.0,4.68,.16),(3.0,4.68,2.96),(-2.6,4.68,2.96),'#ffffff',VENTANA,celda(4,1,2,1))
    m.box(4.2,6.8,.12,5.2,7.6,2.1,'#ff6f91'); m.quad((4.3,6.79,.9),(5.1,6.79,.9),(5.1,6.79,1.95),(4.3,6.79,1.95),'#9df3ff',NEON); m.box(5.5,6.8,.12,6.5,7.6,2.1,'#5fc9b8'); m.quad((5.6,6.79,.9),(6.4,6.79,.9),(6.4,6.79,1.95),(5.6,6.79,1.95),'#fff0b8',NEON)
    # aire para las llantas, macetas y tótem
    m.box(9.6,5.6,.12,10.2,6.1,1.35,'#ffffff',PINTURA); m.cyl((9.9,5.58,1.05),.16,.03,12,'#fff6ee',axis='y')
    for x in(-11.2,8.2): m.box(x-.5,7,.12,x+.5,7.9,.6,'#fff6ee'); m.esfera((x,7.45,.95),.62,9 if q else 6,6 if q else 4,'#6fae74',HOJA)
    m.box(10.3,-7.5,.12,11.5,-6.9,.5,'#fff6ee'); m.box(10.45,-7.33,.5,10.65,-7.07,6.1,'#ffffff',PINTURA); m.box(11.15,-7.33,.5,11.35,-7.07,6.1,'#ffffff',PINTURA)
    # el letrero del tótem se lee desde la calle, a los dos lados
    m.box(10.7,-9.0,4.3,11.1,-5.4,7.0,'#ffffff',PINTURA)
    for s in(-1,1):
        x=10.9+s*.21; Q=lambda y0,y1,z0,z1:[(x,y1 if s<0 else y0,z0),(x,y0 if s<0 else y1,z0),(x,y0 if s<0 else y1,z1),(x,y1 if s<0 else y0,z1)]
        m.quad(*Q(-8.85,-5.55,5.95,6.8),'#ffffff',NEON,GAS,ao=0); m.f(Q(-8.7,-5.7,4.5,5.75),'#241f2e')
        for i,c in enumerate(('#ffd23f','#8ff5d8','#ff8fb4')):
            x+=s*.004; z=5.5-i*.4; m.f(Q(-8.5,-8.1,z-.1,z+.1),c,NEON); [m.f(Q(-7.7+k*.52,-7.35+k*.52,z-.12,z+.12),'#fff6ee',NEON) for k in range(3)]
    return m
def llantas(m,x,y,n,q):
    for i in range(n): m.cyl((x+(i%2)*.05,y,.12+i*.24),.36,.22,12 if q else 8,'#2a2433'); m.cyl((x+(i%2)*.05,y,.125+i*.24+.215),.2,.004,10,'#15111d')
def taller(q):
    """Frente hacia -Y. Terreno de 18 x 16 m: explanada adelante y dos bahías abiertas al fondo."""
    m=M(); W=8.4; H=5.2; LA=celda(5,4); IN='#6d5a86'
    m.box(-9,-8,0,9,8,.12,CONC,top='#c6bcd6')
    for s in(-1,1): x=s*3.95; m.quad((x-2.6,-7.6,.13),(x-2.48,-7.6,.13),(x-2.48,-.2,.13),(x-2.6,-.2,.13),'#ffd23f'); m.quad((x+2.48,-7.6,.13),(x+2.6,-7.6,.13),(x+2.6,-.2,.13),(x+2.48,-.2,.13),'#ffd23f')
    # paredes de ladrillo por fuera; por dentro, claras
    def ladrillo(a,b,z0,z1):
        ax,ay=a; bx,by=b; L=math.hypot(bx-ax,by-ay); n=max(1,round(L/2.6)); k=max(1,round((z1-z0)/2.6))
        for i in range(n):
            for j in range(k):
                t=lambda u:(ax+(bx-ax)*u/n,ay+(by-ay)*u/n); p,r=t(i),t(i+1); u0=z0+(z1-z0)*j/k; u1=z0+(z1-z0)*(j+1)/k; m.quad((*p,u0),(*r,u0),(*r,u1),(*p,u1),'#ffe9e2',LISO,LA)
    ladrillo((-W,8),(-W,0),.12,H); ladrillo((W,0),(W,8),.12,H); ladrillo((W,8),(-W,8),.12,H)
    for x0,x1 in((-W,-7.1),(-.8,.8),(7.1,W)): ladrillo((x0,0),(x1,0),.12,3.9); m.box(x0,.02,.12,x1,.4,3.9,IN,skip='-y')
    m.box(-W,0,3.9,W,.4,H,'#ffffff',PINTURA); m.box(-W-.25,-.25,H,W+.25,8.2,H+.35,'#ffffff',top='#d9cfe2')
    # interior
    m.quad((-W+.25,7.75,.14),(W-.25,7.75,.14),(W-.25,7.75,H),(-W+.25,7.75,H),IN); m.quad((-W+.25,.4,.14),(-W+.25,7.75,.14),(-W+.25,7.75,H),(-W+.25,.4,H),IN); m.quad((W-.25,7.75,.14),(W-.25,.4,.14),(W-.25,.4,H),(W-.25,7.75,H),IN)
    m.quad((-W+.25,7.75,H-.05),(W-.25,7.75,H-.05),(W-.25,.4,H-.05),(-W+.25,.4,H-.05),'#8d7aa8')
    for s in(-1,1):
        x=s*3.95
        for y in(2.2,5.4): m.box(x-1.5,y-.07,H-.3,x+1.5,y+.07,H-.2,'#fff3d6',NEON)
        for t in(-1,1): m.box(x+t*2.3-.16,3.6,.12,x+t*2.3+.16,4.0,3.3,'#ffd23f'); m.box(x+t*2.3-.3,3.45,.12,x+t*2.3+.3,4.15,.24,OSC)
        m.box(x-2.46,3.62,3.3,x+2.46,3.98,3.55,'#ffd23f')
        m.box(x-3.1,.06,3.55,x+3.1,.36,3.9,'#b9aebf',METAL)                                   # cortina enrollada
        m.box(x-2.4,7.1,.9,x+2.4,7.7,1.0,'#e8b27a'); [m.box(x+k*2.2-.06,7.15,.12,x+k*2.2+.06,7.65,.9,OSC) for k in(-1,0,1)]; m.box(x-2.4,7.68,1.5,x+2.4,7.74,2.7,'#4a7f8f')
        if q:
            for i in range(9): c=('#ffd23f','#ff6f91','#fff6ee','#5fc9b8')[i%4]; m.box(x-2.1+i*.5,7.62,1.7+(i%3)*.12,x-2.02+i*.5,7.68,2.35+(i%2)*.15,c,METAL)
            m.box(x-1.9,7.2,1.0,x-1.1,7.6,1.35,'#ff5a7a'); m.box(x+.6,7.2,1.0,x+1.1,7.6,1.5,'#5fa8c9')
    # letrero con llave de tuercas
    m.box(-3.3,-.42,4.0,3.3,.02,5.66,OSC); m.quad((-3.15,-.43,4.1),(3.15,-.43,4.1),(3.15,-.43,5.56),(-3.15,-.43,5.56),'#ffffff',NEON,TAL,ao=0)
    for a,b in(((-W-.02,-.07,3.84),(W+.02,.02,3.94)),): m.box(*a,*b,'#ff8fb4',NEON)
    m.viga((-1.1,3.4,6.2),(1.1,3.4,8.0),.42,'#ffd23f',METAL,6)
    for s in(-1,1):
        c=(s*1.35,3.4,7.1+s*1.1); m.cyl((c[0],3.2,c[2]),.62,.4,14 if q else 8,'#ffd23f',METAL,axis='y'); m.cyl((c[0],3.15,c[2]),.28,.5,6,OSC,axis='y')
    for x in(-2.2,2.2): m.cyl((x,3.4,H+.3),.06,1.1,6,OSC)
    # cosas del patio
    llantas(m,-7.9,-1.0,4,q); llantas(m,-7.9,-1.95,2,q); llantas(m,-7.2,-.75,3,q)
    for x,c in((7.9,'#5fa8c9'),(7.2,'#ff6f91')): m.cyl((x,-.8,.12),.32,.95,12 if q else 8,c); m.cyl((x,-.8,.5),.335,.06,12 if q else 8,'#fff6ee')
    m.box(7.5,-2.6,.12,8.4,-1.9,.95,'#ff5a7a',METAL); [m.box(7.48,-2.55,.25+k*.24,7.5,-1.95,.4+k*.24,'#fff6ee') for k in range(3)]
    m.box(-8.9,-7.6,.12,-8.1,-5.6,.55,'#fff6ee'); [m.esfera((-8.5,-7.1+k*1.0,.85),.5,8 if q else 6,5 if q else 4,c,HOJA) for k,c in((0,'#6fae74'),(1,'#ff9ac0'))]
    return m
def habitaculo():
    """Interior visto desde los ojos del conductor (el origen). El centro del carro queda en x = .37; adelante es +Y."""
    m=M(); C=.37; A=.8; sx=lambda t:C+t*A; n=14
    # tablero: perfil redondeado que corre de puerta a puerta
    P=[(.50,-.62),(.53,-.44),(.56,-.37),(.62,-.335),(.78,-.325),(1.02,-.36)]
    for (y0,z0),(y1,z1),c,k in zip(P,P[1:],(OSC,'#ffffff',OSC,OSC,OSC),(LISO,PINTURA,LISO,LISO,LISO)): m.quad((sx(-1),y0,z0),(sx(1),y0,z0),(sx(1),y1,z1),(sx(-1),y1,z1),c,k,None,40)
    # visera con dos relojes y pantalla del centro
    m.box(-.2,.56,-.35,.2,.74,-.215,'#241f2e',skip='-y'); m.quad((-.2,.565,-.35),(.2,.565,-.35),(.2,.565,-.215),(-.2,.565,-.215),'#1a1524')
    for x in(-.1,.1):
        R=.056; c=(x,.56,-.283); [m.viga((c[0]+math.cos(a)*R,c[1],c[2]+math.sin(a)*R),(c[0]+math.cos(a+.42)*R,c[1],c[2]+math.sin(a+.42)*R),.007,'#8ff5d8' if i<8 else '#ff5a7a',NEON,4) for i,a in enumerate([3.9-k*.42 for k in range(11)])]
    m.box(C-.17,.55,-.37,C+.17,.58,-.165,'#1a1524'); m.quad((C-.158,.548,-.358),(C+.158,.548,-.358),(C+.158,.548,-.177),(C-.158,.548,-.177),'#3d5f9a',NEON)
    for a,b,w,c in(((-.06,-.358),(-.03,-.27),.018,'#fff4ee'),((-.03,-.27),(.07,-.25),.018,'#fff4ee'),((.07,-.25),(.06,-.177),.018,'#ffd23f'),((-.158,-.3),(.158,-.215),.008,'#c9d6ff')): m.viga((C+a[0],.547,a[1]),(C+b[0],.547,b[1]),w,c,NEON,4)
    for x in(-.34,.72,1.02): m.cyl((x,.525,-.43),.045,.02,12,'#241f2e',axis='y'); m.cyl((x,.52,-.43),.02,.02,8,'#fff6ee',METAL,axis='y')
    # parabrisas: base, parantes, travesaño y techo
    m.quad((sx(-1),1.02,-.36),(sx(1),1.02,-.36),(sx(.96),1.3,-.40),(sx(-.96),1.3,-.40),'#15111d')
    for s in(-1,1):
        m.viga((sx(s*1.0),1.04,-.36),(sx(s*.84),.34,.40),.075,OSC,LISO,6); m.box(min(sx(s*1.02),sx(s*1.14)),-.9,-.62,max(sx(s*1.02),sx(s*1.14)),1.0,-.3,'#ffe7e2'); m.box(min(sx(s*1.0),sx(s*1.15)),-.9,-.31,max(sx(s*1.0),sx(s*1.15)),1.02,-.285,OSC)
    m.box(sx(-.84),.3,.395,sx(.84),.38,.46,OSC)
    # retrovisor con dados colgando
    m.viga((C,.4,.41),(C,.53,.27),.018,OSC); m.box(C-.15,.52,.2,C+.15,.55,.275,OSC); m.quad((C-.14,.519,.207),(C+.14,.519,.207),(C+.14,.519,.268),(C-.14,.519,.268),'#ffc9b0',METAL)
    for dx,l,c in((-.02,.07,'#ff8fb4'),(.028,.1,'#ffd23f')):
        m.viga((C+dx*.3,.535,.2),(C+dx,.535,.2-l),.004,'#fff6ee'); r=.0155; z=.2-l-r; m.box(C+dx-r,.535-r,z-r,C+dx+r,.535+r,z+r,c)
        for u,v in((-.45,-.45),(0,0),(.45,.45)): m.box(C+dx+u*r-.0028,.535-r-.001,z+v*r-.0028,C+dx+u*r+.0028,.535-r,z+v*r+.0028,'#241f2e')
    # capó visto desde adentro
    for i in range(n):
        a,b=i/n*2-1,(i+1)/n*2-1; zc=lambda t,y:-.40-.10*abs(t)**2.6-(y-1.3)*.07; Y=(1.3,1.75,2.25)
        for y0,y1 in zip(Y,Y[1:]): m.quad((sx(a*.98),y0,zc(a,y0)),(sx(b*.98),y0,zc(b,y0)),(sx(b*.94),y1,zc(b,y1)),(sx(a*.94),y1,zc(a,y1)),'#ffffff',PINTURA,None,50)
    for s in(-1,1): o=M(); o.esfera((0,0,0),.11,8,5,'#ffffff',PINTURA,esc=(1.05,.55,.72)); m.add(o,T(sx(s*1.28),.86,-.22)); m.viga((sx(s*1.1),.88,-.3),(sx(s*1.2),.87,-.25),.04,OSC); q=Vector((sx(s*1.28),.86,-.22)); R=(-q).to_track_quat('-Y','Z').to_matrix().to_4x4(); o=M(); o.cyl((0,0,0),.088,.03,16,OSC,axis='y'); o.cyl((0,-.018,0),.077,.008,16,'#bfe3ff',METAL,axis='y'); m.add(o,T(*(q-q.normalized()*.085))@R@Matrix.Diagonal((1.15,1,.74,1)))
    return m
def aguja():
    """Aguja de los relojes: apunta a +X y gira sobre el eje Y."""
    m=M(); m.viga((-.012,0,0),(.044,0,0),.007,'#fff0b8',NEON,4); m.cyl((0,-.002,0),.011,.006,10,'#fff6ee',axis='y'); return m
def habtecho():
    """Techo del interior, aparte: los carros abiertos no lo llevan."""
    m=M(); C=.37; A=.8; sx=lambda t:C+t*A
    for s in(-1,1): m.viga((sx(s*.84),.36,.40),(sx(s*.9),-.9,.42),.08,OSC,LISO,6)
    m.quad((sx(.86),.32,.43),(sx(-.86),.32,.43),(sx(-.92),-.9,.45),(sx(.92),-.9,.45),'#e8dbe6'); return m
def timon():
    """Timón con las dos manos; gira alrededor del eje Y."""
    m=M(); R=.185; P=[(math.cos(a/20*math.tau)*R,0,math.sin(a/20*math.tau)*R) for a in range(21)]; m.tubo(P,.0165,'#241f2e',n=6)
    for a in(math.pi,0,-math.pi/2): m.viga((math.cos(a)*.03,.012,math.sin(a)*.03),(math.cos(a)*R,.002,math.sin(a)*R),.04,'#4a4058',LISO,4)
    m.cyl((0,-.015,0),.058,.05,14,'#241f2e',axis='y'); m.cyl((0,-.022,0),.03,.01,12,'#ffd23f',NEON,axis='y')
    for s in(-1,1):
        a=math.pi/2-s*1.25; c=Vector((math.cos(a)*R,-.008,math.sin(a)*R)); m.esfera(c,.045,9,6,'#ffffff',PINTURA,esc=(1,.95,1.15)); m.viga(c+Vector((s*.01,-.01,-.03)),c+Vector((s*.05,-.24,-.2)),.06,'#5a7df0',LISO,7,.08); m.esfera(c+Vector((-s*.03,-.03,.014)),.018,6,4,'#ffffff',PINTURA)
    return m
