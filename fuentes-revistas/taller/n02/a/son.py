import sys;sys.path.insert(0,'/home/claude/rev/com');from son import *
D=110.5;P=Pista(D,9);u=np.arange(P.n)/sr
def v(a,b,f=2):return np.clip((u-a)/f,0,1)*np.clip((b-u)/f,0,1)
w=P.ruido(D,250,1400,3)*(.55+.45*np.sin(u*.9)*np.sin(u*.37+1));P.put(w*(.25+.35*v(38,49)+1.0*v(56,75,4)+.3*v(0,9)-.15*v(75,103,3)),0,.34,0,.2)
P.put(P.ruido(D,2500,6500,5)*(.5+.5*np.sin(u*1.3+2))*(v(57,74,3)),0,.10,.3,.2)
A={'Am':(45,57,60,64),'F':(41,57,60,65),'C':(48,55,60,64),'G':(43,59,62,67),'Dm':(50,57,62,65),'E':(40,56,59,64),'A':(45,57,61,64),'D':(50,57,62,66)}
S=[(0,9,['Am','F']),(9,29,['Am','C','G','Dm','Am','F','C','G']),(29,38.6,['Dm','Am','F','E']),(38.6,48,['Am','F','E']),(48,63,['Am','Dm','F','E','Am','E']),(63,72.6,['Am','F']),(72.6,89.4,['F','Dm','Am','F']),(89.4,102.6,['Dm','F','Am','E']),(102.6,110.5,['F','G','A'])]
for a,b,pr in S:
    d=(b-a)/len(pr);car=a in(9,29) or a==48
    for j,c in enumerate(pr):
        t=a+j*d;m=A[c]
        for z,n in enumerate(m):P.put(P.cuerda(n,round(d,2),.9),t,.05,(z-1.5)*.3,.7)
        P.put(P.bajo(m[0]-12 if m[0]>43 else m[0],3),t,.2)
        if car:
            for k in np.arange(0,d-.05,.27):P.put(P.punteo(m[1+int(k/.27)%3]+(12 if int(k/.27)%6>2 else 0),.7),t+k,.10*(1 if t<56 else .5),.4*(-1)**int(k/.27),.4)
def mel(t,L,b=.7,k=.09,ins=None):
    for m,d in L:
        if m:P.put((ins or P.flauta)(m,d*b*.96),t,k,-.1,.8)
        t+=d*b
mel(1,[(76,3),(72,1),(74,2),(69,4)]);mel(10,[(69,1),(72,1),(76,3),(74,1),(72,1),(74,1),(67,3)],.8);mel(18,[(69,1),(72,1),(76,2),(79,1),(77,1),(76,3)],.8)
mel(39.5,[(76,3),(72,2),(71,1),(69,5)],.9,.08);mel(64,[(69,3),(68,1),(69,2),(64,5)],.9,.06)
mel(103,[(72,2),(77,2),(76,1),(74,1),(73,2),(76,4)],.6,.11)
# hielo: cristales que bajan y burbujas
rng=np.random.default_rng(3)
for t in np.arange(73.5,103,.42):P.put(P.glock(int(rng.choice([69,72,74,76,79,81,84]))+(12 if t<80 else 0)-(12 if 86<t<90 else 0),1.6),t+rng.uniform(0,.2),.035,rng.uniform(-.8,.8),.9)
for t in np.arange(84,102,.8):P.pop(t+rng.uniform(0,.5),88+int(rng.integers(0,8)),.05)
y=np.sin(2*np.pi*np.cumsum(np.interp(np.arange(int(12*sr))/sr,[0,12],[150,42]))/sr)*np.hanning(int(12*sr));P.put(y,73.6,.14)
for t in(9,29,48,63,89.4,102.6):P.golpe(t,.4,36)
P.put(P.campana(69,4),25.4,.09);P.put(P.campana(64,4),40,.08)
for k,m in enumerate((74,77,81)):P.put(P.metalv(m-12,1.6),97.6+k*.25,.07)
# trote de los perros y pasos en la nieve
for a,b in((10.2,28.6),(29.4,38)):
    for t in np.arange(a,b,.19):P.put(P.ruido(.05,900,4000,int(t*100))*np.exp(-np.arange(int(.05*sr))/sr*70),t,.045,-.4,.1)
for t in np.arange(26,61,.62):P.put(P.ruido(.16,300,2200,int(t*90))*np.exp(-np.arange(int(.16*sr))/sr*22),t,.06,.4,.1)
P.guarda('son.wav',1,2.5,3.2,1)
