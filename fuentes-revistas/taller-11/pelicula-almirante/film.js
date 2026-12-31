import {W,H,cl,lerp,ss,io,hash,heat,text} from './base.js';
import * as Mo from './motor.js';
import {perfilEscena,PERF,M} from './flow.js';
export const DUR=92;
let g,cv,foto,fotoB,sil,grano,bl,bg;
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')]};
export const FW=984,FH=1730; // foto
export async function init(canvas,px=1){cv=canvas;g=cv.getContext('2d');
 for(const[n,u]of[['Shoulders','shoulders.woff2'],['News','news.woff2'],['NewsI','news-i.woff2']]){const f=new FontFace(n,`url(${u})`,{weight:'100 900'});await f.load();document.fonts.add(f)}
 foto=new Image();foto.src='alabe.png';await foto.decode();
 [sil,bg]=mk(FW,FH);bg.drawImage(foto,0,0);bg.globalCompositeOperation='source-in';bg.fillStyle='#fff';bg.fillRect(0,0,FW,FH);
 let q;[grano,q]=mk(256,256);const d=q.createImageData(256,256);for(let i=0;i<65536;i++){const v=hash(i)*255;d.data.set([v,v,v,255],i*4)}q.putImageData(d,0,0);
 bl=mk(W/8,H/8);Mo.init(px);voronoi();granos()}
const bloom=(k)=>{bl[1].globalCompositeOperation='copy';bl[1].filter='blur(5px) brightness(.9) contrast(1.3)';bl[1].drawImage(cv,0,0,W/8,H/8);g.save();g.globalCompositeOperation='lighter';g.globalAlpha=k;g.drawImage(bl[0],0,0,W,H);g.restore()};
const fondo=(c0,c1,x=.5,y=.5,r=.75)=>{const q=g.createRadialGradient(W*x,H*y,0,W*x,H*y,W*r);q.addColorStop(0,c0);q.addColorStop(1,c1);g.fillStyle=q;g.fillRect(0,0,W,H)};
const [tmp,tg]=mk(FW,FH);
// foto con barrido de luz y calor
export function alabe(x,y,h,o={}){const w=h*FW/FH;tg.globalCompositeOperation='copy';tg.filter=`brightness(${o.luz??1}) contrast(1.08)`;tg.drawImage(foto,0,0);tg.filter='none';
 if(o.sweep!=null){tg.globalCompositeOperation='source-atop';const s=o.sweep,q=tg.createLinearGradient(FW*(s-.55),0,FW*(s+.55),FH*.22);q.addColorStop(0,'rgba(0,0,0,.94)');q.addColorStop(.42,'rgba(0,0,0,0)');q.addColorStop(.58,'rgba(0,0,0,0)');q.addColorStop(1,'rgba(0,0,0,.94)');tg.fillStyle=q;tg.fillRect(0,0,FW,FH)}
 if(o.heat>0){tg.globalCompositeOperation='source-atop';const q=tg.createLinearGradient(0,0,0,FH*.66);q.addColorStop(0,heat(1250,.85*o.heat));q.addColorStop(.6,heat(1050,.72*o.heat));q.addColorStop(1,heat(700,0));tg.fillStyle=q;tg.fillRect(0,0,FW,FH);tg.globalCompositeOperation='overlay';tg.globalAlpha=.8*o.heat;tg.drawImage(foto,0,0);tg.globalAlpha=1;tg.globalCompositeOperation='destination-in';tg.drawImage(foto,0,0)}
 g.save();g.translate(x,y);if(o.rot)g.rotate(o.rot);g.globalAlpha*=o.a??1;g.drawImage(tmp,-w/2,-h/2,w,h);g.restore()}
const ascuas=(t,n,k,v=1)=>{g.save();g.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const h=hash(i+9),p=(t*.07*v*(.6+h)+hash(i*3))%1,x=W*hash(i*5)+90*Math.sin(t*.8+i),y=H*(1.08-1.2*p),r=1+2.6*h*h;g.fillStyle=heat(1500-900*p,k*Math.sin(Math.PI*p)*(.55+.45*Math.sin(t*9+i)));g.beginPath();g.arc(x,y,r,0,7);g.fill()}g.restore()};
const pie=(s,t,a,b,o={})=>{const k=io(t,a,b,.5);if(k>0)text(g,s,o.x??120,(o.y??(H-150-(s.split('\n').length-1)*78))+14*(1-ss(a,a+.7,t)),o.size||74,{a:k,al:o.al,c:o.c,w:o.w||700})};
const dato=(s,sub,x,y,k,c='#ffb25a',al='left',sz=92)=>{if(k<=0)return;text(g,s,x,y,sz,{a:k,c,al,w:800});text(g,sub,x,y+56,44,{a:k*.9,al,w:500,c:'#d9d6cf',f:'Shoulders'})};
/* ---- 1 */
function e1(t){fondo(`rgba(${lerp(18,64,ss(6,11,t))},${lerp(21,22,ss(6,11,t))},${lerp(26,10,ss(6,11,t))},1)`,'#050607',.64,.55,.6);ascuas(t,80,ss(4.5,8,t));
 const z=lerp(1,1.16,ss(0,11,t));alabe(W*.67,H*.53,H*.94*z,{luz:1.05,sweep:t<5.5?lerp(-.35,.5,ss(.6,4.6,t)):null,heat:ss(6,10.4,t),a:ss(.3,1.4,t)});
 pie('Esta pieza cabe\nen una mano.',t,1.6,5.6,{y:H*.46,size:104});pie('Su trabajo es vivir\ndentro del fuego.',t,6.2,10.8,{y:H*.46,size:104});bloom(.35*ss(6,10,t))}
/* ---- 2 motor */
const cr=(K,t)=>{let i=0;while(i<K.length-2&&t>K[i+1][0])i++;const a=K[i],b=K[i+1],k=ss(a[0],b[0],t);return a[1].map((v,j)=>lerp(v,b[1][j],k))};
const CP=[[0,[-13,2.2,8.5]],[4,[-8.4,2.2,9.6]],[8.5,[-1.2,2.0,8.4]],[12,[.6,1.5,6.2]],[15,[.35,1.25,4.3]]],CL=[[0,[-3.6,0,0]],[4,[-2.4,0,0]],[8.5,[-.6,.1,.2]],[12,[1.0,.1,.5]],[15,[1.5,.55,.7]]];
export function motorEn(t,o={}){Mo.motor(t,{pos:o.pos||cr(CP,t),look:o.look||cr(CL,t),spin:t*1.15,air:1,fire:ss(1,6,t),...o})}
const eti=(p,s,sub,k,c,dy=-190)=>{if(k<=0)return;const[x,y]=Mo.proj(...p);g.save();g.globalAlpha=k;g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=2;g.beginPath();g.moveTo(x,y);g.lineTo(x,y+dy);g.stroke();g.beginPath();g.arc(x,y,6,0,7);g.fillStyle='#fff';g.fill();g.restore();text(g,s,x+16,y+dy+26,66,{a:k,c,w:800});text(g,sub,x+16,y+dy+76,42,{a:k,c:'#e6e2d9',w:500})};
function e2(t){fondo('#141b24','#050608',.5,.5,.7);motorEn(t);g.drawImage(Mo.R.domElement,0,0,W,H);bloom(.5);
 eti([-6.1,1.1,1.2],'15 °C','entra el aire',io(t,3.4,6.6),'#9fd0ff',-150);eti([-1.5,.75,1.0],'700 °C','el compresor lo aprieta',io(t,5.6,9.6),'#e8d8c4',-330);eti([.7,.8,1.05],'2.000 °C','en la cámara, arde',io(t,8.6,12.2),'#ffd48a',-330);
 {const q=g.createLinearGradient(0,H,0,H-380);q.addColorStop(0,'rgba(5,6,8,.9)');q.addColorStop(1,'rgba(5,6,8,0)');g.fillStyle=q;g.fillRect(0,H-380,W,380)}
 pie('Así es un motor de avión por dentro.',t,.6,5.2);pie('Y aquí, en la boca del fuego, está el álabe.',t,11.6,15.8)}
/* ---- 3 disco y autobus */
export function e3disc(t,o={}){const CX=W/2+(o.dx??300);const v=o.v??(1-ss(1.6,3.8,t)),rot=t*.25+(t<3.8?-(3.8-t)*(3.8-t)*.6:0);Mo.disco({rot,hot:.9,pos:[lerp(10.4,8.6,ss(0,6,t)),0,.001],look:[0,0,0],fov:44});const c=Mo.R.domElement;
 if(v>.02){const n=16,sp=.62*v;for(let i=0;i<n;i++){g.save();g.globalAlpha=1/(i+1);g.translate(CX,H/2);g.rotate((i/n-.5)*sp);g.drawImage(c,-W/2,-H/2,W,H);g.restore()}}else g.drawImage(c,CX-W/2,0,W,H)}
function bus(x,y,s,sw){g.save();g.translate(x,y);g.rotate(sw);const w=s,h=s*.5;g.fillStyle='#a81f16';const rr=(a,b,c,d,r)=>{g.beginPath();g.roundRect(a,b,c,d,r);g.fill()};
 // colgado por el morro: se dibuja en vertical
 rr(-h/2,0,h,w,16);const q=g.createLinearGradient(-h/2,0,h/2,0);q.addColorStop(0,'rgba(255,180,120,.28)');q.addColorStop(.35,'rgba(0,0,0,0)');q.addColorStop(1,'rgba(0,0,0,.45)');g.fillStyle=q;rr(-h/2,0,h,w,16);
 g.fillStyle='#18212b';for(const fx of[.12,-.30]){for(let i=0;i<7;i++){if(fx<0&&i==0&&0)continue;g.fillStyle=(i*7+(fx>0?3:0))%5==0?'#ffd48a':'#1b2632';rr(h*fx,w*(.06+i*.128),h*.2,w*.105,5)}}
 g.fillStyle='#e9d9b8';rr(-h*.035,w*.04,h*.045,w*.92,2);
 g.fillStyle='#0c0f13';for(const k of[.2,.78]){g.beginPath();g.arc(-h*.47,w*k,w*.075,0,7);g.fill();g.fillStyle='#6d7680';g.beginPath();g.arc(-h*.47,w*k,w*.032,0,7);g.fill();g.fillStyle='#0c0f13'}g.restore()}
function e3(t){fondo('#24140c','#050506',.5,.5,.6);
 if(t<6.2){e3disc(t);bloom(.45);g.fillStyle=`rgba(5,5,6,${ss(5.5,6.2,t)})`;g.fillRect(0,0,W,H);dato('12.500','vueltas por minuto',120,H-190,io(t,.4,5.6),'#ffb25a','left',150)}
 else{fondo('#1a222c','#07090c',.6,.45,.6);const u=t-6.2,k=ss(0,.9,u),sw=.028*Math.sin(u*1.7)*Math.exp(-u*.12),x=W*.66;g.save();g.globalAlpha=k;
  const top=-70+Math.min(0,-40*Math.exp(-u*3)*Math.cos(u*14)),hA=560,tip=top+hA;
  g.save();g.translate(x,top);g.rotate(sw);g.save();g.translate(0,hA/2);g.rotate(Math.PI);alabe(0,0,hA,{luz:1.1});g.restore();
  g.strokeStyle='#8a939d';g.lineWidth=7;for(let i=0;i<5;i++){g.beginPath();g.ellipse(-10,hA+4+i*26,i%2?4:10,17,0,0,7);g.stroke()}bus(-10,hA+126,430,0);g.restore();g.restore();
  dato('10 toneladas','tiran de cada álabe hacia fuera',120,H*.50,io(u,.5,6.2),'#ffb25a','left',150);pie('Como colgar un autobús\nde la punta.',t,8.2,12.4,{y:H*.70})}}
/* ---- 4 fluencia */
let VC=[];function voronoi(){const pts=[];const cw=66;for(let j=-1;j<14;j++)for(let i=-1;i<8;i++)pts.push([i*cw+cw*(.5+.8*(hash(i*13+j*7)-.5))+(j%2)*cw/2,j*cw+cw*(.5+.8*(hash(i*5+j*19+3)-.5))]);
 VC=pts.map((p,k)=>{let poly=[[0,0],[440,0],[440,800],[0,800]];pts.forEach((q,m)=>{if(m==k||Math.hypot(q[0]-p[0],q[1]-p[1])>230)return;const nx=q[0]-p[0],ny=q[1]-p[1],d=(q[0]**2+q[1]**2-p[0]**2-p[1]**2)/2,o=[];for(let i=0;i<poly.length;i++){const a=poly[i],b=poly[(i+1)%poly.length],fa=a[0]*nx+a[1]*ny-d,fb=b[0]*nx+b[1]*ny-d;if(fa<=0)o.push(a);if(fa*fb<0){const s=fa/(fa-fb);o.push([lerp(a[0],b[0],s),lerp(a[1],b[1],s)])}}poly=o});return{p,poly,a:hash(k*3)*Math.PI,l:hash(k*11)}}).filter(c=>c.poly.length>2)}
export function fluencia(t,X,Y,o={}){ // t 0..1 vida de la pieza
 const s=o.s||1,st=.10*ss(0,.12,t)+.12*t+.34*Math.pow(ss(.68,1,t),2.2),roto=ss(.965,1,t),T=lerp(700,1080,ss(0,.1,t));const cuello=y=>1-(.06*st+.30*Math.pow(ss(.6,1,t),2)*Math.exp(-(((y-430)/120)**2)));
 const map=(q,c)=>{const cr=1-.10*Math.pow(ss(.55,.98,t),1.5)-.012;const x=c.p[0]+(q[0]-c.p[0])*cr,y=c.p[1]+(q[1]-c.p[1])*cr;const yy=y*(1+st*.45)+(c.p[1]>430?70*roto:0);return[X+(x-220)*cuello(y)*s,Y+yy*s]};
 g.save();g.shadowColor=heat(1200,.7);g.shadowBlur=40;g.fillStyle='#120806';g.beginPath();g.rect(X-222*s*cuello(0),Y,444*s*cuello(0),4);g.fill();g.shadowBlur=0;
 VC.forEach(c=>{const P=c.poly.map(q=>map(q,c));const cu=()=>{g.beginPath();P.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));g.closePath()};cu();g.fillStyle=heat(T-90+200*c.l);g.fill();g.save();g.clip();g.strokeStyle=`rgba(255,225,180,${.10+.16*c.l})`;g.lineWidth=1.6;const m=map(c.p,c),dx=Math.cos(c.a),dy=Math.sin(c.a);for(let i=-9;i<=9;i++){const ox=m[0]-dy*i*9*s,oy=m[1]+dx*i*9*s;g.beginPath();g.moveTo(ox-dx*90*s,oy-dy*90*s);g.lineTo(ox+dx*90*s,oy+dy*90*s);g.stroke()}g.restore()});
 const by=Y+(800*(1+st*.45)+70*roto)*s;
 g.fillStyle='#59626d';g.fillRect(X-250*s,Y-34*s,500*s,36*s);g.fillRect(X-250*s,by-2,500*s,34*s);
 g.fillStyle='#ffb25a';const ay=by+44*s;g.fillRect(X-9*s,ay,18*s,52*s);g.beginPath();g.moveTo(X-34*s,ay+48*s);g.lineTo(X+34*s,ay+48*s);g.lineTo(X,ay+92*s);g.fill();g.restore();return{st,by}}
export function curva(x,y,w,h,k,a){if(a<=0)return;const Y=u=>y+h-h*.92*(.26*ss(-.12,.12,u)*1-.13+.17*u+.70*Math.pow(ss(.66,1,u),2.2));g.save();g.globalAlpha=a;g.strokeStyle='rgba(255,255,255,.4)';g.lineWidth=2;g.beginPath();g.moveTo(x,y);g.lineTo(x,y+h);g.lineTo(x+w,y+h);g.stroke();g.strokeStyle='#ffb25a';g.lineWidth=7;g.lineJoin='round';g.lineCap='round';g.beginPath();for(let i=0;i<=80;i++){const u=k*i/80;i?g.lineTo(x+u*w,Y(u)):g.moveTo(x+u*w,Y(u))}g.stroke();g.fillStyle='#fff';g.beginPath();g.arc(x+k*w,Y(k),11,0,7);g.fill();g.restore();text(g,'cuánto se estira',x+16,y+30,36,{a:a*.85,w:500,c:'#d9d6cf'});text(g,'horas de vuelo',x+w,y+h+44,36,{a:a*.85,w:500,c:'#d9d6cf',al:'right'})}
function e4(t){fondo('#2a120a','#070505',.68,.5,.6);const k=ss(.4,9.2,t);fluencia(k,W*.70,90,{s:.78});ascuas(t,40,.6);bloom(.3);
 const cur=ss(.2,1,t)*(1-ss(10.2,10.9,t));text(g,'1.080 °C',120,200,120,{a:cur,c:'#ffb25a',w:800});curva(120,290,620,300,k,cur);
 pie('Caliente y cargado,\nel metal se estira. Despacio.',t,.9,5.2);pie('Y se rompe por las costuras:\nlas fronteras entre sus cristales.',t,5.7,10.8)}
/* ---- 5 cristal */
const PAL=['#2f6db5','#c8432b','#3d9a68','#8a4fb0','#c25a1c','#2aa5a8','#b83a78','#7b9a2b','#4b57c4','#a33d52'],ORO=[232,190,96];let GR,GH=200,GW=330;
function granos(){ // crecimiento competitivo: cada grano avanza con su angulo, el mejor orientado gana
 let n=60,b=[],q;for(let i=0;i<n;i++)b.push({x0:i*GW/n,x1:(i+1)*GW/n,c:i==33?-1:i%10,v:i==33?0:(hash(i*9)-.5)*.9});const[c,cg]=mk(GW,GH);GR=c;
 for(let y=0;y<GH;y++){for(let i=0;i<b.length-1;i++){const a=b[i],d=b[i+1],w=Math.abs(a.v)<Math.abs(d.v)?a.v+.32:d.v-.32;const m=cl(a.x1+w*.55+(hash(y*31+i)-.5)*.6,a.x0,d.x1);a.x1=d.x0=m}b=b.filter(a=>a.x1-a.x0>.6);for(let i=0;i<b.length-1;i++)b[i+1].x0=b[i].x1;b[0].x0=0;b[b.length-1].x1=GW;
  b.forEach(a=>{cg.fillStyle=a.c<0?`rgb(${ORO})`:PAL[a.c];cg.fillRect(a.x0,GH-1-y,a.x1-a.x0+.5,1)})}}
export function cristal(p,X,o={}){ // p 0..1
 const s=o.s||1,yB=o.y||H-70,h1=170*s,h2=210*s,hA=640*s,wS=280*s;
 // placa fria
 g.save();const q=g.createLinearGradient(X-190*s,0,X+190*s,0);q.addColorStop(0,'#7a3d1c');q.addColorStop(.4,'#e09a5e');q.addColorStop(1,'#7a3d1c');g.fillStyle=q;g.fillRect(X-190*s,yB,380*s,30*s);
 const a=cl(p/.22),b=cl((p-.22)/.26),c=cl((p-.48)/.42);
 // molde
 const yT=yB-h1,yS=yT-h2;g.strokeStyle='rgba(239,230,210,.35)';g.lineWidth=3*s;g.strokeRect(X-wS/2,yT,wS,h1);
 g.save();g.beginPath();g.rect(X-wS/2,yB-h1*a,wS,h1*a);g.clip();g.imageSmoothingEnabled=true;g.drawImage(GR,X-wS/2,yT,wS,h1);g.restore();
 if(a>0&&a<1){g.fillStyle='rgba(255,236,190,.95)';g.fillRect(X-wS/2,yB-h1*a-3,wS,5)}
 // sacacorchos
 const turns=2.25,A=62*s,pt=u=>[X+A*Math.sin(u*turns*2*Math.PI)*Math.min(1,Math.sin(Math.PI*cl(u,.0,1))*3),yT-u*h2,Math.cos(u*turns*2*Math.PI)];
 const tube=(u0,u1,w,col,off,z,seg)=>{g.lineWidth=w;g.lineCap='butt';g.lineJoin='round';const n=Math.max(4,Math.ceil((u1-u0)*160));let on=false;g.strokeStyle=col;g.beginPath();for(let i=0;i<=n;i++){const P=pt(lerp(u0,u1,i/n));const v=(P[2]>=-.02)===z||Math.abs(P[2])<.03;if(!v){on=false;continue}on?g.lineTo(P[0],P[1]+off):g.moveTo(P[0],P[1]+off);on=true}g.stroke()};
 for(const z of[false,true]){tube(0,1,44*s,z?'#39414b':'#1e242b',0,z);if(b>0){const L=[2,5,-1,1,3];L.forEach((ci,i)=>{const wmax=32*s,fin=[.16,.34,9,.24,.08][i],col=ci<0?`rgb(${ORO})`:PAL[ci];if(ci<0)return;const u1=Math.min(b,fin);tube(0,u1,wmax/5+1,col,(i-2)*wmax/5,z)});
   const cg=z?`rgb(${ORO})`:'rgb(150,120,58)';tube(0,Math.min(b,.16),32*s/5+1,cg,0,z);if(b>.16)tube(.16,Math.min(b,.34),32*s*.6,cg,-3*s,z);if(b>.34)tube(.34,b,32*s,cg,0,z)}}
 // alabe
 const wA=hA*FW/FH,x0=X-wA*.455,y0=yS-hA;tg.globalCompositeOperation='copy';tg.drawImage(sil,0,0);tg.globalCompositeOperation='source-in';tg.fillStyle='#232a32';tg.fillRect(0,0,FW,FH);g.drawImage(tmp,x0,y0,wA,hA);
 if(c>0){tg.globalCompositeOperation='copy';tg.drawImage(sil,0,0);tg.globalCompositeOperation='source-in';const yy=FH*(1-c),gr=tg.createLinearGradient(0,0,FW,FH);gr.addColorStop(0,'#f3d58e');gr.addColorStop(.5,`rgb(${ORO})`);gr.addColorStop(1,'#a9802f');tg.fillStyle=gr;tg.fillRect(0,yy,FW,FH);tg.globalCompositeOperation='source-atop';tg.strokeStyle='rgba(255,250,230,.30)';tg.lineWidth=2.5;for(let i=0;i<30;i++){tg.beginPath();tg.moveTo(i*36-20,yy);tg.lineTo(i*36-20,FH);tg.stroke()}for(let j=0;j<52;j++){const y=FH-j*36;if(y>yy){tg.beginPath();tg.moveTo(0,y);tg.lineTo(FW,y);tg.stroke()}}
  if(c<1){tg.fillStyle='rgba(255,246,220,.95)';tg.fillRect(0,yy,FW,9)}g.drawImage(tmp,x0,y0,wA,hA)}
 if(o.foto>0)alabe(x0+wA/2,y0+hA/2,hA,{a:o.foto,luz:1.08});
 g.restore()}
function e5(t){fondo('#141b26','#06080b',.66,.5,.6);const p=ss(0,1,cl((t-1)/11.6))*.55+cl((t-1)/11.6)*.45,z=1,k=ss(.3,1.3,t);g.save();g.globalAlpha=k;
 const cz=lerp(1.9,1,ss(5.2,10,t));g.translate(W*.68,lerp(H*.88,H*.5,ss(5.2,10,t)));g.scale(cz,cz);g.translate(-W*.68,-lerp(H*.80,H*.5,ss(5.2,10,t)));cristal(cl(p*1.02),W*.68,{s:.98,y:H-55,foto:ss(13,14.6,t)});g.restore();bloom(.22);
 pie('La solución: que no\nhaya costuras.',t,.6,4.6);pie('Crecen muchos cristales.\nEl sacacorchos solo deja\npasar uno.',t,5,9.8);pie('Y ese llena el álabe entero:\nun único cristal de metal.',t,10.2,15.4)}
/* ---- 6 fuego */
export const TM=(a,f,c)=>1600-300*a-160*f-90*c;
function e6(t){fondo('#3a1206','#0a0403',.35,.5,.8);const a=ss(4.6,6,t),f=ss(7.4,8.8,t),c=ss(10.2,11.4,t),m=lerp(700,TM(a,f,c),ss(.6,3.4,t));perfilEscena(g,{S:lerp(405,375,ss(0,16,t)),x:W*.53,y:H*.53,rot:-.12,t,aire:a,film:f,cer:c,metal:m,gas:.9});bloom(.42);for(const[a,b]of[[0,330],[H,H-330]]){const q=g.createLinearGradient(0,a,0,b);q.addColorStop(0,'rgba(10,4,3,.92)');q.addColorStop(.55,'rgba(10,4,3,.6)');q.addColorStop(1,'rgba(10,4,3,0)');g.fillStyle=q;g.fillRect(0,Math.min(a,b),W,330)}
 const k=ss(.6,1.4,t);dato('1.700 °C','los gases',120,190,k,'#ffd48a');const fr=m<1350;dato(Math.round(m/10)*10>=1000?(Math.round(m/10)*10).toLocaleString('de-DE')+' °C':Math.round(m/10)*10+' °C',m>1350?'el metal: por encima de 1.350 °C se funde':'el metal: se funde a 1.350 °C',W-120,190,ss(1.4,2.2,t),fr?'#8fd0ff':'#ff6a3a','right');
 pie('Sin defensas, el álabe se funde.',t,1.4,4.4,{size:84});pie('1. Aire por dentro.',t,4.8,7.2,{size:84,c:'#bfe3ff'});pie('2. Una película de aire por fuera.',t,7.6,10,{size:84,c:'#bfe3ff'});pie('3. Una piel de cerámica.',t,10.4,13,{size:84,c:'#f3ead6'});pie('Y el álabe aguanta miles de horas en el fuego.',t,13.4,16.6,{size:84})}
/* ---- 7 cierre */
function e7(t){fondo('#2a1409','#050505',.5,.5,.6);g.save();g.globalAlpha=.55*ss(0,1.5,t);const k=ss(0,10,t);Mo.disco({rot:t*.12,hot:1.1,pos:[lerp(6.4,8.6,k),0,.001],look:[0,0,0],fov:46});g.drawImage(Mo.R.domElement,0,0,W,H);g.restore();bloom(.5);
 const q=g.createRadialGradient(W/2,H/2,0,W/2,H/2,W*.42);q.addColorStop(0,'rgba(5,5,6,.93)');q.addColorStop(.55,'rgba(5,5,6,.72)');q.addColorStop(1,'rgba(5,5,6,0)');g.fillStyle=q;g.fillRect(0,0,W,H);
 const v=1-ss(5.2,6,t);if(v>0){pie('De ella dependen casi todos los aviones de pasajeros\ny buena parte de la luz de las ciudades.',t,.6,5.9,{x:W/2,al:'center',y:H*.47,size:78})}
 const u=ss(6,7.2,t);if(u>0){alabe(W/2,H*.36,H*.60,{a:u,sweep:lerp(-.2,.5,ss(6,9,t))});text(g,'El corazón de fuego',W/2,H*.80,150,{a:u,al:'center',w:800});text(g,'BITÁCORA DEL ALMIRANTE  ·  Nº 11  ·  HISTORIATOTAL.ES',W/2,H*.87,34,{a:u*.85,al:'center',w:500,ls:4})}
 g.fillStyle=`rgba(0,0,0,${ss(11,12,t)})`;g.fillRect(0,0,W,H)}
export const ESC=[[0,e1,11],[11,e2,16],[27,e3,12.6],[39.6,e4,11],[50.6,e5,15.6],[66.2,e6,16.8],[83,e7,12]];export const TOTAL=95;
export function pinta(T,limpio){let i=ESC.length-1;while(T<ESC[i][0])i--;const[t0,f,d]=ESC[i],t=T-t0;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.filter='none';f(t);
 const n=Math.max(i==0?0:1-ss(0,.45,t),i==6?0:ss(d-.35,d,t));if(n>0){g.fillStyle=`rgba(4,4,5,${n})`;g.fillRect(0,0,W,H)}
 g.save();g.globalAlpha=.045;g.globalCompositeOperation='overlay';const o=Math.floor(T*15)*97%256;for(let x=-o;x<W;x+=256)for(let y=-(o*3%256);y<H;y+=256)g.drawImage(grano,x,y);g.restore()}
export const ctx=()=>g;

export const usa=c=>{g=c};
export async function initLam(u){foto=new Image();foto.src=u;await foto.decode();[sil,bg]=mk(FW,FH);bg.drawImage(foto,0,0);bg.globalCompositeOperation='source-in';bg.fillStyle='#fff';bg.fillRect(0,0,FW,FH);voronoi();granos()}
export {fondo,bloom};
