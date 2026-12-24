"""Notes for the app (card "Notes", catalog "read"): makes app-cards/<folder>/index.json + <n>.json from the built web pages.
   python3 build_app.py PAGES_DIR OUT_DIR
Inline styles only, no border-radius with a one-side border (Flutter cannot draw that)."""
import sys,os,re,json,collections
from bs4 import BeautifulSoup,NavigableString
MAIN=__name__=='__main__'   # build_web.py imports this file for tricky() (the UP web pages of the maths and reasoning notes)
P,OUT=sys.argv[1:3] if MAIN else ('','')
LAW=['making-of-constitution','union-states-citizenship','fundamental-rights','directive-principles-duties','president-governor','parliament','prime-minister-chief-minister','supreme-court-high-court','panchayat-municipality','centre-state-relations','elections-commissions','constitution-amendments']
ACT=['it-act-cyber-crime','environment-wildlife-acts','income-tax','land-acquisition-revenue']
HIN=['varnamala-sangya-avyay','sandhi-samas-upsarg-pratyay','ling-vachan-karak','vilom-shabd','paryayvachi-anekarthi','ek-shabd-tatsam-tadbhav','muhavare-lokoktiyan','ras-chhand-alankar','vartani-vakya-shuddhi','hindi-sahitya-adikal-ritikal','hindi-sahitya-adhunik-kavya','hindi-sahitya-gadya','hindi-sahitya-puraskar','hindi-boliyan-rajbhasha']
hin=[(201+i,f'up-police-{x}-notes') for i,x in enumerate(HIN)]
EN_HIN=['Varnamala, Sangya to Avyay','Sandhi, Samas, Upsarg, Pratyay','Ling, Vachan, Karak, Vachya','Vilom and Samshrut Bhinnarthak','Paryayvachi and Anekarthi','Ek Shabd, Tatsam, Tadbhav','Muhavare and Lokoktiyan','Ras, Chhand, Alankar','Vartani and Vakya Shuddhi','Sahitya 1: Adikal to Ritikal','Sahitya 2: Modern Poetry','Sahitya 3: Prose','Sahitya 4: Awards','Sahitya 5: Bhasha and Rajbhasha']
# 21 Dec 2026: GK, UP GK, Special Acts 19-24, BNS 1-3, Human Rights and Police read in the app too (two languages each)
ACT2=['motor-vehicles-act','national-security-act','rti-corruption-lokpal','laws-for-women','laws-for-children-sc-st','other-acts']
BNS=['bns-offences-punishments','bnss-procedure-arrest-bail','ipc-crpc-conversion-bsa']
POL=['human-rights-nhrc','police-acts-system-pil']
GKS=['awards-honours','important-days','books-authors','organisations-headquarters','geography-of-india','world-geography','economy-banking-gst','art-culture','ancient-medieval-history','modern-history','general-science','computer','sports','government-schemes','cyber-crime-social-media']
UPS=['up-gk-introduction-administration','up-gk-history-1857','up-gk-geography','up-gk-culture-places-education','up-gk-economy-transport']
ROOT=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..')
_all=json.load(open(f'{P}/subjects-src.json',encoding='utf8')) if MAIN else {'si':[]}
_src=_all['si']
MAT=[c['f'] for x in _src if x['en']=='Numerical Ability' for c in x['items'] if c['f']]
# reasoning chapters keep their number for ever: a new chapter goes at the END of this list, whatever its place on the page
RSN_ORDER=['seating-arrangement','blood-relation','number-letter-series','coding-decoding','direction-distance','analogy','classification','ranking-order','word-formation','mathematical-operations','venn-diagram','syllogism','statement-conclusion','calendar-clock','mirror-water-image','figure-series','cube-dice','counting-figures']
_rs={c['f'] for x in _src if x['en']=='Reasoning' for c in x['items'] if c['f']}
RSN=[f'up-police-{s}-notes' if f'up-police-{s}-notes' in _rs else None for s in RSN_ORDER]
assert not MAIN or _rs<={x for x in RSN if x},_rs-set(RSN)
while RSN and RSN[-1] is None: RSN.pop()
MAP=[c['f'] for x in _src if x['en']=='Mental Aptitude' for c in x['items'] if c['f']]
# a tricky page is read from its source page: the telegram-notes page (P/_tricky, made by build_web.py) or the page in the site root
SRC={c['f']+s:c['src']+s for p in _all for x in _all[p] for c in x['items'] if c.get('src') for s in('','-hi')}
TRICKY=set(SRC)
def two(start_hi,start_en,pages): return [(start_hi+i,p+'-hi') for i,p in enumerate(pages)],[(start_en+i,p) for i,p in enumerate(pages)]
bnsH,bnsE=two(21,323,[f'up-police-si-{x}-notes' for x in BNS]); polH,polE=two(41,326,[f'up-police-{x}-notes' for x in POL])
actH,actE=two(105,317,[f'up-police-si-{x}-notes' for x in ACT2]); gkH,gkE=two(230,430,[f'up-police-{x}-notes' for x in GKS]); upH,upE=two(250,450,[f'up-police-{x}-notes' for x in UPS]); matH,matE=two(255,455,MAT); rsnH,rsnE=[[(n,p) for n,p in x if not p.startswith('None')] for x in two(278,478,[str(r) for r in RSN])]; maH,maE=two(43,328,MAP)
assert len(MAT)<=23 and len(RSN)<=22
SETS={'up-si-notes':[(1+i,f'up-police-si-{x}-notes-hi') for i,x in enumerate(LAW)]+bnsH+[(101+i,f'up-police-si-{x}-notes-hi') for i,x in enumerate(ACT)]+actH+polH+maH+hin+gkH+upH+matH+rsnH
 +[(301+i,f'up-police-si-{x}-notes') for i,x in enumerate(LAW+ACT)]+actE+bnsE+polE+maE+[(401+i,f'up-police-{x}-notes') for i,x in enumerate(HIN)]+gkE+upE+matE+rsnE,
'up-constable-notes':[(1+i,f'up-police-constable-{x}-notes-hi') for i,x in enumerate(LAW)]+[(13,'up-police-constable-constitution-notes-hi')]+polH+maH+[(201+i,f'up-police-constable-{x}-notes') for i,x in enumerate(HIN)]+gkH+upH+matH+rsnH
 +[(301+i,f'up-police-constable-{x}-notes') for i,x in enumerate(LAW)]+[(313,'up-police-constable-constitution-notes')]+polE+maE+[(401+i,f'up-police-constable-{x}-notes') for i,x in enumerate(HIN)]+gkE+upE+matE+rsnE}
def group(n,d):
    """subject shown under each chapter in the two tabs"""
    if 21<=n<=23 or 323<=n<=325: return 'BNS और BNSS','BNS and BNSS'
    if 41<=n<=42 or 326<=n<=327: return 'मानव अधिकार और पुलिस','Human Rights and Police'
    if 43<=n<=45 or 328<=n<=330: return 'मानसिक अभिरुचि','Mental Aptitude'
    if 230<=n<=249 or 430<=n<=449: return 'सामान्य ज्ञान','General Knowledge'
    if 250<=n<=254 or 450<=n<=454: return 'उत्तर प्रदेश सामान्य ज्ञान','UP GK'
    if 255<=n<=277 or 455<=n<=477: return 'संख्यात्मक योग्यता','Numerical Ability'
    if 278<=n<=299 or 478<=n<=499: return 'तर्कशक्ति','Reasoning'
    if n<100 or (301<=n<=312) or (n==313 and 'con' in d): return 'संविधान','Constitution'
    if n<200 or 313<=n<400: return 'विशेष अधिनियम','Special Acts'
    return 'सामान्य हिंदी','General Hindi'
TC={'a':'#C2500F','b':'#475569','c':'#15803D','l':'#6D28D9'}; BAR={'a':'#FF6B00','b':'#94A3B8','c':'#22C55E','l':'#8B6FD0','':'#CBD5E1'}
BOX={'key':('#FFF1E6','#B4470B'),'trick':('#E8F1FC','#1F4E9E'),'trap':('#FDECEC','#A3211A'),'ex':('#EAF7EE','#1F6B3F')}
def inner(e):
    """bold / italic / breaks only; tags become coloured words"""
    o=''
    for c in e.children:
        if isinstance(c,NavigableString): o+=str(c).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;'); continue
        k=c.get('class') or []
        if 'tg' in k: t=[x for x in k if x in TC]; o+=f'<b style="color:{TC[t[0]]}">{c.get_text()}</b>'
        elif 'ap' in k: o+=c.get_text()
        elif 'n' in k: o+=f'<b style="color:#B3261E">{c.get_text()}</b>'
        elif c.name=='br': o+='<br>'
        elif c.name in('b','i','em','strong','u','s','sub','sup'): o+=f'<{c.name}>{inner(c)}</{c.name}>'
        else: o+=inner(c)+(' ' if c.name in('div','p') else '')
    return o
txt=lambda e:e.get_text(' ',strip=True)
def fact(title,lines,tag,kind,w):
    return f'<div style="border-left:4px solid {BAR[kind]};padding:2px 0 2px 10px;margin:0 0 12px 0">'+(f'<div style="font-weight:700;color:#C2500F">{title}</div>' if title else '')+''.join(f'<div>{x}</div>' for x in lines if x.strip())+(f'<div style="font-size:12.5px">{w} {tag}</div>' if kind in('a','b','c') else (f'<div style="font-size:12.5px">{tag}</div>' if kind else ''))+'</div>'
def table(tw,hi):
    ths=[txt(t) for t in tw.select('thead th')]; o=''; w='पूछा गया:' if hi else 'Asked:'
    rows=[tr.find_all('td') for tr in tw.select('tbody tr')]; tagged=any(td.select_one('.tg') for r in rows for td in r)
    if tagged:
        for r in rows:
            t=[td for td in r if td.select_one('.tg') and 't' in (td.get('class') or [])]; kind=tag=''
            if t:
                g=t[0].select_one('.tg'); kind=[x for x in g['class'] if x in TC][0]; tag=inner(t[0]).strip()
            rest=[td for td in r[1:] if td not in t and txt(td) not in('','–','-')]
            o+=fact(inner(r[0]).strip(),[inner(x).strip() for x in rest],tag,kind,w)
        return o
    n=max([len(ths)]+[len(r) for r in rows]); ths=ths if len(ths)==n else (ths+['']*(n-len(ths)))
    for d in (3,2):
        if n and n%d==0 and n//d>1 and ths==ths[:n//d]*d:
            k=n//d; rows=[r[i:i+k] for j in range(d) for r in rows for i in [j*k]]; ths=ths[:k]; n=k; break
    rows=[r for r in rows if any(txt(x) for x in r)]
    if n>3 or (n==0 and rows and len(rows[0])>3):
        for r in rows: o+=fact(inner(r[0]).strip(),[(f'<b>{h}:</b> ' if h else '')+inner(x).strip() for h,x in zip(ths[1:],r[1:]) if txt(x) not in('','–','-')],'','',w)
        return o
    h='<tr>'+''.join(f'<th style="background-color:#E9EEF7;color:#1F2A44;text-align:left">{x}</th>' for x in ths)+'</tr>' if any(ths) else ''
    return '<table style="width:100%">'+h+''.join('<tr>'+''.join(f'<td>{inner(x).strip()}</td>' for x in r)+'</tr>' for r in rows)+'</table><div style="margin:0 0 8px 0"></div>'
def block(e,hi):
    if isinstance(e,NavigableString): 
        s=str(e).strip(); return f'<p style="margin:4px 0">{s}</p>' if s else ''
    k=e.get('class') or []
    if 'tw' in k: return table(e,hi)
    if 'box' in k:
        bg,c=BOX[[x for x in k if x in BOX][0]]; t=e.select_one('.t'); h=txt(t) if t else ''
        if t: t.extract()
        return f'<div style="background-color:{bg};color:#1E293B;padding:10px;margin:8px 0 12px 0">'+(f'<div style="font-weight:700;color:{c}">{h}</div>' if h else '')+inner(e).strip()+'</div>'
    if 'g' in k: return ''.join(f'<div style="margin:0 0 5px 0">{" ".join(("<b>"+txt(c)+".</b>") if c.name=="b" and txt(c).isdigit() else inner(c) if not isinstance(c,NavigableString) else str(c).strip() for c in d.children).strip()}</div>' for d in e.find_all('div',recursive=False))
    if e.name in('h3','h4'): return f'<{e.name}>{txt(e)}</{e.name}>'
    if e.name in('ol','ul'): return f'<{e.name}>'+''.join(f'<li>{inner(x).strip()}</li>' for x in e.find_all('li',recursive=False))+f'</{e.name}>'
    if 'pq' in k: return 'PQ'
    if e.name=='p' or not e.find(['table','h3','h4','p','ol','ul','div']): s=inner(e).strip(); return f'<p style="margin:4px 0 8px 0">{s}</p>' if s else ''
    return ''.join(block(c,hi) for c in e.children)
def find(e,out):
    for c in e.children:
        if isinstance(c,NavigableString): out.append(c); continue
        if c.name!='h2' and c.name in('div','section') and c.find('h2'): find(c,out)
        else: out.append(c)
def chapter(page):
    s=BeautifulSoup(open(f'{P}/{page}.html',encoding='utf8').read(),'html.parser'); hi=s.select_one('.un')['lang']=='hi'; a=s.article; flat=[]; find(a,flat); parts=[['','']]
    for e in flat:
        if getattr(e,'name',None)=='h2': parts.append([txt(e),'']); continue
        pq=e if getattr(e,'name',None) and 'pq' in (e.get('class') or []) else (e.select_one('.pq') if getattr(e,'name',None) else None)
        if pq:
            q=[(re.sub(r'^\d+\.\s*','',txt(d.summary)),inner(d.p)) for d in pq.find_all('details')]
            parts[-1][1]=''.join(f'<p style="margin:0 0 8px 0"><b>{i}.</b> {x}</p>' for i,(x,_) in enumerate(q,1))
            parts.append(['उत्तर' if hi else 'Answers',''.join(f'<p style="margin:0 0 6px 0"><b>{i}.</b> {y}</p>' for i,(_,y) in enumerate(q,1))]); last=True; continue
        parts[-1][1]+=block(e,hi)
    h=re.sub(r'\s*(?:नोट्स:.*|Notes for.*)$','',txt(s.h1)); n=txt(s.select_one('.unh .big b'))
    return {'n':0,'title':h,'sub':f'{n} पूछे गए प्रश्न' if hi else f'{n} asked questions'},{'parts':[{'title':t,'html':x} for t,x in parts if x.strip()]},s
FIG='https://trickyssc.com/flutter_app/notes/fig/'; FIGS=[]   # (file name, svg) drawn to PNG at the end
NAME={c['f']:(c['en'],c['hi']) for x in _src for c in x['items'] if c['f']}
CHROME='header,nav,footer,script,style,.crumb,.crumbs,.langbar,.pdfbox,.toc,.tiles,.cta,.idx,.faq,.site-foot,.foot,.q,.ans,details.pq,h1'
PRAC=re.compile(r'Practi[cs]e|अभ्यास|Frequently asked|अक्सर पूछे')
SSCH=re.compile(r'^SSC CGL, CHSL और CPO के लिए | for SSC CGL, CHSL and CPO$')   # heading of an SSC page, not for the UP Police notes
def tricky(page):
    """SSC Tricky Notes / chapter notes pages (four layouts): one part per h2; practice questions and links left out; figures as PNG"""
    up=page; page=SRC.get(page,page); f=next(x for x in (f'{P}/_tricky/{page}.html',f'{ROOT}/{page}.html') if os.path.exists(x))
    s=BeautifulSoup(open(f,encoding='utf8').read(),'html.parser'); hi=page.endswith('-hi')
    root=s.select_one('.tn') or s.select_one('.wrap'); [x.extract() for x in root.select(CHROME+',a.topbtn')]
    for x in list(root.find_all(['div','section'])):   # a card or section that is only practice links
        h=x.find(['h2','h3'])
        if h and PRAC.search(txt(h)) and x.find('a') and not x.find(['table','ul','ol']) and len(txt(x))<400: x.extract()
    for x in root.select('.box,.callout'):   # "Where it comes in CGL": an SSC line, not for the UP Police notes
        k=x.find(class_=['t','tag'])
        if k and 'trick' not in (x.get('class') or []) and re.search(r'CGL|SSC',txt(k)): x.extract()
    for o in root.select('.ov'): o.replace_with(''.join(ch+'\u0305' for ch in o.get_text()))   # recurring-decimal bar: 0.3̅
    for b in root.find_all(['b','strong']):   # "<b>Rule</b><span>text</span>" must not join into one word
        n=b.next_sibling
        if n is not None and not isinstance(n,NavigableString): b.insert_after(' ')
    st={'skip':False,'k':0}; parts=[['','']]
    BLK=['table','svg','h2','h3','h4','h5','p','ul','ol','div','section','details','summary','pre']
    def conv(e):
        if isinstance(e,NavigableString):
            t=str(e).strip(); return f'<p style="margin:4px 0 8px 0">{t}</p>' if t and e.parent.name not in('svg','text') else ''
        c=e.get('class') or []
        if 'box' in c or 'callout' in c:
            KM={'concept':'key','def':'key','map':'key','example':'ex','shortcut':'trick','short':'trick','hook':'trick'}
            k=next((KM.get(x,x) for x in c if KM.get(x,x) in BOX),'key'); bg,col=BOX[k]
            t=next((x for x in e.find_all(['span','b'],recursive=False) if set(x.get('class') or [])&{'t','tag'}),None); h=txt(t) if t else ''
            if t: t.extract()
            body=inner(e).strip() if not e.find(BLK) else ''.join(conv(x) for x in e.children)
            return f'<div style="background-color:{bg};color:#1E293B;padding:10px;margin:8px 0 12px 0">'+(f'<div style="font-weight:700;color:{col}">{h}</div>' if h else '')+body+'</div>'
        if e.name=='svg':
            st['k']+=1; name=f'{page}-{st["k"]}.png'; FIGS.append((name,str(e))); w=int(float(re.sub(r'[^0-9.]','',e.get('width') or '') or 520))
            return f'<p style="margin:6px 0 10px 0"><img src="{FIG}{name}" width="{min(w,600)}" style="max-width:100%;height:auto" alt="figure {st["k"]}"></p>'
        if e.name=='table':
            rs=e.find_all('tr'); th=rs[0].find_all('th') if rs and not rs[0].find('td') else []; body=rs[1:] if th else rs
            cap=e.find('caption'); cap=f'<p style="margin:4px 0 4px 0"><b>{inner(cap).strip()}</b></p>' if cap else ''
            tw=BeautifulSoup('<div class="tw"><table><thead><tr>'+''.join(f'<th>{x.decode_contents()}</th>' for x in th)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{d.decode_contents()}</td>' for d in r.find_all(['td','th']))+'</tr>' for r in body)+'</tbody></table></div>','html.parser').div
            return cap+table(tw,hi)
        if e.name in('h2','h3','h4','h5'): return f'<h4>{txt(e)}</h4>'
        if e.name in('ul','ol'): return block(e,hi)
        if e.name in('p','pre') or not e.find(BLK):
            x=inner(e).strip(); return f'<p style="margin:4px 0 8px 0">{x}</p>' if x else ''
        return ''.join(conv(x) for x in e.children)
    def walk(e):
        if not isinstance(e,NavigableString):
            c=e.get('class') or []
            if e.name=='h2':
                st['skip']=bool(PRAC.search(txt(e)))
                if not st['skip']: parts.append([SSCH.sub('',txt(e)),''])
                return
            if st['skip']:   # inside a practice part: only note boxes stay (they go to the part before)
                if 'box' in c: parts[-1][1]+=conv(e)
                elif e.find(class_='box'): [walk(x) for x in list(e.children)]
                return
            if e.find('h2') and 'box' not in c: [walk(x) for x in list(e.children)]; return
        elif st['skip']: return
        parts[-1][1]+=conv(e)
    for x in list(root.children): walk(x)
    en,hn=NAME[up[:-3] if hi else up]
    return {'n':0,'title':hn if hi else en,'sub':''},{'parts':[{'title':t,'html':x} for t,x in parts if x.strip()]},root
if MAIN:
    def words(x): return re.findall(r'[\w\u0900-\u097f]+',x)
    for d,ls in SETS.items():
        os.makedirs(f'{OUT}/{d}',exist_ok=True); items=[]
        for n,page in ls:
            it,js,s=(tricky if page in TRICKY else chapter)(page); it['n']=n; items.append(it)
            if True:  # two tabs, Hindi and English: the group is written under each chapter
                g=group(n,d)
                if 401<=n<=414: it['title']=EN_HIN[n-401]; it['sub']='General Hindi (in Hindi) · '+re.search(r'\d+',it['sub'])[0]+' asked questions'
                elif page in TRICKY: it['sub']=g[0 if n<300 else 1]+(' · ट्रिकी नोट्स' if n<300 else ' · Tricky Notes')
                else: it['sub']=g[0 if n<300 else 1]+' · '+it['sub']
            # nothing may be lost: every word of the web page is in the app copy
            if page in TRICKY:
                W0=BeautifulSoup(str(s),'html.parser'); [x.extract() for x in W0.select('svg,h2')]
                for x in W0.find_all(string=re.compile(r'Tap a question|उत्तर देखने')): x.extract()
            else: W0=BeautifulSoup(open(f'{P}/{page}.html',encoding='utf8').read(),'html.parser').article
            for x in W0.select('thead,h2,.pq summary b')+[y for y in W0.select('p.lg') if 'टैप' in txt(y) or 'Tap a' in txt(y)]: x.extract()
            A=collections.Counter(words(W0.get_text(' '))); B=collections.Counter(words(BeautifulSoup(' '.join(p['title']+' '+p['html'] for p in js['parts']),'html.parser').get_text(' ')))
            miss={k:v-B[k] for k,v in A.items() if v>B[k] and len(k)>1}
            json.dump(js,open(f'{OUT}/{d}/{n}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
            print(d,n,it['title'],it['sub'],len(js['parts']),'|'.join(p['title'][:14] for p in js['parts'][-2:]),os.path.getsize(f'{OUT}/{d}/{n}.json')//1024,'KB',list(miss.items())[:9])
        json.dump({'items':items},open(f'{OUT}/{d}/index.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
    if FIGS:
        from playwright.sync_api import sync_playwright
        import shutil
        os.makedirs(f'{OUT}/fig',exist_ok=True)
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium') or None,args=['--no-sandbox']); g=b.new_page(device_scale_factor=2)
            for name,svg in dict(FIGS).items():
                g.set_content(f'<html><body style="margin:0;background:#fff">{svg}</body></html>'); g.query_selector('svg').screenshot(path=f'{OUT}/fig/{name}')
            b.close()
        print(len(dict(FIGS)),'figures')
    # Study Notes screen (catalog "open": "notes"): every subject and chapter. n = number of the chapter's practice test; once given it
    # never changes (kept from flutter_app/notes/<exam>/subjects.json, third argument = that folder)
    OLD=sys.argv[3] if len(sys.argv)>3 else ''
    BASE={'Mental Aptitude':900,'Constitution':0,'BNS and BNSS':20,'Human Rights, Police and PIL':40,'Special Acts':100,'General Hindi':200,'General Knowledge':500,'UP GK':600,'Numerical Ability':700,'Reasoning':800}
    for p,d,app in (('si','up-si-notes','up-si'),('con','up-constable-notes','up-constable')):
        src=json.load(open(f'{P}/subjects-src.json',encoding='utf8'))[p]; num={page:n for n,page in SETS[d]}
        old={}; of=f'{OLD}/{app}/subjects.json'
        if OLD and os.path.exists(of): old={(s['en'],c['en']):c['n'] for s in json.load(open(of,encoding='utf8'))['subjects'] for c in s['items']}
        used=set(old.values()); out=[]
        for s in src:
            items=[]
            for c in s['items']:
                f=c['f']; hi=num.get(f+'-hi') or (num.get(f) if f else None); n=None
                law=bool(f) and f+'-hi' in num; hin=bool(f) and not law and f in num
                hiN=num[f+'-hi'] if law else next(k for k,v in SETS[d] if v==f) if hin else 0; enN=num[f] if law else 0
                n=hiN or old.get((s['en'],c['en']))
                if n is None:
                    n=BASE[s['en']]+1
                    while n in used: n+=1
                used.add(n); it={'n':n,'en':c['en'],'hi':c['hi']}
                if hiN: it['hiN']=hiN
                if enN: it['enN']=enN
                if c['q']: it['sub']=f"{c['q']} asked questions"
                if f and not hiN: it['url']=f'https://trickyssc.com/{f}.html'
                items.append(it)
            out.append({'en':s['en'],'hi':s['hi'],'sec':s.get('sec',0),'secEn':s.get('secEn',''),'secHi':s.get('secHi',''),'items':items})
        ns=[c['n'] for s in out for c in s['items']]; assert len(ns)==len(set(ns))
        json.dump({'subjects':out},open(f'{OUT}/{d}/subjects.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
        print(app,len(ns),'chapters',sum(1 for s in out for c in s['items'] if c.get('hiN') or c.get('url')),'ready',[ (s['en'],s['items'][0]['n'],s['items'][-1]['n']) for s in out])
