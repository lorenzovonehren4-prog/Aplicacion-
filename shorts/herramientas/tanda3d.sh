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
  # voz: Qwen3-TTS local (gratis, sin cupo, uso comercial), una voz por frase según canal/reparto_voces.json; ella misma comprueba cada frase. Los vídeos con PROPS (serie y) también.
  bash herramientas/voz_instala.sh >/dev/null 2>&1; if python3 motor/voz_qwen.py --mira $d 2>/dev/null | grep -q "^ya $d" || flock /tmp/voz-qwen.lock /root/voz-qwen/q/bin/python motor/voz_qwen.py $d > $d/voz.log 2>&1 && ! grep -q "^MAL" $d/voz.log; then echo "voz $d"; else echo "espera voz $d"; return; fi
  node motor/render.mjs $d --tomas >/dev/null 2>&1; python3 motor/sonido.py $d >/dev/null 2>&1; guarda $d 'Voz lista'
  node motor/render.mjs $d $d/.tmp.mp4 >/dev/null 2>$d/.err && mv $d/.tmp.mp4 $d/$d.mp4 && { rm -f $d/.err; guarda $d "Vídeo grabado"; echo "ok $d"; } || echo "MAL $d: $(head -c 300 $d/.err)"; }
i=0; for d in ${SOLO:-$EPS}; do while [ $(jobs -rp | wc -l) -ge $P ]; do wait -n; done; uno $d $i & i=$((i+1)); done; wait; echo FIN
