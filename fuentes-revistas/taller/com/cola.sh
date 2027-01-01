#!/bin/bash
# cola de grabación: cada línea de cola.txt es "carpeta fps segundos"; una cada vez
cd /home/claude/rev; touch cola.txt cola.hecho
while true; do L=$(grep -vxFf cola.hecho cola.txt | head -1); if [ -z "$L" ]; then sleep 5; continue; fi; set -- $L; (cd $1; FPS=$2 python3 ../../com/filma.py file://$PWD/film.html p0.mp4 0 $3 > film.log 2>&1; sh ../../com/acaba.sh >> film.log 2>&1); echo "$L" >> cola.hecho; done
