# uso: lam.sh <origen> <capNN>  (Libro 1)
set -e; cd /home/claude/buffett; cp "$1" orig/$2.png
python3 - "$2" <<'P'
import sys;from PIL import Image
n=sys.argv[1];im=Image.open(f'orig/{n}.png').convert('RGB');print(im.size)
im.save(f'img1/{n}.png');im.save(f'img1/{n}.webp',quality=86);im.save(f'img1/{n}.jpg',quality=88)
P
python3 montar.py conf1.py | tail -1; O=/mnt/user-data/outputs; S=el-chico-que-contaba-chapas
cp salida/$S/$S.pdf "$O/l1/El chico que contaba chapas.pdf"; cp salida/$S/$S.epub "$O/l1/El chico que contaba chapas.epub"; cp -r salida/$S paq/biblioteca/; cp orig/* paq/fuentes/orig/
(cd paq && zip -qr "$O/paquete/Libros Buffett - paquete para la Biblioteca.zip" . -x '*__pycache__*')
grep -o "<img[^>]*$2[^>]*>" salida/$S/index.html; pdfinfo salida/$S/$S.pdf | grep Pages
