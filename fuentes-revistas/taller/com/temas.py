"""temas.py: cambia campos de una revista en el catálogo sin tocar el resto del fichero"""
import json,re
def poner(id,**k):
    p='/home/claude/histokhb/datos/biblioteca.json';s=open(p).read();i=s.index('{"id":"%s"'%id);d,f=json.JSONDecoder().raw_decode(s[i:]);d.update(k);s=s[:i]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[i+f:];json.loads(s);open(p,'w').write(s)

def nueva(n,fecha='2030-01-01',**k):
    """Copia escondida de un número ya publicado, para que Carlos la revise: misma ficha, carpeta «-nueva» y fecha lejana"""
    p='/home/claude/histokhb/datos/biblioteca.json';s=open(p).read()
    for pre in('almirante','bitacora'):
        a=f'{pre}-{n:02d}';b=a+'-nueva';i=s.index('{"id":"%s"'%a);d,f=json.JSONDecoder().raw_decode(s[i:])
        d=json.loads(json.dumps(d,ensure_ascii=False).replace(a,b));d['fecha']=fecha;d['sub']='VERSIÓN NUEVA, PARA REVISAR. '+d['sub'].replace('VERSIÓN NUEVA, PARA REVISAR. ','');d.update(k.get(pre,{}));new=json.dumps(d,ensure_ascii=False,separators=(',',':'))
        if f'"id":"{b}"' in s:
            j=s.index('{"id":"%s"'%b);_,g=json.JSONDecoder().raw_decode(s[j:]);s=s[:j]+new+s[j+g:]
        else:s=s[:i+f]+','+new+s[i+f:]
    json.loads(s);open(p,'w').write(s)
