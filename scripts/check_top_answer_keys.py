#!/usr/bin/env python3
"""
check_top_answer_keys.py — TSSC-KEYCHECK-V1, the GitHub Actions version of admin-answer-key-check.html.

Checks every Top Questions question (top-questions/all/*.json, EN doc + HI twin) for an answer key that
contradicts the solution or the real answer, and fixes it in Firestore.

  free     the option letter the solution names vs the key; English key vs Hindi key
  step 2   Sonnet solves each question WITHOUT the key, and says which option the written solution reaches
  step 3   only disagreements go to Opus, which gives the final answer and, if needed, a new EN + HI solution
  fix      (Opus "high" only) wrong key -> key fixed and "option (X)" lines relabelled; wrong option letter in a
           right solution -> relabelled; Hindi key differs -> fixed; wrong solution -> new solution
           everything else -> keyCheck.s = unsure, left for review (Top Questions build leaves it out)
Same fields as the admin page: keyCheck {s, at, m, key, solve, sol, judge, why, newEn, newHi, mode}, kcPrev for Undo.

  python scripts/check_top_answer_keys.py                 # check everything not yet checked
  python scripts/check_top_answer_keys.py --redo          # check again
  python scripts/check_top_answer_keys.py --apply FILE    # apply hand decisions (see keycheck-decisions.json)
Writes top-questions/keycheck-report.json.
Env: ANTHROPIC_API_KEY, FIREBASE_SERVICE_ACCOUNT, KEYCHECK_BUDGET_USD (default 45).
"""
import argparse, concurrent.futures as cf, datetime as dt, glob, json, os, re, sys, threading, time, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOP = os.path.join(ROOT, "top-questions", "all")
REPORT = os.path.join(ROOT, "top-questions", "keycheck-report.json")
PROJECT = os.environ.get("FIREBASE_PROJECT", "trickyssc-17bb3")
FS = f"https://firestore.googleapis.com/v1/projects/{PROJECT}/databases/(default)/documents"
DB = f"projects/{PROJECT}/databases/(default)/documents"
M1 = os.environ.get("KEYCHECK_MODEL", "claude-sonnet-5-5")
M2 = os.environ.get("KEYCHECK_JUDGE", "claude-opus-5-5")
PRICE = {"claude-haiku-5-5": (0.10, 0.50), "claude-sonnet-5-5": (2, 10), "claude-opus-5-5": (4, 20)}
BUDGET = float(os.environ.get("KEYCHECK_BUDGET_USD", "45") or 45)
WORKERS = int(os.environ.get("KEYCHECK_WORKERS", "6") or 6)
CHUNK, JCHUNK = 6, 3
SPEND = {"usd": 0.0, "calls": 0}
LOCK = threading.Lock()
NOW = lambda: dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
log = lambda *a: print(*a, flush=True)

# ── text helpers (same as the admin page) ───────────────────────────────────
def plain(s, n=100000):
    t = "" if s is None else str(s)
    t = re.sub(r"<br\s*/?>", "\n", t, flags=re.I); t = re.sub(r"</(div|p|li)>", "\n", t, flags=re.I)
    t = re.sub(r"<[^>]*>", " ", t).replace("&nbsp;", " ").replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
    t = re.sub(r"[ \t]+", " ", t); t = re.sub(r"\n\s*\n+", "\n", t)
    return t.strip()[:n]

def LET(s):
    c = str(s or "").strip().upper()
    if re.fullmatch(r"[1-4]", c): return "ABCD"[int(c) - 1]
    return c[0] if c[:1] in ("A", "B", "C", "D") and len(c) <= 3 else ""

def key_of(q):
    c = str(q.get("correct") if q.get("correct") is not None else "").strip().upper()
    if re.fullmatch(r"[1-4]", c): return "ABCD"[int(c) - 1]
    return c[0] if c[:1] in ("A", "B", "C", "D") else ""

def key_value(q, L):
    c = q.get("correct")
    if isinstance(c, int): return "ABCD".index(L) + 1
    return str("ABCD".index(L) + 1) if re.fullmatch(r"[1-4]", str(c or "").strip()) else L

def opt(q, k):
    o = q.get("options") or {}
    return o.get(k) or q.get("option_" + k) or q.get("option" + k) or ""

NAMED = [
    (r"correct\s+(?:answer|option)\s*(?:is)?\s*[:\-–]?\s*(?:option\s*)?\(?\s*([A-D1-4])\s*\)?(?![a-z0-9])", re.I),
    (r"hence,?\s*(?:the\s+)?(?:correct\s+)?(?:answer|option)\s*(?:is)?\s*[:\-–]?\s*(?:option\s*)?\(\s*([A-D1-4])\s*\)", re.I),
    (r"hence,?\s*(?:the\s+)?(?:correct\s+)?(?:answer|option)\s*(?:is)?\s*[:\-–]?\s*(?:option\s*)?([A-D])(?![a-z0-9])", re.I),
    (r"option\s*\(?\s*([A-D1-4])\s*\)?\s*(?:“[^”]{0,120}”\s*|\"[^\"]{0,120}\"\s*)?is\s+(?:the\s+)?(?:correct|right)", re.I),
    (r"सही\s*(?:उत्तर|विकल्प)\s*(?:है)?\s*[:\-–]?\s*(?:विकल्प\s*)?\(?\s*([A-D1-4])\s*\)?(?![a-z0-9])", 0),
    (r"विकल्प\s*\(?\s*([A-D1-4])\s*\)?\s*(?:“[^”]{0,120}”\s*|\"[^\"]{0,120}\"\s*)?सही", 0),
    (r"\bans(?:wer)?\s*[:=]\s*\(?\s*([A-D])\s*\)?(?![a-z0-9])", re.I),
]
def named_letter(expl):
    t = plain(expl); best, L = -1, ""
    for pat, fl in NAMED:
        for m in re.finditer(pat, t, fl):
            if m.start() > best: best, L = m.start(), LET(m.group(1))
    return L

def relabel(expl, old, new):
    if not expl or not old or not new or old == new: return expl
    oi, ni = str("ABCD".index(old) + 1), str("ABCD".index(new) + 1)
    s = str(expl)
    s = re.sub(r"((?:[Oo]ption|OPTION|विकल्प)\s*)\(\s*" + old + r"\s*\)", lambda m: m.group(1) + "(" + new + ")", s)
    s = re.sub(r"((?:[Oo]ption|OPTION|विकल्प)\s*)\(\s*" + oi + r"\s*\)", lambda m: m.group(1) + "(" + ni + ")", s)
    s = re.sub(r"((?:[Oo]ption|OPTION|विकल्प)\s+)" + old + r"(?![A-Za-z0-9])", lambda m: m.group(1) + new, s)
    s = re.sub(r"((?:[Aa]nswer|ANS|Ans)\s*[:=]\s*\(?\s*)" + old + r"(?![A-Za-z0-9])", lambda m: m.group(1) + new, s)
    return s

def parse_arr(text):
    t = re.sub(r"```[a-z]*", "", str(text or ""), flags=re.I).strip()
    for cand in (t, (re.search(r"\[[\s\S]*\]", t) or [None])[0]):
        if cand:
            try:
                a = json.loads(cand)
                if isinstance(a, list): return a
            except Exception: pass
    out = []
    for m in re.finditer(r"\{[^{}]*\"i\"\s*:\s*\d+[^{}]*\}", t):
        try: out.append(json.loads(m.group(0)))
        except Exception: pass
    return out

def needs_judge(x):
    key, tk = x["key"], x.get("twinKey")
    if tk and tk != key: return "English and Hindi keys differ"
    if x.get("named") and x["named"] != key: return f"solution names option {x['named']}, key is {key}"
    if not x.get("solve"): return "solve gave no answer"
    if x["solve"] != key: return f"blind solve gave {x['solve']}, key is {key}"
    if x.get("sol") and x["sol"] != "NONE" and x["sol"] != key: return f"solution reaches {x['sol']}, key is {key}"
    if str(x.get("conf") or "").lower() == "low": return "solve not sure"
    return ""

def decide(x):
    key, tk, solve, sol, j, named = x["key"], x.get("twinKey"), x.get("solve"), x.get("sol"), x.get("j"), x.get("named")
    if not j: return {"s": "ok"}
    c, conf, sol_ok = LET(j.get("correct")), str(j.get("conf") or "").lower(), j.get("sol_ok") is True
    if not c or str(j.get("verdict") or "") == "broken" or conf == "low":
        return {"s": "unsure", "why": j.get("why") or ("not sure" if c else "question looks broken")}
    if c == key:
        if not sol_ok: return {"s": "solwrong", "correct": c, "why": j.get("why") or ""}
        if named and named != c: return {"s": "label", "correct": c, "why": f"working is right, but the solution says option {named}"}
        if tk and tk != key: return {"s": "twin", "correct": c, "why": f"Hindi key is {tk}, English key {key}"}
        return {"s": "ok", "correct": c}
    if c != solve and c != tk: return {"s": "unsure", "correct": c, "why": f"check says {c}, solve said {solve or '?'}"}
    if sol_ok and (sol == c or not sol or sol == "NONE"): return {"s": "keywrong", "correct": c, "why": j.get("why") or ""}
    return {"s": "keysol", "correct": c, "why": j.get("why") or ""}

SYSTEM_SOLVE = """You check questions of Indian government exams (SSC CGL, CHSL, GD, MTS; RRB NTPC, Station Master) for TrickySSC — maths, reasoning, English, GK, computer and Hindi.
For each item you get the question, its four options and the solution shown to students. You are NOT shown the answer key. For each item:
1. "w": solve the question yourself, independently of the given solution. Show the key steps or facts in at most 60 words (for GK: the fact you rely on).
2. "solve": the letter (A/B/C/D) of the correct option by your own working. If no option is correct, or two are, use "X".
3. "conf": "high", "med" or "low" — how sure you are of "solve". Use "low" whenever you are guessing, the figure is needed and not shown, or the fact is uncertain.
4. "sol": the letter of the option that the GIVEN solution's working actually arrives at — judge by its final value or conclusion, not only by a letter it names. If its final value matches no option, or the solution is empty, use "NONE".
Items marked [figure attached] have their picture attached before them in order; items marked [figure missing] have a picture you cannot see.

OUTPUT: ONLY a JSON array, no prose, no code fences. One object per # item, in order:
[{"i":1,"w":"...","solve":"B","conf":"high","sol":"B"}]"""

SYSTEM_JUDGE = """You are the final checker of disputed exam questions for TrickySSC (SSC / RRB exams). Students have complained that the solution contradicts the answer key.
For each item you get the question, the four options, the stored answer key, the solution shown to students, and notes from an earlier automatic check (which may itself be wrong).
Work the question carefully and independently, then decide:
- "w": your working, at most 150 words. Check every number. For GK, state the fact and its standard source year/value.
- "correct": the letter (A/B/C/D) of the option that is truly correct.
- "conf": "high" only if you are certain; otherwise "med" or "low".
- "verdict": "key_ok" if the stored key is correct, "key_wrong" if it is not, "broken" if no option or more than one option is correct.
- "sol_ok": true if the given solution's working is correct and its final value / conclusion is the value of the "correct" option. Ignore which option LETTER it names — a wrong letter is fixed automatically. Otherwise false.
- "why": one short sentence for the admin (what was wrong).
- If sol_ok is false and verdict is not "broken": "en" = a complete corrected solution in English, 3 to 8 short lines separated by \\n, exam style, maths in KaTeX \\( ... \\). The last line must be exactly "Hence, option (L) is the correct answer." with L = correct.
  For items marked [needs Hindi], also "hi" = the same solution in natural exam Hindi (Devanagari), last line exactly "अतः विकल्प (L) सही उत्तर है।".
  No HTML, no markdown, no bullet marks, never "i.e." or "e.g.".
OUTPUT: ONLY a JSON array, no prose, no code fences:
[{"i":1,"w":"...","correct":"C","conf":"high","verdict":"key_wrong","sol_ok":true,"why":"key should be C; solution already reaches 12√3"}]"""

# ── Claude ──────────────────────────────────────────────────────────────────
class Budget(Exception): pass

def claude(model, system, content, max_tokens):
    with LOCK:
        if SPEND["usd"] >= BUDGET: raise Budget()
    body = {"model": model, "max_tokens": max_tokens, "system": [{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
            "messages": [{"role": "user", "content": content}]}
    res = None
    for attempt in range(7):
        req = urllib.request.Request("https://api.anthropic.com/v1/messages", data=json.dumps(body).encode(),
            headers={"x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01", "content-type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=600) as r: res = json.load(r); break
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:300]
            if e.code in (429, 500, 502, 503, 529) and attempt < 6: time.sleep(15 * (attempt + 1)); continue
            err = RuntimeError(f"API {e.code}: {msg}"); err.code = e.code; raise err
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if attempt < 6: time.sleep(15 * (attempt + 1)); continue
            raise RuntimeError(f"network: {e}")
    u = res.get("usage", {}); p = PRICE.get(model, (4, 20))
    inp = u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0)
    with LOCK:
        SPEND["calls"] += 1; SPEND["usd"] += (inp * p[0] + u.get("output_tokens", 0) * p[1]) / 1e6
    return "".join(b.get("text", "") for b in res.get("content", []) if b.get("type") == "text")

def img_urls(q):
    u = [q["imageUrl"]] if q.get("imageUrl") else []
    oi = q.get("optionImages") or {}
    for k in "ABCD":
        v = oi.get(k) or oi.get(k.lower())
        if v: u.append(v)
    return [x for x in u if str(x).startswith("https://")]

is_fig = lambda q: bool(q.get("imageUrl") or re.search(r"\[FIGURE", str(q.get("text") or ""), re.I) or (q.get("optionImages") or {}))
opts_line = lambda q: "  ".join(f"({k}) {plain(opt(q, k), 200) or ('[picture]' if (q.get('optionImages') or {}).get(k) else '')}" for k in "ABCD")

def content(part, head, figs, judge):
    blocks = [{"type": "text", "text": head}]
    for i, it in enumerate(part, 1):
        q = it["q"]; urls = img_urls(q) if figs else []
        tag = (" [figure attached]" if urls else " [figure missing]") if is_fig(q) else ""
        blocks += [{"type": "image", "source": {"type": "url", "url": u}} for u in urls]
        txt = f"#{i}{tag}"
        if judge:
            k = it["key"]; notes = [f"blind solve: {it.get('solve') or '?'} ({it.get('conf') or '?'})", f"given solution reaches: {it.get('sol') or '?'}"]
            if it.get("named"): notes.append(f"given solution names option {it['named']}")
            if it.get("twinKey") and it["twinKey"] != k: notes.append(f"the Hindi copy of this question has key {it['twinKey']}")
            txt += (" [needs Hindi]" if it.get("twin") or q.get("language") == "hi" else "") + \
                f"\nQuestion: {plain(q.get('text'), 1500)}\nOptions: {opts_line(q)}\nStored answer key: {k} — {plain(opt(q, k), 200)}\nGiven solution: {plain(q.get('explanation'), 2500) or '(none)'}\nEarlier check: {'; '.join(notes)}"
        else:
            txt += f"\nQuestion: {plain(q.get('text'), 1500)}\nOptions: {opts_line(q)}\nGiven solution: {plain(q.get('explanation'), 2500) or '(none)'}"
        blocks.append({"type": "text", "text": txt})
    blocks.append({"type": "text", "text": "Return the JSON array now, one object per # item."})
    return blocks

def ask(model, system, part, head, judge, max_tok):
    figs = any(img_urls(it["q"]) for it in part)
    try: return claude(model, system, content(part, head, figs, judge), max_tok)
    except RuntimeError as e:
        if figs and getattr(e, "code", 0) == 400: return claude(model, system, content(part, head, False, judge), max_tok)
        raise

# ── Firestore REST ──────────────────────────────────────────────────────────
_tok = {"v": None, "exp": 0}
def token():
    if _tok["v"] and time.time() < _tok["exp"] - 120: return _tok["v"]
    from google.oauth2 import service_account
    import google.auth.transport.requests as gtr
    creds = service_account.Credentials.from_service_account_info(json.loads(os.environ["FIREBASE_SERVICE_ACCOUNT"]), scopes=["https://www.googleapis.com/auth/datastore"])
    creds.refresh(gtr.Request()); _tok["v"], _tok["exp"] = creds.token, time.time() + 3000
    return creds.token

def fs(method, url, body=None):
    import requests
    for i in range(6):
        r = requests.request(method, url, json=body, timeout=120, headers={"Authorization": "Bearer " + token()})
        if r.status_code in (429, 500, 502, 503, 504): time.sleep(4 * (i + 1)); continue
        if r.status_code != 200: raise RuntimeError(f"Firestore {r.status_code}: {r.text[:300]}")
        return r.json()
    raise RuntimeError("Firestore kept failing")

class TS(str): pass
def dec(v):
    if v is None: return None
    if "stringValue" in v: return v["stringValue"]
    if "integerValue" in v: return int(v["integerValue"])
    if "doubleValue" in v: return float(v["doubleValue"])
    if "booleanValue" in v: return v["booleanValue"]
    if "nullValue" in v: return None
    if "timestampValue" in v: return TS(v["timestampValue"])
    if "mapValue" in v: return {k: dec(x) for k, x in (v["mapValue"].get("fields") or {}).items()}
    if "arrayValue" in v: return [dec(x) for x in (v["arrayValue"].get("values") or [])]
    return None
def enc(x):
    if x is None: return {"nullValue": None}
    if isinstance(x, TS): return {"timestampValue": str(x)}
    if isinstance(x, bool): return {"booleanValue": x}
    if isinstance(x, int): return {"integerValue": str(x)}
    if isinstance(x, float): return {"doubleValue": x}
    if isinstance(x, dict): return {"mapValue": {"fields": {k: enc(v) for k, v in x.items()}}}
    if isinstance(x, list): return {"arrayValue": {"values": [enc(v) for v in x]}}
    return {"stringValue": str(x)}

def get_docs(ids):
    out = {}; ids = [i for i in dict.fromkeys(ids) if i]
    for k in range(0, len(ids), 100):
        res = fs("POST", f"{FS}:batchGet", {"documents": [f"{DB}/questions/{i}" for i in ids[k:k + 100]]})
        for r in res:
            d = r.get("found")
            if d: out[d["name"].rsplit("/", 1)[-1]] = {k2: dec(v) for k2, v in (d.get("fields") or {}).items()} | {"id": d["name"].rsplit("/", 1)[-1]}
    return out

DELETE = object()
def commit(writes):
    """writes = [(docId, {field: value or DELETE})]"""
    for k in range(0, len(writes), 200):
        body = {"writes": []}
        for did, data in writes[k:k + 200]:
            fields = {f: enc(v) for f, v in data.items() if v is not DELETE}
            body["writes"].append({"update": {"name": f"{DB}/questions/{did}", "fields": fields},
                                   "updateMask": {"fieldPaths": list(data.keys())}, "currentDocument": {"exists": True}})
        fs("POST", f"{FS}:commit", body)

# ── fixes ───────────────────────────────────────────────────────────────────
def kc_info(it, s, **extra):
    j = it.get("j") or {}
    d = {"s": s, "at": TS(NOW()), "m": M1, "key": it.get("key") or "", "solve": it.get("solve") or "", "sol": it.get("sol") or "",
         "judge": LET(j.get("correct")) if j else "", "why": str((it.get("res") or {}).get("why") or "")[:300],
         "newEn": str(j.get("en") or "")[:8000], "newHi": str(j.get("hi") or "")[:8000], "by": "keycheck-action"}
    d.update(extra); return d

def prev_of(q):
    return {"correct": q.get("correct") if q.get("correct") is not None else "", "explanation": q.get("explanation") or "",
            "shortTrick": q.get("shortTrick"), "shortTrickSrc": q.get("shortTrickSrc"), "explanationPrev": q.get("explanationPrev")}

sol_text = lambda s: "\n".join(l.strip() for l in str(s or "").replace("\r", "").split("\n") if l.strip())

def fix_data(q, it, mode, lang):
    L = it["res"]["correct"]; d = {}
    if not q.get("kcPrev"): d["kcPrev"] = prev_of(q)
    old = key_of(q)
    if mode in ("key", "both") and L and old != L: d["correct"] = key_value(q, L)
    drop = bool(q.get("shortTrickSrc")) and bool(d.get("correct") or mode in ("sol", "both"))
    base = str(q["explanationPrev"]) if drop and q.get("explanationPrev") is not None else str(q.get("explanation") or "")
    if mode in ("sol", "both"):
        t = sol_text((it.get("j") or {}).get("hi" if lang == "hi" else "en"))
        if t: base = t
    else:
        if "correct" in d: base = relabel(base, old, L)
        n = named_letter(base)
        if n and L and n != L: base = relabel(base, n, L)
    if base != str(q.get("explanation") or ""): d["explanation"] = base
    if drop:
        for f in ("shortTrick", "shortTrickSrc", "explanationPrev", "shortTrickAt"): d[f] = DELETE
    d["keyCheck"] = kc_info(it, "fixed", mode=mode)
    return d

def writes_for(it, mode):
    q, tw = it["q"], it.get("twin")
    w = [(q["id"], fix_data(q, it, mode, "hi" if q.get("language") == "hi" else "en"))]
    if tw:
        j = it.get("j") or {}
        tm = ("sol" if j.get("hi") else None) if mode == "sol" else (("both" if j.get("hi") else "key") if mode == "both" else mode)
        if tm: w.append((tw["id"], fix_data(tw, it, tm, "hi")))
    if it["res"]["s"] == "twin": return w[1:] + [(q["id"], {"keyCheck": kc_info(it, "ok")})]
    return w

def mark(it, s):
    w = [(it["q"]["id"], {"keyCheck": kc_info(it, s)})]
    if it.get("twin"): w.append((it["twin"]["id"], {"keyCheck": kc_info(it, s)}))
    return w

def entry(cid, x, q, it, status, applied, judge, conf, why, work, new_en, new_hi, solve, sol):
    return {"chapter": cid, "paper": x.get("p", ""), "qNum": x.get("q"), "en": x.get("en"), "hi": x.get("hi"),
            "status": status, "applied": applied, "key": it["key"], "twinKey": it["twinKey"], "named": it["named"], "solve": solve, "sol": sol,
            "judge": judge, "conf": conf, "why": why, "work": work, "text": plain(q.get("text"), 600),
            "options": {k: plain(opt(q, k), 150) for k in "ABCD"}, "figure": is_fig(q), "imageUrl": q.get("imageUrl") or "",
            "solution": plain(q.get("explanation"), 1500), "newEn": new_en, "newHi": new_hi}

# ── one chapter ─────────────────────────────────────────────────────────────
def chapter(path, redo, seen, report):
    ch = json.load(open(path, encoding="utf-8")); cid = ch.get("chapter") or os.path.basename(path)[:-5]
    return check_unit(cid, f"Top Questions — chapter: {ch.get('name') or cid}", ch, None, redo, seen, report)

def check_unit(cid, title, ch, docs, redo, seen, report):
    pairs = []
    for s in ch.get("sets") or []:
        for x in s.get("qs") or []:
            k = x.get("en") or x.get("hi")
            with LOCK:
                if not k or k in seen: continue
                seen.add(k)
            pairs.append(x)
    if not pairs: return
    if docs is None: docs = get_docs([i for x in pairs for i in (x.get("en"), x.get("hi"))])
    items = []
    for x in pairs:
        q = docs.get(x.get("en")) or docs.get(x.get("hi"))
        if not q: continue
        tw = docs.get(x.get("hi")) if q["id"] == x.get("en") else None
        it = {"q": q, "twin": tw, "x": x, "key": key_of(q), "twinKey": key_of(tw) if tw else "", "named": named_letter(q.get("explanation"))}
        kc = q.get("keyCheck") or {}
        if kc.get("s") and not redo:
            if kc["s"] != "ok":   # checked earlier: keep it in the report
                with LOCK:
                    report.append(entry(cid, x, q, it, kc["s"], kc.get("mode", "") if kc["s"] == "fixed" else "", kc.get("judge", ""), "", kc.get("why", ""), "",
                                        kc.get("newEn", ""), kc.get("newHi", ""), kc.get("solve", ""), kc.get("sol", "")))
            continue
        if not it["key"]: continue
        items.append(it)
    if not items: return
    head = title + "\n\n"
    for k in range(0, len(items), CHUNK):
        part = items[k:k + CHUNK]
        for _ in range(2):
            if not part: break
            by = {int(o["i"]): o for o in parse_arr(ask(M1, SYSTEM_SOLVE, part, head, False, 6000)) if isinstance(o, dict) and str(o.get("i", "")).isdigit()}
            miss = []
            for i, it in enumerate(part, 1):
                o = by.get(i)
                if not o: miss.append(it); continue
                sv = str(o.get("solve") or "").strip().upper()
                it["solve"] = "X" if sv == "X" else LET(sv); it["conf"] = str(o.get("conf") or "")
                so = str(o.get("sol") or "").strip().upper(); it["sol"] = "NONE" if so == "NONE" else LET(so); it["done1"] = True
            part = miss
    flagged = [it for it in items if it.get("done1") and needs_judge(it)]
    for it in flagged: it["flag"] = needs_judge(it)
    for k in range(0, len(flagged), JCHUNK):
        part = flagged[k:k + JCHUNK]
        by = {int(o["i"]): o for o in parse_arr(ask(M2, SYSTEM_JUDGE, part, head, True, 9000)) if isinstance(o, dict) and str(o.get("i", "")).isdigit()}
        for i, it in enumerate(part, 1): it["j"] = by.get(i)
    writes, n = [], {"ok": 0, "fixed": 0, "review": 0}
    for it in items:
        if not it.get("done1") or (it.get("flag") and not it.get("j")): continue
        it["res"] = r = decide(it); s = r["s"]
        if s == "ok": writes += mark(it, "ok"); n["ok"] += 1; continue
        high = str((it.get("j") or {}).get("conf") or "").lower() == "high"
        mode = ""
        if high and s in ("keywrong", "twin"): mode = "key"
        elif high and s == "label": mode = "label"
        elif high and s in ("solwrong", "keysol") and (it["j"].get("en")): mode = "sol" if s == "solwrong" else "both"
        if mode: writes += writes_for(it, mode); n["fixed"] += 1
        else: writes += mark(it, s); n["review"] += 1
        j = it.get("j") or {}
        with LOCK:
            report.append(entry(cid, it["x"], it["q"], it, "fixed" if mode else s, mode, r.get("correct", ""), j.get("conf", ""), r.get("why", ""), j.get("w", ""),
                                j.get("en", ""), j.get("hi", ""), it.get("solve"), it.get("sol")))
    if writes: commit(writes)
    log(f"{cid}: {len(items)} checked, {len(flagged)} second check, {n['fixed']} fixed, {n['review']} to review · ${SPEND['usd']:.2f}")

def pyq_units(prefix):
    """every question whose paperId starts with prefix (e.g. ssc-cgl_2026), one unit per paper, EN + HI paired by qNum"""
    q = {"structuredQuery": {"from": [{"collectionId": "questions"}], "where": {"compositeFilter": {"op": "AND", "filters": [
        {"fieldFilter": {"field": {"fieldPath": "paperId"}, "op": "GREATER_THAN_OR_EQUAL", "value": {"stringValue": prefix}}},
        {"fieldFilter": {"field": {"fieldPath": "paperId"}, "op": "LESS_THAN", "value": {"stringValue": prefix + "\uf8ff"}}}]}}}}
    rows = fs("POST", f"{FS}:runQuery", q)
    docs = {}
    for r in rows:
        d = r.get("document")
        if d:
            did = d["name"].rsplit("/", 1)[-1]; docs[did] = {k: dec(v) for k, v in (d.get("fields") or {}).items()} | {"id": did}
    papers = {}
    for did, d in docs.items():
        pid = str(d.get("paperId") or ""); base = re.sub(r"([_\-])(hi|en|hindi|english)$", "", pid, flags=re.I)
        lang = "hi" if (d.get("language") == "hi" or re.search(r"[_\-](hi|hindi)$", pid)) else "en"
        papers.setdefault(base, {}).setdefault(int(d.get("qNum") or 0), {})[lang] = did
    units = []
    for base, qs in sorted(papers.items()):
        m = re.search(r"(\d{4}-\d{2}-\d{2})", base); sh = re.search(r"shift-(\d+)", base); t2 = "tier2" in base
        label = f"{base.split('_')[0].upper().replace('-', ' ')} {base.split('_')[1]} · {'Tier II' if t2 else 'Tier I'} · {m.group(1) if m else ''} · Shift {sh.group(1) if sh else ''}"
        pairs = [{"en": v.get("en") or "", "hi": v.get("hi") or "", "p": label, "q": n} for n, v in sorted(qs.items())]
        units.append((base, label, {"sets": [{"qs": pairs}]}))
    log(f"{prefix}: {len(docs)} question docs in {len(units)} papers")
    return units, docs

def save_report(report, done, total):
    old = []
    if os.path.exists(REPORT):
        try: old = json.load(open(REPORT, encoding="utf-8")).get("items", [])
        except Exception: old = []
    ids = {r["en"] or r["hi"] for r in report}
    items = [r for r in old if (r.get("en") or r.get("hi")) not in ids] + report
    cnt = {}
    for r in items: k = r["status"] + (":" + r["applied"] if r["applied"] else ""); cnt[k] = cnt.get(k, 0) + 1
    json.dump({"built": NOW(), "chapters": f"{done}/{total}", "spentUsd": round(SPEND["usd"], 2), "counts": cnt, "items": items},
              open(REPORT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ── hand decisions ──────────────────────────────────────────────────────────
def apply_decisions(path):
    """[{"en": id, "hi": id, "action": "key"|"label"|"sol"|"both"|"ok", "correct": "C", "en_sol": "...", "hi_sol": "...", "why": "..."}]"""
    dec_ = json.load(open(path, encoding="utf-8")); dec_ = dec_.get("decisions", dec_) if isinstance(dec_, dict) else dec_
    todo = [d for d in dec_ if not d.get("done")]
    docs = get_docs([i for d in todo for i in (d.get("en"), d.get("hi"))]); writes = []
    for d in todo:
        q = docs.get(d.get("en")) or docs.get(d.get("hi"))
        if not q: log("missing", d.get("en")); continue
        tw = docs.get(d.get("hi")) if q["id"] == d.get("en") else None
        kc = q.get("keyCheck") or {}
        it = {"q": q, "twin": tw, "key": key_of(q), "solve": kc.get("solve"), "sol": kc.get("sol"),
              "j": {"correct": d.get("correct", ""), "en": d.get("en_sol", ""), "hi": d.get("hi_sol", ""), "conf": "high"},
              "res": {"s": "fixed", "correct": LET(d.get("correct")), "why": d.get("why", "checked by hand")}}
        if d["action"] == "ok": writes += mark(it, "ok")
        else:
            writes += writes_for(it, d["action"])
        d["done"] = NOW()
    if writes: commit(writes)
    json.dump({"decisions": dec_}, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    log(f"applied {len(todo)} hand decisions ({len(writes)} doc writes)")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--redo", action="store_true"); ap.add_argument("--apply"); ap.add_argument("--only")
    ap.add_argument("--pyq", help="check whole PYQ papers whose paperId starts with this, e.g. ssc-cgl_2026")
    a = ap.parse_args()
    if a.apply: return apply_decisions(a.apply)
    if not os.environ.get("ANTHROPIC_API_KEY"): raise SystemExit("ANTHROPIC_API_KEY secret is missing")
    global REPORT
    if a.pyq:
        REPORT = os.path.join(ROOT, "top-questions", f"keycheck-report-{a.pyq}.json")
        units, docs = pyq_units(a.pyq); seen, report, done = set(), [], 0; t0 = time.time()
        with cf.ThreadPoolExecutor(WORKERS) as pool:
            futs = {pool.submit(check_unit, b, f"Previous year paper — {lab}", ch, docs, a.redo, seen, report): b for b, lab, ch in units}
            for fu in cf.as_completed(futs):
                done += 1
                try: fu.result()
                except Budget: log(f"{futs[fu]}: budget reached, left for the next run")
                except Exception as e: log(f"{futs[fu]}: FAILED {e}")
                if done % 10 == 0: save_report(report, done, len(units))
        save_report(report, done, len(units)); log(f"done: {SPEND['calls']} calls, about ${SPEND['usd']:.2f}, {int(time.time() - t0)} s")
        return
    files = sorted(glob.glob(os.path.join(TOP, "*.json")))
    if a.only: files = [f for f in files if re.search(a.only, os.path.basename(f))]
    seen, report, done = set(), [], 0
    t0 = time.time()
    with cf.ThreadPoolExecutor(WORKERS) as pool:
        futs = {pool.submit(chapter, f, a.redo, seen, report): f for f in files}
        for fu in cf.as_completed(futs):
            done += 1
            try: fu.result()
            except Budget: log(f"{os.path.basename(futs[fu])}: budget reached, left for the next run")
            except Exception as e: log(f"{os.path.basename(futs[fu])}: FAILED {e}")
            if done % 10 == 0: save_report(report, done, len(files))
    save_report(report, done, len(files))
    log(f"done: {SPEND['calls']} calls, about ${SPEND['usd']:.2f}, {int(time.time() - t0)} s")

if __name__ == "__main__":
    main()
