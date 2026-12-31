import sys;sys.path.insert(0,'/home/claude/rev/com');from songru import *
D=82;P=Pista(D,17)
ac=[(41,(60,65,69)),(46,(58,62,65)),(48,(58,64,67)),(41,(60,65,69))]
mel=[[72,None,69,72,77,None,76,74],[70,74,77,None,74,70,None,None],[72,None,76,79,82,79,76,None],[77,None,72,69,65,None,None,None]]
tr=[(38,(57,62,65)),(46,(58,62,65)),(43,(58,62,67)),(45,(57,61,64))];ml=[[62,None,65,69,None,None,67,65],[62,None,65,70,None,None,69,None],[67,None,70,74,None,72,70,None],[69,None,None,68,69,None,None,None]]
cancion(P,D,ac,mel,112,[(39,64.6,tr,ml)],('punteo','acordeon'))
pops(P,[.5,3.6,8.4,11,15.4,15.9,16.1,16.3,16.5,19,23.6,27.4,31.7,35.2,39.8,43.4,47.1,50.1,53.8,57.7,61.3,65,68.5,72.5,76.4])
amb(P,0,23,200,1100,.06,2,1)
for i in range(40):P.put(P.glock(88+int(rng.integers(0,14)),.09),.4+rng.random()*22,.016,rng.uniform(-.8,.8),.3)
for i in range(18):P.put(P.ruido(.04,2500,7000,i),58.4+i*.15,.05,.2,.1)
for i in range(18):P.put(P.bombo(),68.4+i*.33,.12)
P.guarda('son.wav',.2,1.2)
