import sys;sys.path.insert(0,'/home/claude/rev/com');from songru import *
D=79.8;P=Pista(D,22)
ac=[(48,(60,64,67)),(48,(60,64,67)),(53,(60,65,69)),(55,(59,62,67))]
mel=[[67,67,72,None,72,74,76,None],[76,74,72,None,67,None,None,None],[69,69,77,None,77,76,74,None],[71,74,79,None,77,None,74,None]]
eg=[(45,(57,60,64)),(41,(57,60,65)),(48,(55,60,64)),(43,(55,59,62))];me=[[76,None,72,None,69,None,72,None],[77,None,76,None,72,None,None,None],[79,None,76,None,72,None,67,None],[74,None,71,None,67,None,None,None]]
cancion(P,D,ac,mel,126,[(24.4,39.8,eg,me),(49.5,57,eg,me)],('punteo','flauta'))
rng=np.random.default_rng(3)
def chu(a,b,f0,f1,k=.09):
    t=a;i=0
    while t<b:
        f=f0+(f1-f0)*(t-a)/(b-a);P.soplo(t,min(.28,.8/f),k*(1.25 if i%4==0 else .8),260,2000,0,.35);t+=1/f;i+=1
def pii(t,d=.9,k=.08):
    for m in(72,76,79,82):P.put(P.metalv(m,d),t,k*.5,.1,.8)
    P.soplo(t,d+.1,k,1600,6000,.1)
chu(.3,8,2.2,3.2,.07);pii(1.2,.5);pii(1.9,1.1);chu(9,16,3,5,.05)
for i in range(8):P.put(P.campana(90,.4),24.6+i/1.15,.10,0,.4);P.golpe(24.6+i/1.15,.14,75)
P.soplo(32,7.4,.16,300,2200);P.soplo(40.2,3,.10,1200,5000);chu(43.2,49.4,2,4.2,.11);P.soplo(49.8,7,.10,70,300)
chu(57.4,62.8,3.4,1,.11);P.golpe(62.7,.4,60);pii(63,.8)
for i in range(3):P.put(P.glock(91,.25),66.0+i*.63,.16,0,.3)
for i in range(6):P.put(P.campana(76+[0,4,7][i%3],1.4),69.2+i*.3,.05,-.4+.16*i,.8)
pii(73.2,.5);pii(73.9,1.4);chu(72.6,79,2.4,4,.06)
pops(P,[1,4.5,8.7,12.2,16.7,20.4,24.9,28.2,32.5,36.1,40.1,43.1,46.1,49.9,53.4,57.4,62.2,65.8,68.7,73.3])
P.guarda('son.wav',.2,1.2)
