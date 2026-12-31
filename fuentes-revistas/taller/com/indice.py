"""indice.py NN...: comprueba en móvil que el índice no se pisa"""
import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);pg=b.new_page(viewport={'width':390,'height':800})
    for n in sys.argv[1:]:
        pg.goto(f'file:///home/claude/rev/n{n}/sal-a/index.html');pg.wait_for_timeout(900)
        print(n,pg.evaluate("[...document.querySelectorAll('.ruta li')].map(l=>{const b=l.querySelector('b'),r=document.createRange();r.selectNodeContents(b);return Math.round(l.querySelector('span').getBoundingClientRect().left-r.getBoundingClientRect().right)})"))
