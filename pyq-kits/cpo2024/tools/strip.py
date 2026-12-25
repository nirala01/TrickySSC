# usage: strip.py x.pdf OUTDIR -> OUTDIR/r_01.png ... : the pages of a response sheet without watermark and empty space, two columns a sheet
import os,subprocess,sys,glob,numpy as np
from PIL import Image
pdf,dst=sys.argv[1:3]; os.makedirs(dst,exist_ok=True); subprocess.run(['pdftoppm','-r','110','-png',pdf,f'{dst}/p'],check=True)
W=825
rows=[]
for f in sorted(glob.glob(f'{dst}/p-*.png')):
    a=np.array(Image.open(f).convert('RGB'))[35:1250,42:867].copy()
    r,g,b=[a[...,i].astype(int) for i in range(3)]
    mn=a.min(2); mx=a.max(2)
    # blue buttons -> white (keep nothing)
    blue=(b>220)&(r<90)&(g<170)
    a[(mn>200)]=255
    rowblue=blue.sum(1)>60
    a[rowblue]=255
    # corner url
    rows.append(a)
A=np.concatenate(rows)
ink=(A.min(2)<185)[:, :].copy(); ink[:, :3]=0; ink[:, -4:]=0
# colour marker column counts not as ink for row blanking
sat=(A.max(2).astype(int)-A.min(2)>80); ink&=~sat
keep=ink.sum(1)>0
out=[];run=0
for i,kv in enumerate(keep):
    if kv: run=0; out.append(i)
    else:
        run+=1
        if run<=5: out.append(i)
B=A[out]
H=1540;n=0
# break only at blank rows
bl=~((B.min(2)<185)&~(B.max(2).astype(int)-B.min(2)>80))[:,3:-4].any(1)
y=0;cols=[]
while y<len(B):
    e=min(y+H,len(B))
    if e<len(B):
        while not bl[e-1] and e>y+H-300: e-=1
    c=np.full((H,W,3),255,np.uint8);c[:e-y]=B[y:e];cols.append(c);y=e
for i in range(0,len(cols),2):
    p=cols[i:i+2]
    if len(p)<2:p.append(np.full((H,W,3),255,np.uint8))
    n+=1;Image.fromarray(np.concatenate([p[0],np.zeros((H,3,3),np.uint8),p[1]],1)).save(f'{dst}/r_{n:02d}.png')
print(n,'sheets')
