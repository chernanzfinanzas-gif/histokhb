import sys;sys.path.insert(0,'/home/claude/rev/com');from musica import *;from functools import partial
D=81.6;P=Pista(D,16);frase,cama,amb,grave=[partial(f,P) for f in(frase,cama,amb,grave)]
b=60/116;ac=[(48,(60,64,67)),(45,(60,64,69)),(41,(60,65,69)),(43,(59,62,67))]
men=[(45,(57,60,64)),(41,(57,60,65)),(38,(57,62,65)),(40,(56,59,64))]
mel=[[79,None,76,79,81,79,76,72],[74,76,77,None,76,74,72,None],[76,None,72,76,79,76,74,71],[72,74,76,None,79,None,84,None]]
mm=[[76,None,72,71,69,None,71,72],[74,None,72,71,69,68,69,None],[77,76,74,None,72,71,69,None],[71,72,74,None,76,None,None,None]]
n=int(D/(4*b))
for q in range(n):
    t=q*4*b;osc=16.2<=t<48.6;A=(men if osc else ac)[q%4]
    if q==n-1:
        for m in(48,55,60,64,67,72,76):P.put(P.punteo(m,2.6),t,.16)
        P.put(P.glock(84,2),t,.14);break
    P.put(P.bajo(A[0]-12+(12 if A[0]<43 else 0)),t,.3);P.put(P.bajo(A[0]-5+(12 if A[0]<43 else 0)),t+2*b,.24)
    for k in(1,3):
        for j,m in enumerate(A[1]):P.put(P.punteo(m,.4),t+k*b+j*.01,.10 if not osc else .07,.3)
    for k in range(8):P.put(P.escoba(),t+k*b/2,.09 if k%2 else .05,-.4)
    if not osc:
        P.put(P.bombo(),t,.25);P.put(P.bombo(),t+2*b,.2)
    if q>=1:
        for k,m in enumerate((mm if osc else mel)[q%4]):
            if m:P.put(P.punteo(m,.6) if osc or (q//4)%2 else P.flauta(m,b*.48),t+k*b/2,.15 if osc or (q//4)%2 else .09,-.15)
            if m and not osc and k%4==0:P.put(P.glock(m+12,.5),t+k*b/2,.035,.4)
for t in(.5,2.8,7,7.2,7.4,7.6,7.8,8,10.8,14,17.4,21.2,25.2,28.8,32.6,36.6,40.6,43.8,49.2,52.2,55.8,58.6,61.2,68,71.6,76.2):P.pop(t)
for i in range(60):P.put(P.glock(88+int(rng.integers(0,14)),.09),6.4+rng.random()*10,.016,rng.uniform(-.8,.8),.3)
for i in range(16):P.pop(33+i*.29)
amb(48.6,58,300,2400,.05,4,1);amb(67.4,75,1500,8000,.05,5,.6)
for i in range(40):P.put(P.glock(92+int(rng.integers(0,12)),.08),67.6+rng.random()*7,.02,rng.uniform(-.8,.8),.3)
for z,m in enumerate((72,76,79,84,88)):P.put(P.glock(m,.8),64.1+z*.08,.09,.2,.4)
P.guarda('son.wav',.2,1.2)
