#!/usr/bin/env python3
"""
build_paper_pages.py — static question-paper pages (pyq/<exam>-<d>-<month>-<yyyy>-shift-<n>.html) for
SSC CPO 2026 and RRB Group D 2022 / 2024 / 2025, made from the source text in pyq-kits/.

TSSC-PAPERPAGES-V2 (2026-12-26). Same layout as the UP Police pages: questions and options in English and
Hindi, no answers (those are in the online test). No Firestore reads. Only papers listed in sitemap-<x>-pyq.xml
(= uploaded papers) get a page. The page address uses the REAL exam date; the test link keeps the stored heldOn.
Also: copies the figures to figs/, adds the pages to sitemap.xml, puts a "Paper" link in every row of the PYQ list
page and a "Read the question papers" box under the list. Safe to run again.

    python3 scripts/build_paper_pages.py
"""
import glob, html, json, os, re, shutil, sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://trickyssc.com"
os.chdir(ROOT)
sys.path.insert(0, ROOT)
from build_rrbgd_pyq_page import real_date

MONTHS = "January February March April May June July August September October November December".split()
MON3 = {m[:3].lower(): i + 1 for i, m in enumerate(MONTHS)}

EXAMS = {
    "ssc-cpo": dict(
        name="SSC CPO", hub="ssc-cpo.html", page="ssc-cpo-pyq.html", sitemap="sitemap-cpo-pyq.xml", figs="cpo",
        nav="SSC CPO Papers", kits=["pyq-kits/cpo2026/set*"], minutes=60,
        intro="SSC CPO (Sub-Inspector) Paper I", hindi="अंग्रेज़ी",
        marking="+1 for a correct answer and −0.25 for a wrong one", timer="60-minute timer, 15 minutes a section",
        sections={"R": ("General Intelligence & Reasoning", "सामान्य बुद्धि एवं तर्कशक्ति"),
                  "G": ("General Knowledge & General Awareness", "सामान्य ज्ञान एवं सामान्य जागरूकता"),
                  "M": ("Quantitative Aptitude", "मात्रात्मक अभियोग्यता"),
                  "E": ("English Comprehension", "अंग्रेज़ी बोध")},
        subjects=[("Reasoning", "ssc-cpo-reasoning-previous-year-questions.html"),
                  ("General Awareness", "ssc-cpo-gk-previous-year-questions.html"),
                  ("Maths", "ssc-cpo-maths-previous-year-questions.html"),
                  ("English", "ssc-cpo-english-previous-year-questions.html")]),
    "rrb-group-d": dict(
        name="RRB Group D", hub="rrb-group-d.html", page="rrb-group-d-pyq.html", sitemap="sitemap-rrbgd-pyq.xml", figs="rrbgd",
        nav="RRB Group D Papers", kits=["pyq-kits/groupd2022/*", "pyq-kits/groupd2024/set*", "pyq-kits/groupd2025/set*"], minutes=90,
        intro="RRB Group D (Level 1) CBT",
        marking="+1 for a correct answer and −1/3 for a wrong one", timer="90-minute timer",
        sections={"S": ("General Science", "सामान्य विज्ञान"),
                  "M": ("Mathematics", "गणित"),
                  "R": ("General Intelligence & Reasoning", "सामान्य बुद्धि एवं तर्कशक्ति"),
                  "G": ("General Awareness & Current Affairs", "सामान्य जागरूकता एवं समसामयिकी")},
        subjects=[("Maths", "rrb-group-d-maths-previous-year-questions.html"),
                  ("Reasoning", "rrb-group-d-reasoning-previous-year-questions.html"),
                  ("General Science", "rrb-group-d-general-science-previous-year-questions.html"),
                  ("General Awareness", "rrb-group-d-gk-previous-year-questions.html")]),
}

CSS = """<style>
  :root{--saffron:#FF6B00;--saffron-light:#FF8C38;--saffron-dark:#CC5500;
    --bg:#F0F2F7;--card:#FFFFFF;--border:#E2E8F0;--green:#00A86B;
    --text:#1A202C;--dim:#4A5568;--muted:#718096;}
  *{margin:0;padding:0;box-sizing:border-box;}
  html{scroll-behavior:smooth;}
  body{font-family:'Hind',sans-serif;background:var(--bg);color:var(--text);
    line-height:1.6;}
  a{color:var(--saffron);text-decoration:none;}
  nav{position:sticky;top:0;z-index:1000;background:#fff;
    box-shadow:0 2px 12px rgba(0,0,0,.08);border-bottom:1px solid var(--border);}
  .nav-inner{max-width:1100px;margin:0 auto;display:flex;align-items:center;
    justify-content:space-between;height:60px;padding:0 1.25rem;}
  .logo{font-family:'Baloo 2',cursive;font-size:1.55rem;font-weight:800;
    color:#1A202C;letter-spacing:-.5px;}
  .logo span{color:var(--saffron);}
  .nav-links a{font-family:'Rajdhani',sans-serif;font-weight:600;
    color:#1A202C;margin-left:1.25rem;font-size:.98rem;}
  .nav-links a:hover{color:var(--saffron);}
  .wrap{max-width:880px;margin:0 auto;padding:1.25rem 1.25rem 4rem;}
  .crumb{font-size:.82rem;color:var(--muted);margin-bottom:1rem;}
  .crumb a{font-weight:600;}
  .crumb span.sep{color:#CBD5E1;margin:0 .35rem;}
  h1{font-family:'Rajdhani',sans-serif;font-weight:800;font-size:1.7rem;
    line-height:1.25;margin-bottom:.6rem;}
  .lead{color:var(--dim);font-size:1rem;margin-bottom:1.1rem;}
  .toolbar{display:flex;align-items:center;gap:.75rem;flex-wrap:wrap;
    margin-bottom:1rem;}
  .lang-toggle{display:inline-flex;background:#fff;border:1px solid var(--border);
    border-radius:10px;overflow:hidden;}
  .lang-toggle button{font-family:'Rajdhani',sans-serif;font-weight:700;
    font-size:.92rem;padding:.5rem 1.1rem;border:none;background:#fff;
    color:var(--dim);cursor:pointer;}
  .lang-toggle button.active{background:var(--saffron);color:#fff;}
  .pyq-cta{display:block;text-align:center;
    background:linear-gradient(135deg,var(--saffron),var(--saffron-light));
    color:#fff;font-family:'Rajdhani',sans-serif;font-weight:700;font-size:1.05rem;
    letter-spacing:.3px;padding:.95rem 1.2rem;border-radius:12px;margin:1.1rem 0;
    box-shadow:0 4px 14px rgba(255,107,0,.28);}
  .pyq-cta:hover{opacity:.93;color:#fff;}
  .pyq-q{background:var(--card);border:1px solid var(--border);border-radius:16px;
    box-shadow:0 2px 8px rgba(0,0,0,.05);padding:1.1rem 1.25rem;margin:.9rem 0;}
  .pyq-qmeta{font-family:'Rajdhani',sans-serif;font-weight:700;font-size:.85rem;
    color:var(--muted);margin-bottom:.6rem;}
  .pyq-subj{color:var(--saffron);}
  .pyq-passage{background:#FFF7F0;border-left:3px solid var(--saffron);
    padding:.6rem .85rem;border-radius:8px;margin-bottom:.7rem;color:var(--dim);}
  .pyq-qtext{font-weight:600;margin-bottom:.55rem;}
  .pyq-opts{margin-left:1.3em;}
  .pyq-opts li{margin:.3rem 0;}
  .pyq-table{border-collapse:collapse;margin:.5rem 0;display:block;max-width:100%;overflow-x:auto;}
  .pyq-table td{border:1px solid #ccc;padding:.25rem .6rem;}
  .sec-head{font-family:'Rajdhani',sans-serif;font-weight:800;font-size:1.35rem;
    margin:2rem 0 .25rem;border-top:2px solid var(--saffron);padding-top:1rem;}
  .pyq-sol{background:var(--card);border:1px solid var(--border);border-radius:14px;
    box-shadow:0 2px 8px rgba(0,0,0,.05);padding:1rem 1.2rem;margin:.8rem 0;}
  .pyq-ans{font-family:'Rajdhani',sans-serif;font-weight:700;font-size:1rem;
    margin-bottom:.5rem;}
  .pyq-ans b{color:var(--green);}
  .pyq-sub-label{font-family:'Rajdhani',sans-serif;font-weight:700;
    color:var(--saffron);font-size:.78rem;text-transform:uppercase;
    letter-spacing:.04em;margin-top:.7rem;}
  .pyq-fig{max-width:100%;max-height:320px;border:1px solid var(--border);border-radius:8px;background:#fff;}
  .pyq-ofig{max-height:90px;vertical-align:middle;border:1px solid var(--border);border-radius:6px;background:#fff;}
  .pyq-sum{width:100%;border-collapse:collapse;background:#fff;border-radius:12px;overflow:hidden;font-size:.92rem;margin:.4rem 0 1rem;}
  .pyq-sum td,.pyq-sum th{border:1px solid var(--border);padding:.45rem .7rem;text-align:left;}
  .pyq-sum th{background:#F8FAFC;}
  .more-shifts{display:flex;flex-wrap:wrap;gap:.5rem;margin:.6rem 0 1.4rem;}
  .more-shifts a{background:#fff;border:1.5px solid var(--border);border-radius:10px;padding:.4rem .75rem;font-family:'Rajdhani',sans-serif;font-weight:700;font-size:.9rem;color:var(--text);}
  body.lang-en .hi{display:none;}
  body.lang-hi .en{display:none;}
</style>"""


def esc(s):
    return html.escape(s, quote=False).replace("&lt;u&gt;", "<u>").replace("&lt;/u&gt;", "</u>")


def attr(s):
    return html.escape(s, quote=True)


# ---------------------------------------------------------------- reading a kit folder
def read_set(d):
    qs, passages = {}, {}
    for f in glob.glob(f"{d}/pass_*.txt"):
        m = re.search(r"pass_(\d+)_(\d+)\.txt$", f)
        ps = [l.strip() for l in open(f, encoding="utf-8").read().split("\n") if l.strip()]
        for n in range(int(m[1]), int(m[2]) + 1):
            passages[n] = (m[1], m[2], ps)
    for f in sorted(glob.glob(f"{d}/src_*.txt")):
        for m in re.finditer(r"^\[Q(\d+)\]\n(.*?)(?=^\[Q\d+\]|\Z)", open(f, encoding="utf-8").read(), re.S | re.M):
            n, q = int(m[1]), {}
            assert n not in qs, (f, n)
            for l in filter(None, (x.strip() for x in m[2].split("\n"))):
                k, _, v = l.partition(": ")
                assert k in ("EN", "HI", "A", "B", "C", "D", "ANS", "META"), (f, n, l[:60])
                q[k] = q[k] + "||" + v.strip() if k in ("EN", "HI") and k in q else v.strip()
            q["sec"] = q["META"].split(";")[0].strip()
            q["pass"] = passages.get(n)
            q.setdefault("HI", q["EN"])
            qs[n] = q
    return qs


def stem_html(t):
    t = t.replace("[FIGURE-BASED]", "").strip()
    segs = [s.strip() for s in t.split("||")]
    segs = [s for s in segs if s]
    out, lead = "", ""
    if len(segs) > 1 and not segs[0].startswith("|"):
        lead, segs = segs[0], segs[1:]
    text, rows = [], []

    def flush():
        nonlocal out, text, rows
        if text:
            out += f'<p class="pyq-qtext">{"<br>".join(esc(x) for x in text)}</p>'
        if rows:
            w = max(map(len, rows))
            out += '<table class="pyq-table">' + "".join(
                "<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r + [""] * (w - len(r))) + "</tr>" for r in rows) + "</table>"
        text, rows = [], []
    for s in segs:
        if s.startswith("|"):
            if text:
                flush()
            s = s[1:]
            rows.append([c.strip() for c in (s[:-1] if s.endswith("|") else s).split("|")])
        else:
            if rows:
                flush()
            text.append(s)
    flush()
    return (f'<div class="pyq-passage">{esc(lead)}</div>' if lead else "") + out


def question_html(n, q, sec, figdir, figurl):
    def lang(i):
        out = ""
        if q["pass"]:
            a, b, ps = q["pass"]
            out += f'<div class="pyq-passage"><b>Passage (Q{a}–Q{b})</b><br>{"<br>".join(esc(p) for p in ps)}</div>'
        out += stem_html(q["HI" if i else "EN"])
        if os.path.exists(f"{figdir}/Q{n}_stem.png"):
            out += f'<p><img class="pyq-fig" src="{figurl}/Q{n}_stem.png" alt="Question {n} figure" loading="lazy"></p>'
        lis = ""
        for j, L in enumerate("ABCD"):
            v = q[L]
            if " | " in v and q["sec"] != "E":
                v = v.split(" | ", 1)[i]
            if os.path.exists(f"{figdir}/Q{n}_opt{j+1}.png"):
                assert v.startswith("(figure"), (figdir, n, L, v)
                lis += f'<li><img class="pyq-ofig" src="{figurl}/Q{n}_opt{j+1}.png" alt="Option {L}" loading="lazy"></li>'
            else:
                assert not v.startswith("(figure"), ("no picture for", figdir, n, L)
                lis += f"<li>{esc(v)}</li>"
        return out + f'<ol class="pyq-opts" type="A">{lis}</ol>'
    if "[FIGURE-BASED]" in q["EN"]:
        assert os.path.exists(f"{figdir}/Q{n}_stem.png") or os.path.exists(f"{figdir}/Q{n}_opt1.png"), ("figure missing", figdir, n)
    return (f'<article class="pyq-q"><div class="pyq-qmeta">Q{n} &middot; <span class="pyq-subj"><span class="en">{esc(sec[0])}</span>'
            f'<span class="hi">{sec[1]}</span></span></div><div class="L en">{lang(0)}</div><div class="L hi" lang="hi">{lang(1)}</div></article>')


def ld_name(q):
    t = q["EN"].replace("[FIGURE-BASED]", "")
    segs = [s.strip() for s in t.split("||") if s.strip() and not s.strip().startswith("|")]
    return re.sub(r"</?u>", "", " ".join(segs)).strip()


# ---------------------------------------------------------------- one exam
def uploaded(x):
    """{(real date, shift): (stored heldOn, english url)} of the uploaded papers."""
    out = {}
    for u in re.findall(r"<loc>([^<]*)</loc>", open(x["sitemap"], encoding="utf-8").read()):
        u = html.unescape(u)
        if "?" not in u:
            continue
        g = dict(p.split("=", 1) for p in u.split("?")[1].split("&"))
        key = (real_date(g["heldOn"]), int(re.search(r"\d+", g["shift"])[0]))
        if key not in out or g["lang"] == "en":
            out[key] = dict(held=g["heldOn"], url=u, year=g["year"])
    return out


def kit_folders(exam, x):
    """{(real date, shift): folder}, read from the kit README tables."""
    out = {}
    for k in {os.path.dirname(p) for p in x["kits"]}:
        for l in open(f"{k}/README.md", encoding="utf-8"):
            c = [y.strip() for y in l.strip().strip("|").split("|")]
            if len(c) > 3 and re.match(r"\d\d \w{3} \d{4}", c[1]) and c[2].isdigit() and os.path.isdir(f"{k}/{c[0]}"):
                d, m, y = c[1].split()[:3]
                key = (f"{y}-{MON3[m.lower()]:02d}-{d}", int(c[2]))
                assert key not in out, key
                out[key] = f"{k}/{c[0]}"
    return out


def nice(d):
    y, m, dd = d.split("-")
    return f"{int(dd)} {MONTHS[int(m)-1]} {y}"


def build(exam):
    x = EXAMS[exam]
    up, kits = uploaded(x), kit_folders(exam, x)
    miss = [k for k in up if k not in kits]
    assert not miss, ("uploaded but no kit folder", miss)
    papers = sorted(up, key=lambda k: (k[0], k[1]), reverse=True)
    slug = {k: f"{exam}-{nice(k[0]).lower().replace(' ', '-')}-shift-{k[1]}" for k in papers}
    for k in papers:
        d, n = k
        qs = read_set(kits[k])
        assert sorted(qs) == list(range(1, len(qs) + 1)) and len(qs) == 100, (kits[k], len(qs))
        figdir, dst = f"{kits[k]}/fig", f"figs/{x['figs']}/{slug[k]}"
        for f in glob.glob(f"{figdir}/Q*_stem.png") + glob.glob(f"{figdir}/Q*_opt*.png"):
            os.makedirs(dst, exist_ok=True)
            shutil.copyfile(f, f"{dst}/{os.path.basename(f)}")
        url = f"{SITE}/pyq/{slug[k]}.html"
        when = f"{nice(d)} Shift {n}"
        title = f"{x['name']} {when} Question Paper – Free Online Test (PYQ)"
        desc = (f"Read all 100 questions of the {x['name']} {when} previous year paper in English & Hindi, "
                f"then attempt it free online on the real exam timer, with solutions.")
        count = {}
        for q in qs.values():
            count[q["sec"]] = count.get(q["sec"], 0) + 1
        order = list(count) if exam == "ssc-cpo" or d >= "2023" else [s for s in "MRSG" if s in count]
        table = "".join(f'<tr><td>{esc(x["sections"][s][0])} <span lang="hi">({x["sections"][s][1]})</span></td><td>{count[s]}</td></tr>' for s in order)
        crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": f"{x['name']} PYQ", "item": f"{SITE}/{x['page']}"},
            {"@type": "ListItem", "position": 3, "name": when, "item": url}]}
        quiz = {"@context": "https://schema.org", "@type": "Quiz", "name": title,
                "about": {"@type": "Thing", "name": f"{x['name']} Previous Year Paper"}, "educationalLevel": x["name"],
                "inLanguage": ["en", "hi"], "url": url,
                "hasPart": [{"@type": "Question", "position": str(i), "name": ld_name(qs[i]), "eduQuestionType": "Multiple choice"} for i in sorted(qs)]}
        ld = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
        cta = attr(up[k]["url"])
        same = [p for p in papers if p != k and up[p]["year"] == up[k]["year"]]
        more = "".join(f'<a href="{SITE}/pyq/{slug[p]}.html">{nice(p[0])} · S{p[1]}</a>' for p in same)
        subj = ", ".join(f'<a href="{SITE}/{f}">{esc(l)}</a>' for l, f in x["subjects"])
        eng = " English Comprehension is in English only, as in the exam." if exam == "ssc-cpo" else ""
        body = "\n".join(question_html(i, qs[i], x["sections"][qs[i]["sec"]], figdir, f"{SITE}/{dst}") for i in sorted(qs))
        page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<script src="/tssc-dark.js"></script><!-- TSSC-DARK-V1: dark mode (Off by default) -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{attr(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="article">
<meta property="og:title" content="{attr(title)}">
<meta property="og:description" content="{attr(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="TrickySSC">
<meta property="og:image" content="{SITE}/og-pyq.png">
<meta name="twitter:card" content="summary_large_image">
<link href="https://fonts.googleapis.com/css2?family=Rajdhani:wght@400;500;600;700&family=Baloo+2:wght@600;700;800&family=Hind:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<script type="application/ld+json">{ld(crumbs)}</script>
<script type="application/ld+json">{ld(quiz)}</script>
{CSS}
</head>
<body class="lang-en">
<nav><div class="nav-inner">
  <a class="logo" href="{SITE}/index.html">Tricky<span>SSC</span></a>
  <div class="nav-links">
    <a href="{SITE}/index.html">Home</a>
    <a href="{SITE}/{x['page']}">{x['nav']}</a>
  </div>
</div></nav>
<main class="wrap">
  <div class="crumb"><a href="{SITE}/">Home</a><span class="sep">&rsaquo;</span>
    <a href="{SITE}/{x['hub']}">{x['name']}</a><span class="sep">&rsaquo;</span>
    <a href="{SITE}/{x['page']}">PYQ</a><span class="sep">&rsaquo;</span>
    {when}</div>
  <h1>{x['name']} {when} Question Paper</h1>
  <p class="lead">Free online practice of the {x['intro']} held on {nice(d)}, Shift {n}. All 100 questions of the shift are on this page in English and Hindi, and the online test has step-by-step solutions.{eng} Marking: {x['marking']}. Tap “Start Free Online Test” to attempt it on a {x['timer']}.</p>
  <table class="pyq-sum"><tr><th>Section</th><th>Questions</th></tr>{table}<tr><td><b>Total</b></td><td><b>100 &middot; 100 marks &middot; {x['minutes']} minutes</b></td></tr></table>
  <div class="toolbar"><div class="lang-toggle"><button id="btn-en" class="active" onclick="setLang('en')">English</button><button id="btn-hi" onclick="setLang('hi')">हिंदी</button></div></div>
  <a class="pyq-cta" href="{cta}">▶ Start Free Online Test – 100 Questions, Timed</a>
  <h2 class="sec-head">Questions</h2>
<section>
{body}
</section>
  <a class="pyq-cta" href="{cta}">▶ Start Free Online Test – 100 Questions, Timed</a>
  <h2 class="sec-head">More {x['name']} question papers</h2>
  <div class="more-shifts">{more}</div>
  <p class="lead">See all papers on the <a href="{SITE}/{x['page']}">{x['name']} previous year papers page</a>, or practise one section at a time: {subj}.</p>
</main>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"
  onload="renderMathInElement(document.body,{{delimiters:[{{left:'\\\\(',right:'\\\\)',display:false}}]}})"></script>
<script>function setLang(l){{document.body.className='lang-'+l;document.getElementById('btn-en').classList.toggle('active',l==='en');document.getElementById('btn-hi').classList.toggle('active',l==='hi');}}</script>
<script src="/tssc-getapp.js" defer></script>
</body>
</html>
"""
        open(f"pyq/{slug[k]}.html", "w", encoding="utf-8", newline="\n").write(page)
    patch_list_page(x, papers, slug, up)
    add_to_sitemap([slug[k] for k in papers])
    print(f"{exam}: {len(papers)} paper pages")


def patch_list_page(x, papers, slug, up):
    t = open(x["page"], encoding="utf-8").read()
    # 1. a "Paper" link in each row, exactly as the PYQ page builder writes it
    for k in papers:
        pid = f"&amp;heldOn={up[k]['held']}&amp;lang=en&amp;"
        url = f"{SITE}/pyq/{slug[k]}.html"
        if f'href="{url}" title=' in t:
            continue
        pat = re.compile(r'<a class="pyq-lang-link" href="[^"]*shift=Shift-%d%s[^"]*" title="([^"]*?) — English">EN</a>' % (k[1], re.escape(pid)))
        t, n = pat.subn(lambda m: f'<a class="pyq-lang-link" href="{url}" title="{m[1]} — question paper">Paper</a>' + m[0], t)
        assert n == 1, ("row not found", k, n)
    # 2. the "Read the question papers" box after the list (after the closing tags of the list card)
    st = "background:#F8FAFC;border:1.5px solid #E2E8F0;border-radius:10px;padding:0.4rem 0.75rem;font-family:'Rajdhani',sans-serif;font-weight:700;font-size:0.88rem;color:#1A202C;"
    links = "".join(f'<a href="{SITE}/pyq/{slug[k]}.html" style="{st}">{nice(k[0])} &middot; Shift {k[1]}</a>' for k in papers)
    box = f"""<!-- TSSC-PAPERPAGES-V2:START: read any paper as a static page -->
    <div style="margin-top:1.4rem;background:#fff;border:1px solid #E2E8F0;border-radius:16px;padding:1.1rem 1.2rem;box-shadow:0 2px 8px rgba(0,0,0,0.05);">
      <h2 style="font-family:'Rajdhani',sans-serif;font-weight:800;font-size:1.12rem;color:#1A202C;margin:0 0 0.3rem;">Read the question papers</h2>
      <p style="color:#4A5568;font-size:0.86rem;line-height:1.55;margin:0 0 0.8rem;">All 100 questions of each shift on one page, in English and Hindi.</p>
      <div style="display:flex;flex-wrap:wrap;gap:0.5rem;">{links}</div>
    </div>
    <!-- TSSC-PAPERPAGES-V2:END -->"""
    if "TSSC-PAPERPAGES-V2:START" in t:
        t = re.sub(r"<!-- TSSC-PAPERPAGES-V2:START.*?TSSC-PAPERPAGES-V2:END -->", lambda m: box, t, flags=re.S)
    else:
        a = re.search(r"<!-- TSSC-(CPO-V1|RRBGD-SUBJ-V1): subject-wise PYQ pages -->", t)
        t = t[:a.start()] + box + "\n\n    " + t[a.start():]
    open(x["page"], "w", encoding="utf-8", newline="\n").write(t)


def add_to_sitemap(slugs):
    t = open("sitemap.xml", encoding="utf-8").read()
    new = "".join(f"  <url>\n    <loc>{SITE}/pyq/{s}.html</loc>\n    <lastmod>{date.today()}</lastmod>\n    <changefreq>monthly</changefreq>\n"
                  f"    <priority>0.7</priority>\n  </url>\n" for s in slugs if f"/pyq/{s}.html<" not in t)
    t = t.replace("</urlset>", new + "</urlset>")
    open("sitemap.xml", "w", encoding="utf-8", newline="\n").write(t)


if __name__ == "__main__":
    for e in EXAMS:
        build(e)
