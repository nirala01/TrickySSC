# figures of 14 Mar 2026 Shift 2, all redrawn (the scan carries pencil marks): python3 2026/s2/cut.py
import sys, os
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../../tools')
from cutlib import grid
from tables import table, render
O = H + '/fig/'
svg = lambda w, h, b: f'<svg width={w} height={h} fill=none stroke=#000 stroke-width=2 font-size=19>{b}</svg>'
t = lambda items, a='middle': f'<g fill=#000 stroke=none text-anchor={a}>' + ''.join(f'<text x={x} y={y}>{s}</text>' for x, y, s in items) + '</g>'
c = lambda *cs: ''.join(f'<circle cx={x} cy={y} r={r} />' for x, y, r in cs)
V99 = [c((70, 60, 55), (70, 60, 37), (70, 60, 19)), c((60, 60, 50), (60, 60, 22), (143, 60, 22)), c((70, 60, 55), (47, 60, 20), (93, 60, 20)), c((45, 60, 36), (90, 60, 36), (135, 60, 36))]
V100 = svg(620, 300, '<rect x=190 y=60 width=215 height=205 /><path d="M130 50V225H310Z" /><rect x=130 y=147 width=345 height=50 /><path d="M375 8L430 75L375 142L318 75Z" /><path d="M128 100H95M345 25H362M475 172H505M300 265V282" />' + t([(156, 125, 'D'), (160, 179, 'E'), (212, 179, 'H'), (325, 179, 'G'), (440, 179, 'B'), (345, 238, 'A'), (375, 50, 'C'), (374, 100, 'F'), (300, 298, 'गणित / Mathematics')]) + t([(93, 98, 'सामाजिक अध्ययन'), (93, 120, '/ Social Studies')], 'end').replace('<g ', '<g font-size=12 ') + t([(340, 30, 'रसायन विज्ञान / Chemistry')], 'end') + t([(510, 178, 'भौतिकी / Physics')], 'start').replace('<g ', '<g font-size=14 '))
V107 = svg(470, 300, '<rect x=130 y=20 width=165 height=165 /><path d="M215 35V185H365Z" /><path d="M215 98L280 132V206L215 240L152 206V132Z" /><path d="M105 40H130M327 148H352M262 216V262" />' + t([(160, 70, 14), (231, 86, 3), (184, 165, 5), (245, 165, 6), (315, 178, 10), (215, 220, 12), (262, 282, 'रूसी / Russians')]) + t([(102, 46, 'भारतीय / Indians')], 'end').replace('<g ', '<g font-size=13 ') + t([(356, 154, 'अमेरिकी / Americans')], 'start').replace('<g ', '<g font-size=11 '))
V118 = svg(560, 215, '<rect x=10 y=35 width=225 height=80 /><circle cx=235 cy=80 r=68 /><path d="M203 60L130 200H290Z" /><rect x=340 y=20 width=66 height=30 /><circle cx=373 cy=95 r=22 /><path d="M373 135L346 182H400Z" />' + t([(90, 82, 2), (184, 64, 6), (258, 64, 5), (203, 104, 1), (222, 140, 7), (180, 180, 4), (312, 145, 3)]) + t([(420, 42, 'भारतीय / Indian'), (420, 101, 'लंबा / Tall'), (420, 168, 'गोरा / Fair')], 'start'))
T = lambda *r: [x.split() for x in r]
T103 = '<b>मोबाइल फ़ोन की बिक्री (हज़ारों में) / Mobile Phone Sales (in Thousands), March–May 2024</b><br><br>' + table([['ब्रांड / Brand', 'मार्च / March', 'अप्रैल / April', 'मई / May'], ['सैमसंग / Samsung', '87', '81', '95'], ['एप्पल / Apple', '90', '95', '97'], ['ज़िओमी / Xiaomi', '55', '65', '70'], ['ओप्पो / Oppo', '66', '58', '69']])
T126 = table([[('उत्पाद / Product', 'rowspan=2'), ('वर्ष / Year', 'colspan=2')], ['2022', '2023'], ['लिपस्टिक / Lipstick', '20.15', '48.17'], ['कंडीशनर / Conditioner', '5.93', '38.22'], ['टैल्कम पाउडर / Talcum Powder', '14.97', '29.14'], ['शैम्पू / Shampoo', '7.88', '12.21'], ['नेल इनेमल / Nail Enamel', '5.01', '10.65']], 2)
T128 = table([[('शाखाएँ / Branches', 'rowspan=2'), ('वर्ष / Year', 'colspan=2')], ['2024', '2025']] + T('C1 50 100', 'C2 150 200', 'C3 25 100', 'C4 96 100', 'C5 35 50'), 2)
T138 = table([['वर्ष / Year'] + [f'कंपनी {i}<br>Company {i}' for i in range(1, 6)]] + T('2019 120 100 90 130 80', '2020 110 140 110 140 110', '2021 160 150 130 130 180', '2022 180 170 140 150 200', '2023 200 190 160 170 160', '2024 170 200 190 200 140'))
W = lambda parts: '<div style="font:30px Liberation Sans;letter-spacing:9px;white-space:nowrap">' + ''.join(f'<span style="display:inline-block;transform:scale{a}(-1)">{s}</span>' if a else f'<span>{s}</span>' for s, a in parts) + '</div>'
hat = lambda x1, y1, x2, y2, dx, dy, n: f'<path d="M{x1} {y1}L{x2} {y2}' + ''.join(f'M{x1 + (x2 - x1) * k / n} {y1 + (y2 - y1) * k / n}l{dx} {dy}' for k in range(n + 1)) + '" />'
S154 = svg(330, 190, hat(230, 30, 230, 160, 12, -8, 12) + t([(230, 22, 'X'), (230, 182, 'Y'), (290, 106, '?')])) .replace('<svg ', '<svg style="display:block" ').replace('</svg>', '<text x=10 y=106 font-size=30 letter-spacing=9 fill=#000 stroke=none>resemble</text></svg>')
S157 = svg(300, 130, hat(10, 50, 285, 50, -8, 12, 18) + '<text x=28 y=38 font-size=30 letter-spacing=9 fill=#000 stroke=none>L4NP9X6</text>' + t([(140, 105, '?')]))
O154 = [[('resemble', 'Y')], [('resem', ''), ('b', 'X'), ('l', ''), ('e', 'X')], [('rese', 'Y'), ('mble', 'X')], [('resemble', 'X')]]
O157 = [[('L4NP9X6', 'Y')], [('L4NP9X6', 'X')], [('L4NP9X', 'Y'), ('6', '')], [('L4NP9X6', '')]]
J = [(V100, 'Q100_stem'), (T103, 'Q103_stem'), (V107, 'Q107_stem'), (V118, 'Q118_stem'), (T126, 'Q126_stem'), (T128, 'Q128_stem'), (T138, 'Q138_stem'), (S154, 'Q154_stem'), (S157, 'Q157_stem')]
J += [(svg(180, 120, b), f'Q99_opt{i}') for i, b in enumerate(V99, 1)] + [(W(p), f'Q154_opt{i}') for i, p in enumerate(O154, 1)] + [(W(p), f'Q157_opt{i}') for i, p in enumerate(O157, 1)]
render([(h, f'{O}{n}.png') for h, n in J])
grid(None, [f'{O}Q99_opt{i}.png' for i in range(1, 5)], O + 'Q99_stem.png')
