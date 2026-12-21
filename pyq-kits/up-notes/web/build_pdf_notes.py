"""TSSC-PDFNOTES-V1 (21 Dec 2026): study-notes pages from Ashish's notes PDFs, and the one-page Indian Polity notes.
   PYTHONPATH=src python3 web/build_pdf_notes.py src OUT PDF_DIR      (PDF_DIR holds comp.pdf, sci.pdf, fin.pdf)

Pages (English; the PDFs are in English):
  computer-awareness-complete-notes.html   Computer Awareness, 23 chapters
  biology-notes.html, chemistry-notes.html, physics-notes.html   (General Science PDF, parts A, B, C)
  financial-accounting-notes.html          Financial Accounting, 17 chapters and 4 appendices
and the Indian Polity page in both languages (indian-polity-constitution-notes.html / -hi.html): the 12
Constitution chapters of build_ssc.py on one page. Every chapter is a closed box that opens on a tap."""
import sys, os, re, json, html, pickle
HERE = os.path.dirname(os.path.abspath(__file__))
SRC, OUT, PDFD = sys.argv[1:4]
sys.argv = [sys.argv[0], SRC, OUT]
_code = open(f'{HERE}/build_ssc.py', encoding='utf8').read()
exec(compile(_code[:_code.index("if __name__ == '__main__':")], 'build_ssc.py', 'exec'))
sys.path.insert(0, HERE)
import pdf2notes

def bold_flag(s): return bool(s['flags'] & 16)
def fin_bold(s):
    m = re.search(r'\((\d+) 0 R\)', s['font']); return bool(m) and 10 <= int(m[1]) <= 15
def allbold(sp, f): return all(f(s) for s in sp if s['text'].strip())
PG = re.compile(r'^\d+\s*/\s*\d+$|^\d+$')
CFG = {
 'comp.pdf': dict(bold=bold_flag, skip_pages={0, 1},
   skip=lambda t, sp: bool(PG.match(t)) or (sp[0]['color'] == 0xffffff and sp[0]['size'] < 9 and bool(re.match(r'C\s*H\s*A\s*P', t))),
   kind=lambda sp, t: 'h2' if sp[0]['size'] >= 15 else 'h3' if sp[0]['size'] >= 9.5 and bold_flag(sp[0]) else
        'h4' if allbold(sp, bold_flag) and sp[0]['color'] == 0xf2f4f and len(t) < 70 and not re.match(r'^\s*[•\d]', t) else 'p'),
 'sci.pdf': dict(bold=bold_flag, skip_pages={0, 1, 2, 3}, join=True, bullet_x=(61, 67),
   skip=lambda t, sp: sp[0]['size'] < 7 or (sp[0]['size'] >= 17 and not bold_flag(sp[0])) or bool(PG.match(t)),
   kind=lambda sp, t: 'h2' if sp[0]['size'] >= 18 else 'h3' if sp[0]['size'] >= 12 else 'h4' if sp[0]['size'] >= 10.8 and bold_flag(sp[0]) else 'p'),
 'fin.pdf': dict(bold=fin_bold, skip_pages=set(),
   skip=lambda t, sp: sp[0]['size'] < 7.5 or sp[0]['size'] >= 17,
   kind=lambda sp, t: 'h2' if sp[0]['size'] >= 13.5 else 'h3' if sp[0]['size'] >= 11.5 else 'p'),
}

def chapters(name):
    cache = f'{OUT}/_{name}.pkl'
    if os.path.exists(cache): ch = pickle.load(open(cache, 'rb'))
    else: ch = pdf2notes.convert(f'{PDFD}/{name}', CFG[name]); pickle.dump(ch, open(cache, 'wb'))
    out = []
    for c in ch:   # a chapter title that ran onto two lines came out as two chapters
        if out and not out[-1]['html'].strip(): out[-1] = {'title': out[-1]['title'] + ' ' + c['title'], 'html': c['html']}
        else: out.append(dict(c))
    return [c for c in out if c['html'].strip()]

CSS_CH = """<style>/* TSSC-PDFNOTES-V1: chapters open one at a time */
.un details.chap{background:#fff;border:1px solid #DDE4EE;border-radius:14px;margin:.6rem 0;overflow:hidden}
.un details.chap>summary{cursor:pointer;list-style:none;display:flex;gap:.7rem;align-items:center;padding:.85rem 1rem;background:#1F2A44;color:#fff;font:800 1.08rem Rajdhani,Hind,sans-serif;line-height:1.25}
.un details.chap>summary::-webkit-details-marker{display:none}
.un details.chap>summary::after{content:"+";margin-left:auto;font-size:1.4rem;color:#FFB27A}
.un details.chap[open]>summary::after{content:"\\2212"}
.un details.chap>summary i{font-style:normal;background:#FF6B00;border-radius:7px;padding:.1rem .5rem;font-size:.9rem;flex:none}
.un details.chap>.cb{padding:.4rem .9rem 1rem}
.un .cb h3{margin-top:1.2rem}.un .cb h4{margin:.9rem 0 .3rem;color:#C2500F}
.un .cb ul{padding-left:1.2rem}.un .cb li{margin:.25rem 0}
.un .cb .tw.wide{overflow-x:auto}.un .cb table{border-collapse:collapse;width:100%;font-size:.92rem}
.un .cb th{background:#1F2A44;color:#fff;text-align:left;padding:.45rem .55rem}.un .cb td{border-top:1px solid #E6EBF2;padding:.45rem .55rem;vertical-align:top}
.un .chall{display:flex;gap:.5rem;margin:.4rem 0}.un .chall button{border:1.5px solid #CBD5E1;background:#fff;border-radius:9px;padding:.4rem .8rem;font:700 .9rem Hind,sans-serif;cursor:pointer}
</style>"""
JS_CH = """<script>/* TSSC-PDFNOTES-V1: a contents link opens its chapter */
(function(){function go(){var h=location.hash.slice(1);if(!h)return;var e=document.getElementById(h);if(!e)return;var d=e.closest('details.chap')||(e.tagName==='DETAILS'?e:null);if(d)d.open=true;setTimeout(function(){e.scrollIntoView({block:'start'})},30);}
window.addEventListener('hashchange',go);go();
document.querySelectorAll('.chall button').forEach(function(b){b.addEventListener('click',function(){var o=b.value==='open';document.querySelectorAll('details.chap').forEach(function(d){d.open=o});});});})();</script>"""

def page(slug, lang, name, sub, chaps, sec, alt_slug=None, title=None, desc=None, kw='', other=None, cta_kind='gk'):
    """chaps = [(chapter title, chapter html)]: one closed box each"""
    H = lang == 'hi'
    url = f'{slug}-notes{"-hi" if H else ""}.html'
    body = ''.join(f'<details class="chap" id="c{i+1}"><summary><i>{i+1}</i>{html.escape(t, quote=False)}</summary><div class="cb">{h}</div></details>'
                   for i, (t, h) in enumerate(chaps))
    tl = ''.join(f'<li><a href="#c{i+1}">{html.escape(t, quote=False)}</a></li>' for i, (t, _) in enumerate(chaps))
    sw = (f'<a class="lang" href="{S}{other}" hreflang="{"en" if H else "hi"}">{"Read in English" if H else "हिंदी में पढ़ें"}</a>' if other else '')
    cr = (f'<a href="{S}index.html">{"होम" if H else "Home"}</a> &rsaquo; <a href="{S}{HUB}#{sec}">{"स्टडी नोट्स" if H else "Study Notes"}</a> &rsaquo; {name}')
    cta = {'gk': ((('GK चैप्टर टेस्ट', 'GK chapter tests'), 'ssc-cgl-gk-chapter-wise-test.html')),
           'computer': ((('कंप्यूटर चैप्टर टेस्ट', 'Computer chapter tests'), 'ssc-cgl-computer-chapter-wise-test.html')),
           'finance': ((('AAO मॉक टेस्ट', 'AAO (Paper III) mock tests'), 'ssc-cgl-finance-economics-chapter-wise-test.html'))}[cta_kind]
    ctah = (f'<a href="{S}{cta[1]}"><b>{cta[0][0] if H else cta[0][1]}</b><span>{"मुफ़्त, हल सहित" if H else "Free, with solutions"}</span></a>'
            f'<a href="{S}ssc-cgl-pyq.html"><b>{"SSC CGL पिछले वर्ष के प्रश्न" if H else "SSC CGL previous year papers"}</b><span>{"असली प्रश्न" if H else "Real questions, shift by shift"}</span></a>'
            f'<a href="{S}{HUB}#{sec}"><b>{"सभी स्टडी नोट्स" if H else "All study notes"}</b><span>{"हर विषय, हर अध्याय" if H else "Every subject, every chapter"}</span></a>')
    tgb = (f'<aside class="tgb"><div><b>{"रोज़ नए नोट्स चाहिए?" if H else "Want new notes every day?"}</b><p>'
           f'{"Telegram पर रोज़ एक अध्याय के ट्रिकी नोट्स, मुफ़्त।" if H else "Daily Tricky Notes, one chapter a day, free on our Telegram channel."}</p></div>'
           f'<a href="https://t.me/trickyssc" target="_blank" rel="noopener">{"Telegram से जुड़ें" if H else "Join Telegram"}</a></aside>')
    main = f"""{CSS_CH}<div class="np-wrap un" lang="{lang}">
  <div class="crumb">{cr}</div>
  <header class="unh"><div><h1>{name} {"नोट्स" if H else "Notes"}</h1><p>{sub}</p></div>{sw}</header>
  <nav class="toc" aria-label="{"इस विषय में" if H else "In these notes"}"><b>{"अध्याय" if H else "Chapters"} ({len(chaps)})</b><ol>{tl}</ol></nav>
  <div class="chall"><button type="button" value="open">{"सब खोलें" if H else "Open all"}</button><button type="button" value="close">{"सब बंद करें" if H else "Close all"}</button></div>
  <article>{body}</article>
  {tgb}
  <section class="cta"><h2>{"अब अभ्यास कीजिए" if H else "Now practise it"}</h2><div>{ctah}</div></section>
  <p class="lg foot">{"21 दिसंबर 2026 को जाँचा गया।" if H else "Checked on 21 December 2026."} {"कोई ग़लती दिखे तो बताइए:" if H else "Spotted a mistake? Tell us:"} <a href="https://t.me/trickyssc" target="_blank" rel="noopener">t.me/trickyssc</a></p>
</div>
{JS_CH}"""
    title = title or f'{name} Notes for SSC CGL, CHSL, MTS | Free Chapter-wise Notes'
    desc = desc or f'Free {name} notes for SSC CGL, CHSL, MTS, CPO and other exams: {len(chaps)} chapters with tables, key points and practice questions.'
    alt = ''.join(f'\n<link rel="alternate" hreflang="{x}" href="{S}{slug}-notes{s}.html">' for x, s in (('en', ''), ('hi', '-hi'), ('x-default', ''))) if other else ''
    ld = [{"@type": "Article", "headline": f'{name} {"नोट्स" if H else "Notes"}', "description": desc, "inLanguage": lang, "url": S + url,
           "dateModified": "2026-12-21", "isAccessibleForFree": True, "publisher": {"@type": "Organization", "name": "TrickySSC", "url": S}},
          crumb([('Home', ''), ('Study Notes', HUB), (name, url)])]
    shell('si', lang, title, desc, kw or f'{name} notes, {name} notes for SSC, {name} notes PDF', url, ld, main, alt)
    return url

FIN_FIX = [(r' \((?:as per|as given in the) course\)', ''), (r'\(as per course; ([^)]*)\)', r'(\1)'), (r'\(course: ([^)]*)\)', r'(\1)'),
    (r'\bcourse (illustration|example|solution)s?\b', r'\1'), (r'\bCourse (example|illustration)\b', 'Example'), (r'(Illustrations?) \(course\)', r'\1'),
    (r'\(course solution\)', '(solution)'), (r'\(course( illustration)?\)', ''), (r'Example \(course\)', 'Example'), (r'Example from course', 'Example'),
    (r'Exam note \(not in course\):', 'Exam note (update):'), (r'\(not in course\)', ''), (r'\(course example\)', ''),
    (r'Course Errors and Recent Updates', 'Common Errors and Recent Updates'), (r'Course cites', 'Some texts cite'), (r'Course: capitalised', 'Capitalised'),
    (r"[Tt]he course's", "a standard text's"), (r'\b[Tt]he course\b', 'a standard text'),
    (r'\bcourse (says|view|answers|uses|writes|reverses|gives|lists|applies|cites|places|calls|quotes|shows|text)', r'textbook \1'),
    (r'Course says', 'Text says'), (r'\(course also', '(some texts also'), (r'\bcourse\)', 'some texts)'), (r'\(course;', '(some texts;'), (r'; course ', '; some texts ')]

# TSSC-PDFNOTES-V1: the notes stand on their own — no remarks about the book or teacher they were made from
SRC_FIX = [
 (r'Exam note: a standard text lists owners as internal users; many texts treat shareholders as external and only management as internal\.',
  'Exam note: owners are sometimes listed as internal users, but shareholders are usually treated as external and only management as internal.'),
 (r'Exam note: a standard text lists share premium among capital reserve sources; under the Companies Act, share premium goes',
  'Exam note: share premium is often listed among capital reserve sources, but under the Companies Act it goes'),
 (r' ?\(some texts also lists owners\)', ' (owners are sometimes listed too)'),
 (r'"Owners are internal users" — textbook view; many texts call shareholders external\.', '"Owners are internal users" — sometimes listed so, but shareholders are usually treated as external.'),
 (r" ?Exam note: a standard text's cash-purchase example shows cash falling by Rs 50,000 for an Rs 80,000 machine — a typo; both sides change by Rs 80,000\.", ' In a cash purchase of an Rs 80,000 machine, both sides change by Rs 80,000.'),
 (r'Exam note: a standard text says "debit to furniture account" for the plant purchase — a slip; debit Plant and Machinery\.', 'Exam note: for a plant purchase, debit Plant and Machinery (not Furniture).'),
 (r'Common placement errors corrected in a standard text:', 'Common placement errors to correct:'),
 (r'GST rates in these examples follow a standard text;', 'GST rates in these examples are the older ones;'),
 (r'SMC limits: textbook gives Rs 50 crore turnover / Rs 10 crore borrowings; 2021 Rules raised them', 'SMC limits: earlier Rs 50 crore turnover / Rs 10 crore borrowings; the 2021 Rules raised them'),
 (r'Non-corporate entities: textbook gives 3 levels;', 'Non-corporate entities: earlier 3 levels;'),
 (r'\(textbook uses NI\)', '(using net income)'),
 (r" ?· \(some texts also shows interest on partner's loan\)", ''),
 (r" ?\(as a standard text's own illustrations treat it\)", ''),
 (r'\(some texts; often via Revaluation A/c\)', '(often via Revaluation A/c)'),
 (r' ?\(textbook shows it in appropriation\)', ''),
 (r'Exam note: a standard text says a private company must have a "minimum prescribed paid-up capital" — the minimum', 'Exam note: the minimum'),
 (r'Exam note: a standard text quotes Section 86 for kinds of share capital — the correct section is Section 43 \(s\. 86 deals with registration of charges\)\.',
  'Exam note: kinds of share capital are in Section 43 (not s. 86, which deals with registration of charges).'),
 (r'Exam note: a standard text calls Table A the "Memorandum of Association" — Table A', 'Exam note: Table A'),
 (r' ?Exam note: a standard text caption for the partial case says "200 forfeited shares reissued" — only 100 were reissued\.', ''),
 (r' — textbook cites Castrol India, Philips India', ' — e.g. Philips India (delisted)'),
 (r'Exam note: Castrol India is still listed on NSE/BSE; Philips India did delist\. Treat the Castrol example with caution\. ', ''),
 (r'Exam note: a standard text writes the Tribunal orders "winding up … without dissolution" — the correct phrase is dissolution without winding up \(s\. 232\)\.',
  'Exam note: the Tribunal orders dissolution without winding up (s. 232) — not "winding up without dissolution".'),
 (r' ?Exam note: a standard text table is dated "1\.4\.2010" though acquisition is 7\.4\.2020, and labels a row "Share Capital Reserve" — read as Share Capital\.', ''),
 (r"Exam note: a standard text places Minority Interest under shareholders' funds — it appears", 'Exam note: Minority Interest appears'),
 (r' ?\(textbook reverses the phrase\)', ''),
 (r' ?\(textbook writes 63\(2\)\)', ''),
 (r'DRR: textbook says 100% of the amount', 'DRR: earlier 100% of the amount'),
 (r'Exam note: a standard text reads "casual" variables — the correct term is causal\.', 'Exam note: the term is causal variables (not "casual").'),
 (r'Exam note: a standard text applies the 10% SLM rate', 'Exam note: here the 10% SLM rate is applied'),
 (r'Exam note: a standard text says entrance fees are capitalised, yet its I&amp;E pro-forma lists "By Entrance Fees" as income — in exams, follow the question; absent instructions many texts treat entrance fees as revenue\.',
  'Exam note: entrance fees are sometimes capitalised and sometimes shown as income ("By Entrance Fees" in the I&amp;E account) — in exams, follow the question; without instructions, treat them as revenue.'),
 (r'Entrance fees — textbook says capitalise; follow the question\.', 'Entrance fees — capitalise or treat as income, as the question says.'),
 (r" ?Exam note: a standard text's bill format shows Rs 2,00,000 though the example sale is Rs 50,000\.", ''),
 (r'These notes follow a standard text, but the points below differ from it or have changed since it was written\.', 'The points below are older positions you may still see in books, and rules that have changed recently.'),
 (r'<th>Text says</th>', '<th>Older / common view</th>'),
]
APX_DROP = ('Dual aspect example (ch 2)', 'Plant purchase entry (ch 3)', 'Cash flow illustration (ch 6)', 'Reissue illustration (ch 9)', 'Table A (ch 9)',
            'Likert variables (ch 12)', 'Sale of PPE (ch 14)', 'NPO entrance fees (ch 15)', 'Bill format (ch 16)', 'Castrol India (ch 10)')
def no_source(h):
    def el(m):    # work on plain text inside one element (bold is dropped only where a line changes)
        inner = m[2]; plain = re.sub(r'</?b>', '', inner); new = plain
        for a, b in SRC_FIX: new = re.sub(a, b, new)
        return m[0] if new == plain else f'<{m[1]}{m[3] or ""}>{new}</{m[1]}>'
    h = re.sub(r'<(p|li|td|th)((?:(?!</?(?:p|li|td|th)\b).)*?)</\1>', lambda m: el(type('M', (), {'__getitem__': lambda s, i: (m[0], m[1], re.sub(r'^[^>]*>', '', m[2]), re.match(r'^[^>]*', m[2])[0])[i]})()), h, flags=re.S)
    h = re.sub(r'<tr><td>([^<]*)</td>.*?</tr>', lambda m: '' if m[1].replace('&amp;', '&') in APX_DROP else m[0], h)
    h = re.sub(r'<th>Text says</th>', '<th>Older / common view</th>', h)
    return h

# a drawing and a table on top of each other in the PDF: the machine-cycle table written out
CYCLE = ('<div class="tw wide"><table><thead><tr><th>Step</th><th>What happens</th><th>Done by</th></tr></thead><tbody>'
         '<tr><td>1. Fetch</td><td>The instruction is brought from memory into the IR, using the address in the PC. Then the PC moves to the next instruction</td><td>Control Unit</td></tr>'
         '<tr><td>2. Decode</td><td>The instruction is understood: which operation and which data</td><td>Control Unit</td></tr>'
         '<tr><td>3. Execute</td><td>The operation is carried out (add, compare, move data)</td><td>ALU</td></tr>'
         '<tr><td>4. Store (write back)</td><td>The result is saved in a register or in memory</td><td>CU, registers, memory</td></tr></tbody></table></div>')
def prep(c, fin=False):
    h = c['html']
    h = re.sub(r'<div class="tw wide"><table><thead><tr><th></th><th>Fetch</th>.*?</table></div>', CYCLE, h, flags=re.S)
    h = re.sub(r'<p>(?:<b>)?Sources?:.*?</p>', '', h)   # no references to where the notes were taken from
    if fin:   # the source PDF was written from a course; these notes stand on their own
        for a, b in FIN_FIX: h = re.sub(a, b, h)
        h = re.sub(r'\bthe a standard text', 'a standard text', h).replace('a standard text text', 'a standard text')
        h = no_source(h)
        h = re.sub(r';? ?a standard text gives the solutions as images\.?', '.', h).replace('(course solutions are images)', '').replace('; course answers are images', '').replace(' (solution are images)', '').replace('; textbook answers are images', '')
    h = re.sub(r'<p>\s*Answer key:', '<p class="ak"><b>Answer key:</b>', h)
    return h

if __name__ == '__main__':
    made = []
    comp = chapters('comp.pdf')
    made.append(page('computer-awareness-complete', 'en', 'Computer Awareness', 'Computer · 23 chapters · SSC CGL, CHSL, MTS, CPO',
                     [(c['title'], prep(c)) for c in comp], 'computer', cta_kind='computer'))
    sci = chapters('sci.pdf')
    for slug, name, pre in (('biology', 'Biology', 'B'), ('chemistry', 'Chemistry', 'C'), ('physics', 'Physics', 'P')):
        ch = [(re.sub(r'^[BCP]\d+\.\s*', '', c['title']), prep(c)) for c in sci if re.match(rf'^{pre}\d+\.', c['title'])]
        made.append(page(slug, 'en', name, f'General Science · {len(ch)} chapters · SSC CGL, CHSL, MTS, CPO', ch, 'gk'))
    fin = chapters('fin.pdf')
    # Ashish (21 Dec): only what the SSC CGL Paper III (AAO) Finance and Accounts syllabus asks, in syllabus order,
    # with chapter names of our own and no practice questions
    def secs(h, keep):   # keep the h3 sections whose number (e.g. "8.4") is listed
        parts = re.split(r'(?=<h3>)', h)
        return ''.join(x for x in parts if x.startswith('<h3>') and re.match(r'<h3>([\dA-Z]+\.\d+)', x) and re.match(r'<h3>([\dA-Z]+\.\d+)', x)[1] in keep)
    byno = {}
    for c in fin:
        m = re.match(r'Chapter (\d+)', c['title']) or re.match(r'Appendix ([A-D])', c['title'])
        if m: byno[m[1]] = c
    plan = [('Accounting Basics: Meaning, Scope, Limitations and Key Terms', '1', None),
            ('Accounting Concepts, Conventions and GAAP', '2', None),
            ('Recording Transactions: Journal, Ledger, Trial Balance, Rectification and BRS', '3', None),
            ('Final Accounts: Manufacturing, Trading, P&L, Balance Sheet and NPOs', '15', None),
            ('Profit and Loss Appropriation Account (Partnership)', '8', {'8.1', '8.2', '8.3', '8.4', '8.5', '8.6'}),
            ('Depreciation', '14', None),
            ('Valuation of Inventories', '13', None),
            ('Bills of Exchange and Promissory Notes', '16', {'16.4'}),
            ('Self-Balancing Ledgers', 'SBL', None),     # not in the PDF: written for the AAO syllabus (sbl_chapter.html)
            ('Formula Sheet', 'A', {'A.1', 'A.4'})]
    ch = []
    for t, no, keep in plan:
        c = {'title': t, 'html': open(f'{HERE}/sbl_chapter.html', encoding='utf8').read()} if no == 'SBL' else dict(byno[no])
        if keep: c['html'] = secs(c['html'], keep)
        assert c['html'], (t, no)
        n = len(ch) + 1; k = iter(range(1, 999))     # sections numbered by the new chapter: 4.1, 4.2 ...
        c['html'] = re.sub(r'<h3>[\dA-Z]+\.\d+', lambda m: f'<h3>{n}.{next(k)}', c['html'])
        ch.append((t, prep(c, True)))
    made.append(page('financial-accounting', 'en', 'Financial Accounting', 'SSC CGL Tier 2 Paper III (AAO) · Finance and Accounts · 9 chapters and a formula sheet', ch,
                     'finance', cta_kind='finance', desc='Free Financial Accounting notes for SSC CGL Tier 2 Paper III (AAO): concepts, journal to trial balance, rectification, BRS, final accounts, NPOs, appropriation account, depreciation, inventories, bills of exchange and self-balancing ledgers.'))
    # Indian Polity: the 12 Constitution chapters on one page
    pol = [x for x in GKL if x[1].startswith('polity-')]
    for l in ('en', 'hi'):
        chs = []
        for src, slug, hubname, icon in pol:
            exn = next(n for n in N if n[5] == src)
            got, refs = sheets(src); h, _ = got[l]
            b, toc = convert(h, l); b = noSI(b, l); b, toc = clean(b, toc, l); b, toc = drop_up_sections(b, toc)
            chs.append([slug, b, exn[3] if l == 'hi' else re.sub(r'^Polity \d+: ', '', hubname)])
        # the English / Hindi pairs drop the same UP-only rows
        if l == 'en': EN = chs
        else:
            for e, h in zip(EN, chs):
                e[1], h[1], _ = pair_fix(e[0], e[1], h[1])
            for x in (EN, chs):
                pass
    for l, chs in (('en', EN), ('hi', chs)):
        H = l == 'hi'
        body = [(t, re.sub(r'id="p(\d+)"', lambda m, s=s: f'id="{s}-p{m[1]}"', b)) for s, b, t in chs]
        made.append(page('indian-polity-constitution', l, 'भारतीय राजव्यवस्था और संविधान' if H else 'Indian Polity and Constitution',
                         ('भारतीय राजव्यवस्था · 12 अध्याय · SSC CGL, CHSL, MTS, CPO' if H else 'Indian Polity · the full Constitution in 12 chapters · SSC CGL, CHSL, MTS, CPO'),
                         body, 'gk', other=f'indian-polity-constitution-notes{"" if H else "-hi"}.html',
                         title=('भारतीय राजव्यवस्था और संविधान नोट्स: SSC CGL, CHSL, MTS के लिए | 12 अध्याय' if H else 'Indian Polity and Constitution Notes for SSC CGL, CHSL, MTS | 12 Chapters'),
                         desc=('SSC के लिए भारतीय राजव्यवस्था के पूरे नोट्स: संविधान निर्माण, मौलिक अधिकार, संसद, राष्ट्रपति, न्यायालय, पंचायत, संशोधन, 12 अध्यायों में।' if H else
                               'Complete Indian Polity notes for SSC: making of the Constitution, Fundamental Rights, Parliament, President, courts, panchayats and amendments, in 12 chapters.')))
    print('\n'.join(made))
