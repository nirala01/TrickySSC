"""Notes for the app (card "Notes", catalog "read"): makes app-cards/<folder>/index.json + <n>.json from the built web pages.
   python3 build_app.py PAGES_DIR OUT_DIR
Inline styles only, no border-radius with a one-side border (Flutter cannot draw that)."""
import sys,os,re,json,collections
from bs4 import BeautifulSoup,NavigableString
P,OUT=sys.argv[1:3]
LAW=['making-of-constitution','union-states-citizenship','fundamental-rights','directive-principles-duties','president-governor','parliament','prime-minister-chief-minister','supreme-court-high-court','panchayat-municipality','centre-state-relations','elections-commissions','constitution-amendments']
ACT=['it-act-cyber-crime','environment-wildlife-acts','income-tax','land-acquisition-revenue']
HIN=['varnamala-sangya-avyay','sandhi-samas-upsarg-pratyay','ling-vachan-karak','vilom-shabd','paryayvachi-anekarthi','ek-shabd-tatsam-tadbhav','muhavare-lokoktiyan','ras-chhand-alankar','vartani-vakya-shuddhi','hindi-sahitya-adikal-ritikal','hindi-sahitya-adhunik-kavya','hindi-sahitya-gadya','hindi-sahitya-puraskar','hindi-boliyan-rajbhasha']
hin=[(201+i,f'up-police-{x}-notes') for i,x in enumerate(HIN)]
EN_HIN=['Varnamala, Sangya to Avyay','Sandhi, Samas, Upsarg, Pratyay','Ling, Vachan, Karak, Vachya','Vilom and Samshrut Bhinnarthak','Paryayvachi and Anekarthi','Ek Shabd, Tatsam, Tadbhav','Muhavare and Lokoktiyan','Ras, Chhand, Alankar','Vartani and Vakya Shuddhi','Sahitya 1: Adikal to Ritikal','Sahitya 2: Modern Poetry','Sahitya 3: Prose','Sahitya 4: Awards','Sahitya 5: Bhasha and Rajbhasha']
SETS={'up-si-notes':[(1+i,f'up-police-si-{x}-notes-hi') for i,x in enumerate(LAW)]+[(101+i,f'up-police-si-{x}-notes-hi') for i,x in enumerate(ACT)]+hin+[(301+i,f'up-police-si-{x}-notes') for i,x in enumerate(LAW+ACT)]+[(401+i,f'up-police-{x}-notes') for i,x in enumerate(HIN)],
'up-constable-notes':[(1+i,f'up-police-constable-{x}-notes-hi') for i,x in enumerate(LAW)]+[(13,'up-police-constable-constitution-notes-hi')]+[(201+i,f'up-police-constable-{x}-notes') for i,x in enumerate(HIN)]+[(301+i,f'up-police-constable-{x}-notes') for i,x in enumerate(LAW)]+[(313,'up-police-constable-constitution-notes')]+[(401+i,f'up-police-constable-{x}-notes') for i,x in enumerate(HIN)]}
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
        elif c.name in('b','i','em','strong','u','sub','sup'): o+=f'<{c.name}>{inner(c)}</{c.name}>'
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
def words(x): return re.findall(r'[\w\u0900-\u097f]+',x)
for d,ls in SETS.items():
    os.makedirs(f'{OUT}/{d}',exist_ok=True); items=[]
    for n,page in ls:
        it,js,s=chapter(page); it['n']=n; items.append(it)
        if True:  # two tabs, Hindi and English: the group is written under each chapter
            if n<300: it['sub']=('संविधान' if n<100 else 'विशेष अधिनियम' if n<200 else 'सामान्य हिंदी')+' · '+it['sub']
            elif n<400: it['sub']=('Constitution' if n<313 or 'con' in d else 'Special Acts')+' · '+it['sub']
            else: it['title']=EN_HIN[n-401]; it['sub']='General Hindi (in Hindi) · '+re.search(r'\d+',it['sub'])[0]+' asked questions'
        # nothing may be lost: every word of the web page is in the app copy
        W0=BeautifulSoup(open(f'{P}/{page}.html',encoding='utf8').read(),'html.parser').article
        for x in W0.select('thead,h2,.pq summary b')+[y for y in W0.select('p.lg') if 'टैप' in txt(y) or 'Tap a' in txt(y)]: x.extract()
        A=collections.Counter(words(W0.get_text(' '))); B=collections.Counter(words(BeautifulSoup(' '.join(p['title']+' '+p['html'] for p in js['parts']),'html.parser').get_text(' ')))
        miss={k:v-B[k] for k,v in A.items() if v>B[k] and len(k)>1}
        json.dump(js,open(f'{OUT}/{d}/{n}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
        print(d,n,it['title'],it['sub'],len(js['parts']),'|'.join(p['title'][:14] for p in js['parts'][-2:]),os.path.getsize(f'{OUT}/{d}/{n}.json')//1024,'KB',list(miss.items())[:9])
    json.dump({'items':items},open(f'{OUT}/{d}/index.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
# Study Notes screen (catalog "open": "notes"): every subject and chapter. n = number of the chapter's practice test; once given it
# never changes (kept from flutter_app/notes/<exam>/subjects.json, third argument = that folder)
OLD=sys.argv[3] if len(sys.argv)>3 else ''
BASE={'Constitution':0,'BNS and BNSS':20,'Human Rights, Police and PIL':40,'Special Acts':100,'General Hindi':200,'General Knowledge':500,'UP GK':600,'Numerical Ability':700,'Reasoning':800}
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
        out.append({'en':s['en'],'hi':s['hi'],'items':items})
    ns=[c['n'] for s in out for c in s['items']]; assert len(ns)==len(set(ns))
    json.dump({'subjects':out},open(f'{OUT}/{d}/subjects.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
    print(app,len(ns),'chapters',sum(1 for s in out for c in s['items'] if c.get('hiN') or c.get('url')),'ready',[ (s['en'],s['items'][0]['n'],s['items'][-1]['n']) for s in out])
