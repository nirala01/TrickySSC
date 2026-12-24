"""Tricky SSC daily chapter notes - HTML template, diagrams and PDF rendering.

Each chapter module in chapters/ defines CHAPTER = {slug, subject, title, sub, en, hi, quiz, caption}.
Rendering uses headless Chrome (Playwright) so Hindi (Devanagari) shapes correctly.
"""
import math, html, re

ORANGE = "#F26B1D"; NAVY = "#1F2A44"; GREY = "#5a6675"

SUBJECT_LABEL = {
    "quant": ("Quantitative Aptitude", "मात्रात्मक अभियोग्यता"),
    "reasoning": ("General Intelligence & Reasoning", "सामान्य बुद्धि एवं तर्कशक्ति"),
    "english": ("English Language", "अंग्रेज़ी भाषा"),
    "gk": ("General Awareness", "सामान्य जागरूकता"),
    "computer": ("Computer Knowledge", "कंप्यूटर ज्ञान"),
}

CSS = """
@page{size:A4;margin:16mm 15mm 18mm 15mm}
*{box-sizing:border-box}
body{margin:0;font-family:'Noto Sans','Noto Sans Devanagari',sans-serif;color:#1c2733;font-size:10.4pt;line-height:1.5}
.hi body, body.hi{line-height:1.7}
.mast{background:%(navy)s;color:#fff;border-radius:10px;padding:16px 18px 14px;margin-bottom:12px;border-bottom:5px solid %(orange)s}
.mast .brand{color:%(orange)s;font-weight:700;font-size:10pt;letter-spacing:.05em}
.mast h1{margin:2px 0 4px;font-size:20pt;line-height:1.25}
.mast p{margin:0;font-size:9.5pt;opacity:.9}
.mast .tag{display:inline-block;background:%(orange)s;color:#fff;font-size:8pt;font-weight:700;border-radius:20px;padding:1px 9px;margin-top:6px}
h2{color:#fff;background:%(orange)s;font-size:12.5pt;margin:16px 0 8px;padding:5px 11px;border-radius:6px;break-after:avoid}
h3{color:%(navy)s;font-size:11pt;margin:12px 0 5px;border-bottom:1px solid #e3e8ef;padding-bottom:3px;break-after:avoid}
p{margin:6px 0}
ul,ol{margin:5px 0;padding-left:20px}
li{margin:3px 0}
table{width:100%%;border-collapse:collapse;margin:8px 0;font-size:9.8pt}
tr{break-inside:avoid}
th,td{border:1px solid #d9dfe8;padding:5px 8px;text-align:left;vertical-align:top}
th{background:%(navy)s;color:#fff;font-weight:600}
tr:nth-child(even) td{background:#f4f7fb}
.box{border-left:4px solid;border-radius:6px;padding:8px 12px;margin:9px 0;break-inside:avoid}
.box .t{display:block;font-weight:700;font-size:8.6pt;letter-spacing:.04em;text-transform:uppercase;margin-bottom:3px}
.key{background:#fff3ea;border-color:%(orange)s}.key .t{color:%(orange)s}
.trick{background:#eaf2fb;border-color:#1f5fa9}.trick .t{color:#1f5fa9}
.ex{background:#eaf7ee;border-color:#2e7d4f}.ex .t{color:#2e7d4f}
.trap{background:#fdeeee;border-color:#b3261e}.trap .t{color:#b3261e}
.fig{text-align:center;margin:6px 0;break-inside:avoid}
.fig svg{max-width:100%%}
.f{font-family:'Noto Sans Mono','DejaVu Sans Mono',monospace;font-size:9.8pt}
.steps{counter-reset:s;list-style:none;padding-left:0}
.steps li{counter-increment:s;padding-left:30px;position:relative;margin:5px 0}
.steps li:before{content:counter(s);position:absolute;left:0;top:1px;background:%(orange)s;color:#fff;font-weight:700;border-radius:50%%;width:20px;height:20px;text-align:center;font-size:9pt;line-height:20px}
.q{margin:7px 0;break-inside:avoid}
.ans{background:#eef2f8;border-radius:6px;padding:8px 12px;margin-top:10px;break-inside:avoid}
.end{margin-top:14px;text-align:center;font-size:9pt;color:%(grey)s;border-top:1px solid #e3e8ef;padding-top:8px}
.pb{}
body.dense{font-size:9.9pt;line-height:1.45}
body.dense h2{margin:12px 0 6px}
.keep{break-inside:avoid}
""" % {"navy": NAVY, "orange": ORANGE, "grey": GREY}


def page_html(ch, lang):
    t = ch["title"][lang]; sub = ch["sub"][lang]
    dense = " dense" if lang in ch.get("dense", ()) else ""
    subj = SUBJECT_LABEL[ch["subject"]][0 if lang == "en" else 1]
    exams = "SSC CGL · CHSL · MTS · CPO" if lang == "en" else "SSC CGL · CHSL · MTS · CPO"
    tag = "Daily Tricky Notes" if lang == "en" else "डेली ट्रिकी नोट्स"
    if lang == "en":
        end = ("Practise this chapter free: <b>trickyssc.com</b> · Daily notes on Telegram: <b>t.me/trickyssc</b>")
    else:
        end = ("इस अध्याय का मुफ़्त अभ्यास: <b>trickyssc.com</b> · रोज़ के नोट्स टेलीग्राम पर: <b>t.me/trickyssc</b>")
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{html.escape(t)}</title>
<style>{CSS}</style></head><body class="{lang}{dense}">
<div class="mast"><div class="brand">TRICKY SSC</div><h1>{t}</h1><p>{sub}</p>
<p style="margin-top:3px">{subj} · {exams}</p><span class="tag">{tag}</span></div>
{ssc_clean(ch[lang])}
<div class="end">{end}</div>
</body></html>"""


FOOTER = ('<div style="width:100%;font-size:7.5pt;color:#5a6675;padding:0 15mm;display:flex;'
          'justify-content:space-between;font-family:Noto Sans,sans-serif">'
          '<span>Tricky SSC · trickyssc.com · t.me/trickyssc</span>'
          '<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')


def render_pdfs(chapters, outdir, html_dir=None):
    from playwright.sync_api import sync_playwright
    import os
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = b.new_page()
        for ch in chapters:
            for lang in ("en", "hi"):
                h = page_html(ch, lang)
                if html_dir:
                    open(os.path.join(html_dir, f"{ch['slug']}-{lang}.html"), "w").write(h)
                pg.set_content(h, wait_until="load")
                pg.pdf(path=os.path.join(outdir, f"{ch['slug']}-{lang}.pdf"), format="A4",
                       print_background=True, display_header_footer=True,
                       header_template="<div></div>", footer_template=FOOTER,
                       margin={"top": "14mm", "bottom": "16mm", "left": "15mm", "right": "15mm"})
        b.close()


# ---------- small markup helpers ----------
def box(kind, title, body):
    return f'<div class="box {kind}"><span class="t">{title}</span>{body}</div>'

def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def steps(items):
    return '<ol class="steps">' + "".join(f"<li>{i}</li>" for i in items) + "</ol>"

def table(head, rows):
    h = "".join(f"<th>{x}</th>" for x in head)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f"<table><tr>{h}</tr>{r}</table>"

def practice(qs, answers_label, answers):
    out = "".join(f'<div class="q"><b>Q{i+1}.</b> {q}</div>' for i, q in enumerate(qs))
    a = " &nbsp;|&nbsp; ".join(f"<b>Q{i+1}.</b> {x}" for i, x in enumerate(answers))
    return out + f'<div class="ans"><b>{answers_label}</b> {a}</div>'


# ---------- SVG diagrams ----------
def _svg(w, h, inner):
    return f'<div class="fig"><svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, Noto Sans Devanagari, sans-serif">{inner}</svg></div>'

def svg_row(names, label, w=520, arrows=None):
    n = len(names); gap = 56; x0 = (w - gap * (n - 1)) / 2; s = []
    s.append(f'<text x="{w/2}" y="14" font-size="11" text-anchor="middle" fill="{GREY}">{label}</text>')
    for i, nm in enumerate(names):
        x = x0 + i * gap
        s.append(f'<rect x="{x-18}" y="24" width="36" height="28" rx="4" fill="#fff3ea" stroke="{ORANGE}"/>')
        s.append(f'<text x="{x}" y="43" font-size="14" font-weight="700" text-anchor="middle" fill="{NAVY}">{nm}</text>')
        s.append(f'<text x="{x}" y="66" font-size="9.5" text-anchor="middle" fill="{GREY}">{i+1}</text>')
        if arrows:
            s.append(f'<text x="{x}" y="82" font-size="13" text-anchor="middle" fill="{ORANGE}">{arrows[i]}</text>')
    return _svg(w, 88 if arrows else 72, "".join(s))

def svg_circle(names, left_lbl, right_lbl, centre_lbl, w=520):
    cx, cy, r = 190, 108, 74; s = []
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#bbb" stroke-dasharray="4 4"/>')
    n = len(names)
    for i, nm in enumerate(names):
        a = math.pi / 2 - 2 * math.pi * i / n
        x, y = cx + r * math.cos(a), cy - r * math.sin(a)
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="16" fill="#fff3ea" stroke="{ORANGE}"/>')
        s.append(f'<text x="{x:.1f}" y="{y+5:.1f}" font-size="13" font-weight="700" text-anchor="middle" fill="{NAVY}">{nm}</text>')
    s.append(f'<text x="{cx}" y="{cy+4}" font-size="10" text-anchor="middle" fill="{GREY}">{centre_lbl}</text>')
    s.append(f'<text x="320" y="95" font-size="12" font-weight="700" fill="{ORANGE}">{left_lbl}</text>')
    s.append(f'<text x="320" y="117" font-size="12" font-weight="700" fill="{NAVY}">{right_lbl}</text>')
    return _svg(w, 216, "".join(s))

def svg_parallel(top, bot, top_lbl, bot_lbl, w=520):
    s = []; x0 = 230; gap = 62
    for i in range(len(top)):
        x = x0 + i * gap
        for y, nm in ((14, top[i]), (78, bot[i])):
            s.append(f'<rect x="{x-17}" y="{y}" width="34" height="26" rx="4" fill="#fff3ea" stroke="{ORANGE}"/>')
            s.append(f'<text x="{x}" y="{y+18}" font-size="13" font-weight="700" text-anchor="middle" fill="{NAVY}">{nm}</text>')
        s.append(f'<line x1="{x}" y1="42" x2="{x}" y2="76" stroke="#bbb" stroke-dasharray="3 3"/>')
    s.append(f'<text x="{x0-30}" y="31" font-size="11" text-anchor="end" fill="{GREY}">{top_lbl}</text>')
    s.append(f'<text x="{x0-30}" y="95" font-size="11" text-anchor="end" fill="{GREY}">{bot_lbl}</text>')
    return _svg(w, 112, "".join(s))

def svg_square(c_lbl, m_lbl, table_lbl, w=520):
    s = []; x1, y1, sz = 130, 22, 130; cx = x1 + sz / 2; cy = y1 + sz / 2
    s.append(f'<rect x="{x1}" y="{y1}" width="{sz}" height="{sz}" fill="#eaf2fb" stroke="{NAVY}"/>')
    pts = [(x1, y1, "C"), (cx, y1, "M"), (x1+sz, y1, "C"), (x1+sz, cy, "M"), (x1+sz, y1+sz, "C"),
           (cx, y1+sz, "M"), (x1, y1+sz, "C"), (x1, cy, "M")]
    for x, y, t in pts:
        col = ORANGE if t == "C" else NAVY
        s.append(f'<circle cx="{x}" cy="{y}" r="13" fill="#fff" stroke="{col}" stroke-width="1.5"/>')
        s.append(f'<text x="{x}" y="{y+4.5}" font-size="12" font-weight="700" text-anchor="middle" fill="{col}">{t}</text>')
    s.append(f'<text x="{cx}" y="{cy+4}" font-size="10" text-anchor="middle" fill="{GREY}">{table_lbl}</text>')
    s.append(f'<text x="300" y="80" font-size="11" fill="{ORANGE}">{c_lbl}</text>')
    s.append(f'<text x="300" y="100" font-size="11" fill="{NAVY}">{m_lbl}</text>')
    return _svg(w, 175, "".join(s))

def svg_compass(labels, w=520):
    """labels: dict N,NE,E,SE,S,SW,W,NW -> text"""
    cx, cy, r = 260, 105, 80; s = []
    dirs = [("N", 90), ("NE", 45), ("E", 0), ("SE", -45), ("S", -90), ("SW", -135), ("W", 180), ("NW", 135)]
    for k, a in dirs:
        rad = math.radians(a); main = len(k) == 1
        x, y = cx + r * math.cos(rad), cy - r * math.sin(rad)
        s.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{NAVY if main else "#9aa7b8"}" stroke-width="{2 if main else 1}"/>')
        lx, ly = cx + (r + 18) * math.cos(rad), cy - (r + 18) * math.sin(rad)
        s.append(f'<text x="{lx:.1f}" y="{ly+4:.1f}" font-size="{12 if main else 10}" font-weight="700" text-anchor="middle" fill="{ORANGE if main else NAVY}">{labels[k]}</text>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="4" fill="{ORANGE}"/>')
    return _svg(w, 214, "".join(s))

def svg_path(points, labels, w=520, h=200, scale=14, origin=(170, 150), notes=None):
    """points: list of (x,y) grid coords; labels per point."""
    ox, oy = origin; s = []
    pts = [(ox + x * scale, oy - y * scale) for x, y in points]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{NAVY}" stroke-width="2" marker-end="url(#ar)"/>')
    s.append(f'<line x1="{pts[0][0]}" y1="{pts[0][1]}" x2="{pts[-1][0]}" y2="{pts[-1][1]}" stroke="{ORANGE}" stroke-width="2" stroke-dasharray="5 4"/>')
    for (x, y), lb in zip(pts, labels):
        s.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{ORANGE}"/>')
        s.append(f'<text x="{x+7}" y="{y-6}" font-size="11" font-weight="700" fill="{NAVY}">{lb}</text>')
    for (x, y, t) in (notes or []):
        s.append(f'<text x="{x}" y="{y}" font-size="10.5" fill="{GREY}">{t}</text>')
    s.append(f'<text x="{w-40}" y="24" font-size="12" font-weight="700" fill="{ORANGE}" text-anchor="middle">N ↑</text>')
    defs = f'<defs><marker id="ar" markerUnits="userSpaceOnUse" markerWidth="9" markerHeight="9" refX="12" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" fill="{NAVY}"/></marker></defs>'
    return _svg(w, h, defs + "".join(s))

def svg_tree(nodes, edges, w=520, h=170):
    """nodes: dict id->(x,y,label,sex) sex 'm' square/'f' circle; edges: list (a,b,kind) kind 'marr' or 'child' or 'sib'"""
    s = []
    for a, b, k in edges:
        x1, y1 = nodes[a][0], nodes[a][1]; x2, y2 = nodes[b][0], nodes[b][1]
        if k == "marr":
            s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{ORANGE}" stroke-width="2"/>')
            s.append(f'<line x1="{x1}" y1="{y1+4}" x2="{x2}" y2="{y2+4}" stroke="{ORANGE}" stroke-width="2"/>')
        elif k == "sib":
            s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{NAVY}" stroke-dasharray="4 3"/>')
        else:
            s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{NAVY}" stroke-width="1.5"/>')
    for k, (x, y, lb, sex) in nodes.items():
        if sex == "m":
            s.append(f'<rect x="{x-15}" y="{y-15}" width="30" height="30" fill="#eaf2fb" stroke="{NAVY}"/>')
        elif sex == "f":
            s.append(f'<circle cx="{x}" cy="{y}" r="15" fill="#fff3ea" stroke="{ORANGE}"/>')
        else:
            s.append(f'<rect x="{x-15}" y="{y-15}" width="30" height="30" rx="15" fill="#fff" stroke="#999" stroke-dasharray="3 2"/>')
        s.append(f'<text x="{x}" y="{y+5}" font-size="13" font-weight="700" text-anchor="middle" fill="{NAVY}">{lb}</text>')
    return _svg(w, h, "".join(s))


# ---------- reasoning helpers (series, Venn, clock, calendar, mirror, dice, figures) ----------
def _t(x, y, t, size=12, col=None, bold=False, anchor="middle"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{col or NAVY}"'
            + (' font-weight="700"' if bold else '') + f'>{t}</text>')

DASH = ' stroke-dasharray="4 3"'

def svg_chain(terms, diffs=None, diffs2=None, label="", w=520, box_w=44):
    """Series terms in boxes with first (and second) differences shown under the gaps."""
    n = len(terms); gap = min(66, (w - 40) / max(n - 1, 1)); x0 = (w - gap * (n - 1)) / 2; s = []
    top = 20 if label else 4
    if label:
        s.append(_t(w / 2, 13, label, 11, GREY))
    for i, t in enumerate(terms):
        x = x0 + i * gap; q = str(t) == "?"
        s.append(f'<rect x="{x-box_w/2}" y="{top}" width="{box_w}" height="28" rx="5" fill="{"#fff" if q else "#fff3ea"}" stroke="{ORANGE}" stroke-width="{2 if q else 1}"{DASH if q else ""}/>')
        s.append(_t(x, top + 19, t, 13, NAVY, True))
    rows = [r for r in (diffs, diffs2) if r]
    for k, row in enumerate(rows):
        y = top + 50 + k * 30
        for i, d in enumerate(row):
            xa = x0 + (i + 0.5 * (k + 1)) * gap if k else x0 + (i + 0.5) * gap
            if k:  # second differences sit under the gaps of the first row
                xa = x0 + (i + 1) * gap
            s.append(f'<path d="M{xa-gap*0.38:.1f},{y-14} Q{xa:.1f},{y} {xa+gap*0.38:.1f},{y-14}" fill="none" stroke="{GREY if k else ORANGE}" stroke-width="1.2"/>')
            s.append(_t(xa, y + 12, d, 11, GREY if k else ORANGE, True))
    h = top + 34 + 30 * len(rows) + (6 if rows else 0)
    return _svg(w, h, "".join(s))

def svg_circles(circles, texts=(), w=520, h=180):
    """Generic Venn / relation drawing. circles: (cx, cy, r, label, colour, label_x, label_y); texts: (x, y, t[, size, colour, bold])."""
    s = []
    for c in circles:
        cx, cy, r, lb, col = c[:5]
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" fill-opacity="0.16" stroke="{col}" stroke-width="1.8"/>')
        if lb:
            lx, ly = (c[5], c[6]) if len(c) > 5 else (cx, cy - r - 6)
            s.append(_t(lx, ly, lb, 11.5, col, True))
    for t in texts:
        x, y, tx = t[:3]; size = t[3] if len(t) > 3 else 12; col = t[4] if len(t) > 4 else NAVY; b = t[5] if len(t) > 5 else True
        s.append(_t(x, y, tx, size, col, b))
    return _svg(w, h, "".join(s))

BLUE = "#1f5fa9"; GREEN = "#2e7d4f"; RED = "#b3261e"; PURPLE = "#6a3fa0"

def svg_venn3(labels, regions, w=520, title=""):
    """Three-set Venn. regions: dict with keys a,b,c,ab,ac,bc,abc (text) — any missing key is left blank."""
    cA, cB, cC = (215, 92), (305, 92), (260, 168); r = 68
    texts = [(170, 80, regions.get("a", "")), (350, 80, regions.get("b", "")), (260, 214, regions.get("c", "")),
             (260, 70, regions.get("ab", "")), (208, 150, regions.get("ac", "")), (312, 150, regions.get("bc", "")),
             (260, 122, regions.get("abc", ""))]
    circ = [(cA[0], cA[1], r, labels[0], ORANGE, 120, 40), (cB[0], cB[1], r, labels[1], BLUE, 400, 40),
            (cC[0], cC[1], r, labels[2], GREEN, 380, 236)]
    tt = [(x, y + 4, t, 12.5) for x, y, t in texts if t != ""]
    if title:
        tt.append((w / 2, 14, title, 11, GREY, False))
    return svg_circles(circ, tt, w, 250)

def svg_clock(h, m, caption="", w=520, r=62, extra="", cap_gap=20):
    """Analogue clock showing h:m (12-hour)."""
    cx, cy = w / 2, r + 10; s = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{NAVY}" stroke-width="2.5"/>']
    for k in range(60):
        a = math.radians(90 - 6 * k); big = k % 5 == 0
        r1 = r - (9 if big else 4)
        s.append(f'<line x1="{cx+r1*math.cos(a):.1f}" y1="{cy-r1*math.sin(a):.1f}" x2="{cx+(r-1)*math.cos(a):.1f}" y2="{cy-(r-1)*math.sin(a):.1f}" stroke="{NAVY if big else "#9aa7b8"}" stroke-width="{1.8 if big else .8}"/>')
        if big:
            num = 12 if k == 0 else k // 5
            s.append(_t(f"{cx+(r-19)*math.cos(a):.1f}", f"{cy-(r-19)*math.sin(a)+4:.1f}", num, 10, NAVY, True))
    ah = math.radians(90 - (30 * (h % 12) + 0.5 * m)); am = math.radians(90 - 6 * m)
    s.append(f'<line x1="{cx}" y1="{cy}" x2="{cx+r*0.48*math.cos(ah):.1f}" y2="{cy-r*0.48*math.sin(ah):.1f}" stroke="{NAVY}" stroke-width="4" stroke-linecap="round"/>')
    s.append(f'<line x1="{cx}" y1="{cy}" x2="{cx+r*0.78*math.cos(am):.1f}" y2="{cy-r*0.78*math.sin(am):.1f}" stroke="{ORANGE}" stroke-width="2.5" stroke-linecap="round"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="3.5" fill="{ORANGE}"/>')
    s.append(extra)
    if caption:
        s.append(_t(cx, cy + r + cap_gap, caption, 11, GREY))
    return _svg(w, 2 * r + (cap_gap + 16 if caption else 18), "".join(s))

def svg_calendar(title, first_col, days, w=520, mark=(), day_names=("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat")):
    """Month grid. first_col: 0 = Sunday column for date 1; mark: dates to highlight."""
    cw, ch = 44, 22; x0 = (w - 7 * cw) / 2; s = [_t(w / 2, 14, title, 12, NAVY, True)]
    for i, d in enumerate(day_names):
        s.append(f'<rect x="{x0+i*cw}" y="22" width="{cw}" height="{ch}" fill="{NAVY}"/>')
        s.append(_t(x0 + i * cw + cw / 2, 37, d, 10, "#fff", True))
    rowsn = (first_col + days + 6) // 7
    for k in range(rowsn * 7):
        r, c = divmod(k, 7); dt = k - first_col + 1
        x, y = x0 + c * cw, 22 + ch * (r + 1)
        hi_ = dt in mark
        s.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{"#fff3ea" if hi_ else "#fff"}" stroke="#d9dfe8"/>')
        if 1 <= dt <= days:
            s.append(_t(x + cw / 2, y + 15, dt, 10.5, ORANGE if hi_ else NAVY, hi_))
    return _svg(w, 22 + ch * (rowsn + 1) + 4, "".join(s))

def svg_mirror(word, mode="mirror", label_o="", label_m="", w=520, size=26):
    """Shows a word and its mirror (vertical line on the right) or water (line below) image."""
    s = []; mono = "Noto Sans Mono, DejaVu Sans Mono, monospace"
    if mode == "mirror":
        cx = w / 2
        s.append(f'<text x="{cx-14}" y="52" font-size="{size}" font-family="{mono}" font-weight="700" text-anchor="end" fill="{NAVY}">{word}</text>')
        s.append(f'<line x1="{cx}" y1="14" x2="{cx}" y2="70" stroke="{BLUE}" stroke-width="3"/>')
        s.append(f'<g transform="translate({2*cx},0) scale(-1,1)"><text x="{cx-14}" y="52" font-size="{size}" font-family="{mono}" font-weight="700" text-anchor="end" fill="{ORANGE}">{word}</text></g>')
        s.append(_t(cx / 2 + 20, 88, label_o, 10.5, GREY)); s.append(_t(cx * 1.5 - 20, 88, label_m, 10.5, GREY))
        return _svg(w, 96, "".join(s))
    s.append(f'<text x="{w/2}" y="40" font-size="{size}" font-family="{mono}" font-weight="700" text-anchor="middle" fill="{NAVY}">{word}</text>')
    s.append(f'<line x1="{w/2-150}" y1="50" x2="{w/2+150}" y2="50" stroke="{BLUE}" stroke-width="3"/>')
    s.append(f'<g transform="translate(0,100) scale(1,-1)"><text x="{w/2}" y="40" font-size="{size}" font-family="{mono}" font-weight="700" text-anchor="middle" fill="{ORANGE}">{word}</text></g>')
    s.append(_t(w / 2 + 165, 34, label_o, 10.5, GREY, anchor="start")); s.append(_t(w / 2 + 165, 72, label_m, 10.5, GREY, anchor="start"))
    return _svg(w, 98, "".join(s))

def _face(x, y, sz, t, fill="#fff3ea", col=ORANGE):
    return (f'<rect x="{x}" y="{y}" width="{sz}" height="{sz}" fill="{fill}" stroke="{col}" stroke-width="1.5"/>'
            + _t(x + sz / 2, y + sz / 2 + 5, t, 13, NAVY, True))

def svg_net(cells, w=520, sz=34, caption=""):
    """Cube net. cells: list of (col, row, text). Opposite faces are not marked here; mention them in text."""
    cols = max(c for c, r, t in cells) + 1; rows = max(r for c, r, t in cells) + 1
    x0 = (w - cols * sz) / 2; s = [_face(x0 + c * sz, 6 + r * sz, sz, t) for c, r, t in cells]
    if caption:
        s.append(_t(w / 2, 6 + rows * sz + 16, caption, 11, GREY))
    return _svg(w, 6 + rows * sz + (24 if caption else 8), "".join(s))

def _iso(x, y, a, top, front, right):
    """Isometric cube at (x, y) = top-left of front face, side a."""
    d = a * 0.5
    s = [f'<polygon points="{x},{y} {x+a},{y} {x+a+d},{y-d} {x+d},{y-d}" fill="#eaf2fb" stroke="{NAVY}" stroke-width="1.5"/>',
         f'<rect x="{x}" y="{y}" width="{a}" height="{a}" fill="#fff3ea" stroke="{NAVY}" stroke-width="1.5"/>',
         f'<polygon points="{x+a},{y} {x+a+d},{y-d} {x+a+d},{y+a-d} {x+a},{y+a}" fill="#f4f7fb" stroke="{NAVY}" stroke-width="1.5"/>',
         _t(x + a / 2 + d / 2, y - d / 2 + 5, top, 13, NAVY, True), _t(x + a / 2, y + a / 2 + 5, front, 14, NAVY, True),
         _t(x + a + d / 2, y + a / 2 - d / 2 + 5, right, 13, NAVY, True)]
    return "".join(s)

def svg_dice(views, w=520, a=44, captions=None):
    """Several dice positions side by side. views: list of (top, front, right)."""
    n = len(views); gap = a * 2.3; x0 = (w - gap * (n - 1)) / 2 - a * 0.75; s = []
    for i, (tp, fr, rt) in enumerate(views):
        x = x0 + i * gap; s.append(_iso(x, 10 + a * 0.5, a, tp, fr, rt))
        if captions:
            s.append(_t(x + a * 0.75, a * 1.5 + 30, captions[i], 10.5, GREY))
    return _svg(w, a * 1.5 + (38 if captions else 20), "".join(s))

def svg_frames(frames, labels=None, w=520, sz=64, title=""):
    """Figure series / completion: each frame is inner SVG drawn in a 0..100 box (scaled to sz)."""
    n = len(frames); gap = sz + 14; x0 = (w - gap * n + 14) / 2; top = 20 if title else 4; s = []
    if title:
        s.append(_t(w / 2, 13, title, 11, GREY))
    for i, f in enumerate(frames):
        x = x0 + i * gap
        s.append(f'<rect x="{x}" y="{top}" width="{sz}" height="{sz}" fill="#fff" stroke="{NAVY}" stroke-width="1.3" rx="3"/>')
        inner = f if f != "?" else f'<text x="50" y="66" font-size="44" text-anchor="middle" fill="{ORANGE}" font-weight="700">?</text>'
        s.append(f'<g transform="translate({x},{top}) scale({sz/100})">{inner}</g>')
        if labels:
            s.append(_t(x + sz / 2, top + sz + 15, labels[i], 10.5, GREY, True))
    return _svg(w, top + sz + (22 if labels else 6), "".join(s))

def svg_shape(inner, w=520, h=160):
    """Free drawing (counting figures etc.) — inner SVG in a w x h box."""
    return _svg(w, h, inner)

def svg_letter_map(src, dst, moves, label="", w=520, gap=44):
    """Two rows of letters (or numbers) with the change written between them: src[i] -> dst[i] labelled moves[i]."""
    n = max(len(src), len(dst)); x0 = (w - gap * (n - 1)) / 2; top = 20 if label else 4; s = []
    if label:
        s.append(_t(w / 2, 13, label, 11, GREY))
    for i in range(n):
        x = x0 + i * gap
        if i < len(src):
            s.append(f'<rect x="{x-16}" y="{top}" width="32" height="26" rx="4" fill="#eaf2fb" stroke="{NAVY}"/>' + _t(x, top + 18, src[i], 13, NAVY, True))
        if i < len(dst):
            s.append(f'<rect x="{x-16}" y="{top+58}" width="32" height="26" rx="4" fill="#fff3ea" stroke="{ORANGE}"/>' + _t(x, top + 76, dst[i], 13, NAVY, True))
        if i < len(moves) and moves[i] != "":
            s.append(f'<line x1="{x}" y1="{top+28}" x2="{x}" y2="{top+54}" stroke="{GREY}" stroke-width="1.2"/>')
            s.append(f'<path d="M{x-4},{top+49} L{x},{top+56} L{x+4},{top+49}" fill="none" stroke="{GREY}" stroke-width="1.2"/>')
            s.append(f'<rect x="{x-15}" y="{top+34}" width="30" height="14" rx="3" fill="#fff"/>' + _t(x, top + 45, moves[i], 10, ORANGE, True))
    return _svg(w, top + 90, "".join(s))

def svg_ranks(items, braces=(), w=520, gap=None, label=""):
    """A row of boxes ('…' draws a gap) with brackets: braces = (i, j, text, 'up'|'down') covering items i..j."""
    n = len(items); gap = gap or min(52, (w - 40) / max(n - 1, 1)); x0 = (w - gap * (n - 1)) / 2
    up = any(b[3] == "up" for b in braces); top = (34 if up else 8) + (16 if label else 0); s = []
    if label:
        s.append(_t(w / 2, 12, label, 11, GREY))
    for i, it in enumerate(items):
        x = x0 + i * gap
        if it == "…":
            s.append(_t(x, top + 18, "…", 16, GREY, True))
        else:
            hl = it.startswith("*"); t = it.lstrip("*")
            bw = max(34, 7.5 * len(t) + 12)
            s.append(f'<rect x="{x-bw/2}" y="{top}" width="{bw}" height="26" rx="4" fill="{"#fff3ea" if hl else "#eaf2fb"}" stroke="{ORANGE if hl else NAVY}"/>')
            s.append(_t(x, top + 18, t, 12, NAVY, True))
    for i, j, t, side in braces:
        xa, xb = x0 + i * gap - 15, x0 + j * gap + 15
        if side == "up":
            y = top - 6; s.append(f'<path d="M{xa},{y} L{xa},{y-7} L{xb},{y-7} L{xb},{y}" fill="none" stroke="{ORANGE}" stroke-width="1.5"/>')
            s.append(_t((xa + xb) / 2, y - 12, t, 10.5, ORANGE, True))
        else:
            y = top + 32; s.append(f'<path d="M{xa},{y} L{xa},{y+7} L{xb},{y+7} L{xb},{y}" fill="none" stroke="{BLUE}" stroke-width="1.5"/>')
            s.append(_t((xa + xb) / 2, y + 21, t, 10.5, BLUE, True))
    down = any(b[3] == "down" for b in braces)
    return _svg(w, top + 32 + (30 if down else 6), "".join(s))

def svg_text_options(items, w=520, bw=112, size=20, title=""):
    """Boxes with a text drawn plain or flipped. items: (label, text, mode) mode in plain|mirror|water|turn|rev."""
    n = len(items); gap = bw + 10; x0 = (w - gap * n + 10) / 2; top = 20 if title else 4; s = []
    mono = "Noto Sans Mono, DejaVu Sans Mono, monospace"
    if title:
        s.append(_t(w / 2, 13, title, 11, GREY))
    for i, (lb, tx, mode) in enumerate(items):
        x = x0 + i * gap; cx, cy = x + bw / 2, top + 22
        s.append(f'<rect x="{x}" y="{top}" width="{bw}" height="44" rx="5" fill="#fff" stroke="{NAVY}"/>')
        if mode == "rev":
            tx = tx[::-1]
        sx, sy = {"mirror": (-1, 1), "water": (1, -1), "turn": (-1, -1)}.get(mode, (1, 1))
        s.append(f'<g transform="translate({cx},{cy}) scale({sx},{sy})"><text x="0" y="7" font-size="{size}" font-family="{mono}" '
                 f'font-weight="700" text-anchor="middle" fill="{NAVY}">{tx}</text></g>')
        s.append(_t(cx, top + 62, lb, 11, GREY, True))
    return _svg(w, top + 68, "".join(s))

def svg_grid_cube(n, caption="", w=520, a=120, mark=True):
    """Isometric n x n x n cube with grid lines; corner cells shaded (3 faces painted)."""
    d = a * 0.5; x = (w - a - d) / 2; y = d + 8; s = []; c = a / n; dc = d / n
    s.append(f'<polygon points="{x},{y} {x+a},{y} {x+a+d},{y-d} {x+d},{y-d}" fill="#eaf2fb" stroke="{NAVY}" stroke-width="1.6"/>')
    s.append(f'<rect x="{x}" y="{y}" width="{a}" height="{a}" fill="#fff" stroke="{NAVY}" stroke-width="1.6"/>')
    s.append(f'<polygon points="{x+a},{y} {x+a+d},{y-d} {x+a+d},{y+a-d} {x+a},{y+a}" fill="#f4f7fb" stroke="{NAVY}" stroke-width="1.6"/>')
    if mark:  # shade front-face cells by how many faces are painted (front face only view)
        for i in range(n):
            for j in range(n):
                edge = (i in (0, n - 1)) + (j in (0, n - 1))
                col = {2: "#F26B1D", 1: "#f7b48a", 0: "#fff3ea"}[edge]
                s.append(f'<rect x="{x+i*c+1}" y="{y+j*c+1}" width="{c-2}" height="{c-2}" fill="{col}" opacity="0.85"/>')
    for k in range(1, n):
        s.append(f'<line x1="{x+k*c}" y1="{y}" x2="{x+k*c}" y2="{y+a}" stroke="{NAVY}" stroke-width=".8"/>')
        s.append(f'<line x1="{x}" y1="{y+k*c}" x2="{x+a}" y2="{y+k*c}" stroke="{NAVY}" stroke-width=".8"/>')
        s.append(f'<line x1="{x+k*c}" y1="{y}" x2="{x+k*c+d}" y2="{y-d}" stroke="{NAVY}" stroke-width=".8"/>')
        s.append(f'<line x1="{x+k*dc}" y1="{y-k*dc}" x2="{x+a+k*dc}" y2="{y-k*dc}" stroke="{NAVY}" stroke-width=".8"/>')
        s.append(f'<line x1="{x+a+k*dc}" y1="{y-k*dc}" x2="{x+a+k*dc}" y2="{y+a-k*dc}" stroke="{NAVY}" stroke-width=".8"/>')
        s.append(f'<line x1="{x+a}" y1="{y+k*c}" x2="{x+a+d}" y2="{y+k*c-d}" stroke="{NAVY}" stroke-width=".8"/>')
    if caption:
        s.append(_t(w / 2, y + a + 18, caption, 11, GREY))
    return _svg(w, y + a + (26 if caption else 6), "".join(s))

def svg_letter_pairs(word, pairs, label="", w=520, gap=44):
    """Word in boxes with alphabet positions under each letter and arcs above joining the letter pairs (i, j)."""
    n = len(word); x0 = (w - gap * (n - 1)) / 2; s = []
    hmax = max([j - i for i, j in pairs] or [1]); top = 18 + 12 * min(hmax, 5) + (16 if label else 0)
    if label:
        s.append(_t(w / 2, 12, label, 11, GREY))
    for k, (i, j) in enumerate(pairs):
        xa, xb = x0 + i * gap, x0 + j * gap; hh = 14 + 12 * min(j - i, 5)
        col = (ORANGE, BLUE, GREEN, PURPLE)[k % 4]
        s.append(f'<path d="M{xa},{top-2} C{xa},{top-hh} {xb},{top-hh} {xb},{top-2}" fill="none" stroke="{col}" stroke-width="1.8"/>')
    for i, c in enumerate(word):
        x = x0 + i * gap
        s.append(f'<rect x="{x-16}" y="{top}" width="32" height="26" rx="4" fill="#eaf2fb" stroke="{NAVY}"/>' + _t(x, top + 18, c, 13, NAVY, True))
        s.append(_t(x, top + 42, ord(c.upper()) - 64, 10.5, ORANGE, True))
    return _svg(w, top + 50, "".join(s))


# ---------- English chapter helpers (vocabulary tables, MCQs, root tree, tense shift, sentence links) ----------
STAR = f'<span style="color:{ORANGE}">★</span>'

def vocab(head, items, pairs=2, first_bold=True):
    """Compact vocabulary table: items (tuples, all the same length as head) set `pairs` side by side in each row."""
    n = len(head); rows = []; per = -(-len(items) // pairs)          # read down the first half, then the second
    for r in range(per):
        row = []
        for k in range(pairs):
            i = r + k * per
            it = list(items[i]) if i < len(items) else [""] * n
            if first_bold and it[0]:
                it[0] = f"<b>{it[0]}</b>"
            row += it
        rows.append(row)
    return table(list(head) * pairs, rows)

def mcq(q, options, br=True):
    """Question text with its options (a) (b) (c) (d)."""
    o = " &nbsp; ".join((f'<span style="white-space:nowrap">(<b>{"abcde"[i]}</b>) {x}</span>' if len(x) < 45 else f"(<b>{'abcde'[i]}</b>)&nbsp;{x}")
                       for i, x in enumerate(options))
    if max(len(re.sub(r"<[^>]+>", "", x)) for x in options) >= 45:      # long options: one on each line
        o = "<br>".join(f"(<b>{'abcde'[i]}</b>) {x}" for i, x in enumerate(options))
    return f"{q}{'<br>' if br else ' '}{o}"

def solved(title, q, sol):
    """One solved example that never splits across pages."""
    return box("ex", title, f"{q}<br>→ {sol}")

def examples(items, lang):
    """Solved examples from shared data: (title_en, title_hi, question, options or None, solution_en, solution_hi)."""
    out = ""
    for i, (te, th, q, op, se, sh) in enumerate(items):
        t = f"Example {i+1} — {te}" if lang == "en" else f"उदाहरण {i+1} — {th}"
        out += solved(t, mcq(q, op) if op else q, se if lang == "en" else sh)
    return out

def practice_mcq(items, lang):
    """Practice MCQs from shared data: (question, options, right option index, reason_en, reason_hi)."""
    return practice([mcq(x[0], x[1]) for x in items], "Answers:" if lang == "en" else "उत्तर:",
                    [f"({'abcde'[x[2]]}) {x[3] if lang == 'en' else x[4]}" for x in items])

def tidy(body, short=7):
    """Page-break care: a short table stays in one piece with its heading; a long one never leaves a lone row behind."""
    def fix(m):
        head, tab = m.group(1) or "", m.group(2)
        rows = tab.count("<tr>")
        if rows <= short:
            return f'<div class="keep">{head}{tab}</div>'
        parts = tab.split("<tr>")
        for i in range(1, len(parts)):
            if i <= 2:
                parts[i] = '<tr style="break-after:avoid">' + parts[i]
            elif i >= len(parts) - 2:
                parts[i] = '<tr style="break-before:avoid">' + parts[i]
            else:
                parts[i] = "<tr>" + parts[i]
        return head + "".join(parts)
    return re.sub(r'(<h[23]>(?:(?!</h[23]>).)*</h[23]>\s*(?:<p>(?:(?!</p>).)*</p>\s*)?)?(<table>.*?</table>)', fix, body, flags=re.S)

def svg_root_tree(root, sub, branches, w=520, bw=None):
    """A root in the centre-top box with its words below. branches: list of (word, meaning)."""
    n = len(branches); gap = (w - 10) / n; bw = bw or gap - 8; s = []
    rw = max(130, 7.4 * len(root + sub) + 30)
    s.append(f'<rect x="{w/2-rw/2}" y="4" width="{rw}" height="28" rx="6" fill="{NAVY}"/>')
    s.append(_t(w / 2, 23, f"{root} = {sub}", 13, "#fff", True))
    for i, (wd, mn) in enumerate(branches):
        x = 5 + gap * (i + 0.5)
        s.append(f'<path d="M{w/2},32 C{w/2},50 {x:.1f},42 {x:.1f},60" fill="none" stroke="{ORANGE}" stroke-width="1.6"/>')
        s.append(f'<rect x="{x-bw/2:.1f}" y="60" width="{bw:.1f}" height="42" rx="5" fill="#fff3ea" stroke="{ORANGE}"/>')
        s.append(_t(f"{x:.1f}", 78, wd, 11.5, NAVY, True)); s.append(_t(f"{x:.1f}", 94, mn, 9.5, GREY))
    return _svg(w, 108, "".join(s))

def svg_shift(rows, heads, w=520, lw=190):
    """Two columns of boxes joined by arrows (what changes into what). rows: (left, right); heads: (left title, right title)."""
    x1 = 40; x2 = w - 40 - lw; s = [_t(x1 + lw / 2, 13, heads[0], 11, GREY, True), _t(x2 + lw / 2, 13, heads[1], 11, GREY, True)]
    for i, (a, b) in enumerate(rows):
        y = 20 + i * 32
        s.append(f'<rect x="{x1}" y="{y}" width="{lw}" height="25" rx="4" fill="#eaf2fb" stroke="{NAVY}"/>' + _t(x1 + lw / 2, y + 17, a, 11.5, NAVY, True))
        s.append(f'<rect x="{x2}" y="{y}" width="{lw}" height="25" rx="4" fill="#fff3ea" stroke="{ORANGE}"/>' + _t(x2 + lw / 2, y + 17, b, 11.5, NAVY, True))
        s.append(f'<line x1="{x1+lw+4}" y1="{y+12.5}" x2="{x2-9}" y2="{y+12.5}" stroke="{ORANGE}" stroke-width="2"/>')
        s.append(f'<path d="M{x2-11},{y+8} L{x2-3},{y+12.5} L{x2-11},{y+17} z" fill="{ORANGE}"/>')
    return _svg(w, 22 + 32 * len(rows), "".join(s))

def svg_links(items, links, w=520, label=""):
    """Sentences in their right order (top to bottom) with the linking word written on each arrow.
    items: (tag, short text); links: text for the gap after item i."""
    s = []; top = 20 if label else 4; bw = w - 60
    if label:
        s.append(_t(w / 2, 13, label, 11, GREY))
    for i, (tag, tx) in enumerate(items):
        y = top + i * 50
        s.append(f'<rect x="30" y="{y}" width="{bw}" height="26" rx="5" fill="{"#fff3ea" if i == 0 else "#eaf2fb"}" stroke="{ORANGE if i == 0 else NAVY}"/>')
        s.append(f'<circle cx="46" cy="{y+13}" r="9.5" fill="{ORANGE if i == 0 else NAVY}"/>' + _t(46, y + 17, tag, 10.5, "#fff", True))
        s.append(_t(63, y + 17, tx, 11, NAVY, anchor="start"))
        if i < len(items) - 1:
            s.append(f'<line x1="{w/2-90}" y1="{y+27}" x2="{w/2-90}" y2="{y+43}" stroke="{ORANGE}" stroke-width="2"/>')
            s.append(f'<path d="M{w/2-94.5},{y+41} L{w/2-90},{y+49} L{w/2-85.5},{y+41} z" fill="{ORANGE}"/>')
            s.append(_t(w / 2 - 78, y + 42, links[i], 10, ORANGE, True, "start"))
    return _svg(w, top + 50 * len(items) - 20, "".join(s))


# ---------- TSSC-SSCCLEAN-V1 (21 Dec 2026) ----------
# Some reasoning chapters were written for the UP Police courses too. The SSC study-notes pages and the
# daily SSC Telegram PDFs show them with every UP Police SI / Constable mention taken out; the UP Police
# notes pages (pyq-kits/up-notes) still read the full text.
_UP_LINE = re.compile(r'<b>UP (?:Police|पुलिस) (?:Constable|SI|कांस्टेबल):</b>.*?[.।](?:\s+|(?=</div>))(?=<b>|[A-Zअ-ह]|</div>)', re.S)
_UP_SWAP = [
    (" (UP SI favourite)", ""), (" (UP SI में खूब)", ""), (" (UP SI)", ""),
    ("<li>In UP Police papers series questions come in bulk (about 7). Do all of them in one go — they are the quickest marks in reasoning.</li>", ""),
    ("<li>UP पुलिस के पेपर में श्रेणी के प्रश्न थोक में आते हैं (लगभग 7)। इन्हें एक साथ हल कीजिए — तर्कशक्ति के सबसे तेज़ अंक यहीं हैं।</li>", ""),
    ("they repeat in UP Police papers", "they repeat in exams"), ("UP पुलिस पेपर में बार-बार आती है", "परीक्षाओं में बार-बार आती है"),
    ("UP SI figures: letters", "In figure questions, letters"), ("UP SI की आकृतियाँ: ", "आकृति वाले प्रश्न: "),
    ("UP SI often uses", "Some papers use"), ("UP SI अक्सर", "कुछ पेपर"),
    ("UP SI figures often add", "Some figures add"), ("UP SI की आकृतियों में अक्सर", "कुछ आकृतियों में"),
]
def ssc_clean(html_text):
    t = _UP_LINE.sub("", html_text)
    for a, b in _UP_SWAP:
        t = t.replace(a, b)
    return t
