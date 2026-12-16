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
  - Sin gesto en 15 minutos: al volver a la app PREGUNTA si volver al inicio de la noche o seguir donde
    lo dejó (Carlos, 16-dic). Con ▶ en la pantalla bloqueada vuelve al inicio de la noche y, durante
    media hora, al abrir la app ofrece «Seguir donde lo dejé».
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
 // Ir a un punto (capítulo y segundo) sin que el reproductor lo pise
 let destino=null;
 function aplica(){if(!destino)return;if(P.st.cap!==destino.cap){destino=null;return}if(au.readyState<1)return;
  if(Math.abs(au.currentTime-destino.t)>2){try{au.currentTime=destino.t}catch(e){}}else{P.st.pos[destino.cap]=au.currentTime;LS.set(P.st);destino=null}}
 function ir(cap,t){if(!cap||!P.c(cap))return;destino={cap:cap,t:t};P.st.cap=cap;P.st.pos[cap]=t;LS.set(P.st);try{P.carga(cap)}catch(e){}aplica()}
 ['loadedmetadata','canplay','playing','timeupdate','seeked'].forEach(e=>au.addEventListener(e,aplica));
 const mm=t=>{t=Math.round(t||0);return Math.floor(t/60)+':'+String(t%60).padStart(2,'0')};
 const donde=x=>x?nom(P.c(x.cap))+(x.pos>5?' (minuto '+mm(x.pos)+')':' (al principio)'):'';
 // Donde se quedó: inicio del capítulo siguiente si acabó uno; si no, donde paró
 function puntoSeguir(){if(D.est==='espera'){const s=sig();if(s)return{cap:s.id,pos:0}}return{cap:P.st.cap,pos:P.st.pos[P.st.cap]||au.currentTime||0}}
 // Volver al punto donde empezó la noche
 function dormido(){if(!D.ck||!P.c(D.ck.cap)){D.est='';guarda();return}ir(D.ck.cap,D.ck.pos);D.est='';guarda();oculta()}
 // Sin gesto en 15 minutos: no se decide solo; se pregunta al volver
 function pregunta(){const alt=puntoSeguir();clearInterval(cuenta);modo='pregunta';
  el('dormT').textContent='¿Te dormiste escuchando?';el('dormS').textContent='Empezaste en el '+donde(D.ck)+'. Lo último que sonó fue '+(D.est==='espera'?'el final del '+nom(P.c()):'el '+donde(alt))+'.';
  boton2('Volver a donde empecé',()=>{dormido()},'Seguir donde lo dejé',()=>{ir(alt.cap,alt.pos);marca(alt.cap,alt.pos);D.est='';guarda();oculta()});el('dorm').hidden=false}
 // Tras ▶ en la pantalla bloqueada: se volvió al inicio de la noche; al abrir, se ofrece deshacerlo
 function deshacer(){const x=D.deshacer;if(!x||Date.now()-x.t>30*60000){if(x){delete D.deshacer;guarda()}return}modo='deshacer';
  el('dormT').textContent='He vuelto a donde empezaste anoche';el('dormS').textContent='Estás en el '+donde(D.ck)+'. ¿Prefieres seguir donde lo dejaste, en el '+donde(x.alt)+'?';
  boton2('Seguir donde lo dejé',()=>{const s=!au.paused;ir(x.alt.cap,x.alt.pos);marca(x.alt.cap,x.alt.pos);delete D.deshacer;guarda();oculta();if(s)au.play().catch(()=>{})},'Está bien así',()=>{delete D.deshacer;guarda();oculta()});el('dorm').hidden=false}
 function boton(){const b=el('bSue');if(!b)return;if(D.on){P.sue='fin';b.classList.add('act');b.textContent='☾ Leer para dormir'}}
 function meta(fin){if(!('mediaSession' in navigator))return;const c=P.c();if(!c)return;
  if(fin){const s=sig();try{navigator.mediaSession.metadata=new MediaMetadata({title:s?'Fin del '+nom(c)+' · pulsa ▶ para seguir':'Fin del libro',artist:document.title,album:'Leer para dormir',artwork:[{src:c.img,sizes:'512x512',type:'image/webp'}]});navigator.mediaSession.playbackState='paused'}catch(e){}}
  ['play','pause','nexttrack'].forEach(a=>{try{navigator.mediaSession.setActionHandler(a,a==='play'?()=>accion('play','pantalla'):a==='pause'?()=>accion('pause'):()=>accion('next','pantalla'))}catch(e){}})}
 // Seguir de forma consciente
 function seguir(origen){oculta();if(caduca()){if(origen!=='pantalla'){pregunta();return}
   D.deshacer={alt:puntoSeguir(),t:Date.now()};dormido();au.play().catch(()=>{});return}
  if(D.est==='espera'){const s=sig();if(!s){D.est='';guarda();return}P.mueve(1);marca(s.id,0);D.est='sonando';guarda();return}
  P.play()}
 function parar(){oculta();const s=sig();if(D.est==='espera'&&s){P.st.cap=s.id;P.st.pos[s.id]=0;LS.set(P.st);P.carga(s.id);marca(s.id,0)}D.est='';guarda()}
 function accion(a,origen){if(!D.on){if(a==='play')P.play();else if(a==='pause')au.pause();else P.mueve(1);return}
  if(a==='pause'){au.pause();marca(P.st.cap,au.currentTime);D.est='';guarda();return}
  if(a==='next'&&D.est!=='espera'){P.mueve(1);marca(P.st.cap,0);D.est='sonando';guarda();return}
  seguir(origen)}
 let cuenta=null,modo='';
 function boton2(t1,f1,t2,f2){const a=el('dormSi'),b=el('dormNo');a.textContent=t1;a.onclick=f1;b.textContent=t2;b.onclick=f2}
 function oculta(){clearInterval(cuenta);cuenta=null;modo='';el('dorm').hidden=true}
 function ofrece(){const s=sig();if(!s)return;let n=5;modo='ofrece';boton2('▶ Seguir',()=>seguir(),'Parar aquí',parar);el('dormT').textContent='Fin del '+nom(P.c());
  const pinta=()=>{el('dormS').textContent='Sigo con el '+nom(s)+' en '+n+' s'};pinta();el('dorm').hidden=false;clearInterval(cuenta);
  cuenta=setInterval(()=>{n--;if(n<=0)seguir();else pinta()},1000)}
 // Menú ☾ Dormir: opción nueva
 const m=el('menuSueno');if(m&&!m.querySelector('[data-dormir]')){const b=document.createElement('button');b.dataset.dormir='1';b.textContent='Leer para dormir';b.onclick=()=>P.sueno('noche');m.insertBefore(b,m.firstChild)}
 let enFin=false;document.addEventListener('ended',e=>{if(e.target===au){enFin=true;setTimeout(()=>{enFin=false},0)}},true);
 const sueno0=P.sueno.bind(P);
 P.sueno=function(x){if(x==='noche'){sueno0(0);D.on=true;D.est='';guarda();if(P.c())marca(P.st.cap,au.currentTime||P.st.pos[P.st.cap]||0);boton();el('menuSueno').classList.remove('on');return}
  if(D.on&&x===0&&(enFin||au.ended)){boton();return}  // el fin de capítulo no apaga el modo
  if(D.on){D.on=false;D.est='';guarda()}sueno0(x)};
 // Gestos de la app
 const play0=P.play.bind(P),mueve0=P.mueve.bind(P),toggle0=P.toggle.bind(P),meta0=P.meta.bind(P);
 P.play=function(id){if(D.on&&!id&&(D.est==='espera'||caduca())){seguir('app');return}play0(id);if(D.on&&id){marca(id,P.st.pos[id]||0);D.est='sonando';guarda()}};
 P.mueve=function(d){mueve0(d);if(D.on){marca(P.st.cap,0);D.est='sonando';guarda()}};
 P.toggle=function(){if(D.on&&!au.paused){accion('pause');return}if(D.on){accion('play');return}toggle0()};
 P.meta=function(){meta0();meta(false)};
 // Sonido
 au.addEventListener('playing',()=>{if(!D.on)return;if(D.est!=='sonando'){marca(P.st.cap,destino&&destino.cap===P.st.cap?destino.t:au.currentTime);D.est='sonando'}D.ult=Date.now();guarda();if(modo==='ofrece')oculta()});
 let tu=0;au.addEventListener('timeupdate',()=>{if(D.on&&!au.paused&&Date.now()-tu>30000){tu=Date.now();D.ult=tu;guarda()}});
 au.addEventListener('ended',()=>{if(!D.on)return;D.est='espera';D.fin=Date.now();guarda();boton();meta(true);if(!document.hidden)ofrece()});
 // Volver a la app (desbloquear con el libro delante)
 document.addEventListener('visibilitychange',()=>{if(document.hidden||!D.on)return;if(caduca())pregunta();else if(D.deshacer)deshacer();else if(D.est==='espera')ofrece()});
 // Salir del libro con la pantalla encendida: ese punto queda guardado
 addEventListener('pagehide',()=>{if(!D.on||document.hidden||!P.st.cap||caduca())return;if(D.est==='espera'&&!caduca()){parar();return}oculta();marca(P.st.cap,au.currentTime||P.st.pos[P.st.cap]||0);D.est='';guarda()});
 // Al abrir
 boton();meta(false);if(caduca())pregunta();else if(D.deshacer)deshacer();
 window.DORMIR={get:()=>D,seguir:seguir,parar:parar,accion:accion,dormido:dormido,pregunta:pregunta};
})();
</script><!--DORMIR-FIN-->'''

for c in sys.argv[1:]:
    c = c.rstrip('/'); f = os.path.join(c, 'index.html'); p = open(f, encoding='utf-8').read()
    if 'const P={st' not in p: print(c, ': sin reproductor'); continue
    p = re.sub(r'<!--DORMIR-INI-->.*?<!--DORMIR-FIN-->', '', p, flags=re.S)
    i = p.rindex('</body>'); p = p[:i] + JS.replace('__SLUG__', os.path.basename(c)) + p[i:]
    open(f, 'w', encoding='utf-8').write(p); print(os.path.basename(c), ': leer para dormir puesto')
