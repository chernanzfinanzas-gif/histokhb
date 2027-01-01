import sys;sys.path.insert(0,'/home/claude/rev/com');from son import *
P=Pista(71,5);b=60/126
ac=[(48,(60,64,67)),(45,(60,64,69)),(41,(60,65,69)),(43,(59,62,67))]
mel=[79,None,76,77,79,None,84,None, 81,None,79,76,72,None,None,None, 77,None,76,74,77,None,81,None, 79,77,76,74,74,None,None,None]
n=int(71/b/4)
for q in range(n):
    t=q*4*b;A=ac[q%4]
    if q==n-1:
        for m in(60,64,67,72,76):P.put(P.punteo(m,2.2),t,.2);P.put(P.glock(84,1.5),t,.1)
        break
    P.put(P.bajo(A[0]),t,.32);P.put(P.bajo(A[0]+7),t+2*b,.25)
    for e,v in((.5,1),(1,.7),(1.5,1),(2.5,1),(3,.7),(3.5,1)):
        for j,m in enumerate(A[1]):P.put(P.punteo(m,.6),t+e*b+j*.01,.12*v,.25)
    if q>1:
        P.put(P.bombo(),t,.28);P.put(P.bombo(),t+2*b,.24)
        for e in(1,3):P.put(P.caja(),t+e*b,.05,-.1)
        for e in range(4):P.put(P.escoba(),t+(e+.5)*b,.09,-.35)
    for e in range(8):
        m=mel[(q%4)*8+e]
        if m and (q//4)%2==0:P.put(P.flauta(m,b*.45),t+e*b/2,.09,-.2)
        if m and (q//4)%2==1:P.put(P.glock(m+(12 if m<80 else 0)),t+e*b/2,.08,.2)
def timbre(t):
    for z in range(8):P.put(P.campana(98 if z%2 else 97,.4),t+z*.055,.08*(1-z*.06),.3)
for t in(3.2,33.4,62.8,68.8):timbre(t)
for t in(.9,3.8,11.4,15,20.4,23.5,25.1,28.3,29.8,51.5,56.5,64.8):P.pop(t)
# caída: silbato que baja y batacazo
u=np.arange(int(.55*sr))/sr;P.put(np.sin(2*np.pi*(1500*u-1150*u*u))*np.minimum(1,(.55-u)*20),13.8,.10)
P.golpe(14.35,.7,60);P.put(P.ruido(.4,300,3000,4)*np.exp(-np.arange(int(.4*sr))/sr*12),14.35,.3)
for i in range(9):P.put(P.glock([88,91,95,98][i%4],.5),14.7+i*.21,.04,(-1)**i*.5)
for i in range(4):P.soplo(33+3.5*i+3,.7,.25,500,4000)
for t in np.arange(36.6,39.6,.085):P.put(P.ruido(.035,600,3500,int(t*50))*np.exp(-np.arange(int(.035*sr))/sr*110),t,.10,0,.1)
for t in np.arange(47.3,50.5,.785):P.pop(t,72,.18)
for i in range(4):P.soplo(51.4+i*1.15,.9,.16,300,1200)
P.soplo(69.0,1.4,.25,300,2500)
P.guarda('son.wav',.1,.8,1.1,.6)
