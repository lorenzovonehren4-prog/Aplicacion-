# Baja muebles y materiales libres (CC0) de Poly Haven a una carpeta de trabajo que no va al repo.
# Uso: python3 blender/bajar.py <carpeta>
import json, os, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
W = os.path.abspath(sys.argv[1])
MODELOS = '''Sofa_01 ArmChair_01 GreenChair_01 Ottoman_01 painted_wooden_chair_02 painted_wooden_bench round_wooden_table_02
WoodenTable_01 coffee_table_round_01 Chandelier_03 lantern_chandelier_01 bar_chair_round_01 wine_bottles_01 potted_plant_04 fern_02
brass_vase_03 fancy_picture_frame_01 ornate_mirror_01 dining_chair_02 side_table_01 planter_pot_clay chinese_cabinet marble_bust_01
brass_pot_01 ceramic_vase_01 wooden_candlestick anthurium_botany_01 street_lamp_02'''.split()
TEXTURAS = '''herringbone_parquet old_wood_floor patio_tiles marble_01 cobblestone_floor_08 leafy_grass dark_wood painted_plaster_wall'''.split()
def abrir(u):
    for i in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'curl/8'}), timeout=40).read()
        except Exception as e: err = e
    raise err
def guarda(u, p):
    if os.path.exists(p): return
    os.makedirs(os.path.dirname(p), exist_ok=True)
    d = abrir(u); open(p, 'wb').write(d)
tareas = []
def ficha(n):
    return n, json.loads(abrir('https://api.polyhaven.com/files/' + n))
with ThreadPoolExecutor(12) as ex:
    for n, f in ex.map(ficha, MODELOS + TEXTURAS):
        if n in MODELOS:
            g = f['gltf']['1k']['gltf']; d = f'{W}/modelos/{n}'
            tareas.append((g['url'], f'{d}/{n}.gltf'))
            for r, x in g['include'].items():
                p = os.path.normpath(f'{d}/{r}')
                if p.startswith(d + os.sep): tareas.append((x['url'], p))
        else:
            for k, m in (('Diffuse', 'diff'), ('nor_gl', 'nor'), ('arm', 'arm')):
                if k in f: tareas.append((f[k]['1k']['jpg']['url'], f'{W}/texturas/{n}_{m}.jpg'))
    list(ex.map(lambda t: guarda(*t), tareas))
print(len(tareas), 'archivos')
