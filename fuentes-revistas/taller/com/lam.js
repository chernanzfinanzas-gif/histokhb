// Ayudas de las láminas para tocar
export const quieto=matchMedia('(prefers-reduced-motion: reduce)').matches;
export const $=(s,e=document)=>e.querySelector(s),$$=(s,e=document)=>[...e.querySelectorAll(s)];
// lienzo que se anima solo cuando se ve. dibuja(g,t,dt)
export function lienzo(id,w,h,usa,dibuja){const caja=document.getElementById(id);if(!caja)return null;const c=$('canvas',caja);c.style.aspectRatio=w+'/'+h;let on=false,t=1,ant=0;
 const una=(dt=0)=>{const k=Math.min(2,Math.max(.5,c.clientWidth*Math.min(devicePixelRatio||1,2)/w)),W=Math.round(w*k),H=Math.round(h*k);if(c.width!==W||c.height!==H){c.width=W;c.height=H}const g=c.getContext('2d');g.setTransform(k,0,0,k,0,0);g.clearRect(0,0,w,h);g.save();usa(g);dibuja(g,t,dt);g.restore()};
 const bucle=n=>{if(!on)return;const dt=Math.min(.05,Math.max(0,(n-ant)/1000));t+=dt;ant=n;una(dt);requestAnimationFrame(bucle)};
 new IntersectionObserver(e=>{const v=e[e.length-1].isIntersecting;if(v&&!on&&!quieto){on=true;ant=performance.now();requestAnimationFrame(bucle)}else if(!v)on=false},{threshold:.1}).observe(c);
 addEventListener('resize',()=>on||una());una();return{caja,c,una:()=>on||una(),get on(){return on}}}
// lienzo con botón y barra (0..1); se reproduce solo la primera vez que se ve
export function barra(id,w,h,usa,dibuja,seg,o={}){const caja=document.getElementById(id);if(!caja)return;const c=$('canvas',caja),r=$('input[type=range]',caja),bt=$('.desl button',caja);c.style.aspectRatio=w+'/'+h;let on=false,ant=0,t=0,pos=0;
 const pinta=()=>{const k=Math.min(2,Math.max(.5,c.clientWidth*Math.min(devicePixelRatio||1,2)/w)),W=Math.round(w*k),H=Math.round(h*k);if(c.width!==W||c.height!==H){c.width=W;c.height=H}const g=c.getContext('2d');g.setTransform(k,0,0,k,0,0);g.save();usa(g);dibuja(g,r.value/1000,t);g.restore()};
 const para=()=>{on=false;bt.textContent=+r.value>=1000?'Otra vez':'Seguir'},va=()=>{if(+r.value>=1000)r.value=0;on=true;pos=+r.value;ant=performance.now();bt.textContent='Parar';requestAnimationFrame(paso)};
 const paso=n=>{if(!on)return;const d=Math.min(.05,Math.max(0,(n-ant)/1000));ant=n;t+=d;pos=Math.min(1000,pos+d*1000/seg);r.value=pos;pinta();if(+r.value>=1000){para();return}requestAnimationFrame(paso)};
 bt.onclick=()=>on?para():va();r.oninput=()=>{if(on)para();pinta()};pinta();let ya=false;new IntersectionObserver(e=>{const v=e[e.length-1].isIntersecting;if(v&&!ya&&!quieto){ya=true;r.value=0;va()}else if(!v&&on)para()},{threshold:.2}).observe(c);addEventListener('resize',()=>on||pinta())}
