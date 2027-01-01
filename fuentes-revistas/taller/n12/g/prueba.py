from playwright.sync_api import sync_playwright
LA={'R':[0,2],'L':[0,1]};SOL={0:"000001121100030",1:"120000012000001",2:"112010000030013"}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':390,'height':800});pg.on('pageerror',lambda e:print('E',e));pg.goto('file:///home/claude/rev/n12/sal-g/index.html');pg.wait_for_timeout(1500);print('desborde',pg.evaluate('document.documentElement.scrollWidth-innerWidth'));pg.screenshot(path='/tmp/w/q0.png')
    # vías: por fuerza, girando cada pieza hasta que avance
    pg.locator('#j-vias canvas').scroll_into_view_if_needed();pg.wait_for_timeout(500);cv=pg.locator('#j-vias canvas');bb=cv.bounding_box();pg.locator('#j-vias').screenshot(path='/tmp/w/q1.png')
    def toca(i):cv.click(position={'x':(235+290*(i%5+.5))/1920*bb['width'],'y':(150+290*(i//5+.5))/1080*bb['height']})
    T=["·M·B·RRLLRA·LL·","RL·M·MLRLB·A·LR","LRL·LRMRMRLBLRL"]
    import itertools
    for n in range(3):
        path={0:[5,6,7,12,13,8,9],1:[0,1,6,7,8,13,14],2:[10,5,0,1,2,7,12,13,14,9,4]}[n];ok=False
        def dice():return pg.inner_text('#j-vias .dice')
        # búsqueda: gira la pieza k hasta que el camino siga (se mira el color con la función expuesta no; se prueba en orden)
        def rec(k):
            if k==len(path):return False
            for g in range(4):
                if pg.locator('#j-vias .salida').is_visible() or 'libre' in dice():return True
                toca(path[k])
                if 'libre' in dice():return True
            return False
        # odómetro corto: todas las combinaciones relevantes serían muchas; se usa la página
        r=pg.evaluate("()=>1")
        import time
        found=False;cnt=[0]*len(path)
        # recorrido tipo Gray sobre rectas(2) y curvas(4) limitado
        m=[2 if T[n][i]=='R' else 4 for i in path];tot=1
        for x in m:tot*=x
        print('nivel',n+1,'combinaciones',tot)
        if n<1:
            js="""([P,M])=>{const c=document.querySelector('#j-vias canvas'),b=c.getBoundingClientRect(),d=document.querySelector('#j-vias .dice');const t=i=>c.dispatchEvent(new MouseEvent('click',{clientX:b.left+(235+290*(i%5+.5))/1920*b.width,clientY:b.top+(150+290*(Math.floor(i/5)+.5))/1080*b.height}));const n=P.length,q=Array(n).fill(0);for(let k=0;k<100000;k++){if(d.textContent.includes('libre'))return k;let i=0;while(i<n){t(P[i]);if(d.textContent.includes('libre'))return k;q[i]=(q[i]+1)%M[i];if(q[i])break;i++}if(i===n)return -1}return -2}"""
        k=pg.evaluate("""([P,M])=>{const c=document.querySelector('#j-vias canvas'),b=c.getBoundingClientRect(),d=document.querySelector('#j-vias .dice');const t=i=>c.dispatchEvent(new MouseEvent('click',{clientX:b.left+(235+290*(i%5+.5))/1920*b.width,clientY:b.top+(150+290*(Math.floor(i/5)+.5))/1080*b.height}));const n=P.length,q=Array(n).fill(0);for(let k=0;k<200000;k++){if(d.textContent.includes('libre'))return k;let i=0;while(i<n){t(P[i]);if(d.textContent.includes('libre'))return k;q[i]=(q[i]+1)%M[i];if(q[i])break;i++}if(i===n)return -1}return -2}""",[path,m]) if n<2 else None
        print('  resuelto en',k)
        if n<2:
            pg.wait_for_selector('#j-vias .salida:not([hidden])',timeout=60000);print('  ',dice());
            if n==0:pg.locator('#j-vias').screenshot(path='/tmp/w/q2.png')
            pg.click('#j-vias .salida');pg.wait_for_timeout(200)
    # morse
    pg.fill('#j-morse input','Muñoz');pg.locator('#j-morse canvas').scroll_into_view_if_needed();pg.click('#j-morse .env button');pg.wait_for_timeout(5000);pg.locator('#j-morse').screenshot(path='/tmp/w/q3.png');pg.wait_for_function("document.querySelector('#j-morse .dice').textContent.includes('recibido')",timeout=120000);print('morse ok')
    # vapor
    pg.locator('#j-vapor canvas').scroll_into_view_if_needed();pg.wait_for_timeout(2500)
    V=set()
    for k in range(260):
        s=pg.inner_text('#j-vapor .dice');V.add(s)
        if 'llegado' in s:break
        if 'silbato' in s:pg.click('#j-vapor .maq button:nth-child(3)')
        elif 'agua' in s:pg.click('#j-vapor .maq button:nth-child(2)')
        elif 'leña' in s:pg.click('#j-vapor .maq button:nth-child(1)')
        elif k%14==0:pg.click('#j-vapor .maq button:nth-child(1)')
        if k==60:pg.locator('#j-vapor').screenshot(path='/tmp/w/q4.png')
        pg.wait_for_timeout(700)
    print(k,V)
