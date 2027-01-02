import re,html,os,subprocess,sys
from PIL import Image
R='/home/claude/chernanzfinanzas-gif/histokhb';A='/home/claude/b11';O=A+'/salida';os.makedirs(O+'/img',exist_ok=True)
def img(src,dst,w,q=82):
    if os.path.exists(f'{O}/img/{dst}') and os.path.getmtime(f'{O}/img/{dst}')>os.path.getmtime(src):return
    i=Image.open(src);i=i if dst=='alabe.webp' else i.convert('RGB')
    if i.width>w:i=i.resize((w,round(i.height*w/i.width)),Image.LANCZOS)
    i.save(f'{O}/img/{dst}',quality=q,method=6)
for f in os.listdir(A+'/web'):
    if f.startswith('fija-'):img(f'{A}/web/{f}',f[5:-4]+'.webp',1920)
for k in('heron','turbinia','fundicion','central','cranwell','alabe-partes'):img(f'{R}/biblioteca/almirante-11/img/b11-{k}.webp',('b11-' if k!='alabe-partes' else '')+k+'.webp',1600,88)
img(R+'/fuentes-revistas/almirante-11/alabe-carlos-recorte.png','alabe.webp',984,86)
for a,b in(('shoulders','shoulders'),('news','news'),('news-i','news-i')):subprocess.run(['cp',f'{A}/film/{a}.woff2',f'{O}/{b}.woff2'])
os.makedirs(A+'/web/_b',exist_ok=True)
for f,d in(('film/film.js','film.js'),('film/base.js','base.js'),('film/flow.js','flow.js'),('web/stub.js','motor.js')):subprocess.run(['cp',f'{A}/{f}',f'{A}/web/_b/{d}'])
subprocess.run([A+'/node_modules/.bin/esbuild',A+'/web/laminas.js','--bundle','--format=iife','--outfile='+O+'/laminas.js','--log-level=error'],check=True)
def t(s):
    s=html.escape(s,quote=False);s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s);s=re.sub(r'\*(.+?)\*',r'<i>\1</i>',s);return re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',s)
raw=open(A+'/web/textos.md').read();B=[b for b in re.split(r'^@@',raw,flags=re.M) if b.strip()]
EST=['entrada','compresor','cámara','turbina','tobera'];AP={'historia':'ap-historia','fluencia':'ap-fluencia','cristal':'ap-cristal','fuego':'ap-fuego','mundo':'ap-mundo','whittle':'b11-cranwell'}
MOT='''<svg class="motorcito" viewBox="0 0 300 60" aria-hidden="true">%s</svg>'''
F=['M4 6 L52 6 L52 54 L4 54 L14 30Z','M58 10 L132 18 L132 42 L58 50Z','M138 14 L188 14 L188 46 L138 46Z','M194 16 L236 10 L236 50 L194 44Z','M242 12 L296 22 L296 38 L242 48Z']
def motorcito(e):return MOT%''.join(f'<path d="{p}" class="{"on" if EST[i]==e else ""}"/>' for i,p in enumerate(F))
def fig(n,c,k='',w=True):return f'<figure class="f {k} f-{n}"><img src="img/{n}.webp" alt="{html.escape(re.sub("[*]","",c))}"{" loading=lazy" if w else ""}><figcaption>{t(c)}</figcaption></figure>'
PA=[('.444','.158','Cara cóncava','recibe el empuje de los gases'),('.29','.354','Borde de ataque','el que da la cara a la llama'),('.605','.31','Orificios','por aquí sale el aire que lo protege'),('.817','.303','Borde de salida','fino, por donde se despiden los gases'),('.889','.657','Plataforma','el suelo por el que corre el gas'),('.461','.935','Pie de abeto','encaja en el disco y carga con todo')]
def partes(c):
    return '<figure class="f ancha partes f-partes"><div class="pw"><div class="ph"><img src="img/alabe.webp" alt="Álabe de turbina con sus partes numeradas">'+''.join(f'<b style="left:calc({x}*100%);top:calc({y}*100%)">{i+1}</b>' for i,(x,y,_,_) in enumerate(PA))+'</div><ol>'+''.join(f'<li><b>{i+1}</b><strong>{n}</strong><span>{d}</span></li>' for i,(_,_,n,d) in enumerate(PA))+f'</ol></div><figcaption>{t(c)}</figcaption></figure>'
def vivo(id,st,cw,cp,web):
    if not web or id=='motor':
        if id=='motor' and web:return f'<figure class="f ancha motor"><video src="motor.mp4" poster="img/motor-corte.webp" muted loop playsinline preload="none" data-auto aria-label="{t(cw)}"></video><figcaption>{t(cw)}</figcaption></figure>'
        return fig(st,cp,'ancha',web)
    if id=='defensas':return f'''<figure class="f ancha vivo" id="v-defensas"><canvas role="img" aria-label="Corte de un álabe rodeado de gases a 1.700 grados"></canvas><div class="mandos"><div class="sw"><button role="switch" aria-checked="true"><i></i>Aire por dentro</button><button role="switch" aria-checked="true"><i></i>Película de aire</button><button role="switch" aria-checked="true"><i></i>Piel de cerámica</button></div><div class="lectura" aria-live="off"><span class="grados">1.050 °C</span><span class="estado">Aguanta miles de horas</span><div class="escala"><em></em><u class="marca"></u></div><small><span>900</span><span class="fus">1.350 se funde</span><span>1.700</span></small></div></div><figcaption>{t(cw)}</figcaption></figure>'''
    lab={'fluencia':'Vida de la pieza','cristal':'Enfriamiento del molde'}[id]
    return f'<figure class="f vivo {"alta" if id=="cristal" else "ancha"}" id="v-{id}"><canvas role="img" aria-label="{html.escape(cw)}"></canvas><div class="pie"><div class="desl"><button type="button">Empezar</button><input type="range" min="0" max="1000" value="{880 if id=="fluencia" else 640}" aria-label="{lab}"></div><figcaption>{t(cw)}</figcaption></div></figure>'
def cuerpo(txt,web):
    o=[];first=True;cit=[]
    def fc():
        if cit:o.append('<blockquote class="doc">'+''.join(f'<p>{t(c)}</p>' for c in cit)+'</blockquote>');cit.clear()
    for l in txt.strip().split('\n'):
        l=l.strip()
        if not l:continue
        if l.startswith(':: '):cit.append(l[3:]);continue
        fc()
        if l.startswith('## '):o.append(f'<h2>{t(l[3:])}</h2>')
        elif l.startswith('>> '):o.append(f'<p class="cita">{t(l[3:])}</p>')
        elif l.startswith('[[fig '):p=l[6:-2].split('|');o.append(partes(p[1]) if p[0]=='alabe-partes' else fig(p[0],p[1],p[2],web))
        elif l.startswith('[[vivo '):p=l[7:-2].split('|');o.append(vivo(*p,web))
        elif l.startswith('{{'):a,b=l[2:-2].split('|',1);o.append(f'<aside class="nota"><h3>{t(a)}</h3><p>{t(b)}</p></aside>')
        else:o.append(f'<p{" class=lead" if first else ""}>{t(l)}</p>');first=False
    fc();return'\n'.join(o)
def piezas(web):
    P={};arts=[]
    for b in B:
        h,_,r=b.partition('\n')
        if h.startswith('art '):
            id,e,te,se,ti,en=h[4:].split('|');arts.append((id,e,te,se,ti,en,cuerpo(r,web)))
        else:
            k=h.strip();L=r.strip().split('\n')
            if k=='carta':P[k]=''.join(f'<p>{t(x)}</p>' for x in L if x)
            if k=='mitos':P[k]=f'<section class="mitos" id="mitos"><header><span class="sec">Mito o realidad</span><h1>{L[0]}</h1></header><div class="g">'+''.join('<div><h2>«%s»</h2><b class="ver">%s</b><p>%s</p></div>'%tuple(map(t,x.split('|'))) for x in L[1:])+'</div></section>'
            if k=='curios':P[k]=f'<section class="curios" id="curiosidades"><header><span class="sec">Curiosidades</span><h1>{L[0]}</h1></header><div class="g">'+''.join('<div><b>%s</b><h2>%s</h2><p>%s</p></div>'%tuple(map(t,x.split('|'))) for x in L[1:])+'</div></section>'
            if k=='efem':a,c=L[0].split('|');P[k]=f'<section class="efem" id="efemerides"><header><span class="sec">Efemérides</span><h1>{a}</h1><p>{c}</p></header><div class="g">'+''.join('<div><time>%s<b>%s</b></time><div><h2>%s</h2><p>%s</p></div></div>'%tuple(map(t,x.split('|'))) for x in L[1:])+'</div></section>'
            if k=='saber':P[k]=f'<section class="saber" id="saber"><header><h1>{L[0]}</h1></header><dl>'+''.join('<dt>%s</dt><dd>%s</dd>'%tuple(map(t,x.split('|'))) for x in L[1:])+'</dl></section>'
    return P,arts
def art(a,web):
    id,e,te,se,ti,en,c=a
    if id=='documento':return f'<article id="documento" class="art documento"><header><span class="sec">{se} · {te}</span><h1>{t(ti)}</h1><p class="ent">{t(en)}</p></header><div class="tx">{c}</div></article>'
    est=f'<div class="est">{motorcito(e)}<span>{e if e!="piloto" else "El inventor"}</span></div>'
    return f'''<article id="{id}" class="art a-{id}" data-t="{te}" data-e="{e if e!='piloto' else 'el inventor'}"><header class="ap"><img src="img/{AP[id]}.webp" alt=""{" loading=lazy" if web else ""}><div class="apt">{est}<div class="temp">{te}</div><span class="sec">{se}</span><h1>{t(ti)}</h1><p class="ent">{t(en)}</p></div></header><div class="tx">{c}</div></article>'''
def web():
    P,A_=piezas(True);ruta=''.join(f'<li><a href="#{a[0]}"><small>{a[1] if a[1]!="piloto" else "El inventor"}</small><b>{a[2]}</b><span>{t(a[4])}</span></a></li>' for a in A_ if a[0]!='documento')
    body=f'''<div class="barra"><a href="#portada">Bitácora <span>nº 11</span></a><span id="est"></span><b id="gr"></b></div><div class="prog"><i id="pr"></i></div>
<main><section class="cover" id="portada"><p class="mast">Bitácora</p><p class="ed">Bitácora del Almirante, para adultos <span>Nº 11</span> <span>26 de abril de 2027</span></p><img src="img/alabe.webp" alt="Álabe de turbina de alta presión con sus orificios de refrigeración"><div class="ct"><h1>El corazón<br>de fuego</h1><p>Cabe en una mano, trabaja dentro de una llama y de ella depende medio mundo. Historia de un álabe.</p><a class="play" href="#pelicula">Ver la película</a></div></section>
<section class="peli" id="pelicula"><video controls playsinline preload="metadata" poster="img/cartel.webp" src="el-corazon-de-fuego.mp4"></video><p>La película del número. Minuto y medio, con sonido. El álabe que se ve es el de la portada.</p></section>
<section class="carta"><h2>Carta del almirante</h2>{P['carta']}</section>
<nav class="ruta" aria-label="En este número"><img src="img/motor-corte.webp" alt="Motor de avión en corte"><h2>El camino del aire</h2><ol>{ruta}</ol><p class="mas"><a href="#documento">El documento</a><a href="#mitos">Mito o realidad</a><a href="#curiosidades">Curiosidades</a><a href="#efemerides">Efemérides</a><a href="#saber">Para saber más</a></p></nav>
{''.join(art(a,True) for a in A_)}{P['mitos']}{P['curios']}{P['efem']}{P['saber']}
<footer class="fin"><img src="img/alabe.webp" alt="" loading="lazy"><p>Bitácora del Almirante, la revista de Historia Total para adultos. La misma historia, contada para los más jóvenes, está en la Bitácora del Grumete.</p></footer></main>
<script src="laminas.js" defer></script><script>
const b=document.querySelector('.barra'),E=document.getElementById('est'),G=document.getElementById('gr'),P=document.getElementById('pr'),A=[...document.querySelectorAll('.art[data-t]')];
const C={{'15 °C':'#4c93c9','700 °C':'#a4472b','2.000 °C':'#ffe2ac','1.700 °C':'#ffb347','600 °C':'#c2391a','1907-1996':'#93a1ad'}};
const s=()=>{{const y=scrollY,h=document.documentElement.scrollHeight-innerHeight;P.style.width=y/h*100+'%';let c=null;for(const a of A)if(a.getBoundingClientRect().top<innerHeight*.5)c=a;const u=A[A.length-1].getBoundingClientRect().bottom;if(c&&u>innerHeight*.4){{E.textContent=c.dataset.e;G.textContent=c.dataset.t;P.style.background=G.style.color=C[c.dataset.t]||''}}else{{E.textContent=G.textContent=''}}b.classList.toggle('ve',y>innerHeight*.7)}};
addEventListener('scroll',s,{{passive:true}});s();
const q=matchMedia('(prefers-reduced-motion: reduce)').matches;document.querySelectorAll('video[data-auto]').forEach(v=>{{if(q){{v.controls=true;return}}new IntersectionObserver(e=>e[0].isIntersecting?v.play().catch(()=>{{}}):v.pause(),{{threshold:.2}}).observe(v)}});
</script>'''
    css=open(A+'/web/web.css').read()
    open(O+'/index.html','w').write(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>El corazón de fuego</title><meta name="claude:search" content="Revista digital en español, Bitácora del Almirante nº 11, dedicada a un álabe de turbina de avión. Lleva una película corta, seis artículos que siguen el camino del aire por un motor a reacción, tres láminas interactivas, curiosidades y efemérides. Aspecto de revista de ciencia e historia, en acero oscuro y naranja incandescente."><meta name="description" content="Bitácora del Almirante nº 11: historia de un álabe de turbina."><style>{css}</style></head><body>{body}</body></html>')
def pdf():
    P,A_=piezas(False);ruta=''.join(f'<li><small>{a[1] if a[1]!="piloto" else "El inventor"}</small><b>{a[2]}</b><span>{t(a[4])}</span></li>' for a in A_ if a[0]!='documento')
    fot=''.join(f'<figure><img src="img/foto{i}.webp"></figure>' for i in range(8))
    D={a[0]:a for a in A_}
    body=f'''<section class="cover pp"><p class="mast">Bitácora</p><p class="ed">Bitácora del Almirante, para adultos<span>Nº 11</span><span>26 de abril de 2027</span></p><img src="img/alabe.webp"><div class="ct"><h1>El corazón<br>de fuego</h1><p>Cabe en una mano, trabaja dentro de una llama y de ella depende medio mundo. Historia de un álabe.</p></div></section>
<section class="cartap pp"><div class="ci"><h2>Carta del almirante</h2>{P['carta']}</div><div class="cr"><img src="img/motor-corte.webp"><h2>El camino del aire</h2><ol>{ruta}</ol><p class="mas">Además: El documento, Mito o realidad, Curiosidades, Efemérides y Para saber más</p></div></section>
<section class="fotop pp"><h2>La película del número</h2><p>Minuto y medio, con sonido. Se ve en la edición web, en historiatotal.es, dentro de la Biblioteca. Estos son ocho de sus fotogramas.</p><div>{fot}</div></section>
{''.join(art(a,False) for a in A_ if a[0]!='documento')}<div class="serv">{art(D['documento'],False)}{P['mitos']}</div><div class="serv">{P['curios']}{P['saber']}</div><div class="serv">{P['efem']}</div>
<section class="contra pp"><img src="img/ap-mundo.webp"><p>Bitácora del Almirante, la revista de Historia Total para adultos.<br>La misma historia, contada para los más jóvenes, está en la Bitácora del Grumete.</p><b>historiatotal.es</b></section>'''
    os.makedirs(A+'/salida/pj',exist_ok=True)
    for f in os.listdir(O+'/img'):
        if f!='alabe.webp':
            i=Image.open(O+'/img/'+f).convert('RGB');i.thumbnail((1700,1700));i.save(O+'/pj/'+f[:-5]+'.jpg',quality=86)
    body=re.sub(r'img/((?!alabe\.)[\w-]+)\.webp',r'pj/\1.jpg',body)
    body=body.replace('../../#/','https://historiatotal.es/#/')
    open(O+'/print.html','w').write(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Bitácora del Almirante nº 11 · El corazón de fuego</title><style>{open(A+"/web/print.css").read()}</style></head><body>{body}</body></html>')
web()
if os.path.exists(A+'/web/print.css'):pdf()
