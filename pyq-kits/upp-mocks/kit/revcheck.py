#!/usr/bin/env python3
"""Find 'the same fact asked the other way round' between a chapter and every other paper,
which dedup.py does not see (e.g. one paper asks "Who invented dynamite?", another "Alfred Nobel invented what?").
Prints pairs to read by eye; replace the chapter question when it is really the same fact.

  python3 kit/revcheck.py KEY      (from pyq-kits/upp-mocks; KEY = chapters/KEY)
Reads the bank, kit/index/mocks.jsonl, kit/index/si-mocks.jsonl and any kit/index/ext/*.jsonl
(other private stores, e.g. Group D and Station Master mocks.jsonl; private, not in the repo)."""
import json,gzip,re,sys,os,glob
sys.path.insert(0,'kit'); import dedup
KEY=sys.argv[1]
def norm(x): return re.sub(r'\s+',' ',re.sub(r'[^\w ]',' ',(x or '').lower())).strip()
STOP={'the','of','and','in','day','india','world','national','international','award','awards','prize','year','which','observed','every'}
def words(x): return {w for w in norm(x).split() if len(w)>3 and w not in STOP}
def ans(r): return (r.get('a') or '').split('|')[0]
recs=[]
for f in ['kit/index/mocks.jsonl','kit/index/si-mocks.jsonl']+sorted(glob.glob('kit/index/ext/*.jsonl')):
    if os.path.exists(f): recs+=[json.loads(l) for l in open(f,encoding='utf-8') if l.strip()]
recs+=[json.loads(l) for l in gzip.open('kit/index/bank.jsonl.gz','rt',encoding='utf-8')]
others=[r for r in recs if not r['id'].startswith('ch-'+KEY+' ')]
mine=dedup.src_records(f'chapters/{KEY}', 'ch-'+KEY)
O=[(r,norm(r['t']),norm(ans(r)),words(r['t'])) for r in others]
n=0
for m in mine:
    a=norm(ans(m)); s=norm(m['t']); ws=words(m['t'])
    if len(a)<4 or a in STOP: continue
    for r,t,ra,rw in O:
        j=len(ws & rw)/max(1,len(ws))
        both = a in t and len(ra)>=4 and ra not in STOP and ra in s
        opt = a in t and any(len(o)>=4 and norm(o)!=a and norm(o) in s for o in r.get('o',[]))
        theirs = len(ra)>=4 and ra not in STOP and ra in s and j>=0.34
        if both or opt or (a in t and j>=0.34) or theirs:
            n+=1; print(m['id'],'|',m['t'][:100],'=>',ans(m)[:30]); print('    ',f'{j:.2f}',r['id'],'|',r['t'][:140],'=>',(ans(r) or '/'.join(r.get('o',[])))[:50])
print('flags:',n)
