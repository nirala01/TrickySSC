"""Tricky SSC daily chapter notes - HTML template, diagrams and PDF rendering.

Each chapter module in chapters/ defines CHAPTER = {slug, subject, title, sub, en, hi, quiz, caption}.
Rendering uses headless Chrome (Playwright) so Hindi (Devanagari) shapes correctly.
"""
import math, html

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
{ch[lang]}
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
