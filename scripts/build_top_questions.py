#!/usr/bin/env python3
"""
build_top_questions.py — TSSC-TOPQ-V1: "Top Questions" for last-moment revision.

Runs in GitHub Actions (build-top-questions.yml), after the chapter-wise PYQ build.

Pool      every chapter-wise PYQ question (pyq-chapters/all/<chapter>.json) — SSC CGL, CHSL, GD, MTS
          and RRB NTPC, NTPC UG, Section Controller, all exams together, the same as the chapter-wise PYQ pages.
Data      qstats/{test} — what every student did on every question (attempted, correct, seconds), summed over
          the full paper, the subject-wise test and the chapter-wise PYQ test the question sits in.
Picks     per chapter, at most 15% of its questions (up to 150):
            * every question type of the chapter (top-questions/types.json, tagged on admin-top-questions.html)
              gets at least 2–3 questions and at most ~35% of the chapter;
            * inside each type the questions students get wrong or avoid come first.
Groups    Most Mistaken  — most students who tried it got it wrong
          Toughest       — many students skipped it (more than the questions around it) and most who tried got it wrong
          Time-taking    — many skipped it or spent long on it, but most who tried got it right
          Every Type Covered — each question type's minimum 2–3 questions where the type has no hard ones yet
                           (the chapter is NOT filled up to its size with easy questions)
Cautions  a skip only counts when it is above the skips of the questions next to it (end-of-section time-outs
          don't count); questions with an open student report or a missing figure are left out; near-duplicate
          questions are kept once; a question counts only after 20 students have seen it.
Writes    top-questions/index.json, top-questions/all/<chapter>.json (read by pyq-chapter-test.html?tier=top and the
          app), top-questions/report.json (gap report for admin-top-questions.html), top-questions.html and
          top-questions-<subject>.html, and their block in sitemap.xml.

Needs the secret FIREBASE_SERVICE_ACCOUNT to read qstats and question_reports. Without it the questions are still
read (public REST) and every chapter is built from types and difficulty only.

    python scripts/build_top_questions.py
    python scripts/build_top_questions.py --dump DIR    # offline: DIR/questions.json, qstats.json, reports.json
"""
import argparse, datetime as dt, glob, json, math, os, re, statistics, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_pyq_chapters as B                     # chapter names, subjects, colours, CSS, Firestore REST helpers

ROOT = B.ROOT
SRC = os.path.join(ROOT, "pyq-chapters", "all")
OUT = os.path.join(ROOT, "top-questions")
TYPES_PATH = os.path.join(OUT, "types.json")
SITE = B.SITE
TODAY = dt.date.today().isoformat()
HUB = "top-questions.html"
TIER = "top"                                        # pyq-chapter-test.html?tier=top, attempt / leaderboard keys cwp_ssc_top_…
SET_SIZE = 25
MIN_POOL = 10                                       # a chapter needs this many PYQs to get Top Questions
SHARE, T_MIN, T_MAX = 0.15, 25, 150                 # how many to pick: 15% of the chapter, 25 … 150
MIN_SEEN, MIN_ATT = 20, 8                           # students who saw it / answered it before it counts
EXCESS_SKIP = 0.12                                  # skipped this much more than the questions around it
TYPE_CONF = 0.6
TYPED_SHARE = 0.6                                   # a chapter's types are used once 60% of its questions are tagged
DUP_JACCARD = 0.8
SMALL_GROUP = 10
MIN_TEST = 10                                       # a chapter with too little data still gets one test of this size

GROUPS = [   # key, name, icon, line
    ("mist",  "Most Mistaken",      "😵", "Most students who tried these got them wrong."),
    ("tough", "Toughest",           "🔥", "Most students left these, and most who tried got them wrong."),
    ("time",  "Time-taking",        "⏱️", "Solvable, but students skip them or spend long on them — practise for speed."),
    ("cover", "Every Type Covered", "🧩", "A few questions of each remaining question type of this chapter, so no type is missed."),
]
GNAME = {g[0]: g[1] for g in GROUPS}
GICON = {g[0]: g[2] for g in GROUPS}
GLINE = {g[0]: g[3] for g in GROUPS}

strip_lang = lambda s: re.sub(r"([_\-])(hi|en|hindi|english)$", "", str(s or ""), flags=re.I)
clean_id = lambda s: re.sub(r"[^a-zA-Z0-9]", "", str(s or ""))


# ── reading ──────────────────────────────────────────────────────────────────
Q_FIELDS = ["paperId", "qNum", "language", "subject", "qType", "qTypeConf", "text", "imageUrl", "difficulty", "heldOn", "keyCheck"]

def fs_client():
    key = os.environ.get("FIREBASE_SERVICE_ACCOUNT", "").strip()
    if not key: return None
    try:
        from google.cloud import firestore
        from google.oauth2 import service_account
        info = json.loads(key)
        return firestore.Client(project=info["project_id"], credentials=service_account.Credentials.from_service_account_info(info))
    except Exception as e:
        print(f"service account not usable ({e}) — building without student data", file=sys.stderr)
        return None

def read_live():
    db = fs_client()
    qs, stats, reports = {}, {}, []
    if db is not None:
        from google.cloud.firestore_v1.base_query import FieldFilter
        for d in db.collection("questions").where(filter=FieldFilter("type", "==", "pyq")).select(Q_FIELDS).stream():
            qs[d.id] = d.to_dict() or {}
        for d in db.collection("qstats").stream():
            x = d.to_dict() or {}
            stats[d.id] = {"n": x.get("n") or 0, "q": x.get("q") or {}}
        for d in db.collection("question_reports").select(["mockId", "qNum", "position", "source"]).stream():
            reports.append(d.to_dict() or {})
        print(f"read {len(qs)} PYQ docs, {len(stats)} qstats docs, {len(reports)} open reports (service account)")
    else:
        for r in B.run_query("questions", [("type", "pyq")], Q_FIELDS):
            qs[r.pop("_id")] = r
        print(f"read {len(qs)} PYQ docs (public read) — no FIREBASE_SERVICE_ACCOUNT, so no student data")
    return qs, stats, reports

def read_dump(d):
    j = lambda n, dflt: json.load(open(os.path.join(d, n), encoding="utf-8")) if os.path.exists(os.path.join(d, n)) else dflt
    return j("questions.json", {}), j("qstats.json", {}), j("reports.json", [])

def load_pool():
    """chapter -> [item], item = {en, hi, p, q, x, cw: (testNum, pos)} from the chapter-wise PYQ lists"""
    pool = {}
    for path in sorted(glob.glob(os.path.join(SRC, "*.json"))):
        try: data = json.load(open(path, encoding="utf-8"))
        except Exception: continue
        cid = data.get("chapter") or os.path.basename(path)[:-5]
        if cid not in B.NAME: continue
        items = []
        for s in data.get("sets") or []:
            for k, x in enumerate(s.get("qs") or []):
                items.append({"en": x.get("en"), "hi": x.get("hi"), "p": x.get("p", ""), "q": x.get("q") or 0, "x": x.get("x", ""), "cw": (int(s.get("n") or 0), k + 1), "grew": bool(s.get("grew"))})
        if items: pool[cid] = items
    return pool

def load_types():
    try: return json.load(open(TYPES_PATH, encoding="utf-8")).get("chapters") or {}
    except Exception: return {}


# ── student data per question ───────────────────────────────────────────────
def index_stats(stats):
    """paper base -> [(suffix, doc)], chapter key -> {testNum: doc}"""
    by_base, by_cw = {}, {}
    for key, doc in stats.items():
        if not isinstance(doc, dict) or not doc.get("n"): continue
        m = re.match(r"^cwp_ssc_all_(.+)_T(\d+)$", key)
        if m:
            by_cw.setdefault(m.group(1), {})[int(m.group(2))] = doc; continue
        if key.startswith(("cwp_", "cw_")): continue            # chapter tests (model questions) and the Top Questions tests themselves
        base, _, suffix = key.partition("__")
        by_base.setdefault(base, []).append((suffix, doc))
    return by_base, by_cw

_BASELINE = {}
def neighbour_baseline(doc_id, doc):
    """median skip rate of the questions next to each question of a test (±6 numbers) — end-of-section time-outs cancel out"""
    if doc_id in _BASELINE: return _BASELINE[doc_id]
    n = float(doc.get("n") or 0); rates = {}
    for k, e in (doc.get("q") or {}).items():
        m = re.match(r"^q(\d+)$", k)
        if not m or not isinstance(e, dict) or n <= 0: continue
        rates[int(m.group(1))] = max(0.0, 1 - min(float(e.get("a") or 0), n) / n)
    out = {}
    for qn in rates:
        near = [rates[j] for j in range(qn - 6, qn + 7) if j != qn and j in rates]
        out[qn] = statistics.median(near) if near else rates[qn]
    _BASELINE[doc_id] = (rates, out)
    return _BASELINE[doc_id]

def item_stats(it, cid, docs, by_base, by_cw):
    seen = att = cor = ts = tn = 0.0; exw = 0.0
    subj = B.SUBJ_OF.get(cid, "")
    gd_lang = it["x"] == "ssc-gd" and subj in ("english", "hindi")      # GD: English and Hindi Part D share question numbers
    sources = []
    bases = {strip_lang((docs.get(i) or {}).get("paperId")) for i in (it["en"], it["hi"]) if i}
    for base in bases:
        if not base: continue
        for suffix, doc in by_base.get(base, []):
            if gd_lang and suffix != ("english" if subj == "english" else "hindi"): continue
            sources.append((base + ("__" + suffix if suffix else ""), doc, int(it["q"] or 0)))
    tnum, pos = it["cw"]
    cwd = by_cw.get(clean_id(cid), {}).get(tnum)
    if cwd: sources.append((f"cwp_ssc_all_{clean_id(cid)}_T{tnum}", cwd, pos))
    grew = f"cwp_ssc_all_{clean_id(cid)}_T{tnum}" if it.get("grew") else ""
    for key, doc, qn in sources:
        e = (doc.get("q") or {}).get(f"q{qn}")
        if not qn or not isinstance(e, dict): continue
        n = float(doc.get("n") or 0)
        if n <= 0: continue
        a = min(float(e.get("a") or 0), n); c = min(float(e.get("c") or 0), a)
        if key == grew:                                     # TSSC-PYQALL-V1: a test that opened short and grew — an attempt made before
            seen += a; att += a; cor += c                    # this question joined is not a skip, so only its answers count
            ts += float(e.get("ts") or 0); tn += float(e.get("tn") or 0); continue
        rates, base_rate = neighbour_baseline(key, doc)
        seen += n; att += a; cor += c; ts += float(e.get("ts") or 0); tn += float(e.get("tn") or 0)
        exw += (rates.get(qn, 1 - a / n) - base_rate.get(qn, 1 - a / n)) * n
    if seen < MIN_SEEN: return None
    return {"seen": int(seen), "att": int(att), "acc": (cor / att) if att >= MIN_ATT else None,
            "exskip": exw / seen, "sec": (ts / tn) if tn >= 5 else None}


# ── helpers ─────────────────────────────────────────────────────────────────
def plain(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]*>|&nbsp;|\$|\\\(|\\\)", " ", str(s or ""))).strip().lower()

def shingles(text):
    w = re.findall(r"[\wऀ-ॿ]+", text)
    return {" ".join(w[i:i + 3]) for i in range(max(1, len(w) - 2))} if w else set()

def jaccard(a, b):
    if not a or not b: return 0.0
    return len(a & b) / float(len(a | b))

def figure_missing(d):
    return bool(re.search(r"\[FIGURE", str(d.get("text") or ""), re.I)) and not str(d.get("imageUrl") or "").strip()

def report_keys(reports, pool_by_cw, top_by_pos):
    """open reports -> {(paper base, qNum)} and {question doc ids}.
    A chapter-wise PYQ / Top Questions test reports '<chapterId>_L1_T<n>_<lang>' and the question's position."""
    bad_paper, bad_ids = set(), set()
    for r in reports:
        mid = str(r.get("mockId") or "").strip()
        if not mid: continue
        try: pos = int(r.get("position") or 0)
        except Exception: pos = 0
        try: qn = int(r.get("qNum") or 0)
        except Exception: qn = 0
        m = re.match(r"^(.+?)_L\d+_T(\d+)_(en|hi)$", mid, re.I)
        if m and m.group(1) in B.NAME:
            look = top_by_pos if str(r.get("source") or "") == "top-questions" else pool_by_cw
            it = look.get((clean_id(m.group(1)), int(m.group(2)), pos or qn))
            if it: bad_ids.update(i for i in (it.get("en"), it.get("hi")) if i)
            continue
        if qn: bad_paper.add((strip_lang(mid).split("__")[0], qn))
    return bad_paper, bad_ids

def load_top_positions():
    """the Top Questions tests as they are now (before this build) — to place reports made on them"""
    out = {}
    for path in glob.glob(os.path.join(OUT, "all", "*.json")):
        try: d = json.load(open(path, encoding="utf-8"))
        except Exception: continue
        for s in d.get("sets") or []:
            for k, x in enumerate(s.get("qs") or []):
                out[(clean_id(d.get("chapter")), int(s.get("n") or 0), k + 1)] = x
    return out

def dkey(d):
    d = str(d or "").lower()
    return 2 if re.search(r"hard|difficult|tough", d) else 1 if "mod" in d else 0


# ── choosing ─────────────────────────────────────────────────────────────────
def classify(st):
    if not st: return None, None
    acc, ex = st["acc"], st["exskip"]
    if ex >= EXCESS_SKIP and (acc is None or acc < 0.5):
        return "tough", 2.0 + ex + (1 - (acc if acc is not None else 0.3))
    if acc is not None and acc >= 0.6 and (ex >= EXCESS_SKIP or (st.get("slow") or 0) >= 1.7):
        return "time", 1.0 + ex + (st.get("slow") or 0) / 4
    if acc is not None and acc <= 0.55:
        return "mist", 1.5 + (1 - acc)
    return None, ((1 - acc) * 0.5 if acc is not None else 0.0)

KEY_DOUBT = {"keywrong", "keysol", "solwrong", "label", "twin", "unsure"}

def key_doubtful(d):
    """admin-answer-key-check.html found the key and solution disagreeing and it is not fixed yet"""
    kc = (d or {}).get("keyCheck") or {}
    return isinstance(kc, dict) and str(kc.get("s") or "") in KEY_DOUBT

def target_of(n):
    if n < SET_SIZE: return n
    return min(n, max(T_MIN, min(T_MAX, int(round(n * SHARE)))))

def choose(cid, items, docs, by_base, by_cw, types, bad_paper, bad_ids):
    tlist = [t[0] for t in types.get(cid, [])]
    rep = {"id": cid, "name": B.NAME[cid], "subject": B.SUBJ_OF[cid], "pool": len(items), "excluded": {"reported": 0, "figure": 0, "duplicate": 0, "keycheck": 0}}
    cands = []
    for it in items:
        d = docs.get(it["en"]) or docs.get(it["hi"]) or {}
        base = strip_lang(d.get("paperId"))
        if (it["en"] in bad_ids or it["hi"] in bad_ids) or (base, int(it["q"] or 0)) in bad_paper:
            rep["excluded"]["reported"] += 1; continue
        if key_doubtful(docs.get(it["en"])) or key_doubtful(docs.get(it["hi"])):
            rep["excluded"]["keycheck"] += 1; continue
        if d and figure_missing(d):
            rep["excluded"]["figure"] += 1; continue
        qt = str(d.get("qType") or "")
        tconf = d.get("qTypeConf")
        slug = qt.split(":", 1)[1] if qt.startswith(cid + ":") else ""
        if slug not in tlist or (tconf is not None and float(tconf or 0) < TYPE_CONF): slug = ""
        st = item_stats(it, cid, docs, by_base, by_cw)
        cands.append({"it": it, "type": slug, "st": st, "diff": dkey(d.get("difficulty")), "held": str(d.get("heldOn") or ""), "sh": shingles(plain(d.get("text")))})
    secs = [c["st"]["sec"] for c in cands if c["st"] and c["st"]["sec"]]
    med = statistics.median(secs) if len(secs) >= 10 else None
    for c in cands:
        if c["st"] and med and c["st"]["sec"]: c["st"]["slow"] = c["st"]["sec"] / med
        g, score = classify(c["st"])
        c["g"] = g
        c["rank"] = (score if c["st"] else -1.0 + 0.3 * c["diff"] / 2) + (0.0001 * int(re.sub(r"\D", "", c["held"])[:8] or 0) / 1e8)
    typed_n = sum(1 for c in cands if c["type"])
    typed = bool(tlist) and len(cands) and typed_n >= TYPED_SHARE * len(cands)
    if typed: cands = [c for c in cands if c["type"]]          # untagged questions are left out once a chapter is tagged
    else:
        for c in cands: c["type"] = ""
    N = len(cands); T = target_of(N)
    rep.update({"typed": bool(typed), "typedShare": round(typed_n / len(items), 3) if items else 0, "withData": sum(1 for c in cands if c["st"]), "target": T})
    if N < MIN_POOL:
        rep.update({"selected": 0, "groups": {}, "types": [], "gaps": [], "note": f"only {N} usable PYQs (needs {MIN_POOL})"})
        return [], rep
    by_type = {}
    for c in cands: by_type.setdefault(c["type"], []).append(c)
    for v in by_type.values(): v.sort(key=lambda c: -c["rank"])
    ntype = len(by_type)
    m = 3 if T >= 50 else 2
    cap = T if ntype <= 1 else max(m, math.ceil(0.35 * T))
    picked, count = [], {}
    def ok(c):
        for p in picked:
            if jaccard(c["sh"], p["sh"]) >= DUP_JACCARD:
                rep["excluded"]["duplicate"] += 1; c["dup"] = True; return False
        return True
    def take(c):
        picked.append(c); c["in"] = True; count[c["type"]] = count.get(c["type"], 0) + 1
    # 1. every type gets its best few
    for t, lst in by_type.items():
        for c in lst:
            if count.get(t, 0) >= m or len(picked) >= T: break
            if ok(c): take(c)
    # 2. the questions students get wrong or avoid, best first, within each type's cap
    for c in sorted([c for c in cands if c.get("g") and not c.get("in") and not c.get("dup")], key=lambda c: -c["rank"]):
        if len(picked) >= T: break
        if count.get(c["type"], 0) >= cap: continue
        if ok(c): take(c)
    # 3. no filling up to the chapter's size (2026-12-07): only the hard ones, plus each type's minimum —
    #    except a chapter with almost no students' data, which is filled to one small test (MIN_TEST)
    fill_to = min(T, MIN_TEST) if len(picked) < MIN_TEST else len(picked)
    while len(picked) < fill_to:
        moved = False
        for t, lst in by_type.items():
            if len(picked) >= fill_to: break
            if count.get(t, 0) >= cap: continue
            for c in lst:
                if c.get("in") or c.get("dup"): continue
                if ok(c): take(c); moved = True; break
        if not moved: break
    for c in picked: c["grp"] = c["g"] or "cover"
    # groups smaller than a test fold into a neighbour
    sizes = lambda: {g: sum(1 for c in picked if c["grp"] == g) for g, *_ in GROUPS}
    s = sizes()
    for g in ("tough", "time", "mist"):
        if 0 < s[g] < SMALL_GROUP:
            to = "mist" if (g != "mist" and s["mist"] >= SMALL_GROUP) else "cover"
            for c in picked:
                if c["grp"] == g: c["grp"] = to
            s = sizes()
    if 0 < s["cover"] < SMALL_GROUP:
        big = max((g for g in ("mist", "tough", "time") if s[g]), key=lambda g: s[g], default=None)
        if big:
            for c in picked:
                if c["grp"] == "cover": c["grp"] = big
    tl = dict((t[0], t[1]) for t in types.get(cid, []))
    rep["types"] = [{"id": t, "name": tl.get(t, "All questions" if not t else t), "pool": len(lst), "withData": sum(1 for c in lst if c["st"]),
                     "hot": sum(1 for c in lst if c.get("g")), "picked": count.get(t, 0)} for t, lst in sorted(by_type.items(), key=lambda kv: -len(kv[1]))]
    rep["gaps"] = [t for t in tlist if typed and t != "other" and count.get(t, 0) < m]
    rep["missingTypes"] = [t for t in tlist if typed and t not in by_type and t != "other"]
    rep["selected"] = len(picked)
    rep["groups"] = sizes()
    return picked, rep

def to_sets(picked):
    sets, n, gtests = [], 0, {}
    for g, *_ in GROUPS:
        lst = sorted([c for c in picked if c["grp"] == g], key=lambda c: -c["rank"])
        if not lst: continue
        k = max(1, math.ceil(len(lst) / SET_SIZE)); size = math.ceil(len(lst) / k)
        for i in range(k):
            part = lst[i * size:(i + 1) * size]
            if not part: continue
            n += 1; gtests.setdefault(g, []).append(n)
            sets.append({"n": n, "g": g, "qs": [{"en": c["it"]["en"], "hi": c["it"]["hi"], "p": c["it"]["p"], "q": c["it"]["q"], "x": c["it"]["x"], "g": c["g"] or "cover"} for c in part]})
    return sets, gtests


# ── pages ────────────────────────────────────────────────────────────────────
E = B.E
def subject_file(subj): return f"top-questions-{B.SUBJECTS[subj][0]}.html"
def test_href(cid, n): return f"/pyq-chapter-test.html?exam=ssc&tier={TIER}&chapter={cid}&test={n}"
def all_subjects(index): return sorted(index, key=lambda s: B.SUBJECTS[s][4])

EXTRA_CSS = """
.tq-hl{display:inline-flex;align-items:center;gap:.4rem;font-family:'Rajdhani',sans-serif;font-weight:800;font-size:.78rem;letter-spacing:1px;text-transform:uppercase;color:#fff;background:linear-gradient(135deg,#F59E0B,#EA580C);border-radius:100px;padding:.25rem .8rem;margin-bottom:.6rem;animation:tqPulse 1.6s ease-in-out infinite;}
@keyframes tqPulse{0%,100%{box-shadow:0 0 0 0 rgba(245,158,11,.45)}50%{box-shadow:0 0 0 8px rgba(245,158,11,0)}}
.tq-ex{padding-left:1.1rem;line-height:1.7;color:#4A5568;}.tq-ex a{font-weight:600;}
.tq-steps{padding-left:1.2rem;line-height:1.7;color:#4A5568;}.tq-steps li{margin-bottom:.4rem;}
#chapters .link-row{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:.6rem;}
@media(max-width:640px){#chapters .link-row{grid-template-columns:1fr 1fr;gap:.45rem;}#chapters .link-row a{padding:.55rem .65rem;font-size:.86rem;}}
.tq-upd{font-size:.78rem;color:#718096;font-weight:600;margin-left:.4rem;}
.grp-key{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:.6rem;margin:0 0 1.2rem;}
.grp-key div{background:#fff;border:1px solid #E2E8F0;border-radius:12px;padding:.6rem .8rem;font-size:.84rem;color:#4A5568;line-height:1.4;}
@media(max-width:640px){.grp-key{grid-template-columns:1fr 1fr;gap:.45rem;}.grp-key div{padding:.5rem .6rem;font-size:.74rem;}.grp-key b{font-size:.88rem!important;}}
.grp-key b{display:block;font-family:'Rajdhani',sans-serif;font-size:1rem;color:#1A202C;}
.grp-h{display:flex;align-items:center;gap:.5rem;margin:.9rem 0 .5rem;font-family:'Rajdhani',sans-serif;font-weight:800;font-size:.95rem;color:#1A202C;}
.grp-h small{font-family:'Hind',sans-serif;font-weight:500;font-size:.78rem;color:#718096;}
.grp-h:first-child{margin-top:0;}
.ch-row.tq-row{cursor:pointer;}
@media(prefers-reduced-motion:reduce){.tq-hl{animation:none;}}
"""

ATTEMPT_JS = """
<script>
window.tsscPaintAttempts=async function(user){
  const KEY='tsscTopQAtt:'+user.uid, TTL=5*60*1000;
  let rows=null; try{ const c=JSON.parse(localStorage.getItem(KEY)||'null'); let last=0; try{ last=(JSON.parse(sessionStorage.getItem('tssc_cw_last')||'null')||{}).ts||0; }catch(_){}
    if(c&&(Date.now()-c.t)<TTL&&c.t>last) rows=c.r; }catch(e){}
  if(!rows){
    let token=''; try{ token=await user.getIdToken(); }catch(e){}
    const headers={'Content-Type':'application/json'}; if(token) headers['Authorization']='Bearer '+token;
    const body={structuredQuery:{from:[{collectionId:'attempts'}],
      where:{fieldFilter:{field:{fieldPath:'uid'},op:'EQUAL',value:{stringValue:user.uid}}},
      select:{fields:[{fieldPath:'type'},{fieldPath:'tier'},{fieldPath:'chapterId'},{fieldPath:'chapter'},{fieldPath:'testNum'},{fieldPath:'language'},{fieldPath:'analyticsV'}]},limit:1000}};
    try{
      const r=await fetch('https://firestore.googleapis.com/v1/projects/trickyssc-17bb3/databases/(default)/documents:runQuery?key=AIzaSyC4kjEYEZ6Zit9su9V5xpUhMd7vLhE90zA',{method:'POST',headers,body:JSON.stringify(body)});
      if(!r.ok) return; const j=await r.json(); rows=[];
      (j||[]).forEach(x=>{ const d=x&&x.document; if(!d||!d.fields) return; const f=d.fields, v=k=>f[k]&&(f[k].stringValue||f[k].integerValue||'');
        if(v('type')!=='pyq-chapter'||v('tier')!=='top') return;
        rows.push({id:d.name.split('/').pop(),ch:v('chapterId')||v('chapter'),tn:parseInt(v('testNum'))||0,lang:v('language')==='hi'?'hi':'en',rev:!!f.analyticsV}); });
      try{ localStorage.setItem(KEY,JSON.stringify({t:Date.now(),r:rows})); }catch(e){}
    }catch(e){ return; }
  }
  rows.forEach(tsscMarkTile);
  tsscPaintLast();
};
function tsscMarkTile(a){
  const key=String(a.ch||'').replace(/[^a-zA-Z0-9]/g,'');
  document.querySelectorAll('.tt[data-n="'+a.tn+'"]').forEach(t=>{
    const ch=t.getAttribute('data-ch')||''; if(ch!==a.ch && ch.replace(/[^a-zA-Z0-9]/g,'')!==key) return;
    t.classList.add('is-done');
    if(!t.querySelector('.tt-done')){ const b=document.createElement('span'); b.className='tt-done'; b.textContent='\\u2713 ATTEMPTED'; t.insertBefore(b, t.querySelector('.tt-q')); }
    const go=t.querySelector('.tt-go[data-lang="'+a.lang+'"]'); if(go){ go.classList.add('is-re'); go.innerHTML=(a.lang==='hi'?'\\u0926\\u094b\\u092c\\u093e\\u0930\\u093e':'Re-attempt')+' &rarr;'; }
    if(a.rev && a.id && !t.querySelector('a.tt-rev')){ const l=document.createElement('a'); l.className='tt-rev'; l.innerHTML='\\uD83D\\uDCC4 Review solutions &rarr;'; l.href=t.getAttribute('data-href')+'&lang='+a.lang+'&review='+encodeURIComponent(a.id); t.appendChild(l); }
  });
}
function tsscPaintLast(){
  try{ const o=JSON.parse(sessionStorage.getItem('tssc_cw_last')||'null'); if(!o||!o.key) return;
    const m=/^cwp_ssc_top_(.+)_T(\\d+)$/.exec(o.key); if(!m) return;
    tsscMarkTile({ch:m[1],tn:parseInt(m[2],10),lang:o.lang==='hi'?'hi':'en',rev:true,id:o.attemptId||''}); }catch(e){}
}
document.addEventListener('DOMContentLoaded',tsscPaintLast);
window.addEventListener('pageshow',function(ev){
  if(!ev.persisted) return;
  tsscPaintLast();
  if(window.__tsscUser&&window.tsscPaintAttempts){ try{ window.tsscPaintAttempts(window.__tsscUser); }catch(e){} }
});
/* a link to a chapter (…html#quant.percentage) opens its tests */
window.addEventListener('load',function(){ try{ var id=decodeURIComponent((location.hash||'').slice(1)); if(!id) return;
  var r=document.getElementById(id); if(!r||!r.classList.contains('tq-row')) return; var b=r.parentNode.querySelector('.ch-exp');
  if(b&&b.getAttribute('aria-expanded')!=='true') b.click(); r.scrollIntoView({block:'start'}); }catch(e){} });
/* the whole chapter row opens its tests */
document.addEventListener('click',function(e){
  var r=e.target.closest('.tq-row'); if(!r||e.target.closest('.ch-exp')) return; e.preventDefault();
  var b=r.parentNode.querySelector('.ch-exp'); if(b) b.click();
});
</script>
"""

def nav():
    return f"""<nav class="nav"><div class="nav-inner">
  <a class="logo" href="/index.html">Tricky<span>SSC</span></a>
  <button class="nav-toggle" type="button" aria-label="Menu" aria-expanded="false" onclick="var m=document.getElementById('navLinks');var o=m.classList.toggle('open');this.setAttribute('aria-expanded',o);"><span></span></button>
  <div class="nav-links" id="navLinks">
    <a href="/index.html">Home</a>
    <a href="/{HUB}" class="on">Top Questions<span class="nav-new">NEW</span></a>
    <a href="/{B.HUB}">Chapter-wise PYQ</a>
    <a href="/ssc-cgl-pyq.html">CGL PYQ</a>
    <a href="/rrb-ntpc-pyq.html">NTPC PYQ</a>
    <a href="/ssc-cgl-mock-test.html">Mock Tests</a>
  </div>
  <div class="nav-acct" id="navAccount"><a class="nav-cta" href="/login.html" onclick="tsscStashReturn&amp;&amp;tsscStashReturn()">👤 Login</a></div>
</div></nav>"""

def foot(index):
    links = [f'<a href="/index.html">Home</a>', f'<a href="/{HUB}">Top Questions</a>']
    links += [f'<a href="/{subject_file(s)}">{E(B.subj_short(s))} Top Questions</a>' for s in all_subjects(index)]
    links += [f'<a href="/{B.HUB}">Chapter-wise PYQ</a>']
    return f"""<footer><div class="wrap">{''.join(links)}
<p style="margin-top:.9rem;font-size:.82rem;">&copy; {dt.date.today().year} TrickySSC — Top Questions are picked every week from the previous year questions of SSC and Railway exams on this site, using how TrickySSC students actually did on them.</p></div></footer>"""

OG_IMAGE = f"{SITE}/og-top-questions.png"   # 1200x630 share card (WhatsApp, Telegram, Google Discover)

def page(title, desc, canonical, body, index, subj=None, extra_head="", extra_js=""):
    root = f"<style>:root{{{B.accent_css(subj)}}}</style>" if subj else "<style>:root{--accent:#EA580C;--accent-soft:rgba(234,88,12,.10);--accent-dark:#C2410C;--accent-shadow:rgba(234,88,12,.32);}</style>"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<script src="/tssc-dark.js"></script><!-- TSSC-DARK-V1: dark mode (Off by default) -->
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{SITE}/{canonical}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<meta property="og:type" content="website"><meta property="og:site_name" content="TrickySSC"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{SITE}/{canonical}">
<meta property="og:image" content="{OG_IMAGE}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="TrickySSC Top Questions — SSC &amp; Railway important PYQs for last minute revision">
<meta property="og:locale" content="en_IN"><meta property="og:locale:alternate" content="hi_IN"><meta property="article:modified_time" content="{TODAY}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{OG_IMAGE}">
<meta name="author" content="TrickySSC"><meta name="theme-color" content="#EA580C">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Rajdhani:wght@400;500;600;700&family=Baloo+2:wght@400;600;700;800&family=Hind:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="icon" href="/favicon.png">
{extra_head}
<style>{B.CSS}{EXTRA_CSS}</style>{root}
</head>
<body data-exam="ssc">
<!-- TSSC-TOPQ-V1: generated by scripts/build_top_questions.py — do not edit by hand -->
{nav()}
<div class="wrap">
{body}
</div>
{foot(index)}
{B.ACCOUNT_JS}{B.TOGGLE_JS}{extra_js}
<script src="/tssc-getapp.js" defer></script>
</body>
</html>
"""

FREE = """<div class="cw-free" role="note"><span class="cw-free-tag">100% FREE</span><span class="cw-free-txt">Every Top Questions test is free &mdash; every subject, every chapter.<small>No pass or payment needed. Just sign in and start revising. <span lang="hi">सभी टॉप क्वेश्चन टेस्ट बिल्कुल फ्री हैं।</span></small></span></div>"""

def hero(h1, lede, chips, icon):
    return f"""<header class="hero"><span class="tq-hl">⭐ Last minute revision</span> <span class="tq-upd">Updated <time datetime="{TODAY}">{dt.date.fromisoformat(TODAY).strftime('%d %b %Y')}</time></span><div class="hero-top"><div class="hero-ic" aria-hidden="true">{icon}</div><h1>{h1}</h1></div><p class="lede">{lede}</p>
<div class="chips">{''.join(f'<span class="chip">{c}</span>' for c in chips if c)}</div>{FREE}</header>"""

def group_key():
    return '<div class="grp-key">' + "".join(f"<div><b>{GICON[g]} {E(GNAME[g])}</b>{E(GLINE[g])}</div>" for g, *_ in GROUPS) + "</div>"

def tiles(ch):
    cid = ch["id"]; out = []
    for g, *_ in GROUPS:
        tests = ch["gtests"].get(g) or []
        if not tests: continue
        out.append(f'<div class="grp-h">{GICON[g]} {E(GNAME[g])} <small>· {ch["groups"].get(g, 0)} questions</small></div><div class="test-grid">')
        for n in tests:
            h = test_href(cid, n); nq = ch["sizes"].get(str(n), SET_SIZE)
            en = f'<a class="tt-go" data-lang="en" href="{h}&lang=en">English &rarr;</a>' if ch["en"] else ""
            hi = f'<a class="tt-go tt-hi" data-lang="hi" href="{h}&lang=hi">हिंदी &rarr;</a>' if ch["hi"] else ""
            out.append(f'<div class="tt" data-ch="{cid}" data-n="{n}" data-href="{h}"><span class="tt-n">Test {n}</span><span class="tt-q">{nq} question{"s" if nq != 1 else ""}</span>{en}{hi}</div>')
        out.append("</div>")
    return "".join(out)

def chapter_row(ch):
    cid = ch["id"]
    chips = " · ".join(f"{GICON[g]} {ch['groups'][g]}" for g, *_ in GROUPS if ch["groups"].get(g))
    meta = f"<b>{ch['count']}</b> top questions from {ch['pool']} PYQs" + (f" · {ch['types']} question types" if ch.get("types", 0) > 1 else "")
    panel = f'<div class="ch-panel" hidden><div class="cp-h"><span class="cp-b">TOP</span><span class="cp-t">{E(ch["name"])} — {ch["tests"]} test{"s" if ch["tests"] != 1 else ""}</span><span class="cp-c">{E(chips)}</span></div>{tiles(ch)}</div>'
    return f"""<li class="ch-item" data-name="{E(ch['name']).lower()}">
<div class="ch-top"><a class="ch-row tq-row" href="#{E(cid)}" id="{E(cid)}">
<span class="ch-ico" aria-hidden="true">{B.icon_of(cid)}</span>
<span class="ch-body"><span class="ch-name">{E(ch['name'])}</span><span class="ch-meta">{meta}</span>{B.exam_tags(ch['exams'])}</span>
<span class="ch-count"><span class="ch-n">{ch["tests"]}</span> test{"s" if ch["tests"] != 1 else ""}</span><span class="ch-cta"><span>Revise</span><em>&rarr;</em></span></a><button class="ch-exp" type="button" aria-expanded="false" aria-label="Show tests"><span>&#9662;</span></button></div>{panel}</li>"""

def totals(chs):
    by_exam = {}
    for c in chs:
        for e, n in c["exams"].items(): by_exam[e] = by_exam.get(e, 0) + n
    by_exam = dict(sorted(by_exam.items(), key=lambda kv: (B.EXAM_ORDER.index(kv[0]) if kv[0] in B.EXAM_ORDER else 99, kv[0])))
    return sum(c["count"] for c in chs), sum(c["tests"] for c in chs), len(chs), by_exam

def how_html():
    return f"""<section id="how"><h2>How the Top Questions are picked</h2>
<p>Every question here is a real previous year question of an SSC or Railway exam on TrickySSC. Each week we look at what TrickySSC students did on every one of them — in the full papers, the subject-wise tests and the chapter-wise PYQ tests — and keep only the ones that matter:</p>
<p><b>Every question type of the chapter is in.</b> Each chapter is split into its question types (for Percentage: successive change, elections, price and consumption and so on), and every type gets at least two or three questions, so nothing that SSC or RRB asks is left out. No type can take over a chapter.</p>
<p><b>Inside each type, the questions students get wrong or avoid come first.</b> A skip counts only when a question was skipped more than the questions around it, so questions at the end of a section that students simply ran out of time for don't count. Questions with an open error report or a missing figure are left out, and near-identical questions appear once.</p>
{group_key()}
<p>The lists are refreshed every week as more students attempt. Tests use +2 / −0.5 marking with an optional 15-minute timer, and every question has a full solution with the exam, date and shift it was asked in.</p></section>"""

def ld_collection(title, desc, canonical, list_name, items):
    """CollectionPage + ItemList (subjects on the hub, chapters on a subject page), free, bilingual, dated"""
    return B.ld({"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "description": desc, "url": f"{SITE}/{canonical}",
                 "inLanguage": ["en", "hi"], "isAccessibleForFree": True, "dateModified": TODAY, "image": OG_IMAGE,
                 "isPartOf": {"@type": "WebSite", "name": "TrickySSC", "url": SITE + "/"},
                 "publisher": {"@type": "Organization", "name": "TrickySSC", "url": SITE + "/", "logo": f"{SITE}/favicon.png"},
                 "about": [{"@type": "Thing", "name": n} for n in ("SSC CGL", "SSC CHSL", "SSC GD", "SSC MTS", "RRB NTPC", "Previous year questions")],
                 "audience": {"@type": "EducationalAudience", "educationalRole": "student"},
                 "mainEntity": {"@type": "ItemList", "name": list_name, "numberOfItems": len(items),
                                "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": f"{SITE}/{u}"} for i, (n, u) in enumerate(items)]}})

EXAM_LINE = {
    "ssc-cgl": "Tier 1 Quant, Reasoning, English and GA questions that decide the cut-off.",
    "ssc-chsl": "Tier 1 questions — the same chapters as CGL at a slightly easier level.",
    "ssc-gd": "Constable (GD) questions, including the Hindi Part D.",
    "ssc-mts": "MTS and Havaldar questions — Reasoning, Maths, English and GA.",
    "rrb-ntpc": "Graduate level CBT-1 Maths, Reasoning and General Awareness.",
    "rrb-ntpc-ug": "Undergraduate level CBT-1 questions.",
    "rrb-sm": "Section Controller questions from the Railway papers.",
}
def exams_html(by_exam):
    rows = []
    for e, n in by_exam.items():
        hub = (B.EXAMS.get(e) or {}).get("hub")
        name = {"ssc-cgl": "SSC CGL", "ssc-chsl": "SSC CHSL", "ssc-gd": "SSC GD", "ssc-mts": "SSC MTS", "rrb-ntpc": "RRB NTPC", "rrb-ntpc-ug": "RRB NTPC UG", "rrb-sm": "RRB Section Controller"}.get(e, B.short_name(e))
        link = f' <a href="/{hub}">All {E(name)} previous year papers &rarr;</a>' if hub else ""
        rows.append(f"<li><b>{E(name)} important questions</b> — {n} top questions. {E(EXAM_LINE.get(e, ''))}{link}</li>")
    return f"""<section id="exams"><h2>Important questions for every SSC and Railway exam</h2>
<p>The same questions serve every exam, because SSC and RRB ask the same chapters. Each question shows the exam, date and shift it came in:</p>
<ul class="tq-ex">{''.join(rows)}</ul></section>"""

def popular_html(index, k=14):
    chs = sorted([c for v in index.values() for c in v], key=lambda c: -c["count"])[:k]
    links = "".join(f'<a href="/{subject_file(c["subject"])}#{E(c["id"])}">{E(c["name"])}<span>{c["count"]} top questions · {E(B.subj_short(c["subject"]))}</span></a>' for c in chs)
    return f"""<section id="chapters"><h2>Most important chapters</h2><p>The chapters with the most Top Questions — start your revision here.</p>
<div class="link-row">{links}</div></section>"""

REVISE_HTML = """<section id="revise"><h2>How to use Top Questions in the last 7 days</h2>
<ol class="tq-steps">
<li><b>Days 1–3: Most Mistaken.</b> One subject a day. These are the questions most students get wrong, so every one you fix is marks others lose.</li>
<li><b>Days 4–5: Toughest.</b> Attempt with the timer on. Leave a question if it takes over two minutes — exactly what you will do in the exam — then read its solution.</li>
<li><b>Day 6: Time-taking.</b> You can solve these; practise them to get faster.</li>
<li><b>Day 7: Every Type Covered + your wrong answers.</b> Make sure no question type is new to you, and re-attempt the tests where you scored least.</li>
</ol></section>"""

def gen_subject_page(index, subj):
    short = B.subj_short(subj); chs = index[subj]
    tq, tt, nch, by_exam = totals(chs)
    body = B.crumbs([("Home", "/index.html"), ("Top Questions", "/" + HUB), (short, "")])
    body += hero(f"{E(short)} Important Questions for SSC &amp; Railway — Last Minute Revision",
                 f"The {E(short)} questions TrickySSC students get wrong most, chapter by chapter, with every question type of each chapter covered. Real previous year questions of {E(B.exams_sentence(by_exam))}.",
                 [f"<b>{nch}</b> Chapters", f"<b>{tt}</b> Tests", f"<b>{tq}</b> Top Questions", "SSC + Railway"] + [f"<b>{E(B.short_name(e))}</b> {n}" for e, n in by_exam.items()], B.SUBJ_ICON.get(subj, "⭐"))
    body += f"""<main>
<section id="chapters"><h2>{E(short)} chapters — tap a chapter to see its tests</h2>
{group_key()}
<div class="search">🔍 <input placeholder="Search a chapter…" oninput="var v=this.value.toLowerCase();document.querySelectorAll('.ch-item').forEach(function(c){{c.classList.toggle('hidden',v&&c.getAttribute('data-name').indexOf(v)<0)}})"></div>
<div class="subj-nav">{''.join(f'<a href="/{subject_file(s)}">{E(B.subj_short(s))}</a>' for s in all_subjects(index) if s != subj)}</div>
<ol class="ch-list">{''.join(chapter_row(c) for c in chs)}</ol></section>
{how_html()}
<section id="more"><h2>More free practice</h2><div class="link-row">
<a href="/{HUB}">Top Questions — all subjects<span>{E(', '.join(B.subj_short(s) for s in all_subjects(index)))}</span></a>
<a href="/{B.subject_file(subj)}">All {E(short)} PYQs chapter-wise<span>Every previous year question of each chapter</span></a>
<a href="/ssc-cgl-mock-test.html">SSC CGL mock tests<span>Full-length, real sectional timing</span></a></div></section>
</main>"""
    tshort = {"quant": "Quant", "reasoning": "Reasoning", "english": "English", "ga": "GK / GS", "hindi": "Hindi", "computer": "Computer"}.get(subj, short)
    title = f"{tshort} Important Questions for SSC & RRB – Last Minute Revision | TrickySSC"
    desc = f"{tq} most important {tshort} PYQs of SSC CGL, CHSL, GD, MTS & RRB NTPC that students get wrong most. {nch} chapters, free tests, English & Hindi."
    head = B.ld_breadcrumb([("Home", "index.html"), ("Top Questions", HUB), (short, subject_file(subj))]) + \
           ld_collection(title, desc, subject_file(subj), f"{short} Top Questions chapters", [(c["name"], f"{subject_file(subj)}#{c['id']}") for c in chs])
    return page(title, desc, subject_file(subj), body, index, subj=subj, extra_head=head, extra_js=ATTEMPT_JS)

def gen_hub(index):
    cards = []
    for s in all_subjects(index):
        chs = index[s]; tq, tt, nch, by_exam = totals(chs)
        top = ", ".join(c["name"].split(" (")[0] for c in sorted(chs, key=lambda c: -c["count"])[:4])
        cards.append(f"""<article class="sub" style="{B.accent_css(s)}">
<div class="sub-top"><div class="sub-ic" aria-hidden="true">{B.SUBJ_ICON.get(s, '📘')}</div><div class="sub-name">{E(B.subj_label(s))}<small>Top questions, chapter wise</small></div></div>
<div class="sub-stats"><div class="sub-stat"><b>{nch}</b><span>Chapters</span></div><div class="sub-stat"><b>{tt}</b><span>Tests</span></div><div class="sub-stat"><b>{tq}</b><span>Questions</span></div></div>
<div class="sub-ex">{"".join(f"<i><b>{E(B.short_name(e))}</b> {n}</i>" for e, n in by_exam.items())}</div>
<p class="sub-desc"><b>Biggest chapters:</b> {E(top)}.</p>
<a class="sub-btn" href="/{subject_file(s)}">Open {E(B.SHORT_BTN.get(s, B.subj_short(s)))} chapters <em>&rarr;</em></a></article>""")
    allc = [c for v in index.values() for c in v]
    tq, tt, nch, by_exam = totals(allc)
    body = B.crumbs([("Home", "/index.html"), ("Top Questions", "")])
    body += hero("Top Questions — SSC &amp; Railway Important Questions for Last Minute Revision",
                 f"Don't have time for all the PYQs? These are the {tq} most important previous year questions — the ones TrickySSC students get wrong most — chosen chapter by chapter so every question type is covered, from {E(B.exams_sentence(by_exam))}.",
                 [f"<b>{tq}</b> Top Questions", f"<b>{nch}</b> Chapters", f"<b>{tt}</b> Tests", "English &amp; <b>हिंदी</b>", "SSC + Railway"], "⭐")
    body += f"""<main>
<section id="subjects"><h2>Choose a subject</h2><p>Each subject page lists its chapters; tap a chapter to see its tests in four groups.</p>
<div class="sub-grid">{''.join(cards)}</div></section>
{popular_html(index)}
{how_html()}
{exams_html(by_exam)}
{REVISE_HTML}
<section id="faq"><h2>Frequently asked questions</h2>{B.faq_html(FAQ)}</section>
<section id="more"><h2>More free practice</h2><div class="link-row">
<a href="/{B.HUB}">All PYQs chapter-wise<span>Every previous year question, every chapter</span></a>
<a href="/ssc-cgl-pyq.html">SSC CGL previous year papers<span>Full shift-wise papers</span></a>
<a href="/rrb-ntpc-pyq.html">RRB NTPC previous year papers<span>Full shift-wise papers</span></a>
<a href="/ssc-cgl-mock-test.html">SSC CGL mock tests<span>Full-length, real sectional timing</span></a></div></section>
</main>"""
    title = "SSC & RRB Important Questions for Last Minute Revision | TrickySSC"
    desc = f"{tq} most important PYQs of SSC CGL, CHSL, GD, MTS & RRB NTPC that students get wrong most — chapter-wise, every type covered. Free, English & Hindi."
    head = B.ld_breadcrumb([("Home", "index.html"), ("Top Questions", HUB)]) + B.ld_faq(FAQ) + \
           ld_collection(title, desc, HUB, "Top Questions by subject", [(B.subj_label(s) + " Top Questions", subject_file(s)) for s in all_subjects(index)])
    return page(title, desc, HUB, body, index, extra_head=head)

FAQ = [("What are Top Questions?", "Real previous year questions of SSC and Railway exams that TrickySSC students get wrong or leave most often, picked chapter by chapter so that every question type of each chapter is covered. They are made for revision when there is no time to solve every PYQ."),
       ("How are they different from chapter-wise PYQs?", "Chapter-wise PYQs hold every previous year question of a chapter. Top Questions hold only the ones students get wrong, skip or take long on, plus a few of every question type — split into Most Mistaken, Toughest, Time-taking and Every Type Covered."),
       ("Which exams are the questions from?", "SSC CGL, CHSL, GD, MTS and RRB NTPC (Graduate and UG) and RRB Section Controller previous year papers on TrickySSC. The exam, date and shift are shown under every question."),
       ("Do the tests change?", "The lists are refreshed every week from new student attempts, so a test can change a little between weeks. Your past attempts and their solutions stay saved."),
       ("Are they free?", "Yes, every Top Questions test is free. Sign in with a free TrickySSC account so your attempts and solutions are saved."),
       ("Which are the most important questions for SSC CGL 2026?", "The Top Questions for Quant, Reasoning, English and General Awareness: real CGL and CHSL previous year questions that most students get wrong, chapter by chapter. They cover every question type SSC has asked, so they are the fastest way to revise for CGL Tier 1."),
       ("Are these important questions useful for RRB NTPC too?", "Yes. Maths, Reasoning and General Awareness chapters are the same for SSC and RRB, and the lists include RRB NTPC Graduate, NTPC UG and Section Controller previous year questions."),
       ("How should I revise in the last week before the exam?", "Spend the first days on Most Mistaken tests, one subject a day, then Toughest with the timer on, then Time-taking for speed, and finish with Every Type Covered and the tests you scored least in."),
       ("Are the Top Questions available in Hindi?", "Yes. Every question that has a Hindi version can be attempted in हिंदी — pick English or हिंदी on any test.")]


# ── main ─────────────────────────────────────────────────────────────────────
LASTMOD_PATH = os.path.join(OUT, "lastmod.json")
def write_if_changed(path, txt, lastmod):
    old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
    name = os.path.basename(path)
    if old != txt:
        open(path, "w", encoding="utf-8").write(txt)
        if name.endswith(".html"): lastmod[name] = TODAY
        return True
    if name.endswith(".html"): lastmod.setdefault(name, TODAY)
    return False

def update_sitemap(files, lastmod):
    path = os.path.join(ROOT, "sitemap.xml")
    if not os.path.exists(path): return
    s = open(path, encoding="utf-8").read()
    block = "<!-- TOPQ:START (generated by scripts/build_top_questions.py — do not edit by hand) -->\n" + "".join(
        f"  <url>\n    <loc>{SITE}/{f}</loc>\n    <lastmod>{lastmod.get(f, TODAY)}</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>{'0.9' if f == HUB else '0.8'}</priority>\n  </url>\n" for f in files) + "<!-- TOPQ:END -->\n"
    if "<!-- TOPQ:START" in s: s = re.sub(r"<!-- TOPQ:START.*?<!-- TOPQ:END -->\n?", lambda _m: block, s, flags=re.S)
    else: s = s.replace("</urlset>", block + "</urlset>")
    write_if_changed(path, s, {})

def build(docs, stats, reports):
    pool = load_pool(); types = load_types()
    if not pool:
        print("no chapter-wise PYQ lists in pyq-chapters/all — run 'Build chapter-wise PYQ tests' first"); return None
    by_base, by_cw = index_stats(stats)
    pool_by_cw = {(clean_id(cid), it["cw"][0], it["cw"][1]): it for cid, items in pool.items() for it in items}
    bad_paper, bad_ids = report_keys(reports, pool_by_cw, load_top_positions())
    index, report = {}, []
    os.makedirs(os.path.join(OUT, "all"), exist_ok=True)
    keep = set()
    for cid in sorted(pool):
        picked, rep = choose(cid, pool[cid], docs, by_base, by_cw, types, bad_paper, bad_ids)
        report.append(rep)
        if not picked: continue
        sets, gtests = to_sets(picked)
        subj = B.SUBJ_OF[cid]
        by_exam = {}
        for c in picked: by_exam[c["it"]["x"]] = by_exam.get(c["it"]["x"], 0) + 1
        by_exam = dict(sorted(by_exam.items(), key=lambda kv: (B.EXAM_ORDER.index(kv[0]) if kv[0] in B.EXAM_ORDER else 99, kv[0])))
        groups = {g: sum(1 for c in picked if c["grp"] == g) for g, *_ in GROUPS}
        summary = {"id": cid, "name": B.NAME[cid], "subject": subj, "count": len(picked), "tests": len(sets), "waiting": 0,
                   "hi": any(x["hi"] for s in sets for x in s["qs"]), "en": any(x["en"] for s in sets for x in s["qs"]),
                   "exams": by_exam, "years": sorted({m.group(1) for c in picked for m in [re.search(r"\b(20\d\d)\b", c["it"]["p"])] if m}),
                   "pool": rep["pool"], "types": len(rep["types"]), "groups": {g: n for g, n in groups.items() if n}, "gtests": gtests,
                   "sizes": {str(s["n"]): len(s["qs"]) for s in sets}}
        index.setdefault(subj, []).append(summary)
        data = {"exam": "ssc", "tier": TIER, "chapter": cid, "name": B.NAME[cid], "subject": subj, "count": len(picked), "pool": rep["pool"], "built": TODAY,
                "groups": [{"g": g, "name": GNAME[g], "line": GLINE[g], "tests": gtests[g]} for g, *_ in GROUPS if g in gtests], "sets": sets}
        path = os.path.join(OUT, "all", cid + ".json"); keep.add(path)
        old = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
        if old.get("sets") != sets or old.get("groups") != data["groups"]:
            open(path, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    for path in glob.glob(os.path.join(OUT, "all", "*.json")):            # a chapter that dropped out
        if path not in keep: os.remove(path)
    for subj in index: index[subj].sort(key=lambda c: (-c["count"], c["name"]))
    nstat = sum(1 for r in report if r.get("withData"))
    counts = {"chapters": sum(len(v) for v in index.values()), "questions": sum(c["count"] for v in index.values() for c in v),
              "tests": sum(c["tests"] for v in index.values() for c in v), "statsDocs": len(stats), "openReports": len(reports),
              "chaptersWithData": nstat, "chaptersTyped": sum(1 for r in report if r.get("typed"))}
    json.dump({"built": TODAY, "counts": counts, "groups": [{"g": g, "name": n, "icon": i, "line": l} for g, n, i, l in GROUPS], "subjects": index},
              open(os.path.join(OUT, "index.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump({"built": TODAY, "counts": counts, "chapters": report}, open(os.path.join(OUT, "report.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"top questions: {counts}")
    return index

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dump", help="directory with questions.json / qstats.json / reports.json (offline build)")
    a = ap.parse_args()
    try:
        docs, stats, reports = read_dump(a.dump) if a.dump else read_live()
    except Exception as e:
        print(f"could not read Firestore ({e}) — leaving existing files as they are", file=sys.stderr); sys.exit(0)
    if not docs:
        print("no PYQ questions read — nothing built"); return
    index = build(docs, stats, reports)
    if not index: return
    lastmod = json.load(open(LASTMOD_PATH, encoding="utf-8")) if os.path.exists(LASTMOD_PATH) else {}
    files = [HUB]; write_if_changed(os.path.join(ROOT, HUB), gen_hub(index), lastmod)
    for s in all_subjects(index):
        files.append(subject_file(s)); write_if_changed(os.path.join(ROOT, subject_file(s)), gen_subject_page(index, s), lastmod)
    json.dump(files, open(os.path.join(OUT, "pages.json"), "w", encoding="utf-8"), indent=0)
    json.dump(lastmod, open(LASTMOD_PATH, "w", encoding="utf-8"), indent=0, sort_keys=True)
    update_sitemap(files, lastmod)
    print("done")

if __name__ == "__main__":
    main()
