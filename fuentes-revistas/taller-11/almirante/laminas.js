import * as F from './_b/film.js';import {perfilEscena} from './_b/flow.js';import {fluencia,cristal,curva,TM} from './_b/film.js';
const quieto=matchMedia('(prefers-reduced-motion: reduce)').matches;
const prep=(c,w,h)=>{const k=Math.min(2,Math.max(1,c.clientWidth*Math.min(devicePixelRatio||1,2)/w));c.width=w*k;c.height=h*k;const g=c.getContext('2d');g.setTransform(k,0,0,k,0,0);return g};
const fondo=(g,w,h,a,b)=>{const q=g.createRadialGradient(w/2,h/2,0,w/2,h/2,w*.75);q.addColorStop(0,a);q.addColorStop(1,b);g.fillStyle=q;g.fillRect(0,0,w,h)};
const visto=(el,f)=>new IntersectionObserver(e=>f(e[e.length-1].isIntersecting),{threshold:.15}).observe(el);
(async()=>{await Promise.all([F.initLam('img/alabe.webp'),document.fonts.load('700 40px Shoulders'),document.fonts.load('500 40px Shoulders')]);
 const vivo=(id,w,h,draw,seg)=>{const b=document.getElementById(id);if(!b)return;const c=b.querySelector('canvas'),r=b.querySelector('input'),bt=b.querySelector('button');const pinta=()=>{const g=prep(c,w,h);g.save();F.usa(g);draw(g,r.value/1000);g.restore()};
  let on=false,ant=0,raf=0;const paso=t=>{if(!on)return;const d=Math.min(.05,(t-ant)/1000);ant=t;r.value=Math.min(1000,+r.value+d*1000/seg);pinta();if(+r.value>=1000){para();return}raf=requestAnimationFrame(paso)};
  const para=()=>{on=false;cancelAnimationFrame(raf);bt.textContent=+r.value>=1000?'Otra vez':'Seguir'},va=()=>{if(+r.value>=1000)r.value=0;on=true;ant=performance.now();bt.textContent='Parar';raf=requestAnimationFrame(paso)};
  bt.onclick=()=>on?para():va();r.oninput=()=>{if(on)para();pinta()};pinta();let ya=false;visto(c,v=>{if(v&&!ya&&!quieto){ya=true;r.value=0;va()}else if(!v&&on)para()});addEventListener('resize',()=>on||pinta())};
 vivo('v-fluencia',1000,860,(g,k)=>{fondo(g,1000,860,'#2a120a','#070505');fluencia(k,730,70,{s:.78});curva(70,250,420,330,k,1)},11);
 vivo('v-cristal',760,1100,(g,k)=>{fondo(g,760,1100,'#16202c','#06080b');cristal(k,380,{s:1,y:1040,foto:Math.max(0,(k-.93)/.07)})},13);
 const d=document.getElementById('v-defensas');if(d){const c=d.querySelector('canvas'),b=[...d.querySelectorAll('[role=switch]')],T=d.querySelector('.grados'),es=d.querySelector('.estado'),mar=d.querySelector('.marca');const o=[1,1,1],q=[1,1,1];let m=1050,on=false,t=4,ant=0;
  const pon=()=>{b.forEach((x,i)=>{x.setAttribute('aria-checked',!!o[i]);if(i==1)x.disabled=!o[0]})};b.forEach((x,i)=>x.onclick=()=>{o[i]=o[i]?0:1;if(i==0&&!o[0])o[1]=0;pon();if(!on||quieto){m=TM(...o);q[0]=o[0];q[1]=o[1];q[2]=o[2];uno()}});
  const uno=()=>{const g=prep(c,1400,760);fondo(g,1400,760,'#3a1206','#0a0403');F.usa(g);perfilEscena(g,{S:300,x:700,y:370,rot:-.12,t,aire:q[0],film:q[1],cer:q[2],metal:m,gas:.9});const M=Math.round(m/10)*10;T.textContent=M.toLocaleString('de-DE',{useGrouping:true})+' °C';const mal=M>=1350;d.classList.toggle('mal',mal);es.textContent=mal?'Se funde':M>1120?'Aguanta, pero poco tiempo':'Aguanta miles de horas';mar.style.left=(m-900)/800*100+'%'};
  const bucle=n=>{if(!on)return;const dt=Math.min(.05,(n-ant)/1000);ant=n;t+=dt;const k=1-Math.exp(-dt*3);m+=(TM(...o)-m)*k*.8;for(let i=0;i<3;i++)q[i]+=(o[i]-q[i])*k;uno();requestAnimationFrame(bucle)};
  pon();uno();visto(c,v=>{if(v&&!on&&!quieto){on=true;ant=performance.now();requestAnimationFrame(bucle)}else if(!v)on=false})}
})();
