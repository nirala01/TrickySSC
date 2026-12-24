"""
ca_hindi.py — Hindi copies of all TrickySSC current affairs (TSSC-CAHI-V1).

Runs only inside the "Current affairs in Hindi" GitHub Actions workflow
(.github/workflows/ca-hindi.yml). English stays the source; this makes and keeps
the Hindi twins in step with it.

  notes      ca-topics/<id>.json (topic-wise + both Rank Boosters)  ->  ca-topics/hi/<id>.json
             ca-topics/index.json, ssc-booster.json, rrb-booster.json  ->  ca-topics/hi/ (names, texts)
  daily      ca-archive/DD-MM-YYYY.html  ->  ca-archive/hi/DD-MM-YYYY.html (+ hi/index.json),
             an "हिंदी में पढ़ें" link on the English page and the Hindi pages in sitemap.xml
  questions  every English question in Firestore with chapterId = a topic or booster section
             -> a Hindi twin (doc id <id>_hi, language "hi", same chapter / month / level /
             testNum / qNum / correct), so the app and the website pair them by themselves.
             Twins whose English question is gone are deleted.

Only text that changed is translated again (each Hindi piece keeps a hash of its English).
Questions: a cheap count per chapter decides whether a chapter is read in full;
--full reads every chapter (weekly), so edits to English questions are picked up too.

Env: ANTHROPIC_API_KEY, FIREBASE_SERVICE_ACCOUNT,
     CA_HI_MODEL (default claude-haiku-5-5), CA_HI_BUDGET_USD (per run, default 10).
Question text is never printed to the log (the repo and its logs are public).
"""
import argparse, concurrent.futures as cf, datetime, hashlib, json, os, re, sys, threading, time
import urllib.request, urllib.error
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOP = ROOT / "ca-topics"
TOP_HI = TOP / "hi"
ARC = ROOT / "ca-archive"
ARC_HI = ARC / "hi"
SITEMAP = ROOT / "sitemap.xml"
SITE = "https://trickyssc.com"
LEDGER = TOP_HI / "_state.json"

MODEL = os.environ.get("CA_HI_MODEL", "claude-haiku-5-5")
PRICES = {"claude-haiku-5-5": (0.10, 0.50), "claude-sonnet-5-5": (2.0, 10.0), "claude-opus-5-5": (4.0, 20.0)}
PRICE_IN, PRICE_OUT = (x / 1e6 for x in PRICES.get(MODEL, (2.0, 10.0)))   # USD per token (prompts stay under 100K)
BUDGET = float(os.environ.get("CA_HI_BUDGET_USD", "10") or 10)
WORKERS = int(os.environ.get("CA_HI_WORKERS", "6") or 6)

PROJECT = os.environ.get("FIREBASE_PROJECT", "trickyssc-17bb3")
FS = f"https://firestore.googleapis.com/v1/projects/{PROJECT}/databases/(default)/documents"
DB = f"projects/{PROJECT}/databases/(default)/documents"

SPEND = {"usd": 0.0, "in": 0, "out": 0, "calls": 0}
LOCK = threading.Lock()


def log(*a):
    print("[ca-hindi]", *a, flush=True)


def sha(s):
    return hashlib.sha1(s.encode("utf-8")).hexdigest()[:16]


def rj(p, default=None):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:
        return default


def wj(p, data):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


# ================================================================== style rules
RULES = """You translate TrickySSC current-affairs study material from English into Hindi for SSC and Railway (RRB) exam students.

Write the clear, standard Hindi of SSC / RRB Hindi-medium question papers, in Devanagari: simple and natural, not word-for-word, not heavy Sanskritised words students would not know.
- Keep every fact exactly: names, numbers, dates, ranks, places, amounts, units. Add nothing, drop nothing, never "correct" a fact.
- Digits stay as 0-9 (never Devanagari digits). Dates: "9 दिसंबर 2026". Money: "₹500 करोड़" / "Rs 500 करोड़" as in the English. km -> किमी, kg -> किग्रा, % stays %.
- People and places in Devanagari (नरेंद्र मोदी, ढाका, केन्या). Well-known abbreviations stay in Latin letters (ISRO, DRDO, UPSC, RBI, GDP, IMF, NITI Aayog -> नीति आयोग).
- Use the official Hindi name where one exists (Ministry of Home Affairs -> गृह मंत्रालय, Reserve Bank of India -> भारतीय रिज़र्व बैंक, Supreme Court -> सर्वोच्च न्यायालय, Lok Sabha -> लोकसभा).
- Schemes, missions, exercises, operations, awards, books, apps, portals, ships, missiles: write the name in Devanagari; when the official name is English, add the English in brackets once, e.g. खेलो इंडिया (Khelo India), अभ्यास सूर्यकिरण (SURYAKIRAN). Titles of books/films/themes keep their quotes.
- Emoji, symbols and punctuation like – · → stay as they are.
- Month names: जनवरी फ़रवरी मार्च अप्रैल मई जून जुलाई अगस्त सितंबर अक्टूबर नवंबर दिसंबर."""

HTML_TASK = RULES + """

You get a piece of HTML. Return the SAME HTML with only the human-readable text translated into Hindi.
- Every tag stays, in the same order, with the same attributes: never change id, class, href, src, style, data-*, target, rel.
- Translate the text inside tags (including <b>, <strong>, <em>, <span>, <summary>, button labels, link text). Keep &amp; style entities valid.
- Return only the HTML, no code fences, no comments of your own."""

JSON_TASK = RULES + """

You get a JSON array of objects whose string values are English text (some may contain small HTML such as <ul><li><b>). Translate every string value into Hindi and return a JSON array of the same length, in the same order, with the same keys.
- Keys stay in English. Any HTML inside a value keeps its tags.
- For a multiple-choice question, options keep their order and meaning, so the same option stays correct. An option that is a number, year or score stays exactly the same.
Return only the JSON array, no code fences."""


# ================================================================== Claude API
def call(system, user, max_tokens=24000):
    with LOCK:
        if SPEND["usd"] >= BUDGET:
            raise RuntimeError("budget")
    body = {"model": MODEL, "max_tokens": max_tokens, "system": system,
            "messages": [{"role": "user", "content": user}]}
    res = None
    for attempt in range(7):
        req = urllib.request.Request(
            "https://api.anthropic.com/v1/messages", data=json.dumps(body).encode(),
            headers={"x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01",
                     "content-type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=900) as r:
                res = json.load(r)
            break
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:300]
            if e.code in (429, 500, 502, 503, 529) and attempt < 6:
                time.sleep(15 * (attempt + 1))
                continue
            raise RuntimeError(f"API error {e.code}: {msg}")
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if attempt < 6:
                time.sleep(15 * (attempt + 1))
                continue
            raise RuntimeError(f"Network error: {e}")
    u = res.get("usage", {})
    with LOCK:
        SPEND["in"] += u.get("input_tokens", 0)
        SPEND["out"] += u.get("output_tokens", 0)
        SPEND["calls"] += 1
        SPEND["usd"] = round(SPEND["in"] * PRICE_IN + SPEND["out"] * PRICE_OUT, 4)
    if res.get("stop_reason") == "max_tokens":
        raise RuntimeError("output cut off")
    return "".join(b.get("text", "") for b in res.get("content", []) if b.get("type") == "text").strip()


def unfence(t):
    t = t.strip()
    m = re.match(r"^```[a-zA-Z]*\s*\n(.*)\n```\s*$", t, re.S)
    return m.group(1) if m else t


TAG = re.compile(r"<\s*(/?)\s*([a-zA-Z][a-zA-Z0-9]*)")


def tagseq(h):
    return [(a + b.lower()) for a, b in TAG.findall(h)]


def has_hindi(s):
    return bool(re.search(r"[ऀ-ॿ]", s or ""))


def split_html(h, limit=6500):
    """Cut HTML into pieces at block boundaries, each under ~limit characters."""
    if len(h) <= limit:
        return [h]
    cuts = [m.start() for m in re.finditer(r"(?=<(?:h2|h3|h4|article|section|details|div class=\"slip\"|ul|p)[\s>])", h)]
    pieces, start = [], 0
    last = 0
    for c in cuts:
        if c - start > limit and last > start:
            pieces.append(h[start:last]); start = last
        last = c
    if len(h) - start > limit and last > start:
        pieces.append(h[start:last]); start = last
    pieces.append(h[start:])
    return [p for p in pieces if p]


def tr_piece(h):
    if not re.sub(r"<[^>]+>|\s|&[a-z#0-9]+;", "", h):
        return h                                    # nothing to translate
    want = tagseq(h)
    out = h
    for attempt in range(3):
        out = unfence(call(HTML_TASK, h, max_tokens=min(32000, 3000 + len(h) * 3)))
        if tagseq(out) == want and has_hindi(out):
            return out
    log("  warning: tag layout differs after 3 tries; kept the last Hindi version")
    return out if has_hindi(out) else h


def tr_html(h, pool):
    return "".join(pool.map(tr_piece, split_html(h)))


def tr_json(items, max_tokens=24000):
    """items: list of dicts of str. Returns the same list in Hindi."""
    if not items:
        return []
    src = json.dumps(items, ensure_ascii=False)
    for attempt in range(3):
        try:
            out = json.loads(unfence(call(JSON_TASK, src, max_tokens=max_tokens)))
            if (isinstance(out, list) and len(out) == len(items)
                    and all(isinstance(o, dict) and set(o) == set(i) for o, i in zip(out, items))):
                return [{k: str(o[k]) for k in i} for o, i in zip(out, items)]
        except (ValueError, TypeError):
            pass
    raise RuntimeError("translation did not come back in the right shape")


# ================================================================== notes
META = {"index.json", "ssc-booster.json", "rrb-booster.json"}


def note_files():
    return sorted(p for p in TOP.glob("*.json") if p.name not in META)


def do_notes(pool):
    TOP_HI.mkdir(exist_ok=True)
    made = 0
    for p in note_files():
        en = rj(p, {}) or {}
        hi_path = TOP_HI / p.name
        old = {(q.get("src") or ""): q for q in (rj(hi_path, {}) or {}).get("parts", [])}
        parts, todo = [], []
        for part in en.get("parts", []):
            h = sha((part.get("title") or "") + "\n" + (part.get("html") or ""))
            if h in old:
                parts.append(old[h])
            else:
                parts.append(None); todo.append((len(parts) - 1, part, h))
        if not todo:
            if [q.get("month") for q in parts] != [q.get("month") for q in (rj(hi_path, {}) or {}).get("parts", [])]:
                wj(hi_path, {"parts": parts})     # a month was dropped (ROLL)
            continue
        log(f"notes {p.name}: {len(todo)} part(s) to translate")
        try:
            titles = tr_json([{"title": part.get("title") or ""} for _, part, _ in todo], max_tokens=4000)
            futs = [(i, part, h, t, pool.submit(tr_html, part.get("html") or "", pool_inner))
                    for (i, part, h), t in zip(todo, titles)]
            for i, part, h, t, f in futs:
                try:
                    parts[i] = {"month": part.get("month", ""), "title": t["title"], "html": f.result(), "src": h}
                except RuntimeError as e:
                    log(f"  {p.name} {part.get('month')}: skipped ({e})")
        except RuntimeError as e:
            log(f"  {p.name}: skipped ({e})")
            if str(e) == "budget":
                break
            continue
        parts = [x for x in parts if x]          # a part that failed is simply missing until the next run
        wj(hi_path, {"parts": parts})
        made += len(todo)
    # names and texts on the hub, booster cards and "How it differs"
    for name in sorted(META):
        en = rj(TOP / name)
        if en is None:
            continue
        hi_path = TOP_HI / name
        h = sha(json.dumps(en, ensure_ascii=False, sort_keys=True))
        cur = rj(hi_path, {}) or {}
        if cur.get("src") == h:
            continue
        log(f"meta {name}")
        out = json.loads(json.dumps(en))
        if name == "index.json":
            names = tr_json([{"name": t.get("name", "")} for t in en.get("topics", [])], 6000)
            for t, n in zip(out.get("topics", []), names):
                t["name"] = n["name"]
        else:
            keys = [k for k in ("title", "sub", "period", "about", "tip", "compLabel") if en.get(k)]
            head = tr_json([{k: en[k] for k in keys}], 6000)[0]
            out.update(head)
            if en.get("diff"):
                for d, x in zip(out["diff"], tr_json([{k: d.get(k, "") for k in ("k", "old", "new")} for d in en["diff"]], 6000)):
                    d.update(x)
            if en.get("sections"):
                for s, x in zip(out["sections"], tr_json([{"name": s.get("name", "")} for s in en["sections"]], 4000)):
                    s["name"] = x["name"]
        out["src"] = h
        wj(hi_path, out)
        made += 1
    log(f"notes done: {made} piece(s) translated")


# ================================================================== daily pages
DAY = re.compile(r"^(\d{2})-(\d{2})-(\d{4})\.html$")
MARK_EN = "<!-- TSSC-CAHI-LINK -->"


def day_files():
    return sorted((p for p in ARC.glob("*.html") if DAY.match(p.name)),
                  key=lambda p: (p.name[6:10], p.name[3:5], p.name[0:2]), reverse=True)


def between(h, a, b, start=0):
    i = h.find(a, start)
    if i < 0:
        return -1, -1
    j = h.find(b, i)
    return (i, j) if j >= 0 else (-1, -1)


def parse_qs(src):
    """The quiz array: JSON on bot pages; a few hand-made pages write it as a JS literal (bare keys)."""
    try:
        return json.loads(src)
    except ValueError:
        pass
    try:
        fixed = re.sub(r'([{,]\s*)([A-Za-z_]\w*)\s*:', r'\1"\2":', src)
        fixed = re.sub(r',\s*([\]}])', r'\1', fixed)
        return json.loads(fixed)
    except ValueError:
        raise RuntimeError("quiz data not readable")


def strip_en_link(h):
    h = h.replace(MARK_EN, "")
    h = re.sub(r'\s*<p class="ca-lang"[^>]*>.*?</p>', "", h, flags=re.S)
    return re.sub(r'\n<link rel="alternate" hreflang="hi" [^>]*>', "", h)


def build_hi_day(p, pool):
    h = strip_en_link(p.read_text(encoding="utf-8"))
    name = p.name
    i0, i1 = between(h, '<section class="hero">', "</main>")
    if i0 < 0:
        raise RuntimeError("page layout not recognised")
    i1 += len("</main>")
    body = h[i0:i1]
    # quiz data
    q0 = h.find("var QS=")
    q1 = h.find("];", q0)
    qs = parse_qs(h[q0 + len("var QS="):q1 + 1]) if q0 >= 0 and q1 > q0 else []
    # FAQs from the SEO section
    faqs = re.findall(r'<details class="faq"><summary>(.*?)</summary><div class="fa">(.*?)</div></details>', h, re.S)
    title = re.search(r"<title>(.*?)</title>", h, re.S).group(1)
    desc = (re.search(r'<meta name="description" content="([^"]*)"', h) or [None, ""])[1]

    f_meta = pool_inner.submit(tr_json, [{"title": title, "desc": desc}], 4000)
    f_qs = pool_inner.submit(tr_json, [{"q": x["q"], **{f"o{k}": str(o) for k, o in enumerate(x["o"])}, "e": x.get("e", "")} for x in qs], 16000)
    f_faq = pool_inner.submit(tr_json, [{"q": a, "a": b} for a, b in faqs], 16000) if faqs else None
    hb = tr_html(body, pool_inner)
    meta, qh = f_meta.result()[0], f_qs.result()
    fh = f_faq.result() if f_faq else []

    qs_hi = []
    for x, t in zip(qs, qh):
        y = dict(x)
        y["q"] = t["q"]; y["e"] = t["e"]
        y["o"] = [t[f"o{k}"] for k in range(len(x["o"]))]
        qs_hi.append(y)

    en_url = f"{SITE}/ca-archive/{name}"
    hi_url = f"{SITE}/ca-archive/hi/{name}"
    out = h[:i0] + hb + h[i1:]
    out = out.replace('<html lang="en">', '<html lang="hi">', 1)
    out = re.sub(r"<title>.*?</title>", "<title>" + meta["title"].replace("\\", "") + "</title>", out, count=1, flags=re.S)
    d = meta["desc"].replace('"', "&quot;")
    for attr in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
        out = re.sub(r'(<meta ' + attr + r' content=")[^"]*(")', lambda m: m.group(1) + d + m.group(2), out)
    t = meta["title"].replace('"', "&quot;")
    for attr in ('property="og:title"', 'name="twitter:title"'):
        out = re.sub(r'(<meta ' + attr + r' content=")[^"]*(")', lambda m: m.group(1) + t + m.group(2), out)
    out = out.replace(f'<link rel="canonical" href="{en_url}">',
                      f'<link rel="canonical" href="{hi_url}">\n<link rel="alternate" hreflang="hi" href="{hi_url}">\n<link rel="alternate" hreflang="en" href="{en_url}">', 1)
    out = out.replace(f'content="{en_url}"', f'content="{hi_url}"')
    # structured data stays on the English page only
    out = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", out, flags=re.S)
    # quiz data and its buttons
    if q0 >= 0:
        a = out.find("var QS=")
        b = out.find("];", a)
        out = out[:a] + "var QS=" + json.dumps(qs_hi, ensure_ascii=False, indent=1) + out[b + 1:]
    for en_s, hi_s in (("'<div class=\"qn\">Question '", "'<div class=\"qn\">प्रश्न '"),
                       ("<b>Answer: '", "<b>उत्तर: '")):
        out = out.replace(en_s, hi_s)
    # SEO section -> only the FAQs, in Hindi
    s0, s1 = between(out, '<section class="seo">', "</section>")
    if s0 >= 0:
        faq_html = "".join(f'\n    <details class="faq"><summary>{x["q"]}</summary><div class="fa">{x["a"]}</div></details>' for x in fh)
        seo = ('<section class="seo">\n  <div class="narrow">\n    <h2>अक्सर पूछे जाने वाले प्रश्न</h2>'
               + faq_html + "\n  </div>\n")
        out = out[:s0] + seo + out[s1:]
    # language switch under the heading
    out = re.sub(r"(</h1>)", r'\1\n    <p class="ca-lang" style="margin:6px 0 10px;font-weight:700">'
                 f'<a href="../{name}" lang="en" style="color:inherit;text-decoration:underline">Read in English</a></p>', out, count=1)
    out = out.replace("<!-- TSSC-DARK-V1", "<!-- TSSC-CAHI-V1: Hindi copy made by scripts/ca_hindi.py -->\n<!-- TSSC-DARK-V1", 1)
    return out


def link_en_page(p):
    h = p.read_text(encoding="utf-8")
    if MARK_EN in h:
        return
    hi_url = f"{SITE}/ca-archive/hi/{p.name}"
    h = re.sub(r"(</h1>)", r"\1" + f'\n    {MARK_EN}<p class="ca-lang" style="margin:6px 0 10px;font-weight:700">'
               f'<a href="hi/{p.name}" lang="hi" style="color:inherit;text-decoration:underline">हिंदी में पढ़ें</a></p>', h, count=1)
    h = h.replace(f'<link rel="canonical" href="{SITE}/ca-archive/{p.name}">',
                  f'<link rel="canonical" href="{SITE}/ca-archive/{p.name}">\n<link rel="alternate" hreflang="hi" href="{hi_url}">', 1)
    p.write_text(h, encoding="utf-8")


def en_hash(p):
    return sha(strip_en_link(p.read_text(encoding="utf-8")))


def do_daily(pool, limit=0):
    ARC_HI.mkdir(exist_ok=True)
    state = rj(LEDGER, {}) or {}
    seen = state.setdefault("days", {})
    files = day_files()
    todo = [p for p in files if seen.get(p.name) != en_hash(p) or not (ARC_HI / p.name).exists()]
    if limit:
        todo = todo[:limit]
    log(f"daily: {len(todo)} page(s) to translate")
    done = 0
    futs = {}
    for p in todo:
        futs[pool.submit(build_hi_day, p, pool)] = p
    for f in cf.as_completed(futs):
        p = futs[f]
        try:
            html = f.result()
        except Exception as e:                   # one bad page never stops the run
            log(f"  {p.name}: skipped ({type(e).__name__}: {str(e)[:120]})")
            if str(e) == "budget":
                break
            continue
        h = en_hash(p)
        (ARC_HI / p.name).write_text(html, encoding="utf-8")
        link_en_page(p)
        seen[p.name] = h
        done += 1
        wj(LEDGER, state)
    have = [p.name for p in files if (ARC_HI / p.name).exists()]
    for p in files:
        if p.name in have:
            link_en_page(p)
    wj(ARC_HI / "index.json", have)
    # sitemap
    if SITEMAP.exists():
        s = SITEMAP.read_text(encoding="utf-8")
        add = "".join(f"\n  <url><loc>{SITE}/ca-archive/hi/{n}</loc><changefreq>monthly</changefreq><priority>0.6</priority></url>"
                      for n in have if f"/ca-archive/hi/{n}<" not in s)
        if add:
            s = s.replace("</urlset>", add.lstrip("\n") + "\n</urlset>", 1) if s.rstrip().endswith("</urlset>") else s
            SITEMAP.write_text(s, encoding="utf-8")
    wj(LEDGER, state)
    log(f"daily done: {done} page(s)")


# ================================================================== Firestore
_tok = {"v": None, "exp": 0}


def token():
    if _tok["v"] and time.time() < _tok["exp"] - 120:
        return _tok["v"]
    from google.oauth2 import service_account
    import google.auth.transport.requests as gtr
    creds = service_account.Credentials.from_service_account_info(
        json.loads(os.environ["FIREBASE_SERVICE_ACCOUNT"]), scopes=["https://www.googleapis.com/auth/datastore"])
    creds.refresh(gtr.Request())
    _tok["v"], _tok["exp"] = creds.token, time.time() + 3000
    return creds.token


def fs(method, url, body=None, tries=6):
    import requests
    for i in range(tries):
        try:
            r = requests.request(method, url, json=body, timeout=120, headers={"Authorization": "Bearer " + token()})
            if r.status_code in (429, 500, 502, 503, 504):
                raise RuntimeError(f"HTTP {r.status_code}")
            if r.status_code != 200:
                raise SystemExit(f"Firestore error {r.status_code}: {r.text[:300]}")
            return r.json()
        except RuntimeError:
            if i == tries - 1:
                raise
            time.sleep(4 * (i + 1))


def sv(f, k):
    v = (f or {}).get(k) or {}
    for t in ("stringValue", "integerValue", "doubleValue"):
        if t in v:
            return str(v[t])
    return ""


def chapter_docs(ch):
    q = {"structuredQuery": {"from": [{"collectionId": "questions"}],
                             "where": {"fieldFilter": {"field": {"fieldPath": "chapterId"}, "op": "EQUAL",
                                                       "value": {"stringValue": ch}}}}}
    rows = fs("POST", f"{FS}:runQuery", q)
    return [(r["document"]["name"].rsplit("/", 1)[-1], r["document"].get("fields", {})) for r in rows if r.get("document")]


def chapter_count(ch):
    q = {"structuredAggregationQuery": {"structuredQuery": {"from": [{"collectionId": "questions"}],
          "where": {"fieldFilter": {"field": {"fieldPath": "chapterId"}, "op": "EQUAL", "value": {"stringValue": ch}}}},
          "aggregations": [{"alias": "n", "count": {}}]}}
    rows = fs("POST", f"{FS}:runAggregationQuery", q)
    for r in rows:
        if r.get("result"):
            return int(r["result"]["aggregateFields"]["n"]["integerValue"])
    return 0


def is_hi(f):
    return (sv(f, "language") or sv(f, "lang")).lower() in ("hi", "hindi")


OPT = ("A", "B", "C", "D")


def qtext(f):
    o = ((f.get("options") or {}).get("mapValue") or {}).get("fields") or {}
    return {"text": sv(f, "text"), **{"o" + k: sv(o, k) for k in OPT}, "explanation": sv(f, "explanation"), "trick": sv(f, "trick")}


SYNC = ("correct", "year", "level", "testNum", "qNum", "exam", "type", "subject", "difficulty", "chapterName")


def chapters():
    ids = [t["id"] for t in (rj(TOP / "index.json", {}) or {}).get("topics", [])]
    for b in ("ssc-booster.json", "rrb-booster.json"):
        ids += [s["id"] for s in (rj(TOP / b, {}) or {}).get("sections", [])]
    # more sets (UP current affairs): every set named in sets.json
    for s in (rj(TOP / "sets.json", {}) or {}).get("sets", []):
        ids += [x["id"] for x in (rj(TOP / f"{s.get('file')}.json", {}) or {}).get("sections", [])]
    return list(dict.fromkeys(i for i in ids if i))


def do_questions(pool, full=False):
    state = rj(LEDGER, {}) or {}
    counts = state.setdefault("qcount", {})
    total_new = total_del = total_sync = 0
    for ch in chapters():
        n = chapter_count(ch)
        if not full and counts.get(ch) == n:
            continue
        docs = chapter_docs(ch)
        en = {i: f for i, f in docs if not is_hi(f)}
        hi = {i: f for i, f in docs if is_hi(f)}
        writes, todo = [], []
        for i, f in en.items():
            src = qtext(f)
            h = sha(json.dumps(src, ensure_ascii=False, sort_keys=True))
            tw = hi.get(i + "_hi")
            if tw is not None and sv(tw, "srcHash") == h:
                changed = [k for k in SYNC if f.get(k) != tw.get(k)]
                if changed:
                    writes.append({"update": {"name": f"{DB}/questions/{i}_hi", "fields": {k: f[k] for k in changed if k in f}},
                                   "updateMask": {"fieldPaths": [k for k in changed if k in f]}})
                    total_sync += 1
                continue
            todo.append((i, f, src, h))
        # Hindi twins made here whose English question is gone
        for i, f in hi.items():
            if i.endswith("_hi") and sv(f, "srcId") and sv(f, "srcId") not in en:
                writes.append({"delete": f"{DB}/questions/{i}"}); total_del += 1
        log(f"questions {ch}: {len(en)} English, {len(todo)} to translate")
        batches = [todo[k:k + 15] for k in range(0, len(todo), 15)]

        def run(batch):
            items = [{k: v for k, v in s.items() if v or k in ("text", "oA", "oB", "oC", "oD")} for _, _, s, _ in batch]
            return batch, tr_json(items, 24000)

        stop = False
        for fut in cf.as_completed([pool.submit(run, b) for b in batches]):
            try:
                batch, outs = fut.result()
            except RuntimeError as e:
                log(f"  a batch failed ({e})")
                if str(e) == "budget":
                    stop = True
                continue
            for (i, f, src, h), t in zip(batch, outs):
                tw = dict(f)
                tw["text"] = {"stringValue": t["text"]}
                tw["options"] = {"mapValue": {"fields": {k: {"stringValue": t.get("o" + k, src["o" + k]) or src["o" + k]} for k in OPT}}}
                if src["explanation"]:
                    tw["explanation"] = {"stringValue": t.get("explanation", src["explanation"])}
                if src["trick"]:
                    tw["trick"] = {"stringValue": t.get("trick", src["trick"])}
                tw["language"] = {"stringValue": "hi"}
                if "lang" in tw:
                    tw["lang"] = {"stringValue": "hi"}
                tw["srcId"] = {"stringValue": i}
                tw["srcHash"] = {"stringValue": h}
                writes.append({"update": {"name": f"{DB}/questions/{i}_hi", "fields": tw}})
                total_new += 1
            if len(writes) >= 300:
                fs("POST", f"{FS}:commit", {"writes": writes}); writes = []
        for k in range(0, len(writes), 400):
            fs("POST", f"{FS}:commit", {"writes": writes[k:k + 400]})
        if not stop:
            counts[ch] = chapter_count(ch)
        wj(LEDGER, state)
        if stop:
            break
    log(f"questions done: {total_new} Hindi twins written, {total_sync} kept in step, {total_del} removed")


# ================================================================== main
pool_inner = None


def main():
    global pool_inner
    ap = argparse.ArgumentParser()
    ap.add_argument("what", nargs="?", default="all", choices=["all", "notes", "daily", "questions"])
    ap.add_argument("--full", action="store_true", help="read every question chapter, not only changed counts")
    ap.add_argument("--days", type=int, default=0, help="translate at most this many daily pages")
    a = ap.parse_args()
    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise SystemExit("ANTHROPIC_API_KEY secret is missing")
    pool_inner = cf.ThreadPoolExecutor(WORKERS)
    outer = cf.ThreadPoolExecutor(3)
    t0 = time.time()
    try:
        failed = []
        for name, run in (("notes", lambda: do_notes(outer)), ("daily", lambda: do_daily(outer, a.days)),
                          ("questions", lambda: do_questions(pool_inner, a.full))):
            if a.what not in ("all", name):
                continue
            if name == "questions" and not os.environ.get("FIREBASE_SERVICE_ACCOUNT"):
                raise SystemExit("FIREBASE_SERVICE_ACCOUNT secret is missing")
            try:
                run()
            except Exception as e:               # keep going: the other parts still get done
                log(f"{name} stopped: {type(e).__name__}: {str(e)[:200]}")
                failed.append(name)
        if failed:
            raise SystemExit("failed: " + ", ".join(failed))
    finally:
        log(f"model {MODEL}: {SPEND['calls']} calls, {SPEND['in']} in / {SPEND['out']} out tokens, about ${SPEND['usd']:.2f}, {int(time.time() - t0)} s")
        s = os.environ.get("GITHUB_STEP_SUMMARY")
        if s:
            with open(s, "a", encoding="utf-8") as fh:
                fh.write(f"### Current affairs in Hindi\n\n{SPEND['calls']} API calls, about **${SPEND['usd']:.2f}** ({MODEL}).\n")


if __name__ == "__main__":
    main()
