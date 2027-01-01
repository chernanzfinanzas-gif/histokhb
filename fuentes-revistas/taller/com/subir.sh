#!/bin/bash
# subir.sh NN "mensaje": guarda fuentes, sube películas, comprueba cerrojos y publica
set -e
N=$1; R=/home/claude/histokhb; T=$R/fuentes-revistas/taller; mkdir -p $T/com $T/n$N
python3 - $N $T <<'P'
import os,sys,shutil
N,T=sys.argv[1:]
for o,d,ext in(('/home/claude/rev/com',T+'/com',('.js','.py','.css','.sh','.woff2','.png')),(f'/home/claude/rev/n{N}',f'{T}/n{N}',('.js','.py','.md','.html','.sh'))):
    for r,ds,fs in os.walk(o):
        ds[:]=[x for x in ds if not x.startswith('sal-') and x not in('orig','f','__pycache__')]
        for f in fs:
            if f.endswith(ext) and not f.endswith('.b.js'):q=os.path.join(d,os.path.relpath(r,o));os.makedirs(q,exist_ok=True);shutil.copy(os.path.join(r,f),q)
P
cd $R; for f in img/vivas/revista-almirante-$N*.mp4 img/vivas/revista-grumete-$N*.mp4; do python3 herramientas/medios.py subir $f; done
python3 herramientas/cerrojos.py comprobar
git add -A biblioteca datos fuentes-revistas; git status --short | grep -v '^[AMDR] ' | head; git commit -qm "$2"; git pull -q --rebase; git push -q origin HEAD:main; git log --oneline | head -1
