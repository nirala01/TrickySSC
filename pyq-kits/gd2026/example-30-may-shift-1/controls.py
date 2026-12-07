import csv, io, os, re, shutil, sys, tempfile, zipfile
sys.path.insert(0,'.')
import checks
P=checks.PREFIX; SRC='out'
def fresh():
    d=tempfile.mkdtemp(); 
    for f in os.listdir(SRC): shutil.copy(f'{SRC}/{f}',d)
    return d
def edit_csv(d,k,n,col,fn):
    p=f'{d}/{P}-{k}.csv'; rows=list(csv.DictReader(open(p,encoding='utf-8-sig'))); hd=list(rows[0].keys())
    r=rows[n-1]; old=r[col]; r[col]=fn(old); assert r[col]!=old,(k,n,col)
    with open(p,'w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f); w.writerow(hd); [w.writerow([x[h] for h in hd]) for x in rows]
def rows_op(d,k,fn):
    p=f'{d}/{P}-{k}.csv'; rows=list(csv.DictReader(open(p,encoding='utf-8-sig'))); hd=list(rows[0].keys())
    hd,rows=fn(hd,rows)
    with open(p,'w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f); w.writerow(hd); [w.writerow([x.get(h,'') for h in hd]) for x in rows]
def edit_txt(d,k,fn):
    p=f'{d}/{P}-{k}.txt'; s=open(p,encoding='utf-8').read(); t=fn(s); assert t!=s,k; open(p,'w',encoding='utf-8').write(t)
def flip(x): return 'ABCD'[('ABCD'.index(x)+1)%4]
def find_row(k,pred):
    rows=list(csv.DictReader(open(f'{SRC}/{P}-{k}.csv',encoding='utf-8-sig')))
    for r in rows:
        if pred(r): return int(r['qNum'])
    raise AssertionError('no row '+k)
def exactly3(k): return find_row(k,lambda r:int(r['qNum'])<=20 and len(re.findall('class="sol-step"',r['explanation']))==4)
C={}
C['q text drift']=lambda d:edit_csv(d,'questions-EN',5,'text',lambda s:s+' x')
C['option altered']=lambda d:edit_csv(d,'questions-EN',30,'option_B',lambda s:s+'!')
C['EN key flip']=lambda d:edit_csv(d,'questions-EN',7,'correct',flip)
C['HI key flip Q1-60']=lambda d:edit_csv(d,'questions-HI',9,'correct',flip)
C['HI key flip Q61-80']=lambda d:edit_csv(d,'questions-HI',70,'correct',flip)
C['wrong subject']=lambda d:edit_csv(d,'questions-EN',25,'subject',lambda s:'General Awareness')
C['English Language left in HI 61-80']=lambda d:edit_csv(d,'questions-HI',65,'subject',lambda s:'English Language')
C['Hindi Language in EN']=lambda d:edit_csv(d,'questions-EN',65,'subject',lambda s:'Hindi Language')
C['wrong exam']=lambda d:edit_csv(d,'questions-EN',3,'exam',lambda s:'ssc-chsl')
C['wrong year HI']=lambda d:edit_csv(d,'questions-HI',3,'year',lambda s:'2025')
C['dropped row']=lambda d:rows_op(d,'solutions-EN',lambda h,r:(h,r[:-1]))
C['81st row']=lambda d:rows_op(d,'questions-HI',lambda h,r:(h,r+[dict(r[-1],qNum='81')]))
C['renamed header']=lambda d:rows_op(d,'solutions-HI',lambda h,r:(['qnum' if x=='qNum' else x for x in h],[{('qnum' if k=='qNum' else k):v for k,v in x.items()} for x in r]))
def strip_bom(d):
    p=f'{d}/{P}-questions-EN.csv'; b=open(p,'rb').read(); open(p,'wb').write(b[3:])
C['stripped BOM']=strip_bom
C['empty cell']=lambda d:edit_csv(d,'solutions-EN',44,'trick',lambda s:'')
C['concept drift']=lambda d:edit_csv(d,'solutions-HI',22,'concept',lambda s:s+'x')
C['concept translated']=lambda d:edit_csv(d,'solutions-HI',23,'concept',lambda s:'कला')
C['verdict removed']=lambda d:edit_csv(d,'solutions-EN',10,'explanation',lambda s:re.sub(r'<div class="sol-verdict">.*$','',s))
C['wrong verdict letter']=lambda d:edit_csv(d,'solutions-HI',11,'explanation',lambda s:re.sub(r'\(([A-D])\)',lambda m:'('+flip(m.group(1))+')',s))
C['steps<4 EN']=lambda d:edit_csv(d,'solutions-EN',exactly3('solutions-EN'),'explanation',lambda s:s.replace('class="sol-step"','class="x"',1))
C['steps<4 HI']=lambda d:edit_csv(d,'solutions-HI',exactly3('solutions-HI'),'explanation',lambda s:s.replace('class="sol-step"','class="x"',1))
C['GK facts removed EN']=lambda d:edit_csv(d,'solutions-EN',30,'explanation',lambda s:s.replace('Exam Facts','Notes'))
C['GK 5th bullet removed EN']=lambda d:edit_csv(d,'solutions-EN',25,'explanation',lambda s:s.replace('class="sol-bullet"','class="x"',1))
C['GK 2nd fact removed HI']=lambda d:edit_csv(d,'solutions-HI',26,'explanation',lambda s:re.sub(r'(<div class="sol-section">.*?</div><div class="sol-bullet">.*?</div>)<div class="sol-bullet">.*?</div>',r'\1',s,count=1))
C['GK facts removed HI']=lambda d:edit_csv(d,'solutions-HI',30,'explanation',lambda s:s.replace('अतिरिक्त तथ्य','नोट'))
C['lang option bullet dropped EN']=lambda d:edit_csv(d,'solutions-EN',66,'explanation',lambda s:s.replace('Option (C)','Opt (C)'))
C['lang option bullet dropped HI']=lambda d:edit_csv(d,'solutions-HI',66,'explanation',lambda s:s.replace('विकल्प (C)','विक (C)'))
C['hard-coded Option (X)']=lambda d:edit_csv(d,'solutions-EN',6,'explanation',lambda s:s.replace('</strong></div>',' Option (B)</strong></div>',1))
C['hard-coded विकल्प (X)']=lambda d:edit_csv(d,'solutions-HI',6,'explanation',lambda s:s.replace('</strong></div>',' विकल्प (B)</strong></div>',1))
C['Devanagari in EN']=lambda d:edit_csv(d,'solutions-EN',8,'trick',lambda s:s+' अ')
C['HI stem loses Devanagari']=lambda d:edit_csv(d,'questions-HI',22,'text',lambda s:'Who has the power?')
C['HI sol copies EN Q1-60']=lambda d:(lambda e:edit_csv(d,'solutions-HI',33,'explanation',lambda s:e))(list(csv.DictReader(open(f'{SRC}/{P}-solutions-EN.csv',encoding='utf-8-sig')))[32]['explanation'])
C['HI 61-80 options != source']=lambda d:edit_csv(d,'questions-HI',67,'option_B',lambda s:s+'ा')
C['HI 61-80 sol copied from EN']=lambda d:(lambda e:edit_csv(d,'solutions-HI',75,'explanation',lambda s:e))(list(csv.DictReader(open(f'{SRC}/{P}-solutions-EN.csv',encoding='utf-8-sig')))[74]['explanation'])
C['HI stem loses ||']=lambda d:edit_csv(d,'questions-HI',1,'text',lambda s:s.replace('||',' '))
C['HI digit set broken']=lambda d:edit_csv(d,'questions-HI',11,'option_A',lambda s:'8901')
C['HI option swapped']=lambda d:edit_csv(d,'questions-HI',52,'option_A',lambda s:'25')
C['dfrac backslash dropped']=lambda d:edit_csv(d,'solutions-EN',find_row('solutions-EN',lambda r:'\\dfrac' in r['explanation']),'explanation',lambda s:s.replace('\\dfrac','dfrac',1))
C['times backslash dropped']=lambda d:edit_csv(d,'solutions-EN',find_row('solutions-EN',lambda r:'\\times' in r['explanation']),'explanation',lambda s:s.replace('\\times','times',1))
C['constructed costheta']=lambda d:edit_csv(d,'solutions-EN',45,'explanation',lambda s:s.replace('\\( ','\\( \\costheta ',1))
C['unbalanced paren']=lambda d:edit_csv(d,'solutions-HI',46,'explanation',lambda s:s.replace('\\)','',1))
C['injected uXXXX']=lambda d:edit_csv(d,'solutions-EN',47,'trick',lambda s:s+' \\u2212')
C['injected TAB']=lambda d:edit_csv(d,'solutions-HI',48,'trick',lambda s:s+'\t')
C['doubled backslash']=lambda d:edit_csv(d,'solutions-EN',49,'explanation',lambda s:s.replace('\\(','\\\\(',1))
C['B1 padded colon q']=lambda d:edit_csv(d,'questions-EN',12,'text',lambda s:s.replace('\\( \\text{DJP64} : \\text{GFU4} :: \\text{ASU125} : \\text{DOZ5} :: \\text{BKL216} : ? \\)','DJP64 : GFU4 :: ASU125 : DOZ5 :: BKL216 : ?'))
C['plain Rs']=lambda d:edit_csv(d,'solutions-EN',54,'trick',lambda s:s+' Rs. 600')
C['plain x math']=lambda d:edit_csv(d,'solutions-HI',51,'trick',lambda s:s+' 12 x 6')
C['Devanagari in span']=lambda d:edit_csv(d,'solutions-HI',52,'explanation',lambda s:s.replace('\\( ','\\( क ',1))
C['figure label rewritten']=lambda d:edit_csv(d,'questions-HI',19,'option_B',lambda s:'(चित्र 2)')
C['bad chapterId']=lambda d:edit_csv(d,'questions-EN',30,'chapterId',lambda s:'ga.space')
C['chapterId EN!=HI']=lambda d:edit_csv(d,'questions-HI',30,'chapterId',lambda s:'ga.chemistry')
C['eng id on HI partD']=lambda d:edit_csv(d,'questions-HI',63,'chapterId',lambda s:'eng.spelling')
# txt controls
C['txt drop block']=lambda d:edit_txt(d,'questions-EN',lambda s:re.sub(r'\[Q40\]\n.*?(?=\[Q41\])','',s,flags=re.S))
C['txt flip subject']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('SUBJECT: Elementary Mathematics','SUBJECT: Quantitative Aptitude',1))
C['txt leak Hindi']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace("TEXT: Who is the custodian","TEXT: संरक्षक Who is the custodian",1))
C['txt blank option']=lambda d:edit_txt(d,'questions-HI-partD',lambda s:s.replace('B: बहुदायित्व\n','B: \n',1))
C['txt padded colon']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('\\( 2564 : 2511 :: 72 : 19 :: 8941 : ? \\)','2564 : 2511 :: 72 : 19 :: 8941 : ?',1))
C['txt doubled matra']=lambda d:edit_txt(d,'questions-HI-partD',lambda s:s.replace('B: आरोप लगाना\n','B: आरोप लगाानाा\n',1))
C['txt figure flag lost']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('[FIGURE-BASED] ','',1))
# docx controls
def docx_mut(d,fn):
    p=f'{d}/{P}-figures.docx'; z=zipfile.ZipFile(p); files={n:z.read(n) for n in z.namelist()}; z.close()
    x=files['word/document.xml'].decode(); y=fn(x); assert y!=x; files['word/document.xml']=y.encode()
    with zipfile.ZipFile(p,'w') as z2:
        for n,b in files.items(): z2.writestr(n,b)
def swap_opts(x):
    ids=re.findall(r'r:embed="(rId\d+)"',x); a,b=ids[1],ids[2]
    return x.replace(f'r:embed="{a}"','TMP').replace(f'r:embed="{b}"',f'r:embed="{a}"').replace('TMP',f'r:embed="{b}"')
C['docx swap option images']=lambda d:docx_mut(d,lambda x:re.sub(r'(r:embed=")(rId\d+)(")',lambda m,c=[0]:m.group(0),x) if False else x.replace('Figure 2','Figure 9',1))
C['docx drop Figure 3']=lambda d:docx_mut(d,lambda x:x.replace('>Figure 3<','><',1))
C['docx stray Solution']=lambda d:docx_mut(d,lambda x:x.replace('>[figure]<','>Solution<',1))
C['docx duplicate option image']=lambda d:docx_mut(d,lambda x:(lambda ids:x.replace(f'r:embed="{ids[2]}"',f'r:embed="{ids[1]}"',1))(re.findall(r'r:embed="(rId\d+)"',x)))
C['docx real option-image swap']=lambda d:docx_mut(d,swap_opts)
C['figure image file swapped (Q17 opt1<->opt3)']=lambda d:docx_mut(d,lambda x:(lambda ids:x.replace(f'r:embed="{ids[1]}"','TMPX',1).replace(f'r:embed="{ids[3]}"',f'r:embed="{ids[1]}"',1).replace('TMPX',f'r:embed="{ids[3]}"',1))(re.findall(r'r:embed="(rId\d+)"',x)))
C['HI digit set broken Q51']=lambda d:edit_csv(d,'questions-HI',51,'option_B',lambda s:'39610')
C['docx missing for figure shift']=lambda d:os.remove(f'{d}/{P}-figures.docx')
C['B1 in solution trick']=lambda d:edit_csv(d,'solutions-EN',52,'trick',lambda s:s+' ratio 4 : 7')
C['div backslash dropped EN']=lambda d:edit_csv(d,'solutions-EN',48,'explanation',lambda s:s.replace('\\div','div',1))
C['Q21 text option turned into a figure label']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('A: President\n','A: (figure 1)\n',1))
C['HI Q19 figure flag lost']=lambda d:edit_csv(d,'questions-HI',19,'text',lambda s:s.replace('[FIGURE-BASED] ',''))
C['docx Q19 renumbered to Q18']=lambda d:docx_mut(d,lambda x:x.replace('>Q.19<','>Q.18<',1))
C['Q36 text options turned into figure labels']=lambda d:edit_csv(d,'questions-EN',36,'option_B',lambda s:'(figure 2)')
C['Q20 figure flag lost EN txt']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('TEXT: [FIGURE-BASED] In the following figure series','TEXT: In the following figure series',2).replace('TEXT: In the following figure series','TEXT: [FIGURE-BASED] In the following figure series',1))

# controls for 30 May Shift 1
def swap_ids(x,i,j):
    # embed order: Q10 stem + 4 opts (0-4), Q11 (5-9), Q19 (10-14), Q20 (15-19), Q46 solution figure (20)
    ids=re.findall(r'r:embed="(rId\d+)"',x); a,b=ids[i],ids[j]
    return x.replace(f'r:embed="{a}"','TMPQ').replace(f'r:embed="{b}"',f'r:embed="{a}"').replace('TMPQ',f'r:embed="{b}"')
C['docx Q10 option 1/3 swap']=lambda d:docx_mut(d,lambda x:swap_ids(x,1,3))
C['docx Q11 option 1/4 swap']=lambda d:docx_mut(d,lambda x:swap_ids(x,6,9))
C['docx Q19 option 3/4 swap']=lambda d:docx_mut(d,lambda x:swap_ids(x,13,14))
C['docx Q20 option 2/4 swap']=lambda d:docx_mut(d,lambda x:swap_ids(x,17,19))
C['docx Q46 Solution label dropped']=lambda d:docx_mut(d,lambda x:x.replace('>Solution<','><',1))
C['docx Q46 solution image = Q10 stem']=lambda d:docx_mut(d,lambda x:(lambda ids:x.replace(f'r:embed="{ids[20]}"',f'r:embed="{ids[0]}"',1))(re.findall(r'r:embed="(rId\d+)"',x)))
C['Q46 solution no longer refers to the figure EN']=lambda d:edit_csv(d,'solutions-EN',46,'explanation',lambda s:s.replace(' (see the figure)',''))
C['Q46 solution no longer refers to the figure HI']=lambda d:edit_csv(d,'solutions-HI',46,'explanation',lambda s:s.replace(' (चित्र देखें)',''))
C['Q11 key flipped (both CSVs)']=lambda d:(edit_csv(d,'questions-EN',11,'correct',flip),edit_csv(d,'questions-HI',11,'correct',flip))
C['Q19 key flipped (txt)']=lambda d:edit_txt(d,'questions-EN',lambda s:re.sub(r'(\[Q19\]\n(?:.*\n){7})ANSWER: C',r'\1ANSWER: A',s))
C['difficulty blank EN']=lambda d:edit_csv(d,'questions-EN',30,'difficulty',lambda s:'')
C['difficulty medium default HI']=lambda d:edit_csv(d,'questions-HI',70,'difficulty',lambda s:'medium')
C['difficulty EN!=HI Q29']=lambda d:edit_csv(d,'questions-HI',29,'difficulty',lambda s:'easy' if s!='easy' else 'hard')
C['difficulty column dropped']=lambda d:rows_op(d,'questions-HI',lambda h,r:([x for x in h if x!='difficulty'],r))
C['Q2 option B image blank back (CSV only)']=lambda d:edit_csv(d,'questions-EN',2,'option_B',lambda s:'')
C['HI Q2 option B image blank back (CSV only)']=lambda d:edit_csv(d,'questions-HI',2,'option_B',lambda s:'')
C['Q17 option CYE942 back (txt)']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('D: CYE899\n','D: CYE942\n',1))
C['Q5 cluster unwrapped HI (CSV only)']=lambda d:edit_csv(d,'questions-HI',5,'text',lambda s:s.replace('\\( ? : \\text{MA} :: \\text{LT} : \\text{OG} :: \\text{ON} : \\text{RM} \\)','? : MA :: LT : OG :: ON : RM'))
C['Q15 analogy unwrapped (CSV only)']=lambda d:edit_csv(d,'questions-EN',15,'text',lambda s:s.replace('\\( 2646 : 885 :: ? : 330 :: 1578 : 529 \\)','2646 : 885 :: ? : 330 :: 1578 : 529'))
C['Q30 old stem back (txt)']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace("TEXT: Which river system forms National Waterway 1 (NW-1), India's longest national waterway?","TEXT: Which inland waterway is part of India's National Waterway network?",1))
C['HI Q30 old stem back (CSV only)']=lambda d:edit_csv(d,'questions-HI',30,'text',lambda s:'कौन सा अंतर्देशीय जलमार्ग भारत के राष्ट्रीय जलमार्ग नेटवर्क का हिस्सा है?')
C['Q38 increase misprint back (CSV only)']=lambda d:edit_csv(d,'questions-EN',38,'text',lambda s:s.replace('has increased from','has increase from'))
C['Q41 plain stem (txt)']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('TEXT: \\( 88 - 43 + (55 + 12) - 27 \\times 2 + 96 = ? \\)','TEXT: 88 - 43 + (55 + 12) - 27 × 2 + 96 = ?',1))
C['Q43 raw frac back (CSV only)']=lambda d:edit_csv(d,'questions-EN',43,'text',lambda s:'\\( \\frac{(0.8)^4 - (0.5)^4}{(0.8)^2 + (0.5)^2} \\) = ?')
C['Q46 diagonal misprint back (CSV only)']=lambda d:edit_csv(d,'questions-EN',46,'text',lambda s:s.replace('One of its diagonals is 24 cm.','One of the diagonal is 24 cm.'))
C['Q47 ...... back (CSV only)']=lambda d:edit_csv(d,'questions-EN',47,'text',lambda s:'11^{3} + 12^{3} + 13^{3} + ...... + 25^{3} = ?')
C['Q53 plain fraction (CSV only)']=lambda d:edit_csv(d,'questions-EN',53,'text',lambda s:s.replace('\\( \\dfrac{3}{7} \\)','3/7'))
C['HI Q56 adhik back (CSV only)']=lambda d:edit_csv(d,'questions-HI',56,'text',lambda s:s.replace('6 गुना कुशल','6 गुना अधिक कुशल'))
C['Q61 xerophyte spelt right again (txt)']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('D: Xierophyte\n','D: Xerophyte\n',1))
C['Q62 underlines lost (txt)']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('<u>embezzelment</u>','embezzelment',1))
C['Q67 underline lost (CSV only)']=lambda d:edit_csv(d,'questions-EN',67,'text',lambda s:s.replace('<u>','').replace('</u>',''))
C['Q69 underline lost (txt)']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('<u>it was impossible</u>','it was impossible',1))
C['Q71 repeated option back (CSV only)']=lambda d:edit_csv(d,'questions-EN',71,'option_A',lambda s:'Auspicious')
C['Q72 old instruction back (CSV only)']=lambda d:edit_csv(d,'questions-EN',72,'text',lambda s:s.replace('Identify the error in the following sentence.','Identify the error in the given following question :'))
C['Q73 lowercase option back (txt)']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('A: If you had told\n','A: if you had told\n',1))
C['cloze passage label removed (txt)']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('PASSAGE (Q74–Q78): ','',1))
C['cloze long blank back (CSV only)']=lambda d:edit_csv(d,'questions-EN',75,'text',lambda s:s.replace('(2)_____','(2)_________'))
C['HI Part D passage label removed (txt)']=lambda d:edit_txt(d,'questions-HI-partD',lambda s:s.replace('PASSAGE (Q76–Q80): ','',1))
C['HI Part D passage instruction back (CSV only)']=lambda d:edit_csv(d,'questions-HI',77,'text',lambda s:s.replace('जरूर करवाएं। || ','जरूर करवाएं।[BR]उपरोक्त गद्यांश के आधार पर प्रश्न का उत्तर दें: || ',1))
C['HI Part D Q62 option निरोग back (txt)']=lambda d:edit_txt(d,'questions-HI-partD',lambda s:s.replace('B: नीरौग\n','B: निरोग\n',1))
C['HI Part D Q63 option सूई back (CSV only)']=lambda d:edit_csv(d,'questions-HI',63,'option_A',lambda s:'सूई')
C['HI Part D Q67 रूधिर back (CSV only)']=lambda d:edit_csv(d,'questions-HI',67,'text',lambda s:s.replace("'रुधिर'","'रूधिर '"))
C['HI Part D Q71 संयुक्त छानबीन back (txt)']=lambda d:edit_txt(d,'questions-HI-partD',lambda s:s.replace('B: प्रारंभिक जांच\n','B: संयुक्त छानबीन\n',1))
C['HI Part D Q76 नाग नागरिकों back (CSV only)']=lambda d:edit_csv(d,'questions-HI',76,'option_A',lambda s:'वे सामान्य नाग नागरिकों की तरह समाज के बीच छिपे रहते हैं')
C['HI Part D Q61 stray colon back (CSV only)']=lambda d:edit_csv(d,'questions-HI',61,'text',lambda s:'निम्न में से शुद्ध वाक्य का चयन कीजिए :')


caught=0
for name,fn in C.items():
    d=fresh()
    try: fn(d)
    except Exception as ex: print('BROKEN',name,repr(ex)[:120]); continue
    F,_=checks.run(d)
    ok=bool(F); caught+=ok
    print(('CAUGHT ' if ok else 'MISSED ')+name+('' if ok else '')+(' | '+F[0] if ok else ''))
print(f'{caught}/{len(C)} controls caught')

