# Modelo de revista Bitácora (aprobado por Carlos el 1-ene-2027)
Todo número nuevo se hace a imagen de los nº 1 a 11. Los de referencia: **n10** (el más completo) y **n09**.

Lo que lleva siempre:
- **Almirante:** película de 75-130 s con láminas pintadas en movimiento, mapas y 3D; tres láminas para tocar; documento comentado, mitos, curiosidades, efemérides y libros.
- **Grumete:** película propia de Ammo; **tres juegos interactivos** (lo que más le gusta a Carlos); «Para leer en voz alta», experimento, manualidad para recortar y concurso.
- Web, PDF y EPUB de cada edición. Diccionario. Catálogo en datos/biblioteca.json con su fecha.

Pasos (copiar la carpeta n10 como nNN y cambiar contenido):
1. Láminas de Gemini en nNN/lam; ampliadas en a/l y g/l.
2. a/dib.js (dibujos), a/film.js + film.e.js, a/son.py (com/banda.py o musica.py). g/peli.js, g/son.py (com/songru.py).
3. a/textos.py, a/laminas.e.js, a/est.sh, a/hacer.py. g/laminas.e.js, g/est.sh, g/hacer.py.
4. Apuntar las películas en cola.txt («nNN/a 24 segundos», «nNN/g 30 segundos») y lanzar cola.sh. Comprobar que existe pelicula.mp4 antes de seguir: la cola apunta la línea como hecha aunque falle.
5. glos_a.py, glos_g.py, poner.py; herramientas/cerrojos.py; com/verapp.py; com/subir.sh NN "mensaje".
Probar siempre los juegos en ancho de móvil (390 px), sin desbordes ni errores.
