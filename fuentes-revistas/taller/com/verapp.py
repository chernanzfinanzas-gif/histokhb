"""verapp.py slug : modo páginas y seguida de la versión de la app, móvil y ancho; mira errores"""
import sys,threading,http.server,functools
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
http.server.ThreadingHTTPServer.handle_error=lambda *a:None
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/histokhb'));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch()
    for sl in sys.argv[1:]:
        for w,h in((390,800),(1360,800)):
            for m in'01':
                c=b.new_context(viewport={'width':w,'height':h});c.add_init_script(f"try{{localStorage.setItem('hk_revista_modo','{m}')}}catch(e){{}}");pg=c.new_page();pg.on('pageerror',lambda e:print('E',str(e)[:200]));pg.on('requestfailed',lambda r:print('F',r.url[-60:]) if 'mp4' not in r.url else 0);pg.on('response',lambda r:print(r.status,r.url[-60:]) if r.status>399 else 0)
                pg.goto(f'http://127.0.0.1:{s.server_port}/biblioteca/{sl}/index.html');pg.wait_for_timeout(1500);print(sl,w,'páginas' if m=='1' else 'seguida',pg.evaluate("[document.documentElement.scrollWidth-innerWidth,document.body.className]"))
                n=9 if m=='1' else 1
                for i in range(n):
                    pg.screenshot(path=f'/tmp/w/{sl}-{w}-{m}-{i:02d}.jpg',type='jpeg',quality=70)
                    if m=='1':pg.keyboard.press('ArrowRight');pg.wait_for_timeout(1000)
