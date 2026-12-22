#!/bin/bash
# Hace una tanda 3D completa: carpetas → voces → audio → vídeo. Se salta lo ya hecho (se puede relanzar tras un corte).
# Uso (desde shorts/): bash herramientas/tanda3d.sh herramientas/fichas3d/<tanda>.py [procesos]
cd "$(dirname "$0")/.."; export NODE_PATH=$(npm root -g) SSL_CERT_FILE=${SSL_CERT_FILE:-/root/.ccr/ca-bundle.crt}
EPS=$(python3 herramientas/gen3d.py "$1"); P=${2:-2}
uno(){ d=$1; i=$2
  [ "$(stat -c%s $d/$d.mp4 2>/dev/null || echo 0)" -gt 1000000 ] && ffprobe -v error $d/$d.mp4 2>/dev/null && { echo "ya $d"; return; }
  v=es-PE-AlexNeural; [ $((i%2)) = 1 ] && v=es-ES-AlvaroNeural
  python3 -c "import json,sys; sys.exit(0 if all('dur' in x for x in json.load(open('$d/guion.json'))) else 1)" || for k in 1 2 3; do VOZ_EDGE=$v RATE=+8% python3 motor/voz.py $d x >/dev/null 2>&1 && break || sleep 5; done
  python3 motor/sonido.py $d >/dev/null 2>&1
  node motor/render.mjs $d $d/.tmp.mp4 >/dev/null 2>$d/.err && mv $d/.tmp.mp4 $d/$d.mp4 && { rm -f $d/.err; echo "ok $d"; } || echo "MAL $d: $(head -c 300 $d/.err)"; }
i=0; for d in $EPS; do while [ $(jobs -rp | wc -l) -ge $P ]; do wait -n; done; uno $d $i & i=$((i+1)); done; wait; echo FIN
