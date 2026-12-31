from graf import *
from datos import D
G={}
def acc(k,a=1965,b=2025):
    p=1;o=[(a-1,1)]
    for y in range(a,b+1): p*=1+D[y][k]/100;o.append((y,p))
    return o
f=lambda v:es(v)+' $'
G['g01-crecimiento']=lineas('Un dólar de 1965','Con dividendos. Cada raya multiplica por diez',[('b',acc(0),A,'60.889 $\nBerkshire'),('s',acc(1),B,'455 $\nS&P 500')],[1965,1985,2005,2025],[1,10,100,1000,10000,100000],1964,2025,.7,100000,log=True,fy=lambda v:es(v),der=140)
G['g01-epocas']=lineas('Un dólar de 2005','La tercera época: un empate',[('b',acc(0,2005),A,''),('s',acc(1,2005),B,'8,5 $ el índice\n8,6 $ Berkshire')],[2005,2010,2015,2020,2025],[2,4,6,8],2004,2025,0,9.5,fy=f,der=190,ley=[('Berkshire',A),('S&P 500',B)])
G['g03-coca']=lineas('Lo que valían las Coca-Colas','400 millones de acciones, en miles de millones de dólares',[('k',[(1993,4.168),(1996,10.525),(2000,12.188),(2007,12.274),(2016,16.584),(2019,22.14),(2026.75,34.43)],A,'34,4\nsept. 2026')],[1995,2005,2015,2025],[10,20,30],1993,2026.75,0,37,der=130,puntos=True,zona=[(1996,2007,'once años')])
G['g05-sees']=barras_h("See's, de 1972 a 2007",'Crecimiento medio anual',[('Libras vendidas',1.9,A,'1,9 %'),('Precio por libra',5.4,A,'5,4 %'),('Ventas',7.5,A,'7,5 %'),('Beneficio',8.3,A,'8,3 %')])
G['g06-float']=barras_h('El float de Berkshire','Miles de millones de dólares',[('1990',1.632,A,'1,6'),('2000',27.871,A,'27,9'),('2010',65.832,A,'65,8'),('2019',129.423,A,'129,4'),('2024',171,A,'171')],izq=100)
P=[('Coca-Cola',37),('GEICO',15.6),('Gillette',12.7),('Capital Cities',11),('Wells Fargo',7.8),('Freddie Mac',6),('Washington Post',3.9),('General Dynamics',3.6),('Guinness',2.4)]
G['g07-cartera']=barras_h('Nueve empresas','Cartera de Berkshire en bolsa, final de 1993',[(n,v,A,str(v).replace('.',',')+' %') for n,v in P],alto=26,paso=42)
G['g09-precio']=barras_h('La misma empresa, cinco precios','Ganancia anual en diez años si crece un 10 % y se vende a 15 veces',[('15 veces',10,A,'10,0 %'),('20 veces',6.9,A,'6,9 %'),('30 veces',2.6,A,'2,6 %'),('40 veces',-.3,B,'−0,3 %'),('60 veces',-4.2,B,'−4,2 %')])
idx=[100,63,79.8,91.8,93.7,108.7,143.8,163.4,165.7,185.4,225.8]
F=[[-16.5,11.3,5.9,-6.3,3.4,10.5,4.7,1.6,-3.2,12.2],[-22.3,14.5,6.8,-1.3,9.6,15.2,4,2.5,1.9,10.6],[-21.3,21.4,13.3,5.9,5.7,8.8,18.9,5.4,-1.7,15.6],[-29.3,16.5,4.9,-6.3,6.2,14.2,.7,1.4,2.5],[-30.1,16.8,11.9,-2.8,9.1,14.4,-2.1,-5,4.4,18]]
fin=['','','El mejor de\nlos cinco: 188','','']
S=[]
for r,e in zip(F,fin):
    p=100;o=[(2007,100)]
    for i,x in enumerate(r): p*=1+x/100;o.append((2008+i,p))
    S.append(('f',o,B,e))
S.append(('i',[(2007+i,v) for i,v in enumerate(idx)],A,'Índice: 226'))
G['g11-apuesta']=lineas('La apuesta, año a año','100 dólares en el índice y en cada uno de los cinco fondos',S,[2007,2010,2013,2017],[50,100,150,200],2007,2017,40,235,der=170,ley=[('El índice',A),('Los cinco fondos',B)])
if __name__=='__main__': guarda('img2',G)
