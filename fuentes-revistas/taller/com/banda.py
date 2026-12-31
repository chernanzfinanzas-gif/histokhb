"""banda(P,ESC): música por escenas. ESC=[(dur, 'acordes', modo, melodía|None, voz)]; modos: calma, arpegio, marcha, hielo, tension, fin"""
from musica import *
A={'Dm':(50,57,62,65,69),'Bb':(46,58,62,65,70),'F':(53,57,60,65,69),'C':(48,55,60,64,67),'Gm':(43,58,62,67,70),'A':(45,57,61,64,69),'D':(50,57,62,66,69),'G':(43,59,62,67,71),'Em':(52,59,64,67,71),'Am':(45,57,60,64,69),'E':(52,56,59,64,68),'Bm':(47,59,62,66,71),'Fm':(41,56,60,65,68)}
def banda(P,ESC,b=.62):
    t0=0
    for i,(d,ac,modo,mel,voz) in enumerate(ESC):
        ac=ac.split();s=d/len(ac)
        for j,c in enumerate(ac):
            t=t0+j*s;a=A[c];q={'tension':.045,'hielo':.05}.get(modo,.055)
            for z,m in enumerate(a):P.put(P.cuerda(m,round(s+.5,2),.7),max(0,t-.2),q,(z-2)*.25,.6)
            P.put(P.bajo(a[0]-12 if a[0]>47 else a[0],3.),t,.20)
            if modo=='arpegio':
                n=max(4,round(s/.31))
                for k in range(n):P.put(P.punteo(a[1+[0,1,2,3,2,1,2,3][k%8]]+12*(k//8%2),1.2),t+k*s/n,.13,.35*(-1)**k,.6)
            if modo=='marcha':
                n=max(4,round(s/.46))
                for k in range(n):
                    P.put(P.bombo(),t+k*s/n,.26 if k%2==0 else .13)
                    P.put(P.punteo(a[1+k%4],.5),t+k*s/n,.10,.3*(-1)**k,.3)
            if modo=='hielo':
                n=max(3,round(s/.7))
                for k in range(n):P.put(P.glock(a[1+(k*3)%4]+24,1.2),t+k*s/n,.045,.6*(-1)**k,.9)
            if modo=='tension':
                n=max(2,round(s/1.1))
                for k in range(n):P.put(P.bombo(),t+k*s/n,.22);P.put(P.bombo(),t+k*s/n+.22,.10)
            if modo=='fin':
                for k,m in enumerate(a):P.put(P.punteo(m+12,2.6),t+k*.09,.12,0,.7)
        if mel:
            t=t0+.7
            for m,k in mel:
                if t+k*b>t0+d:break
                if m:
                    y=getattr(P,voz)(m,k*b*.95) if voz in('flauta','acordeon') else P.cuerda(m,k*b+.15,.06) if voz=='violin' else getattr(P,voz)(m,1.4+k*.2)
                    P.put(y,t,dict(flauta=.10,acordeon=.08,violin=.10,piano=.15,punteo=.18,glock=.07)[voz],-.1,.7)
                t+=k*b
        if i:P.golpe(t0,.36,38)
        t0+=d
    return t0
