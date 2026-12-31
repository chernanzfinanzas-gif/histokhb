import * as D from './dib.js';import {lienzo,barra,$,$$,quieto} from '../../com/lam.js';
(async()=>{await Promise.all([...['400 40px Abril','600 40px Barlow','700 40px Barlow'].map(f=>document.fonts.load(f)),D.carga('img/grada.webp','img/salto-fondo.webp')]);
barra('v-desfile',1400,780,D.usa,(g,k,t)=>D.desfile(k,t),26);
{const c=document.getElementById('v-salto');if(c){const e={te:2,k:.5},b=$$('button',c);let p=.8;let l=null;l=lienzo('v-salto',1400,780,D.usa,(g,t,dt)=>{p=(p+dt)%3.6;e.k=l&&l.on?D.cl((p-.3)/2.4):.5;D.salto(e,t)});b.forEach((x,i)=>x.onclick=()=>{e.te=i;p=0;b.forEach(y=>y.setAttribute('aria-pressed',y===x));l.una()})}}
{const c=document.getElementById('v-carrera');if(c){const bt=$('button',c),r=$('input[type=range]',c),o=$('output',c),d=$('.dice',c),ch=$('input[type=checkbox]',c);let t=6,on=false,vista=false,fin=0;const com=x=>x.toFixed(1).replace('.',',')+' s';
const L=()=>ch.checked?[{n:'Tú',a:'hoy',t:+r.value,z:Math.max(2.4,4.4-(+r.value-10)*.13),piel:'#c98a5e',camisa:'#ff8a3c',pan:'#23395c',pelo:'#3a2a20',zap:'#fff'},...D.CO]:D.CO;
let l=null;l=lienzo('v-carrera',1400,860,D.usa,(g,T,dt)=>{if(on){t+=dt;if(t>=fin){t=fin;on=false;bt.textContent='Otra carrera';dice()}}D.carrera(t,L(),1400,860)});
const dice=()=>{const P=c=>Math.round(D.pos(c.t,9.58));d.textContent=ch.checked?`Cuando Bolt cruza la meta, tú llevas ${P(L()[0])} metros. Burke, el campeón de 1896, lleva ${P(D.CO[0])}.`:`Cuando Bolt cruza la meta, Burke lleva ${P(D.CO[0])} metros.`};
const sal=()=>{t=-1;fin=Math.max(12,ch.checked?Math.min(+r.value,30):0)+.4;on=true;bt.textContent='Corriendo…';d.textContent='A la vez, cada uno a su velocidad de verdad.';if(!l.on)l.una()};
bt.onclick=sal;const u=()=>{o.textContent=com(+r.value);r.disabled=!ch.checked;on=false;t=9.58;bt.textContent='Dar la salida';dice();l.una()};r.oninput=()=>{ch.checked=true;u()};ch.onchange=u;u();
new IntersectionObserver(e=>{if(e[e.length-1].isIntersecting&&!vista&&!quieto){vista=true;sal()}},{threshold:.35}).observe($('canvas',c))}}
})();
