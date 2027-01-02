"""Checks every file of the two series: python shorts/series/check.py"""
import glob, json, os, re
import sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import make_series as MS
H = os.path.dirname(os.path.abspath(__file__)); bad = []; seen = {}
for f in sorted(glob.glob(H + "/shabdavali/*.json")):
    d = json.load(open(f, encoding="utf-8")); n = os.path.basename(f)
    if d["id"] != "gd-shabd-" + n[:3] or len(d["terms"]) != 8: bad.append((n, "id or number of terms"))
    for t in d["terms"]:
        for k in (t["en"].lower(), t["hi"]):
            if k in seen: bad.append((n, "already used in " + seen[k], k))
            seen[k] = n
    q = d["quiz"]
    if len(set(q["opts"])) != 4 or not 0 <= q["ans"] <= 3: bad.append((n, "quiz"))
    w = re.findall(r"“(.*?)”", q["q"])[0]
    pair = [t for t in d["terms"] if w in (t["en"], t["hi"])]
    if not pair or q["opts"][q["ans"]] not in (pair[0]["en"], pair[0]["hi"]): bad.append((n, "quiz answer is not the pair of the term asked"))
for f in sorted(glob.glob(H + "/weekly/*.json")):
    d = json.load(open(f, encoding="utf-8")); n = os.path.basename(f)
    if d["id"] != "weekly-ca-" + n[:8]: bad.append((n, "id"))
    for a in d["items"]:
        if not all(a.get(k) for k in ("cat", "cat_hi", "head", "head_hi", "points", "points_hi")) or len(a["points"]) != len(a["points_hi"]): bad.append((n, "Hindi or English missing", a["head"]))
    for q in d["quiz"]:
        if len(q["opts"]) != 4 or len(q["opts_hi"]) != 4 or not (q.get("q_hi") and q.get("why_hi")): bad.append((n, "quiz"))
for f in glob.glob(H + "/*/*.json"):             # title and description within YouTube's limits
    d = json.load(open(f, encoding="utf-8"))
    try:
        MS.meta(d, "weekly" if "items" in d else "shabdavali", 0, os.path.join(tempfile.gettempdir(), "m.txt"))
    except AssertionError as e:
        bad.append((os.path.basename(f), str(e)))
print("errors:", bad or "none", "|", len(seen) // 2, "terms"); raise SystemExit(bool(bad))
