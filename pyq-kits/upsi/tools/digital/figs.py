# list figures per question, save fig/<s>/Qn_stem.png, Qn_opt#.png (from embedded images, no watermark), contact sheet
import sys,os,subprocess,re,glob,shutil
from draft import load
from PIL import Image,ImageDraw
s=sys.argv[1]; D=load(s); t=f'img/{s}'; os.makedirs(t,exist_ok=True); o=f'fig/{s}'; shutil.rmtree(o,ignore_errors=True); os.makedirs(o)
if not glob.glob(t+'/*'): subprocess.run(['pdfimages','-png','-p',f'{s}.pdf',t+'/i'],stderr=subprocess.DEVNULL)
fl={}
for f in sorted(glob.glob(t+'/*.png')):
    m=re.match(r'i-(\d+)-(\d+)',os.path.basename(f)); w=Image.open(f); 
    fl.setdefault((int(m.group(1)),w.size),[]).append(f)
used={}
def get(v):
    pg=int(v['im'].split()[1]); sz=tuple(map(int,re.search(r'\((\d+), (\d+)\)',v['im']).groups())); k=(pg,sz); i=used.get(k,0); L=fl.get(k)
    if not L: return None
    used[k]=i+1; return L[min(i,len(L)-1)]
cells=[]
def sv(f,n):
    im=Image.open(f)
    if im.mode in('RGBA','LA','P'): im=im.convert('RGBA'); b=Image.new('RGB',im.size,'white'); b.paste(im,mask=im.split()[3]); im=b
    im.convert('RGB').save(f'{o}/{n}.png'); cells.append(n)
for n in sorted(D):
    r=D[n]; S=[get(v) for v in r['st'] if 'im' in v]
    if S and S[0]: sv(S[0],f'Q{n}_stem')
    k=0
    import itertools
    seen=[]
    if not any('im' in v for V in r['op'].values() for v in V) : pass
    else:
      for L,V in r['op'].items():
        I=[get(v) for v in V if 'im' in v]; I=[i for i in I if i]
        if I: sv(I[0] if len(I)<3 else I[0],f'Q{n}_opt{"ABCD".index(L)+1}')
    if 'post' in r:
        P=[get(v) for v in r['post']['v'] if 'im' in v]
        if P and P[0]:
            for q in range(r['post']['rng'][0],r['post']['rng'][1]+1): sv(P[0],f'Q{q}_stem')
W=4; th=[]
for n in cells:
    im=Image.open(f'{o}/{n}.png'); im.thumbnail((430,300)); th.append((n,im))
h=0;rows=[th[i:i+W] for i in range(0,len(th),W)]; H=sum(max(i.height for _,i in r)+22 for r in rows)
S=Image.new('RGB',(W*440,H),'white');d=ImageDraw.Draw(S);y=0
for r in rows:
    for k,(n,i) in enumerate(r): S.paste(i,(k*440,y+16)); d.text((k*440,y+2),n,fill='red')
    y+=max(i.height for _,i in r)+22
S.save(f'fig_{s}.png'); print(s,S.size,cells)
