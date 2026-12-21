"""TSSC-SSCGK-V1 (21 Dec 2026): SSC study-notes pages made from the UP Police GK and Constitution sheets.
   python3 build_ssc.py SRC_DIR OUT_DIR      (run from pyq-kits/up-notes with PYTHONPATH=src, like build_web.py)

Same sources as the UP Police notes, with everything about UP Police taken out: no paper tags, no "asked in"
column, no "Part 2: asked and likely" lists, no SI / Constable wording, no UP-only rows.
Writes <slug>-notes.html and <slug>-notes-hi.html; the SSC hub (ssc-cgl-study-notes.html) and sitemap are updated
by this script too (UPDATE_ROOT=1)."""
import sys, os, re, json, html
HERE = os.path.dirname(os.path.abspath(__file__))
SRC, OUT = sys.argv[1:3]
# the definitions of build_web.py (everything before its page loop)
_code = open(f'{HERE}/build_web.py', encoding='utf8').read()
exec(compile(_code[:_code.index('COUNT={}')], 'build_web.py', 'exec'))

S = 'https://trickyssc.com/'
HUB = 'ssc-cgl-study-notes.html'
# (UP source, SSC slug, hub name EN, icon, CW chapter test or '')
GKL = [
 ('constable_ancient_medieval_history', 'ancient-medieval-history', 'Ancient and Medieval History', '🏺'),
 ('constable_modern_history', 'modern-history', 'Modern History and Freedom Struggle', '🇮🇳'),
 ('making_constitution', 'polity-making-of-constitution', 'Polity 1: Making of the Constitution, Preamble, Schedules', '📜'),
 ('union_states', 'polity-union-states-citizenship', 'Polity 2: Union, States and Citizenship', '📜'),
 ('fundamental_rights', 'polity-fundamental-rights', 'Polity 3: Fundamental Rights and Writs', '📜'),
 ('dpsp_duties', 'polity-dpsp-duties', 'Polity 4: Directive Principles and Duties', '📜'),
 ('president', 'polity-president-governor', 'Polity 5: President, Vice President, Governor', '📜'),
 ('parliament', 'polity-parliament', 'Polity 6: Parliament', '📜'),
 ('pm_cm_legislature', 'polity-pm-cm-state-legislature', 'Polity 7: Prime Minister, Chief Minister, State Legislature', '📜'),
 ('supreme_court', 'polity-supreme-court-high-courts', 'Polity 8: Supreme Court and High Courts', '📜'),
 ('panchayats', 'polity-panchayats-municipalities', 'Polity 9: Panchayats and Municipalities', '📜'),
 ('centre_state', 'polity-centre-state-relations', 'Polity 10: Centre and State Relations', '📜'),
 ('elections_bodies', 'polity-elections-commissions', 'Polity 11: Elections and Commissions', '📜'),
 ('amendments', 'polity-constitution-amendments', 'Polity 12: Constitution Amendments', '📜'),
 ('constable_india_geography', 'geography-of-india', 'Geography of India', '🗺️'),
 ('constable_world_geography', 'world-geography', 'World Geography, Capitals, Currencies', '🌍'),
 ('constable_economy_banking_gst', 'economy-banking-gst', 'Economy, Banking and GST', '💰'),
 ('constable_general_science', 'general-science', 'General Science', '🔬'),
 ('constable_art_culture', 'art-culture', 'Art, Culture, Dance, Festivals', '🎭'),
 ('constable_books_authors', 'books-authors', 'Books and Authors', '📚'),
 ('constable_important_days', 'important-days', 'Important Days', '📅'),
 ('constable_awards_honours', 'awards-honours', 'Awards and Honours', '🏆'),
 ('constable_sports', 'sports', 'Sports', '🏅'),
 ('constable_organisations_hq', 'organisations-headquarters', 'Organisations and Headquarters', '🏛️'),
 ('constable_government_schemes', 'government-schemes', 'Government Schemes', '🏗️'),
]
COMP = [('constable_computer', 'computer-awareness', 'Computer Awareness: Hardware, Software, Internet', '🖥️'),
        ('constable_cyber_social_media', 'cyber-crime-social-media', 'Cyber Crime and Social Media', '🔐')]
HINAME = {n[5]: (n[2], n[3], n[4]) for n in N}

def drop_col(x):
    """remove the last ('Asked in' / 'PYQ' / 'कब पूछा') column of a table"""
    hs = re.findall(r'<th(?: [^>]*)?>(.*?)</th>', x, re.S)
    if not hs or strip(hs[-1]) not in ('Asked in', 'कब पूछा', 'PYQ', 'Asked', 'पूछा गया'): return x
    def cut(row):
        cells = list(re.finditer(r'<t([hd])(?: [^>]*)?>.*?</t\1>', row, re.S))
        if not cells: return row
        c = cells[-1]; return row[:c.start()] + row[c.end():]
    return re.sub(r'<tr[^>]*>.*?</tr>', lambda m: cut(m[0]), x, flags=re.S)

def clean(b, toc, l):
    # Part 2 of the GK sheets = the asked / likely lists of the first sheet: dropped, with its contents line
    m = re.search(r'<h2[^>]*id="p(\d+)"[^>]*>(?:Part 2|भाग 2)', b)
    if m:
        k = int(m[1]); b = b[:m.start()]; toc = toc[:k - 1]
    b = re.sub(r'<table>.*?</table>', lambda m: drop_col(m[0]), b, flags=re.S)
    b = re.sub(r'<tr class="r[aol]">', '<tr>', b)
    b = re.sub(r'<(a|span|i) class="tg [abcl]"[^>]*>.*?</\1>', '', b, flags=re.S)
    # the "how to read / use this sheet" box explains the paper tags
    b = re.sub(r'<div class="box key"><span class="t">(?:How to (?:read|use)|यह अध्याय कैसे|इस अध्याय को कैसे|कैसे पढ़ें|कैसे उपयोग)[^<]*</span>.*?</div>', '', b, flags=re.S)
    return b, toc

# UP-only rows: dropped in both languages (rows of the English and Hindi pages match one to one)
DROP_ROWS = {'UP Vidhan Sabha', 'UP laws', 'UP urban bodies', 'UP State Election Commission', 'UP panchayats now (December 2026)',
             'Uttar Pradesh', 'UPPSC', 'Other UP bodies'}
DROP_SEATS = ('polity-pm-cm-state-legislature', 'Seats')     # the UP seat numbers after delimitation
SWAP = [  # (English, Hindi) wording about UP only or about UP Police papers
 (r'<h3>Check yourself: [^<]*</h3>', '<h3>Check yourself</h3>'), (r'<h3>ख़ुद जाँचें: [^<]*</h3>', '<h3>ख़ुद जाँचें</h3>'),
 (r'; asked in 2021\)', ')'), (r'; 2021 में पूछा\)', ')'), (r' \(asked in 2021\)', ''), (r' \(2021 में पूछा\)', ''),
 (r'A 2021 paper asked the maximum as', 'Older answers give the maximum as'), (r'2021 के पेपर में अधिकतम', 'पुराने उत्तरों में अधिकतम'),
 (r'\. UP: 15% of 403 = at most <b>60</b> ministers', ''), (r'। UP: 403 का 15% = अधिकतम <b>60</b> मंत्री', ''),
 (r': in UP the <b>Mayor</b> presides over the corporation and is <b>directly elected</b>; the <b>Municipal Commissioner</b> \(an officer\) carries out its decisions', '; the <b>Municipal Commissioner</b> (an officer) carries out the decisions'),
 (r': उ\.प्र\. में नगर निगम की बैठक की अध्यक्षता <b>महापौर</b> करते हैं, <b>सीधे चुने</b> जाते हैं; <b>नगर आयुक्त</b> \(अधिकारी\) फ़ैसले लागू करता है', '; <b>नगर आयुक्त</b> (अधिकारी) फ़ैसले लागू करता है'),
 (r' and Assemblies \(UP: 84 SC, 2 ST\)', ' and Assemblies'), (r' और विधानसभा \(उ\.प्र\.: 84 SC, 2 ST\) में', ' और विधानसभा में'),
 (r'\. UP SHRC set up in 2002', ''), (r'। उ\.प्र\. SHRC 2002 में बना', ''),
]
UPHEAD = re.compile(r'\bUP\b|Uttar Pradesh|उत्तर प्रदेश|उ\.प्र')
def drop_up_sections(b, toc):
    """an h2 part or h3 section about Uttar Pradesh goes whole; h3 numbers are then counted again"""
    while True:
        m = next((m for m in re.finditer(r'<(h[23])[^>]*>(.*?)</\1>', b, re.S) if UPHEAD.search(strip(m[2]))), None)
        if not m: break
        lv = m[1]; stop = r'<h2[ >]' if lv == 'h2' else r'<h[23][ >]'
        n = re.compile(stop + r'|<div class="keep">').search(b, m.end())
        end = n.start() if n else len(b)
        if lv == 'h2':
            k = re.search(r'id="p(\d+)"', m[0]); k = int(k[1]) if k else 0
            if k: toc = [x for i, x in enumerate(toc) if i != k - 1]
        b = b[:m.start()] + b[end:]
    # parts were numbered p1..pk: give them their places again
    i = [0]
    def rn(m): i[0] += 1; return f'id="p{i[0]}"'
    b = re.sub(r'id="p\d+"', rn, b)
    j = [0]
    def h3(m): j[0] += 1; return f'<h3>{j[0]}. '
    b = re.sub(r'<h3>\d+\. ', h3, b)
    return b, toc

def rows_of(b): return list(re.finditer(r'<tr>.*?</tr>', b, re.S))
def first_cell(r): c = re.search(r'<t[dh][^>]*>(.*?)</t[dh]>', r, re.S); return strip(c[1]) if c else ''
def pair_fix(slug, en, hi):
    E, H = rows_of(en), rows_of(hi)
    assert len(E) == len(H), (slug, len(E), len(H))
    kill = [i for i, r in enumerate(E) if first_cell(r[0]) in DROP_ROWS or (slug, first_cell(r[0])) == DROP_SEATS]
    def cut(b, R):
        for i in reversed(kill): b = b[:R[i].start()] + b[R[i].end():]
        return b
    en, hi = cut(en, E), cut(hi, H)
    for x, y in SWAP: en = re.sub(x, y, en); hi = re.sub(x, y, hi)
    return en, hi, len(kill)

NAMEHI = {}
def update_root(root):
    """ssc-cgl-study-notes.html: the GK list in study order (Polity = the 12 Constitution chapters), the two computer
    chapters added to Computer; sitemap.xml gets every page. Rows that the daily Telegram notes fill later stay as 'soon'."""
    p = f'{root}/{HUB}'; s = open(p, encoding='utf8').read()
    live = lambda icon, name, slug: (f'<li class="topic live"><span class="t-ico">{icon}</span><span class="t-name">{html.escape(name, quote=False)}</span>'
                                     f'<span class="t-btns"><a class="t-btn en" href="/{slug}-notes.html">English</a><a class="t-btn hi" href="/{slug}-notes-hi.html">हिंदी</a></span></li>')
    soon = lambda name: f'<li class="topic"><span class="t-ico">&#8226;</span><span class="t-name">{html.escape(name, quote=False)}</span><span class="t-btns"><span class="t-btn soon">English</span><span class="t-btn soon">हिंदी</span></span></li>'
    def put(sec, rows, foot):
        nonlocal s
        a = s.index(f'id="{sec}"'); u0 = s.index('<ul class="topics">', a) + len('<ul class="topics">'); u1 = s.index('</ul>', u0)
        s = s[:u0] + '\n' + ''.join('      ' + r + '\n' for r in rows) + '    ' + s[u1:]
        b = s.index('</details>', a); part = s[a:b]
        part = re.sub(r'<span class="s-count">\d+ chapters?</span>', f'<span class="s-count">{len(rows)} chapters</span>', part)
        part = re.sub(r'<div class="s-foot">.*?</div>', f'<div class="s-foot">{foot}</div>', part, flags=re.S)
        s = s[:a] + part + s[b:]
    def keep_existing(sec, name):
        a = s.index(f'id="{sec}"'); b = s.index('</details>', a)
        m = re.search(r'<li class="topic[^"]*"><span class="t-ico">[^<]*</span><span class="t-name">' + re.escape(html.escape(name, quote=False)) + r'</span>.*?</li>', s[a:b], re.S)
        return m[0] if m else soon(name)
    # TSSC-PDFNOTES-V1 (21 Dec 2026): Polity is one page like every other subject; Physics, Chemistry, Biology and the
    # complete Computer Awareness notes come from Ashish's PDFs (English); Financial Accounting gets its own section;
    # every subject starts closed.
    en_only = lambda icon, name, slug: (f'<li class="topic live"><span class="t-ico">{icon}</span><span class="t-name">{html.escape(name, quote=False)}</span>'
                                        f'<span class="t-btns"><a class="t-btn en" href="/{slug}-notes.html">English</a></span></li>')
    gk = [live(i, n, sl) for _, sl, n, i in GKL if not sl.startswith('polity-')]
    k = next(j for j, (_, sl, _, _) in enumerate([x for x in GKL if not x[1].startswith('polity-')]) if sl == 'modern-history') + 1
    gk.insert(k, live('📜', 'Indian Polity and Constitution', 'indian-polity-constitution'))
    k = next(j for j, r in enumerate(gk) if '/general-science-notes.html' in r) + 1
    gk[k:k] = [en_only('⚛️', 'Physics', 'physics'), en_only('🧪', 'Chemistry', 'chemistry'), en_only('🧬', 'Biology', 'biology')]
    gk += [soon('Current Affairs')]
    put('gk', gk, 'General Awareness notes: History, Polity, Geography, Economy, Physics, Chemistry, Biology, Art and Culture and Static GK. '
                  '<a href="/ssc-cgl-gk-chapter-wise-test.html">GK chapter tests &rarr;</a>')
    ca = ('<li class="topic live"><span class="t-ico">🖥️</span><span class="t-name">Computer Awareness: Complete Notes (23 chapters)</span>'
          '<span class="t-btns"><a class="t-btn en" href="/computer-awareness-complete-notes.html">English</a><a class="t-btn hi" href="/computer-awareness-notes-hi.html">हिंदी</a></span></li>')
    comp = [ca]   # Ashish (21 Dec): Computer shows only the complete 23-chapter notes
    put('computer', comp, 'All 23 chapters of Computer Awareness on one page. <a href="/ssc-cgl-computer-chapter-wise-test.html">Computer chapter tests &rarr;</a>')
    if 'id="finance"' not in s:
        a = s.index('</details>', s.index('id="computer"')) + len('</details>')
        s = s[:a] + ('\n  <details class="subj" id="finance">\n    <summary>\n      <span class="s-ico">&#128202;</span>\n      <span class="s-name">Financial Accounting</span>\n'
                     '      <span class="s-count">1 chapters</span>\n      <span class="s-arrow">&#9662;</span>\n    </summary>\n    <ul class="topics">\n    </ul>\n'
                     '    <div class="s-foot"></div>\n  </details>') + s[a:]
    put('finance', [en_only('📒', 'Financial Accounting: Complete Notes (17 chapters)', 'financial-accounting')],
        'For SSC CGL Tier 2 Paper III (AAO): accounting principles, standards, ratios, partnership and company accounts. <a href="/ssc-cgl-finance-economics-chapter-wise-test.html">Finance chapter tests &rarr;</a>')
    for sec, n in (('computer', 23), ('finance', 17)):   # one page each, counted by its chapters
        a = s.index(f'id="{sec}"'); b = s.index('</details>', a)
        s = s[:a] + re.sub(r'<span class="s-count">[^<]*</span>', f'<span class="s-count">{n} chapters</span>', s[a:b], count=1) + s[b:]
    s = re.sub(r'<details class="subj" id="(\w+)" open>', r'<details class="subj" id="\1">', s)
    s = re.sub(r'<tr><td>General Awareness</td><td>\d+</td><td>25</td><td>[^<]*</td></tr>',
               f'<tr><td>General Awareness</td><td>{len(gk)}</td><td>25</td><td>{len(gk) - 1} chapters live</td></tr>', s)
    s = s.replace('<tr><td>General Awareness</td><td>11</td><td>25</td><td>Coming soon</td></tr>',
                  f'<tr><td>General Awareness</td><td>{len(gk)}</td><td>25</td><td>{len(gk) - 2} chapters live</td></tr>')
    s = s.replace('New chapters are published regularly, subject by subject. Quantitative Aptitude and Reasoning\n        are complete; English and General Awareness follow.',
                  'New chapters are published regularly, subject by subject. Quantitative Aptitude and Reasoning\n        are complete, General Awareness is nearly complete, and English follows.')
    open(p, 'w', encoding='utf8').write(s)
    sp = f'{root}/sitemap.xml'; m = open(sp, encoding='utf8').read()
    for nm in ('computer-awareness-complete-notes.html', 'physics-notes.html', 'chemistry-notes.html', 'biology-notes.html', 'financial-accounting-notes.html'):
        if f'<loc>{S}{nm}</loc>' in m: continue
        i = m.rindex('</urlset>')
        m = m[:i] + f'  <url>\n    <loc>{S}{nm}</loc>\n    <lastmod>2026-12-21</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>0.8</priority>\n  </url>\n' + m[i:]
    for _, sl, _, _ in GKL + COMP:
        for nm in (f'{sl}-notes.html', f'{sl}-notes-hi.html'):
            if f'<loc>{S}{nm}</loc>' in m: continue
            e = (f'  <url>\n    <loc>{S}{nm}</loc>\n    <xhtml:link rel="alternate" hreflang="en" href="{S}{sl}-notes.html"/>\n'
                 f'    <xhtml:link rel="alternate" hreflang="hi" href="{S}{sl}-notes-hi.html"/>\n    <lastmod>2026-12-21</lastmod>\n'
                 f'    <changefreq>weekly</changefreq>\n    <priority>0.8</priority>\n  </url>\n')
            i = m.rindex('</urlset>'); m = m[:i] + e + m[i:]
    open(sp, 'w', encoding='utf8').write(m)
    print('hub and sitemap updated')

if __name__ == '__main__':
    pages = {}
    for src, slug, hubname, icon in GKL + COMP:
        exn = next(n for n in N if n[5] == src)
        got, refs = sheets(src)
        for l, (h, _) in got.items():
            b, toc = convert(h, l)
            if exn[0] == 'si': b = noSI(b, l); toc = [noSI(x, l) for x in toc]
            b, toc = clean(b, toc, l)
            b, toc = drop_up_sections(b, toc)
            pages[(slug, l)] = [b, toc]
        en, hi, k = pair_fix(slug, pages[(slug, 'en')][0], pages[(slug, 'hi')][0])
        pages[(slug, 'en')][0], pages[(slug, 'hi')][0] = en, hi
        if k: print(slug, 'UP-only rows dropped:', k)
    # ---------- the pages ----------
    HN = {n[5]: n[3] for n in N}
    for src, slug, hubname, icon in GKL + COMP:
        comp = (src, slug, hubname, icon) in COMP
        en_name = re.sub(r'^Polity \d+: ', '', hubname); hi_name = HN[src]
        pol = slug.startswith('polity-')
        for l in ('en', 'hi'):
            b, toc = pages[(slug, l)]
            name = en_name if l == 'en' else hi_name
            url = f'{slug}-notes{"-hi" if l == "hi" else ""}.html'
            other = f'{S}{slug}-notes{"" if l == "hi" else "-hi"}.html'
            if l == 'en':
                title = f'{name} Notes for SSC CGL, CHSL, MTS | Free PDF-style Notes in English' if not pol else f'{name}: Indian Polity Notes for SSC CGL, CHSL, MTS'
                desc = f'Free {name} notes for SSC CGL, CHSL, MTS, CPO and other exams: every fact topic by topic in tables, with tricks and traps. In English and Hindi.'
                sub = ('Indian Polity · ' if pol else ('Computer · ' if comp else 'General Awareness · ')) + 'SSC CGL, CHSL, MTS, CPO'
            else:
                title = f'{name} नोट्स: SSC CGL, CHSL, MTS के लिए | मुफ़्त हिंदी नोट्स' if not pol else f'{name}: भारतीय राजव्यवस्था नोट्स, SSC CGL, CHSL, MTS के लिए'
                desc = f'SSC CGL, CHSL, MTS, CPO और अन्य परीक्षाओं के लिए {name} के मुफ़्त नोट्स: हर तथ्य विषयवार तालिकाओं में, ट्रिक और जाल के साथ। हिंदी और अंग्रेज़ी में।'
                sub = ('भारतीय राजव्यवस्था · ' if pol else ('कंप्यूटर · ' if comp else 'सामान्य जागरूकता · ')) + 'SSC CGL, CHSL, MTS, CPO'
            kw = f'{en_name} notes, {en_name} notes for SSC, {en_name} notes in Hindi, SSC CGL {"polity" if pol else "GK"} notes'
            alt = ''.join(f'\n<link rel="alternate" hreflang="{x}" href="{S}{slug}-notes{s}.html">' for x, s in (('en', ''), ('hi', '-hi'), ('x-default', '')))
            sec = 'computer' if comp else 'gk'
            tl = ''.join(f'<li><a href="#p{i+1}">{re.sub(r"^(?:(?:Part |भाग )?[A-Z][:.]|\d+[.]) ?", "", strip(x))}</a></li>' for i, x in enumerate(toc))
            H = l == 'hi'
            cr = (f'<a href="{S}index.html">{"होम" if H else "Home"}</a> &rsaquo; <a href="{S}{HUB}#{sec}">{"स्टडी नोट्स" if H else "Study Notes"}</a> &rsaquo; {name}')
            tgb = (f'<aside class="tgb"><div><b>{"रोज़ नए नोट्स चाहिए?" if H else "Want new notes every day?"}</b><p>'
                   f'{"Telegram पर रोज़ एक अध्याय के ट्रिकी नोट्स, मुफ़्त।" if H else "Daily Tricky Notes, one chapter a day, free on our Telegram channel."}</p></div>'
                   f'<a href="https://t.me/trickyssc" target="_blank" rel="noopener">{"Telegram से जुड़ें" if H else "Join Telegram"}</a></aside>')
            cta = [(('कंप्यूटर चैप्टर टेस्ट', 'Computer chapter tests') if comp else ('GK चैप्टर टेस्ट', 'GK chapter tests'),
                    f'ssc-cgl-{"computer" if comp else "gk"}-chapter-wise-test.html', ('मुफ़्त, हल सहित', 'Free, with solutions')),
                   (('SSC CGL पिछले वर्ष के प्रश्न', 'SSC CGL previous year papers'), 'ssc-cgl-pyq.html', ('असली प्रश्न, शिफ्ट-वार', 'Real questions, shift by shift')),
                   (('सभी स्टडी नोट्स', 'All study notes'), f'{HUB}#{sec}', ('हर विषय, हर अध्याय', 'Every subject, every chapter'))]
            ctah = ''.join(f'<a href="{S}{u}"><b>{n[0] if H else n[1]}</b><span>{d[0] if H else d[1]}</span></a>' for n, u, d in cta)
            main = f"""<div class="np-wrap un" lang="{l}">
  <div class="crumb">{cr}</div>
  <header class="unh"><div><h1>{name} {"नोट्स" if H else "Notes"}</h1><p>{sub}</p></div><a class="lang" href="{other}" hreflang="{"en" if H else "hi"}">{"Read in English" if H else "हिंदी में पढ़ें"}</a></header>
  <nav class="toc" aria-label="{"इस अध्याय में" if H else "In this chapter"}"><b>{"इस अध्याय में" if H else "In this chapter"}</b><ol>{tl}</ol></nav>
  <article>{b}</article>
  {tgb}
  <section class="cta"><h2>{"अब अभ्यास कीजिए" if H else "Now practise it"}</h2><div>{ctah}</div></section>
  <p class="lg foot">{"21 दिसंबर 2026 को जाँचा गया।" if H else "Checked on 21 December 2026."} {"कोई ग़लती दिखे तो बताइए:" if H else "Spotted a mistake? Tell us:"} <a href="https://t.me/trickyssc" target="_blank" rel="noopener">t.me/trickyssc</a></p>
</div>"""
            ld = [{"@type": "Article", "headline": f'{name} {"नोट्स" if H else "Notes"}', "description": desc, "inLanguage": l, "url": S + url,
                   "dateModified": "2026-12-21", "isAccessibleForFree": True, "publisher": {"@type": "Organization", "name": "TrickySSC", "url": S}},
                  crumb([('Home', ''), ('Study Notes', HUB), (name, url)])]
            shell('si', l, title, desc, kw, url, ld, main, alt)
    print(len(pages), 'pages written')
    if os.environ.get('UPDATE_ROOT') == '1':
        update_root(core.ROOT)
