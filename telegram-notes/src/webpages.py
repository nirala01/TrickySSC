"""TSSC-TGNOTES-V1 website side: notes pages, study-notes hub and sitemap.

publish(root, slug)  -> builds <slug>-notes.html and <slug>-notes-hi.html from the chapter module,
                        marks the chapter live on ssc-cgl-study-notes.html and adds both to sitemap.xml.
                        For chapters that already had a notes page (hub = None), it only adds a
                        "Tricky Notes PDF" box to the existing English and Hindi pages.
Pure Python (no Chrome needed), so it runs inside GitHub Actions.
"""
import os, re, json, html as H, datetime
from lib import SUBJECT_LABEL, ssc_clean

SITE = "https://trickyssc.com/"
PDF_URL = "/telegram-notes/pdf/{slug}-{lang}.pdf"
HUB = "ssc-cgl-study-notes.html"
SECTION_ICON = {"computer": "&#128187;"}
SECTION_NAME = {"computer": "Computer Knowledge"}

EXTRA_CSS = """
.tn h2{background:var(--navy);color:#fff;font-size:19px;padding:9px 14px;border-radius:8px;margin:30px 0 12px}
.tn h3{color:var(--navy);font-size:17px;margin:20px 0 6px}
.tn table{width:100%;border-collapse:collapse;margin:12px 0;background:#fff;font-size:15px}
.tn th,.tn td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
.tn th{background:var(--navy);color:#fff}
.tn tr:nth-child(even) td{background:#f4f7fb}
.tn .box{border-left:4px solid;border-radius:8px;padding:10px 14px;margin:12px 0}
.tn .box .t{display:block;font-weight:700;font-size:13px;letter-spacing:.04em;text-transform:uppercase;margin-bottom:3px}
.tn .key{background:#fff3ea;border-color:#F26B1D}.tn .key .t{color:#c2500f}
.tn .trick{background:var(--blue);border-color:var(--blue-b)}.tn .trick .t{color:var(--blue-b)}
.tn .ex{background:var(--green);border-color:var(--green-b)}.tn .ex .t{color:var(--green-b)}
.tn .trap{background:var(--red);border-color:var(--red-b)}.tn .trap .t{color:var(--red-b)}
.tn .fig{text-align:center;margin:10px 0;overflow-x:auto}.tn .fig svg{max-width:100%;height:auto}
.tn .f{font-family:Consolas,monospace}
.tn .steps{counter-reset:s;list-style:none;padding-left:0}
.tn .steps li{counter-increment:s;padding-left:34px;position:relative;margin:7px 0}
.tn .steps li:before{content:counter(s);position:absolute;left:0;top:2px;background:#F26B1D;color:#fff;font-weight:700;border-radius:50%;width:23px;height:23px;text-align:center;font-size:13px;line-height:23px}
.tn .q{margin:9px 0}.tn .ans{background:#eef2f8;border-radius:8px;padding:10px 14px;margin-top:12px}
.pdfbox{display:flex;flex-wrap:wrap;gap:10px;align-items:center;background:#fff;border:1px solid var(--line);border-left:4px solid #F26B1D;border-radius:8px;padding:12px 14px;margin:18px 0}
.pdfbox b{flex:1 1 220px}
.pdfbox a{background:#F26B1D;color:#fff;text-decoration:none;font-weight:700;border-radius:6px;padding:7px 14px;font-size:14px}
.pdfbox a.tg{background:#229ED9}
@media(max-width:640px){.tn table{font-size:13.5px}.tn th,.tn td{padding:6px 7px}}
"""

TXT = {
  "en": {"crumb": '<a href="/index.html">Home</a> › <a href="/study-notes.html">Study Notes</a> › <a href="/ssc-cgl-study-notes.html">SSC CGL Notes</a>',
         "badge": "Tricky Notes", "lang_link": "हिन्दी में पढ़ें →", "other": "-hi",
         "pdf": "Download these Tricky Notes as PDF", "pdf_en": "English PDF", "pdf_hi": "हिंदी PDF", "tg": "Daily notes on Telegram",
         "practise": "Practise this chapter", "test": "Chapter tests", "test_s": "Level 1 and Level 2, with solutions",
         "all": "All study notes", "all_s": "Every SSC CGL chapter", "pyq": "CGL previous years", "pyq_s": "Real questions, shift by shift",
         "mock": "Full mock tests", "mock_s": "Practise it under time pressure",
         "foot": "TrickySSC — free SSC exam preparation. Tricky Notes of {t} for SSC CGL, CHSL, CPO and MTS.",
         "foot_link": "यही नोट्स हिन्दी में पढ़ें"},
  "hi": {"crumb": '<a href="/index.html">होम</a> › <a href="/study-notes.html">स्टडी नोट्स</a> › <a href="/ssc-cgl-study-notes.html">SSC CGL नोट्स</a>',
         "badge": "ट्रिकी नोट्स", "lang_link": "Read in English →", "other": "",
         "pdf": "ये ट्रिकी नोट्स PDF में डाउनलोड कीजिए", "pdf_en": "English PDF", "pdf_hi": "हिंदी PDF", "tg": "टेलीग्राम पर रोज़ के नोट्स",
         "practise": "इस अध्याय का अभ्यास कीजिए", "test": "चैप्टर टेस्ट", "test_s": "लेवल 1 और लेवल 2, हल सहित",
         "all": "सभी स्टडी नोट्स", "all_s": "SSC CGL के सभी अध्याय", "pyq": "CGL पिछले वर्ष", "pyq_s": "असली प्रश्न, शिफ्ट-दर-शिफ्ट",
         "mock": "पूरे मॉक टेस्ट", "mock_s": "समय के दबाव में अभ्यास",
         "foot": "TrickySSC — निःशुल्क SSC परीक्षा तैयारी। SSC CGL, CHSL, CPO और MTS के लिए {t}।",
         "foot_link": "Read these notes in English"},
}


def _base_css(root):
    s = open(os.path.join(root, "ages-notes.html"), encoding="utf-8").read()
    return s[s.index("<style>") + 7: s.index("</style>")]


def _plain(t):
    return re.sub(r"\s*—\s*(Tricky Notes|ट्रिकी नोट्स)$", "", t)


def pdf_box(slug, lang):
    x = TXT[lang]
    return (f'<!-- TSSC-TGNOTES-PDF --><div class="pdfbox"><b>📘 {x["pdf"]}</b>'
            f'<a href="{PDF_URL.format(slug=slug, lang="en")}" download>{x["pdf_en"]}</a>'
            f'<a href="{PDF_URL.format(slug=slug, lang="hi")}" download>{x["pdf_hi"]}</a>'
            f'<a class="tg" href="https://t.me/trickyssc" target="_blank" rel="noopener">{x["tg"]}</a></div>')


def page(root, ch, lang, clean=True):
    """clean=False keeps the UP Police lines (pyq-kits/up-notes builds its own pages from this)."""
    x = TXT[lang]; slug = ch["slug"]
    name = f"{slug}-notes{'-hi' if lang == 'hi' else ''}.html"
    other = f"{slug}-notes{x['other']}.html"
    title = _plain(ch["title"][lang]); sub = ch["sub"][lang]
    subj = SUBJECT_LABEL[ch["subject"]][0 if lang == "en" else 1]
    seo_t = (f"{title} — Tricky Notes, Tricks & Practice for SSC CGL | TrickySSC" if lang == "en"
             else f"{title} — SSC CGL के लिए ट्रिकी नोट्स, ट्रिक्स और अभ्यास | TrickySSC")
    desc = (f"{title} notes for SSC CGL, CHSL and MTS: {sub[0].lower() + sub[1:]}." if lang == "en"
            else f"SSC CGL, CHSL और MTS के लिए {title} नोट्स: {sub}।")
    url = SITE + name
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": seo_t.replace(" | TrickySSC", ""), "description": desc, "inLanguage": lang, "url": url,
         "publisher": {"@type": "Organization", "name": "TrickySSC", "url": SITE}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": "Study Notes", "item": SITE + "study-notes.html"},
            {"@type": "ListItem", "position": 3, "name": "SSC CGL Notes", "item": SITE + HUB},
            {"@type": "ListItem", "position": 4, "name": title, "item": url}]}]}
    sec = (ch.get("hub") or {}).get("section", "quant")
    tiles = (f'<a class="tile" href="{ch["test"]}"><b>{x["test"]}</b><span>{title} — {x["test_s"]}</span></a>'
             f'<a class="tile" href="{HUB}#{sec}"><b>{x["all"]}</b><span>{x["all_s"]}</span></a>'
             f'<a class="tile" href="ssc-cgl-pyq.html"><b>{x["pyq"]}</b><span>{x["pyq_s"]}</span></a>'
             f'<a class="tile" href="ssc-cgl-mock-test.html"><b>{x["mock"]}</b><span>{x["mock_s"]}</span></a>')
    out = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<script src="/tssc-dark.js"></script><!-- TSSC-DARK-V1: dark mode (Off by default) -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(seo_t)}</title>
<meta name="description" content="{H.escape(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE}{slug}-notes.html">
<link rel="alternate" hreflang="hi" href="{SITE}{slug}-notes-hi.html">
<link rel="alternate" hreflang="x-default" href="{SITE}{slug}-notes.html">
<meta property="og:type" content="article">
<meta property="og:site_name" content="TrickySSC">
<meta property="og:title" content="{H.escape(seo_t.replace(' | TrickySSC', ''))}">
<meta property="og:description" content="{H.escape(desc)}">
<meta property="og:url" content="{url}">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-3MMDNVBJQN"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-3MMDNVBJQN');</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<!-- TSSC-TGNOTES-V1: built from telegram-notes/src/chapters -->
<style>{_base_css(root)}{EXTRA_CSS}</style>
</head>
<body>
<header class="mast">
  <div class="langbar"><a href="{other}">{x["lang_link"]}</a></div>
  <div class="inner">
    <div class="crumb">{x["crumb"]}</div>
    <span class="badge">{x["badge"]}</span>
    <h1>{title}</h1>
    <p>{sub} · {subj}</p>
  </div>
</header>

<div class="wrap">
{pdf_box(slug, lang)}
<div class="tn">
{ssc_clean(ch[lang]) if clean else ch[lang]}
</div>

<h2 class="sec">{x["practise"]}</h2>
<div class="tiles">{tiles}</div>

<footer>
  <p>{x["foot"].format(t=title)}</p>
  <p><a href="{other}">{x["foot_link"]}</a></p>
</footer>

</div>
<script src="/tssc-getapp.js" defer></script>
</body>
</html>
"""
    open(os.path.join(root, name), "w", encoding="utf-8").write(out)
    return name


def _live_li(icon, name, slug):
    return (f'<li class="topic live"><span class="t-ico">{icon}</span><span class="t-name">{H.escape(name, quote=False)}</span>'
            f'<span class="t-btns"><a class="t-btn en" href="/{slug}-notes.html">English</a>'
            f'<a class="t-btn hi" href="/{slug}-notes-hi.html">हिंदी</a></span></li>')


def update_hub(root, ch):
    hub = ch["hub"]; p = os.path.join(root, HUB)
    s = open(p, encoding="utf-8").read()
    sec = hub["section"]
    if f'id="{sec}"' not in s:  # new subject block (Computer) after the GK block
        block = (f'  <details class="subj" id="{sec}">\n    <summary>\n      <span class="s-ico">{SECTION_ICON.get(sec, "&#128214;")}</span>\n'
                 f'      <span class="s-name">{SECTION_NAME.get(sec, sec.title())}</span>\n      <span class="s-count">0 chapters</span>\n'
                 f'      <span class="s-arrow">&#9662;</span>\n    </summary>\n    <ul class="topics">\n    </ul>\n'
                 f'    <div class="s-foot">Notes for this subject are on the way.</div>\n  </details>\n')
        gk_end = s.index("</details>", s.index('id="gk"')) + len("</details>\n")
        s = s[:gk_end] + block + s[gk_end:]
    a = s.index(f'id="{sec}"'); b = s.index("</details>", a)
    part = s[a:b]
    want = H.unescape(hub["name"]).strip()
    li_new = _live_li(hub["icon"], hub["name"], ch["slug"])
    found = False
    def repl(m):
        nonlocal found
        if H.unescape(m.group(1)).strip() == want:
            found = True
            return li_new
        return m.group(0)
    part = re.sub(r'<li class="topic[^"]*"><span class="t-ico">.*?</span><span class="t-name">(.*?)</span>.*?</li>', repl, part)
    if not found:
        i = part.rindex("</ul>")
        part = part[:i] + "  " + li_new + "\n    " + part[i:]
    n = part.count('<li class="topic')
    part = re.sub(r'<span class="s-count">\d+ chapters?</span>', f'<span class="s-count">{n} chapter{"s" if n != 1 else ""}</span>', part)
    part = part.replace("Notes for this subject are on the way.",
                        'New chapters go live every day with the daily Tricky Notes — '
                        '<a href="https://t.me/trickyssc" target="_blank" rel="noopener">follow on Telegram</a>.')
    s = s[:a] + part + s[b:]
    open(p, "w", encoding="utf-8").write(s)


def update_sitemap(root, slug, day):
    p = os.path.join(root, "sitemap.xml"); s = open(p, encoding="utf-8").read()
    changed = False
    for name in (f"{slug}-notes.html", f"{slug}-notes-hi.html"):
        loc = SITE + name
        if f"<loc>{loc}</loc>" in s:
            continue
        entry = (f"  <url>\n    <loc>{loc}</loc>\n"
                 f'    <xhtml:link rel="alternate" hreflang="en" href="{SITE}{slug}-notes.html"/>\n'
                 f'    <xhtml:link rel="alternate" hreflang="hi" href="{SITE}{slug}-notes-hi.html"/>\n'
                 f"    <lastmod>{day}</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>0.8</priority>\n  </url>\n")
        i = s.rindex("</urlset>")
        s = s[:i] + entry + s[i:]; changed = True
    if changed:
        open(p, "w", encoding="utf-8").write(s)


def add_pdf_box_existing(root, ch):
    for lang, name in (("en", ch["notes"]), ("hi", ch["notes"].replace(".html", "-hi.html"))):
        p = os.path.join(root, name)
        if not os.path.exists(p):
            continue
        s = open(p, encoding="utf-8").read()
        if "TSSC-TGNOTES-PDF" in s:
            continue
        css = "<style>" + "\n".join(l for l in EXTRA_CSS.splitlines() if l.startswith(".pdfbox")) + "</style>"
        s = s.replace("</head>", css + "\n</head>", 1)
        s = s.replace('<div class="wrap">', '<div class="wrap">\n' + pdf_box(ch["slug"], lang), 1)
        open(p, "w", encoding="utf-8").write(s)


def publish(root, ch, day):
    if ch.get("hub"):
        page(root, ch, "en"); page(root, ch, "hi")
        update_hub(root, ch)
        update_sitemap(root, ch["slug"], day)
    else:
        add_pdf_box_existing(root, ch)
