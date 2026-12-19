# Fotos de estudio de las 5 armas para los menús (app/img/arma-<nombre>.webp), renderizadas en
# Blender con Cycles: los mismos modelos de tools/armas_blender.py, sin manos, fondo transparente.
# Uso:  venv/bin/python tools/fotos_armas.py [-- pistola rifle ...]
import math, os, sys
import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armas_blender as ab

SALIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'app', 'img')
os.makedirs(SALIDA, exist_ok=True)
R = math.radians

# (color base, metálico, rugosidad, extras)
MATS = {
    'acero_negro': ((0.035, 0.037, 0.042), 0.85, 0.3, {}),
    'acero': ((0.55, 0.56, 0.58), 1.0, 0.24, {}),
    'aluminio_negro': ((0.03, 0.032, 0.036), 0.6, 0.38, {}),
    'aluminio_gris': ((0.07, 0.075, 0.08), 0.75, 0.34, {}),
    'polimero': ((0.018, 0.019, 0.021), 0.0, 0.5, {}),
    'polimero_od': ((0.075, 0.085, 0.05), 0.0, 0.62, {}),
    'goma_grip': ((0.01, 0.01, 0.011), 0.0, 0.9, {'bump': 0.5}),
    'goma': ((0.008, 0.008, 0.009), 0.0, 0.88, {}),
    'guante': ((0.05, 0.045, 0.04), 0.0, 0.9, {}),
    'tela': ((0.06, 0.07, 0.055), 0.0, 0.95, {}),
    'blanco': ((0.9, 0.9, 0.9), 0.0, 0.4, {'emision': 0.6}),
    'laton': ((0.8, 0.55, 0.22), 1.0, 0.22, {}),
    'lente': ((0.01, 0.02, 0.06), 0.2, 0.03, {'capa': 1.0}),
    'vidrio_rd': ((0.7, 1.0, 0.95), 0.0, 0.02, {'vidrio': True}),
}


def material(nombre):
    if nombre in bpy.data.materials: return bpy.data.materials[nombre]
    col, met, rug, ex = MATS.get(nombre, MATS['polimero'])
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1)
    b.inputs['Metallic'].default_value = met
    b.inputs['Roughness'].default_value = rug
    if ex.get('capa'): b.inputs['Coat Weight'].default_value = ex['capa']
    if ex.get('emision'):
        b.inputs['Emission Color'].default_value = (1, 1, 1, 1); b.inputs['Emission Strength'].default_value = ex['emision']
    if ex.get('vidrio'):
        b.inputs['Transmission Weight'].default_value = 1.0; b.inputs['Alpha'].default_value = 0.35
    if ex.get('bump'):
        tx = nt.nodes.new('ShaderNodeTexNoise'); tx.inputs['Scale'].default_value = 900
        bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = ex['bump']
        nt.links.new(tx.outputs['Fac'], bu.inputs['Height']); nt.links.new(bu.outputs['Normal'], b.inputs['Normal'])
    # rayones finos en los metales
    if met > 0.5:
        tx = nt.nodes.new('ShaderNodeTexNoise'); tx.inputs['Scale'].default_value = 300; tx.inputs['Detail'].default_value = 8
        mp = nt.nodes.new('ShaderNodeMapRange'); mp.inputs['To Min'].default_value = rug * 0.75; mp.inputs['To Max'].default_value = rug * 1.35
        nt.links.new(tx.outputs['Fac'], mp.inputs['Value']); nt.links.new(mp.outputs['Result'], b.inputs['Roughness'])
    return m


def luz(nombre, tipo, pos, energia, tam, color=(1, 1, 1), mira=(0, 0, 0)):
    d = bpy.data.lights.new(nombre, tipo); d.energy = energia; d.color = color
    if tipo == 'AREA': d.size = tam
    o = bpy.data.objects.new(nombre, d); bpy.context.scene.collection.objects.link(o)
    o.location = pos
    o.rotation_euler = (Vector(mira) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
    return o


def fotografiar(nombre, extra):
    esc = bpy.context.scene
    obs = [o for o in esc.objects if o.type in ('MESH', 'CURVE') and not o.get('cortador')]
    for o in obs:
        o.data.materials.clear(); o.data.materials.append(material(o.get('mat', 'polimero')))
    # caja que envuelve el arma
    dg = bpy.context.evaluated_depsgraph_get()
    pts = [o.matrix_world @ Vector(c) for o in obs for c in o.evaluated_get(dg).bound_box]
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    centro = (mn + mx) / 2; largo = max(mx.y - mn.y, (mx.z - mn.z) * 2)
    # cámara de costado, un poco desde arriba y adelante (el cañón a la derecha)
    cd = bpy.data.cameras.new('cam'); cd.lens = 85; cd.sensor_width = 36
    cam = bpy.data.objects.new('cam', cd); esc.collection.objects.link(cam); esc.camera = cam
    dist = largo * 3.0
    dirc = Vector((math.cos(R(14)) * math.cos(R(-16)), math.sin(R(-16)) * math.cos(R(14)), math.sin(R(14))))
    cam.location = centro + dirc * dist
    cam.rotation_euler = (centro - cam.location).to_track_quat('-Z', 'Y').to_euler()
    # estudio: luz principal cálida arriba, contraluz frío y relleno suave
    L = largo
    luz('clave', 'AREA', centro + Vector((L * 0.9, -L * 0.6, L * 1.4)), 60 * L * L, L * 1.4, (1, 0.95, 0.88), centro)
    luz('contra', 'AREA', centro + Vector((-L * 1.2, L * 0.9, L * 0.6)), 110 * L * L, L * 0.8, (0.7, 0.82, 1), centro)
    luz('borde', 'AREA', centro + Vector((-L * 0.4, -L * 1.3, L * 0.2)), 45 * L * L, L * 0.6, (1, 0.7, 0.45), centro)
    luz('relleno', 'AREA', centro + Vector((L * 1.5, L * 0.4, -L * 0.3)), 14 * L * L, L * 2, (1, 1, 1), centro)
    w = bpy.data.worlds.new('mundo'); esc.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.06, 0.065, 0.075, 1)
    w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.25
    # render
    esc.render.engine = 'CYCLES'; esc.cycles.device = 'CPU'
    esc.cycles.samples = int(os.environ.get('MUESTRAS', 96)); esc.cycles.use_denoising = True
    esc.render.film_transparent = True
    esc.render.resolution_x, esc.render.resolution_y = 1400, 700
    esc.render.resolution_percentage = int(os.environ.get('PORCENTAJE', 100))
    esc.view_settings.view_transform = 'AgX'; esc.view_settings.look = 'AgX - Medium High Contrast'
    esc.render.image_settings.file_format = 'WEBP'; esc.render.image_settings.color_mode = 'RGBA'
    esc.render.image_settings.quality = 88
    esc.render.filepath = os.path.join(SALIDA, f'arma-{nombre}.webp')
    bpy.ops.render.render(write_still=True)
    print(f'foto {nombre}: {os.path.getsize(esc.render.filepath) // 1024} KB')


ab.mano = lambda *a, **k: []          # sin manos en las fotos
ab.exportar = fotografiar

if __name__ == '__main__':
    quiero = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['pistola', 'escopeta', 'subfusil', 'rifle', 'francotirador']
    for n in quiero: getattr(ab, n)()
    # recorta al arma (con un poco de margen) para que llene las tarjetas
    try:
        from PIL import Image
        for n in quiero:
            p = os.path.join(SALIDA, f'arma-{n}.webp'); im = Image.open(p); im.load(); x0, y0, x1, y1 = im.getbbox()
            m = int(max(x1 - x0, y1 - y0) * 0.04)
            im.crop((max(0, x0 - m), max(0, y0 - m), min(im.width, x1 + m), min(im.height, y1 + m))).save(p, 'WEBP', quality=88, method=6)
    except ImportError:
        print('Sin Pillow: las fotos quedan sin recortar')
