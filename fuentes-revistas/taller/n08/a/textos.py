import sys;sys.path.insert(0,'/home/claude/rev/com');from deMD import art
S='/home/claude/histokhb/fuentes-revistas/almirante-08/';I=' *Ilustración de la Bitácora.*'
fig=lambda n,c:f'[[fig {n}|{c}{I}|ancha]]'
T='''@@carta
El 15 de marzo del año 44 antes de Cristo, Julio César entró en una reunión con un papel en la mano. Decía que lo iban a matar, y quién. Se lo habían dado por la calle. No lo leyó.

Todos hemos hecho eso con un correo.

Este número cuenta aquel día y cómo se llegó a él: el río, las batallas (dos de ellas en Hispania), la reina de Egipto. Pero la mitad de lo que hizo César que hoy nos sigue importando no tiene nada que ver con puñales. Tiene que ver con el mes de julio, con el 29 de febrero y con una manera de esconder mensajes que cualquier niño puede usar esta tarde.

'''
T+=art(S+'01-idus.md','idus|Roma, 15 de marzo del 44 a. C.|23|Historia|Los idus de marzo|Más de sesenta conjurados, un aviso sin leer y una República que no volvió',
 lead='Trescientos años de costumbre obligaban a los senadores a entrar desarmados. Aquella mañana, más de veinte llevaban un puñal bajo la toga o en la caja de los papeles.\\n\\nLa sesión empezó tarde. El hombre al que esperaban había mandado decir que no iba.'.replace('\\n','\n'),
 titulos={'El hombre más poderoso del mundo':'Dictador para siempre','Los avisos':'Un mal sueño','La mañana del 15':'La silla dorada','La República que no volvió':'Lo contrario de lo que querían'},
 tras={'Aquel día, el Senado no se reunía':fig('b8-curia','La sala donde se reunió el Senado aquel día, con la silla de César y la estatua de Pompeyo.'),'Los conjurados no tenían plan':'>> Tenían un plan para matarlo. No tenían ninguno para el día siguiente.'})
T=T.replace('Trescientos años de costumbre obligaban a los senadores a entrar desarmados. Aquella mañana, más de veinte','Al Senado no se entraba armado. Aquella mañana, más de veinte senadores')
T+='\n[Julio César, en la app](../../#/f/ant4-14) y [Augusto, el heredero](../../#/f/ant5-8)\n'
T+='\n'+art(S+'02-rubicon.md','rubicon|enero del 49 a. C.|5 años|Historia|Del Rubicón a Munda|Una guerra civil librada en tres continentes y la última batalla de César, en Andalucía',
 lead='Con treinta y un años, en Cádiz, César vio una estatua de Alejandro Magno y se echó a llorar. A esa edad, dijo, Alejandro ya había conquistado el mundo. Él era un funcionario que revisaba cuentas.\n\nVeinte años después llegó con una legión a la orilla de un río pequeño y frío. No se podía cruzar. Lo cruzó.',
 titulos={'La suerte está echada':'Un río pequeño y frío','Ilerda: la guerra se decide en Lérida':'La guerra pasa por Lérida','Farsalia, Egipto, Zela':'Veni, vidi, vici'},
 tras={'En enero del 49':fig('b8-rubicon','César, a la orilla del Rubicón, en enero del 49 antes de Cristo.'),'Después fue a buscar a Pompeyo':'[[vivo campanas|fija-campanas|Cinco años de guerra civil. Arrastra la barra y sigue el estandarte. Los caminos son aproximados; las fechas, las de los historiadores.|La guerra civil de César, del Rubicón a Munda. En la edición web se sigue paso a paso.]]'})
T+='\n'+art(S+'03-calendario.md','calendario|46 a. C.|445 días|Ciencia|El año que duró 445 días|Un astrónomo de Alejandría, un dictador con prisa y el calendario que todavía usamos',
 lead='Imagine que en su calendario pone 1 de julio y en la calle florecen los almendros. Eso les pasaba a los romanos. La fiesta de la siega caía cuando el trigo aún estaba verde.\n\nPara arreglarlo, César hizo que un año durase quince meses.',
 titulos={'Un calendario que se iba a la deriva':'A la deriva','Los meses de dos hombres':'Julio y agosto','Once minutos de más':'Once minutos'},
 tras={'En las guerras civiles, con César':'[[vivo deriva|fija-deriva|Arriba, las estaciones de verdad. Abajo, lo que decía el calendario romano. Mira dónde cae la siega. El desajuste está redondeado a noventa días.|Hacia el 46 antes de Cristo el calendario romano iba unos noventa días por delante del Sol. En la edición web se ve cómo se torció y cómo se arregló.]]','La propuesta fue sencilla':fig('b8-calendario','Un astrónomo griego en Alejandría, con el faro al fondo.')})
T+='\n'+art(S+'04-cifrado.md','cifrado|cartas de César|3 letras|Ciencia|YHQL, YLGL, YLFL|El método más famoso para esconder un mensaje lo rompería hoy un niño',
 lead='YHQL, YLGL, YLFL. Cambie cada letra por la que va tres puestos antes y lea.\n\nDos mil años después, el mismo truco se enseña el primer día de cualquier curso de criptografía. Sirve sobre todo para aprender cómo se rompe.',
 titulos={'Lo que cuenta Suetonio':'La D por la A','Por qué funcionaba':'Bastaba con eso','Cómo se rompe':'Cómo romperlo en un minuto','Del César a la máquina Enigma':'Hasta la Enigma'},
 tras={'Es decir: cada letra':'[[vivo rueda|fija-rueda|Escribe un mensaje y gira la rueda. Con tres puestos tienes el cifrado de César. Para leer uno que te manden, gira al revés.|La rueda del cifrado César. Fuera, la letra del mensaje; dentro, la que se escribe. En la edición web se puede escribir un mensaje propio.]]'})
T+='''
:: ORV LGXV GH PDUCR

El mensaje está cifrado con tres puestos, en el alfabeto de veintiséis letras, sin la eñe. Es el título de esta revista.
'''
T+='\n'+art(S+'05-roma.md','roma|una calle cualquiera|6 pisos|Sociedad|Vivir en Roma en el año 44|Pisos que se caían, trigo gratis y la cara de un vivo en las monedas',
 lead='En Roma, el piso más caro era el de abajo. Cuanto más arriba, más pobre: más escaleras con el cántaro al hombro y menos posibilidades de salir si había fuego.\n\nY había fuego casi todas las noches.',
 titulos={'La ínsula: vivir en un bloque':'De alquiler y sin agua','Las noticias del día':'El primer periódico'},
 tras={'Los ricos vivían en la':fig('b8-insula','Una calle de Roma, con una panadería a la izquierda y las ínsulas encima.'),'Dos años después, Bruto':'[[fig fija-moneda|El denario de los idus: dos puñales, un gorro de liberto y la fecha, EID MAR. *Reconstrucción de la Bitácora.*|ancha]]'})
T+='\n'+art(S+'06-cleopatra.md','cleopatra|Alejandría, 69-30 a. C.|21 años|Biografía|Cleopatra, la última reina|Griega, políglota y peligrosa para Roma. Su leyenda la escribieron los que ganaron',
 lead='Para llegar hasta César sin que la mataran los hombres de su hermano, Cleopatra se metió en un saco de ropa de cama y un siciliano la cargó al hombro hasta el palacio. No fue en una alfombra. Tenía veintiún años.\n\nReinó otros tantos. De todos ellos se suele contar solo con quién durmió.',
 titulos={'Reina a los dieciocho':'Un saco de ropa de cama','Accio y Alejandría':'Accio'},
 tras={'En el 41 antes de Cristo':fig('b8-tarso','Cleopatra llega a Tarso, en el 41 antes de Cristo, para reunirse con Marco Antonio.')})
T+='''
@@art documento|documento|Suetonio, hacia el año 120|El documento|«Sin decir una palabra»|Suetonio, *Vida del divino Julio*, 81-82. Traducción de la Bitácora
Suetonio trabajó en los archivos del emperador Adriano y escribió unos ciento sesenta años después. Su relato es el más detallado que queda.

:: Su mujer, Calpurnia, soñó que se derrumbaba el tejado de la casa y que su marido moría en sus brazos. Por todo eso, y porque no se encontraba bien, dudó mucho tiempo si quedarse.
:: Por el camino, alguien le dio una nota que revelaba la conjura, y la juntó con los demás papeles que llevaba en la mano izquierda, como si fuera a leerla después.
:: Y así fue apuñalado veintitrés veces, sin decir una palabra: solo soltó un gemido al recibir el primer golpe. Aunque algunos cuentan que, cuando vio venir a Marco Bruto, le dijo en griego: «¿Tú también, hijo?».
:: Quedó allí muerto durante un rato, cuando todos huyeron, hasta que tres esclavos lo llevaron a su casa en una litera, con un brazo colgando.

**Lo que dice y lo que calla.** Murió callado. Lo de «tú también» lo pone en boca de «algunos», y en griego. La frase en latín, *Et tu, Brute?*, no está en ningún autor antiguo. La hizo famosa Shakespeare en 1599.

**Cómo leerlo.** La vida de César se lee en una tarde. Está llena de detalles pequeños: la calvicie, las manías, las cartas en clave.

@@mitos
Cuatro cosas que se dicen de César
Murió diciendo «¿Tú también, Bruto?»|Leyenda|Suetonio dice que murió en silencio.
La cesárea se llama así porque nació por cesárea|Falso|Su madre vivió hasta que él tenía cuarenta y seis años. Entonces esa operación no se sobrevivía. La palabra viene, seguramente, de *caedere*, cortar.
Fue el primer emperador|Falso|Fue dictador. El primero fue su heredero, Augusto, en el 27 antes de Cristo. Él puso el nombre: de César salen *káiser* y *zar*.
Cleopatra era egipcia y bellísima|A medias|Era reina de Egipto, de familia macedonia. Plutarco dice que no deslumbraba, y que lo que atrapaba era su conversación.

@@curios
César, en pequeño
Laurel|La corona del calvo|De todos los honores, el que más le gustó fue poder llevar siempre corona. Le tapaba la calva.
50|Talentos de rescate|Unos piratas pidieron veinte por él. Se ofendió: valía cincuenta. Luego volvió a por ellos.
4|Cartas a la vez|Las que dictaba, según Plinio. Si no tenía otra cosa que hacer, siete.
2.500|Años hasta las pirámides|Cleopatra vivió más cerca de nosotros que de la Gran Pirámide.
Neroneus|El abril de Nerón|Quiso ponerle su nombre, como julio y agosto. No le duró.
400|Leones en una fiesta|Los de las cacerías de sus triunfos, en el 46, según Suetonio.

@@efem
Estos quince días en la historia|Del 15 al 28 de marzo
15 mar|44 a. C.|Matan a César|Lo cuenta este número.
16 mar|1926|El cohete de las coles|Robert Goddard lanza el primero de combustible líquido. Vuela dos segundos y medio y cae en un huerto.
17 mar|45 a. C.|La batalla de Munda|La última de César. Aún no se sabe dónde fue.
18 mar|1965|Leónov sale fuera|Primer paseo espacial. El traje se hinchó y casi no puede volver a entrar.
19 mar|1812|La Pepa|La primera Constitución española, en Cádiz y bajo las bombas francesas.
22 mar|1895|La primera película|Los obreros de los Lumière salen de la fábrica. Cuarenta y cinco segundos.
24 mar|1882|El bacilo de Koch|Era la causa de una de cada siete muertes.
25 mar|1957|Los Tratados de Roma|Seis países. De ahí viene la Unión Europea.
26 mar|1827|Muere Beethoven|Llevaba años sin oír su música.

@@saber
Para seguir leyendo
*Vidas de los doce césares*|Suetonio. Cotilleos de primera, con archivo detrás.
*César*|Adrian Goldsworthy. La biografía moderna, por un historiador militar.
*Cleopatra*|Stacy Schiff. Separa lo que se sabe de lo que inventaron los romanos.
*SPQR*|Mary Beard. Mil años de Roma en un tomo.
'''
open('/home/claude/rev/n08/a/textos.md','w').write(T)
