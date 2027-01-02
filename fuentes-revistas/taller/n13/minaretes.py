import numpy as np
from PIL import Image,ImageDraw
rng=np.random.default_rng(3)
def interp(a,x0,x1,y0,y1,w=4):
    for y in range(y0,y1):
        L=a[y,x0-w:x0].mean(0);R=a[y,x1:x1+w].mean(0);t=np.linspace(0,1,x1-x0)[:,None]
        a[y,x0:x1]=L*(1-t)+R*t+rng.normal(0,1.6,(x1-x0,1))
def copia(a,x0,x1,y0,y1,dx):
    a[y0:y1,x0:x1]=a[y0:y1,x0+dx:x1+dx].copy()
a=np.array(Image.open('b13-ammo-portada-orig.png').convert('RGB')).astype(float)
interp(a,43,78,352,502);copia(a,43,78,502,537,36) if False else interp(a,43,78,502,537)
interp(a,445,473,402,514);copia(a,447,471,514,549,24)
i=Image.fromarray(a.clip(0,255).astype('uint8'));k=i.resize((i.width*4,i.height*4),3);d=ImageDraw.Draw(k)
P=[(43*4,540*4),(60*4,524*4),(78*4,540*4)];d.polygon(P,fill=(128,140,150));d.line(P+[P[0]],fill=(62,58,62),width=5)
z=k.resize(i.size,1);i.paste(z.crop((40,520,82,543)),(40,520));i.save('b13-ammo-portada.png')
b=np.array(Image.open('b13-ammo-muralla-orig.png').convert('RGB')).astype(float)
interp(b,1169,1190,211,277);interp(b,1169,1186,277,294)
for y in range(277,294): b[y,1169:1185]=b[y,1160:1168].mean(0)+rng.normal(0,1.6,(16,1))
j=Image.fromarray(b.clip(0,255).astype('uint8'));j.save('b13-ammo-muralla.png')
m=Image.new('RGB',(1500,1300));m.paste(i.crop((0,330,500,620)).resize((1500,870)),(0,0));m.paste(j.crop((1080,190,1344,360)).resize((660,425)),(0,875));m.paste(j.resize((800,450)),(690,875));m.save('/tmp/mn.png')
