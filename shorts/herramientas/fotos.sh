#!/bin/bash
# Fotogramas de revisión en una hoja: bash herramientas/fotos.sh <episodio> t1,t2,… <salida.png>  (5 por fila; como mucho dos a la vez en toda la máquina)
cd "$(dirname "$0")/.."; export NODE_PATH=$(npm root -g); d=$1
while :; do for n in 1 2; do exec 9>/tmp/fotos-$n.lock; flock -n 9 && break 2; done; sleep 1; done
rm -rf $d/fotos; timeout 240 node motor/render.mjs $d --fotos $2 2>&1 | tail -3
python3 - "$3" $d <<'PY'
import glob,sys,re
from PIL import Image
F=sorted(glob.glob(sys.argv[2]+'/fotos/*.jpg')); W=Image.new('RGB',(1800,640*((len(F)+4)//5)))
for i,f in enumerate(F): W.paste(Image.open(f).resize((360,640)),(i%5*360,i//5*640))
W.save(sys.argv[1]); print(len(F),'fotos en',sys.argv[1])
PY
rm -rf $d/fotos
