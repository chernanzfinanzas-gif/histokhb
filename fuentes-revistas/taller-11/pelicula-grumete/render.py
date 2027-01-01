import base64,subprocess,sys
from playwright.sync_api import sync_playwright
a,b0,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1920,'height':1080});pg.goto('http://127.0.0.1:8125/film.html');pg.wait_for_function('window.listo',timeout=60000)
    f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','format=yuv420p','-c:v','libx264','-crf','19','-preset','medium','-video_track_timescale','15360',o],stdin=subprocess.PIPE)
    for k in range(a,b0):f.stdin.write(base64.b64decode(pg.evaluate("t=>{N.pinta(t);return document.getElementById('c').toDataURL('image/jpeg',.95)}",k/30+1e-4)[23:]))
    f.stdin.close();print(o,f.wait())
