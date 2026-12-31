import * as D from './dib.js';import {lienzo,barra,$,$$,quieto} from '../../com/lam.js';
const nf=(x,d=1)=>x.toLocaleString('es-ES',{minimumFractionDigits:d,maximumFractionDigits:d});
(async()=>{await Promise.all(['400 40px Abril','600 40px Barlow'].map(f=>document.fonts.load(f)));
barra('v-linea',1400,800,D.usa,(g,k,t)=>D.linea(k,t),24);
{const c=document.getElementById('v-equil');if(c){let e=D.nueva(),v=+$('input',c).value,parado=0;const o=$('output',c),d=$('.dice',c),b=$('button',c);const di=()=>{o.textContent=v+' km/h'};di();
 const l=lienzo('v-equil',1400,760,D.usa,(g,t,dt)=>{D.avanza(e,v/3.6,dt);D.equilibrio(e);});
 // reloj propio de la lámina
 b.onclick=()=>{if(e.caida||Math.abs(e.s[0])>.3)e=D.nueva();e.s[2]+=(e.lado=-(e.lado||1))*.42;const e0=e;d.textContent='Se inclina…';clearTimeout(parado);let n=0;const mira=()=>{if(e!==e0)return;if(e.caida){d.textContent=v<15?'Se cae. Va demasiado despacio para corregir a tiempo.':'Se cae.';return}if(++n>28){d.textContent=v>=15&&v<=22?'Se ha enderezado ella sola.':v>22?'Aguanta, pero se va cerrando muy despacio en una curva.':'Aguanta a duras penas.';return}parado=setTimeout(mira,150)};if(quieto){for(let i=0;i<120;i++)D.avanza(e,v/3.6,.03);n=99;l.una()}mira()};
 $('input',c).oninput=x=>{v=+x.target.value;di()}}}
{const c=document.getElementById('v-marchas');if(c){const P=$$('[data-plato]',c),[ip,is]=$$('input',c),O=$$('output',c);let pl=34,gi=.1;const S=[11,12,13,15,17,19,21,23,25,28,32];const pi=()=>S[+ip.value],l=lienzo('v-marchas',1400,760,D.usa,(g,t,dt)=>{gi+=dt*.62;D.marchas(pl,pi(),+is.value,gi)});
 const di=()=>{const q=D.cuentas(pl,pi(),+is.value);O[0].textContent=nf(q.av)+' m';O[1].textContent=Math.round(q.kg)+' kg';O[2].textContent=Math.round(q.vel)+' km/h';$('.dice',c).textContent=q.kg>45?'Cada pedalada es como poner de pie a una persona sobre el pedal.':q.kg>25?'Se puede, un rato y de pie sobre la bici.':q.kg>14?'Cuesta, pero se aguanta.':'Ritmo cómodo para las piernas.'};
 P.forEach(b=>b.onclick=()=>{pl=+b.dataset.plato;P.forEach(x=>x.setAttribute('aria-pressed',x===b));di();l.una()});ip.oninput=is.oninput=()=>{di();l.una()};di()}}
})();
