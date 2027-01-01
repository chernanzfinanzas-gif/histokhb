"""python3 guion.py NN: resumen de los .md de un número (arranque de cada párrafo) y sus imágenes"""
import sys,glob,re,subprocess,os
n=sys.argv[1];R='/home/claude/histokhb/';L=int(sys.argv[2]) if len(sys.argv)>2 else 230
for f in sorted(glob.glob(R+f'fuentes-revistas/almirante-{n}/0*.md')):
    t=open(f).read();print('=====',os.path.basename(f),len(t.split()));k=f.split('/')[-1][:2]
    for p in t.split('\n'):
        if p.strip():print(p if (k>='07' or p[0]in'#*>-') else p[:L]+('…' if len(p)>L else ''))
