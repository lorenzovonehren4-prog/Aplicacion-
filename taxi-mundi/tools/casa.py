# La casa de cada jugador (parking abierto con 5 puestos) y los accesorios para decorar el carro.
from hitos import *
def casa(q):
    """Frente hacia -Y. Planta baja abierta: los carros entran de frente. 26 x 15 m."""
    m=M(); W=13; C='#fff1ec'; 
    m.box(-W,-7.5,0,W,7.5,.12,'#d9cfe2',top='#cfc4dc')
    m.box(-W,7,.12,W,7.5,4,'#f6dfe2'); [m.box(x0,-7,.12,x1,7,4,'#f6dfe2') for x0,x1 in((-W,-W+.4),(W-.4,W))]
    for i in range(6): x=-W+.2+i*(2*W-.4)/5; m.cyl((x,-7.1,.12),.24,3.9,10,'#ffffff')
    for i in range(5): x=-W+2.76+i*5.12; m.quad((x-2.1,-6.2,.135),(x-2.0,-6.2,.135),(x-2.0,4.6,.135),(x-2.1,4.6,.135),'#ffffff'); m.quad((x+2.0,-6.2,.135),(x+2.1,-6.2,.135),(x+2.1,4.6,.135),(x+2.0,4.6,.135),'#ffffff'); m.box(x-1.9,6.9,2.2,x+1.9,7,3.3,'#ffe2b0',NEON)
    m.box(-W-.6,-8.2,4,W+.6,7.8,4.5,'#ffffff',top='#e9dcea'); m.box(-W-.7,-8.35,4.14,W+.7,-8.2,4.34,'#ffffff',PINTURA)
    # segundo piso: caja con ventanales y terraza
    m.box(-W+5,-5,4.5,W,7.2,8.2,'#ffffff',PINTURA,skip='-z'); m.box(-W+4.4,-6,8.2,W+.6,7.6,8.6,'#ffffff',top='#e9dcea')
    for i in range(4): x=-W+7.3+i*4.7; m.quad((x-1.9,-5.03,4.9),(x+1.9,-5.03,4.9),(x+1.9,-5.03,7.7),(x-1.9,-5.03,7.7),'#ffffff',VENTANA,celda(0 if i%2 else 1,0)); m.box(x-2,-5.12,4.75,x+2,-4.98,4.9,C)
    for s in(-1,): m.quad((-W+4.97,5,4.9),(-W+4.97,0,4.9),(-W+4.97,0,7.5),(-W+4.97,5,7.5),'#ffffff',VENTANA,celda(0,0))
    m.quad((-W-.4,-8,4.5),(W+.4,-8,4.5),(W+.4,-8,5.4),(-W-.4,-8,5.4),'#ffffff',LISO,celda(7,5),ao=0) if q else None
    m.box(-W+1,-3,4.5,-W+4,3,4.75,'#8fdff0',VIDRIO); m.box(-W+.8,-3.2,4.5,-W+4.2,3.2,4.7,'#fff6ee',skip='+z')
    m.quad((-4,-8.37,4.5),(4,-8.37,4.5),(4,-8.37,5.9),(-4,-8.37,5.9),'#ffffff',NEON,celda(6,6.5,2,.5),ao=0) if 0 else None
    if q: [m.esfera((x,-7.7,4.75),.42,7,5,c,HOJA) for x,c in((-W+.4,'#5f9a68'),(-W+1.3,'#ff8fb0'),(W-.4,'#5f9a68'),(W-1.3,'#ffb0c8'))]; m.viga((W-1.5,5,8.6),(W-1.5,5,11.5),.08,'#4a3f5c'); m.box(2,1,8.6,5,3.5,9.3,'#d9c9e6')
    return m
def aleron(k):
    m=M()
    if k==0: m.box(-.72,-.12,.05,.72,.12,.1,'#ffffff',PINTURA); [m.box(s*.5-.03,-.06,-.06,s*.5+.03,.06,.05,'#2f2a3a') for s in(-1,1)]
    if k==1:
        m.box(-.85,-.2,.3,.85,.14,.35,'#ffffff',PINTURA); m.box(-.85,-.24,.35,.85,-.2,.41,'#2f2a3a'); [m.box(s*.86-.02,-.26,.2,s*.86+.02,.18,.46,'#2f2a3a') for s in(-1,1)]; [m.viga((s*.45,.08,-.08),(s*.45,-.04,.3),.07,'#2f2a3a',LISO,4) for s in(-1,1)]
    if k==2:
        for z,d in((.28,0),(.5,-.1)): m.box(-.8,d-.16,z,.8,d+.12,z+.045,'#ffffff',PINTURA)
        [m.f([(s*.81,.16,-.08),(s*.81,-.3,.0),(s*.81,-.34,.62),(s*.81,.04,.6)][::-s],'#ffffff',PINTURA) for s in(-1,1)]; [m.f([(s*.805,.16,-.08),(s*.805,-.3,.0),(s*.805,-.34,.62),(s*.805,.04,.6)][::s],'#2f2a3a') for s in(-1,1)]
    return m
def techo(k):
    m=M()
    if k in(0,1): [m.viga((-.55,y,.02),(.55,y,.02),.05,'#3a3148',LISO,4) for y in(-.45,.45)]
    if k==0:                                                       # tabla de surf
        n=12; P=[(math.sin(math.pi*min(1,max(0,t)))**.6*.27,(t-.5)*2.3) for t in[i/n for i in range(n+1)]]; top=[(w,y,.13+abs(y)**3*.05) for w,y in P]+[(-w,y,.13+abs(y)**3*.05) for w,y in P[::-1][1:-1]]; m.f(top,'#fff4ee'); m.f([(x,y,z-.06) for x,y,z in top[::-1]],'#ff8fa3'); [m.quad(top[i],top[(i+1)%len(top)],(top[(i+1)%len(top)][0],top[(i+1)%len(top)][1],top[(i+1)%len(top)][2]-.06),(top[i][0],top[i][1],top[i][2]-.06),'#ffd23f') for i in range(len(top))]; m.box(-.03,-1.05,.135,.03,1.05,.15,'#5fc9b8')
    if k==1:                                                       # maletas de viaje
        m.box(-.5,-.55,.06,.42,.1,.36,'#c9744a'); m.box(-.5,-.35,.06,.44,-.28,.37,'#8a4a34'); m.box(-.4,.15,.06,.5,.6,.3,'#5fa8c9'); m.box(-.3,-.4,.36,.3,.05,.58,'#ffd23f'); m.box(-.06,-.18,.58,.06,-.14,.63,'#8a4a34')
    if k==2:                                                       # corona
        n=10; m.cyl((0,0,.0),.26,.12,n,'#ffd23f',METAL,cap=False); [m.quad(*[(math.cos(a+d)*.25,math.sin(a+d)*.25,z) for d,z in((.6283,0),(0,0),(0,.12),(.6283,.12))],'#d9a82a',METAL) for a in[i*.6283 for i in range(n)]]; [m.f([(math.cos(a)*.26,math.sin(a)*.26,.12),(math.cos(a+.628)*.26,math.sin(a+.628)*.26,.12),(math.cos(a+.314)*.29,math.sin(a+.314)*.29,.32)],'#ffd23f',METAL) or m.esfera((math.cos(a+.314)*.29,math.sin(a+.314)*.29,.34),.035,6,4,'#ff5a7a',NEON) for a in[i*.6283 for i in range(n)]]; [m.f([(math.cos(a)*.25,math.sin(a)*.25,.12),(math.cos(a+.314)*.28,math.sin(a+.314)*.28,.32),(math.cos(a+.628)*.25,math.sin(a+.628)*.25,.12)],'#d9a82a',METAL) for a in[i*.6283 for i in range(n)]]
    if k==3:                                                       # torre Eiffel de recuerdo
        for s in(-1,1):
            for t in(-1,1): m.viga((s*.2,t*.2,0),(s*.07,t*.07,.34),.05,'#d99a5a',METAL,4); m.viga((s*.07,t*.07,.34),(0,0,.85),.035,'#d99a5a',METAL,4)
        m.box(-.13,-.13,.18,.13,.13,.21,'#d99a5a',METAL); m.box(-.08,-.08,.35,.08,.08,.38,'#d99a5a',METAL); m.esfera((0,0,.86),.035,6,4,'#fff0b8',NEON)
    return m
