import sys;sys.path.insert(0,'/home/claude/rev/com');from son import *
P=Pista(75,12);b=60/112
# son tropical: marimba, bajo, maracas y flauta
ac=[(48,(60,64,67)),(48,(60,64,67)),(53,(60,65,69)),(55,(59,62,67)),(48,(60,64,67)),(45,(60,64,69)),(50,(62,65,69)),(55,(59,65,67))]
mel=[67,None,72,None,76,74,72,None, 76,None,79,76,None,74,72,None, 77,None,81,79,77,None,76,None, 74,None,71,74,79,None,None,None, 76,None,79,None,84,83,81,None, 81,None,79,76,None,72,None,None, 77,76,74,None,72,None,74,None, 71,74,77,74,72,None,None,None]
e=b/2;n=int(75/(4*b))
for q in range(n):
    t=q*4*b;A=ac[q%8]
    if q>=n-1:
        for m in(48,60,64,67,72,76):P.put(P.punteo(m,2.4),t,.2);P.put(P.glock(84,1.6),t,.1)
        break
    for k,m in((0,A[0]-12),(3,A[0]-5),(4,A[0]),(6,A[0]-5)):P.put(P.bajo(m if m>33 else m+12),t+k*e,.3)
    for k in(1,2.98,4,6,7):
        for j,m in enumerate(A[1]):P.put(P.punteo(m,.4),t+k*e+j*.006,.09,.3)
    for k in range(8):P.put(P.escoba(),t+k*e,.09 if k%2 else .05,-.4)
    if q>1:P.put(P.bombo(),t,.26);P.put(P.bombo(),t+3*e,.16);P.put(P.bombo(),t+4*e,.22)
    for k in range(8):
        m=mel[(q%8)*8+k]
        if m and q>0:P.put(P.glock(m+0,.8) if (q//8)%2==0 else P.flauta(m,e*.95),t+k*e,.085,.15);P.put(P.punteo(m,.4),t+k*e,.07,-.1)
rng=np.random.default_rng(1);u=np.arange(P.n)/sr
P.put(P.ruido(75,3000,9000,4)*(.4+.6*np.sin(u*2.1)**2),0,.012,0,.1)
for t in(.8,4.4,7,10.4,14.6,19.6,20.6,24.9,28.7,31.4,34.1,36.8,39.5,42.9,45.5,48.5,51.9,55.7,60.3,64.1,69):P.pop(t)
for i in range(7):P.pop(21.1+i*.12,72+i*2,.2)
for t in np.arange(10,13.4,.02):P.put(P.flauta(98,.03),t,.012*(.5+.5*np.sin(t*9)),np.sin(t*2)*.6)
for t in np.arange(53,59.4,.05):P.put(P.ruido(.05,500,2600,int(t*50))*np.exp(-np.arange(int(.05*sr))/sr*70),t,.03)
for t in(61.6,61.85,66):P.put(P.ruido(.11,300,1600,7)*np.exp(-np.arange(int(.11*sr))/sr*26),t,.3,.4)
P.guarda('son.wav',.1,.8,1.2,.6)
