// Bicicletas y ciclistas de perfil, en metros (x adelante, y arriba). Los usan la película y las láminas.
export const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,k)=>a+(b-a)*k,ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},hash=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
export const B={
 drais:{rR:.345,rF:.345,R:[-.54,.345],F:[.54,.345],S:[-.1,.83],G:[.3,1.0],HT:[.44,.98],HB:[.5,.7],SH:[.12,1.36],ra:14,ll:.034,mad:1,pie:'suelo'},
 velo:{rR:.4,rF:.47,R:[-.56,.4],F:[.44,.47],S:[-.06,1.0],G:[.22,1.16],HT:[.34,1.14],HB:[.39,.98],K:[.44,.47],q:.16,SH:[.08,1.53],ra:14,ll:.03,mad:1},
 biciclo:{rR:.2,rF:.72,R:[-.66,.2],F:[.16,.72],S:[-.06,1.53],G:[.2,1.5],HT:[.13,1.56],HB:[.15,1.46],K:[.16,.72],q:.15,SH:[.05,2.06],ra:40,ll:.013},
 rover:{rR:.36,rF:.4,R:[-.55,.36],F:[.62,.4],S:[-.2,.98],G:[.2,1.12],HT:[.42,1.02],HB:[.46,.82],K:[-.04,.3],q:.16,SH:[-.04,1.5],ra:32,ll:.016,cad:1,cruz:1},
 dama:{rR:.345,rF:.345,R:[-.52,.345],F:[.58,.345],S:[-.22,.97],G:[.16,1.1],HT:[.38,.99],HB:[.42,.76],K:[-.08,.29],q:.16,SH:[-.1,1.49],ra:32,ll:.024,cad:1,bajo:1},
 carrera:{rR:.345,rF:.345,R:[-.5,.345],F:[.52,.345],S:[-.22,.97],G:[.5,.84],HT:[.33,.93],HB:[.37,.77],K:[-.07,.28],q:.17,SH:[.2,1.34],ra:32,ll:.02,cad:1,cuerno:1},
 hoy:{rR:.345,rF:.345,R:[-.5,.345],F:[.56,.345],S:[-.24,1.0],G:[.24,1.06],HT:[.36,.96],HB:[.41,.76],K:[-.07,.29],q:.17,SH:[.0,1.47],ra:28,ll:.03,cad:1,bajo:1,cesta:1,foco:1}};
export const mezcla=(a,b,k)=>{const o={...(k<.5?a:b)};for(const n in a){if(typeof a[n]=='number'&&typeof b[n]=='number')o[n]=lerp(a[n],b[n],k);else if(Array.isArray(a[n])&&Array.isArray(b[n]))o[n]=a[n].map((v,i)=>lerp(v,b[n][i],k))}return o};
let g;export const usa=c=>{g=c};
const L=(...p)=>{g.beginPath();p.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y))};
const tubo=(w,c,...p)=>{g.lineJoin='round';g.lineCap='round';L(...p);g.lineWidth=w;g.strokeStyle=c;g.stroke();g.save();g.translate(0,w*.22);g.lineWidth=w*.28;g.strokeStyle='rgba(255,255,255,.28)';g.stroke();g.restore()};
function rueda(p,r,b,fase,c){const[x,y]=p,m=b.mad;g.save();g.translate(x,y);
 g.beginPath();g.arc(0,0,r-b.ll/2,0,7);g.lineWidth=b.ll;g.strokeStyle=c.goma;g.stroke();g.beginPath();g.arc(0,0,r-b.ll-.008,0,7);g.lineWidth=m?.03:.014;g.strokeStyle=c.llanta;g.stroke();
 g.rotate(-fase);g.strokeStyle=c.radio;g.lineWidth=m?.024:.0042;const n=Math.round(b.ra);for(let i=0;i<n;i++){const a=i/n*6.2832,of=m?0:(i%2?.5:-.5);g.beginPath();g.moveTo(.03*Math.cos(a+of),.03*Math.sin(a+of));g.lineTo((r-b.ll)*Math.cos(a),(r-b.ll)*Math.sin(a));g.stroke()}
 g.beginPath();g.arc(0,0,m?.05:.028,0,7);g.fillStyle=c.metal;g.fill();g.restore()}
export const COL={cuadro:'#26221f',goma:'#1f1b19',llanta:'#7a6a58',radio:'#8b8178',metal:'#4b4642',cuero:'#6d3d1f'};
export function cuadro(b,d,o={}){const c={...COL,...(o.c||{})},{R,F,S,G,HT,HB,K}=b,w=b.mad?.06:.034;
 rueda(R,b.rR,b,d/b.rR,c);rueda(F,b.rF,b,d/b.rF,c);
 if(b.pie){tubo(.075,c.cuadro,[R[0]-.03,.62],[HB[0]+.05,.68]);tubo(.035,c.cuadro,[R[0]-.12,.62],R,[R[0]+.14,.63]);tubo(.035,c.cuadro,[F[0]-.1,.68],F,[F[0]+.1,.68]);tubo(.03,c.cuadro,[F[0]-.02,.7],[HT[0]-.08,HT[1]-.06],G);tubo(.05,c.cuero,[.08,.9],[.26,.92]);tubo(.03,c.cuadro,[.17,.68],[.17,.9])}
 else if(b.rF-b.rR>.03&&!b.cad){const k=cl((b.rF-.47)/.25);g.lineCap='round';g.beginPath();g.moveTo(...HT);if(k<.3){g.quadraticCurveTo(-.1,HT[1]-.22,R[0]+.1,R[1]+.3);g.lineTo(...R)}else{const a=b.rF+.055;g.arc(F[0],F[1],a,1.5,2.75);g.quadraticCurveTo(F[0]-a-.02,F[1]-.12,R[0],R[1])}g.lineWidth=lerp(.05,.032,k);g.strokeStyle=c.cuadro;g.stroke();tubo(.034,c.cuadro,HT,F);tubo(.02,c.cuadro,[-.06,S[1]-.05],[HT[0]-.02,HT[1]-.08])}
 else{const J=[lerp(K[0],S[0],.86),lerp(K[1],S[1],.86)];
  if(b.cruz){tubo(w,c.cuadro,HT,[-.2,.62],R);tubo(w,c.cuadro,HB,[.1,.42],K,[-.2,.64],[S[0],S[1]-.06]);tubo(w*.8,c.cuadro,K,R)}
  else{tubo(w*.62,c.cuadro,R,K);tubo(w*.62,c.cuadro,R,J);tubo(w,c.cuadro,K,[S[0]+.005,S[1]-.05]);if(b.bajo){g.lineCap='round';g.lineWidth=w;g.strokeStyle=c.cuadro;g.beginPath();g.moveTo(...K);g.quadraticCurveTo(.16,.36,HB[0],HB[1]);g.stroke();g.beginPath();g.moveTo(lerp(K[0],S[0],.42),lerp(K[1],S[1],.42));g.quadraticCurveTo(.2,.54,HT[0],HT[1]);g.stroke()}else{tubo(w,c.cuadro,K,HB);tubo(w,c.cuadro,J,HT)}}
  g.lineCap='round';g.lineWidth=.028;g.strokeStyle=c.horq||c.cuadro;g.beginPath();g.moveTo(...HB);g.quadraticCurveTo(lerp(HB[0],F[0],.62),lerp(HB[1],F[1],.72),F[0],F[1]);g.stroke();tubo(w*1.15,c.cuadro,HT,HB);
  const s=[HT[0]-.01,HT[1]+.07];if(b.cuerno){tubo(.022,c.metal,HT,s,[s[0]+.09,s[1]+.005]);g.beginPath();g.moveTo(s[0]+.09,s[1]+.005);g.lineTo(G[0]-.01,s[1]+.01);g.bezierCurveTo(G[0]+.1,s[1],G[0]+.1,G[1]-.05,G[0]-.02,G[1]-.05);g.lineWidth=.026;g.strokeStyle=o.cinta||c.metal;g.stroke()}else tubo(.024,c.metal,HT,[s[0],s[1]+.05],[G[0]+.1,G[1]+.03],[G[0]-.05,G[1]])}
 if(!b.pie){tubo(.03,c.metal,[S[0],S[1]-.07],[S[0],S[1]-.02])}
 g.beginPath();g.moveTo(S[0]-.15,S[1]+.02);g.quadraticCurveTo(S[0]-.02,S[1]-.0,S[0]+.15,S[1]+.0);g.quadraticCurveTo(S[0]+.02,S[1]-.05,S[0]-.13,S[1]-.05);g.closePath();g.fillStyle=c.cuero;g.fill();
 if(b.cad){const rp=(o.rp||.095),rc=(o.rc||.042);g.lineWidth=.012;g.strokeStyle='#2b2724';L([R[0],R[1]+rc],[K[0],K[1]+rp]);g.stroke();L([R[0],R[1]-rc],[K[0],K[1]-rp]);g.stroke();g.beginPath();g.arc(...K,rp,0,7);g.lineWidth=.016;g.strokeStyle=c.metal;g.stroke();g.beginPath();g.arc(...R,rc,0,7);g.fillStyle=c.metal;g.fill()}
 if(b.cesta){g.save();g.translate(HT[0]+.13,HT[1]-.02);g.fillStyle='#b98a50';g.beginPath();g.moveTo(-.07,.2);g.lineTo(.26,.2);g.lineTo(.22,-.03);g.lineTo(-.04,-.03);g.closePath();g.fill();g.strokeStyle='#7f5526';g.lineWidth=.009;for(let i=1;i<5;i++){L([-.07,.2-i*.045],[.25,.2-i*.045]);g.stroke()}g.restore()}
}
const ik=(a,b,l1,l2,s)=>{let dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy);const m=l1+l2-.002;if(d>m){dx*=m/d;dy*=m/d;d=m}const q=(d*d+l1*l1-l2*l2)/(2*d),h=Math.sqrt(Math.max(0,l1*l1-q*q));return[a[0]+dx*q/d-s*dy*h/d,a[1]+dy*q/d+s*dx*h/d]};
const cap=(a,b,ra,rb,c)=>{const A=Math.atan2(b[1]-a[1],b[0]-a[0]);g.beginPath();g.arc(a[0],a[1],ra,A+1.5708,A-1.5708);g.arc(b[0],b[1],rb,A-1.5708,A+1.5708);g.closePath();g.fillStyle=c;g.fill()};
const pedal=(b,f)=>[b.K[0]+b.q*Math.cos(f),b.K[1]-b.q*Math.sin(f)];
const paso=(b,f)=>{f=((f/6.2832)%1+1)%1;const x0=b.S[0]+.06;return f<.52?[x0+lerp(.46,-.5,f/.52),.07,0]:[x0+lerp(-.5,.46,ss(.52,1,f)),.07+.2*Math.sin(Math.PI*(f-.52)/.48),-.5*Math.sin(Math.PI*(f-.52)/.48)]};
function pierna(b,f,r,osc){const H=[b.S[0]+.02,b.S[1]+.07],ped=b.K?pedal(b,f):null,P=b.K?ped:paso(b,f),an=b.K?.1+.25*Math.sin(f+.6):P[2],to=[P[0]-.09,P[1]+.085],K=ik(H,to,.45,.45,1),q=osc?r.pierna2:r.pierna;
 if(b.K){g.lineCap='round';L(b.K,ped);g.lineWidth=.028;g.strokeStyle=osc?'#3a3431':'#565049';g.stroke();L([ped[0]-.05,ped[1]],[ped[0]+.05,ped[1]]);g.lineWidth=.024;g.strokeStyle='#26211e';g.stroke()}
 cap(K,to,r.bajo||.054,.036,osc?r.media2:r.media);
 if(r.bombacho){cap(H,K,.115,.125,q);cap(K,[lerp(K[0],to[0],.18),lerp(K[1],to[1],.18)],.12,.075,q)}else if(r.corto){cap(H,K,.092,.062,osc?r.media2:r.media);cap(H,[lerp(H[0],K[0],.62),lerp(H[1],K[1],.62)],.1,.083,q)}else{cap(H,K,.092,.062,q);if(!r.bota)cap(K,[lerp(K[0],to[0],.86),lerp(K[1],to[1],.86)],.062,.052,q)}
 if(r.bota)cap([lerp(K[0],to[0],.35),lerp(K[1],to[1],.35)],to,.062,.042,r.zapato);
 g.save();g.translate(...to);g.rotate(-an);g.beginPath();g.moveTo(-.055,.03);g.quadraticCurveTo(-.07,-.06,-.05,-.07);g.lineTo(.15,-.07);g.quadraticCurveTo(.17,-.03,.08,-.012);g.lineTo(.04,.035);g.closePath();g.fillStyle=r.zapato;g.fill();g.restore()}
function brazo(b,r,osc){const S=[b.SH[0]+(osc?.03:0),b.SH[1]-.03],G=[b.G[0]+(osc?.05:0),b.G[1]+(osc?.02:.02)],E=ik(S,G,.29,.27,-1),c=osc?r.torso2:r.manga||r.torso;cap(S,E,.06,.045,c);const m=r.mcorta?.0:1;if(m)cap(E,[lerp(E[0],G[0],.86),lerp(E[1],G[1],.86)],.045,.034,c);else cap(E,G,.04,.03,r.piel);g.beginPath();g.arc(G[0],G[1],.04,0,7);g.fillStyle=r.guante||r.piel;g.fill()}
function cabeza(b,r,t){g.save();const lx=b.SH[0]-b.S[0],inc=cl(lx/.4,-.1,1);g.translate(b.SH[0]+.02+inc*.09,b.SH[1]+.12-inc*.015);
 cap([-.03,-.13],[0,.03],.05,.048,r.piel2||r.piel);
 g.translate(.015,.09);g.rotate(-.05);if(r.pelo){g.fillStyle=r.pelo;g.beginPath();g.ellipse(-.035,.02,.12,.125,0,0,7);g.fill();if(r.mono){g.beginPath();g.arc(-.15,.015,.05,0,7);g.fill()}if(r.coleta){g.beginPath();g.moveTo(-.12,.04);g.quadraticCurveTo(-.3,.03+.03*Math.sin(t*7),-.38,-.05+.05*Math.sin(t*7+1));g.quadraticCurveTo(-.25,-.06,-.12,-.06);g.fill()}}
 g.beginPath();g.moveTo(.03,.125);g.bezierCurveTo(.085,.115,.1,.07,.098,.045);g.lineTo(.128,.0);g.quadraticCurveTo(.13,-.014,.103,-.014);g.lineTo(.106,-.04);g.quadraticCurveTo(.108,-.052,.097,-.056);g.bezierCurveTo(.1,-.1,.06,-.112,.03,-.1);g.quadraticCurveTo(-.03,-.075,-.045,-.03);g.bezierCurveTo(-.06,.06,-.03,.13,.03,.125);g.fillStyle=r.piel;g.fill();
 g.beginPath();g.ellipse(.066,.022,.0085,.013,0,0,7);g.fillStyle='#2a1c14';g.fill();g.beginPath();g.moveTo(.045,.052);g.lineTo(.085,.05);g.lineWidth=.009;g.strokeStyle=r.pelo||'#3a2618';g.lineCap='round';g.stroke();g.beginPath();g.ellipse(-.022,-.005,.017,.027,.1,0,7);g.fillStyle=r.piel2||r.piel;g.fill();
 if(r.bigote){g.beginPath();g.moveTo(.112,-.018);g.quadraticCurveTo(.07,-.05,.035,-.03);g.lineWidth=.021;g.strokeStyle=r.pelo;g.stroke()}
 const h=r.gorro;g.fillStyle=r.cg||'#26221f';
 if(h=='chistera'){g.beginPath();g.moveTo(-.1,.085);g.lineTo(-.115,.31);g.lineTo(.085,.32);g.lineTo(.08,.1);g.closePath();g.fill();g.beginPath();g.ellipse(-.01,.09,.165,.026,.06,0,7);g.fill();g.fillStyle='#ffffff22';g.fillRect(-.09,.12,.17,.025)}
 if(h=='bombin'){g.beginPath();g.ellipse(-.02,.09,.12,.115,0,0,Math.PI);g.fill();g.beginPath();g.ellipse(-.015,.088,.165,.024,.03,0,7);g.fill()}
 if(h=='canotier'){g.beginPath();g.moveTo(-.12,.09);g.lineTo(-.115,.175);g.lineTo(.085,.18);g.lineTo(.09,.095);g.closePath();g.fill();g.fillStyle=r.cinta||'#a33524';g.fillRect(-.118,.095,.208,.032);g.fillStyle=r.cg;g.beginPath();g.ellipse(-.015,.09,.2,.022,.04,0,7);g.fill()}
 if(h=='gorra'){g.beginPath();g.moveTo(-.135,.05);g.quadraticCurveTo(-.15,.17,-.0,.165);g.quadraticCurveTo(.09,.16,.1,.085);g.closePath();g.fill();g.beginPath();g.moveTo(.05,.09);g.quadraticCurveTo(.16,.1,.18,.07);g.quadraticCurveTo(.12,.066,.06,.068);g.fill();if(r.gafas){g.fillStyle='#8aa4ad';g.beginPath();g.roundRect(.01,.105,.075,.042,.02);g.fill();g.strokeStyle='#3a3330';g.lineWidth=.008;g.stroke()}}
 if(h=='casco'){g.beginPath();g.moveTo(-.14,.045);g.bezierCurveTo(-.17,.2,.1,.23,.12,.075);g.quadraticCurveTo(-.02,.1,-.14,.045);g.fill();g.strokeStyle='#ffffff66';g.lineWidth=.014;g.beginPath();g.moveTo(-.1,.1);g.quadraticCurveTo(0,.175,.08,.11);g.stroke();g.beginPath();g.moveTo(-.02,.06);g.lineTo(.01,-.1);g.lineWidth=.008;g.strokeStyle='#333';g.stroke()}
 g.restore()}
export const J={
 drais:{piel:'#e2b08c',piel2:'#c98f6d',pelo:'#4a2f1d',gorro:'chistera',cg:'#231f21',torso:'#27365a',torso2:'#1b2743',pierna:'#e8e0cd',pierna2:'#bfb49c',media:'#1f1b1a',media2:'#151211',zapato:'#1d1918',bota:1,faldon:1,cuello:'#f2ecdd'},
 velo:{piel:'#dda884',piel2:'#c08864',pelo:'#2f2018',bigote:1,gorro:'gorra',cg:'#5a4636',torso:'#7c4b2c',torso2:'#5b3520',pierna:'#474a4e',pierna2:'#303236',media:'#474a4e',media2:'#303236',zapato:'#1e1a18',cuello:'#e9dfca'},
 biciclo:{piel:'#e4b391',piel2:'#c79373',pelo:'#8a4b22',bigote:1,gorro:'bombin',cg:'#3b2a22',torso:'#4c6b52',torso2:'#36503c',pierna:'#a98f62',pierna2:'#83693f',media:'#d8c9a6',media2:'#ab9b78',corto:1,bajo:.056,zapato:'#2a1d16',cuello:'#efe5cf'},
 rover:{piel:'#dfae8c',piel2:'#bf8a68',pelo:'#3a261a',bigote:1,gorro:'gorra',cg:'#40464a',torso:'#5c6a72',torso2:'#434e55',pierna:'#6b4f38',pierna2:'#4c3726',media:'#2f2c2b',media2:'#201e1d',corto:1,zapato:'#1f1a18',cuello:'#efe7d5'},
 dama:{piel:'#ecc0a0',piel2:'#d09c7b',pelo:'#7a3f1e',mono:1,gorro:'canotier',cg:'#e3c481',cinta:'#8e2f22',torso:'#f3ecdc',torso2:'#cfc4ac',pierna:'#2f3a4c',pierna2:'#212937',media:'#2a2422',media2:'#1c1817',bombacho:1,zapato:'#4a2c1b',cuello:'#8e2f22'},
 dama2:{piel:'#e2ae8b',piel2:'#c18965',pelo:'#2c1c15',mono:1,gorro:'canotier',cg:'#efe3c2',cinta:'#2f4b6b',torso:'#7d2f35',torso2:'#5b2025',pierna:'#3c342f',pierna2:'#2a2420',media:'#1f1b1a',media2:'#151211',bombacho:1,zapato:'#231a16',cuello:'#f0e8d6'},
 tour:{piel:'#d79d76',piel2:'#b67d58',pelo:'#2b1c14',bigote:1,gorro:'gorra',cg:'#d8cfbb',torso:'#e9e2d2',torso2:'#bdb29a',mcorta:0,pierna:'#26262a',pierna2:'#1a1a1d',media:'#d79d76',media2:'#b67d58',corto:1,zapato:'#1c1817'},
 bartali:{piel:'#d6a07b',piel2:'#b57f5b',pelo:'#241a15',gorro:'gorra',cg:'#e6ddc8',gafas:1,torso:'#6f8f7a',torso2:'#50695a',pierna:'#2a2b30',pierna2:'#1c1d21',media:'#d6a07b',media2:'#b57f5b',corto:1,zapato:'#1c1817'},
 hoy:{piel:'#a86e48',piel2:'#8a5636',pelo:'#1f1512',coleta:1,gorro:'casco',cg:'#e6553a',torso:'#f0b63c',torso2:'#c48d1f',pierna:'#2f4d68',pierna2:'#21384d',media:'#2f4d68',media2:'#21384d',zapato:'#f2efe8'}};
export function persona(b,r,d,t,o={}){ // d: metros recorridos; devuelve nada
 const f=b.pie?d*3.4:(b.cad?d/b.rR/(o.des||2.3):d/b.rF);
 brazo(b,r,1);pierna(b,f+Math.PI,r,1);o.medio&&o.medio();
 const H=[b.S[0]+.0,b.S[1]+.08],S=b.SH;
 if(r.faldon){const w=Math.sin(t*6)*.03;g.beginPath();g.moveTo(H[0]+.06,H[1]+.12);g.quadraticCurveTo(H[0]-.12,H[1]+.06,H[0]-.2,H[1]+.1);g.quadraticCurveTo(H[0]-.34,H[1]-.05,H[0]-.42,H[1]-.22+w);g.lineTo(H[0]-.26,H[1]-.26-w);g.quadraticCurveTo(H[0]-.1,H[1]-.14,H[0]+.05,H[1]-.02);g.closePath();g.fillStyle=r.torso2;g.fill()}
 pierna(b,f,r,0);
 // torso
 const A=Math.atan2(S[1]-H[1],S[0]-H[0]),n=[-Math.sin(A),Math.cos(A)],p=(k,w)=>[lerp(H[0],S[0],k)+n[0]*w,lerp(H[1],S[1],k)+n[1]*w];
 g.beginPath();g.moveTo(...p(-.12,.1));g.quadraticCurveTo(...p(.5,.17),...p(1,.1));g.quadraticCurveTo(...p(1.14,.02),...p(1.04,-.09));g.quadraticCurveTo(...p(.55,-.15),...p(-.1,-.115));g.closePath();g.fillStyle=r.torso;g.fill();
 g.save();g.clip();g.beginPath();g.moveTo(...p(-.2,.2));g.quadraticCurveTo(...p(.4,.06),...p(1.1,.09));g.lineTo(...p(1.2,.3));g.lineTo(...p(-.2,.3));g.fillStyle=r.torso2;g.globalAlpha=.55;g.fill();g.restore();
 if(r.bombacho){cap(p(-.02,.05),p(-.02,-.06),.075,.07,r.pierna)}
 cabeza(b,r,t);if(r.cuello)cap([S[0]-.03,S[1]+.03],[S[0]+.07,S[1]+.005],.032,.028,r.cuello);
 brazo(b,r,0)}
