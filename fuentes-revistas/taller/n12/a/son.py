import sys;sys.path.insert(0,'/home/claude/rev/com');from banda import *
ESC=[(11,'D G D A','calma',[(66,1),(69,1),(74,2),(73,1),(69,1),(71,3),(69,1),(66,1),(67,1),(64,3)],'violin'),
(9,'G D Em A','arpegio',[(71,1),(74,1),(79,2),(78,1),(74,1),(76,2),(73,1),(69,2)],'flauta'),
(14,'D G A D G A','marcha',[(74,1),(74,.5),(76,.5),(78,1),(74,1),(79,1),(78,.5),(76,.5),(73,1),(69,1),(74,1),(74,.5),(76,.5),(78,1),(81,1),(79,1),(76,1),(74,2)],'punteo'),
(12,'Dm Bb Gm A','tension',None,'piano'),
(12,'Am F Dm E','tension',[(0,2),(69,2),(72,1),(71,1),(69,3),(65,1),(64,3)],'flauta'),
(9.5,'Am Em F E','hielo',[(76,2),(72,1),(71,2),(69,1),(72,1),(68,3)],'piano'),
(10.5,'Em C Am Bm','calma',[(0,1),(71,2),(76,2),(74,1),(71,1),(69,2),(71,1),(67,1),(66,3)],'flauta'),
(8,'D G A D','marcha',[(78,.5),(79,.5),(81,1),(78,1),(83,1),(81,.5),(79,.5),(78,.5),(76,.5),(73,1),(74,2)],'violin'),
(7,'G A D','marcha',[(79,.5),(81,.5),(83,1),(81,1),(85,1),(83,.5),(81,.5),(86,3)],'violin'),
(10,'Bm G D A','calma',[(78,2),(74,1),(71,2),(74,1),(78,1),(81,2),(76,2)],'violin'),
(9,'D G D','fin',None,'piano'),
(10,'G D Em C','arpegio',[(0,1),(79,1),(78,1),(74,2),(76,1),(71,1),(72,2),(71,2)],'piano'),
(9,'G A D D','fin',[(0,2),(78,1),(81,1),(86,3)],'violin')]
D=sum(e[0] for e in ESC);P=Pista(D,12);banda(P,ESC)
S=[0]
for e in ESC:S.append(S[-1]+e[0])
def vapor(a,b,f0,f1,k=.10):# resoplidos de la máquina, acelerando de f0 a f1 por segundo
    t=a
    while t<b:
        u=(t-a)/(b-a);f=f0+(f1-f0)*u;i=int((t-a)*7);d=min(.30,.8/f);P.soplo(t,d,k*(1.25 if i%4==0 else .8)*min(1,(b-t)*1.5),220,1900,0,.35);t+=1/f
def silbato(t,d=1.2,k=.07):
    for m in(69,73,76,79):P.put(P.metalv(m,d),t,k*.55,.15,.9)
    P.soplo(t,d+.2,k*.9,1500,6000,.15)
def campana(t,n,k=.05,s=.62):
    for i in range(n):P.put(P.campana(81,1.6),t+i*s,k*(1 if i%2==0 else .75),.25,.7)
def mazo(t,k=.2):
    P.put(P.campana(88,.5),t,k*.5,0,.5);P.golpe(t,k,70)
amb(P,0,11,200,1600,.05,3,1.5);vapor(1,10,1.1,1.1,.045);mazo(7.5,.34);P.put(P.campana(64,1.6),7.52,.09,.1,.5)
amb(P,11,20,900,5000,.03,5,1)
vapor(S[2]+1,S[3],1.6,4.2,.05)
# patina
vapor(S[3],S[3]+4.6,7.5,9,.13);P.soplo(S[3]+.3,4.4,.10,2600,9000,.2,.4);vapor(S[3]+5,S[4],1.5,2.6,.15);silbato(S[3]+8.9,1.3)
for i in range(11):mazo(S[4]+.15+i/1.15,.17);P.soplo(S[4]+.17+i/1.15,.25,.05,1500,7000)
grave(P,S[4],S[5],41,.06)
amb(P,S[5],S[6],250,1900,.17,8,1.2);vapor(S[5]+.5,S[6],1.5,1.9,.09)
amb(P,S[6],S[7],60,300,.16,9,1.6)
vapor(S[7],S[8],3.2,6,.10)
for i in range(30):mazo(S[7]+.2+i*.25,.055)
vapor(S[8],S[9],5,7,.05)
vapor(S[9],S[9]+6.6,3.6,.9,.14);campana(S[9]+1,11,.05);silbato(S[9]+7.4,1.5,.08)
for a in(1,1.8,2.6):P.put(P.glock(93,.25),S[10]+a,.16,0,.4);P.put(P.bombo(),S[10]+a,.3)
P.golpe(S[10]+4.5,.8,42);campana(S[10]+5.2,7,.055,.5)
for i in range(7):P.put(P.campana(74+[0,5,2,7][i%4],2),S[10]+5.4+i*.47,.04,-.5+.16*i,.9)
for i in range(18):P.put(P.glock(100,.06),S[11]+.3+i*.5,.06,-.2 if i%2 else .2,.3)
for i in range(3):P.put(P.campana(62,2.6),S[11]+6.2+i*1.1,.10,0,.9)
vapor(S[12],S[13],2.2,3.4,.05);silbato(S[12]+5.6,1.8,.05)
P.guarda('son.wav',.4,1.8);print(D)
