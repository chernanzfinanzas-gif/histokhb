#!/usr/bin/env python3
"""Pone la traducción al castellano de las historias de las unidades (historia.es), frase a frase.
Uso: python3 herramientas/historias_es.py fuentes-ingles/traducciones/<lote>.json
  El lote es {id: [[frases del párrafo 1], [párrafo 2], …]}; cada párrafo debe tener tantas frases como el inglés
  (mismo corte que voces_ingles.frases_parrafo). Si no cuadra, avisa y no toca esa unidad."""
import json, re, sys, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FR = lambda p: [f for f in re.split(r'(?<=[.!?])\s+(?=[A-Z"“])', p.strip()) if f]
ok = []
for lote in sys.argv[1:]:
    for i, es in json.load(open(lote, encoding='utf-8')).items():
        f = os.path.join(R, 'fuentes-ingles/gramatica', i + '.json'); U = json.load(open(f, encoding='utf-8')); H = U['historia']
        en = [FR(p) for p in H['texto']]
        if len(es) != len(en) or any(len(a) != len(b) for a, b in zip(es, en)):
            print('NO CUADRA', i, [len(x) for x in en], [len(x) for x in es]); continue
        H['es'] = es; json.dump(U, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); ok.append(i)
print(len(ok), 'traducciones puestas')
