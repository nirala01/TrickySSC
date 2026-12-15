# figures of 14 Mar 2026 Shift 1: python3 2026/s1/cut.py <folder with page PNGs pNN.png>
import sys, os
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../../tools')
from cutlib import cut, grid
from tables import table, render, venn7
P, O = sys.argv[1], H + '/fig/'
pg = lambda n: f'{P}/p{n:02d}.png'
cut(pg(18), (92, 1108, 684, 1445), O + 'Q116_stem.png', width=800, erase=[(448, 1348, 458, 1358), (680, 1108, 700, 1445)])
cut(pg(24), (88, 1060, 295, 1150), O + 'Q144_stem.png', width=340)
for i, b in enumerate([(112, 1180, 275, 1215), (375, 1160, 545, 1204), (632, 1148, 798, 1186), (886, 1140, 1052, 1176)], 1): cut(pg(24), b, O + f'Q144_opt{i}.png', width=270, rot=(0.6, -1.2, -0.6, -0.6)[i - 1])
cut(pg(26), (124, 1084, 385, 1230), O + 'Q156_stem.png', width=440)
for i, b in enumerate([(135, 1268, 330, 1304), (385, 1262, 590, 1298), (640, 1264, 840, 1300), (895, 1262, 1096, 1298)], 1): cut(pg(26), b, O + f'Q156_opt{i}.png', width=300)
Y = ['2020', '2021', '2022', '2023', '2024']
T101 = table([[('राज्य / State', 'rowspan=3'), ('वर्ष / Year', 'colspan=10')], [(y, 'colspan=2') for y in Y], ['उपस्थित / App.', 'उत्तीर्ण / Qual.'] * 5,
 'MP 4500 690 5500 860 6900 960 7800 556 6500 1665'.split(), 'KAR 5000 980 8100 950 9490 1220 9600 984 5800 1450'.split(), 'PUN 6200 900 7700 620 8600 990 6550 1546 1970 1350'.split(),
 'DEL 3500 860 9600 760 6500 880 5800 1456 4920 655'.split(), 'RAJ 4800 560 8400 940 8500 1150 4800 645 6940 565'.split()], 3)
T113 = table([[('वर्ष / Year', 'rowspan=2'), ('व्यय मद / Item of Expenditure', 'colspan=5')], ['वेतन /<br>Salary', 'ईंधन और परिवहन /<br>Fuel and Transport', 'बोनस /<br>Bonus', 'ऋणों पर ब्याज /<br>Interest on Loans', 'कर /<br>Taxes'],
 '2019 250 85 2.50 21.2 73'.split(), '2020 320 122 3.52 34.3 113'.split(), '2021 345 111 3.54 43.6 88'.split(), '2022 364 147 3.66 32.5 98'.split(), '2023 435 159 3.78 39.9 108'.split()], 2)
T121 = table([[('वार्षिक विपणन बजट / ANNUAL MARKETING BUDGET', 'colspan=2')], ['चैनल / Channels', 'प्रतिशत / Percentage'], ['पब्लिक रिलेशन / Public Relations', '15%'], ['इवेंट्स / Events', '15%'], ['डिजिटल मार्केटिंग / Digital Marketing', '28%'], ['प्रिंट मीडिया / Print Media', '18%'], ['TV', '24%']], 2)
T122 = table([[('शाखाएँ / Branches', 'rowspan=2'), ('वर्ष / Year', 'colspan=2')], ['2024', '2025'], 'C1 50 100'.split(), 'C2 150 200'.split(), 'C3 25 100'.split(), 'C4 96 100'.split(), 'C5 35 50'.split()], 2)
V123 = '<svg width=300 height=220 fill=none stroke=#000 stroke-width=2 font-size=20><circle cx=110 cy=125 r=85 /><circle cx=190 cy=125 r=85 /><g fill=#000 stroke=none text-anchor=middle><text x=85 y=28>JEE</text><text x=215 y=28>NEET</text><text x=65 y=132>120</text><text x=150 y=132>40</text><text x=235 y=132>80</text></g></svg>'
V100 = '<svg width=440 height=270 fill=none stroke=#000 stroke-width=2 font-size=19><rect x=150 y=70 width=150 height=165 /><rect x=70 y=120 width=310 height=65 /><path d="M110 120V70M225 70V35" /><g fill=#000 stroke=none text-anchor=middle><text x=225 y=24>संगीतकार / Musicians</text><text x=72 y=62>गायक / Singers</text><text x=225 y=102>15</text><text x=110 y=160>23</text><text x=225 y=160>56</text><text x=340 y=160>37</text><text x=225 y=217>18</text></g></svg>'
V134 = '<svg width=560 height=270 fill=none stroke=#000 stroke-width=2 font-size=19><circle cx=95 cy=105 r=80 /><path d="M190 12L292 112L190 214L84 112Z" /><rect x=45 y=125 width=225 height=115 rx=24 /><circle cx=335 cy=50 r=22 /><path d="M335 92L362 122L335 152L308 122Z" /><rect x=302 y=180 width=66 height=32 rx=15 /><g fill=#000 stroke=none><g text-anchor=middle><text x=62 y=85>18</text><text x=128 y=98>8</text><text x=205 y=80>20</text><text x=78 y=158>7</text><text x=146 y=147>5</text><text x=205 y=158>10</text><text x=125 y=226>25</text></g><text x=385 y=56>चेरी / Cherries</text><text x=385 y=128>केले / Bananas</text><text x=385 y=202>सेब / Apples</text></g></svg>'
render([(V100, O + 'Q100_stem.png'), (V134, O + 'Q134_stem.png'), (venn7(), O + 'Q111_stem.png'), (venn7(), O + 'Q117_stem.png'), (T101, O + 'Q101_stem.png'), (T113, O + 'Q113_stem.png'), (T121, O + 'Q121_stem.png'), (T122, O + 'Q122_stem.png'), (V123, O + 'Q123_stem.png')])
