import sys;sys.path.insert(0,'/home/claude/rev/com');from banda import *
E=[(9.2,'Dm F C','calma',[(69,2),(74,2),(72,1),(74,1),(77,3),(76,2),(72,3)],'flauta'),(9,'Dm Bb F C','arpegio',None,''),(7,'Gm A','hielo',[(74,3),(73,1),(74,2),(69,4)],'violin'),(10,'Gm Dm Bb A','calma',[(70,3),(69,3),(67,2),(69,4),(62,4)],'piano'),
(8.2,'Dm Gm A','tension',[(74,3),(72,1),(70,2),(69,4)],'violin'),(6.6,'D G','arpegio',[(74,1),(78,1),(81,2),(83,1),(81,1),(78,3)],'flauta'),(7,'Bb F C','arpegio',None,''),(7.6,'F C Dm','calma',[(77,2),(76,1),(74,1),(72,2),(74,3),(69,3)],'flauta'),
(8.8,'Gm Dm A','tension',None,''),(7.8,'D G A','calma',[(74,2),(78,1),(81,3),(79,1),(78,1),(76,3)],'violin'),(7.2,'D G D','arpegio',[(74,1),(78,1),(81,2),(79,1),(78,1),(76,2),(83,1),(86,4)],'flauta'),(7.4,'F Bb C','marcha',[(77,1),(76,1),(74,1),(72,1),(74,2),(77,2),(79,3)],'acordeon'),
(8.6,'Em G D','hielo',[(71,2),(74,1),(76,2),(79,3),(78,3)],'piano'),(7.8,'G D C','calma',[(79,2),(83,2),(86,3),(85,1),(81,3)],'flauta'),(6,'G D','arpegio',None,''),(7.8,'D G D','fin',[(81,2),(83,1),(86,3),(85,1),(83,1),(81,4)],'flauta')]
D=sum(e[0] for e in E);P=Pista(D,4);banda(P,E)
u=np.arange(P.n)/sr;P.put(P.ruido(D,60,700,3)*(.55+.45*np.sin(2*np.pi*u/7.3)*np.sin(2*np.pi*u/5.1+1)),0,.15,0,.2)
v=lambda a,b:np.clip((u-a)/2,0,1)*np.clip((b-u)/2,0,1)
P.put(P.ruido(D,500,2600,6)*(.1+.9*v(65.4,74.2)+.8*v(82,89.4)),0,.12,.2,.2)
for i,t in enumerate(np.arange(97,105,.25)):P.put(P.ruido(.02,2500,7000,5+i%2)*np.exp(-np.arange(int(.02*sr))/sr*260),t,.12 if i%4 else .2,.3,.15)
P.guarda('son.wav',1,2.5,3,1);print(D)
