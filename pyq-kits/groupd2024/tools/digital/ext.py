# per-page: pdf chars -> lines (y); devanagari lines replaced by OCR words at same y
import pdfplumber, subprocess, sys, re, json, os, csv, io, logging
from PIL import Image
logging.disable(50)
s=sys.argv[1]; R=250; S=R/72
os.makedirs(f'pg/{s}',exist_ok=True); out=[]
pdf=pdfplumber.open(f'{s}.pdf')
for pi,p in enumerate(pdf.pages):
    b=f'pg/{s}/p{pi+1:02d}'
    if not os.path.exists(b+'.png'): subprocess.run(['pdftoppm','-r',str(R),'-f',str(pi+1),'-l',str(pi+1),'-singlefile','-png',f'{s}.pdf',b],stderr=subprocess.DEVNULL)
    if not os.path.exists(b+'.tsv'):
        r=Image.open(b+'.png').convert('RGB').split()[0]; r.save(b+'_r.png')
        subprocess.run(['tesseract',b+'_r.png',b,'-l','hin+eng','--psm','6','tsv'],stderr=subprocess.DEVNULL); os.remove(b+'_r.png')
    words=[w for w in csv.DictReader(open(b+'.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE) if w['level']=='5' and w['text'].strip()]
    ow=[(int(w['left'])/S,(int(w['top'])+int(w['height'])/2)/S,w['text'],(w['block_num'],w['par_num'],w['line_num']),float(w['conf'])) for w in words]
    ol={}
    for w in ow: ol.setdefault(w[3],[]).append(w)
    ol=[(sorted(v)[0][0],sorted(x[1] for x in v)[len(v)//2],' '.join(x[2] for x in sorted(v)),min(x[4] for x in v)) for v in ol.values()]
    L=[]
    for c in p.chars:
        m=(c['top']+c['bottom'])/2
        b=min(L,key=lambda l:abs(l[0]-m),default=None)
        if b and abs(b[0]-m)<5.2: b[1].append(c)
        else: L.append([m,[c]])
    ims=[(i['top'],i['x0'],i['x1'],i['bottom'],i['name'],i['srcsize']) for i in p.images if i['srcsize'][0]>60 and tuple(i['srcsize']) not in ((464,137),(2022,423),(834,719),(596,842))]
    rows=[]
    for l in L:
        z=sorted((c['top']+c['bottom'])/2 for c in l[1] if c['text'].strip()) or [l[0]]; l[0]=z[len(z)//2]
    for m,cs in L:
        cs.sort(key=lambda c:c['x0']); t='';px=None
        if not any(ord(c['text'][0])==0 or '\u0900'<=c['text'][0]<='\u097f' or '\ue000'<=c['text'][0]<='\uf8ff' for c in cs if c['text']):
            K=[c for c in cs if c['text'].strip()]; cs=K or cs
            for c in K:
                if px is not None and c['x0']-px>.13*c['size']: t+=' '
                t+=c['text']; px=c['x1']
        else:
          for c in cs:
            if px is not None and c['x0']-px>3 and not t.endswith(' ') : t+=' '
            t+=c['text']; px=c['x1']
        o=[x for x in ol if abs(x[1]-m)<4.5]
        dev=bool(re.search('[^\x00-ɏ -⋿]',t)) or 'Type3' in str(cs[0].get('fontname')) or any('Devan' in c['fontname'] or 'Mangal' in c['fontname'] or 'Nirmala' in c['fontname'] for c in cs)
        oc=' '.join(x[2] for x in sorted(o))
        rows.append([m,cs[0]['x0'],t.strip(),oc if (dev or re.search('[ऀ-ॿ]',oc)) else None])
    for im in ims: rows.append([im[0],im[1],f'<IMG {pi+1} {im[4]} {im[5]} y{im[0]:.0f}-{im[3]:.0f} x{im[1]:.0f}-{im[2]:.0f}>',None])
    rows.sort(key=lambda r:r[0]); out+= [[pi+1]+r for r in rows]
json.dump(out,open(f'{s}.json','w'),ensure_ascii=False)
print(s,len(out))
