import re,glob,html,sys,os,shutil
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(HERE+'/../../..')
OUT=HERE+'/../out'; os.makedirs(OUT,exist_ok=True)
sys.path.insert(0,ROOT+'/telegram-notes/src')
import lib
B=ROOT+'/pyq-kits/upsi/'
rd=open(B+'README.md',encoding='utf8').read()
mp=dict(re.findall(r'\|\s*(20\d\d/s\d+)\s*\|\s*([^|]+?)\s*\|',rd))
IDX={}  # every tag a chapter uses must exist here, or the build stops
for s in glob.glob(B+'20*/s*/'):
    k=s[len(B):-1]
    for f in glob.glob(s+'src_*.txt'):
        for b in re.split(r'\n(?=\[Q\d+\])',open(f,encoding='utf8').read()):
            q=re.search(r'\[Q(\d+)\]',b); m=re.search(r'META:\s*(.+)',b)
            if q and m:
                a=re.search(r'ANS:\s*([A-D])',b); o=re.search('\n'+a[1]+r':\s*(.*)',b)
                IDX[f'{mp[k]} Q{q[1]}']=(m[1].split(';')[-1].strip(),(o[1] if o else '')[:90])
for f in glob.glob(ROOT+'/pyq/up-police-constable-*june-2026*.html'):
    d,s=re.search(r'constable-(\d+)-june-2026-shift-(\d)',f).groups(); t=open(f,encoding='utf8').read()
    for a in re.findall(r'<article class="pyq-q">(.*?)</article>',t,re.S):
        q=re.search(r'Q(\d+)',a)[1]; qs=re.findall(r'pyq-qtext">(.*?)</p>',a,re.S)
        if qs: IDX[f'C {d} Jun S{s} Q{q}']=(re.sub('<.*?>','',html.unescape(qs[-1]))[:120],'')
LOG=[]
MH={'Mar':'मार्च','Nov':'नव.','Dec':'दिस.','Jun':'जून'}
def key(r):
    c=r.startswith('C '); d,m=re.search(r'(\d+) (\w{3})',r).groups()
    y=2026 if m in('Mar','Jun') else 2021
    return (y,0 if c else 1,int(d))
def tag(refs,lang,ctx=''):
    refs=[r.strip() for r in refs.split(',')] if refs else []
    if not refs: return '<span class="no">–</span>'
    for r in refs:
        assert r in IDX,('NOT FOUND',r,ctx); LOG.append((ctx,r,IDX[r]))
    refs.sort(key=key,reverse=True); r=refs[0]
    c=r.startswith('C '); d,m,s=re.search(r'(\d+) (\w{3}) (S\d)',r).groups(); y=26 if m in('Mar','Jun') else 21
    mm=MH[m] if lang=='hi' else m
    n=f' <b class="n">×{len(refs)}</b>' if len(refs)>1 else ''
    return f'<span class="tg {"c" if c else ("a" if y==26 else "b")}">{int(d)} {mm} {y} {s}</span>{n}'
CSS=lib.CSS+"""
body{font-size:9.6pt;line-height:1.42}body.hi{line-height:1.55}
.mast{padding:12px 16px 11px;margin-bottom:8px}.mast h1{font-size:18pt}
h2{font-size:11.5pt;margin:11px 0 6px;padding:4px 10px}
table{font-size:9.2pt;margin:5px 0}th,td{padding:3.5px 7px}
td.k{font-weight:700;color:#1F2A44;white-space:nowrap}td.t,th.t{width:1%;white-space:nowrap}
.tg{display:inline-block;font-size:7.6pt;font-weight:700;border-radius:10px;padding:0 7px;white-space:nowrap;line-height:1.75}
.tg.a{background:#F26B1D;color:#fff}.tg.b{background:#e6ecf5;color:#1F2A44}.tg.c{background:#dff3e6;color:#1d6b3c}
.n{font-size:8pt;color:#b3261e}.no{color:#9aa7b8}
.box{padding:6px 11px;margin:7px 0}
.lg{font-size:8.6pt;color:#5a6675;margin:4px 0}
.g{display:grid;grid-template-columns:repeat(3,1fr);gap:0 10px;font-size:9pt;margin:5px 0}
.g div{border-bottom:1px solid #e3e8ef;padding:2.6px 0;display:flex;gap:6px;break-inside:avoid}
.g b{color:#F26B1D;min-width:40px;flex:none}.g i{margin-left:auto;font-style:normal;color:#b3261e;font-weight:700;font-size:8pt}
body.hi.tight{line-height:1.45}
.tight{font-size:9.2pt;line-height:1.34}.tight table{font-size:8.9pt}.tight th,.tight td{padding:2.6px 7px}.tight h2{margin:8px 0 5px;padding:3px 10px}.tight .box{margin:5px 0;padding:5px 11px}.tight .q{margin:2px 0}.tight .end{margin-top:7px;padding-top:5px}
.q{margin:4px 0}.src{font-size:8pt;color:#5a6675;margin-top:8px}
"""
def T(head,rows): # rows: cells list, last = tag html
    h=''.join(f'<th{" class=t" if i==len(head)-1 else ""}>{x}</th>' for i,x in enumerate(head))
    r=''.join('<tr>'+''.join(f'<td class="{"k" if i==0 else ("t" if i==len(row)-1 else "")}">{c}</td>' for i,c in enumerate(row))+'</tr>' for row in rows)
    return f'<table><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table>'
def page(title,sub,line,body,lang,tight=False):
    end={'en':'Practise free: <b>trickyssc.com</b> · Telegram: <b>t.me/trickyssc</b>','hi':'मुफ़्त अभ्यास: <b>trickyssc.com</b> · टेलीग्राम: <b>t.me/trickyssc</b>'}[lang]
    return f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body class="{lang}{" tight" if tight else ""}"><div class="mast"><div class="brand">TRICKY SSC</div><h1>{title}</h1><p>{sub}</p><p style="margin-top:3px">{line}</p></div>{body}<div class="end">{end}</div></body></html>'
def legend(lang,c=False):
    e='<span class="tg a">14 Mar 26 S1</span>'; b='<span class="tg b">13 Nov 21 S2</span>'
    if lang=='en': return f'<p class="lg">Tag = the latest SI shift that asked it: {e} 2026 paper, {b} 2021 paper. <b class="n">×3</b> = asked 3 times in our 27 papers.</p>'
    s=f'<p class="lg">टैग = जिस SI पाली में यह सबसे बाद में पूछा गया: {e.replace("Mar","मार्च")} 2026, {b.replace("Nov","नव.")} 2021. <b class="n">×3</b> = हमारे 27 SI पेपरों में 3 बार पूछा गया।</p>'
    if c: s=f'<p class="lg">टैग = सबसे हाल की पाली: {e.replace("Mar","मार्च")} SI 2026 · {b.replace("Nov","नव.")} SI 2021 · <span class="tg c">8 जून 26 S1</span> कांस्टेबल 2026. <b class="n">×2</b> = इन पेपरों में 2 बार पूछा गया।</p>'
    return s
def pdf(name,h):
    from playwright.sync_api import sync_playwright
    open(f'{OUT}/{name}.html','w',encoding='utf8').write(h)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=(shutil.which('google-chrome') or shutil.which('chromium') or None),args=['--no-sandbox']); g=b.new_page(); g.set_content(h,wait_until='load')
        g.pdf(path=f'{OUT}/{name}.pdf',format='A4',print_background=True,display_header_footer=True,header_template='<div></div>',footer_template=lib.FOOTER,margin={'top':'12mm','bottom':'15mm','left':'13mm','right':'13mm'}); b.close()
