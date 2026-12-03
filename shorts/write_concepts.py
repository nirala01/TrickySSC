#!/usr/bin/env python3
"""TSSC-SHORTS-WRITER — writes the concept content for every chapter in shorts/syllabus.json.

For each chapter that has no shorts/concepts/<chapter_id>.json yet:
  1. WRITE: Claude writes each concept (rule lines, example, question, 4 options, answer, reason).
  2. CHECK: code checks every field (lengths, glyphs the video font has, 4 distinct options).
  3. VERIFY: a second, independent Claude call solves every question blind and reviews the rule.
     A concept whose blind answer differs, or whose rule is flagged wrong, is rewritten once
     and verified again. If it still fails it is dropped and listed in shorts/concepts/_review.json.
  4. SAVE: the chapter file is written and committed (the workflow pushes after each chapter).

Spend is tracked in shorts/concepts/_spend.json and the run stops before the budget cap.
Needs: ANTHROPIC_API_KEY in the environment. Uses only the Python standard library (+ fontTools
if installed, for the glyph check).
"""
import argparse, json, os, re, subprocess, sys, time, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
CDIR = os.path.join(HERE, "concepts")
MODEL = os.environ.get("SHORTS_MODEL", "claude-opus-5-5")
PRICE_IN, PRICE_OUT = 4.0 / 1e6, 20.0 / 1e6          # Claude Opus 5.5, USD per token
BUDGET = float(os.environ.get("SHORTS_BUDGET_USD", "90"))
CHUNK = 8                                            # concepts per writing call
SUBJECT_KEY = {"Quant": "Maths", "Reasoning": "Reasoning", "English": "English", "GK": "GK"}

LIMITS = {"title": 60, "line": 100, "example": 85, "q": 130, "opt": 30, "why": 110}

STYLE = """You write content for 40-second YouTube Shorts that teach SSC exam concepts (SSC CGL, CHSL, MTS, GD, RRB NTPC) to Indian students. Plain English that a Class 10 student understands. Every fact must be exactly right and match what SSC exams accept.

For EACH concept return a JSON object with these keys:
  "title":   the concept name, at most 60 characters (you may shorten the given name, keep its meaning)
  "lines":   2 or 3 short rule lines, each at most 100 characters. The core rule/fact/method, not fluff.
  "example": one worked example, at most 85 characters, starting directly with the example (no "Example:")
  "q":       one exam-style question testing this exact concept, at most 130 characters. Must be fully answerable from the text alone (no figures, no diagrams, no tables).
  "opts":    exactly 4 options, each at most 30 characters, all different, all plausible
  "ans":     index 0-3 of the single correct option. Vary the position across concepts.
  "why":     one-line reason or working for the answer, at most 110 characters

Rules:
- Use only plain text and these symbols when needed: + − × ÷ = ≠ ≤ ≥ < > ² ³ √ π ° % → ½ ¼ ¾ ∴ ' " ( ) [ ] / : ; , . ! ? and digits. Write powers above 3 as ^ (e.g. 2^5). No LaTeX, no markdown, no emoji.
- Exactly one option is correct. Double-check every calculation and fact before answering.
- For GK, use only stable, well-established facts that appear in SSC previous-year papers; never current affairs or anything likely to change.
- For figure-based reasoning topics, keep everything describable in words (letters, numbers, positions).
Return ONLY a JSON array of the concept objects, in the order given. No other text."""

VERIFY = """You are a strict SSC exam subject expert checking content before it goes public.
For each item below: solve the question yourself from scratch, then pick the option index (0-3) that is correct.
Also check that the rule lines, example and reason are factually correct and consistent with the answer.
Return ONLY a JSON array, one object per item, in order:
  {"n": <item number>, "pick": <0-3, or -1 if no option is correct or more than one is>, "rule_ok": true/false, "issue": "<short note if anything is wrong, else empty>"}"""


# ------------------------------------------------------------------ API
SPEND_FILE = os.path.join(CDIR, "_spend.json")


def load_spend():
    try:
        return json.load(open(SPEND_FILE))
    except Exception:
        return {"usd": 0.0, "input_tokens": 0, "output_tokens": 0, "calls": 0}


SPEND = load_spend()


def save_spend():
    json.dump(SPEND, open(SPEND_FILE, "w"), indent=1)


def call(system, user, max_tokens=16000, effort="high"):
    if SPEND["usd"] >= BUDGET:
        raise SystemExit(f"Budget cap reached (${SPEND['usd']:.2f} of ${BUDGET:.0f}). Stopping.")
    body = {"model": MODEL, "max_tokens": max_tokens, "system": system,
            "messages": [{"role": "user", "content": user}],
            "output_config": {"effort": effort}}
    for attempt in range(6):
        req = urllib.request.Request(
            "https://api.anthropic.com/v1/messages", data=json.dumps(body).encode(),
            headers={"x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01",
                     "content-type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=900) as r:
                res = json.load(r)
            break
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:500]
            if e.code == 400 and "output_config" in msg and "output_config" in body:
                body.pop("output_config")              # older API: drop effort and retry
                continue
            if e.code in (429, 500, 502, 503, 529) and attempt < 5:
                time.sleep(20 * (attempt + 1))
                continue
            raise SystemExit(f"API error {e.code}: {msg}")
        except (urllib.error.URLError, TimeoutError) as e:
            if attempt < 5:
                time.sleep(20 * (attempt + 1))
                continue
            raise SystemExit(f"Network error: {e}")
    u = res.get("usage", {})
    SPEND["input_tokens"] += u.get("input_tokens", 0)
    SPEND["output_tokens"] += u.get("output_tokens", 0)
    SPEND["calls"] += 1
    SPEND["usd"] = round(SPEND["input_tokens"] * PRICE_IN + SPEND["output_tokens"] * PRICE_OUT, 4)
    save_spend()
    text = "".join(b.get("text", "") for b in res.get("content", []) if b.get("type") == "text")
    return text


def parse_array(text):
    a, b = text.find("["), text.rfind("]")
    if a < 0 or b < 0:
        raise ValueError("no JSON array in reply")
    return json.loads(text[a:b + 1])


# ------------------------------------------------------------------ checks
try:
    from fontTools.ttLib import TTFont
    CMAP = set(TTFont(os.path.join(HERE, "fonts", "Inter-Bold.otf")).getBestCmap())
except Exception:
    CMAP = None


def field_problems(c):
    p = []
    for k in ("title", "lines", "example", "q", "opts", "ans", "why"):
        if k not in c:
            return [f"missing {k}"]
    if not isinstance(c["lines"], list) or not 2 <= len(c["lines"]) <= 3:
        p.append("lines must be 2-3 items")
    if not isinstance(c["opts"], list) or len(c["opts"]) != 4:
        p.append("need exactly 4 options")
    elif len({str(o).strip().lower() for o in c["opts"]}) != 4:
        p.append("options not distinct")
    if not isinstance(c["ans"], int) or not 0 <= c["ans"] <= 3:
        p.append("ans must be 0-3")
    if len(c["title"]) > LIMITS["title"] + 10: p.append("title too long")
    for ln in c.get("lines", []):
        if len(str(ln)) > LIMITS["line"] + 15: p.append("a rule line is too long")
    if len(c["example"]) > LIMITS["example"] + 15: p.append("example too long")
    if len(c["q"]) > LIMITS["q"] + 20: p.append("question too long")
    for o in c.get("opts", []):
        if len(str(o)) > LIMITS["opt"] + 6: p.append("an option is too long")
    if len(c["why"]) > LIMITS["why"] + 20: p.append("reason too long")
    if CMAP:
        txt = json.dumps([c["title"], c["lines"], c["example"], c["q"], c["opts"], c["why"]], ensure_ascii=False)
        bad = {ch for ch in txt if ord(ch) > 127 and ord(ch) not in CMAP}
        if bad: p.append("characters the video font lacks: " + "".join(sorted(bad)))
    return p


# ------------------------------------------------------------------ chapter
def write_chunk(subject, chapter, names, all_names, fix_notes=None):
    listing = "\n".join(f"{i + 1}. {n}" for i, n in enumerate(names))
    user = (f"Subject: {subject}\nChapter: {chapter}\n"
            f"Full concept list of this chapter (for context, so concepts don't overlap):\n"
            + "\n".join(f"- {n}" for n in all_names) +
            f"\n\nWrite these {len(names)} concepts now, in this order:\n{listing}")
    if fix_notes:
        user += "\n\nA checker rejected an earlier version. Fix these problems:\n" + fix_notes
    out = parse_array(call(STYLE, user))
    if len(out) != len(names):
        raise ValueError(f"expected {len(names)} concepts, got {len(out)}")
    return out


def verify(items):
    shown = []
    for i, c in enumerate(items):
        shown.append({"n": i + 1, "title": c["title"], "rule_lines": c["lines"], "example": c["example"],
                      "question": c["q"], "options": {str(k): o for k, o in enumerate(c["opts"])},
                      "reason_given": c["why"]})
    res = parse_array(call(VERIFY, json.dumps(shown, ensure_ascii=False, indent=1), max_tokens=16000))
    by = {r.get("n"): r for r in res}
    verdicts = []
    for i, c in enumerate(items):
        r = by.get(i + 1, {})
        ok = r.get("pick") == c["ans"] and r.get("rule_ok") is True
        verdicts.append((ok, r.get("issue") or f"blind answer {r.get('pick')} vs given {c['ans']}"))
    return verdicts


def do_chapter(subject, ch, review):
    names = ch["concepts"]
    final = [None] * len(names)
    for s in range(0, len(names), CHUNK):
        idx = list(range(s, min(s + CHUNK, len(names))))
        todo, notes = idx, {}
        for round_ in range(2):                       # write, then one rewrite of failures
            fix = "\n".join(f"- {names[i]}: {notes[i]}" for i in todo if i in notes) or None
            try:
                got = write_chunk(subject, ch["name"], [names[i] for i in todo], names, fix)
            except (ValueError, json.JSONDecodeError) as e:
                print(f"   write failed ({e}); retrying")
                got = write_chunk(subject, ch["name"], [names[i] for i in todo], names, fix)
            good_fields, failed = [], []
            for i, c in zip(todo, got):
                p = field_problems(c)
                if p:
                    notes[i] = "; ".join(p); failed.append(i)
                else:
                    c["opts"] = [str(o) for o in c["opts"]]
                    good_fields.append((i, c))
            if good_fields:
                for (i, c), (ok, issue) in zip(good_fields, verify([c for _, c in good_fields])):
                    if ok:
                        final[i] = c
                    else:
                        notes[i] = issue; failed.append(i)
            todo = sorted(failed)
            if not todo:
                break
        for i in todo:
            review.append({"chapter_id": ch["id"], "concept": names[i], "problem": notes.get(i, "")})
            print(f"   DROPPED: {names[i]} — {notes.get(i, '')}")
        print(f"   {ch['name']}: {sum(1 for x in final[:idx[-1] + 1] if x)}/{idx[-1] + 1} done · spend ${SPEND['usd']:.2f}")
    kept = [c for c in final if c]
    return {"chapter_id": ch["id"], "chapter": ch["name"], "sub": SUBJECT_KEY[subject],
            "practice": ch["practice"], "notes": ch.get("notes"), "concepts": kept}


def git_commit(msg, paths):
    subprocess.run(["git", "add"] + paths, check=True)
    if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode == 0:
        return
    subprocess.run(["git", "commit", "-q", "-m", msg], check=True)
    for k in range(4):
        if subprocess.run(["git", "pull", "-q", "--rebase", "origin", "main"]).returncode == 0 and \
           subprocess.run(["git", "push", "-q", "origin", "HEAD:main"]).returncode == 0:
            return
        time.sleep(10)
    raise SystemExit("git push failed")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-chapters", type=int, default=999)
    ap.add_argument("--subject", default="", help="Quant, Reasoning, English or GK (blank = all, interleaved)")
    ap.add_argument("--commit", action="store_true", help="git commit + push after each chapter")
    a = ap.parse_args()
    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise SystemExit("ANTHROPIC_API_KEY secret is missing: add it in repo Settings → Secrets and variables → Actions.")
    os.makedirs(CDIR, exist_ok=True)
    syl = json.load(open(os.path.join(HERE, "syllabus.json"), encoding="utf-8"))
    queues = [[(s["name"], c) for c in s["chapters"]] for s in syl["subjects"]
              if not a.subject or s["name"].lower() == a.subject.lower()]
    order = []                                         # interleave subjects: Q, R, E, G, Q, R, ...
    while any(queues):
        for q in queues:
            if q: order.append(q.pop(0))
    rpath = os.path.join(CDIR, "_review.json")
    review = json.load(open(rpath)) if os.path.exists(rpath) else []
    done = 0
    for subject, ch in order:
        path = os.path.join(CDIR, ch["id"] + ".json")
        if os.path.exists(path):
            continue
        if done >= a.max_chapters:
            break
        print(f"== {subject} · {ch['name']} ({len(ch['concepts'])} concepts)")
        out = do_chapter(subject, ch, review)
        json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        json.dump(review, open(rpath, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        done += 1
        if a.commit:
            git_commit(f"shorts: write {ch['id']} ({len(out['concepts'])} concepts, spend ${SPEND['usd']:.2f})",
                       [path, rpath, SPEND_FILE])
    left = sum(1 for _, c in [(s, c) for q in [[(s2["name"], c2) for c2 in s2["chapters"]] for s2 in syl["subjects"]] for s, c in q]
               if not os.path.exists(os.path.join(CDIR, c["id"] + ".json")))
    print(f"Run finished: {done} chapters written, {left} left. Total spend ${SPEND['usd']:.2f}")


# ------------------------------------------------------------------ tricks (TSSC-SHORTS-TRICKS)
TRICK_STYLE = """You write exam short tricks for SSC CGL students, for a 40-second YouTube Short that follows a concept video.
For EACH concept given, write 2 or 3 tricks a student can apply in the exam to solve that kind of question faster or avoid a common trap. Real, correct shortcuts used by SSC toppers, specific to the concept, not generic advice ("practise daily" is not a trick). No questions.

Each trick is a JSON object:
  "name": the trick in a few words, at most 50 characters
  "how":  how to apply it, at most 120 characters
  "eg":   a worked example applying it, at most 90 characters, starting directly with the example
Return ONLY a JSON array with one entry per concept, in order: {"n": <concept number>, "tricks": [ ...2 or 3 trick objects... ]}
Use only plain text and these symbols: + − × ÷ = ≠ ≤ ≥ < > ² ³ √ π ° % → ½ ¼ ¾ ∴ ' " ( ) [ ] / : ; , . ! ? and digits. Powers above 3 as ^ (2^5). No LaTeX, no markdown, no emoji. Double-check every example."""

TRICK_VERIFY = """You are a strict SSC exam expert checking short tricks before they go public.
For each trick, check that the method is correct in general (not just for the example), and that the example's working and result are exactly right.
Return ONLY a JSON array: {"n": <concept number>, "k": <trick number, 1-based>, "ok": true/false, "issue": "<short note if wrong, else empty>"}"""

TLIM = {"name": 50, "how": 120, "eg": 90}


def trick_problems(tr):
    p = []
    for k in ("name", "how", "eg"):
        if not isinstance(tr.get(k), str) or not tr[k].strip():
            return [f"missing {k}"]
        if len(tr[k]) > TLIM[k] + 15:
            p.append(f"{k} too long")
    if CMAP:
        bad = {ch for ch in tr["name"] + tr["how"] + tr["eg"] if ord(ch) > 127 and ord(ch) not in CMAP}
        if bad:
            p.append("characters the video font lacks: " + "".join(sorted(bad)))
    return p


def do_tricks(chfile, review):
    d = json.load(open(chfile, encoding="utf-8"))
    cons = d["concepts"]
    todo = [i for i, c in enumerate(cons) if "tricks" not in c]
    for s in range(0, len(todo), CHUNK):
        idx = todo[s:s + CHUNK]
        listing = [{"n": i + 1, "title": cons[i]["title"], "rule": cons[i]["lines"], "example": cons[i]["example"]}
                   for i in idx]
        user = f"Chapter: {d['chapter']}\nConcepts:\n" + json.dumps(listing, ensure_ascii=False, indent=1)
        try:
            out = parse_array(call(TRICK_STYLE, user))
        except (ValueError, json.JSONDecodeError):
            out = parse_array(call(TRICK_STYLE, user))
        got = {o.get("n"): o.get("tricks", []) for o in out if isinstance(o, dict)}
        cand = {}
        for i in idx:
            trs = [t for t in got.get(i + 1, []) if isinstance(t, dict) and not trick_problems(t)][:3]
            cand[i] = trs
        flat = [{"n": i + 1, "k": k + 1, "trick": t} for i in idx for k, t in enumerate(cand[i])]
        verdict = {}
        if flat:
            for r in parse_array(call(TRICK_VERIFY, json.dumps(flat, ensure_ascii=False, indent=1))):
                verdict[(r.get("n"), r.get("k"))] = (r.get("ok") is True, r.get("issue", ""))
        for i in idx:
            keep = []
            for k, t in enumerate(cand[i]):
                ok, issue = verdict.get((i + 1, k + 1), (False, "not verified"))
                if ok:
                    keep.append(t)
                else:
                    review.append({"chapter_id": d["chapter_id"], "concept": cons[i]["title"],
                                   "problem": f"trick dropped: {t.get('name')} — {issue}"})
            cons[i]["tricks"] = keep if len(keep) >= 2 else []
        json.dump(d, open(chfile, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"   {d['chapter']}: tricks for {min(s + CHUNK, len(todo))}/{len(todo)} · spend ${SPEND['usd']:.2f}")
    return d


def tricks_main(a):
    syl = json.load(open(os.path.join(HERE, "syllabus.json"), encoding="utf-8"))
    rpath = os.path.join(CDIR, "_review.json")
    review = json.load(open(rpath)) if os.path.exists(rpath) else []
    done = 0
    queues = [[c for c in s["chapters"]] for s in syl["subjects"] if s["name"] in ("Quant", "Reasoning", "English")]
    order = []
    while any(queues):
        for q in queues:
            if q: order.append(q.pop(0))
    for ch in order:
        f = os.path.join(CDIR, ch["id"] + ".json")
        if not os.path.exists(f):
            continue
        d = json.load(open(f, encoding="utf-8"))
        if all("tricks" in c for c in d["concepts"]):
            continue
        if done >= a.max_chapters:
            break
        print(f"== tricks · {d['chapter']}")
        do_tricks(f, review)
        json.dump(review, open(rpath, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        done += 1
        if a.commit:
            git_commit(f"shorts: tricks for {ch['id']} (spend ${SPEND['usd']:.2f})", [f, rpath, SPEND_FILE])
    print(f"Tricks run finished: {done} chapters. Total spend ${SPEND['usd']:.2f}")


if __name__ == "__main__":
    if "--tricks" in sys.argv:
        sys.argv.remove("--tricks")
        _ap = argparse.ArgumentParser()
        _ap.add_argument("--max-chapters", type=int, default=999)
        _ap.add_argument("--commit", action="store_true")
        _ap.add_argument("--subject", default="")
        _a = _ap.parse_args()
        if not os.environ.get("ANTHROPIC_API_KEY"):
            raise SystemExit("ANTHROPIC_API_KEY secret is missing.")
        tricks_main(_a)
    else:
        main()
