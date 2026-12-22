# Clean bilingual tables / simple SVG figures -> PNG.  render(list of (html, out_png)); needs playwright + chrome
import base64, os
from playwright.sync_api import sync_playwright
F = os.environ.get('DEVA_FONT_DIR', '/home/claude/upsi/fnt/package/files')
def face(w): return f"@font-face{{font-family:Deva;font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(f'{F}/noto-sans-devanagari-devanagari-{w}-normal.woff2','rb').read()).decode()})}}"
CSS = lambda: face(400) + face(700) + "body{margin:0;background:#fff;font:17px 'Liberation Sans',Arial,Deva,sans-serif;color:#000}#x{display:inline-block;padding:8px}table{border-collapse:collapse}td,th{border:1.5px solid #000;padding:5px 12px;text-align:center}"
def table(rows, head=1):
    h = ''
    for i, r in enumerate(rows):
        h += '<tr>' + ''.join('<{0}{2}>{1}</{0}>'.format('th' if i < head else 'td', c if isinstance(c, str) else c[0], '' if isinstance(c, str) else ' ' + c[1]) for c in r) + '</tr>'
    return f'<table>{h}</table>'
def render(items):
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); pg = b.new_page(device_scale_factor=1.5, viewport={'width': 1200, 'height': 900}); css = CSS()
        for html, out in items:
            pg.set_content(f'<style>{css}</style><div id=x>{html}</div>'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(150); pg.locator('#x').screenshot(path=out); print(out)
        b.close()
# the seven standard Venn diagrams (a)-(g) printed in the SI papers
def venn7():
    c = [(0, [(60, 60, 55), (38, 48, 17), (80, 78, 17)]), (130, [(45, 60, 42), (90, 60, 42), (135, 60, 42)]), (325, [(50, 38, 36), (82, 62, 36), (50, 84, 36)]), (455, [(60, 60, 55), (48, 52, 23), (74, 66, 23)]),
         (585, [(24, 60, 22), (72, 60, 22), (120, 60, 22)]), (745, [(55, 60, 52), (55, 60, 23), (138, 60, 22)]), (915, [(60, 60, 55), (60, 60, 36), (60, 60, 18)])]
    s = ''
    for i, (dx, cs) in enumerate(c):
        s += ''.join(f'<circle cx={dx + x + 5} cy={y + 5} r={r} />' for x, y, r in cs)
        mid = dx + 5 + (min(x - r for x, y, r in cs) + max(x + r for x, y, r in cs)) / 2
        s += f'<text x={mid} y=150 fill=#000 stroke=none text-anchor=middle>({"abcdefg"[i]})</text>'
    return f'<svg width=1045 height=160 fill=none stroke=#000 stroke-width=2 font-size=21>{s}</svg>'
