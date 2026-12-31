import numpy as np, wave
from numpy.fft import rfft,irfft
sr=44100;D=95;n=sr*D;t=np.arange(n)/sr;rng=np.random.default_rng(3)
def ss(a,b,x):
    x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
def win(a,b,f=1.,g=None):return ss(a,a+f,t)*(1-ss(b-(g or f),b,t))
def band(lo,hi,seed=0,slope=0):
    r=np.random.default_rng(seed).standard_normal(n);F=rfft(r);f=np.fft.rfftfreq(n,1/sr);m=1/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4)*np.maximum(f,20)**slope;y=irfft(F*m,n);return y/np.abs(y).max()
L=np.zeros(n);Rr=np.zeros(n)
def add(y,pan=0,k=1):
    global L,Rr;L+=y*k*np.sqrt((1-pan)/2)*1.2;Rr+=y*k*np.sqrt((1+pan)/2)*1.2
def tone(f,t0,dur,a=1,att=.02,harm=((1,1),),dec=None):
    i0=int(t0*sr);m=min(int(dur*sr),n-i0)
    if m<=0:return np.zeros(n)
    u=np.arange(m)/sr;y=sum(k*np.sin(2*np.pi*f*h*u) *(np.exp(-u*h**.5*(dec or 0))) for h,k in harm)*np.minimum(1,u/att)*np.minimum(1,(dur-u)/.3);z=np.zeros(n);z[i0:i0+m]=y*a;return z
# base grave
for f,p in((36.7,0),(55,-.3),(73.4,.3),(110,-.1)):
    add(np.sin(2*np.pi*f*t+.6*np.sin(.37*t+f))*(.6+.4*np.sin(.21*t+f)),p,.10*(36.7/f)**.3)
add(band(30,130,1),0,.5*1);
# golpes al cambiar de escena
def boom(t0,k=1):
    u=np.maximum(t-t0,0);y=(t>=t0)*np.sin(2*np.pi*(34*u+18*(1-np.exp(-u*7))/7*4))*np.exp(-u*2.1);add(y,0,.62*k)
for q,k in((.4,.5),(6.2,.8),(11,1),(27,1),(33.2,1.1),(39.6,.7),(50.6,.7),(66.2,1.1),(83,.8),(89,1)):boom(q,k)
# metal: campanadas inarmonicas
def metal(t0,f,k,p=0):add(tone(f,t0,5,1,.004,((1,1),(2.76,.6),(5.4,.35),(8.93,.18)),.8),p,k)
metal(1.0,440,.07,.3);metal(33.25,196,.16,.3);metal(33.6,233,.05,.2)
# fuego
fu=band(120,900,5,-.2)*(.75+.25*band(1,9,6)*2)
add(fu,.2,.55*(win(5.5,11.6,2)*.7+win(17,27.4,4,.6)*.9));add(band(300,3500,7,-.3),-.3,.20*win(18,27.4,5,.6))
# motor: silbido que sube
fr=170+620*ss(11,26,t)**1.4;ph=2*np.pi*np.cumsum(fr)/sr
w=sum(np.sin(ph*h+h)*k for h,k in((1,1),(2,.5),(3.01,.35),(5.02,.2)))*(1+.25*np.sin(2*np.pi*11*t))
add(w,-.1,.055*win(11,27.2,3,.4));add(band(250,2200,8),.1,.32*win(12,27.2,6,.4)*ss(11,26,t))
fr2=790*np.where(t<28.6,1,np.maximum(.06,1-ss(28.6,31.2,t)*.94));ph=2*np.pi*np.cumsum(fr2)/sr
add(np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3*ph),0,.07*win(27,32.4,.3,1.5));add(band(200,1600,9),0,.35*win(27,31,.3,2))
# cadena que cruje y se balancea
sw=np.sin(1.7*(t-33.2));add(band(500,1500,10)*np.maximum(0,sw)**6,.4,.10*win(33.5,39.6))
# fluencia: tension que crece, crujidos, rotura
u=ss(40,48.8,t);gl=58+46*u**2;ph=2*np.pi*np.cumsum(gl)/sr
add(np.sign(np.sin(ph))*.3+np.sin(ph*2.02)+np.sin(ph*3.97)*.5,0,.055*win(40,49.0,2,.05)*(.3+u))
for i in range(46):
    q=40.6+8.2*(rng.random()**.55);j=int(q*sr);m=int(.05*sr);y=np.zeros(n);y[j:j+m]=rng.standard_normal(m)*np.exp(-np.arange(m)/sr*110);add(y,rng.uniform(-.6,.6),.05+.16*((q-40)/9)**2)
boom(48.75,1.25);j=int(48.72*sr);m=int(.6*sr);y=np.zeros(n);y[j:j+m]=rng.standard_normal(m)*np.exp(-np.arange(m)/sr*11);add(y,.1,.34);metal(48.75,147,.12)
# cristal: notas de vidrio que pasan de muchas a una
sc=[293.7,329.6,370,440,493.9,587.3,659.3,740,880]
for i in range(64):
    q=51.4+(i/64)**1.0*7.2;dens=1-(q-51.4)/9
    f=sc[rng.integers(len(sc))]*(1 if rng.random()<.5 else 2)
    if rng.random()<dens:add(tone(f,q,2.6,1,.004,((1,1),(2.01,.4),(3.98,.18)),2.2),rng.uniform(-.8,.8),.040)
for q,f in((56.2,293.7),(57.8,440),(59.4,587.3),(61.0,740),(62.6,880),(63.6,1174.7)):add(tone(f,q,4.5,1,.01,((1,1),(2,.45),(3,.15)),1.1),0,.075)
for f,p in((146.8,-.4),(220,.4),(293.7,-.2),(370,.2)):add(np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t+1),p,.034*win(57,66.4,5,1.2))
# fuego contra alabe, y cada defensa lo amansa
c=1-.42*ss(70.8,72.2,t)-.3*ss(73.6,75,t)-.14*ss(76.4,77.6,t)
add(band(90,700,11,-.2),0,.9*win(66.2,83.2,.5,1)*c);add(band(700,6000,12,-.3),.2,.42*win(66.2,83.2,.5,1)*c**2.2)
for q,f in((70.8,440),(73.6,554.4),(76.4,659.3)):
    metal(q,f,.05);add(band(1500,7000,int(q*10)),0,.13*win(q,q+1.5,.12,1.2))
# final
for f,p in((73.4,0),(146.8,-.5),(220,.5),(293.7,-.25),(370,.25),(440,.1),(587.3,-.1)):add(np.sin(2*np.pi*f*t+f)+.35*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t),p,.05*win(80,95,5,4)*(1+.7*ss(88.6,89.2,t)*(1-ss(89.2,93,t))))
metal(89,293.7,.13);metal(89.05,440,.07,.4)
# reverberacion corta por convolucion
ir=int(2.4*sr);e=np.exp(-np.arange(ir)/sr*2.6)
def rev(x,s):
    h=np.random.default_rng(s).standard_normal(ir)*e;N=1<<int(np.ceil(np.log2(n+ir)));y=irfft(rfft(x,N)*rfft(h,N),N)[:n];return y/ (np.abs(y).max()+1e-9)
a,b=rev(L,21),rev(Rr,22);m=max(np.abs(L).max(),np.abs(Rr).max());L=L/m+.30*a;Rr=Rr/m+.30*b
x=np.stack([L,Rr],1);x*=(ss(0,1.2,t)*(1-ss(92.5,94.9,t)))[:,None];x=np.tanh(x/np.abs(x).max()*2.1)*.86
w=wave.open('son.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
for q in range(0,95,5):print(q,round(20*np.log10(np.sqrt((x[q*sr:(q+5)*sr]**2).mean())+1e-9),1),end=' | ')
