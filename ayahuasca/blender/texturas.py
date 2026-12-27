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
def capitone(D, nom, diag):   # rombos con pliegue y botón (respaldos) o cuadros con botones (puffs)
    n = 512; y, x = np.mgrid[:n, :n]/n; a, b = (x+y, x-y) if diag else (x*4, y*4); h = bulto(a, b, 1, 1 if diag else .3)
    da, db = a-np.round(a), b-np.round(b); d = np.hypot(da, db); t = np.arctan2(db, da); r = np.random.default_rng(2); h = h+.07*np.sin(t*7+np.round(a)*2+np.sin(t*3)*1.3)*np.exp(-d/.13)*(1-np.exp(-(d/.05)**2)); h = nd.gaussian_filter(h, 1.6, mode='wrap')
    bo = d < (.042 if diag else .055); h[bo] = h[bo]*.3+.42; normal(h, 24 if diag else 13).save(f'{D}/{nom}_n.png'); c = .3+.7*np.clip(h*1.05, 0, 1)**1.5; c[bo] = .82; c *= 1+.02*r.standard_normal((n, n)); gris(nd.gaussian_filter(c, .6, mode='wrap')).save(f'{D}/{nom}.png')
def azulejo(D):   # mayólica blanca de cocina, 6 x 6
    n = 768; k = 6; y, x = np.mgrid[:n, :n]/n*k; r = np.random.default_rng(9); e = np.minimum(np.minimum(x % 1, 1-x % 1), np.minimum(y % 1, 1-y % 1)); t = r.uniform(.93, 1, (k, k))[y.astype(int), x.astype(int)]
    gris(np.where(e < .018, .62, t*(1-.12*np.exp(-(e-.018)/.02)))).save(D+'/azulejo.png'); normal(np.clip(e/.05, 0, 1)**.6, 5).save(D+'/azulejo_n.png')
def andino(D, nom, cols, sem):
    r = np.random.default_rng(sem); im = Image.new('RGB', (256, 256)); d = ImageDraw.Draw(im); y = 0
    while y < 256:
        c = cols[r.integers(len(cols))]; h = int(r.choice([4, 6, 8, 14, 18])); d.rectangle([0, y, 256, y+h], fill=c)
        if h >= 14:
            c2 = cols[r.integers(len(cols))]; m = y+h/2
            for i in range(17): x = i*16; d.polygon([(x-6, m), (x, y+2), (x+6, m), (x, y+h-2)], outline=c2, fill=c2 if i % 2 else None)
        elif h == 8:
            for i in range(0, 256, 8): d.rectangle([i, y+2, i+3, y+5], fill=cols[r.integers(len(cols))])
        y += h
    a = np.array(im).astype(float); a *= .82+.18*(np.indices((256, 256)).sum(0) % 2)[..., None]; Image.fromarray(a.astype(np.uint8)).save(f'{D}/{nom}.png')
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
    v = np.rot90(w); C = (150, 78, 42)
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
    y, x = np.mgrid[:128, :128]/127; d = np.minimum(np.minimum(x, 1-x), np.minimum(y, 1-y)); gris(.42+.62*np.exp(-d/.09)).save(D+'/marcoLuz.png')
def frascos(W, D):   # recorta 42 frascos de la foto enderezada
    f = W+'/fotos/frascos.png'; o = Image.new('RGB', (7*84, 6*96), (150, 90, 90))
    if os.path.exists(f):
        im = Image.open(f).convert('RGB')
        for r, y in enumerate((112, 180, 247, 314, 380, 441)):
            for c, x in enumerate((388, 452, 505, 560, 614, 672, 723)): x_, y_ = x*1.818, y*1.818; o.paste(im.crop([int(v) for v in (x_-36, y_-42, x_+36, y_+42)]).resize((84, 96), Image.LANCZOS), (c*84, r*96))
    o.save(D+'/frasco.png')
def todo(W):
    D = W+'/propias'; os.makedirs(D, exist_ok=True); w = madera(W); varias(W, D, w); frascos(W, D); capitone(D, 'capitone', True); capitone(D, 'botones', False)
    andino(D, 'andinoR', ['#d8267e', '#f06aa8', '#7a1f5c', '#f2b23a', '#ffffff', '#b01860'], 3); andino(D, 'andinoA', ['#2c6fbe', '#58b7d8', '#7a3f9e', '#e8e4da', '#d85a9a', '#1f3f7a'], 5); andino(D, 'andinoM', ['#c8353a', '#e9b53c', '#2d8a78', '#3b3f8f', '#efe6d2', '#d9548f'], 8)
    azulejo(D); duelas(D, w); puertas(D, w); calado(D, w); roseton(D); flecos(D); f = W+'/fotos/garrafones.json'; licores(D, json.load(open(f)) if os.path.exists(f) else [[200, 90, 60]]*168)
if __name__ == '__main__':
    import sys; todo(sys.argv[1])
