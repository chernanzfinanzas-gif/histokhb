import sys;sys.path.insert(0,'.')
from app import *
import os
os.makedirs(RP+'/img/vivas',exist_ok=True)
B='/home/claude/b11/'
def quita(b,*ss):
    for s in ss:
        for e in b.select(s):e.decompose()
def la(b):
    quita(b,'.cover','.cr','.fotop','.est','.motorcito','.contra','.ph>b')
    return b
def lg(b):
    quita(b,'.port','.ix','.np','.ph>b','.plant','.pq img')
    for h in b.select('.pag>h2'):h.name='h1'
    for h in b.select('.pag h1'):
        if h.get_text()=='En este número':h.decompose()
    for v in b.select('.pag'):
        if v.select('.vin') or (v.h1 and 'Haz tu propio' in v.h1.get_text()):v.decompose()
    return b
montar('almirante-11',B+'salida','pag_a.css','11','Almirante','El corazón de fuego','glos_a.py',B+'almirante-11-prueba.pdf',{'el-corazon-de-fuego.mp4':(B+'salida/el-corazon-de-fuego.mp4','revista-almirante-11.mp4'),'motor.mp4':(B+'salida/motor.mp4','revista-almirante-11-motor.mp4')},la)

