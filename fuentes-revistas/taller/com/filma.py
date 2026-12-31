"""python3 filma.py carpeta html salida desde hasta (en segundos): fotogramas de window.pinta(t) -> mp4. Varias a la vez con &."""
import base64,subprocess,sys,os
FPS=os.environ.get('FPS','30')
from playwright.sync_api import sync_playwright
u,o,a,b0=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]);tmp=o[:-4]+'.t.mp4'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);pg=b.new_page(viewport={'width':1920,'height':1080});pg.on('pageerror',lambda e:print('E',e));pg.goto(u);pg.wait_for_function('window.listo',timeout=60000)
    f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',FPS,'-c:v','mjpeg','-i','-','-vf','format=yuv420p','-c:v','libx264','-crf','19','-preset',os.environ.get('PRE','medium'),'-g','60','-video_track_timescale','15360',tmp],stdin=subprocess.PIPE)
    for k in range(round(a*int(FPS)),round(b0*int(FPS))):f.stdin.write(base64.b64decode(pg.evaluate("async t=>{await pinta(t);return document.getElementById('c').toDataURL('image/jpeg',.94)}",k/int(FPS)+1e-4)[23:]))
    f.stdin.close()
    if f.wait()==0:os.rename(tmp,o);print(o,'ok',flush=True)
