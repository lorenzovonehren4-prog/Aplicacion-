# Pasa las fotos de los ambientes (foto-*.png) a .webp para las tarjetas de la página. Uso: python blender/tarjetas.py <carpeta de fotos> <salida>
import glob, os, sys
from PIL import Image
for f in glob.glob(sys.argv[1]+'/foto-*.png'): Image.open(f).convert('RGB').save(os.path.join(sys.argv[2], os.path.basename(f)[:-4]+'.webp'), quality=82, method=6)
