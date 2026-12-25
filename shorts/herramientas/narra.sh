#!/bin/bash
# Narra en un solo proceso todas las historias del reparto que aún no tienen vídeo (se salta las ya narradas). Uso: bash herramientas/narra.sh
cd "$(dirname "$0")/.."; bash herramientas/voz_instala.sh >/dev/null 2>&1
L=$(python3 -c "
import json,glob,os
R=json.load(open('canal/reparto_voces.json'))
print(' '.join(d for d in sorted(g.split('/')[0] for g in glob.glob('*/guion.json')) if d.split('-')[0] in R and not os.path.exists(f'{d}/{d}.mp4')))")
flock /tmp/voz-qwen.lock nice -n 5 /root/voz-qwen/q/bin/python motor/voz_qwen.py $L
