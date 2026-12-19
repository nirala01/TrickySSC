#!/usr/bin/env python3
"""
TSSC-UPCH-V1 (19 Dec 2026) — chapter-wise PYQ tests for UP Police Constable and UP Police SI.

Kept apart from the combined SSC chapter-wise build (build_pyq_chapters.py): a UP Police
chapter test holds only that exam's own previous year questions.

For each exam it:
  1. reads the PYQ question docs of that exam from Firestore (exam == up-police-constable /
     up-police-si; only the fields it needs),
  2. pairs the English and Hindi copy of every question by paper and question number,
  3. keeps questions whose chapterId is in the site's chapter list (pyq-chapter-test.html),
     and chapterConf >= 0.7 (a missing conf = tagged at upload = fine),
  4. cuts each chapter into tests of 25 in a stable paper order (newest papers first on the
     first run; papers added later go to the end, so an old test never changes),
  5. writes pyq-chapters/<upp|upsi>/<chapterId>.json (read by pyq-chapter-test.html?tier=upp|upsi)
     and pyq-chapters/<upp|upsi>/index.json,
  6. rewrites the chapter list between <!-- TSSC-UPCH:START --> and <!-- TSSC-UPCH:END --> in
     up-police-constable-chapter-wise-pyq.html / up-police-si-chapter-wise-pyq.html.

Usage
    python scripts/build_up_pyq_chapters.py
    python scripts/build_up_pyq_chapters.py --dump DIR    # build from saved docs (tests): DIR/<exam>.json
"""
import argparse, datetime as dt, html, json, os, re, sys, urllib.request

PROJECT = "trickyssc-17bb3"
API_KEY = "AIzaSyC4kjEYEZ6Zit9su9V5xpUhMd7vLhE90zA"          # public web key — read-only use
FS = f"https://firestore.googleapis.com/v1/projects/{PROJECT}/databases/(default)/documents"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SET_SIZE, MIN_SET, CONF_MIN, MIN_CHAPTER = 25, 10, 0.7, 5   # a chapter with fewer than 5 questions gets no test yet
TODAY = dt.date.today().isoformat()
SITE = "https://trickyssc.com"

EXAMS = {
    "up-police-constable": {"tier": "upp", "name": "UP Police Constable", "page": "up-police-constable-chapter-wise-pyq.html",
                            "subjects": ["ga", "hindi", "quant", "reasoning", "law"]},
    "up-police-si":        {"tier": "upsi", "name": "UP Police SI", "page": "up-police-si-chapter-wise-pyq.html",
                            "subjects": ["hindi", "law", "ga", "quant", "reasoning"]},
}
SUBJ_LABEL = {"hindi": ("General Hindi", "सामान्य हिंदी", "📝"), "law": ("Law & Constitution", "विधि एवं संविधान", "⚖️"),
              "ga": ("General Knowledge", "सामान्य ज्ञान", "🌍"), "quant": ("Numerical Ability", "संख्यात्मक योग्यता", "🔢"),
              "reasoning": ("Reasoning", "तर्कशक्ति", "🧠"), "english": ("English", "English", "✍️"), "computer": ("Computer", "Computer", "💻")}

# chapter names and subjects: the same list the player uses
_player = open(os.path.join(ROOT, "pyq-chapter-test.html"), encoding="utf-8").read()
CANON = json.loads(re.search(r"const CANON = (\{.*?\});\n", _player, re.S).group(1))
NAME, SUBJ_OF = {}, {}
for _s, _v in CANON["subjects"].items():
    for _c in _v.get("chapters", []):
        NAME[_c["id"]] = _c["name"]; SUBJ_OF[_c["id"]] = _s
OTHER_NAME = {"hindi.other": "हिंदी साहित्य एवं अन्य (Literature & other)", "ga.other": "Other GK topics",
              "quant.other": "Other maths topics", "reason.other": "Other reasoning topics"}


# ── Firestore ────────────────────────────────────────────────────────────────
def _val(v):
    if v is None: return None
    for k in ("stringValue", "booleanValue"):
        if k in v: return v[k]
    if "integerValue" in v: return int(v["integerValue"])
    if "doubleValue" in v: return float(v["doubleValue"])
    if "timestampValue" in v: return v["timestampValue"]
    return None

def _post(url, body):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0 (TrickySSC up-chapters builder)"}, method="POST")
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read().decode())

FIELDS = ["paperId", "exam", "qNum", "language", "subject", "chapterId", "chapterConf", "year", "shift", "heldOn", "type", "mockId"]
def fetch(exam, page=3000):
    out, cursor = [], None
    while True:
        q = {"from": [{"collectionId": "questions"}], "select": {"fields": [{"fieldPath": f} for f in FIELDS]},
             "where": {"fieldFilter": {"field": {"fieldPath": "exam"}, "op": "EQUAL", "value": {"stringValue": exam}}},
             "orderBy": [{"field": {"fieldPath": "__name__"}, "direction": "ASCENDING"}], "limit": page}
        if cursor: q["startAt"] = {"values": [{"referenceValue": cursor}], "before": False}
        rows = _post(f"{FS}:runQuery?key={API_KEY}", {"structuredQuery": q})
        docs = [r["document"] for r in rows if r.get("document")]
        for d in docs:
            rec = {k: _val(v) for k, v in (d.get("fields") or {}).items()}
            rec["_id"] = d["name"].rsplit("/", 1)[-1]
            out.append(rec)
        if len(docs) < page: break
        cursor = docs[-1]["name"]
    return out


# ── shaping ──────────────────────────────────────────────────────────────────
def lang(v): return "hi" if re.match(r"^\s*h", str(v or ""), re.I) else "en"
def shift(v):
    d = re.findall(r"\d+", str(v or "")); return ("Shift " + d[0]) if d else str(v or "").strip()
def pretty(held):
    try: return dt.date.fromisoformat(str(held)[:10]).strftime("%d %b %Y").lstrip("0")
    except Exception: return str(held or "")
def paper_key(q): return "|".join(str(q.get(k) or "") for k in ("year", "heldOn")) + "|" + shift(q.get("shift"))

def eligible(q):
    cid = q.get("chapterId") or ""
    if cid not in NAME: return False
    c = q.get("chapterConf")
    try: return c is None or float(c) >= CONF_MIN
    except Exception: return True

def chapter_name(cid): return OTHER_NAME.get(cid, NAME[cid])

def build(exam, docs):
    cfg = EXAMS[exam]; folder = os.path.join(ROOT, "pyq-chapters", cfg["tier"]); os.makedirs(folder, exist_ok=True)
    docs = [d for d in docs if str(d.get("type") or "pyq") == "pyq" and not d.get("mockId")]
    grid, meta = {}, {}
    for d in docs:
        try: n = int(d.get("qNum") or 0)
        except Exception: n = 0
        if not n: continue
        k = paper_key(d)
        grid.setdefault(k, {"en": {}, "hi": {}})[lang(d.get("language"))][n] = d
        meta.setdefault(k, {"year": str(d.get("year") or ""), "heldOn": str(d.get("heldOn") or ""), "shift": shift(d.get("shift"))})

    state_path = os.path.join(folder, "state.json")
    state = json.load(open(state_path, encoding="utf-8")) if os.path.exists(state_path) else {"order": []}
    order = [k for k in state["order"] if k in grid]
    new = sorted([k for k in grid if k not in order], key=lambda k: meta[k]["heldOn"], reverse=True)
    order += new
    json.dump({"order": order, "updated": TODAY}, open(state_path, "w", encoding="utf-8"), ensure_ascii=False, indent=0)

    chapters, counts = {}, {"papers": len(order), "questions": 0, "in_tests": 0, "untagged": 0, "low_conf": 0}
    for k in order:
        m = meta[k]; label = f"{cfg['name']} {m['year']} · {pretty(m['heldOn'])} · {m['shift']}".replace(" ·  ·", " ·")
        g = grid[k]
        for n in sorted(set(g["en"]) | set(g["hi"])):
            en, hi = g["en"].get(n), g["hi"].get(n)
            q = en or hi; counts["questions"] += 1
            cid = (en or {}).get("chapterId") or (hi or {}).get("chapterId") or ""
            if not cid: counts["untagged"] += 1; continue
            q = dict(q); q["chapterId"] = cid
            if not eligible(q): counts["low_conf"] += 1; continue
            counts["in_tests"] += 1
            chapters.setdefault(cid, []).append({"en": en["_id"] if en else None, "hi": hi["_id"] if hi else None, "p": label, "q": n, "x": exam})

    index, keep = {}, set()
    for cid, items in sorted(chapters.items()):
        if len(items) < MIN_CHAPTER: counts["small_chapter"] = counts.get("small_chapter", 0) + len(items); continue
        full = len(items) // SET_SIZE
        sets = [items[i * SET_SIZE:(i + 1) * SET_SIZE] for i in range(full)]
        rem = items[full * SET_SIZE:]
        if rem:
            if len(rem) >= MIN_SET or not sets: sets.append(rem)
            else: sets[-1] = sets[-1] + rem
        sets = [{"n": i + 1, "qs": s} for i, s in enumerate(sets)]
        subj = SUBJ_OF[cid]
        data = {"exam": "ssc", "tier": cfg["tier"], "chapter": cid, "name": chapter_name(cid), "subject": subj,
                "count": len(items), "built": TODAY, "sets": sets}
        path = os.path.join(folder, cid + ".json"); keep.add(cid + ".json")
        old = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
        if old.get("sets") != sets:
            open(path, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
        index.setdefault(subj, []).append({"id": cid, "name": chapter_name(cid), "count": len(items), "tests": len(sets),
                                           "sizes": [len(s["qs"]) for s in sets],
                                           "years": sorted({x["p"].split(" · ")[0].rsplit(" ", 1)[-1] for x in items})})
    for f in os.listdir(folder):                       # a chapter that lost all its questions
        if f.endswith(".json") and f not in keep and f not in ("index.json", "state.json"): os.remove(os.path.join(folder, f))
    for subj in index: index[subj].sort(key=lambda c: (c["id"].endswith(".other"), -c["count"]))
    years = sorted({meta[k]["year"] for k in order if meta[k]["year"]}, reverse=True)
    idx = {"exam": exam, "built": TODAY, "counts": counts, "years": years, "subjects": index}
    json.dump(idx, open(os.path.join(folder, "index.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    write_page(exam, idx)
    print(f"{exam}: {counts} -> {sum(len(v) for v in index.values())} chapters")
    return idx


# ── pages (TSSC-UPCH-V2, 19 Dec 2026) ─────────────────────────────────────────
# The same three kinds of page as the SSC chapter-wise PYQs (scripts/build_pyq_chapters.py), made with that
# script's own layout, styles and scripts:  hub  ->  one page per subject  ->  one page per chapter, each test
# with a हिंदी and an English button.
#   hub      up-police-si-chapter-wise-pyq.html
#   subject  up-police-si-<subject>-chapter-wise-pyq.html
#   chapter  up-police-si-<chapter id with dashes>-pyq.html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_pyq_chapters as B
E = B.E
SUBJ_SLUG = {"ga": "gk", "hindi": "hindi", "law": "law", "quant": "numerical-ability", "reasoning": "reasoning", "english": "english", "computer": "computer"}
PAGE_CFG = {
    "up-police-constable": {"slug": "up-police-constable", "course": "up-police-constable.html", "papers": "up-police-constable-pyq.html",
                            "mock": "up-police-constable-mock-test.html", "notes": "up-police-constable-notes.html", "marks": "+2 for a correct answer"},
    "up-police-si":        {"slug": "up-police-si", "course": "up-police-si.html", "papers": "up-police-si-pyq.html",
                            "mock": "up-police-si-mock-test.html", "notes": "up-police-si-notes.html", "marks": "+2.5 for a correct answer"},
}

def _setup(exam):
    """point the SSC generator's helpers at this exam"""
    cfg = EXAMS[exam]; pc = PAGE_CFG[exam]; slug = pc["slug"]; name = cfg["name"]; tier = cfg["tier"]
    B.HUB = cfg["page"]; B.PLAYER_TIER = tier
    B.SUBJECTS = {k: (SUBJ_SLUG.get(k, k), SUBJ_LABEL.get(k, (k.title(),))[0], "#0EA5E9", SUBJ_LABEL.get(k, ("", "", "📘"))[2], i + 1)
                  for i, k in enumerate(cfg["subjects"] + [x for x in SUBJ_LABEL if x not in cfg["subjects"]])}
    B.SUBJ_ICON = {k: v[2] for k, v in SUBJ_LABEL.items()}
    B.chapter_file = lambda cid: f"{slug}-{cid.replace('.', '-')}-pyq.html"
    B.subject_file = lambda subj: f"{slug}-{B.SUBJECTS[subj][0]}-chapter-wise-pyq.html"
    B.test_href = lambda cid, n: f"/pyq-chapter-test.html?tier={tier}&chapter={cid}&test={n}"
    B.exam_tags = lambda exams: ""
    def tiles(ch):
        out = []
        for i, nq in enumerate(ch["sizes"], 1):
            h = B.test_href(ch["id"], i)
            out.append(f'<div class="tt" data-ch="{ch["id"]}" data-n="{i}" data-href="{h}"><span class="tt-n">Test {i}</span><span class="tt-q">{nq} questions</span>'
                       f'<a class="tt-go tt-hi" data-lang="hi" href="{h}&lang=hi">हिंदी &rarr;</a>'
                       + ("" if ch["id"].startswith("hindi.") else f'<a class="tt-go" data-lang="en" href="{h}&lang=en">English &rarr;</a>') + '</div>')   # General Hindi is asked in Hindi only
        return '<div class="test-grid">' + "".join(out) + "</div>"
    B.tiles = tiles
    def nav():
        return f"""<nav class="nav"><div class="nav-inner">
  <a class="logo" href="/index.html">Tricky<span>SSC</span></a>
  <button class="nav-toggle" type="button" aria-label="Menu" aria-expanded="false" onclick="var m=document.getElementById('navLinks');var o=m.classList.toggle('open');this.setAttribute('aria-expanded',o);"><span></span></button>
  <div class="nav-links" id="navLinks">
    <a href="/index.html">Home</a>
    <a href="/{pc['course']}">{E(name)}</a>
    <a href="/{B.HUB}" class="on">Chapter-wise PYQ</a>
    <a href="/{pc['papers']}">Full papers</a>
    <a href="/{pc['mock']}">Mock tests</a>
    <a href="/{pc['notes']}">Study notes</a>
  </div>
  <div class="nav-acct" id="navAccount"><a class="nav-cta" href="/login.html" onclick="tsscStashReturn&amp;&amp;tsscStashReturn()">👤 Login</a></div>
</div></nav>"""
    B.nav = nav
    def foot(index):
        links = [f'<a href="/index.html">Home</a>', f'<a href="/{pc["course"]}">{E(name)}</a>', f'<a href="/{B.HUB}">Chapter-wise PYQ</a>']
        links += [f'<a href="/{B.subject_file(s)}">{E(B.subj_short(s))} PYQ</a>' for s in _subjects(index)]
        links += [f'<a href="/{pc["papers"]}">{E(name)} full papers</a>', f'<a href="/{pc["mock"]}">{E(name)} mock tests</a>']
        return f"""<footer><div class="wrap">{''.join(links)}
<p style="margin-top:.9rem;font-size:.82rem;">&copy; {dt.date.today().year} TrickySSC — free {E(name)} previous year questions, chapter-wise, in Hindi and English.</p></div></footer>"""
    B.foot = foot
    # attempted-test marks: this exam's own attempts only (attempt.tier = upp / upsi, keys cwp_ssc_<tier>_…)
    js = B._SSC_ATTEMPT_JS
    for x, y in (("'tsscPyqChAtt:all:'", f"'tsscPyqChAtt:{tier}:'"), ("{fieldPath:'analyticsV'}]}", "{fieldPath:'analyticsV'},{fieldPath:'tier'}]}"),
                 ("if(v('type')!=='pyq-chapter') return;", f"if(v('type')!=='pyq-chapter'||v('tier')!=='{tier}') return;"), ("/^cwp_ssc_all_(.+)_T", f"/^cwp_ssc_{tier}_(.+)_T")):
        assert x in js, x
        js = js.replace(x, y)
    B.ATTEMPT_JS = js
    return cfg, pc, name

if not hasattr(B, "_SSC_ATTEMPT_JS"): B._SSC_ATTEMPT_JS = B.ATTEMPT_JS

def _subjects(index): return [s for s in B.SUBJECTS if s in index]
def _hi(subj): return SUBJ_LABEL.get(subj, ("", ""))[1]
def _yr(years):
    ys = sorted(years); return f"{ys[0]}–{ys[-1]}" if len(ys) > 1 else (ys[0] if ys else "")
FREE_UP = """<div class="cw-free" role="note"><span class="cw-free-tag">100% FREE</span><span class="cw-free-txt">All chapter-wise PYQ tests are free &mdash; every chapter, every test, in हिंदी and English.<small>No pass or payment needed. Just sign in and start. <span lang="hi">सभी अध्याय-वार PYQ टेस्ट बिल्कुल फ्री हैं।</span></small></span></div>"""

def _chapters(idx, exam):
    """index.json chapters in the shape the SSC helpers expect"""
    out = {}
    for subj, chs in idx["subjects"].items():
        out[subj] = [dict(c, subject=subj, en=True, hi=True, waiting=0, exams={exam: c["count"]}, years=sorted(c["years"])) for c in chs]
    return out

def _hub(exam, idx, index):
    cfg, pc, name = _setup(exam); c = idx["counts"]; ny = ", ".join(idx["years"])
    tot_q = sum(x["count"] for v in index.values() for x in v); tot_t = sum(x["tests"] for v in index.values() for x in v); tot_c = sum(len(v) for v in index.values())
    cards = []
    for s in _subjects(index):
        chs = index[s]; q = sum(x["count"] for x in chs); t = sum(x["tests"] for x in chs)
        top = ", ".join(x["name"] for x in chs[:4] if not x["id"].endswith(".other"))
        cards.append(f"""<article class="sub" style="{B.accent_css(s)}">
<div class="sub-top"><div class="sub-ic" aria-hidden="true">{B.SUBJ_ICON.get(s, '📘')}</div><div class="sub-name">{E(B.subj_label(s))} <span lang="hi">({E(_hi(s))})</span><small>Previous year questions, chapter wise</small></div></div>
<div class="sub-stats"><div class="sub-stat"><b>{len(chs)}</b><span>Chapters</span></div><div class="sub-stat"><b>{t}</b><span>Tests</span></div><div class="sub-stat"><b>{q}</b><span>PYQs</span></div></div>
<p class="sub-desc"><b>Most asked:</b> {E(top)}.</p>
<a class="sub-btn" href="/{B.subject_file(s)}">Open {E(B.subj_short(s))} chapters <em>&rarr;</em></a></article>""")
    body = B.crumbs([("Home", "/index.html"), (E(name), "/" + pc["course"]), ("Chapter-wise PYQ", "")])
    body += B.hero(f"{E(name)} Chapter-wise Previous Year Questions — Free PYQ Tests in हिंदी &amp; English",
                   f"Every question from the {c['papers']} {E(name)} papers ({E(ny)}) on TrickySSC, sorted by chapter. Pick a subject, then a chapter, and practise {SET_SIZE} questions at a time with the paper and shift under every question. <span lang=\"hi\">(हर अध्याय के सभी PYQ एक साथ, फ्री)</span>",
                   [f"<b>{c['papers']}</b> Papers", f"<b>{tot_q}</b> PYQs", f"<b>{tot_c}</b> Chapters", f"<b>{tot_t}</b> Tests", "<b>हिंदी</b> &amp; English"], "📌").replace(B.FREE, FREE_UP)
    qa = [(f"Are these real {name} previous year questions?", f"Yes. Every question comes from a {name} paper ({ny}) on TrickySSC, and the paper date and shift are shown under the question."),
          ("How many questions are in one test?", f"{SET_SIZE}. The last test of a chapter can be a little shorter or longer, so that no question is left out."),
          ("Can I take the tests in Hindi?", "Yes. Every test has a हिंदी button and an English button, and you can switch a question to the other language inside the test."),
          ("Is there negative marking?", f"No. Tests give {pc['marks']} and nothing is cut for a wrong answer, as in the {name} exam."),
          ("Are the tests free?", "Yes, every test is free. A free TrickySSC account is needed so that your attempts and solutions are saved.")]
    body += f"""<main>
<section id="subjects"><h2>Choose a subject (विषय चुनें)</h2><p>Each subject page lists its chapters with their tests. Attempted tests are marked and keep a Review link.</p>
<div class="sub-grid">{''.join(cards)}</div></section>
<section id="why"><h2>Why chapter-wise PYQs?</h2>
<p>A full paper tells you your score. The same questions chapter by chapter tell you <b>which chapters</b> cost you marks, and show how {E(name)} asks each topic year after year. These tests hold only real previous year questions, so the level is the real level.</p></section>
<section id="faq"><h2>Frequently asked questions</h2>{B.faq_html(qa)}</section>
<section id="more"><h2>More {E(name)} practice</h2><div class="link-row">
<a href="/{pc['papers']}">{E(name)} previous year papers<span>Full papers and section-wise tests</span></a>
<a href="/{pc['mock']}">{E(name)} mock tests<span>Mock 1 and 2 are free</span></a>
<a href="/{pc['notes']}">{E(name)} study notes<span>Chapter by chapter, free</span></a>
<a href="/{pc['course']}">{E(name)} — everything<span>Papers, mocks, notes and current affairs</span></a></div></section>
</main>"""
    title = f"{name} Chapter-wise PYQ – {tot_q} Previous Year Questions in {tot_c} Chapters | TrickySSC"
    desc = f"Free {name} chapter-wise previous year questions: {tot_q} PYQs from {c['papers']} papers ({ny}) in {tot_c} chapters, tests of {SET_SIZE} in Hindi and English with solutions."
    head = B.ld_breadcrumb([("Home", "index.html"), (name, pc["course"]), ("Chapter-wise PYQ", B.HUB)]) \
         + B.ld_collection(title, desc, B.HUB, f"{name} previous year questions chapter wise", "Subjects", [(B.subj_label(s), B.subject_file(s)) for s in _subjects(index)]) + B.ld_faq(qa)
    return B.page(title, desc, B.HUB, body, index, extra_head=head)

def _subject(exam, idx, index, subj):
    cfg, pc, name = _setup(exam); short = B.subj_short(subj); chs = index[subj]
    q = sum(x["count"] for x in chs); t = sum(x["tests"] for x in chs)
    top = sorted(chs, key=lambda x: -x["count"])[:8]
    table = "".join(f'<tr><td><a href="/{B.chapter_file(x["id"])}">{E(x["name"])}</a></td><td class="num">{x["count"]}</td><td>{E(_yr(x["years"]))}</td><td class="num">{x["tests"]}</td></tr>' for x in top)
    body = B.crumbs([("Home", "/index.html"), (E(name), "/" + pc["course"]), ("Chapter-wise PYQ", "/" + B.HUB), (E(short), "")])
    body += B.hero(f"{E(name)} {E(short)} Previous Year Questions Chapter Wise <span lang=\"hi\">({E(_hi(subj))})</span>",
                   f"Pick a {E(short)} chapter and practise the real questions asked in {E(name)} papers, {SET_SIZE} at a time, with full solutions and the paper and shift under every question, in हिंदी or English.",
                   [f"<b>{len(chs)}</b> Chapters", f"<b>{t}</b> Tests", f"<b>{q}</b> PYQs", f"<b>{SET_SIZE}</b> Questions per Test", "<b>हिंदी</b> &amp; English"], B.SUBJ_ICON.get(subj)).replace(B.FREE, FREE_UP)
    qa = [(f"Are these real {name} {short} questions?", f"Yes. All {q} questions come from {name} papers on TrickySSC, and the paper date and shift are shown under each question."),
          (f"How many {short} chapters have tests?", f"{len(chs)} chapters, {t} tests in all. A test has {SET_SIZE} questions; the last test of a chapter can be a little shorter or longer."),
          ("Can I practise in Hindi?", "Yes. Every test has a हिंदी button and an English button."),
          ("Is there negative marking?", f"No. Tests give {pc['marks']} and nothing is cut for a wrong answer."),
          ("Are the tests free?", "Yes, every test is free with a free TrickySSC account.")]
    body += f"""<main>
<section id="chapters">
<h2>All {len(chs)} {E(short)} Chapters — Pick a Chapter</h2>
<p>Tap <b>Practice</b> for the chapter page, or the arrow to open its tests right here.</p>
<div class="search">🔍 <input placeholder="Search a chapter…" oninput="var v=this.value.toLowerCase();document.querySelectorAll('.ch-item').forEach(function(c){{c.classList.toggle('hidden',v&&c.getAttribute('data-name').indexOf(v)<0)}})"></div>
<div class="subj-nav">{''.join(f'<a href="/{B.subject_file(s)}">{E(B.subj_short(s))}</a>' for s in _subjects(index) if s != subj)}</div>
<ol class="ch-list">{''.join(B.chapter_row(x) for x in chs)}</ol>
</section>
<section id="weightage"><h2>Which {E(short)} chapters are asked most in {E(name)}?</h2><p>Counted across every {E(name)} paper on this site.</p>
<div class="tbl-wrap"><table><thead><tr><th>Chapter</th><th>PYQs</th><th>Papers</th><th>Tests</th></tr></thead><tbody>{table}</tbody></table></div></section>
<section id="how"><h2>How these tests work</h2>
<p>Every question here was asked in a real {E(name)} paper. Tests run with an optional 15-minute timer, give {pc['marks']} with no negative marking, and show a solution for every question in Hindi and English. Attempted tests are marked and keep a Review link.</p></section>
<section id="faq"><h2>{E(name)} {E(short)} PYQ — Frequently Asked Questions</h2>{B.faq_html(qa)}</section>
<section id="more"><h2>More {E(name)} practice</h2><div class="link-row">
<a href="/{B.HUB}">All chapter-wise PYQ subjects<span>{E(', '.join(B.subj_short(s) for s in _subjects(index)))}</span></a>
<a href="/{pc['papers']}">{E(name)} previous year papers<span>Full papers and section-wise tests</span></a>
<a href="/{pc['mock']}">{E(name)} mock tests<span>Mock 1 and 2 are free</span></a></div></section>
</main>"""
    f = B.subject_file(subj)
    title = f"{name} {short} PYQ Chapter Wise – {q} Previous Year Questions | TrickySSC"
    desc = f"Free {name} {short} previous year questions chapter wise: {q} PYQs in {len(chs)} chapters, {t} tests of {SET_SIZE} in Hindi and English, with solutions."
    head = B.ld_breadcrumb([("Home", "index.html"), (name, pc["course"]), ("Chapter-wise PYQ", B.HUB), (short + " PYQ", f)]) \
         + B.ld_collection(title, desc, f, f"{name} {short} previous year questions", f"{short} chapters", [(x["name"], B.chapter_file(x["id"])) for x in chs]) + B.ld_faq(qa)
    return f, B.page(title, desc, f, body, index, subj=subj, extra_head=head, extra_js=B.ATTEMPT_JS)

def _chapter(exam, idx, index, ch):
    cfg, pc, name = _setup(exam); subj = ch["subject"]; short = B.subj_short(subj); cn = ch["name"]; yr = _yr(ch["years"])
    sib = "".join(f'<a href="/{B.chapter_file(x["id"])}">{B.icon_of(x["id"])} {E(x["name"])}<span>{x["count"]} PYQs · {x["tests"]} test{"s" if x["tests"] != 1 else ""}</span></a>'
                  for x in [x for x in index[subj] if x["id"] != ch["id"]][:12])
    body = B.crumbs([("Home", "/index.html"), (E(name), "/" + pc["course"]), ("Chapter-wise PYQ", "/" + B.HUB), (E(short), "/" + B.subject_file(subj)), (E(cn), "")])
    body += B.hero(f"{E(cn)} — {E(name)} Previous Year Questions {yr}",
                   f"{ch['count']} real {E(name)} questions on {E(cn)} from the {yr} papers, as tests of {SET_SIZE}. Every question shows the paper and shift it came from and has a solution in हिंदी and English.",
                   [f"<b>{ch['count']}</b> PYQs", f"<b>{ch['tests']}</b> Test{'s' if ch['tests'] != 1 else ''}", f"<b>{yr}</b> Papers" if yr else "", "<b>हिंदी</b> &amp; English"], B.icon_of(ch["id"])).replace(B.FREE, FREE_UP)
    qa = [(f"How many {cn} questions has {name} asked?", f"{ch['count']} questions in the {yr} papers on TrickySSC."),
          (f"Are these the actual {name} questions?", "Yes, not model questions. The paper date and shift are shown under every question, in the test and in the review."),
          ("Is it free and available in Hindi?", "Yes on both counts. Sign in with a free TrickySSC account; every test has a हिंदी button and an English button."),
          ("Is there negative marking?", f"No. Tests give {pc['marks']} and nothing is cut for a wrong answer.")]
    body += f"""<main>
<section id="tests"><h2>{E(cn)} Tests — Pick a Test and Start</h2>
<p>Choose <b>हिंदी</b> or <b>English</b> on a test. Attempted tests are marked and keep a Review link.</p>
{B.tiles(ch)}</section>
<section id="about"><h2>About these questions</h2>
<p>These are the actual {E(cn)} questions asked in {E(name)} papers ({yr}), newest papers first. Tests give {pc['marks']} with no negative marking. After you submit, the review shows every solution and your time on each question.</p></section>
<section id="related"><h2>Other {E(short)} chapters</h2><div class="link-row">{sib}<a href="/{B.subject_file(subj)}">All {E(short)} chapters<span>Full chapter list with PYQ counts</span></a></div></section>
<section id="faq"><h2>{E(cn)} PYQ — Frequently Asked Questions</h2>{B.faq_html(qa)}</section>
<section id="more"><h2>More {E(name)} practice</h2><div class="link-row">
<a href="/{B.HUB}">Chapter-wise PYQ — all subjects<span>Every chapter of {E(name)}</span></a>
<a href="/{pc['papers']}">{E(name)} previous year papers<span>Full papers and section-wise tests</span></a>
<a href="/{pc['mock']}">{E(name)} mock tests<span>Mock 1 and 2 are free</span></a></div></section>
</main>"""
    f = B.chapter_file(ch["id"])
    title = f"{cn} PYQ – {name} Previous Year Questions Chapter Wise | TrickySSC"
    desc = f"Practise {ch['count']} real {name} {cn} previous year questions ({yr}) as tests of {SET_SIZE}, in Hindi and English, with solutions and the paper and shift under every question. Free."
    head = B.ld_breadcrumb([("Home", "index.html"), (name, pc["course"]), ("Chapter-wise PYQ", B.HUB), (short, B.subject_file(subj)), (cn, f)]) \
         + B.ld_collection(title, desc, f, f"{name} {cn} previous year questions", f"{cn} PYQ tests", [(f"{cn} PYQ Test {i}", B.test_href(ch["id"], i).lstrip("/")) for i in range(1, ch["tests"] + 1)]) + B.ld_faq(qa)
    return f, B.page(title, desc, f, body, index, subj=subj, extra_head=head, extra_js=B.ATTEMPT_JS)

def write_page(exam, idx):
    cfg = EXAMS[exam]; index = _chapters(idx, exam); _setup(exam)
    folder = os.path.join(ROOT, "pyq-chapters", cfg["tier"])
    files = {cfg["page"]: _hub(exam, idx, index)}
    for s in _subjects(index):
        f, txt = _subject(exam, idx, index, s); files[f] = txt
    for s, chs in index.items():
        for ch in chs:
            f, txt = _chapter(exam, idx, index, ch); files[f] = txt
    pj = os.path.join(folder, "pages.json")
    old = json.load(open(pj, encoding="utf-8")) if os.path.exists(pj) else []
    for f in old:                                            # a chapter that lost all its questions
        if f not in files and os.path.exists(os.path.join(ROOT, f)): os.remove(os.path.join(ROOT, f))
    changed = 0
    for f, txt in files.items():
        fp = os.path.join(ROOT, f); prev = open(fp, encoding="utf-8").read() if os.path.exists(fp) else None
        if prev != txt: open(fp, "w", encoding="utf-8", newline="").write(txt); changed += 1
    json.dump(sorted(files), open(pj, "w", encoding="utf-8"), indent=0)
    print(f"  pages: {len(files)} ({changed} written)")
    return sorted(files)

def update_sitemap():
    """every UP Police chapter-wise PYQ page, between its own markers in sitemap.xml"""
    path = os.path.join(ROOT, "sitemap.xml")
    if not os.path.exists(path): return
    files = []
    for cfg in EXAMS.values():
        pj = os.path.join(ROOT, "pyq-chapters", cfg["tier"], "pages.json")
        if os.path.exists(pj): files += json.load(open(pj, encoding="utf-8"))
    hubs = {c["page"] for c in EXAMS.values()}
    s = open(path, encoding="utf-8").read()
    block = "<!-- UPCH:START (generated by scripts/build_up_pyq_chapters.py) -->\n" + "".join(
        f"  <url>\n    <loc>{SITE}/{f}</loc>\n    <changefreq>weekly</changefreq>\n    <priority>{'0.8' if 'chapter-wise-pyq' in f else '0.7'}</priority>\n  </url>\n" for f in files if f not in hubs) + "<!-- UPCH:END -->\n"
    if "<!-- UPCH:START" in s: s = re.sub(r"<!-- UPCH:START.*?<!-- UPCH:END -->\n?", lambda _m: block, s, flags=re.S)
    else: s = s.replace("</urlset>", block + "</urlset>")
    open(path, "w", encoding="utf-8", newline="").write(s)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--dump"); ap.add_argument("--exam", choices=list(EXAMS))
    ap.add_argument("--pages-only", action="store_true", help="rebuild the pages from pyq-chapters/<tier>/index.json (no Firestore)")
    a = ap.parse_args()
    for ex in ([a.exam] if a.exam else EXAMS):
        if a.pages_only:
            write_page(ex, json.load(open(os.path.join(ROOT, "pyq-chapters", EXAMS[ex]["tier"], "index.json"), encoding="utf-8")))
            continue
        docs = json.load(open(os.path.join(a.dump, ex + ".json"), encoding="utf-8")) if a.dump else fetch(ex)
        build(ex, docs)
    update_sitemap()
