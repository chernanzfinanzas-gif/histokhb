#!/usr/bin/env python3
"""Monta un número de «Bitácora del Almirante» (edición de adultos) a partir de sus textos en Markdown.

Uso: python3 herramientas/revista_almirante.py <carpeta de textos .md> <nº> <carpeta de la Grumete del mismo número>
  · Cada «## Sección · Título» es un artículo; la línea en cursiva siguiente es el subtítulo y el párrafo
    en negrita, la entrada. «### …» son ladillos; las citas «>» salen como citas destacadas.
  · Las ilustraciones y el glosario se toman de la edición Grumete del mismo número (FIGURAS de abajo).
  · Las efemérides «**D de mes de AAAA · Título.** texto *(Ficha: …)*» salen en rejilla con su enlace.
  · Deja biblioteca/almirante-NN/index.html; después hay que pasarle revista_paginas.py.
"""
import os, re, sys, json, shutil, subprocess, html

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src, num, gru = sys.argv[1], int(sys.argv[2]), os.path.abspath(sys.argv[3])
slug = f'almirante-{num:02d}'; dst = os.path.join(R, 'biblioteca', slug); os.makedirs(os.path.join(dst, 'img'), exist_ok=True)
G = open(os.path.join(gru, 'index.html'), encoding='utf-8').read()

# ---- ajustes de cada número ----
NUMEROS = {
 1: dict(tema='Pacífico', fecha='Diciembre de 2026', alt='Portada de Bitácora del Almirante nº 1: Pacífico',
  carta=['Hace quinientos años, el océano más grande del planeta era un hueco en los mapas. Los barcos sabían cruzarlo en un sentido, pero no volver; los pilotos sabían a qué altura del mundo estaban, pero no cuánto habían avanzado; y en cada travesía morían de hambre y de escorbuto decenas de hombres.',
         'Este primer número de <b>Bitácora del Almirante</b> cuenta cómo se domó el Pacífico: la vuelta al mundo de Magallanes y Elcano, la ruta de vuelta que encontró un fraile guipuzcoano, el reloj que resolvió el problema de la longitud, los doscientos cincuenta años del galeón de Manila y la enfermera gallega que cruzó el océano cuidando a veintiséis niños. Además, un documento de la época, los mitos que conviene desmontar y dónde seguir leyendo.',
         'La misma historia, contada para los más jóvenes, está en <b>Bitácora del Grumete</b>, la revista hermana con Ammo.'],
  figuras={
   'magallanes': [('bit1-estrecho', 'El estrecho que hoy lleva el nombre de Magallanes: más de un mes de canales y fiordos, con las hogueras de los indígenas en la orilla. De ahí el nombre de Tierra del Fuego.', 2),
                  ('bit2-hambre', 'Noventa y ocho días sin tocar tierra: bizcocho podrido, cuero remojado, aserrín y ratas a medio ducado.', 5),
                  ('bit3-marianas', 'Las canoas de los chamorros rodean a las naves en Guam, el 6 de marzo de 1521.', 7)],
   'vuelta': [('bit9-mapa', 'Ida por el sur, con los alisios; vuelta por el norte, con los vientos del oeste y la corriente de Kuroshio: la ruta de Urdaneta.', 3),
              ('des-tornaviaje', 'Un galeón cruza el Pacífico Norte camino de Acapulco.', 6)],
   'ciencia': [('bit4-piloto', 'Un piloto mide la altura del Sol con el astrolabio: así se calculaba la latitud. La longitud era otra cosa.', 1),
               ('bit5-cronometro', 'El cronómetro marino, un reloj capaz de llevar durante meses la hora del puerto de salida.', 7)],
   'sociedad': [('bit6-galeon', 'Corte de un galeón: camarotes a popa, cañones, hamacas y una bodega repleta hasta el último rincón.', 3),
                ('bit7-fogon', 'El fogón, el único lugar del barco donde estaba permitido encender fuego.', 5)],
   'zendal': [('bit8-zendal', 'Isabel Zendal y los niños de la expedición, en una recreación: no se conserva ningún retrato suyo.', 3),
              ('des-balmis', 'La vacuna viajaba en el brazo de los niños, de dos en dos, cada diez días.', 6)],
   'curiosidades': [('bit10-trieste', 'El batiscafo Trieste en el fondo de la fosa de las Marianas, a casi once kilómetros de profundidad (1960).', 3)]},
  fichas={'la Segunda Guerra Mundial': 'con3-14', 'electricidad, teléfono, cine y aviones': 'con2-9',
          'la independencia de Estados Unidos': 'mod4-3', 'América entre 1789 y 1808': 'con-1789-am'},
  app={'«La primera vuelta al mundo»': 'mod1-1', '«Manila y el Galeón»': 'mod2-14', '«Cook y el Pacífico»': 'mod4-9',
       '«España entre 1789 y 1808»': 'con-1789-es'},
  ids={'Reportaje': 'magallanes', 'Historia': 'vuelta', 'Ciencia': 'ciencia', 'Sociedad': 'sociedad', 'Biografía': 'zendal',
       'El documento': 'documento', 'Mito o realidad': 'mitos', 'Para saber más': 'saber', 'Efemérides': 'efemerides',
       'Curiosidades': 'curiosidades'}),
 2: dict(tema='Los polos', fecha='Diciembre de 2026', alt='Portada de Bitácora del Almirante nº 2: Los polos',
  carta=['Hace poco más de un siglo, los dos extremos del planeta eran los últimos lugares de la Tierra que nadie había pisado. Llegar a ellos costó barcos aplastados por el hielo, hombres muertos de frío y de hambre, y alguna de las mayores hazañas de supervivencia que se recuerdan.',
         'Este segundo número de <b>Bitácora del Almirante</b> viaja a los polos: la carrera entre Amundsen y Scott, los veintiocho hombres de Shackleton, el hielo que guarda ochocientos mil años de clima, la razón por la que hay hielo allí, el pueblo que aprendió a vivir en el Ártico y la bióloga barcelonesa que llevó a España a la Antártida. Además, el último diario de Scott, los mitos que conviene desmontar y dónde seguir leyendo.',
         'La misma historia, contada para los más jóvenes, está en <b>Bitácora del Grumete</b>, la revista hermana con Ammo.'],
  figuras={
   'polosur': [('b2-amundsen', 'Los cinco noruegos en el Polo Sur, el 14 de diciembre de 1911, junto a la tienda Polheim y la bandera de su país.', 4),
               ('b2-scott', 'Los hombres de Scott tiraban ellos mismos de los trineos: más de cien kilos por cabeza, durante meses.', 12)],
   'endurance': [('b2-endurance', 'El Endurance, atrapado en el hielo del mar de Weddell. Los perros vivían en «perreras» de hielo junto al barco.', 7),
                 ('b2-caird', 'El James Caird, un bote de siete metros, en el océano Austral: dieciséis días hasta Georgia del Sur.', 14)],
   'hielo': [('b2-testigo', 'Un testigo de hielo recién sacado del sondeo: cada metro guarda siglos de nieve.', 5),
             ('b2-burbujas', 'Una lámina fina de hielo antiguo a contraluz: cada burbuja es una muestra del aire de otra época.', 8)],
   'porque': [('b2-mapa', 'Los dos polos, frente a frente: en el norte, un océano helado rodeado de tierra; en el sur, un continente rodeado de océano.', 9),
              ('des-tectonica', 'Alfred Wegener defendió en 1912 que los continentes se mueven. Murió en el hielo de Groenlandia en 1930, sin ver que tenía razón.', 17)],
   'inuit': [('b2-iglu', 'Una familia levanta un iglú: bloques de nieve compacta colocados en espiral hasta cerrar la cúpula.', 7),
             ('b2-qulliq', 'Dentro, la qulliq, la lámpara de grasa de foca: luz, calor, cocina y agua en un solo objeto.', 9)],
   'castellvi': [('b2-castellvi', 'Josefina Castellví en la isla Livingston, junto a la base Juan Carlos I, en una recreación.', 8)],
   'curiosidades': [('b2-nautilus', 'El submarino Nautilus pasa bajo el hielo del Polo Norte, el 3 de agosto de 1958.', 4)]},
  fichas={'la carrera espacial': 'con4-15', 'Carlomagno y el Imperio carolingio': 'med2-4', 'el fin del comunismo': 'con4-8',
          'electricidad, teléfono, cine y aviones': 'con2-9', 'Cuba y la crisis de los misiles': 'con4-12',
          'la Unión Europea y el euro': 'con5-9', 'el fin de la Reconquista: los Reyes Católicos': 'med5-3'},
  app={'«El planeta se enfría»': 'cenozoico-5', '«Las glaciaciones: el planeta que respira frío y calor»': 'paleolitico-16',
       '«Pangea se fragmenta: nace el Atlántico»': 'mesozoico-1', '«Los vikingos en América»': 'med2-13', '«El cambio climático»': 'con5-14'},
  ids={'Reportaje': 'polosur', 'Historia': 'endurance', 'Ciencia · El hielo que recuerda': 'hielo',
       'Ciencia · ¿Por qué hay hielo en los polos?': 'porque', 'Sociedad': 'inuit', 'Biografía': 'castellvi',
       'El documento': 'documento', 'Mito o realidad': 'mitos', 'Para saber más': 'saber', 'Efemérides': 'efemerides',
       'Curiosidades': 'curiosidades'}),
 3: dict(tema='La máquina de la libertad', fecha='Enero de 2027', alt='Portada de Bitácora del Almirante nº 3: La máquina de la libertad',
  carta=['Hace doscientos años, un volcán dejó a media Europa sin verano y sin avena para los caballos, y a un barón alemán se le ocurrió una máquina de madera para moverse sin ellos. De aquella idea nació la bicicleta: el vehículo más sencillo, más barato y más libre que hemos inventado.',
         'Este tercer número de <b>Bitácora del Almirante</b> pedalea con ella: de la draisiana al neumático de Dunlop, de los talleres de bicis que acabaron fabricando coches —Peugeot, Opel, Rover, Škoda— a la ciencia de por qué no se cae y por qué cuesta menos subir con el plato pequeño; las mujeres que se pusieron bombachos para ser libres y el campeón que escondía papeles en el cuadro de su bici. Además, Susan B. Anthony en 1896, los mitos que conviene desmontar y dónde seguir leyendo.',
         'La misma historia, contada para los más jóvenes, está en <b>Bitácora del Grumete</b>, la revista hermana con Ammo.'],
  figuras={
   'caballo': [('b3-caballo', 'Karl Drais y su «máquina de correr» por una avenida de Mannheim, en el verano de 1817. Ilustración de la Bitácora.', 3)],
   'coche': [('b3-taller', 'Un taller de bicicletas hacia 1895: al fondo, el primer automóvil a medio montar. Ilustración de la Bitácora.', 3)],
   'equilibrio': [('b3-equilibrio', 'De perfil, la rueda delantera toca el suelo detrás de donde cae el eje de la dirección (el «avance»); desde atrás, al inclinarse la bici, la rueda gira hacia el lado de la caída.', 4)],
   'marchas': [('b3-marchas', 'Las dos marchas extremas en la misma cuesta del 8 %: lo que se gana en fuerza se paga en recorrido.', 6)],
   'sociedad': [('b3-mujeres', 'Un domingo de 1895: ciclistas con falda y con bombachos, y un caballero escandalizado. Ilustración de la Bitácora.', 3),
                ('b3-annie', 'Annie Londonderry, en una recreación: zarpó con su bici hacia Europa a finales de 1894.', 9)],
   'bartali': [('b3-bartali', 'Un ciclista solitario por las carreteras de la Toscana, otoño de 1943. Ilustración de la Bitácora; no es un retrato.', 4)],
   'curiosidades': [('b3-forja', 'Eugène Christophe arregla su horquilla en la forja de Sainte-Marie-de-Campan, Tour de 1913, vigilado por los comisarios.', 3)]},
  fichas={}, app={},
  ids={'Historia · Un caballo que no come': 'caballo', 'Historia · De la bici al coche': 'coche',
       'Ciencia · ¿Por qué no se cae una bici?': 'equilibrio', 'Ciencia · La marcha corta': 'marchas', 'Sociedad': 'sociedad',
       'Biografía': 'bartali', 'El documento': 'documento', 'Mito o realidad': 'mitos', 'Para saber más': 'saber',
       'Efemérides': 'efemerides', 'Curiosidades': 'curiosidades'}),
 4: dict(tema='El mundo en una taza', fecha='18 de enero de 2027', alt='Portada de Bitácora del Almirante nº 4: El mundo en una taza',
  carta=['Esta mañana, millones de personas han empezado el día con una taza en la mano. Café, té o chocolate: tres bebidas de tres rincones del mundo, la Amazonía, Etiopía y China, que hace quinientos años casi nadie fuera de su tierra conocía.',
         'Este número de <b>Bitácora del Almirante</b> sigue su viaje: los reyes mayas que bebían espuma de cacao, los monjes del Yemen que velaban con café, el emperador y su hoja, el jardinero escocés que se disfrazó para sacar el té de China y los cafés de Londres donde se hablaba de todo por un penique. Y, de paso, lo que hace una taza dentro del cerebro y por qué el agua caliente no lo saca todo a la vez.',
         'La misma historia, contada para los más jóvenes, está en <b>Bitácora del Grumete</b>, la revista hermana con Ammo.'],
  figuras={
   'cacao': [('b4-cacao', 'Una noble maya vierte chocolate desde lo alto para levantar espuma, en el patio de un palacio hacia el año 750. Ilustración de la Bitácora.', 1)],
   'cafete': [('b4-cafe', 'Un café de Estambul hacia 1600: café, ajedrez, música y conversación. Ilustración de la Bitácora.', 1),
              ('b4-te', 'Un sabio de la dinastía Tang prepara té junto a un manantial, como pedía Lu Yu. Ilustración de la Bitácora.', 11),
              ('b4-mapa', 'Cómo viajaron el cacao, el café y el té por el mundo. Las fechas son las de las primeras noticias seguras en cada lugar.', 15)],
   'cerebro': [('b4-cafeina', 'La cafeína se parece tanto a la adenosina que ocupa su sitio en la neurona, pero no da la señal de cansancio.', 6)],
   'infusion': [('b4-extraccion', 'Cada familia de moléculas tarda lo suyo en salir: por eso el tiempo cambia el sabor de la taza. Esquema, no son medidas.', 7)],
   'sociedad': [('b4-londres', 'Un café de Londres hacia 1700: periódicos, discusiones y negocios por un penique. Ilustración de la Bitácora.', 1)],
   'fortune': [('b4-fortune', 'Robert Fortune, con ropa china, observa cómo se seca el té verde en una fábrica de las montañas, en 1848. Ilustración de la Bitácora; no es un retrato.', 1)]},
  fichas={}, app={},
  ids={'Historia · El árbol de los dioses': 'cacao', 'Historia · El vino del islam y la hoja del emperador': 'cafete',
       'Ciencia · Lo que hace una taza en el cerebro': 'cerebro', 'Ciencia · Del grano a la taza': 'infusion',
       'Sociedad': 'sociedad', 'Biografía': 'fortune', 'El documento': 'documento', 'Mito o realidad': 'mitos', 'Para saber más': 'saber',
       'Efemérides': 'efemerides', 'Curiosidades': 'curiosidades'}),
 5: dict(tema='La ciudad detenida', fecha='1 de febrero de 2027', alt='Portada de Bitácora del Almirante nº 5: La ciudad detenida',
  carta=['Pompeya no era una ciudad especial. Era una ciudad de provincias, con sus panaderías, sus tabernas y sus elecciones municipales. Por eso es tan valiosa: lo que el Vesubio enterró en un día y medio del año 79 no fue un palacio, sino la vida corriente de diez mil personas, parada a media frase.',
         'Este número de <b>Bitácora del Almirante</b> cuenta aquel día hora a hora, explica por qué un volcán explota en vez de derramarse y sigue a los que volvieron a encontrar la ciudad: un ingeniero de Zaragoza al servicio del futuro Carlos III, un arqueólogo que rellenó de yeso los huecos de la ceniza y los científicos que hoy leen con inteligencia artificial libros que no se pueden abrir. Y la biografía de Plinio el Viejo, el sabio que zarpó hacia el volcán.',
         'La misma historia, contada para los más jóvenes, está en <b>Bitácora del Grumete</b>, la revista hermana con Ammo.'],
  figuras={
   'erupcion': [('b5-erupcion', 'Plinio el Joven y su madre ven la nube con forma de pino desde la terraza de su casa en Miseno, al otro lado del golfo. Ilustración de la Bitácora.', 6),
                ('b5-mapa-golfo', 'El golfo de Nápoles en el año 79: el viento llevó la pómez hacia el sureste, sobre Pompeya y Estabia.', 12)],
   'redescubrimiento': [('b5-alcubierre', 'Roque Joaquín de Alcubierre, en una galería excavada bajo Resina, descubre las pinturas del teatro de Herculano. Ilustración de la Bitácora; no es un retrato.', 2)],
   'volcan': [('b5-corte-volcan', 'Por dentro de una erupción pliniana: la columna, la lluvia de pómez y la nube ardiente. Esquema, no está a escala.', 7)],
   'ceniza': [('b5-molde-fiorelli', 'Los cuatro pasos del método de Giuseppe Fiorelli, de 1863.', 8)],
   'sociedad': [('b5-calle', 'Una calle de Pompeya antes de la erupción: el termopolio, la panadería con su molino y las piedras para cruzar. Ilustración de la Bitácora.', 1)],
   'plinio': [('b5-plinio', 'Plinio el Viejo, al mando de las cuadrirremes de Miseno, se acerca a la costa bajo la lluvia de pómez. Ilustración de la Bitácora; no es un retrato.', 10)]},
  fichas={}, app={},
  ids={'Historia · El día que el monte despertó': 'erupcion', 'Historia · La ciudad que volvió a salir': 'redescubrimiento',
       'Ciencia · Cómo se despierta un volcán': 'volcan', 'Ciencia · Lo que la ceniza guarda': 'ceniza',
       'Sociedad': 'sociedad', 'Biografía': 'plinio', 'El documento': 'documento', 'Mito o realidad': 'mitos', 'Para saber más': 'saber',
       'Efemérides': 'efemerides', 'Curiosidades': 'curiosidades'}),
 6: dict(tema='El año que se vació el mundo', fecha='15 de febrero de 2027', alt='Portada de Bitácora del Almirante nº 6: El año que se vació el mundo',
  carta=['En 1338, junto a un lago de Asia central, alguien grabó en una lápida una sola palabra como causa de la muerte: pestilencia. Diez años después, la misma enfermedad recorría Mallorca, Barcelona y Valencia. En cinco años, la peste negra cruzó Europa, el norte de África y Oriente Próximo y se llevó, según la mayoría de los cálculos, entre un tercio y la mitad de la gente que encontró.',
         'Este número de <b>Bitácora del Almirante</b> sigue su viaje, explica cómo funciona la bacteria y qué huella dejó en nuestros genes, y cuenta cómo cambió el mundo de los supervivientes: los salarios, los pueblos vacíos, los culpables inventados y la invención de la cuarentena. La biografía es la de Guy de Chauliac, el médico del papa que no huyó de Aviñón.',
         'La misma historia, contada para los más jóvenes, sin escenas duras, está en <b>Bitácora del Grumete</b>, la revista hermana con Ammo.'],
  figuras={
   'viaje': [('b6-caravana', 'Una caravana junto al lago Issyk-Kul, en Kirguistán, hacia 1338. En primer plano, las marmotas, el reservorio de la bacteria. Ilustración de la Bitácora.', 1),
             ('b6-galeras', 'Las galeras genovesas entran en el puerto de Mesina en octubre de 1347. Ilustración de la Bitácora.', 5),
             ('b6-mapa-peste', 'El viaje de la peste negra, 1338-1353. Fechas de las primeras noticias en cada lugar.', 7)],
   'despues': [('b6-segadores', 'Tras la peste, los segadores que quedaron pudieron pedir más. Al fondo, casas abandonadas. Ilustración de la Bitácora.', 1)],
   'bacteria': [('b6-ciclo-peste', 'El ciclo de la peste: de los roedores salvajes a las ratas, y de las ratas a las personas.', 4)],
   'sociedad': [('b6-cuarentena', 'Ragusa, 1377: los barcos que llegaban de lugares con peste esperaban aislados frente a la ciudad. Ilustración de la Bitácora.', 7)],
   'chauliac': [('b6-chauliac', 'Guy de Chauliac con el papa Clemente VI entre sus braseros, en Aviñón, en 1348. Ilustración de la Bitácora; no es un retrato.', 4)]},
  fichas={}, app={},
  ids={'Historia · De un lago de Asia a todo el mundo': 'viaje', 'Historia · El mundo que quedó': 'despues',
       'Ciencia · Una bacteria, una pulga y una rata': 'bacteria', 'Ciencia · Lo que la peste dejó en nuestros genes': 'genes',
       'Sociedad': 'sociedad', 'Biografía': 'chauliac', 'El documento': 'documento', 'Mito o realidad': 'mitos', 'Para saber más': 'saber',
       'Efemérides': 'efemerides', 'Curiosidades': 'curiosidades'}),
 7: dict(tema='Un mar que todavía vota', fecha='Marzo de 2027', alt='Portada de Bitácora del Almirante nº 7: Un mar que todavía vota',
  carta=['Si se colorea un mapa de Alabama según lo que vota cada condado, aparece una media luna que cruza el estado de lado a lado. No la trazó ningún político: la trazó un mar que desapareció hace 66 millones de años. Sobre su fondo blanco se formó una tierra negra; en esa tierra se plantó algodón; para el algodón se llevó allí a cientos de miles de personas esclavizadas; y sus nietos tuvieron que cruzar un puente, en 1965, para poder votar.',
         'Este número de <b>Bitácora del Almirante</b> baja capa a capa, del fondo del mar a las urnas: la ciencia de la creta y de la tierra negra, el reino del algodón, la Constitución de 1901 que quitó el voto, la marcha de Selma a Montgomery y la vida de Amelia Boynton, la mujer del puente. La tierra pone el escenario; lo que pasa encima lo deciden las personas.',
         'La misma historia, contada para los más jóvenes, está en <b>Bitácora del Grumete</b>, la revista hermana con Ammo.'],
  figuras={
   'plancton': [('b7-mapa', 'Los 18 condados del Black Belt de Alabama, según la Universidad de Alabama, y el camino de la marcha de 1965 por la carretera 80.', 2)],
   'algodon': [('b7-algodon', 'Una plantación de algodón del Black Belt hacia 1850. Ilustración de la Bitácora.', 2)],
   'ciencia': [('b7-cretacico', 'El mar que cubría Alabama hace unos 80 millones de años: amonites, mosasaurios y una lluvia de conchas diminutas. Ilustración de la Bitácora.', 2),
               ('b7-corte', 'La creta del Grupo Selma, el antiguo fondo del mar, asoma a la superficie en una franja: encima se forma la tierra negra. Esquema sin escala.', 8)],
   'sociedad': [('b7-puente', 'La marcha llega al puente Edmund Pettus, en Selma, el 7 de marzo de 1965. Ilustración de la Bitácora.', 2)],
   'boynton': [('b7-boynton', 'Amelia Boynton en Selma. Ilustración de la Bitácora; no es un retrato fotográfico.', 2)],
   'documento': [('b7-1901', 'La convención constituyente de 1901 en el Capitolio de Montgomery. Ilustración de la Bitácora.', 1)]},
  fichas={}, app={},
  ids={'Historia · De plancton a papeletas': 'plancton', 'Historia · El reino del algodón': 'algodon', 'Ciencia': 'ciencia',
       'Sociedad': 'sociedad', 'Biografía': 'boynton', 'El documento': 'documento', 'Mito o realidad': 'mitos', 'Para saber más': 'saber',
       'Efemérides': 'efemerides', 'Curiosidades': 'curiosidades'}),
 8: dict(tema='Los idus de marzo', fecha='15 de marzo de 2027', alt='Portada de Bitácora del Almirante nº 8: Los idus de marzo',
  carta=['El 15 de marzo del año 44 antes de Cristo, más de sesenta senadores rodearon a Julio César en una sala del teatro de Pompeyo y lo mataron de veintitrés puñaladas. Querían salvar la República. Lo que consiguieron fue lo contrario: trece años de guerras civiles y un imperio que duraría siglos, con el apellido de su víctima convertido en título de emperadores, de káiseres y de zares.',
         'Este número de <b>Bitácora del Almirante</b> cuenta aquella mañana paso a paso y el camino que llevó a ella, del Rubicón a Munda, con buena parte de la historia escrita en Hispania. Explica el calendario de 445 días que todavía usamos con un parche, el cifrado secreto de César, cómo se vivía en la Roma de entonces y la vida de Cleopatra, la última reina de Egipto, contada lejos de la leyenda que escribieron sus enemigos.',
         'La misma historia, contada para los más jóvenes, sin escenas duras, está en <b>Bitácora del Grumete</b>, la revista hermana con Ammo.'],
  figuras={
   'idus': [('b8-curia', 'La sala del complejo de Pompeyo donde se reunió el Senado el 15 de marzo del 44 a. C.: al fondo, la estatua de Pompeyo y la silla dorada de César. Ilustración de la Bitácora.', 9)],
   'rubicon': [('b8-mapa-cesar', 'Julio César, del 69 al 44 a. C.: las Galias, el Rubicón y las batallas de la guerra civil, de Ilerda a Munda.', 2),
               ('b8-rubicon', 'Enero del 49 a. C.: César se detiene a la orilla del Rubicón con su legión. Ilustración de la Bitácora; no es un retrato.', 9)],
   'calendario': [('b8-calendario', 'Un astrónomo en una terraza de Alejandría, con su esfera armilar y el faro al fondo. Ilustración de la Bitácora.', 3),
                  ('b8-calendarios', 'Lo que dura el año en cada calendario, y cuánto se desvía del año real.', 9)],
   'cifrado': [('b8-cifrado', 'La rueda del cifrado César: cada letra del anillo exterior se escribe con la del anillo interior, tres puestos más adelante.', 2)],
   'roma': [('b8-insula', 'Una calle de Roma en el 44 a. C.: ínsulas de ladrillo, una panadería y un puesto de fruta. Ilustración de la Bitácora.', 2)],
   'cleopatra': [('b8-tarso', 'Tarso, en el 41 a. C.: la nave de Cleopatra sube por el río para encontrarse con Marco Antonio. Ilustración de la Bitácora; no es un retrato.', 9)]},
  fichas={}, app={},
  ids={'Historia · Los idus de marzo': 'idus', 'Historia · Del Rubicón a dictador perpetuo': 'rubicon',
       'Ciencia · El año que duró 445 días': 'calendario', 'Ciencia · El cifrado César': 'cifrado',
       'Sociedad': 'roma', 'Biografía': 'cleopatra', 'El documento': 'documento', 'Mito o realidad': 'mitos', 'Para saber más': 'saber',
       'Efemérides': 'efemerides', 'Curiosidades': 'curiosidades'}),
 9: dict(tema='Más rápido, más alto, más fuerte', fecha='29 de marzo de 2027', alt='Portada de Bitácora del Almirante nº 9: Más rápido, más alto, más fuerte',
  carta=['El 10 de abril de 1896, un aguador griego entró solo en el estadio de mármol de Atenas, después de correr cuarenta kilómetros desde Maratón, y sesenta mil personas se pusieron en pie. Los Juegos Olímpicos habían vuelto, mil quinientos años después de apagarse en Olimpia. Desde entonces han sido muchas cosas a la vez: deporte, ciencia, negocio, propaganda y protesta.',
         'Este número de <b>Bitácora del Almirante</b> recorre esa historia: los mil años de Olimpia y su única campeona, la primera maratón, la física que ha llevado los 100 metros de 12 segundos a 9,58, el cuerpo de los campeones y la trampa del dopaje, los boicots de la Guerra Fría y la fiesta de Barcelona 92. La biografía es la de Jesse Owens, que ganó cuatro oros en el Berlín de 1936 y al volver a casa tuvo que subir por el ascensor de servicio.',
         'La misma historia, contada para los más jóvenes, está en <b>Bitácora del Grumete</b>, la revista hermana con Ammo.'],
  figuras={
   'olimpia': [('b9-olimpia', 'Un juez corona con olivo silvestre a un campeón ante el templo de Zeus, en Olimpia, hacia el 450 a. C. Ilustración de la Bitácora.', 2),
               ('b9-cinisca', 'Cinisca de Esparta con sus caballos: la primera mujer campeona olímpica, en el 396 a. C. Ilustración de la Bitácora; no es un retrato.', 11)],
   'fisica': [('b9-cien-metros', 'Los campeones olímpicos de los 100 metros, de Thomas Burke en 1896 a hoy, y el récord del mundo de Usain Bolt.', 3),
              ('b9-altura', 'El salto de espaldas que estrenó Dick Fosbury en México 1968: el cuerpo pasa por encima del listón y el centro de gravedad casi por debajo. Ilustración de la Bitácora.', 8)],
   'politica': [('b9-paises', 'Países participantes en los Juegos de verano entre 1964 y 1996: los huecos son los boicots de la Guerra Fría.', 6),
                ('b9-montjuic', 'Barcelona, 25 de julio de 1992: la flecha encendida cruza el estadio de Montjuïc hacia el pebetero. Ilustración de la Bitácora.', 10)],
   'owens': [('b9-berlin', 'Jesse Owens y Luz Long caminan juntos tras el salto de longitud, en Berlín, en agosto de 1936. Ilustración de la Bitácora; no es un retrato.', 10)]},
  fichas={}, app={},
  ids={'Historia · Mil años en Olimpia': 'olimpia', 'Historia · Atenas, 1896: los Juegos vuelven a casa': 'atenas',
       'Ciencia · La física del récord': 'fisica', 'Ciencia · El cuerpo al límite': 'cuerpo',
       'Sociedad': 'politica', 'Biografía': 'owens', 'El documento': 'documento', 'Mito o realidad': 'mitos', 'Para saber más': 'saber',
       'Efemérides': 'efemerides', 'Curiosidades': 'curiosidades'}),
 10: dict(tema='Más pesado que el aire', fecha='12 de abril de 2027', alt='Portada de Bitácora del Almirante nº 10: Más pesado que el aire',
  carta=['El 17 de diciembre de 1903, en una playa de Carolina del Norte, un aparato de madera y tela voló doce segundos con un hombre tumbado encima. Aquel primer vuelo fue más corto que el ala de un Boeing 747. Sesenta y seis años después, un hombre pisaba la Luna, y hoy las aerolíneas transportan más de cinco mil millones de pasajeros al año.',
         'Este número de <b>Bitácora del Almirante</b> cuenta cómo aprendimos a volar, de los globos de los Montgolfier al Atlántico de Lindbergh; explica por qué vuela un avión, desmontando la explicación más repetida, y cómo se gobierna; descubre la caja negra, que no es negra, y el primer controlador aéreo, que trabajaba con dos banderas; y mide lo que el avión ha hecho con el mundo. La biografía es la de Juan de la Cierva, el ingeniero murciano que inventó en Getafe el autogiro, el abuelo de todos los helicópteros.',
         'La misma historia, contada para los más jóvenes, está en <b>Bitácora del Grumete</b>, la revista hermana con Ammo. Y en el próximo número, la pieza que lo cambió todo: el álabe.'],
  figuras={
   'historia': [('b10-linea', 'De la playa a la estratosfera: los grandes hitos de la aviación entre 1783 y 1969.', 1),
                ('b10-kittyhawk', 'Kitty Hawk, 17 de diciembre de 1903: Orville Wright despega tumbado sobre el ala inferior del Flyer, y Wilbur corre a su lado. Ilustración de la Bitácora.', 6),
                ('b10-lindbergh', 'Mayo de 1927: un pequeño monoplano plateado cruza solo el Atlántico de noche, camino de París. Ilustración de la Bitácora.', 10)],
   'vuela': [('b10-fuerzas', 'Las cuatro fuerzas que actúan sobre un avión en vuelo.', 2),
             ('b10-ala', 'Cómo sostiene un ala: desvía el aire hacia abajo, y el aire la empuja hacia arriba.', 6)],
   'control': [('b10-ejes', 'Los tres giros de un avión y los mandos que los controlan.', 2)],
   'cajanegra': [('b10-banderas', 'San Luis, hacia 1929: Archie League dirige el tráfico de su aeropuerto con dos banderas. Ilustración de la Bitácora.', 6)],
   'mundo': [('b10-jumbo', 'Un Boeing 747 despega al atardecer ante los viajeros de los años setenta. Ilustración de la Bitácora.', 2)],
   'cierva': [('b10-getafe', 'Getafe, enero de 1923: el autogiro C.4 de Juan de la Cierva se levanta sobre la hierba del aeródromo. Ilustración de la Bitácora; no es un retrato.', 7)]},
  fichas={}, app={},
  ids={'Historia': 'historia', 'Ciencia · ¿Por qué vuela un avión?': 'vuela', 'Ciencia · Tres ejes y un ordenador': 'control',
       'Ciencia · Lo que cuenta la caja naranja': 'cajanegra', 'Sociedad': 'mundo', 'Biografía': 'cierva',
       'El documento': 'documento', 'Mito o realidad': 'mitos', 'Para saber más': 'saber',
       'Efemérides': 'efemerides', 'Curiosidades': 'curiosidades'}),
 11: dict(tema='El corazón de fuego', fecha='26 de abril de 2027', alt='Portada de Bitácora del Almirante nº 11: El corazón de fuego',
  carta=['La pieza de la portada cabe en la palma de la mano. Es un álabe de turbina de alta presión, y procede, al parecer, del motor de un caza F-18. Dentro del motor trabajaba en un chorro de gases más caliente que el punto de fusión de su propio metal, girando a miles de vueltas por minuto con una fuerza de varias toneladas tirando de él. Y no se fundía.',
         'Este número de <b>Bitácora del Almirante</b> está dedicado a esa pieza, una de las más difíciles de fabricar del mundo: los motores que fallaban por ella, la fluencia que la va estirando, el horno que la hace crecer como un solo cristal, el aire y la cerámica que la protegen del fuego, y cómo ha pasado de los aviones a las centrales eléctricas y a la carrera de la inteligencia artificial. La biografía es la de Frank Whittle, el cadete al que rechazaron por bajito y que inventó el motor a reacción.',
         'La misma historia, contada para los más jóvenes, con un globo cohete y cristales de azúcar, está en <b>Bitácora del Grumete</b>, la revista hermana con Ammo.'],
  figuras={
   'historia': [('b11-heron', 'Alejandría, siglo I: la esfera de Herón gira empujada por el vapor, la primera turbina de reacción de la historia. Ilustración de la Bitácora.', 1),
                ('b11-turbinia', 'El Turbinia de Charles Parsons pasa a toda velocidad entre los acorazados de la revista naval de 1897. Ilustración de la Bitácora.', 2),
                ('b11-motor', 'Un motor a reacción por dentro: entrada, compresor, cámara de combustión, turbina y tobera.', 5)],
   'fluencia': [('b11-fluencia', 'Las tres etapas de la fluencia: un álabe se diseña para no salir nunca de la segunda.', 5)],
   'monocristal': [('b11-fundicion', 'Una fundición de álabes: un molde de cerámica en forma de árbol sale al rojo vivo del horno al vacío. Ilustración de la Bitácora.', 3),
                   ('b11-generaciones', 'Fundición normal, grano dirigido y monocristal, y el «sacacorchos» que deja pasar un solo grano.', 7)],
   'fuego': [('b11-alabe-partes', 'Un álabe de turbina de alta presión de verdad, el de la portada, con sus partes. Procede, al parecer, del motor de un caza F-18.', 1),
             ('b11-defensas', 'Las tres defensas de un álabe contra el fuego: aire por dentro, película de aire por fuera y piel de cerámica.', 6)],
   'mundo': [('b11-central', 'Una central de ciclo combinado al anochecer: en su corazón, turbinas de gas con álabes primos de los de un avión. Ilustración de la Bitácora.', 2)],
   'whittle': [('b11-cranwell', 'Cranwell, 15 de mayo de 1941: despega el Gloster E.28/39 con el motor de Frank Whittle. Ilustración de la Bitácora; no es un retrato.', 8)]},
  fichas={}, app={},
  ids={'Historia': 'historia', 'Ciencia · La fluencia, el enemigo lento': 'fluencia', 'Ciencia · Cómo nace un álabe': 'monocristal',
       'Ciencia · Un cubito de hielo en el horno': 'fuego', 'Sociedad': 'mundo', 'Biografía': 'whittle',
       'El documento': 'documento', 'Mito o realidad': 'mitos', 'Para saber más': 'saber',
       'Efemérides': 'efemerides', 'Curiosidades': 'curiosidades'}),
}
N = NUMEROS[num]

def md2html(t):
    return subprocess.run(['pandoc', '-f', 'markdown-smart', '-t', 'html', '--wrap=none'], input=t, capture_output=True, text=True, check=True).stdout

texto = ''.join(open(os.path.join(src, f), encoding='utf-8').read() + '\n\n' for f in sorted(os.listdir(src)) if f.endswith('.md'))
texto = re.sub(r'^# .*\n', '', texto, flags=re.M)                       # título general del primer fichero
partes = re.split(r'^## ', texto, flags=re.M)[1:]

MESES = {'enero': 'ene', 'febrero': 'feb', 'marzo': 'mar', 'abril': 'abr', 'mayo': 'may', 'junio': 'jun', 'julio': 'jul',
         'agosto': 'ago', 'septiembre': 'sep', 'octubre': 'oct', 'noviembre': 'nov', 'diciembre': 'dic'}
arts, indice = [], []
for parte in partes:
    cab, cuerpo = parte.split('\n', 1)
    sec, tit = [x.strip() for x in cab.split('·', 1)] if '·' in cab else (cab.strip(), cab.strip())
    aid = N['ids'].get(sec + ' · ' + tit, N['ids'].get(sec, re.sub(r'\W+', '-', sec.lower())))   # (dos artículos de la misma sección: «Sección · Título»)
    sub = ''; m = re.match(r'\s*\*([^*].*?)\*\s*\n', cuerpo)
    if m: sub, cuerpo = m.group(1), cuerpo[m.end():]
    ent = ''; m = re.match(r'\s*\*\*(.+?)\*\*\s*\n', cuerpo, re.S)
    if m and sec not in ('Efemérides',): ent, cuerpo = m.group(1), cuerpo[m.end():]
    cuerpo = cuerpo.strip().rstrip('-').strip()
    if sec == 'Efemérides':
        filas = ''
        for m in re.finditer(r'\*\*(\d+) de (\w+) del? (\d+(?: a\. C\.)?) · (.+?)\.\*\*\s*(.+?)(?=\n\n|\Z)', cuerpo, re.S):
            d, mes, y, t, x = m.groups(); x = x.strip()
            f = re.search(r'\s*\*\(Ficha: (.+?)\.\)\*', x); enl = ''
            if f:
                x = x[:f.start()] + x[f.end():]; fid = N['fichas'].get(f.group(1))
                if fid: enl = f' <a class="fic" href="../../#/f/{fid}">Ver ficha →</a>'
            xh = md2html(x).strip()[3:-4]
            filas += f'<div class="d">{d} {MESES[mes]}<small>{y}</small></div><div class="t"><h3>{html.escape(t)}</h3><p>{xh}{enl}</p></div>'
        intro = md2html(cuerpo.split('**', 1)[0]).strip()
        intro = re.sub(r'\s*\(Las mismas fechas[^)]*\)', '', intro)
        cuerpo_h = intro + f'<div class="efe">{filas}</div>'
    elif sec == 'Curiosidades':
        cards = ''
        for i, m in enumerate(re.finditer(r'\*\*(.+?)\*\*\s*(.+?)(?=\n\n|\Z)', cuerpo, re.S)):
            cards += f'<div class="c{" az" if i % 3 == 1 else ""}"><h3>{html.escape(m.group(1).rstrip("."))}</h3>{md2html(m.group(2).strip())}</div>'
        cuerpo_h = f'<div class="cur">{cards}</div>'
    else:
        cuerpo_h = md2html(cuerpo)
    # citas y fuentes
    cuerpo_h = re.sub(r'<blockquote>\s*<p>(.*?)</p>\s*</blockquote>', r'<div class="cita">\1</div>', cuerpo_h, flags=re.S)
    cuerpo_h = re.sub(r'<hr\s*/?>\s*<p><em>(.*?)</em></p>', r'<p class="fuentes">\1</p>', cuerpo_h, flags=re.S)
    cuerpo_h = re.sub(r'<hr\s*/?>\s*<p><strong>(.*?)</strong></p>(.*)$', r'<div class="carta caja"><h3>\1</h3>\2</div>', cuerpo_h, flags=re.S)   # caja final tras «---» (desde el nº 4)
    cuerpo_h = cuerpo_h.replace('<h3', '<h2').replace('</h3>', '</h2>') if sec not in ('Efemérides', 'Curiosidades') else cuerpo_h
    if sec == 'Mito o realidad':
        cuerpo_h = re.sub(r'<p><strong>(.*?)</strong>\s*<em>(.*?)\.?</em>\.?', r'<div class="mito"><h3>\1</h3><span class="ver">\2</span><p>', cuerpo_h)
        cuerpo_h = re.sub(r'(<div class="mito">.*?</p>)', r'\1</div>', cuerpo_h, flags=re.S)
    if sec == 'Para saber más':
        for k, fid in N['app'].items():
            cuerpo_h = cuerpo_h.replace('Ficha ' + k, f'<a href="../../#/f/{fid}">Ficha {k} →</a>')
        cuerpo_h = re.sub(r'<p><strong>(.*?)</strong></p>', r'<h2>\1</h2>', cuerpo_h)
    # ilustraciones: tras el párrafo n-ésimo del artículo
    figs = N['figuras'].get(aid, [])
    if figs:
        trozos = re.split(r'(?<=</p>)', cuerpo_h); cuenta = 0; out = ''
        pos = {n: (f, c) for f, c, n in figs}
        for tz in trozos:
            out += tz
            if tz.endswith('</p>'):
                cuenta += 1
                if cuenta in pos:
                    f, c = pos.pop(cuenta)
                    shutil.copy(os.path.join(gru, 'img', f + '.webp'), os.path.join(dst, 'img', f + '.webp'))
                    out += f'<figure><img src="img/{f}.webp" alt="" loading="lazy"><figcaption>{html.escape(c)}</figcaption></figure>'
        cuerpo_h = out
    a = f'<article id="{aid}"><div class="sec">{html.escape(sec)}</div><h1>{html.escape(tit)}</h1>'
    if sub: a += f'<p class="subt">{html.escape(sub)}</p>'
    if ent: a += f'<p class="ent">{html.escape(ent)}</p>'
    a += cuerpo_h + '<a class="arriba" href="#indice">↑ Índice</a></article>'
    arts.append(a); indice.append(f'<li><a href="#{aid}"><small>{html.escape(sec)}</small>{html.escape(tit)}</a></li>')

# glosario de la Grumete: mismo bloque, y se marca la primera aparición de cada término por artículo
gl_ini = G.index('<!--GL-INI-->'); gl_fin = G.index('<!--GL-FIN-->') + len('<!--GL-FIN-->'); GLB = G[gl_ini:gl_fin]
i = GLB.index('const GL=') + len('const GL='); GL, _ = json.JSONDecoder().raw_decode(GLB, i)
def marca(a):
    for n, (t, *_r) in sorted(enumerate(GL), key=lambda x: -len(x[1][0])):
        m = re.search(r'(?<![\wáéíóúñ>])(' + re.escape(t) + r')(?![\wáéíóúñ])(?![^<]*>)', a)
        if m and not re.search(r'<(h1|h2|h3|a|figcaption)[^>]*>[^<]*$', a[:m.start()]):
            a = a[:m.start()] + f'<span class="gl" data-g="{n}">{m.group(1)}</span>' + a[m.end():]
    return a
arts = [marca(a) for a in arts]

estilo = re.search(r'<style>(.*?)</style>', G, re.S).group(1)
estilo = estilo.replace('--azul:#12324a', '--azul:#0f2236').replace('--oro:#b8860b', '--oro:#9c7a1c')
estilo = re.sub(r'\bFredoka\b', "'Playfair Display'", estilo).replace('Nunito,system-ui,sans-serif', "Lora,Georgia,serif")
estilo += ('\n.subt{font:italic 17px/1.4 Lora,Georgia,serif;color:#6b5a3e;margin:-6px 0 10px}'
           '.ent{font-weight:600}.fuentes{font-size:13px;color:#6b5a3e;border-top:1px solid #d9c6a0;padding-top:10px;margin-top:22px}'
           'article h2{font-size:21px}.carta{background:#fff;border:1px solid #e3d6bd;border-radius:6px;padding:16px 18px;margin:10px 0 18px}'
           '.carta h3{font:700 20px "Playfair Display",Georgia,serif;color:var(--azul);margin:0 0 6px}.carta p{margin:0 0 10px;font-size:16px;line-height:1.6}'
           '.mito{border-left:4px solid var(--oro);padding:2px 0 2px 14px;margin:16px 0}.mito h3{font:700 18px/1.3 "Playfair Display",Georgia,serif;color:var(--azul);margin:0}'
           '.mito .ver{display:inline-block;font:700 12px Lora,serif;letter-spacing:1.5px;text-transform:uppercase;color:#fff;background:var(--oro);padding:1px 8px;border-radius:3px;margin:4px 0}'
           '.mito p{margin:4px 0 0}.cur .c h3{font-size:17px}#saber ul{padding-left:20px}#saber li{margin:6px 0}#saber a{color:var(--azul);font-weight:700}'
           'article table{border-collapse:collapse;margin:12px 0;font-size:15px}article th,article td{border-bottom:1px solid #e3d6bd;padding:5px 10px;text-align:left}article th{color:var(--azul)}'
           '.cita{font:italic 18px/1.55 Lora,Georgia,serif}body.libro .efe .t,body.libro .efe .d{break-inside:auto}')
fuentes = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,600;0,700;1,400&family=Playfair+Display:wght@700;800&display=swap" rel="stylesheet">'
tit = f'Bitácora del Almirante nº {num} · {N["tema"]}'
pagina = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{tit}</title>
<meta name="description" content="La revista de Historia Total para adultos: {N["tema"]}."><meta property="og:title" content="{tit}"><meta property="og:image" content="https://historiatotal.es/biblioteca/{slug}/img/portada.webp">
{fuentes}<style>{estilo}</style></head><body>
<div class="barra"><a href="../../#/biblioteca">‹<span class="bt"> Biblioteca</span></a><span>ALMIRANTE · nº {num}</span><span class="desc"><a href="{slug}.epub" download onclick="cuenta('epub')">EPUB ⬇</a> <a href="{slug}.pdf" download onclick="cuenta('pdf')">PDF ⬇</a></span></div>
<main><header class="port"><img src="img/portada.webp" alt="{N["alt"]}"></header><section id="indice" class="ind"><div class="carta"><h3>Carta del almirante</h3>{"".join(f"<p>{p}</p>" for p in N["carta"])}</div><h2 class="it">En este número</h2><ol>{"".join(indice)}</ol></section>
{"".join(arts)}
<footer class="fin"><h2>Hasta el próximo número</h2><p><b>Bitácora del Almirante</b> es la revista de Historia Total para adultos. Cada quince días, un viaje distinto por la historia, también en versión para jóvenes en <b>Bitácora del Grumete</b>.</p><p><a class="btn" href="../../#/biblioteca">Volver a la Biblioteca</a></p></footer></main>
<script>function cuenta(q){{try{{if(navigator.webdriver||!/historiatotal\\.es$/.test(location.hostname))return;fetch('../../api/visita.php',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify({{k:'b:{slug}-'+q}}),keepalive:true}}).catch(()=>{{}})}}catch(e){{}}}}cuenta('web');</script>
{GLB}
</body></html>'''
open(os.path.join(dst, 'index.html'), 'w', encoding='utf-8').write(pagina)
print(slug, ':', len(arts), 'artículos,', len(re.sub('<[^>]+>', ' ', pagina).split()), 'palabras en la página,',
      pagina.count('class="gl"'), 'términos del glosario,', pagina.count('<figure>'), 'ilustraciones')
