import sys;sys.path.insert(0,'/home/claude/rev/com');from deMD import art
S='/home/claude/histokhb/fuentes-revistas/almirante-02/';F='../../#/f/';I=' *Ilustración de la Bitácora.*'
fig=lambda n,c:f'[[fig {n}|{c}{I}|ancha]]'
T='''@@carta
Los dos polos se parecen en una foto y en casi nada más. El del norte es un mar helado rodeado de tierras. El del sur, una tierra helada rodeada de mar. En uno hay osos y gente desde hace miles de años. En el otro no había nadie, y por eso se llegó tan tarde.

En este número salen de viaje tres hombres muy distintos. Uno lo calculó todo y volvió como quien vuelve de esquiar. Otro llegó tarde y murió a dieciocho kilómetros de la comida. El tercero no consiguió nada de lo que quería y se trajo vivos a sus veintiocho.

Debajo de sus huellas hay tres kilómetros de hielo con aire de hace ochocientos mil años. Y encima, desde 1988, una base española que empezó siendo una tienda de campaña plantada por una bióloga de Barcelona.

'''
T+=art(S+'01-polo-sur.md','carrera|90° sur|34 días|Reportaje|La carrera al Polo Sur|Un noruego que había aprendido de los inuit y un inglés que se fio de los motores',
 quita=['A principios del siglo XX quedaban','El Polo Norte parecía'],
 lead='A las tres de la tarde del 14 de diciembre de 1911, cinco hombres clavaron juntos el mismo palo en la nieve. No había nada alrededor. Ni una roca, ni una sombra, ni un punto más alto que otro. Estaban en el lugar que llevaban dos meses buscando.\n\nTreinta y cuatro días después, otros cinco hombres vieron a lo lejos una mancha negra. Era una bandera noruega.',
 cambia=[('Los británicos lo consideraban casi suyo.','Llegar al polo no servía para nada. No había oro, ni especias, ni tierra que cultivar. Daba gloria, que en aquella época de imperios valía más.\n\nEn 1909 dos estadounidenses, Frederick Cook y Robert Peary, dijeron haber llegado al Polo Norte, cada uno por su lado y llamando mentiroso al otro. Hoy casi nadie cree a ninguno, pero la noticia dejó al norte sin interés. Quedaba el sur, un continente mayor que Europa bajo dos kilómetros de hielo.\n\nLos británicos lo consideraban casi suyo.')],
 titulos={'El último rincón del mapa':'Un sitio sin nada','14 de diciembre de 1911':'Polheim','«Dios mío, este es un lugar horrible»':'«Un lugar horrible»','Gloria y culpa':'Método y mala suerte'},
 tras={'Volvieron sin contratiempos':fig('b2-amundsen','Amundsen y sus compañeros en el Polo Sur, el 14 de diciembre de 1911.')+'\n\n[[vivo carrera|fija-carrera|Las dos marchas a la vez, día a día. Arrastra la barra y mira dónde está cada uno. Las rutas son aproximadas.|El 14 de diciembre de 1911 Amundsen llega al polo. Scott todavía está subiendo el glaciar. En la edición web se puede mover la fecha.]]','El 16 de enero, a pocos':fig('b2-scott','Los hombres de Scott tiran ellos mismos del trineo en la meseta polar.'),'Con el tiempo, los historiadores':'>> Amundsen no tuvo suerte. Tuvo método.'})
T=T.replace('de otra manera. Amundsen no tuvo suerte: tuvo método. Escogió','de otra manera. Amundsen escogió')
T+='\n'+art(S+'02-endurance.md','endurance|69° sur|28 hombres|Historia|Todos vivos|Shackleton quería cruzar la Antártida. No llegó a pisarla, y por eso se le recuerda',
 quita=['Con el Polo Sur conquistado','La expedición fracasó'],
 lead='El 30 de agosto de 1916, desde una playa de piedras del fin del mundo, veintidós hombres vieron acercarse un barco pequeño. En el bote que venía hacia ellos iba de pie un hombre que gritaba una pregunta. Quería saber si estaban todos bien.\n\nLlevaban cuatro meses y medio comiendo pingüinos debajo de dos barcas puestas del revés.',
 cambia=[('El plan exigía dos barcos.','Con el polo ya conquistado, a Ernest Shackleton le quedaba una sola aventura a su medida: atravesar la Antártida a pie de mar a mar, unos 2.900 kilómetros.\n\nEl plan exigía dos barcos.'),('El *Endurance* permaneció casi un siglo','Shackleton murió de un ataque al corazón el 5 de enero de 1922, a los 47 años, en su barco, cuando empezaba otra expedición. Está enterrado en Georgia del Sur, entre balleneros.\n\nEl *Endurance* permaneció más de un siglo'),(' (lo contamos en «Mito o realidad»)','')],
 titulos={'El último gran viaje':'La última aventura','Todos vivos':'A la cuarta'},
 tras={'Con la primavera, la presión':fig('b2-endurance','El *Endurance*, atrapado por el hielo del mar de Weddell en 1915.'),'El viaje del *James Caird*':fig('b2-caird','El *James Caird*, un bote de siete metros en el océano Austral.'),'Desde la playa':'>> «Todos a salvo. Todos bien.»'})
T+='\n'+art(S+'03-hielo-que-recuerda.md','hielo|3.270 metros|800.000 años|Ciencia|El hielo que recuerda|Un cilindro de nieve vieja guarda el aire que respiraban los mamuts',
 lead='En un congelador de Europa hay un trozo de hielo que, si se echa en un vaso de agua, chisporrotea. Son burbujas que se abren. El aire que sale de ellas lleva encerrado cientos de miles de años.\n\nEse hielo viene del centro de la Antártida, y ha contado casi todo lo que sabemos del clima antiguo.',
 titulos={'Un termómetro en el agua':'Un termómetro dentro del agua'},
 tras={'Para leer el archivo':fig('b2-testigo','Científicos con un testigo de hielo en la meseta antártica.'),'En el laboratorio, los científicos':fig('b2-burbujas','Una lámina de hielo antiguo, con sus burbujas, vista a contraluz.')+'\n\n[[vivo hielo|fija-hielo|Baja por el hielo con la barra. Abajo, el dióxido de carbono de cada época; en rojo, el de hoy. La curva y las profundidades están simplificadas a partir de la perforación de EPICA.|A 1.900 metros, el hielo tiene unos 179.000 años. En la edición web se puede bajar hasta el fondo.]]'})
T+=f'\n[Las glaciaciones, en su ficha]({F}paleolitico-16) y [el cambio climático, en la suya]({F}con5-14)\n'
T+='\n'+art(S+'04-por-que-hielo.md','porque|0° y 90°|22° de sol|Ciencia|¿Por qué hay hielo en los polos?|El sol de lado, un espejo blanco y un continente que se quedó solo',
 lead='La respuesta corta la sabe cualquier niño: hace frío porque da poco el sol. Es verdad, y no basta. No explica por qué el Polo Sur es treinta grados más frío que el Polo Norte, ni por qué los exploradores de Scott encontraron hojas de árbol fósiles en las rocas.',
 titulos={'Cuando el Polo Sur tenía bosques':'Bosques en el Polo Sur','El hombre que movió los continentes':'El meteorólogo que movió los continentes'},
 tras={'A eso se suma el eje':'[[vivo luz|fija-luz|Elige un lugar y un mes. A la izquierda, cómo le da el sol a la Tierra; a la derecha, cuánto suelo tiene que calentar el mismo rayo.|En el Polo Sur, en diciembre, hay sol las veinticuatro horas, pero cada rayo se reparte en casi el triple de suelo. En la edición web se puede elegir el lugar y el mes.]]','El Ártico es lo contrario':fig('b2-mapa','El Ártico, un océano rodeado de tierras, y la Antártida, un continente rodeado de mar.'),'Casi nadie le creyó':fig('des-tectonica','Wegener y sus mapas; a la derecha, el fondo del océano que acabó por darle la razón.')})
T+=f'\n[El planeta se enfría]({F}cenozoico-5) y [Pangea se fragmenta]({F}mesozoico-1), en sus fichas\n'
T+='\n'+art(S+'05-inuit.md','inuit|68° norte|−40 grados|Sociedad|Los que viven en el hielo|Mientras los exploradores morían de frío, había un pueblo que criaba allí a sus hijos',
 lead='En 1854 un médico escocés, John Rae, volvió del Ártico con una noticia. Los 129 hombres de la expedición de Franklin, que toda Inglaterra buscaba desde hacía años, habían muerto de hambre caminando hacia el sur. Se lo habían contado los inuit.\n\nEn Londres no lo creyeron. Costó ciento sesenta años darles la razón.',
 cambia=[('En 1854, el explorador escocés John Rae recogió esos testimonios, pero en Londres no le creyeron, sobre todo porque contaban','A Rae no le creyeron, sobre todo, porque los testigos contaban')],
 titulos={'Las personas':'«Las personas»','Hoy':'El derecho al frío'},
 tras={'Funciona por varias razones':fig('b2-iglu','Una familia termina un iglú antes de que se ponga el sol.'),'La qulliq lo hacía':fig('b2-qulliq','La *qulliq*, la lámpara de grasa que daba luz, calor y agua.'),'No llegaron a una tierra':f'[Los vikingos en América, en su ficha]({F}med2-13)'})
T+='\n'+art(S+'06-castellvi.md','castellvi|62° sur|1988|Biografía|La mujer que plantó la tienda|Josefina Castellví, Barcelona, 1935-2026. Llevó a España a la Antártida',
 quita=['Murió en Barcelona el 2'],
 lead='A finales de 1984, una bióloga de Barcelona de cuarenta y nueve años desembarcó en la Antártida. España no tenía allí ni una caseta. Tampoco tenía voto cuando los países se sentaban a decidir qué hacer con el continente.\n\nCuatro años después tenía las dos cosas. La base empezó siendo unas tiendas de campaña.',
 titulos={'Una de dos':'Dos en toda la promoción'},
 tras={'La base solo se abría':fig('b2-castellvi','Josefina Castellví ante la base Juan Carlos I, en la isla Livingston.'),'A principios de 2013':'Murió en Barcelona el 2 de febrero de 2026, a los noventa años. España mantiene hoy dos bases antárticas, la Juan Carlos I y la Gabriel de Castilla, y un buque oceanográfico, el *Hespérides*. Cada verano austral van a ellas decenas de científicos.'})
T+='''
@@art documento|documento|Barrera de Ross, 29 de marzo de 1912|El documento|«Por el amor de Dios, cuidad de nuestra gente»|Última página del diario de Robert F. Scott. British Library, Londres. Traducción de la Bitácora
La tienda apareció el 12 de noviembre de 1912, medio tapada por la nieve. Dentro estaban Scott, Wilson y Bowers en sus sacos de dormir. Bajo el hombro de Scott había una cartera con sus cuadernos. Las últimas páginas están escritas a lápiz, con los dedos congelados.

:: Jueves 29 de marzo. Desde el día 21 hemos tenido un temporal continuo. El día 20 teníamos combustible para hacer dos tazas de té cada uno y comida apenas para dos días. Cada día hemos estado listos para salir hacia nuestro depósito, a 11 millas, pero fuera de la tienda la ventisca no cesa.
:: Aguantaremos hasta el final, pero estamos cada vez más débiles, claro, y el final no puede estar lejos. Es una lástima, pero no creo que pueda escribir más. R. Scott.
:: Por el amor de Dios, cuidad de nuestra gente.

**Lo que dice y lo que calla.** Scott sabía que lo leerían. En su «Mensaje al público» culpa al mal tiempo y a la mala suerte. Los historiadores han añadido los ponis, los motores y el quinto hombre, con la comida calculada para cuatro. Las dos cosas pueden ser ciertas: aquel marzo fue de verdad mucho más frío de lo normal.

**Cómo leerlo.** El diario completo es de dominio público y está en inglés en el Proyecto Gutenberg.

@@mitos
Seis cosas que se dicen de los polos
Los osos polares cazan pingüinos|Falso|Viven cada uno en una punta del mundo. No se han visto nunca.
Bajo el Polo Norte hay un continente|Falso|Hay un océano de más de cuatro kilómetros. En 1958 el submarino *Nautilus* pasó por debajo.
Peary llegó el primero al Polo Norte, en 1909|Muy dudoso|Sus cuentas no cuadran. El primer viaje que nadie discute es el del dirigible *Norge*, en 1926, con Amundsen a bordo.
Los inuit vivían en iglús|A medias|El de nieve era sobre todo para el invierno y los viajes de caza, y en el centro del Ártico canadiense. En otras partes las casas eran de piedra y turba.
Shackleton puso un anuncio: «Se buscan hombres para viaje peligroso»|Probablemente falso|Nadie ha encontrado ese anuncio en ningún periódico. Lo que sí recibió fueron miles de cartas de voluntarios.
En la Antártida nieva muchísimo|Falso|En el interior cae menos agua que en el Sáhara. Lo que pasa es que no se derrite.

@@curios
Los polos en cifras
−89,2|Grados|El récord de frío en un termómetro. Se midió en la base rusa de Vostok el 21 de julio de 1983.
4.700|Metros de hielo|En los sitios más gruesos. Pesa tanto que ha hundido la roca del continente.
1|Amanecer al año|En el Polo Sur el sol sale a finales de septiembre y se pone a finales de marzo.
40|Personas en invierno|Las que se quedan en la base del Polo Sur durante ocho meses, sin aviones que puedan entrar ni salir.
1603|¿Un español el primero?|Gabriel de Castilla, arrastrado por un temporal, pudo ver las Shetland del Sur. No hay prueba, pero una base lleva su nombre.
0|Dueños|Desde 1959 un tratado reserva la Antártida para la paz y la ciencia. Hoy lo firman más de cincuenta países.

[[x]]
@@efem
Estos quince días en la historia|Del 21 de diciembre al 3 de enero
23 dic|1947|Nace el transistor|En los laboratorios Bell. Hoy un teléfono lleva miles de millones, cada uno más pequeño que un virus.
24 dic|1968|La Tierra desde la Luna|William Anders, del *Apolo 8*, la fotografía asomando por el horizonte lunar. [Ficha](../../#/f/con4-15)
25 dic|800|Carlomagno, emperador|El papa León III lo corona en Roma. Hacía más de tres siglos que no había emperador en Occidente. [Ficha](../../#/f/med2-4)
25 dic|1991|Adiós a la Unión Soviética|Gorbachov dimite por televisión y en el Kremlin se arría la bandera roja. [Ficha](../../#/f/con4-8)
28 dic|1895|Primera sesión de cine|Los Lumière proyectan en París diez películas de menos de un minuto. Pagaron entrada 33 personas. [Ficha](../../#/f/con2-9)
1 ene|1959|Triunfa la revolución cubana|Batista huye de madrugada y los guerrilleros de Fidel Castro toman el poder. [Ficha](../../#/f/con4-12)
1 ene|2002|El euro llega al bolsillo|Un euro, 166,386 pesetas. Muchos tardaron años en olvidar la cifra. [Ficha](../../#/f/con5-9)
2 ene|1492|Cae Granada|Boabdil entrega las llaves a los Reyes Católicos. [Ficha](../../#/f/med5-3)

@@saber
Para seguir al sur
*El Polo Sur*|Roald Amundsen, 1912. El relato del ganador, preciso y sin dramatismo.
*El peor viaje del mundo*|Apsley Cherry-Garrard, 1922. Lo escribió uno de los hombres de Scott. Para muchos es el mejor libro de viajes que existe.
*Endurance*|Alfred Lansing, 1959. La odisea de Shackleton, a partir de los diarios y de los supervivientes.
*Amundsen-Scott. Duelo en la Antártida*|Javier Cacho, 2011. Lo cuenta un científico español que ha trabajado allí.
*Yo he vivido en la Antártida*|Josefina Castellví, 1996. Sus memorias.
Museo del Fram, Oslo|Se sube a bordo del barco que llevó a Amundsen.
'''
T=T.replace('[[x]]\n','')
if __name__=='__main__':open('textos.md','w').write(T);print(len(T.split()))
