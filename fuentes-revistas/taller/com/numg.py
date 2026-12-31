"""numg.py: lo común de los números del Grumete."""
import gru,os
TI='#4a2c17';D='../../#/'
CSS='.rosa{--f:#ffc9d6}.azul{--f:#a9ddf5}.arte span{width:66%}.lam figcaption{text-align:center}.juego .salida{color:#fff;background:var(--r);font-size:24px;padding:14px 26px 16px;min-height:0;margin-bottom:14px}.bots button:disabled{opacity:.45}.salida[hidden]{display:none}.des{max-width:640px;margin:auto}.in p a{color:inherit;text-underline-offset:4px}'
CSS_PDF='.rosa{--f:#ffd3de}.azul{--f:#a9ddf5}.port .pie{width:112mm;padding:0 4mm}.port h1{font-size:28pt!important}.port:before{height:254mm}a{color:inherit;text-decoration:none}'
fic=lambda *l:('p','Más en la app: '+' · '.join(f'<a href="{D}{a}">{b}</a>' for a,b in l))
def juego(id,desc,dice,bots,fuera=''):
    """bots: lista de listas de (texto, clase, atributos)"""
    return f'<div class="juego" id="j-{id}"><canvas role="img" aria-label="{desc}"></canvas><p class="dice" aria-live="polite">{dice}</p>'+''.join('<div class="bots">'+''.join(f'<button type="button" class="{c}" {a}>{t}</button>' for t,c,a in f)+'</div>' for f in bots)+fuera+'</div>'
def numero(n,lams,fijas,portada,despedida,otras={},css='',css_pdf='',que='wp',**C):
    N=f'{n:02d}';A=f'/home/claude/rev/n{N}/g/';L=f'/home/claude/rev/n{N}/lam/';q=lambda p:p if p.startswith('/') else A+p
    im={k:[L+k+'.webp'] for k in lams};im.update({k:[q(v)] for k,v in otras.items()});im.update({'despedida':[L+despedida+'.webp'],'portada-arte':[A+'fr-portada.png',1000,portada],'ammo-mano':[gru.CO+'ammo-mano.png',700],'cartel':[A+'fr-cartel.png']})
    im.update({f'vin{i}':[A+f'fr-vin{i}.png',900] for i in range(8)});im.update({'fija-'+k:[A+f'fr-{k}.png'] for k in fijas})
    d=dict(n=n,sale='Sale el',hola_img='ammo-mano',pie_peli='Una peli de Ammo, con música. Dura un minuto y pico.',js=A+'laminas.e.js',imgs=im,css=CSS+css,css_pdf=CSS_PDF+css_pdf);d.update(C)
    gru.hacer(d,f'/home/claude/rev/n{N}/sal-g',f'/home/claude/rev/n{N}/bitacora-{N}.pdf',que)
