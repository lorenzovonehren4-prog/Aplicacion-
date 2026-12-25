#!/bin/bash
# graba todas las tandas en orden; se salta lo ya hecho
cd /home/user/Aplicacion-/shorts; export PAR=4 NODE_PATH=$(npm root -g) SSL_CERT_FILE=/root/.ccr/ca-bundle.crt
# regenera y guarda en git todos los episodios de una vez, para no ir dejando cambios sueltos en cada tanda
for f in herramientas/fichas3d/*.py; do python3 herramientas/gen3d.py $f >/dev/null; done
git add -u . && { git diff --cached --quiet || { git commit -qm "Shorts: episodios regenerados" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_0148LG1NVwpX26PFgDjPwGtM" && git push -q origin claude/hopeful-lamport-uz29r3; }; }
for f in y01-y05 y02-y03 y06-y07 y08-y09 v11-v20 y10-y11 y12-y13 y14-y15 w31-w40 v21-v30 w41-w50 v31-v40 w01-w10 w11-w20 w21-w30 v41-v50 $(cd herramientas/fichas3d; ls y1[6-9]-*.py y[2-9][0-9]-*.py 2>/dev/null | sed "s/.py$//"); do [ -f herramientas/fichas3d/$f.py ] && bash herramientas/tanda3d.sh herramientas/fichas3d/$f.py 1; done
