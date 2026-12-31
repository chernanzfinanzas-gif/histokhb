from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);pg=b.new_page(viewport={'width':390,'height':800});pg.on('pageerror',lambda e:print('E',e))
    pg.goto('file:///home/claude/rev/n07/sal-g/index.html');pg.wait_for_timeout(1500);print('desborde',pg.evaluate('document.documentElement.scrollWidth-innerWidth'))
    k=pg.locator('#j-creta canvas');k.scroll_into_view_if_needed();pg.wait_for_timeout(900);r=k.bounding_box();pg.mouse.move(r['x']+5,r['y']+5);pg.mouse.down()
    for y in range(5,int(r['height']),12):
        pg.mouse.move(r['x']+5,r['y']+y,steps=2);pg.mouse.move(r['x']+r['width']-5,r['y']+y,steps=12);pg.mouse.move(r['x']+5,r['y']+y+6,steps=12)
    pg.mouse.up();print(pg.inner_text('#j-creta .dice'))
    pg.locator('#j-tierra').scroll_into_view_if_needed();pg.wait_for_timeout(600);pg.click('#j-tierra [data-p="4"]');print(pg.inner_text('#j-tierra .dice'))
    for i in '1234':pg.click(f'#j-tierra [data-p="{i}"]');pg.wait_for_timeout(2500);print(pg.inner_text('#j-tierra .dice'))
    pg.locator('#j-tierra').screenshot(path='/tmp/w/q1.png')
    pg.locator('#j-marcha').scroll_into_view_if_needed();pg.wait_for_timeout(600)
    for i in range(11):pg.click('#j-marcha .k4');pg.click('#j-marcha .k1') if i<10 else 0
    pg.wait_for_timeout(1500);print(pg.inner_text('#j-marcha .dice'));pg.locator('#j-marcha').screenshot(path='/tmp/w/q2.png')
