"""numa.py: lo común de los números del Almirante. numero(n,K,IC,cols,figs,fijas,otras,enc,vivos,noche..,**C) -> hace la revista"""
import alm
CSS='.ico{width:74px;fill:none;stroke:var(--t);stroke-width:2.4;stroke-linejoin:round;stroke-linecap:round}.temp{line-height:1;font-size:clamp(66px,11vw,170px)}.ap h1{line-height:1.04}.ruta b{font-size:27px;filter:none}.ruta li span{font-size:20px;line-height:1.18}.curios b{font-size:56px}.efem time b{font-size:32px}@media(max-width:640px){.temp{font-size:18vw}.ruta b{font-size:20px}}'
CSS_PDF='.vivo img,.f img[src*=fija]{aspect-ratio:auto!important;height:auto!important;object-fit:contain!important}.ico{width:20mm;fill:none;stroke:var(--t);stroke-width:2.4}.temp{font-size:74pt;line-height:1}.cr b{font-size:14pt}.cr li span{font-size:11pt}.ap h1{font-size:42pt}.curios b{font-size:30pt}.efem time b{font-size:20pt}.efem .g{gap:3.6mm}'
def numero(n,K,IC,cols,figs,fijas,otras={},enc={},col={},disp=('Abril','abril'),css='',css_pdf='',contra=None,**C):
    N=f'{n:02d}';A=f'/home/claude/rev/n{N}/a/';B=alm.RP+f'biblioteca/almirante-{N}/img/';F=A+'fr-'
    q=lambda p:p if p.startswith('/') else A+p
    imgs={k:[FI(B,k,N)] for k in figs};imgs.update({k:[F+k+'.png',1920] for k in(*['ap-'+k for k in K],'ruta','cartel',*['fija-'+x for x in fijas],*[f'foto{i}' for i in range(8)])});imgs.update({k:[q(v)] for k,v in otras.items()});imgs['portada-arte']=[A+'portada-arte.png',1000]
    ic=lambda id:f'<svg class="ico" viewBox="0 0 60 56" aria-hidden="true">{IC[id]}</svg>'
    c=dict(noche='#151320',llama='#ffc79a',brasa='#a13a3a',acero='#f1ece6',tinta='#231d28',gris='#6f5b55',linea='#dcc9bc');c.update(col)
    v=f":root{{--disp:{disp[0]},Georgia,serif;--pd:400;--lab:Barlow,Arial,sans-serif;--txt:News,Georgia,serif;"+''.join(f'--{k}:{x};' for k,x in c.items())+'--ox:50%;--oxm:50%}'+''.join(f'.a-{k}{{--t:{x};--c:{x}}}' for k,x in zip(K,cols))
    ob=''.join(f'.a-{k} .ap>img{{object-position:{x}% 50%}}' for k,x in enc.items())
    alm.hacer(dict(n=n,ap={k:'ap-'+k for k in K},icono=ic,imgs=imgs,js=A+'laminas.e.js',textos=open(A+'textos.md').read(),fuentes={disp[0]:(disp[1],''),'Barlow':('barlow','')},contra=contra or 'ap-'+K[0],vars=v,css=CSS+ob+css,css_pdf=CSS_PDF+ob+css_pdf,**C),f'/home/claude/rev/n{N}/sal-a',f'/home/claude/rev/n{N}/almirante-{N}.pdf')
import os,shutil
def FI(B,k,N):
    """las láminas de la app se borran y rehacen al publicar: se guarda copia en nNN/lam"""
    d=f'/home/claude/rev/n{N}/lam';os.makedirs(d,exist_ok=True);f=f'{d}/{k}.webp'
    if not os.path.exists(f):shutil.copy(B+k+'.webp',f)
    return f
