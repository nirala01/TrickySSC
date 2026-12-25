# compile a compact authoring file into the kit's src_*.txt / sol_*.txt
import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from autotext import load
from hindi_common import *
LAT=re.compile(r'[A-Za-z]{2,}')
def nomath(t): return re.sub(r'\\\(.*?\\\)','',t)
def tr(t,W=WORD):
    parts=re.split(r'(\\\(.*?\\\))',t)
    for i in range(0,len(parts),2):
        for a,b in W: parts[i]=re.sub(a,b,parts[i])
    t=''.join(parts)
    return re.sub(r'\.$','।',t)
def units(t):
    parts=re.split(r'(\\\(.*?\\\))',t)
    for i in range(0,len(parts),2):
        for a,b in UNIT[:17]: parts[i]=re.sub(a,b,parts[i])
    return ''.join(parts)
def pure(t):    # no real lower-case English word left
    t=nomath(t)
    return not re.search(r"[a-z]{2,}",re.sub(r'(?<![A-Za-z])(sin|cos|tan|cot|sec|cosec|LCM|xyz?|yz|zx|abc?|bc|ca)(?![A-Za-z])','',t))
def cap(t): return t[0].upper()+t[1:] if t else t
def clean(t):
    t=re.sub(r'([.,;!?]+)</u>',r'</u>\1',t); t=re.sub(r'\bcm2\b','cm²',t); t=re.sub(r'\bcm3\b','cm³',t); t=re.sub(r'₹\s+(\d)',r'₹\1',t)
    t=re.sub(r'\bcm2\s*,','cm²,',t); return re.sub(r'\s+',' ',t).strip()
def quotes(t): return re.sub(r"(?<![A-Za-z])'([A-Za-z0-9 +×÷−–-]{1,30}?)'(?![A-Za-z])",r'‘\1’',t)
def normopt(t):
    m=re.fullmatch(r'(Only|Neither|Both) ([Cc])onclusions? (.*?)\.?',t); return f"{m[1]} conclusion{'s' if m[1]=='Both' else ''} {re.sub('follows?$','follow' if m[1]=='Both' else 'follows',m[3])}" if m else t
def common(p):
    for c in C:
        m=re.fullmatch(c[0],p)
        if m: return (m.expand(c[2]) if len(c)>2 else p),(c[1](m) if callable(c[1]) else m.expand(c[1]))
def run(s,setdir,files):
    A=load(s); D={}
    for f in files:
        for m in re.finditer(r'^\[Q(\d+)\] ?([^\n]*)\n(.*?)(?=^\[Q\d+\]|\Z)',open(f,encoding='utf-8').read(),re.S|re.M):
            assert int(m[1]) not in D,m[1]
            D[int(m[1])]=(m[2].strip(),[l.strip() for l in m[3].split('\n') if l.strip()])
    SRC={k:[] for k in 'abcd'}; SOL={k:[] for k in 'abcd'}; bad=[]
    for n in sorted(D):
        meta,ls=D[n]; a=A[n]; k='abcd'[(n-1)//50]; sec='RGME'[(n-1)//50]; d={}
        body=[]
        for l in ls:
            m=re.match(r'(E|H|O|K|F1|F4|P):(?: (.*))?$',l)
            m2=re.match(r'([a-d])= (.*)$',l)     # option override
            if m and not body: d[m[1]]=m[2] or '1'
            elif m2 and not body: d[m2[1]]=m2[2]
            else: body.append(l)
        en=d.get('E') or a['en']
        en=quotes(en) if n<=50 else en
        en=re.sub(r'(series)([?.]) (?=\S)',r'\1\2||',en) if n<=50 else en
        en=re.sub(r"(code language, .*?\.)\|\|(How will)",r'\1 \2',en) if n<=50 else en
        en=re.sub(r' (Statements:|Conclusions:)',r'||\1',en) if n<=50 else en
        ps=[clean(p) for p in en.split('||') if p.strip()]
        hs=d.get('H','').split('||') if d.get('H') else []
        E2,H2=[],[]
        for p in ps:
            c=common(p)
            if c: E2.append(c[0]); H2.append(c[1]); continue
            E2.append(p)
            if sec=='E': continue
            if pure(p) or re.fullmatch(r'\d+[.)-] ?[A-Z][a-z]+',p): H2.append(p)
            elif hs: H2.append(units(hs.pop(0)))
            else: bad.append((n,'no Hindi for: '+p[:60]))
        if hs: bad.append((n,'Hindi left over',hs))
        tag='[FIGURE-BASED] ' if 'F1' in d else ''
        o=['(figure %d)'%i for i in (1,2,3,4)] if 'F4' in d else [clean(d.get('abcd'[i],a['o'][i])) for i in range(4)]
        if n<=50: o=[normopt(quotes(x)) for x in o]
        if any(not x for x in o): bad.append((n,'empty option',o))
        out=[f'[Q{n}]','EN: '+tag+'||'.join(E2)]
        if sec!='E':
            out.append('HI: '+tag+'||'.join(H2))
            if 'O' in d:
                oh=[x.strip() for x in d['O'].split('~')]; assert len(oh)==4,(n,oh)
            elif 'F4' in d: oh=o
            else:
                oh=[OPT.get(x) or tr(x,UNIT) for x in o]
                for x in oh:
                    if re.search(r'[a-z]{3,}',nomath(x)): bad.append((n,'option not in Hindi: '+x))
            for i in range(4): out.append(f"{'ABCD'[i]}: "+(o[i] if o[i]==oh[i] else f'{o[i]} | {oh[i]}'))
        else:
            for i in range(4): out.append(f"{'ABCD'[i]}: {o[i]}")
        out.append('ANS: '+d.get('K',a['ans'])); 
        ch,df,con=[x.strip() for x in meta.split(';',2)]; df={'e':'easy','m':'moderate','h':'hard'}[df]
        out.append(f"META: {sec};{ {'R':'reason','G':'ga','M':'quant','E':'eng'}[sec]}.{ch};{df};{con}")
        SRC[k].append('\n'.join(out))
        so=[f'[Q{n}]']
        for l in body:
            if sec=='E': so.append(l); continue
            if ' ¦ ' in l: so.append(l); continue
            m=re.match(r'S (.*)$',l)
            if m:
                if m[1] in S: so.append(l if S[m[1]]==m[1] else f'S {m[1]} ¦ {S[m[1]]}')
                elif pure(m[1]) : so.append(l)
                else: bad.append((n,'step title: '+m[1]))
                continue
            pre=''
            m=re.match(r'([-FT]) (.*)$',l)
            if m: pre,l=m[1]+' ',m[2]
            h=tr(l)
            if re.search(r'[a-z]{2,}',re.sub(r'(?<![A-Za-z])(sin|cos|tan|cot|sec|cosec|xyz?|yz|zx|abc?|bc|ca)(?![A-Za-z])','',nomath(h))): bad.append((n,'not bilingual: '+l[:70]))
            so.append(pre+(l if h==l and not re.search(r'[A-Za-z]{3,}',nomath(l)) else f'{l} ¦ {h}'))
        SOL[k].append('\n'.join(so))
    os.makedirs(setdir,exist_ok=True)
    for k in 'abcd':
        if SRC[k]:
            open(f'{setdir}/src_{k}.txt','w',encoding='utf-8').write('\n\n'.join(SRC[k])+'\n'); open(f'{setdir}/sol_{k}.txt','w',encoding='utf-8').write('\n\n'.join(SOL[k])+'\n')
    for b in bad: print(b)
    print('done',len(D),'problems',len(bad))
if __name__=='__main__':
    s=int(sys.argv[1]); run(s,sys.argv[2],sys.argv[3:])
