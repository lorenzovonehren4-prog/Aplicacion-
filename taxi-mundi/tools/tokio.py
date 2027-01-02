# Tokio: edificios angostos llenos de letreros, torre roja, pagoda, torii, cerezos y mobiliario.
from ciudad import *
PANT=lambda i: celda(i*2,8,2,1)                                 # pantallas gigantes
LET=lambda i: celda((i%4)*2,9+(i//4)*.5,2,.5)                   # letreros apaisados
TIE=lambda i: celda(i*2,10,2,1)                                 # 0 izakaya, 1 tienda 24 horas, 2 juegos, 3 ramen
VER=lambda i: (i*.5/8/1+.0015,1-12/8+.004,(i+1)*.5/8/1-.0015,1-11/8-.004) if 0 else (i*.25/8+.001,1-12/8+.003,(i+1)*.25/8-.001,1-11/8-.003)
VT=lambda i: celda([4,5,7][i],11)
def cartel(m,x,y0,y1,z0,z1,i,q,marco='#3a3550'):
    """Letrero vertical perpendicular a la fachada: se lee desde los dos lados de la calle."""
    c=VER(i); e=.13
    if q: m.box(x-e,y0-.05,z0-.07,x+e,y1+.05,z1+.07,marco,LISO,skip='+x -x'); m.viga((x,y1,z1-.3),(x,.02,z1-.3),.07,marco); m.viga((x,y1,z0+.3),(x,.02,z0+.3),.07,marco)
    m.quad((x+e,y0,z0),(x+e,y1,z0),(x+e,y1,z1),(x+e,y0,z1),'#ffffff',VENTANA,c,ao=0); m.quad((x-e,y1,z0),(x-e,y0,z0),(x-e,y0,z1),(x-e,y1,z1),'#ffffff',VENTANA,c,ao=0)
def apaisado(m,x,z,w,i,y=-.22,q=1):
    h=w/4; q and m.box(x-w/2-.06,y,z-.06,x+w/2+.06,0,z+h+.06,'#2c2740',LISO,skip='+y -y'); m.quad((x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h),'#ffffff',VENTANA,LET(i),ao=0)
def pantalla(m,x,z,w,i,q,y=-.5,neon='#5ff0e0'):
    h=w/2; m.box(x-w/2-.25,y,z-.25,x+w/2+.25,0,z+h+.25,'#1c1830',LISO,skip='+y'); m.quad((x-w/2,y-.03,z),(x+w/2,y-.03,z),(x+w/2,y-.03,z+h),(x-w/2,y-.03,z+h),'#ffffff',VENTANA,PANT(i),ao=0)
    if q: m.box(x-w/2-.34,y-.06,z-.36,x+w/2+.34,y+.05,z-.25,neon,NEON); m.box(x-w/2-.34,y-.06,z+h+.25,x+w/2+.34,y+.05,z+h+.36,neon,NEON)
def azotea(m,w,d,H,q,r,col='#d6d8e4'):
    m.quad((-w/2,0,H),(w/2,0,H),(w/2,d,H),(-w/2,d,H),'#a9aabb'); e=.18
    for a,b in(((-w/2-.05,-.05),(w/2+.05,e)),((-w/2-.05,d-e),(w/2+.05,d+.05)),((-w/2-.05,e),(-w/2+e,d-e)),((w/2-e,e),(w/2+.05,d-e))): m.box(a[0],a[1],H-.05,b[0],b[1],H+.9,col)
    if not q: return
    for k in range(3): x=-w*.3+k*w*.24; m.box(x-.75,d*.55,H,x+.75,d*.55+1.1,H+1.25,'#c9ccd8'); m.cyl((x,d*.55+.55,H+1.25),.42,.1,8,'#5a5f78')
    m.cyl((w*.28,d*.78,H+1),.95,1.7,9,'#9fb6c8',METAL); [m.viga((w*.28+a*.6,d*.78+b*.6,H),(w*.28+a*.6,d*.78+b*.6,H+1),.1,'#6a6f88') for a in(-1,1) for b in(-1,1)]
    m.viga((-w*.34,d*.8,H),(-w*.34,d*.8,H+5),.1,'#8a8fa8',METAL); [m.viga((-w*.34-.8+.1*k,d*.8,H+3.4+k*.5),(-w*.34+.8-.1*k,d*.8,H+3.4+k*.5),.05,'#8a8fa8') for k in range(3)]
def lados(m,w,d,pisos,h0,hp,n,q,r,marco,esc=False):
    for s in(-1,1):
        o=M()
        for p in range(pisos):
            z=h0+p*hp; banda(o,d,z-.06,.12,marco,q,.08)
            for i in range(n): vano(o,-d/2+d*(i+.5)/n,z+.95,1.5,1.45,VT(r.choice([0,1,1,2])),'#dfe3ec',0 if not q else p<4)
        if q and s>0: [o.tubo([(d*.42,-.16,.4),(d*.42,-.16,h0+hp*pisos-.5)],.08,'#8f93a8',LISO,4)]; [o.box(-d*.44,-.62,h0+p*hp+.3,-d*.44+.85,-.02,h0+p*hp+.95,'#e6e8ef',LISO,skip='+y') for p in range(0,pisos,2)]
        en_lado(m,o,w,d,s)
    o=M()
    for p in range(pisos):
        for i in range(3): vano(o,-w/2+w*(i+.5)/3,h0+p*hp+.95,1.4,1.4,VT(r.choice([0,1,1,2])),'#dfe3ec',0)
    en_atras(m,o,w,d)
def toldillo(m,x,z,w,col,q,sal=1.0):
    m.quad((x-w/2,-sal,z-.45),(x+w/2,-sal,z-.45),(x+w/2,-.03,z),(x-w/2,-.03,z),col); m.quad((x-w/2,-.03,z-.05),(x+w/2,-.03,z-.05),(x+w/2,-sal,z-.5),(x-w/2,-sal,z-.5),col)
    if q: m.box(x-w/2,-sal-.03,z-.68,x+w/2,-sal,z-.45,col)
def farolillos(m,x0,x1,z,n,q,y=-1.1,col='#ff4a3f'):
    for i in range(n):
        x=x0+(x1-x0)*(i+.5)/n; m.esfera((x,y,z),.27,8 if q else 5,5 if q else 3,col,NEON,esc=(1,1,1.25))
        if q: m.cyl((x,y,z+.3),.13,.08,6,'#2a1a1c'); m.cyl((x,y,z-.38),.13,.08,6,'#2a1a1c')

def tokio(var,q):
    r=random.Random(300+var); m=M()
    if var in(0,5):                                                      # edificio lápiz con pila de letreros
        w,d,pisos,hp,h0=(9,13,7,3.2,4.3) if var==0 else (11,13,8,3.2,4.4); hs=[h0]+[hp]*pisos; H=panel(m,w,d,pisos,hs,2,'#ffffff',PINTURA,celda(4,4)); ne=['#ff5fa8','#5ff0e0'][var==5]; sg=[0,2,6,12,13,10,4] if var==0 else [3,9,11,7,1,15,8,5]
        for p in range(pisos):
            z=h0+p*hp; m.quad((-w/2+.4,-.04,z+.75),(w/2-2.1,-.04,z+.75),(w/2-2.1,-.04,z+2.65),(-w/2+.4,-.04,z+2.65),'#ffffff',VENTANA,(VT([0,2,0,1][(p*3+var)%4])),ao=.3)
            if q: m.box(-w/2+.25,-.14,z+.55,w/2-1.95,0,z+.75,'#e9ecf4',skip='+y'); m.box(-w/2+.25,-.14,z+2.65,w/2-1.95,0,z+2.8,'#e9ecf4',skip='+y'); [m.box(x-.05,-.1,z+.75,x+.05,0,z+2.65,'#e9ecf4',skip='+y') for x in(-w/2+.4+(w-2.5)/3,-w/2+.4+(w-2.5)*2/3)]
            m.box(-w/2-.06,-.1,z-.1,w/2+.06,0,z+.08,'#cfd3e0',skip='+y')
            if p<pisos-1: cartel(m,w/2-.35,-1.55,-.3,z+.1,z+hp-.15,sg[p%len(sg)],q)
            if p%2==(0 if var==0 else 1): apaisado(m,-.95,z+2.78,3.0 if var==0 else 3.6,[1,2,7,6,0,5][(p+var)%6],-.3,q)
        m.box(w/2-1.5,-.18,h0,w/2-1.36,0,H,ne,NEON,skip='+y'); m.box(-w/2,-.18,h0,-w/2+.12,0,H,ne,NEON,skip='+y')
        m.quad((-w*.46,-.06,.15),(w*.3,-.06,.15),(w*.3,-.06,3.35),(-w*.46,-.06,3.35),'#ffffff',VENTANA,TIE(2 if var==0 else 3),ao=.4); m.quad((w*.33,-.06,.1),(w*.47,-.06,.1),(w*.47,-.06,2.6),(w*.33,-.06,2.6),'#ffffff',VENTANA,VT(2),ao=.4); apaisado(m,-w*.08,3.42,3.4,3 if var==0 else 0,-.4,q); toldillo(m,-w*.08,3.42,w*.76,'#3a2b6a' if var==0 else '#c9262f',q,.8)
        lados(m,w,d,pisos,h0,hp,3,q,r,'#cfd3e0'); azotea(m,w,d,H,q,r); o=M(); pantalla(o,0,0,w*.86,3 if var else 0,q,-.3,ne); m.add(o,T(0,.5,H+1.3)); [m.viga((x,.7,H),(x,.55,H+1.4),.16,'#5a5570') for x in(-w*.3,w*.3)]; return m,w,d,H+1.3+w*.43
    if var==1:                                                           # edificio de la pantalla gigante
        w,d,pisos,hp,h0=17,15,8,3.5,5; H=panel(m,w,d,pisos,[h0]+[hp]*pisos,4,'#ffffff',PINTURA)
        for p in range(pisos):
            z=h0+p*hp
            for i in range(6): a=-w/2+.35+(w-.7)*i/6; b=a+(w-.7)/6; m.quad((a+.06,-.04,z+.35),(b-.06,-.04,z+.35),(b-.06,-.04,z+hp-.15),(a+.06,-.04,z+hp-.15),'#ffffff',VENTANA,VT(r.choice([0,1,1,2])),ao=.3)
            q and m.box(-w/2-.1,-.16,z-.12,w/2+.1,0,z+.2,'#e6e9f2',skip='+y')
        pantalla(m,0,h0+hp*1.1,w*.92,1,q,-.75,'#ff5fa8'); pantalla(m,-w*.2,h0+hp*5.2,w*.5,2,q,-.6,'#ffd23f'); cartel(m,w/2-.5,-1.9,-.3,h0+hp*4.9,h0+hp*7.6,0,q); cartel(m,-w/2+.5,-1.9,-.3,h0+.4,h0+hp*1.0+2.6,9,q)
        for i in range(2): x=-w*.25+i*w*.5; m.quad((x-w*.235,-.06,.2),(x+w*.235,-.06,.2),(x+w*.235,-.06,3.9),(x-w*.235,-.06,3.9),'#ffffff',VENTANA,TIE([2,1][i]),ao=.4); apaisado(m,x,3.98,3.9,[3,4][i],-.45,q)
        lados(m,w,d,pisos,h0,hp,4,q,r,'#e6e9f2'); azotea(m,w,d,H,q,r); [m.box(s*(w/2+.02)-.1,-.2,h0,s*(w/2+.02)+.1,0,H+.9,'#5ff0e0',NEON,skip='+y') for s in(-1,1)]; return m,w,d,H+1
    if var==2:                                                           # departamentos con balcones y tienda 24 horas
        w,d,pisos,hp,h0=14,13,5,3.1,4.2; H=panel(m,w,d,pisos,[h0]+[hp]*pisos,4,'#ffffff',PINTURA,celda(4,4)); bw=w/4
        for p in range(pisos):
            z=h0+p*hp
            for i in range(4):
                x=-w/2+bw*(i+.5); m.quad((x-1.25,-.04,z+.1),(x+1.25,-.04,z+.1),(x+1.25,-.04,z+2.35),(x-1.25,-.04,z+2.35),'#ffffff',VENTANA,VT(r.choice([0,1,2,2,1])),ao=.5); k=r.random()
                if q:
                    if k<.5: m.box(x+.5,-.95,z+.1,x+1.25,-.45,z+.7,'#eef0f5')
                    if k>.45: [m.quad((x-1.2+j*.48,-.9,z+1.25),(x-.8+j*.48,-.9,z+1.25),(x-.8+j*.48,-.9,z+2.0),(x-1.2+j*.48,-.9,z+2.0),['#ff9fb8','#ffffff','#8fd0f0','#ffe08a'][(j+p)%4]) for j in range(3)]
            m.box(-w/2,-1.2,z-.14,w/2,0,z,'#e9e4ec',skip='+y'); m.box(-w/2,-1.22,z,w/2,-1.12,z+1.0,['#f6f0f4','#dfe8ee'][p%2])
            if q: [m.box(x-.06,-1.2,z,x+.06,0,z+2.6,'#e9e4ec',skip='+y') for x in(-w/2+bw,0,w/2-bw)]
        for i in range(2): x=-w*.25+i*w*.5; m.quad((x-w*.235,-.06,.15),(x+w*.235,-.06,.15),(x+w*.235,-.06,3.2),(x-w*.235,-.06,3.2),'#ffffff',VENTANA,TIE(1),ao=.3)
        m.box(-w/2+.1,-.5,3.25,w/2-.1,0,4.05,'#17925a',NEON if 0 else LISO,skip='+y'); m.box(-w/2+.1,-.53,3.52,w/2-.1,-.5,3.72,'#ff8a2a',skip='+y'); apaisado(m,0,3.27,3.0,4,-.58,q); cartel(m,w/2-.4,-1.9,-1.3,h0+.4,h0+3.4,5,q); lados(m,w,d,pisos,h0,hp,3,q,r,'#e9e4ec'); azotea(m,w,d,H,q,r); return m,w,d,H+1
    if var==3:                                                           # casa antigua con faroles
        w,d=10.5,11; h0=3.6; W1='#5a3a30'; H=panel(m,w,d,1,[h0,3.0],3,'#f2e6d2',LISO)
        for s in(0,1):                                                   # techo bajo sobre la vereda y techo principal
            z0=h0-.05 if s==0 else H-.05; e=1.35 if s==0 else 1.0; t=celda(6,11); n=3 if q else 1; h=.95 if s==0 else 2.1; y1=.05 if s==0 else d/2
            for a,b in(((-w/2-.5,-e,-1),(w/2+.5,y1,1)),) if s==0 else (((-w/2-e,-e,-1),(w/2+e,y1,1)),((-w/2-e,d+e,1),(w/2+e,d/2,-1))):
                x0,x1=a[0],b[0]
                for i in range(n):
                    u,v=x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n; Q=[(u,a[1],z0),(v,a[1],z0),(v,b[1],z0+h),(u,b[1],z0+h)]; Q=Q if a[2]<0 else [Q[1],Q[0],Q[3],Q[2]]; m.quad(*Q,'#ffffff',LISO,t); m.quad(*[(p[0],p[1],p[2]-.12) for p in (Q[1],Q[0],Q[3],Q[2])],W1)
                m.box(x0,a[1]-.06 if a[2]<0 else a[1],z0-.16,x1,a[1] if a[2]<0 else a[1]+.06,z0+.06,'#39435e')
        for s in(-1,1): X=s*w/2; m.f([(X,0,H),(X,d,H),(X,d/2,H+1.9)][::s],'#f2e6d2'); q and m.viga((X+s*1.02,-1.0,H),(X+s*1.02,d/2,H+2.15),.16,W1); q and m.viga((X+s*1.02,d+1,H),(X+s*1.02,d/2,H+2.15),.16,W1)
        m.box(-w/2-1.05,d/2-.22,H+1.98,w/2+1.05,d/2+.22,H+2.38,'#39435e')
        for x in(-w/2,-w/6,w/6,w/2): m.box(x-.12,-.1,0,x+.12,0,H,W1,skip='+y')
        for z in(h0-.2,h0+.35,H-.25): m.box(-w/2,-.12,z,w/2,0,z+.16,W1,skip='+y')
        for i in range(3): x=-w/3+i*w/3; m.quad((x-1.3,-.04,h0+.95),(x+1.3,-.04,h0+.95),(x+1.3,-.04,H-.35),(x-1.3,-.04,H-.35),'#ffffff',VENTANA,VT(2),ao=.4)
        m.quad((-w*.47,-.06,.1),(w*.47,-.06,.1),(w*.47,-.06,3.2),(-w*.47,-.06,3.2),'#ffffff',VENTANA,TIE(0),ao=.3); farolillos(m,-w*.46,w*.46,2.85,5,q,-1.15); apaisado(m,0,h0+.95,4.2,7,-.3,q) if 0 else cartel(m,w/2-.25,-1.3,-.3,h0+.9,h0+3.1,2,q)
        for s in(-1,1):
            o=M(); [vano(o,i*d*.26,h0+.75,1.4,1.3,VT(2 if i==s else 1),W1,q) for i in(-1,0,1)]; [vano(o,i*d*.26,.9,1.4,1.5,VT(2),W1,q) for i in(-1,1)]; banda(o,d,h0-.1,.16,W1,q); banda(o,d,0,.6,'#6a4638',q); en_lado(m,o,w,d,s)
        o=M(); [vano(o,i*w*.28,h0+.75,1.4,1.3,VT(1),W1,0) for i in(-1,0,1)]; en_atras(m,o,w,d); return m,w,d,H+2.4
    w,d,pisos,hp,h0=20,15,6,3.8,5; H=panel(m,w,d,pisos,[h0]+[hp]*pisos,4,'#ffffff',PINTURA)   # gran almacén con torre redonda en la esquina
    for p in range(pisos):
        z=h0+p*hp; m.quad((-w*.16,-.04,z+.5),(w/2-.5,-.04,z+.5),(w/2-.5,-.04,z+hp-.6),(-w*.16,-.04,z+hp-.6),'#ffffff',VENTANA,(lambda c:(c[0],c[1],c[2],c[3]))(VT([0,1,0,2][p%4])),ao=.3); m.box(-w*.18,-.3,z-.12,w/2+.15,0,z+.16,'#f4f1f8',skip='+y')
        if q: [m.box(x-.07,-.28,z+.16,x+.07,0,z+hp-.12,['#ff6fb4','#5ff0e0','#ffd23f'][(k+p)%3],NEON,skip='+y') for k,x in enumerate([-w*.16+(w*.66-.5)*j/5 for j in range(1,5)])]
    cx,cy,cr=-w/2+3.5,2.9,3.5; m.cyl((cx,cy,0),cr,H+4.5,20 if q else 10,'#f4f1f8',PINTURA); m.cyl((cx,cy,H+4.5),cr+.2,.5,20 if q else 10,'#ff4f8f',NEON); m.cyl((cx,cy,h0-.2),cr+.25,.35,20 if q else 10,'#ff4f8f',NEON)
    for k,(i,z) in enumerate(((0,h0+1),(9,h0+1+hp*2.3),(13,h0+1+hp*4.6))):
        for a in(-1.05,-.1) if k%2==0 else(-.58,): A=-math.pi/2+a*.75; u=Vector((math.cos(A),math.sin(A),0)); s=Vector((-u.y,u.x,0)); c=Vector((cx,cy,0))+u*(cr+.06); W2=.95; h=7.4; m.quad(c-s*W2+Vector((0,0,z)),c+s*W2+Vector((0,0,z)),c+s*W2+Vector((0,0,z+h)),c-s*W2+Vector((0,0,z+h)),'#ffffff',VENTANA,VER([0,13,7,9,6][(k*2+int(a<-1))%5]),ao=0)
    for i in range(2): x=-w*.02+i*w*.33; m.quad((x-w*.15,-.06,.2),(x+w*.15,-.06,.2),(x+w*.15,-.06,3.9),(x-w*.15,-.06,3.9),'#ffffff',VENTANA,TIE([1,2][i]),ao=.4); apaisado(m,x,4.0,3.4,[6,5][i],-.45,q)
    lados(m,w,d,pisos,h0,hp,4,q,r,'#f4f1f8'); azotea(m,w,d,H,q,r); o=M(); pantalla(o,0,0,10,2,q,-.3,'#ff6fb4'); m.add(o,T(w*.16,.6,H+1.2)); return m,w,d,H+6.2

# ---------- monumentos ----------
def torre_tokio(q):
    m=M(); R_,B='#f0502f','#fff6ee'; H=112.
    med=lambda z:17*(1-z/H)**1.75+1.5
    Z=[0,7,14,22,30,38,47,56,65,74,83,92,101,112] if q else [0,14,30,47,65,83,112]
    for i in range(len(Z)-1):
        z0,z1=Z[i],Z[i+1]; w0,w1=med(z0),med(z1); c=R_ if int(z0//15)%2==0 else B; g=.95*(1-z0/H)+.34; p0,p1=max(.6,w0*.26*(1-z0/50)),max(.6,w1*.26*(1-z1/50)); ab=z0<40
        for sx in(-1,1):
            for sy in(-1,1):
                f=lambda w,p,z,a,b:(sx*(w-a*p),sy*(w-b*p),z); m.viga(f(w0,p0,z0,0,0),f(w1,p1,z1,0,0),g,c)
                if ab:
                    for a,b in((1,0),(0,1),(1,1)): m.viga(f(w0,p0,z0,a,b),f(w1,p1,z1,a,b),g*.7,c)
                    for (a,b),(e,h) in(((0,0),(1,0)),((0,0),(0,1)),((1,0),(1,1)),((0,1),(1,1))): m.viga(f(w0,p0,z0,a,b),f(w1,p1,z1,e,h),g*.42,c,n=3); q and m.viga(f(w0,p0,z0,e,h),f(w1,p1,z1,a,b),g*.42,c,n=3)
        if z0>=14:
            for s in(-1,1):
                for a,b in(((-w0,s*w0,z0),(w1,s*w1,z1)),((w0,s*w0,z0),(-w1,s*w1,z1)),((s*w0,-w0,z0),(s*w1,w1,z1)),((s*w0,w0,z0),(s*w1,-w1,z1))): m.viga(a,b,g*.42,c,n=3)
                m.viga((-w1,s*w1,z1),(w1,s*w1,z1),g*.5,c,n=3); m.viga((s*w1,-w1,z1),(s*w1,w1,z1),g*.5,c,n=3)
    for s in(-1,1):                                                      # arcos entre patas
        n=10 if q else 5; w=med(5)-1.5; P=[(math.cos(math.pi*k/n)*w*.72,s*(med(3+math.sin(math.pi*k/n)*10)-.3),3+math.sin(math.pi*k/n)*10) for k in range(n+1)]
        for a,b in zip(P,P[1:]): m.viga(a,b,.55,R_); m.viga((a[1],a[0],a[2]),(b[1],b[0],b[2]),.55,R_)
    for z,w,h in((46,8.6,5.6),(83,4.3,3.6)):                            # miradores
        m.box(-w,-w,z,w,w,z+h,B); m.box(-w-.5,-w-.5,z-.5,w+.5,w+.5,z,'#e6dfe8'); m.box(-w-.5,-w-.5,z+h,w+.5,w+.5,z+h+.5,'#e6dfe8'); m.box(-w-.56,-w-.56,z-.34,w+.56,w+.56,z-.12,'#ffb04a',NEON)
        for a in range(4):
            o=M(); o.quad((-w*.94,-w-.04,z+h*.28),(w*.94,-w-.04,z+h*.28),(w*.94,-w-.04,z+h*.82),(-w*.94,-w-.04,z+h*.82),'#ffe0a8',VENTANA); q and [o.box(x-.08,-w-.1,z+h*.28,x+.08,-w,z+h*.82,B) for x in[-w*.94+w*1.88*k/7 for k in range(8)]]; m.add(o,Matrix.Rotation(a*math.pi/2,4,'Z'))
    for z0,z1,a,c in((112,120,1.1,B),(120,128,.8,R_),(128,137,.5,B),(137,146,.28,R_)): m.viga((0,0,z0),(0,0,z1),a,c,LISO,6,w2=a*.8)
    for z,a in((60,6),(74,4),(98,2.1),(112,1.5)): m.cyl((0,0,z),.01,.01,3,R_) if 0 else [m.esfera((sx*med(z),sy*med(z),z),.34,5,3,'#ffd27a',NEON) for sx in(-1,1) for sy in(-1,1)]
    m.esfera((0,0,146.4),.55,6,4,'#ff3b30',NEON); m.box(-9,-9,0,9,9,6,'#f4eef4',PINTURA if 0 else LISO); m.quad((-7.5,-9.05,.4),(7.5,-9.05,.4),(7.5,-9.05,4.4),(-7.5,-9.05,4.4),'#ffffff',VENTANA,TIE(1)); m.box(-9.4,-9.4,6,9.4,9.4,6.5,R_)
    for sx in(-1,1):
        for sy in(-1,1): w=med(0); p=w*.26; x,y=sx*(w-p/2),sy*(w-p/2); m.box(x-p*.75,y-p*.75,-1,x+p*.75,y+p*.75,1.1,'#d9d4e2')
    return m
def alero(m,w0,w1,z,h,q,col='#ffffff',sube=.55):
    """Techo de templo: cuatro aguas con las puntas levantadas."""
    t=celda(6,11); n=6 if q else 2; c=lambda u:abs(u*2-1)**3*sube
    for a in range(4):
        o=M(); ou=[(-w0+2*w0*i/n,-w0,z+c(i/n)) for i in range(n+1)]; me=[(-w0*.62+2*w0*.62*i/n,-w0*.62,z+h*.3+c(i/n)*.25) for i in range(n+1)]; un=[(-w1+2*w1*i/n,-w1,z+h) for i in range(n+1)]
        for i in range(n): o.quad(ou[i],ou[i+1],me[i+1],me[i],col,LISO,t); o.quad(me[i],me[i+1],un[i+1],un[i],col,LISO,t); B=Vector((0,0,.28)); A=Vector(ou[i]); C=Vector(ou[i+1]); o.quad(A-B,C-B,C,A,'#c8402f'); o.quad(C-B,A-B,Vector((-w1+2*w1*i/n,-w1,z-.1)),Vector((-w1+2*w1*(i+1)/n,-w1,z-.1)),'#8a3328')
        if q: o.viga(ou[0],me[0],.26,'#39435e'); o.viga(me[0],un[0],.26,'#39435e'); o.esfera((-w0,-w0,z+sube-.55),.16,5,3,'#ffcf6a',NEON)
        m.add(o,Matrix.Rotation(a*math.pi/2,4,'Z'))
def pagoda(q):
    m=M(); RJ='#d13a2a'; m.box(-9.5,-9.5,0,9.5,9.5,1.3,'#d9d0c8',cel=celda(3,4)); m.box(-8.3,-8.3,1.3,8.3,8.3,1.7,'#e6ddd4')
    for s in range(4): o=M(); [o.box(-2.2,-9.5-.45*(k+1),0,2.2,-9.5-.45*k,1.3-.32*(k+1)+.1,'#e6ddd4') for k in range(3)]; m.add(o,Matrix.Rotation(s*math.pi/2,4,'Z'))
    z=1.7; w=5.2
    for k in range(5):
        h=4.2-.28*k; e=w+2.9-.15*k; m.box(-w,-w,z,w,w,z+h,'#fff2e2',skip='-z +z')
        for a in range(4):
            o=M(); [o.box(x-.2,-w-.14,z,x+.2,-w,z+h,RJ,skip='+y') for x in(-w+.1,-w*.36,w*.36,w-.1)]; o.box(-w,-w-.16,z+h-.5,w,-w,z+h,RJ,skip='+y'); o.quad((-w*.3,-w-.05,z+.1),(w*.3,-w-.05,z+.1),(w*.3,-w-.05,z+h-.6),(-w*.3,-w-.05,z+h-.6),'#ffc46a',VENTANA,celda(1,3) if k==0 else None)
            if q: [o.quad((x-.55,-w-.05,z+1),(x+.55,-w-.05,z+1),(x+.55,-w-.05,z+h-.9),(x-.55,-w-.05,z+h-.9),'#2f7a62') for x in(-w*.68,w*.68)]; o.box(-w-.9,-w-.95,z-.02,w+.9,-w-.85,z+.9,RJ) if k else None; k and o.box(-w-.9,-w-.95,z-.14,w+.9,-w,z,'#e6d2c0')
            m.add(o,Matrix.Rotation(a*math.pi/2,4,'Z'))
        alero(m,e,w*.84 if k<4 else .5,z+h,1.5 if k<4 else 3.2,q); z+=h+(1.35 if k<4 else 3.2); w*=.86
    m.viga((0,0,z-.2),(0,0,z+7),.3,'#e8b84a',METAL,6,w2=.12); [m.cyl((0,0,z+.8+i*.75),.72-.06*i,.14,10 if q else 6,'#e8b84a',METAL) for i in range(7)]; m.esfera((0,0,z+7.2),.32,7,5,'#ffdf8a',NEON); return m
def torii(q):
    """Portal rojo tan ancho que los carros pasan por debajo."""
    m=M(); RJ='#e2452f'; N='#2b2536'; w=10.6; H=12.5; n=12 if q else 6
    for s in(-1,1): m.viga((s*w,0,1.1),(s*(w-.55),0,H+.1),1.5,RJ,LISO,n,w2=1.25); m.cyl((s*w,0,0),1.05,1.25,n,N,r2=.95)
    m.box(-w-.9,-.42,H-3.1,w+.9,.42,H-2.1,RJ); m.box(-.75,-.5,H-2.1,.75,.5,H,RJ); m.quad((-.55,-.53,H-2),(.55,-.53,H-2),(.55,-.53,H-.1),(-.55,-.53,H-.1),'#ffe7a8',VENTANA); m.quad((.55,.53,H-2),(-.55,.53,H-2),(-.55,.53,H-.1),(.55,.53,H-.1),'#ffe7a8',VENTANA)
    k=10 if q else 4; L=w+3.1; z=lambda u:H+abs(u)**2.4*1.25
    for i in range(k):
        a,b=-1+2*i/k,-1+2*(i+1)/k
        for g,h0,h1,c in((.55,0,1.0,RJ),(.8,1.0,1.55,N)):
            P=[Vector((a*L,-g,z(a)+h0)),Vector((b*L,-g,z(b)+h0)),Vector((b*L,-g,z(b)+h1)),Vector((a*L,-g,z(a)+h1))]; m.quad(*P,c); m.quad(*[Vector((p.x,g,p.z)) for p in(P[1],P[0],P[3],P[2])],c); m.quad(P[3],P[2],Vector((P[2].x,g,P[2].z)),Vector((P[3].x,g,P[3].z)),c); m.quad(P[1],P[0],Vector((P[0].x,g,P[0].z)),Vector((P[1].x,g,P[1].z)),c)
            for u,s in((a,-1),(b,1)):
                if abs(u)>.999: X=u*L; Q=[(X,-g,z(u)+h0),(X,g,z(u)+h0),(X,g,z(u)+h1),(X,-g,z(u)+h1)]; m.quad(*(Q if s>0 else Q[::-1]),c)
    return m
def cerezo(var,q):
    m=M(); H=3.1+var*.7; m.viga((0,0,0),(.18,.05,H*.6),.5,'#6e4a48',LISO,7 if q else 4,w2=.36); m.viga((.18,.05,H*.6),(-.05,0,H),.36,'#6e4a48',LISO,6 if q else 4,w2=.24); A=[(.3,1.7,.5),(2.3,1.8,.7),(4.3,1.7,.4)] if var==0 else [(0,1.9,.6),(1.7,1.6,1.1),(3.2,1.9,.5),(4.9,1.7,.9)]
    for a,rr,z in A: m.viga((0,0,H-.5),(math.cos(a)*rr,math.sin(a)*rr,H+z),.22,'#7a5450',LISO,4,w2=.09); copa(m,(math.cos(a)*rr,math.sin(a)*rr,H+z+.35),1.75,1.25,celda(0,12),13,q,'#c9a3ad','#ffffff',int(a*9)+var)
    copa(m,(0,0,H+2),1.8,1.3,celda(0,12),13,q,'#d4b0ba','#ffffff',77+var)
    for i,(p,k,cod,uv,sm,ao) in enumerate(m.F):                           # las flores casi no se oscurecen entre ellas
        if cod==HOJA: m.F[i]=(p,tuple(min(1,.45+.6*a) for a in k),cod,uv,sm,.45)
    return corteza(m)
def farol_tokio(q):
    m=M(); n=8 if q else 4; o='#2b2536'; m.cyl((0,0,0),.22,.5,n,o,r2=.12); m.viga((0,0,.4),(0,0,4.8),.15,o,LISO,n); m.viga((0,.2,4.6),(0,-1.15,4.6),.09,o); m.viga((0,0,3.9),(0,-.75,4.6),.06,o)
    m.esfera((0,-.95,3.95),.36,9 if q else 6,6 if q else 4,'#ffd9b0',NEON,esc=(1,1,1.3)); m.cyl((0,-.95,4.38),.19,.1,7,'#d8313a'); m.cyl((0,-.95,3.42),.19,.1,7,'#d8313a'); return m
def props_tokio():
    P={}
    for i,(c,c2) in enumerate((('#e8323c','#ffffff'),('#2f7fe0','#eaf6ff'))):
        m=M(); m.box(-.55,-.42,.06,.55,.38,1.95,c); m.quad((-.46,-.44,.85),(.46,-.44,.85),(.46,-.44,1.8),(-.46,-.44,1.8),'#f2fbff',VENTANA)
        for f in range(3):
            for k in range(6): x=-.38+k*.152; m.box(x-.05,-.47,.92+f*.3,x+.05,-.44,1.1+f*.3,['#ff6b6b','#ffd23f','#3fb8a0','#4f8fe0','#ffffff','#a46be0'][(k+f*2+i)%6],LISO,skip='+y')
        m.box(-.4,-.46,.2,.4,-.42,.48,'#26223a'); m.box(-.55,-.44,1.82,.55,-.42,1.95,c2,skip='+y'); m.box(.3,-.46,.56,.42,-.42,.76,'#26223a'); P[f'maquina{i}']=m
    m=M(); [m.cyl((0,s*.52,.34),.33,.05,12,'#2b2536',axis='x') for s in(-1,1)]; [m.cyl((-.01,s*.52,.34),.25,.07,12,'#d9dce6',axis='x') for s in(-1,1)]; V=lambda *p:[Vector(x) for x in p]
    for a,b in(((0,-.52,.34),(0,-.1,.34)),((0,-.1,.34),(0,-.22,.86)),((0,-.22,.8),(0,.34,.78)),((0,-.1,.34),(0,.36,.74)),((0,.52,.34),(0,.34,.95)),((0,-.52,.34),(0,-.2,.74))): m.viga(a,b,.05,'#5fc9b8',METAL)
    m.box(-.08,-.36,.86,.08,-.1,.92,'#3a2b2a'); m.viga((-.25,.34,.98),(.25,.34,.98),.04,'#2b2536'); m.box(-.16,.42,.7,.16,.74,.95,'#c98a5a'); P['bici']=m
    return P
