from graf import *
D={}
yrs=range(31)
D['g01-interes']=lineas('100 € al 5 % durante treinta años','Al principio casi no se nota',[('Sin tocar',[(y,100*1.05**y) for y in yrs],A,'432 €\nsin tocarlo'),('Gastando',[(y,100+5*y) for y in yrs],B,'250 €\ngastando\nel premio')],[0,10,20,30],[100,200,300,400],0,30,50,450,fx=lambda x:f'{x} años' if x else 'Hoy',fy=lambda v:f'{v} €')
def persona(x,y,c): return f'<g transform="translate({x},{y})" fill="{c}"><circle cx="0" cy="-26" r="10"/><path d="M-13 14V-3q0-10 13-10t13 10v17z"/></g>'
c=''
for i,(a,n,x) in enumerate([('1980',7,'128 pesetas'),('Hacia 1990',2,'unas 350 pesetas'),('2002',1,'4,45 €'),('2010',0,'6,52 €'),('2025',0,'6,88 €')]):
    y=126+i*64; c+=t(24,y+2,a,20,w=700)+t(24,y+24,x,16,c=S)
    c+=''.join(persona(220+k*42,y+10,A) for k in range(n)) if n else t(206,y+10,'No llega ni para uno',18,c=S)
D['g01-cine']=marco('A quién invita el billete de la abuela','Entradas de cine que se pagan con 1.000 pesetas (6,01 €)',440,c)
D['g03-comision']=lineas('10.000 € durante treinta años','El mismo bote, que sube un 7 % al año',[('s',[(y,10000*1.07**y) for y in yrs],A,'76.123 €\nsin comisión'),('c',[(y,10000*1.05**y) for y in yrs],B,'43.219 €\ncon un 2 %')],[0,10,20,30],[20000,40000,60000,80000],0,30,0,80000,fx=lambda x:f'{x} años' if x else 'Hoy',fy=lambda v:es(v))
D['g05-paso']=barras_h('El dinero de paso de Berkshire','Miles de millones de dólares',[('1967',.02,A,'0,02'),('2004',46,A,'46'),('2009',62,A,'62'),('2024',171,A,'171')],izq=100)
D['g07-dividendo']=barras_h('Lo que costó y lo que daba al año','Las acciones de Coca-Cola de Berkshire, en millones de dólares',[('Precio pagado',1300,B,'1.300'),('Dividendo de 1994',75,A,'75'),('Dividendo de 2022',704,A,'704')])
D['g08-cuesta']=barras_h('La cuesta de volver','Cuánto hay que ganar para recuperar lo perdido',[('Si pierdes un 10 %',11,A,'11 %'),('Si pierdes un 20 %',25,A,'25 %'),('Si pierdes un 50 %',100,A,'100 %'),('Si pierdes un 78 %',355,A,'355 %')])
D['g12-apuesta']=barras_h('La apuesta de los diez años','Ganancia total, de 2008 a 2017',[('El fondo aburrido',125.8,A,'125,8 %'),('El mejor\nde los expertos',87.7,B,'87,7 %'),('Los expertos,\nde media',36.3,B,'36,3 %'),('El peor\nde los expertos',2.8,B,'2,8 %')])
guarda('img1',D)
