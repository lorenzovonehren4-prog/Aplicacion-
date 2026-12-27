#!/bin/bash
# Rehace sólo el audio de vídeos ya grabados y lo pone sin tocar la imagen: bash herramientas/remezcla.sh <ep>…  (la línea de tiempo no puede cambiar)
cd "$(dirname "$0")/.."
uno(){ d=$1; t(){ python3 -c "import json;a=json.load(open('$d/timeline.json'));print(a['total'],[s['start'] for s in a['segs']])" | md5sum; }; a=$(t)
  python3 motor/sonido.py $d > $d/.son 2>&1 || { echo "MAL $d $(tail -c 200 $d/.son)"; return; }; [ "$a" = "$(t)" ] || { echo "MAL $d: cambió la línea de tiempo"; return; }
  g=$(ffmpeg -hide_banner -i $d/audio.wav -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1 | awk '{print -14.3-$2}')
  ffmpeg -v error -y -i $d/$d.mp4 -i $d/audio.wav -map 0:v -map 1:a -c:v copy -af volume=${g}dB,aresample=192000,alimiter=limit=0.75:level=0:attack=1:release=60 -ar 48000 -c:a aac -b:a 320k -movflags +faststart $d/.son.mp4 && mv $d/.son.mp4 $d/$d.mp4 && echo "ok $d $(grep '^giro' $d/.son)"; rm -f $d/.son; }
export -f uno; printf '%s\n' "$@" | xargs -P ${PAR:-3} -I{} bash -c 'uno {}'
