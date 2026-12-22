# Adda247 copy of an official RRB response sheet (every question and option is a picture): reads the ticks and makes reading sheets.
# usage: python3 tools/adda/read.py <file.pdf> <set_dir> <work_dir>  (pip install pymupdf pillow numpy)
#   -> <set_dir>/key.txt (100 letters from the green ticks), <work_dir>/sheets/*.png (two columns, watermark removed; read them all), <work_dir>/raw/<set>_<q>_<k>.png (pictures wider than 60 pt, for zooming and cropping)
import pymupdf as fitz,re,sys,os,json,numpy as np
from PIL import Image,ImageDraw
Z=2.0
def trim(c,gap=5):
    A=np.array(c.convert('L'));ink=(A<200).sum(1)>0
    rows=[];run=9
    for r,k in enumerate(ink):
        if k: run=0;rows.append(r)
        else:
            run+=1
            if run<=gap: rows.append(r)
    return Image.fromarray(np.array(c)[rows]) if rows else c.crop((0,0,c.width,4))
def width(c):
    A=np.array(c.convert('L'));w=np.where((A<200).any(0))[0]; return int(w[-1])+1 if len(w) else 1
def openpdf(f):   # an A4 copy with the sheet shrunk in the middle of the page (Q.1 at x = 112 in place of 51) is first put back to full size
    d=fitz.open(f); x=next((w[0] for p in d for w in p.get_text('words') if w[4]=='Q.1'),51)
    if x<80: return d
    n=fitz.open(); k=0.739; ox,oy=74.6,148
    for p in d:
        if not re.search(r'Q\.\d',p.get_text()): continue
        q=n.new_page(width=612,height=792); q.show_pdf_page(fitz.Rect(0,30,612,30+752),d,p.number,clip=fitz.Rect(ox,oy,ox+612*k,oy+752*k))
    return fitz.open('pdf',n.tobytes())
PDF, SETDIR, W = sys.argv[1:4]
os.makedirs(f'{W}/sheets', exist_ok=True); os.makedirs(f'{W}/raw', exist_ok=True)
for N in (os.path.basename(SETDIR.rstrip('/')),):
    doc=openpdf(PDF); wm={im[0] for p in doc for im in p.get_images(full=True) if (im[2],im[3]) in ((2022,423),(464,137),(834,719))}
    for x in wm:
        pix=fitz.Pixmap(fitz.csRGB,fitz.IRect(0,0,1,1),1); pix.clear_with(0); doc[0].replace_image(x,pixmap=pix)
    pages=[]
    for p in doc:
        q=p.get_pixmap(matrix=fitz.Matrix(Z,Z)); A=np.frombuffer(q.samples,np.uint8).reshape(q.height,q.width,3).copy(); A[(A.min(2)>=205)]=255; pages.append(Image.fromarray(A))
    ev=[]
    for pi,p in enumerate(doc):
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                t=''.join(s['text'] for s in l['spans']).strip(); y=(l['bbox'][1]+l['bbox'][3])/2
                m=re.fullmatch(r'Q\.(\d+)',t)
                if m: ev.append((pi,l['bbox'][1],'Q',int(m.group(1))))
                elif t.startswith('Question ID'): ev.append((pi,l['bbox'][1],'I',int(t.split(':')[1])))
                elif re.fullmatch(r'(Ans )?[1-4]\.',t): ev.append((pi,y,'O',int(t[-2])))
    ev.sort(); qs=[]
    for e in ev:
        if e[2]=='Q': cur={'q':e[3],'s':e,'o':[]};qs.append(cur)
        elif e[2]=='O': cur['o'].append(e)
        else: cur['e']=e
    def grab(a,b):
        segs=[]
        for pg in range(a[0],b[0]+1):
            y0=a[1] if pg==a[0] else 34
            y1=b[1] if pg==b[0] else 847
            if y1-y0>1: segs.append(pages[pg].crop((int(50*Z),int(y0*Z),int(420*Z),int(y1*Z))))
        c=Image.new('RGB',(segs[0].width,sum(s.height for s in segs)),'white');y=0
        for s in segs: c.paste(s,(0,y));y+=s.height
        return c
    key='';meta={};out=[]
    for d in qs:
        o=d['o']; assert [x[3] for x in o]==[1,2,3,4],(N,d)
        im=grab((d['s'][0],d['s'][1]-4),(d['e'][0],d['e'][1]-10)); col=[]
        for e in o:
            A=np.array(pages[e[0]].crop((int(84*Z),int((e[1]-6)*Z),int(98*Z),int((e[1]+6)*Z)))).astype(int)
            g=((A[:,:,1]-A[:,:,0]>40)&(A[:,:,1]-A[:,:,2]>40)).sum(); rr=(A[:,:,0]-A[:,:,1]>60).sum(); col.append(bool(g>rr))
        assert sum(col)==1,(N,d['q'],col)
        key+='ABCD'[col.index(True)]; parts=None
        if all(e[0]==d['e'][0] for e in o):
            ys=[e[1] for e in o]; gp=[b-a for a,b in zip(ys,ys[1:])]; h=min(gp)
            if max(gp)-h<8 and h<34:
                cr=[pages[o[0][0]].crop((int(84*Z),int((y-h/2)*Z),int(420*Z),int((y+h/2)*Z))) for y in ys]
                w=[width(c)+30 for c in cr]
                if sum(w)<700:
                    row=Image.new('RGB',(740,cr[0].height),'white');x=40
                    for c,ww in zip(cr,w): row.paste(c.crop((0,0,ww,c.height)),(x,0));x+=ww
                    parts=[trim(grab((d['s'][0],d['s'][1]-4),(o[0][0],ys[0]-h/2))),row]
        parts=parts or [trim(im)]
        c=Image.new('RGB',(740,sum(p.height for p in parts)+6),'white');y=0
        for p in parts: c.paste(p,(0,y));y+=p.height
        ImageDraw.Draw(c).line((0,c.height-2,740,c.height-2),fill=(0,0,255),width=2)
        out.append((d['q'],c)); meta[d['q']]=d['e'][3]
    open(f'{SETDIR}/key.txt','w').write(key)
    cols=[[]];h=0
    for q,c in out:
        if h+c.height>1500: cols.append([]);h=0
        cols[-1].append((q,c));h+=c.height
    for k in range(0,len(cols),2):
        pr=cols[k:k+2]; H=max(sum(c.height for _,c in x) for x in pr)
        g=Image.new('RGB',(1490,H),'white')
        for j,x in enumerate(pr):
            y=0
            for _,c in x: g.paste(c,(j*750,y));y+=c.height
        ImageDraw.Draw(g).line((744,0,744,H),fill=(0,0,255),width=2)
        g.save(f'{W}/sheets/{N}_{k//2+1:02d}.png'); print(N,k//2+1,pr[0][0][0],pr[-1][-1][0],g.size)
    d=openpdf(PDF); pos=[(int(w[4][2:]),i,w[1]) for i,p in enumerate(d) for w in p.get_text('words') if re.fullmatch(r'Q\.\d+',w[4])]
    for j,(q,i,y) in enumerate(pos):
        y2=pos[j+1][2] if j+1<len(pos) and pos[j+1][1]==i else 900; k=0
        for im in d[i].get_images(full=True):
            if (im[2],im[3]) in ((2022,423),(464,137),(834,719)): continue
            for r in d[i].get_image_rects(im[0]):
                if y-5<=r.y0<y2 and r.width>60: k+=1; fitz.Pixmap(fitz.csRGB,fitz.Pixmap(d,im[0])).save(f'{W}/raw/{N}_{q}_{k}.png')
