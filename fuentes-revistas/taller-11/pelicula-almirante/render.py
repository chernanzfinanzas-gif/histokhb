import sys,base64,subprocess,os
from playwright.sync_api import sync_playwright
S=[(0,11),(11,16),(27,12.6),(39.6,11),(50.6,15.6),(66.2,16.8),(83,12)]
os.makedirs('v',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.goto('http://127.0.0.1:8123/film.html');pg.wait_for_function('window.listo',timeout=120000)
    for i in map(int,sys.argv[1].split(',')):
        t0,d=S[i];n=round(d*30);o=f'v/e{i}.mp4'
        f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','format=yuv420p','-c:v','libx264','-crf','19','-preset','medium','-g','60','-video_track_timescale','15360','v/tmp%d.mp4'%i],stdin=subprocess.PIPE)
        for k in range(n):
            s=pg.evaluate("t=>{F.pinta(t);return document.getElementById('c').toDataURL('image/jpeg',.93)}",t0+k/30+1e-4);f.stdin.write(base64.b64decode(s[23:]))
        f.stdin.close()
        if f.wait()==0:os.rename('v/tmp%d.mp4'%i,o);print(o,n,flush=True)
