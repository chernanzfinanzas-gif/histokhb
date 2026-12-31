import re
def ap(f,reps):
    s=open(f).read()
    for a,b in reps:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(f,'w').write(s)
PIE='*(Las cartas están contadas con nuestras palabras. Las frases entre comillas son suyas, traducidas por nosotros.)*'
c1f='''La segunda: el cine es solo una cosa de las muchas que compramos, y cada precio sube a su paso. Por eso, para medir la inflación se mira una cesta entera.

Hagamos la prueba. Un hipermercado francés con fuerte presencia en España. Una familia de cuatro. El mismo carro, llenado dos veces: una en el verano de 2003 y otra en agosto de 2026. Son 66 productos, de marca blanca siempre que la había, y en las cantidades que gasta una casa en una semana.

| Qué va en el carro | 2003 | 2026 |
|---|---|---|
| **Lácteos:** 7 litros de leche, yogures, queso curado y fundido, mantequilla, margarina | 13,63 € | 19,13 € |
| **Carne:** filetes y entrecot de ternera, pollo empanado, jamón cocido, bacon, salchichas | 24,49 € | 33,98 € |
| **Pescado:** latas de atún y de sardinas, varitas de merluza, gambas peladas | 6,03 € | 11,17 € |
| **Despensa:** aceite de oliva y de girasol, arroz, macarrones, harina, galletas, cereales, pan de molde y tostado | 8,08 € | 15,38 € |
| **Fruta, verdura y legumbre:** 2 kilos de naranjas, patatas, guisantes, lentejas, garbanzos | 6,03 € | 7,89 € |
| **Pizza congelada** | 3,37 € | 2,53 € |
| **Desayuno y dulces:** café, cacao, azúcar, miel, chocolate, helado y bollería | 10,02 € | 17,96 € |
| **Condimentos:** sal, vinagre, mayonesa, tomate frito, aceitunas | 1,57 € | 2,47 € |
| **Bebidas:** agua, zumos, refresco de cola, cerveza, una botella de vino | 11,05 € | 18,94 € |
| **Limpieza e higiene:** detergente, suavizante, lejía, lavavajillas, champú, gel, dentífrico | 2,93 € | 2,43 € |
| **Algún capricho:** un poco de chuletón, solomillo, jamón ibérico, langostinos, anchoas, whisky | 12,45 € | 16,51 € |
| **Total de la semana** | **99,63 €** | **148,39 €** |

*(Lo que dura más de una semana, como el champú o el jamón, cuenta solo por la parte que se gasta. Los céntimos pueden bailar por el redondeo.)*

El carro lleva lo mismo y cuesta casi la mitad más. Con los 100 euros que en 2003 lo llenaban entero, hoy habría que dejar en la caja la tercera parte.

Mira las filas de una en una y verás que la inflación no es pareja. La despensa cuesta casi el doble. Un cuarto de kilo de café ha pasado de 0,97 a 2,25 €. En cambio, la pizza y los productos de limpieza son hoy más baratos, y la tarrina de helado de un litro cuesta exactamente lo mismo que hace veintitrés años: 2,99 €.

Este carro, además, ha subido menos que la vida en general. En ese tiempo, el índice oficial de precios, que cuenta también la luz o el transporte, ha subido alrededor de un 67 %.'''
c1c='''---

### Las cartas de este capítulo

> **Carta de 1989 · Veinticinco años de errores**
>
> *Cuándo: marzo de 1990. Buffett tiene cincuenta y nueve años y acaba de hacerse con un buen trozo de Coca-Cola.*
>
> Buffett celebra sus primeros veinticinco años al frente de Berkshire de una forma poco corriente: haciendo una lista de sus equivocaciones. La primera es haber comprado la propia Berkshire, solo porque parecía barata. De ahí saca una lección: es mejor pagar un precio justo por una empresa estupenda que un precio estupendo por una empresa corriente. Otra es que algunos de sus peores errores no se ven, porque fueron cosas buenas que entendía y no compró.
>
> En la misma carta cuenta lo de las Coca-Colas de 1936. Vendió botellas de niño, vio lo mucho que gustaban y siguió bebiéndolas toda la vida. Tardó cincuenta y dos años en comprar acciones de la empresa. Se ríe de sí mismo por ello.
>
> **La frase:** «No fue hasta el verano de 1988 cuando mi cerebro estableció contacto con mis ojos».
>
> **Qué pasó después:** siguió comprando hasta 1994, cuando ya tenía 400 millones de acciones, y no las vendió. Le habían costado 1.300 millones de dólares. Solo en 2022, Coca-Cola le pagó 704 millones en dividendos.
>
> *Carta original, en inglés: berkshirehathaway.com/letters/1989.html*

> **Carta de 2018 · El viento de cola**
>
> *Cuándo: febrero de 2019. Faltan unos días para que se cumplan setenta y siete años de su primera compra.*
>
> Buffett tiene ochenta y ocho años y recuerda el día de 1942 en que compró sus tres acciones. Estados Unidos iba perdiendo la guerra, y aun así casi todos a su alrededor creían que sus hijos vivirían mejor que ellos. Usa ese día para hacer cuentas: qué habría sido de aquel dinero en las grandes empresas del país y qué habría sido en oro. La diferencia es enorme.
>
> Con esa cuenta no quiere presumir de listo, sino lo contrario. Dice que quien ha prosperado en su país no debería creer que lo hizo solo, porque llevaba el viento a favor. En esos años hubo guerras, crisis y gobiernos de los dos partidos, y el país siguió creciendo.
>
> Un aviso nuestro: habla del país al que mejor le fue en ese siglo. En otros, quien invirtió en 1942 lo perdió todo.
>
> **La frase:** «Tenemos suerte, una suerte gloriosa, de llevar esa fuerza a la espalda».
>
> **Qué pasó después:** un año más tarde llegó la pandemia y medio mundo se encerró en casa. Aun así, las grandes empresas del país acabaron 2020 con una subida del 18 %. En 2022 cayeron otro 18. El viento sopla a favor, pero a rachas.
>
> *Carta original, en inglés: berkshirehathaway.com/letters/2018ltr.pdf*

'''+PIE+'''

---

### Para recordar'''
s=open('cap01.md').read()
i=s.index('La segunda: el cine es solo'); j=s.index('\n',i); s=s[:i]+c1f+s[j:]
s=s.replace('---\n\n### Para recordar',c1c)
k=s.index('aunque el billete siga entero.')+len('aunque el billete siga entero.')
s=s[:k]+'''

### El cuaderno del Oráculo
> **Regla 1.** Empieza pronto, gasta menos de lo que ganas y deja que el tiempo haga su trabajo.

*(A Buffett le llamaban el Oráculo de Omaha. Al final de cada capítulo apuntamos una regla. Al acabar el libro habrá doce. Las ideas son suyas; las palabras, nuestras.)*'''+s[k:]
open('cap01.md','w').write(s)
ap('cap01.md',[('Recogían las chapas y las contaban. Tantas de naranja.','Recogían las chapas, las cargaban en un carrito y las guardaban a montones en el sótano de Warren. Luego las contaban. Tantas de naranja.'),
 ('A él le bastaban los bolsillos llenos y un poco de paciencia.','A él le bastaban un carrito y un poco de paciencia.'),
 (' Era todo lo que tenía.\n','\n')])
c2c='''---

### Las cartas de este capítulo

> **Carta de 1987 · El señor Mercado**
>
> *Cuándo: febrero de 1988, cuatro meses después de uno de los peores días de la historia de la bolsa.*
>
> En octubre de 1987 la bolsa se había hundido en un solo día. En la carta de ese año, Buffett recurre al cuento de su maestro. Te pide que imagines a un socio que cada mañana te dice un precio y que tiene serios problemas de ánimo: a ratos solo ve lo bueno y a ratos solo ve desgracias.
>
> Cuanto más se altera ese socio, mejor para ti, siempre que no te contagie. Buffett pone una condición: si no sabes valorar tu negocio mejor que él, no deberías estar en la partida. Y recuerda otra idea de Graham: a corto plazo la bolsa funciona como una votación, en la que gana lo popular; a largo plazo funciona como una báscula, que acaba dando el peso verdadero.
>
> **La frase:** el señor Mercado está «para servirte, no para guiarte».
>
> **Qué pasó después:** hizo lo que predicaba. Ese mismo verano, con el susto todavía reciente, empezó a comprar Coca-Cola.
>
> *Carta original, en inglés: berkshirehathaway.com/letters/1987.html*

> **Carta de 2013 · Una granja y un vecino gritón**
>
> *Cuándo: principios de 2014. Buffett tiene ochenta y tres años y dedica unas páginas a quien no sabe nada de bolsa.*
>
> Buffett cuenta dos compras pequeñas que no tienen nada que ver con la bolsa. Una es una granja de Nebraska, de 1986. La otra, parte de un local junto a una universidad de Nueva York. No sabía nada de cultivos y apenas pisó la granja, pero calculó lo que podía producir. Veintiocho años después, ganaba el triple.
>
> Luego imagina a un vecino que cada día le grita un precio por esa granja. ¿Vendería por eso? Con las acciones, dice, la gente se deja llevar por los gritos. A quien no se dedica a esto le da un consejo muy sencillo: comprar poco a poco un fondo barato que reúna muchas empresas, y no vender cuando llegan malas noticias. Aquí habla también del libro de Graham que le cambió la vida.
>
> **La frase:** «No te compliques, y no intentes ganar el partido de un solo golpe».
>
> **Qué pasó después:** su consejo le ganó a él. Entre 2015 y 2024, las quinientas grandes empresas de Estados Unidos dieron un 13,1 % al año, y las acciones de Berkshire, un 11,7. Quien le hizo caso y compró el fondo sencillo obtuvo más que quien compró Berkshire.
>
> *Carta original, en inglés: berkshirehathaway.com/letters/2013ltr.pdf*

'''+PIE+'''

---

### Para recordar'''
ap('cap02.md',[('---\n\n### Para recordar',c2c),('por si te equivocas.\n\n---','''por si te equivocas.

### El cuaderno del Oráculo
> **Regla 2.** Compra trozos de negocios, no papelitos que suben y bajan. Y paga menos de lo que valen.

---'''),
('''Por entonces quiso entrar en la escuela de negocios de Harvard, la más famosa del país. Le entrevistaron y le dijeron que no.

Se puso a mirar otras escuelas y descubrió que el autor de su libro daba clase en una, la de Columbia, en Nueva York. Escribió una carta en agosto, casi fuera de plazo. Le admitieron.

Más tarde llamaría a aquel no de Harvard un momento decisivo de su vida.''','''Por entonces quiso entrar en la escuela de negocios de Harvard, la más famosa del país. Fue a la entrevista. A los diez minutos le dijeron que se olvidara.

Aquel verano, hojeando en una biblioteca el catálogo de otra escuela, la de Columbia, en Nueva York, se llevó una sorpresa. Allí daba clase el autor de su libro, y también su compañero, David Dodd. Era agosto, casi fuera de plazo. Le escribió a Dodd una carta en la que venía a decirle que creía que los dos estaban muertos, pero que, ya que seguían vivos, le gustaría mucho ir.

Le admitieron.

Más tarde diría que el no de Harvard fue lo mejor que le había pasado nunca.'''),
('''Hasta 1929. En el gran hundimiento, el dinero que manejaba perdió alrededor del 70 %. De cada diez dólares le quedaron tres.''','''Hasta 1929.

Lo curioso es que el año del gran hundimiento no le fue tan mal: perdió un 20 %. Pensó que lo peor había pasado. En 1930 seguía invirtiendo, y en parte con dinero prestado. Ese año perdió la mitad. Cuando la caída terminó, a finales de 1932, se había evaporado alrededor del 70 %. De cada diez dólares le quedaban tres.'''),
('Se cuenta que Graham le puso la nota más alta que dio nunca.','Según uno de sus biógrafos, Graham enseñó allí veintidós años y solo puso una vez la nota más alta. Se la puso a él.')])
s=open('cap03.md').read()
i=s.index('El 5 de mayo de 1956'); j=s.index('Él puso cien.')+len('Él puso cien.')
s=s[:i]+'''En mayo de 1956 formó una pequeña sociedad con siete personas de confianza. El contrato original se conserva, y dice cuánto puso cada una:

| Socio | Quién era | Puso |
|---|---|---|
| Alice Buffett | Su tía | 35.000 dólares |
| William Thompson | Su suegro | 25.000 |
| Elisabeth Peterson | La madre de un amigo | 25.000 |
| Charles Peterson | Ese amigo, compañero de cuarto en la universidad | 5.000 |
| Doris Wood | Su hermana, la de las tres acciones | 5.000 |
| Truman Wood | El marido de Doris | 5.000 |
| Daniel Monen | Su abogado | 5.000 |
| **Total** | | **105.000** |

Sí, Doris repitió. Le había perdonado lo de Cities Service.

Él puso cien dólares.'''+s[j:]
open('cap03.md','w').write(s)
ap('cap03.md',[('Los Angle se quedaron con las acciones.','Los Angle siguieron con él.'),('acabó comprando la empresa entera.','acabó quedándose con el mando de la empresa.'),
('> Warren tiene treinta y dos años y la sociedad viene de ganar un 13,9 % en un año en que la bolsa ha caído. Podría dedicar','> *Cuándo: Warren tiene treinta y dos años y la sociedad viene de ganar un 13,9 % en un año en que la bolsa ha caído.*\n>\n> Podría dedicar'),
('no por su popularidad».\n','no por su popularidad».\n>\n> **Qué pasó después:** la sociedad siguió abierta hasta 1969 y no perdió dinero ningún año. Las reglas no cambiaron.\n'),
('> En esta carta anuncia','> *Cuándo: la bolsa lleva años de fiesta y Warren tiene treinta y ocho años.*\n>\n> En esta carta anuncia'),
('con este ambiente de mercado».\n','''con este ambiente de mercado».
>
> **Qué pasó después:** la fiesta acabó mal. Entre 1973 y 1974, las grandes empresas de Estados Unidos perdieron un 37 % en bolsa. Pero tampoco él se libró: las acciones de Berkshire cayeron a la mitad en esos dos años. Quien las vendió por miedo se perdió casi todo lo que vino luego.
'''),
('también es invertir bien.\n','''también es invertir bien.

### El cuaderno del Oráculo
> **Regla 3.** No juegues a lo que no entiendes, aunque todos a tu alrededor estén ganando.
''')])
ap('cap05.md',[('Warren fue a por él. En unos quince minutos se habían puesto de acuerdo: 8,6 millones de dólares.\n\nFue uno','Warren fue a por él. Se cuenta que en unos quince minutos se habían puesto de acuerdo: 8,6 millones de dólares.\n\nSi fue así, fue uno'),
('cobrar poco y calcular mal.\n\nA partir de 1976, cuando nadie las quería,','cobrar poco, calcular mal y crecer demasiado deprisa. En 1975 perdió 126 millones de dólares. Sus acciones, que habían llegado a costar más de cincuenta dólares, se vendían por unos dos.\n\nEn 1976, cuando nadie las quería,')])
ap('cap11.md',[('y nadie les preguntó nunca qué querían llegar a ser.','y lo contaba siempre. A él le decían que el mundo le esperaba. A ellas, que lo importante era casarse bien.'),
('100 millones de dólares y la casa','100 millones de dólares, en un fondo a su nombre, y la casa'),('unas dos docenas | 100.000','unas dos docenas | Al menos 100.000'),
('A los estudiantes que iban a verle a Omaha les daba','A los estudiantes les daba')])
ap('cap12.md',[('una a deuda del Estado a corto plazo.','una a deuda del Estado a corto plazo. Eso lo contó en 2014. Cuando se abrió su testamento, en diciembre de 2026, allí estaba: los cien millones de Astrid, invertidos en un fondo índice. El mejor inversor de su tiempo no dejó dicho que le buscaran a otro genio.')])
