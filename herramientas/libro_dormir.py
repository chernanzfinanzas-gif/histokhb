#!/usr/bin/env python3
"""Modo «Leer para dormir» del reproductor de audiolibros (idea de Carlos, 15-dic-2026).

Uso: python3 herramientas/libro_dormir.py <carpeta del libro> [más…]
  Mete (o sustituye) el bloque <!--DORMIR-INI-->…<!--DORMIR-FIN--> antes de </body> y la opción
  «Leer para dormir» en el menú ☾ Dormir. Aplicarlo después de visor_novela.py / libro_reanuda.py.

Cómo funciona (todo en el aparato; lo guardado viaja con el código como siempre, vía libro_sync):
  - Al empezar a sonar se guarda el PUNTO DE CONTROL: donde empieza esa noche.
  - Al acabar cada capítulo se para (no pasa solo al siguiente) y la pantalla bloqueada dice
    «Fin del capítulo · pulsa ▶ para seguir».
  - Gestos conscientes que siguen (15 minutos de margen): ▶ o ⏭ en los controles de la pantalla
    bloqueada o en la app; o desbloquear con el libro delante (sigue solo en 5 s, con «Parar aquí»).
  - Sin gesto en 15 minutos: se supone dormido y la próxima vez vuelve al punto de control.
  - Pasar de capítulo, pausar a mano o salir del libro con la pantalla encendida mueven el punto
    de control a ese sitio. Si el sistema corta la app con la pantalla apagada, no cuenta.
"""
import os, re, sys

JS = r'''<!--DORMIR-INI--><style>
#dorm{position:fixed;left:50%;bottom:calc(18px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);z-index:9999;width:min(92vw,420px);
 background:#1d2233;color:#f3efe4;border-radius:16px;padding:16px 18px;box-shadow:0 8px 30px rgba(0,0,0,.45);font:15px/1.4 system-ui,sans-serif;text-align:center}
#dorm[hidden]{display:none}#dorm b{display:block;font-size:17px;margin-bottom:4px}#dorm .bt2{display:flex;gap:10px;justify-content:center;margin-top:12px}
#dorm button{border:0;border-radius:24px;padding:11px 18px;font:600 15px system-ui,sans-serif;cursor:pointer}
#dorm .si{background:#e9c46a;color:#1d2233}#dorm .no{background:transparent;color:#f3efe4;border:1px solid #f3efe455}
</style><div id="dorm" hidden><b id="dormT"></b><span id="dormS"></span><div class="bt2"><button class="si" id="dormSi">▶ Seguir</button><button class="no" id="dormNo">Parar aquí</button></div></div>
<script>
(function(){if(typeof au==='undefined'||typeof P==='undefined'||typeof LS==='undefined')return;
 const K='hk_dormir___SLUG__',VENT=15*60000,el=id=>document.getElementById(id);
 let D={};try{D=JSON.parse(localStorage.getItem(K))||{}}catch(e){}
 const guarda=()=>{try{localStorage.setItem(K,JSON.stringify(D))}catch(e){}};
 const marca=(cap,pos)=>{D.ck={cap:cap,pos:Math.max(0,pos||0)};guarda()};
 const idx=()=>CAPS.findIndex(x=>x.id===P.st.cap);
 const sig=()=>{let j=idx()+1;while(CAPS[j]&&!CAPS[j].a)j++;return CAPS[j]||null};
 const nom=c=>c?(c.n?'capítulo '+c.n:c.t):'';
 const caduca=()=>D.on&&((D.est==='espera'&&Date.now()-(D.fin||0)>VENT)||(D.est==='sonando'&&au.paused&&Date.now()-(D.ult||0)>VENT));
 // Dormido: vuelve al punto donde empezó la noche
 function dormido(){if(!D.ck||!P.c(D.ck.cap)){D.est='';guarda();return}
  P.st.cap=D.ck.cap;P.st.pos[D.ck.cap]=D.ck.pos;LS.set(P.st);D.est='';guarda();
  const t=D.ck.pos;try{P.carga(D.ck.cap);if(au.readyState>0)au.currentTime=t;au.addEventListener('loadedmetadata',()=>{try{au.currentTime=t}catch(e){}P.st.pos[P.st.cap]=t;LS.set(P.st)},{once:true})}catch(e){}oculta()}
 function boton(){const b=el('bSue');if(!b)return;if(D.on){P.sue='fin';b.classList.add('act');b.textContent='☾ Leer para dormir'}}
 function meta(fin){if(!('mediaSession' in navigator))return;const c=P.c();if(!c)return;
  if(fin){const s=sig();try{navigator.mediaSession.metadata=new MediaMetadata({title:s?'Fin del '+nom(c)+' · pulsa ▶ para seguir':'Fin del libro',artist:document.title,album:'Leer para dormir',artwork:[{src:c.img,sizes:'512x512',type:'image/webp'}]});navigator.mediaSession.playbackState='paused'}catch(e){}}
  ['play','pause','nexttrack'].forEach(a=>{try{navigator.mediaSession.setActionHandler(a,a==='play'?()=>accion('play'):a==='pause'?()=>accion('pause'):()=>accion('next'))}catch(e){}})}
 // Seguir de forma consciente
 function seguir(){oculta();if(caduca()){dormido();au.play().catch(()=>{});return}
  if(D.est==='espera'){const s=sig();if(!s){D.est='';guarda();return}P.mueve(1);marca(s.id,0);D.est='sonando';guarda();return}
  P.play()}
 function parar(){oculta();const s=sig();if(D.est==='espera'&&s){P.st.cap=s.id;P.st.pos[s.id]=0;LS.set(P.st);P.carga(s.id);marca(s.id,0)}D.est='';guarda()}
 function accion(a){if(!D.on){if(a==='play')P.play();else if(a==='pause')au.pause();else P.mueve(1);return}
  if(a==='pause'){au.pause();marca(P.st.cap,au.currentTime);D.est='';guarda();return}
  if(a==='next'&&D.est!=='espera'){P.mueve(1);marca(P.st.cap,0);D.est='sonando';guarda();return}
  seguir()}
 let cuenta=null;
 function oculta(){clearInterval(cuenta);cuenta=null;el('dorm').hidden=true}
 function ofrece(){const s=sig();if(!s)return;let n=5;el('dormT').textContent='Fin del '+nom(P.c());
  const pinta=()=>{el('dormS').textContent='Sigo con el '+nom(s)+' en '+n+' s'};pinta();el('dorm').hidden=false;clearInterval(cuenta);
  cuenta=setInterval(()=>{n--;if(n<=0)seguir();else pinta()},1000)}
 el('dormSi').onclick=seguir;el('dormNo').onclick=parar;
 // Menú ☾ Dormir: opción nueva
 const m=el('menuSueno');if(m&&!m.querySelector('[data-dormir]')){const b=document.createElement('button');b.dataset.dormir='1';b.textContent='Leer para dormir';b.onclick=()=>P.sueno('noche');m.insertBefore(b,m.firstChild)}
 let enFin=false;document.addEventListener('ended',e=>{if(e.target===au){enFin=true;setTimeout(()=>{enFin=false},0)}},true);
 const sueno0=P.sueno.bind(P);
 P.sueno=function(x){if(x==='noche'){sueno0(0);D.on=true;D.est='';guarda();if(P.c())marca(P.st.cap,au.currentTime||P.st.pos[P.st.cap]||0);boton();el('menuSueno').classList.remove('on');return}
  if(D.on&&x===0&&(enFin||au.ended)){boton();return}  // el fin de capítulo no apaga el modo
  if(D.on){D.on=false;D.est='';guarda()}sueno0(x)};
 // Gestos de la app
 const play0=P.play.bind(P),mueve0=P.mueve.bind(P),toggle0=P.toggle.bind(P),meta0=P.meta.bind(P);
 P.play=function(id){if(D.on&&!id&&(D.est==='espera'||caduca())){seguir();return}play0(id);if(D.on&&id){marca(id,P.st.pos[id]||0);D.est='sonando';guarda()}};
 P.mueve=function(d){mueve0(d);if(D.on){marca(P.st.cap,0);D.est='sonando';guarda()}};
 P.toggle=function(){if(D.on&&!au.paused){accion('pause');return}if(D.on){accion('play');return}toggle0()};
 P.meta=function(){meta0();meta(false)};
 // Sonido
 au.addEventListener('playing',()=>{if(!D.on)return;if(D.est!=='sonando'){marca(P.st.cap,au.currentTime);D.est='sonando'}D.ult=Date.now();guarda();oculta()});
 let tu=0;au.addEventListener('timeupdate',()=>{if(D.on&&!au.paused&&Date.now()-tu>30000){tu=Date.now();D.ult=tu;guarda()}});
 au.addEventListener('ended',()=>{if(!D.on)return;D.est='espera';D.fin=Date.now();guarda();boton();meta(true);if(!document.hidden)ofrece()});
 // Volver a la app (desbloquear con el libro delante)
 document.addEventListener('visibilitychange',()=>{if(document.hidden||!D.on)return;if(caduca())dormido();else if(D.est==='espera')ofrece()});
 // Salir del libro con la pantalla encendida: ese punto queda guardado
 addEventListener('pagehide',()=>{if(!D.on||document.hidden||!P.st.cap)return;if(D.est==='espera'&&!caduca()){parar();return}oculta();marca(P.st.cap,au.currentTime||P.st.pos[P.st.cap]||0);D.est='';guarda()});
 // Al abrir
 if(caduca())dormido();boton();meta(false);
 window.DORMIR={get:()=>D,seguir:seguir,parar:parar,accion:accion,dormido:dormido};
})();
</script><!--DORMIR-FIN-->'''

for c in sys.argv[1:]:
    c = c.rstrip('/'); f = os.path.join(c, 'index.html'); p = open(f, encoding='utf-8').read()
    if 'const P={st' not in p: print(c, ': sin reproductor'); continue
    p = re.sub(r'<!--DORMIR-INI-->.*?<!--DORMIR-FIN-->', '', p, flags=re.S)
    i = p.rindex('</body>'); p = p[:i] + JS.replace('__SLUG__', os.path.basename(c)) + p[i:]
    open(f, 'w', encoding='utf-8').write(p); print(os.path.basename(c), ': leer para dormir puesto')
