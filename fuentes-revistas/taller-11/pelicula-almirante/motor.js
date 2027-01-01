import * as T from './three.js';
import {cl,lerp,ss,hash,W,H} from './base.js';
export let R,cam;const V=(x,y,z)=>new T.Vector3(x,y,z);
const env=()=>{const s=new T.Scene();s.background=new T.Color(0x05070a);const b=(x,y,z,w,h,d,c,i)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i)}));m.position.set(x,y,z);s.add(m)};b(0,1,12,16,1.4,.3,0xe8f0ff,1.6);
 b(0,9,3,14,.3,2.2,0xdfeaff,9);b(-9,2,5,.3,7,2,0xbcd4ff,5);b(9,1,6,.3,6,3,0xffc890,4);b(0,-8,4,16,.3,3,0x38506a,2);b(0,3,-10,14,4,.3,0x7088a8,1.5);const p=new T.PMREMGenerator(R);return p.fromScene(s,.03).texture};
export function blade(o){ // o:{r0,r1,c0,c1,a0,a1,cam,th,n,m}
 const n=o.n||9,m=o.m||5,pos=[],idx=[];const L=2*n-2;
 for(let j=0;j<=m;j++){const k=j/m,r=lerp(o.r0,o.r1,k),c=lerp(o.c0,o.c1,k),a=lerp(o.a0,o.a1,k),ca=Math.cos(a),sa=Math.sin(a);
  for(let i=0;i<L;i++){const up=i<n,u=up?i/(n-1):(L-i)/(n-1),t=o.th*c*(1.48*Math.sqrt(u)-.63*u-1.75*u*u+1.42*u**3-.52*u**4),y=o.cam*c*4*u*(1-u)+(up?t:-t),x=(u-.5)*c;pos.push(x*ca-y*sa,r,x*sa+y*ca)}}
 for(let j=0;j<m;j++)for(let i=0;i<L;i++){const a=j*L+i,b=j*L+(i+1)%L,c=a+L,d=b+L;idx.push(a,c,b,b,c,d)}
 const top=pos.length/3-L;for(let i=1;i<L-1;i++)idx.push(top,top+i+1,top+i);
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setIndex(idx);const g2=g.toNonIndexed();g.computeVertexNormals();return g}
const steel=(c=0x9aa3ad,r=.32,o={})=>new T.MeshStandardMaterial({color:c,metalness:1,roughness:r,side:T.DoubleSide,...o});
const wheel=(x,n,b,mat)=>{const m=new T.InstancedMesh(blade(b),mat,n),q=new T.Matrix4();for(let i=0;i<n;i++){q.makeRotationX(i/n*Math.PI*2);m.setMatrixAt(i,q)}m.position.x=x;m.frustumCulled=false;return m};
const lathe=(pts,mat,p0=0,pl=Math.PI*2,s=72)=>{const g=new T.LatheGeometry(pts.map(p=>new T.Vector2(p[1],p[0])),s,p0,pl);const m=new T.Mesh(g,mat);m.rotation.z=-Math.PI/2;return m};
let S1,rot=[],flame=[],pts,ppos,pcol,hot,S2,disc,discMat,uno;
const N=2600;
export function init(px=1){
 R=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});R.setSize(W*px,H*px,false);R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.15;const E=env();
 cam=new T.PerspectiveCamera(32,W/H,.1,80);
 S1=new T.Scene();S1.environment=E;
 const sun=new T.DirectionalLight(0xfff1dd,1.6);sun.position.set(-4,6,8);S1.add(sun);
 const fire=new T.PointLight(0xff7a22,24,4.5,1.9);fire.position.set(.7,.2,1.6);S1.add(fire);S1.userData.fire=fire;
 const add=(o,v=1)=>{S1.add(o);rot.push([o,v])};
 add(wheel(-4,22,{r0:.62,r1:2.86,c0:.55,c1:1.05,a0:.55,a1:1.12,cam:.06,th:.05,m:10,n:12},steel(0xaab6c4,.3)));
 add(lathe([[-5.05,0],[-4.95,.14],[-4.6,.4],[-4.2,.58],[-3.6,.68],[-2.7,.74],[-.2,.93],[-.2,.5],[0,.32],[1.2,.32],[1.3,.93],[1.75,.95],[2.1,.9],[4.0,.84],[4.3,.8],[5.4,.05]],steel(0x3b434d,.42)));
 for(let i=0;i<10;i++){const x=-2.5+i*.235,k=i/9;add(wheel(x,46,{r0:lerp(.74,.92,k),r1:lerp(1.38,1.13,k),c0:.16,c1:.15,a0:.7,a1:.95,cam:.06,th:.07},steel(new T.Color().lerpColors(new T.Color(0x9fb4c8),new T.Color(0xb7a58c),k),.3)))}
 hot=steel(0xb06a3a,.45,{emissive:0xff4a10,emissiveIntensity:1.5});
 add(wheel(1.62,62,{r0:.94,r1:1.36,c0:.25,c1:.23,a0:-.75,a1:-.95,cam:.17,th:.13,n:12},hot));
 for(let i=0;i<5;i++){const k=i/4;add(wheel(2.1+i*.42,54,{r0:.9-.02*i,r1:lerp(1.45,1.95,k),c0:.24,c1:.2,a0:-.6,a1:-.95,cam:.14,th:.09},steel(0x8f7c6c,.38,{emissive:0xff4a14,emissiveIntensity:lerp(.16,.0,k)})))}
 // carcasas, abiertas por el lado de la camara
 const p0=Math.PI*.62,pl=Math.PI*1.02,cas=steel(0x2b323b,.5),cas2=steel(0x2c333b,.62);
 const open=(pts,mat)=>{const m=lathe(pts,mat,0,Math.PI*1.08);m.rotation.set(0,0,-Math.PI/2);const g=new T.Group();g.add(m);g.userData=1;S1.add(g);g.rotation.x=OP;return g};
 open([[-5.3,3.0],[-5.42,3.12],[-5.3,3.28],[-4.4,3.42],[-2,3.4],[.2,3.18],[2.2,2.82],[2.2,2.76],[0,2.98],[-3.4,2.96],[-5.3,3.0]],cas);
 open([[-3.05,1.5],[-3.2,1.46],[-3.05,1.41],[-2.5,1.4],[-.3,1.15],[-.05,1.52],[1.2,1.52],[1.42,1.4],[1.8,1.4],[4.1,2.03],[4.7,1.72],[4.72,1.78],[4,2.16],[2,1.74],[0,1.72],[-3.05,1.5]],cas2);
 // camara de combustion: anillo de fuego
 const fm=new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending,uniforms:{t:{value:0},k:{value:1}},vertexShader:'varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:`varying vec3 p;uniform float t,k;float h(vec3 q){return fract(sin(dot(q,vec3(127.1,311.7,74.7)))*43758.5);}float n(vec3 q){vec3 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);float a=0.;for(int x=0;x<2;x++)for(int y=0;y<2;y++)for(int z=0;z<2;z++){vec3 o=vec3(x,y,z);vec3 w=mix(1.-f,f,o);a+=w.x*w.y*w.z*h(i+o);}return a;}
  void main(){vec3 q=vec3(p.x*3.2,p.y*3.-t*5.,p.z*3.2);float v=.6*n(q)+.3*n(q*2.1+t)+.15*n(q*4.3);float e=smoothstep(-.05,.35,p.y)*(1.-smoothstep(1.25,1.95,p.y)*.7);v=smoothstep(.28,.95,v)*e*k;gl_FragColor=vec4(mix(vec3(1.,.22,.03),vec3(1.,.86,.5),v)*v*.95,v*.9);}`});
 [1.02,1.15,1.3].forEach(r=>{const g=new T.CylinderGeometry(r,r,1.75,64,1,true);const m=new T.Mesh(g,fm.clone());g.translate(0,.87,0);m.rotation.z=-Math.PI/2;S1.add(m);flame.push(m)});
 // aire
 const g=new T.BufferGeometry();ppos=new Float32Array(N*3);pcol=new Float32Array(N*3);g.setAttribute('position',new T.BufferAttribute(ppos,3));g.setAttribute('color',new T.BufferAttribute(pcol,3));
 const cv=document.createElement('canvas');cv.width=cv.height=32;const c=cv.getContext('2d'),q=c.createRadialGradient(16,16,0,16,16,16);q.addColorStop(0,'#fff');q.addColorStop(.3,'rgba(255,255,255,.6)');q.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=q;c.fillRect(0,0,32,32);
 pts=new T.Points(g,new T.PointsMaterial({size:.11,map:new T.CanvasTexture(cv),vertexColors:true,transparent:true,depthWrite:false,blending:T.AdditiveBlending,sizeAttenuation:true}));pts.frustumCulled=false;S1.add(pts);
 // disco de frente
 S2=new T.Scene();S2.environment=E;const l=new T.DirectionalLight(0xffe2c0,2.2);l.position.set(5,3,5);S2.add(l);const l2=new T.PointLight(0xff6a18,60,12,1.5);l2.position.set(-2,-3,-2);S2.add(l2);
 disc=new T.Group();discMat=steel(0xa87c5a,.36,{emissive:0xff4a10,emissiveIntensity:.8});
 disc.add(wheel(0,68,{r0:2.3,r1:3.35,c0:.42,c1:.36,a0:.6,a1:.95,cam:.18,th:.13,n:14,m:8},discMat));
 disc.add(lathe([[-.16,.55],[-.3,.7],[-.3,.95],[-.09,1.25],[-.09,1.9],[-.22,2.12],[-.24,2.3],[.24,2.3],[.22,2.12],[.09,1.9],[.09,1.25],[.3,.95],[.3,.7],[.16,.55],[-.16,.55]],steel(0x6b747f,.34),0,Math.PI*2,136));
 const bolt=new T.InstancedMesh(new T.CylinderGeometry(.05,.05,.7,10),steel(0xc0c6cc,.25),16),qm=new T.Matrix4(),rz=new T.Matrix4().makeRotationZ(Math.PI/2);for(let i=0;i<16;i++){const a=i/16*6.2832;qm.makeTranslation(0,.82*Math.cos(a),.82*Math.sin(a)).multiply(rz);bolt.setMatrixAt(i,qm)}disc.add(bolt);S2.add(disc);
}
const OP=+(new URLSearchParams(location.search).get('op')||0.6);
const KP=[[-5.6,0,0],[-4,0,0],[-2.5,0,0],[-.3,0,0],[1.6,0,0],[4.5,0,0]];
const rad=(x,u,by)=>by?lerp(1.6,2.75,u):(x<-3?lerp(.7,1.4,u):x<-.3?lerp(lerp(.76,.94,(x+3)/2.7),lerp(1.38,1.12,(x+3)/2.7),u):x<1.4?lerp(.98,1.42,u):x<4?lerp(.92,lerp(1.38,1.95,(x-1.4)/2.6),u):lerp(.5,1.7,u));
const tcol=x=>x<-3?[.25,.5,.8]:x<-.3?[lerp(.25,.75,(x+3)/2.7),lerp(.5,.72,(x+3)/2.7),lerp(.8,.7,(x+3)/2.7)]:x<1.5?[1,.62,.22]:[1,lerp(.5,.24,cl((x-1.5)/4)),.08];
export function motor(t,o){ // o:{pos,look,fov,spin,air,fire}
 rot.forEach(([m,v])=>m.rotation.x=o.spin*v+(m.isMesh&&!m.isInstancedMesh?0:0));
 rot.forEach(([m])=>{if(!m.isInstancedMesh){m.rotation.set(0,0,-Math.PI/2)}});
 flame.forEach((f,i)=>{f.material.uniforms.t.value=t*1.2+i*7;f.material.uniforms.k.value=o.fire});S1.userData.fire.intensity=o.fire*(20+4*Math.sin(t*23)+3*Math.sin(t*37));hot.emissiveIntensity=(o.hot??.75)*o.fire;
 for(let i=0;i<N;i++){const by=i%5<3,h=hash(i),u=hash(i+.5),v=by?.17:.13,p=((t*v*(.8+.4*hash(i*3))+h)%1),x=by?lerp(-7.5,5.5,p):lerp(-7.5,8,p),r=rad(x,u,by)*(x<-4.6?1+.12*(-4.6-x):1),a=hash(i*7)*6.283+(by?0:t*.5);ppos[i*3]=x;ppos[i*3+1]=r*Math.cos(a);ppos[i*3+2]=r*Math.sin(a);const c=by?[.2,.42,.7]:tcol(x),f=o.air*ss(0,.08,p)*(1-ss(.85,1,p))*(by?1.1:1.5);pcol[i*3]=c[0]*f;pcol[i*3+1]=c[1]*f;pcol[i*3+2]=c[2]*f}
 pts.geometry.attributes.position.needsUpdate=pts.geometry.attributes.color.needsUpdate=true;
 cam.fov=o.fov||32;cam.position.set(...o.pos);cam.up.set(0,1,0);cam.lookAt(...o.look);cam.updateProjectionMatrix();cam.updateMatrixWorld();R.render(S1,cam)}
export const proj=(x,y,z)=>{const v=V(x,y,z).project(cam);return[(v.x+1)/2*W,(1-v.y)/2*H]};
export function disco(o){disc.rotation.x=o.rot;discMat.emissiveIntensity=o.hot;cam.fov=o.fov||34;cam.position.set(...o.pos);cam.up.set(0,1,0);cam.lookAt(...o.look);cam.updateProjectionMatrix();cam.updateMatrixWorld();R.render(S2,cam)}
