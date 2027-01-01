import sys;sys.path.insert(0,'/home/claude/rev/com');from deMD import art
S='/home/claude/histokhb/fuentes-revistas/almirante-10/';I=' *Ilustración de la Bitácora.*'
fig=lambda n,c:f'[[fig {n}|{c}{I}|ancha]]'
T='''@@carta
En casi todos los libros de texto hay una explicación de por qué vuelan los aviones. Es clara, es bonita y se entiende a la primera. También es falsa.

Dice que el aire que pasa por encima del ala corre más para llegar a la vez que el de abajo. No llega a la vez. Llega antes, y nadie le obliga a esperar. En este número puede echar humo en un túnel de viento y verlo.

También puede inclinar un ala hasta que deje de sostener. Puede mover los tres mandos de un avión. Y puede hacer volcar un autogiro, que es justo lo que le pasó tres veces a Juan de la Cierva antes de tener la idea que hoy vuela en todos los helicópteros.

Abróchese el cinturón.

'''
T+=art(S+'01-historia.md','kitty|Kitty Hawk, 17 de diciembre de 1903|12 s|Historia|Más pesado que el aire|Del globo de los Montgolfier al cruce de Lindbergh: siglo y medio para aprender a volar',
 lead='El primer vuelo de la historia cabría dentro de un avión de hoy. Treinta y siete metros. Doce segundos. Lo vieron cinco personas.\n\nSesenta y seis años después, un hombre pisó la Luna. Llevaba en el equipaje un trozo de tela de aquel aparato.',
 titulos={'Primero, más ligero que el aire':'Primero, el globo','Los que entendieron el problema':'El cochero de Cayley','Dos fabricantes de bicicletas':'Los de las bicicletas','El 17 de diciembre de 1903':'Doce segundos','El mundo se entera':'Nadie se lo cree','Lindbergh':'Solo sobre el océano','La era del reactor':'Sin hélices'},
 tras={'Aquel jueves hacía':fig('b10-kittyhawk','Orville al mando y Wilbur corriendo al lado, en Kitty Hawk.'),'En 1927, un premio':fig('b10-lindbergh','El *Spirit of St. Louis*, sobre el Atlántico.')})
T+='\n'+art(S+'02-vuela.md','ala|Un ala en el túnel de viento|575 t|Ciencia|¿Por qué vuela un avión?|La explicación más repetida es falsa. La verdadera es más sencilla',
 lead='Saque la mano por la ventanilla del coche, plana. Inclínela un poco hacia arriba. El aire se la levanta.\n\nYa está. Eso es un ala. Lo demás es hacerlo con quinientas toneladas.',
 titulos={'La explicación falsa':'La explicación falsa','La explicación de verdad':'La de verdad','Cuando el ala deja de volar':'Cuando el ala se rinde','Las alas de un gigante':'Alas que se doblan'},
 tras={'El fallo está en ese':'>> El aire de arriba no llega a la vez. Llega antes.','Un ala funciona porque':'[[vivo ala|fija-ala|Inclina el ala. Cada fila de humo entra a la vez: mira cuál sale primero. El flujo está calculado con las ecuaciones de un perfil de Joukowski; la pérdida, a partir de 15 grados, es un dibujo simplificado.|Humo alrededor de un ala, calculado. Las rayas de cada fila entraron a la vez; las de arriba, en azul, van por delante. En la edición web se inclina el ala hasta que deja de sostener.]]'})
T+='\n'+art(S+'03-control.md','ejes|Tres ejes que se cruzan|3|Ciencia|Tres ejes y un ordenador|Cómo se gobierna un avión, de los cables de los Wright a la palanca de un Airbus',
 lead='En 1914, un piloto pasó volando ante un jurado, en París, de pie y con las manos en alto. Su mecánico paseaba por el ala.\n\nEl avión no se movió. Lo llevaba una rueda que giraba.',
 titulos={'Alabeo, cabeceo y guiñada':'Tres maneras de girar','Un avión no gira como un coche':'Como una bicicleta','Del cable al ordenador':'Del cable al ordenador','El piloto automático':'Sin manos','La cabina de cristal':'Se va el tercero'},
 tras={'Cada giro tiene su mando':'[[vivo ejes|fija-ejes|Mueve cada mando y mira qué pieza se dobla. En rojo, los alerones. En amarillo, el timón de profundidad. En verde, el de dirección.|Alabeo: un alerón sube, el otro baja y el avión se inclina. En la edición web se mueven los tres mandos.]]'})
T+='\n'+art(S+'04-caja-negra.md','caja|La caja negra es naranja|3.400 g|Ciencia|Lo que cuenta la caja naranja|Una grabadora que nadie quería y un hombre con dos banderas',
 lead='Trajo una silla de playa y una sombrilla, porque iba a pasar allí el día. Se sentó al borde de la pista con dos banderas. Con una dejaba pasar a los aviones. Con la otra los paraba.\n\nFue el primer controlador aéreo. Hoy en el mundo despegan más de cien mil vuelos al día.',
 titulos={'Un químico australiano':'Nadie la quería','Dos cajas, y naranjas':'Dos, y naranjas','Un hombre con banderas':'El de las banderas','El tráfico invisible':'Calles sin asfalto'},
 tras={'En los primeros años':fig('b10-banderas','Archie League, en el aeropuerto de San Luis.')})
T+='\n'+art(S+'05-globalizacion.md','mundo|El planeta en un día cualquiera|1970|Sociedad|El mundo encogido|El Jumbo, el billete barato, los mangos que vuelan y lo que cuesta al clima',
 lead='Un mango de Perú, una vacuna de Suiza y un teléfono de China cenan esta noche en el mismo avión. Usted, encima, en el asiento 23C.\n\nVuela muy poca carga: el uno por ciento del peso. Pero vale un tercio de todo lo que se compra y se vende entre países.',
 titulos={'El billete barato':'Un fin de semana por lo que cuesta una cena','España, un país que llega en avión':'Un país que llega en avión','La carga que vuela':'Lo que va debajo','El precio':'La factura'},
 tras={'El 22 de enero de 1970':fig('b10-jumbo','Un Jumbo despega al atardecer.')})
T+='\n'+art(S+'06-cierva.md','cierva|Getafe, enero de 1923|C.4|Biografía|Juan de la Cierva hizo girar las alas|Buscaba un avión que no pudiera caerse. Le salió el abuelo del helicóptero',
 lead='El primero volcó. El segundo volcó. El tercero volcó también, y siempre hacia el mismo lado.\n\nHabía un motivo. Cuando lo entendió, puso una bisagra. Todos los helicópteros del mundo la llevan, o llevan algo que hace su trabajo.',
 cambia=[('Hoy, el aeropuerto de Murcia lleva su nombre.','Su nombre todavía divide. En 2022 el Gobierno de Murcia se lo puso al aeropuerto de la región. El Estado recurrió, y el Tribunal Superior de Justicia de Murcia lo anuló: no era competencia suya.')],
 titulos={'Un muchacho que construía aviones':'El Cangrejo','Un avión que no se cae':'Que no se caiga','Los tres fracasos':'Tres vuelcos','Getafe, 1923':'Getafe','Inglaterra y el mundo':'A Inglaterra','Un final prematuro':'Una mañana de niebla'},
 tras={'La solución fue genial':'[[vivo rotor|fija-rotor|Quita y pon las bisagras. A la derecha del rotor, las palas van contra el viento. A la izquierda, a favor. Dibujo simplificado.|Con bisagras, la pala que avanza sube un poco y pierde fuerza. El aparato no vuelca. En la edición web se quitan y se ponen.]]','El C.4, con su rotor':fig('b10-getafe','El autogiro C.4 en Getafe.')})
T+='''
@@art documento|documento|Ohio, 1899. Carolina del Norte, 1903|El documento|«Soy un entusiasta, pero no un chiflado»|Carta de Wilbur Wright a la Institución Smithsonian y telegrama de Orville a su padre. Traducción de la Bitácora
Un fabricante de bicicletas escribe a la mayor institución científica de su país. Es el 30 de mayo de 1899.

:: Me interesa el problema del vuelo mecánico y humano desde que era niño. Mis observaciones me han convencido aún más de que el vuelo humano es posible y practicable.

:: Soy un entusiasta, pero no un chiflado, en el sentido de que no tengo teorías favoritas sobre cómo hay que construir una máquina voladora. Quiero aprovechar todo lo que ya se sabe y después, si es posible, añadir mi granito de arena.

Le mandaron cuatro folletos y una lista de libros. Cuatro años y medio después, su padre recibió este telegrama.

:: Éxito cuatro vuelos jueves por la mañana todos contra viento de veintiuna millas despegue desde llano solo con fuerza del motor velocidad media en el aire treinta y una millas el más largo 57 segundos informad prensa en casa por Navidad. Orevelle Wright

**Lo que dice y lo que calla.** El vuelo más largo duró cincuenta y nueve segundos, y Orville no se llamaba Orevelle. Son erratas del telegrafista. Lo que no dice es que el avión ya no existía: esa misma mañana lo destrozó una ráfaga.

**Cómo acabó.** Su hermano Lorin llevó el telegrama a un periódico de Dayton. Se cuenta que el periodista contestó que, si hubieran sido cincuenta y siete minutos, quizá sería noticia.

@@mitos
Cuatro cosas que se dicen de los aviones
El aire de arriba tiene que llegar a la vez|Falso|Llega bastante antes. Y si fuera verdad, nadie podría volar boca abajo.
Los Wright fueron los primeros en volar|A medias|Los primeros con motor y control. En Brasil dirán que fue Santos-Dumont, en 1906 y ante testigos.
La caja negra es negra|Falso|Es naranja, para encontrarla. Y son dos.
Una turbulencia puede tirar un avión|Casi nunca|Están hechos para aguantar mucho más. Lo que hace daño es ir sin cinturón.

@@curios
El vuelo, en pequeño
Cara|O cruz|Los Wright se lo jugaron con una moneda. Ganó Wilbur, y se le cayó.
−50°|Al otro lado de la ventanilla|Es la temperatura a once kilómetros de altura.
2/3|La parte de arriba|El ala tira más de lo que empuja: arriba nace la mayor parte de la fuerza.
90 días|Pitando en el fondo|Lo que dura la baliza de una caja negra bajo el agua.
18 h 40|El vuelo más largo|De Nueva York a Singapur. Lindbergh tardó casi el doble en llegar a París.
Rojo|El Cangrejo|El avión que hizo La Cierva a los dieciséis años con los restos de otro.

@@efem
Estos quince días en la historia|Del 12 al 25 de abril
12 abr|1961|Gagarin|Una vuelta a la Tierra en 108 minutos. Una campesina y su nieta lo ven bajar.
15 abr|1452|Nace Leonardo|Dibujó alas, un paracaídas y una especie de helicóptero.
15 abr|1912|Se hunde el *Titanic*|Más de 1.500 muertos. No había botes para todos.
18 abr|1906|San Francisco|Tiembla a las cinco y doce. El fuego dura tres días.
21 abr|753 a. C.|Roma|Según la leyenda, Rómulo la traza con un arado.
23 abr|1616|Entierran a Cervantes|Murió el día antes. Por eso hoy se regalan libros.
24 abr|1990|El Hubble|Salió miope. Le pusieron gafas en el espacio.
25 abr|1953|La doble hélice|Watson y Crick publican la forma del ADN.
25 abr|1974|Claveles|Portugal acaba con su dictadura casi sin disparos.

@@saber
Para seguir volando
*Tierra de hombres*|Antoine de Saint-Exupéry. Antes de *El principito* fue piloto de correo.
*Los hermanos Wright*|David McCullough. Dos hermanos, una hermana y mucha arena.
Museo de Aeronáutica|En Cuatro Vientos, Madrid. Con autogiros de La Cierva.
*Elegidos para la gloria*|Philip Kaufman, 1983. Película. Lo que vino después.
'''
open('/home/claude/rev/n10/a/textos.md','w').write(T)
