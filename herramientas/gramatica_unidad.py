#!/usr/bin/env python3
"""Monta una unidad del libro de gramática de inglés a partir de su fichero de contenido.

Uso: python3 herramientas/gramatica_unidad.py fuentes-ingles/gramatica/<id>.json [más…]
  Deja biblioteca/gramatica/<id>/index.html con el diseño de la unidad 1 (explicación a la izquierda,
  ejercicios autocorregidos a la derecha, ▶ para oír los ejemplos).
Contenido (json): id, nivel ("A1"…), titulo, sub (opcional, en inglés), intro, apartados [{h, html}],
  cuidado [[mal, bien, explicación]], ejercicios [{t, i, tipo: elige|escribe|bienmal, it}].
  · elige: [frase con ___, [opciones], índice correcto]
  · escribe: [frase con ___ (verbo), [respuestas válidas], 1 si el hueco es largo]
  · bienmal: [frase, 0 bien / 1 mal, versión correcta]
  En el html de los apartados, <ul class="ej" data-voz><li><span class="en">…</span> <span class="es">…</span></li></ul> da ejemplos con ▶.
"""
import json, os, re, sys, html
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLANT = open(os.path.join(R, 'herramientas/plantilla-unidad.html'), encoding='utf-8').read()   # copia de la unidad 1 hecha a mano (17-dic: la unidad 1 pasa a json)
HEAD = PLANT[:PLANT.index('<header class="cab">')]
JS = PLANT[PLANT.index('const $=s=>'):PLANT.index('</script>')]
JS = JS.replace("x[0].replace(/___ ?(you )?(never |just )?___|___/,", "x[0].replace(/___( [a-z']+){0,2} ___|___/,")
NIV = {'A1': 'Nivel A1 · Acceso', 'A2': 'Nivel A2 · Plataforma', 'B1': 'Nivel B1 · Umbral', 'B2': 'Nivel B2 · Avanzado', 'C1': 'Nivel C1 · Dominio'}
plan = json.load(open(os.path.join(R, 'datos/ingles-plan.json'), encoding='utf-8'))
NUM = {u['id']: u['n'] for u in plan['unidades']}
FR = lambda p: [f for f in re.split(r'(?<=[.!?])\s+(?=[A-Z"“])', p.strip()) if f]   # igual que voces_ingles.frases_parrafo
for f in sys.argv[1:]:
    U = json.load(open(f, encoding='utf-8'))
    n = sum(len(e['it']) for e in U['ejercicios'])
    letras = 'ABCDEFGHIJ'
    ap = ''.join(f'\n <div class="ap"><span class="l">{letras[i]}</span><div>\n  <h3>{a["h"]}</h3>\n  {a["html"]}\n </div></div>\n' for i, a in enumerate(U['apartados']))
    cu = ''.join(f'\n   <li><s>{html.escape(m)}</s> → <span class="bien">{html.escape(b)}</span> {e}</li>' for m, b, e in U['cuidado'])
    sub = f' <span style="font-weight:500;color:var(--suave)">({html.escape(U["sub"])})</span>' if U.get('sub') else ''
    H = U.get('historia')
    hist = ''
    if H:
        import glob as _g
        lam = H.get('lam')
        if not lam:
            for fj in _g.glob(os.path.join(R, 'datos/fichas-*.json')):
                Fx = json.load(open(fj, encoding='utf-8'))
                if H['ficha'] in Fx: lam = Fx[H['ficha']].get('lam'); break
        if not lam and os.path.exists(os.path.join(R, f'img/laminas/{H["ficha"]}.webp')): lam = f'img/laminas/{H["ficha"]}.webp'
        ES = H.get('es')
        if ES and (len(ES) != len(H['texto']) or any(len(e) != len(FR(x)) for e, x in zip(ES, H['texto']))):
            print('AVISO: la traducción no cuadra frase a frase, no se pone', U['id']); ES = None
        TRJS = ('<style>.hes{display:none;max-width:70ch;font-size:15px;color:var(--suave);font-style:italic;margin:-6px 0 14px;border-left:3px solid var(--linea,#ddd);padding-left:10px}'
                '.hist.cones .hes,.hes.abierta{display:block}.tres{font:700 11px var(--f-tit,sans-serif);border:1.5px solid var(--linea,#ccc);background:#fff;color:var(--suave);border-radius:12px;padding:2px 7px;cursor:pointer;vertical-align:2px}'
                '.tres.on,.hist.cones .tres{background:var(--acento,#1f6f78);border-color:var(--acento,#1f6f78);color:#fff}</style>'
                '<script>(function(){const h=document.querySelector(".hist"),b=document.getElementById("verES");'
                'b.onclick=()=>{const on=h.classList.toggle("cones");b.textContent=on?"Ocultar traducción":"Ver traducción";h.querySelectorAll(".hes").forEach(e=>e.classList.remove("abierta"));h.querySelectorAll(".tres").forEach(e=>e.classList.remove("on"))};'
                'h.querySelectorAll(".tres").forEach(t=>t.onclick=e=>{e.stopPropagation();const p=t.parentNode.nextElementSibling;t.classList.toggle("on",p.classList.toggle("abierta"))})})()</script>') if ES else ''
        img = f'<img src="../../../{lam}" alt="" style="width:100%;border-radius:6px;margin:6px 0 10px">' if lam else ''
        pq = json.dumps([[q, o, c] for q, o, c in H.get('preguntas', [])], ensure_ascii=False)
        hist = (f'<section class="pag hist" aria-label="Historia"><h2>Historia · {html.escape(H.get("epoca",""))}</h2>{img}'
                f'<h3 style="font:600 22px var(--f-tit);margin:0 0 8px">{html.escape(H["titulo"])}</h3>'
                + ''.join('<p class="hp">' + ' '.join(f'<span class="hf">{html.escape(f)}</span>' for f in FR(x))
                          + (f' <button type="button" class="tres" title="Traducción de este párrafo">ES</button></p><p class="hes">' + ' '.join(f'<span class="hs">{html.escape(t)}</span>' for t in ES[i]) if ES else '') + '</p>'
                          for i, x in enumerate(H['texto']))
                + f'<div class="pie-ex"><button type="button" class="btn sec" id="oirH">▶ Escuchar la historia</button>'
                + ('<button type="button" class="btn sec" id="verES">Ver traducción</button>' if ES else '')
                + f'<a class="btn sec" style="text-decoration:none" href="../../../#/{"d" if H["ficha"].startswith("des-") else "f"}/{H["ficha"]}">Leer más en castellano ›</a></div>'
                f'<h3 style="font:600 17px var(--f-tit);margin:16px 0 4px">Comprueba que lo has entendido</h3><div id="hq"></div></section>' + TRJS +
                f'<script>(function(){{const Q={pq};const c=document.getElementById("hq");'
                f'c.innerHTML=Q.map((q,i)=>`<div class="it"><span class="n">${{i+1}}</span><div class="fr">${{q[0]}}<br><span class="hop">${{q[1].map((o,j)=>`<button type="button" data-hq="${{i}}" data-o="${{j}}">${{o}}</button>`).join("")}}</span></div></div>`).join("");'
                f'c.querySelectorAll("button").forEach(b=>b.onclick=()=>{{b.parentNode.querySelectorAll("button").forEach(z=>z.className="");b.className=(+b.dataset.o===Q[+b.dataset.hq][2])?"si":"no"}});'
                + (f'const A=new Audio("../../../{H["audio"]}"),B=document.getElementById("oirH"),T={json.dumps(H.get("t",[]))},S=[...document.querySelectorAll(".hf")],SE=[...document.querySelectorAll(".hs")];A.preload="none";'
                 f'const pinta=()=>{{let k=-1;T.forEach((x,i)=>{{if(A.currentTime>=x)k=i}});S.concat(SE).forEach((e,i)=>e.style.background=(i%S.length===k&&!A.paused)?"var(--marca,#f6e3a1)":"")}};A.ontimeupdate=pinta;A.onpause=pinta;'
                 f'B.onclick=()=>{{if(A.paused){{A.play();B.textContent="⏸ Pausa"}}else{{A.pause();B.textContent="▶ Escuchar la historia"}}}};A.onended=()=>{{B.textContent="▶ Escuchar la historia";pinta()}}}})()</script>'
                 if H.get('audio') else
                 f'document.getElementById("oirH").onclick=()=>{{try{{speechSynthesis.cancel();const u=new SpeechSynthesisUtterance([...document.querySelectorAll(".hp")].map(p=>p.textContent).join(" "));u.lang="en-GB";u.rate=.9;speechSynthesis.speak(u)}}catch(e){{}}}}}})()</script>'))
    W = U.get('escritura')
    esc = (f'<section class="pag" aria-label="Escribe y habla"><h2>Día 3 · Escribe y habla</h2><p>{W["tarea"]}</p>'
           f'<p style="color:var(--suave)"><b>Para empezar:</b> <i>{html.escape(W["ejemplo"])}</i></p>'
           f'<textarea rows="7" style="width:100%;box-sizing:border-box;font:inherit;padding:8px" placeholder="Write here…"></textarea></section>') if W else ''
    cuerpo = f'''<header class="cab">
 <div class="eti">Inglés con historia · Gramática · {NIV[U["nivel"]]} · Unidad {NUM.get(U["id"], "")}</div>
 <h1>{html.escape(U["titulo"])}{sub}</h1>
 <p>{U["intro"]}</p>
</header>

<main class="libro">
{hist}
<section class="pag" aria-label="Explicación">
 <h2>Explicación</h2>
{ap}
 <div class="cuidado">
  <h3>¡Cuidado! Errores típicos de hispanohablantes</h3>
  <ol>{cu}
  </ol>
 </div>
</section>

<section class="pag" aria-label="Ejercicios" id="ejercicios">
 <h2>Ejercicios</h2>
 <div id="exs"></div>
 <div class="total" id="total">Llevas 0 de {n} respuestas correctas.</div>
</section>
{esc}
</main>
<p class="fin">Los ejemplos suenan con la voz inglesa de tu navegador.</p>

<script>
const EX={json.dumps(U["ejercicios"], ensure_ascii=False)};
{JS.replace("' de 33 respuestas", f"' de {n} respuestas")}</script>
</body></html>'''
    head = re.sub(r'<title>.*?</title>', f'<title>{html.escape(U["titulo"])}</title>', HEAD, count=1).replace('</style>', '.hist{grid-column:1/-1}.hist .hp{max-width:70ch;font-size:17px}.hist img{max-height:340px;object-fit:cover}.hop{display:inline-flex;gap:6px;flex-wrap:wrap;margin:4px 0 0}.hop button{font:inherit;font-size:15px;border:1px solid var(--linea);background:var(--papel);color:var(--tinta);border-radius:16px;padding:3px 12px;cursor:pointer}.hop button.si{background:var(--ok-s);border-color:var(--ok);color:var(--ok)}.hop button.no{background:var(--mal-s);border-color:var(--mal);color:var(--mal)}</style>', 1)
    d = os.path.join(R, 'biblioteca/gramatica', U['id']); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(head + cuerpo)
    pal = len(re.sub('<[^>]+>', ' ', ap).split())
    print(U['id'], '·', pal, 'palabras de explicación ·', n, 'ejercicios')
# el curso (orden, anterior / siguiente) se vuelve a meter en todas las unidades
import subprocess; subprocess.run([sys.executable, os.path.join(R, 'herramientas/gramatica_curso.py')])
