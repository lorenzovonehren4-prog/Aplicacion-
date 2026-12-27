# Levanta la casona en Blender a partir de plano.json, hornea la luz con Cycles y la exporta para la web.
# Uso: python blender/casa.py <carpeta de trabajo> <salida> [--muestras N] [--mapa N] [--solo-fotos] [--blend]
import bpy, json, math, os, sys, time, zlib, base64
import numpy as np
from mathutils import Vector, Matrix
from mathutils.geometry import tessellate_polygon
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
import texturas
W, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]); A = sys.argv
opc = lambda n, d: type(d)(A[A.index(n)+1]) if n in A else d
MUESTRAS, MAPA = opc('--muestras', 64), opc('--mapa', 2048)
P = json.load(open(AQ+'/../plano.json')); T = P['grosor']; t0 = time.time()
def di(*a): print(f'[{time.time()-t0:6.1f}s]', *a, flush=True)
os.makedirs(W+'/propias', exist_ok=True); os.makedirs(OUT, exist_ok=True); texturas.todo(W+'/propias')
bpy.ops.wm.read_factory_settings(use_empty=True); esc = bpy.context.scene; col = esc.collection
rng = np.random.default_rng(11); rad = math.radians

# ---------- materiales ----------
def lin(h): c = [int(h[i:i+2], 16)/255 for i in (1, 3, 5)]; return [x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c]
tx, pr = W+'/texturas/', W+'/propias/'
M = {  # c color, t textura, n relieve, m metros por repetición, r aspereza, k metal, e emisión
 'crema': dict(c='#eadbbb'), 'rojo': dict(c='#8c2323'), 'azul': dict(c='#2a5f6b'), 'verde': dict(c='#3b5a45'), 'ocre': dict(c='#c4853a'), 'fachada': dict(c='#efe6d3'), 'medianera': dict(c='#c97f55'),
 'zocalo_crema': dict(c='#7c2a2a'), 'zocalo_rojo': dict(c='#4a1417'), 'zocalo_azul': dict(c='#173a44'), 'zocalo_verde': dict(c='#22362b'), 'zocalo_ocre': dict(c='#7a4a1f'), 'cielo': dict(c='#efe4cd', r=.9), 'blanco': dict(c='#f3ecdc', r=.6),
 'losetaA': dict(t=pr+'losetaA.png', m=1.2, r=.28), 'losetaB': dict(t=pr+'losetaB.png', m=1.2, r=.28), 'losetaC': dict(t=pr+'losetaC.png', m=1.2, r=.3),
 'parquet': dict(t=tx+'herringbone_parquet_diff.jpg', n=tx+'herringbone_parquet_nor.jpg', m=1.8, r=.38), 'terracota': dict(t=tx+'patio_tiles_diff.jpg', n=tx+'patio_tiles_nor.jpg', m=2.4, r=.6),
 'empedrado': dict(t=tx+'cobblestone_floor_08_diff.jpg', n=tx+'cobblestone_floor_08_nor.jpg', m=2, r=.7), 'pasto': dict(t=tx+'leafy_grass_diff.jpg', n=tx+'leafy_grass_nor.jpg', m=2.5, r=.95, c='#c9d8a8'),
 'maderaTecho': dict(t=tx+'old_wood_floor_diff.jpg', n=tx+'old_wood_floor_nor.jpg', m=2.2, r=.7), 'madera': dict(t=tx+'dark_wood_diff.jpg', n=tx+'dark_wood_nor.jpg', m=1.2, r=.42, c='#ffd9b8'),
 'marmol': dict(t=tx+'marble_01_diff.jpg', m=1.6, r=.22), 'hierro': dict(c='#17181a', r=.5), 'laton': dict(c='#c79a4b', r=.28, k=1), 'pasamanos': dict(t=tx+'dark_wood_diff.jpg', m=1.2, r=.3, c='#ffd2a8'),
 'telaRoja': dict(c='#7d1a22', r=.95), 'telaVerde': dict(c='#274a42', r=.95), 'telaOro': dict(c='#a8752c', r=.95), 'vidrio': dict(c='#9fb4bd', r=.05, vidrio=1), 'paleta': dict(t=pr+'paleta.png', r=.12), 'hoja': dict(t=pr+'paleta.png', r=.7, doble=1),
 'vitral': dict(t=pr+'vitral.png', e=2.6, doble=1), 'retro': dict(c='#ffb45c', e=1.5), 'foco': dict(c='#ffdca8', e=9), 'ventanaLuz': dict(c='#ffb765', e=.9), 'asfalto': dict(c='#3a3b3f', r=.9), 'vereda': dict(c='#8d8579', r=.9),
 'casa1': dict(c='#b5533c'), 'casa2': dict(c='#3f6f86'), 'casa3': dict(c='#d9a441'), 'casa4': dict(c='#7d8f5b'), 'casa5': dict(c='#b7a28c')}
for i in range(4): M[f'arte{i}'] = dict(t=f'{pr}arte{i}.png', r=.95)
PAL = ['#5b8f2e', '#7fae3f', '#2f5d2a', '#b2185f', '#d63384', '#7a1f12', '#d99a2b', '#3f6b2a', '#e8ddc0', '#1f4d3a', '#a3442a', '#c9b27a', '#3a1d12', '#6b2f5b', '#f0e6c8', '#8f2f2f']
from PIL import Image
im = Image.new('RGB', (128, 8)); [im.paste(c, (i*8, 0, i*8+8, 8)) for i, c in enumerate(PAL)]; im.save(pr+'paleta.png')
pal = lambda i: ((i+.5)/16, .5)
MB = {}
def material(n):
    if n in MB: return MB[n]
    d = M[n]; m = MB[n] = bpy.data.materials.new(n); m['clave'] = str(n); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']
    c = lin(d.get('c', '#ffffff')); b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = d.get('r', .85)
    if 't' in d:
        i = N.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(d['t'], check_existing=True); u = N.new('ShaderNodeUVMap'); u.uv_map = 'uv'; L.new(u.outputs[0], i.inputs[0])
        x = N.new('ShaderNodeVectorMath'); x.operation = 'MULTIPLY'; x.inputs[1].default_value = c; L.new(i.outputs[0], x.inputs[0]); L.new(x.outputs[0], b.inputs['Base Color'])
        if 'e' in d: L.new(x.outputs[0], b.inputs['Emission Color'])
    elif 'e' in d: b.inputs['Emission Color'].default_value = (*c, 1)
    if 'e' in d: b.inputs['Emission Strength'].default_value = d['e']
    return m

# ---------- cuartos ----------
C = [c for c in P['cuartos'] if 'parte' not in c]; IDX = {c['id']: i for i, c in enumerate(C)}
def cuarto(p, tol=.0):
    for c in C:
        x0, y0, x1, y1 = c['caja']; z0, z1 = c['z']
        if c.get('aire'): z1 = 14
        if x0-tol <= p[0] <= x1+tol and y0-tol <= p[1] <= y1+tol and z0-.1 <= p[2] <= z1+.02: return c['id']
    return None

# ---------- lotes de piezas (luz por vértice) ----------
LOTE = {}
def pieza(q, mat, V, F, uv=None, suave=False):
    V = np.asarray(V, float); L = LOTE.setdefault((q, mat), []); L.append((V, F, uv, suave))
def caja(q, mat, a, b, seg=.9):
    a, b = np.minimum(a, b).astype(float), np.maximum(a, b).astype(float)
    for e in range(3):
        u, v = (e+1) % 3, (e+2) % 3; nu, nv = max(1, round((b[u]-a[u])/seg)), max(1, round((b[v]-a[v])/seg))
        for lado in (0, 1):
            V, F = [], []
            for i in range(nu+1):
                for j in range(nv+1): p = [0, 0, 0]; p[e] = (a, b)[lado][e]; p[u] = a[u]+(b[u]-a[u])*i/nu; p[v] = a[v]+(b[v]-a[v])*j/nv; V.append(p)
            for i in range(nu):
                for j in range(nv): k = i*(nv+1)+j; f = [k, k+nv+1, k+nv+2, k+1]; F.append(f if lado else f[::-1])
            pieza(q, mat, V, F)
def torno(q, mat, c, perfil, n=8, uv=None, esc=1, suave=True):
    V, F = [], []
    for r, z in perfil: V += [(c[0]+math.cos(2*math.pi*i/n)*r*esc, c[1]+math.sin(2*math.pi*i/n)*r*esc, c[2]+z*esc) for i in range(n)]
    for k in range(len(perfil)-1): F += [[k*n+i, k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i] for i in range(n)]
    pieza(q, mat, V, F, uv, suave)
def tubo(q, mat, pts, r, n=6, uv=None):
    pts = [Vector(p) for p in pts]; V, F = [], []
    for i, p in enumerate(pts):
        d = (pts[min(i+1, len(pts)-1)]-pts[max(i-1, 0)]).normalized(); a = d.cross(Vector((0, 0, 1)) if abs(d.z) < .95 else Vector((1, 0, 0))).normalized(); b = d.cross(a); rr = r[i] if isinstance(r, (list, tuple)) else r
        V += [p+a*math.cos(2*math.pi*k/n)*rr+b*math.sin(2*math.pi*k/n)*rr for k in range(n)]
    for i in range(len(pts)-1): F += [[i*n+k, (i+1)*n+k, (i+1)*n+(k+1) % n, i*n+(k+1) % n] for k in range(n)]
    pieza(q, mat, [tuple(v) for v in V], F, uv, True)
def moldura(q, mat, a, b, dentro, perfil, z, ini=0, fin=0, paso=.7):
    a, b, d = np.array(a, float), np.array(b, float), np.array(dentro, float); L = np.linalg.norm(b-a); u = (b-a)/L; n = max(1, round(L/paso)); V, F = [], []; k = len(perfil)
    for i in range(n+1):
        for s, h in perfil:
            t = np.clip(L*i/n, ini*s, L-fin*s); p = a+u*t+d*s; V.append((p[0], p[1], z+h))
    der = u[0]*d[1]-u[1]*d[0] > 0
    for i in range(n):
        for j in range(k-1): f = [i*k+j, (i+1)*k+j, (i+1)*k+j+1, i*k+j+1]; F.append(f if not der else f[::-1])
    for f in F:  # caras separadas para aristas nítidas
        pieza(q, mat, [V[x] for x in f], [[0, 1, 2, 3]])
def plano(q, mat, pts, uv=None): pieza(q, mat, pts, [[0, 1, 2, 3]], uv)
def hojas(q, c, R, n, tam, cols, aplana=.8):
    V, F, U = [], [], []
    for i in range(n):
        d = rng.normal(size=3); d /= np.linalg.norm(d); p = np.array(c)+d*np.array([R, R, R*aplana])*rng.uniform(.55, 1)**.5
        a = np.cross(d+rng.normal(size=3)*.6, rng.normal(size=3)); a /= np.linalg.norm(a); b = np.cross(a, d+rng.normal(size=3)*.5); b /= np.linalg.norm(b); s = tam*rng.uniform(.7, 1.3); k = len(V)
        V += [p-a*s*.5, p+b*s*.28+d*s*.1, p+a*s*.5, p-b*s*.28+d*s*.1]; F.append([k, k+1, k+2, k+3]); U += [pal(cols[rng.integers(len(cols))])]*4
    pieza(q, 'hoja', V, F, U)

# ---------- arquitectura (luz en mapa) ----------
ARQ = []  # (tres puntos, normal, material o None)
def tri(a, b, c, n, mat=None):
    a, b, c = Vector(a), Vector(b), Vector(c)
    if (b-a).cross(c-a).dot(Vector(n)) < 0: b, c = c, b
    ARQ.append((a, b, c, Vector(n), mat))
def cuad(p, n, mat=None): tri(p[0], p[1], p[2], n, mat); tri(p[0], p[2], p[3], n, mat)
def contorno(v, extra=0, abajo=0):
    w, h, z = v['w']/2+extra, v['h'], v['z']; f = min(v['w']/2, .85) if v.get('arco') else 0; s = z+h-f
    p = [(-w, z-abajo), (w, z-abajo)]
    if f: p += [(math.cos(i*math.pi/16)*w, s+math.sin(i*math.pi/16)*(f+extra)) for i in range(17)]
    else: p += [(w, z+h+extra), (-w, z+h+extra)]
    return p
def base(m):
    a, b = Vector((*m['de'], 0)), Vector((*m['a'], 0)); L = (b-a).length; u = (b-a)/L; return a, u, Vector((-u.y, u.x, 0)), L
for m in P['muros']:
    a, u, n, L = base(m); z0, z1 = m['z']-.05, m['z']+m['alto']; g = T if m['alto'] > 3 else .22; vs = m.get('vanos', [])
    e = T/2 if m['alto'] > 4 else 0
    cont = [[Vector((-e, z0, 0)), Vector((L+e, z0, 0)), Vector((L+e, z1, 0)), Vector((-e, z1, 0))]]+[[Vector((v['en']+x, y, 0)) for x, y in contorno(v)] for v in vs]
    pts = [p for c in cont for p in c]; al = lambda p, k: a+u*p.x+Vector((0, 0, p.y))+n*(g/2*k)
    for t in tessellate_polygon(cont):
        for k in (1, -1): tri(*[al(pts[i], k) for i in t], n*k)
    for c, v in zip(cont[1:], vs):
        ce = sum((Vector(p) for p in c), Vector())/len(c)
        for i in range(len(c)):
            p, q = c[i], c[(i+1) % len(c)]; me = (p+q)/2; no = ce-me; ed = q-p; no = Vector((-ed.y, ed.x, 0)); no = no if no.dot(ce-me) > 0 else -no
            cuad([al(p, 1), al(q, 1), al(q, -1), al(p, -1)], u*no.x+Vector((0, 0, no.y)), 'jamba' if v['tipo'] != 'ventana' else 'fachada')
    cuad([a-u*e+n*g/2+Vector((0, 0, z1)), a+u*(L+e)+n*g/2+Vector((0, 0, z1)), a+u*(L+e)-n*g/2+Vector((0, 0, z1)), a-u*e-n*g/2+Vector((0, 0, z1))], (0, 0, 1), 'fachada')
def hoz(c, z, n, mat, hueco=None):
    x0, y0, x1, y1 = c; o = [Vector((x0, y0, 0)), Vector((x1, y0, 0)), Vector((x1, y1, 0)), Vector((x0, y1, 0))]; cs = [o]
    if hueco: hx0, hy0, hx1, hy1 = hueco; cs.append([Vector((hx0, hy0, 0)), Vector((hx1, hy0, 0)), Vector((hx1, hy1, 0)), Vector((hx0, hy1, 0))])
    p = [q for k in cs for q in k]
    for t in tessellate_polygon(cs): tri(*[(p[i].x, p[i].y, z) for i in t], (0, 0, n), mat)
for l in P['losas']:
    hoz(l['caja'], l['z'], 1, l['mat'])
    if 'canto' in l:
        x0, y0, x1, y1 = l['caja']; y, s = (y0, -1) if l['cuarto'] == 'jardin' else (y1, 1)
        cuad([(x0, y, l['z']-l['canto']), (x1, y, l['z']-l['canto']), (x1, y, l['z']), (x0, y, l['z'])], (0, s, 0), 'fachada' if s < 0 else 'blanco')
for t in P['techos']:
    hoz(t['caja'], t['z'], -1, t['mat'], t.get('farola')); x0, y0, x1, y1 = t['caja']
    if 'farola' in t:
        a, b, c, d = t['farola']; z = t['z']; h = z+.9
        for p, q, n in (((a, b), (c, b), (0, 1, 0)), ((c, b), (c, d), (-1, 0, 0)), ((c, d), (a, d), (0, -1, 0)), ((a, d), (a, b), (1, 0, 0))): cuad([(*p, z), (*q, z), (*q, h), (*p, h)], n, 'cielo')
        plano('hall', 'vitral', [(a, d, h), (c, d, h), (c, b, h), (a, b, h)], [(0, 0), (1, 0), (1, 1), (0, 1)])
        for i in range(1, 4): caja('hall', 'hierro', (a, b+(d-b)*i/4-.03, h-.06), (c, b+(d-b)*i/4+.03, h-.01))
        for i in range(1, 3): caja('hall', 'hierro', (a+(c-a)*i/3-.03, b, h-.06), (a+(c-a)*i/3+.03, d, h-.01))
    if t.get('vigas'):
        for i in range(int((x1-x0)/1.5)): x = x0+.9+i*1.5; caja(t['cuarto'], 'madera', (x-.09, y0+T/2, t['z']-.2), (x+.09, y1-T/2, t['z']-.004))
# escalera imperial
E1, H1, P1 = 15, 2.55/15, 4.2/15
for i in range(E1):
    y, z = 3.8+i*P1, i*H1; cuad([(-1.25, y, z), (1.25, y, z), (1.25, y, z+H1), (-1.25, y, z+H1)], (0, -1, 0), 'marmol'); cuad([(-1.25, y, z+H1), (1.25, y, z+H1), (1.25, y+P1, z+H1), (-1.25, y+P1, z+H1)], (0, 0, 1), 'marmol')
    for s in (-1, 1): cuad([(s*1.25, y, 0), (s*1.25, y+P1, 0), (s*1.25, y+P1, z+H1), (s*1.25, y, z+H1)], (s, 0, 0), 'blanco')
    plano('hall', 'telaRoja', [(-.75, y-.012, z), (.75, y-.012, z), (.75, y-.012, z+H1+.012), (-.75, y-.012, z+H1+.012)]); plano('hall', 'telaRoja', [(-.75, y-.012, z+H1+.012), (.75, y-.012, z+H1+.012), (.75, y+P1, z+H1+.012), (-.75, y+P1, z+H1+.012)])
    caja('hall', 'laton', (-.8, y+P1-.03, z+H1+.012), (.8, y+P1-.012, z+H1+.03), 9)
cuad([(-1.25, 8, 0), (1.25, 8, 0), (1.25, 8, 2.4), (-1.25, 8, 2.4)], (0, 1, 0), 'blanco'); hoz((-3, 8, 3, 10), 2.55, 1, 'marmol'); hoz((-3, 8, 3, 10), 2.4, -1, 'blanco')
E2, H2, P2 = 13, (4.76-2.55)/13, 3.64/13
for s in (-1, 1):
    for i in range(E2):
        y, z = 8-i*P2, 2.55+i*H2; X = (s*1.25, s*3)
        cuad([(X[0], y, z), (X[1], y, z), (X[1], y, z+H2), (X[0], y, z+H2)], (0, 1, 0), 'marmol'); cuad([(X[0], y, z+H2), (X[1], y, z+H2), (X[1], y-P2, z+H2), (X[0], y-P2, z+H2)], (0, 0, 1), 'marmol')
        cuad([(X[0], y, z-.15), (X[0], y-P2, z+H2-.15), (X[0], y-P2, z+H2), (X[0], y, z+H2)], (-s, 0, 0), 'blanco')
    cuad([(s*1.25, 8, 2.4), (s*3, 8, 2.4), (s*3, 4.36, 4.61), (s*1.25, 4.36, 4.61)], (0, -.5, -.8), 'blanco')
# escalinata de entrada
for i in range(5):
    y, z = -3.4+i*.28, -.75+i*.15; cuad([(-2.6, y, z), (2.6, y, z), (2.6, y, z+.15), (-2.6, y, z+.15)], (0, -1, 0), 'marmol'); cuad([(-2.6, y, z+.15), (2.6, y, z+.15), (2.6, y+.28, z+.15), (-2.6, y+.28, z+.15)], (0, 0, 1), 'marmol')
    for s in (-1, 1): cuad([(s*2.6, y, -.75), (s*2.6, y+.28, -.75), (s*2.6, y+.28, z+.15), (s*2.6, y, z+.15)], (s, 0, 0), 'fachada')

# ---------- balaustres y pasamanos ----------
BAL = [(.055, 0), (.055, .05), (.03, .1), (.026, .16), (.052, .3), (.05, .38), (.024, .56), (.022, .68), (.045, .74), (.045, .8)]
def baranda(q, a, b, mat='madera', paso=.2, sup='pasamanos', h=.82, n=7):
    a, b = Vector(a), Vector(b); L = (b-a).length; k = max(1, round(L/paso))
    for i in range(k): p = a+(b-a)*(i+.5)/k; torno(q, mat, p, [(r, z*h/.8) for r, z in BAL], n)
    pa = [a+(b-a)*i/8 for i in range(9)]; tubo(q, sup, [p+Vector((0, 0, h+.03)) for p in pa], .045, 8)
    for p in (a, b): torno(q, sup, p, [(.075, -.05), (.075, .9), (.09, .92), (.09, .96), (.05, .98), (.075, 1.03), (.05, 1.1), (0, 1.12)], 10)
for s in (-1, 1): baranda('hall', (s*1.2, 3.95, .17), (s*1.2, 7.95, 2.55)); baranda('hall', (s*1.3, 7.85, 2.6), (s*1.3, 4.4, 4.76))
baranda('hall', (-1.2, 4.3, 4.76), (1.2, 4.3, 4.76))
for s in (-1, 1): baranda('jardin', (s*2.7, -1.9, 0), (s*8.7, -1.9, 0), 'blanco', .26, 'blanco'); baranda('jardin', (s*2.45, -1.95, 4.02), (s*2.45, -.25, 4.02), 'blanco', .26, 'blanco', .7)
baranda('jardin', (-2.45, -1.95, 4.02), (2.45, -1.95, 4.02), 'blanco', .26, 'blanco', .7); baranda('jardin', (-8.8, -.02, 9.86), (8.8, -.02, 9.86), 'blanco', .34, 'blanco', .7, 6)

# ---------- molduras, marcos, ventanas, cortinas ----------
CORN = [(0, -.34), (.03, -.34), (.04, -.27), (.09, -.22), (.1, -.13), (.17, -.07), (.2, -.05), (.2, 0)]; ZOC = [(0, .2), (.02, .2), (.035, .16), (.035, 0)]; CHAIR = [(0, .05), (.03, .04), (.03, -.02), (0, -.04)]
def tramos(m, z, L):
    h = sorted((v['en']-v['w']/2-.14, v['en']+v['w']/2+.14) for v in m.get('vanos', []) if v['z'] <= z+.02 and v['z']+v['h'] > z); s, r = 0, []
    for a, b in h: r.append((s, a)); s = b
    return [x for x in r+[(s, L)] if x[1]-x[0] > .05]
for c in C:
    if c.get('aire'): continue
    x0, y0, x1, y1 = c['caja']; g = T/2; q = c['id']; z0, z1 = c['z']; e = [((x0+g, y0+g), (x1-g, y0+g), (0, 1)), ((x1-g, y0+g), (x1-g, y1-g), (-1, 0)), ((x1-g, y1-g), (x0+g, y1-g), (0, -1)), ((x0+g, y1-g), (x0+g, y0+g), (1, 0))]
    for a, b, d in e:
        moldura(q, 'blanco' if q != 'bar' else 'madera', a, b, d, CORN, z1, 1, 1)
        for m in P['muros']:   # zócalo y friso, cortados donde hay puertas
            o, u, n, L = base(m)
            if abs(u.x*d[0]+u.y*d[1]) > .5 or abs((a[0]-o.x)*n.x+(a[1]-o.y)*n.y) > .25: continue
            s0, s1 = sorted(((a[0]-o.x)*u.x+(a[1]-o.y)*u.y, (b[0]-o.x)*u.x+(b[1]-o.y)*u.y))
            for zz, perf, mt in ((z0, ZOC, 'madera'), (z0+1, CHAIR, 'madera' if q != 'hall' else 'blanco')):
                for i, j in tramos(m, zz, L):
                    i, j = max(i, s0), min(j, s1)
                    if j-i > .08:
                        if q == 'hall' and zz > z0 and abs(u.y) > .5: j = min(j, 4)
                        moldura(q, mt, (o.x+u.x*i+n.x*0+d[0]*0+(a[0]-o.x if abs(u.y) > .5 else 0), o.y+u.y*i+(a[1]-o.y if abs(u.x) > .5 else 0)), (o.x+u.x*j+(a[0]-o.x if abs(u.y) > .5 else 0), o.y+u.y*j+(a[1]-o.y if abs(u.x) > .5 else 0)), d, perf, zz)
def rev(q, mat, m, pin, pex, k, prof, desde):
    a, u, n, L = base(m); f = lambda p, d: tuple(a+u*p[0]+Vector((0, 0, p[1]))+n*k*(desde+d))
    for i in range(1, len(pin)-0):
        A0, A1, B0, B1 = pin[i], pin[(i+1) % len(pin)], pex[i], pex[(i+1) % len(pin)]
        if i == len(pin)-1 and pin[0][1] < pin[-1][1]: pass
        for P4 in ([f(A0, prof), f(A1, prof), f(B1, prof), f(B0, prof)], [f(B0, prof), f(B1, prof), f(B1, 0), f(B0, 0)], [f(A0, 0), f(A1, 0), f(A1, prof), f(A0, prof)]):
            w = Vector(P4[1])-Vector(P4[0]); no = w.cross(Vector(P4[2])-Vector(P4[0])); ce = a+u*sum(p[0] for p in pin)/len(pin)+Vector((0, 0, sum(p[1] for p in pin)/len(pin)))
            me = sum((Vector(p) for p in P4), Vector())/4
            ref = n*k if P4[0] == f(A0, prof) and P4[2] == f(B1, prof) else (me-ce if P4[2] == f(B1, 0) else ce-me)
            pieza(q, mat, P4 if no.dot(ref) > 0 else P4[::-1], [[0, 1, 2, 3]])
def cortina(q, x, y, z0, z1, w, mat):
    n, k = 14, 6; V, F = [], []
    for j in range(k+1):
        for i in range(n+1): h = j/k; ap = 1-.45*math.exp(-((h-.38)/.16)**2); V.append((x+(i/n-.5)*w*ap, y+math.sin(i/n*math.pi*7)*.05*(1-.3*h), z0+(z1-z0)*h))
    for j in range(k): F += [[j*(n+1)+i, (j+1)*(n+1)+i, (j+1)*(n+1)+i+1, j*(n+1)+i+1] for i in range(n)]
    pieza(q, mat, V, F, None, True)
for m in P['muros']:
    a, u, n, L = base(m); o = lambda s, d, z: tuple(a+u*s+n*d+Vector((0, 0, z)))
    for v in m.get('vanos', []):
        pin = [(v['en']+x, z) for x, z in contorno(v)]; ex = [(v['en']+x, z) for x, z in contorno(v, .15)]
        for k in (1, -1):
            c = a+u*v['en']+n*k*(T/2+.1)+Vector((0, 0, v['z']+.4)); q = cuarto(c) or ('patio' if c.y > 10 else None)
            if q: rev(q, 'blanco' if q in ('jardin', 'hall', 'patio') else 'madera', m, pin, ex, k, .05, T/2)
        s, w, h, z = v['en'], v['w'], v['h'], v['z']; dentro = cuarto(a+u*s+n*.4+Vector((0, 0, z+.4)))
        if v['tipo'] == 'ventana':
            f = min(w/2, .85); q = 'jardin'; zs = z+h-f
            for x in (-w/2+.03, 0, w/2-.03): caja(q, 'madera', o(s+x-.03, -.03, z), o(s+x+.03, .03, zs+(f if x == 0 else 0)-.02))
            for i in range(4): zz = z+(zs-z)*i/3; caja(q, 'madera', o(s-w/2, -.03, zz-.025), o(s+w/2, .03, zz+.035))
            for i in (1, 3): g = math.pi*i/4; tubo(q, 'madera', [o(s, 0, zs), o(s+math.cos(g)*w/2, 0, zs+math.sin(g)*f)], .022, 4)
            pieza(q, 'vidrio', [o(s+x-v['en'], 0, zz) for x, zz in pin], [list(range(len(pin)))])
            caja(q, 'blanco', o(s-w/2-.2, -.42, z-.12), o(s+w/2+.2, -.16, z))
            if z < 2:
                for i in range(8): x = s-w/2+w*(i+.5)/8; tubo(q, 'hierro', [o(x, -.3, z), o(x, -.3, z+1.9)], .011, 4)
                for zz in (z+.15, z+1, z+1.85): tubo(q, 'hierro', [o(s-w/2, -.3, zz), o(s+w/2, -.3, zz)], .013, 4)
            if v.get('ciega'): plano(q, 'ventanaLuz', [o(s-w/2, .12, z), o(s+w/2, .12, z), o(s+w/2, .12, z+h), o(s-w/2, .12, z+h)])
            elif dentro in ('rojo', 'azul', 'alto'):
                mt = {'rojo': 'telaOro', 'azul': 'telaRoja', 'alto': 'telaVerde'}[dentro]; zb = 0.03 if z < 2 else 4.79
                for k in (-1, 1): cortina(dentro, m['de'][0]+s+k*(w/2+.12), .33, zb, z+h+.22, .5, mt)
                tubo(dentro, 'laton', [o(s-w/2-.45, .33, z+h+.24), o(s+w/2+.45, .33, z+h+.24)], .022, 8)
        elif v['tipo'] == 'vitral': plano('hall', 'vitral', [o(s+w/2, 0, z), o(s-w/2, 0, z), o(s-w/2, 0, z+h), o(s+w/2, 0, z+h)], [(0, 0), (1, 0), (1, 1), (0, 1)])
        elif v['tipo'] == 'cerrada':
            caja('hall', 'madera', o(s-w/2, -.05, z), o(s+w/2, .05, z+h))
            for i in (-1, 1):
                for zz in (.25, 1.35): caja('hall', 'madera', o(s+i*.33-.24, .05, z+zz), o(s+i*.33+.24, .08, z+zz+.85))
        elif v['tipo'] == 'puerta':
            for k in (-1, 1):
                x = s+k*(w/2-.03)-9; caja('hall', 'madera', (x-.035, T/2, .02), (x+.035, T/2+1.02, 2.4))
                for zz in (.2, 1.2): caja('hall', 'madera', (x-k*.035, T/2+.14, zz), (x-k*.06, T/2+.88, zz+.85))
                torno('hall', 'laton', (x-k*.08, T/2+.92, 1.05), [(0, -.04), (.035, 0), (0, .04)], 8)
    if m.get('reja'):
        k = int(L/.15); q = 'jardin'; zt = m['z']+m['alto']
        for i in range(k+1): x = L*i/k; tubo(q, 'hierro', [o(x, 0, zt), o(x, 0, zt+1.35)], .011, 4); torno(q, 'hierro', o(x, 0, zt+1.35), [(.012, 0), (.026, .03), (0, .12)], 4)
        for zz in (.12, 1.2): tubo(q, 'hierro', [o(0, 0, zt+zz), o(L, 0, zt+zz)], .018, 4)
for i in range(19): x = -1.35+2.7*i/18; tubo('jardin', 'hierro', [(x, -10, -.7), (x, -10, 1.3+.35*math.sin(math.pi*i/18))], .014, 4)
for z in (-.6, .3, 1.15): tubo('jardin', 'hierro', [(-1.38, -10, z), (1.38, -10, z)], .02, 4)
for s in (-1, 1): caja('jardin', 'fachada', (s*1.4, -10.2, -.75), (s*1.8, -9.8, 1.5)); torno('jardin', 'blanco', (s*1.6, -10, 1.5), [(.26, 0), (.26, .06), (.08, .1), (.17, .26), (.12, .42), (0, .48)], 12)

# ---------- fachada y pórtico ----------
FCOR = [(0, -.3), (.08, -.28), (.1, -.18), (.22, -.12), (.26, -.05), (.3, 0), (0, .04)]
for z in (4.62, 9.86): moldura('jardin', 'blanco', (-9.18, -.18), (9.18, -.18), (0, -1), FCOR, z)
moldura('jardin', 'blanco', (-9.18, -.18), (9.18, -.18), (0, -1), [(0, .1), (.06, .08), (.06, 0)], 5.1)
for x in (-8.85, -3, 3, 8.85):
    for a, b in ((0, 4.32), (5.2, 9.55)):
        caja('jardin', 'blanco', (x-.24, -.3, a), (x+.24, -.17, b)); caja('jardin', 'blanco', (x-.3, -.35, a), (x+.3, -.17, a+.3)); caja('jardin', 'blanco', (x-.3, -.35, b-.22), (x+.3, -.17, b))
COL = [(.24, 0), (.24, .1), (.19, .16), (.17, .24), (.17, 1.4), (.145, 3.2), (.16, 3.25), (.15, 3.3), (.21, 3.42), (.23, 3.44), (.23, 3.52)]
for x in (-2.35, -1.55, 1.55, 2.35): torno('jardin', 'blanco', (x, -1.8, 0), COL, 16)
caja('jardin', 'blanco', (-2.7, -2.1, 3.52), (2.7, -.18, 4)); caja('jardin', 'blanco', (-2.82, -2.22, 3.9), (2.82, -.18, 4.02))
for x in (-6, 0, 6): caja('patio', 'blanco', (x-9.3+9, 17.18, 3.95), (x+.3, 17.3, 4.25))
moldura('patio', 'blanco', (9.18, 17.18), (-9.18, 17.18), (0, 1), FCOR, 5.1)
for a, b, d in (((-8.82, 27.82), (-8.82, 17.2), (1, 0)), ((8.82, 27.82), (8.82, 17.2), (-1, 0)), ((-8.82, 27.82), (8.82, 27.82), (0, -1))): moldura('patio', 'terracota', a, b, d, [(-.4, .12), (.12, .02), (.12, -.06), (0, -.06)], 3.62)
# calle y casas de enfrente (escenografía)
caja('jardin', 'vereda', (-16, -12.2, -.95), (16, -10.12, -.78), 2); caja('jardin', 'asfalto', (-16, -20, -1.05), (16, -12.2, -.9), 2); caja('jardin', 'vereda', (-16, -21.5, -.95), (16, -20, -.78), 2)
x = -16
for i, (w, h) in enumerate(((5.5, 5.4), (6, 7.6), (5, 4.8), (6.5, 6.9), (5, 5.6), (4, 7.4))):
    q = f'casa{i % 5+1}'; caja('jardin', q, (x, -24, -.9), (x+w-.05, -21.5, h), 1.5); caja('jardin', 'blanco', (x-.05, -21.6, h-.3), (x+w, -21.3, h), 2)
    for k in range(int(w//1.8)):
        for z in ([.2, 3.5] if h > 5 else [.2]):
            xx = x+1+k*1.8; caja('jardin', 'blanco', (xx-.55, -21.52, z-.1), (xx+.55, -21.42, z+2.2)); mt = 'ventanaLuz' if rng.random() < .45 else 'hierro'; caja('jardin', mt, (xx-.43, -21.46, z), (xx+.43, -21.39, z+2.08), 3)
    x += w

# ---------- barra ----------
caja('bar', 'madera', (-6.9, 11.5, 0), (-6.42, 16.3, 1.04), .5); caja('bar', 'marmol', (-7.02, 11.38, 1.04), (-6.26, 16.42, 1.1), .5); caja('bar', 'madera', (-9, 11.5, 0), (-8.2, 16.3, .92), .5); caja('bar', 'marmol', (-9, 11.45, .92), (-8.15, 16.35, .96), .5)
for i in range(7): y = 11.6+i*.765; caja('bar', 'madera', (-6.42, y-.04, .05), (-6.37, y+.04, 1.0), .5)
for i in range(6): y = 11.6+i*.765; caja('bar', 'madera', (-6.42, y+.12, .2), (-6.39, y+.645, .88), .4)
tubo('bar', 'laton', [(-6.22, 11.5+i*.48, .2) for i in range(11)], .025, 8)
for i in range(6): y = 11.6+i*.93; tubo('bar', 'laton', [(-6.42, y, .2), (-6.22, y, .2)], .015, 6)
plano('bar', 'retro', [(-8.79, 11.7, 1.02), (-8.79, 16.1, 1.02), (-8.79, 16.1, 3.1), (-8.79, 11.7, 3.1)])
for y in (11.6, 13.1, 14.65, 16.15): caja('bar', 'madera', (-8.82, y-.06, .96), (-8.42, y+.06, 3.3), .5)
for z in (1.52, 2.05, 2.58, 3.16): caja('bar', 'madera', (-8.82, 11.6, z-.03), (-8.44, 16.15, z), .5)
caja('bar', 'madera', (-8.82, 11.5, 3.3), (-8.34, 16.25, 3.52), .5)
BOT = [(0, 0), (.036, 0), (.038, .02), (.038, .17), (.03, .21), (.013, .25), (.012, .31), (.016, .312), (.016, .33), (0, .33)]; FRA = [(0, 0), (.085, 0), (.095, .03), (.095, .24), (.07, .28), (.07, .3), (.078, .3), (.078, .34), (0, .35)]
for z in (.96, 1.52, 2.05, 2.58):
    y = 11.78
    while y < 16:
        if min(abs(y-k) for k in (13.1, 14.65)) > .13:
            if z in (.96, 2.05): torno('bar', 'paleta', (-8.6, y, z), FRA, 10, pal([5, 6, 10, 7, 13, 11, 15][rng.integers(7)]))
            else: torno('bar', 'paleta', (-8.6+rng.uniform(-.04, .04), y, z), BOT, 8, pal([9, 12, 6, 11, 5, 14, 9][rng.integers(7)]), rng.uniform(.85, 1.08))
        y += .24 if z in (.96, 2.05) else .105
for y in (12.5, 13.4, 14.2, 15.1): torno('bar', 'paleta', (-6.5+rng.uniform(-.1, .1), y, 1.1), [(0, .004), (.034, .004), (.03, .01), (.04, .1), (.036, .1), (.03, .06), (0, .06)], 10, pal([6, 14, 5, 10][rng.integers(4)]))

# ---------- muebles ----------
AS = {}
RED = {'Chandelier_03': .16, 'dining_chair_02': .2, 'bar_chair_round_01': .12, 'marble_bust_01': .2, 'ornate_mirror_01': .18, 'chinese_cabinet': .35, 'lantern_chandelier_01': .2, 'ArmChair_01': .55, 'Sofa_01': .7, 'GreenChair_01': .55, 'Ottoman_01': .4, 'coffee_table_round_01': .5, 'round_wooden_table_02': .18, 'planter_pot_clay': .12, 'side_table_01': .6, 'ceramic_vase_01': .3, 'brass_pot_01': .4, 'brass_vase_03': .4, 'painted_wooden_chair_02': .55, 'fern_02': .8}
def activo(n, solo=None):
    if n in AS: return AS[n]
    antes = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{W}/modelos/{n}/{n}.gltf'); nue = [o for o in bpy.data.objects if o not in antes]; ms = [o for o in nue if o.type == 'MESH' and (not solo or o.name.startswith(solo))]
    bpy.context.view_layer.update(); V, F, U, S, N = [], [], [], [], 0
    for o in ms:
        if n in RED: d = o.modifiers.new('d', 'DECIMATE'); d.ratio = RED[n]; bpy.context.view_layer.update()
        me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); me.calc_loop_triangles(); mw = o.matrix_world; uv = me.uv_layers[0].data
        vs = [mw @ v.co for v in me.vertices]; mats = [m.name for m in o.data.materials]
        for t in me.loop_triangles: F.append([N+i for i in t.vertices]); U.append([tuple(uv[l].uv) for l in t.loops]); S.append(mats[t.material_index])
        V += [tuple(v) for v in vs]; N += len(vs)
    V = np.array(V)
    if solo: V[:, :2] -= (V[:, :2].min(0)+V[:, :2].max(0))/2; V[:, 2] -= V[:, 2].min()
    for m in set(S):
        if m not in M:
            b = m.split('.')[0]; d0 = f'{W}/modelos/{n}/textures/'; f = lambda k: next((d0+x for x in sorted(os.listdir(d0)) if x.lower().startswith(b.lower()+'_'+k)), None) or next((d0+x for x in sorted(os.listdir(d0)) if '_'+k+'_' in x and 'glass' not in x), None)
            d = dict(r=.6, activo=1); t = f('diff'); M[m] = d
            if 'glass' in b or b.endswith('lamp'): d.update(c='#ffdca0', e=3.2)
            else:
                d['t'] = t; arm = f('arm')
                if arm: a = np.asarray(Image.open(arm).convert('RGB').resize((64, 64)), float)/255; d['r'] = float(max(.18, a[..., 1].mean())); d['k'] = float(a[..., 2].mean() > .5)
                if f('nor') and n in ('Sofa_01', 'ArmChair_01', 'GreenChair_01', 'Ottoman_01', 'chinese_cabinet', 'marble_bust_01', 'ornate_mirror_01', 'painted_wooden_bench', 'painted_wooden_chair_02'): d['n'] = f('nor')
    for o in nue: bpy.data.objects.remove(o, do_unlink=True)
    AS[n] = (V, np.array(F), np.array(U), np.array(S)); return AS[n]
def poner(q, n, p, giro=0, e=1, solo=None):
    V, F, U, S = activo(n, solo); c, s = math.cos(rad(giro)), math.sin(rad(giro)); R = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]]); X = (V*e) @ R.T+np.array(p, float)
    for m in np.unique(S):
        k = S == m; f = F[k]; ids, inv = np.unique(f, return_inverse=True); LOTE.setdefault((q, m), []).append((X[ids], inv.reshape(f.shape), U[k], True))
SILLA = 'painted_wooden_chair_02'
for m in P['mesas']:
    x, y = m['en']; e = 1.05 if m['n'] > 2 else .85; poner(m['q'], 'round_wooden_table_02', (x, y, 0), m['giro'], e); zt = .75*e
    for i in range(m['n']): a = rad(m['giro']+i*360/m['n']); d = .78 if m['n'] > 2 else .68; poner(m['q'], SILLA, (x+math.sin(a)*d, y+math.cos(a)*d, 0), -math.degrees(a)+rng.uniform(-8, 8), .8)
    torno(m['q'], 'paleta', (x, y, zt), [(0, .005), (.035, .005), (.042, .06), (.036, .1), (.03, .1), (.03, .03), (0, .03)], 10, pal(10)); torno(m['q'], 'foco', (x, y, zt+.03), [(.022, 0), (.02, .05), (0, .08)], 8)
    for i in range(m['n']): a = rad(m['giro']+i*360/m['n']+22); torno(m['q'], 'paleta', (x+math.sin(a)*.25, y+math.cos(a)*.25, zt), [(0, .004), (.03, .004), (.028, .012), (.038, .11), (.034, .11), (.028, .07), (0, .07)], 9, pal([6, 5, 14, 10][(i+len(m['q'])) % 4]))
for m in P['muebles']:
    z = m.get('z', 0); poner(m['q'], m['m'], (*m['en'], z), m.get('giro', 0), m.get('e', 1))
    if m.get('pedestal'): torno(m['q'], 'marmol', (*m['en'], 0), [(.22, 0), (.22, .08), (.17, .12), (.15, .2), (.15, .78), (.19, .84), (.21, .88), (.21, .95), (0, .95)], 14)
for p in P['plantas']:
    q, (x, y, z), e = p['q'], p['en'], p.get('e', 1)
    if p['t'] == 'maceta':
        poner(q, 'planter_pot_clay', (x, y, z), rng.uniform(0, 360), 2.1*e); h = z+.42*e
        for i in range(9):
            a = i*2.4; l = rng.uniform(.5, .85)*e; tubo(q, 'hoja', [(x, y, h), (x+math.cos(a)*l*.25, y+math.sin(a)*l*.25, h+l*.7), (x+math.cos(a)*l*.55, y+math.sin(a)*l*.55, h+l)], .008, 3, pal(2))
            c = np.array([x+math.cos(a)*l*.6, y+math.sin(a)*l*.6, h+l]); hojas(q, c, .17*e, 16, .2*e, [0, 1, 2, 7], .7)
        hojas(q, (x, y, h+.35*e), .3*e, 60, .2*e, [2, 7, 9], 1)
    elif p['t'] == 'trepadora':
        a, b = p['largo']
        for i in range(12): t = (i+.5)/12-.5; k = z+rng.uniform(-.7, .5); hojas(q, (x+a*t, y+b*t, k), .55, 46, .19, [2, 7, 0], .8); p.get('flor') and hojas(q, (x+a*t, y+b*t, k+.1), .6, 34, .15, [3, 4], .8)
    elif p['t'] == 'mata': poner(q, 'fern_02', (x, y, z-.02), rng.uniform(0, 360), 1.5, 'fern_02_a'); hojas(q, (x, y, z+.3), .5, 90, .17, [0, 1, 2, 7], .6)
    else:
        tubo(q, 'hoja', [(x, y, z-.1), (x+.08, y+.05, z+1), (x-.05, y, z+2*e), (x+.1, y+.05, z+2.7*e)], [.13, .1, .085, .05], 8, pal(12))
        for i in range(6):
            a = i*1.05; b = (x+math.cos(a)*1.1*e, y+math.sin(a)*1.1*e, z+(2.9+.35*(i % 3))*e); tubo(q, 'hoja', [(x, y, z+1.8*e), ((x+b[0])/2, (y+b[1])/2, z+2.5*e), b], [.06, .045, .02], 5, pal(12)); hojas(q, b, .85*e, 210, .2, [2, 7, 0, 9], .7)
            if p.get('flor'): hojas(q, (b[0], b[1], b[2]+.12), .92*e, 190, .15, [3, 4, 3], .7)
for a in P['alfombras']:
    x0, y0, x1, y1 = a['caja']; z = a['z']+.012; n = 6
    for i in range(n):
        for j in range(n): X = [x0+(x1-x0)*(i+k)/n for k in (0, 1)]; Y = [y0+(y1-y0)*(j+k)/n for k in (0, 1)]; plano(a['q'], f"arte{a['arte']}", [(X[0], Y[0], z), (X[1], Y[0], z), (X[1], Y[1], z), (X[0], Y[1], z)], [((i+k)/n, (j+l)/n) for k, l in ((0, 0), (1, 0), (1, 1), (0, 1))])
for c in P['cuadros']:
    g = rad(c['giro']); R = lambda x, y, z: (c['en'][0]+x*math.cos(g)-y*math.sin(g), c['en'][1]+x*math.sin(g)+y*math.cos(g), c['z']+z); w, h = c['w']/2, c['h']/2
    plano(c['q'], f"arte{c['arte']}", [R(-w, -.03, -h), R(w, -.03, -h), R(w, -.03, h), R(-w, -.03, h)], [(0, 0), (1, 0), (1, 1), (0, 1)])
    for x0, z0, x1, z1 in ((-w-.07, -h-.07, w+.07, -h), (-w-.07, h, w+.07, h+.07), (-w-.07, -h, -w, h), (w, -h, w+.07, h)): caja(c['q'], 'laton' if c['arte'] % 2 else 'madera', R(x0, -.06, z0), R(x1, .0, z1), .5)

# ---------- luces ----------
HALOS = []
def luz(p, w, c=(1, .66, .36), r=.1):
    l = bpy.data.lights.new('l', 'POINT'); l.energy = w; l.color = c; l.shadow_soft_size = r; o = bpy.data.objects.new('l', l); o.location = p; col.objects.link(o)
SINSOMBRA = {'Chandelier_03', 'lantern_chandelier_01'}
for l in P['lamparas']:
    x, y, z = l['en']; ar = l['t'] == 'arana'; e = l['e']; poner(l['q'], 'Chandelier_03' if ar else 'lantern_chandelier_01', (x, y, z), 0, e); d = (.55 if ar else .56)*e
    tubo(l['q'], 'laton', [(x, y, z-.02), (x, y, l['techo'])], .012, 5); torno(l['q'], 'laton', (x, y, l['techo']-.07), [(.02, 0), (.09, .05), (.1, .07)], 10); luz((x, y, z-d), l['w'], r=.14 if ar else .07); HALOS.append([x, y, z-d, 1.5*e if ar else .8*e])
for a, b in P['guirnaldas']:
    n = 20; q = lambda t: (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, a[2]+(b[2]-a[2])*t-.55*4*t*(1-t)); tubo('patio', 'hierro', [q(i/n) for i in range(n+1)], .006, 3)
    for i in range(n):
        p = q((i+.5)/n); torno('patio', 'foco', (p[0], p[1], p[2]-.09), [(0, 0), (.032, .02), (.032, .05), (.014, .08)], 6); HALOS.append([p[0], p[1], p[2]-.05, .32])
        if i % 3 == 1: luz((p[0], p[1], p[2]-.16), 11, r=.05)
for x in (-6, -3, 3, 6, -1.2, 1.2):
    l = bpy.data.lights.new('s', 'SPOT'); l.energy = 330 if abs(x) > 2 else 120; l.color = (1, .7, .42); l.spot_size = rad(75); l.spot_blend = 1; l.shadow_soft_size = .1; o = bpy.data.objects.new('s', l); o.location = (x, -2.35 if abs(x) > 2 else -1.1, -.4 if abs(x) > 2 else .2) if abs(x) > 2 else (x, -1.2, 4.2); o.rotation_euler = (rad(180-24), 0, 0); col.objects.link(o)
luz((-3.4, -6, 1.2), 60); luz((3.4, -6, 1.2), 60); luz((-8, -15, 4.5), 260, (1, .72, .45)); luz((6, -15, 4.5), 260, (1, .72, .45))
luz((-2.1, 6, 1.7), 30); luz((2.1, 6, 1.7), 30); luz((0, 9.1, 1.9), 26)
for y in (12.4, 13.9, 15.4): luz((-8.2, y, 3.0), 9, r=.05)
wo = bpy.data.worlds.new('w'); esc.world = wo; wo.use_nodes = True; wo.node_tree.nodes['Background'].inputs[0].default_value = (.045, .07, .16, 1); wo.node_tree.nodes['Background'].inputs[1].default_value = 1

# ---------- mallas de Blender ----------
def planar(V, F):   # UV en metros según hacia dónde mira cada cara
    out = []
    for f in F:
        p = [Vector(V[i]) for i in f]; n = (p[1]-p[0]).cross(p[2]-p[0]); a = max(range(3), key=lambda i: abs(n[i])); u, v = [(1, 2), (0, 2), (0, 1)][a]; out.append([(q[u], q[v]) for q in p])
    return out
def objeto(nom, partes, luzv):
    V, F, U, MI, S = [], [], [], [], []; nm = []; N = 0
    for mat, (v, f, uv, su) in partes:
        if mat not in nm: nm.append(mat)
        k = nm.index(mat); rep = M[mat].get('m', 1)
        if uv is None: uu = [[(a/rep, b/rep) for a, b in q] for q in planar(v, f)]
        elif isinstance(uv, tuple): uu = [[uv]*len(q) for q in f]
        elif len(uv) == len(f) and np.ndim(uv[0]) == 2: uu = uv
        else: uu = [[uv[i] for i in q] for q in f]
        V.append(v); F += [[N+int(i) for i in q] for q in f]; U += [c for q in uu for c in q]; MI += [k]*len(f); S += [su]*len(f); N += len(v)
    me = bpy.data.meshes.new(nom); me.from_pydata([tuple(p) for p in np.concatenate(V)], [], F); [me.materials.append(material(m)) for m in nm]
    me.uv_layers.new(name='uv').data.foreach_set('uv', np.array(U, np.float32).ravel()); me.polygons.foreach_set('material_index', MI); me.polygons.foreach_set('use_smooth', S)
    if luzv: a = me.color_attributes.new('luz', 'FLOAT_COLOR', 'POINT'); me.color_attributes.active_color = a
    me.update(); o = bpy.data.objects.new(nom, me); col.objects.link(o); return o
if '--cuenta' in A:
    cu = {}
    for (q, m), L in LOTE.items(): cu[m] = cu.get(m, 0)+sum(sum(len(x)-2 for x in f) for _, f, _, _ in L)
    di(sorted(cu.items(), key=lambda x: -x[1])[:22])
di('piezas', sum(len(f) for L in LOTE.values() for _, f, _, _ in L), 'caras')
NOBAKE = {k for k in M if 'e' in M[k] or M[k].get('vidrio')}; PROPS = []; LUM = []
for c in C:
    pa = [(m, x) for (q, m), L in LOTE.items() if q == c['id'] for x in L]; sinS = lambda m: m.split('.')[0].replace('_glass', '').replace('_lamp', '') in SINSOMBRA
    for tag, sel in (('p', lambda m: m not in NOBAKE and not sinS(m)), ('l', lambda m: m not in NOBAKE and sinS(m))):
        s = [x for x in pa if sel(x[0])]
        if s:
            o = objeto(c['id']+'-'+tag, s, True); PROPS.append(o)
            if tag == 'l': o.visible_shadow = False
    s = [x for x in pa if x[0] in NOBAKE]
    if s:
        o = objeto(c['id']+'-e', s, False); LUM.append(o); 
        if False: o.visible_shadow = False
# cristal y pantallas no tapan la luz
for o in LUM: o.visible_shadow = False
import bmesh
bm = bmesh.new(); mats = []; lay = None
def mi(n):
    if n not in mats: mats.append(n)
    return mats.index(n)
cache = {}
def vx(p): k = tuple(round(x, 4) for x in p); return cache.setdefault(k, None) or cache.__setitem__(k, bm.verts.new(k)) or cache[k]
for a, b, c, n, m in ARQ:
    if (b-a).cross(c-a).length < 1e-6: continue
    k = (round(n.normalized().x, 2), round(n.normalized().y, 2), round(n.normalized().z, 2)); vs = []
    for p in (a, b, c): q = (tuple(round(x, 4) for x in p), k); cache[q] = cache.get(q) or bm.verts.new(p); vs.append(cache[q])
    try: f = bm.faces.new(vs)
    except ValueError: continue
    f.material_index = mi(m or 'x')
for co, no in ([((x, 0, 0), (1, 0, 0)) for x in (-3, 3)]+[((0, y, 0), (0, 1, 0)) for y in (0, 4.36, 10, 17)]+[((0, 0, z), (0, 0, 1)) for z in (0, 1, 4.4, 4.76, 5.76)]):
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], plane_co=co, plane_no=no, dist=1e-4)
bmesh.ops.triangulate(bm, faces=bm.faces[:]); bm.normal_update(); QF = {}; quitar = []
Lc = {c['id']: c for c in C}
for f in bm.faces:
    ce, n = f.calc_center_median(), f.normal; p = ce+n*.07; q = cuarto(p, .2 if abs(n.z) > .5 else .0); m = mats[f.material_index]
    if q is None and n.y > .9 and abs(p.y-10.25) < .1 and p.z > 4.9: q = 'patio'
    if q is None or (m == 'x' and any(4.4 < ce.z < 4.76 for _ in [0]) and q in ('rojo', 'azul', 'bar')): quitar.append(f); continue
    if q == 'hall' and m == 'x' and p.y < 4.36 and 4.4 < ce.z < 4.76: quitar.append(f); continue
    if m in ('x', 'jamba'):
        c = Lc[q]
        if c.get('aire'): m = 'fachada' if q == 'jardin' or abs(p.y-17.2) < .4 or p.y < 17 else 'medianera'
        elif m == 'jamba': m = 'blanco'
        else: zb = ce.z-c['z'][0]; m = c['pared'] if (zb > 1 and not (q == 'hall' and 4.76 < ce.z < 5.76 and ce.y < 4.36)) or (q == 'hall' and ce.y > 4.36) else 'zocalo_'+c['pared']
        f.material_index = mi(m)
    QF[f] = q
bmesh.ops.delete(bm, geom=quitar, context='FACES'); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
capa = bm.faces.layers.int.new('q')
for f, q in QF.items():
    if f.is_valid: f[capa] = IDX[q]
uvl = bm.loops.layers.uv.new('uv')
for f in bm.faces:
    n = f.normal; a = max(range(3), key=lambda i: abs(n[i])); u, v = [(1, 2), (0, 2), (0, 1)][a]; rep = M[mats[f.material_index]].get('m', 1)
    for l in f.loops: l[uvl].uv = (l.vert.co[u]/rep, l.vert.co[v]/rep)
me = bpy.data.meshes.new('casa'); bm.to_mesh(me); arq = bpy.data.objects.new('casa', me); col.objects.link(arq); [me.materials.append(material(n) if n in M else None) for n in mats]
me.uv_layers.new(name='lm'); me.uv_layers.active = me.uv_layers['lm']; me.uv_layers['uv'].active_render = True
bpy.context.view_layer.objects.active = arq; arq.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.smart_project(angle_limit=rad(40), island_margin=.0016, area_weight=0, correct_aspect=False, scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT')
di('casa', len(me.polygons), 'triángulos;', sum(len(o.data.vertices) for o in PROPS), 'vértices de piezas')

# ---------- Cycles ----------
esc.render.engine = 'CYCLES'; cy = esc.cycles; cy.device = 'CPU'; cy.max_bounces = 6; cy.diffuse_bounces = 5; cy.glossy_bounces = 2; cy.caustics_reflective = cy.caustics_refractive = False; cy.sample_clamp_indirect = 4; cy.use_adaptive_sampling = False
esc.view_settings.view_transform = 'AgX'; esc.render.film_transparent = False
if '--blend' in A: bpy.ops.wm.save_as_mainfile(filepath=OUT+'/casona.blend'); di('blend guardado')
if '--solo-fotos' in A:
    cy.samples = opc('--fotos', 24); cy.use_denoising = True; esc.render.resolution_x, esc.render.resolution_y = opc('--ancho', 640), opc('--alto', 420)
    for c in P['cuartos']:
        if '--cuarto' in A and c['id'] not in opc('--cuarto', '').split(','): continue
        x, y, g = c['ir']; z = c['z'][0]+1.62; ca = bpy.data.cameras.new('c'); ca.lens_unit = 'FOV'; ca.angle = rad(78); o = bpy.data.objects.new('c', ca); o.location = (x, y, z); o.rotation_euler = (math.pi/2+c['mira'], 0, rad(g)); col.objects.link(o); esc.camera = o
        esc.render.filepath = f"{OUT}/foto-{c['id']}.png"; bpy.ops.render.render(write_still=True); di('foto', c['id'])
    sys.exit()
cy.samples = MUESTRAS; b = esc.render.bake; b.use_pass_direct = b.use_pass_indirect = True; b.use_pass_color = False
bpy.ops.object.select_all(action='DESELECT'); b.target = 'VERTEX_COLORS'
for o in PROPS: o.select_set(True)
bpy.context.view_layer.objects.active = PROPS[0]; bpy.ops.object.bake(type='DIFFUSE'); di('piezas horneadas')
img = bpy.data.images.new('lm', MAPA, MAPA, float_buffer=True, alpha=True); img.generated_color = (0, 0, 0, 0)
for m in me.materials:
    if m: i = m.node_tree.nodes.new('ShaderNodeTexImage'); i.image = img; u = m.node_tree.nodes.new('ShaderNodeUVMap'); u.uv_map = 'lm'; m.node_tree.links.new(u.outputs[0], i.inputs[0]); m.node_tree.nodes.active = i
bpy.ops.object.select_all(action='DESELECT'); arq.select_set(True); bpy.context.view_layer.objects.active = arq; b.target = 'IMAGE_TEXTURES'; b.margin = 5; b.margin_type = 'EXTEND'
if '--reusa' not in A: bpy.ops.object.bake(type='DIFFUSE'); di('mapa de luz horneado')
if '--reusa' not in A: np.save(OUT+'/lm.npy', np.array(img.pixels[:], np.float32).reshape(MAPA, MAPA, 4))

# ---------- exportar ----------
grupos = {}
def saca(o, qid, luzv):
    me = o.data; me.calc_loop_triangles(); n = len(me.loop_triangles); vi = np.empty(n*3, np.int32); li = np.empty(n*3, np.int32); mi_ = np.empty(n, np.int32)
    me.loop_triangles.foreach_get('vertices', vi); me.loop_triangles.foreach_get('loops', li); me.loop_triangles.foreach_get('material_index', mi_)
    co = np.empty(len(me.vertices)*3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); nl = np.empty(len(me.loops)*3, np.float32); me.corner_normals.foreach_get('vector', nl); nl = nl.reshape(-1, 3)
    uv = np.empty(len(me.loops)*2, np.float32); me.uv_layers['uv'].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2)
    if luzv == 'v': a = np.empty(len(me.vertices)*4, np.float32); me.color_attributes['luz'].data.foreach_get('color', a); L = a.reshape(-1, 4)[vi, :3]
    elif luzv == 'm': a = np.empty(len(me.loops)*2, np.float32); me.uv_layers['lm'].data.foreach_get('uv', a); L = a.reshape(-1, 2)[li]
    else: L = None
    if qid is None: a = np.empty(len(me.polygons), np.int32); me.attributes['q'].data.foreach_get('value', a); pi = np.empty(n, np.int32); me.loop_triangles.foreach_get('polygon_index', pi); Q = a[pi]
    else: Q = np.full(n, qid)
    for q in np.unique(Q):
        for m in np.unique(mi_[Q == q]):
            s = np.repeat((Q == q) & (mi_ == m), 3); grupos.setdefault((int(q), me.materials[m]['clave'], luzv), []).append((co[vi[s]], nl[li[s]], uv[li[s]], None if L is None else L[s]))
saca(arq, None, 'm')
for o in PROPS: saca(o, IDX[o.name.rsplit('-', 1)[0]], 'v')
for o in LUM: saca(o, IDX[o.name.rsplit('-', 1)[0]], '')
blob, mall = bytearray(), []; KL = 5.0
def mete(a):
    while len(blob) % 4: blob.append(0)
    i = len(blob); blob.extend(a.tobytes()); return i
nt = nv = 0
for (q, m, l), L in sorted(grupos.items()):
    p, n, u = (np.concatenate([x[i] for x in L]) for i in range(3)); e = np.concatenate([x[3] for x in L]) if l else None
    p = p[:, [0, 2, 1]]*[1, 1, -1]; n = n[:, [0, 2, 1]]*[1, 1, -1]; lo = p.min(0); es = np.maximum(p.max(0)-lo, 1e-3); u = u-np.floor(u.min(0)); eu = max(float(u.max()), 1e-3)
    pq = np.round((p-lo)/es*65535).astype(np.uint16); nq = np.round(n*127).astype(np.int8); uq = np.round(u/eu*65535).astype(np.uint16); fila = [pq.astype(np.int32), nq.astype(np.int32), uq.astype(np.int32)]
    if l == 'v': eq = np.round(np.clip(e/KL, 0, 1)**(1/2.2)*255).astype(np.uint8); fila.append(eq.astype(np.int32)//3)
    if l == 'm': eq = np.round(np.clip(e, 0, 1)*65535).astype(np.uint16); fila.append(eq.astype(np.int32))
    _, pri, inv = np.unique(np.hstack(fila), axis=0, return_index=True, return_inverse=True); k = len(pri); ix = inv.ravel(); orden = np.full(k, -1); r = 0
    for i in ix:
        if orden[i] < 0: orden[i] = r; r += 1
    ix = orden[ix]; pri = pri[np.argsort(orden)]
    g = dict(q=C[q]['id'], m=m, l=l, n=k, i=len(ix), lo=[round(float(x), 4) for x in lo], es=[round(float(x), 5) for x in es], eu=round(eu, 5), g=int(k > 65535))
    g['p'] = mete(np.hstack([pq[pri], np.zeros((k, 1), np.uint16)])); g['nn'] = mete(np.hstack([nq[pri], np.zeros((k, 1), np.int8)])); g['u'] = mete(uq[pri])
    if l == 'v': g['e'] = mete(np.hstack([eq[pri], np.zeros((k, 1), np.uint8)]))
    if l == 'm': g['e'] = mete(eq[pri])
    g['x'] = mete(ix.astype(np.uint32 if g['g'] else np.uint16)); mall.append(g); nt += len(ix)//3; nv += k
co = zlib.compressobj(9, zlib.DEFLATED, -15); z = co.compress(bytes(blob))+co.flush(); open(OUT+'/casa.bin', 'wb').write(z)
usados = {g['m'] for g in mall}; mat = {}
for m in usados:
    d = M[m]; r = {'r': round(d.get('r', .85), 2)}
    if d.get('k'): r['k'] = 1
    if 'c' in d: r['c'] = d['c']
    for s in ('e', 'vidrio', 'doble'):
        if s in d: r[s] = d[s]
    for s in ('t', 'n'):
        if d.get(s): r[s] = os.path.splitext(os.path.basename(d[s]))[0]; im = Image.open(d[s]).convert('RGB'); g = max(im.size); lim = 1024 if m.startswith('loseta') or m in ('parquet', 'terracota') else 512; lim = lim if s == 't' else 512
        if d.get(s) and m != 'paleta' and m != 'hoja':
            if g > lim: im = im.resize([round(x*lim/g) for x in im.size], Image.LANCZOS)
            im.save(f'{OUT}/t-{r[s]}.webp', quality=78 if s == 't' else 70, method=6)
        elif d.get(s): im.save(f'{OUT}/t-{r[s]}.webp', lossless=True)
    mat[m] = r
json.dump(dict(mallas=mall, materiales=mat, halos=[[round(float(x), 2) for x in h] for h in HALOS], kl=KL), open(OUT+'/casa.json', 'w'), separators=(',', ':'))
di('exportado:', nt, 'triángulos', nv, 'vértices', len(z)//1024, 'KB', len(mall), 'mallas')
