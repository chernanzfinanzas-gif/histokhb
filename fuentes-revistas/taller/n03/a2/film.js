import {W,H,cl,lerp,ss,plano,velo,sombra,T,pelicula,usa} from '../../com/cine.js';export {usa};
const A={f:'Abril',w:400},ent=(t,a,b,c=.7)=>ss(a,a+c,t)*(1-ss(b-c*.8,b,t));
const epoca=(t,d,año,txt,x=110,o={})=>{const a=ent(t,.7,d-.5);if(a<=0)return;const y=o.y||790;T(año,x,y+(1-a)*16,o.z||190,{...A,a,c:o.c||'#ffe9c4',al:o.al});T(txt,x+(o.al?-6:6),y+78+(1-a)*16,46,{a,al:o.al})};
const clip=(n,N,v=24,cam,de=1)=>({d:'f/'+n,n:N,v,cam,de});
const L={frio:clip('frio',240,24,[.5,.5,1,.5,.5,1.02]),drais:clip('drais',240,24,[.5,.5,1,.5,.5,1.05]),toscana:clip('toscana',240,24,[.5,.5,1,.5,.45,1.06]),hoy:clip('hoy',240,24,[.5,.5,1,.5,.5,1.02],20)};
const D=[
 [8.6,.0,async(t,d)=>{await plano(L.frio,t,d);sombra('de',.55);epoca(t,d,'1816','El año sin verano.\nNo hay avena y los\ncaballos pasan hambre.',1810,{al:'right',y:480});velo('#000',1-ss(0,1.4,t))}],
 [9,.9,async(t,d)=>{await plano(L.drais,t,d);sombra('ar',.6);epoca(t,d,'1817','Karl Drais prueba en Mannheim\nun caballo que no come.',1810,{al:'right',y:290,c:'#fff3dc'})}],
 [5.1,.6,async(t,d)=>{await plano(clip('biciclo',125,24,[.42,.5,1,.45,.5,1.06]),t,d);sombra('de',.5);epoca(t,d,'1875','Para correr más,\nuna rueda cada vez\nmás grande.',1810,{al:'right',y:560,z:170})}],
 [5.6,.7,async(t,d)=>{await plano(clip('A',120,21),t,d);sombra('ar',.45);epoca(t,d,'1885','Dos ruedas casi iguales.\nSe llega al suelo\ncon los pies.',80,{y:210,z:160})}],
 [3.3,.3,async(t,d)=>{await plano(clip('B',66,20),t,d);sombra('ab',.5);const a=ent(t,.4,d,.4);T('La cadena jubila\na la rueda gigante.',110,860,84,{...A,a})}],
 [9.7,.7,async(t,d)=>{await plano(clip('mujeres',240,24,[.5,.5,1,.5,.42,1.07]),t,d);sombra('ab',.72);const a=ent(t,.7,3.6),b=ent(t,4,d-.3);T('1896',110,900,190,{...A,a,c:'#ffe9c4'});T('«Ha hecho más por emancipar a la mujer\nque ninguna otra cosa en el mundo.»',960,880,66,{...A,a:b,al:'center'});T('Susan B. Anthony, sobre la bici',960,1022,38,{a:b,al:'center',c:'#ffe9c4'})}],
 [9.6,.7,async(t,d)=>{await plano(clip('pirineos',240,24,[.5,.5,1,.45,.45,1.08]),t,d);sombra('de',.5);const a=ent(t,.6,4.4),b=ent(t,4.6,d-.4);T('1910',1810,380,190,{...A,a,al:'right',c:'#ffe9c4'});T('El Tour manda a los\nciclistas a cruzar\nlos Pirineos.',1804,470,50,{a,al:'right'});T('Sin cambios de marcha.\nPor caminos de cabras.',1804,470,50,{a:b,al:'right'})}],
 [9,.9,async(t,d)=>{await plano(L.toscana,t,d);sombra('ab',.6);epoca(t,d,'1943','Gino Bartali sale a entrenar\npor la Toscana ocupada.')}],
 [5.4,.5,async(t,d)=>{await plano(clip('C',96,21),t,d);sombra('iz',.62);const a=ent(t,.5,2.4,.5),b=ent(t,2.6,d-.2,.5);T('Dentro del cuadro,\ndicen, lleva papeles\npara salvar vidas.',110,430,72,{...A,a});T('«El bien se hace,\npero no se dice.»',110,470,96,{...A,a:b,c:'#ffe9c4'})}],
 [8.8,.8,async(t,d)=>{await plano(L.hoy,t,d);sombra('ab',.5);epoca(t,d,'Hoy','La misma máquina de siempre:\ndos ruedas y unas piernas.',1810,{al:'right',y:830})}],
 [6.4,1,async(t,d)=>{await plano(clip('A',120,14),t,d);velo('#0b0d12',.5);const a=ss(.6,1.6,t);T('Dos ruedas',960,520,190,{...A,a,al:'center'});T('Bitácora del Almirante nº 3 · historiatotal.es',960,610,44,{a,al:'center'});T('Las escenas con personas están recreadas con inteligencia artificial.',960,1000,30,{a:a*.85,al:'center',w:600});velo('#000',ss(d-1,d-.1,t))}]];
export const ESC=[];let q=0;for(const[d,fu,f]of D){ESC.push([q,f,d,fu]);q+=d}export const TOTAL=q;const p=pelicula(ESC,{tinte:['#ffb46a',.10],gr:.075,vi:.3});export const pinta=p;
