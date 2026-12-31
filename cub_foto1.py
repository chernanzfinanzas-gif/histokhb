import base64
from graf import *
from cubiertas import tx
b=base64.b64encode(open('orig/portada1.png','rb').read()).decode()
A='#1f3350'
o=f'<image href="data:image/png;base64,{b}" x="0" y="-70" width="900" height="1350"/>'
o+=tx(450,74,'WARREN BUFFETT Y LA INVERSIÓN',24,A,'Nunito',700,ls=5)
for i,l in enumerate(['El chico','que contaba','chapas']): o+=tx(450,192+i*114,l,126,A)
o+=tx(450,514,'Para quien empieza de cero',38,A,w=500,st='italic')
o+=tx(450,1257,'Idea y guion: Carlos Hernanz · Investigación y desarrollo: Claude',21,'#3b2a1a','Nunito',700)
guarda('img1',{'portada':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1280" width="900" height="1280">{o}</svg>'})
