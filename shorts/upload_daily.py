#!/usr/bin/env python3
"""TSSC-SHORTS-UPLOAD — renders and schedules the day's 4 concept Shorts on YouTube.

Each day: the next unposted concept of Quant, Reasoning, English and GK (in syllabus order) is
rendered with make_shorts.py and uploaded to the Tricky SSC channel, scheduled for its time slot
(IST 8:05, 12:05, 16:05, 20:05), and added to its chapter playlist (created on first use).
What has been posted is kept in shorts/state.json, so nothing repeats.

    python shorts/upload_daily.py            # schedule today's 4
    python shorts/upload_daily.py --test     # upload ONE Short as private, to test the setup

Needs: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (GitHub secrets), ffmpeg, Pillow, numpy.
"""
import argparse, datetime as dt, json, os, subprocess, sys, urllib.parse, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state.json")
OUT = os.path.join(HERE, "out")
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
SNAP_PLAYLISTS = {}
SLOTS = {"Quant": (8, 5), "Reasoning": (12, 5), "English": (16, 5), "GK": (20, 5)}
# Quant, Reasoning, English alternate: concept one day, its tricks the next day, in the same slot.
TRICK_SLOTS = {"Quant": (8, 5), "Reasoning": (12, 5), "English": (16, 5)}
API = "https://www.googleapis.com/youtube/v3"


def load(p, default):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return default


def token():
    data = urllib.parse.urlencode({
        "client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"}).encode()
    try:
        with urllib.request.urlopen("https://oauth2.googleapis.com/token", data, timeout=60) as r:
            return json.load(r)["access_token"]
    except urllib.error.HTTPError as e:
        raise SystemExit("Google sign-in failed (check the YT_ secrets, or redo the refresh token): "
                         + e.read().decode(errors="replace")[:300])


def api(tok, method, url, body=None, headers=None, raw=None, tries=4):
    import time
    for k in range(tries):
        try:
            return _api(tok, method, url, body, headers, raw)
        except TransientError as e:
            if k == tries - 1:
                raise SystemExit(str(e))
            time.sleep(15 * (k + 1))


class TransientError(Exception):
    pass


def _api(tok, method, url, body=None, headers=None, raw=None):
    h = {"Authorization": f"Bearer {tok}"}
    h.update(headers or {})
    data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
    if body is not None:
        h["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, method=method, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            txt = r.read().decode() or "{}"
            return json.loads(txt), r.headers
    except urllib.error.HTTPError as e:
        msg = f"YouTube API error {e.code} on {url.split('?')[0]}: {e.read().decode(errors='replace')[:600]}"
        if e.code == 403 and ("quotaExceeded" in msg or "uploadLimitExceeded" in msg or "dailyLimit" in msg):
            raise QuotaStop(msg)
        if e.code in (409, 429, 500, 502, 503, 504):
            raise TransientError(msg)
        raise SystemExit(msg)


def parse_meta(path):
    t = open(path, encoding="utf-8").read()
    sec = {}
    for name in ("TITLE", "PLAYLIST", "DESCRIPTION", "TAGS"):
        a = t.find(name + ":\n")
        if a < 0:
            continue
        a += len(name) + 2
        nxt = [t.find(f"\n\n{n}:\n", a) for n in ("TITLE", "PLAYLIST", "DESCRIPTION", "TAGS")]
        nxt = [x for x in nxt if x > 0]
        sec[name] = t[a:min(nxt) if nxt else len(t)].strip()
    return sec


def next_items(state):
    syl = load(os.path.join(HERE, "syllabus.json"), {})
    items = []
    for s in syl["subjects"]:
        for ch in s["chapters"]:
            f = os.path.join(HERE, "concepts", ch["id"] + ".json")
            if not os.path.exists(f):
                break                                  # wait for the writer: keep chapter order
            cdata = load(f, {})
            pick = None
            for n in range(1, len(cdata.get("concepts", [])) + 1):
                vid = f"{ch['id']}-{n:02d}"
                if vid not in state["posted"]:
                    pick = (s["name"], ch, n, vid)
                    break
            if pick:
                items.append(pick)
                break
    return items


def trick_items(state):
    """For Quant, Reasoning, English: tricks of the earliest concept that went out on an EARLIER day."""
    syl = load(os.path.join(HERE, "syllabus.json"), {})
    today = dt.datetime.now(IST).date()
    subj_of = {c["id"]: s["name"] for s in syl["subjects"] for c in s["chapters"]}
    chap = {c["id"]: c for s in syl["subjects"] for c in s["chapters"]}
    picks = {}
    for vid, v in sorted(state["posted"].items(), key=lambda kv: kv[1]["publish"]):
        if vid.endswith("-trick") or any(vid.startswith(k) for k in SERIES):
            continue
        chid, n = vid.rsplit("-", 1)
        subject = subj_of.get(chid)
        if subject not in TRICK_SLOTS or subject in picks or (vid + "-trick") in state["posted"]:
            continue
        if dt.datetime.fromisoformat(v["publish"]).astimezone(IST).date() >= today:
            continue                                    # never on the same day as its concept
        cons = load(os.path.join(HERE, "concepts", chid + ".json"), {}).get("concepts", [])
        k = int(n) - 1
        if k >= len(cons) or "tricks" not in cons[k]:
            continue                                    # tricks not written yet: try again tomorrow
        if len(cons[k]["tricks"]) < 2:
            state["posted"][vid + "-trick"] = {"skipped": "fewer than 2 verified tricks", "publish": v["publish"],
                                               "telegram": "skipped", "title": ""}
            continue
        picks[subject] = (subject, chap[chid], int(n), vid + "-trick")
    return [picks[s] for s in ("Quant", "Reasoning", "English") if s in picks]


# TSSC-SERIES: two series that TAKE THE PLACE of a daily Short, so the count stays at 4 a day.
#   Mon, Wed, Fri: SSC GD shabdavali in the Reasoning slot (12:05 PM), next number of series/shabdavali/
#   Sunday:        weekly current affairs in the GK slot (8:05 PM), if series/weekly/<date>.json of the last 3 days is there
# The replaced lesson simply waits for the next free day. No file, or a file that does not render: the normal Short goes out.
SERIES = {
    "gd-shabd": {"slot": "Reasoning", "name": "SSC GD Hindi शब्दावली", "practice": "ssc-gd-pyq.html",
                 "desc": "SSC GD Hindi: police, court and office terms asked in the GD 2026 papers, 8 in each video."},
    "weekly-ca": {"slot": "GK", "name": "Weekly Current Affairs", "practice": "current-affairs-topic-wise.html",
                  "desc": "Top 10 current affairs of the week in English and Hindi, for SSC, Railway and UP Police exams."}}


def series_item(state, today):
    """(series key, json path, id) for today, or None."""
    import glob
    key = "weekly-ca" if today.weekday() == 6 else "gd-shabd" if today.weekday() in (0, 2, 4) else None
    if not key:
        return None
    folder = os.path.join(HERE, "series", "weekly" if key == "weekly-ca" else "shabdavali")
    for f in sorted(glob.glob(os.path.join(folder, "*.json"))):
        vid = load(f, {}).get("id", "")
        if not vid.startswith(key) or vid in state["posted"]:
            continue
        if key == "weekly-ca":
            age = (today - dt.datetime.strptime(vid[-8:], "%Y%m%d").date()).days
            if not 0 <= age <= 3:
                continue
        return key, f, vid
    return None


class QuotaStop(Exception):
    pass


def upload(tok, mp4, meta, publish_at, test):
    status = {"privacyStatus": "private", "selfDeclaredMadeForKids": False}
    if not test:
        if publish_at > dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=20):
            status["publishAt"] = publish_at.strftime("%Y-%m-%dT%H:%M:%SZ")
        else:
            status["privacyStatus"] = "public"         # slot already passed: publish now
    clean = lambda x: x.replace("<", "‹").replace(">", "›")      # YouTube rejects < and >
    tags, total = [], 0
    for t in meta.get("TAGS", "").split(","):
        t = clean(t).strip().replace('"', "")
        if t and len(t) <= 60 and total + len(t) + 3 <= 400:
            tags.append(t); total += len(t) + 3
    body = {"snippet": {"title": clean(meta["TITLE"])[:100], "description": clean(meta["DESCRIPTION"])[:4900],
                        "tags": tags, "categoryId": "27", "defaultLanguage": "en"},
            "status": status}
    size = os.path.getsize(mp4)
    _, hd = api(tok, "POST", "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
                body=body, headers={"X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)})
    res, _ = api(tok, "PUT", hd["Location"], raw=open(mp4, "rb").read(),
                 headers={"Content-Type": "video/mp4", "Content-Length": str(size)})
    return res["id"], res.get("status", {})


def channel_snapshot(tok):
    """Titles of existing playlists and of recent uploads (with privacy), to avoid duplicates."""
    pls, _ = api(tok, "GET", f"{API}/playlists?part=snippet&mine=true&maxResults=50")
    playlists = {p["snippet"]["title"]: p["id"] for p in pls.get("items", [])}
    ch, _ = api(tok, "GET", f"{API}/channels?part=contentDetails&mine=true")
    up = ch["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    items, _ = api(tok, "GET", f"{API}/playlistItems?part=snippet&playlistId={up}&maxResults=50")
    ids = [i["snippet"]["resourceId"]["videoId"] for i in items.get("items", [])]
    videos = {}
    if ids:
        vs, _ = api(tok, "GET", f"{API}/videos?part=snippet,status&id={','.join(ids)}")
        for v in vs.get("items", []):
            st = v["status"]
            live = st.get("privacyStatus") == "public" or bool(st.get("publishAt"))
            # keep a public/scheduled copy over a private test copy of the same title
            if live or v["snippet"]["title"] not in videos:
                videos[v["snippet"]["title"]] = {"id": v["id"], "live": live}
    return playlists, videos


def playlist_for(tok, state, ch, title):
    if ch["id"] in state["playlists"]:
        return state["playlists"][ch["id"]]
    if title[:150] in SNAP_PLAYLISTS:
        state["playlists"][ch["id"]] = SNAP_PLAYLISTS[title[:150]]
        return state["playlists"][ch["id"]]
    res, _ = api(tok, "POST", f"{API}/playlists?part=snippet,status", body={
        "snippet": {"title": title[:150], "description": ch["desc"] + f" Free: https://trickyssc.com/{ch['practice']}?utm_source=youtube"
                    if ch.get("desc") else f"Every {ch['name']} concept for SSC CGL, CHSL, MTS, GD and RRB NTPC, one Short each, in order. "
                    f"Practise free: https://trickyssc.com/{ch['practice']}?utm_source=youtube"},
        "status": {"privacyStatus": "public"}})
    state["playlists"][ch["id"]] = res["id"]
    return res["id"]


def telegram():
    """Share each Short on the Telegram channel once it has gone public (TSSC-SHORTS-TG)."""
    import html
    tok_, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("TELEGRAM_CHAT_ID")
    if not tok_ or not chat:
        raise SystemExit("TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID secrets are missing.")
    state = load(STATE, {"posted": {}, "playlists": {}})
    syl = load(os.path.join(HERE, "syllabus.json"), {})
    chap = {c["id"]: (s["name"], c) for s in syl["subjects"] for c in s["chapters"]}
    now = dt.datetime.now(dt.timezone.utc)
    sent = 0
    for vid, v in sorted(state["posted"].items(), key=lambda kv: kv[1]["publish"]):
        if v.get("telegram") or not v.get("video") or dt.datetime.fromisoformat(v["publish"]) > now:
            continue
        is_trick = vid.endswith("-trick")
        base = vid[:-6] if is_trick else vid
        subject, ch = chap.get(base.rsplit("-", 1)[0], ("SSC", {"name": "", "practice": ""}))
        title = v["title"].replace(" #shorts", "").split(" | ")[0]
        concept = title.split(": ", 1)[1] if ": " in title else title
        n = int(base.rsplit("-", 1)[1])
        cfile = os.path.join(HERE, "concepts", base.rsplit("-", 1)[0] + ".json")
        of = len(load(cfile, {}).get("concepts", [])) or "?"
        e = html.escape
        head = (f"💡 <b>{e(subject)} Short Tricks · {e(ch['name'])} {n}/{of}</b>\n" if is_trick
                else f"🎬 <b>{e(subject)} Concept · {e(ch['name'])} {n}/{of}</b>\n")
        sk = next((k for k in SERIES if vid.startswith(k)), None)
        if sk:
            ch, concept = SERIES[sk], v["title"].split(" | ")[0].replace(" #shorts", "")
            head = ("🗞 <b>Weekly Current Affairs · साप्ताहिक करेंट अफेयर्स</b>\n" if sk == "weekly-ca"
                    else f"📘 <b>SSC GD हिंदी शब्दावली · {n}</b>\n")
        text = (head + f"{e(concept)}\n\n"
                f"▶️ Watch{'' if sk else ' (40 sec)'}: https://youtube.com/shorts/{v['video']}\n"
                + (f"📝 Practise {e(ch['name'])} free: https://trickyssc.com/{ch['practice']}?utm_source=telegram\n"
                   if ch.get("practice") else "")
                + (f"📚 Full chapter playlist: https://www.youtube.com/playlist?list={v['playlist']}\n"
                   if str(v.get("playlist", "")).startswith("PL") else "")
                + "\nNew concept every day in Quant, Reasoning, English and GK. Subscribe: https://youtube.com/@trickysscofficial")
        data = json.dumps({"chat_id": chat, "text": text, "parse_mode": "HTML"}).encode()
        req = urllib.request.Request(f"https://api.telegram.org/bot{tok_}/sendMessage", data=data,
                                     headers={"Content-Type": "application/json"})
        try:
            urllib.request.urlopen(req, timeout=60).read()
        except urllib.error.HTTPError as err:
            raise SystemExit(f"Telegram error {err.code}: {err.read().decode(errors='replace')[:300]}")
        v["telegram"] = now.isoformat()
        save(state)
        sent += 1
        print(f"Telegram: shared {vid} (https://youtube.com/shorts/{v['video']})")
    if not sent:
        print("Telegram: nothing new to share yet.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--telegram", action="store_true", help="share Shorts that have gone public on Telegram")
    a = ap.parse_args()
    if a.telegram:
        return telegram()
    for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"):
        if not os.environ.get(k):
            raise SystemExit(f"Secret {k} is missing: add it in repo Settings → Secrets and variables → Actions.")
    state = load(STATE, {"posted": {}, "playlists": {}})
    items = [(s_, c_, n_, v_, False) for (s_, c_, n_, v_) in next_items(state)]
    if a.test:
        items = items[:1]
    else:
        # a subject with tricks due posts ONLY the tricks today; its next concept waits for tomorrow
        due = {t[0]: t for t in trick_items(state)}
        items = [(s_, *due[s_][1:], True) if s_ in due else (s_, c_, n_, v_, False)
                 for (s_, c_, n_, v_, _) in items]
        have = {x[0] for x in items}
        items += [(*t, True) for s_, t in due.items() if s_ not in have]
        ser = series_item(state, dt.datetime.now(IST).date())
        if ser:
            key, src, vid = ser
            done = subprocess.run([sys.executable, os.path.join(HERE, "make_series.py"), src])
            if done.returncode == 0 and os.path.exists(os.path.join(OUT, vid + ".mp4")):
                slot = SERIES[key]["slot"]
                items = [x for x in items if x[0] != slot] + [(slot, {"id": key, **SERIES[key]}, 0, vid, False)]
            else:
                print(f"{vid} did not render: the normal Short goes out instead.")
    if not items:
        print("Nothing to post today (no written concepts waiting).")
        return
    tok = token()
    global SNAP_PLAYLISTS
    SNAP_PLAYLISTS, existing = channel_snapshot(tok) if not a.test else ({}, {})
    today = dt.datetime.now(IST).date()
    for subject, ch, n, vid, is_trick in items:
        if ch["id"] not in SERIES:                          # the two series are rendered above
            subprocess.run([sys.executable, os.path.join(HERE, "make_shorts.py"), "--chapter", ch["id"],
                            "--ids", f"{n:02d}", "--out", OUT] + (["--tricks"] if is_trick else []), check=True)
        meta = parse_meta(os.path.join(OUT, vid + ".txt"))
        hh, mm = (TRICK_SLOTS if is_trick else SLOTS)[subject]
        when = dt.datetime(today.year, today.month, today.day, hh, mm, tzinfo=IST).astimezone(dt.timezone.utc)
        clean_title = meta["TITLE"].replace("<", "‹").replace(">", "›")[:100]
        found = existing.get(clean_title)
        if found and found["live"] and not a.test:
            video_id, st = found["id"], {"privacyStatus": "already uploaded"}
        else:
            try:
                video_id, st = upload(tok, os.path.join(OUT, vid + ".mp4"), meta, when, a.test)
            except QuotaStop as e:
                print(f"YouTube daily upload limit reached — {vid} and the rest wait for tomorrow. ({str(e)[:120]})")
                break
        if not a.test:
            state["posted"][vid] = {"video": video_id, "publish": when.isoformat(), "title": meta["TITLE"],
                                    "playlist": "pending"}
            save(state)
            pl = playlist_for(tok, state, ch, meta.get("PLAYLIST", f"{ch['name']} | SSC Concepts"))
            save(state)
            add_to_playlist(tok, state, vid, pl, video_id)
        print(f"{'TEST ' if a.test else ''}{'TRICKS ' if is_trick else ''}{vid} → https://youtu.be/{video_id}  "
              f"({st.get('privacyStatus')}{', publishes ' + when.astimezone(IST).strftime('%d %b %H:%M IST') if not a.test else ''})")
    if not a.test:
        for k, v in list(state["posted"].items()):          # retry earlier playlist adds that failed
            if v.get("playlist") == "pending":
                chid = k.rsplit("-", 1)[0]
                if chid in state["playlists"]:
                    add_to_playlist(tok, state, k, state["playlists"][chid], v["video"])
        save(state)


def save(state):
    json.dump(state, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def add_to_playlist(tok, state, vid, pl, video_id):
    try:
        api(tok, "POST", f"{API}/playlistItems?part=snippet", body={
            "snippet": {"playlistId": pl, "resourceId": {"kind": "youtube#video", "videoId": video_id}}})
        state["posted"][vid]["playlist"] = pl
    except SystemExit as e:
        print(f"   playlist add failed for {vid}, will retry next run: {str(e)[:160]}")
    save(state)


if __name__ == "__main__":
    # The outcome is also written to shorts/upload-result.json (committed by the workflow),
    # so it can be read without opening the Actions log.
    res_path = os.path.join(HERE, "upload-result.json")
    import io, contextlib
    buf = io.StringIO()
    ok, err = True, ""
    try:
        with contextlib.redirect_stdout(buf):
            main()
    except SystemExit as e:
        ok, err = (e.code in (None, 0)), str(e.code or "")
    except Exception as e:
        ok, err = False, f"{type(e).__name__}: {e}"
    print(buf.getvalue())
    json.dump({"when": dt.datetime.now(IST).strftime("%Y-%m-%d %H:%M IST"), "ok": ok,
               "error": err[:800], "log": buf.getvalue()[-3000:]},
              open(res_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if not ok:
        print(err)
        sys.exit(1)
