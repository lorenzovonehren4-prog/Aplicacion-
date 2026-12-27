# Vista aérea rápida y sin techo a partir de plano.json, para revisar la distribución de los cuartos.
# Uso: python blender/aerea.py <carpeta de trabajo> <salida.png> [muestras]
import bpy, json, math, os, sys
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
AQ = os.path.dirname(os.path.abspath(__file__)); W, SAL = sys.argv[1], sys.argv[2]; P = json.load(open(AQ+'/../plano.json')); T, H, rad = P['grosor'], 2.5, math.radians
bpy.ops.wm.read_factory_settings(use_empty=True); esc = bpy.context.scene; col = esc.collection; MB = {}
lin = lambda h: [((int(h[i:i+2], 16)/255+.055)/1.055)**2.4 for i in (1, 3, 5)]
def mat(c, e=0, img=None, r=.7, rep=None):
    k = (c, e, img, r)
    if k in MB: return MB[k]
    m = MB[k] = bpy.data.materials.new('m'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; b.inputs['Base Color'].default_value = (*lin(c), 1); b.inputs['Roughness'].default_value = r
    if img:
        i = N.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(img, check_existing=True); a, b_ = i.image.size; q = 1 if 'propias' in img else a/(170 if '/m' in img else 520); q > 1 and i.image.scale(int(a/q), int(b_/q)); x = N.new('ShaderNodeVectorMath'); x.operation = 'MULTIPLY'; x.inputs[1].default_value = lin(c); L.new(i.outputs[0], x.inputs[0]); L.new(x.outputs[0], b.inputs['Base Color'])
        if e: L.new(i.outputs[0], b.inputs['Emission Color'])
        if img.endswith('m.png') or '/m' in img: L.new(i.outputs[1], b.inputs['Alpha'])
    elif e: b.inputs['Emission Color'].default_value = (*lin(c), 1)
    if e: b.inputs['Emission Strength'].default_value = e
    return m
def malla(V, F, m, uv=None, bis=0):
    me = bpy.data.meshes.new('x'); me.from_pydata(V, [], F); me.materials.append(m)
    if uv: me.uv_layers.new().data.foreach_set('uv', [c for p in uv for c in p])
    o = bpy.data.objects.new('x', me); col.objects.link(o)
    if bis: d = o.modifiers.new('b', 'BEVEL'); d.width = bis; d.segments = 3; me.polygons.foreach_set('use_smooth', [True]*len(F))
    return o
def caja(a, b, m, bis=0, tr=lambda p: p):
    (x0, y0, z0), (x1, y1, z1) = [min(p) for p in zip(a, b)], [max(p) for p in zip(a, b)]; V = [tr(p) for p in ((x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1))]
    return malla(V, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m, None, bis)
def cilindro(c, r, z0, z1, m, n=20): V = [(c[0]+math.cos(i*2*math.pi/n)*r, c[1]+math.sin(i*2*math.pi/n)*r, z) for z in (z0, z1) for i in range(n)]; malla(V, [tuple(range(n, 2*n))]+[(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], m)
def panel(pts, m, u=(0, 1)): malla(pts, [(0, 1, 2, 3)], m, [(u[0], 0), (u[1], 0), (u[1], 1), (u[0], 1)])
pr, ft = W+'/propias/', W+'/fotos/'; MAD = mat('#7a3d20', r=.5); COL = dict(oro='#b8862f', plata='#b9bcc0', gris='#5a544c', miel='#a8642e', blancoM='#ece9e2', negroBrillo='#101012', lima='#bccb1f', naranja='#d96a1e', turquesa='#2fb3c4', morado='#5b1f50', rosa='#d63b93', nogal='#5c2f1b', negroM='#1b1b1d')

# color de pared según el cuarto al que mira
def cuarto(x, y):
    for c in P['cuartos']:
        for b in c.get('partes', [c['caja']]):
            if b[0] < x < b[2] and b[1] < y < b[3]: return c['id']
def pared(x, y, nx, ny):
    q = cuarto(x, y)
    if q == 'trepador': return '#a8532a' if nx < -.5 or (ny < -.5 and x > -7.75) else '#b01f57'
    if q == 'palos': return '#1d5a40' if nx < -.5 or ny < -.5 or x > -7.75 else '#27365f'
    if q == 'vitrinas': return '#232226' if abs(nx) > .5 else '#c08a4c'
    if q == 'botellas': return '#3a383b'
    if q == 'mascaras': return '#262526'
    if q in ('cocina', 'tienda', 'deposito', 'bar', 'asientos'): return '#d9d3c8'
    if q in ('barra', 'pasillo'): return '#ece2d0'
    if q == 'galeria' and abs(nx) > .5: return '#7d1f33'
    return '#dba74a'
BL = mat('#f4efe6')
H0, T0 = H, T
for nm, m in enumerate(P['muros']):
    H, T = H0+.003*nm, T0-.004*(nm % 5)   # sin caras encimadas en las esquinas
    a, b = Vector(m['de']), Vector(m['a']); L = (b-a).length; u = (b-a)/L; n = Vector((-u.y, u.x)); vs = sorted([v for v in m['vanos'] if v['tipo'] != 'oculo'], key=lambda v: v['en'])
    pt = lambda s, d, z: (a.x+u.x*s+n.x*d, a.y+u.y*s+n.y*d, z)
    def tramo(s0, s1, z0, z1):
        if s1-s0 < .02: return
        cortes = sorted({s0, s1}|{s for s in [(k-(a.x if abs(u.x) > .5 else a.y)) for k in ((-10.75, -7.75, -4.75, 4.75, 6) if abs(u.x) > .5 else (-2.75, 0, 3.2, 5.2, 6.9, 9, 11.47, 14.6, 14.8, 16.85, 19.9))] if s0 < s < s1})
        for i, j in zip(cortes, cortes[1:]):
            for k in (1, -1): c = pt((i+j)/2, k*(T/2+.1), 0); mm = mat(pared(c[0], c[1], n.x*k, n.y*k)); caja_o(i, j, k, z0, z1, mm)
        caja_t(s0, s1, z1)
    def caja_o(i, j, k, z0, z1, mm): malla([pt(i, k*T/2, z0), pt(j, k*T/2, z0), pt(j, k*T/2, z1), pt(i, k*T/2, z1)], [(0, 1, 2, 3)], mm)
    def caja_t(i, j, z): malla([pt(i, -T/2, z), pt(j, -T/2, z), pt(j, T/2, z), pt(i, T/2, z)], [(0, 1, 2, 3)], BL)
    s = -T/2
    for v in vs+[None]:
        w = (v.get('ancho', v['w']) if v else 0)/2; e = v['en']-w if v else L+T/2; tramo(s, e, 0, H)
        for x in (s, e): malla([pt(x, -T/2, 0), pt(x, T/2, 0), pt(x, T/2, H), pt(x, -T/2, H)], [(0, 1, 2, 3)], MAD if v or x == s and s > 0 else BL)
        if v:
            t = v['tipo']; f = v['en']+w
            for x in (e-.09, f): malla_c = caja(pt(x, -T/2-.05, 0), pt(x+.09, T/2+.05, H+.03), MAD)
            if v.get('forma') == 'palos':
                for i, j in ((e+.09, v['en']-v['w']/2), (v['en']+v['w']/2, f)): tramo(i, j, 0, v['alfeizar'])
                cs = ['#2f7a55', '#b0245a', '#d9a520', '#27365f', '#d8d4cc', '#6d1f33']
                for g, i0 in ((0, e+.2), (1, v['en']+v['w']/2+.12)):
                    for i in range(10):
                        cu = bpy.data.curves.new('p', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .024; sp = cu.splines.new('NURBS'); sp.points.add(7); sp.use_endpoint_u = True
                        for q in range(8): sp.points[q].co = (*pt(i0+i*.17+math.sin(q*1.1+i*2.1)*.11, math.cos(i*3)*.1, v['alfeizar']+q*(H-.6)/5.5), 1)
                        cu.materials.append(mat(cs[(i+g) % 6], r=.35)); col.objects.link(bpy.data.objects.new('p', cu))
            elif t in ('cerrada',): caja(pt(e, -.06, 0), pt(f, .06, H-.05), mat('#6a331b', r=.5))
            elif t in ('ventana', 'vidriera', 'hueco'):
                z = v['z'] or .6
                if t != 'vidriera': tramo(e+.09, f, 0, z)
                if t != 'hueco': caja(pt(e, -.02, z), pt(f, .02, H-.05), mat('#bcd3dc', .25)); [caja(pt(e+(f-e)*i/4-.025, -.05, 0 if t == 'vidriera' else z), pt(e+(f-e)*i/4+.025, .05, H-.03), MAD) for i in range(1, 4)]
            elif t == 'balcon': caja(pt(e, -.05, 0), pt(f, .05, .85), MAD)
            s = f+.09 if t != 'x' else f

H, T = H0, T0
# pisos
def piso(c, z, m): panel([(c[0], c[1], z), (c[2], c[1], z), (c[2], c[3], z), (c[0], c[3], z)], m)
OSC, ROJ = '#8a5842', '#c06a4a'
def duelas(c, z, tono):
    x0, y0, x1, y1 = c; o = malla([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(0, 1, 2, 3)], mat(tono, 0, pr+'duelas.png', .3), [(x0/2, y0/2), (x1/2, y0/2), (x1/2, y1/2), (x0/2, y1/2)])
for q, tono in (('trepador', OSC), ('palos', OSC), ('vitrinas', OSC), ('barra', OSC), ('pasillo', OSC), ('botellas', OSC), ('galeria', '#8a5236')): duelas(next(c['caja'] for c in P['cuartos'] if c['id'] == q), 0, tono)
duelas([-14.2, 19.9, 6, 22.2], 0, '#8a5236'); duelas([4.75, 16.85, 6, 19.9], 0, '#8a5236'); duelas([4.75, 14.6, 6, 16.85], .002, ROJ); duelas([6, 14.6, 12.6, 22.2], .002, ROJ)
for c in P['cuartos']:
    if c.get('vacio'): piso(c['caja'], 0, mat('#b3aca1', r=.6))
piso((-60, -60, 60, 60), -2.42, mat('#5d6b45', r=.95)); piso((-14.4, 22.2, 12.8, 27.4), -2.4, mat('#b98563', r=.8)); piso((-1.6, -30, 1.6, -9), -2.4, mat('#c9b79a', r=.8)); cilindro((0, -6), 4.4, -2.42, -2.39, mat('#c9b79a', r=.8), 40)
for b in ((-10.95, -2.95, -4.75, 11.47), (-4.75, -2.75, 4.75, 14.6), (4.75, -2.95, 12.8, 14.6), (-14.4, 6.7, -4.75, 14.8), (-14.4, 14.4, 6, 22.25), (6, 14.4, 12.8, 22.4)): caja((b[0], b[1], -2.4), (b[2], b[3], -.03), mat('#dba74a'))
for a, b in (((-14.4, 27.3), (12.8, 27.6)), ((-14.5, 22.5), (-14.3, 27.22)), ((12.7, 22.5), (12.9, 27.22))): caja((*a, -2.4), (*b, 0), mat('#e0ac4c')); caja((a[0]-.06, a[1]-.06, 0), (b[0]+.06, b[1]+.06, .12), BL)

# escaleras curvas
cx, cy, r0, r1 = P['escalera']; MAR = mat('#e9e4da', r=.4)
def sector(a0, a1, z0, z1, m):
    k = 6; an = [rad(a0+(a1-a0)*i/k) for i in range(k+1)]; V = [(cx+math.cos(a)*r, cy+math.sin(a)*r, z) for z in (z0, z1) for r in (r0, r1) for a in an]; n = k+1
    F = [(2*n+i, 2*n+i+1, 3*n+i+1, 3*n+i) for i in range(k)]+[(n+i, n+i+1, 3*n+i+1, 3*n+i) for i in range(k)]+[(i, i+1, 2*n+i+1, 2*n+i) for i in range(k)]+[(0, n, 3*n, 2*n), (k, n+k, 3*n+k, 2*n+k)]; malla(V, F, m)
sector(60, 120, -2.4, -.006, MAR); N = 16
for i in range(N):
    for s in (-1, 1): a = 90+s*(30+120*i/N); sector(a, a+s*120/N, -2.4, -2.4*(i+1)/(N+1), MAR if i % 2 else mat('#d9d2c4', r=.4))
for v in P['vallas']:
    A, B = v['de'], v['a']; hz = v['alto']; m = MAD
    for zz in ((0, hz-.06), (hz-.06, hz)):
        d = Vector((B[0]-A[0], B[1]-A[1])).normalized()*1; nn = (-d.y*.04, d.x*.04) if zz[0] else (-d.y*.02, d.x*.02)
        V = [(A[0]+k*nn[0], A[1]+k*nn[1], v['z']+z) for k in (-1, 1) for z in zz]+[(B[0]+k*nn[0], B[1]+k*nn[1], v['z2']+z) for k in (-1, 1) for z in zz]; malla(V, [(0, 1, 5, 4), (2, 3, 7, 6), (1, 3, 7, 5), (0, 2, 6, 4), (0, 1, 3, 2), (4, 5, 7, 6)], m)
for x in (-4.6, -1.95, 1.95, 4.6): cilindro((x, -2.65), .1, 0, H, MAD, 12)
cilindro((0, -6), 1.1, -2.4, -1.9, MAR, 28)

# muebles sencillos con sus colores reales
def tr(x, y, g): c, s = math.cos(rad(g)), math.sin(rad(g)); return lambda p: (x+c*p[0]-s*p[1], y+s*p[0]+c*p[1], p[2])
for m in P['muebles']:
    x, y = m['en']; f = tr(x, y, m['giro']); t = m['t']; te = mat(m['tela'], r=.85) if 'tela' in m else None; ma = mat(COL.get(m.get('marco', m.get('color', m.get('pata', 'nogal'))), '#5c2f1b'), r=.35)
    if t in ('sofa', 'cuero'):
        w = m['w']/2; te = te or mat('#b9642f', r=.45); ma = ma if t == 'sofa' else te; caja((-w+.1, -.8, .15), (w-.1, -.1, .46), te, .06, f); caja((-w+.04, -.16, .2), (w-.04, 0, .98), te, .05, f); caja((-w, -.2, .93), (w, .02, 1.04), ma, .04, f); caja((-w*.25, -.18, 1), (w*.25, .01, 1.14), ma, .05, f)
        for s in (-1, 1): caja((s*w, -.8, .15), (s*(w-.17), 0, .66), te, .07, f); caja((s*w, -.84, .1), (s*(w-.15), -.78, .7), ma, .02, f)
    elif t == 'trepador':
        pf = [(-2.2, 1.85), (-1.3, 1.82), (-1.1, 1.3), (-.8, 1.04), (0, 1.2), (.6, .9), (.95, .95), (1.65, .68), (2.2, .6)]; caja((-2.1, -.85, .12), (2.2, -.1, .48), te, .07, f)
        for (a, za), (b, zb) in zip(pf, pf[1:]):
            for d, ex, mm in ((-.18, 0, te), (-.2, .07, ma)): malla([f((a, d, .3)), f((b, d, .3)), f((b, d, zb+ex-.03)), f((a, d, za+ex-.03)), f((a, .03, .3)), f((b, .03, .3)), f((b, .03, zb+ex-.03)), f((a, .03, za+ex-.03))], [(0, 1, 2, 3), (3, 2, 6, 7), (4, 5, 6, 7)] if mm is te else [(3, 2, 6, 7)], mm)
        caja((-2.25, -.85, .12), (-2.05, 0, 1.85), te, .08, f); caja((-2.25, -.87, 1.7), (-1.75, 0, 1.92), te, .1, f)
    elif t == 'mesa': caja((-.42, -.27, .4), (.42, .27, .46), ma, .01, f); [caja((a*.37-.03, b*.22-.03, 0), (a*.37+.03, b*.22+.03, .4), ma, 0, f) for a in (-1, 1) for b in (-1, 1)]
    elif t in ('cubo', 'puff'):
        caja((-.21, -.21, .16 if t == 'puff' else .01), (.21, .21, .44), te, .05, f)
        if t == 'puff':
            [caja((a*.17-.03, b*.17-.03, 0), (a*.17+.03, b*.17+.03, .2), ma, 0, f) for a in (-1, 1) for b in (-1, 1)]; ad = m['adorno']
            if ad.startswith('andino'): panel([f((-.2, -.09, .447)), f((.2, -.09, .447)), f((.2, .09, .447)), f((-.2, .09, .447))], mat('#ffffff', 0, pr+ad+'.png'))
            elif ad == 'cuadro': panel([f((-.06, -.06, .447)), f((.06, -.06, .447)), f((.06, .06, .447)), f((-.06, .06, .447))], mat('#17171a'))
    elif t in ('ala', 'tina', 'silla'):
        h = dict(ala=1.25, tina=.85, silla=1.0)[t]; w = dict(ala=.4, tina=.36, silla=.27)[t]; caja((-w+.05, -w*.9, .2), (w-.05, w*.8, .47), te, .06, f); caja((-w, w*.7, .3), (w, w, h), te, .06, f); caja((-w-.02, w*.68, h-.06), (w+.02, w+.03, h+.05), ma, .03, f)
        for s in (-1, 1): caja((s*w, -w*.85, .2 if t != 'silla' else .62), (s*(w-.09 if t != 'silla' else w-.04), w, .66), te if t != 'silla' else ma, .03, f)
        [caja((a*w*.8-.025, b*w*.8-.025, 0), (a*w*.8+.025, b*w*.8+.025, .25), ma, 0, f) for a in (-1, 1) for b in (-1, 1)]
    elif t == 'banco': cilindro((x, y), .17, .72, .78, mat('#d9d9d6')); cilindro((x, y), .025, 0, .72, mat('#9a9a9a'), 8); cilindro((x, y), .15, 0, .03, mat('#9a9a9a'))
    elif t == 'esquinero':
        g = mat('#3a3a40', r=.7); caja((x-2.2, y-.85, .1), (x, y, .42), g, .06); caja((x-.85, y-2.0, .1), (x, y, .42), g, .06); caja((x-2.2, y-.18, .1), (x, y, .8), g, .05); caja((x-.18, y-2.0, .1), (x, y, .8), g, .05); [caja((x-1.75+d, y-1.75, .4), (x-1.25+d, y-1.15, .46), mat('#ece9e2')) for d in (0,)]
    elif t == 'redonda': cilindro((x, y), .34, .7, .74, MAD); cilindro((x, y), .03, 0, .7, MAD, 8)
    elif t == 'tijera': caja((-.2, -.2, .42), (.2, .2, .46), MAD, 0, f); caja((-.2, .16, .42), (.2, .2, .85), MAD, 0, f)

# paredes especiales, con las fotos reales
panel([(3.62, 4.8, .25), (3.62, .4, .25), (4.5, .4, H+.06), (4.5, 4.8, H+.06)], mat('#c4c4c4', .1, ft+'vitrinas.png')); caja((3.62, .38, .05), (4.52, 4.82, .24), mat('#141416'))
panel([(-3.62, .4, .25), (-3.62, 4.8, .25), (-4.5, 4.8, H+.06), (-4.5, .4, H+.06)], mat('#d8d8d8', .04, ft+'periodicos.png')); caja((-4.52, .38, .05), (-3.62, 4.82, .24), mat('#141416'))
caja((-13.95, 15.2, .1), (-13.9, 19.45, H), mat('#fff6ea', 2.2)); cg = json.load(open(ft+'garrafones.json')); FE = mat('#141416')
for r in range(7):
    z = .2+.33*(6-r)
    if z+.3 > H+.1: continue
    caja((-13.9, 15.2, z-.03), (-13.6, 19.45, z), FE)
    for c in range(24): q = '#%02x%02x%02x' % tuple(cg[r*24+c]); y = 15.32+c*.174; cilindro((-13.74, y), .078, z, z+.2, mat(q, .55, r=.15), 10); cilindro((-13.74, y), .026, z+.2, z+.28, mat('#e8efe8', .3), 6)
panel([(-5.85, 18.05, .2), (-5.85, 15.1, .2), (-4.98, 15.1, H+.06), (-4.98, 18.05, H+.06)], mat('#c4c4c4', .06, ft+'frascos.png'), (.33, 1)); caja((-5.85, 15.1, .05), (-4.98, 18.05, .19), FE)
for n, x, y, g in P['mascaras']:
    f = tr(x, y, g); R = lambda a, d, z: f((a, d, z)); c = dict(m0='#d42a22', m1='#6a1f7a', m2='#e03524', m3='#2f9a3a', m4='#2350b8', falta='#8b857e')[n]; mm = mat(c, .25); zc = 1.62
    for s in (-1, 1):
        for k in (-1, 1): caja((s*.5, -.03, zc+k*.6), (s*.13, .0, zc+k*.64), mm, 0, f); caja((s*.5, -.03, zc+k*.64), (s*.46, .0, zc+k*.18), mm, 0, f)
    if n == 'falta': panel([R(-.42, -.7, zc-.5), R(.42, -.7, zc-.5), R(.42, -.1, zc+.6), R(-.42, -.1, zc+.6)], mm); continue
    panel([R(-.72, -1.1, zc-.8), R(.72, -1.1, zc-.8), R(.72, -.1, zc+.85), R(-.72, -.1, zc+.85)], mat('#8f8f8f', .03, f'{ft}{n}.png'))
for q, x, y, g, c in (('t', -5, 1.25, -90, '#ffb347'), ('v', -5, 6.25, -90, '#9dffc0'), ('a', -10.5, 6.25, 90, '#dfeaff')):   # marcos con luz
    f = tr(x, y, g); caja((-.85, -.05, 1.3), (.85, .0, H-.02), mat('#b8862f' if q == 't' else '#b9bcc0', r=.35), .02, f); panel([f((-.76, -.06, 1.38)), f((.76, -.06, 1.38)), f((.76, -.06, H-.1)), f((-.76, -.06, H-.1))], mat(c, 1.1))

# barra central con los flecos de colores (el techito va levantado para que se vea)
for a, b in (((-1.9, 8), (1.9, 8.55)), ((-1.9, 11.25), (1.9, 11.8)), ((-1.9, 8.55), (-1.35, 11.25)), ((1.35, 8.55), (1.9, 11.25))): caja((*a, 0), (*b, 1.02), mat('#a8552a', r=.5)); caja((a[0]-.05, a[1]-.05, 1.02), (b[0]+.05, b[1]+.05, 1.08), mat('#e6e8ea', r=.2))
import colorsys
def tono(t): t %= 1; k = [(0, .72), (.1, .6), (.24, .5), (.38, .33), (.5, .16), (.64, .09), (.78, .01), (.9, -.08), (1, -.2)]; i = next(i for i in range(8) if t <= k[i+1][0]); (a, u), (b, v) = k[i], k[i+1]; return (u+(v-u)*(t-a)/(b-a)) % 1
S = 1.75; per = [((-S, 9.9-S), (S, 9.9-S)), ((S, 9.9-S), (S, 9.9+S)), ((S, 9.9+S), (-S, 9.9+S)), ((-S, 9.9+S), (-S, 9.9-S))]
for l, (a, b) in enumerate(per):
    for i in range(58): t = (i+.5)/58; k = (l+t)/4; c = '#%02x%02x%02x' % tuple(int(v*255) for v in colorsys.hsv_to_rgb(round(tono(t)*40)/40, .85, 1)); x, y = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t; dx, dy = ((.024, .004) if l % 2 == 0 else (.004, .024)); caja((x-dx, y-dy, 1.75+.12*math.sin(i*2.3)), (x+dx, y+dy, 2.75), mat(c, .45))
for l, (a, b) in enumerate(per): caja((min(a[0], b[0])-.09, min(a[1], b[1])-.09, 2.75), (max(a[0], b[0])+.09, max(a[1], b[1])+.09, 2.85+.01*(l % 2)), FE)

# plantas y árboles
import random; random.seed(3); G = [mat(c, r=.9) for c in ('#4f7a35', '#3a6130', '#6b9443')]
def mata(x, y, z, r, n, l):
    for i in range(n): a, e = random.uniform(0, 6.28), random.uniform(.3, 1.3); d = Vector((math.cos(a)*math.cos(e), math.sin(a)*math.cos(e), math.sin(e))); p = Vector((x, y, z))+d*r*random.uniform(.2, 1); s = d.cross(Vector((0, 0, 1))).normalized()*l*.22; q = p+d*l; malla([tuple(p-s), tuple(p+s), tuple(q)], [(0, 1, 2)], G[i % 3])
for p in P['plantas']: x, y, z = p['en']; y = min(y, 26.4); cilindro((x, y), .22, z, z+.42, mat('#e9e5dc')); mata(x, y, z+.42, .12, 60, .5)
mata(0, -6, -1.9, .7, 220, .7)
for x, y in ((-10.5, -9), (10.5, -9.5), (-11, -14.5), (11.5, -15)): cilindro((x, y), .16, -2.4, .2, mat('#5a3d28'), 8); mata(x, y, .2, 1.5, 900, .6)

# luz, cámara y foto
esc.world = bpy.data.worlds.new('w'); esc.world.use_nodes = True; bg = esc.world.node_tree.nodes['Background']; bg.inputs[0].default_value = (.8, .88, 1, 1); bg.inputs[1].default_value = .95
s = bpy.data.lights.new('s', 'SUN'); s.energy = 2.6; s.angle = rad(6); s.color = (1, .93, .82); o = bpy.data.objects.new('s', s); o.rotation_euler = (rad(38), rad(-22), 0); col.objects.link(o)
ca = bpy.data.cameras.new('c'); ca.lens = 53; co = bpy.data.objects.new('c', ca); col.objects.link(co); esc.camera = co; ob = Vector((-.8, 7.7, 0)); el = rad(73); D = 60; co.location = ob+Vector((0, -math.cos(el)*D, math.sin(el)*D)); co.rotation_euler = (math.pi/2-el, 0, 0)
esc.render.engine = 'CYCLES'; esc.cycles.samples = int(sys.argv[3]) if len(sys.argv) > 3 else 48; esc.cycles.use_denoising = True; esc.cycles.max_bounces = 5; esc.view_settings.view_transform = 'AgX'; esc.view_settings.look = 'AgX - Medium High Contrast'; esc.view_settings.exposure = .45
esc.render.resolution_x, esc.render.resolution_y = 1600, 2000; esc.render.resolution_percentage = int(sys.argv[4]) if len(sys.argv) > 4 else 100; bpy.context.view_layer.update(); esc.render.filepath = os.path.abspath(SAL); bpy.ops.render.render(write_still=True)
PT = dict(galeria=(0, -1.5, 0), escaleras=(0, -9.4, -2.4), trepador=(-7.75, .3, 0), palos=(-7.75, 6.3, 0), vitrinas=(0, 2.6, 0), barra=(0, 9.9, 2.8), pasillo=(0, 17.2, 0), mascaras=(9.9, 18.2, 0), botellas=(-9.5, 17.5, 0), cocina=(-9.5, 13.5, 0), tienda=(-12.55, 10.1, 0), deposito=(-12.55, 7.75, 0), pasotienda=(-7.7, 10, 0), bar=(8.7, 9.9, 0), asientos=(8.7, 1.2, 0), sofa=(-10.75, .2, H), masc=(9.3, 18.6, 0), falta=(11.9, 15.75, 1.6), mesitas=(-10.8, 21.1, .8), balcon=(-1.5, 21, 0), patio=(-1, 24.8, -2.4), vit=(4.75, 2.6, H), peri=(-4.75, 2.6, H), garr=(-14.2, 17.35, H), fras=(-4.75, 16.5, H))
json.dump({k: [v.x, 1-v.y] for k, p in PT.items() for v in [world_to_camera_view(esc, co, Vector(p))]}, open(SAL+'.json', 'w'))
