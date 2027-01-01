import sys;sys.path.insert(0,'/home/claude/rev/com');from songru import *
D=79.8;P=Pista(D,20)
ac=[(53,(60,65,69)),(46,(58,62,65)),(48,(58,60,64)),(53,(60,65,69))]
mel=[[72,None,77,76,77,None,81,None],[82,None,81,79,77,None,74,None],[76,77,79,None,76,72,67,None],[69,72,77,None,81,None,None,None]]
eg=[(50,(57,62,65)),(46,(58,62,65)),(43,(58,62,67)),(45,(57,61,64))];me=[[74,None,77,None,81,None,79,77],[74,None,77,None,82,None,None,None],[79,None,77,74,70,None,74,None],[73,None,76,None,81,None,None,None]]
cancion(P,D,ac,mel,120,[(23.8,31.8,eg,me)],('punteo','flauta'))
P.soplo(8.4,7.4,.12,200,1500);P.soplo(32.2,7.6,.10,300,2500);P.soplo(40.4,8.4,.16,250,2200)
for a,b,f in((24,31.6,13),(49.2,56.4,11)):
    for i in range(int((b-a)*f)):P.put(P.bombo(),a+i/f,.045)
P.soplo(57.1,2.4,.16,900,5000);P.golpe(61.8,.6,60);P.soplo(62.9,2.6,.16,900,5000);P.soplo(66,6.6,.24,150,1500)
pops(P,[.4,3.1,5.6,8.7,12.4,16.7,20.2,24.3,26.8,28.8,33,36.5,40.7,44.5,49.2,53,56.9,60,62.7,66.2,69.3,73.8])
for i in range(12):P.put(P.glock(72+i,.2),28.8+i*.166,.05,.1,.3)
P.guarda('son.wav',.2,1.2)
