# Cocina escondida, a la derecha del pasillo que sale de la barra. Es imaginada: todavía no hay fotos. Todo se dibuja con la pared en y=0, mirando hacia -y.
from base import *
AC, NE, GR = 'acero', 'laca:#17181a', 'laca:#8f959a'
def olla(q, x, y, z, r=.15, h=.2, c='acero', tapa=True):
    torno(q, c, (x, y, z), [(0, 0), (r*.94, 0), (r, .015), (r, h), (r*1.05, h+.004), (r*1.05, h+.014), (r*.96, h+.014)]+([(r*.9, h+.03), (r*.3, h+.055), (0, h+.058)] if tapa else [(r*.94, h*.72), (0, h*.72)]), 18)
    for s in (-1, 1): tubo(q, NE, [(x+s*r, y-.035, z+h*.8), (x+s*(r+.035), y-.03, z+h*.82), (x+s*(r+.035), y+.03, z+h*.82), (x+s*r, y+.035, z+h*.8)], .008, 5)
    if tapa: tubo(q, NE, [(x-.03, y, z+h+.05), (x-.025, y, z+h+.085), (x+.025, y, z+h+.085), (x+.03, y, z+h+.05)], .007, 5)
def barro(q, x, y, z, e=1, c='#a5532f'): torno(q, 'pintura:'+c, (x, y, z), [(0, 0), (.08, 0), (.15, .07), (.16, .14), (.12, .21), (.1, .23), (.125, .26), (.11, .26), (.085, .22), (0, .2)], 16, e)
def sarten(q, x, y, z, g=0, r=.15):
    with lugar(x, y, z, g): torno(q, NE, (0, 0, 0), [(0, 0), (r*.8, 0), (r, .045), (r*.96, .045), (r*.77, .008), (0, .008)], 18); tubo(q, NE, [(0, -r*.95, .04), (0, -r-.1, .07), (0, -r-.22, .075)], .012, 6, True)
def cesta(q, x, y, z, r, cols, n, t):
    torno(q, 'madera:#c08a4c', (x, y, z), [(0, 0), (r*.75, 0), (r, .1), (r*1.04, .11), (r*.95, .11), (r*.7, .03), (0, .03)], 16); [tubo(q, 'madera:#8a5a2c', [(x+math.cos(a)*r*k, y+math.sin(a)*r*k, z+h) for a in np.linspace(0, 2*math.pi, 17)], .006, 4) for k, h in ((.84, .035), (.93, .07))]
    for i in range(n): a = rng.uniform(0, 6.28); d = r*.72*math.sqrt(rng.random()); bola(q, 'pintura:'+cols[int(rng.integers(len(cols)))], (x+math.cos(a)*d, y+math.sin(a)*d, z+.07+.07*(1-d/r)+rng.uniform(0, .03)), t*rng.uniform(.85, 1.15), 9, 6, (1, 1, rng.uniform(.85, 1.1)))
def fogon(q, x, w=1.2):   # cocina de seis hornillas con horno
    a, b = x-w/2, x+w/2; caja(q, AC, (a, -.64, .12), (b, -.02, .87), .35); caja(q, AC, (a, -.68, .74), (b, -.64, .87), .5); caja(q, NE, (a+.01, -.62, .87), (b-.01, -.05, .885)); caja(q, AC, (a, -.05, .87), (b, -.01, 1.02), .5)
    for i in range(2): c = a+w*(.26+.48*i); caja(q, AC, (c-.25, -.665, .2), (c+.25, -.64, .68), .3); caja(q, NE, (c-.18, -.669, .32), (c+.18, -.664, .56)); tubo(q, AC, [(c-.2, -.665, .63), (c-.2, -.705, .63), (c+.2, -.705, .63), (c+.2, -.665, .63)], .011, 7)
    for i in range(7): c = a+w*(i+.5)/7; torno_(q, (c, -.68, .805))
    for i in range(3):
        for y in (-.47, -.2):
            c = a+w*(i+.5)/3; torno(q, NE, (c, y, .885), [(0, .016), (.045, .016), (.05, 0)], 12); tubo(q, 'laca:#c79a4b', [(c+math.cos(t)*.052, y+math.sin(t)*.052, .892) for t in np.linspace(0, 2*math.pi, 13)], .006, 4)
            for s in (-1, 1): caja(q, NE, (c+s*.075-.006, y-.125, .905), (c+s*.075+.006, y+.125, .925)); caja(q, NE, (c-.17, y+s*.075-.006, .905), (c+.17, y+s*.075+.006, .925))
            [caja(q, NE, (c+u*.165-.006, y+v*.12-.006, .885), (c+u*.165+.006, y+v*.12+.006, .925)) for u in (-1, 1) for v in (-1, 1)]
    for u in (a+.06, b-.06):
        for y in (-.58, -.08): torno(q, NE, (u, y, 0), [(.03, 0), (.022, .02), (.022, .12)], 8)
def torno_(q, c): tubo(q, NE, [(c[0], c[1], c[2]), (c[0], c[1]-.03, c[2])], .021, 10, True); caja(q, AC, (c[0]-.003, c[1]-.033, c[2]), (c[0]+.003, c[1]-.029, c[2]+.02))
def meson(q, a, b, baja=.28):   # mesa de acero con repisa abajo
    caja(q, AC, (a, -.65, .86), (b, 0, .9), .35); caja(q, AC, (a, -.655, .83), (b, -.63, .9), .5); caja(q, AC, (a, -.02, .9), (b, 0, 1.0), .5); caja(q, AC, (a+.03, -.61, baja), (b-.03, -.04, baja+.025), .35); n = max(2, round((b-a)/1.5)+1)
    for i in range(n):
        for y in (-.6, -.06): x = a+.04+(b-a-.08)*i/(n-1); tubo(q, AC, [(x, y, 0), (x, y, .5), (x, y, .86)], .019, 8)
def repisa(q, a, b, z, d=.3): caja(q, AC, (a, -d, z), (b, -.005, z+.02), .5); [caja(q, AC, (x-.008, -d+.03, z-.025), (x+.008, -.005, z)) or caja(q, AC, (x-.008, -.03, z-.16), (x+.008, -.005, z)) for x in (a+.12, b-.12)]
def platos(q, x, y, z, n, r=.13, c='#f1efe9'):
    for i in range(n): torno(q, 'laca:'+c, (x, y, z+i*.013), [(0, 0), (r*.55, 0), (r, .014), (r, .019), (r*.6, .007), (0, .007)], 18)
def frasco(q, x, y, z, c, h=.17): torno(q, 'cristal:#cfd6d2', (x, y, z), [(0, 0), (.045, 0), (.047, .01), (.047, h*.78), (.036, h*.9), (.036, h*.93)], 11); torno(q, 'pintura:'+c, (x, y, z+.006), [(0, 0), (.0485, 0), (.0485, h*.6), (0, h*.62)], 11); torno(q, 'laca:#b98b4e', (x, y, z+h*.92), [(.04, 0), (.041, .025), (0, .027)], 11)
def aji(q, x, y, z, cols, n=30):   # ristra colgada
    tubo(q, 'tela:#b59a6a', [(x, y, z+.05), (x, y, z-n*.017)], .007, 4)
    for i in range(n): a = i*2.4; h = z-i*.017; c = cols[i % len(cols)]; d = (math.cos(a), math.sin(a)*.8); tubo(q, 'laca:'+c, [(x+d[0]*.012, y+d[1]*.012, h), (x+d[0]*.045, y+d[1]*.045, h-.015), (x+d[0]*.06, y+d[1]*.06, h-.06), (x+d[0]*.05, y+d[1]*.05, h-.1)], [.007, .013, .01, .002], 6)
def todo(q='cocina'):
    N, S, OE = 21.975, 15.025, -13.975
    with lugar(0, N):   # línea de fuego, con campana
        fogon(q, -10.98); fogon(q, -9.74); meson(q, -9.1, -7.37)
        olla(q, -11.38, -.2, .925, .17, .26); olla(q, -10.98, -.47, .925, .13, .13, tapa=False); olla(q, -10.58, -.2, .925, .15, .2); sarten(q, -11.38, -.47, .925, 25); sarten(q, -10.14, -.47, .925, -12, .16); barro(q, -9.74, -.2, .925, 1.05); olla(q, -9.34, -.2, .925, .16, .3); sarten(q, -9.34, -.47, .925, 20, .13)
        cojin(q, 'madera:#b77a45', (-8.95, -.55, .9), (-8.45, -.2, .93), .012, .4); [bola(q, 'pintura:'+c, (x, y, .965), .036, 10, 6, (1, 1, .85)) for x, y, c in ((-8.8, -.42, '#b8322a'), (-8.71, -.35, '#c23a2c'), (-8.83, -.32, '#b8322a'))]; caja(q, AC, (-8.62, -.5, .931), (-8.59, -.27, .934)); caja(q, NE, (-8.625, -.6, .93), (-8.585, -.49, .95))
        cesta(q, -8.15, -.33, .9, .17, ['#6f9a2c', '#86ad35', '#a9b83a'], 26, .03); cesta(q, -7.72, -.33, .9, .18, ['#7a2a4a', '#8c3355', '#d9c9a2'], 16, .042); olla(q, -8.7, -.32, .305, .2, .3); olla(q, -8.15, -.32, .305, .17, .24); barro(q, -7.7, -.32, .305, 1.2, '#8c4427')
        a, b, z0, z1, d0, d1 = -11.62, -9.1, 2.02, 2.62, .98, .45   # campana
        for p in ([(a, -d0, z0+.1), (b, -d0, z0+.1), (b, -d1, z1), (a, -d1, z1)], [(a, -d0, z0), (b, -d0, z0), (b, -d0, z0+.1), (a, -d0, z0+.1)], [(a, 0, z0), (a, -d0, z0), (a, -d0, z0+.1), (a, 0, z0+.1)], [(b, -d0, z0), (b, 0, z0), (b, 0, z0+.1), (b, -d0, z0+.1)], [(a, -d1, z1), (b, -d1, z1), (b, 0, z1), (a, 0, z1)]): plano(q, AC, p, nu=5, nv=2)
        plano(q, AC, [(a, 0, z0+.1), (a, -d0, z0+.1), (a, -d1, z1), (a, 0, z1)], nu=2, nv=2); plano(q, AC, [(b, -d0, z0+.1), (b, 0, z0+.1), (b, 0, z1), (b, -d1, z1)], nu=2, nv=2); plano(q, GR, [(a, 0, z0), (b, 0, z0), (b, -d0, z0), (a, -d0, z0)], nu=5, nv=2); caja(q, AC, (-10.65, -.4, z1), (-10.1, -.02, 4.28), .6)
        for x in (-11, -9.72): plano(q, 'luz:#fff1d6', [(x-.3, -.35, z0-.004), (x+.3, -.35, z0-.004), (x+.3, -.6, z0-.004), (x-.3, -.6, z0-.004)])
        tubo(q, AC, [(a+.05, -.03, 1.62), (b-.05, -.03, 1.62)], .01, 6, True)   # cucharones colgados
        for i in range(11): x = a+.2+i*.225; l = rng.uniform(.2, .3); tubo(q, AC, [(x, -.045, 1.63), (x, -.05, 1.62-l)], .005, 5); i % 3 == 2 and bola(q, AC, (x, -.055, 1.6-l), .034, 9, 5, (1, .7, 1)) or i % 3 == 0 and caja(q, AC, (x-.03, -.053, 1.53-l), (x+.03, -.048, 1.62-l)) or torno(q, AC, (x, -.055, 1.55-l), [(0, 0), (.028, .02), (.03, .05), (.01, .08)], 8)
        for z in (1.45, 1.85): repisa(q, -9, -7.5, z)
        for i in range(12): frasco(q, -8.92+i*.12, -.13, 1.47, ['#b8451f', '#d9a52c', '#7a4a2a', '#e6dcc2', '#5c6b2c', '#a02a2a'][i % 6], [.17, .2, .15][i % 3])
        for i in range(3): platos(q, -8.8+i*.32, -.16, 1.87, [9, 6, 11][i]); barro(q, -7.72, -.16, 1.87, .72)
        for x, c in ((-7.26, ['#b3201c', '#8f1a18']), (-7.12, ['#e0a51e', '#d98a1a'])): aji(q, x, -.09, 1.95, c)
    with lugar(0, S, 0, 180):   # x va al revés: mesa de preparación con lavadero
        meson(q, 9.05, 12.9); cx, cw = 9.75, .42
        caja(q, 'pintura:#5c6266', (cx-cw, -.55, .902), (cx+cw, -.12, .904)); caja(q, 'pintura:#33383b', (cx-cw+.03, -.52, .904), (cx-.02, -.15, .906)); caja(q, 'pintura:#33383b', (cx+.02, -.52, .904), (cx+cw-.03, -.15, .906)); [tubo(q, AC, [(cx-cw, y, .912), (cx+cw, y, .912)], .008, 5) for y in (-.55, -.12)]; [tubo(q, AC, [(x, -.55, .912), (x, -.12, .912)], .008, 5) for x in (cx-cw, cx, cx+cw)]; tubo(q, AC, curvo([(cx, -.07, .9), (cx, -.07, 1.25), (cx, -.13, 1.36), (cx, -.24, 1.34), (cx, -.26, 1.22)], 4), .013, 8)
        for i, (x, w) in enumerate(((10.75, .5), (11.5, .5))):
            cojin(q, 'madera:#b77a45' if i else 'laca:#e8e6df', (x-w/2, -.55, .9), (x+w/2, -.2, .925), .012, .4); [bola(q, 'pintura:'+['#e7d3a1', '#d97a1f'][i], (x+rng.uniform(-.17, .17), -.38+rng.uniform(-.1, .1), .95), .034, 9, 5, (1.7, 1, .8) if i else (1, 1, .8)) for _ in range(7)]
        cesta(q, 12.15, -.33, .9, .19, ['#e2bf3c', '#d9a92a', '#efe2b0'], 14, .048); cesta(q, 12.62, -.33, .9, .17, ['#4c7a2a', '#5e8c34', '#b8322a'], 18, .038)
        olla(q, 12.4, -.32, .305, .21, .32); olla(q, 11.85, -.32, .305, .18, .26); [cojin(q, 'tela:#c9b48c', (x-.2, -.52, .305), (x+.2, -.12, .56), .09, .2, .03) for x in (10.9, 11.33)]; cojin(q, 'laca:#c8372e', (10, -.52, .305), (10.5, -.12, .55), .02, .4)
        for z in (1.42, 1.82): repisa(q, 9.2, 12.75, z)
        for i in range(8): platos(q, 9.4+i*.3, -.16, 1.44, [12, 8, 10, 7][i % 4], [.13, .11][i % 2], ['#f1efe9', '#f1efe9', '#e8d9b8', '#3f7f8a'][i % 4])
        for i in range(8): torno(q, 'laca:#efece4', (11.95+i % 4*.13, -.12-.12*(i//4), 1.44), [(0, 0), (.03, 0), (.042, .05), (.044, .085), (.038, .085), (.034, .01), (0, .01)], 11)
        for i, (r, h) in enumerate(((.13, .15), (.15, .2), (.12, .12), (.16, .22), (.14, .17))): olla(q, 9.5+i*.42, -.165, 1.84, min(r, .14), h, tapa=i % 2 == 0)
        for i in range(4): barro(q, 11.75+i*.27, -.16, 1.84, [.8, .62, .75, .6][i], ['#a5532f', '#7c3a22'][i % 2])
        x = 8.1; caja(q, AC, (x-.64, -.68, .1), (x+.64, -.02, 2.05), .35)   # refrigeradora de dos puertas
        for s in (-1, 1): a, b = sorted((x+s*.006, x+s*.635)); cojin(q, AC, (a, -.725, .3), (b, -.68, 2.0), .012, .35); tubo(q, NE, [(x+s*.06, -.725, .95), (x+s*.06, -.765, .97), (x+s*.06, -.765, 1.45), (x+s*.06, -.725, 1.47)], .012, 7)
        caja(q, NE, (x-.6, -.7, .12), (x+.6, -.67, .27)); [torno(q, NE, (x+u*.55, y, 0), [(.03, 0), (.025, .1)], 8) for u in (-1, 1) for y in (-.6, -.1)]; caja(q, 'luz:#9fd3e6', (x+.4, -.7, 2.01), (x+.52, -.686, 2.04))
        cojin(q, 'madera:#c08a4c', (x-.45, -.5, 2.055), (x-.02, -.15, 2.3), .02, .3); barro(q, x+.3, -.32, 2.055, 1.15)
    with lugar(OE, 18.15, 0, 90):   # andamio gris con ollas y sacos
        for x in (-1.25, 0, 1.25):
            for y in (-.44, -.03): caja(q, GR, (x-.018, y-.018, 0), (x+.018, y+.018, 2.15), .6)
        for z in (.15, .62, 1.09, 1.56, 2.03): caja(q, GR, (-1.27, -.46, z), (1.27, -.01, z+.025), .4)
        for i in range(5): cojin(q, 'tela:'+['#c9b48c', '#d8cdb0', '#b99f72'][i % 3], (-1.2+i*.49, -.42, .176), (-.78+i*.49, -.06, .5+.05*(i % 2)), .1, .18, .03)
        for i, (r, h) in enumerate(((.19, .26), (.17, .2), (.2, .3), (.16, .18), (.19, .24))): olla(q, -1.02+i*.5, -.23, .646, r, h)
        for i in range(6): barro(q, -1.05+i*.42, -.23, 1.116, [1.15, .9, 1.05, .8, 1.1, .95][i], ['#a5532f', '#7c3a22', '#b8683a'][i % 3])
        for i in range(17): frasco(q, -1.13+i*.14, -.3+.12*(i % 2), 1.586, ['#7a4a2a', '#d9a52c', '#e6dcc2', '#b8451f', '#3d2a20'][i % 5], .2+.05*(i % 3 == 0))
        for i in range(4): cojin(q, 'madera:'+['#b98a55', '#a87a48'][i % 2], (-1.2+i*.62, -.42, 2.056), (-.68+i*.62, -.06, 2.3+.06*(i % 3)), .01, .5)
    with lugar(0, 18.55):   # isla de trabajo en el centro, por los dos lados
        meson(q, -11.4, -8.3); caja(q, 'madera:#b77a45', (-11.35, -.62, .9), (-10.45, -.08, .935), .4); caja(q, 'laca:#e8e6df', (-10.3, -.55, .9), (-9.75, -.2, .922), .4)
        [bola(q, 'pintura:'+['#6f9a2c', '#86ad35'][i % 2], (-11.2+.075*(i % 5), -.5+.08*(i//5), .963), .03, 9, 6) for i in range(10)]; [bola(q, 'pintura:#8c3355', (-10.7+.08*(i % 2), -.45+.1*(i//2), .97), .042, 9, 6, (1, 1, .85)) for i in range(5)]
        for i in range(5): torno(q, 'laca:#f1efe9', (-9.5+i*.24, -.2, .9), [(0, 0), (.05, 0), (.095, .05), (.1, .062), (.09, .055), (.045, .012), (0, .012)], 16)
        platos(q, -9.4, -.48, .9, 10, .13); platos(q, -9.05, -.48, .9, 6, .13, '#3f7f8a'); platos(q, -8.7, -.48, .9, 12, .12)
        for i, (r, h) in enumerate(((.2, .28), (.17, .22), (.19, .3), (.15, .18))): olla(q, -11.05+i*.6, -.32, .305, r, h)
        [cojin(q, 'madera:#b98a55', (-8.85, -.55, .305+.2*i), (-8.45, -.12, .49+.2*i), .01, .5) for i in range(2)]
    with lugar(0, 18.55, 0, 180):
        meson(q, 8.3, 11.4); cojin(q, 'madera:#b77a45', (8.55, -.55, .9), (9.05, -.2, .93), .012, .4); caja(q, AC, (8.86, -.5, .931), (8.89, -.27, .934)); caja(q, NE, (8.855, -.6, .93), (8.895, -.49, .95)); cesta(q, 9.4, -.33, .9, .18, ['#e2bf3c', '#d9a92a', '#b8322a'], 18, .042); cesta(q, 9.85, -.33, .9, .17, ['#efe2b0', '#d9c9a2'], 12, .046)
        for i in range(6): torno(q, AC, (10.3+i % 3*.25, -.2-.25*(i//3), .9), [(0, 0), (.08, 0), (.11, .07), (.115, .075), (.105, .072), (.075, .01), (0, .01)], 16); bola(q, 'pintura:'+['#e7d3a1', '#4c7a2a', '#d97a1f', '#c23a2c', '#efe9d8', '#7a2a4a'][i], (10.3+i % 3*.25, -.2-.25*(i//3), .93), .085, 10, 5, (1, 1, .45))
        for i in range(4): barro(q, 8.75+i*.62, -.32, .305, [1.15, .95, 1.2, 1][i], ['#a5532f', '#8c4427'][i % 2])
    for x in (-10.75, -8.95): tubo(q, NE, [(x, 18.55, 4.1), (x, 18.55, 2.92)], .008, 5); torno(q, 'laca:#1f5b4c', (x, 18.55, 2.68), [(.2, 0), (.19, .05), (.09, .17), (.04, .24), (0, .25)], 18); rejilla(q, 'laca:#f3efe4', lambda u, v: (x+math.cos(u*2*math.pi)*(.02+.176*v), 18.55+math.sin(u*2*math.pi)*(.02+.176*v), 2.9-.21*v), 18, 3); bombilla(q, (x, 18.55, 2.7), .4, .04)
