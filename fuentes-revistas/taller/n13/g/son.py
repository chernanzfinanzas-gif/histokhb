import sys;sys.path.insert(0,'/home/claude/rev/com');from songru import *
D=78.6;P=Pista(D,23)
ac=[(50,(62,65,69)),(48,(60,64,67)),(46,(58,62,65)),(45,(57,61,64))]
mel=[[74,None,76,77,76,None,74,None],[72,None,74,76,72,None,67,None],[70,72,74,None,74,76,77,None],[76,None,73,None,69,None,None,None]]
eg=[(53,(60,65,69)),(48,(60,64,67)),(46,(58,62,65)),(48,(60,64,67))];me=[[77,None,81,None,79,77,76,None],[79,None,76,None,72,None,None,None],[74,None,77,None,76,74,72,None],[76,None,79,None,77,None,None,None]]
cancion(P,D,ac,mel,118,[(8.4,16.6,eg,me),(54.2,71.2,eg,me)],('punteo','flauta'))
rng=np.random.default_rng(3);S=[0,8.4,16.6,24.4,32,39.4,46.6,54.2,62.2,71.2]
P.soplo(S[3],7.4,.10,60,300)
for t in rng.uniform(S[3]+.2,S[4]-.4,38):P.soplo(t,.05,.09,1800,8000,0,.1)
for i in range(10):P.golpe(S[4]+.3+i*.68,.12,62)
P.golpe(S[5]+1.6,1.0,36);P.golpe(S[5]+1.63,.6,55);P.soplo(S[5]+1.6,1.8,.30,60,900,0,.6);P.soplo(S[5]+3.1,1.4,.16,300,2200)
for i in range(9):P.put(P.campana(88,.3),S[6]+.5+i*.72,.05,0,.4)
P.soplo(S[7],7.8,.07,250,1700)
for i in range(6):P.put(P.glock(79+[0,4,7][i%3],.5),S[9]+.6+i*.28,.09,-.4+.16*i,.7)
pops(P,[.9,4.5,S[1]+.3,S[1]+3.1,S[1]+5.2,S[2]+.5,S[2]+3.9,S[3]+.5,S[3]+3.8,S[4]+.5,S[4]+3.7,S[5]+.3,S[5]+4.1,S[6]+.8,S[6]+3.9,S[7]+.5,S[7]+3.8,S[8]+.5,S[8]+3.3,S[8]+6.5,S[9]+.9])
P.guarda('son.wav',.2,1.2)
