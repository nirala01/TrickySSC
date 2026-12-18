#!/usr/bin/env python3
"""
Replace imgbb figure links with figures taken from the papers' own figures docx
(TSSC-IMGBB-DOCX-V1).

A chat puts a batch in imgbb-fix/<batch>/:
  manifest.json  list of {doc, field, old, file, paper, qNum, lang}
                 doc   = questions/<doc> in Firestore
                 field = imageUrl | optionImages.A-D | solutionImage
                 old   = the imgbb link the field holds now
                 file  = picture in img/ that replaces it
  img/           the pictures, taken from the figures docx

  upload  puts every picture in Firebase Storage (question-images/imgbb-fix/...)
          and writes urls.json. If Storage refuses the service account, the
          pictures go to figs/imgbb-fix/ instead (https://trickyssc.com/figs/...).
  wait    (only after that fallback) waits until the figs are live
  write   swaps the links in Firestore: only a field that still holds the old
          imgbb link is changed, and only if the question was not edited meanwhile.

Needs the secret FIREBASE_SERVICE_ACCOUNT.
"""
import argparse, json, os, sys, time, uuid, urllib.parse
from pathlib import Path

import requests

PROJECT = "trickyssc-17bb3"
BUCKET  = "trickyssc-17bb3.firebasestorage.app"
FS      = f"https://firestore.googleapis.com/v1/projects/{PROJECT}/databases/(default)/documents"
SITE    = "https://trickyssc.com"
ROOT    = Path(__file__).resolve().parent.parent
MIME    = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg", "gif": "image/gif",
           "webp": "image/webp", "bmp": "image/bmp"}

_tok = {}
def token():
    if "v" in _tok and time.time() < _tok["exp"]:
        return _tok["v"]
    raw = os.environ.get("FIREBASE_SERVICE_ACCOUNT", "").strip()
    if not raw:
        sys.exit("FIREBASE_SERVICE_ACCOUNT secret is missing.")
    from google.oauth2 import service_account
    import google.auth.transport.requests as gtr
    c = service_account.Credentials.from_service_account_info(json.loads(raw), scopes=[
        "https://www.googleapis.com/auth/datastore",
        "https://www.googleapis.com/auth/devstorage.read_write"])
    c.refresh(gtr.Request())
    _tok.update(v=c.token, exp=time.time() + 3000)
    return c.token

def H(): return {"Authorization": "Bearer " + token()}

def summary(md):
    print(md, flush=True)
    p = os.environ.get("GITHUB_STEP_SUMMARY")
    if p:
        with open(p, "a", encoding="utf-8") as f: f.write(md + "\n")

def batches(only):
    for d in sorted((ROOT / "imgbb-fix").glob("*/manifest.json")):
        b = d.parent
        if only and b.name not in only: continue
        if (b / "result.json").exists() and not only: continue   # done before
        yield b


# ── upload ───────────────────────────────────────────────────────────────────
def put_storage(name, data, mime):
    tok = str(uuid.uuid4())
    meta = {"name": name, "contentType": mime, "cacheControl": "public, max-age=31536000",
            "metadata": {"firebaseStorageDownloadTokens": tok}}
    bnd = "tsscboundary" + uuid.uuid4().hex
    body = (f"--{bnd}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{json.dumps(meta)}\r\n"
            f"--{bnd}\r\nContent-Type: {mime}\r\n\r\n").encode() + data + f"\r\n--{bnd}--".encode()
    r = requests.post(f"https://storage.googleapis.com/upload/storage/v1/b/{BUCKET}/o?uploadType=multipart",
                      data=body, headers={**H(), "Content-Type": f"multipart/related; boundary={bnd}"}, timeout=120)
    if r.status_code in (401, 403):
        raise PermissionError(f"{r.status_code} {r.text[:300]}")
    r.raise_for_status()
    return f"https://firebasestorage.googleapis.com/v0/b/{BUCKET}/o/{urllib.parse.quote(name, safe='')}?alt=media&token={tok}"

def cmd_upload(a):
    fallback = False
    for b in batches(a.only):
        files = sorted({i["file"] for i in json.loads((b / "manifest.json").read_text())})
        urls = {}
        for f in files:
            data = (b / "img" / f).read_bytes()
            mime = MIME.get(f.rsplit(".", 1)[-1].lower(), "image/png")
            if not fallback:
                try:
                    urls[f] = put_storage(f"question-images/imgbb-fix/{b.name}/{f}", data, mime)
                    continue
                except PermissionError as e:
                    summary(f"- ⚠️ Firebase Storage refused the service account ({e}). "
                            "Using trickyssc.com/figs for this batch instead.")
                    fallback = True
            dst = ROOT / "figs" / "imgbb-fix" / b.name / f
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(data)
            urls[f] = f"{SITE}/figs/imgbb-fix/{b.name}/{f}"
        (b / "urls.json").write_text(json.dumps(urls, indent=1))
        where = "trickyssc.com/figs" if fallback else "Firebase Storage"
        summary(f"## {b.name}\n- {len(urls)} figures uploaded to {where}")
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as f: f.write(f"fallback={'true' if fallback else 'false'}\n")

def cmd_wait(a):
    probe = []
    for b in batches(a.only):
        u = json.loads((b / "urls.json").read_text())
        probe += [v for v in u.values() if v.startswith(SITE)][:2]
    end = time.time() + a.timeout
    while probe and time.time() < end:
        if all(requests.head(p, timeout=30).status_code == 200 for p in probe):
            print("live ✓"); return
        time.sleep(20)
    if probe: sys.exit("Figures did not go live in time — Firestore NOT changed. Run the workflow again.")


# ── write ────────────────────────────────────────────────────────────────────
def get_field(fields, path):
    v = {"mapValue": {"fields": fields}}
    for p in path.split("."):
        v = v.get("mapValue", {}).get("fields", {}).get(p)
        if v is None: return None
    return v.get("stringValue")

def cmd_write(a):
    for b in batches(a.only):
        items = json.loads((b / "manifest.json").read_text())
        urls = json.loads((b / "urls.json").read_text())
        by_doc = {}
        for i in items: by_doc.setdefault(i["doc"], []).append(i)
        done = skipped = failed = 0
        log = []
        for doc, its in by_doc.items():
            for attempt in range(3):
                r = requests.get(f"{FS}/questions/{doc}", headers=H(), timeout=60)
                if r.status_code == 404:
                    log.append(f"{doc}: question not found"); failed += len(its); break
                r.raise_for_status()
                d = r.json(); fields = d.get("fields", {})
                upd = {}
                for i in its:
                    cur = get_field(fields, i["field"])
                    if cur != i["old"]:
                        skipped += 1
                        log.append(f"{doc} {i['field']}: now holds {str(cur)[:80]!r} — left alone")
                        continue
                    upd[i["field"]] = urls[i["file"]]
                if not upd: break
                body = {"fields": {}}
                for path, val in upd.items():
                    if "." in path:
                        top, sub = path.split(".", 1)
                        body["fields"].setdefault(top, {"mapValue": {"fields": {}}})["mapValue"]["fields"][sub] = {"stringValue": val}
                    else:
                        body["fields"][path] = {"stringValue": val}
                body["fields"]["updatedAt"] = {"timestampValue": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
                mask = "&".join("updateMask.fieldPaths=" + urllib.parse.quote(p) for p in list(upd) + ["updatedAt"])
                pr = requests.patch(f"{FS}/questions/{doc}?{mask}&currentDocument.updateTime={urllib.parse.quote(d['updateTime'])}",
                                    json=body, headers=H(), timeout=60)
                if pr.status_code == 200:
                    done += len(upd); break
                if pr.status_code in (400, 409, 412) and "FAILED_PRECONDITION" in pr.text and attempt < 2:
                    time.sleep(2); continue          # edited between read and write — read again
                log.append(f"{doc}: write failed {pr.status_code} {pr.text[:200]}"); failed += len(upd); break
        res = {"replaced": done, "left_alone": skipped, "failed": failed, "questions": len(by_doc),
               "storage": "figs" if any(v.startswith(SITE) for v in urls.values()) else "firebase",
               "at": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()), "log": log}
        # result.json marks the batch done; after a failure write result-failed.json so it runs again
        (b / ("result-failed.json" if failed else "result.json")).write_text(json.dumps(res, indent=1, ensure_ascii=False))
        summary(f"- Firestore: **{done}** figure links replaced in {len(by_doc)} questions"
                + (f"; {skipped} left alone (no longer the imgbb link)" if skipped else "")
                + (f"; ⚠️ {failed} failed" if failed else ""))
        for l in log[:40]: summary(f"  - {l}")
        if failed: sys.exit(1)


# ── verify (read only) ───────────────────────────────────────────────────────
# Same check as admin-imgbb-fix.html: the docx question text (manifest "qtext") must match
# the question text in Firestore for every question that got a figure.
import re, unicodedata
STOP = set(("the of a an in is to and which that given select figure figures question questions following "
            "from option options below above are be by for it its as at or this will can if with what on then there their").split())
def toks(s):
    s = re.sub(r"\[IMG\][\s\S]*?\[/IMG\]", " ", str(s or ""), flags=re.I)
    s = re.sub(r"<[^>]*>", " ", s); s = re.sub(r"\[/?[A-Z]{1,6}\]", " ", s); s = re.sub(r"&[a-z]+;", " ", s, flags=re.I)
    s = unicodedata.normalize("NFC", s.lower())
    words, w = [], ""
    for ch in s:
        if unicodedata.category(ch)[0] in "LMN": w += ch
        else:
            if w: words.append(w)
            w = ""
    if w: words.append(w)
    return {x for x in words if (len(x) > 1 or any(c.isdigit() for c in x)) and x not in STOP}
def is_hindi(s):
    s = str(s); return sum('\u0900' <= c <= '\u097f' for c in s) > sum(c.isascii() and c.isalpha() for c in s)
def text_score(a, b):
    A, B = toks(a), toks(b); m = min(len(A), len(B))
    return None if not m else len(A & B) / m

def cmd_verify(a):
    for d in sorted((ROOT / "imgbb-fix").glob("*/manifest.json")):
        b = d.parent
        if a.only and b.name not in a.only: continue
        items = json.loads(d.read_text())
        qs = {}
        for i in items:
            if i.get("qtext"): qs.setdefault((i["doc"], i["qtext"]), i)
        rows, bad, none = [], 0, 0
        for (doc, qtext), i in qs.items():
            r = requests.get(f"{FS}/questions/{doc}", headers=H(), timeout=60)
            if r.status_code != 200:
                rows.append({"doc": doc, "q": i["qNum"], "paper": i["paper"], "score": None, "note": f"read {r.status_code}"}); none += 1; continue
            f = r.json().get("fields", {})
            txt = (f.get("text") or f.get("question") or {}).get("stringValue", "")
            if not txt or is_hindi(txt) != is_hindi(qtext):
                rows.append({"doc": doc, "q": i["qNum"], "paper": i["paper"], "lang": i["lang"], "score": None}); continue
            v = text_score(qtext, txt)
            ok = v is not None and v >= 0.5
            if not ok: bad += 1
            rows.append({"doc": doc, "q": i["qNum"], "paper": i["paper"], "lang": i["lang"], "score": None if v is None else round(v, 2),
                         "ok": ok, "firestore": txt[:160], "docx": qtext[:160]})
        checked = [r for r in rows if r.get("score") is not None]
        (b / "verify.json").write_text(json.dumps({"checked": len(checked), "mismatch": bad, "rows": rows}, indent=1, ensure_ascii=False))
        summary(f"## Verify {b.name}\n- {len(checked)} questions compared (English copies), **{bad} with different text**, "
                f"{len(rows) - len(checked)} Hindi copies not compared (docx is English)")
        lowest = sorted(checked, key=lambda r: r["score"])[:8]
        for r in lowest:
            summary(f"  - {r['paper']} Q{r['q']} {r['lang']}: {int(r['score'] * 100)}% — FS: {r['firestore'][:90]!r} | DOCX: {r['docx'][:90]!r}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["upload", "wait", "write", "verify"])
    ap.add_argument("--only", default="")
    ap.add_argument("--timeout", type=int, default=1200)
    a = ap.parse_args()
    a.only = {x.strip() for x in a.only.split(",") if x.strip()}
    {"upload": cmd_upload, "wait": cmd_wait, "write": cmd_write, "verify": cmd_verify}[a.cmd](a)

if __name__ == "__main__":
    main()
