#!/usr/bin/env python3
"""
TSSC-MERIT390-V1 — put saved SSC CGL Tier II (Paper I) scores on the 390-mark merit basis.

SSC ranks Tier II Paper I on Maths + Reasoning + English + General Awareness (390 marks); the Computer
module is qualifying only. The test pages save scores that way from 2026-12-01. This one-time job converts
what was saved before:

  attempts/{id}                      marks, maxMarks, percentage  (+ computerMarks, computerMax, meritV)
  leaderboards/{paper}/scores/{uid}  marks, maxMarks, accuracy    (+ computerMarks, computerMax, meritV)
  qstats/{paper}.top.m               the best attempt's marks, without its Computer answers

Only full Paper I attempts of SSC CGL Tier II that carry a Computer subject are touched (regular mocks,
previous-year papers, All India Challenge), or of SSC CHSL Tier II with --exam ssc-chsl. Paper II / III, subject-wise and chapter tests are left
alone. Every converted document gets meritV = 1, so the job can be run again safely.

  python scripts/merit390_migrate.py            # dry run: report only
  python scripts/merit390_migrate.py --apply    # write
  python scripts/merit390_migrate.py --exam ssc-chsl [--apply]      # TSSC-CHSLT2-V1: SSC CHSL Tier II, 405 -> 360 marks

Needs the secret FIREBASE_SERVICE_ACCOUNT (Firebase service-account JSON key).
"""
import argparse, json, os, re, sys
from collections import defaultdict

COMP = re.compile(r"comput|कंप्यूटर", re.I)
LANG = re.compile(r"([_\-])(hi|en|hindi|english)$", re.I)
T2   = re.compile(r"tier2|tier-2|tier_2", re.I)
EXAM, NAME, MERIT, COMP_MAX = "ssc-cgl", "SSC CGL", 390, 60      # set in main() by --exam


def r1(x):
    return round(float(x) + 1e-9, 1)


def num(v, d=0.0):
    try:
        return float(v)
    except Exception:
        return d


def comp_key(d):
    """The Computer key of a subject map, or None. Needs at least one other subject beside it."""
    if not isinstance(d, dict) or len(d) < 2:
        return None
    for k in d:
        if COMP.search(str(k)):
            return k
    return None


def lb_key(a):
    return LANG.sub("", str(a.get("paperId") or a.get("mockId") or "").strip())


def is_full_cgl_t2(a):
    if a.get("exam") != EXAM:
        return False
    if not (a.get("tier") == "tier2" or T2.search(str(a.get("paperId") or "") + str(a.get("mockId") or ""))):
        return False
    if a.get("testKind") in ("mock-subject", "pyq-subject") or a.get("type") in ("chapterwise", "pyq-chapter"):
        return False
    return True


def split_attempt(a):
    """(computer marks, computer max) of a full attempt from its saved subject data, or None."""
    st = a.get("subjectStats") if isinstance(a.get("subjectStats"), dict) else {}
    sm = a.get("subjectMarks") if isinstance(a.get("subjectMarks"), dict) else {}
    k = comp_key(st) or comp_key(sm)
    if not k:
        return None
    s = st.get(k) if isinstance(st.get(k), dict) else {}
    cc, cw, ck = int(num(s.get("correct"))), int(num(s.get("wrong"))), int(num(s.get("skip")))
    cq = cc + cw + ck
    cm = num(sm[k]) if k in sm else (cc * 3 - cw)
    return r1(cm), (cq * 3 if cq else COMP_MAX)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--exam", choices=["ssc-cgl", "ssc-chsl"], default="ssc-cgl")
    args = ap.parse_args()
    global EXAM, NAME, MERIT, COMP_MAX
    if args.exam == "ssc-chsl":
        EXAM, NAME, MERIT, COMP_MAX = "ssc-chsl", "SSC CHSL", 360, 45

    key = os.environ.get("FIREBASE_SERVICE_ACCOUNT", "").strip()
    if not key:
        sys.exit("FIREBASE_SERVICE_ACCOUNT is not set")
    from google.cloud import firestore
    from google.oauth2 import service_account
    info = json.loads(key)
    db = firestore.Client(project=info["project_id"],
                          credentials=service_account.Credentials.from_service_account_info(info))

    out = []
    def say(s=""):
        print(s, flush=True)
        out.append(s)

    say(f"## {NAME} Tier II — scores to the {MERIT}-mark basis ({'APPLIED' if args.apply else 'dry run, nothing written'})")

    # ---------- 1. attempts ----------
    todo, boards = [], set()
    seen = skipped_nosubj = already = 0
    best = defaultdict(list)          # (uid, board) -> [(marks incl. Computer, computer marks, computer max)]
    for snap in db.collection("attempts").where("exam", "==", EXAM).stream():
        a = snap.to_dict() or {}
        if not is_full_cgl_t2(a):
            continue
        sp = split_attempt(a)
        if not sp:
            if a.get("tier") == "tier2" and not a.get("meritV") and len(a.get("subjectStats") or {}) == 0:
                skipped_nosubj += 1
            continue
        if a.get("marks") in (None, ""):
            continue
        seen += 1
        cm, cmax = sp
        k = lb_key(a)
        if k:
            boards.add(k)
        if a.get("meritV"):
            already += 1
            if k and a.get("uid"):
                best[(a["uid"], k)].append((r1(num(a["marks"]) + cm), cm, cmax))
            continue
        total = int(num(a.get("total")))
        max0 = num(a.get("maxMarks")) or total * 3
        if max0 - cmax <= 0:
            continue
        m_old = num(a["marks"])
        m_new, max_new = r1(m_old - cm), int(max0 - cmax)
        if k and a.get("uid"):
            best[(a["uid"], k)].append((r1(m_old), cm, cmax))
        todo.append((snap.reference, {"marks": m_new, "maxMarks": max_new, "percentage": r1(m_new / max_new * 100),
                                      "computerMarks": cm, "computerMax": cmax, "meritV": 1}, m_old, k))
    say(f"- Attempts (full Paper I with a Computer part): **{seen}** found, {already} already converted, **{len(todo)}** to convert"
        + (f", {skipped_nosubj} old ones without subject data left as they are" if skipped_nosubj else ""))
    for ref, upd, m_old, k in todo[:8]:
        say(f"    - `{k}`: {m_old} / {upd['maxMarks'] + upd['computerMax']}  ->  **{upd['marks']} / {upd['maxMarks']}**  (Computer {upd['computerMarks']} / {upd['computerMax']})")

    # ---------- 2. leaderboards ----------
    if EXAM == "ssc-cgl":
        for n in range(1, 13):
            boards.add(f"ssc-cgl_aic_mock{n}")
    else:
        for n in range(1, 41):
            boards.add(f"ssc-chsl_tier2_mock{n}")
    variants = set()
    for b in boards:
        variants.update([b, b + "_en", b + "_hi"])
    rows_todo, rows_seen, rows_done, rows_stuck = [], 0, 0, 0
    for b in sorted(variants):
        if "__" in b:
            continue
        base = LANG.sub("", b)
        for snap in db.collection("leaderboards").document(b).collection("scores").stream():
            r = snap.to_dict() or {}
            rows_seen += 1
            if r.get("meritV"):
                rows_done += 1
                continue
            sm = r.get("subjectMarks") if isinstance(r.get("subjectMarks"), dict) else {}
            ck = comp_key(sm)
            m_old = num(r.get("marks"))
            cm = cmax = None
            if ck:
                cm, cmax = r1(num(sm[ck])), COMP_MAX
            for (om, c, cx) in best.get((snap.id, base), []):      # the attempt this row came from knows the real split
                if abs(om - m_old) < 0.06:
                    if cm is None:
                        cm = c
                    cmax = cx
                    break
            if cm is None:
                rows_stuck += 1
                continue
            mx = num(r.get("maxMarks"))
            upd = {"marks": r1(m_old - cm), "computerMarks": cm, "computerMax": cmax, "meritV": 1}
            if mx > cmax:
                upd["maxMarks"] = int(mx - cmax)
                upd["accuracy"] = r1(upd["marks"] / upd["maxMarks"] * 100)
            rows_todo.append((snap.reference, upd, m_old, b, r.get("name", "")))
    say(f"- Leaderboard rows on {len([v for v in variants if '__' not in v])} possible boards: **{rows_seen}** found, {rows_done} already converted, "
        f"**{len(rows_todo)}** to convert" + (f", {rows_stuck} without any subject data left as they are" if rows_stuck else ""))
    for ref, upd, m_old, b, nm in rows_todo[:8]:
        say(f"    - `{b}`: {m_old}  ->  **{upd['marks']}**  (Computer {upd['computerMarks']})")

    # ---------- 3. topper record of each paper ----------
    top_todo = []
    for b in sorted(boards):
        if "__" in b:
            continue
        snap = db.collection("qstats").document(b).get()
        if not snap.exists:
            continue
        top = (snap.to_dict() or {}).get("top")
        if not isinstance(top, dict) or top.get("meritV") or not isinstance(top.get("q"), dict):
            continue
        comp_q = set()
        for field in ("mockId", "paperId"):
            for qs in db.collection("questions").where(field, "==", b + "_en").stream():
                q = qs.to_dict() or {}
                if COMP.search(str(q.get("subject") or q.get("section") or "")):
                    try:
                        comp_q.add(int(q.get("qNum")))
                    except Exception:
                        pass
            if comp_q:
                break
        if not comp_q:
            continue
        m = 0.0
        for qk, v in top["q"].items():
            try:
                qn = int(str(qk).lstrip("q"))
            except Exception:
                continue
            if qn in comp_q:
                continue
            c = str(v)[:1]
            m += 3 if c == "c" else (-1 if c == "w" else 0)
        top_todo.append((snap.reference, r1(m), num(top.get("m")), b))
    say(f"- Topper records: **{len(top_todo)}** to convert")
    for ref, m, m_old, b in top_todo[:5]:
        say(f"    - `{b}`: {m_old}  ->  **{m}**")

    # ---------- write ----------
    if args.apply:
        n = 0
        batch = db.batch()
        def flush():
            nonlocal batch, n
            if n:
                batch.commit()
            batch, n = db.batch(), 0
        for ref, upd, *_ in todo + rows_todo:
            batch.update(ref, upd)
            n += 1
            if n >= 400:
                flush()
        for ref, m, *_ in top_todo:
            batch.update(ref, {"top.m": m, "top.meritV": 1})
            n += 1
            if n >= 400:
                flush()
        flush()
        say(f"\n**Written:** {len(todo)} attempts, {len(rows_todo)} leaderboard rows, {len(top_todo)} topper records.")
    else:
        say("\nNothing was written. Run again with *apply* ticked to convert.")

    sm = os.environ.get("GITHUB_STEP_SUMMARY")
    if sm:
        with open(sm, "a", encoding="utf-8") as f:
            f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
