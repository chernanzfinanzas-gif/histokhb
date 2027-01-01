// Flujo real (teoria de Joukowski) alrededor de un perfil curvado
import {cl,lerp,hash,heat,ss} from './base.js';
const cx=-.115,cy=.30,Rr=Math.hypot(1-cx,cy),al=.10,Ga=4*Math.PI*Rr*Math.sin(al+Math.asin(cy/Rr));
const J=(x,y)=>{const d=x*x+y*y;return[x+x/d,y-y/d]};
export const perfil=(k=1,n=220)=>{const p=[];for(let i=0;i<n;i++){const a=-Math.asin(cy/Rr)+i/n*2*Math.PI;p.push(J(cx+Rr*k*Math.cos(a),cy+Rr*k*Math.sin(a)))}return p};
function vel(x,y){ // velocidad en el plano del circulo, pasada al fisico
 const X=x-cx,Y=y-cy,d=X*X+Y*Y,c=Math.cos(al),s=Math.sin(al),R2=Rr*Rr;
 // W = e^-ia - R2 e^ia / Z^2 + iG/(2pi Z)
 const zr=(X*X-Y*Y)/(d*d),zi=-2*X*Y/(d*d);
 let u=c-R2*(c*zr-s*zi),v=-s-R2*(c*zi+s*zr);
 u+=Ga/(2*Math.PI)*Y/d; v+=Ga/(2*Math.PI)*X/d;
 const q=x*x-y*y,r=2*x*y,m=q*q+r*r,Dr=1-q/m,Di=r/m,D=Math.max(Dr*Dr+Di*Di,.02);
 return[u/D,-v/D]}
export const lineas=[];
for(let k=0;k<54;k++){let x=-5.2,y=-3.4+k*.135,p=[],t=0;for(let i=0;i<2600&&x<5.4;i++){const dt=.006;let[a,b]=vel(x,y),[c,d]=vel(x+a*dt/2,y+b*dt/2);const sp=Math.hypot(c,d),l=Math.min(1,.05/(sp*dt+1e-6));x+=c*dt*l;y+=d*dt*l;t+=dt*l;const X=x-cx,Y=y-cy,m=Math.hypot(X,Y);if(m<Rr*1.004){x=cx+X/m*Rr*1.004;y=cy+Y/m*Rr*1.004}if(i%4==0){const q=J(x,y);p.push([q[0],q[1],t])}}lineas.push(p)}
const at=(p,t)=>{let a=0,b=p.length-1;if(t>=p[b][2])return null;while(b-a>1){const m=(a+b)>>1;p[m][2]<=t?a=m:b=m}return a};
export const M=(S,ox,oy,rot)=>{const c=Math.cos(rot),s=Math.sin(rot);return(q)=>[ox+S*(q[0]*c-q[1]*s),oy-S*(q[0]*s+q[1]*c)]};
const path=(g,pts,m)=>{g.beginPath();pts.forEach((q,i)=>{const[a,b]=m(q);i?g.lineTo(a,b):g.moveTo(a,b)});g.closePath()};
export const PERF=perfil(1);
const canal=(a,b,f)=>{ // canal interior entre abscisas a..b del perfil
 const up=[],lo=[],xs=PERF.map(p=>p[0]),n=PERF.length;const Y=(x,top)=>{let best=null;for(let i=0;i<n;i++){const p=PERF[i],q=PERF[(i+1)%n];if((p[0]-x)*(q[0]-x)<=0&&p[0]!==q[0]){const y=lerp(p[1],q[1],(x-p[0])/(q[0]-p[0]));if(best===null||(top?y>best:y<best))best=y}}return best};
 for(let i=0;i<=48;i++){const x=lerp(a,b,i/48),u=Y(x,1),l=Y(x,0),c=(u+l)/2,h=(u-l)/2,r=Math.pow(Math.sin(Math.PI*i/48),.42);up.push([x,c+h*f*r]);lo.push([x,c-h*f*r])}
 return up.concat(lo.reverse())};
export const CAN=[canal(-1.93,-1.42,.60),canal(-1.28,-.62,.64),canal(-.48,.22,.62),canal(.36,1.0,.55)];
// agujeros: indice en el perfil
const N=PERF.length,HOLES=[.36,.43,.5,.545,.60,.68,.80,.20,.28].map(k=>Math.floor(k*N));
export function perfilEscena(g,o){ // o:{S,x,y,rot,t,aire,film,cer,metal,gas}
 const m=M(o.S,o.x,o.y,o.rot||0),u=o.S;
 g.save();g.globalCompositeOperation='lighter';g.lineCap='round';
 lineas.forEach((p,k)=>{const T=p[p.length-1][2];for(let j=0;j<14;j++){const h=hash(k*17+j),tt=((o.t*1.15+h*T+j*T/14)%T),i=at(p,tt);if(i===null||i<6)continue;const n=Math.min(i,10+Math.floor(10*h));
  g.beginPath();for(let q=i-n;q<=i;q++){const[a,b]=m(p[q]);q==i-n?g.moveTo(a,b):g.lineTo(a,b)}
  const x=p[i][0];g.strokeStyle=heat(1750-ss(-1,4,x)*420,(.16+.5*h)*o.gas);g.lineWidth=u*(.008+.014*h);g.stroke()}});
 g.restore();
 // pelicula de aire azul que sale de los orificios
 if(o.film>0){g.save();g.globalCompositeOperation='lighter';g.lineCap='round';
  for(const[side,dir]of[[0,1],[1,-1]])HOLES.forEach((h0,hi)=>{const lead=Math.floor(.5*N);const s=h0<lead?-1:1;if((s>0)!=(dir>0))return;
   for(let j=0;j<16;j++){const ph=((o.t*.5+hash(hi*31+j))%1),L=Math.floor(N*.26*ph),i=h0+s*L;if(i<2||i>N-3)continue;const off=.028+.05*Math.sqrt(ph)*(.5+hash(j*7+hi));
    const pt=(q,f)=>{const a=PERF[(q-1+N)%N],b=PERF[(q+1)%N];let nx=b[1]-a[1],ny=-(b[0]-a[0]),l=Math.hypot(nx,ny);return m([PERF[q][0]+nx/l*f,PERF[q][1]+ny/l*f])};
    g.beginPath();for(let q=0;q<=7;q++){const id=cl(i-s*q,1,N-2),r=pt(id,off*(1-q*.03));q?g.lineTo(...r):g.moveTo(...r)}
    g.strokeStyle=`rgba(70,170,255,${.55*o.film*(1-ph)})`;g.lineWidth=u*.022;g.stroke()}});g.restore()}
 // ceramica
 if(o.cer>0){g.save();path(g,PERF,m);g.lineJoin='round';g.lineWidth=u*.075*o.cer;g.strokeStyle='#efe6d2';g.globalAlpha=o.cer;g.stroke();g.restore()}
 // metal
 const[ax,ay]=m([-2,0]),[bx,by]=m([2,0]);path(g,PERF,m);let gr=g.createLinearGradient(ax,ay,bx,by);const mix=(c)=>c;
 const hot=ss(850,1350,o.metal);g.fillStyle='#565d66';g.fill();gr.addColorStop(0,heat(o.metal+130,.25+.75*hot));gr.addColorStop(.45,heat(o.metal,.2+.75*hot));gr.addColorStop(1,heat(o.metal+70,.25+.7*hot));g.fillStyle=gr;g.fill();
 g.save();g.clip();g.lineWidth=u*.05;g.strokeStyle='rgba(255,255,255,.14)';g.stroke();g.restore();
 // canales
 CAN.forEach((c,i)=>{path(g,c,m);g.fillStyle='#0b0f14';g.fill();if(o.aire>0){g.save();path(g,c,m);g.clip();const xs=c.map(p=>p[0]),x0=Math.min(...xs),x1=Math.max(...xs),ys=c.map(p=>p[1]),y0=Math.min(...ys),y1=Math.max(...ys);
   g.fillStyle=`rgba(24,104,176,${.75*o.aire})`;g.fillRect(0,0,9999,9999);
   for(let j=0;j<26;j++){const h=hash(i*50+j),v=((o.t*(.7+.5*h)*(i%2?1:-1)+h*9)%1+1)%1,[px,py]=m([lerp(x0,x1,hash(j*3+i)),lerp(y0,y1,v)]);g.fillStyle=`rgba(150,215,255,${o.aire*(.3+.6*h)*Math.sin(Math.PI*v)})`;g.beginPath();g.arc(px,py,u*(.012+.02*h),0,7);g.fill()}g.restore()}});
 // orificios
 if(o.aire>0)HOLES.forEach(i=>{const p=PERF[i],q=m([p[0]*.985+(-.0),p[1]*.985+.004]);g.beginPath();g.arc(q[0],q[1],u*.018,0,7);g.fillStyle=`rgba(150,215,255,${o.aire*Math.max(o.film,.4)})`;g.fill()});
}
