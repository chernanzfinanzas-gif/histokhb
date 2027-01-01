"""Convierte los artículos antiguos (.md) al formato del taller. art(fichero, cabecera, quita=[principios de párrafo], cambia=[(a,b)], tras={título de apartado o principio de párrafo: bloque}, lead=texto)"""
import re
def art(f,cab,quita=(),cambia=(),tras={},lead=None,titulos={}):
    s=open(f).read();s=re.sub(r'\n---.*','',s,flags=re.S) if '\n---' in s and '### ' in s.split('\n---')[0] else s
    o=[];us=set()
    for p in re.split(r'\n\s*\n',s):
        p=p.strip()
        if not p or p.startswith(('# ','## ')) or re.fullmatch(r'\*[^*].*\*',p,re.S) and not o or re.fullmatch(r'\*\*.*\*\*',p,re.S) or p.startswith(('<div','</div')):continue
        if any(p.startswith(q) for q in quita):us|={q for q in quita if p.startswith(q)};continue
        if p.startswith('### '):
            t=titulos.get(p[4:],p[4:]);
            if t is not None:o.append('## '+t)
        elif p.startswith('> '):o.append(':: '+re.sub(r'<[^>]+>.*','',re.sub(r'\n> ?',' ',p[2:])).strip())
        else:o.append(re.sub(r'\*\*(.+?)\*\*',r'\1',p.replace('\n','\n')))
        for k,v in tras.items():
            if p.startswith(k):o.append(v);us.add(k)
    r='\n\n'.join(o)
    for a,b in cambia:
        if a not in r:print('NO ESTÁ:',a[:60])
        r=r.replace(a,b)
    for k in list(quita)+list(tras):
        if k not in us:print('SIN USAR:',k[:60])
    if lead:r=lead+'\n\n'+r
    return '@@art '+cab+'\n'+r+'\n'
