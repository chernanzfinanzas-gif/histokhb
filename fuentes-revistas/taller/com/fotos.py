"""python3 fotos.py url prefijo ancho t1 t2 ...  (o nombre=t): imágenes fijas de la película"""
import base64,sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);pg=b.new_page(viewport={'width':1920,'height':1080});pg.on('pageerror',lambda e:print('E',e));pg.on('console',lambda m:print('C',m.text) if m.type=='error' else None);pg.goto(sys.argv[1])
    try:pg.wait_for_function('window.listo||window.err',timeout=30000)
    except Exception as e:print('sin listo')
    print(pg.evaluate('window.err||""'))
    for x in sys.argv[3:]:
        n,_,e=x.rpartition('::');e=e if n else x;n=n or x.replace('.','_')
        s=pg.evaluate("async e=>{const r=await (typeof e==='string'&&isNaN(e)?eval(e):pinta(+e));return document.getElementById('c').toDataURL('image/png')}",e);open(sys.argv[2]+n+'.png','wb').write(base64.b64decode(s[22:]))
