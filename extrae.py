import json,glob,re,shutil
reads={};edits=[]
use={}
for f in sorted(glob.glob('/root/.claude/projects/-home-claude/*.jsonl')):
  for line in open(f):
    try:o=json.loads(line)
    except: continue
    m=o.get('message') or {}
    c=m.get('content')
    if not isinstance(c,list): continue
    for b in c:
      if b.get('type')=='tool_use' and b.get('name')=='Projects': use[b['id']]=b['input']
      if b.get('type')=='tool_result':
        t=b.get('content'); 
        if isinstance(t,list): t=''.join(x.get('text','') for x in t if isinstance(x,dict))
        i=use.get(b.get('tool_use_id'))
        if not i or not isinstance(t,str): continue
        p=i.get('path','')
        if 'libro-buffett1-cap' not in p: continue
        if i['method']=='project_read':
          try: reads[p]=(o.get('timestamp'),json.loads(t)['content'])
          except Exception as e: print('x',p,e)
        elif i['method']=='project_write' and i.get('edits') and '"replaced":true' in t: edits.append((o.get('timestamp'),p,i['edits']))
for n in range(1,13):
  p=f'claude/libro-buffett1-cap{n:02d}.md'
  if n in(1,2,3,5,11,12):
    ts,s=reads[p]
    for te,pe,e in edits:
      if pe==p and te>ts:
        for a,b in re.findall(r'<<<<<<< SEARCH\n(.*?)\n=======\n(.*?)\n?>>>>>>> REPLACE',e,re.S):
          assert s.count(a)==1,(p,a[:50]); s=s.replace(a,b)
  else: s=open(f'/home/claude/libro-buffett1-cap{n:02d}.md').read()
  open(f'l1/cap{n:02d}.md','w').write(s); print(n,len(s.split()))
