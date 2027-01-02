# Campo: granja, molino de viento, cercas, fardos y surcos de lavanda y de vid.
from base import *
def granja(q):
    """Granero rojo con techo quebrado y silo; la puerta mira a la calle (-y)."""
    m=M(); w,d,h=6.,18.,5.; ro='#c8433c'; bl='#fff3e6'; te='#6b6480'; P=[(-w,h),(-w*.62,h+3.4),(0,h+5),(w*.62,h+3.4),(w,h)]
    m.box(-w,0,0,w,d,h,ro,skip='+z -z')
    for y,s in((0,1),(d,-1)): m.f([(x,y,z) for x,z in(P if s<0 else P[::-1])],ro)
    for (a,b),(c,e) in zip(P,P[1:]):
        k=.5; m.quad((c,-k,e+.18),(c,d+k,e+.18),(a,d+k,b+.18),(a,-k,b+.18),te); m.quad((a,-k,b),(a,d+k,b),(c,d+k,e),(c,-k,e),'#4d4760')
        for y in(-k,d+k): m.quad(*([(a,y,b-.04),(c,y,e-.04),(c,y,e+.2),(a,y,b+.2)][::1 if y<0 else -1]),bl) if 0 else m.viga((a,y,b+.05),(c,y,e+.05),.24,bl)
    m.box(-2.,-.08,0,2.,.02,3.9,bl,skip='+y'); m.box(-1.8,-.14,.1,1.8,-.02,3.7,'#a8322f',skip='+y')
    if q:
        for s in(-1,1): m.viga((s*.08,-.16,.2),(s*1.7,-.16,3.6),.16,bl); m.viga((s*1.7,-.16,.2),(s*.08,-.16,3.6),.16,bl)
        m.box(-.06,-.18,.1,.06,-.1,3.7,bl); m.box(-.8,-.08,5.4,.8,.02,7.,bl,skip='+y'); m.box(-.62,-.12,5.58,.62,-.02,6.82,'#3a2b45',skip='+y')
        for s in(-1,1):
            for i in range(4): y=2.6+i*4.2; x=s*(w+.05); m.box(min(x,x-s*.1),y,1.7,max(x,x-s*.1),y+1.5,3.2,bl); m.box(min(x+s*.04,x),y+.16,1.86,max(x+s*.04,x),y+1.34,3.04,'#ffd89a',VENTANA)
        for s in(-1,1): m.box(s*w-.12,-.06,0,s*w+.12,.12,h,bl)
        m.box(-.5,d*.5-.5,h+4.8,.5,d*.5+.5,h+6.2,bl); m.cyl((0,d*.5,h+6.2),.85,.9,4,te,r2=0)
    n=14 if q else 7; m.cyl((w+3.2,5,0),2.2,9.5,n,'#dfe0ea',METAL,cap=False); m.esfera((w+3.2,5,9.5),2.2,n,4 if q else 2,'#b9bccb',METAL,0,1)
    if q: [m.cyl((w+3.2,5,z),2.24,.16,n,'#b9bccb',METAL,cap=False) for z in(2.4,4.8,7.2)]
    return m
def molino(q):
    """Torre de molino de viento moderno; las aspas van aparte para que giren."""
    m=M(); n=14 if q else 7; m.cyl((0,0,0),1.5,46,n,'#f7f4fb',LISO,r2=.85,cap=False); m.cyl((0,0,0),2.3,.5,n,'#cfc9d8'); m.box(-1.05,-2.2,45.4,1.05,3.2,47.5,'#f7f4fb'); m.cyl((0,-2.2,46.4),.95,1.1,n,'#ff8fa8',r2=.35,axis='y') if 0 else m.esfera((0,-2.6,46.4),1.,n,4,'#ff8fa8')
    if q: m.box(-.5,-1.52,.5,.5,-1.3,2.7,'#8a84a0'); m.box(-.15,2.4,47.5,.15,2.7,48.3,'#ff4a4a',NEON)
    return m
def aspas():
    m=M()
    for k in range(3):
        o=M(); N=[(0,.45,.35),(2.6,1.35,.28),(9,.95,.18),(15.5,.5,.1),(19,.12,.05)]
        for (z0,a0,g0),(z1,a1,g1) in zip(N,N[1:]):
            A=[(-a0*.35,0,z0),(a0*.1,-g0,z0),(a0*.65,0,z0),(a0*.1,g0*.5,z0)]; B=[(-a1*.35,0,z1),(a1*.1,-g1,z1),(a1*.65,0,z1),(a1*.1,g1*.5,z1)]; c='#ff8fa8' if z0>15 else '#fbf8ff'
            for i in range(4): j=(i+1)%4; o.quad(A[i],A[j],B[j],B[i],c,LISO,None,40)
        m.add(o,Matrix.Rotation(k*math.tau/3,4,'Y'))
    return m
def props_campo():
    P={}; r=random.Random(8); c='#8d6a4f'
    m=M(); [m.box(x-.08,-.08,-.5,x+.08,.08,1.25,c) for x in(-3,0,3)]; [m.box(-3.05,-.12,z,3.05,-.05,z+.16,'#a47d5e') for z in(.45,.92)]; P['cerca']=m
    m=M(); m.cyl((-.65,0,.72),.74,1.3,14,'#e9c46a',axis='x'); [m.cyl((x-.03,0,.72),.755,.06,14,'#b98f3f',axis='x',cap=False) for x in(-.3,.3)]; [m.cyl((s*.652-(.01 if s<0 else 0),0,.72),.45,.012,10,'#d3a94c',axis='x') for s in(-1,1)]; P['fardo']=m
    for nom,al,an,L in(('lavanda',.62,.5,('#5f7f58','#8d6bd0','#b58cf0')),('vid',1.5,.42,('#4f7a3d','#6fa04a','#8fc05c'))):       # surcos de 10 m, bajitos en caras
        m=M(); n=16; Q=[]
        for i in range(n+1):
            x=-5+10*i/n; k=.8+.35*r.random(); g=an*(.85+.3*r.random()); z0=.0 if nom=='lavanda' else .45; Q.append([(x,-g*.7,z0),(x,-g,z0+(al*k-z0)*.55),(x,-g*.35,al*k),(x,g*.35,al*k*(.92+.1*r.random())),(x,g,z0+(al*k-z0)*.55),(x,g*.7,z0)])
        for A,B in zip(Q,Q[1:]):
            for j in range(5): m.quad(A[j],B[j],B[j+1],A[j+1],L[[0,1,2,1,0][j]] if r.random()<.8 else L[1],LISO,None,35)
        m.f(Q[0][::-1],L[0]); m.f(Q[-1],L[0])
        if nom=='vid': [m.box(x-.06,-.06,-.3,x+.06,.06,1.35,'#7a5a46') for x in(-4.9,-1.6,1.6,4.9)]
        P[nom]=m
    return P
