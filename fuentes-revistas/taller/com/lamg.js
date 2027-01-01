// Marcas de los pasos y concurso, iguales en todos los números
import {$,$$} from './lam.js';
export function comun(num){$$('.pasos input').forEach(i=>{const k='hk_grumete'+num+'_'+i.id;try{i.checked=localStorage.getItem(k)==='1'}catch(e){}i.onchange=()=>{try{localStorage.setItem(k,i.checked?'1':'0')}catch(e){}}});
const F=$$('.qz fieldset'),nota=$('#nota');let h=0,b=0;F.forEach(f=>{const B=$$('button',f);B.forEach((x,i)=>x.onclick=()=>{const ok=+f.dataset.ok;B.forEach((y,j)=>{y.disabled=true;if(j===ok)y.className='si'});if(i!==ok)x.className='no';$('p',f).textContent=i===ok?'¡Muy bien!':'¡Casi! La buena es la verde.';h++;b+=i===ok;if(h===F.length)nota.textContent=b===F.length?'¡Todas bien! Ya eres grumete de primera.':`Has acertado ${b} de ${F.length}. ¡Buen trabajo, grumete!`})})}
