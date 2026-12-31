"""temas.py: cambia campos de una revista en el catálogo sin tocar el resto del fichero"""
import json,re
def poner(id,**k):
    p='/home/claude/histokhb/datos/biblioteca.json';s=open(p).read();i=s.index('{"id":"%s"'%id);d,f=json.JSONDecoder().raw_decode(s[i:]);d.update(k);s=s[:i]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[i+f:];json.loads(s);open(p,'w').write(s)
