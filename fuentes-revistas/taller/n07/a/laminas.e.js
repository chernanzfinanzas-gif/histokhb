import * as D from './dib.js';import j from 'us-atlas/counties-10m.json';import {lienzo,barra,$,$$,quieto} from '../../com/lam.js';D.pon(j);
(async()=>{await Promise.all(['400 40px Abril','600 40px Barlow'].map(f=>document.fonts.load(f)));
barra('v-capas',1400,860,D.usa,(g,k,t)=>D.capas(k,t),30);barra('v-corte',1400,780,D.usa,(g,k,t)=>D.corte(k,t),26);
{const c=document.getElementById('v-barreras');if(c){const z=$('.abre',c);let p=0,m=0;const tx=['¿Dónde hay que apuntarse?','¿Cuánto cuesta?','Hacer el examen','Entregar el papel','Otra vez'];const l=lienzo('v-barreras',1400,780,D.usa,(g,t,dt)=>{if(p<m){p=quieto?m:Math.min(m,p+dt*.6);if(p>=m)z.disabled=false}D.barreras(Math.min(4,p),t)});z.onclick=()=>{if(m>=4){m=p=0}else{m++;if(l.on)z.disabled=true;else p=m}z.textContent=tx[m];l.una()};z.textContent=tx[0];l.una()}}
})();
