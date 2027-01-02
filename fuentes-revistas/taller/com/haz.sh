# uso: haz.sh NN  -> textos, almirante, grumete, poner, candados, comprobar y ver
cd /home/claude/rev; N=$1
python3 n$N/a/mas.py && (cd n$N/a && python3 hacer.py | tail -2) && (cd n$N/g && python3 hacer.py | tail -1) && python3 n$N/poner.py | tail -3
python3 /home/claude/histokhb/herramientas/cerrojos.py | tail -1; python3 /home/claude/histokhb/herramientas/cerrojos.py comprobar | tail -1
python3 com/verapp.py almirante-$N bitacora-$N 2>&1 | grep -v -i -E "traceback|file|reset|socket|^ +" | tail -12
