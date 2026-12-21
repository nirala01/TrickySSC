# usage: python3 tools/blackbook/ext.py WORKDIR N file.pdf  -> WORKDIR/enN.json (English stem and options of every question, read box by box)
import re,json,warnings
warnings.filterwarnings('ignore')
import pymupdf as fitz
def join(ws):
    lines=[]
    for w in sorted(ws,key=lambda w:(w[1]+w[3])/2):
        yc=(w[1]+w[3])/2
        if lines and yc-lines[-1][0]<5: lines[-1][1].append(w)
        else: lines.append([yc,[w]])
    return re.sub(r'\s+',' ',' '.join(x[4] for l in lines for x in sorted(l[1],key=lambda w:w[0]))).strip()
import sys
for s,f in ((int(sys.argv[2]),sys.argv[3]),):
    doc=fitz.open(f); out={}
    for pg in doc:
        W=pg.rect.width
        ws=[w for w in pg.get_text('words') if w[4] not in ('✓','Blackbook')]
        R=[d['rect'] for d in pg.get_drawings()]
        R=[r for r in R if r.width>W*0.3 and r.height>12 and r.height<pg.rect.height*0.9 and r.width<W*0.96]
        inn=lambda w,r:r.x0-1<=(w[0]+w[2])/2<=r.x1+1 and r.y0-1<=(w[1]+w[3])/2<=r.y1+1
        for q in [w for w in ws if re.fullmatch(r'Q\d+',w[4]) and not any(v is not w and abs(v[1]-w[1])<4 and -2<w[0]-v[2]<15 for v in ws)]:   # not a "Q1" inside a stem (Q1 2026-27)
            c=min((r for r in R if inn(q,r) and r.height>60),key=lambda r:r.get_area())
            cw=[w for w in ws if inn(w,c) and w[1]>q[1]+6]
            d={};used=set()
            for L in [w for w in cw if re.fullmatch(r'[A-D]\.',w[4])]:
                rr=[r for r in R if inn(L,r) and r.get_area()<c.get_area()*0.6]
                if not rr: continue
                r=min(rr,key=lambda r:r.get_area())
                if L[0]-r.x0>14: continue
                a=[w for w in cw if inn(w,r)]; used|={id(w) for w in a}
                d[L[4][0]]=join([w for w in a if w is not L])
            d['EN']=join([w for w in cw if id(w) not in used])
            out[int(q[4][1:])]=d
    json.dump(out,open(f'{sys.argv[1]}/en{s}.json','w'),ensure_ascii=False)
    print('SET',s,len(out))
    for n in sorted(out):
        o=out[n]; bad=[k for k in ('EN','A','B','C','D') if not o.get(k)]
        print(n,o['EN'],'|',' / '.join(o.get(k,'') for k in 'ABCD'),'  <<<EMPTY '+str(bad) if bad else '')
