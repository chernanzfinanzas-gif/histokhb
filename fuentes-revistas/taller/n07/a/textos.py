import sys;sys.path.insert(0,'/home/claude/rev/com');from deMD import art
S='/home/claude/histokhb/fuentes-revistas/almirante-07/';I=' *Ilustración de la Bitácora.*'
fig=lambda n,c:f'[[fig {n}|{c}{I}|ancha]]'
T='''@@carta
Hay mapas que no entiende ni quien los hizo. El de los votos de Alabama es uno. Casi todo el estado es de un color y, en medio, cruza una media luna del otro.

Uno mira la carretera, el río, los límites de los condados, y nada explica esa curva. Para encontrarla hay que cavar. Está debajo: es el fondo de un mar en el que nadaban reptiles de diez metros.

Entre aquel mar y las urnas hay algodón, personas vendidas, una Constitución escrita para quitar derechos y un puente. De eso va este número. Con una advertencia, que repetiremos: la roca explica dónde pasaron las cosas. De que pasaran no tiene la culpa ninguna roca.

'''
T+=art(S+'01-plancton.md','plancton|bajo Alabama|6 capas|Historia|De plancton a papeletas|Un mar que desapareció hace 66 millones de años dibuja un mapa electoral',
 lead='Coja un mapa de Alabama y pinte cada condado del color del partido que ganó en 2020. Trece salen distintos a los demás. Uno es el de Birmingham, la ciudad más poblada de su zona.\n\nLos otros doce están en fila y hacen una curva.',
 quita=['*(','| Capa','Pocas veces se ve'],
 titulos={'El pasado no se va: se queda debajo':'Lo de abajo es más viejo','Primera capa · Un mar':'1. Un mar','Segunda capa · Una tierra negra':'2. Una tierra negra','Tercera capa · El algodón y la esclavitud':'3. El algodón','Cuarta capa · La gente':'4. La gente','Quinta capa · El voto':'5. El voto','Sexta capa · El mapa de hoy':'6. Las líneas','Lo que enseña esta historia':'La roca no votó a nadie'},
 tras={'Los geólogos leen el paisaje':'[[vivo capas|fija-capas|Seis capas, una encima de otra. Arrastra la barra. La orilla del mar y la franja de creta están dibujadas de forma aproximada; los condados azules son los trece en los que ganó el Partido Demócrata en las presidenciales de 2020.|Alabama por condados en las presidenciales de 2020. La línea de puntos es, más o menos, la franja de creta del mar cretácico. En la edición web se ven las seis capas.]]','**Pero que heredar':'>> La geología explica dónde pasaron las cosas, no por qué se decidieron así.'})
T=T.replace(' La geología explica dónde pasaron las cosas, no por qué se decidieron así.\n\n>>','\n\n>>')
T+='\n'+art(S+'02-algodon.md','algodon|1814-1865|1.000.000|Historia|El reino del algodón|Una máquina pequeña, unas fábricas al otro lado del océano y un millón de personas arrancadas de su casa',
 lead='En 1808 Estados Unidos dejó de traer esclavos de África. A partir de entonces, los plantadores del algodón los compraron dentro del país.\n\nEn medio siglo, cerca de un millón de personas fueron llevadas hacia el sur, a pie, en barco o en tren. En inglés queda una expresión de aquello: *sold down the river*, «vendido río abajo». Quiere decir traicionado.',
 quita=['*('],titulos={'Una máquina de quitar semillas':'Quitar las semillas','La segunda travesía':'La segunda travesía','La riqueza':'Diez condados','De la riqueza a la secesión':'Cañones en Selma'},
 tras={'Faltaban los brazos':fig('b7-algodon','Un barco de vapor carga algodón en un río del Black Belt, hacia 1850. Detrás, la creta blanca.')})
T+='\n'+art(S+'03-mar.md','mar|Cretácico superior|80 millones|Ciencia|El mar que hizo la tierra|Algas más pequeñas que una mota de polvo fabricaron el suelo más fértil del sur',
 lead='En algunas orillas de los ríos de Alabama hay paredes blancas que se rayan con la uña. Con un trozo se puede escribir en una pizarra.\n\nEsa tiza está hecha de esqueletos. En una raya caben millones.',
titulos={'La creta, piso a piso':'Cuatro pisos de creta','Por qué la pradera está en un valle':'Un valle de roca blanda','Lo que había antes del algodón':'Antes del algodón','La arcilla que guarda el agua':'Peces donde hubo algodón','La excepción que lo explica todo':'La excepción'},
 tras={'Era un mar templado':fig('b7-cretacico','El mar de Alabama hace ochenta millones de años, con un mosasaurio.'),'1. **La lluvia disuelve':'[[vivo corte|fija-corte|El mismo sitio, cortado como una tarta, durante ochenta millones de años. Es un esquema: las capas están exageradas para que se vean.|La creta es blanda y se ha gastado: por eso el Black Belt está en un valle. En la edición web se ve cómo se formó, paso a paso.]]'})
T+='\n'+art(S+'04-87-km.md','km87|Selma, 7 de marzo de 1965|87 km|Sociedad|87 kilómetros por un voto|De la Constitución de 1901 al mapa electoral de 2026',
 lead='«Tienen dos minutos para dispersarse.» No llegaron a pasar.\n\nAl otro lado del puente había seiscientas personas vestidas de domingo, y una niña de nueve años. Querían caminar hasta la capital del estado para pedir algo que su Constitución les reconocía desde hacía noventa y cinco: votar.',
 titulos={'Un derecho en papel':'Un derecho en el papel','Selma, invierno de 1965':'Dos días al mes','Del 21 al 25 de marzo':'Por la carretera 80','Sesenta años después':'La discusión sigue'},
 tras={'Sesenta años después, la situación':'[[vivo barreras|fija-barreras|Cien vecinos de Selma intentan inscribirse para votar en 1964. Pulsa y mira cuántos quedan. El resultado, dos de cada cien, es el real. Cuántos caían en cada barrera no lo apuntó nadie: ese reparto es nuestro.|De cada cien vecinos negros de Selma en edad de votar, solo dos estaban inscritos. En la edición web se ve barrera a barrera.]]','Les dieron dos minutos':fig('b7-puente','El puente Edmund Pettus, el 7 de marzo de 1965.')})
T+='\n'+art(S+'05-boynton.md','boynton|Selma, 1911-2015|104 años|Biografía|Amelia Boynton, la mujer del puente|Llevaba treinta años llamando a puertas cuando salió en la foto',
 lead='En la foto está tendida en el asfalto, con el abrigo puesto, y alguien intenta levantarla. Dio la vuelta al mundo. Casi nadie supo su nombre.\n\nCincuenta años después volvió a cruzar aquel puente. Iba en silla de ruedas y la llevaba de la mano el presidente de Estados Unidos.',
 titulos={'La agente del condado':'De granja en granja','Después':'La vida siguió','2015: el puente otra vez':'El puente, otra vez','Por qué importa':'Treinta años sin fotos'},
 tras={'Los Boynton llegaron a una conclusión':fig('b7-boynton','Amelia Boynton en una calle de Selma. Al fondo, el puente.')})
T+='''
@@art documento|documento|Montgomery, 22 de mayo de 1901|El documento|«Establecer la supremacía blanca en este Estado»|John B. Knox, discurso de apertura de la Convención Constituyente de Alabama. Traducción de la Bitácora
Ciento cincuenta y cinco delegados, todos hombres y todos blancos. Acaban de elegir presidente a un abogado, John B. Knox. Se levanta y dice para qué han venido.

:: ¿Y qué es lo que queremos hacer? Pues, dentro de los límites que impone la Constitución federal, establecer la supremacía blanca en este Estado.

[[fig b7-1901|La convención de 1901 en el Capitolio de Montgomery. *Ilustración de la Bitácora.*|ancha]]

Tenían un problema: la Constitución de Estados Unidos prohibía negar el voto por la raza. Así que escribieron normas que parecían iguales para todos. Un impuesto para votar, que se acumulaba. Un examen que ponía y corregía un funcionario. Requisitos de trabajo y de propiedad. Y una puerta de atrás para los veteranos y sus descendientes, casi todos blancos.

**Lo que dice y lo que calla.** Habla de «pureza del voto» y de acabar con las trampas electorales. No dice que muchas de esas trampas las hacían los mismos que ahora pedían el cambio.

**Cuánto duró.** Más de un siglo. Los tribunales anularon sus artículos racistas, pero las palabras siguieron en el texto hasta que los votantes de Alabama las quitaron en 2022.

**Cómo leerlo.** Las actas completas están digitalizadas en el archivo del estado de Alabama.

@@mitos
Cinco cosas que se dicen
El Black Belt se llama así por la gente|Al revés|Primero fue el color de la tierra. El otro sentido vino después, cuando se llenó de población negra.
Lincoln liberó a los esclavos en 1863|Matizable|La Proclamación solo valía en los estados rebeldes, donde no mandaba. La esclavitud acabó en 1865, con la Decimotercera Enmienda.
La guerra fue por los derechos de los estados|Falso|Varios estados del sur explicaron por escrito por qué se iban. La esclavitud era el motivo principal.
Los demócratas siempre tuvieron el voto negro|Falso|En el sur fue al revés durante casi un siglo. Los primeros congresistas negros eran republicanos.
Los niños no participaron|Falso|Sheyann Webb tenía nueve años. Dejó una nota a sus padres y se fue a la marcha.

@@curios
Alabama, en pequeño
1919|Un monumento a una plaga|Enterprise le hizo una estatua al picudo, el escarabajo que arruinó el algodón. Con los cacahuetes les fue mejor.
140|Años de Selma a Selma|Los que van del primer congresista negro de Alabama, Benjamin Turner, a la primera congresista, Terri Sewell. Los dos, de Selma.
11.000|Inscritos en un año|En 1965 había en Selma unos trescientos votantes negros. En marzo de 1966, once mil.
20 m|Una ballena oficial|El fósil del estado es *Basilosaurus*. Nadó por allí treinta millones de años después de la creta.
Hale|La capital del bagre|El condado vende más de un tercio de los peces de estanque de Alabama. La arcilla no deja escapar el agua.
Pettus|Un nombre incómodo|El puente se llama como un general confederado al que muchos historiadores señalan como jefe del Ku Klux Klan.

@@efem
Estos quince días en la historia|Del 1 al 14 de marzo
1 mar|1872|El primer parque nacional|Yellowstone. España tardaría cuarenta y seis años en tener los suyos: Covadonga y Ordesa.
2 mar|1807|Se prohíbe traer esclavos|Estados Unidos cierra el comercio desde África. El de dentro no hizo más que crecer.
3 mar|1861|Rusia libera a sus siervos|Más de veinte millones. Tuvieron que pagar la tierra a plazos.
6 mar|1857|Dred Scott|Pidió su libertad al Tribunal Supremo. Le contestaron que no era ciudadano.
7 mar|1965|Domingo Sangriento|En Selma. Lo cuenta este número.
10 mar|1876|«Señor Watson, venga aquí»|Primera frase por teléfono. Watson fue.
12 mar|1930|Gandhi echa a andar|385 kilómetros para coger un puñado de sal.
14 mar|1879|Nace Einstein|En Ulm. Tardó en hablar.

@@saber
Para seguir cavando
*Up from Slavery*|Booker T. Washington. De niño esclavo a fundador de Tuskegee, contado por él.
*Selma, Lord, Selma*|Sheyann Webb y Rachel West Nelson. La marcha, vista con ocho y nueve años.
*The Warmth of Other Suns*|Isabel Wilkerson. Tres vidas para contar cómo seis millones de personas dejaron el sur.
*Selma*|Ava DuVernay, 2014. Película. De enero a la llegada a Montgomery.
'''
open('/home/claude/rev/n07/a/textos.md','w').write(T)
