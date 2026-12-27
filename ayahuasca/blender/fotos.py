# Endereza las fotos reales de la casona y saca de ahí las texturas (vitrinas, periódicos, frascos, máscaras, colores de los garrafones).
# Las fotos y lo que sale de ellas NO van al repositorio, que es público.
# Uso: python fotos.py <carpeta con las fotos> <salida>
import sys, os, json, numpy as np
from PIL import Image, ImageOps, ImageFilter, ImageEnhance
from scipy import ndimage as nd
U, O = sys.argv[1]+'/', sys.argv[2]+'/'; os.makedirs(O, exist_ok=True)
F = dict(frascos='508997e2', periodicos='882042c6', vitA='76002e20', vitB='67b0a26f', garrafones='a81547ca', m0='4f8bd4b6', m1='0ce2436f', m2='bd32a55a', m3='f0f7b4a3', m4='709c1e91')
def homo(src, w, h):
    A, b = [], []
    for (x, y), (u, v) in zip([(0, 0), (w, 0), (w, h), (0, h)], src): A += [[x, y, 1, 0, 0, 0, -u*x, -u*y], [0, 0, 0, x, y, 1, -v*x, -v*y]]; b += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(b, float))
def rect(n, q, w, h, e=2):   # q: esquinas en una vista de 2000 px de lado mayor
    im = ImageOps.exif_transpose(Image.open(U+F[n]+'-image.jpg')).convert('RGB'); k = max(im.size)/2000; c = homo([(x*k, y*k) for x, y in q], w*e, h*e)
    return im.transform((w*e, h*e), Image.PERSPECTIVE, tuple(c), Image.BICUBIC).resize((w, h), Image.LANCZOS)
nitida = lambda im: im.filter(ImageFilter.UnsharpMask(2, 60, 2))
# vitrinas: 4 x 6, cada una de la foto donde se ve despejada
A = rect('vitA', [(487, 507), (1497, 512), (1518, 1252), (443, 1247)], 1800, 1300); B = rect('vitB', [(70, 248), (1088, 424), (1086, 1078), (20, 1166)], 1800, 1300)
XA = [(2, 215), (232, 441), (460, 666), (686, 896)]; YA = [(6, 96), (112, 206), (223, 317), (334, 427), (444, 538), (554, 648)]; o = Image.new('RGB', (4*448, 6*192))
XB = [(3, 226), (238, 463), (473, 689), (706, 896)]; YB = {(0, 1): (10, 101), (0, 2): (16, 111), (5, 0): (553, 647), (5, 3): (546, 634)}
for r in range(6):
    for c in range(4):
        im, x, y = (B, XB[c], YB[r, c]) if (r, c) in YB else (A, XA[c], YA[r]); o.paste(im.crop([v*2 for v in (x[0], y[0], x[1], y[1])]).resize((448, 192), Image.LANCZOS), (c*448, r*192))
nitida(o).save(O+'vitrinas.png')
# periódicos: 13 x 5, sin la butaca que tapa la fila de abajo
p = rect('periodicos', [(497, 365), (1495, 283), (1508, 1118), (487, 1062)], 1820, 1300); a = np.array(p); h = 260
a[4*h:, 880:1480] = a[3*h:4*h, 880:1480]; a[4*h:, :90] = a[3*h:4*h, :90]; nitida(Image.fromarray(a)).save(O+'periodicos.png')
# frascos con telas: la butaca azul tapa dos filas
f = np.array(rect('frascos', [(305, 32), (1246, 150), (1258, 890), (330, 905)], 1800, 1300)); f[940:1240, 400:930] = f[380:680, 400:930]; nitida(Image.fromarray(f)).save(O+'frascos.png')
# garrafones: un color por botella
g = np.array(rect('garrafones', [(527, 470), (1466, 472), (1470, 1082), (524, 1082)], 1800, 1300)).astype(float); gx = [20, 57, 95, 131, 162]+[218, 250, 284, 319, 353, 387, 421]+[473, 508, 542, 577, 611, 646, 681]+[734, 769, 803, 839, 875]; gy = [65, 160, 253, 347, 440, 533, 625]; cols = []
for r, y in enumerate(gy):
    for c, x in enumerate(gx):
        if r > 4 and c < 5: q = cols[(r-4)*24+(c*3+r) % 5]
        else: z = g[max(0, y*2-26):y*2+10, max(0, x*2-12):x*2+12].reshape(-1, 3); q = [int(v) for v in np.median(z, 0)]
        cols.append(q)
json.dump(cols, open(O+'garrafones.json', 'w'))
# máscaras: se recortan del muro negro y se les da volumen con la silueta
Q = dict(m0=[(193, 365), (1320, 375), (1383, 1838), (80, 1828)], m1=[(243, 325), (1198, 320), (1218, 1490), (232, 1495)], m2=[(268, 288), (1222, 295), (1340, 1668), (163, 1675)], m3=[(283, 403), (1097, 408), (1137, 1365), (246, 1373)], m4=[(160, 305), (1160, 350), (1222, 1520), (100, 1545)])
for n, q in Q.items():
    im = rect(n, q, 800, 1000); a = np.array(im).astype(float); mx, mn = a.max(2), a.min(2); s = (mx-mn); m = (s > 46) | (mx > 128); yy, xx = np.mgrid[:1000, :800]; dentro = (xx > 78) & (xx < 722) & (yy > (5 if n == 'm2' else 78)) & (yy < 922); m &= dentro
    if n == 'm2': m &= ~((yy < 60) & ((xx < 300) | (xx > 480)))
    m = nd.binary_opening(m, iterations=1); m = nd.binary_closing(m, iterations=9); m = nd.binary_fill_holes(m); L, k = nd.label(m); t = nd.sum(m, L, range(1, k+1)); m = np.isin(L, 1+np.where(t > 420)[0]); m[752:] &= n != 'm2'; m = nd.binary_erosion(m, iterations=1)
    al = nd.gaussian_filter(m.astype(float), 1.1); d = nd.distance_transform_edt(m); d = np.sqrt(np.clip(d/95, 0, 1)); d = nd.gaussian_filter(d, 7)*.75+nd.gaussian_filter(mx/255*m, 4)*.25
    bb = [int(v) for v in (np.where(m.any(0))[0][[0, -1]].tolist()+np.where(m.any(1))[0][[0, -1]].tolist())]
    rgb = np.array(nitida(ImageEnhance.Color(im).enhance(1.1))); idx = nd.distance_transform_edt(~m, return_distances=False, return_indices=True); rgb = rgb[idx[0], idx[1]]
    Image.fromarray(np.dstack([rgb, np.round(al*255).astype(np.uint8)])).save(O+n+'.png'); np.save(O+n+'.npy', (d*m)[::8, ::8].astype(np.float32)); json.dump(bb, open(O+n+'.json', 'w')); print(n, bb, round(float(m.mean()), 3))
# la sexta no tiene foto: se usa una copia de la morada, volteada y con otros colores, hasta tener la real
im = Image.open(O+'m1.png'); h, sa, v = ImageOps.mirror(im.convert('RGB')).convert('HSV').split(); h = h.point(lambda x: (x+110) % 256); Image.merge('RGBA', (*Image.merge('HSV', (h, sa, v)).convert('RGB').split(), ImageOps.mirror(im.split()[3]))).save(O+'m5.png'); np.save(O+'m5.npy', np.load(O+'m1.npy')[:, ::-1])
