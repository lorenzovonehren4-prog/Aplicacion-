# Lo que se suelta en un choque: parachoques, panel arrugado, tapacubos y espejo. Centradas en su propio medio para que giren bien.
import math,random
from base import *
NEGRO='#2a2436'
def parachoques():
    m=M(); n=7; P=lambda i,y,z:(-.78+1.56*i/n,y-.11*(abs(i/n-.5)*2)**2.2*1.6+.03*math.sin(i*2.1),z+.02*math.sin(i*1.7+1))
    for i in range(n):
        for a,b,c,k in(((.05,-.09),(.07,.05),'#ffffff',PINTURA),((.07,.05),(-.02,.09),'#ffffff',PINTURA),((-.03,-.09),(.05,-.09),NEGRO,LISO),((-.02,.09),(-.03,-.09),NEGRO,LISO)):
            m.quad(P(i+1,*a),P(i,*a),P(i,*b),P(i+1,*b),c,k,None,40)
    for i in(0,n): m.f([P(i,.05,-.09),P(i,.07,.05),P(i,-.02,.09),P(i,-.03,-.09)][::1 if i==0 else -1],NEGRO)
    m.box(-.2,.05,-.03,.2,.085,.04,'#f4f0ff',METAL); return m
def panel():
    """Lata doblada: una cara pintada y otra con la chapa a la vista."""
    m=M(); r=random.Random(4); nx,ny=4,3; V=[[Vector((-.38+.76*i/nx,(r.random()-.5)*.13+.1*math.cos(i*1.3),-.24+.48*j/ny)) for i in range(nx+1)] for j in range(ny+1)]
    for j in range(ny):
        for i in range(nx):
            q=[V[j][i],V[j][i+1],V[j+1][i+1],V[j+1][i]]; d=Vector((0,.012,0))
            for t in((0,1,2),(0,2,3)):
                m.f([q[k] for k in t],'#ffffff',PINTURA); m.f([q[k]+d for k in reversed(t)],'#8d8798',METAL)
    return m
def tapacubos():
    m=M(); m.cyl((0,-.02,0),.2,.035,14,'#dcd8ea',METAL,r2=.17,axis='y'); m.cyl((0,.012,0),.06,.03,8,'#8d8798',METAL,axis='y')
    for i in range(5): a=i/5*math.tau; m.box(math.cos(a)*.115-.022,.012,math.sin(a)*.115-.022,math.cos(a)*.115+.022,.022,math.sin(a)*.115+.022,NEGRO)
    return m
def espejo():
    m=M(); m.esfera((0,0,0),.1,9,6,'#ffffff',PINTURA,esc=(1.25,.7,.85)); m.quad((.1,-.052,-.06),(-.1,-.052,-.06),(-.1,-.052,.06),(.1,-.052,.06),'#cfe4f4',VIDRIO,None,0,0); m.viga((-.1,0,-.03),(-.2,.02,-.09),.04,NEGRO); return m
PIEZAS=(parachoques,panel,tapacubos,espejo)
