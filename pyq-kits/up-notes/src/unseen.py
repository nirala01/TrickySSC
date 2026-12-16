"""Unseen-paper test: prints real questions on a topic from papers NOT used to write the chapters.
python3 unseen.py A "Governor|President"      set A: UP Constable 2018-2024 + SSC CGL (test the first draft)
python3 unseen.py B "Governor|President"      set B: SSC GD 2026 (final score, run once, after the fixes)
python3 unseen.py SI "Governor|President"     the 27 SI papers, for writing the chapter (gives the tags)
python3 unseen.py A1 ... / A2 ...             set A split: A1 = UP Constable, A2 = SSC CGL. Use A1 for the draft and A2 for the
                                              final score when set B has fewer than 10 questions on the topic
For Hindi topics write the regex in Hindi. Filter out questions that are not on the topic by reading them."""
import re,glob,html,sys,os
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../..')+'/'
S,K=sys.argv[1],re.compile(sys.argv[2],re.I); st=lambda x:re.sub(r'\s+',' ',re.sub('<.*?>','',html.unescape(x))).strip()
rd=lambda f:open(f,encoding='utf8').read()
n=0
def show(*a):
    global n; n+=1; print('##',*a)
if S in('A','A1','A2'):
    seen=set()
    for f in sorted(glob.glob(R+'pyq/*.html')):
        if (S=='A1' and 'ssc-cgl' in f) or (S=='A2' and 'ssc-cgl' not in f): continue
        if 'up-police-si' in f or 'june-2026' in f: continue
        for a in re.findall(r'<article class="pyq-q">(.*?)</article>',rd(f),re.S):
            q=[st(x) for x in re.findall(r'pyq-qtext">(.*?)</p>',a,re.S)]; o=' / '.join(st(x) for x in re.findall('<li>(.*?)</li>',a,re.S))
            if q and any(K.search(x) for x in q) and q[0] not in seen: seen.add(q[0]); show(os.path.basename(f)[:-5],'|',q[0][:400],'||',o[:300])
    for f in sorted(glob.glob(R+'pyq-kits/upp2024/**/src_*.txt',recursive=True)) if S!='A2' else []:
        for b in re.split(r'\n(?=\[Q\d+\])',rd(f)):
            if K.search(b[:600]) and not any(s[:60] in b for s in seen): show(f.split('/')[-2],'|',st(b)[:500])
elif S=='B':
    for d in sorted(glob.glob(R+'pyq-kits/gd2026/example-*/')):
        c=d+'concepts.py'
        if not os.path.exists(c): continue
        sol='\n'.join(rd(g) for g in sorted(glob.glob(d+'sol_en_*.py')))
        for q,t in re.findall(r'(\d+)\s*:\s*["\'](.*?)["\'](?=,|\s*\})',rd(c).split('CON_HI')[0]):
            if K.search(t):
                m=re.search(r'(?:S\[%s\]\s*=|[LS]\(%s,)(.*?)(?=\nS\[|\nL\(|\nS\(|\Z)'%(q,q),sol,re.S); show(d.split('example-')[1][:-1],'Q'+q,t,'|',st(m[1])[:600] if m else '(solution not found)')
elif S=='SI':
    sys.argv=sys.argv[:1]; from core import IDX
    for k,v in IDX.items():
        if K.search(v[0]+' '+v[1]): show(k,'|',v[0],'|',v[1])
print(n,'found')
