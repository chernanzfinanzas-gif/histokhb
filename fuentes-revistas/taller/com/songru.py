"""cancioncillas para las películas de Ammo: cancion(P,D,acordes,melodias,bpm,...)"""
from musica import *
def cancion(P,D,ac,mel,bpm=116,lento=(),voz=('punteo','flauta'),oct=0,k=1.0):
    """ac: [(bajo,(a,b,c))...]; mel: una lista de 8 corcheas por compás; lento: tramos (desde,hasta,ac2,mel2) sin percusión"""
    b=60/bpm;n=int(D/(4*b))
    for q in range(n):
        t=q*4*b;L=next((x for x in lento if x[0]<=t<x[1]),None);A=(L[2] if L else ac)[q%len(L[2] if L else ac)];M=(L[3] if L else mel);bj=A[0]
        while bj>45:bj-=12
        if q==n-1:
            for m in(A[0],*A[1],A[0]+24):P.put(P.punteo(m,2.6),t,.16*k)
            P.put(P.glock(A[0]+36,2),t,.12*k);break
        P.put(P.bajo(bj),t,.3*k);P.put(P.bajo(bj+7),t+2*b,.22*k)
        for h in(1,3):
            for j,m in enumerate(A[1]):P.put(P.punteo(m,.4),t+h*b+j*.01,(.06 if L else .1)*k,.3)
        if not L:
            for h in range(8):P.put(P.escoba(),t+h*b/2,(.09 if h%2 else .05)*k,-.4)
            P.put(P.bombo(),t,.25*k);P.put(P.bombo(),t+2*b,.2*k)
        if q:
            v=voz[(q//4)%2] if not L else voz[0]
            for h,m in enumerate(M[q%len(M)]):
                if m:
                    y=P.punteo(m+oct,.6) if v=='punteo' else P.piano(m+oct,.8) if v=='piano' else P.acordeon(m+oct,b*.5) if v=='acordeon' else P.flauta(m+oct,b*.48)
                    P.put(y,t+h*b/2,dict(punteo=.15,piano=.13,acordeon=.08,flauta=.09)[v]*(.8 if L else 1)*k,-.15)
def pops(P,L):
    for t in L:P.pop(t)
