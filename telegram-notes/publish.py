"""TSSC-TGNOTES-V1: puts the website notes pages live for every chapter whose Telegram day has come.

Run by .github/workflows/telegram-notes.yml before the 6 PM post (the workflow commits the result).
  python3 telegram-notes/publish.py          -> every scheduled chapter dated today (IST) or earlier
  TG_SLUG=<slug> python3 telegram-notes/publish.py   -> just that chapter
Safe to run again: pages are rebuilt the same way, hub/sitemap entries are not duplicated.
"""
import os, sys, json, glob, importlib, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "src"))
import webpages as notes_site  # noqa: E402  (telegram-notes/src/webpages.py)

def chapters():
    out = {}
    for m in sorted(glob.glob(os.path.join(HERE, "src", "chapters", "c*.py"))):
        ch = importlib.import_module("chapters." + os.path.splitext(os.path.basename(m))[0]).CHAPTER
        out[ch["slug"]] = ch
    return out

def main():
    today = str((datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=5, minutes=30)).date())
    days = json.load(open(os.path.join(HERE, "schedule.json"), encoding="utf-8"))["days"]
    only = os.environ.get("TG_SLUG", "").strip()
    chs = chapters()
    for d in days:
        if (only and d["slug"] != only) or (not only and d["date"] > today):
            continue
        notes_site.publish(ROOT, chs[d["slug"]], d["date"])
        print("published", d["slug"])

if __name__ == "__main__":
    main()
