#!/usr/bin/env python3
"""Monta un libro de divulgación con tablas, recuadros y gráficos: web (lector de Woy 3), PDF A5 y EPUB.
Uso: montar.py conf.py"""
import sys,re,os,subprocess,html,shutil,json,importlib.util
from bs4 import BeautifulSoup
def mod(f,n):
    s=importlib.util.spec_from_file_location(n,f);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
C=mod(sys.argv[1],'c'); GL=mod(C.GLOS,'g')
R='/home/claude/chernanzfinanzas-gif/histokhb/'; OUT=f'salida/{C.SLUG}'; os.makedirs(OUT+'/img',exist_ok=True)
def md(t): return subprocess.run(['pandoc','-f','markdown-smart+pipe_tables','-t','html','--wrap=none','--columns=20000'],input=t,capture_output=True,text=True,check=True).stdout
def limpia(s):
    s=re.split(r'\n---\n+\*Notas de documentación',s)[0]
    return s.strip()
def cuerpo(f,cid):
    s=limpia(open(f'{C.SRC}/{f}').read()); L=s.split('\n',1); tit=L[0].lstrip('# ').strip(); s=L[1].strip()
    num=''; m=re.match(r'Capítulo (\d+) · (.*)',tit)
    if m: num,tit=m.groups()
    tit=tit.replace('Coca-Cola','<span style="white-space:nowrap">Coca-Cola</span>')
    ent='';m=re.match(r'\*([^*\n]+)\*\n',s)
    if m and num: ent=m.group(1); s=s[m.end():]
    s=re.sub(r'\n---\n','\n',s)
    for ancla,img,pie in C.FIGS.get(cid,[]):
        assert s.count(ancla)==1,(cid,ancla,s.count(ancla))
        i=s.index(ancla)+len(ancla); j=s.find('\n\n',i); j=len(s) if j<0 else j
        if ancla.startswith('## '): j=s.index(ancla)
        s=s[:j]+f'\n\n<figure class="graf"><img src="img/{img}.webp" alt="{html.escape(pie,quote=True)}"/><figcaption>{pie}</figcaption></figure>\n'+s[j:]
    h=md(s); b=BeautifulSoup(h,'html.parser')
    for q in b.find_all('blockquote'):
        t=q.get_text(' ',strip=True); q.name='div'
        if q.find('h3'):
            q['class']='caja'; 
            for x in q.find_all('h3'): x.name='p'; x['class']='cj'; x.attrs.pop('id',None)
        elif re.match(r'Regla \d+',t): q['class']='regla'
        else:
            q['class']='carta'; p=q.find('p')
            if p and p.find('strong') and len(p.get_text())==len(p.find('strong').get_text()): p['class']='ct'
    for tb in b.find_all('table'):
        th=tb.find('thead')
        if th and not th.get_text(strip=True): th.decompose()
        for c in tb.find_all(['td','th']):
            st=c.attrs.pop('style',None)
            c.attrs.pop('align',None)
            if re.match(r'^[−–\-+]?[\d.,]+( ?[%€$]| ×| veces)?$',c.get_text(strip=True).replace('\xa0',' ')): c['class']='n'
        if len(tb.find_all('tr'))<=9: tb['class']='corta'
        for g in tb.find_all('colgroup'): g.decompose()
    for x in b.find_all(['h2','h3']): x.attrs.pop('id',None)
    r=str(b)
    r=re.sub(r'(?<![/\w])((?:berkshirehathaway\.com/letters/|givingpledge\.org|ivey\.uwo\.ca)[\w./-]*[\w/])',lambda m:f'<a href="https://www.{m.group(1)}">{m.group(1)}</a>',r)
    r=re.sub(r'(\d) (%|€|\$)','\\1\u00a0\\2',r)
    return dict(id=cid,num=num,tit=tit,ent=ent,h=r)
S=[cuerpo(f,f[:-3]) for f in C.CAPS]
def glosario():
    g=[];o='<p class="ent">Las palabras que pueden necesitar una aclaración.</p>'
    for gr,t,fs,d in GL.G:
        if gr not in g: g.append(gr)
    for gr in g:
        o+=f'<h2>{gr}</h2>'+''.join(f'<p class="gls"><b>{html.escape(t)}.</b> {html.escape(d)}</p>' for g2,t,fs,d in GL.G if g2==gr)
    return dict(id='glosario',num='',tit='Glosario',ent='',h=o)
CRED='Idea y guion: Carlos Hernanz. Investigación y desarrollo: Claude'
def lam(cid,ext='webp'):
    p=f'{C.IMG}/{cid}.{ext}'; return f'<img class="lam" src="img/{cid}.{ext}" alt=""/>' if os.path.exists(p) else ''
def sec(c,ext='webp',num=True):
    h=c['h'] if ext=='webp' else c['h'].replace('.webp"',f'.{ext}"')
    n=f'<div class="num">Capítulo {c["num"]}</div>' if c['num'] else ''
    e=f'<p class="ent">{c["ent"]}</p>' if c['ent'] else ''
    return f'<section class="cap" id="c-{c["id"]}">{n}<h1>{c["tit"]}</h1>{e}{lam(c["id"],ext)}{h}</section>'
for f in os.listdir(C.IMG):
    if f.endswith('.webp'): shutil.copy(f'{C.IMG}/{f}',OUT+'/img/')
CSSC=f'''
table{{border-collapse:collapse;margin:14px 0 16px;width:100%;font:.8em/1.35 Nunito,sans-serif}}
th{{text-align:left;font-weight:700;color:var(--titulo);border-bottom:1.5px solid var(--acento);padding:5px 6px;vertical-align:bottom}}
td{{border-bottom:1px solid color-mix(in srgb,var(--suave) 35%,transparent);padding:6px;vertical-align:top}}
td.n{{white-space:nowrap;font-variant-numeric:tabular-nums}}
.caja,.carta,.regla{{margin:18px 0;padding:12px 16px 6px;border-radius:8px;-webkit-box-decoration-break:clone;box-decoration-break:clone}}
.caja{{background:color-mix(in srgb,var(--acento) 11%,var(--papel))}}
.cj{{font:700 .78em Nunito,sans-serif;letter-spacing:1.5px;text-transform:uppercase;color:var(--acento);margin:0 0 6px}}
.carta{{border:1px solid color-mix(in srgb,var(--suave) 55%,transparent)}}
.ct{{font-size:1.1em;color:var(--titulo);text-align:left}}
.regla{{border:0;border-top:2px solid var(--oro);border-bottom:2px solid var(--oro);border-radius:0;text-align:center}}.regla p{{text-align:center;font-size:1.1em}}
figure.graf{{margin:16px 0;break-inside:avoid}}figure.graf img{{width:100%;display:block;border-radius:6px;border:1px solid color-mix(in srgb,var(--suave) 25%,transparent)}}
figcaption{{font-style:italic;font-size:.82em;color:var(--suave);text-align:center;margin-top:5px}}
main a{{color:var(--acento)}}.gls{{text-align:left}}ol,ul{{padding-left:1.3em}}
'''
# ---------- WEB ----------
W=open(R+'biblioteca/woy-3/index.html').read()
old='Woy. Parte 3: La última estrofa'
W=re.sub(r'<div class="port">.*?</div>',lambda _:f'<div class="port"><img src="img/portada.webp" alt="{C.TIT}. {C.SUB}. {CRED}"/></div>',W,count=1,flags=re.S)
a=W.index('<section class="cap"'); b=W.rindex('</section>')+10
secs=S+[glosario()]
W=W[:a]+'\n'.join(sec(c) for c in secs)+W[b:]
idx=''.join(f'''<li><a href="#" onclick="H.a('c-{c['id']}');return false">{(c['num']+'. ') if c['num'] else ''}{c['tit']}</a></li>''' for c in secs)
W=re.sub(r'(<h3>Índice</h3><ul>).*?(</ul>)',lambda m:m.group(1)+idx+m.group(2),W,count=1,flags=re.S)
W=W.replace(old,C.TIT).replace("woy3_",C.SLUG.replace('-','')+'_').replace('woy-3.pdf',C.SLUG+'.pdf').replace('woy-3.epub',C.SLUG+'.epub').replace('woy-3',C.SLUG)
for x,y in C.COL: 
    assert x in W,x; W=W.replace(x,y)
W=W.replace('.gl{text-decoration',CSSC+'\nbody.libro figure.graf img{max-height:calc(var(--ph) * .62);width:auto;max-width:100%;margin:0 auto}body.libro table,body.libro .regla{break-inside:avoid}\n.gl{text-decoration',1)
W=W.replace("querySelectorAll('#hojas p,#hojas h1,#hojas img')","querySelectorAll('#hojas p,#hojas h1,#hojas img,#hojas tr,#hojas li')")
# glosario propio: se quitan los datos del modelo y se aplica con la herramienta del repositorio
i=W.rindex('<script>',0,W.index('const GL=[')); j=W.index('</script>',i)+9; resto=W[i:j]; W=W[:i]+W[j:]
W=re.sub(r'<div id="dicw" class="dicw hide"></div>','',W)
DESC=re.search(r'(function DESC.*?)(?=</script>)',resto,re.S)
if 'DESC' not in W.split('<script>',1)[1] and DESC: print('ojo: DESC iba en el bloque del glosario')
open(OUT+'/index.html','w').write(W)
print(subprocess.run(['python3',R+'herramientas/glosarios-biblioteca/aplicar_glosario.py',OUT+'/index.html',C.GLOS],capture_output=True,text=True))
W=open(OUT+'/index.html').read()
assert 'Woy' not in W and 'woy' not in W, re.findall(r'.{30}[Ww]oy.{30}',W)[:3]
print('DESC definido:', bool(re.search(r'function DESC|DESC=|DESC\(\)\{',W)))
# ---------- PDF ----------
F=os.path.abspath('node_modules/@fontsource'); 
ff=''.join(f"@font-face{{font-family:'{n}';font-weight:{w};font-style:{s};src:url(file://{F}/{p}/files/{p}-{sub}-{w}-{s}.woff2)}}" for n,p,ws in (('EB Garamond','eb-garamond',[(400,'normal'),(600,'normal'),(400,'italic'),(600,'italic')]),('Nunito','nunito',[(400,'normal'),(700,'normal')])) for w,s in ws for sub in ('latin',))
c=C.PDFCOL
CP=ff+f'''@page{{size:A5;margin:17mm 15mm 18mm;@bottom-center{{content:counter(page);font:9pt Nunito;color:#8a7f70}}@top-center{{content:string(cap);font:7.5pt Nunito;letter-spacing:1px;color:#8a7f70;text-transform:uppercase}}}}
@page port{{margin:0;@bottom-center{{content:none}}@top-center{{content:none}}}}@page cred{{@bottom-center{{content:none}}@top-center{{content:none}}}}@page :blank{{@bottom-center{{content:none}}@top-center{{content:none}}}}
body{{font:11pt/1.42 'EB Garamond',serif;color:#2a2622;hyphens:auto}}
.port{{page:port;margin:-8px 0 0 -8px}}.port img{{width:148mm;height:210mm;object-fit:cover;display:block}}
.cred{{page:cred;break-before:page;text-align:center;padding-top:45mm}}.cred h1{{string-set:none;font-size:25pt}}.cred p{{text-align:center}}.cred .peq{{font-size:9.5pt;margin-top:45mm;color:#6f6354}}
.indice{{break-before:page}}.indice p{{text-align:left;margin:0 0 2.2mm}}.indice a{{color:inherit;text-decoration:none}}.indice a::after{{content:leader('.') target-counter(attr(href),page);}}
.cap{{break-before:page}}.num{{font:700 8pt Nunito;letter-spacing:3px;text-transform:uppercase;color:{c[1]};text-align:center;margin-top:10mm}}
h1{{font-weight:600;font-size:21pt;line-height:1.12;color:{c[0]};text-align:center;margin:2mm 0 3mm;string-set:cap content();hyphens:none}}
h2{{font-weight:600;font-size:14pt;color:{c[0]};margin:6mm 0 1.5mm;break-after:avoid;hyphens:none}}h3{{font:700 9pt Nunito;letter-spacing:1px;color:{c[1]};text-transform:uppercase;margin:6mm 0 2mm;break-after:avoid}}
p{{margin:0 0 2.2mm;text-align:justify;orphans:2;widows:2}}.ent{{font-style:italic;text-align:center;color:#7d7060;margin-bottom:6mm}}
.lam{{display:block;width:100%;margin:0 0 5mm;border-radius:2px}}
table{{border-collapse:collapse;width:100%;font:8.6pt/1.3 Nunito;margin:3mm 0 4mm;hyphens:none}}tr,table.corta{{break-inside:avoid}}th{{text-align:left;color:{c[0]};border-bottom:1.2pt solid {c[1]};padding:1.3mm 1.5mm;vertical-align:bottom}}td{{border-bottom:.5pt solid #d8cdb9;padding:1.3mm 1.5mm;vertical-align:top}}td.n{{white-space:nowrap}}
.caja,.carta{{padding:3.5mm 4mm 1.5mm;margin:4mm 0;border-radius:2mm;box-decoration-break:clone}}.caja{{background:{c[2]}}}.carta{{border:.6pt solid #b9ac95}}.cj{{font:700 8pt Nunito;letter-spacing:1.2px;text-transform:uppercase;color:{c[1]};break-after:avoid}}.ct{{font-size:12pt;color:{c[0]};text-align:left;break-after:avoid}}
.regla{{border-top:1.2pt solid #d9b25a;border-bottom:1.2pt solid #d9b25a;padding:3mm 2mm 1mm;margin:3mm 0;break-inside:avoid}}.regla p{{text-align:center;font-size:12pt;hyphens:none}}
figure{{margin:4mm 0;break-inside:avoid}}figure img{{width:100%}}figcaption{{font-style:italic;font-size:9pt;color:#7d7060;text-align:center}}
a{{color:{c[1]};text-decoration:none}}ul,ol{{padding-left:5mm;margin:0 0 3mm}}li{{margin-bottom:1mm}}.gls{{text-align:left}}'''
ind='<div class="indice"><h1>Índice</h1>'+''.join(f'<p><a href="#c-{x["id"]}">{(x["num"]+". ") if x["num"] else ""}{x["tit"]}</a></p>' for x in secs)+'</div>'
H=f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{C.TIT}</title><meta name="author" content="Carlos Hernanz"><style>{CP}</style></head><body><div class="port"><img src="img/portada.png"></div><div class="cred"><h1>{C.TIT}</h1><p><i>{C.SUB}</i></p><p class="peq">Idea y guion: Carlos Hernanz<br>Investigación y desarrollo: Claude<br><br>HistoKHB – Historia Total · historiatotal.es<br>{C.PIE}</p></div>{ind}{"".join(sec(x,"png") for x in secs)}</body></html>'
import weasyprint
weasyprint.HTML(string=H.replace('src="img/',f'src="file://{os.path.abspath(C.IMG)}/')).write_pdf(f'{OUT}/{C.SLUG}.pdf',optimize_images=True,jpeg_quality=85,dpi=200)
# ---------- EPUB ----------
E=''.join(f'<h1>{(x["num"]+". ") if x["num"] else ""}{x["tit"]}</h1>'+(f'<p class="ent">{x["ent"]}</p>' if x['ent'] else '')+lam(x['id'],'jpg')+x['h'].replace('.webp"','.jpg"') for x in secs)
os.makedirs('tmp',exist_ok=True); open('tmp/e.html','w').write(f'<html><head><title>{C.TIT}</title></head><body>{E.replace("src=\"img/",f"src=\"{os.path.abspath(C.IMG)}/")}</body></html>')
open('tmp/e.css','w').write(open(R+'herramientas/glosarios-biblioteca/epub.css').read()+f'''
h2{{font-size:1.15em}}table{{border-collapse:collapse;width:100%;font-size:.85em;margin:1em 0}}th{{text-align:left;border-bottom:1px solid {c[1]};padding:.3em}}td{{border-bottom:1px solid #ccc;padding:.3em;vertical-align:top;text-align:left}}
.caja{{background:{c[2]};color:#2a2622;padding:.7em 1em;margin:1em 0}}.carta{{border:1px solid #b9ac95;padding:.7em 1em;margin:1em 0}}.cj{{font-weight:bold;text-transform:uppercase;font-size:.85em}}.ct{{font-size:1.1em;text-align:left}}.regla{{border-top:2px solid #d9b25a;border-bottom:2px solid #d9b25a;padding:.6em;text-align:center;margin:1em 0}}figure{{margin:1em 0;text-align:center}}figure img{{max-width:100%}}figcaption{{font-style:italic;font-size:.85em}}''')
subprocess.run(['pandoc','tmp/e.html','-f','html','-t','epub3','-o',f'{OUT}/{C.SLUG}.epub','--split-level=1','--toc-depth=1','--css','tmp/e.css','--epub-cover-image',f'{C.IMG}/portada.jpg','-M','title='+C.TIT,'-M','subtitle='+C.SUB,'-M','author=Carlos Hernanz','-M','lang=es-ES'],check=True)
print({x['num'] or x['id']:len(BeautifulSoup(x['h'],'html.parser').get_text().split()) for x in secs})
