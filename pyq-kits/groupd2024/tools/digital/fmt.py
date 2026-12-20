import json,re,sys,os
DEV=re.compile('[ऀ-ॿ]')
def simtok(p,o):
    if p==o: return 2
    pd=DEV.search(p) or '\x00' in p; od=DEV.search(o)
    if not pd: return 1.2 if not od else -0.6
    if not od: return 0.1
    q=[c for c in p if c!='\x00' and c.strip()]; it=iter(o); k=sum(1 for c in q if c in o)
    return k/max(len(q),1)+ (0.3 if abs(len(p)-len(o))<3 else 0)-0.3
def dg(p,o):
    P=re.findall(r'[\d.,]*\d',p); Q=re.findall(r'[\d.,०-९]*[\d०-९]',o)
    if P==Q or not (P or Q): return o
    if len(P)==len(Q):
        it=iter(P); return re.sub(r'[\d.,०-९]*[\d०-९]',lambda m:next(it),o)
    if len(P)==1 and not Q and p.startswith(P[0]): return P[0]+o
    if Q and not P: return re.sub('[०-९0-9]','',o) or o
    return o
def merge(p,o):
    P=p.split();O=o.split();n,m=len(P),len(O)
    D=[[0]*(m+1) for _ in range(n+1)];B=[[None]*(m+1) for _ in range(n+1)]
    for i in range(n+1):
        for j in range(m+1):
            if i==j==0: continue
            c=[]
            if i and j: c.append((D[i-1][j-1]+simtok(P[i-1],O[j-1]),'m'))
            if i: c.append((D[i-1][j]-0.25,'p'))
            if j: c.append((D[i][j-1]-0.25,'o'))
            D[i][j],B[i][j]=max(c)
    i,j=n,m;r=[]
    while i or j:
        b=B[i][j]
        if b=='m':
            p1,o1=P[i-1],O[j-1]; r.append(dg(p1,o1) if (DEV.search(p1) or '\x00' in p1) and DEV.search(o1) else p1.replace('\x00','') if not (DEV.search(p1) or '\x00' in p1) else (p1.replace('\x00','') if re.search('[A-Za-z0-9]',p1) else '«'+o1+'»')); i-=1;j-=1
        elif b=='p':
            p1=P[i-1]
            if not(DEV.search(p1) or '\x00' in p1): r.append(p1)
            i-=1
        else:
            if (DEV.search(O[j-1]) and not re.search('[०-९0-9]',O[j-1])) or O[j-1] in '।-–': r.append(O[j-1])
            j-=1
    return ' '.join(r[::-1])
CLEAN={'s2','s4','s10'}
def ok(s,t): return '\x00' not in t
def fixk(t):
    t=re.sub('[​-‏-]','',t)
    t=re.sub(r'(क|फ) ([ुूृेैं्])',r'\1\2',t); t=re.sub(r'(कु|कृ|कें|के|फु|फ्|पृ|कू|कै|फू|फे|फ़े) (?=(?:ल|छ|ति|ष|षि|त|द्र|द्री|रल|ंद्र))',r'\1',t)
    return re.sub(r'\s+',' ',t).strip()
NOISE=re.compile(r'^(Marks?:?.*|Boo\w*|M|B|Mark|Bookma|Bookmark|\d* ?Bookmark)$')
def load(s):
    rows=json.load(open(f'{s}.json')); qs=[];sec=-1;cur=None
    for pg,y,x,t,o in rows:
        t=re.sub(r'\s*Marks: ?[\d.]*\s*$','',t)
        if re.match(r'^(GENERAL HINDI|BASIC LAW|NUMERICAL AND|MENTAL APT)',t) and ' - ' in t and x<45: sec+=1; continue
        m=re.match(r'^Question No\.(\d+)',t)
        if m:
            cur={'n':sec*40+int(m.group(1)),'L':[],'pg':pg,'y':y}; qs.append(cur); continue
        if cur is None or NOISE.match(t) or not t.strip('\x00 '): 
            if cur is not None and (not t.strip('\x00 ')) and o and DEV.search(o): pass
            else: continue
        cur['L'].append([pg,y,x,t,o])
    for q in qs:
        out=[]
        for pg,y,x,t,o in q['L']:
            g='\x00' in t or (DEV.search(t) and s not in CLEAN)
            if g or (DEV.search(o or '') and not DEV.search(t) and not re.search('[A-Za-z0-9]{2}',t)):
                tt=merge(t,re.sub(r'^\(\S*\s*[©O02°]?\s*','',o) if (o and re.match(r'^\([A-D]\)',t)) else (o or '')) if o else t
                if re.match(r'^\([A-D]\)',t) and not re.match(r'^\([A-D]\)',tt): tt=t[:3]+' '+tt
            else: tt=t
            tt=fixk(tt.replace('\x00','□')) if g or s in CLEAN else tt
            # duplicated overlay lines
            if out and out[-1][0]==pg and abs(out[-1][1]-y)<14 and o and out[-1][4]==o and not t.startswith('(') and not t.startswith('<IMG'):
                if len(tt)>len(out[-1][3]): out[-1][3]=tt
                continue
            out.append([pg,y,x,tt,o])
        q['T']=[(r[3]) for r in out]; q['X']=out
    return qs
def parse(q):
    st=[];op={};key=None;cur=None
    for t in q['T']:
        m=re.match(r'^\(([A-D])\)\s*(.*)$',t)
        if m and (m.group(1)=='ABCD'[len(op)] if len(op)<4 else False):
            cur=m.group(1); v=m.group(2)
            if 'Correct Answer' in v: key=cur
            op[cur]=[re.sub(r'\((Correct Answer|Chosen option|20786 Answer)\)','',v).strip()]
        elif cur: 
            if 'Correct Answer' in t: key=cur; t=t.replace('(Correct Answer)','')
            t=t.replace('(Chosen option)','').strip()
            if t: op[cur].append(t)
        else:
            st.append(t)
    return st,op,key
if __name__=='__main__':
    s,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); md=sys.argv[4] if len(sys.argv)>4 else ''
    for q in load(s):
        if not a<=q['n']<=b: continue
        st,op,k=parse(q)
        if q['n']<=40:
            S=[]
            for l in st:
                if l not in S: S.append(l)
        else: S=st
        if md=='en': S=[l for l in S if not DEV.search(l)] if q['n']>40 else S
        def o1(v): 
            v=list(dict.fromkeys(v)); 
            return ' | '.join(v)
        print(f"[{q['n']}]",' / '.join(S)); print('   '+'; '.join(f'{L}) {o1(v)}' for L,v in op.items()),'=>',k)
