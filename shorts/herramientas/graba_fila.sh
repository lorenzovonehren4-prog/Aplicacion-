#!/bin/bash
# Graba en orden los episodios que ya tienen voz y audio (audio.wav, voz/.sola) y los guarda en git: bash herramientas/graba_fila.sh <ep> <ep>…
# Rehace el vídeo si es más viejo que su audio. Espera a que no haya otra grabación en marcha.
cd "$(dirname "$0")/.."; export NODE_PATH=$(npm root -g) PAR=${PAR:-4}
for d in "$@"; do
  while pgrep -f "motor/render.mjs [a-z0-9-]* [^ ]*\.mp4" >/dev/null; do sleep 5; done
  [ -f $d/voz/.sola ] || { echo "sin voz $d"; continue; }
  [ $d/$d.mp4 -nt $d/audio.wav ] && { echo "ya $d"; continue; }
  if node motor/render.mjs $d $d/.tmp.mp4 >/dev/null 2>$d/.err && mv $d/.tmp.mp4 $d/$d.mp4; then rm -f $d/.err; echo "ok $d $(date -u +%T)"
    python3 herramientas/mide_estilo.py $d | tail -1   # planos, plano más largo y tramos quietos: si sale «quieto» o un plano de más de 6 s, mirarlo
    (flock 9; git add -f $d/$d.mp4; git add -A -- $d; git commit -qm "Vídeo grabado: $d" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_0148LG1NVwpX26PFgDjPwGtM" -- $d; git push -q origin claude/hopeful-lamport-uz29r3 2>/dev/null) 9>/tmp/shorts-git.lock
  else echo "MAL $d $(head -c 300 $d/.err)"; fi
done; echo FIN
