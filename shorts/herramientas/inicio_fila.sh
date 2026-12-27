#!/bin/bash
# Pone la portada en movimiento como primer segundo de vídeos ya grabados (sin regrabarlos): bash herramientas/inicio_fila.sh <ep> <ep>…
# Antes: node herramientas/portada.mjs <ep> --abre. Marca <ep>/.inicio para no repetir; comprueba que no cambie el número de cuadros.
cd "$(dirname "$0")/.."; export NODE_PATH=$(npm root -g)
uno(){ d=$1; [ -f $d/abre.js ] || { echo "sin abre.js $d"; return; }; [ $d/.inicio -nt $d/abre.js ] && { echo "ya $d"; return; }
  c(){ ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 $d/$d.mp4; }; a=$(c)
  node motor/render.mjs $d --inicio >/dev/null 2>$d/.err && [ "$(c)" = "$a" ] || { echo "MAL $d $a $(c) $(head -c 200 $d/.err)"; return; }
  rm -f $d/.err; date -u +%FT%TZ > $d/.inicio; echo "ok $d $(date -u +%T)"
  (flock 9; git add -f $d/$d.mp4 $d/.inicio; git add -A -- $d; git commit -qm "Nuevo arranque: $d" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_0148LG1NVwpX26PFgDjPwGtM" -- $d; git push -q origin claude/hopeful-lamport-uz29r3 2>/dev/null) 9>/tmp/shorts-git.lock; }
export -f uno; printf '%s\n' "$@" | xargs -P ${PAR:-3} -I{} bash -c 'uno {}'; echo FIN
