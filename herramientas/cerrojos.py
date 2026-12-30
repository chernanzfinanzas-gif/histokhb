#!/usr/bin/env python3
"""Cerrojos de la Biblioteca: cada carpeta de biblioteca/ queda cerrada hasta la fecha de datos/biblioteca.json.

  python3 herramientas/cerrojos.py            escribe los que faltan o tienen otra fecha (solo lo que aún no ha salido)
  python3 herramientas/cerrojos.py comprobar  no toca nada; termina con error si alguno falta o no cuadra

Pasarlo SIEMPRE después de añadir algo al catálogo o de cambiar una fecha.
"""
import datetime, json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
solo = 'comprobar' in sys.argv[1:]
hoy = datetime.date.today().isoformat()
B = json.load(open(os.path.join(R, 'datos/biblioteca.json'), encoding='utf-8'))
mal = 0
for x in B['revistas'] + B['libros'] + B['novela']:
    if x.get('fecha', '') <= hoy: continue  # ya publicado: no se toca
    c = os.path.basename(x['web'].rstrip('/')); f = x['fecha'].replace('-', '') + '000000'
    p = os.path.join(R, 'biblioteca', c, '.htaccess')
    txt = (f"# Cerrado hasta su salida (hora del servidor, {f}): antes, todo pasa por api/biblio.php,\n"
           "# que solo lo sirve a la vista previa del autor. Después, se sirve normal sin tocar nada.\n"
           "RewriteEngine On\n"
           f"RewriteCond %{{TIME}} <{f}\n"
           f"RewriteRule ^(.*)$ /api/biblio.php?f={c}/$1 [L,QSA]\n")
    v = open(p, encoding='utf-8').read() if os.path.exists(p) else ''
    m = re.search(r'^RewriteCond %\{TIME\} <(\d+)', v, re.M)
    if m and m.group(1) == f: continue
    mal += 1
    print(c, '·', m.group(1)[:8] if m else 'sin cerrojo', '->', x['fecha'])
    if not solo: open(p, 'w', encoding='utf-8').write(txt)
print('Todo cuadra.' if not mal else f"{mal} {'por arreglar' if solo else 'arreglados'}.")
sys.exit(1 if solo and mal else 0)
