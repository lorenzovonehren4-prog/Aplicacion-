# Materiales dibujados a partir de lo que se ve en las fotos: capitoné, tejido andino, baranda calada, puertas, duelas, flecos y licores.
import os, json, colorsys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
def normal(h, f):
    gx = (np.roll(h, -1, 1)-np.roll(h, 1, 1))*f; gy = (np.roll(h, -1, 0)-np.roll(h, 1, 0))*f; n = np.dstack([-gx, gy, np.ones_like(h)]); n /= np.linalg.norm(n, axis=2, keepdims=True); return Image.fromarray(np.round((n*.5+.5)*255).astype(np.uint8))
def gris(a): return Image.fromarray(np.round(np.clip(a, 0, 1)*255).astype(np.uint8)).convert('RGB')
def bulto(a, b, hondo=1, linea=1):   # forma del acolchado: (a, b) enteros = botón; las líneas a o b enteras son los pliegues. 0 hondo … 1 lomo
    fa, fb = np.abs(a-np.round(a)), np.abs(b-np.round(b)); d = np.hypot(fa, fb); e = np.minimum(fa, fb); lomo = (np.sin(np.pi*a)**2*np.sin(np.pi*b)**2)**.3
    return np.clip(.5+.5*lomo-linea*.2*np.exp(-e/.045)*(.4+.6*np.exp(-d/.2))-hondo*.36*np.exp(-(d/.12)**1.3), 0, 1)
def capitone(D, nom, diag=True):   # rombos con pliegue y botón (respaldos)
    n = 512; y, x = np.mgrid[:n, :n]/n; a, b = (x+y, x-y) if diag else (x*4, y*4); h = bulto(a, b, 1, .7 if diag else .3)
    da, db = a-np.round(a), b-np.round(b); d = np.hypot(da, db); t = np.arctan2(db, da); r = np.random.default_rng(2); h = h+.07*np.sin(t*7+np.round(a)*2+np.sin(t*3)*1.3)*np.exp(-d/.13)*(1-np.exp(-(d/.05)**2)); h = nd.gaussian_filter(h, 1.6, mode='wrap')
    bo = d < (.042 if diag else .055); h[bo] = h[bo]*.3+.42; normal(h, 24 if diag else 13).save(f'{D}/{nom}_n.png'); c = .46+.54*np.clip(h*1.05, 0, 1)**1.5; c[bo] = .8; c *= 1+.02*r.standard_normal((n, n)); gris(nd.gaussian_filter(c, .6, mode='wrap')).save(f'{D}/{nom}.png')
def azulejo(D):   # mayólica blanca de cocina, 6 x 6
    n = 768; k = 6; y, x = np.mgrid[:n, :n]/n*k; r = np.random.default_rng(9); e = np.minimum(np.minimum(x % 1, 1-x % 1), np.minimum(y % 1, 1-y % 1)); t = r.uniform(.93, 1, (k, k))[y.astype(int), x.astype(int)]
    gris(np.where(e < .018, .62, t*(1-.12*np.exp(-(e-.018)/.02)))).save(D+'/azulejo.png'); normal(np.clip(e/.05, 0, 1)**.6, 5).save(D+'/azulejo_n.png')
def mechado(D):   # tapa de los puffs de terciopelo: nueve botones hundidos y pliegues suaves entre ellos
    n = 512; y, x = np.mgrid[:n, :n]/(n-1); a, b = (x-.5)/.27, (y-.5)/.27; h = alto_mechado(a, b); r = np.random.default_rng(6); d = np.hypot(a-np.clip(np.round(a), -1, 1), b-np.clip(np.round(b), -1, 1)); t = np.arctan2(b-np.clip(np.round(b), -1, 1), a-np.clip(np.round(a), -1, 1))
    h = h+.05*np.sin(t*6+np.round(a)*2+np.round(b))*np.exp(-d/.16)*(1-np.exp(-(d/.06)**2)); normal(nd.gaussian_filter(h, 2), 9).save(D+'/mechado_n.png'); c = (.5+.5*np.clip(h, 0, 1)**1.1)*pelo(n, 6); c[d < .05] = .72; gris(nd.gaussian_filter(c, .7)).save(D+'/mechado.png')
def alto_mechado(a, b):   # 0 en el botón … 1 en el lomo; también da la forma de la malla
    fa, fb = a-np.clip(np.round(a), -1, 1), b-np.clip(np.round(b), -1, 1); d = np.hypot(fa, fb); bor = np.clip((1.62-np.maximum(np.abs(a), np.abs(b)))/.5, 0, 1); pl = np.exp(-(np.minimum(np.abs(fa), np.abs(fb))/.07)**2)*.2*bor*np.exp(-d/.45)*1.5
    return np.clip(1-.8*np.exp(-(d/.2)**1.5)-pl, 0, 1)
def pelo(n, sem):   # el terciopelo se ve más claro o más oscuro según cómo quedó peinado
    r = np.random.default_rng(sem); g = lambda s: (lambda q: q/(q.std()+1e-9))(nd.gaussian_filter(r.standard_normal((n, n)), s, mode='wrap')); m = np.tanh(g((26, 40))*1.1)*.055+g((9, 5))*.02+g(.8)*.018; return np.clip(.9+m, .6, 1)
def andino(D, nom, tiras, sem=1):   # tejido andino: tiras finas con grecas de hilo. Cada tira: (tipo, alto, fondo, hilo)
    r = np.random.default_rng(sem); n = 512; o = np.zeros((n, n, 3)); y = i = 0; H = lambda c: np.array([int(c[k:k+2], 16) for k in (1, 3, 5)], float)
    x = np.arange(n)
    while y < n:
        t, h, a, b = tiras[i % len(tiras)]; i += 1; h = min(h, n-y); v = np.arange(h)[:, None]; A, B = H(a), H(b); X = x[None, :]
        if t == 'l': m = np.zeros((h, n), bool)
        elif t == 'p': m = ((X//8) % 2 == 0) & (v >= 2) & (v < h-2)                              # puntadas
        elif t == 'd': m = (((X+v//3*0) % 16) < 9) & (v >= 1) & (v < h-1) & ((X//16+0*v) % 2 == 0) | ((X % 16 > 5) & (X % 16 < 10) & (np.abs(v-h/2) < 1.5))
        else: k = np.abs((X % 24)-12)/12*h; m = np.abs(v-k) < 2.6                                    # zigzag
        o[y:y+h] = np.where(m[..., None], B, A); y += h
    hilo = .8+.2*(((x[None, :]//2+np.arange(n)[:, None]//2) % 2)); o *= hilo[..., None]*(1+.03*r.standard_normal((n, n)))[..., None]; Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)).save(f'{D}/{nom}.png')
def madera(W): return np.array(Image.open(W+'/texturas/dark_wood_diff.jpg').convert('L').resize((1024, 1024))).astype(float)/255
def duelas(D, w):
    r = np.random.default_rng(4); n = 1024; o = np.zeros((n, n)); k = 16; p = n//k
    for i in range(k):
        cort = [0]+sorted(r.integers(100, 924, 1).tolist())+[n]
        for a, b in zip(cort, cort[1:]):
            s = np.roll(w, (r.integers(n), r.integers(n)), (0, 1))[:p, :b-a]; s = (s-s.mean())/(s.std()+1e-6)*.09+.62+r.uniform(-.09, .09); o[i*p:(i+1)*p, a:b] = s; o[i*p:(i+1)*p, a:a+2] *= .6
        o[i*p:i*p+2] *= .5
    gris(o).save(D+'/duelas.png'); h = np.ones((n, n)); h[np.arange(n) % p < 3] = 0; normal(nd.gaussian_filter(h, 2.2, mode='wrap')+nd.gaussian_filter(np.random.default_rng(5).standard_normal((n, n)), (14, 60), mode='wrap')*1.2, .45).save(D+'/duelas_n.png')
def tinte(w, c, k=.5): g = (w-w.mean())/(w.std()+1e-6)*.12*k+1; return np.clip(g[..., None]*np.array(c)/255, 0, 1)
def puertas(D, w):
    v = np.rot90(w); C = (112, 58, 34)
    def base(W_, H_): return Image.fromarray((tinte(np.tile(v, (H_//1024+1, 1))[:H_, :W_], C)*255).astype(np.uint8))
    def marco(im, b, dentro=True):   # panel en relieve con filete oscuro, como en las fotos
        d = ImageDraw.Draw(im); x0, y0, x1, y1 = b
        for i, c in enumerate(((58, 26, 14), (40, 17, 10), (40, 17, 10), (96, 46, 24), (190, 108, 62), (60, 28, 15))): d.rectangle([x0+i*2, y0+i*2, x1-i*2, y1-i*2], outline=c, width=2)
    im = base(144, 1200)
    for y0, y1 in ((20, 170), (190, 640), (660, 760), (780, 1180)): marco(im, (22, y0, 122, y1))
    im.save(D+'/hojaPuerta.png')
    def huecos(im, bs, r, nom):
        a = Image.new('L', im.size, 255); d = ImageDraw.Draw(a); e = ImageDraw.Draw(im)
        for b in bs: e.rounded_rectangle([b[0]-5, b[1]-5, b[2]+5, b[3]+5], r+5, outline=(70, 33, 18), width=4); d.rounded_rectangle(b, r, fill=0)
        im.putalpha(a); im.save(D+'/'+nom+'.png')
    im = base(148, 940); marco(im, (24, 660, 124, 900)); huecos(im, [(24, 26, 124, 320), (24, 350, 124, 640)], 26, 'hojaVidrio')
    im = base(500, 290); a = Image.new('L', im.size, 255); d = ImageDraw.Draw(a); e = ImageDraw.Draw(im); y = lambda x: 26+((x-250)/250)**2*62
    for i in range(4):
        x0, x1 = 20+i*117, 20+i*117+108; p = [(x0+8, 262), (x0, 250), (x0, y(x0)+14), (x0+12, y(x0+12)+2)]+[(x, y(x)) for x in range(x0+16, x1-14, 6)]+[(x1-12, y(x1-12)+2), (x1, y(x1)+14), (x1, 250), (x1-8, 262)]; e.line(p+[p[0]], fill=(70, 33, 18), width=9); d.polygon(p, fill=0)
    im.putalpha(a); im.save(D+'/montante.png')
def calado(D, w):   # baranda de madera calada: tréboles, gotas y arcos
    k = 256; im = Image.fromarray((tinte(w[:k*2, :k], (92, 48, 30))*255).astype(np.uint8)); a = Image.new('L', (k, k*2), 255); d = ImageDraw.Draw(a); c = k//2
    def treb(x, y, r):
        for dx, dy in ((0, -r), (-r, r*.5), (r, r*.5)): d.ellipse([x+dx-r*.9, y+dy-r*.9, x+dx+r*.9, y+dy+r*.9], fill=0)
    def gota(x, y, r, s): d.ellipse([x-r, y-r, x+r, y+r], fill=0); d.polygon([(x-r*.8, y-s*r*.4), (x+r*.8, y-s*r*.4), (x, y-s*r*2.6)], fill=0)
    for x in (0, k): treb(x, 60, 17); gota(x, 330, 27, 1); treb(x, 452, 17)
    gota(c, 118, 30, 1); d.polygon([(c-34, 262), (c, 216), (c+34, 262), (c+34, 316), (c, 362), (c-34, 316)], fill=0); treb(c, 430, 15)
    for s in (-1, 1): d.arc([c+s*64-40, 90, c+s*64+40, 210], 200 if s > 0 else 270, 270 if s > 0 else 340, fill=0, width=13); d.ellipse([c+s*70-13, 196, c+s*70+13, 236], fill=0); d.ellipse([c+s*66-11, 392, c+s*66+11, 420], fill=0)
    im.putalpha(a); im.save(D+'/calado.png')
def roseton(D):
    n = 256; im = Image.new('RGB', (n, n), (54, 27, 17)); a = Image.new('L', (n, n), 255); d = ImageDraw.Draw(a); c = n/2; d.ellipse([10, 10, n-10, n-10], fill=0)
    for i in range(10):
        g = i*np.pi/5; d.line([(c, c), (c+np.cos(g)*122, c+np.sin(g)*122)], fill=255, width=6); g += np.pi/10; x, y = c+np.cos(g)*84, c+np.sin(g)*84; d.arc([x-31, y-31, x+31, y+31], np.degrees(g)-95, np.degrees(g)+95, fill=255, width=6)
    d.ellipse([c-15, c-15, c+15, c+15], fill=255); im.putalpha(a); im.save(D+'/roseton.png')
def flecos(D):   # tono según la vuelta alrededor de la barra; más claro arriba, junto a la luz
    w, h = 512, 64; o = np.zeros((h, w, 3)); ton = [(0, .72), (.1, .6), (.24, .5), (.38, .33), (.5, .16), (.64, .09), (.78, .01), (.9, -.08), (1, -.2)]
    for x in range(w):
        t = np.interp(x/w, [a for a, _ in ton], [b for _, b in ton]) % 1
        for y in range(h): v = y/h; c = np.array(colorsys.hsv_to_rgb(t, .9-.5*np.exp(-v*9), 1)); o[y, x] = c*(1.0*np.exp(-v*1.5)+.16)
    Image.fromarray((np.clip(o, 0, 1)*255).astype(np.uint8)).save(D+'/flecos.png')
def licores(D, cols):   # una celda por garrafón: líquido a contraluz, cuello de vidrio
    cw, ch = 40, 72; im = np.zeros((7*ch, 24*cw, 3)); x = (np.arange(cw)+.5)/cw*2-1; bor = np.clip(1-np.abs(x)**6, 0, 1)
    for i, c in enumerate(cols):
        c = np.array(c)/255; r, k = divmod(i, 24); cel = np.zeros((ch, cw, 3))
        for y in range(ch):
            z = 1-y/ch
            if z > .74: f = np.outer(.55+.4*bor, np.array([1, 1, .97])); f[np.abs(x) > .82] *= .5
            else: k1 = .62+.5*bor*(1-.25*np.abs(x)); f = np.outer(k1*(.72+.4*z), c**1.15); f += np.outer(np.exp(-((x+.55)/.09)**2)*.25, [1, 1, 1])
            if .72 < z < .75: f *= .7
            if z < .05: f *= .45
            cel[y] = f
        im[r*ch:(r+1)*ch, k*cw:(k+1)*cw] = cel
    Image.fromarray((np.clip(im, 0, 1)*255).astype(np.uint8)).save(D+'/licores.png')
def varias(W, D, w):   # veta neutra para teñir, muro con mota suave y la luz de los marcos
    gris((w-w.mean())/(w.std()+1e-6)*.07+.84).resize((512, 512), Image.LANCZOS).save(D+'/veta.png'); m = np.array(Image.open(W+'/texturas/painted_plaster_wall_diff.jpg').convert('L').resize((512, 512))).astype(float); gris((m-m.mean())/(m.std()+1e-6)*.025+.93).save(D+'/muro.png')
    y, x = np.mgrid[:128, :128]/127; s = lambda k: sum(np.exp(-d/k) for d in (x, 1-x, y, 1-y)); gris(np.clip(.34+.66*(1-np.exp(-1.0*s(.085)-1.3*s(.025))), 0, 1)).save(D+'/marcoLuz.png')
def frascos(W, D):   # recorta 42 frascos de la foto enderezada
    f = W+'/fotos/frascos.png'; o = Image.new('RGB', (7*84, 6*96), (150, 90, 90))
    if os.path.exists(f):
        im = Image.open(f).convert('RGB')
        for r, y in enumerate((112, 180, 247, 314, 380, 441)):
            for c, x in enumerate((388, 452, 505, 560, 614, 672, 723)): x_, y_ = x*1.818, y*1.818; o.paste(im.crop([int(v) for v in (x_-36, y_-42, x_+36, y_+42)]).resize((84, 96), Image.LANCZOS), (c*84, r*96))
    o.save(D+'/frasco.png')
def todo(W):
    D = W+'/propias'; os.makedirs(D, exist_ok=True); w = madera(W); varias(W, D, w); frascos(W, D); capitone(D, 'capitone'); mechado(D); gris(pelo(512, 3)).save(D+'/terciopelo.png'); i, j = np.mgrid[:512, :512]; gris((.75+.25*pelo(512, 8))*(.86+.09*np.sin(i*2*np.pi/6)*np.sign(np.sin(j*2*np.pi/12))+.05*np.sin(j*2*np.pi/6))).save(D+'/lino.png')
    A, L, C, Y, M, R, K, T, O = '#2a4a9c', '#9c8cc0', '#ece4d4', '#dcc548', '#7a3a78', '#c8385a', '#22284e', '#3f8f9c', '#d9792c'
    andino(D, 'andinoM', [('p', 14, A, C), ('l', 5, Y, Y), ('d', 14, L, M), ('l', 4, C, C), ('p', 12, M, C), ('l', 5, A, A), ('p', 14, L, R), ('l', 4, Y, Y), ('d', 14, C, A), ('l', 5, R, R), ('p', 12, L, C), ('l', 6, T, T)])
    andino(D, 'andinoA', [('l', 60, '#1c2f6c', K), ('p', 12, A, C), ('l', 5, C, C), ('d', 16, O, C), ('l', 5, A, A), ('p', 14, L, C), ('l', 5, R, R), ('d', 16, C, A), ('l', 5, O, O), ('p', 14, M, C), ('l', 5, C, C), ('d', 16, L, K), ('l', 5, A, A), ('p', 12, O, K), ('l', 5, C, C), ('d', 16, A, Y), ('l', 5, R, R), ('p', 14, C, M), ('l', 5, A, A), ('d', 16, O, C), ('l', 5, C, C), ('p', 14, L, A), ('l', 5, O, O), ('d', 16, C, R), ('l', 5, A, A), ('p', 14, M, Y), ('l', 5, C, C), ('p', 12, A, C), ('l', 160, '#1c2f6c', K)])
    P, F, V, N = '#c9356f', '#e58aa8', '#7c2550', '#3a1a34'
    andino(D, 'andinoR', [('p', 14, P, Y), ('l', 4, N, N), ('d', 14, F, V), ('l', 4, Y, Y), ('p', 14, V, F), ('l', 4, P, P), ('p', 12, P, C), ('l', 4, N, N), ('d', 14, O, V), ('l', 4, F, F), ('p', 14, F, N), ('l', 5, V, V)])
    andino(D, 'andinoN', [('p', 14, '#d2541c', Y), ('l', 4, V, V), ('d', 14, '#b8341f', O), ('l', 4, Y, Y), ('p', 14, O, R), ('l', 5, '#a02a1c', N), ('p', 12, R, Y), ('l', 4, O, O), ('d', 14, '#d2541c', V), ('l', 4, F, F)])
    azulejo(D); duelas(D, w); puertas(D, w); calado(D, w); roseton(D); flecos(D); f = W+'/fotos/garrafones.json'; licores(D, json.load(open(f)) if os.path.exists(f) else [[200, 90, 60]]*168)
if __name__ == '__main__':
    import sys; todo(sys.argv[1])
