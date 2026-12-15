# figures of 15 Mar 2026 Shift 1, all redrawn (the scan carries pencil marks): python3 2026/s3/cut.py
import sys, os
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../../tools')
from cutlib import grid
from tables import table, render, venn7
O = H + '/fig/'
svg = lambda w, h, b: f'<svg width={w} height={h} fill=none stroke=#000 stroke-width=2 font-size=19>{b}</svg>'
def t(items, a='middle', fs=''): return f'<g fill=#000 stroke=none text-anchor={a} {f"font-size={fs}" if fs else ""}>' + ''.join(f'<text x={x} y={y}>{s}</text>' for x, y, s in items) + '</g>'
c = lambda *cs: ''.join(f'<circle cx={x} cy={y} r={r} />' for x, y, r in cs)
TWO = {'in+out': c((60, 60, 50), (60, 60, 22), (143, 60, 22)), 'conc': c((70, 60, 55), (70, 60, 37), (70, 60, 19)), 'two': c((70, 60, 55), (47, 60, 20), (93, 60, 20)), 'sep': c((30, 60, 22), (85, 60, 22), (140, 60, 22))}
V85, V86 = ['in+out', 'conc', 'two', 'sep'], ['conc', 'two', 'sep', 'in+out']
V89 = svg(640, 330, '<rect x=250 y=72 width=131 height=127 /><rect x=143 y=148 width=238 height=89 /><path d="M331 80L234 193L331 302L423 190Z" /><ellipse cx=420 cy=193 rx=95 ry=64 />'
    '<path d="M305 72V45M163 148V122M444 131V104M306 277H278" />' + t([(281, 108, 7), (300, 178, 2), (354, 178, 4), (401, 198, 5), (460, 198, 8), (302, 225, 1), (352, 222, 6), (200, 198, 9), (331, 270, 3), (305, 38, 'डॉक्टर / Doctors'), (120, 115, 'शिक्षक / Teachers'), (490, 97, 'इंजीनियर / Engineers')]) + t([(272, 283, 'वकील / Lawyers')], 'end'))
V121 = svg(470, 330, c((170, 100, 72), (268, 106, 72), (218, 185, 72)) + t([(150, 80, 9), (290, 80, 8), (219, 92, 7), (219, 132, 4), (181, 157, 12), (257, 160, 6), (218, 215, 18), (218, 290, 'Diet plan'), (218, 315, 'आहार योजना')]) + t([(85, 80, 'Gym'), (85, 104, 'जिम')], 'end') + t([(350, 86, 'Yoga'), (350, 110, 'योग')], 'start'))
V125 = svg(460, 300, '<path d="M187 10L8 200H364Z" />' + c((340, 125, 102)) + '<rect x=121 y=121 width=275 height=161 />' + t([(172, 108, 'A'), (153, 173, 'B'), (278, 173, 'D'), (308, 78, 'E'), (376, 165, 'F'), (153, 250, 'S')]))
D = '<defs><marker id=a viewBox="0 0 10 10" refX=9 refY=5 markerWidth=7 markerHeight=7 orient=auto><path d="M0 0L10 5L0 10" fill=none stroke=#000 stroke-width=1.5 /></marker></defs>'
V143 = svg(560, 390, D + '<rect x=10 y=10 width=115 height=115 /><path d="M255 12V125H365Z" /><path d="M145 70H225" marker-end="url(#a)" /><path d="M306 148V248" marker-end="url(#a)" /><path d="M255 262V375H365Z" /><circle cx=290 cy=330 r=9 /><path d="M299 330H375" marker-end="url(#a)" /><path d="M230 325H150" marker-end="url(#a)" /><rect x=10 y=260 width=115 height=115 />'
    + t([(67, 324, '?')]) + t([(330, 40, 'मुड़ा हुआ कागज़'), (330, 66, 'Paper folded'), (385, 324, 'छेद किया'), (385, 350, 'Cut hole')], 'start'))
Y = lambda v: 300 - v * .055
VAL = [1000, 1500, 1350, 2000, 1800, 3400, 3900]
V148 = svg(700, 375, ''.join(f'<path d="M95 {Y(v)}H680" stroke-width=1.4 />' for v in range(0, 4501, 500)) + ''.join(f'<rect x={120 + 82 * i} y={Y(v)} width=32 height={v * .055} fill=#000 />' for i, v in enumerate(VAL))
    + t([(88, Y(v) + 6, v) for v in range(0, 4501, 500)], 'end', 17) + t([(136 + 82 * i, 324, 2000 + i) for i in range(7)] + [(390, 30, 'बिक्री / SALES'), (390, 358, 'वर्ष / Year')]) + '<text transform="translate(24 180) rotate(-90)" text-anchor=middle fill=#000 stroke=none>लाभ (₹ में) / Profit (in ₹)</text>')
T151 = table([['रंग / Colours', 'लोगों की संख्या / Number of people'], ['लाल / Red', '10'], ['नीला / Blue', '13'], ['हरा / Green', '24'], ['पीला / Yellow', '5'], ['अन्य / Others', '8']])
S = {'': '', 'X': 'scaleX(-1)', 'Y': 'scaleY(-1)', 'R': 'scale(-1,-1)'}
W = lambda parts: '<div style="font:30px Liberation Sans;white-space:nowrap">' + ''.join(f'<span style="display:inline-block;margin:0 4px;transform:{S[m]}">{ch}</span>' for s, m in parts for ch in (s[::-1] if m in ('X', 'R') else s)) + '</div>'
hat = lambda x1, y1, x2, y2, dx, dy, n: f'<path d="M{x1} {y1}L{x2} {y2}' + ''.join(f'M{x1 + (x2 - x1) * k / n} {y1 + (y2 - y1) * k / n}l{dx} {dy}' for k in range(n + 1)) + '" />'
S135 = svg(290, 125, hat(14, 48, 275, 48, -8, 12, 18) + '<text x=40 y=36 font-size=30 letter-spacing=9 fill=#000 stroke=none>radiant</text>' + t([(140, 105, '?')]))
S159 = svg(390, 200, hat(290, 30, 290, 165, 12, -8, 12) + '<text x=10 y=106 font-size=30 letter-spacing=9 fill=#000 stroke=none>carnivorous</text>' + t([(290, 22, 'X'), (290, 190, 'Y'), (350, 106, '?')]))
O135 = [[('radiant', 'X')], [('radiant', 'Y')], [('rad', 'Y'), ('ia', ''), ('nt', 'Y')], [('radi', 'Y'), ('ant', '')]]
O159 = [[('car', 'Y'), ('ni', ''), ('r', 'X'), ('ovo', ''), ('us', 'Y')], [('carnivorous', 'R')], [('carnivorous', 'X')], [('carnivorous', 'Y')]]
J = [(V89, 'Q89_stem'), (venn7(), 'Q90_stem'), (V121, 'Q121_stem'), (V125, 'Q125_stem'), (S135, 'Q135_stem'), (V143, 'Q143_stem'), (V148, 'Q148_stem'), (T151, 'Q151_stem'), (S159, 'Q159_stem')]
for q, v in ((85, V85), (86, V86)): J += [(svg(180, 120, TWO[k]), f'Q{q}_opt{i}') for i, k in enumerate(v, 1)]
for q, v in ((135, O135), (159, O159)): J += [(W(p), f'Q{q}_opt{i}') for i, p in enumerate(v, 1)]
render([(h, f'{O}{n}.png') for h, n in J])
for q in (85, 86): grid(None, [f'{O}Q{q}_opt{i}.png' for i in range(1, 5)], f'{O}Q{q}_stem.png')
