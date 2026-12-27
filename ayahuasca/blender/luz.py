# Limpia el grano del mapa de luz y lo guarda en 8 bits (misma curva que la luz por vértice). Uso: python blender/luz.py <salida>
import sys, numpy as np
from PIL import Image
d = sys.argv[1]; KL = 5.0; a = np.load(d+'/lm.npy'); L, al = a[..., :3], (a[..., 3] > 0).astype(np.float32)
g = np.log1p(L*8)                                  # filtro bilateral: suaviza el grano sin borrar sombras
for paso, sig in ((1, .22), (2, .14), (3, .1)):
    num, den = g*al[..., None], al.copy()
    for dy in (-paso, 0, paso):
        for dx in (-paso, 0, paso):
            if not (dx or dy): continue
            v = np.roll(g, (dy, dx), (0, 1)); w = np.roll(al, (dy, dx), (0, 1))*np.exp(-((v-g)**2).sum(-1)/(2*sig*sig))*.8; num += v*w[..., None]; den += w
    g = np.where(al[..., None] > 0, num/np.maximum(den, 1e-6)[..., None], g)
L = np.expm1(g)/8; ent = np.random.default_rng(1).uniform(-.5, .5, L.shape[:2]+(1,))
im = np.clip(np.clip(L/KL, 0, 1)**(1/2.2)*255+ent, 0, 255).round().astype(np.uint8)[::-1]
Image.fromarray(im).save(d+'/lm.webp', quality=88, method=6); print('mapa', im.shape, 'cubierto', round(float(al.mean()), 2), 'máx', round(float(L.max()), 1))
