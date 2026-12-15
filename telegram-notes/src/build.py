"""Build the daily notes PDFs and schedule.json from chapters/*.py.

Run from telegram-notes/src:  python3 build.py [slug ...]
PDFs go to telegram-notes/pdf/<slug>-en.pdf and <slug>-hi.pdf.
"""
import sys, os, json, importlib, glob
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lib import render_pdfs

ROOT = os.path.dirname(HERE)
PDF = os.path.join(ROOT, "pdf")

def load_all():
    mods = sorted(glob.glob(os.path.join(HERE, "chapters", "c*.py")))
    out = []
    for m in mods:
        name = os.path.splitext(os.path.basename(m))[0]
        out.append(importlib.import_module("chapters." + name).CHAPTER)
    return out

def main():
    chs = load_all()
    want = set(sys.argv[1:])
    todo = [c for c in chs if not want or c["slug"] in want]
    html_dir = os.environ.get("HTML_DIR")
    render_pdfs(todo, PDF, html_dir)
    # schedule metadata (everything except the long HTML bodies)
    sched_path = os.path.join(ROOT, "schedule.json")
    sched = json.load(open(sched_path)) if os.path.exists(sched_path) else {"days": []}
    meta = {c["slug"]: {k: c[k] for k in ("slug", "subject", "title", "test", "notes", "caption", "quiz")} for c in chs}
    for d in sched["days"]:
        if d["slug"] in meta:
            d.update(meta[d["slug"]])
    json.dump(sched, open(sched_path, "w"), ensure_ascii=False, indent=1)
    print("built", [c["slug"] for c in todo])

if __name__ == "__main__":
    main()
