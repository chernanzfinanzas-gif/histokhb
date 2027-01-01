import base64
from playwright.sync_api import sync_playwright
J={'motor':(1800,640,"N.cieloP(2);G.save();G.translate(900,320);G.scale(1.12,1.12);N.motorN(3.2,0);G.restore()"),
'globo':(1920,900,"N.escena(2,5)"),
**{f'truco{i}':(1000,960,f"G.translate(-740,0);N.fuegoF(2);N.alabeN(1240,440,760,1.2,{{calor:{c},aire:{a},film:{f},cer:{k},cara:{q},sudor:{s}}})") for i,(c,a,f,k,q,s) in enumerate(((1,0,0,0,-1,1),(.6,1,0,0,0,.6),(.3,1,1,0,1,0),(.05,1,1,1,1,0)))},
'carrera':(1000,1080,"N.noche(3);G.save();G.translate(500,1010);G.scale(.9,.9);N.carrera(.62,2,0,0,1);G.restore()"),
'cristalfin':(1000,1080,"N.noche(3);G.save();G.translate(500,1010);G.scale(.9,.9);N.carrera(1,2,0,0,1);G.restore()")}
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.on('pageerror',lambda e:print(e));pg.goto('http://127.0.0.1:8125/film.html');pg.wait_for_function('window.listo',timeout=60000)
    for k,(w,h,c) in J.items():
        d=pg.evaluate("([w,h,c])=>{const e=document.createElement('canvas');e.width=w;e.height=h;const G=e.getContext('2d');window.G=G;N.usa(G);(0,eval)(c);return e.toDataURL('image/png')}",[w,h,c]);open(f'fija-{k}.png','wb').write(base64.b64decode(d.split(',')[1]))
