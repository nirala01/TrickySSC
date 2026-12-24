"""TSSC-SSCNOTES-APP-V1 (21 Dec 2026): Study Notes for every SSC and Railway course in the app (catalog card "notes",
"read": "flutter_app/notes/ssc"). Made from the website's study notes hub, ssc-cgl-study-notes.html, and its pages:
    python3 flutter_app/tool/ssc_notes_json.py            (run from the repo root; writes flutter_app/notes/ssc/)
subjects.json  the Study Notes screen: sections, subjects, chapters; "enFirst" opens English first (app builds from 21 Dec)
<n>.json       one chapter {"parts": [{"title", "html"}]}; index.json = every chapter, for an app too old for the notes screen
A subject with "for": [exam ids] shows only in those courses (Finance and Accounts = SSC CGL only; older apps show it everywhere).
A page holding many chapters (Polity, Physics, Chemistry, Biology, Computer, Finance) becomes one app chapter per chapter.
The conversion is shared with the UP Police notes (flutter_app/tool/up_notes_json.py)."""
import os, re, sys, json, html as H, collections
from bs4 import BeautifulSoup, NavigableString
TOOL = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(f'{TOOL}/../..')
sys.path.insert(0, TOOL)
import up_notes_json as U   # imported, not run: only its converters
OUT = f'{ROOT}/flutter_app/notes/ssc'
HUB = f'{ROOT}/ssc-cgl-study-notes.html'
txt = U.txt

def hub_rows(sec):
    s = open(HUB, encoding='utf8').read(); a = s.index(f'id="{sec}"'); b = s.index('</details>', a)
    out = []
    for live, name, rest in re.findall(r'<li class="topic( live)?">.*?<span class="t-name">(.*?)</span>(.*?)</li>', s[a:b], re.S):
        hrefs = [h.strip('/').replace('.html', '') for h in re.findall(r'href="([^"]+)"', rest)]
        en = next((h for h in hrefs if not h.endswith('-hi')), ''); hi = next((h for h in hrefs if h.endswith('-hi')), '')
        out.append((H.unescape(name), en if live else '', hi if live else ''))
    return out

def h1(page):
    s = BeautifulSoup(open(f'{ROOT}/{page}.html', encoding='utf8').read(), 'html.parser'); h = s.find('h1')
    t = txt(h) if h else ''
    t = re.sub(r'\s*(नोट्स|Notes)\b.*$', '', re.sub(r'\s*[—–:|].*$', '', t)).strip()
    t = re.sub(r'^SSC\s+(परीक्षाओं|परीक्षा)\s+के\s+लिए\s+', '', t)
    return re.sub(r'\s*\([A-Za-z][A-Za-z &,\-]*\)\s*$', '', t).strip()   # "(Number System)" after the Hindi name

def parts_of(el, hi, head='h2'):
    """el's content as parts, one per <head>"""
    flat = []; U.find(el, flat); parts = [['', '']]
    for e in flat:
        if getattr(e, 'name', None) == head: parts.append([txt(e), '']); continue
        if getattr(e, 'name', None) in ('details',) and 'pq' in (e.get('class') or []): continue
        parts[-1][1] += U.block(e, hi)
    # practice questions are not part of the notes in the app (TSSC-STUDYNOTES-V2)
    return {'parts': [{'title': t, 'html': x} for t, x in parts if x.strip() and not U.PRAC.search(t) and not re.search(r'MCQ', t)]}

def un_page(page):
    """a notes page of the website's own GK layout (article in .un)"""
    s = BeautifulSoup(open(f'{ROOT}/{page}.html', encoding='utf8').read(), 'html.parser')
    a = s.select_one('.un article') or s.article
    for x in a.select('.box.key'):   # the "how to read this sheet" box talks about the website page
        if re.search(r'How to read|कैसे पढ़', txt(x)): x.extract()
    return parts_of(a, page.endswith('-hi'))

def chap_pages(page):
    """a page whose chapters are closed boxes (details.chap): [(title, notes)]"""
    s = BeautifulSoup(open(f'{ROOT}/{page}.html', encoding='utf8').read(), 'html.parser'); hi = page.endswith('-hi'); out = []
    for d in s.select('details.chap'):
        t = d.summary; t.i.extract(); title = txt(t); cb = d.select_one('.cb')
        # a chapter of h3 sections: a "Practice MCQs" section and what follows it up to the next h3 is left out
        out.append((title, parts_of(cb, hi, 'h2' if cb.find('h2') else 'h3')))
    return out

def tricky(page, en, hi):
    base = page[:-3] if page.endswith('-hi') else page
    U.NAME[base] = (en, hi); U.SRC.pop(page, None)
    _, js, _ = U.tricky(page)
    return js

# ---------------------------------------------------------------- the chapters
FILES = {}       # number -> notes
def put(js):
    n = len(FILES) + 1; FILES[n] = js; return n

def pair_rows(sec, conv):
    items = []
    for name, en, hi in hub_rows(sec):
        it = {'en': name, 'hi': h1(hi) if hi else ''}
        if en: it['enN'] = put(conv(en, name, it['hi']))
        if hi: it['hiN'] = put(conv(hi, name, it['hi']))
        items.append(it)
    return items

def by_layout(page, en, hi):
    s = open(f'{ROOT}/{page}.html', encoding='utf8').read()
    if 'class="np-wrap un"' in s and 'details class="chap"' not in s: return un_page(page)
    return tricky(page, en, hi)

subjects = []
def subject(en, hi, sec, secEn, secHi, items, only=None):
    s = {'en': en, 'hi': hi, 'sec': sec, 'secEn': secEn, 'secHi': secHi, 'items': items}
    if only: s['for'] = only
    subjects.append(s)

subject('Quantitative Aptitude', 'गणित', 1, 'Quantitative Aptitude', 'गणित', pair_rows('quant', by_layout))
subject('Reasoning', 'तर्कशक्ति', 2, 'General Intelligence and Reasoning', 'सामान्य बुद्धि और तर्कशक्ति', pair_rows('reasoning', by_layout))
subject('English', 'अंग्रेज़ी', 3, 'English Language', 'अंग्रेज़ी भाषा', pair_rows('english', by_layout))

gk = {n: (n, en, hi) for n, en, hi in hub_rows('gk')}
def gk_items(names):
    items = []
    for nm in names:
        _, en, hi = gk[nm]; it = {'en': nm, 'hi': h1(hi) if hi else ''}
        if en: it['enN'] = put(un_page(en))
        if hi: it['hiN'] = put(un_page(hi))
        items.append(it)
    return items
def chap_items(en_page, hi_page=''):
    E = chap_pages(en_page); Hh = chap_pages(hi_page) if hi_page else []
    assert not Hh or len(Hh) == len(E), (en_page, len(E), len(Hh))
    items = []
    for i, (t, js) in enumerate(E):
        it = {'en': t, 'hi': Hh[i][0] if Hh else '', 'enN': put(js)}
        if Hh: it['hiN'] = put(Hh[i][1])
        items.append(it)
    return items
GA = ('General Awareness', 'सामान्य जागरूकता')
subject('History', 'इतिहास', 4, *GA, gk_items(['Ancient and Medieval History', 'Modern History and Freedom Struggle']))
subject('Indian Polity', 'भारतीय राजव्यवस्था', 4, *GA, chap_items('indian-polity-constitution-notes', 'indian-polity-constitution-notes-hi'))
subject('Geography', 'भूगोल', 4, *GA, gk_items(['Geography of India', 'World Geography, Capitals, Currencies']))
subject('Economy', 'अर्थव्यवस्था', 4, *GA, gk_items(['Economy, Banking and GST']))
subject('Physics', 'भौतिक विज्ञान', 4, *GA, chap_items('physics-notes'))
subject('Chemistry', 'रसायन विज्ञान', 4, *GA, chap_items('chemistry-notes'))
subject('Biology', 'जीव विज्ञान', 4, *GA, chap_items('biology-notes'))
subject('General Science', 'सामान्य विज्ञान', 4, *GA, gk_items(['General Science']))
subject('Art and Culture', 'कला और संस्कृति', 4, *GA, gk_items(['Art, Culture, Dance, Festivals']))
subject('Static GK', 'स्थैतिक सामान्य ज्ञान', 4, *GA, gk_items(['Books and Authors', 'Important Days', 'Awards and Honours', 'Sports', 'Organisations and Headquarters', 'Government Schemes']))
comp = chap_items('computer-awareness-complete-notes')
comp.append({'en': 'Computer Awareness in Hindi (one page)', 'hi': 'कंप्यूटर जागरूकता (हिंदी नोट्स)', 'hiN': put(un_page('computer-awareness-notes-hi'))})
subject('Computer Awareness', 'कंप्यूटर जागरूकता', 5, 'Computer Knowledge', 'कंप्यूटर ज्ञान', comp)
subject('Finance and Accounts', 'वित्त और लेखा', 6, 'Finance and Accounts (AAO, Paper III)', 'वित्त और लेखा (AAO, पेपर III)',
        chap_items('financial-accounting-notes'), only=['ssc-cgl'])

# Hindi of the science chapters (24 Dec 2026): numbered after everything else, so the numbers already on students' phones stay the same
for s in subjects:
    if s['en'] in ('Physics', 'Chemistry', 'Biology'):
        H2 = chap_pages(s['en'].lower() + '-notes-hi')
        assert len(H2) == len(s['items']), s['en']
        for it, (t, js) in zip(s['items'], H2): it['hi'] = t; it['hiN'] = put(js)

# ---------------------------------------------------------------- write
n = 0
for s in subjects:
    for it in s['items']:
        n += 1; it['n'] = n
        if not it['hi']: del it['hi']
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    if f.endswith('.json'): os.remove(f'{OUT}/{f}')
for k, js in FILES.items():
    assert js['parts'], k
    json.dump(js, open(f'{OUT}/{k}.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
json.dump({'enFirst': True, 'subjects': subjects}, open(f'{OUT}/subjects.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
idx = [{'n': it.get('enN') or it.get('hiN'), 'title': it['en'], 'sub': s['en']} for s in subjects for it in s['items'] if it.get('enN') or it.get('hiN')]
json.dump({'items': idx}, open(f'{OUT}/index.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
if U.FIGS:   # figures of the maths and reasoning pages, drawn once to PNG (kept when already there)
    from playwright.sync_api import sync_playwright
    import shutil
    fig = f'{ROOT}/flutter_app/notes/fig'; os.makedirs(fig, exist_ok=True)
    todo = {k: v for k, v in dict(U.FIGS).items() if not os.path.exists(f'{fig}/{k}')}
    if todo:
        with sync_playwright() as pw:
            b = pw.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium') or None, args=['--no-sandbox'])
            g = b.new_page(device_scale_factor=2)
            for name, svg in todo.items():
                g.set_content(f'<html><body style="margin:0;background:#fff">{svg}</body></html>'); g.query_selector('svg').screenshot(path=f'{fig}/{name}')
            b.close()
    print(len(U.FIGS), 'figures,', len(todo), 'new')
size = sum(os.path.getsize(f'{OUT}/{f}') for f in os.listdir(OUT))
print(len(FILES), 'notes files,', sum(len(s['items']) for s in subjects), 'chapters,', size // 1024, 'KB')
for s in subjects: print(f"  {s['en']}: {sum(1 for c in s['items'] if c.get('enN') or c.get('hiN'))}/{len(s['items'])}")
