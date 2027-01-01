# Cocina y lavado. Las medidas vienen del plano; los detalles son imaginados, porque todavía no hay fotos. Todo se dibuja con la pared en y=0, mirando hacia -y.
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
def fogon(q, x, w=1.2, n=3):   # cocina de 2 x n hornillas con horno
    a, b = x-w/2, x+w/2; caja(q, AC, (a, -.64, .12), (b, -.02, .87), .35); caja(q, AC, (a, -.68, .74), (b, -.64, .87), .5); caja(q, NE, (a+.01, -.62, .87), (b-.01, -.05, .885)); caja(q, AC, (a, -.05, .87), (b, -.01, 1.02), .5)
    for i in range(2 if n > 2 else 1): c = a+w*(.26+.48*i) if n > 2 else x; caja(q, AC, (c-.25, -.665, .2), (c+.25, -.64, .68), .3); caja(q, NE, (c-.18, -.669, .32), (c+.18, -.664, .56)); tubo(q, AC, [(c-.2, -.665, .63), (c-.2, -.705, .63), (c+.2, -.705, .63), (c+.2, -.665, .63)], .011, 7)
    for i in range(7): c = a+w*(i+.5)/7; torno_(q, (c, -.68, .805))
    for i in range(n):
        for y in (-.47, -.2):
            c = a+w*(i+.5)/n; torno(q, NE, (c, y, .885), [(0, .016), (.045, .016), (.05, 0)], 12); tubo(q, 'laca:#c79a4b', [(c+math.cos(t)*.052, y+math.sin(t)*.052, .892) for t in np.linspace(0, 2*math.pi, 13)], .006, 4)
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
def pila(q, cx, cw=.42):   # lavadero de dos pozas
    caja(q, 'pintura:#5c6266', (cx-cw, -.55, .902), (cx+cw, -.12, .904)); caja(q, 'pintura:#33383b', (cx-cw+.03, -.52, .904), (cx-.02, -.15, .906)); caja(q, 'pintura:#33383b', (cx+.02, -.52, .904), (cx+cw-.03, -.15, .906)); [tubo(q, AC, [(cx-cw, y, .912), (cx+cw, y, .912)], .008, 5) for y in (-.55, -.12)]; [tubo(q, AC, [(x, -.55, .912), (x, -.12, .912)], .008, 5) for x in (cx-cw, cx, cx+cw)]; tubo(q, AC, curvo([(cx, -.07, .9), (cx, -.07, 1.25), (cx, -.13, 1.36), (cx, -.24, 1.34), (cx, -.26, 1.22)], 4), .013, 8)
MA, TC = 'madera:#b77a45', ['#f1efe9', '#f1efe9', '#e8d9b8', '#3f7f8a']
def vaso(q, x, y, z): torno(q, 'laca:#efece4', (x, y, z), [(0, 0), (.03, 0), (.042, .05), (.044, .085), (.038, .085), (.034, .01), (0, .01)], 11)
def bol(q, x, y, z, c): torno(q, AC, (x, y, z), [(0, 0), (.08, 0), (.11, .07), (.115, .075), (.105, .072), (.075, .01), (0, .01)], 16); bola(q, 'pintura:'+c, (x, y, z+.03), .085, 10, 5, (1, 1, .45))
def tablaCorte(q, x, c=MA, w=.5, cuchillo=True):
    cojin(q, c, (x-w/2, -.55, .9), (x+w/2, -.2, .93), .012, .4)
    if cuchillo: caja(q, AC, (x+w/2-.16, -.5, .931), (x+w/2-.13, -.27, .934)); caja(q, NE, (x+w/2-.165, -.6, .93), (x+w/2-.125, -.49, .95))
def refri(q, x):   # refrigeradora de dos puertas
    caja(q, AC, (x-.64, -.68, .1), (x+.64, -.02, 2.05), .35)
    for s in (-1, 1): a, b = sorted((x+s*.006, x+s*.635)); cojin(q, AC, (a, -.725, .3), (b, -.68, 2.0), .012, .35); tubo(q, NE, [(x+s*.06, -.725, .95), (x+s*.06, -.765, .97), (x+s*.06, -.765, 1.45), (x+s*.06, -.725, 1.47)], .012, 7)
    caja(q, NE, (x-.6, -.7, .12), (x+.6, -.67, .27)); [torno(q, NE, (x+u*.55, y, 0), [(.03, 0), (.025, .1)], 8) for u in (-1, 1) for y in (-.6, -.1)]; caja(q, 'luz:#9fd3e6', (x+.4, -.7, 2.01), (x+.52, -.686, 2.04))
    cojin(q, 'madera:#c08a4c', (x-.45, -.5, 2.055), (x-.02, -.15, 2.3), .02, .3); barro(q, x+.3, -.32, 2.055, 1.15)
def andamio(q, l):   # estante gris con sacos, ollas, barro y frascos; l: medio largo
    for x in (-l, 0, l):
        for y in (-.44, -.03): caja(q, GR, (x-.018, y-.018, 0), (x+.018, y+.018, 2.15), .6)
    for z in (.15, .62, 1.09, 1.56, 2.03): caja(q, GR, (-l-.02, -.46, z), (l+.02, -.01, z+.025), .4)
    n = int(2*l/.49); X = lambda i, k: -l+(i+.5)*2*l/k
    for i in range(n): cojin(q, 'tela:'+['#c9b48c', '#d8cdb0', '#b99f72'][i % 3], (X(i, n)-.21, -.42, .176), (X(i, n)+.21, -.06, .5+.05*(i % 2)), .1, .18, .03); olla(q, X(i, n), -.23, .646, [.19, .17, .2, .16][i % 4], [.26, .2, .3, .18][i % 4]); i % 2 or cojin(q, 'madera:#b98a55', (X(i, n)-.24, -.42, 2.056), (X(i, n)+.24, -.06, 2.33), .01, .5)
    for i in range(n): barro(q, X(i, n), -.23, 1.116, [1.15, .9, 1.05, .8][i % 4], ['#a5532f', '#7c3a22', '#b8683a'][i % 3])
    for i in range(n*3): frasco(q, X(i, n*3), -.3+.12*(i % 2), 1.586, ['#7a4a2a', '#d9a52c', '#e6dcc2', '#b8451f', '#3d2a20'][i % 5], .2+.05*(i % 3 == 0))
def campana(q, l, d, z0, z1, alto):   # campana de techo sobre la isla; l y d: medio largo y medio fondo
    k, m = .5, .45; P0, P1, P2 = ([(u*a, v*b, z) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for a, b, z in ((l, d, z0), (l, d, z0+.1), (l*k, d*m, z1)))
    for a, b in ((P0, P1), (P1, P2)): [plano(q, AC, [a[i], a[(i+1) % 4], b[(i+1) % 4], b[i]], nu=4, nv=2) for i in range(4)]
    plano(q, GR, P0[::-1], nu=4, nv=3); caja(q, AC, (-l*k, -d*m, z1), (l*k, d*m, alto), .6)
    for s in (-1, 1): plano(q, 'luz:#fff1d6', [(-l*.6, s*d*.5-.12, z0-.004), (-l*.6, s*d*.5+.12, z0-.004), (l*.6, s*d*.5+.12, z0-.004), (l*.6, s*d*.5-.12, z0-.004)])
def todo(x0, y0, x1, y1, ix, ia, ib, yf, h, pase, q='cocina'):   # caras interiores del cuarto; isla: eje, inicio y fin; yf: centro de los fuegos; pase: ventana de los platos
    lw, lf = 1.0, yf
    for s in (1, -1):   # isla por sus dos caras: la x local corre a lo largo
        with lugar(ix, yf, 0, 90*s):
            a, b = (ia-yf, ib-yf) if s > 0 else (yf-ib, yf-ia); f = lw/2; fogon(q, 0, lw, 2); meson(q, a, -f-.02); meson(q, f+.02, b)
            olla(q, -.25, -.2, .925, .17, .26 if s > 0 else .2); olla(q, .25, -.47, .925, .13, .13, tapa=False); sarten(q, -.25, -.47, .925, 25*s); (barro if s > 0 else olla)(q, .25, -.2, .925, 1.05 if s > 0 else .15)
            tablaCorte(q, -f-.42); [bola(q, 'pintura:'+c, (-f-.5+u, -.4+v, .965), .036, 10, 6, (1, 1, .85)) for u, v, c in ((0, 0, '#b8322a'), (.08, .07, '#c23a2c'), (-.03, .1, '#b8322a'))]
            cesta(q, -f-1.0, -.33, .9, .17, ['#6f9a2c', '#86ad35', '#a9b83a'] if s > 0 else ['#e2bf3c', '#d9a92a', '#b8322a'], 24, .03 if s > 0 else .042); cesta(q, -f-1.42, -.33, .9, .18, ['#7a2a4a', '#8c3355', '#d9c9a2'], 16, .042)
            for i in range(6): bol(q, f+.25+i % 3*.25, -.2-.25*(i//3), .9, ['#e7d3a1', '#4c7a2a', '#d97a1f', '#c23a2c', '#efe9d8', '#7a2a4a'][(i+2*(s < 0)) % 6])
            for i, n in enumerate((10, 6, 12)): platos(q, f+1.1+i*.29, -.45, .9, n, .125, ['#f1efe9', '#3f7f8a', '#f1efe9'][i])
            for i in range(6): vaso(q, f+1.02+i*.14, -.16, .9)
            for c0, c1 in ((a, -f), (f, b)):
                for i in range(int((c1-c0-.3)/.5)): (olla if (i+s) % 3 else barro)(q, c0+.38+i*.5, -.32, .305, *((([.2, .17, .15][i % 3]), ([.28, .22, .18][i % 3])) if (i+s) % 3 else (1.1, '#8c4427')))
    with lugar(ix, yf, 0, 90): campana(q, .82, .62, 2.05, 2.62, h)
    for y in (ia+.9, ib-.9): tubo(q, NE, [(ix, y, h-.02), (ix, y, 2.62)], .008, 5); torno(q, 'laca:#1f5b4c', (ix, y, 2.38), [(.2, 0), (.19, .05), (.09, .17), (.04, .24), (0, .25)], 18); rejilla(q, 'laca:#f3efe4', lambda u, v: (ix+math.cos(u*2*math.pi)*(.02+.176*v), y+math.sin(u*2*math.pi)*(.02+.176*v), 2.6-.21*v), 18, 3); bombilla(q, (ix, y, 2.4), .4, .04)
    with lugar(x1, (y0+y1)/2, 0, -90):   # lado del salón de las botellas: refrigeradora, menaje y mesa larga
        l = (y1-y0)/2; r = l-.75; refri(q, r); a, b = -l+2.0, r-.72; meson(q, a, b); L = b-a
        for z in (1.42, 1.82): repisa(q, a+.1, b-.1, z)
        for i in range(int((L-.3)/.3)): platos(q, a+.28+i*.3, -.16, 1.44, [12, 8, 10, 7][i % 4], [.13, .11][i % 2], TC[i % 4])
        for i in range(int((L-.3)/.42)): (olla(q, a+.32+i*.42, -.165, 1.84, [.13, .14, .12][i % 3], [.15, .2, .12][i % 3], tapa=i % 2 == 0) if i % 4 != 3 else barro(q, a+.32+i*.42, -.16, 1.84, .78))
        tablaCorte(q, a+.5); tablaCorte(q, a+1.25, 'laca:#e8e6df', .5, False); [bola(q, 'pintura:'+['#d97a1f', '#e7d3a1'][k], (a+.45+k*.8+rng.uniform(-.12, .1), -.38+rng.uniform(-.1, .1), .955), .034, 9, 5, (1, 1, .8) if k else (1.7, 1, .8)) for k in (0, 1) for _ in range(6)]
        cesta(q, a+1.9, -.33, .9, .19, ['#e2bf3c', '#d9a92a', '#efe2b0'], 14, .048); cesta(q, a+2.35, -.33, .9, .17, ['#4c7a2a', '#5e8c34', '#b8322a'], 18, .038); [bol(q, a+2.85+i*.27, -.3, .9, c) for i, c in enumerate(('#e7d3a1', '#4c7a2a', '#d97a1f')) if 2.95+i*.27 < L]
        for i in range(int((L-.4)/.62)): (cojin(q, 'tela:#c9b48c', (a+.12+i*.62, -.52, .305), (a+.55+i*.62, -.12, .56), .09, .2, .03) if i % 3 == 0 else olla(q, a+.35+i*.62, -.32, .305, .2, .3) if i % 3 == 1 else cojin(q, 'laca:#c8372e', (a+.1+i*.62, -.52, .305), (a+.6+i*.62, -.12, .55), .02, .4))
    with lugar(x0, (y0+y1)/2, 0, 90):   # lado de afuera: andamio, lavadero bajo la ventana
        l = (y1-y0)/2; meson(q, l-4.6, l-.68); pila(q, l-2.65); pila(q, l-3.75); cesta(q, l-1.75, -.33, .9, .19, ['#4c7a2a', '#5e8c34'], 20, .036); cesta(q, l-1.25, -.33, .9, .17, ['#efe2b0', '#d9c9a2'], 12, .046)
        for i in range(4): olla(q, l-4.2+i*.6, -.32, .305, .19, .28)
    with lugar(0, y1, 0, 0):   # pared del fondo
        meson(q, x0+.02, x1-.4); a, b = x0+.3, ix-.95; [repisa(q, a, b, z) for z in (1.45, 1.85)]
        for i in range(int((b-a-.1)/.12)): frasco(q, a+.1+i*.12, -.13, 1.47, ['#b8451f', '#d9a52c', '#7a4a2a', '#e6dcc2', '#5c6b2c', '#a02a2a'][i % 6], [.17, .2, .15][i % 3])
        for i in range(int((b-a-.2)/.32)): platos(q, a+.22+i*.32, -.16, 1.87, [9, 6, 11][i % 3])
        a = ix+.95; [repisa(q, a, x1-.5, z) for z in (1.45, 1.85)]
        for i in range(int((x1-.5-a-.1)/.3)): barro(q, a+.2+i*.3, -.16, 1.47, [.8, .62, .75, .6][i % 4], ['#a5532f', '#7c3a22'][i % 2]); olla(q, a+.2+i*.3, -.16, 1.87, .125, [.16, .12, .2][i % 3])
        for x, c in ((ix-.82, ['#b3201c', '#8f1a18']), (ix+.82, ['#e0a51e', '#d98a1a'])): aji(q, x, -.07, 2.3, c)
        tablaCorte(q, ix-.5); tablaCorte(q, ix+.55, 'laca:#e8e6df'); [olla(q, x0+1.1+i*.66, -.32, .305, [.2, .17, .19][i % 3], [.28, .22, .3][i % 3]) for i in range(int((x1-x0-1.8)/.66))]
    with lugar(0, y0, 0, 180):   # ventana por donde salen los platos
        a, b = -pase[1]-.02, -pase[0]+.05; b2 = -pase[0]-.0; meson(q, a-.55, b2); [platos(q, a+.25+i*.4, -.3, .9, [3, 2, 4, 2][i % 4], .14, TC[i % 4]) for i in range(int((b2-a-.2)/.4))]; olla(q, a-.3, -.3, .9, .14, .2)
def lavado(x, y0, y1, h, q='lavado'):   # tres pozas contra la pared de afuera
    with lugar(x, (y0+y1)/2, 0, 90):
        l = (y1-y0)/2; meson(q, -l, l); [pila(q, d*(l-.62)) for d in (-1, 0, 1)]; repisa(q, -l+.1, l-.1, 1.5); repisa(q, -l+.1, l-.1, 1.95)
        for i in range(int((2*l-.3)/.29)): platos(q, -l+.27+i*.29, -.16, 1.52, [14, 9, 12, 7][i % 4], .125, TC[i % 4]); i % 2 and olla(q, -l+.27+i*.29, -.16, 1.97, .14, .18)
        for i in range(3): cojin(q, 'laca:'+['#c8372e', '#2f6fae', '#c8372e'][i], (-l+.2+i*.95, -.52, .305), (-l+.75+i*.95, -.12, .55), .02, .4)
