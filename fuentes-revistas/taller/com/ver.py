"""python3 ver.py index.html ancho alto prefijo [selector...]: comprueba errores/desborde; con selectores, foto de cada uno; sin ellos, tira completa"""
import sys,threading,http.server,functools,os
from playwright.sync_api import sync_playwright
f,w,h,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
http.server.ThreadingHTTPServer.handle_error=lambda *a:None
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=os.path.dirname(os.path.abspath(f))));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':w,'height':h},reduced_motion=os.environ.get('RM','no-preference'));pg.on('console',lambda m:print('C',m.text[:200]) if m.type=='error' else None);pg.on('pageerror',lambda e:print('E',str(e)[:300]));pg.goto(f'http://127.0.0.1:{s.server_port}/'+os.path.basename(f));pg.wait_for_timeout(1200)
    H=pg.evaluate('document.documentElement.scrollHeight');print('alto',H,'desborde',pg.evaluate('document.documentElement.scrollWidth-innerWidth'))
    if len(sys.argv)>5:
        for i,q in enumerate(sys.argv[5:]):
            if q.startswith('js:'):print(pg.evaluate(q[3:]));pg.wait_for_timeout(300);continue
            if q.startswith('esp:'):pg.wait_for_timeout(int(q[4:]));continue
            pg.evaluate("q=>document.querySelector(q).scrollIntoView({block:'center',behavior:'instant'})",q);pg.wait_for_timeout(900);pg.screenshot(path=f'{out}{i:02d}.jpg',type='jpeg',quality=82)
    else:
        y=i=0
        while y<H:pg.evaluate(f'scrollTo({{top:{y},behavior:"instant"}})');pg.wait_for_timeout(200);pg.screenshot(path=f'{out}{i:02d}.jpg',type='jpeg',quality=78);y+=h-60;i+=1
