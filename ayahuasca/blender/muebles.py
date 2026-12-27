# Muebles de la casona, modelados mirando las fotos. Cada función dibuja en el origen, mirando hacia -y.
from base import *
from scipy.interpolate import PchipInterpolator
MAR = dict(oro='oro', plata='plata', gris='madera:#8d867c', miel='madera:#c47a40', nogal='madera:#7a4428', blancoM='laca:#efece6', negroBrillo='laca:#0e0e10', negroM='laca:#19191b', lima='laca:#c9d61c', naranja='laca:#e0701f', turquesa='laca:#30b7c9', morado='laca:#6a2260', rosa='laca:#e2429c')
def espiral(q, m, c, r, eje, s=1, vueltas=1.35, g=.02, n=16):   # voluta plana; eje: 'x' (se ve de lado) o 'y' (de frente)
    p = []
    for i in range(n+1): t = i/n; a = math.pi/2+s*t*vueltas*2*math.pi; k = r*(1-t*.82); u, v = math.cos(a)*k, math.sin(a)*k; p.append((c[0]+u, c[1], c[2]+v) if eje == 'y' else (c[0], c[1]+u, c[2]+v))
    tubo(q, m, p, [g*(1-.35*i/n) for i in range(n+1)], 5); bola(q, m, p[-1], g*1.5, 6, 4)
def concha(q, m, c, r, n=7):   # cresta tallada
    for i in range(n): a = math.pi*(.08+.84*i/(n-1)); k = r*(.62+.38*math.sin(a)); tubo(q, m, [c, (c[0]+math.cos(a)*k*.6, c[1]-.03, c[2]+math.sin(a)*k*.6), (c[0]+math.cos(a)*k, c[1]-.01, c[2]+math.sin(a)*k)], [r*.07, r*.17, r*.09], 5, True)
    bola(q, m, (c[0], c[1]-.03, c[2]), r*.2, 7, 4)
    for s in (-1, 1): espiral(q, m, (c[0]+s*r*1.15, c[1]-.01, c[2]+r*.05), r*.3, 'y', s, 1.1, r*.09, 10)
def cabriola(q, m, x, y, h, sx, sy=-1, r=.032): p = curvo([(x, y, h, r*1.25), (x+sx*.03, y+sy*.035, h*.72, r*1.35), (x+sx*.012, y+sy*.015, h*.38, r*.85), (x-sx*.002, y, h*.14, r*.6), (x+sx*.022, y+sy*.026, .012, r*1.05)], 2); tubo(q, m, [k[:3] for k in p], [k[3] for k in p], 6, True)
def respaldo(q, tela, x0, x1, alto, y=-.2, z0=.42, incl=.08, panza=.05, n=18, m=.34, lado=1, tex='capitone'):
    f = lambda u, v: (lambda x: (x, y+incl*v-panza*math.sin(math.pi*v)*math.sin(math.pi*min(1, max(0, u)))**.3, z0+v*(alto(x)-z0)))(x0+(x1-x0)*u); H = max(alto(x0+(x1-x0)*i/10) for i in range(11))-z0
    rejilla(q, tex+':'+tela, f, n, 6, ((x1-x0)/m, H/m), 1); rejilla(q, 'tela:'+tela, lambda u, v: (x0+(x1-x0)*u, -.01, .2+v*(alto(x0+(x1-x0)*u)-.2)), n, 1, lado=-1)
    rejilla(q, 'tela:'+tela, lambda u, v: (x0+(x1-x0)*u, (y+incl)*(1-v)-.01*v, alto(x0+(x1-x0)*u)), n, 1)
def sofa(q, m):
    w = m['w']/2; te, ma = m['tela'], MAR[m['marco']]; vivo = 'tela:'+m.get('vivo', te); h = lambda x: .96+.1*math.exp(-(x/.3)**2)-.07*(abs(x)/w)**4
    respaldo(q, te, -w+.1, w-.1, h); X = np.linspace(-w+.06, w-.06, 25); tubo(q, ma, [(-w+.05, -.12, .62)]+[(x, -.115, h(x)+.012) for x in X]+[(w-.05, -.12, .62)], .038, 7)
    concha(q, ma, (0, -.13, h(0)+.03), .13)
    for s in (-1, 1): concha(q, ma, (s*(w-.12), -.13, h(w-.12)), .07, 5)
    cojin(q, 'tela:'+te, (-w+.13, -.76, .27), (w-.13, -.12, .47), .06, .35, .025); tubo(q, vivo, [(-w+.15, -.755, .44), (w-.15, -.755, .44)], .009, 4)
    for s in (-1, 1):
        cojin(q, 'tela:'+te, (s*(w-.17), -.72, .2), (s*(w-.03), -.06, .6), .04, .4); tubo(q, 'tela:'+te, [(s*(w-.06), -.75, .62), (s*(w-.06), -.4, .625), (s*(w-.06), -.08, .64)], .085, 10, True)
        espiral(q, ma, (s*(w-.06), -.765, .62), .088, 'y', -s, 1.3, .021, 14); tubo(q, ma, curvo([(s*(w+.02), -.765, .6), (s*(w-.05), -.77, .47), (s*(w-.085), -.77, .37), (s*(w-.05), -.77, .27), (s*(w-.08), -.765, .19)], 3), .026, 6); cabriola(q, ma, s*(w-.09), -.73, .22, s); cabriola(q, ma, s*(w-.09), -.08, .22, s, 1, .026)
    rejilla(q, ma, lambda u, v: (-w+.08+(2*w-.16)*u, -.775, .155+.035*math.cos(u*2*math.pi)+v*(.3-.155-.035*math.cos(u*2*math.pi))), 20, 1); concha(q, ma, (0, -.785, .2), .06, 5)
def cuero(q, m):
    w = m['w']/2; c = '#a9663a'; k = 'cuero:'+c; cojin(q, k, (-w+.02, -.84, .1), (w-.02, -.04, .32), .04, .4)
    for s in (-1, 1): cojin(q, k, (s*(w-.2), -.84, .1), (s*(w-.02), -.05, .6), .04, .4); rejilla(q, 'cueroC:'+c, lambda u, v: (s*(w-.11)+math.cos(math.pi*2*v)*.115, -.86+.8*u, .62+math.sin(math.pi*2*v)*.1), 5, 14, (.8/.3, .72/.3), 1); torno_y(q, k, (s*(w-.11), -.86, .62), .113, .1); tubo(q, 'cuero:#8a451e', [(s*(w-.11)+math.cos(a)*.098, -.868, .62+math.sin(a)*.085) for a in np.linspace(0, 2*math.pi, 15)], .009, 4)
    tubo(q, k, [(-w+.1, -.11, .74), (w-.1, -.11, .74)], .1, 10, True); cojin(q, k, (-w+.1, -.2, .3), (w-.1, -.02, .74), .04, .5)
    for s in (-1, 1): a, b = sorted((s*.008, s*(w-.21))); cojin(q, k, (a, -.88, .31), (b, -.24, .47), .055, .3, .02); cojin(q, k, (a+.01, -.33, .46), (b-.01, -.15, .84), .07, .25)
    with lugar(-w+.42, -.42, .55, 14): cojin(q, 'tela:#b7a585', (-.2, -.07, -.09), (.2, .05, .2), .06, .12)
    for x in (-w+.12, w-.12):
        for y in (-.76, -.12): torno(q, 'madera:#5c2f1b', (x, y, 0), [(.022, 0), (.035, .05), (.03, .1)], 7)
def torno_y(q, m, c, rx, rz, n=14): V = [(c[0], c[1], c[2])]+[(c[0]+math.cos(2*math.pi*i/n)*rx, c[1], c[2]+math.sin(2*math.pi*i/n)*rz) for i in range(n)]; pieza(q, m, V, [[0, 1+i, 1+(i+1) % n] for i in range(n)], None, False, True)
PERFIL = PchipInterpolator([-2.3, -1.85, -1.55, -1.3, -1.02, -.6, -.1, .45, .85, 1.25, 1.75, 2.2], [1.86, 1.84, 1.7, 1.28, 1.02, 1.1, 1.21, .98, .87, .93, .74, .62])
def trepador(q, m):   # el sofá morado que sube por la pared
    te = m['tela']; h = lambda x: float(PERFIL(x)); x0, x1 = -2.12, 2.18
    respaldo(q, te, x0, x1, h, -.22, .4, .09, .05, 60); X = np.linspace(x0-.04, x1, 64); ma = 'oro'; tubo(q, ma, [(x, -.125, h(x)+.02) for x in X], .042, 7); tubo(q, ma, [(x, -.17, h(x)-.035) for x in X], .016, 5)
    cojin(q, 'tela:'+te, (-2.02, -.84, .25), (2.14, -.14, .46), .07, .3, .03)
    rejilla(q, 'tela:'+te, lambda u, v: (lambda a, z: (-2.0-.2*math.sin(z*math.pi/2)-.03*math.cos(a), -.8+.66*u, .4+1.42*z))(u*math.pi, v), 5, 14, lado=-1); rejilla(q, 'tela:'+te, lambda u, v: (-2.02-.2*math.sin(v*math.pi/2)-.16*u, -.8, .3+1.52*v), 1, 14, lado=-1); rejilla(q, 'tela:'+te, lambda u, v: (-2.2-.2*math.sin(v*math.pi/2), -.8+.78*u, .2+1.62*v), 2, 10, lado=-1)
    tubo(q, 'tela:'+te, [(-2.27, -.8, 1.84), (-2.27, -.1, 1.86)], .13, 12, True); espiral(q, ma, (-2.27, -.82, 1.84), .15, 'y', 1, 1.5, .03, 20)
    tubo(q, ma, curvo([(-2.41, -.82, 1.8), (-2.34, -.83, 1.5), (-2.19, -.83, 1.15), (-2.21, -.83, .82), (-2.12, -.83, .52), (-2.16, -.83, .3), (-2.02, -.83, .16)], 4), .042, 7)
    for x, r in ((-1.62, .1), (-.12, .13), (1.22, .11)): concha(q, ma, (x, -.14, h(x)+.05), r)
    rejilla(q, ma, lambda u, v: (-2.05+4.2*u, -.85, .13+.03*math.cos(u*6*math.pi)+v*(.29-.13-.03*math.cos(u*6*math.pi))), 36, 1)
    for x in (-1.95, -.6, .8, 2.05):
        cabriola(q, ma, x, -.8, .2, 1 if x > 0 else -1, -1, .042); cabriola(q, ma, x, -.1, .2, 1 if x > 0 else -1, 1, .034)
    tubo(q, 'tela:'+te, [(2.12, -.82, .55), (2.12, -.12, .6)], .075, 10, True); espiral(q, ma, (2.12, -.835, .55), .085, 'y', -1, 1.3, .02, 14)
def ala(q, m):   # butaca alta con orejas
    te, ma = m['tela'], MAR[m['marco']]; w = .37; h = lambda x: 1.17+.09*math.exp(-(x/.13)**2)-.05*(abs(x)/.3)**3
    with lugar(0, .38):
        respaldo(q, te, -.29, .29, h, -.2, .42, .1, .05, 12); tubo(q, ma, [(-.33, -.12, .7), (-.34, -.1, 1)]+[(x, -.1, h(x)+.012) for x in np.linspace(-.3, .3, 13)]+[(.34, -.1, 1), (.33, -.12, .7)], .028, 7); concha(q, ma, (0, -.11, h(0)+.02), .085)
        for s in (-1, 1):
            L = 1 if s > 0 else -1; f = lambda u, v, d: (s*(.31+d), -.1-.27*u*(1-.93*max(v, 0)**2.4)-.02, .6+v*.52)
            rejilla(q, 'capitone:'+te, lambda u, v: f(u, v, 0), 4, 6, (.8, 1.5), L); rejilla(q, 'tela:'+te, lambda u, v: f(u, v, .05), 4, 6, lado=-L); rejilla(q, 'tela:'+te, lambda u, v: f(1, v, .05*u), 1, 6, lado=-L); tubo(q, ma, [f(1, v, .025) for v in np.linspace(-.05, 1, 9)]+[(s*.33, -.13, 1.13)], .02, 6)
            cojin(q, 'tela:'+te, (s*.26, -.72, .24), (s*.38, -.08, .56), .035, .3); tubo(q, 'tela:'+te, [(s*.34, -.72, .58), (s*.34, -.1, .62)], .062, 9, True); espiral(q, ma, (s*.34, -.73, .58), .066, 'y', -s, 1.2, .017, 12); tubo(q, ma, curvo([(s*.395, -.735, .57), (s*.345, -.74, .46), (s*.32, -.74, .36), (s*.345, -.735, .24)], 3), .021, 6); cabriola(q, ma, s*.32, -.7, .25, s); cabriola(q, ma, s*.3, -.08, .25, s, 1, .026)
        cojin(q, 'tela:'+te, (-.27, -.75, .28), (.27, -.13, .48), .06, .25, .03); rejilla(q, ma, lambda u, v: (-.32+.64*u, -.745, .19+.03*math.cos(u*2*math.pi)+v*(.3-.19-.03*math.cos(u*2*math.pi))), 10, 1)
def tina(q, m):   # butaca baja, redonda por detrás
    te, ma = m['tela'], MAR[m['marco']]; R = .35; an = lambda u: math.pi*(-.12+1.24*u); h = lambda u: .62+.24*math.sin(math.pi*u)**1.4; X = lambda u, r: (math.cos(an(u))*r, .02+math.sin(an(u))*r*.98)
    rejilla(q, 'capitone:'+te, lambda u, v: (*X(u, R-.07+.04*v-.02*math.sin(math.pi*v)), .42+v*(h(u)-.42)), 22, 5, (6.4, 1.3), -1); rejilla(q, 'tela:'+te, lambda u, v: (*X(u, R+.01), .2+v*(h(u)-.2)), 22, 2); rejilla(q, 'tela:'+te, lambda u, v: (*X(u, R-.03+.04*v), h(u)), 22, 1, lado=-1)
    tubo(q, ma, [(*X(u, R-.005), h(u)+.015) for u in np.linspace(0, 1, 25)], .03, 7); concha(q, ma, (0, R+.0, h(.5)+.03), .075)
    for s in (-1, 1): x, y = X(0 if s > 0 else 1, R-.01); espiral(q, ma, (x, y-.02, .6), .05, 'y', -s, 1.1, .016, 10); tubo(q, ma, curvo([(x, y-.02, .58), (x-s*.035, y-.04, .42), (x, y-.02, .22)], 4), .024, 6); cabriola(q, ma, s*.29, -.27, .22, s); cabriola(q, ma, s*.2, .26, .22, s, 1, .024)
    cojin(q, 'tela:'+te, (-.29, -.33, .24), (.29, .28, .47), .09, .25, .03); rejilla(q, ma, lambda u, v: (-.3+.6*u, -.335, .18+.03*math.cos(u*2*math.pi)+v*.09), 10, 1)
def silla(q, m):   # silla de medallón con brazos
    te, ma = m['tela'], MAR[m['marco']]; y = lambda z: .2+(z-.45)*.16; ov = lambda a, k=1: (math.sin(a)*.215*k*(1+.12*math.cos(a)), .73+math.cos(a)*.245*k)
    for l, r in ((1, 'capitone:'), (-1, 'tela:')): rejilla(q, r+te, lambda u, v: (lambda p: (p[0], y(p[1])-.0-(.045*(1-v*v) if l > 0 else -.035), p[1]))(ov(2*math.pi*u, v)), 20, 3, (1, 1), l)
    k = LOTE[(q, 'capitone')][-1]; V = np.array(k[0]); LOTE[(q, 'capitone')][-1] = (k[0], k[1], [((i//4)/20*0+.5+math.sin(2*math.pi*(i//4)/20)*(i % 4)/3*.75, .5+math.cos(2*math.pi*(i//4)/20)*(i % 4)/3*.85) for i in range(len(V))], True, k[4])
    p = [ov(a) for a in np.linspace(0, 2*math.pi, 25)]; tubo(q, ma, [(x, y(z)+.01, z) for x, z in p], .027, 7); concha(q, ma, (0, y(.98), .99), .06, 5)
    for s in (-1, 1):
        tubo(q, ma, curvo([(s*.1, y(.5), .5), (s*.2, .22, .4), (s*.21, .23, .2), (s*.22, .28, .01)], 3), .023, 6); cabriola(q, ma, s*.21, -.21, .38, s, -1, .03)
        tubo(q, ma, curvo([(s*.2, y(.72), .72), (s*.27, .08, .69), (s*.285, -.1, .68), (s*.27, -.15, .65)], 3), .02, 6); tubo(q, ma, curvo([(s*.275, -.1, .67), (s*.24, -.05, .56), (s*.25, -.12, .42)], 3), .018, 6); cojin(q, 'tela:'+te, (s*.255, -.06, .69), (s*.305, .06, .725), .015)
    cojin(q, 'tela:'+te, (-.235, -.24, .39), (.235, .21, .5), .045, .2, .03); cojin(q, ma, (-.245, -.25, .34), (.245, .22, .41), .02, .5)
PATA = [(.022, 0), (.026, .03), (.017, .06), (.03, .12), (.034, .2), (.026, .27), (.018, .29), (.034, .305), (.034, .31)]
def mesa(q, m):
    ma = MAR[m['color']]; h = .43; cojin(q, ma, (-.43, -.29, h), (.43, .29, h+.035), .008, .45)
    caja(q, ma, (-.37, -.23, h-.09), (.37, .23, h))
    for x in (-.36, .36):
        for y in (-.22, .22):
            if m.get('lisa'): caja(q, ma, (x-.032, y-.032, 0), (x+.032, y+.032, h))
            else: torno(q, ma, (x, y, 0), PATA, 8); caja(q, ma, (x-.034, y-.034, .31), (x+.034, y+.034, h))
def cubo(q, m): cojin(q, 'tela:'+m['tela'], (-.215, -.215, .012), (.215, .215, .44), .035, .4, .012, 'botones:'+m['tela'])
def puff(q, m):
    te = 'tela:'+m['tela']; ad = m['adorno']; ma = MAR[m['pata']]
    cojin(q, te, (-.215, -.215, .16), (.215, .215, .44), .04, .3, .012, 'botones:'+m['tela'] if ad == 'cuadro' and m['tela'] == '#7a3f9e' else None)
    for x in (-.17, .17):
        for y in (-.17, .17): caja(q, ma, (x-.035, y-.035, 0), (x+.035, y+.035, .17))
    caja(q, ma, (-.2, -.2, .13), (.2, .2, .175)); cj = lambda z: [(math.cos(a)*.0, 0, z) for a in ()]
    if ad.startswith('andino'):
        for z, d in ((.4565, .2),): plano(q, ad, [(-.2, -.12, z-.005), (.2, -.12, z-.005), (.2, .12, z-.005), (-.2, .12, z-.005)], ((0, 0), (1.2, 0), (1.2, 1), (0, 1)))
        for s in (-1, 1): plano(q, ad, [(-.217*s, -.12*s, .2)[::1], (.217*-s, .12*s, .2), (.217*-s, .12*s, .42), (-.217*s, -.12*s, .42)] if s < 0 else [(-.217, .12, .2), (-.217, -.12, .2), (-.217, -.12, .42), (-.217, .12, .42)], ((0, 0), (1, 0), (1, .8), (0, .8)))
    elif ad == 'boton': bola(q, te, (0, 0, .452), .03, 8, 4, (1, 1, .35)); tubo(q, 'tela:'+m['tela'], [(math.cos(a)*.075, math.sin(a)*.075, .449) for a in np.linspace(0, 2*math.pi, 17)], .006, 4)
    elif ad == 'cuadro':
        for r, z, c in ((.065, .4545, '#141416'), (.03, .4555, '#e8862e' if m['tela'] != '#d9622a' else '#d42f7a')): plano(q, 'tela:'+c, [(-r, -r, z), (r, -r, z), (r, r, z), (-r, r, z)])
def banco(q, m): torno(q, 'acero', (0, 0, 0), [(0, .02), (.19, .018), (.2, 0)], 16); torno(q, 'acero', (0, 0, .015), [(.045, 0), (.025, .05), (.025, .66), (.09, .7)], 9); tubo(q, 'acero', [(math.cos(a)*.15, math.sin(a)*.15, .3) for a in np.linspace(0, 2*math.pi, 17)], .011, 5); [tubo(q, 'acero', [(0, 0, .3), (math.cos(a)*.15, math.sin(a)*.15, .3)], .008, 4) for a in (0, 2.09, 4.19)]; torno(q, 'cuero:#1a1a1c', (0, 0, .71), [(.15, 0), (.185, .015), (.19, .05), (.17, .075), (.08, .085), (0, .087)], 16)
def esquinero(q, m):
    te = '#3d3d44'; t = 'tela:'+te
    for a, b in (((-2.3, -.86), (0, 0)), ((-.86, -2.1), (0, -.86))): cojin(q, t, (*a, .08), (*b, .42), .06, .35, .015)
    for i in range(3): rejilla(q, 'capitone:'+te, lambda u, v: (-2.28+2.12*(i+u)/3, -.2+.05*v-.05*math.sin(math.pi*v)*math.sin(math.pi*u)**.3, .4+.4*v), 6, 4, (2, 1.2))
    for i in range(3): rejilla(q, 'capitone:'+te, lambda u, v: (-.2+.05*v-.05*math.sin(math.pi*v)*math.sin(math.pi*u)**.3, -.16-1.92*(i+u)/3, .4+.4*v), 6, 4, (2, 1.2))
    cojin(q, t, (-2.3, -.16, .3), (0, 0, .82), .04, .4); cojin(q, t, (-.16, -2.1, .3), (0, -.1, .82), .04, .4)
    with lugar(-1.35, -1.35, 0, 0): mesa(q, dict(color='blancoM'))
def redonda(q, m): torno(q, 'madera:#7a4428', (0, 0, .7), [(0, 0), (.33, 0), (.36, .015), (.35, .035), (0, .04)], 20); torno(q, 'laca:#17181a', (0, 0, 0), [(.2, 0), (.19, .02), (.03, .05), (.025, .7)], 10); torno(q, 'laca:#1a1512', (0, 0, .74), [(.035, 0), (.04, .05), (.035, .06), (.03, .02), (0, .02)], 8); bombilla(q, (0, 0, .785), .32, .014)
def tijera(q, m):
    k = 'madera:#7a4428'
    for x in (-.19, .19): tubo(q, k, [(x, -.2, 0), (x, .19, .47)], .013, 5); tubo(q, k, [(x*.9, .21, 0), (x*.9, -.17, .45)], .013, 5); tubo(q, k, [(x, .15, .42), (x, .24, .86)], .014, 5)
    for i in range(5): caja(q, k, (-.19, -.17+i*.075, .455), (.19, -.115+i*.075, .47))
    for z in (.6, .7, .8): caja(q, k, (-.19, .185+(z-.6)*.2, z), (.19, .2+(z-.6)*.2, z+.055))
def arana(q, x, y, techo, z=2.55):   # araña de cristal
    k = 'cristal:#fff3d6'
    def colgante(p, l=.05): V = [(p[0], p[1], p[2])]+[(p[0]+math.cos(a)*l*.28, p[1]+math.sin(a)*l*.28, p[2]-l*.65) for a in (0, 1.57, 3.14, 4.71)]+[(p[0], p[1], p[2]-l)]; pieza(q, k, V, [[0, 1+(i+1) % 4, 1+i] for i in range(4)]+[[5, 1+i, 1+(i+1) % 4] for i in range(4)])
    def cuentas(a, b, cae, n):
        for i in range(1, n): t = i/n; bola(q, k, (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, a[2]+(b[2]-a[2])*t-cae*4*t*(1-t)), .011, 4, 2)
    torno(q, k, (x, y, z-.12), [(0, 0), (.03, .02), (.05, .07), (.12, .13), (.13, .19), (.05, .25), (.035, .3), (.075, .37), (.04, .46), (.03, .55), (.06, .62), (.065, .68), (.03, .76), (.025, .88), (.09, .95), (.1, .99), (.02, 1.03), (.012, 1.1)], 12); tubo(q, 'laca:#b9a06a', [(x, y, z+.95), (x, y, techo)], .008, 4); torno(q, 'laca:#e9e2d0', (x, y, techo-.05), [(.02, 0), (.07, .03), (.08, .05)], 12); colgante((x, y, z-.11), .09)
    for n, R, zz, s in ((8, .56, z+.1, 1), (5, .32, z+.52, .8)):
        pu = []
        for i in range(n):
            a = 2*math.pi*(i+(.5 if n == 5 else 0))/n; f = lambda r, h: (x+math.cos(a)*r, y+math.sin(a)*r, zz+h); tubo(q, k, [f(.05, 0), f(R*.35, -.1*s), f(R*.75, -.09*s), f(R*.98, .02), f(R, .08)], [.012, .009, .009, .009, .01], 5)
            torno(q, k, f(R, .08), [(.012, 0), (.055, .012), (.06, .02), (.015, .02)], 9); torno(q, 'pintura:#fff4dc', f(R, .1), [(.011, 0), (.011, .075), (0, .075)], 6); bombilla(q, f(R, .205), .3 if n == 8 else .24, .016); pu.append(f(R, .1))
            for d in (-.045, .045): colgante((x+math.cos(a+d/R)*R, y+math.sin(a+d/R)*R, zz+.085), .055)
            tubo(q, k, [f(.04, .28*s), f(R*.3, .3*s), f(R*.42, .18*s), f(R*.36, .12*s)], [.01, .011, .009, .006], 5)
        for i in range(n): cuentas(pu[i], pu[(i+1) % n], .13*s, 11); cuentas((x, y, zz+.5*s), pu[i], .09, 10)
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
    d = np.load(f'{ft}m{i}.npy')[::2, ::2]; ny, nx = d.shape; k = 1.5/1000; V, U, F = [], [], []
    for r in range(ny):
        for c in range(nx): px, py = c*20, r*20; V.append(((px-400)*k, -.02-d[r, c]*.24, 1.72-(py-460)*k)); U.append((px/800, 1-py/1000))
    F = [[r*nx+c, (r+1)*nx+c, (r+1)*nx+c+1, r*nx+c+1] for r in range(ny-1) for c in range(nx-1) if max(d[r, c], d[r+1, c], d[r, c+1], d[r+1, c+1]) > .015]; pieza(q, f'mascara{i}', V, F, U, True, True)
def corchetes(q, tinte, z=1.72, w=.6, h=.75, g=.05):   # las cuatro esquinas de color alrededor de cada máscara
    for sx in (-1, 1):
        for sz in (-1, 1):
            r = .13; pts = [(w*.3, h), (w-r, h)]+[(w-r+math.sin(a)*r, h-r+math.cos(a)*r) for a in np.linspace(.3, 1.27, 4)]+[(w, h-r), (w, h*.42)]; V, F = [], []
            for i, p in enumerate(pts):
                t = np.array(pts[min(i+1, len(pts)-1)])-np.array(pts[max(i-1, 0)]); t = t/np.linalg.norm(t); n = np.array([t[1], -t[0]])*g/2
                for s in (1, -1): V.append((sx*(p[0]+n[0]*s), -.008, z+sz*(p[1]+n[1]*s)))
            for i in range(len(pts)-1): f = [i*2, i*2+2, i*2+3, i*2+1]; a, b, c = (np.array(V[f[j]]) for j in range(3)); F.append(f if np.cross(b-a, c-a)[1] < 0 else f[::-1])
            pieza(q, 'pintura:'+tinte, V, F, None, False, True)
