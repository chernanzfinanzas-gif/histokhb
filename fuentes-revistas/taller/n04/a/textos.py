import sys;sys.path.insert(0,'/home/claude/rev/com');from deMD import art
S='/home/claude/histokhb/fuentes-revistas/almirante-04/';I=' *Ilustración de la Bitácora.*'
fig=lambda n,c:f'[[fig {n}|{c}{I}|ancha]]'
T='''@@carta
Hay tres plantas que medio mundo toma cada mañana sin pensar en ellas. Una viene de la selva de Ecuador, otra de las montañas de Etiopía y la tercera del sur de China. Durante miles de años no supieron nada unas de otras. Hoy caben en la misma encimera.

Este número cuenta cómo llegaron. Hay reyes mayas y monjes que no querían dormirse, un jardinero escocés disfrazado de chino y un cafeto que cruzó el Atlántico bebiendo el agua de un marino.

Y hay también lo que no se veía en la taza: el trabajo de millones de personas, muchas de ellas esclavas. Conviene saberlo, y conviene saber también qué queda hoy de aquello.

'''
T+=art(S+'01-cacao.md','cacao|hace 5.300 años|100 granos|Historia|El árbol de los dioses|Lo bebían los reyes, servía de moneda y acabó envuelto en papel de plata',
 lead='En el mercado de Tlaxcala, en 1545, una buena gallina de pavo costaba cien granos de cacao. Un huevo, tres. Un aguacate maduro, uno. Quien se tomaba una taza de chocolate se estaba bebiendo el dinero.\n\nLa historia, sin embargo, no empieza en México. Empieza mucho antes y mucho más al sur, en un valle de la Amazonía que hasta hace veinte años no salía en ningún libro.',
 titulos={'Un pueblo que no salía en los libros':'Lo que quedaba en las vasijas','Las manos que lo cultivaban':'Las manos'},
 tras={'Los mayas pintaban en sus vasos':fig('b4-cacao','En la corte maya, una mujer hace espuma vertiendo el chocolate desde lo alto.'),'Y era dinero':'{{Lo que valía un grano|En la lista de precios de Tlaxcala de 1545: un aguacate maduro, 1 grano; un huevo de pavo, 3; una buena gallina de pavo, 100. Había falsificadores: vaciaban los granos y los rellenaban de tierra o de cera.}}'})
T+='\n'+art(S+'02-cafe-te.md','cafete|siglos XV a XIX|342 cajas|Historia|El vino del islam y la hoja del emperador|Dos plantas que quitan el sueño y lo que se llegó a hacer por ellas',
 lead='La noche del 16 de diciembre de 1773 el puerto de Boston olía a té. Decenas de hombres, algunos disfrazados de indios, habían subido a tres barcos y estaban echando al agua la carga: trescientas cuarenta y dos cajas. Tres años después aquello era un país nuevo.\n\nPocas hojas han dado para tanto. La del té provocó una revolución y una guerra. El café, del que se decía que era el vino del islam, fue prohibido en La Meca, en El Cairo y en Estambul, y ganó siempre.',
 titulos={'El café: una leyenda y un monasterio':'Un cabrero y unos monjes','El té: una hoja en el agua del emperador':'Una hoja en el agua','El té en Europa: una reina y una revolución':'Una reina y un motín'},
 tras={'En 1511, el gobernador':fig('b4-cafe','Una casa de café en Estambul, hacia 1560.')+'\n\n>> El café ganaba siempre.','En la dinastía Tang':fig('b4-te','Lu Yu, autor del primer libro del té, junto a un manantial.'),'Durante mucho tiempo, todo':'[[vivo mapa|fija-mapa|Arrastra la barra y mira cómo salen de su casa las tres plantas. Las rutas son aproximadas.|El viaje del cacao, el café y el té hasta el siglo XIX. En la edición web se puede ver año a año.]]'})
T=T.replace('Tampoco duró. El café ganaba siempre.','Tampoco duró.')
T+='\n'+art(S+'03-cerebro.md','cerebro|a las 11 de la noche|5 horas|Ciencia|Lo que hace una taza en el cerebro|La cafeína no da energía. Tapa el aviso del cansancio',
 lead='Un café a las cuatro de la tarde sigue en la sangre a las nueve de la noche. No entero: la mitad. A las dos de la madrugada aún queda una cuarta parte, y su dueño quizá esté mirando el techo y echándole la culpa a la almohada.\n\nLo curioso es que la cafeína no despierta a nadie. Hace algo más astuto.',
 titulos={'La molécula del cansancio':'La cuenta del sueño','Una llave que entra pero no abre':'La llave que no gira'},
 tras={'Con los receptores tapados':'[[vivo cerebro|fija-cerebro|Toma café a la hora que quieras y mira qué pasa por la noche. En azul, la adenosina, que da sueño; en naranja, la cafeína, que le quita el sitio. Es un modelo sencillo con tazas de 90 mg.|Las cinco de la tarde, con un café a las ocho y otro a las cuatro. En azul, la adenosina; en naranja, la cafeína. En la edición web se pueden cambiar las horas y las tazas.]]'})
T+='\n'+art(S+'04-infusion.md','infusion|de 70 a 95 °C|3 minutos|Ciencia|Del grano a la taza|Por qué el té se vuelve amargo si uno se despista',
 lead='Todo el mundo ha dejado alguna vez la bolsita dentro. Vuelve a los diez minutos y aquello no hay quien se lo beba. No se ha estropeado nada. El agua ha seguido trabajando y ha llegado a lo que estaba al fondo.\n\nUna taza de té o de café es un experimento de química con tres mandos: el calor, el tamaño de los trozos y el reloj.',
 titulos={'Antes del agua: tostar, oxidar, fermentar':'Tostar, oxidar, fermentar','Disolver: el agua como disolvente':'Mojar, disolver, salir','El calor lo acelera todo':'Lo último en salir'},
 tras={'Por eso un té negro':'[[vivo infusion|fija-infusion|Mete la bolsita y sácala cuando creas que está en su punto. Prueba también con té verde y con agua muy caliente. Las barras son orientativas.|Un té negro a los tres minutos y medio: ya ha salido casi todo el aroma y todavía poco amargor. En la edición web el reloj lo manejas tú.]]'})
T+='\n'+art(S+'05-sociedad.md','sociedad|un penique|1652|Sociedad|Las casas de la conversación|Cafés, chocolaterías, la hora del té y quién llena hoy las tazas',
 lead='En el Londres de 1700 bastaba un penique para sentarse en el mismo café que Isaac Newton. No era seguro que hablase, pero el penique daba derecho a la mesa, a la taza y al periódico.\n\nEl café, el té y el chocolate cambiaron lo que bebía la gente. Cambiaron también dónde se juntaba, a qué hora y para hablar de qué.',
 titulos={'Universidades de a penique':'La universidad de a penique'},
 tras={'Cada café tenía su público':fig('b4-londres','Una casa de café de Londres a finales del siglo XVII.')})
T+='\n'+art(S+'06-fortune.md','fortune|1848|500 libras|Biografía|El jardinero que robó el té|Robert Fortune, 1812-1880. Entró en China con una trenza postiza',
 quita=['Llegó a Shanghái en septiembre'],
 lead='En el otoño de 1848, en una barca cerca de Shanghái, un barbero le afeitó a un escocés la parte delantera de la cabeza. Más que afeitar, raspaba. Al escocés se le saltaban las lágrimas y su criado chino miraba para otro lado.\n\nCuando terminó, Robert Fortune se puso una trenza postiza y una túnica y dejó de llamarse Robert Fortune. Iba a robar el secreto mejor guardado de un imperio.',
 cambia=[('Viajó en palanquín','Entrar en el interior estaba prohibido a los extranjeros. Fortune se hacía llamar Sing Wa. Su criado, Wang, explicaba a quien preguntase que era un caballero de una provincia muy lejana, y que por eso hablaba tan raro.\n\nViajó en palanquín')],
 titulos={'Un muchacho de la frontera':'Quitar malas hierbas','El señor Sing Wa':'El señor Sing Wa','Lo que salió y lo que no':'Lo que arraigó'},
 tras={'En una fábrica de té verde':fig('b4-fortune','Fortune, vestido de funcionario chino, toma notas en una fábrica de té.')})
T+='''
@@art documento|documento|Londres, 25 de septiembre de 1660|El documento|«Una taza de té, que no había bebido nunca»|Anuncio en *Mercurius Politicus*, 1658, y diario de Samuel Pepys, 1660. Traducción de la Bitácora
En septiembre de 1658 un café de Londres pagó uno de los primeros anuncios de té de Inglaterra. La bebida llevaba pocos años llegando desde Holanda y costaba una fortuna.

:: Esa excelente bebida de la China, aprobada por todos los médicos, que los chinos llaman *tcha* y otras naciones *tay*, también *tee*, se vende en el café de la Cabeza de la Sultana, en Sweetings Rents, junto a la Bolsa Real de Londres.

Dos años después, un joven funcionario de la Marina apuntó en su diario, entre reunión y reunión:

:: Y después mandé traer una taza de té (una bebida de la China), que no había bebido nunca, y me fui.

**Lo que dice y lo que calla.** Samuel Pepys no cuenta si le gustó. Escribía en una taquigrafía que hacía de clave, y por eso se permitía contarlo casi todo: la peste, el gran incendio, sus líos y también sus resacas. En abril de 1661 un amigo le quitó una con «un trago de chocolate para asentar el estómago».

**Cómo leerlo.** El diario completo está en internet, en inglés, día por día.

@@mitos
Seis cosas que se cuentan con la taza en la mano
Un cabrero descubrió el café al ver bailar a sus cabras|Leyenda|Nadie la escribió hasta finales del siglo XVII, más de doscientos años después de que se bebiera café en el Yemen.
El emperador Shennong inventó el té por accidente|Leyenda|Es un personaje mitológico. El té más antiguo que se ha encontrado es del siglo II a. C.
La teína es más suave que la cafeína|Falso|Son la misma molécula. Una taza de té lleva menos cantidad.
Moctezuma bebía cincuenta jarras de chocolate al día|Muy dudoso|Lo cuentan cronistas que escribieron años después.
La bolsita de té se inventó por error en 1908|Dudoso|Hay patentes anteriores.
Un café quita la borrachera|Falso|Quita el sueño, no el alcohol. El resultado es un borracho despierto.

@@curios
Tazas con historia
1734|Una ópera al café|Bach escribió la *Cantata del café* para un local de Leipzig. Una hija prefiere quedarse sin marido antes que sin café.
1753|Alimento de dioses|Eso quiere decir *Theobroma*, el nombre que Linneo le puso al árbol del cacao.
1 de 10|Flores que cuajan|Las del cacao salen del tronco y las polinizan mosquitos del tamaño de la cabeza de un alfiler. Casi todas se pierden.
1938|Café soluble|Nestlé lo sacó en Suiza para dar salida al café que le sobraba a Brasil.
17 h|En un perro|Lo que tarda en eliminar la mitad de la teobromina. Por eso el chocolate lo envenena.
Té o chá|Por dónde vino|Si en tu idioma se dice *té*, llegó por mar desde Fujian. Si se dice *chá* o *chai*, casi siempre vino por tierra.

@@efem
Estos quince días en la historia|Del 18 al 31 de enero
18 ene|1778|Cook llega a Hawái|Es el primer europeo del que hay constancia. Un año después muere allí en una pelea.
19 ene|1736|Nace James Watt|Mejoró la máquina de vapor con un condensador aparte. El vatio lleva su nombre. [Ficha](../../#/f/mod4-11)
23 ene|1556|El terremoto de Shaanxi|El más mortífero que se recuerda: las crónicas chinas hablan de 830.000 muertos.
24 ene|1848|Oro en California|Un carpintero ve brillar unas pepitas en el canal de un molino. En pocos años llegan 300.000 personas.
26 ene|1788|Once barcos en Sídney|Desembarcan unos 750 presos británicos. Para Australia es fiesta nacional; para muchos aborígenes, el día de la invasión.
27 ene|1756|Nace Mozart|A los cinco años componía. Murió con treinta y cinco y dejó más de seiscientas obras. [Ficha](../../#/f/mod4-13)
29 ene|1886|La patente del automóvil|Carl Benz registra un triciclo con motor. Su mujer, Bertha, hizo con él el primer viaje largo sin avisarle. [Ficha](../../#/f/con2-9)
31 ene|1865|Contra la esclavitud|La Cámara de Representantes de Estados Unidos aprueba la enmienda que la prohíbe.

@@saber
Para otra taza
*La verdadera historia del chocolate*|Sophie y Michael Coe. Del metate olmeca a la tableta, contado por una antropóloga y un especialista en los mayas.
*For All the Tea in China*|Sarah Rose, 2010. La aventura de Fortune como una novela de espías. En inglés.
*El café. Historia de la semilla que cambió el mundo*|Mark Pendergrast. De Etiopía a las grandes marcas.
*El clásico del té*|Lu Yu, siglo VIII. Hay traducciones al español. Es breve y se lee en una tarde.
En la app|El Galeón de Manila y la Compañía de Honduras cuentan otros viajes del comercio.
'''
T=T.replace("En la app|El Galeón de Manila y la Compañía de Honduras cuentan otros viajes del comercio.\n","")
if __name__=='__main__':open('textos.md','w').write(T);print(len(T.split()))
