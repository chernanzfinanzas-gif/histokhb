import math,random
from graf import *
def chapa(x,y,r,c,c2,g=0):
    n=21; p=' '.join(f'{x+(r if k%2==0 else r*.9)*math.cos(math.pi*k/n+g):.1f},{y+(r if k%2==0 else r*.9)*math.sin(math.pi*k/n+g):.1f}' for k in range(2*n))
    return f'<ellipse cx="{x+5}" cy="{y+9}" rx="{r}" ry="{r}" fill="#000" opacity=".25"/><polygon points="{p}" fill="{c}" stroke="{c}" stroke-width="5" stroke-linejoin="round"/><circle cx="{x}" cy="{y}" r="{r*.74}" fill="{c2}"/><circle cx="{x}" cy="{y}" r="{r*.74}" fill="none" stroke="{c}" stroke-width="2.5"/><path d="M{x-r*.5:.1f} {y-r*.2:.1f}a{r*.55} {r*.55} 0 0 1 {r*.42:.1f} -{r*.36:.1f}" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none" opacity=".55"/>'
def tx(x,y,s,z,c,f='EB Garamond',w=600,a='middle',ls=0,st='normal'): return f'<text x="{x}" y="{y}" font-family="{f}" font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="{a}" letter-spacing="{ls}" font-style="{st}">{s}</text>'
def c1():
    random.seed(7); o='<rect width="900" height="1280" fill="#12403a"/>'
    o+=tx(450,120,'WARREN BUFFETT Y LA INVERSIÓN',25,'#e9c46a','Nunito',700,ls=5)
    for i,l in enumerate(['El chico','que contaba','chapas']): o+=tx(450,262+i*122,l,128,'#fbf7ef')
    o+=tx(450,578,'Para quien empieza de cero',38,'#cfe3da',w=400,st='italic')
    # montones de chapas, como un gráfico de barras: 1,2,3,5,7,10
    pal=[('#c8641b','#e08a45'),('#8c2f2a','#b9524a'),('#efe6d5','#fbf7ef'),('#3f8f7d','#69b3a1')]
    alt=[1,2,3,4,6,8]
    for i,n in enumerate(alt):
        for k in range(n):
            y=1130-k*62; c=pal[(i+k*3)%4]
            if i==5 and k==n-1: c=('#c99a2e','#e9c46a')
            o+=chapa(125+i*130,y,54,*c,g=random.random())
    o+=tx(450,1236,'Idea y guion: Carlos Hernanz · Investigación y desarrollo: Claude',22,'#cfe3da','Nunito',400)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1280" width="900" height="1280">{o}</svg>'
def c2():
    from datos import D
    o='<rect width="900" height="1280" fill="#f4ecdc"/><rect x="0" y="0" width="900" height="14" fill="#1f2f4a"/>'
    o+=tx(450,112,'LAS CARTAS DE WARREN BUFFETT',25,'#a4421f','Nunito',700,ls=5)
    for i,l in enumerate(['Querido','accionista']): o+=tx(450,270+i*138,l,146,'#1f2f4a')
    o+=tx(450,498,'Para inversores inquietos',38,'#5c5140',w=400,st='italic')
    x0,w,base=62,12.7,960
    for i,(y,(b,s)) in enumerate(D.items()):
        h=abs(b)*2.7; X=x0+i*w; col='#1f2f4a' if b>=0 else '#c8641b'
        o+=f'<rect x="{X:.1f}" y="{base-h if b>=0 else base+3:.1f}" width="9.4" height="{h:.1f}" rx="2" fill="{col}"/>'
    o+=f'<line x1="56" x2="844" y1="{base+1.5}" y2="{base+1.5}" stroke="#1f2f4a" stroke-width="2"/>'
    o+=tx(62,1128,'1965',22,'#5c5140','Nunito',400,'start')+tx(838,1128,'2025',22,'#5c5140','Nunito',400,'end')
    o+=tx(450,1128,'lo que ganó Berkshire cada año',22,'#5c5140','Nunito',400)
    o+=tx(450,1222,'Idea y guion: Carlos Hernanz · Investigación y desarrollo: Claude',22,'#5c5140','Nunito',400)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1280" width="900" height="1280">{o}</svg>'
# Portadas definitivas: cub_foto1.py y cub_foto2.py (estas quedan solo como reserva)
