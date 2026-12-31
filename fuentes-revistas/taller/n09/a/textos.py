import sys;sys.path.insert(0,'/home/claude/rev/com');from deMD import art
S='/home/claude/histokhb/fuentes-revistas/almirante-09/';I=' *Ilustración de la Bitácora.*'
fig=lambda n,c:f'[[fig {n}|{c}{I}|ancha]]'
T='''@@carta
La primera persona que ganó una prueba olímpica, que sepamos, fue un cocinero. La primera mujer que ganó una no estaba en el estadio. El primer campeón de los Juegos modernos dejó la universidad porque no le daban permiso para ir.

Los Juegos presumen de ser puros. Nunca lo han sido, y por eso son interesantes. En Olimpia había una fila de estatuas de Zeus pagadas con las multas de los tramposos. En el siglo XX hubo boicots, bombas y jeringuillas. Y también un saltador alemán que cogió del brazo a su rival negro delante de Hitler.

En este número puede poner a correr en la misma pista a cuatro campeones de cuatro épocas. Le aviso de quién llega el último: el que en su tiempo fue el más rápido del mundo.

'''
T+=art(S+'01-olimpia.md','olimpia|Olimpia, 776 a. C.|192 m|Historia|Mil años en Olimpia|Una carrera, una tregua, una corona de olivo y estatuas pagadas con multas',
 lead='A la entrada del estadio de Olimpia había una fila de estatuas de bronce de Zeus. Los atletas pasaban por delante justo antes de competir.\n\nNo eran un adorno. Las habían pagado los tramposos, y llevaban escrito el nombre de cada uno.',
 titulos={'El año cero del tiempo griego':'El cocinero campeón','Una corona y un poco más':'Una corona y bastante más','Sin mujeres en la grada':'La campeona que no estaba','El final':'Se apagan'},
 tras={'En Olimpia, el premio era':fig('b9-olimpia','La corona de olivo, delante del templo de Zeus.'),'Pero hubo una mujer campeona':fig('b9-cinisca','Cinisca de Esparta, con sus caballos.')})
T+='\n'+art(S+'02-atenas.md','atenas|Atenas, abril de 1896|241|Historia|Los Juegos vuelven a casa|Un barón francés, un estadio de mármol y un aguador que ganó la maratón',
 lead='Faltaban siete kilómetros cuando el aguador se puso primero. Un ciclista salió disparado hacia el estadio para avisar. Sesenta mil personas esperaban sin saber quién venía.\n\nCuando se supo que era griego, dos príncipes bajaron a la pista y corrieron con él los últimos metros.',
 titulos={'El barón':'Un barón con una idea','Un estadio de mármol':'Mármol prestado','Los primeros campeones':'Estudiantes y turistas','Maratón':'El aguador','La mujer que no pudo correr':'La que corrió sola'})
T+='\n'+art(S+'03-fisica.md','fisica|100 metros lisos|9,58 s|Ciencia|La física del récord|Qué ha cambiado en las piernas, en las pistas, en los relojes y en las zapatillas',
 lead='Ponga en la misma pista a los campeones de 1896, 1936 y 1968 con Usain Bolt. Dé la salida. Cuando Bolt cruce la meta, al de 1896 le faltarán más de veinte metros.\n\nNo es que entonces fueran lentos. Es que corrían sobre ceniza, con botas y sin tacos de salida.',
 titulos={'Cien metros, cuatro fases':'Cuatro carreras en una','Lo que ha cambiado debajo de los pies':'Debajo de los pies','Saltar mejor sin ser más fuerte':'Saltar de espaldas'},
 tras={'Una carrera de 100 metros dura':'[[vivo carrera|fija-carrera|Da la salida. Va a tiempo real. Puedes correr tú también: pon lo que tardas en hacer cien metros. La marca de Burke se tomó a mano; las curvas de aceleración son un modelo sencillo.|En la meta, 113 años después: cuando Bolt termina, a Burke le quedan más de veinte metros. En la edición web se ve la carrera a tiempo real y se puede correr contra ellos.]]','El salto de altura es el mejor':'[[vivo salto|fija-salto|El mismo salto, tres técnicas. El punto amarillo, el centro de gravedad, sube siempre a dos metros. Lo que cambia es la altura del listón que se puede pasar. Las cifras son orientativas.|El salto de espaldas de Fosbury: el cuerpo pasa por encima del listón y el centro de gravedad, por debajo. En la edición web se comparan tres técnicas.]]\n\n'+fig('b9-altura','El salto de espaldas, en México 1968.')})
T+='\n'+art(S+'04-cuerpo.md','cuerpo|México, 18 de octubre de 1968|8,90 m|Ciencia|El cuerpo al límite|Oxígeno, músculos, altitud y la trampa química',
 lead='El aparato que medía los saltos no llegaba. Tuvieron que traer una cinta métrica. Cuando a Bob Beamon le tradujeron los metros a pies, se le doblaron las piernas y cayó de rodillas.\n\nHabía mejorado el récord del mundo en más de medio metro.',
 titulos={'El motor: el oxígeno':'El motor','Los músculos: rápidos y lentos':'Rápidos y lentos','¿Hay un límite?':'¿Hasta dónde?'},
 tras={'La idea de ayudar al cuerpo':'>> En la maratón de 1904, al ganador le daban veneno de ratas con coñac.'})
T+='\n'+art(S+'05-politica.md','politica|Berlín, México, Múnich, Moscú|80 países|Sociedad|Juegos y política|Propaganda, puños en alto, una tragedia, tres boicots y Barcelona',
 lead='En 1980 fueron a Moscú ochenta países. Ocho años antes habían ido a Múnich ciento veintiuno.\n\nLos que faltaban no estaban en guerra ni arruinados. Se habían quedado en casa a propósito.',
 titulos={'Berlín 1936: el escaparate':'Berlín 1936','México 1968: los puños':'México 1968','Múnich 1972: la tragedia':'Múnich 1972','Los años de los boicots':'Las sillas vacías','Barcelona 1992: los Juegos sin muros':'Barcelona 1992'},
 tras={'En plena Guerra Fría':'[[vivo desfile|fija-desfile|Treinta Juegos de verano. Las figuras amarillas son mujeres, de cada cien atletas. Datos del Comité Olímpico Internacional, redondeados.|París 2024: mitad y mitad. En la edición web se ven los treinta Juegos, uno a uno.]]','Para España fueron mucho':fig('b9-montjuic','Barcelona, 25 de julio de 1992: la flecha y el pebetero.')})
T+='\n'+art(S+'06-owens.md','owens|Berlín, agosto de 1936|4 oros|Biografía|Jesse Owens entra por la puerta de atrás|Ganó cuatro medallas delante de Hitler. El que no le felicitó fue su presidente',
 lead='Nueva York le hizo un desfile con papelillos por Broadway. Después había una recepción en su honor en un gran hotel. Para subir a ella le mandaron al ascensor de servicio.\n\nAcababa de ganar cuatro medallas de oro. Unos meses después corría contra caballos para pagar el alquiler.',
 titulos={'J. C.':'«J. C.»','Los cuarenta y cinco minutos':'Cuarenta y cinco minutos','¿Le despreció Hitler?':'Quién le despreció'},
 tras={'La prueba más famosa fue':fig('b9-berlin','Jesse Owens y Luz Long, en Berlín.')})
T+='''
@@art documento|documento|Olimpia, hacia el año 170|El documento|«La única mujer de toda Grecia»|Inscripción de Cinisca de Esparta y Pausanias, *Descripción de Grecia*, V y VI. Traducción de la Bitácora
Pausanias recorrió Grecia en el siglo II y lo apuntó todo. En Olimpia vio la estatua de una princesa espartana. La base se ha encontrado. Dice así:

:: Reyes de Esparta fueron mis padres y mis hermanos. Y yo, Cinisca, que vencí con mi carro de caballos veloces, levanté esta estatua. Digo que soy la única mujer de toda Grecia que ha ganado esta corona.

El mismo Pausanias cuenta de otra que se coló. Era viuda y se disfrazó de entrenador para llevar a su hijo.

:: Cuando su hijo Pisírodo venció, Calipatira saltó la valla donde encierran a los entrenadores y se quedó al descubierto.

La ley decía que había que despeñarla. La perdonaron, porque su padre, sus hermanos y su hijo eran campeones. Pero desde entonces los entrenadores tuvieron que ir desnudos, como los atletas.

**Lo que dice y lo que calla.** Cinisca no dice que no estaba allí. Ganaba el dueño de los caballos, no el que los conducía. A ella, como a cualquier mujer casada, no la habrían dejado entrar.

**Cómo leerlo.** Los libros V y VI de Pausanias son una visita guiada a Olimpia, estatua por estatua.

@@mitos
Cuatro cosas que se dicen de los Juegos
El corredor de Maratón murió al llegar|Leyenda|Heródoto, que es el más cercano, habla de Filípides, pero corriendo a Esparta a pedir ayuda. La muerte se añadió siglos después.
La llama viene de la Grecia antigua|A medias|En Olimpia había un fuego sagrado. El relevo de la antorcha es de 1936, y lo inventó el organizador de Berlín.
Hitler negó la mano a Jesse Owens|A medias|No felicitó a nadie después del primer día. El que no le escribió fue Roosevelt.
Los atletas griegos eran aficionados|Falso|En sus ciudades les daban dinero, comida de por vida y estatuas.

@@curios
Los Juegos, en pequeño
1900|Tirar de la cuerda|Fue deporte olímpico hasta 1920. En Londres, las tres medallas fueron para la policía.
42,195|Un antojo real|En 1908 pusieron la salida en el castillo de Windsor y la meta ante el palco del rey.
6 g|El oro que no es de oro|Es lo que lleva hoy una medalla. El resto es plata.
18 km|El maratoniano en coche|Fred Lorz los hizo en 1904, y casi le dan la medalla.
Hohrod y Eschbach|Medalla de literatura|Ganaron en 1912 con una «Oda al deporte». No existían. Era Coubertin.
5|Anillos para todos|Con sus colores y el blanco se podía pintar cualquier bandera de 1913.

@@efem
Estos quince días en la historia|Del 29 de marzo al 11 de abril
30 mar|1867|Compran Alaska|Por 7,2 millones de dólares. Se rieron de la idea.
31 mar|1889|La torre Eiffel|Eiffel sube a pie y pone una bandera. Iba a durar veinte años.
1 abr|1939|Acaba la Guerra Civil|Empiezan casi cuarenta años de dictadura.
2 abr|1513|Florida|Ponce de León creyó que era una isla. Era Pascua Florida.
4 abr|1968|Matan a Martin Luther King|En el balcón de un motel de Memphis. Tenía treinta y nueve años.
6 abr|1896|Atenas|Empiezan los primeros Juegos modernos.
7 abr|1948|Nace la OMS|Por eso es el Día Mundial de la Salud.
10 abr|1912|Zarpa el *Titanic*|Le quedaban cuatro días.
11 abr|1970|Despega el Apolo 13|No llegó a la Luna. Volvieron los tres.

@@saber
Para seguir entrenando
*Descripción de Grecia*|Pausanias. Los libros V y VI, para pasear por Olimpia.
*Triumph*|Jeremy Schaap. Jesse Owens en Berlín, con todos los matices. En inglés.
*Carros de fuego*|Hugh Hudson, 1981. Película. París, 1924, y la música que ya está sonando en su cabeza.
*El héroe de Berlín*|Stephen Hopkins, 2016. Película. Owens hasta 1936.
'''
open('/home/claude/rev/n09/a/textos.md','w').write(T)
