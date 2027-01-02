import sys;sys.path.insert(0,'/home/claude/rev/com');from banda import *
ESC=[(10,'Dm Gm A Dm','calma',[(69,2),(70,1),(69,1),(67,1),(65,1),(64,2),(65,1),(62,2)],'violin'),
(11,'Dm Bb C A','arpegio',[(74,2),(72,1),(70,1),(69,2),(67,1),(69,3)],'violin'),
(11,'Am F Dm E','tension',[(0,2),(76,2),(74,1),(72,1),(71,2),(69,1),(68,3)],'flauta'),
(9,'Dm C Bb A','marcha',[(74,1),(74,.5),(72,.5),(70,1),(69,1),(70,1),(72,1),(69,2)],'punteo'),
(10,'Gm Dm A','tension',None,'piano'),
(13,'Dm Gm C F A','marcha',[(74,1),(77,1),(76,.5),(74,.5),(79,1.5),(77,.5),(76,1),(72,1),(77,2),(76,1),(74,.5),(73,.5),(74,1),(76,2)],'violin'),
(10,'Dm A Bb A','marcha',[(81,1),(79,.5),(77,.5),(76,1),(73,1),(74,1),(77,1),(76,2)],'violin'),
(10,'Gm Em Dm A','hielo',[(0,1),(82,2),(81,1),(79,2),(76,2),(73,3)],'piano'),
(13,'Dm Gm Dm Bb A','calma',[(0,1),(74,2),(77,1),(76,1),(74,2),(70,1),(69,2),(70,1),(73,1),(74,2),(73,2)],'flauta'),
(8,'Dm Bb A','tension',[(0,2),(74,3),(73,3)],'violin'),
(11,'G Em C D','arpegio',[(74,1),(79,2),(78,1),(76,1),(74,2),(72,1),(71,1),(74,3)],'flauta'),
(9,'G D G','fin',[(0,2),(74,1),(78,1),(79,3)],'violin')]
D=sum(e[0] for e in ESC);P=Pista(D,13);banda(P,ESC)
S=[0]
for e in ESC:S.append(S[-1]+e[0])
def canonazo(t,k=1):P.golpe(t,1.0*k,34);P.golpe(t+.03,.7*k,52);P.soplo(t,2.2,.34*k,50,900,.0,.6)
def fuego(a,b,k=.05):
    amb(P,a,b,300,2600,k,5,1);rng=np.random.default_rng(int(a*10))
    for t in rng.uniform(a,b-.2,int((b-a)*5)):P.soplo(t,.05,k*1.8,1800,8000,0,.1)
def campana(t,n,m=57,k=.09,s=1.1):
    for i in range(n):P.put(P.campana(m,3),t+i*s,k*(1 if i%2==0 else .8),.15,.9)
amb(P,0,S[1],80,500,.05,4,1);fuego(0,S[1],.02)
amb(P,S[1],S[2],120,900,.07,6,1)
fuego(S[2],S[3],.09);amb(P,S[2],S[3],60,260,.13,7,1)
for i in range(13):P.golpe(S[3]+.3+i*.68,.13,62);P.soplo(S[3]+.34+i*.68,.22,.05,300,1500)
canonazo(S[4]+1.2);canonazo(S[4]+5.4)
for i in range(4):canonazo(S[5]+.9+i*2.2,.28)
for i in range(18):P.golpe(S[6]+.2+i*.52,.20 if i%4==0 else .11,58)
amb(P,S[6],S[7],250,1700,.07,8,1.2);amb(P,S[7],S[8],70,420,.08,9,1)
fuego(S[8],S[9],.05);campana(S[8]+.6,8)
for i in range(12):P.golpe(S[8]+10.1+i*.24,.10+.02*i,54)
for i in range(6):P.golpe(S[9]+.1+i*.3,.3-.03*i,50)
amb(P,S[9],S[10],60,300,.10,10,1)
amb(P,S[10],S[11],300,2600,.05,11,1)
rng=np.random.default_rng(2)
for t in rng.uniform(S[10]+.4,S[11]-.6,14):P.put(P.campana(88,.35),t,.03,.3,.4)
P.guarda('son.wav',.4,1.8);print(D)
