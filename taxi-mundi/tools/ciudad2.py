# Segunda tanda de edificios: siluetas distintas para que ninguna cuadra se repita.
# Cada función devuelve (malla, ancho, fondo, alto) como en ciudad.py. El frente mira a -y; q=1 cerca, q=0 lejos.
from ciudad import *
LISA,TABLA,LADR,PIEDRA,ROCA,ROCA2=celda(4,4),celda(3,15),celda(5,15),celda(3,4),celda(2,4),celda(6,4)
TEJA,ZINC,KAWARA=celda(0,4),celda(1,4),celda(6,11)
NEGRO='#2c2836'; CREMA='#fff4ee'; HUESO='#f7ead6'; MADERA='#8a5a3c'
VN=(celda(0,15),celda(1,15))                                                   # ventanal de marco negro: con luz y sin luz
def suave(m,k,ao=.3): m.F[k:]=[(*f[:5],ao) for f in m.F[k:]]                     # muros con piezas encimadas: sombra horneada más leve
def V3(r): return celda(r.choice([0,1,1,2]),0)
def VF(r): return celda(r.choice([3,3,4]),0)
def VR(r): return celda(5,0)
def VM(r): return r.choice([VN[0],VN[0],VN[1]])
def cuerpo(m,x0,y0,x1,y1,z0,hs,cel=LISA,q=1,col='#ffffff',code=PINTURA,paso=4.,atras=True,nf=0,ns=3):
    """Muros por piso y por tramo. nf = tramos del frente (un número o los cortes): deben caer entre ventanas, si no la sombra horneada mancha el muro."""
    z=z0
    for h in hs:
        for a,b,fijo,eje,s in((x0,x1,y0,'x',1),(y0,y1,x1,'y',1),(x1,x0,y1,'x',-1),(y1,y0,x0,'y',-1)):
            if not atras and eje=='x' and s<0: continue
            n=(nf if eje=='x' and isinstance(nf,int) and nf else ns if eje=='y' else max(1,round(abs(b-a)/paso))) if q else 1; K=[a+(b-a)*i/n for i in range(n+1)]
            if q and eje=='x' and isinstance(nf,(list,tuple)): K=[x0,*nf,x1][::s]
            for u,v in zip(K,K[1:]):
                P=(lambda t,k:(t,fijo,k)) if eje=='x' else (lambda t,k:(fijo,t,k)); m.quad(P(u,z),P(v,z),P(v,z+h),P(u,z+h),col,code,cel)
        z+=h
    return z
def azotea(m,x0,y0,x1,y1,z,q,col='#d9c6cf',pret=.9,bcol=CREMA,cosas=1,r=None):
    """Losa con pretil, aire acondicionado y tanque."""
    m.quad((x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z),col)
    for a in((x0-.12,y0-.12,x1+.12,y0+.25),(x0-.12,y1-.25,x1+.12,y1+.12),(x0-.12,y0+.25,x0+.25,y1-.25),(x1-.25,y0+.25,x1+.12,y1-.25)): m.box(a[0],a[1],z-.1,a[2],a[3],z+pret,bcol,LISO,skip='-z')
    if cosas and q:
        r=r or random.Random(3); w=x1-x0; d=y1-y0
        for i in range(cosas): x=x0+w*(.2+.6*r.random()); y=y0+d*(.4+.35*r.random()); m.box(x-.7,y-.5,z,x+.7,y+.5,z+.95,'#d6d3de',LISO,skip='-z'); m.cyl((x,y,z+.95),.36,.05,8,'#8a8698')
def agua4(m,x0,y0,x1,y1,z,h,cel=TEJA,q=1,col='#ffffff',code=LISO,ins=None,tapa='#c9694a'):
    """Techo a cuatro aguas; ins = cuánto entra la cumbrera."""
    k=ins if ins is not None else min(x1-x0,y1-y0)/2-.01; a=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]; b=[(x0+k,y0+k),(x1-k,y0+k),(x1-k,y1-k),(x0+k,y1-k)]; f=lambda P,Q,u:(P[0]+(Q[0]-P[0])*u,P[1]+(Q[1]-P[1])*u)
    for i in range(4):
        j=(i+1)%4; L=math.dist(a[i],a[j]); n=max(1,round(L/4)) if q else 1
        for s in range(n): m.quad((*f(a[i],a[j],s/n),z),(*f(a[i],a[j],(s+1)/n),z),(*f(b[i],b[j],(s+1)/n),z+h),(*f(b[i],b[j],s/n),z+h),col,code,cel)
    if b[1][0]-b[0][0]>.1 and b[2][1]-b[1][1]>.1: m.quad(*[(*p,z+h) for p in b],tapa,code)
def agua2(m,x0,y0,x1,y1,z,h,eje='x',cel=TEJA,q=1,al=.6,col='#ffffff',code=LISO,muro='#ffffff',mcel=LISA,bcol=None):
    """Dos aguas. eje x: la cumbrera corre a lo ancho; eje y: el triángulo mira a la calle."""
    k=h/((y1-y0)/2 if eje=='x' else (x1-x0)/2)*al
    if eje=='x':
        ym=(y0+y1)/2; A,B=x0-al,x1+al; n=max(1,round((B-A)/4)) if q else 1
        for i in range(n):
            a=A+(B-A)*i/n; b=A+(B-A)*(i+1)/n; m.quad((a,y0-al,z-k),(b,y0-al,z-k),(b,ym,z+h),(a,ym,z+h),col,code,cel); m.quad((b,y1+al,z-k),(a,y1+al,z-k),(a,ym,z+h),(b,ym,z+h),col,code,cel)
        m.f([(x1,y0,z),(x1,y1,z),(x1,ym,z+h)],muro,PINTURA,[(mcel[0],mcel[1]),(mcel[2],mcel[1]),((mcel[0]+mcel[2])/2,mcel[3])]); m.f([(x0,y1,z),(x0,y0,z),(x0,ym,z+h)],muro,PINTURA,[(mcel[0],mcel[1]),(mcel[2],mcel[1]),((mcel[0]+mcel[2])/2,mcel[3])])
        if bcol and q: m.box(A,y0-al-.04,z-k-.16,B,y0-al+.08,z-k+.06,bcol); m.box(A,y1+al-.08,z-k-.16,B,y1+al+.04,z-k+.06,bcol)
    else:
        xm=(x0+x1)/2; A,B=y0-al,y1+al; n=max(1,round((B-A)/4)) if q else 1
        for i in range(n):
            a=A+(B-A)*i/n; b=A+(B-A)*(i+1)/n; m.quad((x1+al,a,z-k),(x1+al,b,z-k),(xm,b,z+h),(xm,a,z+h),col,code,cel); m.quad((x0-al,b,z-k),(x0-al,a,z-k),(xm,a,z+h),(xm,b,z+h),col,code,cel)
        uv=[(mcel[0],mcel[1]),(mcel[2],mcel[1]),((mcel[0]+mcel[2])/2,mcel[3])]; m.f([(x0,y0,z),(x1,y0,z),(xm,y0,z+h)],muro,PINTURA,uv); m.f([(x1,y1,z),(x0,y1,z),(xm,y1,z+h)],muro,PINTURA,uv)
        if bcol and q:
            for s in(-1,1): m.viga((xm,A,z+h),(xm+s*((x1-x0)/2+al),A,z-k),.2,bcol)
def fila(o,L,n,z,w,h,ce,marco,q,salta=(),code=VENTANA,y0=0):
    """Hilera de ventanas repartidas en un muro de largo L."""
    for i in range(n):
        if i in salta: continue
        vano(o,-L/2+L*(i+.5)/n,z,w,h,ce(),marco,q,code)
def caras(m,w,d,fn,atras=True,q=1,x=0,y=0):
    """Repite fn(o, largo, q) en los dos costados y atrás de un volumen centrado en x con frente en y."""
    for s in(-1,1): o=M(); fn(o,d,q); m.add(o,T(x+s*w/2,y+d/2,0,s*math.pi/2))
    if atras: o=M(); fn(o,w,0); m.add(o,T(x,y+d,0,math.pi))
def rotulo(m,x,z,w,i,y=-.3,al=None):
    """Letrero apaisado: 0 a 7 los de siempre, 8 a 15 los nuevos."""
    c=celda((i%4)*2,(6 if i<8 else 14)+((i%8)//4)*.5,2,.5); h=w/4; m.box(x-w/2,y,z,x+w/2,y+.4 if y>=0 else min(0,y+.4),z+h,'#f6e6ea',LISO,skip='-y'); m.quad((x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h),'#ffffff',VENTANA,c,ao=0)
def tiendas(m,w,n,z,h,k0,q,tol=None,x=0,alto=4.1):
    """Escaparates del primer piso; el juego les cambia el giro en cada edificio."""
    TI=[celda(0,1,2,1),celda(2,1,2,1),celda(4,1,2,1),celda(6,1,2,1),celda(0,2,2,1),celda(2,2,2,1),celda(4,2,2,1),celda(6,2,2,1),celda(0,13,2,1),celda(2,13,2,1),celda(4,13,2,1),celda(6,13,2,1)]
    for i in range(n):
        X=x-w/2+w*(i+.5)/n; tienda(m,X,w/n*.88,h,TI[(k0+i*5)%12],z)
        if tol is not None: toldo(m,X,alto,w/n*.86,celda(3+(tol+i)%4,3),1.3,.55,q)
def arco(m,x,W,z0,z1,q,S,cel=None,code=VENTANA,y=0,fondo='#ffb868',sube=.75,ceja=1.18):
    """Vano con arco: relleno, medio punto y jamba de piedra."""
    if cel: m.quad((x-W/2,y-.05,z0),(x+W/2,y-.05,z0),(x+W/2,y-.05,z1),(x-W/2,y-.05,z1),'#ffffff',code,cel,ao=.5)
    else: m.quad((x-W/2,y-.05,z0),(x+W/2,y-.05,z0),(x+W/2,y-.05,z1),(x-W/2,y-.05,z1),fondo,LISO)
    ns=8 if q else 4; ar=[(x+math.cos(math.pi*g/ns)*W/2,z1+math.sin(math.pi*g/ns)*W/2*sube) for g in range(ns+1)]; m.f([(p[0],y-.05,p[1]) for p in ar],fondo,VENTANA if cel and code==VENTANA else LISO)
    if q:
        pts=[(x+W/2,z0)]+ar+[(x-W/2,z0)]; out=[(x+(px-x)*ceja,pz if pz<=z0+.01 else z1+(pz-z1)*(ceja+.06)) for px,pz in pts]
        for g in range(len(pts)-1): A,B,C,D=pts[g],pts[g+1],out[g+1],out[g]; m.quad((A[0],y-.2,A[1]),(D[0],y-.2,D[1]),(C[0],y-.2,C[1]),(B[0],y-.2,B[1]),S); m.quad((A[0],y-.2,A[1]),(B[0],y-.2,B[1]),(B[0],y-.05,B[1]),(A[0],y-.05,A[1]),S); m.quad((D[0],y,D[1]),(C[0],y,C[1]),(C[0],y-.2,C[1]),(D[0],y-.2,D[1]),S)
def baranda(m,x0,x1,y,z,c=None,paso=3.2,h=.95):
    c=c or celda(7,5); n=max(1,round(abs(x1-x0)/paso))
    for i in range(n): a=x0+(x1-x0)*i/n; b=x0+(x1-x0)*(i+1)/n; m.quad((a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h),'#ffffff',LISO,c,ao=0)
def balcon(m,x0,x1,z,q,sal=1.1,c=None,losa=CREMA):
    m.box(x0,-sal,z-.14,x1,0,z+.03,losa,LISO,skip='+y'); baranda(m,x0,x1,-sal+.05,z+.03,c)
    if q:
        c=c or celda(7,5)
        for X,s in((x0+.04,-1),(x1-.04,1)): P=[(X,-sal+.05,z+.03),(X,0,z+.03),(X,0,z+.98),(X,-sal+.05,z+.98)]; m.quad(*(P if s>0 else [P[1],P[0],P[3],P[2]]),'#ffffff',LISO,c,ao=0)
def ojo(o,x,z,R,q,S=CREMA,y=-.05):
    """Ventana redonda con aro."""
    n=14 if q else 8; c=celda(7,3); A=[i/n*math.tau for i in range(n)]; o.f([(x+math.cos(a)*R,y,z+math.sin(a)*R) for a in A],'#ffffff',VENTANA,[((c[0]+c[2])/2+math.cos(a)*(c[2]-c[0])*.47,(c[1]+c[3])/2+math.sin(a)*(c[3]-c[1])*.47) for a in A],ao=.2)
    if q:
        for i in range(n): a,b=A[i],A[(i+1)%n]; P=lambda t,k,yy:(x+math.cos(t)*R*k,yy,z+math.sin(t)*R*k); o.quad(P(a,1,y-.1),P(a,1.2,y-.1),P(b,1.2,y-.1),P(b,1,y-.1),S); o.quad(P(a,1.2,y-.1),P(a,1.2,0),P(b,1.2,0),P(b,1.2,y-.1),S)
def maceta(m,x,y,z,q,c='#ff6f91'):
    if q: m.box(x-.3,y-.3,z,x+.3,y+.3,z+.45,'#c8674a',LISO,skip='-z'); m.esfera((x,y,z+.72),.42,7,4,c if random.Random(x*7+z).random()<.5 else '#5f9a68',HOJA)
def losa_red(m,w,d,z0,z1,col,ra,q,code=LISO,y0=0):
    """Losa de esquinas redondas al frente."""
    n=4 if q else 2; P=[(-w/2,y0+d),(-w/2,y0+ra)]+[(-w/2+ra-math.cos(a)*ra,y0+ra-math.sin(a)*ra) for a in [math.pi/2*i/n for i in range(1,n+1)]]+[(w/2-ra+math.sin(a)*ra,y0+ra-math.cos(a)*ra) for a in [math.pi/2*i/n for i in range(0,n+1)]]+[(w/2,y0+d)]
    for i in range(len(P)): a,b=P[i],P[(i+1)%len(P)]; m.quad((*a,z0),(*b,z0),(*b,z1),(*a,z1),col,code)
    m.f([(*p,z1) for p in P],col,code); m.f([(*p,z0) for p in P[::-1]],col,code)

# ---------- La Playa ----------
def villa(q):                                      # mediterránea: torre, arcos y buganvilla
    m=M(); r=random.Random(5); d=13; w=18; cuerpo(m,-w/2,0,4,d,0,[4.4,3.6],LISA,q,nf=3); cuerpo(m,4,-.0,w/2,8,0,[4.4,3.6,4.2],LISA,q,nf=1,ns=2); cuerpo(m,4,8,w/2,d,0,[4.4,3.6],LISA,0)
    agua2(m,-w/2,0,4.2,d,8,2.3,'x',TEJA,q,.7,bcol=MADERA); agua4(m,4-.7,-.7,w/2+.7,8.7,12.2,2.1,TEJA,q); m.box(3.4,-.6,12.05,w/2+.6,8.6,12.22,MADERA); m.quad((4,8,8),(w/2,8,8),(w/2,d,8),(4,d,8),'#e0c8c0')
    for i in range(3): arco(m,-6.9+i*4.1,2.7,.1,2.6,q,HUESO,celda(0 if i!=1 else 2,13,2,1))
    arco(m,6.5,2.2,.1,2.5,q,HUESO,celda(1,3),LISO)
    for i in range(3): vano(m,-6.9+i*4.1,5.2,1.5,2.0,VR(r),HUESO,q)
    balcon(m,-8.4,-1.4,4.75,q,1.0); vano(m,6.5,5.3,1.6,1.9,VR(r),HUESO,q)
    for x in(5.4,7.6): arco(m,x,1.3,8.9,10.4,q,HUESO,celda(5,0))
    for s in(-1,1):
        o=M(); L=d if s<0 else 8; fila(o,L,3 if s<0 else 2,1.1,1.3,1.7,lambda:VR(r),HUESO,q); fila(o,L,3 if s<0 else 2,5.3,1.3,1.7,lambda:VR(r),HUESO,q); m.add(o,T(s*w/2,L/2,0,s*math.pi/2))
    o=M(); fila(o,w,5,1.1,1.3,1.7,lambda:VR(r),HUESO,0); fila(o,w,5,5.3,1.3,1.7,lambda:VR(r),HUESO,0); m.add(o,T(0,d,0,math.pi))
    c=celda(5,5)
    for i in range(9 if q else 4): x=-8.6+r.random()*3; z=2.6+r.random()*3.6; t=.8*(1 if q else 1.5); m.quad((x-t,-.3-.04*i,z-t),(x+t,-.3-.04*i,z-t),(x+t,-.5-.04*i,z+t),(x-t,-.5-.04*i,z+t),'#ffffff',HOJA,c,ao=.4)
    m.box(-w/2-.06,-.1,0,w/2+.06,0,.35,'#d9b8a0',LISO,skip='+y'); m.box(-5,8,8.6,-4,9,11.6,'#f0dccb'); return m,w,d,12.3
def motel(q):                                      # dos pisos, corredor abierto, escalera y tótem de neón
    m=M(); r=random.Random(6); w,d=26,11; H=cuerpo(m,-w/2,0,w/2,d,0,[3.3,3.3],LISA,q,nf=7); n=7; bw=w/n
    m.box(-w/2-.3,-1.9,3.2,w/2+.3,0,3.42,CREMA,LISO,skip='+y'); m.box(-w/2-.5,-2.2,H,w/2+.5,d+.3,H+.35,CREMA,top='#d9c6cf'); m.box(-w/2-.55,-2.26,H+.1,w/2+.55,-2.2,H+.2,'#ff8ea6',NEON,skip='+y'); baranda(m,-w/2,w/2-2.4,-1.85,3.42,None,3.4)
    for i in range(n+1): x=-w/2+.1+i*(w-.2)/n; m.box(x-.09,-1.9,0,x+.09,-1.72,H,'#ff8ea6' if i%2 else CREMA,LISO,skip='-z +z')
    for z in(0,3.42):
        for i in range(n):
            x=-w/2+bw*(i+.5); tr=i%2; m.quad((x-1.35+tr*1.9,-.05,z+.08),(x-.35+tr*1.9,-.05,z+.08),(x-.35+tr*1.9,-.05,z+2.25),(x-1.35+tr*1.9,-.05,z+2.25),['#7ff0dd','#ffb0c0','#ffe08a'][i%3],LISO,celda(1,3)); vano(m,x+.75-tr*1.3,z+.95,1.7,1.25,V3(r),CREMA,q)
    for k in range(9 if q else 3): N=9 if q else 3; a=k/N; m.box(w/2-2.4+a*2.1,-3.1,a*3.3,w/2-2.4+(a+1/N)*2.1,-2.0,a*3.3+3.3/N,'#efdfe4',LISO)
    if q: m.viga((w/2-2.4,-3.1,1),(w/2-.3,-3.1,4.3),.07,NEGRO)
    caras(m,w,d,lambda o,L,Q:(fila(o,L,3 if L<12 else 7,1.1,1.5,1.2,lambda:V3(r),CREMA,Q),fila(o,L,3 if L<12 else 7,4.5,1.5,1.2,lambda:V3(r),CREMA,Q)),True,q)
    X=-w/2+1.6; m.box(X-.18,-2.9,0,X+.18,-2.6,12.5,'#ffffff',METAL); m.box(X-.2,-3.0,6.9,X+4.6,-2.5,8.5,'#2a1e5c',LISO); m.quad((X-.2,-3.02,7.1),(X+4.6,-3.02,7.1),(X+4.6,-3.02,8.3),(X-.2,-3.02,8.3),'#ffffff',VENTANA,celda(6,14.5,2,.5),ao=0); m.quad((X+4.6,-2.48,7.1),(X-.2,-2.48,7.1),(X-.2,-2.48,8.3),(X+4.6,-2.48,8.3),'#ffffff',VENTANA,celda(6,14.5,2,.5),ao=0)
    for a,b in(((X-.9,10.9),(X+1.8,12.3)),((X+1.8,12.3),(X+1.2,9.2)),((X+1.2,9.2),(X+3.4,8.8))): m.viga((a[0],-2.75,a[1]),(b[0],-2.75,b[1]),.2,'#ffd23f',NEON)
    return m,w,d,H+.4
def vidrio(q):                                     # condominio alto de vidrio con losas curvas
    m=M(); r=random.Random(7); w,d=18,15; n=8; h=3.35; z=5.2
    losa_red(m,w,d,0,.3,'#d9cfe0',2.5,q); cuerpo(m,-w/2+1.6,1.6,w/2-1.6,d,.3,[4.9],LISA,q,'#ffffff',PINTURA); m.quad((-w/2+2.2,1.55,.5),(w/2-2.2,1.55,.5),(w/2-2.2,1.55,4.6),(-w/2+2.2,1.55,4.6),'#ffffff',VENTANA,celda(2,13,2,1),ao=.5)
    for x in((-w/2+1.2,-3.2,3.2,w/2-1.2) if q else (-w/2+1.2,w/2-1.2)): m.cyl((x,.9,.3),.3,4.9,8 if q else 5,'#ffffff',PINTURA)
    for k in range(n):
        o=.0 if k%2 else .7; losa_red(m,w,d,z,z+.3,'#ffffff',3.0,q,PINTURA,-o)
        for x0,x1,y in((-w/2+1.5,w/2-1.5,1.4),):
            N=4 if q else 2
            for i in range(N): a=x0+(x1-x0)*i/N; b=x0+(x1-x0)*(i+1)/N; m.quad((a,y,z+.3),(b,y,z+.3),(b,y,z+h),(a,y,z+h),'#ffffff',VENTANA,r.choice(VN),ao=.6)
        for s in(-1,1):
            X=s*(w/2-.35); N=3 if q else 1
            for i in range(N): a=2.6+(d-3.0)*i/N; b=2.6+(d-3.0)*(i+1)/N; P=[(X,a,z+.3),(X,b,z+.3),(X,b,z+h),(X,a,z+h)]; m.quad(*(P if s>0 else [P[1],P[0],P[3],P[2]]),'#ffffff',VENTANA,r.choice(VN),ao=.5)
        for s in(-1,1): P=[(s*(w/2-1.5),1.4,z+.3),(s*(w/2-.35),2.6,z+.3),(s*(w/2-.35),2.6,z+h),(s*(w/2-1.5),1.4,z+h)]; m.quad(*(P if s>0 else [P[1],P[0],P[3],P[2]]),'#ffffff',VENTANA,VN[1],ao=.5)
        if k<n: m.quad((-w/2+3,-o+.06,z+.3),(w/2-3,-o+.06,z+.3),(w/2-3,-o+.06,z+1.25),(-w/2+3,-o+.06,z+1.25),'#86b4cc',VIDRIO)
        if q and k%2==0: [maceta(m,x,.7-o,z+.3,q) for x in(-w/2+3.2+r.random()*3,w/2-3.4-r.random()*3)]
        z+=h
    cuerpo(m,-w/2+.4,d-.3,w/2-.4,d,5.2,[n*h],LISA,0); losa_red(m,w,d,z,z+.5,'#ffffff',3.,q,PINTURA); m.box(-4,5,z+.5,4,11,z+3.4,'#ffffff',PINTURA,skip='-z'); m.box(-4.1,4.9,z+2.9,4.1,4.98,z+3.1,'#8fdcff',NEON); return m,w,d,z+.5
def diner(q):                                      # un piso, puntas redondas, cromo y neón
    m=M(); w,d=17,10; n=7 if q else 4; R=d/2; L=w/2-R
    def anillo(z0,z1,col,code,cel=None,g=0):
        P=[(-L,d+g)]+[(-L-math.sin(math.pi*i/n)*(R+g),R+math.cos(math.pi*i/n)*(R+g)) for i in range(1,n)]+[(-L,-g),(0,-g),(L,-g)]+[(L+math.sin(math.pi*i/n)*(R+g),R-math.cos(math.pi*i/n)*(R+g)) for i in range(1,n)]+[(L,d+g)]
        for i in range(len(P)): a,b=P[i],P[(i+1)%len(P)]; m.quad((*a,z0),(*b,z0),(*b,z1),(*a,z1),col,code,cel,ao=.7)
        return P
    anillo(0,1.1,'#ffffff',PINTURA); anillo(1.1,1.3,'#ffffff',METAL,None,.08); anillo(1.3,3.1,'#ffffff',VENTANA,VN[0]); anillo(3.1,3.3,'#ffffff',METAL,None,.1); P=anillo(3.3,4.3,'#ffffff',PINTURA,None,.25); anillo(3.55,3.68,'#ff8ea6',NEON,None,.3); anillo(3.92,4.05,'#7ff5dc',NEON,None,.3); m.f([(*p,4.3) for p in P],'#e6d3dc')
    m.box(-1.4,-1.1,0,1.4,.2,3.4,'#ffffff',METAL,skip='+y -z'); m.quad((-1.1,-1.13,.1),(1.1,-1.13,.1),(1.1,-1.13,2.9),(-1.1,-1.13,2.9),'#ffffff',VENTANA,celda(2,3),ao=0); m.box(-1.9,-1.5,3.3,1.9,.3,3.6,'#ffffff',METAL)
    rotulo(m,0,4.5,7.6,14,1.0); [m.viga((x,1.3,4.2),(x,1.3,5),.2,NEGRO) for x in(-3,3)]
    if q:
        for a in range(5): t=a*math.tau/5+.314; m.viga((5.9,2.5,6.3),(5.9+math.sin(t)*1.1,2.5,6.3+math.cos(t)*1.1),.28,'#ffd23f',NEON,3,.02)
        m.viga((5.9,2.5,4.3),(5.9,2.5,6.2),.14,NEGRO)
    return m,w,d,4.4
def muralista(q):                                  # galpón de arte con mural enorme
    m=M(); r=random.Random(9); w,d=19,13; H=cuerpo(m,-w/2,0,w/2,d,0,[4.4,3.8],LADR,q); azotea(m,-w/2,0,w/2,d,H,q,cosas=2,bcol='#ffffff',r=r)
    m.quad((-w/2+.5,-.06,4.5),(w/2-4.2,-.06,4.5),(w/2-4.2,-.06,H-.1),(-w/2+.5,-.06,H-.1),'#ffffff',LISO,celda(6,15,2,1),ao=.3); tiendas(m,w*.72,2,.2,3.4,8,q,2,-w*.13); vano(m,w/2-2.1,4.9,2.6,2.3,VN[0],NEGRO,q); m.quad((w/2-3.6,-.06,.1),(w/2-.6,-.06,.1),(w/2-.6,-.06,3.2),(w/2-3.6,-.06,3.2),'#8fb0c8',METAL,ZINC)
    for s in(-1,1):
        o=M(); mural(o,-d*.14,3.9,7.2,1+(s>0),q); vano(o,d*.33,4.9,2.2,2,VM(r),NEGRO,q); vano(o,d*.33,1,2.2,2,VM(r),NEGRO,q); m.add(o,T(s*w/2,d/2,0,s*math.pi/2))
    o=M(); fila(o,w,4,5,2.2,2,lambda:VM(r),NEGRO,0); m.add(o,T(0,d,0,math.pi)); rotulo(m,w/2-2.2,3.5,3.4,13,-.5)
    if q: m.cyl((-5,8,H),1.5,2.6,12,'#b98a6a',cel=TABLA); m.cyl((-5,8,H+2.6),1.65,1.1,12,'#8a5a3c',r2=.1); [m.viga((x,-.4,H-.2),(x,-1.2,H+.2),.07,NEGRO) for x in(-7,-3,1)]
    return m,w,d,H

# ---------- casas de las afueras ----------
def porche(m,x0,x1,sal,z,q,col,techo=TEJA,tcol='#ffffff',piso='#c9a58a'):
    m.box(x0,-sal,0,x1,0,.35,piso,LISO,skip='+y -z'); n=max(2,round((x1-x0)/3.4)); [m.box(x-.1,-sal+.1,.35,x+.1,-sal+.3,z,col,LISO,skip='-z +z') for x in [x0+.2+(x1-x0-.4)*i/n for i in range(n+1)]]
    m.quad((x0-.3,-sal-.4,z),(x1+.3,-sal-.4,z),(x1+.3,.02,z+1.1),(x0-.3,.02,z+1.1),tcol,LISO,techo); m.box(x0-.3,-sal-.4,z-.16,x1+.3,-sal-.25,z+.02,col)
    if q: baranda(m,x0+.2,(x0+x1)/2-1,-sal+.2,.35,None,2.8,.8); baranda(m,(x0+x1)/2+1,x1-.2,-sal+.2,.35,None,2.8,.8)
def tablas(q):                                     # casa de madera pintada, con porche
    m=M(); r=random.Random(10); w,d=12,10; H=cuerpo(m,-w/2,0,w/2,d,0,[3.2,3],TABLA,q,nf=3); agua2(m,-w/2,0,w/2,d,H,3.1,'y',ZINC,q,.55,'#c8b6c6',METAL,mcel=TABLA,bcol=CREMA); porche(m,-w/2,w/2,2.3,2.8,q,CREMA,ZINC,'#c8b6c6')
    m.quad((-.6,-.06,.35),(.6,-.06,.35),(.6,-.06,2.5),(-.6,-.06,2.5),'#ff9f8a',LISO,celda(2,3)); [vano(m,x,1,1.6,1.4,V3(r),CREMA,q) for x in(-3.6,3.6)]; [vano(m,x,4.1,1.3,1.4,V3(r),CREMA,q) for x in(-3.6,0,3.6)]; vano(m,0,6.7,1.0,1.1,celda(7,3),CREMA,q)
    caras(m,w,d,lambda o,L,Q:(fila(o,L,3,1,1.3,1.4,lambda:V3(r),CREMA,Q),fila(o,L,3,4.1,1.3,1.4,lambda:V3(r),CREMA,Q)),True,q); m.box(3.4,6,H+.5,4.3,6.9,H+3.6,'#c97a62',LISO,cel=LADR); return m,w,d,H+3.1
def moderna(q):                                    # dos cubos cruzados, madera y vidrio
    m=M(); r=random.Random(11); w,d=16,12; cuerpo(m,-w/2,1.5,w/2,d,0,[3.4],LISA,q); cuerpo(m,-w/2+1.5,-.6,3.5,9,3.4,[3.3],LISA,q); m.quad((-w/2+1.5,9,3.4),(-w/2+1.5,-.6,3.4),(3.5,-.6,3.4),(3.5,9,3.4),'#e9dde4'); azotea(m,-w/2+1.5,-.6,3.5,9,6.7,q,pret=.25,cosas=1,r=r); m.quad((-w/2,1.5,3.42),(w/2,1.5,3.42),(w/2,d,3.42),(-w/2,d,3.42),'#dccfd6')
    m.box(-w/2+1.3,-.75,3.3,3.7,-.55,3.42,NEGRO); m.box(-w/2+1.3,-.75,6.7,3.7,-.5,6.95,NEGRO)
    for i in range(3): x=-4.7+i*3.1; m.quad((x-1.4,-.63,3.9),(x+1.4,-.63,3.9),(x+1.4,-.63,6.3),(x-1.4,-.63,6.3),'#ffffff',VENTANA,VN[i%2],ao=.4)
    m.quad((-w/2+.4,1.45,.1),(-1.6,1.45,.1),(-1.6,1.45,3.1),(-w/2+.4,1.45,3.1),'#ffffff',VENTANA,VN[0],ao=.6); m.box(-1.2,1.3,0,3.4,1.5,3.4,'#b9825a',LISO,cel=TABLA,skip='+y'); m.quad((.4,1.26,.1),(1.7,1.26,.1),(1.7,1.26,2.5),(.4,1.26,2.5),'#4a3a44',LISO); m.quad((4.1,1.45,.1),(w/2-.4,1.45,.1),(w/2-.4,1.45,2.7),(4.1,1.45,2.7),'#e2dce6',METAL,ZINC)
    for x in(-w/2+1.9,3.1): m.box(x-.12,-.5,0,x+.12,-.26,3.4,NEGRO,LISO,skip='-z +z')
    caras(m,w,d-1.5,lambda o,L,Q:fila(o,L,3,1,1.9,1.5,lambda:VM(r),NEGRO,Q),True,q,0,1.5)
    for s,X in((-1,-w/2+1.5),(1,3.5)): o=M(); fila(o,9.6,2,4.3,2.2,1.5,lambda:VM(r),NEGRO,q); m.add(o,T(X,4.2,0,s*math.pi/2))
    if q: [m.esfera((x,.6,.5),.6,7,5,c,HOJA) for x,c in((-7,'#5f9a68'),(-5.6,'#8fbf6a'),(2.4,'#5f9a68'))]; baranda(m,3.7,w/2-.2,1.7,3.42)
    return m,w,d,6.9
def teja(q):                                       # casa de campo con tejas, garaje y jardín
    m=M(); r=random.Random(12); w,d=15,10; cuerpo(m,-w/2,0,3.2,d,0,[3.1,2.9],LISA,q,nf=3); cuerpo(m,3.2,1.4,w/2,d,0,[3.1],LISA,q); agua2(m,-w/2,0,3.2,d,6,2.6,'x',TEJA,q,.7,bcol=MADERA); agua2(m,3.2,1.4,w/2,d,3.1,1.7,'x',TEJA,q,.5,bcol=MADERA)
    m.box(-2.9,-1.3,0,-.5,0,2.7,'#ffffff',PINTURA,skip='+y -z'); m.add((lambda o:(agua2(o,-2.9,-1.3,-.5,.2,2.7,1.0,'y',TEJA,0,.35),o)[1])(M())); m.quad((-2.3,-1.35,.1),(-1.1,-1.35,.1),(-1.1,-1.35,2.3),(-2.3,-1.35,2.3),'#ffffff',LISO,celda(1,3))
    [vano(m,x,1,1.5,1.4,VR(r),HUESO,q) for x in(-5.4,1.4)]; [vano(m,x,3.9,1.3,1.4,VR(r),HUESO,q) for x in(-5.4,-1.7,1.4)]; m.quad((4,1.35,.1),(w/2-.7,1.35,.1),(w/2-.7,1.35,2.5),(4,1.35,2.5),'#d9b48a',LISO,TABLA)
    caras(m,w,d,lambda o,L,Q:fila(o,L,3 if L<12 else 4,1,1.3,1.4,lambda:VR(r),HUESO,Q),True,q); m.box(-6.4,6.6,6.4,-5.4,7.6,10,'#d99a7a',LISO,cel=LADR)
    if q: [m.esfera((x,-.55,.35),.5,7,5,c,HOJA) for x,c in((-6.6,'#ff8fb0'),(-5.6,'#5f9a68'),(-4.5,'#ffd23f'),(.6,'#5f9a68'),(1.8,'#ff8fb0'))]
    return m,w,d,8.6
def cabana(q):                                     # cabaña de troncos con techo hasta abajo
    m=M(); r=random.Random(13); w,d=10,11; H=7.6; cuerpo(m,-3.6,0,3.6,d,0,[2.6],TABLA,q,'#c98f62',LISO)
    for s in(-1,1):
        n=3 if q else 1
        for i in range(n): a=-1.1+(d+2)*i/n; b=-1.1+(d+2)*(i+1)/n; P=[(s*5.1,a,.5),(s*5.1,b,.5),(0,b,H),(0,a,H)]; m.quad(*(P if s>0 else [P[1],P[0],P[3],P[2]]),'#ffffff',PINTURA,TABLA)
        m.viga((s*5.1,-1.1,.5),(0,-1.1,H),.26,MADERA); m.viga((s*5.1,d+.9,.5),(0,d+.9,H),.26,MADERA)
    for y,f in((0,1),(d,-1)): P=[(-3.6,y,2.6),(3.6,y,2.6),(0,y,H-.3)]; m.f(P[::f],'#c98f62',LISO,[(TABLA[0],TABLA[1]),(TABLA[2],TABLA[1]),((TABLA[0]+TABLA[2])/2,TABLA[3])])
    m.quad((-2.4,-.06,2.9),(2.4,-.06,2.9),(1.0,-.06,5.4),(-1.0,-.06,5.4),'#ffffff',VENTANA,VN[0],ao=.3); m.quad((-.6,-.06,.2),(.6,-.06,.2),(.6,-.06,2.3),(-.6,-.06,2.3),'#a8d0b8',LISO,celda(1,3)); [vano(m,x,.9,1.2,1.2,VR(r),CREMA,q) for x in(-2.2,2.2)]; m.box(-4,-2.2,0,4,0,.25,'#a87650',LISO,skip='+y -z'); m.box(1.4,7,3,2.4,8,H+1,'#ffffff',LISO,cel=ROCA)
    if q: baranda(m,-4,-1.1,-2.1,.25,None,2.8,.85); baranda(m,1.1,4,-2.1,.25,None,2.8,.85)
    return m,w,d,H

# ---------- París ----------
def mansarda(m,w,d,H,q,n,r,t=1.5,h=3.2,S='#fff3e0',oj=False):
    m.box(-w/2-.35,-.5,H-.15,w/2+.35,d+.25,H+.28,S,LISO,skip='-z'); a=[(-w/2,.15),(w/2,.15),(w/2,d),(-w/2,d)]; b=[(-w/2+t*.6,.15+t),(w/2-t*.6,.15+t),(w/2-t*.6,d-t),(-w/2+t*.6,d-t)]
    for i in range(4): j=(i+1)%4; m.quad((*a[i],H+.28),(*a[j],H+.28),(*b[j],H+h),(*b[i],H+h),'#ffffff',METAL,ZINC)
    m.quad(*[(*p,H+h) for p in b],'#8a94aa',METAL)
    for i in range(n):
        if not q and i%2: continue
        x=-w/2+w*(i+.5)/n; m.box(x-.7,.36,H+.5,x+.7,1.6,H+2.3,S,LISO,skip='+y'); m.quad((x-.5,.33,H+.7),(x+.5,.33,H+.7),(x+.5,.33,H+2.1),(x-.5,.33,H+2.1),'#ffffff',VENTANA,celda(7,3) if oj else VF(r),ao=.3); m.box(x-.85,.2,H+2.3,x+.85,1.8,H+2.44,'#8d97ad',METAL)
def brique(q):                                     # ladrillo y piedra, con mirador al centro
    m=M(); r=random.Random(44); w,d=16,13; S='#fff3e0'; H=cuerpo(m,-w/2,0,w/2,d,0,[4.6]+[3.3]*5,LADR,q,nf=5); n=5; bw=w/n
    for k in range(5):
        z=4.6+3.3*k; m.box(-w/2-.05,-.16,z-.14,w/2+.05,0,z+.08,S,LISO,skip='+y')
        for i in range(n):
            if i==2 and k<4: continue
            vano(m,-w/2+bw*(i+.5),z+.5,1.3,2.15,VF(r),S,q)
            if q and k%2==0 and i!=2: baranda(m,-w/2+bw*(i+.5)-.9,-w/2+bw*(i+.5)+.9,-.35,z+.3,celda(6,5),2,.8)
    m.box(-1.75,-1.1,4.4,1.75,0,17.8,S,LISO,skip='+y')
    for k in range(4): z=4.6+3.3*k; m.quad((-1.45,-1.14,z+.5),(1.45,-1.14,z+.5),(1.45,-1.14,z+2.8),(-1.45,-1.14,z+2.8),'#ffffff',VENTANA,celda(3 if k%2 else 4,0),ao=.3); q and m.box(-1.85,-1.2,z+2.95,1.85,-.0,z+3.1,'#d9a07a',LISO,skip='+y')
    agua4(m,-2,-1.3,2,2.7,17.8,2.4,ZINC,0,'#ffffff',METAL)
    for s in(-1,1):
        for k in range(16 if q else 0): z=4.7+k*1.03; W=.62 if k%2 else .4; m.box(min(s*w/2,s*(w/2-W)),-.07,z,max(s*w/2,s*(w/2-W)),0,z+.92,S,LISO,skip='+y')
    caras(m,w,d,lambda o,L,Q:[fila(o,L,3 if L<14 else 4,5.1+3.3*k,1.2,2.1,lambda:VF(r),S,Q) for k in range(5)],True,q); mansarda(m,w,d,H,q,n,r,1.3,2.9,S); tiendas(m,w,2,.25,3.3,8,q,1); rotulo(m,0,4.15,3.4,8,-1.3)
    for s in(-1,1): m.box(s*(w/2-.7)-.5,d*.4,H+2,s*(w/2-.7)+.5,d*.62,H+4.9,'#e2a98a',LISO,cel=LADR)
    return m,w,d,H+3
def entramada(q):                                  # casa antigua de vigas a la vista
    m=M(); r=random.Random(45); w,d=9,12; hs=[3.6,3,3]; z=0; y=0; V=MADERA
    for k,h in enumerate(hs):
        y=-.28*k; cuerpo(m,-w/2,y,w/2,d,z,[h],LISA,q); m.box(-w/2-.05,y-.1,z-.14 if k else 0,w/2+.05,y+.05,z+.14 if k else .3,V if k else '#b8a898',LISO,skip='+y')
        if k:
            for i in range(7): x=-w/2+.1+(w-.2)*i/6; m.box(x-.1,y-.07,z,x+.1,y,z+h,V,LISO,skip='+y -z +z')
            m.box(-w/2,y-.07,z+.75,w/2,y,z+.93,V,LISO,skip='+y')
            if q:
                for s in(-1,1):
                    for a in(0,1): x=s*(w/2-.1-.75*0-(w-.2)/6*.5); m.viga((x-.6,y-.04,z+.95),(x+.6,y-.04,z+h-.1),.13,V) if a==0 else m.viga((x+.6,y-.05,z+.95),(x-.6,y-.05,z+h-.1),.13,V)
            for i in(1,2,3,4): x=-w/2+.1+(w-.2)*(i+.5)/6; m.quad((x-.55,y-.05,z+1.0),(x+.55,y-.05,z+1.0),(x+.55,y-.05,z+2.5),(x-.55,y-.05,z+2.5),'#ffffff',VENTANA,celda(5,0),ao=.3)
        z+=h
    agua2(m,-w/2,y,w/2,d,z,4.6,'y',TEJA,q,.45,bcol=V); o=M(); vano(o,0,z+.9,1.1,1.4,celda(5,0),V,q); m.add(o,T(0,y,0)); tiendas(m,w*.94,1,.3,2.9,3,q,0,0,3.5)
    caras(m,w,d,lambda o,L,Q:[fila(o,L,2 if L>10 else 2,1+3.2*k,1.0,1.4,lambda:celda(5,0),V,Q) for k in range(3)],True,q); m.box(2.4,7,z+1,3.3,8,z+5.2,'#e2a98a',LISO,cel=LADR); return m,w,d,z+4.6
def cupula(q):                                     # esquina curva con cúpula de zinc
    m=M(); r=random.Random(46); w,d=18,14; S='#fff3e0'; R=3.6; cx=-w/2+R; H=cuerpo(m,cx,0,w/2,d,0,[4.6]+[3.3]*4,PIEDRA,q,nf=(-1.5,1.2,3.9,6.6)); cuerpo(m,-w/2,R,cx,d,0,[4.6]+[3.3]*4,PIEDRA,0); n=10 if q else 7; A=[math.pi*(1.0+.5*i/n*1.0) for i in range(n+1)]; N=12 if q else 8
    z=0
    for k,h in enumerate([4.6]+[3.3]*4+[2.6]):
        k0=len(m.F); m.cyl((cx,R,z),R+.5,h,N,'#ffffff',PINTURA,cap=False,cel=PIEDRA); suave(m,k0,.15)
        for a in(-.5*math.pi-.62,-.5*math.pi,-.5*math.pi+.0-1.24,):
            o=M(); (tienda(o,0,2.1,3.2,celda(2,1,1,1)) if k==0 else vano(o,0,.5,1.15,2.1 if k<5 else 1.5,VF(r),S,q)); m.add(o,T(cx+math.cos(a)*(R+.48),R+math.sin(a)*(R+.48),z,a+math.pi/2))
        m.cyl((cx,R,z+h-.14),R+.72,.24,N,S); z+=h
    for i in range(5 if q else 3): K=5 if q else 3; t0=i/K*math.pi/2; t1=(i+1)/K*math.pi/2; m.cyl((cx,R,z+math.sin(t0)*4.4),math.cos(t0)*(R+.45),(math.sin(t1)-math.sin(t0))*4.4,N,'#ffffff',METAL,r2=max(.35,math.cos(t1)*(R+.45)),cap=False,cel=ZINC)
    m.cyl((cx,R,z+4.3),.4,1.0,8,S); m.cyl((cx,R,z+5.3),.5,1.3,8,'#8d97ad',METAL,r2=.02); n=4; x0=cx+R; L=w/2-x0
    for k in range(4):
        zz=4.6+3.3*k; m.box(x0-.2,-.18,zz-.14,w/2+.05,0,zz+.04,S,LISO,skip='+y')
        for i in range(n): vano(m,x0+L*(i+.5)/n+.3,zz+.35,1.3,2.35,VF(r),S,q)
        if k in(0,3): m.box(x0+.3,-.8,zz-.12,w/2,0,zz+.05,S,LISO,skip='+y'); baranda(m,x0+.3,w/2,-.75,zz+.05,celda(6,5),3.2)
    for s in(1,): o=M(); [fila(o,d,3,5.1+3.3*k,1.2,2.1,lambda:VF(r),S,q) for k in range(4)]; m.add(o,T(w/2,d/2,0,math.pi/2))
    o=M(); [fila(o,d-R,3,5.1+3.3*k,1.2,2.1,lambda:VF(r),S,q) for k in range(4)]; m.add(o,T(-w/2,R+(d-R)/2,0,-math.pi/2)); o=M(); [fila(o,w,5,5.1+3.3*k,1.2,2.1,lambda:VF(r),S,0) for k in range(4)]; m.add(o,T(0,d,0,math.pi))
    o=M(); mansarda(o,w-R*1.2,d,H,q,4,r,1.4,3.0,S); m.add(o,T(R*.6,0,0)); tiendas(m,L,2,.25,3.3,1,q,3,x0+L/2+.2); rotulo(m,x0+L/2,4.1,3.4,1,-1.0); return m,w,d,H+3.2
def hotelp(q):                                     # palacete bajo con frontón y columnas
    m=M(); r=random.Random(47); w,d=24,14; S='#fff3e0'; H=cuerpo(m,-w/2,0,w/2,d,0,[4.8,4.4],PIEDRA,q,nf=7); n=7; bw=w/n
    for k,z in enumerate((.9,5.4)):
        for i in range(n):
            x=-w/2+bw*(i+.5)
            if k==0 and i==3: m.quad((x-1.2,-.1,.1),(x+1.2,-.1,.1),(x+1.2,-.1,3.8),(x-1.2,-.1,3.8),'#ffffff',LISO,celda(0,3)); continue
            vano(m,x,z,1.5,2.9,VF(r),S,q)
            if q and k: m.f([(x-1.1,-.16,z+3.15),(x+1.1,-.16,z+3.15),(x,-.16,z+3.75)],S)
    m.box(-w/2-.1,-.25,4.6,w/2+.1,0,4.95,S,LISO,skip='+y'); m.box(-4.4,-.55,0,4.4,-.0,.5,S,LISO,skip='+y'); [m.cyl((x,-.45,.5),.34,8.2,8 if q else 5,S,r2=.28) for x in(-4,-1.9,1.9,4)]; m.box(-4.9,-.95,8.7,4.9,0,9.4,S,LISO,skip='+y'); m.f([(-4.9,-.9,9.4),(4.9,-.9,9.4),(0,-.9,11.7)],S); [m.quad(*(P if s>0 else [P[1],P[0],P[3],P[2]]),'#ffffff',METAL,ZINC) for s in(-1,1) for P in[[(s*5.1,-1,9.4),(s*5.1,3,9.4),(0,3,11.8),(0,-1,11.8)]]]
    caras(m,w,d,lambda o,L,Q:(fila(o,L,3 if L<16 else 6,.9,1.4,2.7,lambda:VF(r),S,Q),fila(o,L,3 if L<16 else 6,5.4,1.4,2.7,lambda:VF(r),S,Q)),True,q); mansarda(m,w,d,H,q,n,r,2.2,3.6,S,True)
    if q: [maceta(m,x,-1,0,1) for x in(-8,-6,6,8)]; [m.box(s*(w/2-1.5)-.5,6,H+2.5,s*(w/2-1.5)+.5,8.4,H+6,S) for s in(-1,1)]
    return m,w,d,H+3.7
def cine(q):                                       # cine art déco con marquesina de focos
    m=M(); w,d=19,15; H=cuerpo(m,-w/2,0,w/2,d,0,[5,4,4],LISA,q,nf=5,ns=4); azotea(m,-w/2,0,w/2,d,H,q,cosas=2); S=CREMA
    for i,(x,h) in enumerate(((-5.2,1.4),(-3.4,2.6),(0,4.2),(3.4,2.6),(5.2,1.4))): W=.9 if i!=2 else 2.2; m.box(x-W,-.7 if i!=2 else -1.0,5,x+W,.4,H+h,'#ffffff',PINTURA,skip='-z'); m.box(x-.08,-.8 if i!=2 else -1.1,5.4,x+.08,-.7 if i!=2 else -1.0,H+h-.5,['#ff8ea6','#ffd23f','#ff5a6e','#ffd23f','#ff8ea6'][i],NEON,skip='+y')
    m.box(-6.4,-3,4.2,6.4,0,5.5,'#b5202f',LISO,skip='+y'); m.quad((-6.3,-3.03,4.3),(6.3,-3.03,4.3),(6.3,-3.03,5.4),(-6.3,-3.03,5.4),'#fff6e0',VENTANA,(.5/8,1-7.5/8,.5/8,1-7.5/8),ao=0); rotulo(m,0,5.6,6.6,10,-2.9); m.box(-3.2,-2.5,5.5,3.2,-.9,7.1,'#7a1f2c',LISO)
    N=16 if q else 0
    for i in range(N): x=-6.2+i*12.4/15; m.box(x-.09,-3.12,4.12,x+.09,-2.95,4.28,'#ffe9a0',NEON)
    m.quad((-5.6,-.06,.1),(5.6,-.06,.1),(5.6,-.06,3.6),(-5.6,-.06,3.6),'#ffffff',VENTANA,celda(2,13,2,1),ao=.6); [mural(m,s*7.6,1.0,2.6,1+(s>0),q) for s in(-1,1)]
    for s in(-1,1): m.quad((s*7.8-1.3,-.06,6),(s*7.8+1.3,-.06,6),(s*7.8+1.3,-.06,11.6),(s*7.8-1.3,-.06,11.6),'#f3dbe2',LISO,celda(4,15))
    r=random.Random(48); caras(m,w,d,lambda o,L,Q:(fila(o,L,4,6.2,1.6,1.5,lambda:V3(r),S,Q),fila(o,L,4,9.6,1.6,1.5,lambda:V3(r),S,Q),banda(o,L,5,.3,S,Q)),True,q); return m,w,d,H
def pasaje(q):                                     # cervecería con bóveda de hierro y vidrio
    m=M(); w,d=15,13; S='#fff3e0'; V='#3f7a6c'; H=cuerpo(m,-w/2,0,w/2,d,0,[4.9],PIEDRA,q); n=8 if q else 5; R=5.2; m.box(-w/2-.2,-.3,H-.1,w/2+.2,d+.2,H+.35,S); rc=celda(1,0)
    P=[(math.cos(math.pi*i/n)*R,H+.35+math.sin(math.pi*i/n)*R*.72) for i in range(n+1)]
    for i in range(n): a,b=P[i],P[i+1]; m.quad((a[0],.6,a[1]),(a[0],d-.6,a[1]),(b[0],d-.6,b[1]),(b[0],.6,b[1]),'#cfeee8',VIDRIO)
    for y,f in((.6,1),(d-.6,-1)): m.f([(p[0],y,p[1]) for p in P][::f],'#ffd99a',VENTANA)
    for y in((.5,3.6,6.5,9.4,d-.5) if q else (.5,d-.5)): [m.viga((a[0]*1.02,y,a[1]+.05),(b[0]*1.02,y,b[1]+.05),.2,V) for a,b in zip(P,P[1:])]
    [m.viga((0,.52,H+.3),(math.cos(t)*R,.52,H+.35+math.sin(t)*R*.72),.13,V) for t in((.5,1.05,1.57,2.1,2.64) if q else (1.57,))]; arco(m,0,4.4,.1,3.3,q,S,celda(4,13,2,1),sube=.45); [tienda(m,x,3.6,3.3,celda(0 if x<0 else 6,13,2,1)) for x in(-5.1,5.1)]; [toldo(m,x,4.2,3.7,celda(5 if x<0 else 6,3),1.4,.6,q) for x in(-5.1,5.1)]; rotulo(m,0,4.55,4.4,8,-.5)
    r=random.Random(49); caras(m,w,d,lambda o,L,Q:fila(o,L,4,1.1,1.5,2.6,lambda:VF(r),S,Q),True,q); return m,w,d,H+1.2

# ---------- Roma ----------
def persianas(m,x,z,w,h,c,q):
    for s in(-1,1): X=x+s*(w/2+.48); u0=c[0]+(c[2]-c[0])*(.0 if s<0 else .5); u1=c[0]+(c[2]-c[0])*(.5 if s<0 else 1); m.quad((X-.38,-.13,z),(X+.38,-.13,z),(X+.38,-.13,z+h),(X-.38,-.13,z+h),'#ffffff',LISO,(u0,c[1],u1,c[3]))
def palazzo(q):                                    # palacio con logia de arcos arriba
    m=M(); r=random.Random(84); w,d=24,14; S=HUESO; cuerpo(m,-w/2,0,w/2,d,0,[5.2],PIEDRA,q,nf=7); cuerpo(m,-w/2,0,w/2,d,5.2,[4.4,4.2],LISA,q,nf=7); H=13.8; n=7; bw=w/n
    for i in range(n):
        x=-w/2+bw*(i+.5); (arco(m,x,2.6,.1,3.1,q,S,celda(1,3),LISO) if i==3 else arco(m,x,1.7,1.3,3.2,q,S,celda(5,0))); vano(m,x,6.3,1.5,2.4,VR(r),S,q)
        if q: (m.f([(x-1.05,-.2,9.05),(x+1.05,-.2,9.05),(x,-.2,9.7)],S) if i%2 else m.box(x-1.05,-.25,9.0,x+1.05,0,9.2,S,LISO,skip='+y'))
        arco(m,x,2.3,10.5,12.0,q,S,None,LISO,0,'#6a4a5c'); baranda(m,x-1.15,x+1.15,-.12,10.45,celda(7,5),3,.8)
    for z in(5.1,9.8,13.5): m.box(-w/2-.15,-.32,z,w/2+.15,0,z+.3,S,LISO,skip='+y')
    caras(m,w,d,lambda o,L,Q:(fila(o,L,3 if L<16 else 6,1.4,1.3,2,lambda:VR(r),S,Q),fila(o,L,3 if L<16 else 6,6.3,1.4,2.3,lambda:VR(r),S,Q),fila(o,L,3 if L<16 else 6,10.6,1.4,1.9,lambda:VR(r),S,Q),banda(o,L,5.1,.3,S,Q)),True,q); m.box(-w/2-.9,-.9,H,w/2+.9,d+.9,H+.3,S); agua4(m,-w/2-.9,-.9,w/2+.9,d+.9,H+.3,1.9,TEJA,q,ins=5)
    if q: m.box(-.9,-.9,5.1,.9,0,5.3,S); baranda(m,-1.6,1.6,-1.1,5.45,celda(6,5)); m.box(-1.6,-1.15,5.25,1.6,0,5.45,S,LISO,skip='+y'); [m.viga((x,-.3,4.6),(x,-1.5,6.6),.07,'#8a5a3c') for x in(-.9,.9)]; [m.quad((x,-.5,5.2),(x,-1.5,6.5),(x,-1.3,4.9),(x,-.45,4.0),c) for x,c in((-.9,'#5fb88a'),(.9,'#e0555a'))]
    return m,w,d,H+2.2
def angosta(q):                                    # casa alta y flaca con pérgola y ropa tendida
    m=M(); r=random.Random(85); w,d=9.5,12; S=HUESO; az=celda(2,15); H=cuerpo(m,-w/2,0,w/2,d,0,[4]+[3.3]*4,LISA,q,nf=2,ns=2); azotea(m,-w/2,0,w/2,d,H,q,'#d98f6a',1.0,'#ffffff',0)
    for k in range(4):
        z=4+3.3*k
        for x in(-2.5,2.5): vano(m,x,z+.75,1.15,1.8,VR(r),S,q); persianas(m,x,z+.7,1.15,1.9,az,q)
        if q and k%2==0: [m.esfera((x+t,-.3,z+.62),.26,6,4,c,HOJA,esc=(1.3,.8,.7)) for x in(-2.5,2.5) for t,c in((-.35,'#ff6f91'),(.35,'#ffd23f'))]
        if q and k in(1,2):
            m.viga((-4.3,-.9,z+.2),(4.3,-.9,z+.2),.03,'#efe6dc')
            for i in range(6): x=-3.4+i*1.3; c=['#ffffff','#ff8fa3','#7fd1c7','#ffd98a','#8d7fd0','#ffffff'][(i+k)%6]; h=.7+.3*(i%2); m.quad((x-.4,-.9,z+.2-h),(x+.4,-.9,z+.2-h),(x+.4,-.9,z+.2),(x-.4,-.9,z+.2),c); m.quad((x+.4,-.88,z+.2-h),(x-.4,-.88,z+.2-h),(x-.4,-.88,z+.2),(x+.4,-.88,z+.2),c)
    for x in(-3.9,0,3.9): [m.box(x-.08,y-.08,H,x+.08,y+.08,H+2.6,MADERA,LISO,skip='-z') for y in(.8,5)]
    for i in range(7 if q else 3): y=.5+i*(5/(6 if q else 2)); m.box(-4.4,y-.06,H+2.55,4.4,y+.06,H+2.7,MADERA)
    for i in range(6 if q else 3): x=-3.8+r.random()*7.6; t=.9 if q else 1.3; m.quad((x-t,.6+i*.7,H+2.5),(x+t,.6+i*.7,H+2.5),(x+t,1.8+i*.7,H+3.1),(x-t,1.8+i*.7,H+3.1),'#ffffff',HOJA,celda(2+i%2*3,5),ao=.3)
    caras(m,w,d,lambda o,L,Q:[fila(o,L,2,4.8+3.3*k,1.1,1.7,lambda:VR(r),S,Q) for k in range(4)],True,q); arco(m,-2.2,2.6,.1,2.5,q,S,celda(4,13,2,1)); arco(m,2.4,1.7,.1,2.4,q,S,celda(1,3),LISO); rotulo(m,-2,3.5,2.8,12,-.35); return m,w,d,H+1
def iglesia(q):                                    # fachada barroca con frontón y campana
    m=M(); w,d=17,22; S=HUESO; cuerpo(m,-w/2,.6,w/2,d,0,[7.2],LISA,q); cuerpo(m,-4.8,.6,4.8,d,7.2,[5.2],LISA,q); m.quad((-w/2,.6,7.2),(w/2,.6,7.2),(w/2,d,7.2),(-w/2,d,7.2),'#ffffff',LISO,TEJA); agua2(m,-4.8,1,4.8,d,12.4,2.2,'y',TEJA,q,.5)
    k0=len(m.F); m.box(-w/2-.1,0,0,w/2+.1,.8,7.6,'#ffffff',PINTURA,skip='-z'); m.box(-5,0,7.6,5,.8,13.2,'#ffffff',PINTURA,skip='-z'); suave(m,k0,.3); m.f([(-5.4,-.1,13.5),(5.4,-.1,13.5),(0,-.1,16)],S); m.f([(5.4,.9,13.5),(-5.4,.9,13.5),(0,.9,16)],S); [m.quad(*(P if s>0 else [P[1],P[0],P[3],P[2]]),S) for s in(-1,1) for P in[[(s*5.5,-.2,13.5),(s*5.5,1,13.5),(0,1,16.1),(0,-.2,16.1)]]]
    for z,W in((7.3,w/2+.3),(13.1,5.4)): m.box(-W,-.35,z,W,.9,z+.45,S)
    for x in(-7.9,-5,-2.3,2.3,5,7.9): m.cyl((x,-.05,.5),.36,6.8,8 if q else 5,S,r2=.3); m.box(x-.5,-.5,0,x+.5,.1,.5,S,LISO,skip='-z')
    for x in(-4.5,-2.1,2.1,4.5): m.cyl((x,-.05,7.75),.28,5.3,8 if q else 5,S,r2=.24)
    for s in(-1,1):                                                            # volutas
        P=[(s*5,.3,7.75),(s*8.2,.3,7.75)]+[(s*(5+3.2*(1-math.sin(t))),.3,7.75+4.25*(1-math.cos(t))) for t in(.35,.7,1.05,1.35)]+[(s*5,.3,12)]; Q=[P[0]]+P[:0:-1]; m.f(P if s>0 else Q,S); m.f([(a,.7,c) for a,b,c in (Q if s>0 else P)],S); m.cyl((s*7.6,-.1,8.4),.62,.7,10 if q else 6,S,axis='y')
    arco(m,0,2.8,.3,4.2,q,S,celda(1,3),LISO); [arco(m,x,1.5,1.4,3.2,q,S,None,LISO,0,'#8a6a74') for x in(-6.5,6.5)]; m.cyl((0,-.12,10.2),1.5,.2,14 if q else 8,S,axis='y'); ojo(m,0,10.2,1.15,q,S,-.16); m.viga((0,.4,16),(0,.4,17.8),.16,'#e8c46a',METAL); m.viga((-.55,.4,17.2),(.55,.4,17.2),.16,'#e8c46a',METAL)
    m.box(-w/2+.3,d-4.4,7.2,-w/2+4.1,d-.6,17,'#ffffff',PINTURA,skip='-z'); agua4(m,-w/2,d-4.7,-w/2+4.4,d-.3,17,2,TEJA,0); [m.add((lambda o:(arco(o,0,1.5,13.6,15,0,S,None,LISO,0,'#5a4058'),o)[1])(M()),T(-w/2+2.2+math.sin(a)*1.9,d-2.5-math.cos(a)*1.9,0,a)) for a in(0,math.pi/2,math.pi,-math.pi/2)]; m.box(-3.4,-1.2,0,3.4,0,.3,'#d9cdbc',LISO,skip='+y')
    o=M(); r=random.Random(86); [arco(o,-8+i*4,1.2,3.0,4.6,q,S,celda(7,3)) for i in range(5)]; m.add(o,T(w/2,d/2+.6,0,math.pi/2)); m.add(o,T(-w/2,d/2-.6,0,-math.pi/2)); return m,w,d,14
def torreon(q):                                    # torre medieval con almenas
    m=M(); r=random.Random(87); w,d=11,11; H=cuerpo(m,-w/2,0,w/2,d,0,[4.2]*5,LADR,q,nf=(0,)); m.box(-w/2-.5,-.5,H-.6,w/2+.5,d+.5,H+.5,'#ffffff',PINTURA,cel=LADR); N=5
    for x,y,a in((0,-.3,0),(w/2+.3,d/2,1),(0,d+.3,0),(-w/2-.3,d/2,1)):
        for i in range(N): t=-w/2+(w)*(i+.5)/N; X,Y=(x+t,y) if a==0 else (x,y+t); m.box(X-(.6 if a==0 else .22),Y-(.22 if a==0 else .6),H+.5,X+(.6 if a==0 else .22),Y+(.22 if a==0 else .6),H+1.6,'#ffffff',PINTURA,cel=LADR if q else None,skip='-z')
        if q: [m.box((x+t if a==0 else x)-.16,(y if a==0 else y+t)-.16,H-1.2,(x+t if a==0 else x)+.16,(y if a==0 else y+t)+.16,H-.6,HUESO) for t in(-4,-2,0,2,4)]
    f=lambda o,L,Q:([arco(o,x,1.0,z,z+1.5,Q,HUESO,celda(5,0)) for z in(5.4,9.6,13.8) for x in((-2.2,2.2) if z!=9.6 else (0,))],[o.box(-L/2,-.1,z,L/2,0,z+.22,HUESO,LISO,skip='+y') for z in(4.2,12.6)])
    f(m,w,q); caras(m,w,d,f,True,q); arco(m,-2.4,2.9,.1,2.6,q,HUESO,celda(2,2,2,1)); arco(m,2.7,1.9,.1,2.5,q,HUESO,celda(1,3),LISO); rotulo(m,-2.4,3.95,3,5,-.4); enredadera(m,3.9,4,1.6,8,r,q); m.viga((0,d/2,H),(0,d/2,H+5),.12,'#8a5a3c')
    m.quad((.06,d/2,H+3.6),(2.2,d/2-.3,H+3.5),(2.2,d/2-.3,H+4.7),(.06,d/2,H+4.9),'#c9313f')
    return m,w,d,H+1.5
def porticos(q):                                   # soportales profundos y tres pisos encima
    m=M(); r=random.Random(88); w,d=20,13; S=HUESO; n=5; bw=w/n; cuerpo(m,-w/2,2.6,w/2,d,0,[4.5],LISA,q,nf=5); H=cuerpo(m,-w/2,0,w/2,d,4.5,[3.5,3.5,3.0],LISA,q,nf=5); m.quad((-w/2,2.6,4.5),(-w/2,0,4.5),(w/2,0,4.5),(w/2,2.6,4.5),'#e9d2bc'); m.quad((-w/2,0,.06),(w/2,0,.06),(w/2,2.6,.06),(-w/2,2.6,.06),'#d9c3ae')
    for i in range(n+1): x=-w/2+.35+(w-.7)*i/n; m.box(x-.35,0,0,x+.35,.7,4.5,'#ffffff',PINTURA,skip='-z +z'); m.box(x-.5,-.12,3.0,x+.5,.8,3.25,S)
    for i in range(n):                                                         # enjutas de los arcos
        x=-w/2+bw*(i+.5); W=bw-.8; ns=8 if q else 4; ar=[(x+math.cos(math.pi*g/ns)*W/2,3.1+math.sin(math.pi*g/ns)*1.05) for g in range(ns+1)]
        for g in range(ns): a,b=ar[g+1],ar[g]; m.quad((a[0],.02,a[1]),(b[0],.02,b[1]),(b[0],.02,4.5),(a[0],.02,4.5),'#ffffff',PINTURA); q and m.quad((b[0],.02,b[1]),(a[0],.02,a[1]),(a[0],.7,a[1]),(b[0],.7,b[1]),S)
        TI=[celda(2,2,2,1),celda(4,13,2,1),celda(0,13,2,1),celda(6,1,2,1),celda(0,2,2,1)]; m.quad((x-1.7,2.55,.2),(x+1.7,2.55,.2),(x+1.7,2.55,3.3),(x-1.7,2.55,3.3),'#ffffff',VENTANA,TI[i],ao=.6)
        for k in range(3): z=4.5+3.5*k; vano(m,x,z+.75,1.3,1.9 if k<2 else 1.3,VR(r),S,q); persianas(m,x,z+.7,1.3,2.0 if k<2 else 1.4,celda(6,0),q)
    for z in(4.4,11.4): m.box(-w/2-.1,-.2,z,w/2+.1,0,z+.25,S,LISO,skip='+y')
    caras(m,w,d,lambda o,L,Q:[fila(o,L,3 if L<14 else 5,5.3+3.5*k,1.2,1.7,lambda:VR(r),S,Q) for k in range(3)],True,q); m.box(-w/2-.8,-.8,H,w/2+.8,d+.8,H+.18,MADERA); agua4(m,-w/2-.8,-.8,w/2+.8,d+.8,H+.18,2.4,TEJA,q,ins=5.4); rotulo(m,0,4.55,3.6,2,-.25); return m,w,d,H+2.6
def casona(q):                                     # casa baja con terraza, escalera y parra
    m=M(); r=random.Random(89); w,d=17,12; S=HUESO; cuerpo(m,-w/2,0,2.5,d,0,[3.6,3.4],LISA,q,nf=3); cuerpo(m,2.5,0,w/2,d,0,[3.6],LISA,q); m.box(-w/2-.6,-.6,6.9,3.1,d+.6,7.05,MADERA); agua4(m,-w/2-.6,-.6,3.1,d+.6,7.05,2.2,TEJA,q); azotea(m,2.5,0,w/2,d,3.6,q,'#d98f6a',.8,'#ffffff',0)
    for x in(3.2,w/2-.5): [m.box(x-.09,y-.09,3.6,x+.09,y+.09,6.2,MADERA,LISO,skip='-z') for y in(.6,6)]
    for i in range(6 if q else 3): y=.4+i*(5.8/(5 if q else 2)); m.box(2.8,y-.06,6.15,w/2-.1,y+.06,6.3,MADERA)
    for i in range(7 if q else 3): x=3.2+r.random()*4.6; y=.6+r.random()*5; t=.9 if q else 1.4; m.quad((x-t,y-t*.7,6.1+.05*i),(x+t,y-t*.7,6.2+.05*i),(x+t,y+t*.7,6.5+.05*i),(x-t,y+t*.7,6.5+.05*i),'#ffffff',HOJA,celda(2,5),ao=.3)
    [vano(m,x,1.0,1.2,1.5,VR(r),S,q) for x in(-7,)]; arco(m,-4.4,2.0,.1,2.3,q,S,celda(1,3),LISO); arco(m,-.9,3.0,.1,2.4,q,S,celda(4,13,2,1)); [(vano(m,x,4.5,1.2,1.5,VR(r),S,q),persianas(m,x,4.45,1.2,1.6,celda(6,0),q)) for x in(-6.4,-3,.4)]; arco(m,5.4,3.6,.1,2.3,q,S,celda(6,13,2,1)); rotulo(m,5.4,3.3,2.8,5,-.3)
    caras(m,w,d,lambda o,L,Q:fila(o,L,3 if L<14 else 5,1.1,1.2,1.5,lambda:VR(r),S,Q),True,q); [maceta(m,x,-.6,0,q,c) for x,c in((-8,'#ff6f91'),(-2.8,'#ffd23f'),(2.3,'#ff6f91'))]; enredadera(m,-w/2+1,2.6,1.4,4,r,q); return m,w,d,9.2

# ---------- Andes ----------
def colonial(q):                                   # balcones tallados, base de piedra inca
    m=M(); r=random.Random(123); w,d=15,10; cuerpo(m,-w/2,0,w/2,d,0,[1.8],ROCA2,q,'#ffffff',LISO); H=cuerpo(m,-w/2,0,w/2,d,1.8,[1.8,3.4],LISA,q,nf=3,ns=2); v='#3f8a6a'; agua2(m,-w/2,0,w/2,d,H,2.5,'x',TEJA,q,1.0,bcol=MADERA)
    for x in(-4.6,4.6):
        m.box(x-2,-1.25,3.5,x+2,0,3.7,v,LISO,skip='+y'); m.box(x-2,-1.25,3.7,x+2,-1.15,4.6,v,LISO); m.box(x-2.1,-1.35,6.3,x+2.1,0,6.5,v,LISO,skip='+y'); m.quad((x-2.2,-1.5,6.4),(x+2.2,-1.5,6.4),(x+2.2,0,7.0),(x-2.2,0,7.0),'#ffffff',LISO,TEJA); m.quad((x-1.9,-.06,3.8),(x+1.9,-.06,3.8),(x+1.9,-.06,6.2),(x-1.9,-.06,6.2),'#ffffff',VENTANA,celda(5,0),ao=.5)
        for i in range(5 if q else 2): X=x-1.95+i*3.9/(4 if q else 1); m.box(X-.06,-1.25,4.6,X+.06,-1.13,6.3,v,LISO,skip='-z +z')
        for s in(-1,1): m.quad(*[(x+s*2,-1.25,3.7),(x+s*2,0,3.7),(x+s*2,0,4.6),(x+s*2,-1.25,4.6)][::1 if s>0 else -1],v)
    arco(m,0,2.6,.1,2.5,q,'#b9b2a4',celda(1,3),LISO); [vano(m,x,1.1,1.2,1.4,VR(r),v,q) for x in(-5.6,-3.4,3.4,5.6)]; vano(m,0,4.5,1.4,1.5,VR(r),v,q); caras(m,w,d,lambda o,L,Q:(fila(o,L,2 if L<12 else 4,2.1,1.1,1.1,lambda:VR(r),v,Q),fila(o,L,2 if L<12 else 4,4.5,1.1,1.3,lambda:VR(r),v,Q)),True,q); return m,w,d,H+2.5
def paja(q):                                       # casita de piedra con techo de ichu
    m=M(); w,d=8.5,7; cuerpo(m,-w/2,0,w/2,d,0,[2.7],ROCA,q,'#ffffff',LISO); c='#d9b66a'
    for k in range(2): agua2(m,-w/2,0,w/2,d,2.7+.16*k,3.0,'x',None,q,.9-.25*k,c if k==0 else '#e8c97e',LISO,'#a89a98',ROCA)
    m.quad((-.7,-.06,.05),(.7,-.06,.05),(.7,-.06,2.1),(-.7,-.06,2.1),'#ffffff',LISO,celda(1,3)); [vano(m,x,1,.9,.9,celda(5,0),'#c9313f',q) for x in(-2.7,2.7)]; caras(m,w,d,lambda o,L,Q:fila(o,L,1,1,.9,.9,lambda:celda(5,0),'#c9313f',Q),True,q)
    if q: [m.box(-w/2-.7+i*.24,-.9,.0,-w/2-.5+i*.24,-.3,.9,'#a87650') for i in range(5)]; m.viga((3.6,-.9,0),(3.6,-.9,1.5),.12,MADERA); m.quad((2.2,-.9,.7),(3.6,-.9,.7),(3.6,-.9,1.5),(2.2,-.9,1.5),'#c9313f'); m.quad((2.2,-.91,.95),(3.6,-.91,.95),(3.6,-.91,1.15),(2.2,-.91,1.15),'#ffd23f')
    return m,w,d,5.9
def capilla(q):                                    # capilla blanca con espadaña
    m=M(); w,d=9.5,14; S='#f3e6d6'; H=cuerpo(m,-w/2,.5,w/2,d,0,[5],LISA,q); agua2(m,-w/2,.5,w/2,d,H,2.3,'y',TEJA,q,.5); m.box(-w/2-.3,0,0,w/2+.3,.7,7,'#ffffff',PINTURA,skip='-z'); m.box(-3,0,7,3,.7,10.3,'#ffffff',PINTURA,skip='-z'); m.f([(-3.2,0,10.3),(3.2,0,10.3),(0,0,12)],'#ffffff',PINTURA); m.f([(3.2,.7,10.3),(-3.2,.7,10.3),(0,.7,12)],'#ffffff',PINTURA); [m.quad(*(P if s>0 else [P[1],P[0],P[3],P[2]]),'#ffffff',LISO,TEJA) for s in(-1,1) for P in[[(s*3.5,-.2,10.1),(s*3.5,.9,10.1),(0,.9,12.1),(0,-.2,12.1)]]]
    for x in(-1.5,1.5): arco(m,x,1.5,7.7,9.1,q,S,None,LISO,0,'#5a6a94'); m.cyl((x,-.12,8.1),.42,.8,8,'#d9a24a',METAL,r2=.18)
    arco(m,0,2.4,.1,3.0,q,S,celda(1,3),LISO); m.box(-w/2-.4,-.15,6.8,w/2+.4,.8,7.1,S); m.viga((0,.3,12),(0,.3,13.6),.14,'#e8c46a',METAL); m.viga((-.45,.3,13.1),(.45,.3,13.1),.14,'#e8c46a',METAL); [m.box(s*4.1-.35,-.15,0,s*4.1+.35,0,6.8,'#7fb3d9',LISO,skip='+y') for s in(-1,1)]; r=random.Random(5); o=M(); fila(o,d-1,3,2.3,.9,1.6,lambda:VR(r),S,q); [m.add(o,T(s*w/2,d/2+.3,0,s*math.pi/2)) for s in(-1,1)]; m.box(-2.4,-1,0,2.4,0,.25,'#b9b2a4',LISO,skip='+y'); return m,w,d,10
def hostal(q):                                     # hospedaje de piedra y madera con chimenea
    m=M(); r=random.Random(126); w,d=17,11; cuerpo(m,-w/2,0,w/2,d,0,[3.3],ROCA2,q,'#ffffff',LISO); H=cuerpo(m,-w/2,0,w/2,d,3.3,[3,2.6],TABLA,q,nf=5); agua2(m,-w/2,0,w/2,d,H,3.6,'x',KAWARA,q,1.1,'#c98f7a',mcel=TABLA,bcol=MADERA); balcon(m,-w/2+.5,w/2-.5,3.4,q,1.4,None,MADERA); [m.box(x-.12,-1.35,0,x+.12,-1.1,3.3,MADERA,LISO,skip='-z +z') for x in(-7.6,-3.8,0,3.8,7.6)]
    for i in range(5): x=-6.6+i*3.3; vano(m,x,3.9,1.6,1.9,VR(r),CREMA,q); vano(m,x,6.9,1.3,1.4,VR(r),CREMA,q); (vano(m,x,.9,1.5,1.6,VR(r),CREMA,q) if i!=2 else m.quad((x-.9,-.06,.1),(x+.9,-.06,.1),(x+.9,-.06,2.6),(x-.9,-.06,2.6),'#ffffff',LISO,celda(1,3)))
    for x in(-4.2,4.2): m.box(x-1.1,.9,H+.5,x+1.1,4,H+2.1,'#ffffff',PINTURA,cel=TABLA,skip='+y'); m.quad((x-.7,.86,H+.7),(x+.7,.86,H+.7),(x+.7,.86,H+1.9),(x-.7,.86,H+1.9),'#ffffff',VENTANA,celda(5,0),ao=.2); agua2(m,x-1.1,.9,x+1.1,4.6,H+2.1,.9,'y',KAWARA,0,.3,'#c98f7a')
    m.box(5.6,6,H,6.9,7.3,H+5,'#ffffff',LISO,cel=ROCA); caras(m,w,d,lambda o,L,Q:(fila(o,L,3 if L<12 else 5,1,1.3,1.5,lambda:VR(r),CREMA,Q),fila(o,L,3 if L<12 else 5,4,1.3,1.5,lambda:VR(r),CREMA,Q)),True,q); return m,w,d,H+3.6

# ---------- Tokio ----------
def lapiz(q):                                      # edificio flaco lleno de letreros
    m=M(); r=random.Random(136); w,d=7.5,11; n=8; h=3.1; H=cuerpo(m,-w/2,0,w/2,d,0,[3.8]+[h]*n,LADR,q,nf=1,ns=2); azotea(m,-w/2,0,w/2,d,H,q,pret=.7,bcol='#d9d6e4',cosas=1)
    tienda(m,0,w*.9,3.2,celda(0,10,2,1),.15);
    for k in range(n): z=3.8+h*k; m.quad((-w/2+.5,-.05,z+.5),(w/2-1.9,-.05,z+.5),(w/2-1.9,-.05,z+2.6),(-w/2+.5,-.05,z+2.6),'#ffffff',VENTANA,celda(4 if k%3 else 7,11),ao=.5); q and m.box(-w/2,-.14,z-.08,w/2,0,z+.12,'#e9e6f0',LISO,skip='+y')
    for k in range(4): c=(k*5+2)%16; z=4+k*6; cc=(c*.5/8+.001,1-12/8+.004,(c+1)*.5/8-.001,1-11/8-.004); m.box(w/2-1.5,-1.3,z,w/2-.2,-.05,z+5.4,'#f6e6ea',LISO,skip='+y'); m.quad((w/2-1.5,-1.33,z),(w/2-.2,-1.33,z),(w/2-.2,-1.33,z+5.4),(w/2-1.5,-1.33,z+5.4),'#ffffff',VENTANA,cc,ao=0); m.quad((w/2-1.53,-.05,z),(w/2-1.53,-1.3,z),(w/2-1.53,-1.3,z+5.4),(w/2-1.53,-.05,z+5.4),'#ffffff',VENTANA,cc,ao=0); m.quad((w/2-.17,-1.3,z),(w/2-.17,-.05,z),(w/2-.17,-.05,z+5.4),(w/2-.17,-1.3,z+5.4),'#ffffff',VENTANA,cc,ao=0)
    caras(m,w,d,lambda o,L,Q:[fila(o,L,2,4.5+h*k,1.3,1.4,lambda:celda(r.choice([4,5,7]),11),'#dfe6ee',Q if k<4 else 0) for k in range(n)],True,q)
    m.box(-w/2+.4,2,H,-w/2+4.4,2.4,H+3.6,'#2a1e5c',LISO); m.quad((-w/2+.4,1.97,H+.9),(-w/2+4.4,1.97,H+.9),(-w/2+4.4,1.97,H+2.9),(-w/2+.4,1.97,H+2.9),'#ffffff',VENTANA,celda(2,8,2,1),ao=0); return m,w,d,H+.7
def depas(q):                                      # departamentos con balcones y escalera exterior
    m=M(); r=random.Random(137); w,d=21,12; n=6; h=3.0; H=cuerpo(m,-w/2,0,w/2,d,0,[3.4]+[h]*n,LISA,q,nf=(-6.9,-3.3,.3,3.9,7.5),ns=2); azotea(m,-w/2,0,w/2,d,H,q,pret=.9,bcol='#ffffff',cosas=3); N=5; bw=(w-3)/N; x0=-w/2
    for k in range(n):
        z=3.4+h*k; m.box(x0,-1.35,z-.1,x0+bw*N,0,z+.08,'#e9e6f0',LISO,skip='+y'); m.box(x0,-1.35,z+.08,x0+bw*N,-1.25,z+1.0,'#ffffff',PINTURA,skip='-z')
        for i in range(N):
            x=x0+bw*(i+.5); m.quad((x-1.4,-.05,z+.1),(x+1.4,-.05,z+.1),(x+1.4,-.05,z+2.35),(x-1.4,-.05,z+2.35),'#ffffff',VENTANA,celda(r.choice([4,5,7]),11),ao=.6)
            if q: m.box(x0+bw*i-.05,-1.3,z+.08,x0+bw*i+.05,0,z+h-.1,'#dcd8e6',LISO,skip='-z +z +y')
            if q and r.random()<.45: c=r.choice(['#ffffff','#ff8fa3','#7fd1c7','#ffd98a','#8fb0e0']); X=x+r.uniform(-.8,.4); m.box(X-.5,-1.42,z+.35,X+.5,-1.36,z+1.05,c)
            if q and r.random()<.4: m.box(x+.7,-.7,z+.08,x+1.4,-.25,z+.75,'#e6e4ee')
    X0=x0+bw*N; m.box(X0,-1.3,0,w/2,0,H+1.6,'#ffffff',PINTURA,skip='-z +y')
    for k in range(n+1): z=1.6+h*k; m.quad((X0+.5,-1.33,z),(w/2-.5,-1.33,z),(w/2-.5,-1.33,z+1.5),(X0+.5,-1.33,z+1.5),'#ffffff',VENTANA,celda(4 if k%2 else 7,11),ao=.2)
    for i in range(3): x=x0+(bw*N)*(i+.5)/3; tienda(m,x,5.2,2.9,celda([2,0,2][i],[10,13,13][i],2,1),.15)
    caras(m,w,d,lambda o,L,Q:[fila(o,L,2 if L<14 else 5,4.2+h*k,1.3,1.3,lambda:celda(r.choice([4,5]),11),'#dfe6ee',Q if k<3 else 0) for k in range(n)],True,q); return m,w,d,H+1
def machiya(q):                                    # casa de madera con celosías y tejas grises
    m=M(); w,d=11,11; c='#7a5240'; cuerpo(m,-w/2,0,w/2,d,0,[3.1],TABLA,q,c,LISO); H=cuerpo(m,-w/2,.9,w/2,d,3.1,[2.7],LISA,q); m.quad((-w/2-.5,-1.3,2.9),(w/2+.5,-1.3,2.9),(w/2+.5,.95,3.9),(-w/2-.5,.95,3.9),'#ffffff',LISO,KAWARA); m.box(-w/2-.5,-1.35,2.78,w/2+.5,-1.22,2.95,'#4a3430'); agua2(m,-w/2,.9,w/2,d,H,2.7,'x',KAWARA,q,.9,bcol='#4a3430')
    m.quad((-4.9,-.05,.2),(1.6,-.05,.2),(1.6,-.05,2.6),(-4.9,-.05,2.6),'#ffe2b0',VENTANA,(.5/8,1-7.5/8,.5/8,1-7.5/8),ao=.4); N=22 if q else 7; [m.box(x-.05 if q else x-.1,-.13,.2,x+.05 if q else x+.1,-.04,2.6,'#4a3430',LISO,skip='+y -z +z') for x in[-4.9+6.5*i/(N-1) for i in range(N)]]; m.quad((2.2,-.05,.1),(4.8,-.05,.1),(4.8,-.05,2.5),(2.2,-.05,2.5),'#ffd99a',VENTANA,celda(5,0),ao=.4); [m.quad((2.3+i*.62,-.2,1.75),(2.86+i*.62,-.2,1.75),(2.86+i*.62,-.2,2.6),(2.3+i*.62,-.2,2.6),'#2f4f8a') for i in range(4)]
    o=M(); [(o.quad((x-1.2,-.05,3.95),(x+1.2,-.05,3.95),(x+1.2,-.05,5.3),(x-1.2,-.05,5.3),'#ffe2b0',VENTANA,celda(7,11),ao=.4),[o.box(x-1.2+i*.3-.03,-.1,3.95,x-1.2+i*.3+.03,-.04,5.3,'#4a3430',LISO,skip='+y -z +z') for i in range(9 if q else 0)]) for x in(-3.3,0,3.3)]; m.add(o,T(0,.9,0))
    for x in(1.9,5.1): m.cyl((x,-1.1,1.6),.3,.75,8,'#ff5a4a',NEON) if q else None
    r=random.Random(138); caras(m,w,d-1,lambda o,L,Q:(fila(o,L,2,1,1.3,1.1,lambda:celda(7,11),'#4a3430',Q),fila(o,L,2,4,1.3,1.1,lambda:celda(7,11),'#4a3430',Q)),True,q,0,1); return m,w,d,H+2.7
def capsulas(q):                                   # torre de módulos desfasados con ojos de buey
    m=M(); r=random.Random(139); w,d=14,13; cuerpo(m,-2.2,1.2,2.2,d-1,0,[34],LISA,0,'#8a8fa8',LISO); cuerpo(m,-w/2,.4,w/2,d,0,[4],LISA,q); tiendas(m,w,2,.2,3.2,9,q); n=9; h=3.1
    for k in range(n):
        z=4.2+h*k
        for i in range(3):
            x=-w/2+w*(i+.5)/3; o=r.uniform(0,.9); W=w/3-.22; m.box(x-W/2,-.2+o,z,x+W/2,4.6+o,z+h-.22,'#ffffff',PINTURA,skip='' if q else '+y'); ojo(m,x,z+h/2-.1,.95,q,'#dfe2ee',-.26+o)
            o=r.uniform(0,.9); m.box(x-W/2,d-4.6-o,z,x+W/2,d+.1-o,z+h-.22,'#ffffff',PINTURA,skip='' if q else '-y')
        for s in(-1,1): X=s*w/2; m.quad(*[(X+s*.02,5.2,z+.5),(X+s*.02,d-5.2,z+.5),(X+s*.02,d-5.2,z+2.4),(X+s*.02,5.2,z+2.4)][::1 if s>0 else -1],'#ffffff',VENTANA,celda(7,3),ao=.3); m.box(min(X,X-s*3),4.7,z,max(X,X-s*3),d-4.7,z+h-.22,'#ffffff',PINTURA)
    z=4.2+h*n; m.box(-2.4,4,z,2.4,9,z+3.2,'#8a8fa8'); m.box(-2.5,3.9,z+2.6,2.5,3.98,z+2.8,'#8ffcf0',NEON); m.viga((0,6,z+3),(0,6,z+9),.2,'#d9d6e4'); return m,w,d,z
# ---------- torres ----------
def redonda(q):                                    # cilindro de vidrio
    m=M(); R=13; d=2*R; N=20 if q else 12; c=celda(7,0); z=6; m.cyl((0,R,0),R+1,6,N,'#ffffff',PINTURA); k=5
    for i in range(k):
        h=16.5; g=4 if q else 3
        for a in range(N): u0=c[0]+(c[2]-c[0])*(a%g)/g; u1=c[0]+(c[2]-c[0])*(a%g+1)/g; P=lambda t,k:(math.cos(t/N*math.tau)*R,R+math.sin(t/N*math.tau)*R,k); m.quad(P(a,z),P(a+1,z),P(a+1,z+h),P(a,z+h),'#ffffff',VENTANA,(u0,c[1],u1,c[3]),50,.3)
        m.cyl((0,R,z+h),R+.5,.8,N,'#ffffff',PINTURA); z+=h+.8
    for a in range(N//2): t=a/(N//2)*math.tau; m.box(math.cos(t)*(R+.25)-.3,R+math.sin(t)*(R+.25)-.3,6,math.cos(t)*(R+.25)+.3,R+math.sin(t)*(R+.25)+.3,z,'#ffffff',PINTURA,skip='-z +z')
    m.cyl((0,R,z),R*.7,4.5,N,'#fff4ee',r2=R*.55); m.cyl((0,R,z+4.5),R*.56,.5,N,CELE,NEON); return m,2*R,d,z+4
def deco(q):                                       # escalonada con aguja
    m=M(); z=0; c=celda(7,4)
    for W,h in((15,40),(11.5,32),(8,22),(4.5,10)):
        n=2 if W>9 else 1
        for s in range(max(1,round(h/20))):
            a=z+h*s/max(1,round(h/20)); b=z+h*(s+1)/max(1,round(h/20))
            for i in range(n): u=-W+2*W*i/n; v=-W+2*W*(i+1)/n; m.quad((u,15-W,a),(v,15-W,a),(v,15-W,b),(u,15-W,b),'#ffffff',VENTANA,c,ao=.3); m.quad((-u,15+W,a),(-v,15+W,a),(-v,15+W,b),(-u,15+W,b),'#e6d4ea',VENTANA,c,ao=.3); m.quad((W,15+u,a),(W,15+v,a),(W,15+v,b),(W,15+u,b),'#f0dfee',VENTANA,c,ao=.3); m.quad((-W,15-u,a),(-W,15-v,a),(-W,15-v,b),(-W,15-u,b),'#f0dfee',VENTANA,c,ao=.3)
        z+=h; m.box(-W-.4,15-W-.4,z-.3,W+.4,15+W+.4,z+1.1,'#ffffff',PINTURA)
        for X in(-W*.5,0,W*.5) if q else (0,): m.box(X-.5,15-W-.5,z-h*(1 if z>45 else .84),X+.5,15-W,z+1.8,'#ffffff',PINTURA,skip='+y -z')
    m.cyl((0,15,z),3.4,9,8,'#ffffff',METAL,r2=.5); m.viga((0,15,z+8),(0,15,z+20),.6,'#fff4ee',w2=.1); m.box(-15.6,-.6,0,15.6,30.6,6,'#ffffff',PINTURA); m.quad((-12,-.66,.3),(12,-.66,.3),(12,-.66,5),(-12,-.66,5),'#ffffff',VENTANA,celda(2,13,2,1),ao=.4); return m,31,30.6,z+1
def equis(q):                                      # torre oscura con tirantes en equis
    m=M(); w,d,h=24,22,72; c=celda(7,0); k=3
    for i in range(k):
        a=6+(h-6)*i/k; b=6+(h-6)*(i+1)/k; m.quad((-w/2,0,a),(w/2,0,a),(w/2,0,b),(-w/2,0,b),'#8f8fb8',VENTANA,c,ao=.3); m.quad((w/2,0,a),(w/2,d,a),(w/2,d,b),(w/2,0,b),'#8585b0',VENTANA,c,ao=.3); m.quad((w/2,d,a),(-w/2,d,a),(-w/2,d,b),(w/2,d,b),'#8f8fb8',VENTANA,c,ao=.3); m.quad((-w/2,d,a),(-w/2,0,a),(-w/2,0,b),(-w/2,d,b),'#8585b0',VENTANA,c,ao=.3)
        for s in(-1,1): m.viga((-s*w/2,-.25,a),(s*w/2,-.25,b),.9,'#ffffff',PINTURA); m.viga((-s*w/2,d+.25,a),(s*w/2,d+.25,b),.9,'#ffffff',PINTURA); [m.viga((X*(w/2+.25),d/2-s*d/2,a),(X*(w/2+.25),d/2+s*d/2,b),.9,'#ffffff',PINTURA) for X in(-1,1)]
        m.box(-w/2-.4,-.4,b-.5,w/2+.4,d+.4,b+.5,'#ffffff',PINTURA)
    for x in(-w/2,w/2): [m.box(x-.6,y-.6,0,x+.6,y+.6,h,'#ffffff',PINTURA,skip='-z') for y in(0,d)]
    m.box(-w/2+1.5,1.5,0,w/2-1.5,d-1.5,6,'#ffffff',PINTURA,skip='-z'); m.quad((-w*.4,1.44,.3),(w*.4,1.44,.3),(w*.4,1.44,5.4),(-w*.4,1.44,5.4),'#ffffff',VENTANA,celda(0,1,2,1),ao=.4); m.box(-w/2,0,h+.4,w/2,d,h+1.6,'#4a4560'); m.box(-w*.3,d*.25,h+1.6,w*.3,d*.75,h+5,'#8a86a0'); [m.viga((x,d/2,h+5),(x,d/2,h+19),.4,'#fff4ee',w2=.1) for x in(-4,4)]; return m,w,d,h+1.6
NUEVOS={'mi5':villa,'mi6':motel,'mi7':vidrio,'mi8':diner,'mi9':muralista,'su0':tablas,'su1':moderna,'su2':teja,'su3':cabana,'pa4':brique,'pa5':entramada,'pa6':cupula,'pa7':hotelp,'pa8':cine,'pa9':pasaje,'ro4':palazzo,'ro5':angosta,'ro6':iglesia,'ro7':torreon,'ro8':porticos,'ro9':casona,'an3':colonial,'an4':paja,'an5':capilla,'an6':hostal,'tk6':lapiz,'tk7':depas,'tk8':machiya,'tk9':capsulas,'to3':redonda,'to4':deco,'to5':equis}
