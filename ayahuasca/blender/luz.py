# Limpia el grano de la luz horneada (mapa de los muros y luz por vértice de los muebles) y lo guarda. Uso: python blender/luz.py <salida> [fuerza: 1 horneado fino, 2 rápido]
import sys, os, json, shutil, zlib, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, median_filter, binary_dilation, distance_transform_edt
from scipy.spatial import cKDTree
from concurrent.futures import ThreadPoolExecutor
d = sys.argv[1]; F_ = float(sys.argv[2]) if len(sys.argv) > 2 else 1; KL = 5.0; suave = .55 if F_ < 2 else 1
# ---------- mapa de luz ----------
a = np.load(d+'/lm.npy'); L, al = np.maximum(a[..., :3], 0), a[..., 3] > 0; lum = L.mean(-1)
ciego = al & (lum < 2e-4); mal = al & binary_dilation(ciego, iterations=1)   # puntos metidos dentro de un muro: salen negros y ensucian las esquinas
dist, (iy, ix) = distance_transform_edt(~(al & ~mal), return_indices=True); k = mal & (dist < 14); L[k] = L[iy[k], ix[k]]; lum = L.mean(-1); alf = al.astype(np.float32)
me = median_filter(np.where(al, lum, 0), 5); p = (lum > me*1.3+.003) & (me > 0); L *= np.where(p, me/np.maximum(lum, 1e-6), 1)[..., None]   # apaga los puntitos sueltos
def borroso(x, s): w = gaussian_filter(alf, s)+1e-6; return np.stack(list(ThreadPoolExecutor(3).map(lambda c: gaussian_filter(x[..., c]*alf, s)/w, range(3))), -1)
g = np.log(L+.02)
for paso, sg, sig in ((1, 2.2, .45), (2, 2, .4), (4, 1.8, .3), (3, 1.5, .25), (6, 1.5, .2), (2, 1, .2), (1, .8, .2)):   # bilateral guiado: quita el grano sin borrar sombras
    gd = borroso(g, sg*(.7 if F_ < 2 else 1)); num, den = g*alf[..., None]*.6, alf*.6
    for dy in (-paso, 0, paso):
        for dx in (-paso, 0, paso):
            if not (dx or dy): continue
            w = np.roll(alf, (dy, dx), (0, 1))*np.exp(-((np.roll(gd, (dy, dx), (0, 1))-gd)**2).sum(-1)/(2*(sig*suave)**2)); num += np.roll(g, (dy, dx), (0, 1))*w[..., None]; den += w
    g = np.where(al[..., None], num/np.maximum(den, 1e-6)[..., None], g)
L = np.maximum(np.exp(g)-.02, 0); ent = np.random.default_rng(1).uniform(-.5, .5, L.shape[:2]+(1,))
im = np.clip(np.clip(L/KL, 0, 1)**(1/2.2)*255+ent, 0, 255).round().astype(np.uint8)[::-1]; Image.fromarray(im).save(d+'/lm.webp', quality=90, method=6)
# ---------- luz por vértice: promedia con los vecinos que miran hacia el mismo lado ----------
cr = d+'/casa.bin.crudo'; os.path.exists(cr) or shutil.copy(d+'/casa.bin', cr)
c = json.load(open(d+'/casa.json')); b = bytearray(zlib.decompress(open(cr, 'rb').read(), -15)); G = [g for g in c['mallas'] if g['l'] == 'v']; P, N, E = [], [], []
for g in G:
    n = g['n']; P.append(np.frombuffer(b, np.uint16, n*4, g['p']).reshape(-1, 4)[:, :3]/65535*g['es']+g['lo']); N.append(np.frombuffer(b, np.int8, n*4, g['nn']).reshape(-1, 4)[:, :3]/127); E.append((np.frombuffer(b, np.uint8, n*4, g['e']).reshape(-1, 4)[:, :3]/255)**2.2)
P, N, E = map(np.concatenate, (P, N, E)); R = .17 if F_ < 2 else .2; X = np.hstack([P, N*.12])
tapado = E.max(-1) < 2e-5; J = np.flatnonzero(~tapado); dj, ij = cKDTree(X[J]).query(X[tapado], distance_upper_bound=1.2, workers=4); v = dj < 9; E = E.copy(); E[np.flatnonzero(tapado)[v]] = E[J[ij[v]]]   # puntas metidas en un muro: toman la luz del vecino más parecido
D, I = cKDTree(X).query(X, k=28, distance_upper_bound=R, workers=4); ok = I < len(P); I = np.where(ok, I, 0); w = np.exp(-(np.where(ok, D, 9)/(R*.375))**2); F = E
for sg in ((.8, .55, .45) if F_ < 2 else (1, .7, .6)): m = np.log(F.mean(-1)+.004); r = np.exp(-((m[I]-m[:, None])/sg)**2/2)*w; F = (F[I]*r[..., None]).sum(1)/(r.sum(1)+1e-9)[:, None]
E = np.round(np.clip(F, 0, 1)**(1/2.2)*255).astype(np.uint8); k = 0
for g in G: n = g['n']; e = np.zeros((n, 4), np.uint8); e[:, :3] = E[k:k+n]; k += n; b[g['e']:g['e']+n*4] = e.tobytes()
z = zlib.compressobj(9, zlib.DEFLATED, -15); open(d+'/casa.bin', 'wb').write(z.compress(bytes(b))+z.flush()); print('mapa', im.shape, 'esquinas rellenadas', int(mal.sum()), 'puntos', int(p.sum()), 'vértices', len(P), 'tapados', int(tapado.sum()))
