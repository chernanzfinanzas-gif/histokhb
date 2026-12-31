import base64,subprocess,math
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':1920,'height':1080});pg.goto('http://127.0.0.1:8123/film.html');pg.wait_for_function('window.listo',timeout=120000)
    f=subprocess.Popen('ffmpeg -y -loglevel error -f image2pipe -framerate 24 -c:v mjpeg -i - -vf scale=1280:720,format=yuv420p -c:v libx264 -crf 16 -preset veryfast bucle0.mp4'.split(),stdin=subprocess.PIPE)
    for k in range(108):
        s=pg.evaluate("k=>{const G=F.ctx();window.MUDO=1;G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;G.globalCompositeOperation='source-over';F.fondo('#1a222c','#07090c');M.motor(4+k/24,{pos:[.2,3.4,14.2],look:[.25,0,0],fov:32,spin:.7+k/96*Math.PI,air:1,fire:1});G.drawImage(M.R.domElement,0,0,1920,1080);F.bloom(.4);return document.getElementById('c').toDataURL('image/jpeg',.93)}",k);f.stdin.write(base64.b64decode(s[23:]))
    f.stdin.close();f.wait()
