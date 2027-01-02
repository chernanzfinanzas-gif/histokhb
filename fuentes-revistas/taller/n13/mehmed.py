import cv2,numpy as np
a=cv2.imread('b13-mehmed-orig.png').astype(float);r=a.copy();rng=np.random.default_rng(2)
def I(x0,x1,y0,y1):
    for y in range(y0,y1):
        L=a[y,x0-4:x0].mean(0);R=a[y,x1:x1+4].mean(0);t=np.linspace(0,1,x1-x0)[:,None];r[y,x0:x1]=L*(1-t)+R*t+rng.normal(0,2.5,(x1-x0,1))
I(152,163,262,313);I(325,346,447,482);I(319,355,482,519)
# llama libre y resplandor
Y,X=np.mgrid[0:a.shape[0],0:a.shape[1]]
g=np.exp(-(((X-337)/13)**2+((Y-505)/17)**2))[...,None];r+=g*np.array([12,55,95.])
m=np.zeros(a.shape[:2],'float32');cv2.fillPoly(m,[np.array([(337,482),(341,498),(343,508),(341,519),(333,519),(331,508),(334,498)])],1);m=cv2.GaussianBlur(m,(0,0),1.1)[...,None]
k=a.copy();v=np.clip((k.max(2)-120)/110,.35,1)[...,None]
r=r*(1-m)+(k*.5+np.array([120,205,255.])*.5*v*1.1)*m
b=np.zeros(a.shape[:2],'float32');b[517:523,324:351]=1;b=b[...,None];r=r*(1-b)+a*b
r=r.clip(0,255).astype('uint8');cv2.imwrite('b13-mehmed.png',r)
o=np.zeros((800,1600,3),'uint8')
for n,c in enumerate([(120,240,220,340),(290,440,390,540)]):o[:,n*805:n*805+795]=cv2.resize(r[c[1]:c[3],c[0]:c[2]],(795,800),interpolation=2)
cv2.imwrite('/tmp/z.png',o)
