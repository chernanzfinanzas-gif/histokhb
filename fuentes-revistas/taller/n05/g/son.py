import sys;sys.path.insert(0,'/home/claude/rev/com');from son import *
P=Pista(73,15);b=60/132;e=b/2
# tarantela en 6/8: mandolina, pandereta y acordeón
ac=[(45,(57,60,64)),(45,(57,60,64)),(50,(57,62,65)),(45,(57,60,64)),(52,(56,59,64)),(52,(56,59,62)),(45,(57,60,64)),(52,(56,59,64))]
mel=[76,None,76,77,76,74, 72,None,72,74,72,71, 69,None,74,77,None,74, 72,None,76,69,None,None, 71,72,74,76,None,74, 72,71,69,68,None,71, 69,72,76,81,None,76, 80,None,77,76,None,None]
e=.158;n=int(73/(6*e));lento=(41.5,45)
for q in range(n):
    t=q*6*e;A=ac[q%8]
    if q>=n-2:
        for m in(45,57,60,64,69,72):P.put(P.punteo(m,2.4),t,.2);P.put(P.glock(81,1.6),t,.1)
        break
    osc=30.5<t<38.8
    P.put(P.bajo(A[0]-12+12*(A[0]<47)),t,.32);P.put(P.bajo(A[0]-5),t+3*e,.24)
    for k in(1,2,4,5):
        for j,m in enumerate(A[1]):P.put(P.punteo(m,.35),t+k*e+j*.005,.085,.3)
    for k in range(6):P.put(P.escoba(),t+k*e,.10 if k%3==0 else .05,-.4)
    if q%2==0:P.put(P.bombo(),t,.25)
    for k in range(6):
        m=mel[(q%8)*6+k]
        if m and q>1:
            y=(P.acordeon(m,e*1.1) if (q//8)%2 else P.punteo(m+12,.5));P.put(y,t+k*e,(.075 if (q//8)%2 else .15)*(.4 if osc else 1),-.1)
rng=np.random.default_rng(2)
def amb(a,z,lo,hi,k,sem=1,f=.6):
    d=z-a;y=P.ruido(d,lo,hi,sem);v=np.linspace(0,d,len(y));P.put(y*np.clip(v/f,0,1)*np.clip((d-v)/f,0,1),a,k,0,.1)
amb(0,8.4,300,1600,.05,2)
for t in(.6,3.7,9,13,15.1,19,22.2,28.2,32.4,36.2,41.6,46.7,53.2,56.9,61.1,66.8):P.pop(t)
for t in np.arange(22,24,.11):P.put(P.ruido(.05,700,3500,int(t*40))*np.exp(-np.arange(int(.05*sr))/sr*60),t,.12)
P.soplo(24.6,2.8,.34,1500,9000)
amb(28.8,30,40,160,.4,4,.3);P.golpe(30.6,.7,34);P.soplo(30.6,3.5,.28,120,1500)
for t in np.arange(32.8,38.6,.05):P.put(P.punteo(84+int(rng.integers(0,12)),.12),t+rng.random()*.05,.035,rng.uniform(-.8,.8),.2)
for z in range(16):P.put(P.glock(72+z%8*2,.4),42.2+z*.2,.05,.3)
for t in np.arange(47.8,52,.36):P.put(P.ruido(.2,1800,7000,int(t*9))*np.sin(np.pi*np.linspace(0,1,int(.2*sr))),t,.13,-.4)
for t in(53.4,53.62):P.put(P.ruido(.1,280,1500,7)*np.exp(-np.arange(int(.1*sr))/sr*26),t,.34,.4)
for t in(57.6,58.8,60,61):P.soplo(t,1.3,.07,1500,5000)
P.guarda('son.wav',.1,.8,1.2,.6)
