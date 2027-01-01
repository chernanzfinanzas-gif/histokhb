import * as D from './dib.js';import {Loco} from '../../com/loco.js';import {lienzo,barra,$,$$} from '../../com/lam.js';
(async()=>{const hay=i=>document.getElementById('v-'+i);await Promise.all(['400 40px Bevan','600 40px Barlow','700 40px Barlow'].map(f=>document.fonts.load(f)));
if(hay('carrera')){await D.carga({relieve:'img/relieve.webp'});barra('v-carrera',1400,860,D.usa,(g,k,t)=>D.carrera(D.M0+k*(D.M1-D.M0),t),30)}
{const c=hay('horas');if(c){await D.carga({eeuu:'img/eeuu.webp'});const r=$('input',c),B=$$('button',c);let k=0,m=0;const l=lienzo('v-horas',1400,780,D.usa,(g,t,dt)=>{k+=(m-k)*Math.min(1,dt*5||1);if(Math.abs(m-k)<.004)k=m;D.horas(+r.value,k,t)});r.oninput=()=>l.una();B.forEach((b,i)=>b.onclick=()=>{m=i;if(!l.on)k=m;B.forEach(x=>x.setAttribute('aria-pressed',x===b));l.una()})}}
{const c=hay('cuesta');if(c){const R=$$('input',c),O=$$('output',c),B=$$('button',c);const e={n:7,p:2.2,c:'seco',d:0,v:0};const di=()=>{O[0].textContent=e.n;O[1].textContent=e.p.toFixed(1).replace('.',',')+' %'};di();
const monta=async()=>{try{await D.carga({fondo:'img/fondo.webp'});D.conLoco(new Loco({nombre:'C. P. R. R.',niebla:'#cfae74'}).tren(e.n))}catch(_){const i=new Image();i.src='img/fija-cuesta.webp';i.alt=c.getAttribute('aria-label')||'';i.style.width='100%';$('canvas',c).replaceWith(i);return}
let ve=0;const l=lienzo('v-cuesta',1400,780,D.usa,(g,t,dt)=>{const F=D.agarra(e.c),N=D.pide(e.n,e.p),pa=N>F,ob=pa?0:1.2+4.2*Math.min(1,(F-N)/F);ve+=(ob-ve)*Math.min(1,dt*1.6);e.v+=ve*dt;e.d+=(pa?7.5:ve)*dt;D.cuesta(e,t)});
R[0].oninput=()=>{e.n=+R[0].value;D.loco().tren(e.n);di();l.una()};R[1].oninput=()=>{e.p=+R[1].value;di();l.una()};B.forEach(b=>b.onclick=()=>{e.c=b.dataset.c;B.forEach(x=>x.setAttribute('aria-pressed',x===b));l.una()})};
// la locomotora en 3D se prepara al acercarse, para no gastar batería antes
const ob=new IntersectionObserver(v=>{if(v[v.length-1].isIntersecting){ob.disconnect();monta()}},{rootMargin:'700px'});ob.observe(c)}}
})();
