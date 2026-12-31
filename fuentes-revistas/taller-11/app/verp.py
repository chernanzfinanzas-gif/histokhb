import sys
from playwright.sync_api import sync_playwright
slug,w,h,o=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':w,'height':h});pg.on('pageerror',lambda e:print('E',str(e)[:300]));pg.on('response',lambda r:print(r.status,r.url) if r.status>=400 else None)
    pg.goto(f'http://127.0.0.1:8130/biblioteca/{slug}/');pg.wait_for_timeout(1500);pg.screenshot(path=o+'s.jpg',type='jpeg');print('gl',pg.locator('.gl').count())
    pg.click('#bModo');pg.wait_for_timeout(1500);n=pg.evaluate('R.total()');print(slug,w,n)
    for i in range(0,n):
        pg.evaluate(f'R.ir({i},false)');pg.wait_for_timeout(160);pg.screenshot(path=f'{o}{i:02d}.jpg',type='jpeg',quality=75)
