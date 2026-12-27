# Limpia el grano del mapa de luz y lo guarda en 8 bits (misma curva que la luz por vértice). Uso: python blender/luz.py <salida>
import sys, numpy as np
from PIL import Image
from scipy.ndimage import median_filter
d = sys.argv[1]; KL = 5.0; a = np.load(d+'/lm.npy'); L, al = np.maximum(a[..., :3], 0), (a[..., 3] > 0).astype(np.float32); lum = L.mean(-1)
me = median_filter(np.where(al > 0, lum, 0), 5); k = np.where((lum > me*1.35+.004) & (me > 0), me/np.maximum(lum, 1e-6), 1); L = L*k[..., None]   # apaga los puntitos sueltos
g = np.log(L+.012)                                 # filtro bilateral en logaritmo: suaviza el grano (también en paredes oscuras) sin borrar sombras
for paso, sig in ((1, .42), (2, .3), (1, .25), (3, .2), (1, .18)):
    num, den = g*al[..., None], al.copy()
    for dy in (-paso, 0, paso):
        for dx in (-paso, 0, paso):
            if not (dx or dy): continue
            v = np.roll(g, (dy, dx), (0, 1)); w = np.roll(al, (dy, dx), (0, 1))*np.exp(-((v-g)**2).sum(-1)/(2*sig*sig))*(.85 if dx and dy else 1); num += v*w[..., None]; den += w
    g = np.where(al[..., None] > 0, num/np.maximum(den, 1e-6)[..., None], g)
L = np.maximum(np.exp(g)-.012, 0); ent = np.random.default_rng(1).uniform(-.5, .5, L.shape[:2]+(1,))
im = np.clip(np.clip(L/KL, 0, 1)**(1/2.2)*255+ent, 0, 255).round().astype(np.uint8)[::-1]
Image.fromarray(im).save(d+'/lm.webp', quality=90, method=6); print('mapa', im.shape, 'cubierto', round(float(al.mean()), 2), 'máx', round(float(L.max()), 1), 'puntos', int((k < 1).sum()))
