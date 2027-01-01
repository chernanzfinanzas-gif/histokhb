import sys;sys.path.insert(0,'/home/claude/rev/com');from son import *
P=Pista(81,6);b=60/108
# jiga marinera en 6/8
ac=[(50,(62,66,69)),(50,(62,66,69)),(55,(62,67,71)),(57,(61,64,69)),(50,(62,66,69)),(59,(62,66,71)),(55,(59,62,67)),(57,(61,64,67))]
mel=[74,78,81,81,78,74, 76,78,79,78,74,None, 79,83,86,83,79,74, 76,79,76,73,69,None, 74,78,81,81,78,81, 83,81,78,74,78,None, 79,78,76,74,71,67, 69,73,76,74,None,None]
e=b/1.5;n=int(81/(6*e))
for q in range(n):
    t=q*6*e;A=ac[q%8]
    if q>=n-1:
        for m in(50,62,66,69,74,78):P.put(P.punteo(m,2.2),t,.2);P.put(P.glock(86,1.5),t,.1)
        break
    P.put(P.bajo(A[0]-12),t,.34);P.put(P.bajo(A[0]-5),t+3*e,.26)
    for k in(1,2,4,5):
        for j,m in enumerate(A[1]):P.put(P.punteo(m,.5),t+k*e+j*.008,.11,.3)
    if q>1:
        P.put(P.bombo(),t,.28);P.put(P.bombo(),t+3*e,.2)
        for k in(2,5):P.put(P.escoba(),t+k*e,.10,-.3)
    noche=52.8<t<63.6
    for k in range(6):
        m=mel[(q%8)*6+k]
        if m:P.put((P.glock(m+12) if noche else P.acordeon(m,e*.85) if (q//8)%2 else P.flauta(m,e*.85)),t+k*e,.07 if not noche else .05,-.15)
u=np.arange(P.n)/sr;P.put(P.ruido(81,80,900,3)*(.6+.4*np.sin(u*1.7)),0,.05,0,.1)
for t in(2.4,5,11,13.9,22.3,25.2,28.5,32.5,35.5,41.3,45.4,49.5,53.4,57.1,60.2,64,68.2,74.6):P.pop(t)
for t,d,k in((34.4,5.5,.34),(44.5,7.5,.2)):P.soplo(t,d,k,500,3500)
for i in range(16):P.put(P.glock(76 if i%2 else 71,.25),53+i*.5,.06,.4)
for z,m in enumerate((79,83,86,91)):P.put(P.glock(m,1),60.3+z*.09,.09)
for z,m in enumerate((74,79,83)):P.put(P.glock(m,1),28.6+z*.1,.08)
P.guarda('son.wav',.1,.8,1.2,.6)
