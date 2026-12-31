from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);pg=b.new_page(viewport={'width':1200,'height':900});pg.on('pageerror',lambda e:print('E',e))
    pg.goto('file:///home/claude/rev/n06/sal-a/index.html');pg.wait_for_timeout(2500)
    for k,v in(('viaje',300),('jornal',500)):
        pg.locator('#v-'+k).scroll_into_view_if_needed();pg.evaluate("([k,v])=>{const i=document.querySelector(`#v-${k} input`);i.value=v;i.oninput()}",[k,v]);pg.wait_for_timeout(1200);pg.locator('#v-'+k).screenshot(path=f'/tmp/w/t-{k}.png')
    pg.locator('#v-cuarentena').scroll_into_view_if_needed();pg.click('#v-cuarentena .abre');pg.wait_for_timeout(12000);pg.locator('#v-cuarentena').screenshot(path='/tmp/w/t-z1.png');pg.wait_for_timeout(24000);print(pg.inner_text('#v-cuarentena .dice'));pg.locator('#v-cuarentena').screenshot(path='/tmp/w/t-z2.png')
