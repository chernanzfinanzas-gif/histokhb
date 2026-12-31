"""Convierte una revista de diseño nuevo en su versión para la app: barra, páginas, letra, glosario, PDF y EPUB."""
import re,os,sys,shutil,subprocess,html,tempfile
from PIL import Image
RP='/home/claude/histokhb';H=RP+'/herramientas/'
src=open(H+'revista_paginas.py').read();JS=re.search(r"^JS = r'''(.*?)'''",src,re.S|re.M).group(1);CSS=re.search(r"^CSS = r'''(.*?)'''",src,re.S|re.M).group(1);BOT=eval(re.search(r"^BOTONES = (\(.*?\n.*?\n.*?\))$",src,re.S|re.M).group(1))
CSS=CSS.replace('#lector{font-size:var(--fs,17px)}\n','')
JS=(JS.replace("'hk_libro_modo'","'hk_revista_modo'").replace("g('hk_revista_modo','1')","g('hk_revista_modo','0')")
 .replace("closest('a,button,.gl,.dicw')","closest('a,button,input,label,video,fieldset,.gl,.dicw')")
 .replace("L.addEventListener('touchstart',e=>{tx=","L.addEventListener('touchstart',e=>{if(e.target.closest('input,video')){tx=null;return}tx=")
 .replace("(a.firstElementChild||a)","(a.querySelector('h1,h2,p')||a)")
 .replace("#hojas article,#hojas section.ind","#hojas article,#hojas section,#hojas nav.ruta"))
BARRA='''.barra{position:fixed!important;inset:0 0 auto!important;z-index:20!important;display:flex!important;justify-content:space-between;align-items:center;gap:10px;transform:none!important;padding:8px 14px!important;min-height:48px;background:var(--bb)!important;color:#fff;font:600 16px/1.2 var(--bf)!important}.barra a{color:#fff;text-decoration:none}.barra .lug{overflow:hidden;white-space:nowrap;text-overflow:ellipsis}.barra .desc a{margin-left:12px}.bpag{font-family:var(--bf)!important;font-size:15px!important;min-height:34px}body:not(.libro) main{padding-top:48px}[id]{scroll-margin-top:56px}.dicw{font-family:var(--bf)}#pCap::first-letter{text-transform:uppercase}
@media(max-width:700px){.barra .lug{display:none!important}.barra{padding:6px 10px!important}}body.libro #lector{padding:0!important}body.libro .prog{display:none}'''
def montar(slug,sal,css,n,ed,titulo,glos,pdf,vid,limpio,extra=lambda s:s,color='#0b0f14',fuente='Shoulders,sans-serif',papel='#e8ebec',tinta='#191d21',oro='#b8330c'):
    D=f'{RP}/biblioteca/{slug}';gru=slug.startswith('bit');her=('almirante-' if gru else 'bitacora-')+n
    viejo=open(D+'/index.html').read() if os.path.exists(D+'/index.html') else ''
    cont=''.join(re.findall(r'<script(?:(?!</script>).)*?(?:function cuenta)(?:(?!</script>).)*</script>',viejo,re.S))
    s=open(sal+'/index.html').read()
    s=re.sub(r'<meta name="claude:search"[^>]*>','',s)
    s=re.sub(r'<title>.*?</title>',f'<title>Bitácora del {ed} nº {int(n)} (para {"niños" if gru else "adultos"}) · {titulo}</title><meta property="og:title" content="Bitácora del {ed} nº {int(n)} · {titulo}"><meta property="og:image" content="https://historiatotal.es/biblioteca/{slug}/img/portada.webp">',s,1)
    s=re.sub(r'<div class="barra">.*?</div>(?=<div class="prog">|<main>)','',s,flags=re.S)
    barra=f'<div class="barra"><a href="../../#/biblioteca">‹<span class="bt"> Biblioteca</span></a><span class="lug">{ed}, para {"niños" if gru else "adultos"}. Nº {int(n)} &nbsp;<span id="est"></span> <b id="gr"></b></span><span class="desc">{BOT}<a href="{slug}.epub" download onclick="window.cuenta&&cuenta(\'epub\')">EPUB ⬇</a> <a href="{slug}.pdf" download onclick="window.cuenta&&cuenta(\'pdf\')">PDF ⬇</a></span></div>'
    s=s.replace('<body>','<body>'+barra,1).replace('<main>','<main id="lector"><div class="hojas" id="hojas">',1).replace('</main>','</div></main>',1)
    s=s.replace('</head>',CSS+f'<style>:root{{--papel:{papel};--tinta:{tinta};--glc:{oro};--bb:{color};--bf:{fuente}}}{BARRA}{open(css).read()}</style></head>',1)
    for a,(f,dest) in vid.items():
        s=s.replace(a,'../../img/vivas/'+dest);shutil.copy(f,f'{RP}/img/vivas/{dest}') if os.path.isdir(RP+'/img/vivas') else None
    s=extra(s).replace('Bitácora del '+('Almirante.' if gru else 'Grumete.'),f'<a href="../{her}/">Bitácora del {"Almirante" if gru else "Grumete"}</a>.')
    s=s.replace('</body>',JS.replace('__SLUG__',slug)+cont+'</body>',1)
    shutil.rmtree(D+'/img',ignore_errors=True);os.makedirs(D+'/img')
    for f in set(re.findall(r'img/([\w-]+\.webp)',s+open(sal+'/laminas.js').read() if os.path.exists(sal+'/laminas.js') else s))|{'alabe.webp'}:
        if f!='portada.webp' and os.path.exists(f'{sal}/img/{f}'):shutil.copy(f'{sal}/img/{f}',D+'/img/')
    for f in os.listdir(sal):
        if f.endswith(('.js','.woff2')) and f in s+''.join(open(sal+'/'+x).read() for x in os.listdir(sal) if x.endswith('.js')):shutil.copy(sal+'/'+f,D)
    open(D+'/index.html','w').write(s)
    subprocess.run([sys.executable,H+'glosarios-biblioteca/aplicar_glosario.py',D+'/index.html',glos],check=True)
    shutil.copy(pdf,f'{D}/{slug}.pdf')
    t=tempfile.mkdtemp();subprocess.run(['pdftoppm','-r','130','-f','1','-l','1','-png',pdf,t+'/p'],check=True);p=Image.open(t+'/'+os.listdir(t)[0]).convert('RGB').resize((900,1273),Image.LANCZOS);p.save(D+'/img/portada.webp',quality=88,method=6);p.save(t+'/portada.jpg',quality=90)
    # EPUB, desde la edición impresa (sin nada interactivo)
    from bs4 import BeautifulSoup
    b=BeautifulSoup(open(sal+'/print.html').read(),'html.parser');b=limpio(b.body);os.makedirs(t+'/img')
    for i in b.select('img'):
        f=i.get('src','');o=Image.open(f'{sal}/{f}');nom=re.sub(r'\W+','-',f.rsplit('.',1)[0])+'.jpg'
        if o.mode=='RGBA':fo=Image.new('RGB',o.size,'#fff');fo.paste(o,mask=o.split()[3]);o=fo
        o=o.convert('RGB');o.thumbnail((1200,1200));o.save(t+'/img/'+nom,quality=84);i['src']='img/'+nom
    open(t+'/r.html','w').write(f'<html><head><meta charset="utf-8"><title>{titulo}</title></head><body>{b.decode_contents()}</body></html>')
    open(t+'/e.css','w').write('body{font-family:serif;line-height:1.5}h1{font-size:1.6em;line-height:1.15}figure{margin:1em 0;text-align:center}img{max-width:100%}figcaption{font-size:.8em;font-style:italic}.sec{font-size:.8em;color:#b8330c}.ent,.lead{font-style:italic}.cita{font-size:1.2em;font-weight:bold;margin:1em}.nota,.voz{border:1px solid #888;padding:.6em 1em;margin:1em 0}')
    e=f'{D}/{slug}.epub'
    subprocess.run(['pandoc','r.html','-f','html','-o',e,'--epub-cover-image=portada.jpg','--css','e.css','--toc','--toc-depth=1','--split-level=1','--metadata',f'title=Bitácora del {ed} nº {int(n)}: {titulo}','--metadata','author=Historia Total','--metadata','lang=es-ES'],check=True,cwd=t)
    print(slug,'epub',os.path.getsize(e)//1024,'KB pdf',os.path.getsize(f'{D}/{slug}.pdf')//1024)
