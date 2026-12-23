#!/bin/bash
# Hace una tanda 3D completa: carpetas → voces → audio → vídeo. Se salta lo ya hecho (se puede relanzar tras un corte).
# Uso (desde shorts/): bash herramientas/tanda3d.sh herramientas/fichas3d/<tanda>.py [procesos]
cd "$(dirname "$0")/.."; export NODE_PATH=$(npm root -g) SSL_CERT_FILE=${SSL_CERT_FILE:-/root/.ccr/ca-bundle.crt}
EPS=$(python3 herramientas/gen3d.py "$1"); P=${2:-2}
# guarda en git sólo la carpeta del episodio (y su vídeo si está); así un reinicio no pierde nada
guarda(){ git add -A -- $1 && { [ -f $1/$1.mp4 ] && git add -f $1/$1.mp4; git diff --cached --quiet -- $1 || { git commit -qm "$2: $1" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_0148LG1NVwpX26PFgDjPwGtM" -- $1 && git push -q origin claude/hopeful-lamport-uz29r3; }; } >/dev/null 2>&1; }
uno(){ d=$1; i=$2
  [ "$(stat -c%s $d/$d.mp4 2>/dev/null || echo 0)" -gt 1000000 ] && ffprobe -v error $d/$d.mp4 2>/dev/null && { echo "ya $d"; return; }
  # voz a dúo (la que eligió el dueño), comprobada frase a frase. Sin cupo NO se graba con otra voz: se deja para la próxima vuelta.
  h=$(python3 -c "import json,hashlib;print(hashlib.md5(' '.join(s['t'] for s in json.load(open('$d/guion.json'))).encode()).hexdigest())")-duo
  if [ "$(cat $d/voz/.actuada 2>/dev/null)" != "$h" ]; then
    # si el cupo se acabó hace menos de 3 horas, no se vuelve a pedir
    [ -n "$(find /tmp/voz_sin_cupo -mmin -180 2>/dev/null)" ] && { echo "espera voz $d"; return; }
    if python3 motor/voz_duo.py $d > $d/voz.log 2>&1 && HF_HUB_DISABLE_XET=1 python3 motor/revisar_voz.py $d >> $d/voz.log 2>&1; then echo $h > $d/voz/.actuada; echo "voz duo $d"
    else grep -q "sin voz de" $d/voz.log && touch /tmp/voz_sin_cupo; echo "espera voz $d"; return; fi; fi
  python3 motor/sonido.py $d >/dev/null 2>&1; guarda $d 'Voz lista'
  node motor/render.mjs $d $d/.tmp.mp4 >/dev/null 2>$d/.err && mv $d/.tmp.mp4 $d/$d.mp4 && { rm -f $d/.err; guarda $d "Vídeo grabado"; echo "ok $d"; } || echo "MAL $d: $(head -c 300 $d/.err)"; }
i=0; for d in ${SOLO:-$EPS}; do while [ $(jobs -rp | wc -l) -ge $P ]; do wait -n; done; uno $d $i & i=$((i+1)); done; wait; echo FIN
