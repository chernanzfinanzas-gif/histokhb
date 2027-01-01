from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':390,'height':800});pg.on('pageerror',lambda e:print('E',e));pg.goto('file:///home/claude/rev/n10/sal-g/index.html');pg.wait_for_timeout(1500);print('desborde',pg.evaluate('document.documentElement.scrollWidth-innerWidth'));pg.screenshot(path='/tmp/w/q0.png')
    pg.locator('#j-globo').scroll_into_view_if_needed();pg.wait_for_timeout(400)
    for i in range(16):
        if pg.locator('#j-globo .fuego button').first.is_disabled():break
        pg.locator('#j-globo .fuego button').first.click();pg.wait_for_timeout(600 if i%2 else 1100)
    print(pg.inner_text('#j-globo .dice'));pg.locator('#j-globo').screenshot(path='/tmp/w/q1.png')
    pg.locator('#j-papel').scroll_into_view_if_needed()
    for m in '123':
        pg.click(f'#j-papel [data-m="{m}"]');pg.wait_for_timeout(1500)
        if m=='1':pg.locator('#j-papel').screenshot(path='/tmp/w/q2.png')
        pg.wait_for_function("!document.querySelector('#j-papel .elige button').disabled",timeout=60000);print(pg.inner_text('#j-papel .dice'))
    pg.locator('#j-piloto').scroll_into_view_if_needed();pg.wait_for_timeout(2500);pg.click('#j-piloto [data-v="baja"]');print(pg.inner_text('#j-piloto .dice'))
    for i,v in enumerate(('sube','der','izq','baja','der','sube')):
        pg.click(f'#j-piloto [data-v="{v}"]',timeout=90000)
        if i==1:pg.wait_for_timeout(2500);pg.locator('#j-piloto').screenshot(path='/tmp/w/q3.png')
    print(pg.inner_text('#j-piloto .dice'))
