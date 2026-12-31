import sys;sys.path.insert(0,'/home/claude/rev/com');from songru import *
D=81.2;P=Pista(D,18)
ac=[(43,(59,62,67)),(48,(60,64,67)),(50,(57,62,66)),(43,(59,62,67))]
mel=[[74,None,71,74,79,None,78,76],[76,72,None,76,79,None,76,None],[78,None,74,78,81,79,78,76],[79,None,74,71,67,None,None,None]]
eg=[(38,(57,62,65)),(39,(58,63,67)),(38,(57,62,65)),(45,(57,61,64))];me=[[62,None,63,66,67,None,66,63],[63,None,67,70,None,67,63,None],[62,63,66,None,69,None,66,63],[62,None,None,61,62,None,None,None]]
cancion(P,D,ac,mel,120,[(39.6,47.8,eg,me)],('flauta','punteo'))
for i in range(28):P.put(P.bombo(),16+i*.5,.10)
pops(P,[.5,3,5.4,8.8,12,16.2,19.4,23.5,27,31.8,33,34.2,35.4,36.4,40.1,42.8,43.4,44,44.4,48.2,50.4,51,54.6,57.6,61.2,65.9,69.4,72,76.1])
for i in range(12):P.put(P.glock(70+i%5*3,.15),51.2+i*.17,.06,.2,.3)
for t in(32.2,33.4,34.6,35.8):P.golpe(t,.4,48)
P.guarda('son.wav',.2,1.2)
