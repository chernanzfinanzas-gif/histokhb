"""Constructor común de la Bitácora del Almirante (web + impresión). Cada número pasa una configuración C (dict)."""
import re,html,os,subprocess
from PIL import Image
CO='/home/claude/rev/com/';RP='/home/claude/histokhb/'
def t(s):
    s=html.escape(s,quote=False);s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s);s=re.sub(r'(?<!\w)\*(.+?)\*',r'<i>\1</i>',s);return re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',s)
pl=lambda s:html.escape(re.sub(r'[*]|\[|\]\([^)]*\)','',s))
def conv(src,dst,w,q=84,box=None):
    if os.path.exists(dst) and (not os.path.exists(src) or os.path.getmtime(dst)>os.path.getmtime(src)):return
    i=Image.open(src)
    if box:i=i.crop(box)
    if i.mode!='RGBA':i=i.convert('RGB')
    if i.width>w:i=i.resize((w,round(i.height*w/i.width)),Image.LANCZOS)
    i.save(dst,quality=q,method=6)
def fuentes(O,C):
    F={'Shoulders':('shoulders',''),'News':('news',''),'NewsI':('news-i','font-style:italic;'),**C['fuentes']};o=''
    for k,(f,x) in F.items():
        subprocess.run(['cp',CO+f+'.woff2',O+'/'+f+'.woff2']);o+=f"@font-face{{font-family:{'News' if k=='NewsI' else k};src:url({f}.woff2);font-weight:100 900;{x}}}"
    for k,f,x in(('News','news-x',''),('News','news-ix','font-style:italic;')):subprocess.run(['cp',CO+f+'.woff2',O+'/']);o+=f'@font-face{{font-family:{k};src:url({f}.woff2);font-weight:100 900;unicode-range:U+0100-02FF;{x}}}'
    return o
def fig(n,c,k='',w=True):return f'<figure class="f {k} f-{n}"><img src="img/{n}.webp" alt="{pl(c)}"{" loading=lazy" if w else ""}><figcaption>{t(c)}</figcaption></figure>'
def tabla(L):
    f=[[t(c.strip()) for c in l.strip().strip('|').split('|')] for l in L if not re.match(r'^\|[-| :]+\|$',l)]
    return '<div class="tb"><table><tr>'+''.join(f'<th>{c}</th>' for c in f[0])+'</tr>'+''.join('<tr>'+''.join(f'<td data-h="{pl(f[0][i])}">{c}</td>' for i,c in enumerate(r))+'</tr>' for r in f[1:])+'</table></div>'
def desl(id,lab,bot,val=1000):return f'<div class="desl"><button type="button">{bot}</button><input type="range" min="0" max="1000" value="{val}" aria-label="{lab}"></div>'
def cuerpo(txt,web,C):
    o=[];first=True;cit=[];tb=[]
    def fc():
        if cit:o.append('<blockquote class="doc">'+''.join(f'<p>{t(c)}</p>' for c in cit)+'</blockquote>');cit.clear()
        if tb:o.append(tabla(tb));tb.clear()
    for l in txt.strip().split('\n'):
        l=l.strip()
        if not l:continue
        if l.startswith(':: '):cit.append(l[3:]);continue
        if l.startswith('|'):tb.append(l);continue
        fc()
        if l.startswith('## '):o.append(f'<h2>{t(l[3:])}</h2>')
        elif l.startswith('>> '):o.append(f'<p class="cita">{t(l[3:])}</p>')
        elif l.startswith('[[fig '):p=l[6:-2].split('|');o.append(fig(p[0],p[1],p[2] if len(p)>2 else 'ancha',web))
        elif l.startswith('[[vivo '):
            p=l[7:-2].split('|') # id|fija|pie web|pie impreso
            o.append(f'<figure class="f vivo ancha" id="v-{p[0]}"><canvas role="img" aria-label="{pl(p[2])}"></canvas>{C["vivos"][p[0]]}<figcaption>{t(p[2])}</figcaption></figure>' if web else fig(p[1],p[3],'ancha',False))
        elif l.startswith('{{'):a,*b=l[2:-2].split('|');o.append(f'<aside class="nota"><h3>{t(a)}</h3>'+''.join(f'<p>{t(x)}</p>' for x in b)+'</aside>')
        elif l.startswith('- '):o.append(f'<p class="li">{t(l[2:])}</p>')
        else:o.append(f'<p{" class=lead" if first else ""}>{t(l)}</p>');first=False
    fc();return '\n'.join(o)
def piezas(C,web):
    P={};A=[]
    for b in re.split(r'^@@',C['textos'],flags=re.M):
        if not b.strip():continue
        h,_,r=b.partition('\n')
        if h.startswith('art '):A.append((*h[4:].split('|'),cuerpo(r,web,C)));continue
        k=h.strip();L=[x for x in r.strip().split('\n') if x.strip()]
        if k=='carta':P[k]=''.join(f'<p>{t(x)}</p>' for x in L)
        if k=='mitos':P[k]=f'<section class="mitos" id="mitos"><header><span class="sec">Mito o realidad</span><h1>{L[0]}</h1></header><div class="g">'+''.join('<div><h2>«%s»</h2><b class="ver">%s</b><p>%s</p></div>'%tuple(map(t,x.split('|'))) for x in L[1:])+'</div></section>'
        if k=='curios':P[k]=f'<section class="curios" id="curiosidades"><header><span class="sec">Curiosidades</span><h1>{L[0]}</h1></header><div class="g">'+''.join('<div><b>%s</b><h2>%s</h2><p>%s</p></div>'%tuple(map(t,x.split('|'))) for x in L[1:])+'</div></section>'
        if k=='efem':a,c=L[0].split('|');P[k]=f'<section class="efem" id="efemerides"><header><span class="sec">Efemérides</span><h1>{a}</h1><p>{c}</p></header><div class="g">'+''.join('<div><time>%s<b>%s</b></time><div><h2>%s</h2><p>%s</p></div></div>'%tuple(map(t,x.split('|'))) for x in L[1:])+'</div></section>'
        if k=='saber':P[k]=f'<section class="saber" id="saber"><header><h1>{L[0]}</h1></header><dl>'+''.join('<dt>%s</dt><dd>%s</dd>'%tuple(map(t,x.split('|'))) for x in L[1:])+'</dl></section>'
    return P,A
def art(a,web,C):
    id,e,te,se,ti,en,c=a
    if id=='documento':return f'<article id="documento" class="art documento"><header><span class="sec">{se} · {te}</span><h1>{t(ti)}</h1><p class="ent">{t(en)}</p></header><div class="tx">{c}</div></article>'
    return f'''<article id="{id}" class="art a-{id}" data-t="{te}" data-e="{e}"><header class="ap"><img src="img/{C['ap'][id]}.webp" alt=""{" loading=lazy" if web else ""}><div class="apt"><div class="est">{C['icono'](id)}<span>{e}</span></div><div class="temp">{te}</div><span class="sec">{se}</span><h1>{t(ti)}</h1><p class="ent">{t(en)}</p></div></header><div class="tx">{c}</div></article>'''
def web(C,O,ff):
    P,A=piezas(C,True);ruta=''.join(f'<li class="a-{a[0]}"><a href="#{a[0]}"><small>{a[1]}</small><b>{a[2]}</b><span>{t(a[4])}</span></a></li>' for a in A if a[0]!='documento')
    body=f'''<div class="barra"><a href="#portada">Bitácora <span>nº {C['n']}</span></a><span id="est"></span><b id="gr"></b></div><div class="prog"><i id="pr"></i></div>
<main><section class="cover arte" id="portada"><img src="img/portada-arte.webp" alt="{C['alt_portada']}"><p class="mast">Bitácora</p><p class="ed">Bitácora del Almirante, para adultos <span>Nº {C['n']}</span> <span>{C['fecha']}</span></p><div class="ct"><h1>{C['titulo']}</h1><p>{C['bajada']}</p><a class="play" href="#pelicula">Ver la película</a></div></section>
<section class="peli" id="pelicula"><video controls playsinline preload="metadata" poster="img/cartel.webp" src="pelicula.mp4"></video><p>{C['pie_peli']}</p></section>
<section class="carta"><h2>Carta del almirante</h2>{P['carta']}</section>
<nav class="ruta" aria-label="En este número"><img src="img/ruta.webp" alt=""><h2>{C['ruta']}</h2><ol>{ruta}</ol><p class="mas"><a href="#documento">El documento</a><a href="#mitos">Mito o realidad</a><a href="#curiosidades">Curiosidades</a><a href="#efemerides">Efemérides</a><a href="#saber">Para saber más</a></p></nav>
{''.join(art(a,True,C) for a in A)}{P['mitos']}{P['curios']}{P['efem']}{P['saber']}
<footer class="fin"><p>Bitácora del Almirante, la revista de Historia Total para adultos. La misma historia, contada para los más jóvenes, está en la Bitácora del Grumete.</p></footer></main>
<script src="laminas.js" defer></script><script>
const b=document.querySelector('.barra'),E=document.getElementById('est'),G=document.getElementById('gr'),P=document.getElementById('pr'),A=[...document.querySelectorAll('.art[data-t]')];
const s=()=>{{const y=scrollY,h=document.documentElement.scrollHeight-innerHeight;P.style.width=y/h*100+'%';let c=null;for(const a of A)if(a.getBoundingClientRect().top<innerHeight*.5)c=a;const u=A[A.length-1].getBoundingClientRect().bottom;if(c&&u>innerHeight*.4){{E.textContent=c.dataset.e;G.textContent=c.dataset.t;P.style.background=G.style.color=getComputedStyle(c).getPropertyValue('--t')}}else{{E.textContent=G.textContent=''}}b.classList.toggle('ve',y>innerHeight*.7)}};
addEventListener('scroll',s,{{passive:true}});s();
</script>'''
    css=ff+C['vars']+open(CO+'web-a.css').read()+open(CO+'web-a2.css').read()+C.get('css','')
    open(O+'/index.html','w').write(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{C["tit"]}</title><meta name="description" content="Bitácora del Almirante nº {C["n"]}: {pl(C["bajada"])}"><style>{css}</style></head><body>{body}</body></html>')
def pdf(C,O,ff,sal):
    P,A=piezas(C,False);D={a[0]:a for a in A};ruta=''.join(f'<li class="a-{a[0]}"><small>{a[1]}</small><b>{a[2]}</b><span>{t(a[4])}</span></li>' for a in A if a[0]!='documento')
    fot=''.join(f'<figure><img src="img/foto{i}.webp"></figure>' for i in range(8))
    body=f'''<section class="cover arte pp"><img src="img/portada-arte.webp"><p class="mast">Bitácora</p><p class="ed">Bitácora del Almirante, para adultos<span>Nº {C['n']}</span><span>{C['fecha']}</span></p><div class="ct"><h1>{C['titulo']}</h1><p>{C['bajada']}</p></div></section>
<section class="cartap pp"><div class="ci"><h2>Carta del almirante</h2>{P['carta']}</div><div class="cr"><img src="img/ruta.webp"><h2>{C['ruta']}</h2><ol>{ruta}</ol><p class="mas">Además: El documento, Mito o realidad, Curiosidades, Efemérides y Para saber más</p></div></section>
<section class="fotop pp"><h2>La película del número</h2><p>Se ve, con sonido, en la edición web: historiatotal.es, dentro de la Biblioteca. Estos son ocho de sus fotogramas.</p><div>{fot}</div></section>
{''.join(art(a,False,C) for a in A if a[0]!='documento')}<div class="serv">{art(D['documento'],False,C)}{P['saber']}</div><div class="serv">{P['mitos'].replace('class="mitos"','class="mitos m1"')}{P['curios']}</div><div class="serv">{P['efem']}</div>
<section class="contra pp"><img src="img/{C['contra']}.webp"><p>Bitácora del Almirante, la revista de Historia Total para adultos.<br>La misma historia, contada para los más jóvenes, está en la Bitácora del Grumete.</p><b>historiatotal.es</b></section>'''
    imprime(O,body,ff+C['vars']+f':root{{--pie:"Bitácora del Almirante nº {C["n"]} · {C["tit"]}"}}'+open(CO+'print-a.css').read()+open(CO+'print-a2.css').read()+C.get('css_pdf',''),f'Bitácora del Almirante nº {C["n"]} · {C["tit"]}',sal,JSA)
JSA="()=>[...document.querySelectorAll('.serv')].map(e=>{let z=1;while(e.getBoundingClientRect().height>972&&z>.72){z-=.02;[...e.children].forEach(x=>x.style.zoom=z)}return z.toFixed(2)}).join(' ')"
def imprime(O,body,css,tit,sal,js=None):
    body=body.replace(' loading="lazy"','').replace(' loading=lazy','')
    body=body.replace('../../#/','https://historiatotal.es/#/')
    os.makedirs(O+'/pj',exist_ok=True)
    for f in set(re.findall(r'img/([\w-]+)\.webp',body+css)):
        i=Image.open(f'{O}/img/{f}.webp')
        if i.mode!='RGBA':
            i.thumbnail((1700,1700));i.save(f'{O}/pj/{f}.jpg',quality=86);body=body.replace(f'img/{f}.webp',f'pj/{f}.jpg');css=css.replace(f'img/{f}.webp',f'pj/{f}.jpg')
    open(O+'/print.html','w').write(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{tit}</title><style>{css}</style></head><body>{body}</body></html>')
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':1000} if 'pag ' in body else {'width':673,'height':1000});pg.emulate_media(media='print');pg.goto('file://'+O+'/print.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(1200);js and print(pg.evaluate(js));pg.pdf(path=sal,prefer_css_page_size=True,print_background=True)
def hacer(C,O,sal,que='wp'):
    os.makedirs(O+'/img',exist_ok=True)
    for d,x in C['imgs'].items():conv(x[0],f'{O}/img/{d}.webp',x[1] if len(x)>1 else 1600,box=x[2] if len(x)>2 else None)
    ff=fuentes(O,C);subprocess.run(['/home/claude/b11/node_modules/.bin/esbuild',C['js'],'--bundle','--format=iife','--minify','--outfile='+O+'/laminas.js','--log-level=error'],check=True)
    if 'w' in que:web(C,O,ff)
    if 'p' in que:pdf(C,O,ff,sal)
