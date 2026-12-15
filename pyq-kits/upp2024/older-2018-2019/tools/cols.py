# split each page's words into left/right columns by the widest central gap
import sys,re,html
from collections import defaultdict
src=open(sys.argv[1],encoding='utf8').read()
pages=re.findall(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>',src,re.S)
L=open(sys.argv[2],'w');R=open(sys.argv[3],'w')
for pi,(w,h,body) in enumerate(pages,1):
    w=float(w)
    ws=[(float(a),float(b),float(c),float(d),html.unescape(t)) for a,b,c,d,t in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',body)]
    if not ws: continue
    cov=[0]*int(w+1)
    for a,b,c,d,t in ws:
        for x in range(int(a),int(c)+1): cov[min(x,len(cov)-1)]+=1
    lo,hi=int(w*0.35),int(w*0.65); best=None
    run=None
    for x in range(lo,hi):
        if cov[x]==0:
            run=(run[0],x) if run else (x,x)
            if not best or run[1]-run[0]>best[1]-best[0]: best=run
        else: run=None
    sp=(best[0]+best[1])/2 if best else w/2
    for side,f in ((0,L),(1,R)):
        rows=defaultdict(list)
        for a,b,c,d,t in ws:
            if (a>=sp)==bool(side) and b<float(h)-40: rows[round(b/4)].append((a,t))
        f.write('\n##PAGE %d\n'%pi)
        prev=None
        for k in sorted(rows):
            f.write(' '.join(t for a,t in sorted(rows[k]))+'\n')
