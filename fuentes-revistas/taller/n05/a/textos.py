import sys;sys.path.insert(0,'/home/claude/rev/com');from deMD import art
S='/home/claude/histokhb/fuentes-revistas/almirante-05/';F='../../#/f/';I=' *Ilustración de la Bitácora.*'
fig=lambda n,c:f'[[fig {n}|{c}{I}|ancha]]'
T='''@@carta
En una panadería de Pompeya había ochenta y un panes en el horno. Siguen allí, negros, partidos en ocho trozos cada uno, esperando a que alguien los saque.

De Roma nos han llegado sobre todo los que mandaban. De Pompeya nos ha llegado el panadero, el que pintaba los carteles de las elecciones y el niño que dibujó unos gladiadores en la pared del patio. Eran unas diez mil personas con un día cualquiera por delante.

Este número cuenta cómo se les acabó el día, hora por hora, y cómo un ingeniero de Zaragoza volvió a encontrarlas diecisiete siglos después. Y cuenta también lo que sabemos ahora y no sabíamos hace diez años, que es bastante.

'''
T+=art(S+'01-erupcion.md','erupcion|a la una del mediodía|19 horas|Historia|El día que el monte despertó|Una lluvia de piedra que duró una noche y una mañana de fuego',
 lead='A la una del mediodía cayó la primera piedra. Era blanca, del tamaño de un garbanzo, y no pesaba nada. Quien la cogiera del suelo pudo aplastarla entre los dedos.\n\nEn la hora siguiente cayeron quince centímetros. En la otra, otros quince. A medianoche había más de un metro en la calle y los tejados empezaban a ceder.',
 titulos={'Una ciudad al pie de un monte dormido':'Una ciudad como tantas','Hacia la una del mediodía':'La nube con forma de pino'},
 tras={'Según Plinio, hacia la hora':fig('b5-erupcion','La nube, vista desde Miseno, al otro lado del golfo.'),'Al caer la tarde la pómez':'[[vivo horas|fija-horas|Arrastra la barra y vive el día hora a hora. A la derecha, la altura de las piedras en Pompeya junto a una persona. Las horas son las que proponen hoy los vulcanólogos; pueden bailar un poco.|Las ocho de la tarde del primer día: ya hay un metro de piedras en Pompeya. En la edición web se puede recorrer el día entero.]]','Los supervivientes no volvieron':'>> La ciudad estaba de obras cuando la enterraron.'})
T=T.replace(' La ciudad estaba de obras cuando la enterraron.','',1)
T+=f'\n[Pompeya, una ciudad detenida, en la app](../../#/d/des-pompeya)\n'
T+='\n'+art(S+'02-redescubrimiento.md','redescubrimiento|1738|un pozo|Historia|La ciudad que volvió a salir|Un rey que quería mármoles y un ingeniero aragonés que bajó con una antorcha',
 lead='En octubre de 1738 un militar de Zaragoza se ató una cuerda a la cintura y pidió que lo bajaran por un pozo. Iba a buscar mármol para el palacio de verano del rey de Nápoles.\n\nEl rey se llamaba Carlos y sería después Carlos III de España. El militar se llamaba Roque Joaquín de Alcubierre. Lo que había al fondo del pozo era un teatro.',
 titulos={'Un rey, un palacio y un ingeniero aragonés':'El rey, el palacio y el ingeniero','Buscar tesoros, no ciudades':'Buscar tesoros','Fiorelli: calles, números y huecos en la ceniza':'El hombre que numeró las puertas','El siglo XX: bombas, turistas y robos':'Bombas y turistas'},
 cambia=[('se acordaron de las estatuas','oyeron hablar de las estatuas')],
 tras={'El encargado de las obras':fig('b5-alcubierre','Alcubierre, en las galerías de Herculano, a la luz de las antorchas.')})
T+='\n'+art(S+'03-volcan.md','volcan|a 10 kilómetros de profundidad|30 km|Ciencia|Cómo se despierta un volcán|Por qué unos volcanes se derraman y otros revientan',
 lead='Agite una botella de gaseosa cerrada. No pasa nada. El gas está ahí, pero no se ve, porque la presión lo tiene disuelto en el líquido. Ahora ábrala.\n\nEl Vesubio es esa botella, con el tapón a mil metros de altura y el líquido a mil grados.',
 titulos={'La botella de gaseosa':'Abrir la botella','Una columna de treinta kilómetros':'Treinta kilómetros hacia arriba','Un volcán con el despertador puesto':'El despertador sigue puesto'},
 tras={'Cada uno de esos fragmentos':'[[vivo volcan|fija-volcan|Decide cuánto gas lleva la roca fundida y lo espesa que es. Luego abre la botella. Es un modelo sencillo: en un volcán de verdad cuentan más cosas.|Magma espeso y con mucho gas: una erupción pliniana, como la del año 79. En la edición web se pueden cambiar los dos mandos.]]'})
T+=f'\n[Akrotiri, la Pompeya del Egeo, en la app](../../#/d/des-akrotiri) y [el Tambora y el año sin verano](../../#/d/des-tambora)\n' if 1 else ''
T+='\n'+art(S+'04-ceniza.md','ceniza|1863 y 2024|104 moldes|Ciencia|Lo que la ceniza guarda|Pan de hace dos mil años, huecos con forma de persona y un ADN que desmiente leyendas',
 lead='Durante más de cien años los guías de Pompeya enseñaron la misma escena. Una madre con un brazalete de oro sostiene en brazos a su hijo pequeño. Morían juntos. Los visitantes callaban un momento antes de seguir.\n\nEn noviembre de 2024 se publicó el ADN. La madre era un hombre. El niño no era nada suyo.',
 titulos={'Dos ciudades, dos maneras de conservar':'Dos maneras de guardar','El ADN y las historias que no eran':'Las historias que no eran'},
 tras={'El método de Giuseppe Fiorelli':'[[vivo molde|fija-molde|Así se saca un molde. Arrastra la barra: el hueco, el yeso, la espera y la figura.|El hueco que dejó un cuerpo en la ceniza, con los huesos en el fondo, mientras se llena de yeso. En la edición web se ve el proceso completo.]]','La lección no es solo':'>> La ciencia no siempre cuenta historias más bonitas. Las cuenta más verdaderas.'})
T=T.replace(' La ciencia no cuenta historias más bonitas, pero sí más verdaderas.','')
T+='\n'+art(S+'05-sociedad.md','sociedad|calle de la Abundancia|80 bares|Sociedad|La vida en la calle|Comida para llevar, carteles electorales y una pared que ya no podía con tantas tonterías',
 lead='«Los ladronzuelos piden que votéis a Vatia para edil.» El cartel está pintado en rojo, con buena letra, en una calle principal de Pompeya. Un poco más allá hay otro: lo apoyan también los que beben hasta tarde. Y otro más, firmado por los dormilones.\n\nEs muy probable que a Marco Cerrinio Vatia los carteles se los pagara un rival con sentido del humor.',
 titulos={'Una ciudad que comía en la calle':'Comer fuera','Vótame, que es buen chico':'«Es un buen chico»','Una ciudad que escribía en las paredes':'Todo el mundo escribía'},
 tras={'El termopolio más completo':fig('b5-calle','Una calle de Pompeya, con el bar a la izquierda y la panadería a la derecha.')})
T+='\n'+art(S+'06-plinio.md','plinio|tarde del primer día|20.000 datos|Biografía|El sabio que navegó hacia el volcán|Plinio el Viejo, 23 o 24-79. Quería verlo de cerca',
 lead='Plinio el Viejo leía mientras comía, mientras se bañaba y mientras lo llevaban en litera. A un amigo que hizo repetir una palabra mal leída lo riñó: «Hemos perdido diez líneas».\n\nEl día en que apareció una nube rara sobre el Vesubio estaba, naturalmente, leyendo. Pidió las sandalias.',
 titulos={'El hombre que no perdía un minuto':'Ni un minuto','Un caballero del norte':'Un caballero de Como'},
 tras={'Los barcos se acercaron':fig('b5-plinio','Plinio el Viejo, rumbo a la costa del Vesubio.')})
T+='''
@@art documento|documento|Miseno, año 79; escrito hacia el 106|El documento|«Como la de una habitación cerrada con la lámpara apagada»|Plinio el Joven, dos cartas a Tácito (*Cartas*, VI, 16 y 20). Traducción de la Bitácora
Tenía diecisiete años y aquella tarde prefirió quedarse estudiando. Su tío murió. Un cuarto de siglo después, el historiador Tácito le pidió que se lo contara.

:: Su forma no la podría expresar mejor ningún otro árbol que un pino. Alzada como sobre un tronco altísimo, se abría en una especie de ramas; unas veces blanca, otras sucia y manchada, según hubiera arrastrado tierra o ceniza.
:: Se ataron almohadas a la cabeza con lienzos: esa fue su protección contra lo que caía.
:: Su aspecto era más de quien duerme que de quien ha muerto.

En la segunda carta cuenta su propia huida, con su madre, a la mañana siguiente. La oscuridad no era la de una noche sin luna, dice, sino la de una habitación cerrada con la lámpara apagada. La gente llamaba a gritos a sus padres, a sus hijos, a su pareja, y solo se reconocían por la voz.

**Lo que dice y lo que calla.** Describió la nube tan bien que los vulcanólogos llaman *plinianas* a las erupciones de ese tipo. De Pompeya, en cambio, no dice ni una palabra. Nunca la nombra.

**Cómo leerlo.** Son dos cartas cortas, con varias traducciones al español. Se leen en un cuarto de hora.

@@mitos
Seis cosas que se dicen de Pompeya
Quedó sepultada bajo la lava|Falso|No le llegó ni una gota. La taparon la piedra pómez y la ceniza.
Fue el 24 de agosto|Se discute|Lo dicen las copias medievales de Plinio. Pero hay granadas, braseros y vino nuevo, que son de otoño. Muchos expertos proponen el 24 de octubre.
Los moldes son cuerpos petrificados|Falso|Son de yeso, con los huesos dentro.
Los romanos sabían que era un volcán|Casi nadie|El geógrafo Estrabón vio piedras quemadas en la cumbre y lo sospechó. No había ni palabra para decirlo.
Murieron todos|Falso|La mayoría pudo escapar en las primeras horas. Se han encontrado los restos de unas 1.300 personas.
Ya está excavada entera|Falso|Queda bajo tierra casi un tercio, y se deja así a propósito para los arqueólogos que vengan.

@@curios
Pompeya, en pequeño
81|Panes en el horno|Redondos y marcados en ocho porciones. El panadero no llegó a sacarlos.
1.º|Cuidado con el perro|El mosaico de *Cave canem* es uno de los avisos de perro más antiguos que se conocen.
80|Bombarderos perdidos|Los destrozó el Vesubio en marzo de 1944, aparcados en un aeródromo estadounidense.
5-7|Años tenía el artista|El niño que dibujó a carbón gladiadores y un jabalí en un patio. Aparecieron en 2024.
700.000|Vecinos en la zona roja|Los que habría que sacar hoy en setenta y dos horas si el volcán avisara.
La Civita|La ciudad sin nombre|Así llamaban los campesinos a la colina. Nadie sabía cuál.

@@efem
Estos quince días en la historia|Del 1 al 14 de febrero
2 feb|1709|Rescatan a Robinson|Alexander Selkirk llevaba cuatro años solo en una isla frente a Chile. Defoe tomó nota.
5 feb|62|Tiembla Pompeya|Casas y templos caídos. Era el volcán, y nadie lo entendió.
5 feb|1863|El primer molde|Fiorelli manda echar yeso en un hueco de la ceniza.
7 feb|1497|La hoguera de las vanidades|Florencia quema espejos, naipes y cuadros. Un año después arde el fraile que lo mandó.
8 feb|1587|Ejecutan a María Estuardo|Por orden de su prima, Isabel I de Inglaterra.
11 feb|1990|Mandela sale libre|Tras veintisiete años de cárcel. Cuatro después era presidente.
12 feb|1809|Nacen Darwin y Lincoln|El mismo día, con un océano por medio.
13 feb|1633|Galileo llega a Roma|A sus casi setenta años, para que lo juzgue la Inquisición.

@@saber
Para seguir excavando
*Pompeya. Historia y leyenda de una ciudad romana*|Mary Beard. La mejor puerta de entrada, con humor y sin mitos.
*Cartas*|Plinio el Joven. Las 16 y 20 del libro VI.
*Historia natural*|Plinio el Viejo. El libro XXXIII cuenta las minas de oro de Hispania.
*Pompeya*|Robert Harris. Novela. Un ingeniero de acueductos nota que falta agua, dos días antes.
'''
if __name__=='__main__':open('textos.md','w').write(T);print(len(T.split()))
