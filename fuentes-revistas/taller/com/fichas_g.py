"""Enlaces del Grumete a las fichas de la app: número -> apartado -> [(ficha, rótulo)]. Lo aplica gru.hacer al final de cada apartado que no tenga ya enlaces."""
F={1:{'hambre':[('mod1-1','La primera vuelta al mundo')],'estrella':[('mod2-15','Galileo')],'reloj':[('mod4-9','Cook y el Pacífico')]},
2:{'animales':[('paleolitico-16','Las glaciaciones')],'carrera':[('con2-3','El reparto de África, en la misma época')],'iglu':[('med2-13','Los vikingos en América')],'josefina':[('con5-14','El cambio climático')]},
3:{'cuento':[('des-tambora','El año sin verano')],'cinco':[('con1-19','Fotografía, telégrafo y vapor')],'chicas':[('con2-8','Sufragistas: el voto de las mujeres')],'coche':[('con2-0','La segunda Revolución Industrial')]},
4:{'arbol':[('neolitico-6','Agriculturas de otros mundos')],'mercado':[('med5-5','Aztecas e incas'),('des-tenochtitlan','La ciudad en el lago')],'mayas':[('med1-12','Los mayas: Palenque y Pakal')],'espuma':[('mod1-5','Moctezuma, Cortés y Malintzin')],'mayores':[('des-te-opio','El viaje secreto del té')]},
5:{'monte':[('ant5-0','El Imperio romano')],'dia':[('ant5-9','Pompeya y Herculano')],'calle':[('des-pompeya','Pompeya, una ciudad detenida')],'detectives':[('des-akrotiri','Akrotiri, la Pompeya del Egeo')]},
6:{'viaje':[('med5-0','La peste negra')],'medicos':[('con2-10','Pasteur, Curie y Ramón y Cajal')],'yersin':[('con3-16','Einstein, la penicilina y la bomba')],'puerto':[('med4-9','La Corona de Aragón en el Mediterráneo')]},
7:{'mar':[('mesozoico-6','Los reptiles marinos')],'algodon':[('mod3-5','El comercio atlántico y la esclavitud'),('con1-15','La abolición de la esclavitud')],'sheyann':[('con4-14','Los derechos civiles en Estados Unidos')]},
8:{'roma':[('ant4-2','Roma: de la República al dominio del mundo')],'legionario':[('ant4-3','Hispania romana')],'secreto':[('ant4-14','Julio César')],'cleopatra':[('ant4-4','Alejandría y Cleopatra')],'calendario':[('des-estaciones','Las estaciones del año')]},
9:{'olimpia':[('des-olimpia','Olimpia, el santuario de los Juegos'),('ant3-16','Homero y los primeros Juegos')],'cinisca':[('ant4-0','La Grecia clásica')],'jesse':[('con3-2','Fascismo y nazismo')]},
10:{'globo':[('mod4-1','Los filósofos de la Ilustración')],'wright':[('con2-9','Electricidad, teléfono, cine y aviones')],'cierva':[('con3-9','Los años veinte')],'hoy':[('con5-0','La globalización')]},
12:{'dos':[('con1-4','Estados Unidos: expansión y guerra civil')],'lim':[('con2-11','Las grandes migraciones')],'maquina':[('mod4-11','Empieza la Revolución Industrial')],'bisontes':[('con2-16','Los pueblos indígenas frente a los nuevos Estados')],'clavo':[('des-barcelona-mataro','El tren Barcelona-Mataró')],'morse':[('con1-19','Fotografía, telégrafo y vapor')]}}
F11={'motor':[('mod4-11','Empieza la Revolución Industrial')],'frank':[('con3-5','La Segunda Guerra Mundial')]}
from mas import url
def parrafo(L):return 'Más en la app: '+' · '.join(f'<a href="{url(i)}">{t}</a>' for i,t in L)
def pon(C):
    f=dict(F.get(C['n'],{}));S=[]
    for id,col,ti,B,a in C['secciones']:
        if id in f and '#/' not in str(B):B=list(B)+[('p',parrafo(f[id]))]
        f.pop(id,None);S.append((id,col,ti,B,a))
    assert not f,('apartados sin encontrar',C['n'],f);C['secciones']=S
