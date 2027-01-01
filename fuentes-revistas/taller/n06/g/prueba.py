from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);pg=b.new_page(viewport={'width':390,'height':800});pg.on('pageerror',lambda e:print('E',e))
    pg.goto('file:///home/claude/rev/n06/sal-g/index.html');pg.wait_for_timeout(2000);print('desborde',pg.evaluate('document.documentElement.scrollWidth-innerWidth'))
    k=pg.locator('#j-manos canvas');k.scroll_into_view_if_needed();r=k.bounding_box();pg.mouse.move(r['x']+110,r['y']+120);pg.mouse.down()
    for y in range(8,200,9):
        for x in(100,260):pg.mouse.move(r['x']+x,min(r['y']+y,r['y']+r['height']-2),steps=6)
        for x in(260,100):pg.mouse.move(r['x']+x,min(r['y']+y+4,r['y']+r['height']-2),steps=6)
    pg.mouse.up();print(pg.inner_text('#j-manos .dice'));pg.locator('#j-manos').screenshot(path='/tmp/w/q1.png')
    k=pg.locator('#j-caza canvas');k.scroll_into_view_if_needed();r=k.bounding_box()
    for n in range(4):
        for y in range(20,200,28):
            for x in range(15,350,26):pg.mouse.click(r['x']+x,r['y']+y) if y<r['height'] else 0
        s=pg.inner_text('#j-caza .dice');print(s)
        if 'Todas' in s:break
    pg.locator('#j-espera').scroll_into_view_if_needed();pg.click('#j-espera [data-d="40"]');pg.click('#j-espera .salida');pg.wait_for_timeout(9000);pg.locator('#j-espera').screenshot(path='/tmp/w/q2.png');pg.wait_for_timeout(17000);print(pg.inner_text('#j-espera .dice'))
