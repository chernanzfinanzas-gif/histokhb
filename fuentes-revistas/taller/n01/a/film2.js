import {W,H,cl,lerp,ss,hash,plano,velo,sombra,T,pelicula,usa as ua,humo,motas,fuego,punto,epoca,lienzoAct as G} from '../../com/cine.js';import {retrato} from '../../com/retrato.js';import * as V from './film.js';
export const usa=c=>{ua(c);V.usa(c)};export {V};export const pon=V.pon;const A={f:'Abril',w:400},ent=(t,a,b,c=.7)=>ss(a,a+c,t)*(1-ss(b-c*.8,b,t));const O='#ffd27a';
// el globo del número, a otra velocidad; b: tramo del original
const globo=(j,a,b,mu)=>async(t,d)=>{V.usa(G());const M=globalThis.MUDO;if(mu)globalThis.MUDO=1;V.esc(j,lerp(a,b,cl(t/d)));globalThis.MUDO=M};
const brillos=(f,t,x0,x1,y0,y1,n=60,c='255,235,190')=>{const g=G();for(let i=0;i<n;i++){const p=f(lerp(x0,x1,hash(i)),lerp(y0,y1,hash(i*3))),b=Math.max(0,Math.sin(t*2.1+i*5));g.fillStyle=`rgba(${c},${.55*b})`;g.beginPath();g.ellipse(p[0],p[1],8+20*hash(i*7),2,0,0,7);g.fill()}};
const D=(t,d,n,s,z=130)=>epoca(t,d,n,s,110,430,{z});
const S=[2600,1461],SN=[2400,3420];
const E=[
 [9.2,0,async(t,d)=>{const c=[.5,.36,1.0,.5,.60,1.16];await plano({i:'l/nao.jpg',cam:c},t,d);const f=(a,b)=>punto(SN,c,t,d,a,b);brillos(f,t,.02,.42,.70,.80,50);const s=f(.23,.655);fuego(t*.2,s[0],s[1],420,.35,'255,200,130');sombra('iz',.35);sombra('ab',.7);epoca(t,d,'1519','Cinco barcos y unos doscientos cuarenta hombres\nsalen a buscar clavo por el oeste.',110,830,{z:190,de:1});velo('#000',1-ss(0,1.4,t))}],
 [9,1,globo(1,.9,12)],
 [7,.9,async(t,d)=>{const r=await retrato('l/bit1-estrecho.jpg',t,d,{y0:.6,y1:.72,z0:1.05,z1:1.35,osc:.25});for(let i=0;i<16;i++){const p=r.p(.04+.30*hash(i),.60+.15*hash(i*3));fuego(t+i,p[0],p[1],26+22*hash(i*5),.32)}brillos(r.p,t,.02,.55,.76,.96,50,'255,130,80');sombra('iz',.4);D(t,d,'El estrecho','De noche, la orilla se llena\nde hogueras. La llaman\nTierra del Fuego.',110)}],
 [10,1,globo(2,.6,13)],
 [8.2,1,async(t,d)=>{const r=await retrato('l/bit2-hambre.jpg',t,d,{y0:.42,y1:.56,z0:1.05,z1:1.4});sombra('iz',.4);const n=Math.round(lerp(60,98,cl(t/(d-1.4))));T('Día '+n,110,430,150,{...A,c:O,a:ent(t,.5,d-.3)});T('Comen cuero, serrín y ratas.\nMueren diecinueve.',116,540,54,{a:ent(t,1.4,d-.3),il:1.2})}],
 [6.6,.9,async(t,d)=>{const r=await retrato('l/bit3-marianas.jpg',t,d,{y0:.8,y1:.42,z0:1.1,z1:1.16,osc:.15});brillos(r.p,t,.05,.95,.55,.97,50,'255,255,255');sombra('iz',.5);D(t,d,'Tierra','Noventa y ocho días después,\nlas Marianas.',150)}],
 [7,1,globo(4,.5,8.2)],
 [7.6,1,async(t,d)=>{const c=[.6,.45,1.03,.44,.5,1.28];await plano({i:'l/des-magallanes.jpg',cam:c},t,d);const f=(a,b)=>punto(S,c,t,d,a,b);brillos(f,t,.55,.98,.56,.85,60);const s=f(.725,.46);fuego(t*.2,s[0],s[1],380,.4,'255,220,150');sombra('ab',.8);epoca(t,d,'1522','Vuelve un barco. Bajan dieciocho hombres.\nEs la primera vuelta al mundo.',110,830,{z:180})}],
 [8.8,1,globo(5,1.6,11.2)],
 [7.8,1,async(t,d)=>{const c=[.4,.42,1.32,.55,.52,1.04];await plano({i:'l/s-pacifico-tornaviaje.jpg',cam:c},t,d);const f=(a,b)=>punto(S,c,t,d,a,b);brillos(f,t,.05,.72,.58,.95,50,'240,225,170');sombra('ab',.8);epoca(t,d,'1565','Andrés de Urdaneta no va hacia el este.\nSube hacia Japón, a buscar otro viento.',110,830,{z:180})}],
 [7.2,1,globo(6,5.2,12)],
 [7.4,1,async(t,d)=>{const c=[.45,.4,1.05,.52,.5,1.35];await plano({i:'l/des-galeon-manila.jpg',cam:c},t,d);const f=(a,b)=>punto(S,c,t,d,a,b);brillos(f,t,.55,.95,.74,.95,40,'255,205,150');sombra('ab',.8);epoca(t,d,'El galeón de Manila','Seda, porcelana y chinches. Una vez al año,\ndurante doscientos cincuenta.',110,830,{z:120})}],
 [8.6,1,async(t,d)=>{const r=await retrato('l/bit5-cronometro.jpg',t,d,{y0:.5,y1:.54,z0:1.02,z1:1.75,x:.70});const p=r.p(.40,.552),g=G(),R=r.w*.115;g.save();g.translate(p[0],p[1]);g.strokeStyle='rgba(190,40,30,.95)';g.lineWidth=3;g.rotate(Math.floor(t)*Math.PI/30+.4*0);g.beginPath();g.moveTo(0,R*.2);g.lineTo(0,-R);g.stroke();g.restore();sombra('iz',.4);D(t,d,'1761','El reloj de John Harrison cruza\nel Atlántico. Ochenta y un días.\nSe atrasa cinco segundos.\nYa se sabe dónde se está.',170)}],
 [7.8,1,async(t,d)=>{const c=[.6,.45,1.04,.42,.45,1.34];await plano({i:'l/des-balmis.jpg',cam:c},t,d);const p=punto(S,c,t,d,.495,.16);fuego(t*.6,p[0],p[1],360,.42,'255,205,120');sombra('ab',.82);epoca(t,d,'1805','Veintiséis niños llevan la vacuna en el brazo.\nSe la pasan de dos en dos. Los cuida Isabel Zendal.',110,830,{z:180})}],
 [6,1,globo(8,1.2,8.2,1)],
 [7.8,1,globo(9,0,7.7)]];
export const ESC=[];let q=0;for(const[d,fu,f]of E){ESC.push([q,f,d,fu]);q+=d}export const TOTAL=q;export const pinta=pelicula(ESC,{tinte:['#ffc07a',.04],gr:.05,vi:.26});
