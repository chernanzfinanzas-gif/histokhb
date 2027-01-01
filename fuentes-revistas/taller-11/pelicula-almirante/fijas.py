import base64,sys
from playwright.sync_api import sync_playwright
J={
'ap-historia':"M.motor(3,{pos:[-12.4,2.0,8.2],look:[-2.6,-.3,0],fov:30,spin:.4,air:1,fire:1});B0('#1b2836','#050608');G.drawImage(M.R.domElement,0,0,1920,1080);F.bloom(.45)",
'motor-corte':"M.motor(4,{pos:[.2,3.4,14.2],look:[.25,0,0],fov:32,spin:.7,air:1,fire:1});B0('#1a222c','#07090c');G.drawImage(M.R.domElement,0,0,1920,1080);F.bloom(.4)",
'ap-fluencia':"B0('#2a120a','#070505');G.save();F.fluencia(.74,960,-1500,{s:4.7});G.restore();F.bloom(.35)",
'ap-cristal':"B0('#16202c','#06080b');G.save();G.translate(1180,431);G.scale(1.7,1.7);G.translate(-1306,-820);F.cristal(.41,1306,{s:.98,y:1025});G.restore();F.bloom(.3)",
'ap-fuego':"B0('#4a1807','#0a0403');L.perfilEscena(G,{S:560,x:1010,y:560,rot:-.12,t:9,aire:1,film:1,cer:1,metal:1050,gas:1});F.bloom(.45)",
'ap-mundo':"B0('#24140c','#050506');F.e3disc(5.2,{dx:420});F.bloom(.5)",
'fluencia':"B0('#2a120a','#070505');F.fluencia(.88,1340,110,{s:.86});MUDO=0;F.curva(150,300,760,430,.88,1);MUDO=1;F.bloom(.3)",
'cristal':"B0('#141b26','#06080b');F.cristal(.80,960,{s:.98,y:1025});F.bloom(.22)",
'defensas':"B0('#3a1206','#0a0403');L.perfilEscena(G,{S:420,x:960,y:520,rot:-.12,t:11,aire:1,film:1,cer:1,metal:1050,gas:.9});F.bloom(.42)",
'autobus':"F.pinta(27+10.6);",
'disco':"B0('#24140c','#050506');F.e3disc(5.4,{dx:0});F.bloom(.45)",
'cartel':"MUDO=0;F.pinta(83+9.4)"}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.on('pageerror',lambda e:print('E',e))
    pg.goto('http://127.0.0.1:8123/film.html');pg.wait_for_function('window.listo',timeout=120000)
    pg.evaluate("()=>{window.G=F.ctx();window.B0=(a,b)=>{G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;F.fondo(a,b)}}")
    for k,c in J.items():
        if len(sys.argv)>1 and k not in sys.argv[1].split(','):continue
        d=pg.evaluate("c=>{window.MUDO=1;G.setTransform(1,0,0,1,0,0);(0,eval)(c);return document.getElementById('c').toDataURL('image/jpeg',.93)}",c);open(f'/home/claude/b11/web/fija-{k}.jpg','wb').write(base64.b64decode(d[23:]))
