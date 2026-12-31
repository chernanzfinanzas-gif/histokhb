import base64
from graf import *
from cubiertas import tx
b=base64.b64encode(open('orig/portada2.png','rb').read()).decode()
A='#1f3350'
o=f'<image href="data:image/png;base64,{b}" x="0" y="-70" width="900" height="1350"/>'
o+=f'<rect x="0" y="600" width="900" height="9" fill="{A}"/><rect x="0" y="613" width="900" height="2.5" fill="#a4421f"/>'
o+=tx(450,92,'LAS CARTAS DE WARREN BUFFETT',24,'#a4421f','Nunito',700,ls=5)
for i,l in enumerate(['Querido','accionista']): o+=tx(450,236+i*132,l,146,A)
o+=tx(450,456,'Para inversores inquietos',38,A,w=500,st='italic')
o+=tx(450,562,'Idea y guion: Carlos Hernanz · Investigación y desarrollo: Claude',21,'#3b2a1a','Nunito',700)
guarda('img2',{'portada':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1280" width="900" height="1280">{o}</svg>'})
