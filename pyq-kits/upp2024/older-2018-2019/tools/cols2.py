import sys,re,subprocess
from collections import Counter
pdf=sys.argv[1]; n=int(sys.argv[2])
L=open(sys.argv[3],'w');R=open(sys.argv[4],'w')
for p in range(1,n+1):
    t=subprocess.run(['pdftotext','-f',str(p),'-l',str(p),'-layout',pdf,'-'],capture_output=True,text=True).stdout
    lines=t.split('\n')
    c=Counter()
    for ln in lines:
        for m in re.finditer(r'(?<=\s)Q\d+\b',ln):
            if m.start()>25: c[m.start()]+=1
    if c: sp=c.most_common(1)[0][0]
    else:
        c2=Counter(m.start() for ln in lines for m in re.finditer(r'(?<=\s\s)\([A-D]\)',ln) if m.start()>25)
        sp=c2.most_common(1)[0][0] if c2 else 10**6
    L.write('\n##PAGE %d\n'%p); R.write('\n##PAGE %d\n'%p)
    for ln in lines:
        cut=sp
        # move cut left to a space boundary if a word straddles
        while 0<cut<len(ln) and ln[cut-1]!=' ' and cut>sp-8: cut-=1
        L.write(ln[:cut].rstrip()+'\n'); R.write(ln[cut:].strip()+'\n')
