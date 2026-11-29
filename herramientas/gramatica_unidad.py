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
PLANT = open(os.path.join(R, 'biblioteca/gramatica/perfecto-vs-pasado/index.html'), encoding='utf-8').read()
HEAD = PLANT[:PLANT.index('<header class="cab">')]
JS = PLANT[PLANT.index('const $=s=>'):PLANT.index('</script>')]
JS = JS.replace("x[0].replace(/___ ?(you )?(never |just )?___|___/,", "x[0].replace(/___( [a-z']+){0,2} ___|___/,")
NIV = {'A1': 'Nivel A1 · Acceso', 'A2': 'Nivel A2 · Plataforma', 'B1': 'Nivel B1 · Umbral', 'B2': 'Nivel B2 · Avanzado', 'C1': 'Nivel C1 · Dominio'}
plan = json.load(open(os.path.join(R, 'datos/ingles-plan.json'), encoding='utf-8'))
NUM = {u['id']: u['n'] for u in plan['unidades']}
for f in sys.argv[1:]:
    U = json.load(open(f, encoding='utf-8'))
    n = sum(len(e['it']) for e in U['ejercicios'])
    letras = 'ABCDEFGHIJ'
    ap = ''.join(f'\n <div class="ap"><span class="l">{letras[i]}</span><div>\n  <h3>{a["h"]}</h3>\n  {a["html"]}\n </div></div>\n' for i, a in enumerate(U['apartados']))
    cu = ''.join(f'\n   <li><s>{html.escape(m)}</s> → <span class="bien">{html.escape(b)}</span> {e}</li>' for m, b, e in U['cuidado'])
    sub = f' <span style="font-weight:500;color:var(--suave)">({html.escape(U["sub"])})</span>' if U.get('sub') else ''
    cuerpo = f'''<header class="cab">
 <div class="eti">Inglés con historia · Gramática · {NIV[U["nivel"]]} · Unidad {NUM.get(U["id"], "")}</div>
 <h1>{html.escape(U["titulo"])}{sub}</h1>
 <p>{U["intro"]}</p>
</header>

<main class="libro">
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
</main>
<p class="fin">Los ejemplos suenan con la voz inglesa de tu navegador.</p>

<script>
const EX={json.dumps(U["ejercicios"], ensure_ascii=False)};
{JS.replace("' de 33 respuestas", f"' de {n} respuestas")}</script>
</body></html>'''
    head = re.sub(r'<title>.*?</title>', f'<title>{html.escape(U["titulo"])}</title>', HEAD, count=1)
    d = os.path.join(R, 'biblioteca/gramatica', U['id']); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(head + cuerpo)
    pal = len(re.sub('<[^>]+>', ' ', ap).split())
    print(U['id'], '·', pal, 'palabras de explicación ·', n, 'ejercicios')
