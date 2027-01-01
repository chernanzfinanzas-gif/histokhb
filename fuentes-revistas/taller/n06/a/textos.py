import sys;sys.path.insert(0,'/home/claude/rev/com');from deMD import art
S='/home/claude/histokhb/fuentes-revistas/almirante-06/';I=' *Ilustración de la Bitácora.*'
fig=lambda n,c:f'[[fig {n}|{c}{I}|ancha]]'
T='''@@carta
En Siena, en la primavera de 1348, un cronista dejó de contar lo que pasaba en la ciudad y escribió una línea sobre su casa: había enterrado con sus propias manos a cinco hijos.

Después siguió con la crónica.

Este número va de aquellos cinco años en los que Europa perdió entre un tercio y la mitad de su gente. Cuenta por dónde vino la enfermedad y qué era, quién echó a correr y quién se quedó. Y cuenta algo que no esperábamos al empezar a prepararlo: que los que sobrevivieron comieron mejor que sus abuelos, y que una pequeña ciudad de mercaderes, sin saber lo que era un microbio, inventó la manera de pararlo.

'''
T+=art(S+'01-viaje.md','viaje|1338, lago Issyk-Kul|5 años|Historia|De un lago de Asia a todo el mundo|Cómo una bacteria de las montañas de Kirguistán llegó a Mesina, a Barcelona y a Gibraltar',
 lead='En un cementerio cristiano al pie de las montañas de Kirguistán hay lápidas de 1338 con una causa de muerte escrita: *mawtānā*. Es siríaco y quiere decir pestilencia.\n\nNueve años después, en el puerto siciliano de Mesina, atracaron doce galeras genovesas. A bordo venía lo mismo.',
 titulos={'Las lápidas del lago Issyk-Kul':'Demasiadas lápidas','Caffa, 1346':'Un puerto sitiado','¿Cuántos murieron?':'La pregunta más difícil','No se fue':'No se marchó'},
 tras={'Asia central estaba entonces':fig('b6-caravana','Una caravana junto al lago Issyk-Kul. En las laderas, las marmotas.'),'En la primavera de 1347':fig('b6-galeras','Las galeras genovesas llegan a Mesina, en octubre de 1347.'),'Avanzaba a la velocidad':'[[vivo viaje|fija-viaje|Arrastra la barra y mira cómo se apagan las luces. Cada una es un pueblo o una ciudad. Las fechas de las ciudades son las de los documentos; lo que hay entre ellas está calculado y es aproximado.|Septiembre de 1348: la peste tiene ya casi todo el Mediterráneo y acaba de llegar a París. En la edición web se puede recorrer mes a mes, de 1346 a 1353.]]','En 2022, un estudio publicado':'>> El polen del fondo de los lagos también llevaba la cuenta.'})
T+='\n[La peste negra, en la app](../../#/f/med5-0) y [la peste de Justiniano, ochocientos años antes](../../#/f/med1-11)\n'
T+='\n'+art(S+'02-despues.md','despues|1351|el doble|Historia|El mundo que quedó|Más pan, menos brazos, culpables inventados y una catedral sin terminar',
 lead='Cien años después de la peste, un peón inglés podía comprar con su jornal más o menos el doble que su tatarabuelo. No había aprendido un oficio mejor. Había menos peones.\n\nEsa es la cara incómoda de la peste negra: para los que quedaron vivos, en muchas cosas, el mundo fue mejor.',
 titulos={'Más tierra que brazos':'Sobra tierra, faltan brazos','Revueltas':'Los de abajo se hacen oír','La muerte, pintada':'La muerte sale a bailar','La literatura del desastre':'Cien cuentos para olvidar'},
 tras={'Los poderosos reaccionaron':fig('b6-segadores','Los segadores piden más jornal. Al fondo, casas que ya no tienen dueño.')+'\n\n[[vivo jornal|fija-jornal|Dos siglos y medio de Inglaterra en una barra. Cada figura son cien mil personas. Los panes muestran lo que compraba un jornal, tomando como diez los de 1348. Son cálculos de historiadores de la economía, redondeados.|Inglaterra hacia 1450: queda menos de la mitad de la gente, muchos campos son ya pastos y un jornal compra el doble. En la edición web se puede recorrer de 1300 a 1540.]]','El papa Clemente VI, desde':'>> Los judíos morían de peste igual que los cristianos. El papa lo dijo por escrito.'})
T+='\n'+art(S+'03-bacteria.md','bacteria|Hong Kong, 1894|0,001 mm|Ciencia|Una bacteria, una pulga y una rata|Cómo funciona la peste, por qué mataba tan deprisa y por qué todavía existe',
 lead='El hospital inglés de Hong Kong no quiso dejarle sitio. Alexandre Yersin mandó levantar una choza de bambú y paja al lado, metió dentro el microscopio y se puso a mirar.\n\nEra junio de 1894. Lo que vio era un bastoncillo que llevaba, que sepamos, cinco mil años matando gente.',
 titulos={'El microbio':'Un pariente poco agradable','La pulga bloqueada':'La pulga que no puede tragar','¿Solo las ratas?':'¿Y si no fueron las ratas?','La peste hoy':'Sigue ahí'},
 tras={'Yersinia pestis* no es en realidad':'','Cuando las ratas de una casa':fig('b6-ciclo-peste','El camino de la bacteria: de los roedores salvajes a las ratas, de las ratas a nosotros.').replace(I,'')} if 0 else {'Cuando las ratas de una casa':'[[fig b6-ciclo-peste|El camino de la bacteria: de los roedores salvajes a las ratas, y de las ratas a nosotros.|ancha]]'})
T+='\n[La penicilina, el moho que cambió la medicina, en la app](../../#/f/con3-16)\n'
g=art(S+'04-genes.md','genes|Londres, 1348 y 2011|2 bandos|Ciencia|El culpable estaba en los dientes|Una bacteria reconstruida letra a letra y una pelea entre genetistas que no ha terminado',
 lead='Un diente es una caja fuerte. Por fuera, el esmalte, lo más duro del cuerpo. Por dentro, un poco de sangre seca. Si alguien muere con una infección en la sangre, el microbio se queda encerrado con él.\n\nEn 2011 alguien abrió las cajas de un cementerio de Londres y leyó dentro el nombre del culpable.',
 titulos={'Una cápsula del tiempo en la boca':'La caja fuerte','La huella en los supervivientes':'¿Y los que sobrevivieron?','Un precio que todavía pagamos':None},
 quita=['Es selección natural','Pero la historia tiene otra cara','Es una idea inquietante'],
 cambia=[])
g=g.rstrip()+'''

Parecía redondo: la selección natural de Darwin, pillada en directo, y en solo tres o cuatro generaciones. La noticia dio la vuelta al mundo. Se contó además que esas mismas variantes suben hoy el riesgo de enfermedades en las que las defensas atacan al propio cuerpo, como la de Crohn. Como si todavía pagásemos la factura de 1348.

## Otros hicieron las cuentas

Entonces otro grupo de genetistas, con gente de Harvard, de Copenhague y del Instituto Crick de Londres, cogió los mismos datos y repitió el cálculo. No les salía. Barajaron al azar qué esqueletos eran de antes de la peste y cuáles de después, y la señal aparecía igual: por tanto, no la había dejado la peste. Encontraron también un fallo técnico en la forma de contar las variantes. Y de la famosa *ERAP2* no vieron ningún cambio claro ni en esos esqueletos ni en otros de los últimos dos mil años.

*Nature* publicó la réplica en febrero de 2025, en la misma revista donde había salido el hallazgo. Los primeros autores defienden sus resultados: dicen que las células con esa variante se defienden mejor de la bacteria en el laboratorio, y que eso no lo cambia ninguna cuenta.

>> Barajaron los esqueletos al azar. La señal seguía allí.

Es posible que la peste dejara huella en nuestros genes. Sería raro que una enfermedad así no la dejara. Pero hoy por hoy nadie la ha encontrado sin discusión.

[El ADN antiguo: leer los genes de los muertos, en la app](../../#/d/des-adn-antiguo)
'''
T+='\n'+g
T+='\n'+art(S+'05-sociedad.md','sociedad|Ragusa, 1377|30 días|Sociedad|Vivir en tiempos de peste|Huir, rezar, encender hogueras y cerrar la puerta',
 lead='*Cito, longe, tarde.* Vete pronto, vete lejos y vuelve tarde. Era el mejor consejo que podía dar un médico en 1348, y solo servía a quien tuviera una casa en el campo.\n\nLos demás se quedaron. Quemaron romero, olieron vinagre, se sangraron, se encomendaron a los santos. Y algunas ciudades, a base de probar, dieron con algo que funcionaba.',
 titulos={'El aire corrompido':'El aire malo','Las ciudades se organizan':'Treinta días en una isla','Morir y ser enterrado':'Enterrar a los muertos','Huir':'El que podía, se iba'},
 cambia=[],
 tras={'Con los años, esas medidas':fig('b6-cuarentena','El puerto de Ragusa y la isla donde esperaban los barcos.')+'\n\n[[vivo cuarentena|fija-cuarentena|Eres el gobernador de Ragusa. Decide cuántos días espera cada barco en la isla y abre el puerto. Es un juego: los plazos con los que se descubre la enfermedad a bordo están exagerados para que se vea la diferencia.|Con treinta días de espera, casi todos los barcos apestados se descubren en la isla y la ciudad sigue encendida. En la edición web se puede probar con otros plazos.]]'})
T+='\n'+art(S+'06-chauliac.md','chauliac|Aviñón, enero de 1348|3 papas|Biografía|El médico que se quedó por vergüenza|Guy de Chauliac, hacia 1300-1368. Él mismo confesó por qué no huyó',
 lead='Se quedó en Aviñón, escribió, «para evitar la infamia». No dijo que fuera valiente. Dijo que pasó todo aquel tiempo con un miedo continuo.\n\nEnfermó. Le salió un bubón en la ingle. Sus amigos lo dieron por muerto. Seis semanas después estaba de pie, y quince años más tarde terminó el libro de cirugía que iba a usar toda Europa durante tres siglos.',
 titulos={'Un muchacho de Gévaudan':'Un chico de la montaña','Enero de 1348':'Siete meses','«Para evitar la infamia»':'El bubón','La «Gran cirugía»':'La gran cirugía'},
 tras={'Atendió a enfermos, abrió':fig('b6-chauliac','Chauliac y el papa Clemente VI, entre dos hogueras.')})
T+='''
@@art documento|documento|Siena, primavera de 1348|El documento|«Enterré con mis propias manos a cinco hijos míos»|Agnolo di Tura, llamado el Gordo, *Crónica de Siena*. Traducción de la Bitácora
Agnolo di Tura llevaba la crónica de su ciudad. Cuando llegó la peste siguió escribiendo.

:: La mortandad empezó en Siena en el mes de mayo. Era una cosa cruel y horrible, y no sé por dónde empezar a contar su crueldad.
:: El padre abandonaba al hijo, la mujer al marido, y un hermano al otro, porque esta enfermedad parecía pegarse con el aliento y con la vista.
:: Y yo, Agnolo di Tura, llamado el Gordo, enterré con mis propias manos a cinco hijos míos.
:: Y murieron tantos que todos creían que era el fin del mundo.

En Florencia, a sesenta kilómetros, Boccaccio vivió la misma primavera y abrió el *Decamerón* con una descripción casi idéntica: hermanos que abandonan a hermanos, padres que evitan visitar a sus hijos «como si no fueran suyos».

**Lo que dice y lo que calla.** Los dos textos se parecen tanto que algunos historiadores sospechan que repetían una fórmula que ya circulaba. Puede ser. Pero nadie copia el número de sus hijos muertos.

**Cómo leerlo.** La introducción del *Decamerón* se lee en media hora. Los cien cuentos que vienen detrás son para reírse, y esa es justamente la idea.

@@mitos
Seis cosas que se dicen de la peste
Los médicos llevaban máscara de pájaro|Falso|Es del siglo XVII, trescientos años después. Se hizo famosa con unos grabados de la peste de Roma de 1656.
Mató a la mitad de Europa|A medias|Los cálculos van de un tercio a algo más de la mitad. Y fue muy desigual: en el polen de Irlanda o del centro de la Península apenas se nota.
La trajeron las ratas|A medias|Tuvieron su papel. Pero quizá en muchos sitios pasó de persona a persona, por las pulgas y piojos de la propia gente.
Nadie sabía que se contagiaba|Falso|Ibn al-Jatib lo defendió en Granada. Y varias ciudades italianas cerraron las puertas a los viajeros.
La peste está en nuestros genes|Sin probar|Se publicó en 2022. En 2025 otros genetistas repitieron las cuentas y no lo vieron.
Ya no existe|Falso|Vive en roedores salvajes de Asia, África y América. Con antibióticos a tiempo se cura.

@@curios
La peste, en pequeño
40|Días de espera|*Quaranta giorni*, en italiano. De ahí viene *cuarentena*. Al principio eran treinta.
1423|El primer lazareto|En una isla de Venecia. El nombre viene de Lázaro, el mendigo, y quizá de Santa Maria di Nazareth.
260|Vecinos de Eyam|Murieron en 1665 y 1666 en un pueblo inglés que se encerró para no contagiar a los de al lado.
2|Años sin clase|La peste cerró Cambridge en 1665. Newton se fue a casa de su madre y se puso a pensar en la luz y en la gravedad.
1350|Un rey en el campamento|Alfonso XI de Castilla murió de peste sitiando Gibraltar. No quiso levantar el cerco.
Atra mors|El nombre es de después|Ellos decían «la gran mortandad». *Atra* puede ser negra, y también terrible.

@@efem
Estos quince días en la historia|Del 15 al 28 de febrero
16 feb|1923|La cámara de Tutankamón|Howard Carter abre la habitación del sarcófago. Siete semanas después muere quien lo pagaba todo.
17 feb|1600|Queman a Giordano Bruno|Decía que las estrellas son soles con sus propios planetas. Hoy tiene una estatua en el mismo sitio.
18 feb|1930|Descubren Plutón|Un puntito que se movía entre dos fotografías. Fue planeta hasta 2006.
20 feb|1962|John Glenn da tres vueltas|Volvió al espacio en 1998, con setenta y siete años.
23 feb|1981|El 23-F|Guardias civiles asaltan el Congreso. El golpe fracasa en unas horas.
24 feb|1582|Un calendario nuevo|Lo firma Gregorio XIII. En España, al 4 de octubre le siguió el 15.
26 feb|1815|Napoleón se fuga|Sale de Elba con unos mil hombres. Le quedaban cien días y Waterloo.
28 feb|1953|La doble hélice|Watson y Crick, con la ayuda de una foto del laboratorio de Rosalind Franklin que ella no les había dado.

@@saber
Para seguir la pista
*La Peste Negra, 1346-1353*|Ole J. Benedictow. El gran estudio, país a país. También la Península.
*La Gran Mortandad*|John Kelly. El viaje de la peste, ciudad a ciudad, contado con pulso.
*Decamerón*|Giovanni Boccaccio. La introducción, para entenderlo. El resto, para reír.
*Un espejo lejano*|Barbara W. Tuchman. La vida de un caballero francés en el siglo de la peste, la guerra y el cisma.
'''
open('/home/claude/rev/n06/a/textos.md','w').write(T)
