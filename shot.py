import sys
from playwright.sync_api import sync_playwright
u=sys.argv[1]; out=sys.argv[2]; ids=sys.argv[3].split(',')
with sync_playwright() as p:
    b=p.chromium.launch(); 
    c=b.new_context(viewport={'width':390,'height':800},device_scale_factor=1.3); pg=c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)))
    pg.goto('file://'+u); pg.wait_for_timeout(500); pg.screenshot(path=out+'0.png')
    print('desborde',pg.evaluate('document.documentElement.scrollWidth'),er)
    for i,s in enumerate(ids):
        pg.evaluate("s=>{const [q,n]=s.split('@');const e=document.querySelectorAll(q)[+n||0];scrollTo(0,e.getBoundingClientRect().top+scrollY-60)}",s); pg.wait_for_timeout(200); pg.screenshot(path=f'{out}{i+1}.png')
    c=b.new_context(viewport={'width':1100,'height':760}); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e))); pg.goto('file://'+u); pg.wait_for_timeout(700)
    pg.evaluate("H.a('c-cap05');H.idx()"); pg.wait_for_timeout(700); pg.evaluate("document.getElementById('idx').classList.remove('on');H.ir(H.n+4)"); pg.wait_for_timeout(700); pg.screenshot(path=out+'pag.png'); print(pg.evaluate("[H.n,H.total,$('pNum').textContent]"),er); b.close()
