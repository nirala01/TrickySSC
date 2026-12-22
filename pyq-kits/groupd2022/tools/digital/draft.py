import json,re,sys,difflib
from fmt import merge,DEV,fixk,CLEAN
def bad(t): return 5*t.count('«')+5*t.count('□')+sum(2 for w in t.split() if re.search('[०-९॥]',w))
def clean(t):
    t=re.sub(r'^\S{1,4} (?=i+\) )','',t); t=re.sub(r'\(\s*॥\s*\(','(',t); t=re.sub(r'\s*॥\s*',' ',t); t=t.replace('कया','क्या').replace('ﬁ','fi').replace('ﬂ','fl').replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('््','्').replace('|','।')
    t=re.sub(r'^[©O0०७2°]+ (?=\S*[ऀ-ॿ])','',t)
    t=re.sub(r'\s*\(?(Correct Answer|Chosen option|20786 Answer)\)?','',t); t=re.sub(r'\s+',' ',t).strip(); return re.sub(r' (?=[।,?])','',t) if DEV.search(t) else t
import csv,functools,difflib as dl
@functools.lru_cache(None)
def hl(s,pg):
    S=250/72; ol={}
    for w in csv.DictReader(open(f'pg/{s}/p{pg:02d}h.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE):
        if w['level']=='5' and w['text'].strip(): ol.setdefault((w['block_num'],w['par_num'],w['line_num']),[]).append((int(w['left']),(int(w['top'])+int(w['height'])/2)/S,w['text']))
    return [(sorted(x[1] for x in v)[len(v)//2],[x[2] for x in sorted(v)]) for v in ol.values()]
def unflag(m,s,pg,y):
    if '«' not in m: return m
    c=[l for l in hl(s,pg) if abs(l[0]-y)<4]
    if not c: return m
    h=[w for l in c for w in l[1]]; M=m.split(); sm=dl.SequenceMatcher(None,[x.strip('।,?') for x in M],[x.strip('।,?') for x in h],autojunk=False)
    for op,a,b,e,f in sm.get_opcodes():
        if op=='replace' and b-a==f-e:
            for i in range(b-a):
                if '«' in M[a+i] and DEV.search(h[e+i]): M[a+i]=h[e+i]
    r=' '.join(M)
    if '«' in r and len(M)==1 and len([w for w in h if DEV.search(w)])==1: r=[w for w in h if DEV.search(w)][0]
    return r
def vis(rows,s):
    out=vis0(rows,s)
    for v in out:
        if 'im' not in v: v['m']=re.sub(r'(^| )के(लिए|तहत|लेखक|तीन|बारे|दौरान|साथ|बाद|रूप|अनुसार|द्वारा|बीच|आधार|लिये)',r'\1के \2',clean(unflag(v['m'],s,v['pg'],v['y'])))
    return out
def vis0(rows,s):
    out=[]
    for pg,y,x,t,o in rows:
        if t.startswith('<IMG'): out.append({'im':t,'x':x,'pg':pg,'y':y}); continue
        t0=re.sub(r'\s*(Marks?|M|Mark|Ma)?:? ?[\d.]*\s*$','',t) if re.search(r'Marks?:? ?[\d.]*\s*$',t) else t
        lab=re.match(r'^\(([A-E])\)\s?',t0)
        g='\x00' in t0 or (DEV.search(t0) and s not in CLEAN) or (not re.search('[A-Za-z0-9]',re.sub(r'^\([A-E]\)|\(Correct Answer\)|\(Chosen option\)','',t0)) and o and DEV.search(o))
        prev=next((v for v in reversed(out) if 'im' not in v),None)
        if prev and prev['pg']==pg and o and prev['o']==o and abs(prev['y']-y)<14 and not (lab and prev['lab']):
            prev['raw']+=' '+t0
            if 'Correct Answer' in t0: prev['key']=True
            if len(t0)>len(prev['t']) or (lab and not prev['lab']): 
                prev['t']=t0; prev['m']=mk(t0,o,g,lab)
                if lab: prev['lab']=lab.group(1); prev['x']=x
            continue
        if not o and prev and prev['pg']==pg and abs(prev['y']-y)<6 and not lab and not re.search(r'[\w]',t0): continue
        out.append({'pg':pg,'y':y,'x':x,'t':t0,'o':o,'raw':t0,'lab':lab.group(1) if lab else None,'key':'Correct Answer' in t0,'m':mk(t0,o,g,lab)})
    return out
def mk(t,o,g,lab):
    b=re.sub(r'^\([A-E]\)\s*','',t)
    b=re.sub(r'\((Correct Answer|Chosen option)\)','',b)
    if g and o:
        oo=re.sub(r'\((Correct Answer|Chosen option|20786 Answer)\)','',o); 
        if lab: oo=re.sub(r'^\(?\S{0,4}\)?\s*[©O0०2°७]?\s+(?=\S)','',oo)
        b=merge(b.strip(),oo.strip())
    return clean(fixk(b.replace('\x00','□')))
def load(s):
    rows=json.load(open(f'{s}.json'));qs=[];sec=-1;cur=None
    for r in rows:
        r[3]=re.sub(r'\(\s*C\s*h\s*o\s*s\s*e[^)]*\)','(Chosen option)',re.sub(r'\(\s*C\s*o\s*r\s*r\s*e\s*c\s*t[^)]*\)','(Correct Answer)',r[3])); pg,y,x,t,o=r
        if re.match(r'^(GENERAL HINDI|BASIC LAW|NUMERICAL AND|MENTAL APT)',t) and ' - ' in t: sec+=1; continue
        m=re.match(r'^Question No\.(\d+)',t)
        if m: cur={'n':sec*40+int(m.group(1)),'x':x,'R':[],'pg':pg,'y':y}; qs.append(cur); continue
        if cur is None or re.match(r'^(Marks?:?.*|Boo\w*|M|B|Mark?|Bookm\w*|REASONING.*)$',t) : continue
        if not t.strip('\x00 ') and not(o and DEV.search(o)): continue
        cur['R'].append(r)
    import collections
    lx=collections.Counter(round(r[2],1) for r in rows if re.match(r'^\([A-D]\)',r[3])).most_common(1)[0][0]; sx=min(lx-1,lx)
    res={};pas=''
    for q in qs:
        V=vis(q['R'],s); st=[];op={};key=None;c=None;post=[]
        V=[v for i,v in enumerate(V) if 'im' in v or not (v['x']>lx+8 and any('im' not in w and w['lab'] and abs(w['x']-lx)<.25 and 0<w['y']-v['y']<9 and w['pg']==v['pg'] for w in V[i+1:i+3]) and bad(v['m'])+1 and not any('im' not in w and w['lab'] for w in V[:i]) )]
        for v in V:
            if 'im' in v:
                (op[c] if c and len(op)==4 and len(op[c])<99 and not post else op[c] if c else st).append(v) if not post else post.append(v); continue
            if not post and v['lab'] and v['lab']!='E' and abs(v['x']-lx)<.45 and v['lab']=='ABCD'[len(op)] if len(op)<4 else False: c=v['lab'];op[c]=[]
            if c=='D' and (post or (not v['lab'] and v['x']<lx+3) or 'Case Study' in v['raw']): post.append(v); continue
            if c: 
                if v['key']: key=c
                if v['m']: op[c].append(v)
            else: st.append(v)
        res[q['n']]={'st':st,'op':op,'key':key,'pas':pas,'pg':q['pg'],'y':q['y']}
        if post:
            m=re.search(r'Case Study - (\d+) to (\d+)',post[0]['raw']); b=(q['n'])//40*40
            pas={'rng':(b+int(m.group(1)),b+int(m.group(2))) if m else None,'v':post[1:] if m else post}
            res[q['n']]['post']=pas
        elif pas and pas['rng'] and q['n']>=pas['rng'][1]: pas=''
    return res
def T(v): return f"<I{v['im'].split()[1]}:{v['im'].split()[2]} {v['im'].split()[-2]}>" if 'im' in v else v['m']
def half(L):
    n=len(L)//2
    if len(L)>=2 and len(L)%2==0 and difflib.SequenceMatcher(None,' '.join(L[:n]),' '.join(L[n:])).ratio()>.6:
        a,b=' '.join(L[:n]),' '.join(L[n:]); return b if bad(b)<bad(a) else a
    return ' '.join(L)
def spl(V):
    L=[T(v) for v in V if not('im' not in v and not v['m'])]; i=next((k for k,x in enumerate(L) if DEV.search(x)),len(L))
    return L[:i],L[i:]
def q2(n,r):
    if n<=40: en=[];hi=[half([T(v) for v in r['st']])]
    else: en,hi=spl(r['st'])
    o={}
    for k,V in r['op'].items():
        L=[T(v) for v in V if T(v)]
        if n<=40: L=[min(L[:2],key=bad)] if L else ['']
        else:
            if len(L)>2 and len(L)%2==0: h=len(L)//2; L=[' '.join(L[:h]),' '.join(L[h:])]
            L=list(dict.fromkeys(L))
        o[k]=L
    return en,hi,o
if __name__=='__main__':
    s,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); D=load(s); md=sys.argv[4] if len(sys.argv)>4 else ''
    assert len(D)==160
    for n in range(a,b+1):
        en,hi,o=q2(n,D[n])
        if md=='en' and en: 
            o={k:[x for x in v if not(DEV.search(x) and len(v)>1)] for k,v in o.items()}; hi=[]
        print(f"[{n}]",' / '.join(en),('## ' if en and hi else '')+' / '.join(hi)); print('  '+'; '.join(f'{k}) '+' | '.join(v) for k,v in o.items()),'=>',D[n]['key'])
        if 'post' in D[n]:
            e,h=spl(D[n]['post']['v']); print('  PASSAGE',D[n]['post']['rng'],' / '.join(e) if n>40 else half(h),'' if md=='en' or n<=40 else '## '+' / '.join(h))
