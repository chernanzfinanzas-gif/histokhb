import sys;sys.path.insert(0,'/home/claude/rev/com');from son import *
P=Pista(86,3);b=60/138;INI=[0,10.4,19,28.2,36.8,46.2,55.4,63.8,75]
# vals: acordes (bajo, tríada), por compás
AM=[(45,(57,60,64)),(40,(56,59,64)),(45,(57,60,64)),(50,(57,62,65)),(45,(57,60,64)),(41,(57,60,65)),(40,(56,59,64)),(45,(57,60,64))]
CM=[(48,(60,64,67)),(48,(60,64,67)),(43,(59,62,67)),(43,(59,65,67)),(45,(60,64,69)),(41,(60,65,69)),(43,(59,65,67)),(48,(60,64,67))]
MA=[(69,2),(71,1),(72,2),(71,1),(69,1),(72,1),(76,1),(74,2),(77,1),(76,2),(72,1),(69,1),(72,1),(74,1),(71,2),(68,1),(69,3)]
MC=[(79,2),(76,1),(72,2),(76,1),(74,2),(71,1),(67,2),(71,1),(72,1),(76,1),(79,1),(81,2),(77,1),(79,1),(77,1),(74,1),(72,3)]
def esc(t):return max(i for i,x in enumerate(INI) if t>=x-.01)
def linea(m0,t0,ins,k,oct=0,p=0,fin=99):
    t=t0
    for m,d in m0:
        if t<fin:P.put(ins(m+oct,d*b*.92),t,k,p,.35)
        t+=d*b
nc=int(86/(3*b))+1
for c in range(nc):
    t=c*3*b;e=esc(t);A=(AM if e in(0,3,7) else CM)[c%8];q=.55 if e in(0,7) else 1
    if t>83.6:break
    P.put(P.bajo(A[0]-12 if e!=7 else A[0]-12,.8),t,.34*q)
    if e==7:
        for z,m in enumerate((A[0],)+A[1]+(A[1][1]+12,A[1][0]+12)):P.put(P.punteo(m,1.6),t+z*b/2,.20,.2,.6)
        P.put(P.cuerda(A[1][0]-12,3*b),t,.06,-.3,.5)
    else:
        for z in(1,2):
            for j,m in enumerate(A[1]):P.put(P.punteo(m,.7),t+z*b+j*.009,.15*q,.3)
            if e>1:P.put(P.escoba(),t+z*b,.10,-.3)
        if e>2:P.put(P.bombo(),t,.22)
    if e in(5,6,8):
        for m in A[1]:P.put(P.cuerda(m,3*b),t,.035,-.2,.5)
for c in range(0,nc,8):
    t=c*3*b;e=esc(t+1);
    if t>76:break
    mel=MA if e in(0,3,7) else MC
    if e==0:linea(mel,t,P.flauta,.075,0,-.2)
    elif e==7:linea(mel,t,P.flauta,.05,0,-.2)
    else:linea(mel,t,P.acordeon,.075,0,-.15);linea(mel,t,P.glock,.028,12,.4)
T0=int(76/(24*b))*24*b;linea(MC,T0+0,P.acordeon,.075)
# timbre de bici en cada cambio de época
def timbre(t,k=.09):
    for z in range(9):P.put(P.campana(98 if z%2 else 97,.5),t+z*.055,k*(1-z*.06),.3,.3)
for t in INI[1:]:P.soplo(t-.15,1.5,.20,200,1800)
for t in(10.9,28.7,46.8,75.6,81.2):timbre(t)
# rueda libre y ruidos de cada época
u=np.arange(P.n)/sr;rng=np.random.default_rng(8)
for t in np.arange(1,10.4,.93):P.put(P.ruido(.1,150,1200,int(t*9))*np.exp(-np.arange(int(.1*sr))/sr*40),t,.16)
for t in np.arange(10.8,19,.062):P.put(P.ruido(.04,300,2600,int(t*99))*np.exp(-np.arange(int(.04*sr))/sr*120),t+rng.uniform(0,.03),.05+.05*rng.random(),rng.uniform(-.4,.4),.1)
for t in np.arange(29,36.8,.55):P.put(P.campana(62,.6),t,.025,-.6,.6)
P.soplo(40.2,1.9,.22,1800,8000,0,.4);P.put(P.campana(86,.5),42.1,.05)
P.soplo(58,5.6,.13,200,900)
for t in np.arange(64.5,74.5,.31):
    y=P.ruido(.16,4300,5200,7)*np.sin(2*np.pi*27*np.arange(int(.16*sr))/sr)**2;P.put(y,t,.022,.7 if int(t*3)%2 else -.7,.3)
for m in(48,60,64,67,72,76):P.put(P.cuerda(m,2.6,.1),82.2,.07,0,.6);P.put(P.punteo(m,2.5),82.2,.2)
timbre(83.4)
P.guarda('son.wav')
