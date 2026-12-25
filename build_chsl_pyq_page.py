#!/usr/bin/env python3
"""
build_chsl_pyq_page.py — bake the SSC CHSL paper list into ssc-chsl-pyq.html.

Why this exists
---------------
The page can render its paper list from Firestore in the browser, but a
JavaScript-only list gives Google nothing to crawl. This script queries the same
data at build time and writes the list into the HTML as ordinary <a href> links,
so the crawl path is:

    CHSL PYQ hub  ->  every shift's test URL  ->  questions

The in-page script still runs: it compares a signature of the live data against
the one baked in here and only redraws when a paper was uploaded after the last
build. So SEO gets static HTML, users still get instant freshness.

Usage
-----
    py build_chsl_pyq_page.py                      # rewrite ssc-chsl-pyq.html in place
    py build_chsl_pyq_page.py --page path/to.html
    py build_chsl_pyq_page.py --sitemap sitemap-chsl-pyq.xml
    py build_chsl_pyq_page.py --dry-run            # print what would change
    py build_chsl_pyq_page.py --no-subject-pages   # hub only (the nine subject pages are baked by default)

On Windows use the full interpreter path if the `py` Store alias is broken:
    C:\\Users\\DELL\\AppData\\Local\\Python\\bin\\python.exe build_chsl_pyq_page.py
"""

import argparse
import json
import os
import re
import sys
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from html import escape

# ── Config ────────────────────────────────────────────────────────────────────
PROJECT = "trickyssc-17bb3"
API_KEY = "AIzaSyC4kjEYEZ6Zit9su9V5xpUhMd7vLhE90zA"
EXAM = "ssc-chsl"
EXAM_NAME = "SSC CHSL"
SITE = "https://trickyssc.com"
PAGE = "ssc-chsl-pyq.html"

ENGINE = {"t1": f"{SITE}/test-chsl.html", "t2": f"{SITE}/test-chsl-tier2.html"}
TIER_META = {
    "t1": {"label": "Tier I", "mins": 60, "perQ": 2},
    "t2": {"label": "Tier II", "mins": 135, "perQ": 3},
}
YEAR_COLORS = ["#FF6B00", "#6366F1", "#00A86B", "#0EA5E9",
               "#E11D48", "#F59E0B", "#8B5CF6", "#10B981"]
MONTHS = ["January", "February", "March", "April", "May", "June",
          "July", "August", "September", "October", "November", "December"]

RUNQUERY = (f"https://firestore.googleapis.com/v1/projects/{PROJECT}"
            f"/databases/(default)/documents:runQuery?key={API_KEY}")


# ── Fetch ─────────────────────────────────────────────────────────────────────
def fetch_meta(extra=None):
    """Pull just the metadata fields of the question docs of this exam.
    `extra` = (fieldPath, firestoreValue) narrows it to one more equality (question 1 only,
    or one paper) — see load_docs()."""
    where = {"fieldFilter": {
        "field": {"fieldPath": "exam"},
        "op": "EQUAL",
        "value": {"stringValue": EXAM},
    }}
    if extra:
        where = {"compositeFilter": {"op": "AND", "filters": [where, {"fieldFilter": {
            "field": {"fieldPath": extra[0]}, "op": "EQUAL", "value": extra[1]}}]}}
    body = {
        "structuredQuery": {
            "from": [{"collectionId": "questions"}],
            "where": where,
            # `type` / `mockId` are fetched only so mock-test questions can be
            # dropped below (TSSC-PYQNOMOCK-V1).
            "select": {"fields": [{"fieldPath": f} for f in
                                  ("year", "shift", "tier", "heldOn", "language", "paperId",
                                   "type", "mockId")]},
        }
    }
    req = urllib.request.Request(
        RUNQUERY,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json",
                 # a browser-ish UA avoids bot filtering on the way out
                 "User-Agent": "Mozilla/5.0 (compatible; TrickySSC-build/1.0)"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as res:
        rows = json.loads(res.read().decode("utf-8"))

    def val(f, key):
        v = f.get(key)
        if not v:
            return ""
        return str(v.get("stringValue", v.get("integerValue", "")) or "")

    docs = []
    for r in rows:
        d = r.get("document")
        if not d or "fields" not in d:
            continue
        f = d["fields"]
        docs.append({k: val(f, k) for k in
                     ("year", "shift", "tier", "heldOn", "language", "paperId",
                      "type", "mockId")})
    return docs


# TSSC-PYQNOMOCK-V1 (2026-10-06) ────────────────────────────────────────────────
# The CHSL MOCK tests live in the same `questions` collection with the same
# exam ("ssc-chsl"), carrying type "mock", a mockId, year 2026 and no shift /
# heldOn / paperId. Counted as PYQ they collapsed into one bogus row —
# "SSC CHSL Tier I 2026 · Full Paper · 2900 Qs". A previous-year paper is
# type "pyq" and has no mockId, so anything that is a mock is dropped here.
def is_mock(d):
    return (d.get("type") or "").strip().lower() == "mock" or bool((d.get("mockId") or "").strip())


# TSSC-CHSL-PYQ-CHEAP-V1 (2026-11-17) ───────────────────────────────────────────
# A full run reads the metadata of EVERY ssc-chsl question (about 34,000 Firestore reads,
# mocks included) only to count the questions of each paper. The counts are now kept in
# pyq-cache/ssc-chsl.json and a normal run reads only question 1 of each paper (a few
# hundred reads) to see which papers exist:
#   * nothing new            -> the cached counts are used as they are
#   * a new paper            -> only that paper's questions are read and added to the cache
#   * a cached paper is gone, a new paper has no paperId, the cache is missing, or
#     --full was passed      -> one full scan, and the cache is rewritten
# If question 1 cannot find every cached paper right after a full scan, the cache is marked
# not usable and every run stays a full scan (the old behaviour) — never a wrong list.
CACHE = os.path.join("pyq-cache", "ssc-chsl.json")
_KEYS = ("year", "shift", "tier", "heldOn", "language", "paperId")


def _k(d):
    return tuple(d.get(k, "") for k in _KEYS)


def _group(docs):
    n = defaultdict(int)
    for d in docs:
        n[_k(d)] += 1
    return [dict(zip(_KEYS, k), n=c) for k, c in sorted(n.items())]


def _fetch_q1():
    out = []
    for one in ({"integerValue": "1"}, {"stringValue": "1"}):
        out += fetch_meta(("qNum", one))
    return [d for d in out if not is_mock(d)]


def _save_cache(groups, incremental, root):
    path = os.path.join(root, CACHE)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"exam": EXAM, "incremental": incremental,
                   "updated": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
                   "groups": groups}, fh, ensure_ascii=False, indent=0)
        fh.write("\n")


def load_docs(root=".", force_full=False, dry_run=False):
    """The PYQ question groups of this exam ({year, shift, tier, heldOn, language, paperId, n})."""
    cache = None
    try:
        with open(os.path.join(root, CACHE), encoding="utf-8") as fh:
            cache = json.load(fh)
    except (OSError, ValueError):
        pass
    why = "--full was passed" if force_full else ""
    if not why and not cache:
        why = "no cache yet"
    if not why and not cache.get("incremental"):
        why = "the cache is marked not usable for cheap runs"
    q1 = None
    if not why:
        try:
            q1 = {_k(d) for d in _fetch_q1()}
        except Exception as ex:
            why = f"the question-1 lookup failed ({ex})"
    if not why:
        groups = cache["groups"]
        have = {_k(g) for g in groups}
        gone = have - q1
        new = q1 - have
        print(f"[build] cheap run: {len(q1)} question-1 rows read, {len(have)} cached groups, {len(new)} new, {len(gone)} gone")
        if gone:
            why = f"{len(gone)} cached paper(s) are no longer found"
        elif any(not k[5] for k in new):
            why = "a new paper has no paperId"
        elif not new:
            return groups
        else:
            for pid in sorted({k[5] for k in new}):
                docs = [d for d in fetch_meta(("paperId", {"stringValue": pid})) if not is_mock(d)]
                print(f"[build]   new paper {pid}: {len(docs)} questions read")
                groups = [g for g in groups if g["paperId"] != pid] + _group(docs)
            if not dry_run:
                _save_cache(groups, True, root)
            return groups
    print(f"[build] full scan ({why})")
    docs = fetch_meta()
    total = len(docs)
    docs = [d for d in docs if not is_mock(d)]          # TSSC-PYQNOMOCK-V1
    print(f"[build] {total} question docs — {total - len(docs)} mock-test questions ignored, "
          f"{len(docs)} PYQ questions kept")
    groups = _group(docs)
    incremental = False
    try:
        if q1 is None:
            q1 = {_k(d) for d in _fetch_q1()}
        missing = {_k(g) for g in groups} - q1
        incremental = not missing
        if missing:
            print(f"[build] ! question 1 does not find {len(missing)} group(s), e.g. {sorted(missing)[:3]} "
                  f"— runs stay full scans", file=sys.stderr)
    except Exception as ex:
        print(f"[build] ! question-1 check failed ({ex}) — runs stay full scans", file=sys.stderr)
    if groups and not dry_run:
        _save_cache(groups, incremental, root)
        print(f"[build] cache written ({len(groups)} groups, cheap runs {'on' if incremental else 'off'})")
    return groups


# ── Shape the data (mirrors the in-page script) ───────────────────────────────
def tier_key(t):
    v = (t or "").lower()
    if not v:
        return "t1"
    return "t2" if ("2" in v or "ii" in v) else "t1"


def norm_lang(l):
    v = (l or "").strip().lower()
    if v in ("hindi", "हिंदी", "हिन्दी"):
        v = "hi"
    if v in ("english", "eng"):
        v = "en"
    return "hi" if v == "hi" else "en"


def build_papers(docs):
    papers = {}
    for d in docs:
        tk = tier_key(d["tier"])
        key = (d["year"], tk, d["shift"], d["heldOn"])
        p = papers.get(key)
        if p is None:
            p = papers[key] = {"year": d["year"], "tier": tk, "tierRaw": d["tier"],
                               "shift": d["shift"], "heldOn": d["heldOn"],
                               "en": 0, "hi": 0, "pidEn": "", "pidHi": ""}
        if not p["tierRaw"] and d["tier"]:
            p["tierRaw"] = d["tier"]
        if norm_lang(d["language"]) == "hi":
            p["hi"] += d.get("n", 1)
            if d["paperId"] and not p["pidHi"]:
                p["pidHi"] = d["paperId"]
        else:
            p["en"] += d.get("n", 1)
            if d["paperId"] and not p["pidEn"]:
                p["pidEn"] = d["paperId"]
    return [p for p in papers.values() if p["en"] or p["hi"]]


def signature(papers):
    """djb2 over the sorted paper set — the JS in the page computes this identically."""
    s = ";".join(sorted("|".join([p["year"], p["tier"], p["shift"], p["heldOn"],
                                  str(p["en"]), str(p["hi"])]) for p in papers))
    h = 5381
    for ch in s:
        h = ((h * 33) ^ ord(ch)) & 0xFFFFFFFF
    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    b36, n = "", h
    while n:
        b36 = digits[n % 36] + b36
        n //= 36
    return (b36 or "0") + "-" + str(len(papers))


# ── Markup (must match rowHtml() in the page) ─────────────────────────────────
def tier_param(p):
    return p["tierRaw"] or ("tier2" if p["tier"] == "t2" else "tier1")


def paper_id(p, lang):
    stored = p["pidHi"] if lang == "hi" else p["pidEn"]
    if stored:
        return stored
    parts = [EXAM, p["year"], tier_param(p),
             re.sub(r"\s+", "-", (p["shift"] or "").lower()), p["heldOn"], lang]
    return "_".join(x for x in parts if x)


def test_url(p, lang):
    from urllib.parse import urlencode
    q = urlencode({"exam": EXAM, "year": p["year"], "tier": tier_param(p),
                   "shift": p["shift"], "heldOn": p["heldOn"], "lang": lang,
                   "paperId": paper_id(p, lang)})
    return f"{ENGINE[p['tier']]}?{q}"


def fmt_date(d):
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})$", d or "")
    if not m:
        return d or ""
    return f"{int(m.group(3))} {MONTHS[int(m.group(2)) - 1]} {m.group(1)}"


# TSSC-HELDFIX: two SSC CHSL Tier II papers and the CHSL 2022 Tier I papers (March 2023) were uploaded with the wrong year. heldOn stays as stored
# (paperIds, test links and saved attempts use it); only the date shown and the sort order use the real date.
HELD_FIX = {("t2", "2022-06-26"): "2023-06-26", ("t2", "2023-01-10"): "2024-01-10",
            **{("t1", f"2022-03-{d:02d}"): f"2023-03-{d:02d}" for d in range(9, 22)}}


def real_date(p):
    return HELD_FIX.get((p["tier"], p["heldOn"]), p["heldOn"])


def e(s):
    return escape(str(s if s is not None else ""), quote=True)


def row_html(p):
    meta = TIER_META[p["tier"]]
    q_count = max(p["en"], p["hi"])
    marks = q_count * meta["perQ"]
    if meta["perQ"] == 3 and q_count > 120:
        marks = 360          # TSSC-CHSLT2-V1: Tier II merit is on 360 marks, the 15 Computer questions are qualifying only
    date = fmt_date(real_date(p))
    shift = p["shift"] or "Full Paper"
    s_num = re.search(r"Shift[- ]?(\d+)", p["shift"] or "", re.I)
    pick = re.sub(r"\s+", "-", "-".join([EXAM, p["tier"], p["year"],
                                         p["shift"] or "full", p["heldOn"] or ""]))
    title = f"{EXAM_NAME} {meta['label']} {p['year']} · {shift}" + (f" · {date}" if date else "")
    label = f"{EXAM_NAME} {meta['label']} {p['year']} {shift}" + (f" ({date})" if date else "")

    en_url = test_url(p, "en") if p["en"] else ""
    hi_url = test_url(p, "hi") if p["hi"] else ""
    primary = en_url or hi_url

    attrs = ['class="pyq-attempt-btn"', f'href="{e(primary)}"', f'data-pick="{e(pick)}"']
    if en_url:
        attrs.append(f'data-en="{e(en_url)}" data-pid-en="{e(paper_id(p, "en"))}"')
    if hi_url:
        attrs.append(f'data-hi="{e(hi_url)}" data-pid-hi="{e(paper_id(p, "hi"))}"')
    attrs += [f'data-title="{e(title)}"', 'onclick="return openLangChooser(this)"']

    lang_links = ""
    if en_url:
        lang_links += f'<a class="pyq-lang-link" href="{e(en_url)}" title="{e(label)} — English">EN</a>'
    if hi_url:
        lang_links += f'<a class="pyq-lang-link" href="{e(hi_url)}" title="{e(label)} — हिंदी">हिं</a>'

    return (
        '<div class="pyq-row">'
        '<div class="pyq-row-l"><div style="min-width:0;">'
        f'<div class="pyq-top"><span class="pyq-shift">{e(shift)}</span>'
        + (f'<span class="pyq-sbadge">S{s_num.group(1)}</span>' if s_num else "")
        + (f'<span class="pyq-date">{e(date)}</span>' if date else "")
        + '</div>'
        f'<div class="pyq-meta"><span class="m">📝 {q_count} Qs</span><span class="m">·</span>'
        f'<span class="m">⏱ {meta["mins"]} min</span><span class="m">·</span><span class="m">{marks} marks</span>'
        f'<span class="attempt-pill todo" data-pill="{e(pick)}">○ Not Attempted</span></div>'
        '</div></div>'
        f'<div class="pyq-actions"><a {" ".join(attrs)}>▶ Attempt Test</a>{lang_links}</div>'
        '</div>'
    )


def sort_rows(rows):
    """Newest date first, then shift number ascending."""
    def shift_num(p):
        m = re.search(r"(\d+)", p["shift"] or "")
        return int(m.group(1)) if m else 0
    return sorted(rows, key=lambda p: (real_date(p) or "", -shift_num(p)), reverse=True)


def tier_html(tk, papers):
    meta = TIER_META[tk]
    if not papers:
        return (f'\n<div class="pyq-empty">'
                f'<div style="font-size:2rem;margin-bottom:0.5rem;">📭</div>'
                f'<div style="font-family:\'Rajdhani\',sans-serif;font-weight:800;font-size:1.05rem;'
                f'color:#1E293B;margin-bottom:0.25rem;">No {meta["label"]} papers yet</div>'
                f'<div style="font-size:0.85rem;">{EXAM_NAME} {meta["label"]} papers will appear here '
                f'automatically as soon as they are uploaded.</div></div>\n')

    grouped = defaultdict(list)
    for p in papers:
        grouped[p["year"] or "Other"].append(p)
    years = sorted(grouped, key=lambda y: int(y) if y.isdigit() else -1, reverse=True)

    out = ["\n"]
    for yi, year in enumerate(years):
        accent = YEAR_COLORS[yi % len(YEAR_COLORS)]
        rows = sort_rows(grouped[year])
        out.append(
            f'<details class="yr-acc"{" open" if yi == 0 else ""}>\n'
            f'  <summary class="yr-head">\n'
            f'    <span class="yr-badge" style="background:{accent};">{e(year)}</span>\n'
            f'    <span class="yr-title">{EXAM_NAME} {meta["label"]} {e(year)}</span>\n'
            f'    <span class="yr-count">{len(rows)} test{"s" if len(rows) != 1 else ""}</span>\n'
            f'    <span class="yr-chev" aria-hidden="true">▾</span>\n'
            f'  </summary>\n'
            f'  <div class="yr-body" style="border-left:3px solid {accent};">\n'
        )
        for p in rows:
            out.append("    " + row_html(p) + "\n")
        out.append("  </div>\n</details>\n")
    return "".join(out)


def item_list_json(papers):
    items = []
    for i, p in enumerate(papers[:300], start=1):
        meta = TIER_META[p["tier"]]
        date = fmt_date(real_date(p)) or p["year"]
        name = f"{EXAM_NAME} {meta['label']} {date} {p['shift']} — Free Online Test"
        items.append({"@type": "ListItem", "position": i,
                      "name": re.sub(r"\s+", " ", name).strip(),
                      "url": test_url(p, "en" if p["en"] else "hi")})
    payload = {"@context": "https://schema.org", "@type": "ItemList",
               "name": f"Free {EXAM_NAME} PYQ Tests (Previous Year Papers) — Online in Hindi & English",
               "numberOfItems": len(items), "itemListElement": items}
    return ('<script type="application/ld+json" id="pyqItemList">\n'
            + json.dumps(payload, ensure_ascii=False) + "\n</script>")


# ── Subject-wise PYQ pages (TSSC-CHSL-SUBJ-V1) ───────────────────────────────
# Nine static pages carry one SECTION of every CHSL paper as its own test. Their
# lists sit between <!-- LIST:SUBJ:START --> / <!-- LIST:SUBJ:END --> and are
# rebaked on every run, so a newly uploaded paper appears on all of them too.
SUBJ_ENGINE = f"{SITE}/test-chsl-subject.html"
SUBJECT_PAGES = {
    # (tier, key): (file, label, questions, minutes, marks per question)
    ("t1", "english"):   ("ssc-chsl-english-previous-year-questions.html",   "English",   25, 15, 2),
    ("t1", "reasoning"): ("ssc-chsl-reasoning-previous-year-questions.html", "Reasoning", 25, 15, 2),
    ("t1", "quant"):     ("ssc-chsl-quant-previous-year-questions.html",     "Quant",     25, 15, 2),
    ("t1", "gk"):        ("ssc-chsl-gk-previous-year-questions.html",        "GK",        25, 15, 2),
    ("t2", "quant"):     ("ssc-chsl-tier-2-quant-previous-year-questions.html",     "Maths",     30, 30, 3),
    ("t2", "reasoning"): ("ssc-chsl-tier-2-reasoning-previous-year-questions.html", "Reasoning", 30, 30, 3),
    ("t2", "english"):   ("ssc-chsl-tier-2-english-previous-year-questions.html",   "English",   40, 40, 3),
    ("t2", "gk"):        ("ssc-chsl-tier-2-gk-previous-year-questions.html",        "GK",        20, 20, 3),
    ("t2", "computer"):  ("ssc-chsl-tier-2-computer-previous-year-questions.html",  "Computer",  15, 15, 3),
}
SUBJ_BTN = {"english": ("#0EA5E9", "#38BDF8"), "reasoning": ("#6366F1", "#818CF8"),
            "quant": ("#FF6B00", "#FF8C38"), "gk": ("#00A86B", "#10B981"), "computer": ("#7C3AED", "#A855F7")}


def subj_url(p, lang, key):
    return test_url(p, lang).replace(ENGINE[p["tier"]], SUBJ_ENGINE, 1) + "&subject=" + key


def subj_row_html(p, key, label, q, mins, per_q):
    meta = TIER_META[p["tier"]]
    date = fmt_date(real_date(p))
    shift = p["shift"] or "Full Paper"
    s_num = re.search(r"Shift[- ]?(\d+)", p["shift"] or "", re.I)
    pick = re.sub(r"\s+", "-", "-".join([EXAM, p["tier"], p["year"], p["shift"] or "full", p["heldOn"] or "", key]))
    title = f"{EXAM_NAME} {meta['label']} {p['year']} · {shift}" + (f" · {date}" if date else "") + f" · {label}"
    en_url = subj_url(p, "en", key) if p["en"] else ""
    hi_url = subj_url(p, "hi", key) if p["hi"] else ""
    c1, c2 = SUBJ_BTN.get(key, ("#FF6B00", "#FF8C38"))
    attrs = ['class="pyq-attempt-btn"', f'href="{e(en_url or hi_url)}"', f'data-pick="{e(pick)}"']
    if en_url:
        attrs.append(f'data-en="{e(en_url)}" data-pid-en="{e(paper_id(p, "en") + "__" + key)}"')
    if hi_url:
        attrs.append(f'data-hi="{e(hi_url)}" data-pid-hi="{e(paper_id(p, "hi") + "__" + key)}"')
    attrs += [f'data-title="{e(title)}"', 'onclick="openLangChooser(this);return false;"',
              f'style="display:inline-flex;align-items:center;gap:0.35rem;background:linear-gradient(135deg,{c1},{c2});'
              'color:#fff;border:none;border-radius:10px;padding:0.5rem 0.95rem;font-family:\'Rajdhani\',sans-serif;'
              'font-weight:700;font-size:0.88rem;text-decoration:none;white-space:nowrap;"']
    grey = 'style="font-size:0.72rem;color:#94A3B8;"'
    return (
        '<div class="pyq-row" style="display:flex;align-items:center;justify-content:space-between;gap:0.6rem;'
        'padding:0.85rem 1.1rem;border-bottom:1px solid #F1F5F9;background:white;">'
        '<div style="min-width:0;"><div style="display:flex;align-items:center;gap:0.45rem;flex-wrap:wrap;">'
        f'<span style="font-family:\'Rajdhani\',sans-serif;font-weight:700;font-size:0.95rem;color:#1A202C;">{e(shift)}</span>'
        + (f'<span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;'
           f'border-radius:5px;background:#F1F5F9;font-family:\'Rajdhani\',sans-serif;font-weight:700;font-size:0.7rem;'
           f'color:#475569;">S{s_num.group(1)}</span>' if s_num else "")
        + (f'<span style="font-size:0.82rem;color:#475569;">{e(date)}</span>' if date else "")
        + '</div><div style="display:flex;align-items:center;gap:0.5rem;margin-top:0.2rem;flex-wrap:wrap;">'
        f'<span {grey}>📝 {q} {e(label)} Qs</span><span {grey}>·</span><span {grey}>⏱ {mins} min</span>'
        f'<span {grey}>·</span><span {grey}>{q * per_q} marks</span>'
        f'<span class="attempt-pill todo" data-pill="{e(pick)}">○ Not Attempted</span></div></div>'
        f'<a {" ".join(attrs)}>▶ Attempt Test</a></div>'
    )


def subj_list_html(tk, key, papers):
    fname, label, q, mins, per_q = SUBJECT_PAGES[(tk, key)]
    meta = TIER_META[tk]
    if not papers:
        return (f'\n<div class="pyq-empty" style="text-align:center;padding:2rem 1rem;background:#fff;border:1.5px dashed #CBD5E1;'
                f'border-radius:14px;color:#64748B;"><div style="font-size:2rem;margin-bottom:0.5rem;">📭</div>'
                f'<div style="font-family:\'Rajdhani\',sans-serif;font-weight:800;font-size:1.05rem;color:#1E293B;'
                f'margin-bottom:0.25rem;">No {meta["label"]} papers yet</div><div style="font-size:0.85rem;">'
                f'{EXAM_NAME} {meta["label"]} {e(label)} tests will appear here automatically as soon as the '
                f'papers are uploaded.</div></div>\n')
    grouped = defaultdict(list)
    for p in papers:
        grouped[p["year"] or "Other"].append(p)
    years = sorted(grouped, key=lambda y: int(y) if y.isdigit() else -1, reverse=True)
    out = ["\n"]
    for yi, year in enumerate(years):
        accent = YEAR_COLORS[yi % len(YEAR_COLORS)]
        rows = sort_rows(grouped[year])
        out.append(f'<details class="yr-acc"{" open" if yi == 0 else ""}><summary class="yr-head">'
                   f'<span class="yr-badge" style="background:{accent};">{e(year)}</span>'
                   f'<span class="yr-title">{EXAM_NAME} {meta["label"]} {e(year)} — {e(label)}</span>'
                   f'<span class="yr-count">{len(rows)} test{"s" if len(rows) != 1 else ""}</span>'
                   f'<span class="yr-chev" aria-hidden="true">▾</span></summary>'
                   f'<div class="yr-body" style="border-left:3px solid {accent};">\n')
        for p in rows:
            out.append(subj_row_html(p, key, label, q, mins, per_q) + "\n")
        out.append("</div></details>\n")
    return "".join(out)


def bake_subject_pages(papers, root=".", dry_run=False):
    written = []
    for (tk, key), (fname, label, q, mins, per_q) in SUBJECT_PAGES.items():
        path = os.path.join(root, fname)
        if not os.path.exists(path):
            print(f"  ! {fname} not found — skipped", file=sys.stderr)
            continue
        mine = [p for p in papers if p["tier"] == tk]
        html = open(path, encoding="utf-8").read()
        html = between(html, "<!-- LIST:SUBJ:START -->", "<!-- LIST:SUBJ:END -->", subj_list_html(tk, key, mine))
        n = f"{len(mine)} Test{'s' if len(mine) != 1 else ''}"
        html = set_text(html, "subjCount", n)
        html = set_text(html, "heroCount", str(len(mine)))
        if not dry_run:
            open(path, "w", encoding="utf-8", newline="\n").write(html)
        written.append(fname)
    print(f"[build] subject pages: {len(written)} baked")
    return written


# ── Injection ─────────────────────────────────────────────────────────────────
def between(html, start, end, new):
    pat = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if not pat.search(html):
        raise SystemExit(f"marker pair not found in page: {start} … {end}")
    return pat.sub(lambda _: start + new + end, html, count=1)


def set_text(html, el_id, text):
    """Replace the inner text of the element carrying this id (span, p, div …)."""
    pat = re.compile(r'(<(span|p|div) id="' + el_id + r'"[^>]*>).*?(</\2>)', re.S)
    if not pat.search(html):
        print(f"  ! #{el_id} not found — skipped", file=sys.stderr)
        return html
    return pat.sub(lambda m: m.group(1) + text + m.group(3), html, count=1)


def build(page_path, sitemap_path=None, dry_run=False, subject_pages=True, full=False):
    print(f"[build] querying Firestore for {EXAM} …")
    docs = load_docs(os.path.dirname(os.path.abspath(page_path)), full, dry_run)     # TSSC-CHSL-PYQ-CHEAP-V1
    papers = build_papers(docs)
    t1 = [p for p in papers if p["tier"] == "t1"]
    t2 = [p for p in papers if p["tier"] == "t2"]
    sig = signature(papers)
    print(f"[build] {len(papers)} papers  (Tier I: {len(t1)}, Tier II: {len(t2)})  sig={sig}")

    if not papers:
        print("[build] no papers returned — refusing to blank the page", file=sys.stderr)
        return 1

    html = open(page_path, encoding="utf-8").read()
    html = between(html, "<!-- LIST:T1:START -->", "<!-- LIST:T1:END -->", tier_html("t1", t1))
    html = between(html, "<!-- LIST:T2:START -->", "<!-- LIST:T2:END -->", tier_html("t2", t2))
    html = between(html, "<!-- ITEMLIST:START -->", "<!-- ITEMLIST:END -->",
                   "\n" + item_list_json(papers) + "\n")
    html = re.sub(r"window\.__PYQ_SIG = '[^']*';/\*SIG\*/",
                  f"window.__PYQ_SIG = '{sig}';/*SIG*/", html, count=1)

    years = sorted({int(p["year"]) for p in papers if p["year"].isdigit()})
    span = f"{years[0]}–{years[-1]}" if len(years) > 1 else (str(years[0]) if years else "")
    html = set_text(html, "t1-count", f"{len(t1)} Paper{'s' if len(t1) != 1 else ''}")
    html = set_text(html, "t2-count", f"{len(t2)} Paper{'s' if len(t2) != 1 else ''}")
    html = set_text(html, "heroCount", f"{len(papers)} Paper{'s' if len(papers) != 1 else ''}")
    html = set_text(html, "heroSub",
                    f"Tier I &amp; Tier II{' · ' + span if span else ''} · Shift-wise with solutions")
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    html = re.sub(r"<!-- built:[^>]*-->\n?", "", html)
    html = html.replace("</body>", f"<!-- built: {stamp} · {len(papers)} papers · sig {sig} -->\n</body>")

    if dry_run:
        print("[build] --dry-run: page not written")
    else:
        open(page_path, "w", encoding="utf-8", newline="\n").write(html)
        print(f"[build] wrote {page_path}")

    if subject_pages:
        bake_subject_pages(papers, os.path.dirname(os.path.abspath(page_path)), dry_run)

    if sitemap_path:
        urls = [f"{SITE}/{PAGE}"]
        for p in papers:
            if p["en"]:
                urls.append(test_url(p, "en"))
            if p["hi"]:
                urls.append(test_url(p, "hi"))
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        body = "\n".join(
            f"  <url><loc>{escape(u, quote=True)}</loc><lastmod>{today}</lastmod>"
            f"<changefreq>weekly</changefreq><priority>{'0.9' if i == 0 else '0.7'}</priority></url>"
            for i, u in enumerate(urls))
        xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
               + body + "\n</urlset>\n")
        if dry_run:
            print(f"[build] --dry-run: would write {len(urls)} urls to {sitemap_path}")
        else:
            open(sitemap_path, "w", encoding="utf-8", newline="\n").write(xml)
            print(f"[build] wrote {sitemap_path} ({len(urls)} urls)")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Bake the SSC CHSL PYQ list into static HTML")
    ap.add_argument("--page", default=PAGE, help="path to ssc-chsl-pyq.html")
    ap.add_argument("--sitemap", default=None, help="also write a sitemap XML here")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--full", action="store_true", help="read every question again and rewrite pyq-cache/ssc-chsl.json")
    ap.add_argument("--no-subject-pages", action="store_true", help="skip the nine subject-wise PYQ pages")
    a = ap.parse_args()
    sys.exit(build(a.page, a.sitemap, a.dry_run, not a.no_subject_pages, a.full))
