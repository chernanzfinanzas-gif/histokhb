from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:print('E',e))
    pg.goto('file:///home/claude/rev/n07/sal-a/index.html');pg.wait_for_timeout(2500)
    for k in('capas','corte'):
        pg.locator('#v-'+k).scroll_into_view_if_needed();pg.wait_for_timeout(5000);pg.locator('#v-'+k).screenshot(path=f'/tmp/w/t-{k}.png')
    pg.locator('#v-barreras').scroll_into_view_if_needed()
    for i in range(4):pg.click('#v-barreras .abre');pg.wait_for_timeout(2200)
    pg.locator('#v-barreras').screenshot(path='/tmp/w/t-barr.png')
