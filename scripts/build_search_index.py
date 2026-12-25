"""Build search-index.json for the home page search box (TSSC-SEARCH-V2).

Reads every URL in sitemap*.xml and writes one small entry per page:
  u = path, t = title shown, s = extra searchable words, c = category, r = rank boost, d = date (CA pages)
Static pages: <title>, <h1> and meta description. PYQ paper links (test-*.html?paperId=...):
a title built from the link itself. Run by .github/workflows/build-search-index.yml.
"""
import html, json, os, re
from urllib.parse import urlparse, parse_qs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://trickyssc.com'
EXAM = {'ssc-cgl': 'SSC CGL', 'ssc-chsl': 'SSC CHSL', 'ssc-gd': 'SSC GD', 'ssc-mts': 'SSC MTS',
        'rrb-ntpc': 'RRB NTPC', 'rrb-ntpc-ug': 'RRB NTPC UG', 'rrb-sm': 'RRB Station Master',
        'rrb-station-master': 'RRB Station Master', 'rrb-section-controller': 'RRB Section Controller'}
TIER = {'tier1': 'Tier I', 'tier2': 'Tier II', 'cbt1': 'CBT-1', 'cbt2': 'CBT-2'}
MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']


def clean(x):
    x = html.unescape(re.sub(r'<[^>]+>', ' ', x or ''))
    return re.sub(r'\s+', ' ', x).strip()


def short_title(t):
    t = re.sub(r'\s*[|]\s*Tricky ?SSC.*$', '', t, flags=re.I)
    t = re.sub(r'\s*[-–—]\s*Tricky ?SSC\s*$', '', t, flags=re.I)
    if len(t) > 70:
        t = re.sub(r'\s*\([^)]{25,}\)', '', t)          # long bracket lists of counts
    if len(t) > 80:
        t = t[:78].rsplit(' ', 1)[0] + '…'
    return t


def category(path, title):
    p, t = path.lower(), title.lower()
    if p.startswith('/ca-archive/') or 'current-affairs' in p or p.startswith('/ca-'):
        return 'ca'
    if 'mock' in p or 'challenge' in p:
        return 'mock'
    if p.startswith('/pyq/') or p.startswith('/test-') or 'pyq' in p or 'previous-year' in p:
        return 'pyq'
    if 'chapter' in p or p.endswith('-questions.html'):
        return 'chapter'
    if 'notes' in p:
        return 'notes'
    if 'top-questions' in p:
        return 'top'
    if re.search(r'/(ssc|rrb|up-police)-[a-z-]*(20\d\d|\d+)\.html$', p) or re.search(r'/(ssc|rrb)-[a-z-]+\.html$', p) and ('syllabus' in p or 'pattern' in p or 'eligib' in p or 'salary' in p or 'cut' in p or len(p) < 26):
        return 'exam'
    return 'page'


def paper_entry(url):
    q = parse_qs(urlparse(url).query)
    g = lambda k: (q.get(k) or [''])[0]
    if g('lang') == 'hi':
        return None                                     # one entry per paper (the page has the Hindi switch)
    exam = EXAM.get(g('exam'), g('exam').upper())
    d = {'2022-03-06': '2023-03-06', '2022-03-07': '2023-03-07'}.get(g('heldOn'), g('heldOn'))   # TSSC-HELDFIX: CGL 2022 Tier II, uploaded with the wrong year
    if g('exam') == 'ssc-chsl' and g('tier') == 'tier2':
        d = {'2022-06-26': '2023-06-26', '2023-01-10': '2024-01-10'}.get(d, d)                      # TSSC-HELDFIX: the same for two CHSL Tier II papers
    if g('exam') == 'ssc-chsl' and g('tier') != 'tier2' and d.startswith('2022-03-'):
        d = '2023' + d[4:]                                                                          # CHSL 2022 Tier I was held in March 2023
    if g('exam') == 'ssc-cgl' and d.startswith('2020-08-'): d = '2021' + d[4:]                       # CGL 2020 Tier I
    if g('exam') == 'ssc-mts' and d.startswith('2025-02-'): d = '2026' + d[4:]                       # MTS 2025
    if g('exam') == 'rrb-group-d' and d.startswith(('2025-08-', '2024-01-')): d = '2026' + d[4:]     # Group D
    if g('exam') == 'rrb-group-d' and d.startswith(('2024-11-', '2024-12-')): d = '2025' + d[4:]
    try:
        y, m, dd = d.split('-'); ds = '%d %s %s' % (int(dd), MON[int(m) - 1], y)
    except Exception:
        ds = d
    tier = TIER.get(g('tier'), g('tier'))
    t = '%s %s %s PYQ · %s %s' % (exam, g('year'), tier, ds, g('shift').replace('-', ' '))
    s = 'previous year paper question paper %s %s' % (d, g('shift'))
    path = url.replace(SITE, '')
    return {'u': path, 't': re.sub(r'\s+', ' ', t).strip(), 's': s, 'c': 'pyq', 'r': -2}


def page_entry(url):
    path = urlparse(url).path or '/'
    f = os.path.join(ROOT, path.lstrip('/') or 'index.html')
    if f.endswith('/'):
        f += 'index.html'
    if not os.path.isfile(f) and os.path.isfile(f + '.html'):
        f += '.html'                                        # extensionless URL (GitHub Pages serves name.html)
    if not os.path.isfile(f):
        return None
    s = open(f, encoding='utf-8', errors='replace').read(400000)
    if re.search(r'<meta[^>]+name="robots"[^>]+noindex', s, re.I):
        return None
    tm = re.search(r'<title>(.*?)</title>', s, re.S | re.I)
    dm = re.search(r'<meta\s+name="description"\s+content="(.*?)"', s, re.S | re.I)
    hm = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S | re.I)
    title = clean(tm.group(1)) if tm else ''
    h1 = clean(hm.group(1)) if hm else ''
    desc = clean(dm.group(1)) if dm else ''
    if not title and not h1:
        return None
    full = short_title(title or h1)
    t, x = full, ''
    m = re.match(r'^(.{10,}?)\s+[–—-]\s+(.+)$', full)            # "Head – tail": show the head, keep the tail as a sub-line
    if m and not re.search(r'\d{1,2} \w+ 20\d\d$', m.group(1)):
        t, x = m.group(1), m.group(2)
    rp = path if path.endswith('.html') or path.endswith('/') else path + '.html'   # rules below look at the .html name
    e = {'u': path, 't': t, 's': ' '.join(y for y in (x, h1 if h1 not in full else '', desc[:220]) if y), 'c': category(rp, full)}
    if x:
        e['x'] = x[:70]
    p = rp.lower()
    if re.fullmatch(r'/(ssc-(cgl|chsl|mts|gd|cpo)|rrb-(ntpc|ntpc-ug|station-master)|up-police-(constable|si)-2026)\.html', p):
        e['r'] = 4                                                   # exam hubs first
    elif re.fullmatch(r'/(ssc-(cgl|chsl|mts|gd|cpo)|rrb-(ntpc|ntpc-ug|station-master))-(mock-test|pyq)\.html', p):
        e['r'] = 3                                                   # each exam's main mock / PYQ page
    elif re.search(r'-(mock-test|pyq|previous-year-questions|chapterwise|chapter-wise-test|chapter-wise-pyq|study-notes)\.html$', p) and re.search(r'(cgl|chsl|mts|gd|ntpc|station-master|cpo|chapterwise|study-notes)', p) or p in ('/top-questions.html', '/current-affairs.html', '/plans-and-passes.html', '/trickyssc-app.html'):
        e['r'] = 2
    elif re.search(r'/(privacy-policy|terms|disclaimer|refund-policy|delete-account)\.html$', p) or 'exam-date.html' in p and 'moved' in t.lower():
        e['r'] = -4
    elif e['c'] == 'pyq' and p.endswith('-pyq.html'):
        e['r'] = 1                                                   # chapter-wise PYQ pages
    if e['c'] == 'ca':
        m = re.search(r'(\d\d)-(\d\d)-(20\d\d)\.html$', path)
        if m:
            e['d'] = '%s-%s-%s' % (m.group(3), m.group(2), m.group(1))
            e['r'] = -3
    if path == '/':
        e['t'] = 'TrickySSC home'; e['r'] = -5
    return e


SUBJ_WORDS = {'quant': 'maths quant', 'reasoning': 'reasoning', 'english': 'english', 'gk': 'gk general awareness',
              'computer': 'computer', 'statistics': 'statistics jso', 'finance-economics': 'finance economics aao'}


def subject_map():
    """chapter page path -> subject words, read from the subject hub pages (ssc-cgl-<subject>-chapter-wise-test.html)."""
    out = {}
    for fn in os.listdir(ROOT):
        m = re.fullmatch(r'ssc-cgl-(.+)-chapter-wise-test\.html', fn)
        if not m or m.group(1) not in SUBJ_WORDS:
            continue
        for h in re.findall(r'href="(?:https://trickyssc\.com)?/?([a-z0-9-]+-questions\.html)"', open(os.path.join(ROOT, fn), encoding='utf-8', errors='replace').read()):
            out.setdefault('/' + h, SUBJ_WORDS[m.group(1)])
    return out


def main():
    subj = subject_map()
    urls = []
    for fn in sorted(os.listdir(ROOT)):
        if fn.startswith('sitemap') and fn.endswith('.xml'):
            urls += [html.unescape(u).strip() for u in re.findall(r'<loc>(.*?)</loc>', open(os.path.join(ROOT, fn), encoding='utf-8').read())]
    # pages the home page links to count too, even when a sitemap misses them
    home = open(os.path.join(ROOT, 'index.html'), encoding='utf-8', errors='replace').read()
    for h in re.findall(r'href="(?:https://trickyssc\.com)?/?([a-z0-9-]+\.html)"', home):
        if h not in ('login.html',):
            urls.append(SITE + '/' + h)
    seen, out = set(), []
    for u in urls:
        if not u.startswith(SITE) or 'admin' in u:
            continue
        e = paper_entry(u) if '?' in u and 'paperId=' in u else page_entry(u)
        key = re.sub(r'\.html$', '', e['u']) if e else ''
        if not e or key in seen:
            continue
        seen.add(key)
        extra = subj.get(e['u'], '')
        if e['c'] == 'notes':                                     # notes page -> subject of the matching chapter test
            slug = re.sub(r'-notes(-hi)?\.html$', '', e['u'].lstrip('/'))
            extra = next((v for k, v in subj.items() if slug and slug in k), '')
        if e['u'].endswith('-hi.html') or '/hi/' in e['u'] or re.search('[\u0900-\u097f]', e['t']):
            extra += ' hindi'
        if extra:
            e['s'] = (e.get('s', '') + ' ' + extra).strip()
        if not e.get('s'):
            e.pop('s', None)
        out.append(e)
    data = {'count': len(out), 'pages': out}          # no build date, so an unchanged site gives an unchanged file
    with open(os.path.join(ROOT, 'search-index.json'), 'w', encoding='utf-8') as fh:
        json.dump(data, fh, ensure_ascii=False, separators=(',', ':'))
    print('search-index.json:', len(out), 'pages')


if __name__ == '__main__':
    main()
