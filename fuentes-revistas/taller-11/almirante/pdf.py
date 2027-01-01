from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.goto('http://127.0.0.1:8124/print.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(1500);pg.pdf(path='/home/claude/b11/almirante-11-prueba.pdf',prefer_css_page_size=True,print_background=True)
