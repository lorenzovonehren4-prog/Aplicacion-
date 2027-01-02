# Edificios por ciudad, árboles, gente y mobiliario. q=1 detalle cerca, q=0 versión lejana.
from base import *
def panel(m,w,d,pisos,hs,bays,col,code=PINTURA,cel=None,z0=0,lados=True,atras=True):
    """Muros divididos por piso y vano para que la sombra horneada caiga bien."""
    z=z0
    for h in hs:
        for i in range(bays): a=-w/2+w*i/bays; b=-w/2+w*(i+1)/bays; m.quad((a,0,z),(b,0,z),(b,0,z+h),(a,0,z+h),col,code,cel)
        if lados:
            m.quad((w/2,0,z),(w/2,d,z),(w/2,d,z+h),(w/2,0,z+h),col,code,cel); m.quad((-w/2,d,z),(-w/2,0,z),(-w/2,0,z+h),(-w/2,d,z+h),col,code,cel)
        if atras: m.quad((w/2,d,z),(-w/2,d,z),(-w/2,d,z+h),(w/2,d,z+h),col,code,cel)
        z+=h
    return z
def ventana(m,x,z,w,h,cel,marco,q,g=.14,p=.12,rep=True,code=VENTANA,cm=LISO):
    """Ventana de frente a -y en y=0."""
    y=-.03; m.quad((x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h),'#ffffff',code,cel,ao=.4)
    if not q: return
    a=[(x-w/2,z),(x+w/2,z),(x+w/2,z+h),(x-w/2,z+h)]; b=[(x-w/2-g,z-g),(x+w/2+g,z-g),(x+w/2+g,z+h+g),(x-w/2-g,z+h+g)]
    for i in range(4):
        j=(i+1)%4; A,B,C,D=a[i],a[j],b[j],b[i]
        m.quad((D[0],-p,D[1]),(C[0],-p,C[1]),(B[0],-p,B[1]),(A[0],-p,A[1]),marco,cm); m.quad((A[0],-p,A[1]),(B[0],-p,B[1]),(B[0],y,B[1]),(A[0],y,A[1]),marco,cm); m.quad((C[0],-p,C[1]),(D[0],-p,D[1]),(D[0],0,D[1]),(C[0],0,C[1]),marco,cm)
    if rep: m.box(x-w/2-g*1.6,-p*2,z-g-.12,x+w/2+g*1.6,0,z-g,marco,cm,skip='+y')
def en_lado(m,o,w,d,lado): m.add(o,T(w/2,d/2,0,math.pi/2) if lado>0 else T(-w/2,d/2,0,-math.pi/2))
def en_atras(m,o,w,d): m.add(o,T(0,d,0,math.pi))
def vano(o,x,z,w,h,cel,marco,q,code=VENTANA):
    """Ventana con marco simple: 12 triángulos de cerca, 2 de lejos."""
    if q: o.box(x-w/2-.13,-.1,z-.13,x+w/2+.13,0,z+h+.13,marco,LISO,skip='+y'); o.quad((x-w/2,-.115,z),(x+w/2,-.115,z),(x+w/2,-.115,z+h),(x-w/2,-.115,z+h),'#ffffff',code,cel,ao=.5)
    else: o.quad((x-w/2,-.03,z),(x+w/2,-.03,z),(x+w/2,-.03,z+h),(x-w/2,-.03,z+h),'#ffffff',code,cel,ao=.5)
def mural(o,x,z,w,i,q):
    """Anuncio pintado en la pared (proporción 2 a 1)."""
    h=w/2
    if q: o.box(x-w/2-.14,-.1,z-.14,x+w/2+.14,0,z+h+.14,'#fff4ee',LISO,skip='+y')
    o.quad((x-w/2,-.12,z),(x+w/2,-.12,z),(x+w/2,-.12,z+h),(x-w/2,-.12,z+h),'#ffffff',VENTANA,celda(2+i*2,7,2,1),ao=.3)
def enredadera(o,x,z,w,h,r,q):
    c=celda(3,5)
    for i in range(7 if q else 3): a=r.uniform(-.5,.5); b=(i+.5)/(7 if q else 3); t=r.uniform(.8,1.25)*(1 if q else 1.5); o.quad((x+a*w-t,-.16-.03*i,z+b*h-t),(x+a*w+t,-.16-.03*i,z+b*h-t),(x+a*w+t,-.3-.03*i,z+b*h+t),(x+a*w-t,-.3-.03*i,z+b*h+t),['#ffffff','#e6ffd8','#d6f0c8'][i%3],HOJA,c,ao=.4)
def banda(o,l,z,h,col,q,sal=.14):
    if q: o.box(-l/2,-sal,z,l/2,0,z+h,col,LISO,skip='+y')
    else: o.quad((-l/2,-.04,z),(l/2,-.04,z),(l/2,-.04,z+h),(-l/2,-.04,z+h),col)
def toldo(m,x,z,w,cel,sal=1.5,cae=.7,q=1):
    u0,v0,u1,v1=cel; y=-.05; m.quad((x-w/2,-sal,z-cae),(x+w/2,-sal,z-cae),(x+w/2,y,z),(x-w/2,y,z),'#ffffff',LISO,cel); m.quad((x-w/2,y,z-.04),(x+w/2,y,z-.04),(x+w/2,-sal,z-cae-.04),(x-w/2,-sal,z-cae-.04),'#cbb0c0',LISO,cel); m.quad((x-w/2,-sal,z-cae-.28),(x+w/2,-sal,z-cae-.28),(x+w/2,-sal,z-cae),(x-w/2,-sal,z-cae),'#f4e8ee',LISO,cel)
    if q:
        for s in(-1,1): X=x+s*w/2; m.f([(X,-sal,z-cae),(X,y,z),(X,y,z-cae)][::s],'#f0dfe6',LISO)
def tienda(m,x,w,h,cel,z=.25): m.quad((x-w/2,-.06,z),(x+w/2,-.06,z),(x+w/2,-.06,z+h),(x-w/2,-.06,z+h),'#ffffff',VENTANA,cel,ao=.5)
def letrero(m,x,z,w,i,y=-.25): c=celda((i%4)*2,6+(i//4)*.5,2,.5); h=w/4; m.box(x-w/2,y,z,x+w/2,0,z+h,'#f6e6ea',LISO,skip='+y -y'); m.quad((x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h),'#ffffff',VENTANA,c,ao=0)
MENTA,LILA,CORAL,CELE='#7ff5dc','#c79bff','#ff8ea6','#8fdcff'

def miami(var,q):
    w,pisos,d=[(20,3,13),(16,4,13),(24,4,14),(18,5,14),(22,3,13)][var]; m=M(); r=random.Random(var); hs=[4.6]+[3.5]*pisos; bays=[5,4,6,5,5][var]; B='#fff4ee'; neon=[MENTA,LILA,CORAL,CELE,MENTA][var]
    H=panel(m,w,d,pisos,hs,bays,'#ffffff',PINTURA,celda(4,4))
    m.quad((-w/2,0,H),(w/2,0,H),(w/2,d,H),(-w/2,d,H),'#e9c9d4'); m.box(-w/2-.15,-.15,H-.1,w/2+.15,.3,H+.9,B,LISO)
    for s in(-1,1): m.box(min(s*(w/2-.3),s*(w/2+.15)),.3,H-.1,max(s*(w/2-.3),s*(w/2+.15)),d,H+.9,B,LISO)
    bw=w/bays; torre=(bays//2) if var!=2 else 0; z=4.6
    for p in range(pisos):
        for i in range(bays):
            x=-w/2+bw*(i+.5)
            if i==torre and var in(0,1,3): continue
            if var in(1,4) and i in(0,bays-1): ventana(m,x,z+.85,1.9,1.9,celda(7,3),B,q,.1,.08,False)
            else: ventana(m,x,z+.9,bw*.66,1.75,celda(r.choice([0,0,1,1,2]),0),B,q,.1,.1,False)
        if q or p==0: m.box(-w/2-.55,-.6,z+2.95,w/2+.55,.02,z+3.15,B,LISO,skip='+y'); m.box(-w/2-.57,-.63,z+3.02,w/2+.57,-.6,z+3.08,neon,NEON,skip='+y')
        for s in(-1,1):
            o=M(); banda(o,d,z-.05,.16,B,q)
            if p==pisos-1 and q: o.box(-d/2,-.17,z+3.1,d/2,-.02,z+3.17,neon,NEON,skip='+y')
            if p==1 and s==(1 if var%2 else -1): mural(o,0,z+.22,6.1,var%3,q)
            else:
                for k in(-1,0,1): vano(o,k*d*.3,z+.95,2.2,1.6,celda(r.choice([0,1,2]),0),B,q)
            en_lado(m,o,w,d,s)
        o=M(); nb=max(3,bays-1)
        for i in range(nb): vano(o,-w/2+w*(i+.5)/nb,z+.95,1.9,1.6,celda(r.choice([0,1,2,2]),0),B,0)
        banda(o,w,z-.05,.16,B,q); en_atras(m,o,w,d)
        z+=3.5
    for s in(-1,1):
        o=M(); tienda(o,-d*.2,5.6,3.3,celda([0,4,0][(var+(s>0))%3],[1,1,2][(var+(s>0))%3],2,1)); toldo(o,-d*.2,4.35,5.8,celda(3+(var+(s>0))%2,3),1.3,.55,q); vano(o,d*.28,.1,1.7,2.9,celda(2,3),B,q); banda(o,d,0,.28,'#f3cdd6',q,.12); en_lado(m,o,w,d,s)
    if var in(0,1,3):                                                       # torre central con neones
        x=-w/2+bw*(torre+.5); t=bw*.42; top=H+[3.2,4.5,3.6][[0,1,3].index(var)]; m.box(x-t,-1.0,4.4,x+t,.6,top,'#ffffff',PINTURA,skip='-z'); m.box(x-t*.6,-1.0,top,x+t*.6,.5,top+1,B,LISO)
        for k in(-.72,0,.72): m.box(x+t*k-.1,-1.3,5,x+t*k+.1,-1.0,top+.5,B,LISO,skip='+y'); m.box(x+t*k-.05,-1.36,5.2,x+t*k+.05,-1.3,top+.3,[neon,LILA,CORAL][int(k*1.4+1)],NEON,skip='+y')
    else:
        for x in((-w/2+1.1,w/2-1.1) if var==4 else (-w/2+1.4,)): m.box(x-.5,-.9,4.6,x+.5,.3,H+3,'#ffffff',PINTURA,skip='-z'); m.box(x-.09,-1.0,5,x+.09,-.9,H+2.6,neon,NEON,skip='+y')
        letrero(m,2 if var==2 else 0,H+.95,8,0 if var==2 else 7)
    n=w//8; sw=w/n
    for i in range(int(n)):
        x=-w/2+sw*(i+.5); tienda(m,x,sw*.86,3.3,celda([0,4,0][(i+var)%3],[1,1,2][(i+var)%3],2,1)); toldo(m,x,4.35,sw*.84,celda(3+(i+var)%2,3),1.5,.6,q)
    m.box(-w/2-.1,-.12,0,w/2+.1,0,.28,'#f3cdd6',LISO,skip='+y'); m.box(-w*.2,d*.4,H,w*.05,d*.75,H+1.8,'#f2dfe4')
    return m,w,d,H
def paris(var,q):
    w,pisos,bays=[(18,4,6),(14,4,4),(22,5,7),(16,4,5)][var]; d=13; m=M(); r=random.Random(40+var); S='#fff3e0'; hs=[4.6]+[3.35]*pisos; bw=w/bays
    H=panel(m,w,d,pisos,hs,bays,'#ffffff',PINTURA,celda(3,4))
    z=4.6; rl=celda(6,5)
    for p in range(pisos):
        for i in range(bays):
            x=-w/2+bw*(i+.5); ventana(m,x,z+.28,1.35,2.45,celda(r.choice([3,3,4]),0),S,q,.16,.13,False)
            if p not in(1,pisos-1): m.quad((x-.95,-.4,z+.1),(x+.95,-.4,z+.1),(x+.95,-.4,z+1.05),(x-.95,-.4,z+1.05),'#ffffff',HOJA if 0 else LISO,rl,ao=0)
            if p not in(1,pisos-1) and q: m.box(x-.95,-.42,z+.0,x+.95,0,z+.12,S,LISO,skip='+y')
        if p in(1,pisos-1):                                               # balcón corrido
            m.box(-w/2,-.85,z-.12,w/2,0,z+.06,S,LISO,skip='+y'); n=max(2,int(w/3.2))
            for i in range(n): a=-w/2+w*i/n; b=a+w/n; m.quad((a,-.8,z+.06),(b,-.8,z+.06),(b,-.8,z+1.05),(a,-.8,z+1.05),'#ffffff',LISO,rl,ao=0)
            if q:
                for i in range(bays): x=-w/2+bw*i+.4; m.box(x-.15,-.6,z-.62,x+.15,0,z-.12,S,LISO,skip='+y')
        else: m.box(-w/2-.05,-.2,z-.14,w/2+.05,0,z+.02,S,LISO,skip='+y')
        for s in(-1,1):
            o=M(); banda(o,d,z-.14,.16,S,q,.18)
            if p==1 and s>0 and var in(1,3): mural(o,0,z+.3,5.4,2,q)
            else:
                for k in(-1,0,1): vano(o,k*d*.3,z+.45,1.25,2.15,celda(r.choice([3,4]),0),S,q)
            en_lado(m,o,w,d,s)
        o=M(); nb=max(3,bays-1)
        for i in range(nb): vano(o,-w/2+w*(i+.5)/nb,z+.45,1.25,2.1,celda(r.choice([3,4,4]),0),S,0)
        banda(o,w,z-.14,.16,S,q,.18); en_atras(m,o,w,d)
        z+=3.35
    for s in(-1,1):
        k=(var+(s>0))%4; o=M(); tienda(o,-d*.2,5.6,3.4,celda([2,6,6,2][k],[1,1,2,2][k],2,1)); toldo(o,-d*.2,4.35,5.8,celda([6,5,3,6][k],3),1.1,.5,q); vano(o,d*.28,.1,1.6,2.9,celda(0,3),S,q); en_lado(m,o,w,d,s)
    m.box(-w/2-.35,-.6,H-.15,w/2+.35,0,H+.3,S,LISO); m.box(-w/2-.2,0,H-.15,w/2+.2,d+.2,H+.3,S,LISO,skip='-y')
    a=[(-w/2,.15),(w/2,.15),(w/2,d),(-w/2,d)]; t=1.5; h=3.3; b=[(-w/2+t*.6,.15+t),(w/2-t*.6,.15+t),(w/2-t*.6,d-t),(-w/2+t*.6,d-t)]; zc=celda(1,4)
    for i in range(4): j=(i+1)%4; m.quad((*a[i],H+.3),(*a[j],H+.3),(*b[j],H+.3+h),(*b[i],H+.3+h),'#ffffff',METAL,zc)
    m.quad(*[(*p,H+.3+h) for p in b],'#8a94aa',METAL)
    for i in range(0,bays):
        if not q and i%2: continue
        x=-w/2+bw*(i+.5); o=M(); ventana(o,0,0,1.15,1.55,celda(3 if i%3 else 4,0),S,q,.14,.1,False); m.add(o,T(x,.35,H+.75)); m.box(x-.72,.36,H+.55,x+.72,1.5,H+2.5,S,LISO,skip='+y -y'); m.quad((x-.72,.36,H+.55),(x+.72,.36,H+.55),(x+.72,.36,H+2.5),(x-.72,.36,H+2.5),S); m.box(x-.85,.2,H+2.5,x+.85,1.7,H+2.62,'#8d97ad',METAL)
    for s in(-1,1): X=s*(w/2-.7); m.box(X-.5,d*.35,H+2,X+.5,d*.65,H+5.4,'#e9cdb4'); [m.cyl((X,d*.4+k*.9,H+5.4),.14,.6,6 if q else 4,'#c8674a') for k in range(4 if q else 2)]
    n=int(w//7); sw=w/n
    for i in range(n): x=-w/2+sw*(i+.5); k=(i+var*2)%4; tienda(m,x,sw*.88,3.4,celda([2,6,6,2][k],[1,1,2,2][k],2,1)); toldo(m,x,4.35,sw*.86,celda([6,5,3,6][k],3),1.3,.5,q)
    letrero(m,0,4.24,3.5,[4,1,6,4][var],-.66); return m,w,d,H+3.6
def roma(var,q):
    w,pisos,bays,d=[(17,3,5,13),(13,4,4,12),(22,3,6,14),(15,3,4,13)][var]; m=M(); r=random.Random(80+var); S='#f7ead6'; h0=4.4; hp=3.6; bw=w/bays; hs=[h0]+[hp]*pisos
    H=panel(m,w,d,pisos,hs,bays,'#ffffff',PINTURA,celda(4,4)); z=h0
    for p in range(pisos):
        for i in range(bays):
            x=-w/2+bw*(i+.5); cer=r.random()<.22; ventana(m,x,z+.8,1.3,1.95,celda(6 if cer else 5,0),S,q,.14,.12,True,LISO if cer else VENTANA)
            if not cer:
                for s in(-1,1): X=x+s*(.65+.5+.1); m.quad((X-.42,-.14,z+.78),(X+.42,-.14,z+.78),(X+.42,-.14,z+2.78),(X-.42,-.14,z+2.78),'#ffffff',LISO,(6/8+(.004 if s<0 else .0645),1-1/8+.004,6/8+(.0605 if s<0 else .121),1-.004)); q and m.box(X-.42,-.13,z+.78,X+.42,-.02,z+2.78,'#3d705f',LISO,skip='-y +y')
            if q and p==0 and var==2: m.f([(x-.95,-.2,z+2.98),(x+.95,-.2,z+2.98),(x,-.2,z+3.45)],S); m.box(x-.95,-.25,z+2.9,x+.95,0,z+3.0,S,LISO,skip='+y')
        m.box(-w/2-.08,-.16,z-.1,w/2+.08,0,z+.12,S,LISO,skip='+y')
        for s in(-1,2):
            o=M(); L=w if s==2 else d; nb=bays-1 if s==2 else 3; banda(o,L,z-.1,.22,S,q,.16)
            for i in range(nb):
                x=-L/2+L*(i+.5)/nb; cer=r.random()<.3; vano(o,x,z+.8,1.25,1.9,celda(6 if cer else 5,0),S,q if s!=2 else 0,LISO if cer else VENTANA)
                if not cer:
                    for t in(-1,1): X=x+t*1.14; o.quad((X-.38,-.13,z+.78),(X+.38,-.13,z+.78),(X+.38,-.13,z+2.72),(X-.38,-.13,z+2.72),'#ffffff',LISO,(6/8+(.004 if t<0 else .0645),1-1/8+.004,6/8+(.0605 if t<0 else .121),1-.004))
            if s==2: en_atras(m,o,w,d)
            else: en_lado(m,o,w,d,-1); en_lado(m,o,w,d,1)
        z+=hp
    for s in(-1,1):
        o=M(); k=(var+(s>0))%3; tienda(o,-d*.2,5.2,3.3,[celda(2,2,2,1),celda(0,2,2,1),celda(6,1,2,1)][k]); toldo(o,-d*.2,4.15,5.4,celda(5+k%2,3),1.3,.5,q); vano(o,d*.28,.1,1.7,2.8,celda(1,3),S,q,LISO); banda(o,d,0,.5,'#d9c6ae',q,.12)
        if s>0 or var%2: enredadera(o,d*.36*(-1 if var==2 else 1),3.6,1.5,5.5,r,q)
        en_lado(m,o,w,d,s)
    e=1.0; t=celda(0,4); a=[(-w/2-e,-e),(w/2+e,-e),(w/2+e,d+e),(-w/2-e,d+e)]; k=min(w,d)/2-1.5; b=[(-w/2+k,k),(w/2-k,k),(w/2-k,d-k),(-w/2+k,d-k)]; hr=2.5; n=max(2,int(w/4))
    m.box(-w/2-e,-e,H-.12,w/2+e,d+e,H+.08,'#8a5a3c',LISO)
    for i in range(4):
        j=(i+1)%4; N=n if q else 2
        for s in range(N): f=lambda P,Q,u:(P[0]+(Q[0]-P[0])*u,P[1]+(Q[1]-P[1])*u); m.quad((*f(a[i],a[j],s/N),H+.08),(*f(a[i],a[j],(s+1)/N),H+.08),(*f(b[i],b[j],(s+1)/N),H+.08+hr),(*f(b[i],b[j],s/N),H+.08+hr),'#ffffff',LISO,t)
    m.quad(*[(*p,H+.08+hr) for p in b],'#c9694a'); m.box(w*.2,d*.5,H+1.4,w*.2+.9,d*.5+1.3,H+3.9,'#e6bfa0')
    na=max(2,int(w//4.4)); aw=w/na
    for i in range(na):                                                     # arcos de planta baja
        x=-w/2+aw*(i+.5); W=aw*.68; kk=(i+var)%4; ce=[celda(2,2,2,1),celda(1,3),celda(0,2,2,1),celda(6,1,2,1)][kk]; m.quad((x-W/2,-.05,.1),(x+W/2,-.05,.1),(x+W/2,-.05,3.0),(x-W/2,-.05,3.0),'#ffffff',VENTANA if kk!=1 else LISO,ce,ao=.5)
        ns=8 if q else 4; ar=[(x+math.cos(math.pi*g/ns)*W/2,3.0+math.sin(math.pi*g/ns)*.75) for g in range(ns+1)]; m.f([(p[0],-.05,p[1]) for p in ar],'#ffb868',VENTANA)
        if q:
            pts=[(x+W/2,.1)]+ar+[(x-W/2,.1)]; out=[(x+(px-x)*1.18,pz if pz<.2 else 3.0+(pz-3.0)*1.25) for px,pz in pts]
            for g in range(len(pts)-1): A,B,C,D=pts[g],pts[g+1],out[g+1],out[g]; m.quad((A[0],-.22,A[1]),(D[0],-.22,D[1]),(C[0],-.22,C[1]),(B[0],-.22,B[1]),S); m.quad((A[0],-.22,A[1]),(B[0],-.22,B[1]),(B[0],-.05,B[1]),(A[0],-.05,A[1]),S); m.quad((D[0],0,D[1]),(C[0],0,C[1]),(C[0],-.22,C[1]),(D[0],-.22,D[1]),S)
        if kk in(0,3): toldo(m,x,4.1,aw*.9,celda(5+(i%2),3),1.5,.5,q)
    m.box(-w/2-.08,-.12,0,w/2+.08,0,.5,'#d9c6ae',LISO,skip='+y')
    if q:
        for i in range(0,bays,2): x=-w/2+bw*(i+.5); m.esfera((x,-.28,h0+.72),.3,7,4,'#ff6f91',HOJA,esc=(2,.7,.6))
    letrero(m,w*.18,h0-.02,3.6,[5,3,5,2][var],-.28); return m,w,d,H+2.6
def andes(var,q):
    w,d,p=[(9,8,1),(12,8,2),(15,9,2)][var]; m=M(); r=random.Random(120+var); hs=[3.2]*p; n=[3,4,5][var]; H=panel(m,w,d,p,hs,n,'#ffffff',PINTURA,celda(4,4)); az='#3f7fb5'; bw=w/n
    for k in range(p):
        for i in range(n):
            x=-w/2+bw*(i+.5); z=k*3.2
            if k==0 and i==n//2: m.quad((x-.7,-.06,.1),(x+.7,-.06,.1),(x+.7,-.06,2.4),(x-.7,-.06,2.4),'#8fc0e8',LISO,celda(1,3)); continue
            ventana(m,x,z+1,1.1,1.25,celda(5,0),az,q,.12,.1)
        if k==1: m.box(-w*.4,-1.2,3.15,w*.4,0,3.3,az,LISO,skip='+y'); c=celda(7,5); [m.quad((-w*.4+w*.8*i/3,-1.15,3.3),(-w*.4+w*.8*(i+1)/3,-1.15,3.3),(-w*.4+w*.8*(i+1)/3,-1.15,4.2),(-w*.4+w*.8*i/3,-1.15,4.2),'#ffffff',LISO,c,ao=0) for i in range(3)]
    for s in(-1,1):
        o=M()
        for k in range(p):
            for i in(-1,1): vano(o,i*d*.24,k*3.2+1,1.0,1.2,celda(5,0),az,q)
        if p>1: banda(o,d,3.1,.16,az,q,.1)
        if s<0: enredadera(o,d*.34,.8,.9,2.4,r,q)
        en_lado(m,o,w,d,s)
    o=M()
    for k in range(p):
        for i in range(n): vano(o,-w/2+bw*(i+.5),k*3.2+1,1.0,1.2,celda(5,0),az,0)
    en_atras(m,o,w,d)
    e=.8; t=celda(0,4)
    for s in(0,1):
        a,b=((-w/2-e,-e),(w/2+e,-e)) if s==0 else ((w/2+e,d+e),(-w/2-e,d+e)); N=max(2,int(w/4))
        for i in range(N): f=lambda u:(a[0]+(b[0]-a[0])*u); m.quad((f(i/N),a[1],H-.25),(f((i+1)/N),a[1],H-.25),(f((i+1)/N),d/2,H+2.1),(f(i/N),d/2,H+2.1),'#ffffff',LISO,t)
    for s in(-1,1): X=s*w/2; m.f([(X,0,H),(X,d,H),(X,d/2,H+1.9)][::s],'#ffffff',PINTURA)
    m.box(-w/2-.06,-.08,0,w/2+.06,d+.06,.6,'#a8a294',LISO,cel=celda(6,4)); return m,w,d,H+2.1
def torre(var,q):
    w,d,h=[(26,26,84),(22,30,108),(30,24,66)][var]; m=M(); c=celda([7,7,7][var],[0,4,0][var]); n=int(round(h/21)); 
    for k in range(n):
        z0=6+(h-6)*k/n; z1=6+(h-6)*(k+1)/n
        m.quad((-w/2,0,z0),(w/2,0,z0),(w/2,0,z1),(-w/2,0,z1),'#ffffff',VENTANA,c,ao=.3); m.quad((w/2,0,z0),(w/2,d,z0),(w/2,d,z1),(w/2,0,z1),'#f0dfee',VENTANA,c,ao=.3); m.quad((w/2,d,z0),(-w/2,d,z0),(-w/2,d,z1),(w/2,d,z1),'#e6d4ea',VENTANA,c,ao=.3); m.quad((-w/2,d,z0),(-w/2,0,z0),(-w/2,0,z1),(-w/2,d,z1),'#f0dfee',VENTANA,c,ao=.3)
    m.box(-w/2-.6,-.6,0,w/2+.6,d+.6,6,'#ffffff',PINTURA); tienda(m,0,w*.8,4.4,celda(0,1,2,1)) if 0 else m.quad((-w*.42,-.66,.3),(w*.42,-.66,.3),(w*.42,-.66,5),(-w*.42,-.66,5),'#ffffff',VENTANA,celda(0,1,2,1),ao=.4); m.box(-w/2-.3,-.3,h,w/2+.3,d+.3,h+1.4,'#fff4ee'); m.box(-w*.28,d*.25,h+1.4,w*.28,d*.75,h+6,'#ffffff',PINTURA); m.box(-w/2-.34,-.36,h+.5,w/2+.34,-.3,h+.75,[MENTA,LILA,CORAL][var],NEON)
    if var==1: m.cyl((0,d/2,h+6),.35,16,6,'#fff4ee',r2=.08); m.esfera((0,d/2,h+22),.5,6,4,'#ff5a6e',NEON)
    return m,w,d,h+1.4

# ---------- naturaleza ----------
def hoja_carta(m,c,u,v,cel,cen,col='#ffffff'):
    c=Vector(c); m.f([c-u-v,c+u-v,c+u+v,c-u+v],col,HOJA,[(cel[0],cel[1]),(cel[2],cel[1]),(cel[2],cel[3]),(cel[0],cel[3])],Vector(cen),0)
def palma(var,q):
    m=M(); r=random.Random(var); H=[8.2,10.5,6.6][var]; L=[1.1,1.7,.5][var]; P=[Vector((L*(i/5)**2,.12*math.sin(i),H*i/5)) for i in range(6)]; n=7 if q else 4
    st=range(5) if q else (0,2,)
    for i in range(5): a,b=P[i],P[i+1]; ra=.27-.03*i+(.1 if i==0 else 0); m.viga(a,b,ra*1.414,'#b08a86' if i%2 else '#a07d7c',LISO,n,w2=(.24-.03*i)*1.414)
    top=P[-1]; c=celda(0,5,2,1); N=13 if q else 8
    if q: m.esfera(top+Vector((0,0,-.15)),.34,7,5,'#8a6f5c')
    for k in range(N):
        a=k*2.399+var; up=.75-.95*(k/N); ln=3.1+r.random()*.7; d=Vector((math.cos(a),math.sin(a),0)); s=Vector((-math.sin(a),math.cos(a),0)); seg=4 if q else 2; pr=None
        for j in range(seg+1):
            t=j/seg; p=top+d*ln*(t*.96)+Vector((0,0,up*ln*t-1.5*ln*.62*t*t)); w=.72; z=Vector((0,0,-.16*(1 if 0<t<1 else 0)))
            if pr:
                for e in(-1,1):
                    q4=[pr[0],p,p+s*e*w+z,pr[0]+s*e*w+pr[2]]; u0=c[0]+(c[2]-c[0])*pr[1]; u1=c[0]+(c[2]-c[0])*t; vm=(c[1]+c[3])/2; ve=c[3] if e>0 else c[1]; m.f(q4 if e>0 else q4[::-1],'#ffffff',HOJA,[(u0,vm),(u1,vm),(u1,ve),(u0,ve)] if e>0 else [(u0,ve),(u1,ve),(u1,vm),(u0,vm)],top+Vector((0,0,-3)),0)
            pr=(p,t,z)
    return corteza(m)
def copa(m,cen,rx,rz,cel,n,q,col1,col2,seed,g0=.6):
    r=random.Random(seed); cen=Vector(cen); o=M(); o.esfera(cen,rx*(.74 if q else .84),9 if q else 6,6 if q else 4,'#ffffff',HOJA,esc=(1,1,rz/rx))
    for p,_,k,uv,sm,ao in o.F: z=sum(v.z for v in p)/len(p); t=max(0,min(1,(z-cen.z)/rz*.5+.5)); a,b=hx(col1),hx(col2); m.F.append((p,tuple(a[i]+(b[i]-a[i])*t for i in range(3)),k,uv,80,.5))
    for i in range(int(n*1.9) if q else n//2):
        u=r.uniform(-.8,1); a=i*2.399; s=math.sqrt(1-u*u); d=Vector((math.cos(a)*s,math.sin(a)*s,u)); e=r.uniform(.72,.98); p=cen+Vector((d.x*rx*e,d.y*rx*e,d.z*rz*e)); d=(d+Vector((r.uniform(-.55,.55),r.uniform(-.55,.55),r.uniform(-.1,.6)))).normalized(); x=d.orthogonal().normalized(); y=d.cross(x); R=Matrix.Rotation(r.random()*6,3,d); g=rx*(g0*r.uniform(.8,1.15) if q else .75); t=.5+.5*(u*.5+.5)+r.uniform(-.07,.07); hoja_carta(m,p,R@x*g,R@y*g,cel,cen+Vector((0,0,-rz)),(t,t,t))
def arbol(tipo,var,q):
    m=M(); n=7 if q else 4
    if tipo=='platano':                                                    # calles de París
        H=5.2+var; m.viga((0,0,0),(.1,0,H),.5,'#b5a394',LISO,n,w2=.34); [m.viga((.1,0,H-1.2),(math.cos(a)*1.5,math.sin(a)*1.5,H+1),.22,'#a89384',LISO,4,w2=.1) for a in(0,2.1,4.2)]
        for a,rr,z,s in((0,1.5,H+1.2,2.0),(2.1,1.5,H+1.5,2.0),(4.2,1.4,H+1.1,2.0),(1,.1,H+2.9,2.1)): copa(m,(math.cos(a)*rr,math.sin(a)*rr,z),s,s*.85,celda(3 if var else 2,5),12,q,'#7c8a66','#f2f5e8',int(a*9)+var)
    elif tipo=='pino':                                                     # pino piñonero de Roma
        H=9+var*2; m.viga((0,0,0),(.35,.1,H*.55),.5,'#8f6250',LISO,n,w2=.36); m.viga((.35,.1,H*.55),(.1,0,H),.36,'#9a6a55',LISO,n,w2=.24); [m.viga((.25,0,H*.72),(math.cos(a)*2.3,math.sin(a)*2.3,H+.2),.18,'#9a6a55',LISO,4,w2=.08) for a in(0.5,2.6,4.6)]
        for a,rr,z,s in((.5,2,H+.5,2.5),(2.6,2,H+.6,2.5),(4.6,2,H+.4,2.5),(0,0,H+1.2,2.9)): copa(m,(math.cos(a)*rr,math.sin(a)*rr,z),s,s*.42,celda(4,5),11,q,'#6f8068','#eef4e6',int(a*9)+var)
    elif tipo=='cipres':
        H=8+var*2.5; m.viga((0,0,0),(0,0,1.2),.3,'#7d5648',LISO,4); copa(m,(0,0,1+H*.42),1.15,H*.46,celda(4,5),30,q,'#59695a','#c3ccb8',var,.8)
    elif tipo=='abeto':
        H=7+var*2; m.viga((0,0,0),(0,0,H*.3),.34,'#7a5547',LISO,5)
        r=random.Random(var+5); cel=celda(4,5); K=8 if q else 5
        for i in range(K):                                                 # pisos de ramas que caen hacia afuera
            t=i/(K-1); z=H*(.16+.80*t); rr=H*(.27*(1-t)**.85+.035); n=max(4,int((7 if q else 4)*(1-t*.45)))
            for j in range(n):
                a=j/n*math.tau+i*1.1+r.uniform(-.2,.2); d=Vector((math.cos(a),math.sin(a),0)); s=Vector((-d.y,d.x,0)); p=Vector((0,0,z))+d*rr*.52; u=(d+Vector((0,0,-.42+.25*t)))*rr*.62; g=.55+.45*t+r.uniform(-.08,.08); hoja_carta(m,p,s*rr*.62,u,cel,Vector((0,0,z-rr*1.2)),(g,g,g))
        m.cyl((0,0,H*.1),H*.17,H*.86,7 if q else 5,'#2c3a2b',HOJA,r2=0,sm=60)
    elif tipo=='arbusto': [copa(m,(x,y,.42),.62,.5,celda(5 if (i+var)%2 else 2,5),7,q,'#6f7c62','#f0f3e6',i) for i,(x,y) in enumerate(((-.5,0),(.45,.1)))]
    return corteza(m)
def roca(var):
    limpiar(); r=random.Random(var); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1)
    for v in bm.verts: k=1+r.uniform(-.28,.22); v.co=Vector((v.co.x*k*1.3,v.co.y*k,max(-.35,v.co.z*k*.8)))
    m=M(); [m.f([v.co for v in f.verts],(.66+.1*f.normal.z,.6+.1*f.normal.z,.66+.06*f.normal.z)) for f in bm.faces]; bm.free(); return m
# ---------- mobiliario ----------
def farol(tipo,q):
    m=M(); n=8 if q else 4; o='#4a3f5c'
    if tipo=='miami': m.box(-.25,-.25,0,.25,.25,.7,o); m.viga((0,0,.7),(0,0,4.6),.16,o,LISO,n); m.box(-.3,-.3,4.6,.3,.3,5.2,'#fff3d0',NEON); m.box(-.36,-.36,5.2,.36,.36,5.3,'#fff4ee'); m.box(-.34,-.34,4.52,.34,.34,4.6,o)
    elif tipo=='paris':
        m.cyl((0,0,0),.28,.6,n,'#2f4a44',r2=.14); m.viga((0,0,.6),(0,0,3.9),.14,'#2f4a44',LISO,n); m.viga((-.55,0,3.8),(.55,0,3.8),.08,'#2f4a44')
        for x in(-.55,0,.55): z=3.85 if x else 4.15; m.cyl((x,0,z),.1,.42,6 if q else 4,'#ffeebb',NEON,r2=.18); m.cyl((x,0,z+.42),.2,.2,6 if q else 4,'#2f4a44',r2=.02)
    elif tipo=='roma': m.cyl((0,0,0),.24,.5,n,'#3a3440',r2=.1); m.viga((0,0,.5),(0,0,4.3),.12,'#3a3440',LISO,n); m.viga((0,0,4.1),(0,-.8,4.4),.07,'#3a3440'); m.cyl((0,-.8,3.9),.11,.42,6 if q else 4,'#ffdc98',NEON,r2=.2); m.cyl((0,-.8,4.32),.24,.16,6 if q else 4,'#3a3440',r2=.03)
    else: m.viga((0,0,0),(0,0,8.4),.2,'#d9cfe0',LISO,n,w2=.12); m.viga((0,0,8.3),(0,-2.2,8.8),.1,'#d9cfe0'); m.box(-.16,-2.9,8.72,.16,-2.0,8.84,'#d9cfe0'); m.box(-.12,-2.85,8.69,.12,-2.05,8.72,'#fff1cf',NEON)
    return m
def props():
    P={}
    m=M(); m.cyl((0,0,0),.2,.1,10,'#ff6f6a'); m.cyl((0,0,.1),.14,.5,10,'#ff6f6a'); m.cyl((0,0,.58),.18,.06,10,'#ff8f86'); m.esfera((0,0,.62),.15,10,4,'#ff6f6a',z0=0); m.cyl((0,0,.76),.04,.08,6,'#fff4ee')
    for s in(-1,1): m.cyl((s*.12,0,.42),.07,s*.1,8,'#fff4ee',axis='x')
    P['hidrante']=m
    m=M(); m.box(-1,-.05,.42,1,.4,.5,'#c98a5a'); m.box(-1,.38,.55,1,.44,.95,'#c98a5a'); [m.box(s*.8-.05,0,0,s*.8+.05,.42,.42,'#4a3f5c') for s in(-1,1)]; P['banca']=m
    m=M(); m.box(-1.6,-.45,0,1.6,.45,.55,'#fff0ec'); m.box(-1.5,-.35,.55,1.5,.35,.56,'#7a5a4a'); [m.esfera((-1.1+i*.55,(-1)**i*.1,.75),.36,7,5,['#5f9a68','#ff8fb0','#78b078','#ffb0c8','#5f9a68'][i],HOJA) for i in range(5)]; P['macetero']=m
    m=M(); m.cyl((0,0,0),.75,.3,12,'#2f5f4f'); m.cyl((0,0,.3),.66,2.5,12,'#ffffff',VENTANA,cap=False,cel=celda(2,7,2,1)); m.cyl((0,0,2.8),.85,.25,12,'#2f5f4f'); m.esfera((0,0,3.05),.7,12,5,'#3f7a66',z0=0,esc=(1,1,.8)); m.cyl((0,0,3.55),.05,.5,5,'#e8c35a'); P['columna']=m
    m=M(); m.cyl((0,0,.7),.42,.05,10,'#fff4ee'); m.viga((0,0,0),(0,0,2.5),.06,'#8a7a90'); c=M(); c.cyl((0,0,2.1),1.5,.6,8,'#ff8f8a',r2=.05); [c.F.__setitem__(i,(p,hx('#fff4ee') if i%2 else k,d,uv,0,ao)) for i,(p,k,d,uv,sm,ao) in enumerate(c.F)]; m.add(c)
    for a in(0,2.1,4.2): x,y=math.cos(a)*.85,math.sin(a)*.85; m.box(x-.2,y-.2,.42,x+.2,y+.2,.47,'#5fc9b8'); m.box(x*1.22-.2 if abs(x)>abs(y) else x-.2,y*1.22-.04,.47,x*1.22+.0 if abs(x)>abs(y) else x+.2,y*1.22+.04,.9,'#5fc9b8'); m.viga((x,y,0),(x,y,.42),.05,'#4a3f5c')
    P['mesa']=m
    m=M(); m.viga((0,0,0),(0,0,5.4),.18,'#4a3f5c',LISO,6); m.viga((0,0,5.3),(0,-3.4,5.5),.12,'#4a3f5c'); [ (m.box(-.2,y-.06,z-.55,.2,y+.3,z+.55,'#3a3148'),) for y,z in((-3.3,5.0),(0,3.2))]; P['semaforo']=m
    m=M(); m.box(-2.2,0,2.5,2.2,1.5,2.62,'#ffd23f'); [m.box(x-.05,1.35,0,x+.05,1.45,2.5,'#4a3f5c') for x in(-2.1,2.1)]; m.box(-2.1,1.38,.4,2.1,1.42,2.4,'#c9b8e8',VIDRIO); m.box(-1.5,.9,.45,1.5,1.3,.52,'#c98a5a'); c=celda(1,7.25,1,.25); m.box(-.9,-.05,2.62,.9,.1,3.1,'#ffd23f',skip='-y'); m.quad((-.9,-.05,2.62),(.9,-.05,2.62),(.9,-.05,3.1),(-.9,-.05,3.1),'#ffffff',VENTANA,c,ao=0); P['parada']=m
    m=M(); [m.viga((x,0,0),(x,0,5.4),.28,'#5a4c6c',LISO,6) for x in(-3.6,3.6)]; m.box(-5,-.15,5.4,5,.15,10.6,'#fff4ee')
    for k,cc in enumerate((celda(2,7,2,1),celda(4,7,2,1))): y=-.17 if k==0 else .17; q=[(-4.8,y,5.6),(4.8,y,5.6),(4.8,y,10.4),(-4.8,y,10.4)]; m.quad(*(q if k==0 else [q[1],q[0],q[3],q[2]]),'#ffffff',VENTANA,cc,ao=0)
    P['panel']=m
    m=M(); m.cyl((0,0,0),.36,.06,8,'#ff8a4a'); m.cyl((0,0,.06),.26,.34,10,'#ff8a4a',r2=.17); m.cyl((0,0,.4),.17,.16,10,'#fff4ee',r2=.12); m.cyl((0,0,.56),.12,.24,10,'#ff8a4a',r2=.04); P['cono']=m
    m=M(); m.box(-1.5,-.3,0,1.5,.3,.3,'#fff0ec'); m.box(-1.5,-.18,.3,1.5,.18,.95,'#ffffff',PINTURA); P['muro']=m
    m=M()                                                                   # fuente de plaza
    m.cyl((0,0,0),6.2,.7,24,'#efe0cc',cel=celda(3,4)); m.cyl((0,0,.7),5.7,.01,24,'#8fd6e8',VIDRIO); m.cyl((0,0,.7),1,1.6,12,'#efe0cc',r2=.6); m.cyl((0,0,2.3),.6,.35,16,'#f7ead6',r2=2.4); m.cyl((0,0,2.64),2.3,.02,16,'#8fd6e8',VIDRIO); m.cyl((0,0,2.64),.4,1.3,10,'#efe0cc',r2=.25); m.cyl((0,0,3.9),.25,.25,12,'#f7ead6',r2=1.1); m.esfera((0,0,4.4),.38,8,6,'#f7ead6')
    for k in range(8): a=k*math.tau/8; m.tubo([(math.cos(a)*2.3,math.sin(a)*2.3,2.7),(math.cos(a)*3.1,math.sin(a)*3.1,2.5),(math.cos(a)*3.7,math.sin(a)*3.7,.8)],.07,'#dff6ff',VIDRIO,4,0)
    P['fuente']=m
    m=M(); b='#f4e6d8'; m.esfera((0,0,1.15),.5,10,7,b,esc=(.72,1.25,.8)); m.viga((0,.45,1.3),(0,.85,2.05),.34,b,LISO,7,w2=.24); m.esfera((0,.98,2.12),.19,8,6,b,esc=(.8,1.35,.85)); [m.viga((s*.07,.84,2.25),(s*.1,.82,2.5),.07,b,LISO,4,w2=.03) for s in(-1,1)]
    for x in(-.2,.2):
        for y in(-.42,.42): m.viga((x,y,0),(x,y,.95),.15,b,LISO,5,w2=.2)
    m.box(-.4,-.35,1.42,.4,.3,1.56,'#ff5f7a'); m.box(-.42,-.1,1.43,.42,.05,1.57,'#ffd23f'); [m.esfera((s*.13,1.12,2.16),.03,5,3,'#2a2030') for s in(-1,1)]; P['llama']=m
    m=M(); m.box(-1.5,-1.2,2.4,1.5,1.5,2.6,'#fff4ee'); [m.viga((x,y,0),(x*.75,y*.75,2.4),.16,'#ffe0b8') for x in(-1.4,1.4) for y in(-1.1,1.4)]; m.box(-1,-.5,2.6,1,1.2,4.6,'#ffffff',PINTURA); m.quad((-.7,-.52,3.3),(.7,-.52,3.3),(.7,-.52,4.3),(-.7,-.52,4.3),'#ffffff',VENTANA,celda(0,0)); m.f([(-1.3,-.9,4.6),(1.3,-.9,4.6),(1.3,.35,5.5),(-1.3,.35,5.5)],'#ff8f8a'); m.f([(1.3,1.6,4.6),(-1.3,1.6,4.6),(-1.3,.35,5.5),(1.3,.35,5.5)],'#ff8f8a'); c=celda(7,5); m.quad((-1.5,-1.2,2.6),(1.5,-1.2,2.6),(1.5,-1.2,3.3),(-1.5,-1.2,3.3),'#ffffff',LISO,c,ao=0); P['salvavidas']=m
    m=M(); m.cyl((0,0,0),.05,2.2,6,'#fff4ee'); c=M(); c.cyl((0,0,1.8),1.6,.55,10,'#5fc9b8',r2=.05); [c.F.__setitem__(i,(p,hx('#fff4ee') if i%2 else k,d,uv,0,ao)) for i,(p,k,d,uv,sm,ao) in enumerate(c.F)]; m.add(c); m.box(.3,-.9,.25,1.0,.9,.33,'#ff8f8a'); m.box(.3,.6,.33,1.0,.95,.75,'#ff8f8a'); P['sombrilla']=m
    return P
def persona(var):
    """Gente tipo juguete. Las piernas y brazos los mueve el sombreador según la posición."""
    m=M(); piel=['#f3c3a0','#a86f4f','#e0a982','#7d5140'][var]; pelo=['#5a3428','#2a2030','#c98a4a','#33262e'][var]; pan=['#4a4f86','#3a3448','#d9a06a','#6b5a9a'][var]
    for s in(-1,1): m.cyl((s*.1,0,.06),.075,.72,7,pan,r2=.095,cap=False); m.esfera((s*.1,.05,.05),.1,7,4,'#fff4ee',esc=(.85,1.4,.6)); m.cyl((s*.285,0,.78),.05,.5,6,'#ffffff',PINTURA,r2=.07,cap=False); m.esfera((s*.285,0,.75),.065,6,4,piel)
    m.esfera((0,0,1.05),.25,10,7,'#ffffff',PINTURA,esc=(.92,.68,1.35)); m.cyl((0,0,1.36),.065,.1,7,piel); m.esfera((0,0,1.62),.2,11,8,piel,esc=(.95,.92,1.08)); m.esfera((0,-.03,1.69),.208,11,6,pelo,z0=-.15,esc=(1,1,1))
    [m.esfera((s*.075,.175,1.63),.024,5,4,'#2a2030') for s in(-1,1)]
    if var==0: m.esfera((0,-.13,1.5),.19,9,6,pelo,esc=(1,.6,1.3)); m.cyl((0,0,1.76),.34,.03,12,'#ffe9b0'); m.cyl((0,0,1.79),.19,.13,10,'#ffe9b0',r2=.16)
    if var==1: m.box(-.05,.16,.95,.05,.185,1.33,'#ff5f7a')
    if var==2: m.box(-.2,-.36,.85,.2,-.14,1.35,'#5fc9b8'); m.cyl((0,0,1.78),.21,.06,10,'#ff7f7a'); m.box(-.14,.1,1.77,.14,.34,1.8,'#ff7f7a')
    if var==3: m.esfera((0,-.05,1.8),.17,8,5,pelo); m.box(.25,-.1,.5,.34,.22,.78,'#c98a5a')
    return m
