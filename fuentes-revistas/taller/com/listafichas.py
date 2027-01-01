import json
d=json.load(open('/home/claude/histokhb/datos/indice.json'))['fichas']
it=d.items() if isinstance(d,dict) else [(x.get('id'),x) for x in d]
for k,x in it: print(k,(x.get('titulo') or x.get('t') or '')if isinstance(x,dict) else x)
