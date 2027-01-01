import cv2,numpy as np
im=cv2.imread('l/cuarentena.jpg')
# 1. barco grande suelto
P=np.array([[2085,378],[2100,378],[2108,480],[2115,505],[2232,508],[2222,560],[2205,640],[2196,760],[2235,755],[2288,565],[2284,650],[2284,770],[2300,785],[2296,840],[2272,925],[2215,955],[1950,966],[1925,930],[1900,850],[1870,825],[1800,775],[1845,790],[1880,818],[1985,840],[1978,800],[1990,740],[2010,640],[1995,560],[1978,545],[2060,520],[2075,500],[2072,470],[2085,468]])
x0,y0,x1,y1=1780,370,2320,980
m=np.full(im.shape[:2],cv2.GC_BGD,np.uint8);a=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(a,[P],255)
di=cv2.dilate(a,np.ones((13,13)));er=cv2.erode(a,np.ones((15,15)));m[di>0]=cv2.GC_PR_BGD;m[a>0]=cv2.GC_PR_FGD;m[er>0]=cv2.GC_FGD
cv2.fillPoly(m,[np.array([[2222,560],[2228,512],[2240,510],[2288,560],[2205,745],[2196,752],[2188,740],[2150,705],[2185,640]])],cv2.GC_BGD);di[m==cv2.GC_BGD]=0
b=np.zeros((1,65));f=np.zeros((1,65));cv2.grabCut(im,m,None,b,f,4,cv2.GC_INIT_WITH_MASK)
al=np.where((m==1)|(m==3),255,0).astype(np.uint8);al[di==0]=0;al=cv2.GaussianBlur(al,(0,0),1.1)
c=im[y0:y1,x0:x1];A=al[y0:y1,x0:x1];o=np.dstack([c,A]);o=cv2.resize(o,None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA);cv2.imwrite('barco.png',o)
# 2. bahía sin la barca de remos: parche de mar con borde difuminado
s=im.copy();src=im[960:1312,1160:1160+760].copy();src=src[:, ::-1]
h,w=src.shape[:2];X,Y=500,850;pa=src[:min(h,1312-Y)];M=np.zeros(pa.shape[:2],np.uint8);ph=pa.shape[0];cv2.fillPoly(M,[np.array([[30,250],[130,ph-10],[640,ph-10],[735,300],[650,70],[600,15],[400,15],[215,120],[110,215]])],255)
s=cv2.seamlessClone(pa,s,M,(X+int((30+735)/2),Y+int((15+ph-10)/2)),cv2.NORMAL_CLONE)
v=s[170:170+1038,0:1690];v=cv2.resize(v,(1400,860),interpolation=cv2.INTER_AREA).astype(np.float32)
q=v[700:860,1015:1400];q=np.hstack([q[:,::-1],q]);W_=q.shape[1];w=np.zeros((160,W_),np.float32);w[95:,60:-60]=1;w=cv2.GaussianBlur(w,(0,0),16)[...,None];x=340;v[700:860,x:x+W_]=v[700:860,x:x+W_]*(1-w)+q*w
cv2.imwrite('bahia.jpg',v,[1,90])
