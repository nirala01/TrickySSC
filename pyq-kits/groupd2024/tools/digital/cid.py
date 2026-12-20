# usage: python3 tools/digital/cid.py 2021/sN -> decodes "(cid:nnn)" glyph codes left in draft.json (Hindi lines glued to their OCR copy) and removes the double text
import json,re,sys,glob,collections
M={425:'ग्घ',352:'हु',517:'त्त',349:'रू',681:'व्य',304:'\x01',389:'क्त',544:'द्ध',694:'श्ल',700:'ष्ट',336:'ें',554:'द्व',369:'भ्र',574:'न्द्र',330:'\x02',366:'प्र',354:'क्र',457:'च्य',368:'व्र',373:'श्र',400:'क्य',303:'\x01',464:'ज्ज्व',529:'त्य',339:'ैं',523:'त्प',586:'न्य',552:'द्य',452:'च्च',596:'प्प',698:'ष्क',401:'क्ल',830:'स्',348:'रु',361:'त्र',429:'ग्ध',692:'श्य',649:'म्ह',538:'थ्य',705:'ष्म',616:'ब्द',344:'ों\x02',580:'न्न',738:'स्व',334:'ी\x02',624:'ब्ल',503:'ण्ड',741:'ह्न',686:'श्च',635:'म्न',590:'न्ह',868:'',407:'क्ष',353:'हू',357:'घ्र',549:'द्भ',466:'ज्ञ',453:'च्छ',810:'प्ड',690:'श्न',733:'स्म',475:'ज्य',492:'ठ्य',665:'ल्प',721:'स्त',363:'द्र',421:'ख्य',695:'श्व',483:'ञ्ज',564:'न्ट',703:'ष्ठ',720:'स्ट',643:'म्म',540:'द्ग',817:'म्',600:'प्ल',766:'क्स',356:'ग्र',728:'स्न',332:'्र',476:'ज्व',735:'स्य',674:'ल्व',437:'ग्म'}
CL='(?:[क-हक़-य़]़?(?:्[क-हक़-य़]़?)*)'
def dec(t):
    t=re.sub(r'\(cid:(\d+)\)',lambda m:M.get(int(m[1]),m[0]),t)
    t=t.replace('ि','\x01'); t=re.sub('\x01('+CL+')',r'\1ि',t).replace('\x01','ि')
    return re.sub('('+CL+'[ा-ौंँृ]*)\x02',r'र्\1',t).replace('\x02','र्')
def vocab():
    V=collections.Counter()
    for f in glob.glob('20*/s*/src_*.txt')+glob.glob('20*/s*/sol_*.txt')+glob.glob('2021/s*/draft.json'):
        V.update(w for w in re.findall('[ऀ-ॿ]+',re.sub(r'\S*\(cid\S*','',open(f,encoding='utf-8').read())) )
    return V
def seg(s,V):
    import math
    out=[]
    for p in re.findall(r'[ऀ-ॣ]+|[^ऀ-ॣ]+',s):
        if not re.match('[ऀ-ॣ]',p): out.append(p); continue
        n=len(p); B=[(0,0)]+[(1e9,0)]*n
        for i in range(1,n+1):
            for j in range(max(0,i-18),i):
                w=p[j:i]
                if re.match('[ऀ-ः़-्]',w) or (i<n and re.match('[ँ-ः़-्]',p[i])): continue
                c=14-math.log(V[w]+1) if V[w]>(1 if len(w)>2 else 8) else 14+6*len(w)
                if B[j][0]+c<B[i][0]: B[i]=(B[j][0]+c,j)
        r=[];i=n
        while i: r.append(p[B[i][1]:i]); i=B[i][1]
        out.append(' '.join(r[::-1]))
    return ' '.join(out)
key=lambda w:re.sub(r'[^ऀ-ॿA-Za-z0-9]','',w)
def fix(t,V):
    if '(cid' not in t: return t
    W=t.split(); out=[]; i=0
    while i<len(W):
        if '(cid' not in W[i]: out.append(W[i]); i+=1; continue
        S=seg(dec(W[i]),V).split(); S=[x for x in S if x]; rest=W[i+1:]; ks=[key(x) for x in S if key(x)]
        # words already present just before / after (the OCR copy): keep only what the copy lost
        import difflib
        R=lambda x,y:difflib.SequenceMatcher(None,x,y,autojunk=False).ratio()
        def best(P,N):  # how many first words of P are the last words of N (best match, longer one on a tie)
            c=[(0,0)]
            for k in range(1,len(P)+1):
                x=''.join(map(key,P[:k]))
                if not x: continue
                r=max([R(x,''.join(map(key,N[-q:]))) for q in range(1,min(len(N),k+4)+1)],default=0)
                if r>(.8 if len(x)>5 else .99): c.append((r+.002*len(x),k))
            return max(c)[1]
        k=best(S,out[-25:]); S=S[k:]
        rv=lambda L:[x[::-1] for x in L[::-1]]
        k=best(rv(S),rv(rest[:25])); S=S[:len(S)-k] if k else S
        out+=S; i+=1
    return ' '.join(out)
if __name__=='__main__':
    p=sys.argv[1]+'/draft.json'; D=json.load(open(p,encoding='utf-8')); V=vocab()
    def w(x):
        if isinstance(x,dict):
            if 'm' in x and '(cid' in x['m']: a=x['m']; x['m']=fix(a,V); print(a,'\n   =>',x['m'])
            for v in x.values(): w(v)
        elif isinstance(x,list): [w(v) for v in x]
    w(D); json.dump(D,open(p,'w',encoding='utf-8'),ensure_ascii=False)
