"""TSSC-TGNOTES-V1: posts the daily Tricky Notes PDFs and the next-morning quiz to Telegram.

Run by .github/workflows/telegram-notes.yml.
  python3 telegram-notes/post.py notes   -> today's (IST) English + Hindi PDFs with a caption
  python3 telegram-notes/post.py quiz    -> 3 quiz polls on yesterday's (IST) chapter
Env: TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID (without them it only prints), DRY_RUN=true,
     TG_SLUG=<slug> to post a chosen chapter instead of the scheduled one.
"""
import json, os, sys, uuid, urllib.request, urllib.error, datetime, html

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://trickyssc.com/"
SUBJ = {"quant": "Quant", "reasoning": "Reasoning", "english": "English", "gk": "GK", "computer": "Computer"}

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
CHAT = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
DRY = os.environ.get("DRY_RUN", "").lower() == "true" or not (TOKEN and CHAT)


def ist_today():
    return (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=5, minutes=30)).date()


PF = os.path.join(HERE, "posted.json")  # TSSC-TGNOTES-V2: what went out, so a late or second run never skips or repeats


def sent(kind):
    return set(json.load(open(PF, encoding="utf-8")).get(kind, []))


def mark(kind, slug):
    s = json.load(open(PF, encoding="utf-8"))
    if slug not in s.setdefault(kind, []):
        s[kind].append(slug)
    json.dump(s, open(PF, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def pick(kind):
    """The chapter to send: today's notes / yesterday's quiz, or the day before that if it never went out."""
    sched = json.load(open(os.path.join(HERE, "schedule.json"), encoding="utf-8"))["days"]
    slug = os.environ.get("TG_SLUG", "").strip()
    if slug:
        return next((d for d in sched if d["slug"] == slug), None)
    last = ist_today() - datetime.timedelta(days=1 if kind == "quiz" else 0)
    days = [str(last - datetime.timedelta(days=1)), str(last)]
    done = sent(kind)
    if kind == "quiz":  # only chapters whose notes went out
        done |= {d["slug"] for d in sched if d["slug"] not in sent("notes")}
    return next((d for d in sched if d["date"] in days and d["slug"] not in done), None)


def api(method, fields=None, files=None):
    url = f"https://api.telegram.org/bot{TOKEN}/{method}"
    if files:
        b = uuid.uuid4().hex
        body = b""
        for k, v in (fields or {}).items():
            body += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
        for k, (name, data) in files.items():
            body += (f'--{b}\r\nContent-Disposition: form-data; name="{k}"; filename="{name}"\r\n'
                     f'Content-Type: application/pdf\r\n\r\n').encode() + data + b"\r\n"
        body += f"--{b}--\r\n".encode()
        req = urllib.request.Request(url, data=body, headers={"Content-Type": f"multipart/form-data; boundary={b}"})
    else:
        req = urllib.request.Request(url, data=json.dumps(fields).encode(), headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            out = json.load(r)
    except urllib.error.HTTPError as e:
        out = json.loads(e.read() or b"{}")
    if not out.get("ok"):
        print("Telegram error:", out)
        sys.exit(1)
    return out


def caption(d):
    e = lambda t: html.escape(t, quote=False)
    lines = [f"📘 <b>Daily Tricky Notes · {SUBJ.get(d['subject'], '')}</b>",
             f"<b>{e(d['title']['en'])}</b>", e(d['title']['hi']), "", "⚡ <b>Key tricks</b>"]
    lines += [f"• {e(t)}" for t in d["caption"]["en"]]
    lines += ["", f"📝 Free chapter test: {SITE}{d['test']}"]
    if d.get("notes"):
        lines.append(f"📖 Full notes: {SITE}{d['notes']}")
    lines += ["", "English + हिंदी PDF 👇 · Quiz on this chapter tomorrow morning"]
    return "\n".join(lines)[:1024]


def post_notes():
    d = pick("notes")
    if not d:
        print("No notes left to post for", ist_today()); return
    files, media = {}, []
    for lang in ("en", "hi"):
        path = os.path.join(HERE, "pdf", f"{d['slug']}-{lang}.pdf")
        name = f"{d['slug']}-{'english' if lang == 'en' else 'hindi'}-tricky-ssc.pdf"
        files[lang] = (name, open(path, "rb").read())
        item = {"type": "document", "media": f"attach://{lang}"}
        if lang == "en":
            item.update(caption=caption(d), parse_mode="HTML")
        else:
            item.update(caption=f"हिंदी में: {d['title']['hi']}")
        media.append(item)
    print(caption(d)); print("files:", [f[0] for f in files.values()])
    if DRY:
        print("[dry run] nothing sent"); return
    api("sendMediaGroup", {"chat_id": CHAT, "media": json.dumps(media, ensure_ascii=False)}, files)
    mark("notes", d["slug"])
    print("Posted notes:", d["slug"])


def post_quiz():
    d = pick("quiz")
    if not d:
        print("No quiz left to post"); return
    intro = (f"🧠 <b>Quiz on yesterday's notes:</b> {html.escape(d['title']['en'])}\n"
             f"3 quick questions. Missed the PDF? Scroll up or practise: {SITE}{d['test']}")
    print(intro)
    if not DRY:
        api("sendMessage", {"chat_id": CHAT, "text": intro, "parse_mode": "HTML", "disable_web_page_preview": True})
    for i, q in enumerate(d["quiz"], 1):
        text = f"Q{i}. {q['q']['en']}\n{q['q']['hi']}"
        if len(text) > 300:
            text = f"Q{i}. {q['q']['en']}"[:300]
        poll = {"chat_id": CHAT, "question": text, "options": [o[:100] for o in q["o"]],
                "type": "quiz", "correct_option_id": q["a"], "is_anonymous": True,
                "explanation": q.get("e", "")[:200]}
        print(json.dumps(poll, ensure_ascii=False))
        if not DRY:
            api("sendPoll", poll)
    if DRY:
        print("[dry run] nothing sent"); return
    mark("quiz", d["slug"])
    print("Posted quiz:", d["slug"])


if __name__ == "__main__":
    mode = (sys.argv[1] if len(sys.argv) > 1 else "notes").strip()
    {"notes": post_notes, "quiz": post_quiz}.get(mode, post_notes)()
