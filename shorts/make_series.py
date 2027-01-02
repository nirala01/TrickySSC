#!/usr/bin/env python3
"""TSSC-SERIES-V1 - the two Hindi + English series of the Tricky SSC channel.

    python shorts/make_series.py shorts/series/shabdavali/001.json   # SSC GD shabdavali, 8 terms + 1 question
    python shorts/make_series.py shorts/series/weekly/20270102.json    # weekly current affairs, 10 items + 3 questions

Output: shorts/out/<id>.mp4 and <id>.txt. They take the place of one of the 4 daily Shorts, never a fifth one.
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
import make_shorts as M
from make_shorts import W, H, WHITE, MUTED, GREEN, El, card, F

FPS, X, CW = 30, 70, W - 140
LIGHT, MINT = (226, 232, 240), (134, 239, 172)


def FH(weight, size):
    return ImageFont.truetype(os.path.join(M.HERE, "fonts", f"NotoDeva-{weight}.ttf"), size,
                              layout_engine=ImageFont.Layout.RAQM)


def runs(text):
    """Split into Devanagari and other runs; spaces and signs stay with the run before them."""
    out = []
    for ch in text:
        deva = "\u0900" <= ch <= "\u097f" or ch in "\u200c\u200d"
        if out and (out[-1][0] == deva or ch == " "):
            out[-1][1] += ch
        else:
            out.append([deva, ch])
    return out


def width(text, w, size):
    return sum((FH if d else F)(w, size).getlength(s) for d, s in runs(text))


def draw(d, x, y, text, w, size, color):
    """One line; y is the baseline, so both scripts sit level."""
    for deva, s in runs(text):
        f = (FH if deva else F)(w, size)
        d.text((x, y), s, font=f, fill=color, anchor="ls")
        x += f.getlength(s)
    return x


def block(text, w, size, color, maxw, align="left", lead=1.42):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if cur and width(t, w, size) > maxw:
            lines.append(cur); cur = word
        else:
            cur = t
    lines.append(cur)
    lh = int(size * lead)
    im = Image.new("RGBA", (int(maxw), lh * len(lines) + int(size * .25)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        draw(d, 0 if align == "left" else (maxw - width(ln, w, size)) / 2, lh * i + int(size * 1.08), ln, w, size, color)
    return im


def fit(text, w, sizes, color, maxw, maxh):
    for s in sizes:
        b = block(text, w, s, color, maxw)
        if b.height <= maxh:
            return b
    return b


def pill(text, accent, size=36):
    im = Image.new("RGBA", (int(width(text, "Bold", size)) + 64, size + 44), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width - 1, im.height - 1), im.height // 2, fill=accent)
    draw(d, 32, 22 + int(size * .84), text, "Bold", size, WHITE)
    return im


def bar(done, total, accent):
    im = Image.new("RGBA", (CW, 20), (0, 0, 0, 0))
    d, seg = ImageDraw.Draw(im), CW / total
    for k in range(total):
        d.rounded_rectangle((k * seg + 4, 3, (k + 1) * seg - 4, 17), 6, fill=accent if k < done else (51, 65, 85))
    return im


def question(els, q, accent, t, label, hold=4.0, lead=2.4):
    """Question, four options, 5 s countdown, answer. Returns (countdown start, answer time, end time).
    With q_hi / opts_hi / why_hi every line is shown in English and Hindi."""
    hi = "q_hi" in q
    t0, ta = t + lead, t + lead + 5
    te = ta + hold
    els.append(El(pill(label, accent), X, 250, t, te))
    b = fit(q["q"], "ExtraBold", (54, 50, 46) if hi else (62, 56, 50), WHITE, CW, 250 if hi else 330)
    els.append(El(b, X, 345, t + .2, te))
    y = 345 + b.height + (8 if hi else 30)
    if hi:
        h = fit(q["q_hi"], "Bold", (48, 44, 40), MINT, CW, 230)
        els.append(El(h, X, y, t + .4, te)); y += h.height + 22
    oh = 142 if hi else 118
    for i, o in enumerate(q["opts"]):
        right = i == q["ans"]
        for on in ((False, True) if right else (False,)):
            c = card(CW, oh, fill=(20, 83, 45), border=GREEN) if on else card(CW, oh)
            d = ImageDraw.Draw(c)
            draw(d, 40, oh // 2 + 17, "ABCD"[i], "ExtraBold", 48, (187, 247, 208) if on else accent)
            sz = 44 if hi else 48
            while width(o, "SemiBold", sz) > CW - 230:
                sz -= 2
            draw(d, 120, 60 if hi else 76, o, "Bold" if on else "SemiBold", sz, WHITE)
            if hi:
                draw(d, 120, 116, q["opts_hi"][i], "SemiBold", 38, (187, 247, 208) if on else MINT)
            if on:
                d.text((CW - 84, oh // 2 + 17), "✓", font=F("Bold", 50), fill=WHITE, anchor="ls")
            els.append(El(c, X, y, ta if on else t + .6 + .25 * i, ta - .1 if right and not on else te, slide=0 if on else 60))
        y += oh + 18
    w = fit(q["why"], "SemiBold", (40, 36) if hi else (44, 40, 36), LIGHT, CW, 130 if hi else 230)
    els.append(El(w, X, y + 8, ta + .4, te))
    if hi:
        els.append(El(fit(q["why_hi"], "SemiBold", (40, 36), MINT, CW, 130), X, y + 8 + w.height, ta + .4, te))
    return t0, ta, te


def cta(accent, t, big, small, last):
    c = card(CW, 620, fill=(30, 38, 56), border=accent)
    d = ImageDraw.Draw(c)
    c.alpha_composite(block(big, "ExtraBold", 62, WHITE, CW - 100), (50, 45))
    c.alpha_composite(block(small, "SemiBold", 44, MUTED, CW - 100), (50, 235))
    d.text((50, 455), "trickyssc.com", font=F("ExtraBold", 80), fill=accent, anchor="ls")
    draw(d, 50, 550, last, "Bold", 42, WHITE)
    return El(c, X, 660, t)


def shabdavali(it):
    accent, els, per = (255, 107, 0), [], 3.7
    els.append(El(pill(f"SSC GD हिंदी · शब्दावली {it['no']}", accent), X, 235, .1))
    head = block(it["title"], "ExtraBold", 74, WHITE, CW)
    pages = [it["terms"][i:i + 4] for i in range(0, len(it["terms"]), 4)]
    t = 1.2
    for pi, page in enumerate(pages):
        end = t + per * len(page) + 1.6
        for k, w in enumerate(page):
            c = card(CW, 292)
            d = ImageDraw.Draw(c)
            n = pi * 4 + k + 1
            d.ellipse((34, 36, 98, 100), fill=accent)
            d.text((66, 69), str(n), font=F("ExtraBold", 36), fill=WHITE, anchor="mm")
            sz = 50
            while width(w["en"], "Bold", sz) > CW - 170: sz -= 2
            draw(d, 124, 86, w["en"], "Bold", sz, LIGHT)
            sz = 66
            while width(w["hi"], "ExtraBold", sz) > CW - 170: sz -= 2
            draw(d, 124, 178, w["hi"], "ExtraBold", sz, (255, 167, 94))
            sz = 37
            while width(w["mean"], "Medium", sz) > CW - 160: sz -= 1
            draw(d, 124, 248, w["mean"], "Medium", sz, MUTED)
            els.append(El(c, X, 450 + 312 * k, t + per * k, end))
        els.append(El(bar(n, len(it["terms"]), accent), X, 1715, t, end, slide=0))
        t = end + .4
    els.append(El(head, X, 335, .3, t - .5))
    c0, ta, te = question(els, it["quiz"], accent, t, "अब आपकी बारी · GD 2026 जैसा प्रश्न", 4.6)
    for e in els:
        if e.t1 is None: e.t1 = t - .4
    els.append(cta(accent, te + .3, "GD के नए शब्द: सोम, बुध, शुक्र", "GD 2026 के PYQ और मॉक हिंदी में", "Subscribe करें, कोई शब्द न छूटे"))
    return accent, els, [c0], [ta], te + 5.0


def points(pts, size, color, accent):
    """Bulleted lines as one picture."""
    bl = [block(p, "SemiBold", size, color, CW - 130) for p in pts]
    im = Image.new("RGBA", (CW, sum(p.height for p in bl) + 14 * (len(bl) - 1)), (0, 0, 0, 0))
    d, y = ImageDraw.Draw(im), 0
    for p in bl:
        d.ellipse((42, y + int(size * .62), 58, y + int(size * .62) + 16), fill=accent)
        im.alpha_composite(p, (86, y)); y += p.height + 14
    return im


def weekly(it):
    """Every line in English, then the same in Hindi below."""
    accent, els, per = (16, 185, 129), [], 11.8
    els.append(El(pill("SSC · Railway · UP Police", accent), X, 430, .1, 3.5))
    els.append(El(block("Weekly Current Affairs", "ExtraBold", 112, WHITE, CW, lead=1.2), X, 540, .3, 3.5))
    els.append(El(block("साप्ताहिक करेंट अफेयर्स", "ExtraBold", 72, MINT, CW), X, 830, .5, 3.5))
    els.append(El(block(it["range"], "Bold", 52, LIGHT, CW), X, 965, .8, 3.5))
    els.append(El(block(it["range_hi"], "Bold", 48, MINT, CW), X, 1040, .8, 3.5))
    els.append(El(block(f"Top {len(it['items'])} for exams + {len(it['quiz'])} questions", "SemiBold", 46, MUTED, CW), X, 1130, 1.1, 3.5))
    els.append(El(block(f"परीक्षा के लिए टॉप {len(it['items'])} + {len(it['quiz'])} प्रश्न", "SemiBold", 44, MUTED, CW), X, 1200, 1.1, 3.5))
    t, N = 3.9, len(it["items"])
    for k, a in enumerate(it["items"]):
        end = t + per - .4
        els.append(El(pill(f"{k + 1}/{N} · {a['cat']} · {a['cat_hi']}", accent), X, 245, t, end))
        for s in (0, 4, 8, 12):                  # shrink both halves together until the page fits
            h = fit(a["head"], "ExtraBold", (68 - s, 62 - s, 56 - s), WHITE, CW, 300)
            p = points(a["points"], 45 - s // 3, LIGHT, accent)
            hh = fit(a["head_hi"], "ExtraBold", (58 - s, 54 - s, 50 - s), MINT, CW - 90, 260)
            hp = points(a["points_hi"], 43 - s // 3, (209, 250, 229), accent)
            if h.height + p.height + hh.height + hp.height + 250 <= 1330:
                break
        els.append(El(h, X, 345, t + .15, end))
        y = 345 + h.height + 22
        c = card(CW, p.height + 64); c.alpha_composite(p, (0, 30))
        els.append(El(c, X, y, t + .9, end))
        y += c.height + 30
        c2 = card(CW, hh.height + hp.height + 84, fill=(16, 52, 48))
        c2.alpha_composite(hh, (45, 30)); c2.alpha_composite(hp, (0, 30 + hh.height + 14))
        els.append(El(c2, X, y, t + 1.8, end))
        assert y + c2.height <= 1700, ("does not fit", a["head"])
        els.append(El(bar(k + 1, N, accent), X, 1715, t, end, slide=0))
        t += per
    cs, ds = [], []
    for k, q in enumerate(it["quiz"]):
        c0, ta, te = question(els, q, accent, t, f"Question {k + 1}/{len(it['quiz'])} · प्रश्न {k + 1}", 3.0, 3.2)
        cs.append(c0); ds.append(ta); t = te + .4
    els.append(cta(accent, t, "How many did you get? कितने सही हुए?", "Topic-wise notes and tests, free. टॉपिक-वार नोट्स और टेस्ट मुफ़्त", "New video every Sunday · हर रविवार"))
    return accent, els, cs, ds, t + 4.8


def meta(it, kind, dur, path):
    utm = M.UTM.format(id=it["id"]); q = it["quiz"] if kind == "weekly" else [it["quiz"]]
    if kind == "weekly":
        title = f"Weekly Current Affairs {it['range']} | SSC, Railway, UP Police #shorts"
        pl = "Weekly Current Affairs | SSC, Railway, UP Police"
        body = "\n\n".join(f"{i + 1}. {a['head']}\n" + a["head_hi"] for i, a in enumerate(it["items"]))
        link = f"Topic-wise notes and tests: {M.SITE}/current-affairs-topic-wise.html{utm}"
        tags = "weekly current affairs, current affairs 2027, SSC CGL, SSC GD, RRB NTPC, RRB Group D, UP Police, Tricky SSC"
    else:
        title = f"SSC GD Hindi शब्दावली {it['no']}: {it['title']} | GD 2026 PYQ #shorts"
        pl = "SSC GD Hindi | पारिभाषिक शब्दावली"
        body = "\n".join(f"{i + 1}. {w['en']} – {w['hi']} ({w['mean']})" for i, w in enumerate(it["terms"]))
        link = f"GD PYQs: {M.SITE}/ssc-gd-pyq.html{utm}"
        tags = "SSC GD Hindi, paribhashik shabdavali, prashasnik shabdavali, SSC GD 2027, SSC GD 2026 PYQ, police shabdavali, Tricky SSC"
    assert len(title) <= 100, title
    qs = "\n".join(f"Q. {x['q']}" + (f"\n{x['q_hi']}" if "q_hi" in x else "") + f"\nAnswer: {'ABCD'[x['ans']]}) {x['opts'][x['ans']]}" for x in q)
    desc = f"{body}\n\n{qs}\n\n{link}\nTelegram: https://t.me/trickyssc\n\n#ssc #sscgd #currentaffairs #trickyssc"
    assert len(desc.encode()) < 4900, "YouTube takes 5,000 bytes, and a Hindi letter is 3"
    open(path, "w", encoding="utf-8").write(f"TITLE:\n{title}\n\nPLAYLIST:\n{pl}\n\nDESCRIPTION:\n{desc}\n\nTAGS:\n{tags}\n")


def main(src, stills=None):
    from PIL import features
    if not (features.check("raqm") and features.check("fribidi")):
        raise SystemExit("Hindi letters need raqm / fribidi (apt install libfribidi0)")
    it = json.load(open(src, encoding="utf-8"))
    kind = "weekly" if "items" in it else "shabdavali"
    accent, els, cs, ds, dur = (weekly if kind == "weekly" else shabdavali)(it)
    out = os.path.join(M.HERE, "out"); os.makedirs(out, exist_ok=True)
    logo = Image.open(os.path.join(M.HERE, "logo.png")).convert("RGBA").resize((90, 90), Image.LANCZOS)

    def frame(t, bg):
        cv = bg.copy()
        for e in els: e.draw(cv, t)
        for c0 in cs: M.countdown(cv, t, c0, 5, accent, W // 2, 1610)
        return cv.convert("RGB")
    if stills:
        for t in stills: frame(t, M.background(accent, t, logo)).save(os.path.join(out, f"{it['id']}-{t:05.1f}.png"))
        print(it["id"], f"{dur:.1f}s"); return
    wav, mp4 = os.path.join(out, it["id"] + ".wav"), os.path.join(out, it["id"] + ".mp4")
    M.music(wav, dur, [c + k for c in cs for k in range(5)], ds)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
        "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    bg, last = None, -1
    for fi in range(int(dur * FPS)):
        t = fi / FPS
        if fi // 3 != last:                       # the slow glow moves 10 times a second: same look, much faster
            last = fi // 3; bg = M.background(accent, t, logo)
        ff.stdin.write(frame(t, bg).tobytes())
    ff.stdin.close()
    if ff.wait(): raise SystemExit("ffmpeg failed")
    os.remove(wav); meta(it, kind, dur, os.path.join(out, it["id"] + ".txt")); print(it["id"], f"{dur:.1f}s", mp4)


if __name__ == "__main__":
    main(sys.argv[1], [float(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else None)
