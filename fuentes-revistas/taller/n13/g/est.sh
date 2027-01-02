R='N.usa(G),G.setTransform(1,0,0,1,0,0)'
python3 ../../com/fotos.py file://$PWD/film.html fr- cartel::76.5 vin0::3.2 vin1::15.3 vin2::22.5 vin3::29.5 vin4::37 vin5::42.8 vin6::48.8 vin7::59.8 "apunta::$R,N.apunta(Object.assign(N.nuevo1(),{a:33,h:[0],n:1}),2)" "colina::$R,N.colina(Object.assign(N.nuevo2(1),{p:3,q:3,lo:[2,4,1]}),2)" "cose::$R,(()=>{const e=N.nuevo3([2,0,7,5,6]);e.ok=[0,1];e.i=2;N.opciones(e,1);N.cose(e,2)})()"
python3 - <<'P'
from PIL import Image
i=Image.open('/home/claude/rev/n13/lam/b13-ammo-portada.png').convert('RGB');i.resize((1728,2304),Image.LANCZOS).save('fr-portada.png')
P
