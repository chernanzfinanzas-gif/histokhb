import sys;sys.path.insert(0,'/home/claude/rev/com');from son import *
D=103.5;P=Pista(D,4);T=[0,9.3,21.4,34.2,43.6,55.4,66.6,78.4,87.8,95.8,D]
# mar de fondo
u=np.arange(P.n)/sr;ola=P.ruido(D,60,700,3);env=.55+.45*np.sin(2*np.pi*u/7.3)*np.sin(2*np.pi*u/5.1+1)
def ventana(a,b,f=1.5):return np.clip((u-a)/f,0,1)*np.clip((b-u)/f,0,1)
P.put(ola*env*(.5+.5*(ventana(0,10)+ventana(33.5,44)+ventana(78,88.5))),0,.17,0,.2)
P.put(P.ruido(D,500,2600,6)*(.6+.4*np.sin(2*np.pi*u/6.7))*(ventana(55.5,78.5,2.5)*.9+.12),0,.13,.2,.2)
# armonía por escenas (re menor / fa mayor / re mayor)
A={'Dm':(50,57,62,65,69),'Bb':(46,58,62,65,70),'F':(53,57,60,65,69),'C':(48,55,60,64,67),'Gm':(43,58,62,67,70),'A':(45,57,61,64,69),'D':(50,57,62,66,69),'G':(43,59,62,67,71),'Em':(52,59,64,67,71),'A7':(45,57,61,64,67)}
PR=[['Dm','F','C'],['Dm','Bb','F','C'],['Gm','Dm','Bb','A'],['Dm','Gm','A'],['Bb','F','C','Dm'],['Gm','Dm','Gm','A'],['D','G','D','A7'],['Em','G','D'],['G','D','A7'],['D','G','D']]
for i,pr in enumerate(PR):
    d=(T[i+1]-T[i])/len(pr)
    for j,c in enumerate(pr):
        t=T[i]+j*d;a=A[c];q=.6 if i in(2,3) else 1
        for z,m in enumerate(a):P.put(P.cuerda(m,round(d,2),.8),t,.052*q,(z-2)*.25,.6)
        P.put(P.bajo(a[0]-12,3.),t,.22)
        if i in(1,4,6,8,9):
            s=d/8
            for k in range(8):P.put(P.punteo(a[1+[0,1,2,3,2,1,2,3][k]]+(12 if i==6 else 0),1.4),t+k*s,.15,.35*(-1)**k,.6)
# melodía de flauta
def mel(t0,L,k=.10,o=0,b=.62):
    t=t0
    for m,d in L:
        if m:P.put(P.flauta(m+o,d*b*.95),t,k,-.1,.7)
        t+=d*b
mel(1.2,[(69,2),(74,2),(72,1),(74,1),(77,3),(76,2),(72,3)])
mel(35.2,[(74,3),(72,1),(70,2),(69,4),(67,2),(69,5)],.085)
mel(45,[(77,2),(76,1),(74,1),(72,2),(74,3),(69,2),(72,2),(74,4)],.09)
mel(67.2,[(74,1),(78,1),(81,2),(79,1),(78,1),(76,2),(74,1),(78,1),(81,1),(83,1),(86,4)],.11)
mel(89,[(79,2),(83,2),(86,3),(85,1),(81,3)],.09)
mel(96.4,[(81,2),(83,1),(86,3),(85,1),(83,1),(81,5)],.09)
for t in T[1:-1]:P.golpe(t,.42,38)
# crujidos de madera y campana de a bordo
rng=np.random.default_rng(4)
for a,b in((0,9),(34,43.5),(79,87)):
    for t in np.arange(a+1,b,1.35):y=P.ruido(.22,250,900,int(t*31))*np.exp(-np.arange(int(.22*sr))/sr*14);P.put(y,t+rng.uniform(0,.5),.10,rng.uniform(-.6,.6),.4)
for t in(.6,34.4,43.9):P.put(P.campana(81,2),t,.07,.4,.6)
# día a día: golpe de tambor en la travesía
for t in np.arange(22,42.5,1.24):P.put(P.bombo(),t,.30)
# muro de viento: notas que caen
for t in(59,60.8,62.5,64.3):
    for z,m in enumerate((74,72,69,65)):P.put(P.cuerda(m,.5,.05),t+z*.16,.06,.4,.6)
# reloj
for i,t in enumerate(np.arange(78.8,88,.2)):P.put(P.ruido(.02,2500,7000,5+i%2)*np.exp(-np.arange(int(.02*sr))/sr*260),t,.12 if i%5 else .22,.3,.15)
for m in(50,62,66,69,74,78):P.put(P.cuerda(m,4.5,.3),98.2,.05,0,.7);P.put(P.punteo(m,3),98.2,.14,0,.7)
P.guarda('son.wav',1,2.5,3,1)
