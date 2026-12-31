from son import *
rng=np.random.default_rng(6)
def frase(P,t0,b,notas,ins,k,p=0,o=0,rev=.45):
    t=t0
    for m,d in notas:
        if m:P.put(ins(m+o,d*b*.95),t,k,p,rev)
        t+=d*b
def cama(P,t0,t1,ac,k=.05):
    n=len(ac);d=(t1-t0)/n
    for i,A in enumerate(ac):
        for m in A:P.put(P.cuerda(m,d+.5,.6),t0+i*d,k,rng.uniform(-.4,.4),.6)
def amb(P,a,z,lo,hi,k,sem=1,f=.9):
    d=z-a;y=P.ruido(d,lo,hi,sem);v=np.linspace(0,d,len(y));P.put(y*np.clip(v/f,0,1)*np.clip((d-v)/f,0,1),a,k,0,.1)
def grave(P,a,z,f0,k):
    n=int((z-a)*sr);v=np.arange(n)/sr;d=z-a;y=(np.sin(2*np.pi*f0*v+2*np.sin(v*.9))+.5*np.sin(2*np.pi*f0*1.5*v))*np.clip(v/2,0,1)*np.clip((d-v)/1.2,0,1);P.put(y,a,k,0,.2)
