"""Gráficos propios de los libros de Buffett. SVG -> PNG con Chromium."""
import math, html, os
A,B='#00806a','#c8641b'; T='#2a2622'; S='#6f6354'; G='#ddd3c2'; P='#fbf7ef'
W=640
def es(v,d=0):
    s=f'{v:,.{d}f}'.replace(',','·').replace('.',',').replace('·','.'); 
    return s[:-4]+s[-3:] if False else s
def t(x,y,s,z=20,a='start',c=T,w=400,f='Nunito'): return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f}" font-size="{z}" text-anchor="{a}" fill="{c}" font-weight="{w}">{html.escape(s)}</text>'
def marco(tit,sub,h,cuerpo):
    o=t(24,42,tit,25,w=700)
    if sub:o+=t(24,70,sub,18,c=S)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}"><rect width="{W}" height="{h}" fill="{P}"/>{o}{cuerpo}</svg>'
def barras_h(tit,sub,filas,fmt=str,izq=210,alto=34,paso=58,mx=None):
    """filas: (etiqueta, valor, color, texto). Horizontal, base en cero; admite negativos si hay."""
    mn=min(0,min(f[1] for f in filas)); mx=mx or max(f[1] for f in filas); y0=100; c=''
    der=100; esc=(W-izq-der)/(mx-mn); x0=izq-mn*esc
    for i,(e,v,col,tx) in enumerate(filas):
        y=y0+i*paso; an=abs(v)*esc; x=x0 if v>=0 else x0-an
        for k,l in enumerate(e.split('\n')): c+=t(izq-14 if mn==0 else 24,y+alto/2+7+(k-(len(e.split(chr(10)))-1)/2)*21,l,18,'end' if mn==0 else 'start')
        r=min(4,an/2)
        c+=f'<path d="M{x0:.1f} {y}h{an-r:.1f}q{r} 0 {r} {r}v{alto-2*r}q0 {r} -{r} {r}h-{an-r:.1f}z" fill="{col}"/>' if v>=0 else f'<path d="M{x0:.1f} {y}h-{an-r:.1f}q-{r} 0 -{r} {r}v{alto-2*r}q0 {r} {r} {r}h{an-r:.1f}z" fill="{col}"/>'
        c+=t(x0+an+10 if v>=0 else x0+10,y+alto/2+7,tx,19,w=700)
    H=y0+len(filas)*paso+6
    c+=f'<line x1="{x0:.1f}" x2="{x0:.1f}" y1="{y0-8}" y2="{H-18}" stroke="{S}" stroke-width="1"/>'
    return marco(tit,sub,H,c)
def lineas(tit,sub,series,xt,yt,x0,x1,y0,y1,log=False,H=440,der=150,fx=str,fy=str,zona=None,puntos=False,ley=None):
    """series: (nombre, [(x,y)], color, etiqueta final)"""
    L,R,TT,BB=82,W-der,100,H-50
    X=lambda x:L+(x-x0)/(x1-x0)*(R-L)
    Y=(lambda y:BB-(math.log10(y)-math.log10(y0))/(math.log10(y1)-math.log10(y0))*(BB-TT)) if log else (lambda y:BB-(y-y0)/(y1-y0)*(BB-TT))
    c=''
    for a,b,n in (zona or []): c+=f'<rect x="{X(a):.1f}" y="{TT}" width="{X(b)-X(a):.1f}" height="{BB-TT}" fill="#efe6d5"/>'+t((X(a)+X(b))/2,TT+20,n,16,'middle',S)
    for y in yt: c+=f'<line x1="{L}" x2="{R}" y1="{Y(y):.1f}" y2="{Y(y):.1f}" stroke="{G}"/>'+t(L-9,Y(y)+6,fy(y),17,'end',S)
    for x in xt: c+=t(X(x),BB+28,fx(x),17,'middle',S)
    for n,pts,col,et in series:
        c+='<polyline fill="none" stroke="%s" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" points="%s"/>'%(col,' '.join(f'{X(a):.1f},{Y(b):.1f}' for a,b in pts))
        if puntos: c+=''.join(f'<circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="4.5" fill="{col}" stroke="{P}" stroke-width="2"/>' for a,b in pts)
        a,b=pts[-1]; c+=f'<circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="5" fill="{col}" stroke="{P}" stroke-width="2"/>'
        for k,l in enumerate(et.split('\n')): c+=t(X(a)+13,Y(b)+6+k*21,l,18,w=700 if k==0 else 400)
    for k,(n,col) in enumerate(ley or []): c+=f'<line x1="{L+12}" x2="{L+38}" y1="{TT+14+k*25}" y2="{TT+14+k*25}" stroke="{col}" stroke-width="4"/>'+t(L+46,TT+20+k*25,n,18)
    return marco(tit,sub,H,c)
def guarda(d,dic):
    from playwright.sync_api import sync_playwright
    from PIL import Image
    os.makedirs(d,exist_ok=True)
    F='/home/claude/buffett/node_modules/@fontsource/'
    css=''.join(f"@font-face{{font-family:'{n}';font-weight:{w};font-style:{s};src:url(file://{F}{p}/files/{p}-latin-{w}-{s}.woff2)}}" for n,p,ws in (('Nunito','nunito',[(400,'normal'),(700,'normal')]),('EB Garamond','eb-garamond',[(400,'normal'),(600,'normal'),(400,'italic')])) for w,s in ws)
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(device_scale_factor=2)
        for n,s in dic.items():
            f=f'{d}/_t.html'; open(f,'w').write(f'<meta charset=utf8><style>{css}body{{margin:0}}svg{{display:block}}</style>{s}')
            pg.goto('file://'+os.path.abspath(f)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(80)
            pg.locator('svg').first.screenshot(path=f'{d}/{n}.png')
            im=Image.open(f'{d}/{n}.png').convert('RGB'); im.save(f'{d}/{n}.webp',quality=90); im.save(f'{d}/{n}.jpg',quality=88)
        b.close(); os.remove(f)
