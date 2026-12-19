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
import argparse, datetime as dt, html, json, os, re, urllib.request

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


# ── page ─────────────────────────────────────────────────────────────────────
def write_page(exam, idx):
    cfg = EXAMS[exam]; p = os.path.join(ROOT, cfg["page"])
    if not os.path.exists(p): return
    s = open(p, encoding="utf-8").read()
    a, b = "<!-- TSSC-UPCH:START -->", "<!-- TSSC-UPCH:END -->"
    if a not in s or b not in s: print("  markers missing in", cfg["page"]); return
    e = html.escape; c = idx["counts"]
    out = [a, f'<p class="upch-sum"><b>{c["in_tests"] - c.get("small_chapter", 0):,} questions</b> from <b>{c["papers"]} papers</b> ({", ".join(idx["years"])}), in tests of 25. '
              f'Free with a TrickySSC account, in Hindi and English. <span lang="hi">(हर अध्याय के सभी PYQ एक साथ, 25-25 प्रश्नों के टेस्ट में, फ्री)</span></p>']
    for subj in cfg["subjects"] + [s for s in idx["subjects"] if s not in cfg["subjects"]]:
        chs = idx["subjects"].get(subj)
        if not chs: continue
        en, hi, ico = SUBJ_LABEL.get(subj, (subj.title(), subj.title(), "📘"))
        n = sum(x["count"] for x in chs)
        out.append(f'<h2 class="upch-h" id="{e(subj)}">{ico} {e(en)} <span lang="hi">({e(hi)})</span> <small>{len(chs)} chapters · {n} questions</small></h2>')
        out.append('<div class="upch-grid">')
        for ch in chs:
            links = "".join(f'<a href="{SITE}/pyq-chapter-test.html?tier={cfg["tier"]}&amp;chapter={e(ch["id"])}&amp;test={i + 1}">Test {i + 1}<i>{sz} Qs</i></a>'
                            for i, sz in enumerate(ch["sizes"]))
            out.append(f'<div class="upch-ch"><div class="upch-n">{e(ch["name"])}</div>'
                       f'<div class="upch-m">{ch["count"]} questions · {ch["tests"]} test{"s" if ch["tests"] > 1 else ""} · {", ".join(ch["years"])}</div>'
                       f'<div class="upch-t">{links}</div></div>')
        out.append('</div>')
    out.append(f'<p class="upch-built">Updated {pretty(idx["built"])}.</p>')
    out.append(b)
    s = s[:s.index(a)] + "\n".join(out) + s[s.index(b) + len(b):]
    open(p, "w", encoding="utf-8", newline="").write(s)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--dump"); ap.add_argument("--exam", choices=list(EXAMS))
    a = ap.parse_args()
    for ex in ([a.exam] if a.exam else EXAMS):
        docs = json.load(open(os.path.join(a.dump, ex + ".json"), encoding="utf-8")) if a.dump else fetch(ex)
        build(ex, docs)
