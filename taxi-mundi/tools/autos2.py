# Más autos: mototaxi, camioneta, clásico de los 50, rally, deportivo italiano, limusina, superdeportivo y camión de reparto.
from autos import *
PLACA=lambda m,bv,z,e='y-',w=.42: pegar(m,bv,0,z,w,.1,e,'#ffffff',LISO,2,1,.015,cel=celda(1,7.75,1,.25))
def faro(m,bv,x,z,r,q,aro='#fff4ee'):
    """faro redondo cromado, apoyado en la trompa"""
    o=M(); n=14 if q else 8; o.cyl((0,-.03,0),r*1.2,.08,n,aro,METAL,axis='y'); o.cyl((0,.05,0),r,.012,n,'#fff8de',NEON,axis='y'); h=bv.ray_cast(Vector((x,9,z)),Vector((0,-1,0))); m.add(o,T(x,h[0].y-.035,z)) if h[0] else None
def cromo(m,bv,z,w,h,e,q,off=.05,curva=0): pegar(m,bv,0,z,w,h,e,'#fff4f2',METAL,12 if q else 4,1,off,curva)
def lado(m,bv,y,z,w,h,col,code=LISO,nx=8,ny=1,off=.012,inc=0):
    for s in('x+','x-'): pegar(m,bv,y,z,w,h,s,col,code,nx,ny,off,0,inc)
def prisma(m,P,x0,x1,col,code=PINTURA):
    """perfil (y,z) antihorario visto desde +x, extruido de x0 a x1"""
    n=len(P); m.f([(x1,y,z) for y,z in P],col,code); m.f([(x0,y,z) for y,z in reversed(P)],col,code)
    for i in range(n): (a,b),(c,d)=P[i],P[(i+1)%n]; m.quad((x0,a,b),(x0,c,d),(x1,c,d),(x1,a,b),col,code)
def escape(m,x,y,z,r,q): o=M(); o.cyl((0,0,0),r,-.14,10 if q else 6,'#e9dfe8',METAL,axis='y',cap=False); o.cyl((0,-.04,0),r*.86,-.02,10 if q else 6,NEGRO,axis='y'); m.add(o,T(x,y,z))

# ---------- mototaxi: tres ruedas, toldo y banca atrás ----------
def det_moto(m,bv,q):
    for s in(-1,1):                                                            # armazón del toldo
        m.tubo([(s*.3,.9,.84),(s*.46,.72,1.56),(s*.5,.55,1.68)],.022,NEGRO,n=5); m.tubo([(s*.56,-1.2,.96),(s*.56,-1.22,1.66)],.022,NEGRO,n=5); m.tubo([(s*.58,-.22,.8),(s*.57,-.22,1.68)],.02,NEGRO,n=5)
        m.tubo([(s*.58,-.22,1.02),(s*.58,-.95,1.06)],.016,'#fff4ee',METAL,n=4)
    X=[-.66,-.6,-.34,0,.34,.6,.66]; Z=[1.62,1.71,1.775,1.79,1.775,1.71,1.62]; Y=[-1.36,-1.24,-.3,.6,.82]; B=[-.1,0,.012,-.01,-.07]    # toldo
    for i in range(4):
        for j in range(6):
            p=lambda a,b:(X[b],Y[a],Z[b]+B[a]); q4=[p(i,j),p(i,j+1),p(i+1,j+1),p(i+1,j)]; m.f(q4,'#ffffff' if j in(0,5) or j%2 else '#fff0dc',PINTURA if j in(0,5) or j%2 else LISO,None,60); m.f([(a,b,c-.02) for a,b,c in reversed(q4)],'#e6c9b0',LISO)
    for s in(-1,1):
        for i in range(4): m.quad((s*.665,Y[i],1.5+B[i]),(s*.665,Y[i+1],1.5+B[i+1]),(s*.66,Y[i+1],1.63+B[i+1]),(s*.66,Y[i],1.63+B[i]),'#fff0dc') if s>0 else m.quad((s*.665,Y[i+1],1.5+B[i+1]),(s*.665,Y[i],1.5+B[i]),(s*.66,Y[i],1.63+B[i]),(s*.66,Y[i+1],1.63+B[i+1]),'#fff0dc')
    m.quad((-.57,-1.24,.98),(.57,-1.24,.98),(.57,-1.25,1.66),(-.57,-1.25,1.66),'#ffffff',PINTURA); m.quad((.57,-1.23,.98),(-.57,-1.23,.98),(-.57,-1.24,1.66),(.57,-1.24,1.66),'#e6c9b0'); m.quad((-.36,-1.255,1.2),(.36,-1.255,1.2),(.36,-1.26,1.5),(-.36,-1.26,1.5),'#4a4264',VIDRIO)
    for a,b in(((-.3,.9,.86),(-.46,.7,1.58)),): m.quad((.3,.91,.86),(-.3,.91,.86),(-.44,.71,1.58),(.44,.71,1.58),'#b9a8dc',VIDRIO,ao=0); m.quad((-.3,.905,.86),(.3,.905,.86),(.44,.705,1.58),(-.44,.705,1.58),'#b9a8dc',VIDRIO,ao=0)
    faro(m,bv,0,.7,.11,q)
    for s in(-1,1):
        pegar(m,bv,s*.44,.66,.12,.16,'y-','#ff4a5c',STOP,2,2,.014); pegar(m,bv,s*.3,.56,.09,.06,'y+','#ffb04a',NEON,2,1,.014); m.viga((s*.1,1.0,.66),(s*.1,1.17,.26),.045,'#e9dfe8',METAL); m.viga((s*.3,.62,1.12),(s*.56,.66,1.2),.018,NEGRO); m.esfera((s*.58,.66,1.22),.07,7,5,'#fff4ee',METAL,esc=(.9,.35,1.1))
    for i in range(6 if q else 3):                                             # guardabarros delantero
        n=6 if q else 3; a0=-.35+i/n*2.5; a1=-.35+(i+1)/n*2.5; P=lambda a,x,r:(x,1.17+math.cos(a)*r,.25+math.sin(a)*r)
        m.quad(P(a0,-.12,.32),P(a0,.12,.32),P(a1,.12,.32),P(a1,-.12,.32),'#ffffff',PINTURA); m.quad(P(a0,.12,.3),P(a0,-.12,.3),P(a1,-.12,.3),P(a1,.12,.3),NEGRO)
    PLACA(m,bv,.62,w=.36); cromo(m,bv,.42,1.0,.05,'y-',q,.04); m.box(-.5,-1.52,.9,.5,-1.34,.93,'#fff4ee',METAL)
    if q:
        o=M(); asiento(o,0,0,0,'#ff7f7a',1.0); m.add(o,T(0,-.74,.5)); o=M(); o.esfera((0,0,.06),.24,10,6,'#2e2838',esc=(1,1.05,.5)); m.add(o,T(0,.14,.62)); m.box(-.16,-.02,.34,.16,.3,.6,'#ffffff',PINTURA)
        m.tubo([(-.3,.5,1.0),(-.1,.62,.96),(.1,.62,.96),(.3,.5,1.0)],.018,NEGRO,n=5); m.viga((0,.62,.96),(0,.72,.7),.05,NEGRO)
        for i in range(9): x=-.48+i*.12; m.cyl((x,.8,1.5),.014,-.09-.02*(i%2),5,['#ff6b6b','#ffd23f','#5fd0c5'][i%3])                # flecos
MOTO=dict(L=2.95,W=1.3,R=.25,zr=.25,yf=1.17,yr=-.82,tri=1,hueco=(.5,-.98,.6,.36,1.4),interior='#3a3048',det=det_moto,
 est=[(-.93,.4,.48,.84,.9,.5),(-.89,.28,.42,.94,1.0,.6),(-.62,.24,.4,.94,1.0,.63),(-.2,.23,.38,.84,.9,.63),(.05,.23,.36,.6,.66,.61),(.3,.24,.36,.58,.64,.52),(.5,.28,.4,.76,.84,.38),(.6,.34,.46,.82,.88,.31),(.66,.44,.54,.78,.84,.22)])

# ---------- camioneta ----------
def det_camioneta(m,bv,q):
    nx=12 if q else 4
    if not q: m.box(-.8,-2.3,1.1,.8,-.74,1.145,NEGRO)
    for s in(-1,1): pegar(m,bv,s*.77,.84,.13,.27,'y-','#ff4a5c',STOP,2,3,.014); m.viga((s*.74,-.78,1.1),(s*.66,-.82,1.86),.07,NEGRO,n=6); m.viga((s*.74,-1.35,1.12),(s*.67,-.84,1.72),.055,NEGRO,n=6)
    m.viga((-.67,-.82,1.86),(.67,-.82,1.86),.07,NEGRO,n=6)
    for x in(-.42,-.14,.14,.42): o=M(); o.cyl((0,-.04,0),.1,.08,10 if q else 6,NEGRO,axis='y'); o.cyl((0,.04,0),.082,.01,10 if q else 6,'#fff3c4',NEON,axis='y'); m.add(o,T(x,-.78,1.96))
    PLACA(m,bv,.74); pegar(m,bv,0,.97,.34,.07,'y-',NEGRO,LISO,3,1,.014); cromo(m,bv,.52,1.74,.15,'y-',q,.07); pegar(m,bv,0,.5,1.76,.24,'y+',NEGRO,LISO,nx,2,.05); pegar(m,bv,0,.82,1.0,.3,'y+',NEGRO,LISO,nx,3,.01)
    for z in(.74,.82,.9): pegar(m,bv,0,z,.94,.022,'y+','#f5ecf0',METAL,nx,1,.022)
    faros(m,bv,.72,.84,.3,.2); puertas(m,bv,(-.5,1.02),.5,1.06); manijas(m,bv,(-.28,),.98); espejos(m,.86,1.24,.92); lado(m,bv,.2,.52,2.1,.1,NEGRO,LISO,6,1,.05)
    for s in(-1,1): m.box(s*.5-.03,2.44,.34,s*.5+.03,2.56,.44,'#ff6b5e')
    if q:
        m.box(-.62,-2.1,.63,-.02,-1.5,1.02,'#c98a4a'); m.box(-.6,-2.08,1.02,-.04,-1.52,1.03,'#a86f36'); m.box(.08,-2.0,.63,.66,-1.45,.95,'#d9a05a')
        for x,y,z in((.2,-1.1,.78),(.52,-1.14,.76),(.36,-1.0,.98),(-.35,-1.1,.78)): m.esfera((x,y,z),.22,8,5,'#e8cfa0',esc=(1,.8,.72))
        for i in range(5): m.esfera((-.5+i%3*.17,-1.95+(i//3)*.2,1.06),.08,6,4,['#ff6b4a','#ffd23f','#6fcf6a'][i%3])
CAMIONETA=dict(L=5.05,W=1.98,R=.43,zr=.43,yf=1.6,yr=-1.5,faldon=NEGRO,hueco=(.8,-2.3,-.76,.62,1.7),interior='#3a3344',det=det_camioneta,
 est=[(-1,.52,.6,1.04,1.1,.88),(-.975,.42,.56,1.08,1.13,.96),(-.7,.36,.54,1.08,1.14,.98),(-.3,.34,.52,1.07,1.13,.98),(.1,.34,.52,1.06,1.12,.98),(.45,.34,.52,1.07,1.15,.98),(.7,.35,.53,1.06,1.16,.98),(.9,.38,.54,1.02,1.1,.96),(.98,.46,.56,.94,.98,.88),(1,.52,.58,.88,.91,.8)],
 cab=[(-.7,1.08,1.14,.83,.8),(-.62,1.08,1.66,.87,.75),(-.42,1.08,1.77,.89,.75),(.24,1.08,1.8,.9,.75),(.5,1.08,1.75,.89,.74),(1.26,1.08,1.13,.83,.79)],techo=[0,1,1,1,0],pil=(1,))

# ---------- clásico de los 50 ----------
def det_diva(m,bv,q):
    nx=14 if q else 4
    for s in(-1,1):
        prisma(m,[(-2.66,.84),(-.7,.9),(-1.5,1.02),(-2.5,1.2),(-2.72,1.2)],s*.9-.045,s*.9+.045,'#ffffff')      # aletas
        o=M(); o.cyl((0,0,0),.07,-.1,10 if q else 6,'#ff4a5c',STOP,r2=.025,axis='y'); o.cyl((0,.03,0),.088,-.05,10 if q else 6,'#fff4f2',METAL,axis='y'); m.add(o,T(s*.9,-2.68,1.05)); m.add(o,T(s*.9,-2.66,.9))
        for x in(.56,.8): faro(m,bv,s*x,.74,.098,q)
        m.esfera((s*.5,2.68,.5),.11,8,5,'#fff4f2',METAL,esc=(1,1.1,1)); m.esfera((s*.5,-2.7,.5),.1,8,5,'#fff4f2',METAL)
    for a,z,w in((.5,.7,1.9),(-1.6,.72,1.5)): lado(m,bv,a,z,w,.028,'#fff4f2',METAL,10 if q else 4,1,.02)
    lado(m,bv,.0,.33,2.2,.05,'#fff4f2',METAL,8 if q else 3,1,.02)
    for e in('y+','y-'): cromo(m,bv,.47,1.84,.14,e,q,.06)
    pegar(m,bv,0,.66,1.0,.2,'y+',NEGRO,LISO,nx,2,.01)
    for z in(.59,.66,.73): pegar(m,bv,0,z,1.02,.024,'y+','#fff4f2',METAL,nx,1,.024)
    PLACA(m,bv,.66); pegar(m,bv,0,.82,1.4,.03,'y-','#fff4f2',METAL,nx,1,.02); puertas(m,bv,(-.62,.72),.4,.86); manijas(m,bv,(-.42,),.78); espejos(m,.86,1.0,.84); o=M(); o.esfera((0,0,0),.05,7,4,'#fff4f2',METAL,esc=(.5,2.6,1)); m.add(o,T(0,2.2,.95))
    for s in(-1,1): escape(m,s*.62,-2.6,.33,.05,q)
DIVA=dict(L=5.3,W=1.94,R=.36,zr=.36,yf=1.62,yr=-1.52,dos=(1.2,'#fff3e6'),det=det_diva,
 est=[(-1,.44,.52,.84,.9,.78),(-.965,.32,.48,.88,.93,.92),(-.75,.24,.44,.89,.93,.96),(-.4,.22,.42,.88,.93,.96),(0,.22,.42,.87,.92,.95),(.32,.22,.42,.88,.94,.96),(.64,.23,.43,.89,.96,.97),(.88,.27,.45,.86,.92,.96),(.97,.36,.5,.8,.86,.9),(1,.42,.52,.74,.79,.82)],
 cab=[(-1.62,.9,.94,.74,.7),(-1.2,.9,1.3,.82,.66),(-.9,.9,1.4,.85,.67),(-.1,.9,1.43,.86,.68),(.1,.9,1.43,.86,.68),(.36,.9,1.39,.85,.68),(1.0,.9,.95,.8,.77)],techo=[0,1,1,1,1,0],pil=(1,))

# ---------- rally ----------
def det_chispa(m,bv,q):
    nx=12 if q else 4; rojo='#ff5a4a'
    for s in(-1,1):
        pegar(m,bv,s*.58,.79,.3,.12,'y-','#ff4a5c',STOP,5,1,.014); faro(m,bv,s*.62,.68,.105,q,NEGRO); faro(m,bv,s*.4,.7,.08,q,NEGRO); o=M(); o.cyl((0,-.05,0),.12,.1,12 if q else 7,NEGRO,axis='y'); o.cyl((0,.05,0),.1,.012,12 if q else 7,'#fff3c4',NEON,axis='y'); m.add(o,T(s*.3,1.93,.5)); m.add(o,T(s*.56,1.89,.5))
        for y in(-1.56,.86): m.box(s*.72-.13,y-.01,.1,s*.72+.13,y+.01,.38,rojo)
        m.viga((s*.56,-1.5,1.4),(s*.6,-1.78,1.53),.05,NEGRO); m.box(s*.66-.02,-1.98,1.44,s*.66+.02,-1.66,1.64,'#ffffff',PINTURA)
    m.box(-.66,-1.96,1.55,.66,-1.68,1.585,'#ffffff',PINTURA); m.box(-.28,.62,.93,.28,.98,1.02,'#ffffff',PINTURA); m.quad((.24,.985,.945),(-.24,.985,.945),(-.24,.985,1.005),(.24,.985,1.005),NEGRO); m.box(-.14,-.02,1.45,.14,.18,1.53,NEGRO)
    pegar(m,bv,0,.46,1.5,.2,'y+',NEGRO,LISO,nx,2,.012); pegar(m,bv,0,.71,.5,.1,'y+',NEGRO,LISO,nx,2,.01); pegar(m,bv,0,.36,1.36,.2,'y-',NEGRO,LISO,nx,2,.012); PLACA(m,bv,.62); escape(m,.5,-1.95,.34,.075,q)
    lado(m,bv,.05,.44,2.2,.14,rojo,LISO,8 if q else 3,1,.01); lado(m,bv,.05,.56,2.2,.045,'#ffd23f',LISO,8 if q else 3,1,.012); lado(m,bv,.18,.74,.34,.26,'#fff8f0',LISO,4,3,.012); puertas(m,bv,(-.42,.72),.34,.88); manijas(m,bv,(-.24,),.82); espejos(m,.62,1.02,.83)
CHISPA=dict(L=3.95,W=1.82,R=.34,zr=.34,yf=1.26,yr=-1.22,det=det_chispa,
 est=[(-1,.4,.48,.86,.92,.76),(-.95,.28,.42,.93,.99,.87),(-.7,.2,.38,.95,1.0,.915),(-.3,.18,.36,.9,.97,.88),(.1,.18,.36,.89,.95,.88),(.42,.18,.36,.89,.95,.9),(.66,.19,.37,.88,.94,.915),(.9,.22,.38,.8,.85,.88),(.98,.3,.42,.7,.74,.78),(1,.36,.44,.64,.67,.68)],
 cab=[(-1.86,.96,1.02,.74,.7),(-1.68,.96,1.34,.8,.62),(-1.4,.94,1.43,.83,.64),(-.4,.92,1.47,.85,.66),(-.24,.92,1.47,.85,.66),(.16,.92,1.43,.84,.64),(.98,.9,.95,.77,.71)],techo=[0,1,1,1,1,0],pil=(1,3))

# ---------- deportivo italiano de los 60 ----------
def det_vittoria(m,bv,q):
    nx=12 if q else 4
    for s in(-1,1):
        faro(m,bv,s*.6,.7,.115,q); o=M(); o.cyl((0,0,0),.055,-.03,10 if q else 6,'#ff4a5c',STOP,axis='y'); [m.add(o,T(s*x,bv.ray_cast(Vector((s*x,-9,.68)),Vector((0,1,0)))[0].y+.005,.68)) for x in(.44,.58)]
        for x in(.34,.44): escape(m,s*x,-2.02,.34,.04,q)
        for e in('x+','x-'):
            for i in range(3): pegar(m,bv,.72+i*.085,.62,.035,.17,e,NEGRO,LISO,1,2,.008)
    pegar(m,bv,0,.56,.78,.17,'y+',NEGRO,LISO,nx,3,.01,.02); pegar(m,bv,0,.64,.8,.022,'y+','#fff4f2',METAL,nx,1,.02); pegar(m,bv,0,.48,.72,.022,'y+','#fff4f2',METAL,nx,1,.02)
    for s in(-1,1): m.tubo([(s*.36,2.1,.42),(s*.62,1.98,.44),(s*.76,1.78,.47)],.025,'#fff4f2',METAL,n=6)
    cromo(m,bv,.47,1.36,.05,'y-',q,.05); PLACA(m,bv,.58,w=.36); o=M(); o.esfera((0,0,0),.34,10,5,'#ffffff',PINTURA,z0=0,esc=(.7,1.7,.18)); m.add(o,T(0,1.2,.865)); puertas(m,bv,(-.5,.56),.36,.78); manijas(m,bv,(-.34,),.68); espejos(m,.62,.9,.72); lado(m,bv,.0,.33,2.0,.03,'#fff4f2',METAL,6,1,.016)
VITTORIA=dict(L=4.25,W=1.72,R=.335,zr=.335,yf=1.3,yr=-1.14,det=det_vittoria,
 est=[(-1,.42,.5,.72,.77,.56),(-.95,.3,.45,.8,.86,.74),(-.74,.2,.4,.9,.95,.86),(-.48,.18,.38,.87,.92,.85),(-.12,.18,.37,.78,.85,.81),(.22,.18,.37,.8,.86,.82),(.55,.19,.38,.87,.9,.86),(.78,.22,.4,.82,.84,.83),(.94,.32,.44,.66,.7,.68),(1,.42,.5,.56,.58,.46)],
 cab=[(-1.78,.86,.9,.5,.44),(-1.15,.86,1.08,.66,.5),(-.6,.84,1.2,.72,.54),(-.16,.82,1.22,.74,.55),(-.02,.82,1.21,.74,.55),(.22,.82,1.16,.73,.54),(.86,.82,.87,.65,.58)],techo=[0,1,1,1,1,0],pil=(1,))

# ---------- limusina ----------
def det_limo(m,bv,q):
    nx=12 if q else 4
    for s in(-1,1):
        pegar(m,bv,s*.66,.8,.42,.15,'y-','#ff4a5c',STOP,5 if q else 2,2,.014,0,.03*s); m.viga((s*.76,3.0,.84),(s*.76,3.0,1.14),.014,'#fff4f2',METAL); m.quad((s*.76,3.0,1.0),(s*.76,2.78,1.0),(s*.76,2.78,1.13),(s*.76,3.0,1.13),'#ff6b6b'); m.quad((s*.765,2.78,1.0),(s*.765,3.0,1.0),(s*.765,3.0,1.13),(s*.765,2.78,1.13),'#ffd23f')
    pegar(m,bv,0,.8,.84,.045,'y-','#fff2f0',METAL,nx,1,.014); PLACA(m,bv,.6); cromo(m,bv,.4,1.6,.08,'y-',q,.04); cromo(m,bv,.38,1.5,.08,'y+',q,.04); faros(m,bv,.73,.62,.28,.12); pegar(m,bv,0,.7,.8,.26,'y+','#fff4f2',METAL,nx,3,.016)
    for i in range(9 if q else 4): k=9 if q else 4; pegar(m,bv,-.34+i*.68/(k-1),.7,.03,.2,'y+',NEGRO,LISO,1,2,.026)
    lado(m,bv,0,.62,4.9,.035,'#fff4f2',METAL,18 if q else 6,1,.016); lado(m,bv,0,.34,3.5,.03,'#fff4f2',METAL,10 if q else 4,1,.016)
    puertas(m,bv,(-2.0,-1.0,.0,1.0,1.94),.4,.86); manijas(m,bv,(-1.72,-.72,1.24),.8); espejos(m,1.78,1.0,.86)
    for s in(-1,1): m.tubo([(s*.3,-2.2,1.18),(s*.3,-2.34,1.5)],.01,NEGRO,n=4)
def _est(y,d): return y+(d if y>.05 else -d if y<-.05 else 0)
LIMO=dict(L=6.7,W=1.88,R=.35,zr=.35,yf=2.42,yr=-2.38,det=det_limo,
 est=[(_est(t*2.35,1.0)/3.35,b,f,be+.01,to,w) for t,b,f,be,to,w in SEDAN['est']],
 cab=[(-2.74,.9,.94,.74,.7),(-2.2,.9,1.38,.84,.64),(-1.8,.9,1.47,.86,.67),(-1.02,.9,1.5,.87,.68),(-.9,.9,1.5,.87,.68),(.1,.9,1.51,.87,.68),(.22,.9,1.51,.87,.68),(1.1,.9,1.5,.87,.68),(1.42,.9,1.46,.86,.66),(2.22,.9,.93,.78,.72)],techo=[0,1,1,1,1,1,1,1,0],pil=(1,3,5))

# ---------- superdeportivo ----------
def det_cometa(m,bv,q):
    nx=18 if q else 4; luz='#8ff4ff'
    pegar(m,bv,0,.72,1.8,.14,'y-',NEGRO,VIDRIO,nx,2,.008,.02); pegar(m,bv,0,.755,1.8,.022,'y-','#ff3d55',STOP,nx,1,.02,.02); pegar(m,bv,0,.42,1.7,.3,'y-',NEGRO,LISO,nx,2,.01)
    for s in(-1,1):
        for x in(.13,.34): escape(m,s*x,-2.16,.56,.07,q)
        for x in(.2,.5,.8): m.box(s*x-.012,-2.3,.16,s*x+.012,-2.0,.44,NEGRO)
        pegar(m,bv,s*.74,.5,.34,.035,'y+','#eafcff',NEON,8 if q else 2,1,.02,0,.09*s); pegar(m,bv,s*.86,.42,.05,.16,'y+','#eafcff',NEON,1,3,.02); pegar(m,bv,s*.6,.3,.5,.14,'y+',NEGRO,LISO,6,2,.01)
        m.viga((s*.52,-1.72,.9),(s*.56,-2.02,1.24),.05,NEGRO); m.box(s*1.02-.015,-2.24,1.1,s*1.02+.015,-1.86,1.34,NEGRO)
        for e in('x+','x-'): pegar(m,bv,-.5,.55,.56,.2,e,NEGRO,LISO,6,2,.01,inc=.05)
    lado(m,bv,.05,.17,2.5,.05,luz,NEON,8 if q else 3,1,.014)
    P=[(-1.9,1.22),(-1.96,1.195),(-2.22,1.215),(-2.24,1.235),(-2.0,1.245)]; prisma(m,P[::-1],-1.02,1.02,'#ffffff'); prisma(m,[(-2.0,.84),(-.5,1.1),(-1.1,1.17),(-2.0,1.12)][::1],-.018,.018,'#ffffff')
    m.box(-.94,1.9,.1,.94,2.34,.13,NEGRO); m.box(-.95,-2.2,.14,.95,-1.8,.17,NEGRO); puertas(m,bv,(-.3,.8),.28,.68); espejos(m,.86,.84,.82); pegar(m,bv,0,1.5,.62,.3,'z+',NEGRO,LISO,6,2,.014); pegar(m,bv,0,-1.55,.9,.5,'z+',NEGRO,VIDRIO,4,3,.008)
COMETA=dict(L=4.6,W=2.06,R=.345,zr=.345,bajo=1,yf=1.42,yr=-1.36,faldon=NEGRO,det=det_cometa,
 est=[(-1,.38,.5,.78,.82,.86),(-.95,.24,.42,.86,.9,.99),(-.68,.14,.32,.92,.94,1.03),(-.4,.12,.28,.82,.9,1.0),(-.1,.12,.25,.66,.8,.93),(.2,.12,.25,.64,.74,.92),(.44,.12,.27,.86,.7,.99),(.7,.12,.28,.87,.65,1.02),(.9,.13,.24,.54,.5,.96),(1,.17,.23,.34,.36,.82)],
 cab=[(-2.05,.86,.9,.4,.34),(-1.2,.84,1.04,.62,.45),(-.55,.78,1.13,.74,.51),(-.2,.75,1.15,.77,.53),(.1,.72,1.11,.77,.53),(1.22,.64,.69,.64,.55)],techo=[1,1,1,0,0],pil=())

# ---------- camión de reparto (sólo tráfico) ----------
def camion(q):
    limpiar(); m=M(); lev=2 if q else 1
    V,F,K=carroceria(1.9,2.1,[(-1,.5,.6,1.5,1.55,1.0),(-.9,.45,.58,1.52,1.58,1.06),(0,.45,.58,1.48,1.54,1.07),(.6,.45,.58,1.36,1.42,1.06),(.92,.48,.6,1.26,1.3,1.02),(1,.56,.66,1.2,1.22,.9)],lev,None,[]); V,F,K=subdividir(V,F,K,lev,[cilin(.03,.48,.57,s*.7,s*1.6,q) for s in(-1,1)]); o=M(); o.malla(V,F,[(hx(NEGRO),LISO) if math.hypot(sum(V[i].y for i in f)/len(f)-.03,sum(V[i].z for i in f)/len(f)-.48)<.555 else (hx('#ffffff'),PINTURA) for f in F],40); bv=o.bvh()
    for s in(-1,1): pegar(o,bv,s*.74,.94,.3,.2,'y+','#fff8de',NEON,3,2,.018); pegar(o,bv,s*.96,.8,.1,.1,'y+','#ffb04a',NEON,2,1,.018)
    pegar(o,bv,0,1.02,.9,.26,'y+',NEGRO,LISO,8,3,.01); cromo(o,bv,.62,2.0,.2,'y+',q,.07); PLACA(o,bv,.62,'y+'); puertas(o,bv,(-.62,.36),.62,1.46); manijas(o,bv,(-.42,),1.3)
    Vc,Fc,Kc=cabina([(-.86,1.46,1.56,.94,.9),(-.8,1.46,2.3,.98,.86),(-.5,1.46,2.42,1.0,.86),(.1,1.46,2.42,1.0,.86),(.3,1.44,2.36,1.0,.86),(.78,1.36,1.46,.95,.9)],lev,[1,1,1,1,0],(0,1)); o.malla(Vc,Fc,[(hx('#ffffff'),PINTURA) if k==2 else (hx('#4a4264'),VIDRIO) for k in Kc],40); m.add(o,T(0,2.72,0))
    for s in(-1,1): m.viga((s*1.0,3.3,1.7),(s*1.24,3.36,1.8),.04,NEGRO); m.box(s*1.27-.08,3.3,1.5,s*1.27+.08,3.38,1.92,NEGRO)
    m.box(-.5,-3.5,.5,.5,1.9,.72,NEGRO); a,b,c,d=-3.62,1.7,.78,3.05; m.box(-1.16,a,c,1.16,b,d,'#fff6ec',top='#efe2da')
    for s in(-1,1):
        for y in(a,b): m.box(s*1.17-.03,y-.04,c,s*1.17+.03,y+.04,d+.02,'#d9cbd0',METAL)
        m.box(s*1.15-.04,a,d-.02,s*1.15+.04,b,d+.03,'#d9cbd0',METAL); m.box(s*.96-.1,a-.04,.86,s*.96+.1,a-.01,1.1,'#ff4a5c',STOP); m.box(s*1.0-.14,-2.96,.3,s*1.0+.14,-2.94,.72,NEGRO)
    m.quad((1.175,-3.1,1.2),(1.175,1.2,1.2),(1.175,1.2,2.75),(1.175,-3.1,2.75),'#ffffff',LISO,celda(2,7,2,1)); m.quad((-1.175,1.2,1.2),(-1.175,-3.1,1.2),(-1.175,-3.1,2.75),(-1.175,1.2,2.75),'#ffffff',LISO,celda(4,7,2,1))
    m.box(-.012,a-.02,c+.06,.012,a-.005,d-.06,NEGRO); m.box(.1,a-.05,1.6,.14,a-.01,2.2,'#d9cbd0',METAL); m.box(-1.1,a-.1,.6,1.1,a+.02,.72,NEGRO); return m
AUTOS.update({'moto':(MOTO,2),'camioneta':(CAMIONETA,2),'diva':(DIVA,3),'chispa':(CHISPA,1),'vittoria':(VITTORIA,0),'limo':(LIMO,0),'cometa':(COMETA,1)})
