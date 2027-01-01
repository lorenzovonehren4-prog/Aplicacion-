# Monumentos: escala de juguete grande, con paso para autos donde hace falta.
from ciudad import *
def eiffel(q):
    m=M(); C='#a8735f'; C2='#c08a70'; H=170.
    def med(z):                                   # medio ancho exterior y ancho de pata a cada altura
        t=z/H; w=33*(1-t)**2.15+1.2+1.6*(1-t); p=(9.5*(1-t)**1.25+.6); return w,min(p,w)
    nv=[0,9,18,27,36,46,57,68,80,93,107,122,138,152] if q else [0,18,36,57,80,107,152]
    Z=[z for z in nv]
    for i in range(len(Z)-1):
        z0,z1=Z[i],Z[i+1]; (w0,p0),(w1,p1)=med(z0),med(z1); abierto=z0<78
        for sx in(-1,1):
            for sy in(-1,1):
                f=lambda w,p,z,a,b:(sx*(w-a*p),sy*(w-b*p),z); g=.95*(1-z0/H)+.32
                if abierto:
                    for a,b in((0,0),(1,0),(0,1),(1,1)): m.viga(f(w0,p0,z0,a,b),f(w1,p1,z1,a,b),g,C,n=4)
                    for (a,b),(c,d) in(((0,0),(1,0)),((0,0),(0,1)),((1,0),(1,1)),((0,1),(1,1))):
                        m.viga(f(w0,p0,z0,a,b),f(w1,p1,z1,c,d),g*.5,C2,n=3); m.viga(f(w0,p0,z0,c,d),f(w1,p1,z1,a,b),g*.5,C2,n=3); q and m.viga(f(w1,p1,z1,a,b),f(w1,p1,z1,c,d),g*.55,C,n=3)
                else: m.viga((sx*w0,sy*w0,z0),(sx*w1,sy*w1,z1),g*1.15,C,n=4)
        if not abierto:
            for s in(-1,1):
                for (a,b) in(((-w0,s*w0,z0),(w1,s*w1,z1)),((w0,s*w0,z0),(-w1,s*w1,z1)),((s*w0,-w0,z0),(s*w1,w1,z1)),((s*w0,w0,z0),(s*w1,-w1,z1))): m.viga(a,b,.4,C2,n=3)
    for z,e,h in((36,1.16,3.2),(78,1.2,2.6),(152,2.1,2.4)):
        w=med(z)[0]*e; m.box(-w,-w,z,w,w,z+h,C,top='#8d6a62'); m.box(-w-.4,-w-.4,z+h*.35,w+.4,w+.4,z+h*.5,'#ffd9a0',NEON)
        if q:
            for k in range(int(w*2/3.4)):
                x=-w+1.7+k*3.4
                for s in(-1,1): m.viga((x,s*w*1.01,z),(x,s*w*1.01,z+h),.35,C2,n=3); m.viga((s*w*1.01,x,z),(s*w*1.01,x,z+h),.35,C2,n=3)
    w,p=med(18); n=14 if q else 7
    for s in(-1,1):                               # arcos de la base
        for ex in(0,1):
            P=[]; R=w-1+ex*1.8
            for k in range(n+1): a=math.pi*k/n; P.append((math.cos(a)*(R-p*.3),s*(med(14+math.sin(a)*18)[0]-.5),14+math.sin(a)*(18.5+ex*1.8)))
            for A,B in zip(P,P[1:]): m.viga(A,B,.8,C,n=4); m.viga((A[1],A[0],A[2]),(B[1],B[0],B[2]),.8,C,n=4)
    for sx in(-1,1):
        for sy in(-1,1): w,p=med(0); x,y=sx*(w-p/2),sy*(w-p/2); m.box(x-p*.72,y-p*.72,-1,x+p*.72,y+p*.72,1.8,'#e9dcc8',cel=celda(3,4))
    m.cyl((0,0,154),2.3,5,10,C2,r2=1.4); m.cyl((0,0,159),.5,15,6,C,r2=.08); m.esfera((0,0,160),1.1,8,6,'#fff0b8',NEON); return m
def con_arcos(caja,cortes,col,cel):
    """Bloque de piedra con túneles en arco (booleanos)."""
    limpiar(); x0,y0,z0,x1,y1,z1=caja; V=[Vector((x,y,z)) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]; cu=[]
    for eje,c,w,h in cortes:
        r=w/2; P=[(c-r,z0-1),(c+r,z0-1)]+[(c+math.cos(a)*r,h-r+math.sin(a)*r) for a in[math.pi*k/12 for k in range(13)]]; n=len(P); L=200
        W=[Vector((p,-L,z)) if eje=='y' else Vector((L,p,z)) for p,z in P]+[Vector((p,L,z)) if eje=='y' else Vector((-L,p,z)) for p,z in P]; ob=objeto(W,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]); bm=bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(ob.data); bm.free(); cu.append(ob)
    V,F,K=subdividir(V,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],None,0,cu); m=M(); me=bpy.data.meshes.new('t'); me.from_pydata([tuple(v) for v in V],[],F); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm,faces=bm.faces)
    for f in bm.faces: m.f([v.co.copy() for v in f.verts],col)
    bm.free(); return m
def arco(q):
    S='#f6e8d2'; m=con_arcos((-19,-9.5,0,19,9.5,36),[('y',0,13,24),('x',0,8,15)],S,None)
    for z,e,h in((24.6,.9,1.3),(35.6,1.3,1.6),(40.5,.7,.9)): m.box(-19-e,-9.5-e,z,19+e,9.5+e,z+h,'#fff3e0')
    m.box(-18.4,-8.9,37.2,18.4,8.9,40.5,S)
    for s in(-1,1):
        for x in(-13,13): m.box(x-4.2,s*9.6-(.7 if s<0 else 0),5,x+4.2,s*9.6+(.7 if s>0 else 0),13.5,'#ecdcc4'); m.box(x-4.2,s*9.6-(.5 if s<0 else 0),16.5,x+4.2,s*9.6+(.5 if s>0 else 0),22,'#ecdcc4')
        if q:
            for k in range(15): x=-17.5+k*2.5; m.box(x-.7,min(s*9,s*9.4),37.8,x+.7,max(s*9,s*9.4),39.8,'#e6d2b6')
            for k in range(8): x=-15+k*4.3; m.esfera((x+.01,s*9.7,31),.9,7,4,'#ead9bf',esc=(1,.5,1.3)); m.esfera((x+1.5,s*9.7,30),.7,7,4,'#ead9bf',esc=(1,.5,1.6))
    for x in(-6.5,6.5): m.box(x-1,-10,0,x+1,10,1.2,'#e6d6be')
    return m
def louvre(q):
    m=M(); w=17; h=21; n=8 if q else 4
    for i in range(4):
        R=Matrix.Rotation(i*math.pi/2,4,'Z'); o=M(); o.f([(-w,-w,.6),(w,-w,.6),(0,0,h)],'#9fd4ea',VIDRIO)
        for k in range(1,n): t=k/n; a=Vector((-w,-w-.04,.6)).lerp(Vector((0,-.04,h)),t); b=Vector((w,-w-.04,.6)).lerp(Vector((0,-.04,h)),t); o.viga(a,b,.16,'#fff6ef',METAL,3); c=Vector((-w+2*w*t,-w-.04,.6)); o.viga(c,Vector((-w,-w,.6)).lerp(Vector((0,0,h)),t),.13,'#fff6ef',METAL,3); o.viga(c,Vector((w,-w,.6)).lerp(Vector((0,0,h)),1-t),.13,'#fff6ef',METAL,3)
        o.viga((-w,-w,.6),(0,0,h),.3,'#ffffff',METAL,4); m.add(o,R)
    m.box(-w-1,-w-1,0,w+1,w+1,.6,'#e9dcc8'); m.esfera((0,0,3),4,8,5,'#ffd890',NEON); return m
def coliseo(q):
    m=M(); A,B=62,50; n=40 if q else 24; S='#edcba0'; S2='#f8dfbb'; osc='#9a5f55'
    def P(a,k,z): return Vector((math.cos(a)*(A-k),math.sin(a)*(B-k),z))
    for lv,(z0,hh) in enumerate(((0,10),(10,9.5),(19.5,9),(28.5,7))):
        for i in range(n):
            a0,a1=i/n*math.tau,(i+1)/n*math.tau; am=(a0+a1)/2
            alto=.18<(am/math.tau)%1<.72                                       # el anillo de afuera está roto
            if lv>=2 and not alto: continue
            f=lambda s,z,k=0:P(a0+(a1-a0)*s,k,z0+z*hh)
            if lv==3: m.quad(f(0,0),f(1,0),f(1,1),f(0,1),S); m.quad(f(.38,.35,-.15),f(.62,.35,-.15),f(.62,.68,-.15),f(.38,.68,-.15),osc)
            else:
                ns=6 if q else 3; ar=[(.5-math.cos(math.pi*g/ns)*.3,.56+math.sin(math.pi*g/ns)*.24) for g in range(ns+1)]
                m.quad(f(0,0),f(.2,0),f(.2,.56),f(0,.56),S); m.quad(f(.8,0),f(1,0),f(1,.56),f(.8,.56),S)
                top=[(0,.56)]+ar[:ns//2+1]; 
                for u,v in zip(ar,ar[1:]): m.quad(f(*u),f(*v),f(v[0],1),f(u[0],1),S)
                m.quad(f(0,.56),f(.2,.56),f(.2,1),f(0,1),S); m.quad(f(.8,.56),f(1,.56),f(1,1),f(.8,1),S)
                bo=[(.2,0)]+ar+[(.8,0)]
                if q or lv<2:
                    for u,v in zip(bo,bo[1:]): m.quad(f(*v),f(*u),f(*u,3.2),f(*v,3.2),'#d9a982')
                m.quad(f(.2,0,3.2),f(.8,0,3.2),f(.8,.8,3.2),f(.2,.8,3.2),'#ffb267' if (i*7+lv*3)%5<2 else osc,VENTANA if (i*7+lv*3)%5<2 else LISO)
            if q and lv<3:                                                # columnas adosadas
                c=P(a0,-.5,z0); m.cyl(c,.75,hh*.88,6,S2,r2=.62,cap=False)
            e=-1.0; m.quad(f(0,.9,e),f(1,.9,e),f(1,1,e),f(0,1,e),S2); m.quad(f(0,1,e),f(1,1,e),f(1,1,4),f(0,1,4),S2); m.quad(f(1,.9,e),f(0,.9,e),f(0,.9),f(1,.9),'#c99878')
    for i in range(n):                                                         # graderías y cara interior
        a0,a1=i/n*math.tau,(i+1)/n*math.tau
        am=(a0+a1)/2; alto=.18<(am/math.tau)%1<.72; h2=35.5 if alto else 19.5
        m.quad(P(a1,4,2),P(a0,4,2),P(a0,4,h2),P(a1,4,h2),'#d8ab85'); m.quad(P(a1,0,2),P(a0,0,2),P(a0,0,2.01),P(a1,0,2.01),S)
        if alto: m.quad(P(a0,0,35.5),P(a1,0,35.5),P(a1,4,35.5),P(a0,4,35.5),S2)
        for k in range(5 if q else 2): N=5 if q else 2; r0,r1=6+20*k/N,6+20*(k+1)/N; z=17*(1-k/N)+1; m.quad(P(a0,r0,z),P(a1,r0,z),P(a1,r1,z),P(a0,r1,z),'#e9c8a2'); m.quad(P(a0,r1,z),P(a1,r1,z),P(a1,r1,z-17/N),P(a0,r1,z-17/N),'#c99878')
    for a in(.18,.72): p=P(a*math.tau,0,0); i=P(a*math.tau,4,0); m.f([p+Vector((0,0,19.5)),i+Vector((0,0,19.5)),i+Vector((0,0,35.5)),p+Vector((0,0,35.5))],'#cf9f7a'); m.f([i+Vector((0,0,19.5)),p+Vector((0,0,19.5)),p+Vector((0,0,35.5)),i+Vector((0,0,35.5))],'#cf9f7a')
    m.f([P(i/24*math.tau,24,.6) for i in range(24)],'#f0d3a4'); return m
def panteon(q):
    m=M(); S='#f1dfc6'; n=32 if q else 16; m.cyl((0,22,0),21,21,n,S,cap=False); [m.cyl((0,22,z),21.5,.9,n,'#fff0da',sm=50) for z in(8,14.5,20.6)]
    for k in range(5): m.cyl((0,22,21+k*1.1),20-k*1.3,1.1,n,'#d8c6b6',sm=50)
    m.esfera((0,22,15.5),19.4,n,7 if q else 4,'#c9b9b4',z0=.42,z1=.985,sm=60); m.cyl((0,22,34.5),3.2,.25,12,'#4a3f5c')
    m.box(-15,-9,0,15,3,1,'#e6d2b8'); m.box(-14,-8,13.4,14,5,16.4,S)
    for a,b in((-8,1),(5,-1)): m.f([(-15,a,16.4),(15,a,16.4),(0,a,22.6)][::b],S)
    m.quad((-15.4,-8.5,16.3),(0,-8.5,22.9),(0,5,22.9),(-15.4,5,16.3),'#c9694a'); m.quad((0,-8.5,22.9),(15.4,-8.5,16.3),(15.4,5,16.3),(0,5,22.9),'#c9694a'); m.quad((15.4,-8.5,16.2),(0,-8.5,22.8),(0,5,22.8),(15.4,5,16.2),'#a85a42'); m.quad((0,-8.5,22.8),(-15.4,-8.5,16.2),(-15.4,5,16.2),(0,5,22.8),'#a85a42')
    for k in range(8): x=-12.6+k*3.6; m.cyl((x,-6.6,1),.95,12.4,10 if q else 6,'#fff0da',r2=.8); q and m.box(x-1.2,-7.8,12.7,x+1.2,-5.4,13.4,'#fff6e6')
    for k in(0,3,4,7): x=-12.6+k*3.6; m.cyl((x,-1,1),.95,12.4,8,'#fff0da',r2=.8)
    m.quad((-3.4,2.95,1),(3.4,2.95,1),(3.4,2.95,10.5),(-3.4,2.95,10.5),'#ffffff',LISO,celda(1,3)); m.box(-14,3,1,14,5,13.4,S); return m
def obelisco(q):
    m=M(); m.box(-4,-4,0,4,4,.5,'#e9dcc8'); m.box(-2.4,-2.4,.5,2.4,2.4,3.6,'#f6e8d2'); m.viga((0,0,3.6),(0,0,22),2.4,'#e8a98a',LISO,4,w2=1.6); m.cyl((0,0,22),1.13,1.9,4,'#ffd98a',METAL,r2=0); return m
def machu(q):
    """Ciudadela: andenes de piedra con pasto, recintos sin techo y el reloj solar."""
    m=M(); G='#8fc070'; G2='#a5cf7c'; st=celda(6,4); r=random.Random(5)
    def muro(x0,y0,x1,y1,z0,z1): 
        L=max(1,int(math.hypot(x1-x0,y1-y0)/9)) if q else 1
        for i in range(L): a,b=i/L,(i+1)/L; m.quad((x0+(x1-x0)*a,y0+(y1-y0)*a,z0),(x0+(x1-x0)*b,y0+(y1-y0)*b,z0),(x0+(x1-x0)*b,y0+(y1-y0)*b,z1),(x0+(x1-x0)*a,y0+(y1-y0)*a,z1),'#ffffff',LISO,st)
    N=7
    for k in range(N):                                                       # andenes en forma de U
        w=62-k*5.2; y0=-46+k*6; y1=52-k*1.5; z=k*2.6; t=2.6
        for A in(((-w,y0),(w,y0)),((w,y0),(w,y1)),((w,y1),(-w,y1)),((-w,y1),(-w,y0))): muro(*A[0],*A[1],z-(6 if k==0 else 0),z+t)
        m.quad((-w,y0,z+t),(w,y0,z+t),(w,y1,z+t),(-w,y1,z+t),G if k%2 else G2)
    Z=N*2.6
    def recinto(x,y,w,d,h,rz=0,hast=True):
        o=M(); g=.9; a=celda(6,4)
        for bx in((-w/2,-d/2,w/2,-d/2+g),(-w/2,d/2-g,w/2,d/2),(-w/2,-d/2+g,-w/2+g,d/2-g),(w/2-g,-d/2+g,w/2,d/2-g)): o.box(bx[0],bx[1],0,bx[2],bx[3],h,'#ffffff',LISO,cel=a,skip='-z')
        if hast:
            for s in(-1,1): X=s*(w/2-g/2); [o.f(p,'#cfc8b8') for p in([(X+g/2,-d/2,h),(X+g/2,d/2,h),(X+g/2,0,h+d*.36)],[(X-g/2,d/2,h),(X-g/2,-d/2,h),(X-g/2,0,h+d*.36)])]; o.quad((X-g/2,-d/2,h),(X+g/2,-d/2,h),(X+g/2,0,h+d*.36),(X-g/2,0,h+d*.36),'#e0d9ca'); o.quad((X+g/2,d/2,h),(X-g/2,d/2,h),(X-g/2,0,h+d*.36),(X+g/2,0,h+d*.36),'#e0d9ca')
        for s in(-1,1): o.quad((s*w*.2-.7,-d/2-.03,0),(s*w*.2+.7,-d/2-.03,0),(s*w*.2+.5,-d/2-.03,2.2),(s*w*.2-.5,-d/2-.03,2.2),'#3a3040')
        m.add(o,T(x,y,Z,rz))
    for i in range(11 if q else 6):
        x=-24+(i%4)*15+r.uniform(-1,1); y=-2+(i//4)*15+r.uniform(-1,1); 
        if abs(x)<30 and y<42: recinto(x,y,10+r.random()*2,7+r.random()*2,3.2+r.random(),r.choice([0,0,math.pi/2]),i%3!=2)
    m.box(-5,34,Z,5,42,Z+2.5,'#ffffff',cel=st); m.box(-2.5,36,Z+2.5,2.5,40,Z+3.6,'#d8d0c0'); m.viga((0,38,Z+3.6),(0,38,Z+5.6),1.1,'#d8d0c0',LISO,4,w2=.8)
    return m
def rueda_gigante(q):
    """Devuelve (soporte, aro): el aro gira en el juego."""
    a=M(); R=24; Z=27
    for s in(-1,1): [a.viga((x,s*4.5,0),(0,s*1.6,Z),1,'#fff0f2',LISO,6) for x in(-11,11)]; a.viga((-6.6,s*3.3,11),(6.6,s*3.3,11),.5,'#ffc9d4',LISO,4)
    a.cyl((0,-2.4,Z),1.6,4.8,12,'#ff8fa8',axis='y'); a.box(-13,-6,0,13,6,.5,'#f3cdd6'); a.box(-3,-7,.5,3,-4.5,3.2,'#8fe3d3'); b=M(); n=24 if q else 14
    for s in(-1,1):
        P=[(math.cos(i/n*math.tau)*R,s*1.2,math.sin(i/n*math.tau)*R) for i in range(n+1)]; b.tubo(P,.22,'#fff4f6',LISO,4); b.tubo([(x*.985,s*1.45,z*.985) for x,_,z in P],.1,[MENTA,LILA][s>0],NEON,3); [b.viga((0,s*1.2,0),P[i],.2,'#ffd9e2',LISO,3) for i in range(0,n,2)]
    c=M(); c.cyl((0,0,-2.2),1.35,.5,10,'#ffffff',PINTURA); c.cyl((0,0,-1.7),1.35,1.3,10,'#c9b9ee',VIDRIO,cap=False); c.cyl((0,0,-.4),1.45,.5,10,'#ffffff',PINTURA,r2=.3); return a,b,c
def faro(q):
    m=M(); n=18 if q else 10; [m.cyl((0,0,z),5-.42*i,5.2,n,['#fff4ee','#ff8f9f'][i%2],r2=5-.42*(i+1),cap=False) for i,z in enumerate([0,5.2,10.4,15.6,20.8])]; m.cyl((0,0,26),3.9,.6,n,'#fff4ee'); m.cyl((0,0,26.6),2.1,3.6,n,'#fff2c0',NEON); m.cyl((0,0,30.2),2.8,2.6,n,'#ff8f9f',r2=.2); m.cyl((0,0,0),7.5,1,n,'#e9d6c9'); return m
def tribuna(q):
    m=M(); w=40; cols=['#ff8fa3','#ffd23f','#5fc9b8','#8f7be8','#fff4ee','#ff9f5a']; r=random.Random(9)
    for k in range(8):
        m.box(-w/2,-6+k*1.5,0,w/2,-4.5+k*1.5,1.2+k*.95,'#efe2ea',skip='-z')
        if q:
            for i in range(26):
                if r.random()<.78: x=-w/2+1+i*1.5; z=1.2+k*.95; c=r.choice(cols); m.box(x-.28,-5.5+k*1.5,z,x+.28,-5.1+k*1.5,z+.75,c,skip='-z +y'); m.box(x-.16,-5.45+k*1.5,z+.75,x+.16,-5.15+k*1.5,z+1.08,r.choice(['#f3c3a0','#a86f4f','#e0a982']),skip='-z +y')
        else: m.quad((-w/2,-5.5+k*1.5,1.2+k*.95),(w/2,-5.5+k*1.5,1.2+k*.95),(w/2,-5.5+k*1.5,2.1+k*.95),(-w/2,-5.5+k*1.5,2.1+k*.95),cols[k%6])
    [m.viga((x,6,0),(x,6,13),.5,'#8f7be8',LISO,6) for x in(-18,-6,6,18)]; m.quad((-w/2-1,-6,14.5),(w/2+1,-6,14.5),(w/2+1,7,12.6),(-w/2-1,7,12.6),'#ffffff',LISO,celda(3,3)); m.quad((w/2+1,-6,14.4),(-w/2-1,-6,14.4),(-w/2-1,7,12.5),(w/2+1,7,12.5),'#d9c9dd'); m.box(-w/2,6,0,w/2,6.5,9,'#d9c9e6'); [(m.box(x-6.2,6.4,1.9,x+6.2,6.62,8.1,'#fff4ee',LISO,skip='-y'),m.quad((x+6,6.66,2),(x-6,6.66,2),(x-6,6.66,8),(x+6,6.66,8),'#ffffff',VENTANA,celda(2+i*2,7,2,1),ao=.2)) for i,x in enumerate((-13,0,13))]; return m
def meta(q):
    m=M(); W=11; [m.box(min(s*W,s*(W+1.4)),-.7,0,max(s*W,s*(W+1.4)),.7,8.4,'#ff6f91') for s in(-1,1)]; c=celda(1,7,1,.25)
    for y in(-.72,.72): s=1 if y<0 else -1; [m.quad((s*(-W+i*5.5),y,6.4),(s*(-W+(i+1)*5.5),y,6.4),(s*(-W+(i+1)*5.5),y,8.4),(s*(-W+i*5.5),y,8.4),'#ffffff',VENTANA,c,ao=0) for i in range(4)]
    m.box(-W,-.7,6.4,W,.7,8.4,'#ffd23f',skip='-y +y'); return m
def pilon(q):
    m=M(); [m.viga((s*11.5,0,-14),(s*8.5,0,46),2.2,'#ffd9e0',LISO,6,w2=1.4) for s in(-1,1)]; [m.box(-10,-1,z,10,1,z+1.8,'#ffc2cf') for z in(16,42)]; [m.esfera((s*8.5,0,46.8),.9,7,5,'#ff5a6e',NEON) for s in(-1,1)]; return m
HITOS={'eiffel':eiffel,'arco':arco,'louvre':louvre,'coliseo':coliseo,'panteon':panteon,'obelisco':obelisco,'machu':machu,'faro':faro,'tribuna':tribuna,'meta':meta,'pilon':pilon}
