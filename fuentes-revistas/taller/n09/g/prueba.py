from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':800});pg.on('pageerror',lambda e:print('E',e));pg.goto('file:///home/claude/rev/n09/sal-g/index.html');pg.wait_for_timeout(1500);print('desborde',pg.evaluate('document.documentElement.scrollWidth-innerWidth'));pg.screenshot(path='/tmp/w/q0.png')
    pg.locator('#j-carrera').scroll_into_view_if_needed();pg.wait_for_timeout(600);pg.click('#j-carrera [data-a="1"]');pg.wait_for_timeout(2500);pg.locator('#j-carrera').screenshot(path='/tmp/w/q1.png');pg.wait_for_selector('#j-carrera .salida:visible',timeout=60000);print(pg.inner_text('#j-carrera .dice'))
    pg.locator('#j-salto').scroll_into_view_if_needed();pg.wait_for_timeout(300)
    for w in(300,1200,1500):
        pg.click('#j-salto .salta button');pg.wait_for_timeout(100)
        if pg.inner_text('#j-salto .salta button')=='Otra vez':pg.click('#j-salto .salta button')
        pg.wait_for_timeout(w);pg.click('#j-salto .salta button');pg.wait_for_timeout(5000);print(pg.inner_text('#j-salto .dice'))
    pg.locator('#j-salto').screenshot(path='/tmp/w/q2.png')
    pg.locator('#j-deporte').scroll_into_view_if_needed()
    for r in('Tiro con arco','Esgrima','Tenis','Halterofilia','Remo','Gimnasia'):pg.locator('#j-deporte .res button').get_by_text(r,exact=True).click()
    print(pg.inner_text('#j-deporte .dice'));pg.wait_for_timeout(500);pg.locator('#j-deporte').screenshot(path='/tmp/w/q3.png')
