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
C['HI stem loses ||']=lambda d:edit_csv(d,'questions-HI',9,'text',lambda s:s.replace('||',' '))
C['HI digit set broken']=lambda d:edit_csv(d,'questions-HI',11,'option_A',lambda s:'8901')
C['HI option swapped']=lambda d:edit_csv(d,'questions-HI',52,'option_A',lambda s:'25')
C['dfrac backslash dropped']=lambda d:edit_csv(d,'solutions-EN',find_row('solutions-EN',lambda r:'\\dfrac' in r['explanation']),'explanation',lambda s:s.replace('\\dfrac','dfrac',1))
C['times backslash dropped']=lambda d:edit_csv(d,'solutions-EN',find_row('solutions-EN',lambda r:'\\times' in r['explanation']),'explanation',lambda s:s.replace('\\times','times',1))
C['constructed costheta']=lambda d:edit_csv(d,'solutions-EN',45,'explanation',lambda s:s.replace('\\( ','\\( \\costheta ',1))
C['unbalanced paren']=lambda d:edit_csv(d,'solutions-HI',46,'explanation',lambda s:s.replace('\\)','',1))
C['injected uXXXX']=lambda d:edit_csv(d,'solutions-EN',47,'trick',lambda s:s+' \\u2212')
C['injected TAB']=lambda d:edit_csv(d,'solutions-HI',48,'trick',lambda s:s+'\t')
C['doubled backslash']=lambda d:edit_csv(d,'solutions-EN',49,'explanation',lambda s:s.replace('\\(','\\\\(',1))
C['B1 padded colon q']=lambda d:edit_csv(d,'questions-EN',12,'text',lambda s:s.replace('\\( 78 : -241 :: 223 : ? :: 162 : -157 \\)','78 : -241 :: 223 : ? :: 162 : -157'))
C['plain Rs']=lambda d:edit_csv(d,'solutions-EN',54,'trick',lambda s:s+' Rs. 600')
C['plain x math']=lambda d:edit_csv(d,'solutions-HI',51,'trick',lambda s:s+' 12 x 6')
C['Devanagari in span']=lambda d:edit_csv(d,'solutions-HI',52,'explanation',lambda s:s.replace('\\( ','\\( क ',1))
C['figure label rewritten']=lambda d:edit_csv(d,'questions-HI',17,'option_B',lambda s:'(चित्र 2)')
C['bad chapterId']=lambda d:edit_csv(d,'questions-EN',30,'chapterId',lambda s:'ga.space')
C['chapterId EN!=HI']=lambda d:edit_csv(d,'questions-HI',30,'chapterId',lambda s:'ga.chemistry')
C['eng id on HI partD']=lambda d:edit_csv(d,'questions-HI',63,'chapterId',lambda s:'eng.spelling')
# txt controls
C['txt drop block']=lambda d:edit_txt(d,'questions-EN',lambda s:re.sub(r'\[Q40\]\n.*?(?=\[Q41\])','',s,flags=re.S))
C['txt flip subject']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('SUBJECT: Elementary Mathematics','SUBJECT: Quantitative Aptitude',1))
C['txt leak Hindi']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace("TEXT: Which of the following novels","TEXT: उपन्यास Which of the following novels",1))
C['txt blank option']=lambda d:edit_txt(d,'questions-HI-partD',lambda s:s.replace('B: पदक\n','B: \n',1))
C['txt padded colon']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('\\( 15 : 8 \\)','15 : 8',1))
C['txt doubled matra']=lambda d:edit_txt(d,'questions-HI-partD',lambda s:s.replace('B: पदक\n','B: पदकाा\n',1))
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
C['div backslash dropped EN']=lambda d:edit_csv(d,'solutions-EN',42,'explanation',lambda s:s.replace('\\div','div',1))
C['Q21 text option turned into a figure label']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('A: The Guide\n','A: (figure 1)\n',1))
C['HI Q18 figure flag lost']=lambda d:edit_csv(d,'questions-HI',18,'text',lambda s:s.replace('[FIGURE-BASED] ',''))
C['docx Q18 renumbered to Q19']=lambda d:docx_mut(d,lambda x:x.replace('>Q.18<','>Q.19<',1))
C['Q36 text options turned into figure labels']=lambda d:edit_csv(d,'questions-EN',36,'option_B',lambda s:'(figure 2)')
C['Q20 figure flag lost EN txt']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('TEXT: [FIGURE-BASED] In the following figure series','TEXT: In the following figure series',2).replace('TEXT: In the following figure series','TEXT: [FIGURE-BASED] In the following figure series',1))

# controls for 30 May Shift 2
def swap_ids(x,i,j):
    # embed order: Q8 stem + 4 opts (0-4), Q17 (5-9), Q18 (10-14); no solution figure
    ids=re.findall(r'r:embed="(rId\d+)"',x); a,b=ids[i],ids[j]
    return x.replace(f'r:embed="{a}"','TMPQ').replace(f'r:embed="{b}"',f'r:embed="{a}"').replace('TMPQ',f'r:embed="{b}"')
def add_solution_slot(x):
    ids=re.findall(r'r:embed="(rId\d+)"',x)
    return x.replace('>Q.8<','>Q.8<',1).replace('>[figure]<','>Solution<',1)
C['docx Q8 option 1/3 swap']=lambda d:docx_mut(d,lambda x:swap_ids(x,1,3))
C['docx Q17 option 2/4 swap']=lambda d:docx_mut(d,lambda x:swap_ids(x,7,9))
C['docx Q18 option 1/4 swap']=lambda d:docx_mut(d,lambda x:swap_ids(x,11,14))
C['docx Q17 stem = Q18 stem']=lambda d:docx_mut(d,lambda x:(lambda ids:x.replace(f'r:embed="{ids[5]}"',f'r:embed="{ids[10]}"',1))(re.findall(r'r:embed="(rId\d+)"',x)))
C['docx stray Solution slot (no SOLFIG)']=lambda d:docx_mut(d,add_solution_slot)
C['Q17 key flipped (both CSVs)']=lambda d:(edit_csv(d,'questions-EN',17,'correct',flip),edit_csv(d,'questions-HI',17,'correct',flip))
C['Q8 key flipped (txt)']=lambda d:edit_txt(d,'questions-EN',lambda s:re.sub(r'(\[Q8\]\n(?:.*\n){7})ANSWER: C',r'\1ANSWER: A',s))
C['difficulty blank EN']=lambda d:edit_csv(d,'questions-EN',30,'difficulty',lambda s:'')
C['difficulty medium default HI']=lambda d:edit_csv(d,'questions-HI',70,'difficulty',lambda s:'medium')
C['difficulty EN!=HI Q29']=lambda d:edit_csv(d,'questions-HI',29,'difficulty',lambda s:'easy' if s!='easy' else 'hard')
C['difficulty column dropped']=lambda d:rows_op(d,'questions-HI',lambda h,r:([x for x in h if x!='difficulty'],r))
C['Q9 cluster unwrapped (CSV only)']=lambda d:edit_csv(d,'questions-EN',9,'text',lambda s:s.replace('\\( \\text{DK400} : \\text{CL372} :: \\text{RU128} : ? :: \\text{JF178} : \\text{IG150} \\)','DK400 : CL372 :: RU128 : ? :: JF178 : IG150'))
C['Q10 cluster unwrapped HI (CSV only)']=lambda d:edit_csv(d,'questions-HI',10,'text',lambda s:s.replace('\\( \\text{BQR120} : \\text{USC180} :: \\text{AKT60} : ? :: \\text{RFS200} : \\text{VHS300} \\)','BQR120 : USC180 :: AKT60 : ? :: RFS200 : VHS300'))
C['Q16 old stem back (txt)']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('The clock was set right, and 10 hours later it shows 5 PM. What','If after 10 hours the clock shows 5 PM, then what',1))
C['HI Q16 old stem back (CSV only)']=lambda d:edit_csv(d,'questions-HI',16,'text',lambda s:s.replace('घड़ी को सही समय पर मिलाया गया और 10 घंटे बाद वह शाम के 5 बजे (5 PM) दिखाती है। वास्तविक','यदि 10 घंटे के बाद घड़ी शाम के 5 बजे (5 PM) दिखाती है, तो वास्तविक'))
C["Q20 her's back (CSV only)"]=lambda d:edit_csv(d,'questions-EN',20,'text',lambda s:s.replace('of her age at','of her\'s age at'))
C['Q20 plain fraction (txt)']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('is \\( \\dfrac{1}{4} \\) of her age','is (1/4) of her age',1))
C['Q31 plane misprint back (CSV only)']=lambda d:edit_csv(d,'questions-EN',31,'text',lambda s:s.replace('northern plains','northern plane'))
C['Q33 next census stem back (txt)']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace("Census 2027, India's first digital census, is being conducted in how many phases?",'The next census of India will be conducted in how many phases?',1))
C['HI Q33 old stem back (CSV only)']=lambda d:edit_csv(d,'questions-HI',33,'text',lambda s:'भारत की अगली जनगणना कितने चरणों में आयोजित की जाएगी?')
C['Q32 option capital back (CSV only)']=lambda d:edit_csv(d,'questions-EN',32,'option_D',lambda s:'Neither I Nor II')
C['HI Q24 digit option back (CSV only)']=lambda d:edit_csv(d,'questions-HI',24,'option_D',lambda s:'20-20 मिनट की 3 अवधियां (पीरियड)')
C['Q42 plain stem (txt)']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('TEXT: \\( \\left[','TEXT: Evaluate: [\\( \\left[',1))
C['Q44 raw fraction option back (CSV only)']=lambda d:edit_csv(d,'questions-EN',44,'option_A',lambda s:'31/14')
C['Q55 raw fraction option back (txt)']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('B: \\( \\dfrac{180}{37} \\)\n','B: 180/37\n',1))
C['Q54 ratio unwrapped (CSV only)']=lambda d:edit_csv(d,'questions-EN',54,'text',lambda s:s.replace('\\( 6 : 5 \\)','6 : 5'))
C['Q56 ratio unwrapped in solution']=lambda d:edit_csv(d,'solutions-EN',56,'explanation',lambda s:s.replace('\\( X : Y : Z = 3 : 2 : 1 \\)','X : Y : Z = 3 : 2 : 1'))
C['Q61 trave misprint back (txt)']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('A: travel\n','A: trave\n',1))
C['Q73 duplicate option back (CSV only)']=lambda d:edit_csv(d,'questions-EN',73,'option_C',lambda s:'unable to cope with')
C['Q73 underline lost (txt)']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('<u>unable to cope up with</u>','unable to cope up with',1))
C['Q68 lowercase option back (CSV only)']=lambda d:edit_csv(d,'questions-EN',68,'option_A',lambda s:'cheerful')
C['cloze passage label removed (txt)']=lambda d:edit_txt(d,'questions-EN',lambda s:s.replace('PASSAGE (Q61–Q65): ','',1))
C['cloze instruction back (CSV only)']=lambda d:edit_csv(d,'questions-EN',62,'text',lambda s:s.replace('Choose the correct word for blank (2).','Read the passage below and choose the correct word for each blank.[BR](2)'))
C['HI Part D passage label removed (txt)']=lambda d:edit_txt(d,'questions-HI-partD',lambda s:s.replace('PASSAGE (Q76–Q80): ','',1))
C['HI Part D Q61 दीवाल back (CSV only)']=lambda d:edit_csv(d,'questions-HI',61,'option_D',lambda s:'दीवाल')
C['HI Part D Q64 खजूर back (txt) — two correct']=lambda d:edit_txt(d,'questions-HI-partD',lambda s:s.replace('C: खजुर\n','C: खजूर\n',1))
C["HI Part D Q68 'उग्र ' space back (CSV only)"]=lambda d:edit_csv(d,'questions-HI',68,'text',lambda s:s.replace("'उग्र'","'उग्र '"))
C['HI Part D Q70 old stem back (txt)']=lambda d:edit_txt(d,'questions-HI-partD',lambda s:s.replace('TEXT: नियम भंग करने पर जब किसी कर्मचारी को जाँच पूरी होने तक अस्थायी रूप से कार्य से अलग कर दिया जाए, तो यह क्या कहलाता है?','TEXT: जब कर्मी को नियम भंग करने पर रोका जाए, तो वह क्या है?',1))
C['HI Part D Q71 सुरक्षा घेरे back (CSV only)']=lambda d:edit_csv(d,'questions-HI',71,'option_A',lambda s:'सुरक्षा घेरे')
C['HI Part D Q72 साइबर विश्लेषण back (txt)']=lambda d:edit_txt(d,'questions-HI-partD',lambda s:s.replace('B: नार्को परीक्षण\n','B: साइबर विश्लेषण\n',1))
C['HI Part D Q74 जलाना back (CSV only)']=lambda d:edit_csv(d,'questions-HI',74,'option_D',lambda s:'जलाना')
C['HI Part D Q61 duplicate option (txt)']=lambda d:edit_txt(d,'questions-HI-partD',lambda s:s.replace('D: दीवर\n','D: दीवार\n',1))
C['EN Q73 sol bullet for repeated option']=lambda d:edit_csv(d,'solutions-EN',73,'explanation',lambda s:s.replace('Option (C)','Opt (C)'))

caught=0
for name,fn in C.items():
    d=fresh()
    try: fn(d)
    except Exception as ex: print('BROKEN',name,repr(ex)[:120]); continue
    F,_=checks.run(d)
    ok=bool(F); caught+=ok
    print(('CAUGHT ' if ok else 'MISSED ')+name+('' if ok else '')+(' | '+F[0] if ok else ''))
print(f'{caught}/{len(C)} controls caught')

