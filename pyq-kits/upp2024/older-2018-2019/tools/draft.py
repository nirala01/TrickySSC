# pair en/hi column text into draft src blocks
import re,sys
def blocks(f):
    t=open(f).read()
    t=re.sub(r'(?m)^##PAGE.*$|^.*SET-B01.*$|^\s*\d+\s*$|^रुरुच्.*$|^\s*UP Police.*$','',t)
    parts=re.split(r'(?m)^\s*Q(\d+)\s+',t)
    d={}
    for i in range(1,len(parts),2):
        d[int(parts[i])]=parts[i+1]
    return d
def split(b):
    b=re.sub(r'\s+',' ',b).strip()
    m=re.split(r'\(([A-D])\)\s*',b)
    stem=m[0].strip(); opts={}
    for i in range(1,len(m),2): opts[m[i]]=m[i+1].strip()
    return stem,opts
E=blocks(sys.argv[1]); Hh=blocks(sys.argv[2]); lo,hi=int(sys.argv[3]),int(sys.argv[4])
for n in range(lo,hi+1):
    es,eo=split(E.get(n,'')); hs,ho=split(Hh.get(n,''))
    print('[Q%d]'%n); print('EN: '+es); print('HI: '+hs)
    for k in 'ABCD': print('%s: %s | %s'%(k,eo.get(k,''),ho.get(k,'')))
    print('ANS: ?')
