import sys;sys.path.insert(0,'/home/claude/rev/com');from banda import *
E=[(8.6,'Am F C','hielo',[(76,3),(72,1),(74,2),(69,4)],'violin'),(16.4,'Am F G Am Dm F','marcha',[(69,1),(72,1),(76,2),(74,1),(72,1),(74,2),(71,2),(67,2),(69,1),(72,1),(77,2),(76,1),(74,1),(76,4)],'acordeon'),(8,'F C G','calma',[(72,2),(77,2),(76,1),(74,1),(79,4)],'flauta'),
(8.4,'Am E Am','tension',[(76,2),(75,1),(76,1),(71,3),(69,4)],'violin'),(8.6,'Fm Am','hielo',[(72,3),(68,3),(69,5)],'piano'),(8.6,'Dm Am E','calma',[(74,2),(77,1),(76,2),(72,2),(71,4)],'violin'),(8.4,'Am Dm E','tension',[(81,1),(80,1),(81,1),(77,2),(76,2),(74,1),(76,4)],'violin'),
(7,'C G','hielo',None,''),(13,'Am Em F C','arpegio',[(76,3),(74,2),(71,3),(72,3),(69,2),(67,5)],'flauta'),(7,'F G','hielo',[(81,2),(79,1),(77,2),(74,3)],'glock'),(11.4,'Dm Am Bb E','tension',None,''),
(8,'C F G','calma',[(67,1),(69,1),(72,3),(74,1),(72,1),(69,2),(67,3)],'flauta'),(7.8,'F G C','arpegio',[(72,1),(74,1),(76,2),(79,2),(77,1),(76,1),(74,3)],'violin'),(8.4,'F G C','fin',[(81,2),(79,1),(76,3),(74,1),(72,4)],'piano')]
D=sum(e[0] for e in E);P=Pista(D,5);banda(P,E)
u=np.arange(P.n)/sr;v=lambda a,b:np.clip((u-a)/2.5,0,1)*np.clip((b-u)/2.5,0,1)
P.put(P.ruido(D,300,1900,6)*(.55+.45*np.sin(2*np.pi*u/6.1)*np.sin(2*np.pi*u/4.3+1))*(.22+.6*v(25,42)+1.3*v(40,51)+.4*v(56,60)),0,.17,.1,.25)
P.put(P.ruido(D,60,700,3)*(.5+.5*np.sin(2*np.pi*u/3.1))*v(58,67.5),0,.40,-.1,.25)
for t in(52.4,54.1,55.6):P.golpe(t,.5,33);P.put(P.ruido(.7,150,1200,int(t))*np.exp(-np.arange(int(.7*sr))/sr*6),t,.16,.3,.4)
P.guarda('son.wav',1,2.5,3,1);print(D)
