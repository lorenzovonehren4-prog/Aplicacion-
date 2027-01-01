# Busca caras volteadas: lanza rayos desde afuera y cuenta cuántos tocan primero el revés de una cara.
# Uso: python revisa.py <modelos.js>   (sólo importa en modelos de una cara: autos, hitos cerrados, muebles)
import sys, json, base64, math, random
import numpy as np
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
s = open(sys.argv[1]).read(); O = json.loads(s[s.index('{'):s.rindex('}') + 1]); az = random.Random(5); mal = []
for k, m in O.items():
    if k[0] == '_': continue
    b = base64.b64decode(m['b']); n = m['n']; P = np.frombuffer(b, '<u2', n * 4).reshape(-1, 4)[:, :3] / 65535 * np.array(m['e']) + np.array(m['lo'])
    t = '<u2' if n < 65536 else '<u4'; I = np.frombuffer(b, t, m['i'], n * (8 + 4 + 4 + 4)).reshape(-1, 3)
    V = [Vector(p) for p in P]; bv = BVHTree.FromPolygons(V, [tuple(int(a) for a in q) for q in I]); lo, hi = P.min(0), P.max(0); c = Vector((lo + hi) / 2); R = float(np.linalg.norm(hi - lo)) / 2 + .1; toca = rev = 0
    for _ in range(900):
        z = az.uniform(-.1, 1); a = az.uniform(0, math.tau); q = math.sqrt(max(0, 1 - z * z)); o = c + Vector((math.cos(a) * q, z, math.sin(a) * q)) * R * 1.5
        d = (Vector([az.uniform(lo[i], hi[i]) for i in range(3)]) - o).normalized(); r = bv.ray_cast(o, d)
        if r[0] is None: continue
        toca += 1; rev += r[1].dot(d) > 1e-3
    p = rev / max(1, toca)
    if p > .06: mal.append((round(p * 100), k))
mal.sort(reverse=True); print(len(O), 'modelos;', len(mal), 'con caras al revés a la vista:', ' '.join(f'{k}:{p}%' for p, k in mal))
