import math,random
from base import *
def mats():
    return dict(negro=mat('esmalte','#121a17',.28,0,capa=.9,c2='#1c2824',esc=9),hierro=mat('hierro','#4a4642',.42,1,c2='#6d5a49',esc=26,bump=.15),acero=mat('acero','#b9b9b6',.22,1,c2='#8f8c86',esc=20),goma=mat('goma','#1d1b1a',.82,0,c2='#3a3531',esc=40,bump=.35),cuero=mat('cuero','#5a2f18',.45,0,c2='#7a4526',esc=60,bump=.5),madera=madera('madera','#7a4b26','#4c2c15'),laton=mat('laton','#b58a3c',.3,1,c2='#8a6528'))
def rueda(R,rg,M,n=32,tipo='radios',eje=None,llanta='acero',ancho=.055):
    e=D.objects.new('rueda',None);liga(e)
    if tipo=='carro':
        k=.03;toro(R-.006,[(.006,-.022),(.006,.022),(0,.022),(0,-.022)],M['hierro'],e);toro(R-.03,[(.024,-.02),(.024,.02),(-.02,.016),(-.02,-.016)],M['madera'],e)
        for i in range(n):a=i/n*math.tau;tubo([(.04*math.cos(a),0,.04*math.sin(a)),((R-.05)*math.cos(a),0,(R-.05)*math.sin(a))],.0135,M['madera'],e,r2=.0105)
        cil((0,-.055,0),(0,.055,0),.05,M['madera'],e,bis=.008);cil((0,-.07,0),(0,.07,0),.018,M['hierro'],e)
        for y in(-.05,.05):cil((0,y-.006,0),(0,y+.006,0),.053,M['hierro'],e)
    else:
        toro(R-rg,aro(rg,14),M['goma'],e,120);r=R-2*rg;toro(r,[(.006,-.011),(.006,.011),(-.004,.011),(-.012,.005),(-.012,-.005),(-.004,-.011)],M[llanta],e,120)
        for i in range(n):
            a=i/n*math.tau;y=ancho/2*(1 if i%2 else -1);of=(1 if (i//2)%2 else -1)*(.0 if tipo=='recta' else 1.15);tubo([(.022*math.cos(a+of),y*.9,.022*math.sin(a+of)),((r-.008)*math.cos(a),0,(r-.008)*math.sin(a))],.0013,M['acero'],e)
        cil((0,-ancho/2-.004,0),(0,-ancho/2,0),.027,M['acero'],e);cil((0,ancho/2,0),(0,ancho/2+.004,0),.027,M['acero'],e);cil((0,-ancho/2,0),(0,ancho/2,0),.015,M['acero'],e);cil((0,-ancho/2-.03,0),(0,ancho/2+.03,0),.006,M['hierro'],e)
    return e
def sillin(x,z,M,padre,muelles=1,l=.27,w=.17):
    ve=[];fa=[];n=16;k=14
    for i in range(n+1):
        u=i/n;X=x+.15-u*l;W=(.022+.063*max(0,(u-.3)/.7)**1.25)*w/.17+(.0);Z=z+.012*math.sin(u*3.1)-.012*(1-u)+.018*u*u
        for j in range(k+1):a=(j/k-.5)*2;ve.append((X,W*a,Z-.045*abs(a)**3-(.006 if abs(a)<.1 and .25<u<.8 else 0)))
    for i in range(n):
        for j in range(k):a=i*(k+1)+j;fa.append((a,a+1,a+k+2,a+k+1))
    o=suav(malla('sillin',ve,fa,M['cuero'],padre));s=o.modifiers.new('s','SOLIDIFY');s.thickness=.006;o.modifiers.new('u','SUBSURF').render_levels=1
    for y in(-.022,.022):tubo([(x+.13,y*.4,z-.02),(x+.02,y,z-.055),(x-.1,y*1.6,z-.04)],.0035,M['acero'],padre)
    if muelles:
        for y in(-.045,.045):tubo([(x-.09+.014*math.cos(a),y+.014*math.sin(a),z-.075+.055*a/40) for a in[i*.55 for i in range(74)]],.0028,M['acero'],padre)
    for y in(-.03,.0,.03):cil((x-.118,y,z+.011),(x-.118,y,z+.017),.005,M['laton'],padre,12)
def cadena(A,ra,C,rc,y,M,padre,paso=.021):
    """eslabones alrededor de plato (C,rc) y piñón (A,ra); devuelve los objetos y la función de posición"""
    A,C=V(A),V(C);d=C-A;L=d.length;th=math.atan2(d.z,d.x);b=math.asin((rc-ra)/L);P=[];st=.004
    def arco(c,r,a0,a1):
        n=max(2,int(abs(a1-a0)*r/st));return[(c.x+r*math.cos(a0+(a1-a0)*i/n),c.z+r*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
    P=arco(C,rc,th+math.pi/2+b,th-math.pi/2-b)+arco(A,ra,th-math.pi/2-b,th-math.pi*1.5+b);S=[0]
    Q=P+[P[0]]
    for i in range(len(P)):S.append(S[-1]+math.dist(Q[i],Q[i+1]))
    n=round(S[-1]/paso);T=S[-1]
    def en(s):
        s%=T;import bisect;i=min(len(P)-1,bisect.bisect_right(S,s)-1);f=(s-S[i])/max(1e-9,S[i+1]-S[i]);return Q[i][0]+(Q[i+1][0]-Q[i][0])*f,Q[i][1]+(Q[i+1][1]-Q[i][1])*f
    ob=[]
    for i in range(n):
        e=D.objects.new('esl',D.meshes.get('esl%d'%(i%2)) or _esl(i%2,M,paso));liga(e,padre);ob.append(e)
    def pon(s):
        for i,o in enumerate(ob):
            a=en(s+i*T/n);b2=en(s+(i+1)*T/n);o.location=((a[0]+b2[0])/2,y,(a[1]+b2[1])/2);o.rotation_euler=(0,-math.atan2(b2[1]-a[1],b2[0]-a[0]),0)
    pon(0);return pon
def _esl(k,M,p):
    ve=[];fa=[];y=.0042 if k else .0026
    for sg in(-1,1):
        b=len(ve);pts=[]
        for c,a0 in((p/2,-90),(-p/2,90)):
            for i in range(7):a=math.radians(a0+i*30);pts.append((c+.0062*math.cos(a),.0062*math.sin(a)))
        for t in(0,.0013):ve+= [(x,sg*(y+t),z) for x,z in pts]
        n=len(pts);fa+=[tuple(range(b,b+n)),tuple(range(b+n,b+2*n))]+[(b+i,b+(i+1)%n,b+n+(i+1)%n,b+n+i) for i in range(n)]
    b=len(ve);n=8;ve+=[(p/2+.0035*math.cos(i/n*math.tau),yy,.0035*math.sin(i/n*math.tau)) for yy in(-.006,.006) for i in range(n)];fa+=[(b+i,b+(i+1)%n,b+n+(i+1)%n,b+n+i) for i in range(n)]+[tuple(range(b,b+n)),tuple(range(b+n,b+2*n))]
    m=D.meshes.new('esl%d'%k);m.from_pydata(ve,[],fa);m.materials.append(M['acero'] if k else M['hierro']);return m
def plato(r,n,M,padre,y,brazos=5,m='acero'):
    e=D.objects.new('plato',None);liga(e,padre);pf=[]
    for i in range(n*4):a=i/(n*4)*math.tau;pf.append((a,r+(.004 if i%4 in(1,2) else -.003)))
    ri=r-.016;N=len(pf);ve=[(q*math.cos(a),yy,q*math.sin(a)) for yy in(-.0015,.0015) for a,q in pf]+[(ri*math.cos(a),yy,ri*math.sin(a)) for yy in(-.0015,.0015) for a,q in pf];fa=[]
    for i in range(N):j=(i+1)%N;fa+=[(i,j,N+j,N+i),(i,j,2*N+j,2*N+i),(N+i,N+j,3*N+j,3*N+i),(2*N+i,2*N+j,3*N+j,3*N+i)]
    malla('p',ve,fa,M[m],e)
    for i in range(brazos):a=i/brazos*math.tau;tubo([(.012*math.cos(a),0,.012*math.sin(a)),(ri*math.cos(a),0,ri*math.sin(a))],.0055,M[m],e,r2=.004)
    cil((0,-.004,0),(0,.004,0),.02,M[m],e);return e
def bielas(q,M,padre,y0=.05):
    e=D.objects.new('biela',None);liga(e,padre);P=[]
    for s in(-1,1):
        tubo([(0,s*y0,0),(s*-q*.5,s*(y0+.006),0),(s*-q,s*(y0+.01),0)],.0095,M['acero'],e,r2=.0075);cil((0,s*(y0-.012),0),(0,s*(y0+.012),0),.017,M['acero'],e)
        p=D.objects.new('ped',None);liga(p,e);p.location=(-s*q,s*(y0+.055),0);P.append(p);cil((0,-.05,0),(0,.045,0),.006,M['acero'],p)
        for x in(-.032,.032):caja((x,0,0),(.018,.085,.02),M['goma'],p,.005)
        for yy in(-.045,.045):caja((0,yy,0),(.085,.003,.016),M['acero'],p,.001)
    cil((0,-y0,0),(0,y0,0),.012,M['acero'],e);return e,P
def rover(M):
    """bicicleta de seguridad Rover, 1885"""
    B=D.objects.new('bici',None);liga(B);R,F=V((-.55,0,.36)),V((.62,0,.4));K=V((-.04,0,.3));HT,HB=V((.40,0,1.0)),V((.46,0,.78));S=V((-.2,0,.98));N=M['negro']
    r=rueda(.36,.0095,M,32);r.location=R;r.parent=B;f=rueda(.4,.0095,M,36);f.location=F;f.parent=B
    cl=V((-.2,0,.62))
    tubo([HT,(.15,0,.84),cl],.0135,N,B);tubo([HB,(.2,0,.5),K+V((.02,0,.05))],.0135,N,B);tubo([HT,HB],.018,N,B)
    for y in(-1,1):tubo([cl+V((.02,.012*y,-.005)),(-.38,.043*y,.5),R+V((0,.047*y,0))],.0085,N,B);tubo([K+V((0,.02*y,.02)),(-.3,.045*y,.325),R+V((0,.047*y,0))],.0085,N,B);cil(R+V((0,.045*y,0)),R+V((0,.062*y,0)),.012,M['acero'],B,6)
    tubo([K,cl,S-V((0,0,.12))],.0135,N,B,suave=False);cil(S-V((0,0,.16)),S-V((0,0,.045)),.0105,M['acero'],B);cil(K+V((0,-.036,0)),K+V((0,.036,0)),.026,N,B,bis=.003);cil(cl+V((0,0,.02)),cl+V((0,0,.05)),.019,N,B,bis=.003)
    for a in(HT,HB):cil(a-V((0,0,.012)),a+V((0,0,.012)),.024,M['acero'],B,bis=.003)
    # horquilla y manillar
    for y in(-1,1):tubo([HB+V((.004,.018*y,-.0)),(.5,.034*y,.64),F+V((0,.047*y,0))],.0095,N,B,r2=.0075);cil(F+V((0,.045*y,0)),F+V((0,.062*y,0)),.011,M['acero'],B,6)
    cil(HB+V((.004,-.026,.0)),HB+V((.004,.026,0)),.013,N,B);T=V((.385,0,1.1));cil(HT,T,.0105,M['acero'],B)
    for y in(-1,1):
        tubo([T,(.42,.09*y,1.115),(.40,.2*y,1.12),(.28,.265*y,1.1),(.16,.275*y,1.085)],.0105,M['acero'],B);cil((.24,.273*y,1.094),(.13,.277*y,1.08),.0165,M['cuero'],B,bis=.004);cil((.132,.277*y,1.08),(.124,.277*y,1.079),.0175,M['laton'],B)
    # freno de cuchara
    tubo([(.40,.05,1.1),(.47,.02,1.02),(.5,0,.9),(.555,0,.806)],.0045,M['acero'],B);caja((.565,0,.803),(.07,.026,.006),M['acero'],B,.002,(0,.12,0))
    sillin(-.2,.98,M,B);p=plato(.088,36,M,B,.05);p.location=K+V((0,-.045,0));q=plato(.036,14,M,B,.05,3);q.location=R+V((0,-.045,0));pon=cadena(R,.036,K,.088,-.045,M,B)
    bi,pe=bielas(.16,M,B);bi.location=K
    # guardabarros y farol
    for c,ra,a0,a1 in((R,.385,20,170),(F,.425,55,140)):
        n=24;ve=[];
        for i in range(n+1):
            a=math.radians(a0+(a1-a0)*i/n)
            for j in range(5):w=(j-2)/2;z=ra-.008*w*w;ve.append((c.x+z*math.cos(a),.022*w,c.z+z*math.sin(a)))
        o=suav(malla('gb',ve,[(i*5+j,i*5+j+1,i*5+j+6,i*5+j+5) for i in range(n) for j in range(4)],N,B));s=o.modifiers.new('s','SOLIDIFY');s.thickness=.0015
    for y in(-1,1):tubo([R+V((0,.046*y,0)),R+V((-.36,.02*y,.12))],.0022,M['acero'],B)
    def anda(d,B=B):
        B.location.x=d;r.rotation_euler.y=d/.36;f.rotation_euler.y=d/.4;w=d/.36*.036/.088;p.rotation_euler.y=w;q.rotation_euler.y=d/.36;bi.rotation_euler.y=w;pon(-d/.36*.036)
        for x in pe:x.rotation_euler.y=-w
    return B,anda
def draisiana(M):
    """Laufmaschine de Karl Drais, 1817: sin pedales, dirección en la rueda delantera, apoyabrazos"""
    B=D.objects.new('drais',None);liga(B);R,F=V((-.56,0,.345)),V((.56,0,.345));W,H,L=M['madera'],M['hierro'],M['cuero']
    r=rueda(.345,0,M,14,'carro');r.location=R;r.parent=B;f=rueda(.345,0,M,14,'carro');f.location=F;f.parent=B
    # viga larga y soportes de rueda
    n=18;ve=[];
    for i in range(n+1):
        x=-.68+1.3*i/n;z=.72+.045*math.sin((x+.68)/1.3*math.pi)+.05*max(0,(x-.2)/.42)**2;
        for y,k in((-.032,-1),(.032,-1),(.032,1),(-.032,1)):ve.append((x,y,z+.027*k))
    fa=[(i*4+j,i*4+(j+1)%4,i*4+4+(j+1)%4,i*4+4+j) for i in range(n) for j in range(4)]+[(3,2,1,0),(n*4,n*4+1,n*4+2,n*4+3)];o=malla('viga',ve,fa,W,B);b=o.modifiers.new('b','BEVEL');b.width=.008;b.segments=3
    for y in(-1,1):
        for x in(-.66,-.46):tubo([(x,.045*y,.71),(-.56+(x+.56)*.35,.066*y,.5),(-.56,.066*y,.345)],.013,W,B)
        cil((-.56,.058*y,.345),(-.56,.082*y,.345),.026,H,B)
        for x in(.48,.64):tubo([(x,.05*y,.735),(.56+(x-.56)*.35,.066*y,.52),(.56,.066*y,.345)],.013,W,B)
        cil((.56,.058*y,.345),(.56,.082*y,.345),.026,H,B)
    caja((.56,0,.745),(.22,.13,.035),W,B,.008);cil((.56,0,.70),(.56,0,.86),.018,H,B);caja((-.56,0,.70),(.26,.13,.028),W,B,.006)
    # timón curvo hacia el conductor, con empuñadura
    tubo([(.56,0,.84),(.545,0,.95),(.44,0,1.03),(.34,0,1.04)],.012,H,B);cil((.34,-.24,1.04),(.34,.24,1.04),.015,W,B,bis=.004)
    # apoyabrazos acolchado
    for y in(-1,1):tubo([(.2,.03*y,.75),(.19,.09*y,.86),(.18,.12*y,.93)],.009,H,B)
    caja((.17,0,.95),(.07,.52,.045),L,B,.02)
    # sillín largo acolchado sobre dos tirantes
    for x in(-.24,.0):cil((x,0,.74),(x,0,.82),.012,H,B)
    ve=[];fa=[];n=16;k=12
    for i in range(n+1):
        u=i/n;x=.08-.42*u;w=.05+.055*u
        for j in range(k):a=j/k*math.tau;ve.append((x,w*math.cos(a)*(math.sin(math.pi*min(1,max(.0,u*.96+.02)))**.25),.835+.035*u*u+.03*math.sin(a)*(math.sin(math.pi*(u*.96+.02))**.3)))
    fa=[(i*k+j,i*k+(j+1)%k,i*k+k+(j+1)%k,i*k+k+j) for i in range(n) for j in range(k)]+[tuple(range(k)),tuple(range(n*k,n*k+k))[::-1]];suav(malla('asiento',ve,fa,L,B))
    def anda(d):B.location.x=d;r.rotation_euler.y=f.rotation_euler.y=d/.345
    return B,anda
