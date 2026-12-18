"""TSSC-UPNOTES-TG-V1: posts one UP Police notes chapter a day (PDF) to the Telegram channel.

Run by .github/workflows/telegram-up-notes.yml. Takes the first chapter of queue.json that is not in posted.json,
so a late or missed run never skips a chapter, and never sends two chapters on one IST day.
Env: TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID (without them it only prints), DRY_RUN=true,
     UP_ID=<id> to send one chosen chapter now (any day).
"""
import os, sys, json, html, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import post  # telegram-notes/post.py: api(), CHAT, DRY, ist_today()

SITE = "https://trickyssc.com/"
EXAM = {"con": ("UP Police Constable", "up-police-constable"), "si": ("UP Police SI", "up-police-si"), "both": ("UP Police SI + Constable", "up-police-constable")}
QF, PF = os.path.join(HERE, "queue.json"), os.path.join(HERE, "posted.json")


def caption(d, no, total):
    e = lambda t: html.escape(t, quote=False)
    name, page = EXAM[d["exam"]]
    two = len(d["files"]) > 1
    lines = [f"📕 <b>{name} नोट्स · {no}/{total}</b>", f"<b>{e(d['title'])}</b>", f"{d['asked']} पूछे गए प्रश्न" + ("" if d["exam"] == "con" else ", पेपर की तारीख़ के साथ"), "",
             "⚡ <b>आज याद करें</b>"] + [f"• {e(x)}" for x in d["facts"]]
    lines += ["", f"📖 ऑनलाइन पढ़ें: {SITE}{d['web']}"]
    if d["exam"] == "both":
        lines.append(f"📝 मुफ़्त पेपर: SI {SITE}up-police-si-pyq.html · कांस्टेबल {SITE}up-police-constable-pyq.html")
    else:
        lines.append(f"📝 मुफ़्त पेपर: {SITE}{page}-pyq.html")
    lines += ["", ("हिंदी + English PDF 👆" if two else "PDF 👆") + (" · कल अगला अध्याय" if no < total else "")]
    return "\n".join(lines)


def main():
    q = json.load(open(QF, encoding="utf-8")); done = json.load(open(PF, encoding="utf-8"))
    today, one = str(post.ist_today()), os.environ.get("UP_ID", "").strip()
    sent = {x["id"] for x in done["posted"]}
    if one:
        d = next((x for x in q["queue"] if x["id"] == one), None)
        if not d:
            print("No such chapter:", one); sys.exit(1)
    else:
        if today < q["start"]:
            print("Starts on", q["start"]); return
        if any(x["date"] == today for x in done["posted"]):
            print("Already posted today"); return
        d = next((x for x in q["queue"] if x["id"] not in sent), None)
        if not d:
            print("Every chapter has been posted"); return
    no = q["queue"].index(d) + 1
    cap = caption(d, no, len(q["queue"]))
    assert len(html.unescape(cap)) <= 1024
    files = {f"f{i}": (n.replace("-HI.pdf", "-Hindi-TrickySSC.pdf").replace("-EN.pdf", "-English-TrickySSC.pdf"), open(os.path.join(HERE, "pdf", n), "rb").read()) for i, n in enumerate(d["files"])}
    print(cap); print("files:", [f[0] for f in files.values()])
    if post.DRY:
        print("[dry run] nothing sent"); return
    if len(files) == 1:
        post.api("sendDocument", {"chat_id": post.CHAT, "caption": cap, "parse_mode": "HTML"}, {"document": files["f0"]})
    else:  # the caption sits on the last file, so it shows under the whole group
        media = [{"type": "document", "media": f"attach://{k}"} for k in files]
        media[-1].update(caption=cap, parse_mode="HTML")
        post.api("sendMediaGroup", {"chat_id": post.CHAT, "media": json.dumps(media, ensure_ascii=False)}, files)
    done["posted"].append({"id": d["id"], "date": today})
    json.dump(done, open(PF, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("Posted:", d["id"])


if __name__ == "__main__":
    main()
