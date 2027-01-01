import sys;sys.path.insert(0,'/home/claude/rev/com');from son import *
I=[0,7,15,24.4,34,42,53,61,69.6,77.4];P=Pista(77.4,5);rng=np.random.default_rng(5)
def frase(t0,b,notas,ins,k,p=0,o=0,rev=.45):
    t=t0
    for m,d in notas:
        if m:P.put(ins(m+o,d*b*.95),t,k,p,rev)
        t+=d*b
def cama(t0,t1,ac,k=.05):
    n=len(ac);d=(t1-t0)/n
    for i,A in enumerate(ac):
        for m in A:P.put(P.cuerda(m,d+.5,.6),t0+i*d,k,rng.uniform(-.4,.4),.6)
def amb(a,z,lo,hi,k,sem=1,f=.9):
    d=z-a;y=P.ruido(d,lo,hi,sem);v=np.linspace(0,d,len(y));P.put(y*np.clip(v/f,0,1)*np.clip((d-v)/f,0,1),a,k,0,.1)
def grave(a,z,f0,k):
    n=int((z-a)*sr);v=np.arange(n)/sr;d=z-a;y=(np.sin(2*np.pi*f0*v+2*np.sin(v*.9))+.5*np.sin(2*np.pi*f0*1.5*v))*np.clip(v/2,0,1)*np.clip((d-v)/1.2,0,1);P.put(y,a,k,0,.2)
# mañana: lira y flauta doble, modo dórico
lira=[(50,1),(57,1),(62,1),(65,1),(69,1),(65,1),(62,1),(57,1)];cama(0,15.2,[(50,57,62),(48,55,64),(50,57,65),(45,57,64)],.04)
for i in range(6):frase(.4+i*2.4,.3,[(m+[0,-2,0,3,0,-2][i]*(1 if m<60 else 0),d) for m,d in lira],P.punteo,.17,-.2)
frase(1.4,.6,[(74,2),(72,1),(74,1),(77,2),(76,1),(74,1),(72,2),(69,4),(None,1),(74,1),(76,1),(77,2),(74,1),(72,1),(74,3)],P.flauta,.10,.2)
amb(7,15,300,1800,.05,2)
for t in(8.2,8.9,10.4,11.7,13.1):P.put(P.glock(90+int(rng.integers(0,6)),.2),t,.02,rng.uniform(-.7,.7),.4)
# la nube: retumba
P.golpe(15.2,.75,30);P.golpe(15.5,.5,38);grave(15,34.4,36.7,.17);amb(15,53,40,220,.22,3,1.6);cama(15.6,24.6,[(38,50,57,60),(38,51,58,62)],.055)
frase(18,.9,[(62,2),(63,1),(62,1),(60,1),(58,2)],P.cuerda,.11,0)
# lluvia de piedra
for t in np.arange(24.2,33.8,.028):P.put(P.ruido(.03,900,6000,int(t*199)%997)*np.exp(-np.arange(int(.03*sr))/sr*150),t+rng.uniform(0,.03),(.02+.13*rng.random()**3)*min(1,(t-24.2)/2),rng.uniform(-.9,.9),.12)
cama(24.4,34.2,[(38,50,53,57),(36,48,51,55),(34,46,50,53)],.055)
for i in range(13):P.put(P.piano([50,53,57,53][i%4]+(12 if i%4==2 else 0),1.6),24.8+i*.74,.10,.2)
for t in(29.6,32):P.golpe(t,.35,34)
# flota: tambor de remo
for i in range(11):P.put(P.bombo(),34.2+i*.72,.5);P.put(P.ruido(.4,200,1400,i)*np.sin(np.pi*np.linspace(0,1,int(.4*sr))),34.45+i*.72,.10)
frase(34.4,.72,[(57,1),(62,1),(65,1),(69,2),(67,1),(65,1),(62,1),(64,2)],P.metalv,.13);cama(34,42.2,[(38,50,57,62),(43,55,58,62),(45,57,61,64)],.055);amb(34,42.2,250,2600,.07,8)
# nube ardiente
grave(41.8,53.4,32.7,.24);amb(42.6,53.4,60,900,.42,4,2.6);amb(44,53.4,900,5000,.10,6,2.6)
for t in(42.2,44.4,46.1,47.9,49.8):P.golpe(t,.7,28+int(rng.integers(0,8)))
for i,A in enumerate(((38,44,50),(39,45,51),(40,46,52),(41,47,53))):
    for m in A+(A[0]+24,):P.put(P.cuerda(m,2.9,.8),42.6+i*2.4,.07,rng.uniform(-.5,.5),.6)
# silencio
amb(53,61.2,200,900,.035,7,1.5);frase(54,1.15,[(69,1),(65,1),(62,2),(60,1),(62,2)],P.piano,.13,0,0,.7)
for z in range(18):P.put(P.glock(74+[0,3,7][z%3],.5),56.6+z*.19,.03*(z/18),.3,.5)
# el pozo
frase(61.3,.5,[(50,1),(57,1),(62,1),(66,1),(69,1),(66,1),(62,1),(57,1)]*2,P.punteo,.19,-.2);frase(62,1,[(74,1.5),(73,.5),(74,1),(78,2),(76,1),(74,1),(73,1)],P.cuerda,.09,.2);cama(61,69.8,[(50,57,62,66),(47,59,62,66),(43,55,59,67)],.05)
for t in np.arange(61.6,69,.9):P.put(P.glock(95,.12),t+rng.random()*.6,.03,rng.uniform(-.8,.8),.7)
# final
cama(69.6,76.8,[(43,55,59,67),(45,57,61,64),(50,57,62,66)],.06);frase(70.2,.6,[(74,1),(78,1),(81,2),(79,1),(78,1),(76,1),(74,3)],P.piano,.16);frase(70.4,.3,lira+[(50,1),(57,1),(62,1),(66,1),(69,1),(66,1),(62,4)],P.punteo,.12,-.2)
P.guarda('son.wav',.4,2)
