import * as D from './dib.js';import j from 'world-atlas/land-110m.json';import {lienzo,barra,$,$$} from '../../com/lam.js';D.pon(j);
(async()=>{await Promise.all(['400 40px Abril','600 40px Barlow'].map(f=>document.fonts.load(f)));
barra('v-carrera',1400,860,D.usa,(g,k,t)=>D.carrera(k,t),30);barra('v-hielo',1400,860,D.usa,(g,k,t)=>D.taladro(Math.pow(k,1.5)*3190,t),26);
{const c=document.getElementById('v-luz');if(c){const[a,b]=$$('input',c),O=$$('output',c),M=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'],S=$$('[data-l]',c);const l=lienzo('v-luz',1400,760,D.usa,(g,t)=>D.luz(+a.value,+b.value,t));const di=()=>{const v=+a.value;O[0].textContent=v===0?'Ecuador':Math.abs(v)+'° '+(v>0?'norte':'sur');O[1].textContent=M[+b.value];S.forEach(x=>x.setAttribute('aria-pressed',+x.dataset.l===v));l.una()};a.oninput=b.oninput=di;S.forEach(x=>x.onclick=()=>{a.value=x.dataset.l;di()});di()}}
})();
