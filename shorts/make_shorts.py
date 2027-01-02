#!/usr/bin/env python3
"""TSSC-SHORTS-V1 — renders TrickySSC YouTube Shorts from shorts/queue.json.

Each Short is a 1080x1920 MP4 (about 22-26 s): animated cards, a 5-second
countdown, the answer, then "practise free at trickyssc.com". No voice; the
music is generated here (original, no licence issues).

    python shorts/make_shorts.py                 # render every item not marked done
    python shorts/make_shorts.py --ids 001,002   # render chosen items
    python shorts/make_shorts.py --limit 1       # render the next one

Output: shorts/out/<id>.mp4 plus <id>.txt (title, description, tags) for upload.
Needs: Python 3 with Pillow + numpy, and ffmpeg on PATH.
"""
import argparse, json, math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
SITE = "https://trickyssc.com"
UTM = "?utm_source=youtube&utm_medium=shorts&utm_campaign={id}"

THEME = {   # accent colour + practice page per subject
    "Maths":     ((255, 107, 0),  "ssc-cgl-quant-chapter-wise-test.html",     "Quant"),
    "Reasoning": ((14, 165, 233), "ssc-cgl-reasoning-chapter-wise-test.html", "Reasoning"),
    "English":   ((168, 85, 247), "ssc-cgl-english-chapter-wise-test.html",   "English"),
    "GK":        ((16, 185, 129), "ssc-cgl-gk-chapter-wise-test.html",        "GK"),
}
BG = (17, 22, 34)
WHITE, MUTED, GREEN = (248, 250, 252), (160, 174, 192), (34, 197, 94)


def F(weight, size):
    return ImageFont.truetype(os.path.join(HERE, "fonts", f"Inter-{weight}.otf"), size)


def ease(t):  # 0..1 -> 0..1, ease-out cubic
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textlength(test, font=font) <= width:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------------ elements
class El:
    """A block that slides up and fades in at time t0 (optionally out at t1)."""
    def __init__(self, img, x, y, t0, t1=None, slide=60):
        self.img, self.x, self.y, self.t0, self.t1, self.slide = img, x, y, t0, t1, slide

    def draw(self, canvas, t):
        if t < self.t0 or (self.t1 is not None and t > self.t1 + 0.3):
            return
        a = ease((t - self.t0) / 0.45)
        if self.t1 is not None and t > self.t1:
            a *= 1 - ease((t - self.t1) / 0.3)
        if a <= 0:
            return
        dy = int((1 - a) * self.slide)
        im = self.img
        if a < 1:
            im = im.copy()
            im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
        canvas.alpha_composite(im, (self.x, self.y + dy))


def text_block(text, font, color, width, align="left", spacing=14):
    tmp = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    lines = wrap(tmp, text, font, width)
    lh = font.getbbox("Ag")[3] + spacing
    im = Image.new("RGBA", (width, lh * len(lines) + 10), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        x = 0 if align == "left" else (width - d.textlength(ln, font=font)) / 2
        d.text((x, i * lh), ln, font=font, fill=color)
    return im


def card(width, height, fill=(30, 38, 56), border=None, radius=36):
    im = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, width - 1, height - 1), radius, fill=fill,
                                          outline=border, width=6 if border else 0)
    return im


def pill(text, accent, size=40):
    f = F("Bold", size)
    tw = int(ImageDraw.Draw(Image.new("RGBA", (1, 1))).textlength(text, font=f))
    im = Image.new("RGBA", (tw + 64, size + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width - 1, im.height - 1), im.height // 2, fill=accent)
    d.text((32, 16), text, font=f, fill=(255, 255, 255))
    return im


# ------------------------------------------------------------------ background
def background(accent, t, logo):
    im = Image.new("RGBA", (W, H), BG + (255,))
    glow = Image.new("RGBA", (W // 4, H // 4), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    for k, (bx, by, r) in enumerate([(0.2, 0.15, 90), (0.85, 0.55, 110), (0.3, 0.9, 80)]):
        ox = math.sin(t * 0.6 + k * 2) * 18
        oy = math.cos(t * 0.5 + k) * 22
        cx, cy = bx * W / 4 + ox, by * H / 4 + oy
        col = accent if k != 1 else (99, 102, 241)
        g.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (70,))
    glow = glow.filter(ImageFilter.GaussianBlur(40)).resize((W, H))
    im.alpha_composite(glow)
    d = ImageDraw.Draw(im)
    im.alpha_composite(logo, (60, 70))
    d.text((170, 88), "Tricky SSC", font=F("ExtraBold", 50), fill=WHITE)
    d.text((W - 60 - d.textlength("trickyssc.com", font=F("SemiBold", 36)), 100),
           "trickyssc.com", font=F("SemiBold", 36), fill=MUTED)
    return im


def countdown(canvas, t, t0, secs, accent, cx, cy, r=78):
    if not (t0 <= t < t0 + secs):
        return
    left = secs - (t - t0)
    n = int(math.ceil(left))
    d = ImageDraw.Draw(canvas)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(17, 22, 34), outline=(51, 65, 85), width=14)
    d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * left / secs, fill=accent, width=14)
    f = F("ExtraBold", 80)
    s = str(n)
    d.text((cx - d.textlength(s, font=f) / 2, cy - 50), s, font=f, fill=WHITE)


# ------------------------------------------------------------------ scenes
OPT_H, OPT_GAP = 116, 136


def options(els, it, accent, X, CW, oy, t_show, t_a, t_out):
    """Four option cards; the right one turns green at t_a; all leave at t_out."""
    for i, o in enumerate(it["opts"]):
        c = card(CW, OPT_H)
        d = ImageDraw.Draw(c)
        d.text((40, 30), "ABCD"[i], font=F("ExtraBold", 50), fill=accent)
        d.text((120, 32), o, font=F("SemiBold", 48), fill=WHITE)
        right = i == it["ans"]
        els.append(El(c, X, oy + OPT_GAP * i, t_show + 0.3 * i, t_a - 0.1 if right else t_out))
        if right:
            g = card(CW, OPT_H, fill=(20, 83, 45), border=GREEN)
            d = ImageDraw.Draw(g)
            d.text((40, 30), "ABCD"[i], font=F("ExtraBold", 50), fill=(187, 247, 208))
            d.text((120, 32), o + "  ✓", font=F("Bold", 48), fill=WHITE)
            els.append(El(g, X, oy + OPT_GAP * i, t_a, t_out, slide=0))
    return oy + OPT_GAP * 4


def result_card(it, accent, X, CW, y, t0, t1):
    c = card(CW, 600, fill=(30, 38, 56), border=(71, 85, 105))
    d = ImageDraw.Draw(c)
    letter = "ABCD"[it["ans"]]
    d.ellipse((44, 50, 124, 130), fill=GREEN)
    d.text((64, 66), "✓", font=F("ExtraBold", 50), fill=WHITE)
    d.text((150, 46), f"Picked {letter}?", font=F("SemiBold", 44), fill=(187, 247, 208))
    d.text((150, 100), "Well done!", font=F("ExtraBold", 64), fill=WHITE)
    d.line((44, 215, CW - 44, 215), fill=(71, 85, 105), width=3)
    d.ellipse((44, 260, 124, 340), fill=(239, 68, 68))
    d.text((66, 276), "✗", font=F("ExtraBold", 50), fill=WHITE)
    d.text((150, 256), "Wrong or out of time?", font=F("SemiBold", 44), fill=(254, 202, 202))
    d.text((150, 310), "↻  Watch it again", font=F("ExtraBold", 64), fill=WHITE)
    d.text((150, 400), "Shorts replay by themselves —", font=F("SemiBold", 40), fill=MUTED)
    d.text((150, 452), "try once more before the answer.", font=F("SemiBold", 40), fill=MUTED)
    d.text((44, 530), "Comment your answer below  ↓", font=F("Bold", 40), fill=accent)
    return El(c, X, y, t0, t1)


def build_trick(it, accent):
    els, X, CW = [], 70, W - 140
    els.append(El(pill(f"{it['sub']} trick · {it['topic']}", accent), X, 260, 0.2))
    els.append(El(text_block(it["title"], F("ExtraBold", 86), WHITE, CW), X, 380, 0.5))
    y = 700
    blocks = [text_block(ln, F("Bold", 54), WHITE, CW - 80) for ln in it["lines"]]
    inner = sum(b.height for b in blocks) + 30 * (len(blocks) - 1)
    els.append(El(card(CW, inner + 110), X, y, 1.6, 15.0))
    by = y + 55
    for i, b in enumerate(blocks):
        els.append(El(b, X + 40, by, 2.2 + 1.3 * i, 15.0))
        by += b.height + 30
    ey = y + inner + 150
    t_ex = 2.2 + 1.3 * len(it["lines"]) + 0.6
    els.append(El(text_block("Example:  " + it["example"], F("SemiBold", 46), accent, CW),
                  X, ey, t_ex, 15.0))
    t_q = t_ex + 2.8
    for e in els:
        if e.t1 == 15.0:
            e.t1 = t_q - 0.4
    els.append(El(pill("Your turn · pause & pick A/B/C/D", accent, 36), X, 640, t_q))
    qb = text_block(it["q"], F("ExtraBold", 64), WHITE, CW)
    els.append(El(qb, X, 740, t_q + 0.3))
    oy = 740 + qb.height + 40
    t_a = t_q + 1.6 + 5
    t_res = t_a + 3.0
    end = options(els, it, accent, X, CW, oy, t_q + 0.6, t_a, t_res)
    els.append(El(text_block(it["why"], F("SemiBold", 46), (226, 232, 240), CW),
                  X, end + 20, t_a + 0.6, t_res))
    els.append(result_card(it, accent, X, CW, oy, t_res + 0.2, None))
    return els, (t_q + 1.6, 5, W - 160, 290), t_a, t_res + 4.4


def build_pyq(it, accent):
    els, X, CW = [], 70, W - 140
    els.append(El(pill(f"{it['sub']} · PYQ", accent), X, 260, 0.2))
    els.append(El(text_block(it["src"], F("SemiBold", 42), MUTED, CW), X, 370, 0.4))
    els.append(El(text_block("Pause & pick A/B/C/D in 5 seconds", F("ExtraBold", 70), WHITE, CW),
                  X, 450, 0.6, 2.6))
    qb = text_block(it["q"], F("Bold", 60), WHITE, CW)
    els.append(El(qb, X, 450, 3.0))
    oy = 450 + qb.height + 50
    t_a = 4.4 + 1.2 + 6
    t_res = t_a + 3.0
    end = options(els, it, accent, X, CW, oy, 4.0, t_a, t_res)
    els.append(El(text_block(it["why"], F("SemiBold", 46), (226, 232, 240), CW),
                  X, end + 20, t_a + 0.6, t_res))
    els.append(result_card(it, accent, X, CW, oy, t_res + 0.2, None))
    return els, (t_a - 6 + 0.6, 5, W - 160, 290), t_a, t_res + 4.4


def fit_block(text, weight, sizes, width, max_h, color=WHITE):
    """Largest font size from `sizes` whose wrapped block is at most max_h tall."""
    for sz in sizes:
        b = text_block(text, F(weight, sz), color, width)
        if b.height <= max_h:
            return b
    return b


def build_concept(it, accent):
    """TSSC-SHORTS-V2: chapter-wise concept Short. Flow layout, so long titles and rules fit."""
    els, X, CW = [], 70, W - 140
    els.append(El(pill(f"{it['chapter']} · Concept {it['no']}/{it['of']}", accent, 34), X, 250, 0.2))
    tb = fit_block(it["title"], "ExtraBold", (84, 74, 66, 58), CW, 290)
    els.append(El(tb, X, 345, 0.5))
    y = 345 + tb.height + 45
    for sz in (54, 50, 46, 42):          # rule card: shrink until it fits above the example
        blocks = [text_block(ln, F("Bold", sz), WHITE, CW - 80) for ln in it["lines"]]
        inner = sum(b.height for b in blocks) + 34 * (len(blocks) - 1)
        if y + inner + 110 <= 1330:
            break
    gap, t0 = 9.0 / len(blocks), 2.0      # every concept Short runs about 40 s                   # reading time per rule line
    els.append(El(card(CW, inner + 110), X, y, 1.5, -1))
    by = y + 55
    for i, b in enumerate(blocks):
        els.append(El(b, X + 40, by, t0 + gap * i, -1))
        by += b.height + 34
    t_ex = t0 + gap * len(blocks) + 0.6
    ex = card(CW, 0 + 10)                # placeholder so the example sits in its own tinted card
    exb = fit_block("Example:  " + it["example"], "SemiBold", (46, 42, 38), CW - 80, 330, accent)
    ex = card(CW, exb.height + 70, fill=(24, 30, 46), border=None)
    ex.alpha_composite(exb, (40, 35))
    els.append(El(ex, X, y + inner + 140, t_ex, -1))
    t_q = t_ex + 5.5
    for e in els:
        if e.t1 == -1:
            e.t1 = t_q - 0.4
    qy = 345 + tb.height + 45
    els.append(El(pill("Your turn · pause & pick A/B/C/D", accent, 34), X, qy, t_q))
    qb = fit_block(it["q"], "ExtraBold", (62, 56, 50), CW, 250)
    els.append(El(qb, X, qy + 95, t_q + 0.3))
    oy = qy + 95 + qb.height + 40
    t_a = t_q + 2.0 + 5
    t_res = t_a + 4.8
    end = options(els, it, accent, X, CW, oy, t_q + 0.6, t_a, t_res)
    els.append(El(fit_block(it["why"], "SemiBold", (46, 42, 38), CW, 200, (226, 232, 240)),
                  X, end + 20, t_a + 0.6, t_res))
    els.append(result_card(it, accent, X, CW, min(oy, 1230), t_res + 0.2, None))
    els.append(El(progress_bar(it, accent), X, 1790, 0.4, slide=0))
    return els, (t_q + 2.0, 5, W // 2, 1600), t_a, t_res + 5.8


def progress_bar(it, accent):
    CW = W - 140
    im = Image.new("RGBA", (CW, 70), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = F("SemiBold", 32)
    d.text((0, 0), f"{it['chapter']} series", font=f, fill=MUTED)
    lab = f"{it['no']} of {it['of']}"
    d.text((CW - d.textlength(lab, font=f), 0), lab, font=f, fill=MUTED)
    seg = CW / it["of"]
    for k in range(it["of"]):
        col = accent if k < it["no"] else (51, 65, 85)
        d.rounded_rectangle((k * seg + 3, 50, (k + 1) * seg - 3, 64), 6, fill=col)
    return im


def build_tricks(it, accent):
    """TSSC-SHORTS-TRICKS: 2-3 exam tricks for one concept, shown one at a time. No question."""
    els, X, CW = [], 70, W - 140
    tricks = it["tricks"]
    els.append(El(pill(f"{it['chapter']} · Tricks for Concept {it['no']}/{it['of']}", accent, 34), X, 250, 0.2))
    head = fit_block(f"{len(tricks)} exam tricks: {it['title']}", "ExtraBold", (80, 70, 62, 56), CW, 300)
    els.append(El(head, X, 345, 0.5))
    y0 = 345 + head.height + 50
    t = 2.6
    per = 10.0                                   # seconds each trick stays on screen
    for k, tr in enumerate(tricks):
        nb = text_block(f"Trick {k + 1}", F("ExtraBold", 40), accent, CW - 80)
        name = fit_block(tr["name"], "ExtraBold", (60, 54, 48), CW - 80, 200)
        how = fit_block(tr["how"], "Bold", (50, 46, 42), CW - 80, 420)
        eg = fit_block("e.g.  " + tr["eg"], "SemiBold", (46, 42, 38), CW - 80, 300, accent)
        h = nb.height + name.height + how.height + eg.height + 40 + 30 + 40 + 90
        c = card(CW, h)
        yy = 45
        for blk, gap in ((nb, 10), (name, 30), (how, 40), (eg, 0)):
            c.alpha_composite(blk, (40, yy))
            yy += blk.height + gap
        els.append(El(c, X, y0, t, t + per - 0.4))
        t += per
    # dots: which trick is showing
    dots = []
    for k in range(len(tricks)):
        im = Image.new("RGBA", (CW, 60), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        for j in range(len(tricks)):
            col = accent if j == k else (51, 65, 85)
            d.rounded_rectangle((j * 90, 20, j * 90 + 70, 36), 8, fill=col)
        d.text((len(tricks) * 90 + 20, 8), "Use these in the CGL exam", font=F("SemiBold", 34), fill=MUTED)
        els.append(El(im, X, 1700, 2.6 + k * per, 2.6 + (k + 1) * per - 0.4, slide=0))
    t_end = t + 0.2
    return els, (0, 0, W // 2, 1600), 2.6, t_end


def cta_elements(accent, t0, page):
    X, CW = 70, W - 140
    c = card(CW, 560, fill=(30, 38, 56), border=accent)
    d = ImageDraw.Draw(c)
    d.text((50, 50), "Practise more — free", font=F("ExtraBold", 66), fill=WHITE)
    d.text((50, 150), "Chapter tests, PYQs and the", font=F("SemiBold", 46), fill=MUTED)
    d.text((50, 210), "All India Challenge mock", font=F("SemiBold", 46), fill=MUTED)
    d.text((50, 320), "trickyssc.com", font=F("ExtraBold", 80), fill=accent)
    d.text((50, 440), "Subscribe for a new trick every day", font=F("Bold", 44), fill=WHITE)
    return [El(c, X, 700, t0)]


# ------------------------------------------------------------------ audio
def music(path, dur, beeps, ding):
    sr = 44100
    n = int(sr * dur)
    t = np.arange(n) / sr
    out = np.zeros(n)
    bpm = 92
    beat = 60 / bpm
    chords = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]  # Am F C G
    bar = beat * 4

    def hz(m):
        return 440 * 2 ** ((m - 69) / 12)

    for k in range(int(dur / bar) + 1):
        s, e = int(k * bar * sr), min(n, int((k + 1) * bar * sr))
        if s >= n:
            break
        tt = t[s:e] - k * bar
        env = np.minimum(1, tt / 0.3) * np.minimum(1, (bar - tt) / 0.3)
        for m in chords[k % 4]:
            f = hz(m)
            out[s:e] += env * (0.06 * np.sin(2 * np.pi * f * tt) + 0.02 * np.sin(4 * np.pi * f * tt))
        f = hz(chords[k % 4][0] - 12)
        out[s:e] += env * 0.07 * np.sin(2 * np.pi * f * tt)
        for b in range(8):  # soft plucked arpeggio
            ps = s + int(b * beat / 2 * sr)
            if ps >= e:
                break
            m = chords[k % 4][b % 3] + 12
            pl = np.arange(min(int(0.4 * sr), n - ps)) / sr
            out[ps:ps + len(pl)] += 0.05 * np.sin(2 * np.pi * hz(m) * pl) * np.exp(-pl * 7)
    for b in range(int(dur / beat)):  # kick + hat
        ks = int(b * beat * sr)
        kl = np.arange(min(int(0.25 * sr), n - ks)) / sr
        if b % 2 == 0:
            out[ks:ks + len(kl)] += 0.16 * np.sin(2 * np.pi * (60 + 80 * np.exp(-kl * 30)) * kl) * np.exp(-kl * 14)
        hs = ks + int(beat / 2 * sr)
        if hs < n:
            hl = min(int(0.05 * sr), n - hs)
            out[hs:hs + hl] += 0.02 * np.random.default_rng(b).standard_normal(hl) * np.exp(-np.arange(hl) / sr * 80)
    for bt in beeps:  # countdown ticks
        s = int(bt * sr)
        l = np.arange(min(int(0.08 * sr), n - s)) / sr
        out[s:s + len(l)] += 0.12 * np.sin(2 * np.pi * 1400 * l) * np.exp(-l * 40)
    for dg in (ding if isinstance(ding, (list, tuple)) else [ding]):  # answer chime(s)
        s = int(dg * sr)
        l = np.arange(min(int(1.2 * sr), n - s)) / sr
        for f, a in ((880, 0.14), (1320, 0.09), (1760, 0.05)):
            out[s:s + len(l)] += a * np.sin(2 * np.pi * f * l) * np.exp(-l * 3)
    fade = np.minimum(1, np.minimum(t / 0.5, (dur - t) / 1.0))
    out = np.clip(out * fade * 0.9, -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((out * 32767).astype(np.int16).tobytes())


# ------------------------------------------------------------------ render
def render(it, outdir, meta_only=False):
    accent, page, short = THEME[it["sub"]]
    if it["type"] == "concept":
        els, (c0, cs, ccx, ccy), t_a, t_end = build_concept(it, accent)
    elif it["type"] == "trick":
        els, (c0, cs, ccx, ccy), t_a, t_end = build_trick(it, accent)
    elif it["type"] == "tricks":
        els, (c0, cs, ccx, ccy), t_a, t_end = build_tricks(it, accent)
    else:
        els, (c0, cs, ccx, ccy), t_a, t_end = build_pyq(it, accent)
    for e in els:  # everything leaves before the CTA
        if e.t1 is None:
            e.t1 = t_end
    els += cta_elements(accent, t_end + 0.3, page)
    dur = t_end + (5.3 if it["type"] in ("concept", "tricks") else 4.0)
    if meta_only:
        return write_meta(it, outdir, dur)
    logo = Image.open(os.path.join(HERE, "logo.png")).convert("RGBA").resize((90, 90), Image.LANCZOS)

    wav = os.path.join(outdir, it["id"] + ".wav")
    music(wav, dur, [c0 + k for k in range(cs)], t_a)
    mp4 = os.path.join(outdir, it["id"] + ".mp4")
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", mp4],
        stdin=subprocess.PIPE)
    for fi in range(int(dur * FPS)):
        t = fi / FPS
        cv = background(accent, t, logo)
        for e in els:
            e.draw(cv, t)
        countdown(cv, t, c0, cs, accent, ccx, ccy)
        ff.stdin.write(cv.convert("RGB").tobytes())
    ff.stdin.close()
    ff.wait()
    os.remove(wav)
    if ff.returncode:
        raise SystemExit(f"ffmpeg failed for {it['id']}")
    write_meta(it, outdir, dur)


def write_meta(it, outdir, dur):
    accent, page, short = THEME[it["sub"]]

    link = f"{SITE}/{page}" + UTM.format(id=it["id"])
    if it["type"] == "tricks":
        utm = UTM.format(id=it["id"])
        base = f"{it['chapter']} Tricks: {it['title']}"
        title = f"{base} | SSC CGL Short Tricks #shorts"
        if len(title) > 100:
            title = f"{base} #shorts"
        if len(title) > 100:
            title = base[:91].rstrip() + " #shorts"
        body = (f"{len(it['tricks'])} exam tricks for {it['chapter']} — Concept {it['no']} of {it['of']}: {it['title']}\n\n" +
                "\n\n".join(f"Trick {k + 1}: {tr['name']}\n{tr['how']}\ne.g. {tr['eg']}" for k, tr in enumerate(it["tricks"])))
        desc = (f"{body}\n\nWatch the concept video and the whole chapter in the playlist.\n"
                f"Practise {it['chapter']} free: {SITE}/{it['practice']}{utm}\n"
                f"Free mocks and PYQs: {SITE}/{utm}\nTelegram: https://t.me/trickyssc\n\n"
                f"#ssc #sscgl #shorttricks #{short.lower()} #trickyssc")
        tags = ["SSC CGL", "SSC CHSL", "SSC short tricks", f"{short} tricks", it["chapter"],
                f"{it['chapter']} tricks", it["title"][:60], "Tricky SSC"]
        with open(os.path.join(outdir, it["id"] + ".txt"), "w", encoding="utf-8") as f:
            f.write(f"TITLE:\n{title}\n\nPLAYLIST:\n{it['chapter']} | SSC {short} Concepts\n\n"
                    f"DESCRIPTION:\n{desc}\n\nTAGS:\n{', '.join(tags)}\n")
        print(f"{it['id']}  {dur:.1f}s  {os.path.join(outdir, it['id'])}.mp4")
        return
    if it["type"] == "concept":
        utm = UTM.format(id=it["id"])
        base = f"{it['chapter']}: {it['title']}"
        title = f"{base} | SSC {short} Concept {it['no']}/{it['of']} #shorts"
        if len(title) > 100:
            title = f"{base} | SSC {short} #shorts"
        if len(title) > 100:
            title = base[:91].rstrip() + " #shorts"
        body = (f"{it['chapter']} — Concept {it['no']} of {it['of']}: {it['title']}\n\n" +
                "\n".join("• " + l for l in it["lines"]) +
                f"\nExample: {it['example']}\n\nTry it: {it['q']}\n" +
                "  ".join(f"{'ABCD'[i]}) {o}" for i, o in enumerate(it["opts"])) +
                f"\nAnswer: {'ABCD'[it['ans']]}) {it['opts'][it['ans']]} — {it['why']}")
        desc = (f"{body}\n\nPractise {it['chapter']} free: {SITE}/{it['practice']}{utm}\n" +
                (f"{it['chapter']} notes: {SITE}/{it['notes']}{utm}\n" if it.get("notes") else "") +
                f"Free mocks and PYQs: {SITE}/{utm}\nTelegram: https://t.me/trickyssc\n\n"
                f"#ssc #sscgl #sscchsl #{short.lower()} #trickyssc")
        tags = ["SSC CGL", "SSC CHSL", "SSC MTS", "SSC GD", "RRB NTPC", f"SSC {short}",
                it["chapter"], f"{it['chapter']} SSC", it["title"][:60], "Tricky SSC"]
        with open(os.path.join(outdir, it["id"] + ".txt"), "w", encoding="utf-8") as f:
            f.write(f"TITLE:\n{title}\n\nPLAYLIST:\n{it['chapter']} | SSC {short} Concepts\n\n"
                    f"DESCRIPTION:\n{desc}\n\nTAGS:\n{', '.join(tags)}\n")
        print(f"{it['id']}  {dur:.1f}s  {os.path.join(outdir, it['id'])}.mp4")
        return
    if it["type"] == "trick":
        title = f"{it['title']} | {short} Trick for SSC CGL, CHSL #shorts"
        body = (f"{it['title']}\n" + "\n".join("• " + l for l in it["lines"]) +
                f"\nExample: {it['example']}\n\nTry it: {it['q']}\nAnswer: {it['a']} ({it['why']})")
    else:
        title = f"{it['sub']} PYQ in 5 seconds? {it['src'].split(' · ')[0]} #shorts"
        body = f"{it['src']} previous-year question.\n{it['q']}\nAnswer: {it['opts'][it['ans']]}. {it['why']}"
    title = title[:100]
    desc = (f"{body}\n\nFree {short} chapter tests: {link}\n"
            f"Free mocks, PYQs and the All India Challenge: {SITE}/{UTM.format(id=it['id'])}\n"
            f"Telegram: https://t.me/trickyssc\n\n#ssc #sscgl #sscchsl #{short.lower()} #trickyssc")
    tags = ["SSC CGL", "SSC CHSL", "SSC MTS", "SSC GD", f"SSC {short}", f"{short} tricks",
            "SSC PYQ", "Tricky SSC", it.get("topic", it["sub"])]
    with open(os.path.join(outdir, it["id"] + ".txt"), "w", encoding="utf-8") as f:
        f.write(f"TITLE:\n{title}\n\nDESCRIPTION:\n{desc}\n\nTAGS:\n{', '.join(tags)}\n")
    print(f"{it['id']}  {dur:.1f}s  {os.path.join(outdir, it['id'])}.mp4")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", default="")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--chapter", default="", help="render a concept chapter, e.g. quant.number-system")
    ap.add_argument("--tricks", action="store_true", help="with --chapter: render the trick videos")
    ap.add_argument("--meta-only", action="store_true", help="only rewrite the .txt files")
    ap.add_argument("--out", default=os.path.join(HERE, "out"))
    a = ap.parse_args()
    if a.chapter:
        ch = json.load(open(os.path.join(HERE, "concepts", a.chapter + ".json"), encoding="utf-8"))
        q = [dict(c, type="concept", id=f"{a.chapter}-{n:02d}", no=n, of=len(ch["concepts"]),
                  sub=ch["sub"], chapter=ch["chapter"], practice=ch["practice"], notes=ch.get("notes"))
             for n, c in enumerate(ch["concepts"], 1)]
        if a.tricks:
            q = [dict(i, type="tricks", id=i["id"] + "-trick") for i in q if len(i.get("tricks") or []) >= 2]
    else:
        q = json.load(open(os.path.join(HERE, "queue.json"), encoding="utf-8"))["items"]
    if a.ids:
        want = set(a.ids.split(","))
        q = [i for i in q if i["id"] in want or i["id"].replace("-trick", "").rsplit("-", 1)[-1] in want]
    else:
        q = [i for i in q if not i.get("done")]
    if a.limit:
        q = q[:a.limit]
    os.makedirs(a.out, exist_ok=True)
    for it in q:
        render(it, a.out, a.meta_only)


if __name__ == "__main__":
    main()
