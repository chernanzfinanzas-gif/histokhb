import os,re,html,subprocess
from PIL import Image
R='/home/claude/chernanzfinanzas-gif/histokhb/biblioteca/bitacora-11/img/';A='/home/claude/b11/nin';O='/home/claude/b11/salida-g';os.makedirs(O+'/img',exist_ok=True)
def conv(s,d,w,box=None):
    i=Image.open(s)
    if box:i=i.crop(box)
    if i.width>w:i=i.resize((w,round(i.height*w/i.width)),Image.LANCZOS)
    i.save(f'{O}/img/{d}.webp',quality=86,method=6)
conv(R+'portada.webp','portada-arte',900,(0,183,900,1271))
for k in('molinillo','cristales'):conv(R+f'b11-ammo-{k}.webp',k,1200)
for k in('taller','cranwell','despedida'):conv(R+f'b11-{k}.webp',k,1200)
conv(A+'/alabe.png','alabe',900)
for f in os.listdir(A):
    if f.startswith('fija-'):conv(f'{A}/{f}',f[5:-4],1600)
    if f.startswith('ammo-') and f.endswith('.png'):conv(f'{A}/{f}',f[:-4],700)
for f in('fredoka.woff2','nunito.woff2','nunito-i.woff2','ninos.js','jugar.js'):subprocess.run(['cp',f'{A}/{f}',O+'/'+f])
b=lambda s:re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
P=lambda s:''.join(f'<p>{b(x)}</p>' for x in s.strip().split('\n') if x.strip())
def im(n,c='',k='',alt=None):return f'<figure class="lam {k}"><img src="img/{n}.webp" alt="{html.escape(alt or re.sub("[*]","",c))}">'+(f'<figcaption>{c}</figcaption>' if c else '')+'</figure>'
def voz(s):return '<aside class="voz"><h3>Para leer en voz alta a los más pequeños</h3>'+''.join(f'<p>{x}</p>' for x in s.split('\n'))+'</aside>'
def pasos(id,L,web):return '<ol class="pasos">'+''.join(f'<li>'+(f'<label><input type="checkbox" id="{id}{i}"><i>{i+1}</i><span>{b(x)}</span></label>' if web else f'<i>{i+1}</i><span>{b(x)}</span>')+'</li>' for i,x in enumerate(L))+'</ol>'
T=dict(
hola='''¡Hola, grumetes! Soy Ammo, y hoy traigo un tesoro muy raro.
Es un **álabe**: una palita de metal que cabe en tu mano y que trabajaba dentro del motor de un avión. ¡Dentro del fuego!
¿Por qué no se derretía? ¿Quién inventó esos motores? ¿Se puede hacer un cohete con un globo? Ven conmigo y lo descubrimos. Trae una pajita, un globo y un poco de azúcar.''',
motor='''¿Has jugado alguna vez con un molinillo de papel? Soplas, y las aspas giran.
Dentro del motor de un avión a reacción hay muchos molinillos. Son de metal y algunos giran en medio del fuego.''',
motorfin='''Las palitas de la turbina se llaman **álabes**. Tienen el tamaño de tu mano y son las más valientes del motor, porque les toca vivir justo donde sale el fuego.''',
globo='''Un globo que se escapa hace un ruido muy gracioso y vuela como loco. ¡Pues es un motor a reacción! Vamos a ponerle una vía de tren para que corra derecho.''',
globofin='''¡Fiuuu! El globo corre por el hilo porque **el aire sale con fuerza hacia atrás y lo empuja hacia delante**. Un motor a reacción hace lo mismo, pero lanza gases calentísimos y no se desinfla.
Hace dos mil años, un sabio griego llamado **Herón** ya hizo girar una bola con el vapor que salía por dos tubitos. Era la misma idea.''',
frank='''Hace más de cien años, en Inglaterra, vivía un niño llamado **Frank Whittle**. Su padre tenía un taller lleno de herramientas y motores, y a Frank se le pasaban allí las horas volando. Quería ser piloto.''',
pieza='''Imagina que metes un cubito de hielo en un horno muy caliente… y no se derrite. Parece magia. Pues eso hace un álabe todos los días.
Los gases del motor están **más calientes que la temperatura a la que se derrite su metal**. Aun así, el álabe aguanta miles de horas. Tiene tres trucos.''',
piezafin='''Y todo eso, dando vueltas tan deprisa que cada álabe soporta una fuerza enorme. ¡Como si llevara colgado **un autobús de dos pisos**!''',
cristal='''Mira de cerca un terrón de azúcar: está hecho de muchos granitos pegados. Casi todos los metales son así por dentro, con cristales tan pequeños que no se ven. Y cuando un metal se rompe, suele romperse **por donde se juntan**.
Los ingenieros pensaron: ¿y si hacemos el álabe **con un solo cristal**? Echan el metal derretido en un molde y lo enfrían muy despacio, desde abajo. Empiezan a crecer muchos cristales, todos a la vez. Pero para llegar al álabe hay que subir por un tubito con forma de sacacorchos, ¡y solo cabe uno!''',
)
MP=[('Traga aire','Un ventilador enorme lo mete por delante.'),('Lo aprieta','Unos molinillos, el **compresor**, lo aplastan muchísimo.'),('¡Lo quema!','El aire se mezcla con combustible y arde como una hoguera.'),('Gira la turbina','Los gases salen disparados y mueven otro molinillo.'),('¡Y empuja!','El chorro sale por detrás y el avión va hacia delante.')]
TR=[('Está hueco','Por dentro tiene pasillitos por los que corre aire más fresco, como el agua por un radiador.'),('Suda aire','El aire sale por cientos de agujeritos y lo envuelve como una manta invisible.'),('Lleva abrigo','Una capa finísima de cerámica, parecida a la de los platos, frena el calor.')]
GM=['1 globo','1 pajita','4 metros de hilo','Cinta adhesiva','2 sillas']
GP=['Pasa el hilo por dentro de la pajita.','Ata cada punta a una silla y sepáralas hasta que el hilo quede tenso.','Infla el globo y **no lo ates**: sujeta la boca con los dedos.','Pega el globo a la pajita con la cinta. La boca tiene que mirar hacia una de las sillas.','¡Cuenta atrás y suéltalo!']
AM=['1 vaso de agua','Mucho azúcar','1 tarro de cristal','1 hilo de algodón','1 lápiz','1 adulto']
AP=['**El adulto** calienta el agua. Echa azúcar poco a poco, sin dejar de remover, hasta que ya no se deshaga más.','Esperad a que se enfríe un poco y **el adulto** la vierte en el tarro.','Ata el hilo al lápiz, mójalo y pásalo por azúcar. Apoya el lápiz en el tarro, con el hilo colgando dentro.','Déjalo quieto **una semana**. ¡No vale moverlo!']
FR=[('A los 15 años','Quiere entrar en la fuerza aérea y le dicen que no. ¡Es demasiado bajito!'),('Lo intenta otra vez','Hace ejercicio, come bien, crece un poco… y esta vez entra.'),('La gran idea','Imagina un avión sin hélice, empujado por un chorro de gases. Los mayores le dicen que es imposible.'),('1937','Su motor arranca con un rugido tan fuerte que algunos salen corriendo.'),('1941','Un avión con su motor despega y vuela. ¡Funciona!')]
FF='''En Alemania, otro inventor, **Hans von Ohain**, había tenido la misma idea sin conocerlo. Muchos años después se conocieron y se hicieron amigos.
Hoy los grandes aviones de pasajeros vuelan con motores que vienen de la idea de aquel chico bajito.'''
MO=['Recorta el cuadrado.','Corta por las líneas de puntos. **Párate antes del círculo.**','Dobla hacia el centro las cuatro puntas que tienen una estrella. No las aplastes.','**Un adulto** las sujeta con una chincheta y la clava en la goma de un lápiz.','¡Sopla!']
CU=[('A','Fuerte como un bólido','Cada álabe de un motor grande da tanta potencia como un coche de Fórmula 1. ¡Y un motor lleva decenas!'),('10','Viajes a la Luna','Antes de jubilarse, un álabe puede volar tanto como si fuera diez veces a la Luna y volviera.'),('☀','La luz de tu casa','Hay centrales eléctricas con turbinas de gas. Sus álabes ayudan a encender muchas casas.'),('○','Como huellas','Cada modelo de motor tiene su propio dibujo de agujeritos.'),('♨','Truco de abuelos','Los álabes se hacen con un molde de cera, igual que las estatuas de bronce de hace miles de años.'),('★','Un tesoro de verdad','El álabe de la foto existe. Está en un escritorio y, al parecer, voló en un avión de caza.')]
CU[0]=('F1',)+CU[0][1:];CU[2]=('¡Clic!',)+CU[2][1:];CU[3]=('100',)+CU[3][1:];CU[4]=('6.000',)+CU[4][1:];CU[5]=('1',)+CU[5][1:]
CU[3]=('Cientos','De agujeritos','Los tiene un solo álabe, y cada modelo de motor lleva su propio dibujo. ¡Como una huella dactilar!');CU[4]=('6.000','Años de truco','Los álabes se hacen con un molde de cera, igual que las figuras de metal de hace unos seis mil años.');CU[5]=('1','Tesoro de verdad','El álabe de la foto existe. Está en un escritorio y, al parecer, voló en un avión de caza.')
QZ=[('¿Qué hace el compresor?',['Aprieta el aire','Enfría el avión','Enciende las luces'],0),('¿Por qué corre el globo cohete?',['Porque le da miedo la silla','Porque el aire sale hacia atrás','Porque el hilo tira de él'],1),('¿Por qué rechazaron a Frank la primera vez?',['Por bajito','Por dormilón','Por reírse mucho'],0),('¿Qué lleva el álabe por fuera?',['Un abrigo de lana','Chocolate','Una capa de cerámica'],2),('¿Cuántos cristales hay en los mejores álabes?',['Un millón','Uno solo','Ninguno'],1)]
EF=[('26 abr','1986','Hay un accidente muy grave en la central nuclear de Chernóbil. Después se aprendió a hacerlas más seguras.'),('1 may','1851','Se abre en Londres la primera exposición universal, en un palacio de hierro y cristal.'),('2 may','1808','Los madrileños se levantan contra el ejército de Napoleón.'),('5 may','1821','Muere Napoleón en una isla en mitad del océano Atlántico.'),('6 may','1937','Se incendia el gran dirigible Hindenburg. El futuro será de los aviones.'),('6 may','1954','Roger Bannister corre una milla en menos de cuatro minutos. ¡Muchos lo creían imposible!'),('8 may','1945','Termina la Segunda Guerra Mundial en Europa.'),('9 may','1950','Robert Schuman propone unir a los países europeos. Hoy es el Día de Europa.')]
PT=[('.444','.158','Cara','Aquí empujan los gases'),('.29','.354','Borde de ataque','Le da el fuego de frente'),('.605','.31','Agujeritos','Por aquí suda aire'),('.889','.657','Plataforma','El suelo del pasillo de gases'),('.461','.935','Pie de abeto','Encaja en la rueda')]
def partes():return '<figure class="partes"><div class="ph"><img src="img/alabe.webp" alt="Un álabe de verdad con sus partes numeradas">'+''.join(f'<b class="c{i}" style="left:calc({x}*100%);top:calc({y}*100%)">{i+1}</b>' for i,(x,y,_,_) in enumerate(PT))+'</div><ol>'+''.join(f'<li><b class="c{i}">{i+1}</b><strong>{n}</strong><span>{d}</span></li>' for i,(_,_,n,d) in enumerate(PT))+'</ol></figure>'
CO=['#e8504a','#f28a34','#f9c23c','#6bb84f','#4aa6de','#9a63c4']
def plantilla():
    s='<svg class="plant" viewBox="0 0 400 400" role="img" aria-label="Plantilla de molinillo: un cuadrado con las diagonales marcadas">'
    for i,(p,c) in enumerate((('0,0 400,0 200,200',CO[2]),('400,0 400,400 200,200',CO[4]),('400,400 0,400 200,200',CO[3]),('0,400 0,0 200,200',CO[0]))):s+=f'<polygon points="{p}" fill="{c}" opacity=".85"/>'
    s+='<rect x="3" y="3" width="394" height="394" fill="none" stroke="#4a2c17" stroke-width="6"/>'
    for x,y in((0,0),(400,0),(400,400),(0,400)):s+=f'<line x1="{x}" y1="{y}" x2="{200+(x-200)*.2}" y2="{200+(y-200)*.2}" stroke="#4a2c17" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/>'
    st='M0-13L4-4L13-4L6 2L9 12L0 6L-9 12L-6 2L-13-4L-4-4Z'
    for x,y in((62,24),(376,62),(338,376),(24,338)):s+=f'<path d="{st}" transform="translate({x} {y})" fill="#fff" stroke="#4a2c17" stroke-width="3" stroke-linejoin="round"/>'
    return s+'<circle cx="200" cy="200" r="34" fill="#fff" stroke="#4a2c17" stroke-width="5"/><circle cx="200" cy="200" r="5" fill="#4a2c17"/></svg>'
ON='<svg class="onda" viewBox="0 0 1200 60" preserveAspectRatio="none" aria-hidden="true"><path d="M0 60V30Q75 0 150 30T300 30T450 30T600 30T750 30T900 30T1050 30T1200 30V60Z"/></svg>'
def sec(id,col,ti,cu,amm='',k=''):return f'<section id="{id}" class="s {col} {k}">{ON}<div class="in"><header>{amm}<h2>{ti}</h2></header>{cu}</div></section>'
am=lambda n:f'<img class="am" src="img/ammo-{n}.webp" alt="" loading="lazy">'
mat=lambda L:'<ul class="mat">'+''.join(f'<li>{x}</li>' for x in L)+'</ul>'
IX=[('motor','El molinillo de fuego'),('globo','El globo cohete'),('frank','Frank, el chico bajito'),('pieza','La pieza que no se derrite'),('cristal','La carrera de cristales'),('molinillo','Haz tu molinillo'),('curiosidades','Las curiosidades de Ammo'),('concurso','El concurso')]
cur='<div class="cur">'+''.join(f'<div class="k{i}"><b>{a}</b><h3>{t}</h3><p>{x}</p></div>' for i,(a,t,x) in enumerate(CU))+'</div>'
efe='<div class="efe">'+''.join(f'<div class="k{i%6}"><b>{d}</b><strong>{y}</strong><p>{x}</p></div>' for i,(d,y,x) in enumerate(EF))+'</div>'
fr='<ol class="cam">'+''.join(f'<li class="k{i}"><h3>{a}</h3><p>{x}</p></li>' for i,(a,x) in enumerate(FR))+'</ol>'
V=dict(motor='Dentro del motor hay muchos molinillos.\nEl aire se quema y sale disparado hacia atrás.\nEso empuja el avión hacia delante.\n¡Los álabes son las palitas que giran en el fuego!',globo='El aire sale del globo por detrás.\nY el globo sale disparado hacia delante.\nUn avión a reacción funciona igual.\n¡Tú también puedes hacer un cohete!',frank='Frank era bajito y no le dejaban ser piloto.\nNo se rindió y lo intentó otra vez.\nInventó el motor a reacción.\n¡Nunca dejes de creer en tus ideas!',pieza='Los álabes trabajan en un fuego muy caliente.\nPor dentro tienen aire fresco.\nPor fuera tienen agujeritos y un abrigo de cerámica.\n¡Así no se derriten!',cristal='Los metales están hechos de muchos cristalitos.\nLos mejores álabes son un solo cristal.\nCrecen muy despacio, en un horno especial.\n¡Haz crecer tus propios cristales de azúcar!')
def web():
    ix=''.join(f'<li><a class="k{i%6}" href="#{a}"><b>{i+1}</b>{t}</a></li>' for i,(a,t) in enumerate(IX))
    vm='<div class="juego" id="j-motor"><canvas role="img" aria-label="Dibujo de un motor a reacción por dentro"></canvas><div class="bots">'+''.join(f'<button type="button" class="k{i}" aria-pressed="false"><b>{i+1}</b>{a}</button>' for i,(a,_) in enumerate(MP))+'</div><p class="dice" aria-live="polite">Toca los números y mira qué pasa en cada parte.</p></div>'
    vt='<div class="juego dos" id="j-trucos"><canvas role="img" aria-label="Un álabe con cara dentro del fuego"></canvas><div><p class="dice grande" aria-live="polite">¡Socorro, me derrito!</p><div class="bots col">'+''.join(f'<button type="button" class="k{[4,3,2][i]}" aria-pressed="false"><b>{i+1}</b><span><strong>{a}</strong>{x}</span></button>' for i,(a,x) in enumerate(TR))+'</div></div></div>'
    vc='<div class="juego dos noche" id="j-carrera"><canvas role="img" aria-label="Carrera de cristales por un tubo en espiral"></canvas><div><p class="dice grande" aria-live="polite">¿Quién crees que va a ganar? Elige un color.</p><div class="gemas"><button type="button" aria-pressed="false" aria-label="Morado" style="background:#9a63c4"></button><button type="button" aria-pressed="false" aria-label="Azul" style="background:#4aa6de"></button><button type="button" aria-pressed="false" aria-label="Verde" style="background:#6bb84f"></button><button type="button" aria-pressed="false" aria-label="Rojo" style="background:#e8504a"></button><button type="button" aria-pressed="false" aria-label="Amarillo" style="background:#f3b61f"></button><button type="button" aria-pressed="false" aria-label="Rosa" style="background:#f07fae"></button></div><button type="button" class="salida">¡Salida!</button></div></div>'
    qz='<div class="qz">'+''.join(f'<fieldset data-ok="{o}"><legend>{q}</legend>'+''.join(f'<button type="button">{r}</button>' for r in rs)+'<p aria-live="polite"></p></fieldset>' for q,rs,o in QZ)+'</div><p class="nota" id="nota" aria-live="polite"></p>'
    dm=lambda n,o,txt,i:f'data-m="{i}"'
    B=f'''<main><section class="cover"><div class="nb n1"></div><div class="nb n2"></div><div class="nb n3"></div><div class="ct"><p class="mast">Bitácora</p><p class="ed">del Grumete, para niños de 8 a 12 años</p><h1>Ammo y el molinillo de fuego</h1><p class="num">Nº 11. Sale el 26 de abril de 2027</p><a class="btn" href="#peli">Ver la película</a></div><div class="arte"><img src="img/portada-arte.webp" alt="Ammo levanta un álabe brillante en un prado, con un avión en el cielo"><span>Ammo y el molinillo de fuego</span></div></section>
<section id="peli" class="s rojo">{ON}<div class="in"><div class="tele"><i></i><i></i><video controls playsinline preload="metadata" poster="img/cartel.webp" src="pelicula-ammo.mp4"></video></div><p class="bajo">Una peli de Ammo, con música. Dura poco más de un minuto.</p></div></section>
<section id="hola" class="s crema">{ON}<div class="in dosc"><img src="img/ammo-alabe.webp" alt="Ammo abraza un álabe"><div class="globot">{P(T['hola'])}</div></div><nav class="in" aria-label="En este número"><ol class="ix">{ix}</ol></nav></section>
{sec('motor','cielo','El molinillo de fuego',P(T['motor'])+im('molinillo','Ammo hace girar un molinillo con el secador, y su globo cohete sale disparado.')+vm+P(T['motorfin'])+voz(V['motor']),am('molinillo'))}
{sec('globo','amarillo','Experimento: el globo cohete',P(T['globo'])+'<h3 class="su">Necesitas</h3>'+mat(GM)+im('globo','Así tiene que quedar: el hilo tenso, la pajita y el globo colgando.')+pasos('g',GP,1)+P(T['globofin'])+voz(V['globo']),am('papel'))}
{sec('frank','crema','Frank, el chico bajito',P(T['frank'])+im('taller','El pequeño Frank Whittle mira trabajar a su padre en el taller de Coventry.')+fr+im('cranwell','El primer avión británico con el motor de Frank despega en 1941.')+P(FF)+voz(V['frank']))}
{sec('pieza','naranja','La pieza que no se derrite',P(T['pieza'])+vt+P(T['piezafin'])+partes()+voz(V['pieza']),am('alabe'))}
{sec('cristal','morado','La carrera de cristales',P(T['cristal'])+vc,am('copa'))}
{sec('azucar','verde','Experimento: cristales de azúcar','<p class="ojo">Se usa agua muy caliente. Haz este experimento con un adulto.</p><h3 class="su">Necesitas</h3>'+mat(AM)+im('cristales','Ammo mira con la lupa los cristales de azúcar que han crecido en su tarro.')+pasos('a',AP,1)+P('Poco a poco verás crecer en el hilo cristales con caras planas y brillantes. Cuanto más despacio crecen, más grandes y bonitos salen. **¡Igual que los álabes!**')+voz(V['cristal']))}
{sec('molinillo','cielo','Haz tu propio molinillo','<div class="man">'+plantilla()+'<div><p>Dibuja en una hoja un cuadrado de 15 centímetros como este y píntalo a tu gusto. En la revista en PDF tienes la plantilla lista para imprimir.</p>'+pasos('m',MO,1)+'</div></div>')}
{sec('curiosidades','amarillo','Las curiosidades de Ammo',cur)}
{sec('concurso','rojo','El concurso de los grumetes',qz)}
{sec('efemerides','crema','Estos días, hace muchos años',efe)}
<section class="s adios">{ON}<div class="in dosc"><img class="des" src="img/despedida.webp" alt="Ammo se despide desde su avión de colores"><div><h2>¡A volar, grumetes!</h2><p>Nos vemos en el próximo número. Hasta entonces, sopla fuerte.</p><p class="bajo">Bitácora del Grumete es la revista de Historia Total para niños. Los mayores tienen la suya: Bitácora del Almirante.</p></div></div></section></main><script type="module" src="jugar.js"></script>'''
    M='<meta name="claude:search" content="Revista infantil en español, Bitácora del Grumete nº 11, sobre el motor a reacción y el álabe de turbina. La presenta Ammo, un pulpito con caparazón de colores. Lleva una película corta, tres láminas para jugar, dos experimentos caseros, una plantilla de molinillo y un concurso. Aspecto de cuento ilustrado, muy colorido.">'
    open(O+'/index.html','w').write(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Ammo y el molinillo de fuego</title>{M}<style>{open(A+"/web.css").read()}</style></head><body>{B}</body></html>')
def pdf():
    n=[0]
    def pg(col,ti,cu,k=''):
        n[0]+=1;return f'<section class="pag {col} {k}">'+(f'<h2>{ti}</h2>' if ti else '')+cu+(f'<b class="np">{n[0]}</b>' if 'llena' not in k else '')+'</section>'
    ix=''.join(f'<li class="k{i%6}"><b>{i+1}</b>{t}</li>' for i,(a,t) in enumerate(IX))
    vin=''.join(f'<figure><img src="img/vin{i}.webp"></figure>' for i in range(8))
    L=[pg('cielo','','<p class="mast">Bitácora</p><p class="ed">del Grumete, para niños de 8 a 12 años</p><p class="num">Nº 11<br>26 de abril de 2027</p><div class="pie"><h1>Ammo y el molinillo de fuego</h1></div>','llena port'),
    pg('crema','',f'<div class="hh"><img src="img/ammo-alabe.webp"><div class="globot">{P(T["hola"])}</div></div><h2>En este número</h2><ol class="ix">{ix}</ol>','g'),
    pg('rojo','La película, en viñetas',f'<p>La peli con música se ve en historiatotal.es, dentro de la Biblioteca. ¡Pide a un mayor que te la ponga!</p><div class="vin">{vin}</div>'),
    pg('cielo','El molinillo de fuego',P(T['motor'])+im('molinillo','Ammo hace girar un molinillo con el secador, y su globo cohete sale disparado.')+P(T['motorfin'])+voz(V['motor']),'g'),
    pg('cielo','Un motor por dentro',im('motor','','ancho',' ')+'<ol class="mp">'+''.join(f'<li class="k{i}"><b>{i+1}</b><h3>{a}</h3><p>{b(x)}</p></li>' for i,(a,x) in enumerate(MP))+'</ol>','g'),
    pg('amarillo','Experimento: el globo cohete',P(T['globo'])+mat(GM)+im('globo','','ancho',' ')+pasos('g',GP,0)+P(T['globofin']),'fil'),
    pg('crema','Frank, el chico bajito',P(T['frank'])+im('taller','El pequeño Frank Whittle mira trabajar a su padre en el taller de Coventry.')+voz(V['frank']),'g'),
    pg('crema','No se rindió',fr+im('cranwell','El primer avión británico con el motor de Frank despega en 1941.')+P(FF),'camp'),
    pg('naranja','La pieza que no se derrite',P(T['pieza'])+'<div class="tr"><figure><img src="img/truco0.webp"><h3>Sin trucos</h3><p>¡Socorro, me derrito!</p></figure>'+''.join(f'<figure><img src="img/truco{i+1}.webp"><h3>{i+1}. {a}</h3><p>{x}</p></figure>' for i,(a,x) in enumerate(TR))+'</div>','g'),
    pg('naranja','Un álabe de verdad',partes()+P(T['piezafin'])+voz(V['pieza']),'g'),
    pg('morado','La carrera de cristales',P(T['cristal'])+'<div class="tr"><figure><img src="img/carrera.webp"><h3>¡Solo cabe uno!</h3></figure><figure><img src="img/cristalfin.webp"><h3>Y llena todo el álabe</h3></figure></div>','g'),
    pg('verde','Experimento: cristales de azúcar','<p class="ojo">Se usa agua muy caliente. Haz este experimento con un adulto.</p>'+mat(AM)+im('cristales','Ammo mira con la lupa los cristales de azúcar que han crecido en su tarro.')+pasos('a',AP,0)+P('Cuanto más despacio crecen los cristales, más grandes y bonitos salen. **¡Igual que los álabes!**')),
    pg('blanco','Haz tu propio molinillo',plantilla()+pasos('m',MO,0)),
    pg('amarillo','Las curiosidades de Ammo',cur+f'<img class="amp" src="img/ammo-papel.webp">','g'),
    pg('rojo','El concurso de los grumetes','<div class="qz">'+''.join(f'<div><h3>{i+1}. {q}</h3><ul>'+''.join(f'<li>{r}</li>' for r in rs)+'</ul></div>' for i,(q,rs,o) in enumerate(QZ))+'</div><div class="pq"><p class="sol">Soluciones: '+'. '.join(f'{i+1}, {rs[o].lower()}' for i,(q,rs,o) in enumerate(QZ))+'.</p><img src="img/ammo-copa.webp"></div>','g'),
    pg('crema','Estos días, hace muchos años',efe,'g'),
    pg('adios','','<div class="pie"><h1>¡A volar, grumetes!</h1><p>Nos vemos en el próximo número. Hasta entonces, sopla fuerte.</p><p>historiatotal.es</p></div>','llena fin')]
    os.makedirs(O+'/pj',exist_ok=True);h=''.join(L)
    for f in set(re.findall(r'img/([\w-]+)\.webp',h))|{'portada-arte','despedida'}:
        i=Image.open(f'{O}/img/{f}.webp')
        if i.mode!='RGBA':i.convert('RGB').save(f'{O}/pj/{f}.jpg',quality=88);h=h.replace(f'img/{f}.webp',f'pj/{f}.jpg')
    open(O+'/print.html','w').write(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Bitácora del Grumete nº 11 · Ammo y el molinillo de fuego</title><style>{open(A+"/print.css").read()}</style></head><body>{h}</body></html>')
web();pdf()
