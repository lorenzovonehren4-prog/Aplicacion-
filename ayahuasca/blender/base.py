# Herramientas para levantar la casona en Blender: materiales, cuartos y formas básicas. Las usan muebles.py y casa.py.
import bpy, json, math, os, sys, time
import numpy as np
from mathutils import Vector
from PIL import Image
AQ = os.path.dirname(os.path.abspath(__file__)); W, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]); A = sys.argv
opc = lambda n, d: type(d)(A[A.index(n)+1]) if n in A else d
P = json.load(open(AQ+'/../privado/plano.json')); T = P['grosor']; t0 = time.time(); rad = math.radians; os.makedirs(OUT, exist_ok=True)
def di(*a): print(f'[{time.time()-t0:6.1f}s]', *a, flush=True)
import texturas
if '--texturas' in A or not os.path.exists(W+'/propias/mechado.png'): texturas.todo(W)
bpy.ops.wm.read_factory_settings(use_empty=True); esc = bpy.context.scene; col = esc.collection; rng = np.random.default_rng(11)

# ---------- materiales: t textura, n relieve, m metros por repetición, r aspereza, k metal, e emisión, a recorte ----------
def lin(h): c = [int(h[i:i+2], 16)/255 for i in (1, 3, 5)]; return [x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c]
tx, pr, ft = W+'/texturas/', W+'/propias/', W+'/fotos/'
M = {
 'pared': dict(t=pr+'muro.png', m=2.4, r=.8), 'azulejo': dict(t=pr+'azulejo.png', n=pr+'azulejo_n.png', m=.9, r=.18), 'pintura': dict(r=.62), 'duelas': dict(t=pr+'duelas.png', n=pr+'duelas_n.png', m=2, r=.2), 'madera': dict(t=pr+'veta.png', m=1.1, r=.4), 'marmol': dict(t=tx+'marble_01_diff.jpg', m=1.6, r=.3),
 'tela': dict(t=pr+'terciopelo.png', m=.8, r=.95, v=1), 'mechado': dict(t=pr+'mechado.png', n=pr+'mechado_n.png', r=.92, v=1), 'capitone': dict(t=pr+'capitone.png', n=pr+'capitone_n.png', m=.34, r=.9, v=1), 'boton': dict(r=.25, e2=.25), 'cuero': dict(r=.4), 'lino': dict(t=pr+'lino.png', m=.3, r=.95), 'cueroC': dict(t=pr+'capitone.png', n=pr+'capitone_n.png', m=.34, r=.4),
 'laca': dict(r=.28), 'oro': dict(c='#b08648', r=.34, k=.4), 'plata': dict(c='#a9a69c', r=.4, k=.15), 'acero': dict(c='#c9ced2', r=.25, k=.9), 'cristal': dict(r=.06, e2=.45),
 'puerta': dict(t=pr+'hojaPuerta.png', r=.38), 'hojaVidrio': dict(t=pr+'hojaVidrio.png', r=.38, a=1, doble=1), 'montante': dict(t=pr+'montante.png', r=.4, a=1, doble=1), 'calado': dict(t=pr+'calado.png', r=.45, a=1, doble=1), 'roseton': dict(t=pr+'roseton.png', r=.6, a=1, doble=1),
 'andinoR': dict(t=pr+'andinoR.png', r=.95), 'andinoA': dict(t=pr+'andinoA.png', r=.95), 'andinoM': dict(t=pr+'andinoM.png', r=.95), 'andinoN': dict(t=pr+'andinoN.png', r=.95),
 'hoja': dict(r=.7, doble=1), 'pasto': dict(t=tx+'leafy_grass_diff.jpg', m=2.5, r=.95), 'empedrado': dict(t=tx+'cobblestone_floor_08_diff.jpg', n=tx+'cobblestone_floor_08_nor.jpg', m=2, r=.7), 'terracota': dict(t=tx+'patio_tiles_diff.jpg', n=tx+'patio_tiles_nor.jpg', m=2.4, r=.6),
 'periodicos': dict(t=ft+'periodicos.png', r=.9), 'vidrio': dict(c='#9fb4bd', r=.05, vidrio=1),
 'foco': dict(c='#ffe2b0', e=9), 'luz': dict(e=1), 'panel': dict(c='#fff8ee', e=1.5), 'licores': dict(t=pr+'licores.png', e=1.05, ev=1, foto=1), 'vitrinas': dict(t=ft+'vitrinas.png', e=.7, ev=1, foto=1), 'frasco': dict(t=pr+'frasco.png', e=.85), 'flecos': dict(t=pr+'flecos.png', e=1.9, ev=1.15, doble=1), 'marcoLuz': dict(t=pr+'marcoLuz.png', e=1.1, ev=1.1, foto=1)}
for i in range(6): M[f'mascara{i}'] = dict(t=f'{ft}m{i}.png', r=.35, a=1, foto=1, e=.6, ev=1)   # foto: la luz ya viene en la foto
MB = {}
def material(n):
    if n in MB: return MB[n]
    d = M[n]; m = MB[n] = bpy.data.materials.new(n); m['clave'] = n; m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; b.inputs['Roughness'].default_value = d.get('r', .85)
    v = N.new('ShaderNodeAttribute'); v.attribute_name = 'tinte'; x = N.new('ShaderNodeVectorMath'); x.operation = 'MULTIPLY'; x.inputs[1].default_value = lin(d.get('c', '#ffffff')); L.new(v.outputs['Color'], x.inputs[0]); s = x.outputs[0]
    if 't' in d:
        i = N.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(d['t'], check_existing=True); u = N.new('ShaderNodeUVMap'); u.uv_map = 'uv'; L.new(u.outputs[0], i.inputs[0]); y = N.new('ShaderNodeVectorMath'); y.operation = 'MULTIPLY'; L.new(s, y.inputs[0]); L.new(i.outputs[0], y.inputs[1]); s = y.outputs[0]
        if d.get('a'): L.new(i.outputs[1], b.inputs['Alpha'])
    if d.get('foto'): b.inputs['Base Color'].default_value = (0, 0, 0, 1)
    else: L.new(s, b.inputs['Base Color'])
    if 'e' in d: L.new(s, b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = d['e']
    if d.get('vidrio'): b.inputs['Alpha'].default_value = .08
    return m

# ---------- cuartos ----------
C = P['cuartos']; IDX = {c['id']: i for i, c in enumerate(C)}; CU = {c['id']: c for c in C}
def cuarto(x, y, z=1):
    for c in C:
        z0, z1 = c['z']; z1 = 14 if c.get('aire') else z1
        if z0-.1 <= z <= z1+.02 and any(b[0] <= x <= b[2] and b[1] <= y <= b[3] for b in c.get('partes', [c['caja']])): return c['id']
    return None

# ---------- piezas (luz por vértice). mat puede llevar color: 'tela:#aa3355' ----------
LOTE, TR = {}, []
class lugar:   # coloca lo que se dibuje dentro en (x, y, z), girado g grados
    def __init__(s, x, y, z=0, g=0, e=1): c, n = math.cos(rad(g)), math.sin(rad(g)); s.m = (np.array([[c, -n, 0], [n, c, 0], [0, 0, 1]])*e, np.array([x, y, z], float))
    def __enter__(s): TR.append(s.m)
    def __exit__(s, *a): TR.pop()
def mundo(p):   # de las coordenadas de `lugar` a las de la casa
    p = np.array(p, float)
    for R, t in reversed(TR): p = R @ p+t
    return tuple(float(x) for x in p)
def pieza(q, mat, V, F, uv=None, suave=False, fijo=False):
    V = np.asarray(V, float).reshape(-1, 3); m, _, c = mat.partition(':')
    if not fijo and len(F) > 2:   # que las caras miren hacia afuera
        t = np.array([f[:3] for f in F]); n = np.cross(V[t[:, 1]]-V[t[:, 0]], V[t[:, 2]]-V[t[:, 0]]); ce = np.array([V[list(f)].mean(0) for f in F])
        if ((ce-V.mean(0))*n).sum() < -1e-9:
            F = [list(f)[::-1] for f in F]
            if uv is not None and len(uv) == len(F) and np.ndim(uv[0]) == 2: uv = [list(u)[::-1] for u in uv]
    for R, t in reversed(TR): V = V @ R.T+t
    LOTE.setdefault((q, m), []).append((V, F, uv, suave, c or '#ffffff'))
def rejilla(q, mat, fn, nu, nv, rep=(1, 1), lado=1, suave=True):
    V = [fn(i/nu, j/nv) for i in range(nu+1) for j in range(nv+1)]; uv = [(i/nu*rep[0], j/nv*rep[1]) for i in range(nu+1) for j in range(nv+1)]; k = nv+1
    F = [[i*k+j, (i+1)*k+j, (i+1)*k+j+1, i*k+j+1][::lado] for i in range(nu) for j in range(nv)]; pieza(q, mat, V, F, uv, suave, True)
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
            pieza(q, mat, V, F, None, False, True)
def cojin(q, mat, a, b, r=.05, seg=.3, domo=0, arriba=None):   # caja acolchada de bordes redondos
    a, b = np.minimum(a, b).astype(float), np.maximum(a, b).astype(float); r = min(r, (b-a).min()*.499); ce, me = (a+b)/2, (b-a)/2
    def eje(i): k = max(1, round((b[i]-a[i]-2*r)/seg)); k = max(k, 4) if domo and i < 2 else k; return [a[i], a[i]+r*.35, *np.linspace(a[i]+r, b[i]-r, k+1), b[i]-r*.35, b[i]]
    ej = [eje(i) for i in range(3)]; junto = [[], [], {}]
    for e in range(3):
        u, v = (e+1) % 3, (e+2) % 3
        for lado in (0, 1):
            top = arriba and e == 2 and lado; Vt, Ft, Ut = [], [], []
            for i, pu in enumerate(ej[u]):
                for j, pv in enumerate(ej[v]):
                    p = np.zeros(3); p[e] = (a, b)[lado][e]; p[u], p[v] = pu, pv; n = np.clip(p, a+r, b-r); d = p-n; L = np.linalg.norm(d); p = n+d/L*r if L > 1e-9 else p; w = (p-ce)/me
                    if domo and p[2] > ce[2]: p[2] += domo*max(0, 1-w[0]**2)*max(0, 1-w[1]**2)*w[2]
                    Vt.append(p); Ut.append((i/(len(ej[u])-1) if 0 else (pu-a[u])/(b[u]-a[u]), (pv-a[v])/(b[v]-a[v])))
            nv = len(ej[v]); F = [[i*nv+j, (i+1)*nv+j, (i+1)*nv+j+1, i*nv+j+1][::1 if lado else -1] for i in range(len(ej[u])-1) for j in range(nv-1)]
            if top: pieza(q, arriba, Vt, F, Ut, True, True); continue
            for p in Vt:
                k = tuple(np.round(p, 5))
                if k not in junto[2]: junto[2][k] = len(junto[0]); junto[0].append(p)
            ix = [junto[2][tuple(np.round(p, 5))] for p in Vt]; junto[1] += [[ix[x] for x in f] for f in F]
    pieza(q, mat, junto[0], junto[1], None, True, True)
def torno(q, mat, c, perfil, n=8, esc=1, suave=True, uv=None):
    V, F = [], []
    for r, z in perfil: V += [(c[0]+math.cos(2*math.pi*i/n)*r*esc, c[1]+math.sin(2*math.pi*i/n)*r*esc, c[2]+z*esc) for i in range(n)]
    for k in range(len(perfil)-1): F += [[k*n+i, k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i] for i in range(n)]
    if sum((a[0]**2+a[0]*b[0]+b[0]**2)*(b[1]-a[1]) for a, b in zip(perfil, perfil[1:])) < 0: F = [f[::-1] for f in F]   # el volumen dice cuál es el lado de afuera
    pieza(q, mat, V, F, uv, suave, True)
def tubo(q, mat, pts, r, n=6, tapa=False):
    pts = [Vector(p) for p in pts]; V, F = [], []; a = None
    for i, p in enumerate(pts):
        d = (pts[min(i+1, len(pts)-1)]-pts[max(i-1, 0)]).normalized()
        if a is None: a = d.cross(Vector((0, 0, 1)) if abs(d.z) < .9 else Vector((1, 0, 0)))
        a = (a-d*a.dot(d)).normalized(); b = d.cross(a); rr = r[i] if isinstance(r, (list, tuple, np.ndarray)) else r; V += [tuple(p+a*math.cos(2*math.pi*k/n)*rr+b*math.sin(2*math.pi*k/n)*rr) for k in range(n)]
    for i in range(len(pts)-1): F += [[i*n+k, i*n+(k+1) % n, (i+1)*n+(k+1) % n, (i+1)*n+k] for k in range(n)]
    if tapa: F += [list(range(n))[::-1], [(len(pts)-1)*n+k for k in range(n)]]
    pieza(q, mat, V, F, None, True, True)
def curvo(pts, k=4):   # suaviza una línea de pocos puntos
    P_ = [np.array(p, float) for p in pts]; P_ = [2*P_[0]-P_[1]]+P_+[2*P_[-1]-P_[-2]]; r = []
    for i in range(1, len(P_)-2):
        a, b, c, d = P_[i-1:i+3]
        for j in range(k): t = j/k; r.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return r+[tuple(P_[-2])]
def bola(q, mat, c, r, n=8, k=5, achata=(1, 1, 1)):
    V, F = [], []
    for j in range(k+1):
        t = math.pi*j/k
        for i in range(n): V.append((c[0]+math.sin(t)*math.cos(2*math.pi*i/n)*r*achata[0], c[1]+math.sin(t)*math.sin(2*math.pi*i/n)*r*achata[1], c[2]-math.cos(t)*r*achata[2]))
    for j in range(k): F += [[j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i] for i in range(n)]
    pieza(q, mat, V, F, None, True)
def moldura(q, mat, a, b, dentro, perfil, z, paso=.8):
    a, b, d = np.array(a, float), np.array(b, float), np.array(dentro, float); L = np.linalg.norm(b-a); u = (b-a)/L; n = max(1, round(L/paso)); k = len(perfil); der = u[0]*d[1]-u[1]*d[0] > 0
    for j in range(k-1):
        c_ = min(.14/L, .3); ts = [0, c_]+[i/n for i in range(1, n) if c_+.05 < i/n < .95-c_]+[1-c_, 1]; V = [(*(a+u*L*t+d*perfil[j+e][0]), z+perfil[j+e][1]) for t in ts for e in (0, 1)]; pieza(q, mat, V, [[i*2, i*2+2, i*2+3, i*2+1][::-1 if der else 1] for i in range(len(ts)-1)], None, False, True)
def plano(q, mat, pts, uv=((0, 0), (1, 0), (1, 1), (0, 1)), nu=1, nv=1):
    p = np.array(pts, float); f = lambda s, t, x: tuple((x[0]*(1-s)+x[1]*s)*(1-t)+(x[3]*(1-s)+x[2]*s)*t); uv = np.array(uv, float); V, U = [], []
    for i in range(nu+1):
        for j in range(nv+1): V.append(f(i/nu, j/nv, p)); U.append(f(i/nu, j/nv, uv))
    pieza(q, mat, V, [[i*(nv+1)+j, (i+1)*(nv+1)+j, (i+1)*(nv+1)+j+1, i*(nv+1)+j+1] for i in range(nu) for j in range(nv)], U, False, True)
def tabla(q, mat, p, r, z0, z1, g=.045):   # hoja de puerta entre dos puntos del piso, con la textura por ambos lados
    p, r = np.array(p, float), np.array(r, float); d = (r-p)/np.linalg.norm(r-p); n = np.array([-d[1], d[0]])*g/2
    for s in (1, -1):
        a, b = (p+n*s, r+n*s) if s < 0 else (r+n*s, p+n*s); u = (0, 1) if s < 0 else (1, 0); plano(q, mat, [(*a, z0), (*b, z0), (*b, z1), (*a, z1)], [(u[0], 0), (u[1], 0), (u[1], 1), (u[0], 1)], 1, 3)
    if mat != 'puerta': return
    for e, o in ((p, -1), (r, 1)): a, b = (e-n, e+n) if o > 0 else (e+n, e-n); plano(q, 'madera:#8a4a2a', [(*a, z0), (*b, z0), (*b, z1), (*a, z1)])
def hojas(q, c, R, n, tam, cols, aplana=.8):
    for ci, co in enumerate(cols):
        V, F = [], []
        for i in range(n//len(cols)):
            d = rng.normal(size=3); d /= np.linalg.norm(d); p = np.array(c)+d*np.array([R, R, R*aplana])*rng.uniform(.4, 1)**.5
            a = np.cross(d+rng.normal(size=3)*.6, rng.normal(size=3)); a /= np.linalg.norm(a); b = np.cross(a, d+rng.normal(size=3)*.5); b /= np.linalg.norm(b); s = tam*rng.uniform(.7, 1.3); k = len(V); no = np.cross(b, a)
            V += [p-a*s*.5, p+b*s*.28, p+a*s*.5, p-b*s*.28]; f = [k, k+1, k+2, k+3]; F.append(f if np.cross(V[k+1]-V[k], V[k+2]-V[k]) @ d > 0 else f[::-1])
        if V: pieza(q, 'hoja:'+co, V, F, None, False, True)

# ---------- luces que sólo existen al hornear ----------
def luz(p, w, c='#ffb060', r=.08):
    l = bpy.data.lights.new('l', 'POINT'); l.energy = w; l.color = lin(c); l.shadow_soft_size = r; o = bpy.data.objects.new('l', l); o.location = mundo(p); col.objects.link(o)
def foco(p, a, w, c='#ffe0b8', ang=50, r=.04, mezcla=.6):
    p, a = mundo(p), mundo(a); l = bpy.data.lights.new('f', 'SPOT'); l.energy = w; l.color = lin(c); l.spot_size = rad(ang); l.spot_blend = mezcla; l.shadow_soft_size = r; o = bpy.data.objects.new('f', l); o.location = p; o.rotation_euler = (Vector(a)-Vector(p)).to_track_quat('-Z', 'Y').to_euler(); col.objects.link(o)
def area(p, a, w, c, sx, sy, giro=0):
    p, a = mundo(p), mundo(a); l = bpy.data.lights.new('a', 'AREA'); l.energy = w; l.color = lin(c); l.shape = 'RECTANGLE'; l.size, l.size_y = sx, sy; o = bpy.data.objects.new('a', l); o.location = p; o.rotation_euler = (Vector(a)-Vector(p)).to_track_quat('-Z', 'Y').to_euler(); o.rotation_euler.rotate_axis('Z', rad(giro)); col.objects.link(o)
HALOS = []
def bombilla(q, p, t=.5, r=.03): bola(q, 'foco', p, r, 6, 4, (1, 1, 1.5)); HALOS.append([*mundo(p), t])
