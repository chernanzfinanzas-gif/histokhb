"""Taller de sonido: notas, instrumentos y mezcla, todo sintetizado."""
import numpy as np,wave
sr=44100
class Pista:
    def __init__(s,dur,seed=1):s.D=dur;s.n=int(sr*dur);s.L=np.zeros(s.n);s.R=np.zeros(s.n);s.rL=np.zeros(s.n);s.rR=np.zeros(s.n);s.rng=np.random.default_rng(seed);s.c={}
    def put(s,y,t0,k=1,p=0,rev=.25):
        i=int(t0*sr)
        if i<0:y=y[-i:];i=0
        m=min(len(y),s.n-i)
        if m>0:
            a,b=y[:m]*k*(1-p)**.5,y[:m]*k*(1+p)**.5;s.L[i:i+m]+=a;s.R[i:i+m]+=b;s.rL[i:i+m]+=a*rev;s.rR[i:i+m]+=b*rev
    def f(s,m):return 440*2**((m-69)/12)
    def cache(s,k,fn):
        if k not in s.c:s.c[k]=fn()
        return s.c[k]
    def punteo(s,m,d=1.,bri=.4975):
        def fn():
            N=int(sr/s.f(m));b=s.rng.uniform(-1,1,N);b=(b+np.roll(b,1))/2;o=np.empty(int(d*sr))
            for a in range(0,len(o),N):q=min(N,len(o)-a);o[a:a+q]=b[:q];b=bri*(b+np.roll(b,1))
            return o*np.minimum(1,(len(o)-np.arange(len(o)))/3000)
        return s.cache(('p',m,d,bri),fn)
    def add(s,m,d,harm,att=.05,rel=.15,vib=0,dec=0,det=(0,)):
        def fn():
            u=np.arange(int((d+rel)*sr))/sr;y=0
            for q in det:
                w=2*np.pi*s.f(m+q/100)*u+vib*np.sin(2*np.pi*5.2*u)*np.minimum(1,u*2)
                for h,k in harm:
                    if s.f(m)*h<14000:y=y+k*np.sin(w*h+q+h)*np.exp(-u*dec*h**.5)
            return y/len(det)*np.minimum(1,u/att)*np.clip((d+rel-u)/rel,0,1)
        return s.cache(('a',m,d,str(harm),att,rel,vib,dec,det),fn)
    def acordeon(s,m,d):return s.add(m,d,tuple((h,.55/h**1.05) for h in range(1,12)),.04,.1,0,0,(-7,0,8))
    def cuerda(s,m,d,a=.35):return s.add(m,d,tuple((h,.5/h**1.35) for h in range(1,9)),a,.6,.06,0,(-6,0,5))
    def flauta(s,m,d):return s.add(m,d,((1,1),(2,.22),(3,.07)),.06,.14,.12)
    def metalv(s,m,d):return s.add(m,d,tuple((h,.6/h**.75) for h in range(1,10)),.05,.18,.03)
    def campana(s,m,d=2.5):return s.add(m,d,((1,1),(2.76,.5),(5.4,.25),(8.9,.1)),.004,.3,0,1.6)
    def glock(s,m,d=1.1):return s.add(m,d,((1,1),(3,.3),(5.4,.12)),.003,.2,0,4)
    def piano(s,m,d=1.6):return s.add(m,d,tuple((h,.8/h**1.4) for h in range(1,9)),.004,.25,0,2.0,(-2,2))
    def bajo(s,m,d=.5):return s.add(m,d,((1,1),(2,.3),(3,.08)),.012,.1,0,2.2)
    def bombo(s,k=1):u=np.arange(int(.3*sr))/sr;return np.sin(2*np.pi*(46*u+9*(1-np.exp(-u*30))))*np.exp(-u*12)*k
    def ruido(s,d,lo,hi,seed=0):
        r=np.random.default_rng(seed).standard_normal(int(d*sr));F=np.fft.rfft(r);q=np.fft.rfftfreq(len(r),1/sr);y=np.fft.irfft(F/(1+(lo/np.maximum(q,1))**4)/(1+(q/hi)**4),len(r));return y/np.abs(y).max()
    def escoba(s):return s.cache('esc',lambda:s.ruido(.09,3500,11000,2)*np.exp(-np.arange(int(.09*sr))/sr*42))
    def caja(s):return s.cache('caj',lambda:s.ruido(.2,700,8000,3)*np.exp(-np.arange(int(.2*sr))/sr*24))
    def soplo(s,t0,d,k,lo=400,hi=2500,p=0,pot=.7):y=s.ruido(d,lo,hi,int(t0*7)+1);u=np.linspace(0,1,len(y));s.put(y*np.sin(np.pi*u)**pot,t0,k,p,.1)
    def pop(s,t0,m=84,k=.3):u=np.arange(int(.11*sr))/sr;s.put(np.sin(2*np.pi*(s.f(m)*u*.5+900*u*u))*np.exp(-u*30),t0,k)
    def golpe(s,t0,k=.6,f0=40):u=np.arange(int(1.6*sr))/sr;s.put(np.sin(2*np.pi*(f0*u+3*(1-np.exp(-u*9))))*np.exp(-u*3.2),t0,k,0,.4)
    def guarda(s,ruta,ent=.4,sal=1.6,sala=2.2,viva=.9):
        m=int(sala*sr);e=np.exp(-np.arange(m)/sr*5/sala);N=1<<int(np.ceil(np.log2(s.n+m)));out=[]
        for x,r,q in((s.L,s.rL,5),(s.R,s.rR,6)):
            h=np.random.default_rng(q).standard_normal(m)*e;h/=np.sqrt((h**2).sum());out.append(x+viva*np.fft.irfft(np.fft.rfft(r,N)*np.fft.rfft(h,N),N)[:s.n])
        x=np.stack(out,1);t=np.arange(s.n)/sr;x*=(np.clip(t/ent,0,1)*np.clip((s.D-t)/sal,0,1))[:,None];x/=np.quantile(np.abs(x),.9995);x=np.tanh(x*1.35)*.86
        w=wave.open(ruta,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
        print('dB por 5 s:',*[round(20*np.log10(np.sqrt((x[q*sr:(q+5)*sr]**2).mean())+1e-9)) for q in range(0,int(s.D),5)])
