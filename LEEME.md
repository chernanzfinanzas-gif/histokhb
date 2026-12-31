# Fuentes de los dos libros de Warren Buffett
Rama suelta: no se publica en la web. Textos en l1/ y l2/, láminas en img1/ e img2/, originales de Gemini en orig/.

Montar: `python3 montar.py conf1.py` (El chico que contaba chapas) y `python3 montar.py conf2.py` (Querido accionista). Sale en salida/<id>/.
Gráficos: graf1.py y graf2.py (datos en datos.py). Portadas: cub_foto1.py y cub_foto2.py.
Antes: `npm i @fontsource/eb-garamond @fontsource/nunito`, `pip install weasyprint beautifulsoup4 pillow playwright`, y pandoc.
montar.py usa el lector de biblioteca/woy-3 y el glosario de herramientas/ de la rama main: poner en la variable R (línea 9) la ruta del clon.
Los libros montados van a biblioteca/<id>/ de main, sin tocar el .htaccess.
