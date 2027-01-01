from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);pg=b.new_page(viewport={'width':390,'height':800});pg.on('pageerror',lambda e:print('E',e))
    pg.goto('file:///home/claude/rev/n08/sal-g/index.html');pg.wait_for_timeout(1500);print('desborde',pg.evaluate('document.documentElement.scrollWidth-innerWidth'))
    pg.locator('#j-calzada').scroll_into_view_if_needed();pg.wait_for_timeout(700);pg.click('#j-calzada [data-p="3"]');print(pg.inner_text('#j-calzada .dice'))
    for i in '0123':pg.click(f'#j-calzada [data-p="{i}"]')
    pg.wait_for_timeout(2800);print(pg.inner_text('#j-calzada .dice'));pg.locator('#j-calzada').screenshot(path='/tmp/w/q1.png')
    pg.locator('#j-cifra').scroll_into_view_if_needed();pg.wait_for_timeout(700)
    for m in range(3):
        for i in range(3):pg.click('#j-cifra .k4')
        print(pg.inner_text('#j-cifra .dice'))
        if m==1:pg.wait_for_timeout(500);pg.locator('#j-cifra').screenshot(path='/tmp/w/q2.png')
        pg.click('#j-cifra .salida')
    pg.locator('#j-numeros').scroll_into_view_if_needed()
    for r in('6','4','12','14','40','2027'):pg.locator('#j-numeros .res button').get_by_text(r,exact=True).click()
    print(pg.inner_text('#j-numeros .dice'));pg.wait_for_timeout(600);pg.locator('#j-numeros').screenshot(path='/tmp/w/q3.png')
    pg=b.new_page(viewport={'width':390,'height':800});pg.on('pageerror',lambda e:print('E',e));pg.goto('file:///home/claude/rev/n08/sal-a/index.html');pg.wait_for_timeout(1500);print('a',pg.evaluate('document.documentElement.scrollWidth-innerWidth'))
    pg.locator('#v-rueda').scroll_into_view_if_needed();pg.wait_for_timeout(500);pg.fill('#v-rueda input[type=text]','Hola Carlos');pg.wait_for_timeout(400);pg.locator('#v-rueda').screenshot(path='/tmp/w/q4.png');pg.click('#v-rueda .abre');pg.wait_for_timeout(1500);pg.locator('#v-rueda').screenshot(path='/tmp/w/q5.png')
    for k in('campanas','deriva'):pg.locator('#v-'+k).scroll_into_view_if_needed();pg.wait_for_timeout(4000);pg.locator('#v-'+k).screenshot(path=f'/tmp/w/q-{k}.png')
