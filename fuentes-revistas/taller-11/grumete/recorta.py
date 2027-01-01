import numpy as np
from PIL import Image,ImageFilter
from collections import deque
R='/home/claude/chernanzfinanzas-gif/histokhb'
for src,dst in(('ammo11-hola','ammo-alabe'),('ammo11-adios','ammo-molinillo'),('ammo10-hola','ammo-papel'),('ammo9-hola','ammo-copa')):
    i=Image.open(f'{R}/fuentes-revistas/grumete/ammo/{src}.png').convert('RGB');a=np.asarray(i).astype(int);h,w,_=a.shape
    yy=np.arange(h)[:,None];filas=np.where((a.min(2)<150).any(1))[0];corte=filas[0]+.83*(filas[-1]-filas[0]);claro=((a.min(2)>236)&(a.max(2)-a.min(2)<14))|((a.min(2)>178)&(a.max(2)-a.min(2)<27)&(yy>corte));v=np.zeros((h,w),bool);q=deque([(y,x) for y in range(h) for x in(0,w-1)]+[(y,x) for x in range(w) for y in(0,h-1)])
    for y,x in q:v[y,x]=1
    while q:
        y,x=q.popleft()
        for Y,X in((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
            if 0<=Y<h and 0<=X<w and not v[Y,X] and claro[Y,X]:v[Y,X]=1;q.append((Y,X))
    m=Image.fromarray((~v*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8))
    # solo la pieza mayor y las grandes
    o=i.convert('RGBA');o.putalpha(m);o=o.crop(m.point(lambda p:255*(p>128)).getbbox());o.save(dst+'.png');print(dst,o.size)
