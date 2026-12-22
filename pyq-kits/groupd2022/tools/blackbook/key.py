# usage: python3 tools/blackbook/key.py WORKDIR N file.pdf  -> WORKDIR/keyN.txt : the ticks, read from the green box of the page (not from the text layer)
import sys,re
try: import fitz
except ImportError:
    import subprocess; subprocess.run('pip install -q --break-system-packages pymupdf',shell=True); import fitz
text={}
for s,f in ((int(sys.argv[2]),sys.argv[3]),):
    doc=fitz.open(f); key={}
    for pg in doc:
        pix=pg.get_pixmap(dpi=100); k=100/72
        W=pg.get_text('words'); cols={}
        items=[]
        for w in W:
            t=w[4]
            if re.fullmatch(r'Q\d+',t) and any(v is not w and abs(v[1]-w[1])<4 and -2<w[0]-v[2]<15 for v in W): continue   # "Q1" inside a stem
            if re.fullmatch(r'Q\d+',t) or re.fullmatch(r'[A-D]\.',t): items.append((0 if w[0]<pg.rect.width/2-20 else 1,w[1],w[0],t,w))
        # assign: for each option letter check background colour just left of it
        qs=[i for i in items if i[3][0]=='Q']
        for c,y,x,t,w in items:
            if t[0]=='Q': continue
            r,g,b=pix.pixel(int((w[0]-4)*k),int((w[1]+w[3])/2*k))
            if g-r>8 and g-b>3:
                q=max((i for i in qs if i[0]==c and i[1]<y),key=lambda i:i[1],default=None)
                key.setdefault(int(q[3][1:]) if q else ('?',y),[]).append(t[0])
    print(s,len(key),[n for n in range(1,101) if len(key.get(n,[]))!=1],[k for k in key if not isinstance(k,int)])
    print(''.join(key.get(n,['?'])[0] for n in range(1,101)))
    open(f'{sys.argv[1]}/key{s}.txt','w').write(''.join(key.get(n,['?'])[0] for n in range(1,101)))
