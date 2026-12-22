# usage: python3 tools/digital/comp.py 2021/sN notes.txt -> writes src_*.txt and sol_*.txt from 2021/sN/draft.json + the notes file
# notes file: [n] chapter;difficulty;concept (add ' FO' for figure options), optional overrides !EN !HI !H !A-!D !K(key) !PE !PH !P(passage), then solution lines;
#   Q81-160 lines start with a step code from TT (g n f p c d e k x a w r i y q o 1 2 3); '@name args' calls a template of tm.py, which solves the sum and is compared with the key
import sys,re,os,shutil,json
from draft import load,q2,T,spl,DEV,half
from tm import TM
import tm2
TT={'g':'Given ¦ दिया है','n':'Rule ¦ नियम','f':'Formula ¦ सूत्र','p':'Put the values ¦ मान रखें','c':'Calculate ¦ गणना करें','d':'Next step ¦ अगला चरण','e':'Solve ¦ हल करें','k':'Check ¦ जाँच','x':'Other options ¦ अन्य विकल्प','a':'Answer ¦ उत्तर','w':'What is asked ¦ क्या पूछा है','r':'Read the figure ¦ चित्र पढ़ें','i':'Key fact ¦ मुख्य तथ्य','y':'Why ¦ कारण','q':'Exam fact ¦ परीक्षा तथ्य','o':'Draw it ¦ चित्र बनाएँ','1':'First part ¦ पहला भाग','2':'Second part ¦ दूसरा भाग','3':'Third part ¦ तीसरा भाग'}
OPA={'A':'If only argument 1 is strong | यदि केवल तर्क 1 प्रबल है','B':'If only argument 2 is strong | यदि केवल तर्क 2 प्रबल है','C':'If either 1 or 2 is strong | यदि या तो 1 या 2 प्रबल है','D':'If neither 1 nor 2 is strong | यदि न तो 1 न ही 2 प्रबल है','E':'If both 1 and 2 are strong | यदि 1 और 2 दोनों प्रबल हैं'}
OPC={'A':'Only conclusion i follows | केवल निष्कर्ष i अनुसरण करता है','B':'Only conclusion ii follows | केवल निष्कर्ष ii अनुसरण करता है','C':'Either i or ii follows | या तो i या ii अनुसरण करता है','D':'Neither i nor ii follows | न तो i न ही ii अनुसरण करता है','E':'Both i and ii follow | i और ii दोनों अनुसरण करते हैं'}
OPS={'A':OPC['A'],'B':OPC['B'],'C':OPC['D'],'D':OPC['E'],'E':OPC['C']}
OPP={'A':'The statement is definitely true | कथन निश्चित रूप से सही है','B':'The statement is probably true | कथन संभवतः सही है','C':'The statement cannot be determined | कथन निर्धारित नहीं किया जा सकता है','D':'The statement is definitely false | कथन निश्चित रूप से गलत है'}
IN={'arg':('A statement is followed by two arguments numbered 1 and 2. Decide which argument is strong and which is weak.','एक कथन के बाद 1 और 2 से संख्यांकित दो तर्क दिए गए हैं। तय कीजिए कि कौन-सा तर्क प्रबल है और कौन-सा दुर्बल।'),
'conc':('A statement is followed by two conclusions numbered i and ii. Take everything in the statement as true and decide which conclusion logically follows beyond a reasonable doubt.','एक कथन के बाद i और ii से संख्यांकित दो निष्कर्ष दिए गए हैं। कथन की पूरी सूचना को सत्य मानते हुए तय कीजिए कि कौन-सा निष्कर्ष तार्किक रूप से निश्चित अनुसरण करता है।'),
'syl':('Take the given statements to be true even if they seem to be at variance from commonly known facts, and decide which of the conclusions logically follows.','दिए गए कथनों को सत्य मानिए, भले ही वे सामान्य ज्ञात तथ्यों से भिन्न लगें, और तय कीजिए कि कौन-सा निष्कर्ष तार्किक रूप से अनुसरण करता है।'),
'pas':('Read the passage carefully and judge the statement based on the passage.','गद्यांश को ध्यान से पढ़िए और उसके आधार पर कथन का आकलन कीजिए।'),
'ineq':('The relationship between different elements is shown in the statement, followed by two conclusions. Choose the correct option.','कथन में विभिन्न तत्वों के बीच संबंध दर्शाया गया है, जिसके बाद दो निष्कर्ष दिए गए हैं। सही विकल्प चुनिए।')}
def join(L,mx):
    r=''
    for i,x in enumerate(L):
        if not r: r=x
        elif len(L[i-1])>mx*.74 and not re.match(r'^(i+\)|\d\.|Statement|Conclusion|कथन|निष्कर्ष)',x): r+=' '+x
        else: r+='||'+x
    return r
def kind(t):
    if 'two arguments' in t: return 'arg'
    if 'a passage is given' in t: return 'pas'
    if 'relationship between different elements' in t: return 'ineq'
    if 'followed by two conclusions numbered' in t: return 'conc'
def cut(L,keys,ends):
    i=next((k for k,x in enumerate(L) if re.match(keys,x)),0); j=next((k for k,x in enumerate(L) if k>i and re.match(ends,x)),len(L)); return L[i:j]
def nodollar(l,hi=False):
    # a pair of $ signs turns into maths on the site: A$B -> A&B, $5200 -> 5200 dollars
    l=re.sub(r'\$\s?(\d[\d,.]*\d)',r'\1 '+('डॉलर' if hi else 'dollars'),l).replace('In $','In dollars').replace('$ में','डॉलर में')
    return re.sub(r'(?<=[A-Z])\$(?=[A-Z])','&',l)
def post(E,H):
    m=re.match(r'A dice is numbered from 1 to 6\. Which number is opposite to (\d)',E)
    if m: return f'एक पासा 1 से 6 तक संख्यांकित है। कौन सी संख्या {m[1]} के विपरीत है?'
    r=re.findall(r'\d+(?:\s?:\s?\d+)+',E)
    if r and len(re.findall(r'«[^»]*:[^»]*»',H))==1: H=re.sub(r'«[^»]*:[^»]*»',r[0],H)
    H=re.sub(r'«?\*»?','*',H); H=re.sub(r'(?<![A-Z,] )\b([A-Z]) ([A-Z]) (?=का |की |के |को |में |से |ने |द्वारा)',r'\1 और \2 ',H)
    H=re.sub(r'प्रश्न[- ]?चि[ऀ-ॿ]{0,4}"?(?=[ ,।()]|$)','प्रश्न-चिह्न',H); H=re.sub(r'(कौन)[- ]?(सा|सी|से)(?=[क-ह]{2})',r'\1-\2 ',H)
    H=re.sub(r'(^| )के(लाभ|तहत|लिए|बाद|साथ|लोगो)(?= |$)',r'\1के \2',H); H=re.sub(r'(^| )के के ',r'\1के ',H)
    return H.replace('चिह्"ों','चिह्नों').replace('केतिगुने','के तिगुने').replace('ग्रैंडसदर','ग्रैंडमदर').replace('माँ ँ','माँ ')
# short forms: chapter h. q. r. g. l. ; difficulty e m h ; Hindi notes without A-D/T letters and GK notes without '- ' / 'F ' / 'T ' get them by position
def short(m):
    p=m.split(';',2); z={'h.':'hindi.','q.':'quant.','r.':'reason.','g.':'ga.','l.':'law.','a.':'apt.'}; p[0]=p[0].strip()
    if p[0][:2] in z: p[0]=z[p[0][:2]]+p[0][2:]
    p[1]={'e':'easy','m':'moderate','h':'hard'}.get(p[1].strip(),p[1]); return ';'.join(p)
def auto(n,L):
    if n<=40 and len(L)==5 and not any(re.match('[A-DT] ',l) for l in L): return [k+' '+l for k,l in zip('ABCDT',L)]
    if 40<n<=80 and not any(l.startswith('- ') for l in L): assert len(L)==8,(n,len(L)); return [k+' '+l for k,l in zip('-----FFT',L)]
    if n>80 and L and not L[-1].startswith(('T ','@')): L[-1]='T '+L[-1]
    return L
def build(s,out):
    D={int(k):v for k,v in json.load(open(out+'/draft.json',encoding='utf-8')).items()}; A={}
    for m in re.finditer(r'^\[(\d+)\]\s*(.*?)\n(.*?)(?=^\[\d+\]|\Z)',open(s,encoding='utf-8').read(),re.S|re.M): 
        assert int(m[1]) not in A,m[1]; A[int(m[1])]=(m[2],[l.rstrip() for l in m[3].split('\n') if l.strip()])
    mf=out+'/missing.txt'; skip={int(x) for x in open(mf).read().split()} if os.path.exists(mf) else set(); miss=[n for n in range(1,161) if n not in A and n not in skip]
    if miss: print('missing',miss)
    en_mx=max(len(x) for n in D if n>40 for x in q2(n,D[n])[0]); hi_mx=max(len(x) for n in D if n>40 for x in q2(n,D[n])[1])
    src={k:'' for k in 'abcd'};sol=dict(src);pasA=None;kp=[];warn=[]
    os.makedirs(out,exist_ok=True)
    for n in range(1,161):
        if n not in A: continue
        meta,ls=A[n]; r=D[n]; en,hi,o=q2(n,r); key=r['key']; f='abcd'[(n-1)//40]; ov={}
        body=[];rep=[]
        for l in ls:
            m=re.match(r'^!(EN|HI|ES|HS|H|A|B|C|D|K|PE|PH|P)(?= |$)\s?(.*)$',l)
            if l.startswith('!R '): rep.append(l[3:].split(' => '))
            elif m: ov[m[1]]=m[2]
            elif l.startswith('@@'):
                a=l[2:].split(); x=tm2.qtext(a[0],a[1:]); ov.setdefault('EN',x[0]); ov.setdefault('HI',x[1]); body.append(l[1:])
            else: body.append(l)
        if 'K' in ov: key=ov['K']
        body=auto(n,body); meta=short(meta)
        O={k:list(v) for k,v in o.items()}
        fs=any('<I' in x for x in en+hi); en=[x for x in en if '<I' not in x]; hi=[x for x in hi if '<I' not in x]
        fo=any('<I' in x for v in O.values() for x in v) or 'FO' in meta
        E=join(en,en_mx);H=join(hi,hi_mx)
        for z in set(re.findall(r'\d{2,}',E)): H=re.sub(r'(?<!\d )(?<!\d)'+' ?'.join(z)+r'(?! ?\d)',z,H)
        K=kind(E) if n>40 else None
        ps=r['pas'] if r['pas'] and r['pas']['rng'] and r['pas']['rng'][0]<=n<=r['pas']['rng'][1] else None
        if ps:
            pe,ph=spl(ps['v']); pim=any('<I' in x for x in pe+ph); pe=[x for x in pe if '<I' not in x]; ph=[x for x in ph if '<I' not in x]
            if n<=40:
                if n==r['pas']['rng'][0]: pasA=ov.get('P') or half(ph)
                H=ov.get('H',H); ov['H']=(pasA if n==ps['rng'][0] else '@PASSAGE')+'||'+H
            elif any('two conclusions' in x for x in pe): K='syl'
            else:
                if n==ps['rng'][0]: pasE=ov.get('PE') or join(pe,en_mx); pasH=ov.get('PH') or join(ph,hi_mx)
                E=pasE+'||'+E;H=pasH+'||'+H; fs=fs or pim
        if K:
            st=r'^Statements?\b' if K!='pas' else r'^(?!In this|given pass).*'; ends=r'^(Choose|Give|Only|निम्न|निम्|उत्तर दी|नीचे दिए गए वि)'
            if K in('arg','conc','ineq','syl'): e=cut(en,r'^Statements?\b',ends); h=cut(hi,r'^कथन',ends)
            else: 
                e=cut(en,r'^\s*(?!In this question|given passage|based)',r'^Choose'); h=cut(hi,r'^(?!इस प्रश्न)',r'^(निम्नलिखित|नीचे)')
                if e and e[0].startswith('In this'): e=e[1:]
            E=IN[K][0]+'||'+(ov.get('ES') or join(e,en_mx));H=IN[K][1]+'||'+(ov.get('HS') or join(h,hi_mx))
            M={'arg':OPA,'conc':OPC,'ineq':OPC,'syl':OPS,'pas':OPP}[K]
            O={k:[M[v[0].strip()[:1]]] for k,v in O.items()}
        if fo: O={k:[f'(figure {i+1})'] for i,k in enumerate('ABCD')}
        def mathy(x): return x
        op={k:ov.get(k) or (' | '.join(v[:2]) if len(v)>1 and v[0]!=v[1] else v[0]) for k,v in O.items()}
        E=ov.get('EN',E);H=ov.get('HI',H)
        if n>40: H=post(E,H)
        for a,z in rep:
            assert a in H or a in E or a in ov.get('H','') or any(a in v for v in op.values()),(n,a)
            H=H.replace(a,z);E=E.replace(a,z);ov['H']=ov['H'].replace(a,z) if 'H' in ov else H;op={k:v.replace(a,z) for k,v in op.items()}
        if fs or fo: E='[FIGURE-BASED] '+E;H='[FIGURE-BASED] '+H
        t=f'[Q{n}]\n'
        if n<=40: t+=f"H: {ov.get('H',H)}\n"
        else:
            E=nodollar(E); H=nodollar(H,True); t+=f'EN: {E}\nHI: {H}\n'
            a=sorted(re.findall(r'\d+',E.split('||')[-1])); b=sorted(re.findall(r'\d+',H.split('||')[-1]))
            if a!=b and 'HI' not in ov and not K: warn.append((n,'num',E[-90:],H[-90:]))
        for k in 'ABCD':
            v=op[k]; t+=f'{k}: {v}\n'
            if n>40 and 'HI' and ' | ' in v:
                x,y=v.split(' | ',1)
                if re.findall(r'\d+',x)!=re.findall(r'\d+',y): warn.append((n,k,v))
            if n>40 and ' | ' not in v and re.search('[a-z]{4}',v) and '(figure' not in v: warn.append((n,k,'no hindi',v))
            if re.search('[«□]',v): warn.append((n,k,v))
        if re.search('[«□]',t): warn.append((n,'flag'))
        if n>40 and re.search(r'(?<![A-Z,] )\b[A-Z] [A-Z] (का|की|के|को|में|से|ने)|[॥१-९]|को को|\(\s*\(',H): warn.append((n,'hi?',H[:400]))
        meta=meta.replace(' FO','')
        t+=f"ANS: {key}\nMETA: {'HGNR'[(n-1)//40]};{meta}\n"; src[f]+=t
        if key!=r['key']: kp.append((n,r['key'],key))
        S=f'[Q{n}]\n'
        for l in body:
            if l.startswith('@'):
                a=l[1:].split(None,1); res,tl=TM[a[0]](*(a[1].split() if len(a)>1 else [])); body_=tl
                if res is not None:
                    v=re.sub('[^0-9.]','',op[key].split('|')[0].split('(')[0]); ok=False
                    try: ok=abs(float(v)-float(res))<max(.011,abs(float(res))*1e-6)
                    except Exception: ok=str(res) in op[key]
                    if not ok: warn.append((n,'TEMPLATE',a,res,'key',key,op[key]))
            else: body_=[l]
            for l2 in body_:
                l2=re.sub(r'\\ne(?![a-zA-Z])',r'\\neq',l2); l2=re.sub(r'\$([^$]+)\$',r'\\( \1 \\)',l2)
                m=re.match(r'^([a-z123]) (.*)$',l2)
                if n>80 and m and m[1] in TT and re.match(r'^[STF-] ',m[2]): l2=m[1]+' Here '+m[2]; m=re.match(r'^(.) (.*)$',l2)  # a body line must not start like a marker
                if n>80 and m and m[1] in TT: S+=f'S {TT[m[1]]}\n{m[2]}\n'
                else: S+=l2+'\n'
        sol[f]+=S
    for k in src:
        open(f'{out}/src_{k}.txt','w',encoding='utf-8').write(src[k]); open(f'{out}/sol_{k}.txt','w',encoding='utf-8').write(sol[k])
    print('key changes vs board',kp); [print(w) for w in warn]
if __name__=='__main__': build(sys.argv[2],sys.argv[1])
