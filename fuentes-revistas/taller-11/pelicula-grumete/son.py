import numpy as np,wave
sr=44100;D=79.0;n=int(sr*D);L=np.zeros(n);R=np.zeros(n);rng=np.random.default_rng(1)
def put(y,t0,k=1,p=0):
    i=int(t0*sr);m=min(len(y),n-i)
    if m>0:L[i:i+m]+=y[:m]*k*(1-p)**.5;R[i:i+m]+=y[:m]*k*(1+p)**.5
f=lambda m:440*2**((m-69)/12)
def pl(m,d=.9): # punteo tipo ukelele (Karplus)
    N=int(sr/f(m));b=rng.uniform(-1,1,N);b=(b+np.roll(b,1))/2;o=np.empty(int(d*sr))
    for a in range(0,len(o),N):
        s=min(N,len(o)-a);o[a:a+s]=b[:s];b=.4975*(b+np.roll(b,1))
    return o*np.minimum(1,(len(o)-np.arange(len(o)))/2000)
def gl(m,d=1.1):u=np.arange(int(d*sr))/sr;w=2*np.pi*f(m)*u;return(np.sin(w)+.35*np.sin(3*w)*np.exp(-u*8)+.15*np.sin(5.4*w)*np.exp(-u*14))*np.exp(-u*4.5)
def ba(m,d=.42):u=np.arange(int(d*sr))/sr;w=2*np.pi*f(m)*u;return(np.sin(w)+.3*np.sin(2*w))*np.exp(-u*4)*np.minimum(1,u*200)
def ruido(d,lo,hi,s):
    r=np.random.default_rng(s).standard_normal(int(d*sr));F=np.fft.rfft(r);q=np.fft.rfftfreq(len(r),1/sr);y=np.fft.irfft(F/(1+(lo/np.maximum(q,1))**4)/(1+(q/hi)**4),len(r));return y/np.abs(y).max()
def bombo():u=np.arange(int(.22*sr))/sr;return np.sin(2*np.pi*(48*u+9*(1-np.exp(-u*30))))*np.exp(-u*15)
sh=ruido(.07,4000,12000,2)*np.exp(-np.arange(int(.07*sr))/sr*60)
bpm=112;b=60/bpm;ac=[(48,[60,64,67,72]),(43,[59,62,67,71]),(45,[60,64,69,72]),(41,[60,65,69,72])]
mel=[76,None,79,76,72,None,74,76, 74,None,71,74,79,None,None,None, 76,None,72,76,81,None,79,76, 77,76,74,None,72,None,None,None]
c={ (m):pl(m) for _,a in ac for m in a}
nb=int(D/b/4)
for q in range(nb):
    t0=q*4*b;ba0,a=ac[q%4];fin=q>=nb-1
    put(ba(ba0),t0,.30);put(ba(ba0+7),t0+2*b,.24)
    if fin:
        for m in a:put(c[m],t0,.22)
        break
    for e,v in((0,.8),(1,1),(1.5,.55),(2,.8),(2.5,.5),(3,1),(3.5,.55)):
        for z,m in enumerate(a):put(c[m],t0+e*b+z*.011,.105*v,.25)
    if q>1:
        for e in range(4):put(sh,t0+(e+.5)*b,.10,-.3)
        put(bombo(),t0,.30);put(bombo(),t0+2*b,.24)
    if q%8>=2 or q<2:
        for e in range(8):
            m=mel[(q%4)*8+e]
            if m:put(gl(m+12*(q%8>5)),t0+e*b/2,.085,-.2)
def popy(t0,m=84):u=np.arange(int(.11*sr))/sr;put(np.sin(2*np.pi*(f(m)*u*.5+900*u*u))*np.exp(-u*30),t0,.30)
for q in(.9,4.6,9.7,12.4,15.8,19.2,22.6,26,31.4,34.5,39.9,43,46.1,49.1,52.1,56.5,60,64.5,72.2):popy(q)
def soplo(t0,d,k,lo=400,hi=2500):y=ruido(d,lo,hi,int(t0*7));u=np.linspace(0,1,len(y));put(y*np.sin(np.pi*u)**.7,t0,k)
soplo(4.5,4.3,.26);soplo(12.4,3.2,.18);soplo(19.2,11.5,.20,90,900);soplo(26,5,.30);soplo(34.1,2.8,.42,700,5000);soplo(43,12,.15,90,800);soplo(49.1,3,.16,1500,7000)
for i,q in enumerate(np.linspace(58.3,65.5,26)):put(gl(72+[0,2,4,7,9][i%5]+12*(i//13),.5),q,.07,rng.uniform(-.6,.6))
for i,m in enumerate((72,76,79,84,88,91)):put(gl(m,1.6),68.3+i*.09,.14);put(gl(m,1.6),72.2+i*.07,.10)
x=np.stack([L,R],1);u=np.arange(n)/sr;x*=(np.minimum(1,u/.05)*np.minimum(1,(D-u)/1.2))[:,None];x=np.tanh(x/np.abs(x).max()*1.9)*.85
w=wave.open('son.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((x*32767).astype('<i2').tobytes())
print([round(20*np.log10(np.sqrt((x[int(q*sr):int((q+8)*sr)]**2).mean())),1) for q in range(0,72,8)])
