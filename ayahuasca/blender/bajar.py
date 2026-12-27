# Baja materiales libres (CC0) de Poly Haven a una carpeta de trabajo que no va al repo.
# Uso: python3 blender/bajar.py <carpeta>
import json, os, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
W = os.path.abspath(sys.argv[1])
TEXTURAS = 'patio_tiles marble_01 cobblestone_floor_08 leafy_grass dark_wood'.split()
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
    for n, f in ex.map(ficha, TEXTURAS):
        for k, m in (('Diffuse', 'diff'), ('nor_gl', 'nor'), ('arm', 'arm')):
            if k in f: tareas.append((f[k]['1k']['jpg']['url'], f'{W}/texturas/{n}_{m}.jpg'))
    list(ex.map(lambda t: guarda(*t), tareas))
print(len(tareas), 'archivos')
