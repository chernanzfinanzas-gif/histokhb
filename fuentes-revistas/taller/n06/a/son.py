import sys;sys.path.insert(0,'/home/claude/rev/com');from musica import *;from functools import partial
P=Pista(93.8,6);frase,cama,amb,grave=[partial(f,P) for f in(frase,cama,amb,grave)]
# caravana: laúd y flauta en re dórico, viento
amb(0,9,200,900,.06,1,1.5);cama(0,8.8,[(38,50,57),(36,48,55),(38,50,57)],.05)
frase(.6,.42,[(62,2),(65,1),(67,1),(69,3),(67,1),(65,1),(64,1),(62,2),(60,1),(62,3),(57,2)],P.punteo,.2,-.2);frase(2.2,.84,[(74,2),(72,1),(69,2),(67,1),(69,2)],P.flauta,.09,.3)
for t in np.arange(.5,8.4,1.1):P.put(P.glock(86,.15),t+rng.random()*.2,.018,rng.uniform(-.6,.6),.6)
# microbio: notas sueltas, latido
grave(8,17,36.7,.13)
for i in range(9):P.golpe(8.6+i*.93,.22,40)
for i in range(26):P.put(P.glock([74,75,81,80,86][i%5]-12*(i%3==0),.5),8.5+i*.32,.028,rng.uniform(-.8,.8),.8)
cama(8.4,17,[(50,57,63),(50,56,62)],.045)
# galeras: remo y metal
amb(16.6,25.6,200,2200,.08,3,1.5)
for i in range(6):P.put(P.bombo(),17.2+i*1.35,.42)
frase(17.4,.68,[(50,2),(57,1),(58,2),(57,1),(53,2),(52,1),(50,3)],P.metalv,.12);cama(16.8,25.6,[(38,50,57,62),(34,46,53,58)],.055)
# el mapa: coral que pierde voces según se apagan las luces
n=[(38,50,57,62,65,69),(36,48,55,60,64),(34,46,53,58,62),(33,45,52,57),(38,50,57),(38,45)]
for i,A in enumerate(n):
    for m in A:P.put(P.cuerda(m,3.1,.8),25.2+i*2.75,.06,rng.uniform(-.5,.5),.7)
for i in range(16):P.golpe(25.6+i*1.0,.18+.02*i,34)
for i in range(30):P.put(P.glock(98-i*.9,.3),25.8+i*.5,.03*(1-i/34),rng.uniform(-.8,.8),.8)
frase(27,.92,[(74,2),(73,1),(74,2),(70,1),(69,3),(67,1),(65,1),(64,1),(62,4)],P.cuerda,.10,0);amb(30,42.6,60,300,.12,5,3)
# Aviñón: hogueras
for t in np.arange(42,50,.11):
    if rng.random()<.5:P.put(P.ruido(.02,1500,7000,int(t*97)%997),t,.05*rng.random(),rng.uniform(-.6,.6),.15)
cama(42,50.2,[(43,55,58,62),(45,57,61,64)],.05);frase(42.6,.8,[(62,1),(67,1),(70,2),(69,1),(67,1),(66,2),(67,2)],P.cuerda,.10,-.2)
# Siena: una campana y un piano
for t in(50.4,53.2,56):
    for f,k in((38,.16),(50,.12),(57,.06),(65,.05)):P.put(P.glock(f+12,3.2),t,k,0,.9)
frase(51.6,1.0,[(69,1),(65,1),(62,2),(61,1),(62,2)],P.piano,.12,.1,0,.8)
# siega: vuelve el pulso, en mayor
frase(58.6,.34,[(50,1),(57,1),(62,1),(66,1),(69,1),(66,1),(62,1),(57,1)]*3,P.punteo,.16,-.2);cama(58.4,66.6,[(50,57,62,66),(43,55,59,67),(45,57,61,64)],.045);frase(59.2,.68,[(74,2),(76,1),(78,2),(76,1),(74,1),(73,1),(74,3)],P.flauta,.10,.2)
# Ragusa
amb(66,75.6,200,2400,.07,8,1.5);frase(66.8,.6,[(57,1),(62,1),(66,1),(69,2),(71,1),(69,1),(66,1),(64,1),(66,1),(62,3)],P.cuerda,.11,0);cama(66.4,75.4,[(38,50,57,66),(43,55,59,62),(45,57,61,64)],.05)
for i in range(8):P.put(P.bombo(),67+i*1.05,.24)
# hélice
for i in range(44):P.put(P.glock([62,66,69,74,78,81,78,74][i%8]+12*(i%16>7),.4),75.6+i*.19,.035,np.sin(i*.4)*.7,.7)
cama(75,84,[(43,55,62,66),(47,59,62,66),(45,57,61,64)],.05)
# final: vuelven las voces
for i,A in enumerate([(38,50,57),(43,55,59,62),(45,57,61,64,69),(38,50,57,62,66,69,74)]):
    for m in A:P.put(P.cuerda(m,2.6 if i<3 else 3.4,.6),84+i*2.1,.065,rng.uniform(-.5,.5),.7)
frase(84.6,.7,[(74,1),(78,1),(81,2),(79,1),(78,1),(76,1),(74,4)],P.piano,.16)
P.guarda('son.wav',.4,2)
