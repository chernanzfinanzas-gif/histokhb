"""Constructor común de la Bitácora del Grumete. C['secciones']=[(id,color,título,[bloques],dibujo de Ammo o None)]
Bloques: ('p',txt) ('im',nombre,pie) ('juego',html,nombre fija,pie impreso) ('voz',txt) ('su',txt) ('mat',lista) ('pasos',id,lista) ('ojo',txt) ('tar',[(cab,tit,txt)]) ('cam',[(tit,txt)]) ('man',svg,txt web) ('html',web,impreso) ('hoja',clase,título) = página nueva solo en el PDF"""
import re,html,os,subprocess
from PIL import Image
import alm
from alm import CO,RP,conv
b=lambda s:re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
P=lambda s:''.join(f'<p>{b(x)}</p>' for x in s.strip().split('\n') if x.strip())
ON='<svg class="onda" viewBox="0 0 1200 60" preserveAspectRatio="none" aria-hidden="true"><path d="M0 60V30Q75 0 150 30T300 30T450 30T600 30T750 30T900 30T1050 30T1200 30V60Z"/></svg>'
def im(n,c=''):return f'<figure class="lam l-{n}"><img src="img/{n}.webp" alt="{html.escape(re.sub("[*]","",c))}" loading="lazy">'+(f'<figcaption>{c}</figcaption>' if c else '')+'</figure>'
def pasos(id,L,web):return '<ol class="pasos">'+''.join('<li>'+(f'<label><input type="checkbox" id="{id}{i}"><i>{i+1}</i><span>{b(x)}</span></label>' if web else f'<i>{i+1}</i><span>{b(x)}</span>')+'</li>' for i,x in enumerate(L))+'</ol>'
def tar(L):return '<div class="cur">'+''.join(f'<div class="k{i%6}"><b>{a}</b><h3>{t}</h3><p>{b(x)}</p></div>' for i,(a,t,x) in enumerate(L))+'</div>'
def cam(L):return '<ol class="cam">'+''.join(f'<li class="k{i%6}"><h3>{a}</h3><p>{b(x)}</p></li>' for i,(a,x) in enumerate(L))+'</ol>'
def blo(B,web):
    k=B[0]
    if k=='p':return P(B[1])
    if k=='im':return im(B[1],B[2] if len(B)>2 else '')
    if k=='juego':return B[1] if web else (im(B[2],B[3]) if B[2] else '')
    if k=='voz':return '<aside class="voz"><h3>Para leer en voz alta a los más pequeños</h3>'+''.join(f'<p>{x}</p>' for x in B[1].split('\n'))+'</aside>'
    if k=='su':return f'<h3 class="su">{B[1]}</h3>'
    if k=='mat':return '<ul class="mat">'+''.join(f'<li>{x}</li>' for x in B[1])+'</ul>'
    if k=='pasos':return pasos(B[1],B[2],web)
    if k=='ojo':return '<p class="ojo">'+re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',B[1])+'</p>'
    if k=='tar':return tar(B[1])
    if k=='cam':return cam(B[1])
    if k=='man':return (f'<div class="man ap">{B[1]}<p>{b(B[2])}</p></div>' if web else B[1])
    if k=='html':return B[1] if web else B[2]
    return ''
def boton(id,n,L,cl='',dice=''):return f'<div class="juego {cl}" id="{id}"><canvas role="img" aria-label="{n}"></canvas><div class="bots">'+''.join(f'<button type="button" class="k{i%6}" aria-pressed="false"><b>{a}</b>{t}</button>' for i,(a,t) in enumerate(L))+f'</div><p class="dice" aria-live="polite">{dice}</p></div>'
def efe(E):return '<div class="efe">'+''.join(f'<div class="k{i%6}"><b>{d}</b><strong>{y}</strong><p>{x}</p></div>' for i,(d,y,x) in enumerate(E))+'</div>'
def web(C,O,ff):
    am=lambda n:f'<img class="am" src="img/ammo-{n}.webp" alt="" loading="lazy">' if n else ''
    sec=lambda id,col,ti,cu,a='':f'<section id="{id}" class="s {col}">{ON}<div class="in"><header>{a}<h2>{ti}</h2></header>{cu}</div></section>'
    ix=''.join(f'<li><a class="k{i%6}" href="#{a}"><b>{i+1}</b>{t}</a></li>' for i,(a,t) in enumerate(C['indice']))
    S=''.join(sec(id,col,ti,''.join(blo(x,True) for x in B),am(a)) for id,col,ti,B,a in C['secciones'])
    qz='<div class="qz">'+''.join(f'<fieldset data-ok="{o}"><legend>{q}</legend>'+''.join(f'<button type="button">{r}</button>' for r in rs)+'<p aria-live="polite"></p></fieldset>' for q,rs,o in C['concurso'])+'</div><p class="nota" id="nota" aria-live="polite"></p>'
    B=f'''<main><section class="cover"><div class="nb n1"></div><div class="nb n2"></div><div class="nb n3"></div><div class="ct"><p class="mast">Bitácora</p><p class="ed">del Grumete, para niños de 8 a 12 años</p><h1>{C['tit']}</h1><p class="num">Nº {C['n']}. {C.get('sale','Sale el')} {C['fecha']}</p><a class="btn" href="#peli">Ver la película</a></div><div class="arte"><img src="img/portada-arte.webp" alt="{C['alt_portada']}"><span>{C['tit']}</span></div></section>
<section id="peli" class="s rojo">{ON}<div class="in"><div class="tele"><i></i><i></i><video controls playsinline preload="metadata" poster="img/cartel.webp" src="pelicula.mp4"></video></div><p class="bajo">{C['pie_peli']}</p></div></section>
<section id="hola" class="s crema">{ON}<div class="in dosc"><img src="img/{C['hola_img']}.webp" alt="Ammo saluda"><div class="globot">{P(C['hola'])}</div></div><nav class="in" aria-label="En este número"><ol class="ix">{ix}</ol></nav></section>
{S}{sec('curiosidades','amarillo','Las curiosidades de Ammo',tar(C['curios']))}{sec('concurso','rojo','El concurso de los grumetes',qz)}{sec('efemerides','crema','Estos días, hace muchos años',efe(C['efem']))}
<section class="s adios">{ON}<div class="in dosc"><img class="des" src="img/despedida.webp" alt="{C['alt_adios']}"><div><h2>{C['adios'][0]}</h2><p>{C['adios'][1]}</p><p class="bajo">Bitácora del Grumete es la revista de Historia Total para niños. Los mayores tienen la suya: Bitácora del Almirante.</p></div></div></section></main><script src="laminas.js" defer></script>'''
    open(O+'/index.html','w').write(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{C["tit"]}</title><meta name="description" content="Bitácora del Grumete nº {C["n"]}: {C["tit"]}"><style>{ff}{open(CO+"web-g.css").read()}.man.ap{{display:block}}.man.ap .plant,.man.ap svg{{max-width:560px;margin:0 auto 20px;display:block;width:100%;height:auto}}{C.get("css","")}</style></head><body>{B}</body></html>')
def pdf(C,O,ff,sal):
    n=[0];o=[]
    def pg(col,ti,cu,k=''):n[0]+=1;return f'<section class="pag {col} {k}">'+(f'<h2>{ti}</h2>' if ti else '')+cu+(f'<b class="np">{n[0]}</b>' if 'llena' not in k else '')+'</section>'
    ix=''.join(f'<li class="k{i%6}"><b>{i+1}</b>{t}</li>' for i,(a,t) in enumerate(C['indice']))
    o.append(pg('cielo','',f'<p class="mast">Bitácora</p><p class="ed">del Grumete, para niños de 8 a 12 años</p><p class="num">Nº {C["n"]}<br>{C["fecha"]}</p><div class="pie"><h1>{C["tit"]}</h1></div>','llena port'))
    o.append(pg('crema','',f'<div class="hh"><img src="img/{C["hola_img"]}.webp"><div class="globot">{P(C["hola"])}</div></div><h2>En este número</h2><ol class="ix">{ix}</ol>','g'))
    o.append(pg('rojo','La película, en viñetas','<p>La peli con música se ve en historiatotal.es, dentro de la Biblioteca. ¡Pide a un mayor que te la ponga!</p><div class="vin">'+''.join(f'<figure><img src="img/vin{i}.webp"></figure>' for i in range(8))+'</div>'))
    for id,col,ti,B,a in C['secciones']:
        cu='';k='g';t=ti;c=col
        for x in B:
            if x[0]=='hoja':
                o.append(pg(c,t,cu,k));cu='';k=x[1];t=x[2] or ti;c=x[3] if len(x)>3 else col
            elif x[0]=='clase':k=x[1]
            else:cu+=blo(x,False)
        o.append(pg(c,t,cu,k))
    o.append(pg('amarillo','Las curiosidades de Ammo',tar(C['curios'])+(f'<img class="amp" src="img/ammo-{C["amp"]}.webp">' if C.get('amp') else ''),'g'))
    Q=C['concurso'];o.append(pg('rojo','El concurso de los grumetes','<div class="qz">'+''.join(f'<div><h3>{i+1}. {q}</h3><ul>'+''.join(f'<li>{r}</li>' for r in rs)+'</ul></div>' for i,(q,rs,_) in enumerate(Q))+'</div><div class="pq"><p class="sol">Soluciones: '+'. '.join(f'{i+1}, {rs[k].lower()}' for i,(q,rs,k) in enumerate(Q))+'.</p><img src="img/ammo-copa.webp"></div>','g'))
    o.append(pg('crema','Estos días, hace muchos años',efe(C['efem']),'g'))
    o.append(pg('adios','',f'<div class="pie"><h1>{C["adios"][0]}</h1><p>{C["adios"][1]}</p><p>historiatotal.es</p></div>','llena fin'))
    css=ff+open(CO+'print-g.css').read().replace('pj/portada-arte.jpg','img/portada-arte.webp').replace('pj/despedida.jpg','img/despedida.webp')+'.pag>*{flex-shrink:0}.fin .pie p{display:table;margin:0 auto 3mm;background:#fff;border:var(--b);border-radius:7mm;padding:2mm 7mm;max-width:165mm}.port .ed,.port .num{-webkit-text-stroke:1.6mm #ffffffd9;paint-order:stroke fill}.pag>svg{display:block;width:176mm;height:auto;margin:0 auto}'+C.get('css_pdf','')
    # cada página se ajusta sola: encoge si se sale, crece si sobra sitio
    js="""()=>[...document.querySelectorAll('.pag:not(.llena)')].map((e,i)=>{const H=[...e.querySelectorAll(':scope>*:not(.np)')],c=getComputedStyle(e),alto=()=>H.reduce((s,x)=>s+x.getBoundingClientRect().height+parseFloat(getComputedStyle(x).marginTop)+parseFloat(getComputedStyle(x).marginBottom),0),max=e.clientHeight-parseFloat(c.paddingTop)-parseFloat(c.paddingBottom);const T=H.filter(x=>x.tagName!=='H2'&&x.tagName!=='svg');let z=1;const pon=()=>T.forEach(x=>x.style.zoom=z);while(alto()>max&&z>.7){z-=.02;pon()}if(z===1){while(alto()<max*.9&&z<1.22){z+=.02;pon()}if(alto()>max){z-=.02;pon()}}return (i+2)+':'+z.toFixed(2)+' '+Math.round(alto()/max*100)+'%'}).join('  ')"""
    alm.imprime(O,''.join(o),css,f'Bitácora del Grumete nº {C["n"]} · {C["tit"]}',sal,js)
def hacer(C,O,sal,que='wp'):
    import fichas_g;fichas_g.pon(C)
    os.makedirs(O+'/img',exist_ok=True)
    for d,x in C['imgs'].items():conv(x[0],f'{O}/img/{d}.webp',x[1] if len(x)>1 else 1400,box=x[2] if len(x)>2 else None)
    for k in {a for *_,a in C['secciones'] if a}|{'copa'}|({C['amp']} if C.get('amp') else set()):conv(CO+f'ammo-{k}.png',f'{O}/img/ammo-{k}.webp',700)
    ff=''
    for k,f in(('Fredoka','fredoka'),('Nunito','nunito')):subprocess.run(['cp',CO+f+'.woff2',O]);ff+=f'@font-face{{font-family:{k};src:url({f}.woff2);font-weight:200 1000}}'
    for k,f in(('Fredoka','fredoka-x'),('Nunito','nunito-x')):subprocess.run(['cp',CO+f+'.woff2',O]);ff+=f'@font-face{{font-family:{k};src:url({f}.woff2);font-weight:200 1000;unicode-range:U+0100-02FF}}'
    subprocess.run(['/home/claude/b11/node_modules/.bin/esbuild',C['js'],'--bundle','--format=iife','--minify','--outfile='+O+'/laminas.js','--log-level=error'],check=True)
    if 'w' in que:web(C,O,ff)
    if 'p' in que:pdf(C,O,ff,sal)
