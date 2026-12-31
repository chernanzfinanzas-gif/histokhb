import sys;sys.path.insert(0,'/home/claude/rev/com');from son import *
P=Pista(80.5,3);b=60/132;INI=[0,8.6,17.6,22.7,28.3,31.6,41.3,50.9,59.9,65.3,74.1]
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
    t=c*3*b;e=esc(t);A=(AM if e in(0,6,7,8) else CM)[c%8];q=.5 if e in(0,7,8) else 1
    if t>77.6:break
    P.put(P.bajo(A[0]-12 if e!=7 else A[0]-12,.8),t,.34*q)
    if e in(0,7,8):
        for z,m in enumerate((A[0],)+A[1]+(A[1][1]+12,A[1][0]+12)):P.put(P.piano(m,1.8),t+z*b/2,.20,.2,.6)
        P.put(P.cuerda(A[1][0]-12,3*b),t,.06,-.3,.5)
    else:
        for z in(1,2):
            for j,m in enumerate(A[1]):P.put(P.punteo(m,.7),t+z*b+j*.009,.15*q,.3)
            if e>1:P.put(P.escoba(),t+z*b,.10,-.3)
        if e>2:P.put(P.bombo(),t,.22)
    if e in(5,6,9,10):
        for m in A[1]:P.put(P.cuerda(m,3*b),t,.035,-.2,.5)
for c in range(0,nc,8):
    t=c*3*b;e=esc(t+1)
    if t>73:break
    mel=MA if e in(0,6,7,8) else MC
    if e==0:linea(mel,t,P.flauta,.075,0,-.2)
    elif e in(7,8):linea(mel,t,P.flauta,.05,0,-.2)
    else:linea(mel,t,P.acordeon,.075,0,-.15);linea(mel,t,P.glock,.028,12,.4)
# timbre de bici en cada cambio de época
def timbre(t,k=.09):
    for z in range(9):P.put(P.campana(98 if z%2 else 97,.5),t+z*.055,k*(1-z*.06),.3,.3)
for t in INI[1:]:P.soplo(t-.15,1.5,.12,200,1500)
for t in(17.8,31.9,65.6,76.6):timbre(t,.07)
u=np.arange(P.n)/sr;rng=np.random.default_rng(8)
def amb(a,z,lo,hi,k,sem=1):
    d=z-a;y=P.ruido(d,lo,hi,sem);v=np.linspace(0,d,len(y));P.put(y*np.clip(v/.9,0,1)*np.clip((d-v)/.9,0,1),a,k,0,.1)
amb(0,9,1800,9000,.10,1);amb(0,9,90,400,.10,2)                    # lluvia y viento
for t in np.arange(9,17.4,.74):P.put(P.ruido(.12,120,1300,int(t*9))*np.exp(-np.arange(int(.12*sr))/sr*34),t,.2)   # zancadas
amb(8.6,17.8,200,900,.05,3);amb(17.6,22.9,250,1500,.05,4)
for t in np.arange(28.3,31.6,.072):P.put(P.ruido(.03,2500,7000,int(t*99))*np.exp(-np.arange(int(.03*sr))/sr*150),t,.05,rng.uniform(-.3,.3),.1)  # cadena
for t in np.arange(32,41,.9):P.put(P.glock(100+int(rng.integers(0,5)),.12),t+rng.random()*.5,.014,rng.uniform(-.8,.8),.5)      # pájaros
amb(41.3,51.2,120,700,.22,5);amb(41.3,51.2,900,4000,.04,6)
for t in(43.2,48.6):P.golpe(t,.16,34)                           # trueno lejano
amb(50.9,60,300,2200,.05,7);P.soplo(61,2.6,.12,1500,6000)
amb(65.3,74.3,200,1600,.05,8)
for m in(48,60,64,67,72,76):P.put(P.cuerda(m,3.2,.1),76.4,.07,0,.6);P.put(P.piano(m,3),76.4,.16)
P.guarda('son.wav',.3,2.2)
