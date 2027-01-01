"""oscurece(origen, destino, caja, tono): deja sitio a la cabecera arriba sin perder el dibujo"""
from PIL import Image
import numpy as np
def oscurece(o,d,caja=None,tono=(58,26,20),alto=.42,f=.72):
    i=Image.open(o).convert('RGB');i=i.crop(caja) if caja else i;a=np.asarray(i).astype(float);y=np.linspace(0,1,a.shape[0])[:,None,None];k=np.clip(1-y/alto,0,1)**.8;a=a*(1-f*k)+np.array(tono,float)*f*k*(a.mean(2,keepdims=True)/200);Image.fromarray(a.clip(0,255).astype('uint8')).save(d)
