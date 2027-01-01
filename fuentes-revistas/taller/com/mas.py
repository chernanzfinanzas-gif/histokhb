"""mas.py: amplía textos.md. amplia(NN, {articulo:[(principio del apartado o '' = entrada, texto)]}, extra={bloque:[líneas]}, cambia=[(a,b)], fichas={articulo:[(id,rótulo)]})
El texto se añade al final de ese apartado. {f:id|rótulo} enlaza a una ficha o desarrollo de la app. Base en textos0.md, resultado en textos.md."""
import re,os,shutil,json
IX=json.load(open('/home/claude/histokhb/datos/indice.json'))['fichas'];_d=json.load(open('/home/claude/histokhb/datos/desarrollos.json'));DS=_d.get('desarrollos',_d) if isinstance(_d,dict) else {q['id']:q for q in _d}
def url(i):
    assert i in IX or i in DS,('NO EXISTE LA FICHA',i);return f'../../#/{"d" if i in DS else "f"}/{i}'
enl=lambda s:re.sub(r'\{f:([^|}]+)\|([^}]+)\}',lambda m:f'[{m[2]}]({url(m[1])})',s)
def amplia(N,mas,extra={},cambia=(),fichas={}):
    d=f'/home/claude/rev/n{N}/a/';b=d+'textos0.md'
    if not os.path.exists(b):shutil.copy(d+'textos.md',b)
    T=open(b).read()
    for x,y in cambia:assert x in T,('cambia',x[:60]);T=T.replace(x,y)
    P=re.split(r'(?m)^(?=@@)',T);o=[]
    for p in P:
        h=p.split('\n',1)[0];id=h[6:].split('|')[0].strip() if h.startswith('@@art ') else h[2:].strip()
        if h.startswith('@@art ') and (id in mas or id in fichas):
            S=re.split(r'(?m)^(?=## )',p)
            for k,t in mas.get(id,[]):
                q=[i for i,s in enumerate(S) if (i==0 if k=='' else s.startswith('## '+k))];assert q,('apartado',id,k);S[q[0]]=S[q[0]].rstrip()+'\n\n'+t.strip()+'\n\n'
            p=''.join(S)
            if fichas.get(id):p=p.rstrip()+'\n\n{{Sigue en historiatotal.es|'+' · '.join(f'[{r}]({url(i)})' for i,r in fichas[id])+'}}\n\n'
        if id in extra:p=p.rstrip()+'\n'+'\n'.join(extra[id])+'\n\n'
        if h.startswith('@@efem'):
            M='ene feb mar abr may jun jul ago sep oct nov dic'.split();L=p.strip().split('\n');E=[x for x in L[2:] if x.strip()]
            f=lambda x:(M.index(x.split('|')[0].split()[1][:3]),int(x.split()[0]),int(re.sub(r'\D','',x.split('|')[1]) or 0)*(-1 if 'a. C' in x.split('|')[1] else 1))
            p='\n'.join(L[:2]+sorted(E,key=f))+'\n\n'
        o.append(p)
    T=enl(''.join(o));open(d+'textos.md','w').write(T)
    W=lambda s:len(re.sub(r'\]\([^)]*\)|[#*>\[\]{}|]',' ',s).split())
    print(N,'total',W(T),{p[6:].split('|')[0]:W(p) for p in re.split(r'(?m)^(?=@@)',T) if p.startswith('@@art')})
