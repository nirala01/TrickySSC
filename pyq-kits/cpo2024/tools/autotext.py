import json,re,os
WK=os.environ.get('CPOWORK','/home/claude/w')
from collections import defaultdict
LIM=396
def load(s):
    Q=json.load(open(f'{WK}/q{s}.json')); key=open(f'{WK}/key{s}.txt').read(); out={}
    for k,q in Q.items():
        n=int(k); W=q['words']; L=defaultdict(list)
        for w in W: L[(w[0],round(w[7]/3))].append(w)
        ks=sorted(L); M=[]
        for a in ks:                                  # merge rows whose bottoms differ by rounding
            if M and M[-1][0][0]==a[0] and abs(M[-1][1][0][7]-L[a][0][7])<4: M[-1][1].extend(L[a])
            else: M.append([a,list(L[a])])
        rows=[sorted(r[1],key=lambda w:w[2]) for r in M]
        # natural paragraphs
        toks=[]; prev=None
        stem=[]; opts=[]; mode='stem'
        for r in rows:
            if r[0][3]=='Section' and len(r)>1 and r[1][3]==':': continue
            if r[0][3].startswith('SubQuestion') : continue
            if re.fullmatch(r'Q\.\d+',r[0][3]): r=r[1:]
            if not r: continue
            if r[0][3]=='Ans' and r[0][2]<70: mode='opt'; r=r[1:]
            if not r: continue
            if mode=='opt':
                m=re.fullmatch(r'([1-4])\.',r[0][3])
                if m and int(m[1])==len(opts)+1: opts.append(r[1:])
                elif opts: opts[-1]=opts[-1]+r
                else: stem.append(r)
            else: stem.append(r)
        def ser(ws):
            t='';u=False
            for w in ws:
                if w[4] and not u: t+=' <u>'+w[3]
                elif u and not w[4]: t+='</u> '+w[3]
                else: t+=' '+w[3]
                u=w[4]
            if u: t+='</u>'
            return t.strip()
        paras=[]; 
        for i,r in enumerate(stem):
            if i:
                p=stem[i-1]; pe=max(w[2] for w in p)+len(max(p,key=lambda w:w[2])[3])*4.4
                br= pe+len(r[0][3])*4.4+3<LIM
                if br: paras.append(list(r)); continue
                paras[-1]+=r
            else: paras.append(list(r))
        out[n]=dict(en='||'.join(ser(p) for p in paras),o=[ser(o) for o in opts]+['']*(4-len(opts)),ans='ABCD'[int(key[n-1])-1],img=q['imgs'])
    return out
if __name__=='__main__':
    import sys
    A=load(int(sys.argv[1])); a,b=int(sys.argv[2]),int(sys.argv[3])
    for n in range(a,b+1): print(n,A[n]['en'],'##',' / '.join(A[n]['o']),A[n]['ans'])
