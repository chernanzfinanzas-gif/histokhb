import sys;sys.path.insert(0,'/home/claude/rev/com');from son import *
P=Pista(82,9);b=60/126
# trote de trineo: cascabeles, pizzicato y campanitas
ac=[(48,(60,64,67)),(45,(60,64,69)),(41,(60,65,69)),(43,(59,62,67)),(48,(60,64,67)),(52,(59,64,67)),(41,(60,65,69)),(43,(59,65,67))]
mel=[79,76,72,76,79,84,79,None, 81,76,72,76,81,None,79,None, 77,81,84,81,77,72,77,None, 79,74,71,74,79,None,77,None, 76,79,84,79,88,84,79,None, 83,79,76,79,83,None,79,None, 81,84,81,77,72,77,81,None, 79,77,74,71,72,None,None,None]
e=b/2;n=int(82/(4*b))
for q in range(n):
    t=q*4*b;A=ac[q%8]
    if q>=n-1:
        for m in(48,60,64,67,72,76):P.put(P.punteo(m,2.4),t,.2);P.put(P.glock(84,1.6),t,.1)
        break
    noche=53<t<62
    P.put(P.bajo(A[0]-12+12*(A[0]<43)),t,.3);P.put(P.bajo(A[0]-5+(12 if A[0]<48 else 0)),t+2*b,.24)
    for k in range(4):
        for j,m in enumerate(A[1]):P.put(P.punteo(m,.4),t+(k+.5)*b+j*.006,.1 if not noche else .05,.3)
    if q>0 and not noche:
        for k in range(8):P.put(P.glock(96+(k%2)*3,.12),t+k*e,.028,-.4);P.put(P.escoba(),t+k*e,.05 if k%2 else .09,-.3)
        P.put(P.bombo(),t,.24);P.put(P.bombo(),t+2*b,.18)
    for k in range(8):
        m=mel[(q%8)*8+k]
        if m and q>0:P.put(P.glock(m+(12 if noche else 0),.7) if (q//8)%2==0 or noche else P.flauta(m,e*.9),t+k*e,.075,.15)
u=np.arange(P.n)/sr;P.put(P.ruido(82,80,1100,4)*(.5+.5*np.sin(u*.7)),0,.035,0,.1)
for t in(2.8,5.8,10.9,14.2,17.5,21.4,25,28.7,33.1,40.6,42.5,45.7,49,52.3,56.7,60.8,65.5,69,74.2+1.4):P.pop(t)
for t in(37.3,37.8,38.3):P.put(P.ruido(.25,300,3000,2)*np.linspace(1,0,int(.25*sr))**2 if True else 0,t,.5)
for z,m in enumerate((72,76,79,84)):P.put(P.glock(m,1.1),28.7+z*.09,.1);P.put(P.glock(m+5,1.1),42.6+z*.09,.09)
P.guarda('son.wav',.1,.8,1.2,.6)
