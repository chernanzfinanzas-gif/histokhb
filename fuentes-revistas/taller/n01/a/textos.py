import sys;sys.path.insert(0,'/home/claude/rev/com');from deMD import art
S='/home/claude/histokhb/fuentes-revistas/almirante-01/';F='../../#/f/'
al=lambda n,c:f'[[fig {n}|{c} *Ilustración de la Bitácora.*|alto]]'
T='''@@carta
Cuando un marino del siglo XVI hablaba de cruzar el Pacífico, hablaba en realidad de dos problemas. El primero era llegar. El segundo, volver.

Resolver el primero costó más de doscientas vidas. El segundo resistió cuarenta y tres años, hasta que un fraile guipuzcoano hizo lo que parecía absurdo y, para ir al este, puso rumbo al norte. Y aún quedaba un tercero, saber dónde estaba uno, que arregló un carpintero con un reloj.

Este primer número sigue a los que cruzaron ese océano. Al final viaja una mujer de Ordes con veintiséis niños que no llevaban oro ni seda. Llevaban la vacuna.

'''
T+=art(S+'01-magallanes.md','vuelta|1519-1522|98 días|Reportaje|El océano que casi los mata de hambre|Salieron doscientos cuarenta hombres en cinco barcos. Volvieron dieciocho en uno',
 quita=['A principios del siglo XVI, un saco','También iba como maestre','Lo que siguió fue un desastre','La cuestión de las Molucas'],
 lead='El 28 de noviembre de 1520 tres barcos salieron de un laberinto de canales helados a un mar inmenso y tranquilo. Su capitán, un portugués al servicio del rey de España, lloró de alegría. Calculaba que Asia estaba a unos días.\n\nTardaron noventa y ocho en volver a pisar una isla habitada.',
 titulos={'Un portugués al servicio del rey de España':'Un portugués para el rey de España','Cinco naos y doscientos cuarenta hombres':'Cinco naos viejas','Una carrera por las especias':'Un saco de clavo','Lo que trajeron':'Quinientos quintales'},
 cambia=[('Portugal llevaba ventaja.','El clavo valía en Sevilla una fortuna, porque llegaba desde el otro lado del mundo pasando por las manos de mercaderes malayos, indios, árabes y venecianos, y todos cobraban. Quien fuese a buscarlo sin intermediarios se haría rico.\n\nPortugal llevaba ventaja.'),
  ('Gracias a él sabemos casi todo lo que pasó.','Gracias a él sabemos casi todo lo que pasó.\n\nComo maestre de la *Concepción* iba un marino de Getaria de unos treinta años, con cuentas pendientes con la justicia por vender un barco a unos extranjeros. Se llamaba Juan Sebastián Elcano.'),
  ('Quemaron la *Concepción* y siguieron','Quemaron la *Concepción* y siguieron') if False else ('Durante meses vagaron','El rajá Humabon, que ya no veía tan fuertes a sus aliados, invitó a los oficiales a un banquete y los mandó matar. Quedaban unos ciento quince hombres, pocos para tres barcos. Quemaron la *Concepción*.\n\nDurante meses vagaron'),
  ('Elcano no se hizo rico.','España y Portugal discutieron durante años de quién eran las Molucas, porque nadie sabía medir dónde caía la raya de Tordesillas al otro lado del mundo. En 1529 Carlos I vendió sus derechos por 350.000 ducados.\n\nElcano no se hizo rico.')],
 tras={'### El laberinto':al('bit1-estrecho','Las hogueras de la orilla sur, que dieron nombre a la Tierra del Fuego.'),'Peor que el hambre':al('bit2-hambre','Noventa y ocho días sin tierra: bizcocho podrido, cuero y ratas.')+'\n\n[[vivo ruta|fija-ruta|Arrastra la barra y sigue el viaje día a día, de Sanlúcar a Sanlúcar. Las fechas principales son las de Pigafetta; entre ellas, el trazado es aproximado.|La flota en marzo de 1521, a punto de encontrar Guam. En la edición web se puede seguir el viaje día a día.]]','### Las islas de los Ladrones':al('bit3-marianas','Las canoas chamorras rodean los barcos en Guam, en marzo de 1521.'),'Doblaron el cabo de Buena Esperanza':'>> En el barco era miércoles. En tierra, jueves.','Elcano no se hizo rico':f'[La primera vuelta al mundo, en su ficha]({F}mod1-1)'})
T=T.replace('Fue una hazaña, y también una de las travesías más mortíferas de la historia.','')
T+='\n'+art(S+'02-tornaviaje.md','tornaviaje|1565|130 días|Historia|La ruta de vuelta|Para volver al este había que subir al norte. Lo entendió un fraile que había sido paje de Elcano',
 quita=['Manila, fundada por Legazpi','España podía llegar a Asia','No fue el único'],
 lead='Durante cuarenta años el Pacífico fue un océano de ida. Los barcos salían de México, el viento los empujaba y en dos o tres meses estaban en Asia. Allí se quedaban.',
 cambia=[('No fue el único fracaso. En 1527','En 1527')] if False else [('### ','')] if False else [],
 titulos={'Un mar con una sola dirección':'Un muro de viento','Ir para volver':'Cuatro barcos desde México'},
 tras={'Cuando la *Trinidad*':'Lo intentaron después Álvaro de Saavedra, en 1528 y en 1529, que murió en el segundo viaje, y la expedición de Ruy López de Villalobos, la que puso nombre a las Filipinas, en 1543 y 1545. Los alisios los devolvieron a todos. Una ruta por la que no se vuelve no sirve para comerciar, ni para mandar noticias, ni para pedir ayuda.','Las instrucciones del rey':'[[vivo vientos|fija-vientos|Elige hasta qué latitud subes y zarpa de Cebú. Las rayas doradas son vientos hacia Asia; las azules, hacia América. Es un modelo sencillo de los vientos medios.|Subiendo a 38 grados norte, el viento empuja hacia América. En la edición web se puede elegir la latitud y zarpar.]]','Empujados por viento':'[[fig des-tornaviaje|La *San Pedro* sube hacia Japón en busca del viento de vuelta. *Ilustración de la Bitácora.*|ancha]]','La ruta de Urdaneta cambió':f'[Manila y el Galeón, en su ficha]({F}mod2-14)'})
T+='\n'+art(S+'03-longitud.md','longitud|1761|5 segundos|Ciencia|Perdidos en el mar|Los reyes ofrecieron fortunas y los sabios miraron al cielo. La respuesta la tenía un carpintero',
 quita=['Para saber dónde está un barco','El problema era tan grave'],
 lead='El 22 de octubre de 1707, con niebla y mal tiempo, una flota británica volvía a casa. Sus pilotos creían navegar por mar abierto, al oeste de Bretaña. En pocas horas cuatro barcos de guerra se deshicieron contra las rocas de las Sorlingas, en la punta de Cornualles. Murieron más de mil cuatrocientos hombres.\n\nNo se habían equivocado de rumbo. Se habían equivocado de sitio.',
 cambia=[('La latitud se conocía bien','La latitud, lo lejos que se está del ecuador, se conocía bien'),('La longitud era otra cosa.','La longitud, lo avanzado hacia el este o hacia el oeste, era otra cosa.'),
  ('El 22 de octubre de 1707, una flota británica que volvía del Mediterráneo navegaba hacia Inglaterra con niebla y mal tiempo. Sus pilotos creían estar al oeste de la península de Bretaña, a salvo en mar abierto. En realidad estaban mucho más al norte y al este, junto a las islas Sorlingas, en la punta de Cornualles. En pocas horas, cuatro barcos de guerra se estrellaron contra las rocas. Murieron más de mil cuatrocientos marineros, entre ellos el almirante Cloudesley Shovell.\n\nLa tragedia conmocionó al país, que vivía del mar. En 1714','Felipe III había ofrecido en 1598 una renta de 6.000 ducados a quien lo resolviera. Galileo propuso usar los eclipses de las lunas de Júpiter como un reloj que se ve igual desde cualquier parte. En tierra firme servía. En la cubierta de un barco no había quien apuntase el telescopio.\n\nEl naufragio de 1707 removió Londres. En 1714')],
 titulos={'Dos coordenadas, un solo problema':'La mitad fácil','La noche de las Sorlingas':'Una fortuna de premio','Dos caminos':'Mirar la Luna'},
 tras={'La latitud se conocía':al('bit4-piloto','Un piloto mide la altura del sol para saber su latitud.'),'Calcular la hora local':'[[vivo longitud|fija-longitud|Mueve el barco hacia el oeste y mira los dos relojes. Después haz que el del puerto se equivoque.|Cuando en el barco es mediodía y el reloj del puerto marca las cuatro, el barco está 60 grados al oeste. En la edición web se puede mover el barco y estropear el reloj.]]','Dedicó el resto':al('bit5-cronometro','Un cronómetro marino, colgado de aros para que no se incline con el barco.'),'La prueba definitiva':f'[Cook y el Pacífico, en su ficha]({F}mod4-9)'})
T+='\n'+art(S+'04-galeon.md','galeon|1565-1815|6 meses|Sociedad|Seis meses en un galeón|Seda, porcelana, chinches y agua de lluvia: la vida a bordo de la nao de China',
 quita=['En la práctica, el límite','Cuando el último galeón','No todos llegaban'],
 lead='Cada verano, durante doscientos cincuenta años, salía de Manila un barco enorme cargado hasta los topes de seda y porcelana. Si todo iba bien llegaba a Acapulco por Navidad. Nadie pisaba tierra entre medias.\n\nUn viajero italiano que lo probó por curiosidad en 1697, Giovanni Francesco Gemelli Careri, escribió que era el viaje más largo y más terrible del mundo.',
 cambia=[('Un viajero italiano, Giovanni Francesco Gemelli Careri, que hizo la travesía en 1697 por pura curiosidad, dejó escrito que aquel era el viaje más largo y más terrible del mundo. Describió','Gemelli Careri describió'),('Otros cayeron en manos enemigas. Para','En dos siglos y medio se perdieron decenas de galeones, casi siempre por tifones o por ir demasiado cargados, porque el límite de la Corona se burlaba siempre y se apilaban fardos hasta entre los cañones. Para')],
 titulos={'Un espacio que valía oro':'Comprar un hueco en la bodega','Barcos de madera filipina':'Madera filipina','Vivir en un fardo':'Dormir encima de un fardo'},
 tras={'### Madera filipina':'','El negocio era sencillo':al('bit6-galeon','Un galeón por dentro: bodega, cañones, hamacas y el camarote del capitán.'),'La comida se embarcaba':al('bit7-fogon','La comida del día en el fogón de cubierta.'),'Por el galeón llegaron':'>> Por el galeón llegaron a México el mango y la seda. A China, el maíz y el chile.'} if False else {'El negocio era sencillo':al('bit6-galeon','Un galeón por dentro: bodega, cañones, hamacas y el camarote del capitán.'),'La comida se embarcaba':al('bit7-fogon','La comida del día en el fogón de cubierta.')})
T+='\n'+art(S+'05-zendal.md','zendal|1803-1806|22 niños|Biografía|La rectora|Isabel Zendal cruzó dos océanos cuidando a los niños que llevaban la vacuna en el brazo',
 quita=['A finales del siglo XVIII','Es todo lo que nos dejó','El descubrimiento se extendió'],
 lead='De Isabel Zendal no se conserva ningún retrato ni ninguna carta. Sabemos que era de Ordes, cerca de A Coruña, que crio sola a su hijo Benito y que en 1803 dirigía la casa donde se recogía a los niños abandonados de la ciudad.\n\nSabemos también que un médico le propuso dar media vuelta al mundo, y que aceptó.',
 cambia=[('En 1796, un médico rural','La viruela mataba cada año a cientos de miles de personas solo en Europa, y a los que dejaba vivos les marcaba la cara o los cegaba. En América había arrasado pueblos enteros.\n\nEn 1796, un médico rural'),('Había nacido la vacuna, una palabra que viene precisamente de *vaca*.','Había nacido la vacuna, que se llama así por la vaca. Tenía un defecto: el líquido perdía su efecto en pocos días, y un barco tardaba más de un mes en llegar a América.'),
  ('nació hacia 1771 en el municipio de Ordes, cerca de A Coruña, en una familia campesina pobre. Fue madre soltera, algo que en su tiempo se pagaba caro, y trabajó','nació en 1773 en una familia campesina pobre. Su madre murió de viruela cuando ella tenía trece años. Fue madre soltera, algo que en su tiempo se pagaba caro, y trabajó'),
  ('En las últimas décadas se la ha reivindicado en España como una de las primeras enfermeras de una misión sanitaria internacional.','La Organización Mundial de la Salud la recuerda como la primera enfermera de una misión sanitaria internacional.') if False else ('Dos siglos después, aquella mujer de Ordes que cuidó a veintidós niños huérfanos en medio del océano volvía a ser noticia por lo mismo: por cuidar.',''),(' Aquel viaje con niños como frascos vivos fue uno de los primeros pasos de esa historia.','')],
 titulos={'La enfermedad más temida':'La mano de una lechera','«La más sensible madre»':'Las palabras de Balmis','Recordada dos siglos después':'Un nombre que volvió'},
 tras={'Balmis la eligió':al('bit8-zendal','Isabel Zendal y los niños de la Casa de Expósitos en el puerto de A Coruña, en 1803.'),'Los cuidados de Isabel':'[[fig des-balmis|A bordo, los niños llevaban la vacuna en el brazo y se la pasaban de dos en dos. *Ilustración de la Bitácora.*|ancha]]','Balmis siguió viaje':f'[España entre 1789 y 1808, en su ficha]({F}con-1789-es)'})
T+='''
@@art documento|documento|Sanlúcar, 6 de septiembre de 1522|El documento|«Toda la redondeza del mundo»|Carta de Juan Sebastián Elcano al emperador Carlos V, escrita el mismo día del regreso. Archivo General de Indias, Sevilla
El día en que la *Victoria* echó el ancla en Sanlúcar, su capitán dictó una carta. Es una sola hoja y es el primer informe que existe de una vuelta al mundo. Resume tres años en unas líneas: el estrecho, las islas donde murió Magallanes, el clavo, los cinco meses comiendo solo arroz, los veintiún muertos de hambre, los trece compañeros presos en Cabo Verde. Y contiene esta frase:

:: Más sabrá Vuestra Alta Majestad que aquello que más debemos estimar y tener es que hemos descubierto y redondeado toda la redondeza del mundo, yendo por el occidente y viniendo por el oriente.

**Lo que pide.** Que se deje a los marineros una parte de la carga, por lo mucho que han sufrido, y que se reclame al rey de Portugal la libertad de los trece presos.

**Lo que calla.** Magallanes aparece casi de pasada, como uno más de los muertos. Del motín de San Julián, en el que Elcano participó, no dice nada. Sabía que habría una investigación, y la carta era también su defensa.

**Cómo leerla.** El original está digitalizado y se consulta gratis en PARES, el portal de los archivos españoles.

@@mitos
Cinco cosas que se dicen del Pacífico
Magallanes dio la primera vuelta al mundo|Falso|Murió en Filipinas, a mitad de camino. La completó Elcano. Y es posible que antes que nadie cerrase el círculo Enrique, su esclavo malayo.
En tiempos de Colón se creía que la Tierra era plana|Falso|La gente culta sabía que es redonda desde la Grecia antigua. Se discutía el tamaño, y casi todos la hacían demasiado pequeña.
Se llama Pacífico porque es tranquilo|A medias|Magallanes lo cruzó por la franja buena y en buena estación. También es el océano de los tifones más violentos.
Los galeones de Manila volvían cargados de oro|Falso|Hacia Asia iba plata. De Asia volvían seda, porcelana, especias y lacas.
La de Balmis fue la primera campaña de vacunación|Matizable|En Europa ya se había vacunado a miles de personas. Lo nuevo fue que un Estado pagase una expedición para llevarla gratis a otros continentes.

@@curios
El Pacífico en cifras
1/3|Del planeta|Tiene unos 165 millones de kilómetros cuadrados, más que todos los continentes juntos.
1513|El primer europeo que lo vio|Vasco Núñez de Balboa, desde una montaña de Panamá. Entró en el agua con la espada en la mano y tomó posesión de todo.
10.900|Metros de hondo|Es la fosa de las Marianas. En 1960 bajaron Jacques Piccard y Don Walsh en el batiscafo *Trieste*. Nadie volvió hasta 2012.
3 de 4|Volcanes activos|Se reparten por sus orillas, en el Cinturón de Fuego. El terremoto más fuerte que se ha medido, de magnitud 9,5, sacudió Chile en 1960.
101|Días en balsa|Los que tardó en 1947 la *Kon-Tiki* de Thor Heyerdahl desde Perú hasta la Polinesia. Probó que se podía, no que hubiera ocurrido.
0|Brújulas|Las que usaron los polinesios para llegar a Hawái, a la isla de Pascua y a Nueva Zelanda. Se guiaban por las estrellas, las olas y las aves.
1844|El año sin 31 de diciembre|Filipinas vivía con la fecha de México. Aquel año, en Manila, después del lunes 30 vino el miércoles 1 de enero.

@@efem
Estos quince días en la historia|Del 7 al 20 de diciembre
7 dic|1941|Ataque a Pearl Harbor|Más de 350 aviones japoneses sorprenden a la flota estadounidense en Hawái. Mueren unos 2.400 estadounidenses y el país entra en la guerra. [Ficha](../../#/f/con3-14)
9 dic|1979|Adiós a la viruela|Una comisión firma en Ginebra que ha desaparecido del mundo. El último contagio natural fue el de Ali Maow Maalin, cocinero de un hospital de Somalia.
10 dic|1901|Los primeros premios Nobel|Röntgen recibe el de Física por los rayos X. El de la Paz se lo reparten Henry Dunant, fundador de la Cruz Roja, y Frédéric Passy.
11 dic|1997|El Protocolo de Kioto|Los países industrializados se comprometen por primera vez a reducir sus gases de efecto invernadero.
12 dic|1901|La radio cruza el Atlántico|Marconi oye en Terranova tres puntos débiles, la letra S, enviados desde Cornualles. La antena colgaba de una cometa. [Ficha](../../#/f/con2-9)
14 dic|1911|Amundsen llega al Polo Sur|Cinco noruegos y sus perros, treinta y cuatro días antes que Scott. Se cuenta entero en el próximo número.
16 dic|1773|El motín del té|En Boston tiran al mar 342 cajas para protestar por un impuesto votado en Londres. [Ficha](../../#/f/mod4-3)
17 dic|1903|El primer vuelo|Doce segundos y treinta y siete metros. Lo hace Orville Wright, fabricante de bicicletas, en las dunas de Kitty Hawk. [Ficha](../../#/f/con2-9)
20 dic|1803|La Luisiana cambia de dueño|Napoleón la vende por quince millones de dólares y Estados Unidos dobla su tamaño. [Ficha](../../#/f/con-1789-am)

@@saber
Para seguir navegando
*Primer viaje alrededor del mundo*|Antonio Pigafetta, hacia 1525. El diario del testigo, con varias ediciones en castellano.
*Magallanes*|Stefan Zweig, 1938. Una biografía muy novelada que se lee de un tirón.
*Longitud*|Dava Sobel, 1995. Harrison y su reloj, contados como una aventura.
*A flor de piel*|Javier Moro, 2015. Novela sobre la expedición de Balmis e Isabel Zendal.
Archivo General de Indias, Sevilla|Guarda los papeles de la vuelta al mundo, del tornaviaje y de la vacuna. La visita es gratuita.
Museo Naval, Madrid|Maquetas de naos y galeones, instrumentos y cartas de navegar.
Observatorio de Greenwich, Londres|Los relojes de Harrison, que siguen funcionando, y la línea del meridiano cero.
En la app|[La primera vuelta al mundo](../../#/f/mod1-1), [Manila y el Galeón](../../#/f/mod2-14), [Cook y el Pacífico](../../#/f/mod4-9), [España entre 1789 y 1808](../../#/f/con-1789-es)
'''
if __name__=='__main__':open('textos.md','w').write(T);print(len(T.split()))
