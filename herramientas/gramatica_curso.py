#!/usr/bin/env python3
"""Curso de inglés en orden (A1 → C1) y botones «anterior / siguiente» en las unidades.

Uso: python3 herramientas/gramatica_curso.py
  1. Deja biblioteca/gramatica/curso/index.html: el test de nivel arriba y las 125 unidades
     por nivel y bloque, en el orden de datos/ingles-plan.json.
  2. Mete en cada biblioteca/gramatica/<id>/index.html el bloque <!--CURSO-INI-->…<!--CURSO-FIN-->
     (anterior / siguiente, y marca de «vista» / «hecha») y cambia el enlace de arriba a «‹ Curso de inglés».
  4. Hace tocables las palabras en inglés (historia y ejemplos): significado de datos/ingles-dic.json y 🔊.
  3. Escribe biblioteca/gramatica/.htaccess: el servidor abre cada unidad en su fecha «abre».
Abrir unidades al público: poner "abre": "AAAA-MM-DD" en la unidad de datos/ingles-plan.json.
  No hace falta volver a pasar esta herramienta: el curso y las unidades leen esa fecha al abrirse.
  Sin «abre» (o con fecha futura) la unidad sale como «próximamente», salvo en vista previa (hk_bib_prev).
Se vuelve a pasar cuando se añaden unidades o se graba el audio de alguna historia (icono 🎧).
"""
import json, os, re, html
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = os.path.join(R, 'biblioteca/gramatica')
plan = json.load(open(os.path.join(R, 'datos/ingles-plan.json'), encoding='utf-8'))['unidades']
NIV = {'A1': 'A1 · Acceso', 'A2': 'A2 · Plataforma', 'B1': 'B1 · Umbral', 'B2': 'B2 · Avanzado', 'C1': 'C1 · Dominio'}

# ---- qué unidades tienen la historia grabada (las que la reproducen con new Audio) ----
AUD = [u['id'] for u in plan if 'new Audio("../../../' in open(os.path.join(G, u['id'], 'index.html'), encoding='utf-8').read()]
LISTA = [[u['id'], u['niv'], u['bloque'], u['t']] for u in plan]

# ---- código común: qué está abierto y qué ha hecho el alumno ----
COMUN = ("const hoy=(()=>{const d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')})();"
         "const prev=(()=>{try{return !!JSON.parse(localStorage.getItem('hk_bib_prev')||'0')}catch(e){return false}})();"
         "const hecho=()=>{try{return JSON.parse(localStorage.getItem('hk_ing_curso')||'{}')}catch(e){return {}}};"
         "const abierta=u=>prev||(u.abre&&u.abre<=hoy);")

# ---- 1. página del curso ----
test = open(os.path.join(G, 'test/index.html'), encoding='utf-8').read()
cab = test[:test.index('</style></head><body>')]
cab = re.sub(r'<title>.*?</title>', '<title>Curso de inglés con historia</title>', cab, count=1)
css = ('.w{max-width:760px;margin:0 auto}'
       '.cab .eti{font:600 12px var(--f-tit);letter-spacing:.14em;text-transform:uppercase;color:var(--acento)}'
       '.cab h1{font:600 clamp(26px,4vw,36px)/1.15 var(--f-tit);margin:4px 0 6px}.cab p{margin:0 0 8px;color:var(--suave)}'
       '.pag{background:var(--papel);border:1px solid var(--linea);border-radius:10px;padding:16px clamp(14px,3vw,24px);margin-top:16px}'
       '.btn{display:inline-block;font:600 15px var(--f-tit);border:0;border-radius:18px;padding:9px 20px;cursor:pointer;background:var(--acento);color:var(--papel);text-decoration:none}'
       '.niv h2{font:600 22px var(--f-tit);margin:0 0 2px}.niv .cuenta{color:var(--suave);font-size:14px;margin:0 0 8px}'
       '.blo{font:600 13px var(--f-tit);letter-spacing:.08em;text-transform:uppercase;color:var(--oro);margin:16px 0 6px}'
       '.un{display:flex;gap:10px;align-items:center;padding:9px 10px;border:1px solid var(--linea);border-radius:10px;margin:6px 0;color:var(--tinta);text-decoration:none;background:var(--papel)}'
       'a.un:hover{border-color:var(--acento)}.un .nn{font:600 13px var(--f-tit);color:var(--suave);min-width:2.2em;text-align:right}'
       '.un .tt{flex:1;min-width:0}.un .st{font-size:13px;color:var(--suave);white-space:nowrap}'
       '.un.cerr{opacity:.55}.un.hecha .st{color:var(--ok);font-weight:700}.un.rep .tt{font-style:italic}'
       '.ley{font-size:14px;color:var(--suave)}')
cuerpo = f'''{css}</style></head><body>
<div class="w">
<p><a href="../../../#/ingles" style="color:var(--acento);font-weight:700;text-decoration:none">‹ Inglés con historia</a></p>
<header class="cab"><div class="eti">Inglés con historia</div><h1>Curso de inglés</h1>
<p>Cinco niveles, de A1 a C1, en orden. Cada unidad trae explicación en castellano, errores típicos, ejercicios que se corrigen solos y una historia real para leer y escuchar.</p></header>
<section class="pag"><b>¿No sabes por dónde empezar?</b><p style="margin:6px 0 10px;color:var(--suave)">Haz el test de nivel: unos minutos, y te dice qué unidad te toca.</p><a class="btn" href="../test/">📝 Test de nivel</a></section>
<p class="ley">🎧 historia grabada · ✅ hecha (70 % o más en los ejercicios) · 🔒 próximamente: vamos abriendo un bloque cada poco</p>
<div id="curso"></div>
</div>
<script>
const L={json.dumps(LISTA, ensure_ascii=False)},AUD=new Set({json.dumps(AUD)}),NIV={json.dumps(NIV, ensure_ascii=False)};
{COMUN}
const pinta=P=>{{const ab={{}};(P||[]).forEach(u=>ab[u.id]=u);const H=hecho();let h='',n=0,ult='';
 for(const nv of Object.keys(NIV)){{const us=L.filter(x=>x[1]===nv),abs=us.filter(x=>abierta(ab[x[0]]||{{}})).length;
  h+=`<section class="pag niv" id="${{nv}}"><h2>${{NIV[nv]}}</h2><p class="cuenta">${{us.length}} unidades · ${{abs?abs+' abiertas':'próximamente'}}</p>`;ult='';
  for(const [id,,b,t] of us){{n++;if(b!==ult){{h+=`<div class="blo">${{b}}</div>`;ult=b;}}
   const ok=abierta(ab[id]||{{}}),st=H[id]==='h'?'✅':(ok?(AUD.has(id)?'🎧':''):'🔒'),rep=/^repaso/.test(id)?' rep':'';
   h+=ok?`<a class="un${{H[id]==='h'?' hecha':''}}${{rep}}" href="../${{id}}/"><span class="nn">${{n}}</span><span class="tt">${{t}}</span><span class="st">${{st}}</span></a>`
        :`<div class="un cerr${{rep}}"><span class="nn">${{n}}</span><span class="tt">${{t}}</span><span class="st">${{st}}</span></div>`;}}
  h+='</section>';}}
 document.getElementById('curso').innerHTML=h;}};
pinta(null);fetch('../../../datos/ingles-plan.json',{{cache:'no-cache'}}).then(r=>r.json()).then(d=>pinta(d.unidades)).catch(()=>{{}});
</script>
</body></html>'''
os.makedirs(os.path.join(G, 'curso'), exist_ok=True)
open(os.path.join(G, 'curso/index.html'), 'w', encoding='utf-8').write(cab + cuerpo)

# ---- 2. anterior / siguiente en cada unidad ----
def bloque(uid):
    return (f'<!--CURSO-INI--><nav id="cursoNav" style="max-width:1180px;margin:22px auto 0;display:flex;gap:10px;flex-wrap:wrap;justify-content:space-between"></nav>'
            f'<script>(function(){{const ID={json.dumps(uid)};{COMUN}'
            "const marca=v=>{try{const H=hecho();if(H[ID]!=='h'){H[ID]=v;localStorage.setItem('hk_ing_curso',JSON.stringify(H));}}catch(e){}};marca('v');"
            "const T=document.getElementById('total');if(T){const mira=()=>{const m=T.textContent.match(/(\\d+) de (\\d+)/);if(m&&+m[2]&&+m[1]/+m[2]>=.7)marca('h')};new MutationObserver(mira).observe(T,{childList:true,characterData:true,subtree:true});}"
            "const bt=(u,txt,der)=>u?(abierta(u)?`<a href=\"../${u.id}/\" style=\"flex:1;min-width:220px;text-decoration:none;border:1.5px solid var(--acento);color:var(--acento);border-radius:14px;padding:10px 14px;text-align:${der?'right':'left'};font-weight:700\">${txt}<br><span style=\"font-weight:400;color:var(--tinta)\">${u.t}</span></a>`"
            ":`<div style=\"flex:1;min-width:220px;border:1px dashed var(--linea);border-radius:14px;padding:10px 14px;text-align:${der?'right':'left'};color:var(--suave)\">${txt} · 🔒 próximamente<br><span>${u.t}</span></div>`):'<span style=\"flex:1\"></span>';"
            "fetch('../../../datos/ingles-plan.json',{cache:'no-cache'}).then(r=>r.json()).then(d=>{const U=d.unidades,i=U.findIndex(u=>u.id===ID);if(i<0)return;"
            "document.getElementById('cursoNav').innerHTML=bt(U[i-1],'‹ Anterior',0)+`<a href=\"../curso/#${U[i].niv}\" style=\"align-self:center;color:var(--acento);font-weight:700;text-decoration:none\">☰ Curso</a>`+bt(U[i+1],'Siguiente ›',1);}).catch(()=>{});"
            '})()</script><!--CURSO-FIN-->')

# ---- 4. tocar una palabra en inglés: significado (datos/ingles-dic.json) y 🔊 con la voz del navegador ----
PAL = ('<!--PAL-INI--><style>.pw{cursor:pointer;border-radius:3px}.pw:hover,.pw.sel{background:var(--acento-s,#e3eef0)}'
       '#palPop{position:fixed;z-index:50;max-width:320px;background:var(--papel,#fff);color:var(--tinta,#222);border:1px solid var(--linea,#ccc);'
       'border-radius:12px;box-shadow:0 6px 24px rgba(0,0,0,.18);padding:10px 12px;font-size:15px;line-height:1.4}'
       '#palPop b{font-size:16px}#palPop button{font:inherit;border:1px solid var(--linea,#ccc);background:transparent;border-radius:14px;padding:2px 10px;margin-left:6px;cursor:pointer}'
       '#palPop .np{color:var(--suave,#666);font-style:italic}</style>'
       '<script>(function(){let D=null;const R=/[^\\W\\d_](?:[\\w\'’-]*[^\\W_])?/gu;'
       "fetch('../../../datos/ingles-dic.json').then(r=>r.json()).then(d=>{D=d}).catch(()=>{D={}});"
       "const busca=w=>{if(!D)return null;for(const c of [w,w.replace(/'s$/,''),w.replace(/ies$/,'y'),w.replace(/es$/,''),w.replace(/s$/,''),w.replace(/ed$/,''),w.replace(/d$/,''),w.replace(/ing$/,''),w.replace(/ing$/,'e'),w.replace(/([a-z])\\1(ed|ing)$/,'$1')])if(D[c])return D[c];return null};"
       "const envuelve=el=>{const tw=document.createTreeWalker(el,NodeFilter.SHOW_TEXT),ns=[];while(tw.nextNode())ns.push(tw.currentNode);"
       "ns.forEach(n=>{const t=n.nodeValue;if(!R.test(t))return;R.lastIndex=0;const f=document.createDocumentFragment();let i=0,m;"
       "while((m=R.exec(t))){if(m.index>i)f.appendChild(document.createTextNode(t.slice(i,m.index)));const s=document.createElement('span');s.className='pw';s.textContent=m[0];f.appendChild(s);i=m.index+m[0].length}"
       "if(i<t.length)f.appendChild(document.createTextNode(t.slice(i)));n.parentNode.replaceChild(f,n)})};"
       "document.querySelectorAll('.hf,.en').forEach(envuelve);"
       "const quita=()=>{const p=document.getElementById('palPop');if(p)p.remove();document.querySelectorAll('.pw.sel').forEach(e=>e.classList.remove('sel'))};"
       "const di=t=>{if(typeof hablar==='function')hablar(t);else try{speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);u.lang='en-GB';speechSynthesis.speak(u)}catch(e){}};"
       "document.addEventListener('click',e=>{const el=e.target.closest&&e.target.closest('.pw');if(!el){if(!(e.target.closest&&e.target.closest('#palPop')))quita();return}"
       "e.stopPropagation();quita();el.classList.add('sel');const w=el.textContent,k=w.toLowerCase().replace('’',\"'\"),m=busca(k),prop=!m&&w[0]!==w[0].toLowerCase();"
       "const b=document.createElement('div');b.id='palPop';b.innerHTML='<b></b> <span class=\"sg\"></span><button aria-label=\"Escuchar\">🔊</button>';"
       "b.querySelector('b').textContent=w;const sg=b.querySelector('.sg');if(m)sg.textContent='— '+m;else{sg.className='np';sg.textContent=prop?'nombre propio':'sin traducción en el diccionario'}"
       "b.querySelector('button').onclick=ev=>{ev.stopPropagation();di(w)};document.body.appendChild(b);di(w);"
       "const r=el.getBoundingClientRect(),W=Math.min(320,innerWidth-24);b.style.maxWidth=W+'px';let x=Math.min(Math.max(12,r.left+r.width/2-b.offsetWidth/2),innerWidth-b.offsetWidth-12),y=r.bottom+8;"
       "if(y+b.offsetHeight>innerHeight-12)y=r.top-b.offsetHeight-8;b.style.left=x+'px';b.style.top=y+'px'},true);"
       "addEventListener('scroll',quita,{passive:true});})()</script><!--PAL-FIN-->")

n = 0
for u in plan:
    f = os.path.join(G, u['id'], 'index.html')
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'<!--CURSO-INI-->.*?<!--CURSO-FIN-->', '', s, flags=re.S)
    s = re.sub(r'<!--PAL-INI-->.*?<!--PAL-FIN-->', '', s, flags=re.S)
    s = s.replace('<a href="../../../#/ingles/gramatica" style="color:var(--acento);font-weight:700;text-decoration:none">‹ Clases de gramática</a>',
                  '<a href="../curso/" style="color:var(--acento);font-weight:700;text-decoration:none">‹ Curso de inglés</a>')
    s = s.replace('</body>', bloque(u['id']) + PAL + '</body>', 1)
    open(f, 'w', encoding='utf-8').write(s); n += 1
# ---- 3. el servidor: la carpeta sigue cerrada salvo el curso, el test y cada unidad desde su fecha «abre» ----
fechas = {}
for u in plan:
    if u.get('abre'): fechas.setdefault(u['abre'], []).append(u['id'])
ht = ['# Libro de gramática: cerrado (solo la vista previa del autor) salvo el curso, el test y las unidades ya abiertas.',
      '# Lo escribe herramientas/gramatica_curso.py a partir de las fechas «abre» de datos/ingles-plan.json: no editar a mano.',
      'RewriteEngine On', 'RewriteRule ^(curso|test)(/.*)?$ - [L]']
for f in sorted(fechas):
    ht += [f'RewriteCond %{{TIME}} >={f.replace("-", "")}000000', f'RewriteRule ^({"|".join(fechas[f])})(/.*)?$ - [L]']
ht += ['RewriteCond %{TIME} <20300101000000', 'RewriteRule ^(.*)$ /api/biblio.php?f=gramatica/$1 [L,QSA]']
open(os.path.join(G, '.htaccess'), 'w', encoding='utf-8').write('\n'.join(ht) + '\n')
print('curso:', len(LISTA), 'unidades ·', len(AUD), 'con historia grabada · navegación en', n, 'unidades')
