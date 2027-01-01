# Muebles de la casona, modelados mirando las fotos. Cada función dibuja en el origen, mirando hacia -y.
from base import *
from scipy.interpolate import PchipInterpolator
MAR = dict(oro='oro', plata='plata', gris='madera:#776d61', miel='madera:#c47a40', nogal='madera:#7a4428', blancoM='laca:#efece6', negroBrillo='laca:#0e0e10', negroM='laca:#19191b', lima='laca:#c9d61c', naranja='laca:#e0701f', turquesa='laca:#30b7c9', morado='laca:#6a2260', rosa='laca:#e2429c')
def espiral(q, m, c, r, eje, s=1, vueltas=1.35, g=.02, n=16):   # voluta plana; eje: 'x' (se ve de lado) o 'y' (de frente)
    p = []
    for i in range(n+1): t = i/n; a = math.pi/2+s*t*vueltas*2*math.pi; k = r*(1-t*.82); u, v = math.cos(a)*k, math.sin(a)*k; p.append((c[0]+u, c[1], c[2]+v) if eje == 'y' else (c[0], c[1]+u, c[2]+v))
    tubo(q, m, p, [g*(1-.35*i/n) for i in range(n+1)], 5); bola(q, m, p[-1], g*1.5, 6, 4)
def concha(q, m, c, r, n=7):   # cresta tallada
    for i in range(n): a = math.pi*(.08+.84*i/(n-1)); k = r*(.62+.38*math.sin(a)); tubo(q, m, [c, (c[0]+math.cos(a)*k*.6, c[1]-.03, c[2]+math.sin(a)*k*.6), (c[0]+math.cos(a)*k, c[1]-.01, c[2]+math.sin(a)*k)], [r*.07, r*.17, r*.09], 5, True)
    bola(q, m, (c[0], c[1]-.03, c[2]), r*.2, 7, 4)
    for s in (-1, 1): espiral(q, m, (c[0]+s*r*1.15, c[1]-.01, c[2]+r*.05), r*.3, 'y', s, 1.1, r*.09, 10)
def cabriola(q, m, x, y, h, sx, sy=-1, r=.032): p = curvo([(x, y, h, r*1.25), (x+sx*.03, y+sy*.035, h*.72, r*1.35), (x+sx*.012, y+sy*.015, h*.38, r*.85), (x-sx*.002, y, h*.14, r*.6), (x+sx*.022, y+sy*.026, .012, r*1.05)], 2); tubo(q, m, [k[:3] for k in p], [k[3] for k in p], 6, True)
def respaldo(q, tela, x0, x1, alto, y=-.2, z0=.42, incl=.08, panza=.05, n=20, m=.25, lado=1, tex='capitone'):
    f = lambda u, v: (lambda x: (x, y+incl*v-panza*math.sin(math.pi*v)*math.sin(math.pi*min(1, max(0, u)))**.3, z0+v*(alto(x)-z0)))(x0+(x1-x0)*u); H = max(alto(x0+(x1-x0)*i/10) for i in range(11))-z0
    rejilla(q, tex+':'+tela, f, n, 6, ((x1-x0)/m, H/m), 1); rejilla(q, 'tela:'+tela, lambda u, v: (x0+(x1-x0)*u, -.01, .2+v*(alto(x0+(x1-x0)*u)-.2)), n, 1, lado=-1)
    rejilla(q, 'tela:'+tela, lambda u, v: (x0+(x1-x0)*u, (y+incl)*(1-v)-.01*v, alto(x0+(x1-x0)*u)), n, 1)
    for x, l in ((x0, -1), (x1, 1)): rejilla(q, 'tela:'+tela, lambda u, v: (x, (y+incl*v)*(1-u)-.01*u, .2+v*(alto(x)-.2)), 1, 4, lado=l)   # costados
def sofa(q, m):
    w = m['w']/2; te, ma = m['tela'], MAR[m['marco']]; vivo = 'tela:'+m.get('vivo', te); h = lambda x: .96+.1*math.exp(-(x/.3)**2)-.07*(abs(x)/w)**4
    respaldo(q, te, -w+.1, w-.1, h); X = np.linspace(-w+.06, w-.06, 25); tubo(q, ma, [(-w+.05, -.12, .62)]+[(x, -.115, h(x)+.012) for x in X]+[(w-.05, -.12, .62)], .03, 7); X2 = X[1:-1]; tubo(q, ma, [(x, -.1, h(x)+.05+.012*math.sin(x*14)) for x in X2], [.016+.014*math.sin(math.pi*i/(len(X2)-1)) for i in range(len(X2))], 6, True); rejilla(q, ma, lambda u, v: (-w+.1+(2*w-.2)*u, -.118-.01*math.sin(math.pi*v), h(-w+.1+(2*w-.2)*u)+.06*v), 24, 2)
    concha(q, ma, (0, -.135, h(0)+.045), .15, 9)
    for s in (-1, 1): concha(q, ma, (s*(w-.12), -.13, h(w-.12)+.01), .075, 5); espiral(q, ma, (s*(w-.06), -.13, h(w-.06)+.0), .05, 'y', s, 1.2, .016, 10); [espiral(q, ma, (s*x, -.13, h(x)+.045), .035, 'y', s, 1.1, .012, 8) for x in np.arange(.34, w-.3, .3)]
    tapizado(q, (w-.13, .325), .03, .27, .475, 'tela:'+te, 'tela:'+te, .03, .03, 16, .012, vivo, None, .0055, forma=lambda x, y: .003*math.sin(x*11+y*7)*math.sin(y*13), f=lambda p: (p[0], p[1]-.44, p[2]))
    for s in (-1, 1):
        cojin(q, 'tela:'+te, (s*(w-.17), -.72, .2), (s*(w-.03), -.06, .6), .04, .4); tubo(q, 'tela:'+te, [(s*(w-.06), -.75, .62), (s*(w-.06), -.4, .625), (s*(w-.06), -.08, .64)], .085, 10, True)
        espiral(q, ma, (s*(w-.06), -.765, .62), .088, 'y', -s, 1.3, .021, 14); tubo(q, ma, curvo([(s*(w+.02), -.765, .6), (s*(w-.05), -.77, .47), (s*(w-.085), -.77, .37), (s*(w-.05), -.77, .27), (s*(w-.08), -.765, .19)], 3), .026, 6); cabriola(q, ma, s*(w-.09), -.73, .22, s); cabriola(q, ma, s*(w-.09), -.08, .22, s, 1, .026)
    rejilla(q, ma, lambda u, v: (-w+.08+(2*w-.16)*u, -.775, .155+.035*math.cos(u*2*math.pi)+v*(.3-.155-.035*math.cos(u*2*math.pi))), 20, 1); rejilla(q, ma, lambda u, v: (-w+.08+(2*w-.16)*u, -.745, .155+.035*math.cos(u*2*math.pi)+v*(.3-.155-.035*math.cos(u*2*math.pi))), 20, 1, lado=-1); concha(q, ma, (0, -.785, .2), .06, 5)
def cuero(q, m):   # sofá de cuero: cojines grandes y lisos con costura; sólo los brazos van con botones
    w = m['w']/2; c = m.get('tela', '#9a5f38'); k, cs = 'cuero:'+c, 'cuero:#5f351c'; cojin(q, k, (-w+.02, -.84, .1), (w-.02, -.04, .3), .04, .4)
    for s in (-1, 1):
        x0 = s*(w-.215); rejilla(q, 'cueroC:'+c, lambda u, v: (x0+s*(-.012+.03*v-.018*math.sin(math.pi*v)), -.83+.72*u, .3+.34*v), 12, 6, (.72/.27, .34/.27), -s); cojin(q, k, (s*(w-.2), -.84, .1), (s*(w-.02), -.05, .6), .035, .4)
        rejilla(q, 'cueroC:'+c, lambda u, v: (s*(w-.105)+math.cos(math.pi*2*v)*.112, -.86+.8*u, .635+math.sin(math.pi*2*v)*.095), 8, 14, (.8/.27, .7/.27), 1); torno_y(q, k, (s*(w-.105), -.86, .635), .11, .093)
        for i in range(17): a_ = 2*math.pi*i/17; bola(q, 'oro:#8a6a3a', (s*(w-.105)+math.cos(a_)*.096, -.864, .635+math.sin(a_)*.08), .0055, 4, 2)
        for i in range(12): [bola(q, 'oro:#8a6a3a', (s*(w-.11)+e*.076, -.845, .14+i*.034), .0055, 4, 2) for e in (-1, 1)]
    cojin(q, k, (-w+.1, -.2, .3), (w-.1, -.02, .8), .05, .5); nc = max(2, round((2*w-.43)/.87)); an = (w-.215)/nc; ar = lambda x, y: .0028*math.sin(x*23+y*9+w)*math.sin(y*17-x*6)
    for i in range(nc):
        cx_ = (2*i+1-nc)*(an+.002); tapizado(q, (an, .325), .035, .3, .47, k, k, .03, .02, 14, .012, cs, cs, .0045, forma=ar, f=lambda p: (cx_+p[0], -.565+p[1], p[2]))
        t = .2; co, se = math.cos(t), math.sin(t); tapizado(q, (an, .215), .045, 0, .15, k, k, .035, .02, 14, .012, cs, cs, .0045, forma=ar, f=lambda p: (cx_+p[0], -.17-p[2]*co+p[1]*se, .685+p[1]*co+p[2]*se))   # de pie, algo echado hacia atrás
    t, g = 1.02, rad(m.get('ladea', 7)); x_ = m.get('cojin', .36)
    lumbar(q, '#c9b894', .43, .145, .07, lambda p: (lambda x, y, z: (x_+x*math.cos(g)-y*math.sin(g)*.3, -.47-.0+y*math.cos(t)-z*math.sin(t), .612+y*math.sin(t)+z*math.cos(t)+x*math.sin(g)*.12))(*p))
    for x in (-w+.12, w-.12):
        for y in (-.76, -.12): torno(q, 'madera:#5c2f1b', (x, y, 0), [(.022, 0), (.035, .05), (.03, .1)], 7)
def torno_y(q, m, c, rx, rz, n=14): V = [(c[0], c[1], c[2])]+[(c[0]+math.cos(2*math.pi*i/n)*rx, c[1], c[2]+math.sin(2*math.pi*i/n)*rz) for i in range(n)]; pieza(q, m, V, [[0, 1+i, 1+(i+1) % n] for i in range(n)], None, False, True)
PERFIL = PchipInterpolator([-2.32, -1.95, -1.66, -1.5, -1.37, -1.29, -1.23, -1.12, -.94, -.66, -.38, -.08, .24, .56, .82, 1.02, 1.2, 1.42, 1.7, 1.95, 2.3], [1.85, 1.82, 1.8, 1.845, 1.79, 1.64, 1.42, 1.2, 1.08, 1.04, 1.1, 1.19, 1.1, .96, .9, .925, .95, .9, .775, .68, .62])
def barrido(q, mat, pts, sec, rep=(1, 1), lado=1, suave=True):   # lleva un perfil (n, y) a lo largo de una línea del plano de frente (x, z); n apunta a la izquierda del avance
    pts = np.array(pts, float); d = np.gradient(pts, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; n = np.stack([-d[:, 1], d[:, 0]], 1); k = len(sec); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
    V = [(p[0]+m[0]*o, y, p[1]+m[1]*o) for p, m in zip(pts, n) for o, y in sec]; U = [(l*rep[0], j/(k-1)*rep[1]) for l in L for j in range(k)]
    pieza(q, mat, V, [[i*k+j, (i+1)*k+j, (i+1)*k+j+1, i*k+j+1][::-lado] for i in range(len(pts)-1) for j in range(k-1)], U, suave, True)
def liston(q, mat, sec):   # pata tallada a lo largo de x: (x, y, z, medio alto, medio fondo)
    V = [(x, y+sy*hy, z+sz*hz) for x, y, z, hz, hy in sec for sy, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; F = [[i*4+j, i*4+(j+1) % 4, i*4+4+(j+1) % 4, i*4+4+j] for i in range(len(sec)-1) for j in range(4)]
    pieza(q, mat, V, F+[[0, 3, 2, 1], [len(V)-4, len(V)-3, len(V)-2, len(V)-1]])
def loto(q, ma, c, ang, r):   # adorno del copete: ojo tallado con pétalos
    e = lambda u, v, y=0: (c[0]+math.cos(ang)*u-math.sin(ang)*v, c[1]+y, c[2]+math.sin(ang)*u+math.cos(ang)*v)
    for u, a, l in ((-.95, 2.5, .62), (-.55, 2.05, .72), (0, 1.57, .8), (.55, 1.09, .72), (.95, .64, .62)):
        d = (math.cos(a), math.sin(a)); tubo(q, ma, [e(r*(u+d[0]*l*t), r*(.12+d[1]*l*t), -.012*math.sin(math.pi*t)) for t in (0, .3, .65, 1)], [r*.2, r*.27, r*.18, r*.02], 6)
    for k, g in ((1, .1), (.62, .055)): tubo(q, ma, [e(r*1.05*k*math.cos(t), r*.3*k*math.sin(t)*abs(math.sin(t))**.3-.0*r, -.03) for t in np.linspace(0, 2*math.pi, 25)], r*g, 5)
def trepador(q, m):   # el sofá morado que sube por la pared: el asiento dobla hacia arriba y las patas de ese lado se apoyan en el muro
    te, ma = m['tela'], 'oro'; h = lambda x: float(PERFIL(x)); paño = 'tela:'+te; La, Ha = .155, .234
    # respaldo con capitoné en relieve, botón por botón
    dx, dz = La/6, Ha/8; nx = round((2.12+1.86)/dx); xs = [-1.86+i*dx for i in range(nx+1)]; nz = int((1.86-.42)/dz)+2; V, U = [], []
    for x in xs:
        for j in range(nz+1): z = min(.42+j*dz, h(x)-.004); b = float(__import__('texturas').bulto(np.array(x/La+z/Ha), np.array(x/La-z/Ha), 1, .8)); bor = min(1, (h(x)-z)/.05); v = (z-.42)/(h(x)-.42); V.append((x, -.2+.09*v-.075*b*bor**.5, z)); U.append((x/La, z/Ha))
    pieza(q, 'capitone:'+te, V, [[i*(nz+1)+j, (i+1)*(nz+1)+j, (i+1)*(nz+1)+j+1, i*(nz+1)+j+1] for i in range(nx) for j in range(nz) if .42+j*dz < max(h(xs[i]), h(xs[i+1]))-.004], U, True, True)
    cols = ['#e9b53c', '#f1ede4', '#d8407f', '#e07a34', te, te, te]
    for i in range(-14, 16):
        for j in range(3, 17):
            x, z = i*La+(j % 2)*La/2, j*Ha/2
            if x < -1.7 or x > 2.05 or z < .5 or z > h(x)-.06: continue
            v = (z-.42)/(h(x)-.42); bola(q, 'boton:'+cols[int(rng.integers(7))], (x, -.2+.09*v-.017, z), .0085, 6, 3)
    X = np.linspace(-1.66, 2.16, 96); cre = [(x, h(x)) for x in X][::-1]
    barrido(q, ma, cre, [(.012, -.1), (.004, -.16), (-.012, -.178), (-.03, -.172), (-.042, -.16), (-.056, -.176), (-.074, -.17), (-.088, -.15), (-.095, -.11), (-.095, -.01)], lado=1); rejilla(q, paño, lambda u, v: (-1.7+3.86*u, -.01, .2+v*(h(-1.7+3.86*u)-.2)), 40, 1, lado=-1)
    for x, r in ((-.93, .115), (-.08, .125), (1.2, .1)): loto(q, ma, (x, -.172, h(x)+.045), math.atan(float(PERFIL.derivative()(x))), r)
    # asiento: un solo rollo que corre por el piso y dobla hacia arriba
    R, cx, cz = .46, -1.56, .815; cam = [(x, .355) for x in np.linspace(2.13, cx, 26)]+[(cx-math.sin(t)*R, cz-math.cos(t)*R) for t in np.linspace(0, math.pi/2, 13)[1:]]+[(cx-R, z) for z in np.linspace(cz, 1.74, 9)[1:]]
    barrido(q, paño, cam, [(-.115, -.12), (-.115, -.79), (-.098, -.845), (-.05, -.872), (.02, -.876), (.075, -.852), (.11, -.8), (.128, -.68), (.132, -.5), (.12, -.3), (.1, -.12)][::-1], lado=1)
    # marco tallado que sigue al asiento por fuera
    P_ = np.array(cam[::-1]); d = np.gradient(P_, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; N_ = np.stack([d[:, 1], -d[:, 0]], 1); S_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))]; g = lambda s, a, b: math.exp(-((s-a)/b)**2)
    if N_[2][0] > 0: N_ = -N_
    ancho = lambda s: .07+.13*g(s, .46, .15)+.05*g(s, .2, .07)+.05*g(s, .72, .06)+.04*g(s, 1.02, .08)+.085*g(s, 1.36, .14)+.028*g(s, 1.72, .1)+(.012*math.cos((s-2)*2*math.pi/.86) if s > 1.8 else 0)
    def en(s, t, y=-.868): i = min(np.searchsorted(S_, s, side='right')-1, len(S_)-2); f = (s-S_[i])/(S_[i+1]-S_[i]); p = P_[i]*(1-f)+P_[i+1]*f; n = N_[i]*(1-f)+N_[i+1]*f; o = .112+t*ancho(s); return (p[0]+n[0]*o, y, p[1]+n[1]*o)
    fin = float(S_[-1]); rejilla(q, ma, lambda u, v: en(u*fin, v), 130, 1, lado=-1); rejilla(q, ma, lambda u, v: en(u*fin, 1, -.868+.075*v), 130, 1, lado=-1); rejilla(q, ma, lambda u, v: en(u*fin, v, -.793), 130, 1, lado=1); rejilla(q, ma, lambda u, v: en(u*fin, 0, -.868+.075*v), 130, 1, lado=1); ss = np.linspace(0, fin, 130); tubo(q, ma, [en(s, 1, -.866) for s in ss], .009, 5); tubo(q, ma, [en(s, .04, -.872) for s in ss], .011, 5)
    ojo = lambda s0, l, k: [en(s0+l*math.cos(t), .5+.27*math.sin(t)*abs(math.sin(t))**.25*k, -.872) for t in np.linspace(0, 2*math.pi, 21)]
    for s0, l in ((.46, .085), (1.36, .1), (2.45, .1), (3.3, .1), (4.15, .1)):
        for k, r in ((1, .0075), (.5, .0055)): tubo(q, ma, ojo(s0, l*(.5+.5*k), k), r, 5)
    for s0, w in ((.2, 1), (.74, -1), (1.02, 1), (1.66, -1), (2.12, 1), (2.86, -1), (3.72, 1)):
        for o, l in ((.24, .13), (.5, .1), (.74, .12)): tubo(q, ma, [en(min(fin, max(0, s0+w*l*(t-.5))), o+.17*math.sin(t*5.2), -.871) for t in np.linspace(0, 1, 9)], [.003, .006, .008, .009, .009, .008, .007, .005, .002], 5)
    # patas contra la pared, brazo con voluta arriba
    for y, k in ((-.82, 1), (-.2, .9)):
        liston(q, ma, [(-2.14, y, .93, .075*k, .045), (-2.24, y, .935, .08*k, .05), (-2.3, y, .93, .062*k, .042), (-2.42, y, .925, .05*k, .036), (-2.56, y, .925, .04*k, .034), (-2.66, y, .93, .062*k, .045), (-2.705, y, .93, .066*k, .048)])
        liston(q, ma, [(-2.1, y, 1.79, .07*k, .042), (-2.36, y, 1.795, .066*k, .04), (-2.39, y, 1.79, .085*k, .042), (-2.44, y, 1.795, .06*k, .038), (-2.62, y, 1.8, .056*k, .036), (-2.66, y, 1.8, .09*k, .045), (-2.705, y, 1.8, .05*k, .045)])
    br = curvo([(-2.14, 1.79), (-2, 1.755), (-1.87, 1.75), (-1.77, 1.785)], 5); barrido(q, paño, [(p[0], p[1]) for p in br], [(-.05, -.12), (-.05, -.86), (.05, -.875), (.06, -.8), (.06, -.12)][::-1], lado=1); tubo(q, paño, [(-1.77, -.872, 1.835), (-1.77, -.5, 1.84), (-1.77, -.12, 1.84)], .102, 16, True)
    barrido(q, ma, [(p[0], p[1]) for p in br], [(-.052, -.862), (-.05, -.885), (.0, -.892), (.03, -.885), (.036, -.862)][::-1], lado=1); espiral(q, ma, (-1.77, -.885, 1.835), .072, 'y', -1, 1.5, .02, 22)
    # lado bajo: brazo corto, voluta y patas
    tubo(q, paño, [(2.13, -.84, .545), (2.13, -.5, .56), (2.13, -.12, .6)], .078, 12, True); cojin(q, paño, (2.05, -.82, .3), (2.2, -.12, .56), .04, .3); espiral(q, ma, (2.13, -.852, .545), .07, 'y', -1, 1.4, .018, 18); tubo(q, ma, curvo([(2.2, -.855, .54), (2.165, -.86, .42), (2.19, -.86, .3), (2.13, -.855, .2)], 4), .024, 6)
    for x in (-1.1, .1, 1.3, 2.05): cabriola(q, ma, x, -.8, .19, 1 if x > 1 else -1, -1, .042); cabriola(q, ma, x, -.12, .19, 1 if x > 1 else -1, 1, .034)
def ala(q, m):   # butaca alta con orejas
    te, ma = m['tela'], MAR[m['marco']]; w = .37; h = lambda x: 1.17+.09*math.exp(-(x/.13)**2)-.05*(abs(x)/.3)**3
    with lugar(0, .38):
        respaldo(q, te, -.335, .335, h, -.2, .42, .1, .05, 12); tubo(q, ma, [(-.33, -.12, .7), (-.34, -.1, 1)]+[(x, -.1, h(x)+.012) for x in np.linspace(-.3, .3, 13)]+[(.34, -.1, 1), (.33, -.12, .7)], .028, 7); concha(q, ma, (0, -.11, h(0)+.02), .085)
        for s in (-1, 1):
            L = 1 if s > 0 else -1; f = lambda u, v, d: (s*(.31+d), -.1-.27*u*(1-.93*max(v, 0)**2.4)-.02, .6+v*.52)
            rejilla(q, 'capitone:'+te, lambda u, v: f(u, v, 0), 4, 6, (1, 2), L); rejilla(q, 'tela:'+te, lambda u, v: f(u, v, .05), 4, 6, lado=-L); rejilla(q, 'tela:'+te, lambda u, v: f(1, v, .05*u), 1, 6, lado=L); rejilla(q, 'tela:'+te, lambda u, v: f(0, v, .05*u), 1, 6, lado=-L); rejilla(q, 'tela:'+te, lambda u, v: f(u, 0, .05*v), 4, 1, lado=-L); tubo(q, ma, [f(1, v, .025) for v in np.linspace(-.05, 1, 9)]+[(s*.33, -.13, 1.13)], .02, 6)
            cojin(q, 'tela:'+te, (s*.26, -.72, .24), (s*.38, -.08, .56), .035, .3); tubo(q, 'tela:'+te, [(s*.34, -.72, .58), (s*.34, -.1, .62)], .062, 9, True); espiral(q, ma, (s*.34, -.73, .58), .066, 'y', -s, 1.2, .017, 12); tubo(q, ma, curvo([(s*.395, -.735, .57), (s*.345, -.74, .46), (s*.32, -.74, .36), (s*.345, -.735, .24)], 3), .021, 6); cabriola(q, ma, s*.32, -.7, .25, s); cabriola(q, ma, s*.3, -.08, .25, s, 1, .026)
        tapizado(q, (.27, .31), .05, .28, .485, 'tela:'+te, 'tela:'+te, .035, .03, 12, .012, 'tela:'+te, None, .005, f=lambda p: (p[0], p[1]-.44, p[2])); rejilla(q, ma, lambda u, v: (-.32+.64*u, -.745, .19+.03*math.cos(u*2*math.pi)+v*(.3-.19-.03*math.cos(u*2*math.pi))), 10, 1)
def tina(q, m):   # butaca baja, redonda por detrás
    te, ma = m['tela'], MAR[m['marco']]; R = .35; an = lambda u: math.pi*(-.12+1.24*u); h = lambda u: .62+.24*math.sin(math.pi*u)**1.4; X = lambda u, r: (math.cos(an(u))*r, .02+math.sin(an(u))*r*.98)
    rejilla(q, 'capitone:'+te, lambda u, v: (*X(u, R-.07+.04*v-.02*math.sin(math.pi*v)), .42+v*(h(u)-.42)), 22, 5, (6, 1.6), -1); rejilla(q, 'tela:'+te, lambda u, v: (*X(u, R+.01), .2+v*(h(u)-.2)), 22, 2); rejilla(q, 'tela:'+te, lambda u, v: (*X(u, R-.03+.04*v), h(u)), 22, 1, lado=-1); [rejilla(q, 'tela:'+te, lambda u, v: (*X(e, R-.07+.08*u), .2+v*(h(e)-.2)), 1, 2, lado=l) for e, l in ((0, 1), (1, -1))]
    tubo(q, ma, [(*X(u, R-.005), h(u)+.015) for u in np.linspace(0, 1, 25)], .03, 7); concha(q, ma, (0, R+.0, h(.5)+.03), .075)
    for s in (-1, 1): x, y = X(0 if s > 0 else 1, R-.01); espiral(q, ma, (x, y-.02, .6), .05, 'y', -s, 1.1, .016, 10); tubo(q, ma, curvo([(x, y-.02, .58), (x-s*.035, y-.04, .42), (x, y-.02, .22)], 4), .024, 6); cabriola(q, ma, s*.29, -.27, .22, s); cabriola(q, ma, s*.2, .26, .22, s, 1, .024)
    tapizado(q, (.285, .3), .12, .24, .475, 'tela:'+te, 'tela:'+te, .04, .035, 12, .012, 'tela:'+te, None, .005, f=lambda p: (p[0], p[1]-.03, p[2])); rejilla(q, ma, lambda u, v: (-.3+.6*u, -.335, .18+.03*math.cos(u*2*math.pi)+v*.09), 10, 1)
def silla(q, m):   # silla de medallón con brazos
    te, ma = m['tela'], MAR[m['marco']]; y = lambda z: .2+(z-.45)*.16; pot = lambda v, e: math.copysign(abs(v)**e, v); ov = lambda a, k=1: (pot(math.sin(a), .72)*.212*k*(1+.17*math.cos(a)), .735+pot(math.cos(a), .82)*.245*k)
    for l, r in ((1, 'capitone:'), (-1, 'tela:')): rejilla(q, r+te, lambda u, v: (lambda p: (p[0], y(p[1])-.0-(.045*(1-v*v) if l > 0 else -.035), p[1]))(ov(2*math.pi*u, v)), 20, 3, (1, 1), l)
    k = LOTE[(q, 'capitone')][-1]; V = np.array(k[0]); LOTE[(q, 'capitone')][-1] = (k[0], k[1], [((i//4)/20*0+.5+math.sin(2*math.pi*(i//4)/20)*(i % 4)/3*.75, .5+math.cos(2*math.pi*(i//4)/20)*(i % 4)/3*.85) for i in range(len(V))], True, k[4])
    p = [ov(a) for a in np.linspace(0, 2*math.pi, 25)]; tubo(q, ma, [(x, y(z)+.01, z) for x, z in p], .027, 7); concha(q, ma, (0, y(.98), .99), .06, 5)
    for s in (-1, 1):
        tubo(q, ma, curvo([(s*.1, y(.5), .5), (s*.2, .22, .4), (s*.21, .23, .2), (s*.22, .28, .01)], 3), .023, 6); cabriola(q, ma, s*.21, -.21, .38, s, -1, .03)
        tubo(q, ma, curvo([(s*.2, y(.72), .72), (s*.27, .08, .69), (s*.285, -.1, .68), (s*.27, -.15, .65)], 3), .02, 6); tubo(q, ma, curvo([(s*.275, -.1, .67), (s*.24, -.05, .56), (s*.25, -.12, .42)], 3), .018, 6); cojin(q, 'tela:'+te, (s*.255, -.06, .69), (s*.305, .06, .725), .015)
    cojin(q, 'tela:'+te, (-.235, -.24, .39), (.235, .21, .5), .045, .2, .03); 'franja' in m and rejilla(q, m['franja'], lambda u, v: (-.085+.17*v, -.243+.44*u, .506+.024*math.sin(math.pi*u)), 6, 2, (1.4, 1), -1); 'franja' in m and plano(q, m['franja'], [(-.085, -.243, .42), (.085, -.243, .42), (.085, -.243, .5), (-.085, -.243, .5)], ((0, 0), (0, .5), (.3, .5), (.3, 0))); cojin(q, ma, (-.245, -.25, .34), (.245, .22, .41), .02, .5)
PATA = [(.022, 0), (.026, .03), (.017, .06), (.03, .12), (.034, .2), (.026, .27), (.018, .29), (.034, .305), (.034, .31)]
def mesa(q, m):
    ma = MAR[m['color']]; h = .43; w, d = m.get('w', .86)/2, m.get('d', .58)/2; cojin(q, ma, (-w, -d, h), (w, d, h+.035), .008, .45)
    caja(q, ma, (-w+.06, -d+.06, h-.09), (w-.06, d-.06, h))
    for x in (-w+.07, w-.07):
        for y in (-d+.07, d-.07):
            if m.get('lisa'): caja(q, ma, (x-.032, y-.032, 0), (x+.032, y+.032, h))
            else: torno(q, ma, (x, y, 0), PATA, 8); caja(q, ma, (x-.034, y-.034, .31), (x+.034, y+.034, h))
def cuadro_(n, me, r):   # malla cuadrada de n x n con las esquinas redondeadas; me = medio lado (x, y)
    g = np.linspace(-1, 1, n+1); g = np.sign(g)*(1-(1-np.abs(g))**1.15); P_ = []
    for u in g:
        for v in g:
            p = np.array([u*me[0], v*me[1]]); c = np.clip(p, [r-me[0], r-me[1]], [me[0]-r, me[1]-r]); d = p-c; L = np.hypot(*d); P_.append(c+d*(np.abs(d).max()/L) if L > 1e-9 else p)
    k = n+1; borde = [i*k for i in range(n)]+[n*k+j for j in range(n)]+[(n-i)*k+n for i in range(n)]+[n-j for j in range(n)]   # vuelta al borde, contra el reloj
    return np.array(P_), [[i*k+j, (i+1)*k+j, (i+1)*k+j+1, i*k+j+1] for i in range(n) for j in range(n)], borde
def tapizado(q, me, r, z0, z1, tapa, lado, corona=.02, canto=.02, n=12, panza=.006, vivo=None, vivo2=None, grueso=.0065, forma=None, f=None, uvt=None, cae=0):
    """Cojín o puff: tapa abombada, costados con algo de panza y ribete en la costura. forma(x, y) suma relieve; f lleva cada punto a su sitio. Devuelve la altura de la tapa."""
    f = f or (lambda p: p); P_, F, B = cuadro_(n, me, r); me = np.array(me, float)
    def alto(x, y): qx, qy = abs(x)-me[0]+r, abs(y)-me[1]+r; e = r-math.hypot(max(qx, 0), max(qy, 0))-min(max(qx, qy), 0); u, v = min(1, abs(x)/me[0]), min(1, abs(y)/me[1]); return z1-canto*(1-math.sqrt(max(0, 1-(1-min(1, max(0, e)/canto))**2)))+corona*((1-u**2.6)*(1-v**2.6))**.8+(forma(x, y) if forma else 0)
    V = [(x, y, alto(x, y)) for x, y in P_]; U = [(.5+x/me[0]*.5, .5+y/me[1]*.5) for x, y in P_]
    if cae: k = len(V); m_ = len(B); V += [(*P_[i], z1-canto-cae) for i in B]; U += [U[i] for i in B]; F = F+[[B[i], k+i, k+(i+1) % m_, B[(i+1) % m_]] for i in range(m_)]   # la tapa baja un poco por el costado
    pieza(q, tapa, [f(p) for p in V], F, uvt(P_) if uvt else U, True, True); zb = z1-canto-cae; R = P_[B]; C_ = R*0; k = len(B); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(np.vstack([R, R[:1]]), axis=0).T))])
    cen = np.clip(R, [r-me[0], r-me[1]], [me[0]-r, me[1]-r]); no = R-cen; no = no/np.maximum(np.hypot(no[:, 0], no[:, 1]), 1e-9)[:, None]; W_, G, H = [], [], 4
    for h in range(H+1):
        t = h/H
        for i in range(k+1): p = R[i % k]+no[i % k]*panza*math.sin(math.pi*t); W_.append((p[0], p[1], zb+(z0-zb)*t)); G.append((t*(zb-z0)/.24, L[i]/.24))
    pieza(q, lado, [f(p) for p in W_], [[h*(k+1)+i, (h+1)*(k+1)+i, (h+1)*(k+1)+i+1, h*(k+1)+i+1] for h in range(H) for i in range(k)], G if lado.startswith('andino') else None, True, True)
    for v, z in ((vivo, zb), (vivo2, z0+.004)):
        if v: tubo(q, v, [f((R[i % k][0]+no[i % k][0]*.002, R[i % k][1]+no[i % k][1]*.002, z+.0015*math.sin(i*1.7))) for i in range(k+1)], grueso, 5)
    return alto
def tela_(c): return c if c.startswith('andino') else 'tela:'+c
def sobre(q, mat, alto, x0, y0, x1, y1, uv, n=6, d=.0022, m=1):   # parche pegado encima de la tapa
    rejilla(q, mat, lambda u, v: (lambda x, y: (x, y, alto(x, y)+d))(x0+(x1-x0)*u, y0+(y1-y0)*v), n, m, uv, 1)
    k = LOTE[(q, mat.partition(':')[0])]; e = k[-1]; k[-1] = (e[0], e[1], [(a_+uv[2] if len(uv) > 2 else a_, b_+(uv[3] if len(uv) > 3 else 0)) for a_, b_ in e[2]], e[3], e[4])
def disco(q, mat, alto, x, y, r, uv, n=12, sube=.003, esc=1):   # botón o medallón de tejido
    V, F, U = [(x, y, alto(x, y)+sube+.001)], [], [uv]
    for k, z in ((.6, .85), (1, 0)): V += [(lambda px, py: (px, py, alto(px, py)+.0012+sube*z))(x+math.cos(2*math.pi*i/n)*r*k, y+math.sin(2*math.pi*i/n)*r*k) for i in range(n)]; U += [(uv[0]+math.cos(2*math.pi*i/n)*r*k/.24*esc, uv[1]+math.sin(2*math.pi*i/n)*r*k/.24*esc) for i in range(n)]
    F = [[0, 1+i, 1+(i+1) % n] for i in range(n)]+[[1+i, 1+n+i, 1+n+(i+1) % n, 1+(i+1) % n] for i in range(n)]; pieza(q, mat, V, F, U, True, True)
def cubo(q, m):   # puff cuadrado de terciopelo, hasta el piso: con nueve botones, o liso con tachuelas abajo
    te = 'tela:'+m['tela']; h = .218
    if m.get('liso'):
        tapizado(q, (h, h), .028, .012, .445, te, te, .016, .022, 10, .004, te, None, .005)
        for s in (0, 90, 180, 270):
            with lugar(0, 0, 0, s): [bola(q, 'oro:#8d8468', (-.2+i*.4/15, -h-.002, .05), .0055, 4, 2) for i in range(16)]   # tachuelas
        return
    from texturas import alto_mechado
    tapizado(q, (h, h), .034, .012, .45, 'mechado:'+m['tela'], te, .016, .032, 18, .007, forma=lambda x, y: -.017*(1-float(alto_mechado(x/h*.5/.27, y/h*.5/.27)))*min(1, max(0, h-max(abs(x), abs(y)))/.04), cae=.012)
def puff(q, m):   # puff con patas, copiado de las fotos: tapa, costado, ribete y adorno
    h, ma, ad, tj = .222, MAR[m['pata']], m['adorno'], m.get('tejido', 'andinoR'); tapa, lado, vivo = tela_(m['tapa']), tela_(m['lado']), m['vivo']; sin = vivo == m['lado'] and ad == 'banda'
    al = tapizado(q, (h, h), .03, .175, .445, tapa, lado, .02, .018, 12, .006, None if sin else 'tela:'+vivo, 'tela:'+m['vivo2'] if 'vivo2' in m else None, uvt=(lambda P_: [(x/.24, y/.3) for x, y in P_]) if tapa.startswith('andino') else None)
    for x in (-1, 1):
        for y in (-1, 1): a, b = sorted((x*(h-.004), x*(h-.07))); c, d = sorted((y*(h-.004), y*(h-.07))); caja(q, ma, (a, c, 0), (b, d, .18))
    caja(q, ma, (-h+.012, -h+.012, .135), (h-.012, h-.012, .178))
    if ad == 'parche':
        for r, c in (((.058, m['c1']), (.027, m['c2'])) if 'c2' in m else ((.031, m['c1']),)): sobre(q, 'tela:'+c, al, -r, -r, r, r, (.2, .2), 3, .0025 if r != .027 else .0045, 3)
    elif ad == 'medallon': disco(q, tj, al, 0, 0, .042, (.4, .3), 18, .004)
    elif ad == 'puntos':
        for i in range(4):
            for j in range(6): disco(q, tj, al, -.115+j*.043+(.0215 if i % 2 else 0)-.005, -.07+i*.047, .0115, ((i*6+j)*.37 % 1, .3+.4*((i*7+j*5) % 11)/11), 8, .004, 2.2)
    elif ad == 'banda':
        c, w = m.get('corre', 0), .098; v0, v1 = (.285, .97) if tj == 'andinoA' else (0, .82); A_ = [(x, al(x, 0)) for x in np.linspace(-h, h, 13)]; pts = [(-h-.0085, .19), (-h-.01, .3), (-h-.0065, .415)]+[(x, z+.0025) for x, z in A_[1:-1]]+[(h+.0065, .415), (h+.01, .3), (h+.0085, .19)]
        l = np.concatenate([[0], np.cumsum([math.dist(a, b) for a, b in zip(pts, pts[1:])])])/.24; n = len(pts); V, U = [], []
        for (x, z), t in zip(pts, l):
            for e in (0, 1): V.append((c-w+2*w*e, x, z)); U.append((t, v0+(v1-v0)*e))
        pieza(q, tj, V, [[2*i, 2*i+1, 2*i+3, 2*i+2] for i in range(n-1)], U, True, True)
def lumbar(q, c, a, b, g, f):   # cojín suelto de lino, con las puntas marcadas
    n = 14; U = np.linspace(-1, 1, n+1)
    for s in (1, -1):
        def p(u, v): u, v = 2*u-1, 2*v-1; k = max(0, (1-u**4)*(1-v**4))**.45; return f((a*u*(1-.05*(1-v*v)), b*v*(1-.1*(1-u*u)), s*g*k*(1+.05*math.sin(u*9+v*4))))
        rejilla(q, 'lino:'+c, p, 18, 10, (2*a/.3, 2*b/.3), s)
    tubo(q, 'lino:'+c, [f((a*u*(1-.05*(1-v*v)), b*v*(1-.1*(1-u*u)), 0)) for u, v in [(x, -1) for x in np.linspace(-1, 1, 13)]+[(1, y) for y in np.linspace(-1, 1, 7)[1:]]+[(x, 1) for x in np.linspace(1, -1, 13)[1:]]+[(-1, y) for y in np.linspace(1, -1, 7)[1:]]], .0045, 4)
def banco(q, m): torno(q, 'acero', (0, 0, 0), [(0, .02), (.19, .018), (.2, 0)], 16); torno(q, 'acero', (0, 0, .015), [(.045, 0), (.025, .05), (.025, .66), (.09, .7)], 9); tubo(q, 'acero', [(math.cos(a)*.15, math.sin(a)*.15, .3) for a in np.linspace(0, 2*math.pi, 17)], .011, 5); [tubo(q, 'acero', [(0, 0, .3), (math.cos(a)*.15, math.sin(a)*.15, .3)], .008, 4) for a in (0, 2.09, 4.19)]; torno(q, 'cuero:#1a1a1c', (0, 0, .71), [(.15, 0), (.185, .015), (.19, .05), (.17, .075), (.08, .085), (0, .087)], 16)
def esquinero(q, m, a=1.85, b=1.65):   # sofá gris en L, sin brazos
    te = m.get('tela', '#3d3d44'); t = 'tela:'+te; c = lambda l, z=.4: 'capitone:'+te
    cojin(q, t, (-a, -.86, .08), (-.86, 0, .42), .06, .3, .02); cojin(q, t, (-.86, -.86, .08), (0, 0, .42), .06, .3, .02); cojin(q, t, (-.86, -b, .08), (0, -.86, .42), .06, .3, .02)
    f = lambda u, v, l: (-l+.14+(l-.3)*u, -.17+.06*v-.055*math.sin(math.pi*v)*math.sin(math.pi*u)**.25, .4+.42*v)
    rejilla(q, c(a), lambda u, v: f(u, v, a), 16, 6, ((a-.3)/.24, 1.75)); rejilla(q, c(b), lambda u, v: (lambda p: (p[1], p[0], p[2]))(f(1-u, v, b)), 14, 6, ((b-.3)/.24, 1.75)); cojin(q, t, (-a, -.15, .3), (0, 0, .84), .045, .3); cojin(q, t, (-.15, -b, .3), (0, -.1, .84), .045, .3)
    for x, y in ((-a+.1, -.76), (-a+.1, -.1), (-.76, -b+.1), (-.1, -b+.1), (-.8, -.8)): caja(q, 'laca:#19191b', (x-.03, y-.03, 0), (x+.03, y+.03, .09))
def redonda(q, m): torno(q, 'madera:#7a4428', (0, 0, .7), [(0, 0), (.33, 0), (.36, .015), (.35, .035), (0, .04)], 20); torno(q, 'laca:#17181a', (0, 0, 0), [(.2, 0), (.19, .02), (.03, .05), (.025, .7)], 10); torno(q, 'laca:#1a1512', (0, 0, .74), [(.035, 0), (.04, .05), (.035, .06), (.03, .02), (0, .02)], 8); bombilla(q, (0, 0, .785), .32, .014)
def cuadrada(q, m):   # mesa de 70 x 70
    k = 'madera:#7a4428'; cojin(q, k, (-.35, -.35, .71), (.35, .35, .745), .008, .4); caja(q, k, (-.3, -.3, .64), (.3, .3, .71)); [caja(q, k, (x-.025, y-.025, 0), (x+.025, y+.025, .66)) for x in (-.29, .29) for y in (-.29, .29)]; torno(q, 'laca:#1a1512', (0, 0, .745), [(.035, 0), (.04, .05), (.035, .06), (.03, .02), (0, .02)], 8); bombilla(q, (0, 0, .79), .32, .014)
def tijera(q, m):
    k = 'madera:#7a4428'
    for x in (-.19, .19): tubo(q, k, [(x, -.2, 0), (x, .19, .47)], .013, 5); tubo(q, k, [(x*.9, .21, 0), (x*.9, -.17, .45)], .013, 5); tubo(q, k, [(x, .15, .42), (x, .24, .86)], .014, 5)
    for i in range(5): caja(q, k, (-.19, -.17+i*.075, .455), (.19, -.115+i*.075, .47))
    for z in (.6, .7, .8): caja(q, k, (-.19, .185+(z-.6)*.2, z), (.19, .2+(z-.6)*.2, z+.055))
def arana(q, x, y, techo, z=2.55):   # araña de cristal
    k = 'cristal:#fff3d6'
    def colgante(p, l=.05): V = [(p[0], p[1], p[2])]+[(p[0]+math.cos(a)*l*.28, p[1]+math.sin(a)*l*.28, p[2]-l*.65) for a in (0, 1.57, 3.14, 4.71)]+[(p[0], p[1], p[2]-l)]; pieza(q, k, V, [[0, 1+(i+1) % 4, 1+i] for i in range(4)]+[[5, 1+i, 1+(i+1) % 4] for i in range(4)])
    def cuentas(a, b, cae, n):
        for i in range(1, n): t = i/n; bola(q, k, (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, a[2]+(b[2]-a[2])*t-cae*4*t*(1-t)), .0085, 4, 2)
    torno(q, k, (x, y, z-.12), [(0, 0), (.03, .02), (.05, .07), (.12, .13), (.13, .19), (.05, .25), (.035, .3), (.075, .37), (.04, .46), (.03, .55), (.06, .62), (.065, .68), (.03, .76), (.025, .88), (.09, .95), (.1, .99), (.02, 1.03), (.012, 1.1)], 12); tubo(q, 'laca:#b9a06a', [(x, y, z+.95), (x, y, techo)], .008, 4); torno(q, 'laca:#e9e2d0', (x, y, techo-.05), [(.02, 0), (.07, .03), (.08, .05)], 12); colgante((x, y, z-.11), .09)
    for n, R, zz, s in ((8, .56, z+.1, 1), (5, .32, z+.52, .8)):
        pu = []
        for i in range(n):
            a = 2*math.pi*(i+(.5 if n == 5 else 0))/n; f = lambda r, h: (x+math.cos(a)*r, y+math.sin(a)*r, zz+h); tubo(q, k, [f(.05, 0), f(R*.35, -.1*s), f(R*.75, -.09*s), f(R*.98, .02), f(R, .08)], [.009, .0065, .0065, .0065, .008], 5)
            [colgante((*f(R*t, 0)[:2], f(R*t, -.1*s)[2]), .06) for t in (.4, .62, .82)]; cuentas(f(.05, .32*s), f(R*.9, .06), .1*s, 13); torno(q, k, f(R, .08), [(.012, 0), (.055, .012), (.06, .02), (.015, .02)], 9); torno(q, 'pintura:#fff4dc', f(R, .1), [(.011, 0), (.011, .075), (0, .075)], 6); bombilla(q, f(R, .205), .3 if n == 8 else .24, .016); pu.append(f(R, .1))
            for d in (0, 1.57, 3.14, 4.71): colgante((f(R, 0)[0]+math.cos(a+d)*.052, f(R, 0)[1]+math.sin(a+d)*.052, zz+.085), .06)
            tubo(q, k, [f(.04, .28*s), f(R*.3, .3*s), f(R*.42, .18*s), f(R*.36, .12*s)], [.01, .011, .009, .006], 5)
        for i in range(n): cuentas(pu[i], pu[(i+1) % n], .13*s, 17); cuentas(pu[i], pu[(i+1) % n], .07*s, 15); cuentas((x, y, zz+.5*s), pu[i], .09, 15)
def banca(q, m):   # banca acolchada contra la pared
    w = m['w']/2; t = 'tela:'+m['tela']; cojin(q, 'madera:#5e3320', (-w, -.55, 0), (w, -.02, .3), .02, .6); k = max(2, round(2*w/.75)); a = w/k
    for i in range(k): c = -w+a*(2*i+1); cojin(q, t, (c-a+.004, -.57, .3), (c+a-.004, -.1, .46), .05, .35, .02); cojin(q, t, (c-a+.004, -.17, .42), (c+a-.004, -.02, 1.02), .05, .35, .01)
def planta(q, x, y, z, e=1):   # maceta blanca con hojas largas, como en la entrada
    torno(q, 'pintura:#dcd8cf', (x, y, z), [(.15, 0), (.19, .12), (.2, .34), (.225, .37), (.225, .43), (.195, .43), (.18, .38), (0, .38)], 16, e)
    for ci, c in enumerate(('#3d6b2c', '#5a8a3c', '#2f5526')):
        V, F = [], []
        for i in range(22):
            a, el, l = rng.uniform(0, 6.28), rng.uniform(.5, 1.45), rng.uniform(.4, .75)*e; d = np.array([math.cos(a), math.sin(a), 0]); s = np.array([-d[1], d[0], 0])*.013*e; p = np.array([x, y, z+.38*e])+d*rng.uniform(0, .08); k = len(V)
            for t in (0, .4, .75, 1): c0 = p+d*math.cos(el)*l*t+np.array([0, 0, 1])*(math.sin(el)*l*t-.35*l*t*t*(1.5-el*.8)); V += [c0-s*(1-t*.85), c0+s*(1-t*.85)]
            F += [[k+j*2, k+j*2+1, k+j*2+3, k+j*2+2] for j in range(3)]
        pieza(q, 'hoja:'+c, V, F, None, True, True)
def marco(q, w, h, z, ma, tinte):   # marco tallado con luz por dentro
    a, b, c, d = -w/2, w/2, z, z+h
    for r, y, g in ((0, -.045, .03), (.05, -.03, .022), (-.035, -.02, .014)): tubo(q, ma, [(a-r, y, (c+d)/2), (a-r, y, c-r), (b+r, y, c-r), (b+r, y, d+r), (a-r, y, d+r), (a-r, y, (c+d)/2)], g, 6)
    n = int((2*w+2*h)/.09)
    for i in range(n):
        t = i/n*2*(w+h); x, y_ = (a+t, c) if t < w else (b, c+t-w) if t < w+h else (b-(t-w-h), d) if t < 2*w+h else (a, d-(t-2*w-h)); bola(q, ma, (x+(-.027 if x == a else .027 if x == b else 0), -.05, y_+(-.027 if y_ == c else .027 if y_ == d else 0)), .021, 5, 3)
    concha(q, ma, (0, -.05, d+.05), .11)
    for x in (a, b):
        for y_ in (c, d): bola(q, ma, (x, -.05, y_), .055, 7, 4, (1, .6, 1))
    plano(q, 'marcoLuz:'+tinte, [(a, -.012, c), (b, -.012, c), (b, -.012, d), (a, -.012, d)])
def mascara(q, i):   # relieve sacado de la foto
    d = np.load(f'{ft}m{i}.npy'); ny, nx = d.shape; e = 800/nx; k = 1.5/1000; V, U, F = [], [], []
    for r in range(ny):
        for c in range(nx): px, py = c*e, r*e; V.append(((px-400)*k, -.02-d[r, c]*.24, 1.95-(py-460)*k)); U.append((px/800, 1-py/1000))
    F = [[r*nx+c, (r+1)*nx+c, (r+1)*nx+c+1, r*nx+c+1] for r in range(ny-1) for c in range(nx-1) if max(d[r, c], d[r+1, c], d[r, c+1], d[r+1, c+1]) > .01]; pieza(q, f'mascara{i}', V, F, U, True, True)
def corchetes(q, tinte, z=1.95, w=.6, h=.75, g=.05):   # las cuatro esquinas de color alrededor de cada máscara
    for sx in (-1, 1):
        for sz in (-1, 1):
            r = .13; pts = [(w*.3, h), (w-r, h)]+[(w-r+math.sin(a)*r, h-r+math.cos(a)*r) for a in np.linspace(.3, 1.27, 4)]+[(w, h-r), (w, h*.42)]; V, F = [], []
            for i, p in enumerate(pts):
                t = np.array(pts[min(i+1, len(pts)-1)])-np.array(pts[max(i-1, 0)]); t = t/np.linalg.norm(t); n = np.array([t[1], -t[0]])*g/2
                for s in (1, -1): V.append((sx*(p[0]+n[0]*s), -.008, z+sz*(p[1]+n[1]*s)))
            for i in range(len(pts)-1): f = [i*2, i*2+2, i*2+3, i*2+1]; a, b, c = (np.array(V[f[j]]) for j in range(3)); F.append(f if np.cross(b-a, c-a)[1] < 0 else f[::-1])
            pieza(q, 'pintura:'+tinte, V, F, None, False, True)
