import re
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);pg=b.new_page(viewport={'width':390,'height':800});pg.on('pageerror',lambda e:print('E',e))
    pg.goto('file:///home/claude/rev/n13/sal-g/index.html');pg.wait_for_timeout(1500);print('desborde',pg.evaluate('document.documentElement.scrollWidth-innerWidth'))
    D=lambda j:pg.inner_text(f'#j-{j} .dice');B=lambda j,t:pg.locator(f'#j-{j} button',has_text=t)
    # apuntar: desde 16, un fallo y luego 28, 34, 42
    c=pg.locator('#j-apunta');c.scroll_into_view_if_needed();pg.wait_for_timeout(400);a=16
    for w in(20,28,34,42):
        while a<w:B('apunta','Más arriba').click();a+=2
        B('apunta','¡Fuego!').click();pg.wait_for_timeout(2300);print(w,D('apunta'))
    c.screenshot(path='/tmp/j1.png');print('salida',B('apunta','Otra vez').is_visible())
    c=pg.locator('#j-colina');c.scroll_into_view_if_needed();pg.wait_for_timeout(400);n=0
    while 'Tres barcos' not in D('colina') and n<160:
        n+=1;t=D('colina')
        if B('colina','¡Tira!').is_enabled():
            (B('colina','Tronco') if 'tronco de' in t or 'Falta' in t else B('colina','¡Tira!')).click()
        pg.wait_for_timeout(350)
        if n==9:c.screenshot(path='/tmp/j2.png')
    print(n,D('colina'))
    c=pg.locator('#j-cose');c.scroll_into_view_if_needed();pg.wait_for_timeout(400);n=0
    while not B('cose','Otra noche').is_visible() and n<40:
        cv=c.locator('canvas');bb=cv.bounding_box();cv.click(position={'x':(560+400*(n%3))/1920*bb['width'],'y':870/1080*bb['height']});n+=1;pg.wait_for_timeout(150)
        if n==4:c.screenshot(path='/tmp/j3.png')
    print(n,D('cose'));B('cose','Otra noche').click();print(D('cose'))
    # Almirante
    for w in(390,1360):
        q=b.new_page(viewport={'width':w,'height':850});q.on('pageerror',lambda e:print('E',e));q.goto('file:///home/claude/rev/n13/sal-a/index.html');q.wait_for_timeout(1200);print(w,'desborde',q.evaluate('document.documentElement.scrollWidth-innerWidth'))
        c=q.locator('#v-canon');c.scroll_into_view_if_needed();q.wait_for_timeout(500)
        for i in range(7):
            for t in('Cargar','Regar'):
                x=c.locator('button',has_text=t)
                if x.is_enabled():x.click();q.wait_for_timeout(120)
        q.wait_for_timeout(600);c.screenshot(path=f'/tmp/k{w}.png');print(c.locator('button',has_text='Otro día').is_visible())
        c=q.locator('#v-muralla');c.scroll_into_view_if_needed();c.locator('button',has_text='Mayo').click();c.locator('button',has_text='Pasillo').click();q.wait_for_timeout(2500);c.screenshot(path=f'/tmp/l{w}.png')
        c=q.locator('#v-asedio');c.scroll_into_view_if_needed();q.wait_for_timeout(9000);c.screenshot(path=f'/tmp/n{w}.png')
