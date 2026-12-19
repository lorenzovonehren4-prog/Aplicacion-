# Modela las 5 armas de Duelo Real en Blender (con código) y las exporta en un formato compacto
# para el juego (app/modelos/<arma>.json). Diseños propios, a tamaño real, sin marcas.
# Uso:  python -m venv venv && venv/bin/pip install bpy==5.3.1
#       venv/bin/python tools/armas_blender.py
# Ejes de Blender: X derecha (grosor), Y adelante (hacia donde apunta el cañón), Z arriba. Metros.
import base64, json, math, os, struct, sys
import bpy, bmesh
from mathutils import Vector, Matrix

SALIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'app', 'modelos')
os.makedirs(SALIDA, exist_ok=True)
R = math.radians


def limpiar():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def _obj(nombre, bm, mat, parte, suave=35):
    me = bpy.data.meshes.new(nombre)
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    try: me.set_sharp_from_angle(angle=R(suave))
    except Exception: pass
    ob = bpy.data.objects.new(nombre, me)
    bpy.context.scene.collection.objects.link(ob)
    ob['mat'] = mat; ob['parte'] = parte
    return ob


def bisel(ob, ancho=0.0012, seg=2, angulo=32):
    if ancho <= 0: return ob
    m = ob.modifiers.new('bisel', 'BEVEL')
    m.width = ancho; m.segments = seg; m.limit_method = 'ANGLE'; m.angle_limit = R(angulo)
    m.harden_normals = True; m.miter_outer = 'MITER_ARC'
    return ob


def perfil(nombre, pts, grosor, x=0.0, mat='polimero', parte='cuerpo', b=0.0012, seg=2):
    """Perfil lateral (lista de (y, z)) extruido a lo ancho (X), centrado en x."""
    bm = bmesh.new()
    vs = [bm.verts.new((x - grosor / 2, y, z)) for y, z in pts]
    f = bm.faces.new(vs)
    r = bmesh.ops.extrude_face_region(bm, geom=[f])
    nv = [e for e in r['geom'] if isinstance(e, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, vec=(grosor, 0, 0), verts=nv)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bisel(_obj(nombre, bm, mat, parte), b, seg)


def planta(nombre, pts, alto, z=0.0, mat='polimero', parte='cuerpo', b=0.0012, seg=2):
    """Perfil visto desde arriba (lista de (x, y)) extruido hacia arriba (Z)."""
    bm = bmesh.new()
    vs = [bm.verts.new((x, y, z - alto / 2)) for x, y in pts]
    f = bm.faces.new(vs)
    r = bmesh.ops.extrude_face_region(bm, geom=[f])
    nv = [e for e in r['geom'] if isinstance(e, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, vec=(0, 0, alto), verts=nv)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bisel(_obj(nombre, bm, mat, parte), b, seg)


def caja(nombre, tam, pos, mat='polimero', parte='cuerpo', b=0.0008, rot=None, seg=2):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=tam, verts=bm.verts)
    if rot: bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(R(rot[1]), 3, rot[0]), verts=bm.verts)
    bmesh.ops.translate(bm, vec=pos, verts=bm.verts)
    return bisel(_obj(nombre, bm, mat, parte), b, seg)


def cil(nombre, r1, largo, pos, mat='acero', parte='cuerpo', eje='Y', seg=32, r2=None, b=0.0006, hueco=0.0):
    """Cilindro (o cono si r2) a lo largo de un eje, centrado en pos. hueco = radio del agujero."""
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r1, radius2=r2 if r2 is not None else r1, depth=largo)
    rot = {'Y': Matrix.Rotation(R(-90), 3, 'X'), 'X': Matrix.Rotation(R(90), 3, 'Y'), 'Z': Matrix.Identity(3)}[eje]
    bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=rot, verts=bm.verts)
    bmesh.ops.translate(bm, vec=pos, verts=bm.verts)
    ob = bisel(_obj(nombre, bm, mat, parte, suave=40), b, 2, 40)
    if hueco:
        c = cil(nombre + '_h', hueco, largo * 1.2, pos, eje=eje, seg=seg, b=0)
        cortar(ob, c)
    return ob


def cortar(ob, cutter, op='DIFFERENCE'):
    m = ob.modifiers.new('bool', 'BOOLEAN')
    m.object = cutter; m.operation = op; m.solver = 'EXACT'
    # el boolean va antes del bisel para que el corte también quede biselado
    n = len(ob.modifiers)
    if n > 1: ob.modifiers.move(n - 1, 0)
    cutter.hide_render = True; cutter.hide_viewport = True
    cutter['cortador'] = True
    return ob


def ranuras(ob, tam, inicio, paso, n, eje='Y'):
    """Corta n ranuras iguales (cajas tam) empezando en inicio y avanzando paso por el eje."""
    for i in range(n):
        p = list(inicio)
        k = 'XYZ'.index(eje); p[k] += paso * i
        cortar(ob, caja('_r', tam, p, b=0))
    return ob


def curva_tubo(nombre, puntos, radio, mat='guante', parte='cuerpo', radios=None):
    """Tubo suave siguiendo puntos (para dedos)."""
    cu = bpy.data.curves.new(nombre, 'CURVE'); cu.dimensions = '3D'
    sp = cu.splines.new('NURBS'); sp.points.add(len(puntos) - 1)
    for i, p in enumerate(puntos):
        sp.points[i].co = (p[0], p[1], p[2], 1)
        sp.points[i].radius = (radios[i] if radios else 1.0)
    sp.use_endpoint_u = True; sp.order_u = 3
    cu.bevel_depth = radio; cu.bevel_resolution = 4; cu.use_fill_caps = True; cu.resolution_u = 6
    ob = bpy.data.objects.new(nombre, cu); bpy.context.scene.collection.objects.link(ob)
    ob['mat'] = mat; ob['parte'] = parte
    return ob


def suavizar(ob, nivel=2):
    m = ob.modifiers.new('sub', 'SUBSURF'); m.levels = nivel; m.render_levels = nivel
    return ob


# ---------------- Manos (guantes tácticos) ----------------
def mano(nombre, centro, inclin=0.0, ancho_mango=0.03, largo_mango=0.06, lado=1, sin_pulgar=False, parte='cuerpo'):
    """Mano con guante agarrando un mango vertical centrado en `centro`, inclinado `inclin` grados
    hacia atrás. lado=1 derecha (pulgar a la izquierda del arma)."""
    cx, cy, cz = centro
    rot = Matrix.Rotation(R(inclin), 4, 'X')
    T = lambda v: (Matrix.Translation(centro) @ rot @ Vector((v[0], v[1], v[2], 1))).to_3d()
    a = ancho_mango / 2 + 0.006
    obs = []
    # palma: detrás y al costado derecho del mango
    p = caja(nombre + '_palma', (0.04, 0.034, 0.08), (0, 0, 0), mat='guante', b=0)
    suavizar(p, 2)
    p.matrix_world = Matrix.Translation(T((lado * 0.01, -a - 0.01, -0.012))) @ rot
    obs.append(p)
    # dedos envolviendo el frente del mango
    for i in range(4):
        z = 0.016 - i * 0.0185
        pts = [(lado * (a + 0.006), -a * 0.6, z), (lado * a * 0.95, a * 0.55, z), (lado * a * 0.1, a + 0.009, z - 0.002), (-lado * a * 0.8, a * 0.7, z - 0.004), (-lado * (a + 0.003), -0.002, z - 0.005)]
        obs.append(curva_tubo(f'{nombre}_dedo{i}', [T(q) for q in pts], 0.0085 - i * 0.0006, parte=parte))
    if not sin_pulgar:
        pts = [(lado * 0.016, -a - 0.006, 0.03), (-lado * 0.004, -a + 0.002, 0.035), (-lado * (a + 0.006), 0.0, 0.03), (-lado * (a + 0.006), a * 0.6, 0.02)]
        obs.append(curva_tubo(nombre + '_pulgar', [T(q) for q in pts], 0.009, parte=parte))
    # puño y manga
    # muñeca y antebrazo: salen de la palma hacia atrás (hacia la cámara) y abajo
    m = cil(nombre + '_puno', 0.024, 0.07, (0, 0, 0), mat='guante', eje='Y', seg=24, b=0, r2=0.021)
    suavizar(m, 1)
    m.matrix_world = Matrix.Translation(T((lado * 0.01, -a - 0.04, -0.045))) @ rot @ Matrix.Rotation(R(38), 4, 'X')
    s = cil(nombre + '_manga', 0.036, 0.22, (0, 0, 0), mat='tela', eje='Y', seg=28, b=0, r2=0.03)
    s.matrix_world = Matrix.Translation(T((lado * 0.012, -a - 0.15, -0.13))) @ rot @ Matrix.Rotation(R(38), 4, 'X')
    cil(nombre + '_puno_manga', 0.032, 0.03, (0, 0, 0), mat='tela', eje='Y', seg=28, b=0).matrix_world = Matrix.Translation(T((lado * 0.012, -a - 0.07, -0.07))) @ rot @ Matrix.Rotation(R(38), 4, 'X')
    obs.append(bpy.data.objects[nombre + '_puno_manga'])
    obs += [m, s]
    for o in obs: o['parte'] = parte
    return obs


# ---------------- Exportar ----------------
def exportar(nombre, extra):
    dg = bpy.context.evaluated_depsgraph_get()
    grupos = {}
    for ob in list(bpy.context.scene.objects):
        if ob.get('cortador') or ob.type not in ('MESH', 'CURVE'): continue
        ev = ob.evaluated_get(dg)
        me = ev.to_mesh()
        if me is None: continue
        me.calc_loop_triangles()
        mw = ob.matrix_world
        nm = mw.to_3x3().inverted().transposed()
        cn = me.corner_normals if hasattr(me, 'corner_normals') else None
        clave = (ob.get('parte', 'cuerpo'), ob.get('mat', 'polimero'))
        g = grupos.setdefault(clave, {'v': [], 'n': [], 'i': [], 'mapa': {}})
        for tri in me.loop_triangles:
            for li in tri.loops:
                vi = me.loops[li].vertex_index
                n = cn[li].vector if cn is not None else me.loops[li].normal
                co = mw @ me.vertices[vi].co
                nn = (nm @ n).normalized()
                # Blender (x, y, z) -> juego (x, z, -y): el cañón queda hacia -Z
                k = (round(co.x, 5), round(co.y, 5), round(co.z, 5), round(nn.x, 2), round(nn.y, 2), round(nn.z, 2))
                idx = g['mapa'].get(k)
                if idx is None:
                    idx = len(g['v']) // 3
                    g['mapa'][k] = idx
                    g['v'] += [co.x, co.z, -co.y]; g['n'] += [nn.x, nn.z, -nn.y]
                g['i'].append(idx)
        ev.to_mesh_clear()
    partes = []; tris = 0
    for (parte, mat), g in grupos.items():
        v = g['v']
        mn = [min(v[k::3]) for k in range(3)]; mx = [max(v[k::3]) for k in range(3)]
        esc = [max(1e-6, (mx[k] - mn[k]) / 65534) for k in range(3)]
        pos = struct.pack(f'<{len(v)}h', *[int(round((v[j] - mn[j % 3]) / esc[j % 3])) - 32767 for j in range(len(v))])
        nor = struct.pack(f'<{len(g["n"])}b', *[max(-127, min(127, int(round(x * 127)))) for x in g['n']])
        nv = len(v) // 3
        idx = struct.pack(f'<{len(g["i"])}{"H" if nv < 65536 else "I"}', *g['i'])
        tris += len(g['i']) // 3
        partes.append({'parte': parte, 'mat': mat, 'min': mn, 'esc': esc, 'nv': nv, 'i32': nv >= 65536,
                       'pos': base64.b64encode(pos).decode(), 'nor': base64.b64encode(nor).decode(), 'idx': base64.b64encode(idx).decode()})
    conv = lambda p: [p[0], p[2], -p[1]]
    datos = {'nombre': nombre, 'partes': partes}
    for k, p in extra.items(): datos[k] = conv(p)
    with open(os.path.join(SALIDA, nombre + '.json'), 'w') as f: json.dump(datos, f, separators=(',', ':'))
    print(f'{nombre}: {tris} triángulos, {len(partes)} grupos, {os.path.getsize(os.path.join(SALIDA, nombre + ".json")) // 1024} KB')


# =====================================================================
# PISTOLA: armazón de polímero, corredera de acero con estrías, mira con puntos.
# =====================================================================
def pistola():
    limpiar()
    # corredera
    c = perfil('corredera', [(-0.095, 0.012), (0.091, 0.012), (0.095, 0.017), (0.095, 0.036), (0.089, 0.0425), (-0.090, 0.0425), (-0.095, 0.037)], 0.0245, mat='acero_negro', parte='corredera', b=0.0016, seg=3)
    for s in (-1, 1):
        ranuras(c, (0.004, 0.0011, 0.022), (s * 0.0128, -0.088, 0.028), 0.0026, 9)   # estrías de atrás
        ranuras(c, (0.004, 0.0011, 0.014), (s * 0.0128, 0.060, 0.030), 0.0026, 5)    # estrías de adelante
    cortar(c, caja('_vent', (0.010, 0.032, 0.012), (0.0045, 0.012, 0.042), b=0))    # ventana de expulsión
    cortar(c, cil('_boca', 0.0062, 0.02, (0, 0.095, 0.026), b=0))
    cil('canon', 0.0058, 0.11, (0, 0.04, 0.026), mat='acero', parte='corredera', hueco=0.0045)
    caja('recamara', (0.0085, 0.03, 0.009), (0.0045, 0.012, 0.037), mat='acero', parte='corredera', b=0.0005)
    # miras con puntos blancos
    caja('mira_d', (0.0035, 0.004, 0.006), (0, 0.084, 0.0455), mat='acero_negro', parte='corredera')
    cil('punto_d', 0.0011, 0.001, (0, 0.082, 0.0465), mat='blanco', parte='corredera', seg=12, b=0)
    caja('mira_t', (0.016, 0.006, 0.0055), (0, -0.083, 0.045), mat='acero_negro', parte='corredera')
    cortar(bpy.data.objects['mira_t'], caja('_mt', (0.0038, 0.01, 0.004), (0, -0.083, 0.0475), b=0))
    for s in (-1, 1): cil(f'punto_t{s}', 0.001, 0.001, (s * 0.0045, -0.0858, 0.0455), mat='blanco', parte='corredera', seg=12, b=0)
    # armazón
    f = perfil('armazon', [(-0.090, 0.0125), (0.092, 0.0125), (0.092, -0.003), (0.035, -0.003), (0.031, -0.014), (0.023, -0.028), (0.010, -0.0345), (-0.022, -0.0345), (-0.034, -0.030), (-0.041, -0.042), (-0.058, -0.103), (-0.063, -0.108), (-0.093, -0.108), (-0.096, -0.102), (-0.082, -0.042), (-0.085, -0.012), (-0.099, 0.003), (-0.099, 0.0125)], 0.0225, mat='polimero', b=0.0022, seg=3)
    cortar(f, perfil('_guarda', [(0.026, -0.002), (0.024, -0.015), (0.017, -0.026), (0.006, -0.0295), (-0.022, -0.0295), (-0.031, -0.026), (-0.033, -0.002)], 0.05, b=0))
    ranuras(f, (0.03, 0.0035, 0.0028), (0, 0.052, -0.0035), 0.011, 4)                 # riel de accesorios
    for s in (-1, 1): cortar(f, perfil('_dedo', [(-0.036, -0.028), (-0.032, -0.008), (0.005, -0.008), (0.004, -0.010)], 0.004, x=s * 0.0115, b=0))
    # textura del mango: placas con relieve (material de goma texturizada)
    for s in (-1, 1):
        perfil(f'mango{s}', [(-0.045, -0.045), (-0.059, -0.096), (-0.088, -0.096), (-0.080, -0.047)], 0.0016, x=s * 0.0112, mat='goma_grip', b=0.0007)
    perfil('gatillo', [(0.004, -0.004), (0.009, -0.012), (0.0085, -0.022), (0.003, -0.0265), (0.0005, -0.0245), (0.0035, -0.014), (0.0, -0.004)], 0.0065, mat='polimero', parte='gatillo', b=0.0012)
    caja('seguro_gat', (0.0018, 0.003, 0.008), (0, 0.0045, -0.016), mat='acero_negro', parte='gatillo', b=0.0003)
    caja('retenida', (0.002, 0.016, 0.004), (-0.0122, -0.012, 0.009), mat='acero_negro', b=0.0006)
    caja('desarme', (0.0018, 0.006, 0.005), (-0.012, 0.012, 0.006), mat='acero_negro', b=0.0006)
    caja('boton_carg', (0.004, 0.006, 0.006), (-0.0115, -0.038, -0.031), mat='polimero', b=0.0012)
    # cargador (se cae al recargar)
    perfil('cargador_cuerpo', [(-0.052, -0.04), (-0.064, -0.106), (-0.089, -0.106), (-0.080, -0.04)], 0.0185, mat='acero_negro', parte='cargador', b=0.001)
    perfil('cargador_base', [(-0.0605, -0.106), (-0.064, -0.114), (-0.093, -0.114), (-0.0935, -0.106)], 0.0235, mat='polimero', parte='cargador', b=0.0016)
    mano('md', (0, -0.072, -0.07), inclin=-18, ancho_mango=0.023, largo_mango=0.06)
    exportar('pistola', {'boca': (0, 0.098, 0.026), 'mira': (0, -0.085, 0.0465), 'casquillo': (0.008, 0.012, 0.04)})


# =====================================================================
# ESCOPETA de corredera: cajón de aluminio, tubo de cartuchos, guardamanos con surcos.
# =====================================================================
def escopeta():
    limpiar()
    caj = perfil('cajon', [(-0.08, -0.005), (0.13, -0.005), (0.135, 0.004), (0.135, 0.04), (0.126, 0.048), (-0.07, 0.048), (-0.08, 0.04)], 0.032, mat='aluminio_negro', b=0.003, seg=3)
    cortar(caj, caja('_ventana', (0.012, 0.07, 0.022), (0.012, 0.045, 0.027), b=0))
    cortar(caj, caja('_carga', (0.02, 0.07, 0.01), (0, 0.04, -0.004), b=0))
    caja('riel_sup', (0.016, 0.16, 0.004), (0, 0.035, 0.050), mat='aluminio_negro', b=0.0006)
    ranuras(bpy.data.objects['riel_sup'], (0.03, 0.0035, 0.0025), (0, -0.04, 0.0518), 0.01, 16)
    cil('canon', 0.0115, 0.56, (0, 0.41, 0.03), mat='acero_negro', hueco=0.0092)
    cil('tubo', 0.0118, 0.44, (0, 0.35, 0.005), mat='acero_negro')
    cil('tapa_tubo', 0.0128, 0.03, (0, 0.585, 0.005), mat='acero_negro', seg=12, b=0.001)
    caja('abrazadera', (0.026, 0.016, 0.044), (0, 0.55, 0.017), mat='acero_negro', b=0.002)
    cil('punto', 0.0022, 0.004, (0, 0.67, 0.0435), mat='laton', eje='Z', seg=12, b=0.0005)
    # guardamanos (corredera) con surcos
    b_ = cil('bomba', 0.02, 0.17, (0, 0.27, 0.008), mat='polimero', parte='bomba', seg=36, b=0.003)
    for i in range(9):
        cortar(b_, cil('_surco', 0.03, 0.004, (0, 0.205 + i * 0.016, 0.008), seg=36, b=0, hueco=0.019))
    caja('brazo_bomba', (0.034, 0.1, 0.008), (0, 0.17, 0.006), mat='acero_negro', parte='bomba', b=0.001)
    # culata con empuñadura de pistola
    perfil('culata', [(-0.08, 0.044), (-0.08, -0.004), (-0.095, -0.03), (-0.11, -0.075), (-0.13, -0.11), (-0.15, -0.11), (-0.15, -0.085), (-0.17, -0.06), (-0.40, -0.07), (-0.42, -0.075), (-0.43, -0.07), (-0.43, 0.045), (-0.41, 0.05), (-0.16, 0.042), (-0.10, 0.05)], 0.034, mat='polimero', b=0.004, seg=3)
    perfil('cantonera', [(-0.43, -0.073), (-0.445, -0.072), (-0.445, 0.047), (-0.43, 0.047)], 0.036, mat='goma', b=0.003)
    for s in (-1, 1): perfil(f'grip{s}', [(-0.098, -0.03), (-0.115, -0.075), (-0.132, -0.1), (-0.148, -0.098), (-0.135, -0.07), (-0.12, -0.03)], 0.0016, x=s * 0.0172, mat='goma_grip', b=0.0006)
    perfil('guardamonte', [(0.03, -0.004), (0.028, -0.025), (0.018, -0.04), (-0.03, -0.04), (-0.04, -0.035), (-0.075, -0.004)], 0.012, mat='aluminio_negro', b=0.0015)
    cortar(bpy.data.objects['guardamonte'], perfil('_g', [(0.022, -0.002), (0.02, -0.022), (0.012, -0.034), (-0.025, -0.034), (-0.034, -0.03), (-0.05, -0.002)], 0.05, b=0))
    perfil('gatillo', [(0.002, -0.004), (0.008, -0.014), (0.007, -0.026), (0.001, -0.03), (-0.002, -0.026), (0.002, -0.014), (-0.002, -0.004)], 0.007, mat='acero_negro', parte='gatillo', b=0.0012)
    cil('seguro', 0.0035, 0.036, (0, -0.06, 0.04), mat='acero_negro', eje='X', seg=14, b=0.0006)
    mano('md', (0, -0.125, -0.07), inclin=-28, ancho_mango=0.032)
    mano('mi', (0, 0.27, -0.005), inclin=10, ancho_mango=0.04, lado=-1, parte='bomba')
    exportar('escopeta', {'boca': (0, 0.69, 0.03), 'mira': (0, 0.67, 0.047), 'casquillo': (0.02, 0.05, 0.03)})


# =====================================================================
# SUBFUSIL "cuadrado": cajón rectangular de acero estampado, culata plegable de alambre.
# =====================================================================
def subfusil():
    limpiar()
    caj = perfil('cajon', [(-0.12, -0.012), (0.15, -0.012), (0.155, -0.006), (0.155, 0.052), (0.15, 0.058), (-0.115, 0.058), (-0.12, 0.052)], 0.036, mat='acero_negro', b=0.002, seg=3)
    for s in (-1, 1):
        for i in range(5): cortar(caj, cil('_vent', 0.0055, 0.02, (s * 0.018, 0.07 + i * 0.017, 0.026), eje='X', seg=20, b=0))
        cortar(caj, caja('_canal', (0.004, 0.13, 0.003), (s * 0.0185, -0.04, 0.045), b=0))
    cortar(caj, caja('_exp', (0.012, 0.045, 0.02), (0.016, 0.005, 0.03), b=0))
    caja('perno', (0.01, 0.04, 0.016), (0.012, 0.005, 0.03), mat='acero', b=0.0008)
    caja('riel', (0.018, 0.2, 0.005), (0, -0.0, 0.0605), mat='aluminio_negro', b=0.0006)
    ranuras(bpy.data.objects['riel'], (0.03, 0.0035, 0.003), (0, -0.09, 0.0625), 0.01, 19)
    caja('alza', (0.02, 0.016, 0.018), (0, -0.09, 0.072), mat='acero_negro', b=0.0015)
    cortar(bpy.data.objects['alza'], cil('_ap', 0.003, 0.03, (0, -0.09, 0.075), b=0))
    caja('guion_base', (0.02, 0.014, 0.014), (0, 0.13, 0.07), mat='acero_negro', b=0.0015)
    caja('guion', (0.0025, 0.004, 0.012), (0, 0.13, 0.081), mat='acero_negro', b=0.0005)
    cil('canon', 0.0085, 0.05, (0, 0.175, 0.028), mat='acero_negro', hueco=0.0048)
    cil('tuerca', 0.012, 0.016, (0, 0.157, 0.028), mat='acero_negro', seg=6, b=0.001)
    cil('palanca', 0.0045, 0.022, (-0.028, 0.08, 0.042), mat='acero', eje='X', seg=12, b=0.0006)
    cil('pomo', 0.0065, 0.008, (-0.04, 0.08, 0.042), mat='polimero', eje='X', seg=16, b=0.001)
    # empuñadura y guardamonte
    perfil('empunadura', [(-0.035, -0.012), (-0.045, -0.04), (-0.06, -0.1), (-0.062, -0.106), (-0.09, -0.106), (-0.092, -0.1), (-0.075, -0.04), (-0.07, -0.012)], 0.03, mat='polimero', b=0.003, seg=3)
    for s in (-1, 1): perfil(f'grip{s}', [(-0.047, -0.035), (-0.06, -0.095), (-0.085, -0.095), (-0.073, -0.038)], 0.0016, x=s * 0.0152, mat='goma_grip', b=0.0006)
    perfil('guardamonte', [(0.04, -0.011), (0.036, -0.03), (0.02, -0.04), (-0.04, -0.04), (-0.045, -0.011)], 0.012, mat='acero_negro', b=0.0012)
    cortar(bpy.data.objects['guardamonte'], perfil('_g', [(0.034, -0.009), (0.03, -0.026), (0.018, -0.035), (-0.045, -0.035), (-0.045, -0.009)], 0.05, b=0))
    perfil('gatillo', [(0.004, -0.012), (0.009, -0.02), (0.008, -0.03), (0.003, -0.033), (0.0, -0.03), (0.003, -0.02), (0.0, -0.012)], 0.0065, mat='acero_negro', parte='gatillo', b=0.001)
    # brocal y cargador recto
    caja('brocal', (0.03, 0.03, 0.03), (0, 0.075, -0.025), mat='acero_negro', b=0.002)
    perfil('cargador', [(0.062, -0.03), (0.088, -0.03), (0.09, -0.19), (0.088, -0.196), (0.062, -0.196), (0.06, -0.19)], 0.022, mat='acero_negro', parte='cargador', b=0.0015)
    caja('carg_base', (0.026, 0.032, 0.008), (0, 0.075, -0.198), mat='polimero', parte='cargador', b=0.002)
    for i in range(3): caja(f'carg_nerv{i}', (0.0232, 0.003, 0.11), (0, 0.068 + i * 0.007, -0.11), mat='acero_negro', parte='cargador', b=0.0004)
    # culata plegable de alambre
    for s in (-1, 1):
        cil(f'cul_barra{s}', 0.0045, 0.24, (s * 0.014, -0.24, 0.035), mat='acero_negro', seg=14, b=0)
        cil(f'cul_baja{s}', 0.0045, 0.17, (s * 0.014, -0.23, -0.01), mat='acero_negro', seg=14, b=0)
        bpy.data.objects[f'cul_baja{s}'].rotation_euler = (R(-9), 0, 0)
    caja('cul_placa', (0.04, 0.012, 0.085), (0, -0.365, 0.01), mat='polimero', b=0.003)
    caja('cul_bisagra', (0.04, 0.016, 0.02), (0, -0.124, 0.035), mat='acero_negro', b=0.002)
    mano('md', (0, -0.072, -0.065), inclin=-16, ancho_mango=0.03)
    mano('mi', (0, 0.075, -0.1), inclin=4, ancho_mango=0.026, lado=-1)
    exportar('subfusil', {'boca': (0, 0.2, 0.028), 'mira': (0, -0.09, 0.075), 'casquillo': (0.02, 0.005, 0.035)})


# =====================================================================
# RIFLE: carabina con guardamanos de aluminio con ranuras y mira de punto rojo.
# =====================================================================
def rifle():
    limpiar()
    sup = perfil('superior', [(-0.12, 0.0), (0.10, 0.0), (0.10, 0.036), (0.095, 0.04), (-0.115, 0.04), (-0.12, 0.036)], 0.026, mat='aluminio_negro', b=0.002)
    cortar(sup, caja('_exp', (0.012, 0.05, 0.016), (0.012, -0.01, 0.02), b=0))
    caja('tapa_exp', (0.002, 0.05, 0.015), (0.0132, -0.01, 0.019), mat='aluminio_negro', b=0.0004)
    caja('perno', (0.008, 0.045, 0.012), (0.009, -0.01, 0.02), mat='acero', b=0.0006)
    cil('asistencia', 0.0045, 0.014, (0.016, -0.065, 0.03), mat='aluminio_negro', eje='X', seg=16, b=0.0008)
    riel = caja('riel', (0.021, 0.5, 0.006), (0, 0.13, 0.043), mat='aluminio_negro', b=0.0006)
    ranuras(riel, (0.03, 0.0052, 0.004), (0, -0.115, 0.0455), 0.01, 50)
    perfil('palanca_carga', [(-0.12, 0.034), (-0.135, 0.034), (-0.14, 0.038), (-0.14, 0.041), (-0.12, 0.041)], 0.034, mat='aluminio_negro', b=0.001)
    inf = perfil('inferior', [(-0.125, 0.0), (0.09, 0.0), (0.09, -0.012), (0.075, -0.012), (0.072, -0.055), (0.02, -0.055), (0.018, -0.012), (-0.07, -0.016), (-0.115, -0.02), (-0.125, -0.012)], 0.024, mat='aluminio_negro', b=0.0018)
    caja('selector', (0.002, 0.012, 0.005), (-0.0128, -0.04, -0.006), mat='acero_negro', b=0.0004)
    caja('retenida', (0.0025, 0.014, 0.008), (-0.013, 0.0, -0.01), mat='acero_negro', b=0.0005)
    perfil('guardamonte', [(0.018, -0.012), (0.016, -0.038), (-0.045, -0.038), (-0.05, -0.016)], 0.012, mat='aluminio_negro', b=0.0012)
    cortar(bpy.data.objects['guardamonte'], perfil('_g', [(0.013, -0.01), (0.011, -0.033), (-0.045, -0.033), (-0.048, -0.01)], 0.05, b=0))
    perfil('gatillo', [(0.0, -0.012), (0.005, -0.02), (0.004, -0.03), (-0.001, -0.033), (-0.004, -0.03), (-0.001, -0.02), (-0.004, -0.012)], 0.006, mat='acero_negro', parte='gatillo', b=0.001)
    perfil('empunadura', [(-0.05, -0.016), (-0.07, -0.016), (-0.105, -0.1), (-0.103, -0.108), (-0.077, -0.11), (-0.068, -0.1), (-0.045, -0.03)], 0.026, mat='polimero', b=0.003, seg=3)
    for s in (-1, 1): perfil(f'grip{s}', [(-0.055, -0.03), (-0.073, -0.095), (-0.098, -0.097), (-0.075, -0.035)], 0.0015, x=s * 0.0132, mat='goma_grip', b=0.0006)
    # cargador curvo
    pts = []
    for k in range(9):
        t = k / 8; z = -0.05 - t * 0.17; dy = 0.035 * t * t
        pts.append((0.025 + dy + t * 0.012, z))
    pts2 = []
    for k in range(9):
        t = k / 8; z = -0.05 - t * 0.17; dy = 0.035 * t * t
        pts2.append((0.068 + dy + t * 0.03, z))
    perfil('cargador', pts + pts2[::-1], 0.021, mat='aluminio_gris', parte='cargador', b=0.0015)
    for i in range(3): perfil(f'carg_n{i}', [(0.03 + i * 0.012, -0.07), (0.034 + i * 0.012, -0.07), (0.044 + i * 0.016, -0.19), (0.04 + i * 0.016, -0.19)], 0.0226, mat='aluminio_gris', parte='cargador', b=0.0005)
    # guardamanos con ranuras
    gm = cil('guardamanos', 0.024, 0.32, (0, 0.26, 0.018), mat='aluminio_negro', seg=8, b=0.0015, hueco=0.019)
    gm.rotation_euler = (0, R(22.5), 0)
    for s in (-1, 1):
        for i in range(6): cortar(gm, caja('_mlok', (0.02, 0.026, 0.007), (s * 0.022, 0.14 + i * 0.042, 0.018), b=0.002))
    for i in range(6): cortar(gm, caja('_mlok_b', (0.007, 0.026, 0.02), (0, 0.14 + i * 0.042, -0.004), b=0.002))
    cil('tuerca', 0.02, 0.016, (0, 0.105, 0.018), mat='aluminio_negro', seg=24, b=0.001)
    cil('canon', 0.0085, 0.2, (0, 0.5, 0.018), mat='acero_negro', hueco=0.0035)
    cil('bloque_gas', 0.012, 0.022, (0, 0.44, 0.018), mat='acero_negro', seg=16, b=0.001)
    boca = cil('apagallamas', 0.011, 0.055, (0, 0.625, 0.018), mat='acero_negro', seg=24, b=0.0008, hueco=0.006)
    for a in range(6):
        ang = a * math.pi / 3
        c = caja('_ap', (0.004, 0.03, 0.03), (0, 0.635, 0.018), b=0); c.rotation_euler = (0, ang, 0)
        cortar(boca, c)
    # tubo, culata y cantonera
    cil('tubo', 0.0145, 0.2, (0, -0.21, 0.012), mat='aluminio_negro', seg=24, b=0.001)
    perfil('culata', [(-0.17, 0.035), (-0.17, -0.012), (-0.29, -0.045), (-0.315, -0.05), (-0.33, -0.048), (-0.33, 0.04), (-0.3, 0.045), (-0.2, 0.042)], 0.034, mat='polimero', b=0.003, seg=3)
    cortar(bpy.data.objects['culata'], perfil('_cul', [(-0.205, 0.0), (-0.28, -0.025), (-0.3, -0.025), (-0.3, -0.01), (-0.205, -0.0)], 0.05, b=0.002))
    perfil('cantonera', [(-0.33, -0.049), (-0.342, -0.049), (-0.342, 0.043), (-0.33, 0.043)], 0.036, mat='goma', b=0.003)
    # mira de punto rojo
    caja('rd_base', (0.022, 0.05, 0.012), (0, -0.01, 0.052), mat='aluminio_negro', b=0.0015)
    cil('rd_tubo', 0.019, 0.055, (0, -0.01, 0.076), mat='aluminio_negro', seg=32, b=0.0012, hueco=0.0155)
    cil('rd_vidrio', 0.0156, 0.0015, (0, 0.012, 0.076), mat='vidrio_rd', seg=32, b=0)
    cil('rd_perilla', 0.0065, 0.008, (0.023, -0.015, 0.076), mat='aluminio_negro', eje='X', seg=20, b=0.0008)
    cil('rd_perilla2', 0.0065, 0.008, (0, -0.015, 0.098), mat='aluminio_negro', eje='Z', seg=20, b=0.0008)
    mano('md', (0, -0.08, -0.06), inclin=-24, ancho_mango=0.026)
    mano('mi', (0, 0.25, -0.015), inclin=6, ancho_mango=0.048, lado=-1)
    exportar('rifle', {'boca': (0, 0.655, 0.018), 'mira': (0, 0.012, 0.076), 'casquillo': (0.016, -0.01, 0.02)})


# =====================================================================
# FRANCOTIRADOR de cerrojo: chasis, cañón estriado con freno de boca, mira telescópica.
# =====================================================================
def francotirador():
    limpiar()
    perfil('chasis', [(-0.12, 0.005), (0.30, 0.005), (0.31, -0.005), (0.31, -0.03), (0.30, -0.038), (0.06, -0.04), (0.02, -0.03), (-0.04, -0.03), (-0.06, -0.035), (-0.08, -0.12), (-0.11, -0.125), (-0.12, -0.12), (-0.105, -0.05), (-0.13, -0.035), (-0.20, -0.04), (-0.38, -0.085), (-0.42, -0.09), (-0.44, -0.08), (-0.44, 0.04), (-0.40, 0.046), (-0.22, 0.04), (-0.15, 0.02)], 0.042, mat='polimero_od', b=0.004, seg=3)
    cortar(bpy.data.objects['chasis'], perfil('_g', [(0.012, -0.028), (0.01, -0.05), (0.0, -0.058), (-0.04, -0.058), (-0.05, -0.05), (-0.05, -0.028)], 0.05, b=0))
    perfil('guardamonte', [(0.016, -0.03), (0.014, -0.052), (0.002, -0.062), (-0.042, -0.062), (-0.054, -0.052), (-0.058, -0.03)], 0.012, mat='acero_negro', b=0.0012)
    cortar(bpy.data.objects['guardamonte'], perfil('_g2', [(0.011, -0.028), (0.009, -0.048), (0.0, -0.056), (-0.04, -0.056), (-0.05, -0.048), (-0.052, -0.028)], 0.05, b=0))
    perfil('gatillo', [(-0.012, -0.03), (-0.008, -0.04), (-0.009, -0.05), (-0.014, -0.053), (-0.017, -0.05), (-0.014, -0.04), (-0.017, -0.03)], 0.006, mat='acero_negro', parte='gatillo', b=0.001)
    for s in (-1, 1): perfil(f'grip{s}', [(-0.064, -0.045), (-0.082, -0.11), (-0.108, -0.115), (-0.095, -0.05)], 0.0016, x=s * 0.0212, mat='goma_grip', b=0.0006)
    perfil('apoyo', [(-0.22, 0.04), (-0.40, 0.046), (-0.40, 0.06), (-0.24, 0.056)], 0.03, mat='polimero', b=0.004, seg=3)
    perfil('cantonera', [(-0.44, -0.082), (-0.455, -0.082), (-0.455, 0.042), (-0.44, 0.042)], 0.044, mat='goma', b=0.004)
    cil('cajon', 0.0175, 0.24, (0, 0.0, 0.022), mat='acero_negro', seg=32, b=0.001)
    cortar(bpy.data.objects['cajon'], caja('_exp', (0.012, 0.06, 0.016), (0.014, 0.0, 0.028), b=0))
    cil('cerrojo_cuerpo', 0.0105, 0.1, (0, -0.02, 0.022), mat='acero', parte='cerrojo', seg=24, b=0.0006)
    c = cil('cerrojo_palanca', 0.004, 0.05, (0.026, -0.06, 0.016), mat='acero', parte='cerrojo', eje='X', seg=14, b=0)
    c.rotation_euler = (0, R(-25), 0)
    caja('cerrojo_pomo', (0.017, 0.017, 0.017), (0.05, -0.06, 0.005), mat='polimero', parte='cerrojo', b=0.006, seg=3)
    perfil('cargador', [(0.03, -0.028), (0.09, -0.028), (0.088, -0.075), (0.032, -0.075)], 0.03, mat='acero_negro', parte='cargador', b=0.002)
    can = cil('canon', 0.0125, 0.58, (0, 0.41, 0.022), mat='acero_negro', seg=36, r2=0.0098, b=0.0008, hueco=0.0035)
    for a in range(6):
        ang = a * math.pi / 3
        c = caja('_estria', (0.003, 0.36, 0.006), (math.cos(ang) * 0.0118, 0.37, 0.022 + math.sin(ang) * 0.0118), b=0.0012)
        c.rotation_euler = (0, -ang, 0); cortar(can, c)
    fr = caja('freno', (0.026, 0.06, 0.026), (0, 0.725, 0.022), mat='acero_negro', b=0.004, seg=3)
    for i in range(3): cortar(fr, caja('_port', (0.04, 0.008, 0.014), (0, 0.708 + i * 0.016, 0.022), b=0))
    cortar(fr, cil('_bore', 0.004, 0.1, (0, 0.725, 0.022), b=0))
    # bípode plegado
    for s in (-1, 1):
        cil(f'bipode{s}', 0.0045, 0.17, (s * 0.011, 0.2, -0.045), mat='aluminio_negro', seg=14, b=0)
        cil(f'bip_pie{s}', 0.007, 0.02, (s * 0.011, 0.12, -0.045), mat='goma', seg=14, b=0.001)
    caja('bip_base', (0.04, 0.03, 0.016), (0, 0.285, -0.04), mat='aluminio_negro', b=0.002)
    # mira telescópica
    z = 0.083
    cil('mt_tubo', 0.0152, 0.2, (0, 0.0, z), mat='aluminio_negro', seg=40, b=0.0006)
    cil('mt_obj', 0.0152, 0.07, (0, 0.135, z), mat='aluminio_negro', seg=40, r2=0.026, b=0.0008)
    cil('mt_obj2', 0.026, 0.05, (0, 0.195, z), mat='aluminio_negro', seg=40, b=0.0012, hueco=0.0225)
    cil('mt_lente', 0.0228, 0.002, (0, 0.205, z), mat='lente', seg=40, b=0)
    cil('mt_ocular', 0.0152, 0.04, (0, -0.12, z), mat='aluminio_negro', seg=40, r2=0.019, b=0.0008)
    cil('mt_ocular2', 0.02, 0.05, (0, -0.165, z), mat='goma', seg=40, b=0.0015, hueco=0.016)
    cil('mt_lente2', 0.0165, 0.002, (0, -0.16, z), mat='lente', seg=40, b=0)
    cil('mt_torreta', 0.011, 0.02, (0, 0.02, z + 0.022), mat='aluminio_negro', eje='Z', seg=28, b=0.001)
    cil('mt_torreta2', 0.011, 0.02, (0.022, 0.02, z), mat='aluminio_negro', eje='X', seg=28, b=0.001)
    cil('mt_aumento', 0.019, 0.02, (0, -0.095, z), mat='aluminio_negro', seg=28, b=0.0012)
    for k in range(12): cortar(bpy.data.objects['mt_aumento'], caja('_mol', (0.003, 0.03, 0.003), (math.cos(k * math.pi / 6) * 0.019, -0.095, z + math.sin(k * math.pi / 6) * 0.019), b=0))
    for yy in (-0.05, 0.07):
        caja(f'anillo{yy}', (0.036, 0.02, 0.012), (0, yy, 0.052), mat='aluminio_negro', b=0.0015)
        cil(f'anillo_c{yy}', 0.0185, 0.02, (0, yy, z), mat='aluminio_negro', seg=40, b=0.001)
    caja('riel', (0.022, 0.2, 0.006), (0, 0.01, 0.043), mat='aluminio_negro', b=0.0006)
    mano('md', (0, -0.092, -0.08), inclin=-14, ancho_mango=0.03)
    exportar('francotirador', {'boca': (0, 0.76, 0.022), 'mira': (0, -0.16, z), 'casquillo': (0.02, 0.0, 0.028)})


if __name__ == '__main__':
    quiero = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['pistola', 'escopeta', 'subfusil', 'rifle', 'francotirador']
    for n in quiero: globals()[n]()
