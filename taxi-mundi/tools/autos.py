# Autos: carrocería por secciones + subdivisión, pasos de rueda con booleanos y detalles pegados a la superficie.
from base import *
NEGRO='#241f2e'; GOMA='#1e1b26'; CUERO='#ff7f7a'
def carroceria(L,W,est,lev,faldon,cortes):
    """est: lista (t de atrás -1 a adelante 1, z abajo, z faldón, z cintura, z tapa, medio ancho)."""
    V=[];F=[];K=[]; n=len(est); ring=13
    for (t,b,fa,be,to,w) in est:
        y=t*L/2; h=[(0,b),(w*.72,b),(w*.93,b+.05),(w*1.0,fa),(w*.985,(fa+be)/2+.03),(w*.93,be),(w*.6,to)]
        V+=[Vector((-x,y,z)) for x,z in reversed(h[1:])]+[Vector((x,y,z)) for x,z in h]
    # anillo: 6 puntos izquierda (arriba->abajo), centro abajo, 6 derecha (abajo->arriba) ; tapa une los extremos
    for i in range(n-1):
        for j in range(ring):
            a=i*ring+j; b=i*ring+(j+1)%ring; F.append((a,b,b+ring,a+ring)); k=j if j<6 else 11-j
            K.append(1 if k in(3,4,5) and faldon else 0)
    for o,g in((0,-1),((n-1)*ring,1)):                                          # puntas en franjas de lado a lado: si fueran un solo polígono se arrugan al suavizar
        for j in range(6): q=(o+j,o+j+1,o+11-j,o+12-j) if j<5 else (o+5,o+6,o+7); F.append(q[::g]); K.append(1 if j>2 and faldon else 0)
    return V,F,K
def pegar(m,bv,cx,cy,w,h,eje,col,code=LISO,nx=8,ny=2,off=.012,curva=0,inc=0,borde=.03,cel=None):
    """Calcomanía con grosor sobre la carrocería. eje: 'y-','y+','x+','x-','z+' (desde dónde se proyecta)."""
    far=12; G=[]
    def R(u,v):
        if eje[0]=='y': sg=-1 if eje[1]=='-' else 1; o=Vector((u,sg*far,v)); d=Vector((0,-sg,0))
        elif eje[0]=='x': sg=1 if eje[1]=='+' else -1; o=Vector((sg*far,u,v)); d=Vector((-sg,0,0))
        else: o=Vector((u,v,far)); d=Vector((0,0,-1))
        r=bv.ray_cast(o,d)
        if r[0] is None: return None
        n=r[1] if r[1].dot(d)<0 else -r[1]; return r[0]+n*off*1.3-d*off*.5,-n.dot(d),r[0].y
    def cerca(p): a,n,_,_=bv.find_nearest(p); n=n if n.x*a.x+n.y*a.y>=0 else -n; return a+n*off*1.5
    fila=lambda j:[(cx+s*w/2,cy+(j/ny*2-1)*h/2+curva*s*s+inc*s) for s in(i/nx*2-1 for i in range(nx+1))]
    if eje[0]!='y': G=[(lambda r:r[0] if r else None)(R(*p)) for j in range(ny+1) for p in fila(j)]
    else:                                                                     # de la fila que mejor mira y del centro hacia afuera; al llegar a una esquina, la calcomanía dobla con la chapa
        m0,dy=(.4,.13) if eje[1]=='-' else (.13,.3)                           # las trompas son tendidas: ahí se acepta más inclinación
        sg=-1 if eje[1]=='-' else 1; P=[fila(j) for j in range(ny+1)]; i0=min(range(nx+1),key=lambda i:abs(P[0][i][0])); mira=lambda j:(lambda r:r[1] if r else 0)(R(*P[j][i0])); j0=max(range(ny+1),key=mira); H=[None]*(ny+1); f=[None]*(nx+1); dob=set()
        for paso in(range(i0,nx+1),range(i0,-1,-1)):
            ul=yl=None
            for i in paso:
                u,v=P[j0][i]; r=R(u,v)
                if r and r[1]>m0*.85 and(yl is None or abs(r[2]-yl)<.22): f[i]=r[0]; ul,yl=u,r[2]
                elif yl is None:
                    if r: f[i]=r[0]
                else: f[i]=cerca(Vector((ul,yl-sg*abs(u-ul),v))); dob.add(i)
        H[j0]=f
        for paso in(range(j0+1,ny+1),range(j0-1,-1,-1)):
            a=H[j0]
            for j in paso:
                f=[None]*(nx+1)
                for i in range(nx+1):
                    u,v=P[j][i]; r=R(u,v); k=a[i]
                    if r and r[1]>m0 and i not in dob and(k is None or abs(r[0].y-k.y)<dy): f[i]=r[0]
                    elif k is not None: f[i]=cerca(Vector((k.x,k.y,v)))
                H[j]=a=f
        G=[p for f in H for p in f]
    flip=eje in('y+','x-')
    for j in range(ny):
        for i in range(nx):
            q=[G[j*(nx+1)+i],G[j*(nx+1)+i+1],G[(j+1)*(nx+1)+i+1],G[(j+1)*(nx+1)+i]]
            if any(p is None for p in q): continue
            uv=None
            if cel: f=lambda a,b:(cel[0]+(cel[2]-cel[0])*(1-a if flip else a),cel[1]+(cel[3]-cel[1])*b); uv=[f(i/nx,j/ny),f((i+1)/nx,j/ny),f((i+1)/nx,(j+1)/ny),f(i/nx,(j+1)/ny)]
            if flip: q=q[::-1]; uv=uv and uv[::-1]
            m.f(q,col,code,uv,50,.5)
def cabina(est,lev,techo,pilares,tapa=0):
    """est: (y, z base, z techo, medio ancho base, medio ancho techo). Devuelve malla con techo pintado y vidrio."""
    V=[];F=[];K=[];n=len(est);r=10
    for (y,zb,zt,wb,wt) in est:
        V+=[Vector(p) for p in[(-wb,y,zb),(-(wb*.55+wt*.45),y,zb+(zt-zb)*.55),(-wt,y,zt-.1*(zt-zb)),(-wt*.88,y,zt-.005),(-wt*.45,y,zt+.02),(wt*.45,y,zt+.02),(wt*.88,y,zt-.005),(wt,y,zt-.1*(zt-zb)),(wb*.55+wt*.45,y,zb+(zt-zb)*.55),(wb,y,zb)]]
    for i in range(n-1):
        for j in range(r-1):
            a=i*r+j; F.append((a,a+1,a+r+1,a+r)); K.append(2 if (j in(2,3,4,5,6) and techo[i]) or (i in pilares and j not in(2,3,4,5,6)) else 3)
    F.append(tuple(range(r))[::-1]); K.append(2 if tapa else 3); F.append(tuple((n-1)*r+j for j in range(r))); K.append(3)
    return subdividir(V,F,K,lev)
def rueda(R=.34,A=.24,estilo=0,q=1):
    m=M(); n=20 if q else 10; bl=estilo==3
    m.cyl((-A/2,0,0),R*.93,.03,n,GOMA,r2=R,axis='x',cap=False); m.cyl((-A/2+.03,0,0),R,A-.06,n,GOMA,axis='x',cap=False); m.cyl((A/2-.03,0,0),R,.03,n,GOMA,r2=R*.93,axis='x',cap=False)
    for s in(-1,1):
        o=M(); (o.cyl((A/2,0,0),R*.93,-.004,n,GOMA,r2=R*.88,axis='x',cap=False),o.cyl((A/2-.004,0,0),R*.88,-.008,n,'#fff6ee',r2=R*.7,axis='x',cap=False)) if bl else o.cyl((A/2,0,0),R*.93,-.012,n,GOMA,r2=R*.74,axis='x',cap=False); o.cyl((A/2-.012,0,0),R*.74,-.03,n,'#fbf1f0',METAL,r2=R*.66,axis='x',cap=False); o.f([(A/2-.045,math.cos(i/n*math.tau)*R*.66,math.sin(i/n*math.tau)*R*.66) for i in range(n)],'#b9aebf' if estilo in(0,3) else '#2e2838',METAL)
        ray=[9,5,6,0][estilo]
        for i in range(ray if q else 0):
            a=i/ray*math.tau; d=Vector((0,math.cos(a),math.sin(a))); p=Vector((0,-math.sin(a),math.cos(a))); w=R*(.085 if estilo==0 else .13); x=A/2-.02
            A0=d*R*.12+Vector((x,0,0)); B0=d*R*.7+Vector((x-.008,0,0)); o.f([A0-p*w*.7,B0-p*w,B0+p*w,A0+p*w*.7],'#fff6f4' if estilo!=1 else '#d8d2e4',METAL)
        o.cyl((A/2-.03,0,0),R*(.5 if bl else .17),.035 if bl else .025,(14 if bl else 10) if q else 6,'#ffffff',METAL,r2=R*.2 if bl else None,axis='x')
        m.add(o,None if s==1 else Matrix.Rotation(math.pi,4,'Z'))
    for f in range(len(m.F)):
        p,c,k,uv,sm,ao=m.F[f]; m.F[f]=(p,c,k,uv,sm,0 if k==METAL else .3)
    return m
def cilin(y,z,rr,x0,x1,q):
    """cilindro para recortar un paso de rueda"""
    V=[];n=20 if q else 12
    for x in(x0,x1): V+=[Vector((x,y+math.cos(i/n*math.tau)*rr,z+math.sin(i/n*math.tau)*rr)) for i in range(n)]
    F=[(i,(i+1)%n,n+(i+1)%n,n+i)[::-1] for i in range(n)]+[tuple(range(n)),tuple(range(n,2*n))[::-1]]; ob=objeto(V,F); bm=bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(ob.data); bm.free(); return ob
def ensamblar(E,q):
    """E: ficha del auto. q=1 detalle, q=0 versión lejana (pocos triángulos)."""
    limpiar(); lev=2 if q else 1; L,W=E['L'],E['W']; R=E['R']; m=M(); cortes=[]
    EJ=(E['yr'],) if E.get('tri') else (E['yf'],E['yr'])
    for y in EJ: cortes+=[cilin(y,E['zr'],R*1.17,s*(W/2-.27),s*W,q) for s in(-1,1)] if E.get('bajo') else [cilin(y,E['zr'],R*1.17,-W,W,q)]   # bajo: el capó queda por debajo del paso de rueda
    if E.get('hueco') and q:
        x,y0,y1,z0,z1=E['hueco']; V=[Vector((a*x*(.94 if c==z0 else 1),b,c)) for c in(z0,z1) for a,b in((-1,y0),(1,y0),(1,y1),(-1,y1))]; cu=objeto(V,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]); bv=cu.modifiers.new('b','BEVEL'); bv.width=.1; bv.segments=3; cortes.append(cu)
    V,F,K=carroceria(L,W,E['est'],lev,E.get('faldon'),cortes); V,F,K=subdividir(V,F,K,lev,cortes)
    if E.get('dos'): V,F,K=parte(V,F,K,E['dos'][0])
    mats=[]; fal=E.get('faldon') or NEGRO
    for f,k in zip(F,K):
        c=sum((V[i] for i in f),Vector())/len(f); dr=min(max(math.hypot(V[i].y-y,V[i].z-E['zr']) for i in f) for y in EJ)
        if dr<R*1.18: mats.append((hx(NEGRO),LISO))
        elif E.get('hueco') and q and abs(c.x)<E['hueco'][0]-.01 and E['hueco'][1]+.01<c.y<E['hueco'][2]-.01 and c.z<E['hueco'][4] and c.z<max(V[i].z for i in f)+.5 and dentro(c,E['hueco']): mats.append((hx(E.get('interior',CUERO)),LISO))
        elif E.get('dos') and c.z>E['dos'][0]: mats.append((hx(E['dos'][1]),LISO))
        elif k==1: mats.append((hx(fal),LISO) if E.get('faldon')!='pintura' else (hx('#e9dfe6'),PINTURA))
        else: mats.append((hx('#ffffff'),PINTURA))
    m.malla(V,F,mats,40); bv=m.bvh()
    for y in EJ:                                                              # fondo del paso de rueda
        for s in(-1,1): x=s*(W/2-.34); m.box(min(x,x-s*.02),y-R,E['zr']-R*.4,max(x,x-s*.02),y+R,E['zr']+R,NEGRO)
    if E.get('cab'):
        Vc,Fc,Kc=cabina(E['cab'],lev if q else 1,E['techo'],E['pil'],E.get('tapa',0)); tc=(hx(E['dos'][1]),LISO) if E.get('dos') else (hx('#ffffff'),PINTURA)
        m.malla(Vc,Fc,[tc if k==2 else (hx('#4a4264'),VIDRIO) for k in Kc],40)
    E['det'](m,bv,q); return m
def parte(V,F,K,z):
    """corta las caras por la altura z, para que el cambio de color salga recto"""
    V=list(V); M2={}; F2=[]; K2=[]
    def cruce(a,b):
        k=(min(a,b),max(a,b))
        if k not in M2: p,q=V[k[0]],V[k[1]]; V.append(p+(q-p)*((z-p.z)/(q.z-p.z))); M2[k]=len(V)-1
        return M2[k]
    for f,k in zip(F,K):
        A=[];B=[]
        for i,a in enumerate(f):
            b=f[(i+1)%len(f)]; da,db=V[a].z-z,V[b].z-z; (A if da>=0 else B).append(a)
            if da*db<0: c=cruce(a,b); A.append(c); B.append(c)
        for q in(A,B):
            if len(q)>2: F2.append(tuple(q)); K2.append(k)
    return V,F2,K2
def dentro(c,h): x,y0,y1,z0,z1=h; return z0-.02<=c.z<z1-.02 and (abs(c.x)<x-.02)
def faros(m,bv,z,x,w,h,col='#fff8e6',inc=0,nx=8,curva=0):
    """faro: cuna oscura, lente y tira de luz de día"""
    for s in(-1,1):
        pegar(m,bv,s*x,z-h*.06,w*1.16,h*1.42,'y+','#2a2436',VIDRIO,nx,3,.008,curva,inc*s)
        if h<.07 or nx<5: pegar(m,bv,s*x,z,w,h,'y+',col,NEON,nx,1,.018,curva,inc*s); continue
        pegar(m,bv,s*x,z+h*.14,w*.98,h*.6,'y+',col,NEON,nx,2,.018,curva,inc*s); pegar(m,bv,s*x,z-h*.48,w*.98,h*.2,'y+','#ffd9a0',NEON,nx,1,.018,curva,inc*s)
def piloto(m,bv,x,z,w,h,q,inc=0):
    """luz trasera: cuna oscura, freno arriba, retro e intermitente abajo; si llega a la esquina, dobla con la chapa"""
    n=8 if q else 2
    for s in(-1,1):
        if not q: pegar(m,bv,s*x,z,w,h,'y-','#ff4a5c',STOP,n,1,.014,0,inc*s); continue
        pegar(m,bv,s*x,z,w+.035,h+.035,'y-','#4d1230',VIDRIO,n+2,3,.008,0,inc*s); pegar(m,bv,s*x,z+h*.18,w*.95,h*.5,'y-','#ff4a5c',STOP,n,2,.02,0,inc*s)
        pegar(m,bv,s*(x-w*.27),z-h*.3,w*.38,h*.24,'y-','#fff4ee',LISO,4,1,.02,0,inc*s*.4); pegar(m,bv,s*(x+w*.2),z-h*.3,w*.5,h*.24,'y-','#ffb04a',LISO,5,1,.02,0,inc*s*.5)
RAYA='#3d3046'
def junta(m,bv,z,w,e='y-',nx=22): pegar(m,bv,0,z,w,.013,e,RAYA,LISO,nx,1,.005)      # línea donde termina una pieza de la chapa
def tapa(m,bv,x,y0,y1,lin=1):
    """cofre o maletera vistos desde arriba: dos juntas a lo largo y una que cierra en y1"""
    for s in(-1,1): pegar(m,bv,s*x,(y0+y1)/2,.014,abs(y1-y0),'z+',RAYA,LISO,1,12,.005)
    if lin: pegar(m,bv,0,y1,x*2,.014,'z+',RAYA,LISO,12,1,.005)
def escape(m,x,y,z,r,q): o=M(); o.cyl((0,0,0),r,-.14,10 if q else 6,'#e9dfe8',METAL,axis='y',cap=False); o.cyl((0,-.04,0),r*.86,-.02,10 if q else 6,NEGRO,axis='y'); m.add(o,T(x,y,z))
def difusor(m,bv,z,w,h,q,tubos=(),r=.05,n=5):
    """panel bajo con aletas y tubos de escape"""
    pegar(m,bv,0,z,w,h,'y-',NEGRO,LISO,12 if q else 4,2,.01); H=lambda x,a=z:bv.ray_cast(Vector((x,-12,a)),Vector((0,1,0)))[0]
    for i in range(n if q else 0): x=(i/(n-1)-.5)*w*.62; p=H(x); p and m.box(x-.011,p.y-.05,z-h*.62,x+.011,p.y+.12,z+h*.36,'#3a3344')
    for x in tubos: p=H(x); p and escape(m,x,p.y+.04,z-h*.05,r,q)
def espejos(m,y,z,x):
    for s in(-1,1): o=M(); o.esfera((0,0,0),.1,12,7,'#ffffff',PINTURA,esc=(1.1,.6,.74)); o.f([(math.cos(a/8*math.tau)*.082,-.046,math.sin(a/8*math.tau)*.052) for a in range(8)],'#cfe4ff',METAL); m.add(o,T(s*(x+.12),y,z)); m.viga((s*(x-.06),y+.01,z-.05),(s*(x+.08),y,z-.02),.05,NEGRO)
def puertas(m,bv,ys,z0,z1,x=1):
    for s in('x+','x-'):
        for y in ys: pegar(m,bv,y,(z0+z1)/2,.016,z1-z0,s,'#6d5470',LISO,1,5,.004)
def manijas(m,bv,ys,z):
    for s in('x+','x-'):
        for y in ys: pegar(m,bv,y,z,.2,.045,s,'#fff4f2',METAL,2,1,.03)
def volante(m,c,r=.19,tilt=.5):
    c=Vector(c); R=Matrix.Translation(c)@Matrix.Rotation(-tilt,4,'X'); P=[R@Vector((math.cos(a/12*math.tau)*r,0,math.sin(a/12*math.tau)*r)) for a in range(13)]; m.tubo(P,.018,NEGRO,n=5); m.viga(R@Vector((-r,0,0)),R@Vector((r,0,0)),.05,NEGRO); m.viga(c,c+Vector((0,.35,-.12)),.05,NEGRO)
def asiento(m,x,y,z,col,w=.5):
    o=M(); o.esfera((0,.02,.1),.3,10,6,col,esc=(w/.6,.95,.42)); B=Matrix.Rotation(.2,4,'X')
    for zz,ww,hh,g in((.1,w*.98,.5,.15),(.56,w*.62,.2,.12)):                       # respaldo y cabecera de una pieza, con costura
        n=6; P=[(ww/2*s*(1-.10*abs(k)),zz+hh*j) for s,j,k in((-1,0,0),(1,0,0),(1,1,1),(-1,1,1))]; F=[B@Vector((px,-.22+g/2,pz)) for px,pz in P]; K=[B@Vector((px*.9,-.22-g/2,pz)) for px,pz in P]; o.quad(K[0],K[1],K[2],K[3],col); o.quad(F[1],F[0],F[3],F[2],col); [o.quad(F[i],F[(i+1)%4],K[(i+1)%4],K[i],'#ffd9cf') for i in range(4)]; [o.quad(K[i],K[(i+1)%4],F[(i+1)%4],F[i],'#ffd9cf') for i in range(4)]
    for s in(-1,0,1): o.quad(*[B@Vector((s*w*.27+dx,-.3-.005,zz)) for dx,zz in((-.012,.14),(.012,.14),(.012,.56),(-.012,.56))],'#ff9a90')
    m.add(o,T(x,y,z))

# ---------- fichas ----------
def det_brisa(m,bv,q):
    nx=14 if q else 4
    pegar(m,bv,0,.735,1.72,.15,'y-','#7a1f38',VIDRIO,nx,2,.008,-.035); pegar(m,bv,0,.755,1.64,.035,'y-','#ff3d55',STOP,nx,1,.02,-.035); pegar(m,bv,0,.712,1.6,.03,'y-','#ff3d55',STOP,nx,1,.02,-.035)
    difusor(m,bv,.345,1.16,.17,q,(-.44,.44),.052)
    if q: junta(m,bv,.632,2.5); tapa(m,bv,.66,-2.08,-1.05); tapa(m,bv,.62,1.05,2.06,0); junta(m,bv,.47,2.3,'y+')
    pegar(m,bv,0,.56,.42,.1,'y-','#ffffff',LISO,2,1,.015,cel=celda(1,7.75,1,.25))
    faros(m,bv,.63,.66,.46,.05,inc=.06); pegar(m,bv,0,.36,1.1,.18,'y+',NEGRO,LISO,nx,2,.01,.02); puertas(m,bv,(-.55,.78),.36,.8); manijas(m,bv,(-.36,),.72); espejos(m,.62,.93,.84)
    if q:
        m.box(-.68,.5,.42,.68,.72,.83,'#352c42'); m.box(-.14,-.55,.36,.14,.5,.56,'#ffe7e2')
        for s in(-1,1): asiento(m,s*.37,-.18,.33,'#fff1e2'); m.esfera((s*.37,-.72,.8),.2,8,5,'#ffffff',PINTURA,z0=0,esc=(1,1.5,.5))
        volante(m,(-.37,.36,.78)); m.box(-.12,.49,.6,.12,.505,.78,'#8fe9e0',NEON)
    for s in(-1,1): m.tubo([(s*.78,.86,.8),(s*.69,.52,1.2)],.028,NEGRO,n=6)
    m.tubo([(-.69,.52,1.2),(-.35,.475,1.245),(.35,.475,1.245),(.69,.52,1.2)],.03,NEGRO,n=6); m.tubo([(-.78,.86,.8),(-.4,.97,.82),(.4,.97,.82),(.78,.86,.8)],.022,NEGRO,n=5)
    for a,b in zip([(-.78,.86,.8),(-.4,.97,.82),(.4,.97,.82)],[(-.4,.97,.82),(.4,.97,.82),(.78,.86,.8)]):
        k=lambda p:(p[0]*.88,p[1]-.43 if abs(p[0])<.5 else p[1]-.34,1.235 if abs(p[0])<.5 else 1.2); m.quad(a,k(a),k(b),b,'#b9a8dc',VIDRIO,ao=0); m.quad(b,k(b),k(a),a,'#b9a8dc',VIDRIO,ao=0)
BRISA=dict(L=4.5,W=1.94,R=.36,zr=.36,yf=1.38,yr=-1.36,faldon='#ff7f7a',hueco=(.72,-.78,.66,.34,1.2),interior='#ff9a92',det=det_brisa,
 est=[(-1,.36,.44,.7,.78,.72),(-.95,.26,.4,.78,.86,.9),(-.72,.2,.4,.84,.92,.985),(-.45,.18,.38,.82,.9,.97),(-.2,.18,.36,.78,.84,.95),(.15,.18,.36,.77,.83,.95),(.35,.18,.37,.78,.86,.96),(.62,.19,.38,.76,.84,.97),(.86,.22,.38,.66,.72,.92),(.97,.28,.4,.58,.62,.78),(1,.34,.42,.55,.58,.66)])
def det_sedan(m,bv,q):
    nx=12 if q else 4
    piloto(m,bv,.68,.8,.44,.16,q,.02)
    if q: junta(m,bv,.665,2.5); tapa(m,bv,.6,-2.2,-1.78,0); tapa(m,bv,.66,1.25,2.2,0); junta(m,bv,.52,2.3,'y+'); [pegar(m,bv,s*.7,.46,.2,.035,'y-','#ff4a5c',LISO,3,1,.012) for s in(-1,1)]
    pegar(m,bv,0,.8,.84,.045,'y-','#fff2f0',METAL,nx,1,.014); pegar(m,bv,0,.6,.46,.12,'y-','#ffffff',LISO,2,1,.015,cel=celda(1,7.75,1,.25)); difusor(m,bv,.345,1.3,.13,q,(-.5,.5),.045)
    faros(m,bv,.72,.64,.42,.1,inc=.04); pegar(m,bv,0,.68,.74,.17,'y+',NEGRO,LISO,nx,3,.01); pegar(m,bv,0,.68,.7,.02,'y+','#f5ecf0',METAL,nx,1,.022); pegar(m,bv,0,.36,1.4,.15,'y+',NEGRO,LISO,nx,2,.01)
    puertas(m,bv,(-1.0,-.02,.92),.4,.86); manijas(m,bv,(-.72,.24),.8); espejos(m,.78,1.0,.86)
SEDAN=dict(L=4.7,W=1.86,R=.35,zr=.35,yf=1.42,yr=-1.4,det=det_sedan,
 est=[(-1,.38,.46,.84,.9,.68),(-.95,.27,.42,.9,.97,.86),(-.72,.2,.4,.92,1.0,.93),(-.4,.19,.38,.9,.97,.93),(0,.19,.38,.89,.95,.93),(.35,.19,.38,.88,.95,.93),(.62,.2,.39,.84,.92,.93),(.86,.22,.4,.77,.83,.89),(.97,.3,.42,.66,.7,.76),(1,.36,.44,.62,.64,.64)],
 cab=[(-1.72,.9,.94,.74,.7),(-1.12,.9,1.38,.84,.63),(-.72,.9,1.47,.86,.66),(-.08,.9,1.5,.87,.67),(.1,.9,1.5,.87,.67),(.42,.9,1.47,.86,.65),(1.22,.88,.92,.78,.72)],techo=[0,1,1,1,1,0],pil=(1,3))
def det_suv(m,bv,q):
    nx=12 if q else 4
    piloto(m,bv,.8,.99,.3,.22,q); pegar(m,bv,0,1.045,1.2,.035,'y-','#ff4a5c',STOP,nx,1,.014)
    if q: junta(m,bv,.68,2.7); tapa(m,bv,.68,1.15,2.1,0); junta(m,bv,.62,2.6,'y+'); m.viga((0,-2.3,1.17),(.34,-2.15,1.3),.018,NEGRO); [pegar(m,bv,s*.74,.6,.24,.035,'y-','#ff4a5c',LISO,3,1,.012) for s in(-1,1)]; [escape(m,s*.56,-2.16,.38,.05,q) for s in(-1,1)]
    pegar(m,bv,0,.84,.46,.12,'y-','#ffffff',LISO,2,1,.015,cel=celda(1,7.75,1,.25)); pegar(m,bv,0,.46,1.6,.2,'y-',NEGRO,LISO,nx,1,.012)
    faros(m,bv,.95,.68,.4,.09); pegar(m,bv,0,.86,.9,.26,'y+',NEGRO,LISO,nx,3,.01); pegar(m,bv,0,.45,1.6,.18,'y+',NEGRO,LISO,nx,2,.012); puertas(m,bv,(-.98,-.04,.9),.5,1.06); manijas(m,bv,(-.7,.22),.98); espejos(m,.78,1.2,.92)
    for s in(-1,1): m.tubo([(s*.62,-1.5,1.74),(s*.62,-1.3,1.8),(s*.62,.1,1.8),(s*.62,.3,1.74)],.025,NEGRO,n=5)
SUV=dict(L=4.55,W=1.96,R=.4,zr=.4,yf=1.36,yr=-1.34,faldon=NEGRO,det=det_suv,
 est=[(-1,.46,.56,1.06,1.12,.78),(-.96,.34,.52,1.1,1.18,.93),(-.72,.28,.5,1.1,1.18,.98),(-.35,.27,.48,1.08,1.16,.98),(0,.27,.48,1.07,1.15,.98),(.38,.27,.48,1.06,1.14,.98),(.64,.28,.49,1.04,1.12,.98),(.87,.3,.5,.98,1.04,.95),(.97,.38,.52,.88,.92,.84),(1,.44,.54,.82,.85,.74)],
 cab=[(-2.06,1.08,1.14,.8,.76),(-1.86,1.08,1.6,.86,.7),(-1.5,1.08,1.72,.89,.72),(-.6,1.08,1.76,.9,.73),(-.46,1.08,1.76,.9,.73),(.3,1.08,1.72,.89,.71),(1.06,1.06,1.1,.82,.78)],techo=[0,1,1,1,1,0],pil=(1,3))
def det_bambino(m,bv,q):
    for s in(-1,1):
        p=bv.ray_cast(Vector((s*.53,-9,.72)),Vector((0,1,0)))[0]; o=M(); o.cyl((0,.03,0),.105,-.05,12 if q else 6,'#fff4ee',METAL,axis='y'); o.cyl((0,-.02,0),.085,-.016,12 if q else 6,'#ff4a5c',STOP,axis='y'); q and o.cyl((0,-.036,0),.036,-.006,8,'#ffb04a',LISO,axis='y'); m.add(o,T(s*.53,p.y-.012,.72))
        o=M(); o.cyl((0,0,0),.135,.05,14 if q else 8,'#fff4ee',METAL,axis='y'); o.cyl((0,.05,0),.11,.012,14 if q else 8,'#fff8de',NEON,axis='y'); r=bv.ray_cast(Vector((s*.5,6,.72)),Vector((0,-1,0))); m.add(o,T(s*.5,r[0].y-.035,.72))
    pegar(m,bv,0,.56,.4,.11,'y-','#ffffff',LISO,2,1,.015,cel=celda(1,7.75,1,.25)); pegar(m,bv,0,.33,1.3,.07,'y-','#fff4ee',METAL,8 if q else 3,1,.05); pegar(m,bv,0,.33,1.3,.07,'y+','#fff4ee',METAL,8 if q else 3,1,.05); pegar(m,bv,0,.58,.5,.03,'y+','#fff4ee',METAL,6,1,.02); pegar(m,bv,0,.66,.12,.12,'y+','#ff6b6b',LISO,3,3,.02)
    if q: tapa(m,bv,.44,-1.62,-1.3,0); tapa(m,bv,.5,.9,1.55,0); junta(m,bv,.47,1.9); [pegar(m,bv,0,.72+i*.035,.46,.014,'y-',RAYA,LISO,6,1,.006) for i in range(4)]; escape(m,.34,-1.62,.25,.035,q)
    puertas(m,bv,(-.42,.62),.36,.84); manijas(m,bv,(-.24,),.78); espejos(m,.58,.98,.74)
BAMBINO=dict(L=3.35,W=1.58,R=.3,zr=.3,yf=1.02,yr=-1.02,det=det_bambino,
 est=[(-1,.34,.44,.76,.84,.56),(-.93,.24,.4,.86,.96,.73),(-.66,.19,.38,.9,1.02,.79),(-.3,.18,.37,.88,.98,.79),(.1,.18,.37,.87,.96,.79),(.45,.18,.37,.85,.95,.79),(.72,.2,.38,.8,.9,.77),(.92,.24,.4,.7,.78,.69),(1,.32,.42,.58,.64,.52)],
 cab=[(-1.34,.9,.98,.6,.55),(-.92,.9,1.32,.69,.52),(-.56,.9,1.44,.72,.55),(-.06,.9,1.47,.73,.56),(.1,.9,1.47,.73,.56),(.3,.9,1.42,.72,.54),(.86,.88,.93,.66,.6)],techo=[0,1,1,1,1,0],pil=(1,))
def det_rayo(m,bv,q):
    nx=16 if q else 4
    pegar(m,bv,0,.74,1.84,.12,'y-','#2a1828',VIDRIO,nx,2,.008,-.02); pegar(m,bv,0,.752,1.76,.034,'y-','#ff3d55',STOP,nx,1,.02,-.02); difusor(m,bv,.4,1.5,.24,q,(),.05,7); pegar(m,bv,0,.6,.36,.09,'y-','#ffffff',LISO,2,1,.015,cel=celda(1,7.75,1,.25))
    if q: junta(m,bv,.655,2.6); tapa(m,bv,.62,.98,2.1,0); [pegar(m,bv,0,-1.2-i*.13,.84,.03,'z+','#5a4a66',LISO,4,1,.024) for i in range(4)]
    for s in(-1,1):
        for d in(-.09,.09):
            o=M(); o.cyl((0,0,0),.07,-.12,10 if q else 6,'#e9dfe8',METAL,axis='y'); m.add(o,T(s*.42+d,-2.14,.42))
        m.viga((s*.6,-1.85,.9),(s*.66,-2.0,1.1),.05,NEGRO)
        pegar(m,bv,s*.52,.27,.44,.14,'y+',NEGRO,LISO,5,2,.01)
        for e in('x+','x-'): pegar(m,bv,-.78,.62,.5,.2,e,NEGRO,LISO,4,2,.01,inc=.06)
    m.box(-.95,-2.18,1.09,.95,-1.86,1.13,'#ffffff',PINTURA); faros(m,bv,.58,.7,.4,.05,'#eafcff',inc=.05); puertas(m,bv,(-.5,.72),.3,.72); espejos(m,.72,.88,.86); pegar(m,bv,0,-1.35,.9,.6,'z+',NEGRO,VIDRIO,4,4,.01)
RAYO=dict(L=4.5,W=2.0,R=.35,zr=.35,bajo=1,yf=1.36,yr=-1.32,faldon=NEGRO,det=det_rayo,
 est=[(-1,.34,.46,.76,.82,.8),(-.95,.24,.4,.82,.88,.95),(-.7,.16,.34,.86,.92,1.0),(-.4,.14,.3,.8,.88,.98),(-.1,.14,.28,.72,.8,.95),(.2,.14,.28,.72,.78,.95),(.46,.14,.3,.82,.76,.99),(.7,.14,.3,.8,.72,.99),(.9,.16,.28,.56,.56,.93),(1,.2,.28,.4,.43,.76)],
 cab=[(-1.75,.84,.88,.6,.52),(-.95,.8,1.08,.74,.54),(-.4,.76,1.17,.8,.57),(-.22,.76,1.18,.81,.57),(.1,.74,1.13,.8,.56),(1.0,.7,.75,.72,.62)],techo=[0,1,1,1,0],pil=(1,))
def det_combi(m,bv,q):
    for s in(-1,1):
        pegar(m,bv,s*.72,.86,.16,.33,'y-','#4d1230',VIDRIO,3,4,.008); pegar(m,bv,s*.72,.93,.12,.15,'y-','#ff4a5c',STOP,2,2,.02); pegar(m,bv,s*.72,.77,.12,.1,'y-','#ffb04a',LISO,2,2,.02); o=M(); o.cyl((0,0,0),.15,.05,14 if q else 8,'#fff4ee',METAL,axis='y'); o.cyl((0,.05,0),.12,.012,14 if q else 8,'#fff8de',NEON,axis='y'); r=bv.ray_cast(Vector((s*.56,6,.84)),Vector((0,-1,0))); m.add(o,T(s*.56,r[0].y-.03,.84))
        pegar(m,bv,s*.56,.62,.2,.07,'y+','#ffb04a',NEON,2,1,.016)
    for e in('y+','y-'): pegar(m,bv,0,.42,1.6,.13,e,'#fff4ee',METAL,8 if q else 3,1,.05)
    b2=m.bvh(); pegar(m,b2,0,1.56,1.16,.5,'y-',NEGRO,LISO,8 if q else 3,4 if q else 1,.008); pegar(m,b2,0,1.56,1.06,.42,'y-','#4a4264',VIDRIO,8 if q else 3,4 if q else 1,.016)
    if q: junta(m,bv,.52,2.3); [pegar(m,bv,s*.6,.76,.013,.44,'y-',RAYA,LISO,1,5,.005) for s in(-1,1)]; escape(m,.5,-2.06,.32,.04,q)
    pegar(m,bv,0,.66,.42,.11,'y-','#ffffff',LISO,2,1,.015,cel=celda(1,7.75,1,.25)); pegar(m,bv,0,1.02,.3,.3,'y+','#fff4ee',METAL,4,4,.014); puertas(m,bv,(-.5,.5,1.25),.45,1.08); manijas(m,bv,(.66,-.36),.98); espejos(m,1.62,1.3,.84)
    m.box(-.62,-1.5,1.98,.62,.7,2.02,NEGRO)
    for i in range(5): y=-1.4+i*.5; m.box(-.64,y,2.02,.64,y+.05,2.06,'#c98a4a')
    m.box(-.5,-1.2,2.06,0,-.5,2.34,'#e0705f'); m.box(.05,-1.25,2.06,.5,-.7,2.26,'#6aa8c9'); m.box(-.4,-.3,2.06,.35,.3,2.3,'#e8b65a')
COMBI=dict(L=4.5,tapa=1,W=1.82,R=.34,zr=.34,yf=1.36,yr=-1.34,dos=(1.02,'#fff3e6'),det=det_combi,
 est=[(-1,.46,.56,1.0,1.12,.78),(-.96,.34,.52,1.02,1.18,.88),(-.6,.28,.5,1.02,1.18,.91),(-.2,.27,.5,1.02,1.18,.91),(.3,.27,.5,1.02,1.18,.91),(.7,.28,.5,1.02,1.18,.91),(.93,.32,.52,1.0,1.16,.86),(1,.42,.56,.96,1.08,.74)],
 cab=[(-2.16,1.1,1.5,.8,.7),(-2.0,1.1,1.9,.86,.72),(-1.0,1.1,1.97,.88,.74),(-.86,1.1,1.97,.88,.74),(.3,1.1,1.98,.88,.74),(.44,1.1,1.98,.88,.74),(1.5,1.1,1.92,.87,.72),(1.95,1.1,1.56,.83,.72),(2.14,1.1,1.2,.78,.72)],techo=[1,1,1,1,1,1,0,0],pil=(0,2,4))
def bus(q):
    m=M(); n=7
    m.box(-1.25,-5.5,.45,1.25,5.5,1.25,'#ffffff',PINTURA); m.box(-1.25,-5.5,.3,1.25,5.5,.45,NEGRO); m.box(-1.22,-5.47,1.25,1.22,5.47,2.7,'#4a4264',VIDRIO); m.box(-1.25,-5.5,2.7,1.25,5.5,3.05,'#fff4ee'); m.box(-.9,-4,3.05,.9,-1,3.3,'#e9dfe6')
    for s in(-1,1):
        for i in range(n+1): y=-5.4+i*10.7/n; m.box(min(s*1.2,s*1.26),y-.08,1.25,max(s*1.2,s*1.26),y+.08,2.7,'#fff4ee')
        m.box(s*.95-.2,5.5,.7,s*.95+.2,5.53,.95,'#fff8de',NEON); m.box(s*1.05-.12,-5.53,.8,s*1.05+.12,-5.5,1.3,'#ff4a5c',STOP)
        for y in(3.4,-3.4): m.box(min(s*1.2,s*1.27),y-.62,.3,max(s*1.2,s*1.27),y+.62,1.1,NEGRO)
    m.box(-.8,5.49,2.74,.8,5.54,3.0,'#ffb04a',NEON); m.quad((1.27,-2.6,1.35),(1.27,1.4,1.35),(1.27,1.4,2.55),(1.27,-2.6,2.55),'#ffffff',LISO,celda(4,7,2,1)); m.quad((-1.27,1.4,1.35),(-1.27,-2.6,1.35),(-1.27,-2.6,2.55),(-1.27,1.4,2.55),'#ffffff',LISO,celda(2,7,2,1)); return m
def letrero_taxi():
    m=M(); m.box(-.34,-.11,0,.34,.11,.05,NEGRO)
    c=celda(1,7.25,1,.25); m.box(-.3,-.09,.05,.3,.09,.24,'#ffd23f',NEON,skip='-y +y -z')
    m.quad((-.3,-.09,.05),(.3,-.09,.05),(.3,-.09,.24),(-.3,-.09,.24),'#ffffff',NEON,c,ao=0); m.quad((.3,.09,.05),(-.3,.09,.05),(-.3,.09,.24),(.3,.09,.24),'#ffffff',NEON,c,ao=0); return m
def sirena():
    m=M(); m.box(-.55,-.13,0,.55,.13,.05,NEGRO); m.box(-.53,-.11,.05,-.1,.11,.17,'#ff3b55',NEON); m.box(.1,-.11,.05,.53,.11,.17,'#4a7bff',NEON); m.box(-.1,-.1,.05,.1,.1,.14,'#fff4ee'); return m
def robot():
    """Conductor: robot con antena, manos en el timón."""
    m=M(); c='#ff8078'; o='#ffb3a8'
    m.esfera((0,0,.3),.2,10,7,c,esc=(1,.8,1.25)); m.cyl((0,0,.5),.07,.08,8,'#4a4058'); m.esfera((0,.01,.76),.23,12,8,c,esc=(1.12,.95,.86)); m.cyl((0,0,.93),.015,.13,6,'#4a4058'); m.esfera((0,0,1.08),.04,8,5,'#fff6ec',NEON)
    for s in(-1,1): m.cyl((s*.24,0,.76),.075,s*.05,10,o,axis='x'); m.tubo([(s*.2,0,.44),(s*.28,.16,.32),(s*.15,.42,.42)],.05,c,n=7); m.esfera((s*.15,.45,.44),.065,8,5,o)
    m.esfera((0,.05,.76),.2,10,6,'#3a2f4a',VIDRIO,esc=(1.0,1,.62))
    for s in(-1,1): m.esfera((s*.08,.235,.77),.032,6,4,'#bff6ff',NEON)
    return m
AUTOS={'brisa':(BRISA,1),'sedan':(SEDAN,0),'suv':(SUV,0),'bambino':(BAMBINO,0),'rayo':(RAYO,1),'combi':(COMBI,2)}
