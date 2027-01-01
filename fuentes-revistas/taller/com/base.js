export const W=1920,H=1080;
export const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lerp=(a,b,k)=>a+(b-a)*k;
export const ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
export const io=(t,a,b,f=.6)=>ss(a,a+f,t)*(1-ss(b-f,b,t));
export const hash=n=>{let x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
// color de un metal caliente, en grados C
const HT=[[500,[38,18,16]],[700,[96,18,8]],[900,[176,38,10]],[1100,[232,84,18]],[1350,[255,150,44]],[1700,[255,214,138]],[2000,[255,240,214]]];
export function heat(c,a=1){let i=0;if(c<=500)return`rgba(38,18,16,${a})`;while(i<HT.length-2&&c>HT[i+1][0])i++;const k=cl((c-HT[i][0])/(HT[i+1][0]-HT[i][0])),q=HT[i][1].map((v,j)=>Math.round(lerp(v,HT[i+1][1][j],k)));return`rgba(${q},${a})`}
export function text(g,s,x,y,size,o={}){if(globalThis.MUDO)return;g.save();g.globalAlpha=(o.a??1);g.font=`${o.w||700} ${size}px ${o.f||'Shoulders'}`;g.textAlign=o.al||'left';g.textBaseline='alphabetic';g.fillStyle=o.c||'#f3efe6';if(o.ls)g.letterSpacing=o.ls+'px';if(!o.ns){g.shadowColor='rgba(0,0,0,.65)';g.shadowBlur=size*.35}
 s.split('\n').forEach((l,i)=>g.fillText(l,x,y+i*size*1.08));g.restore()}
