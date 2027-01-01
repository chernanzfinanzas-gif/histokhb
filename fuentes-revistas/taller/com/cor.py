import sys
def cor(f,L):
    s=open(f).read()
    for a,b in L:
        if s.count(a)!=1: print('!!',s.count(a),a[:60]); continue
        s=s.replace(a,b)
    open(f,'w').write(s)
