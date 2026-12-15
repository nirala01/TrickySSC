# figures of 15 Mar 2026 Shift 2, all redrawn (the scan carries pencil marks): python3 2026/s4/cut.py
import sys, os
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../../tools')
from tables import table, render, venn7
O = H + '/fig/'
svg = lambda w, h, b: f'<svg width={w} height={h} fill=none stroke=#000 stroke-width=2 font-size=19>{b}</svg>'
t = lambda items, a='middle': f'<g fill=#000 stroke=none text-anchor={a}>' + ''.join(f'<text x={x} y={y}>{s}</text>' for x, y, s in items) + '</g>'
V81 = svg(490, 265, '<rect x=142 y=30 width=139 height=138 /><path d="M213 40V168H340Z" /><path d="M213 102L268 130V188L213 216L157 188V130Z" /><path d="M112 45H142M291 118H325M256 194V226" />'
    + t([(177, 78, 14), (236, 98, 3), (184, 148, 5), (241, 148, 6), (298, 160, 10), (213, 196, 12), (256, 246, 'रूसी / Russian')]) + t([(106, 51, 'हिन्दी / Hindi')], 'end') + t([(331, 124, 'अंग्रेज़ी / English')], 'start'))
V93 = svg(640, 330, '<rect x=250 y=72 width=131 height=127 /><rect x=143 y=148 width=238 height=89 /><path d="M331 80L234 193L331 302L423 190Z" /><ellipse cx=420 cy=193 rx=95 ry=64 />'
    '<path d="M305 72V45M163 148V122M444 131V104M306 277H278" />' + t([(281, 108, 8), (300, 178, 2), (354, 178, 4), (401, 198, 5), (460, 198, 9), (302, 225, 1), (352, 222, 6), (200, 198, 7), (331, 270, 3), (305, 38, 'नर्स / Nurses'), (120, 115, 'पत्रकार / Journalists'), (490, 97, 'बैंकर / Bankers')]) + t([(272, 283, 'न्यायाधीश / Judges')], 'end'))
V118 = svg(310, 210, '<rect x=28 y=50 width=97 height=97 /><ellipse cx=135 cy=102 rx=67 ry=87 /><path d="M76 147L180 41L284 147Z" />' + t([(48, 112, 'a'), (95, 88, 'e'), (143, 45, 'g'), (112, 138, 'f'), (168, 118, 'd'), (218, 132, 'c'), (132, 176, 'b')]))
R = lambda *r: [x.split() for x in r]
T90 = table([[('छात्र / Student', 'rowspan=3'), ('विषय (अधिकतम अंक) / Subject (Maximum Marks)', 'colspan=6')], ['गणित<br>Math', 'रसायन विज्ञान<br>Chemistry', 'भौतिकी<br>Physics', 'भूगोल<br>Geography', 'इतिहास<br>History', 'कंप्यूटर विज्ञान<br>Computer Science'], ['(100)'] * 6]
    + [[n] + v.split() for n, v in (('अरुण / Arun', '95 66 91 62 73 88'), ('भव्या / Bhavya', '89 75 83 45 86 63'), ('विनी / Vinni', '86 89 76 72 93 84'), ('राज / Raj', '82 94 66 77 70 61'), ('मरधान / Mardhan', '79 82 80 96 55 99'))], 3)
T102 = table([[('परिणाम / Result', 'rowspan=2'), ('छात्रों की संख्या / No. of Students', 'colspan=4')], [f'अनुभाग {x}<br>Section {x}' for x in 'ABCD']] + [[n] + v.split() for n, v in (('दोनों परीक्षाओं में अनुत्तीर्ण छात्र<br>Students failed in both Exams', '29 25 19 24'),
    ('अर्धवार्षिक परीक्षा में अनुत्तीर्ण, लेकिन वार्षिक परीक्षा में उत्तीर्ण छात्र<br>Students failed in half-yearly, but passed in Annual Exams', '13 15 7 15'), ('अर्धवार्षिक परीक्षा में उत्तीर्ण, लेकिन वार्षिक परीक्षा में अनुत्तीर्ण छात्र<br>Students passed in half-yearly, but failed in Annual Exams', '8 19 6 17'),
    ('दोनों परीक्षाओं में उत्तीर्ण छात्र<br>Students passed in both Exams', '78 65 56 86'))], 2)
T130 = table([[('वार्षिक सैंडल बिक्री / ANNUAL SANDAL SALES', 'colspan=2')], ['पहली तिमाही / 1<sup>st</sup> Quarter', '20%'], ['दूसरी तिमाही / 2<sup>nd</sup> Quarter', '23%'], ['तीसरी तिमाही / 3<sup>rd</sup> Quarter', '27%'], ['चौथी तिमाही / 4<sup>th</sup> Quarter', '30%']])
mf = 'पुरुष : महिला<br>Males : Females'
T139 = table([[('राज्य<br>State', 'rowspan=3'), ('गरीबी रेखा से नीचे की जनसंख्या का प्रतिशत<br>Percentage of Population below the Poverty Line', 'rowspan=3'), ('पुरुषों और महिलाओं का अनुपात / Ratio of Males and Females', 'colspan=2')], ['गरीबी रेखा से नीचे<br>Below Poverty Line', 'गरीबी रेखा से ऊपर<br>Above Poverty Line'], [mf, mf]]
    + [[a, b, c.replace(':', ' : '), d.replace(':', ' : ')] for a, b, c, d in R('A 35 5:6 6:7', 'B 25 3:5 4:5', 'C 24 1:2 2:3', 'D 19 3:2 4:3', 'E 15 5:3 3:2')], 3)
T154 = table([['कौशल श्रेणी / Skill Category', 'कंपनी A<br>Company A', 'कंपनी B<br>Company B'], ['पाइथन प्रोग्रामिंग / Python Programming', '120', '90'], ['डेटा एनालिसिस (SQL) / Data Analysis (SQL)', '95', '95'], ['प्रोजेक्ट मैनेजमेंट / Project Management', '70', '85'], ['क्लाउड कंप्यूटिंग (AWS) / Cloud Computing (AWS)', '110', '140']])
S = {'': '', 'X': 'scaleX(-1)', 'Y': 'scaleY(-1)', 'R': 'scale(-1,-1)'}
W = lambda parts: '<div style="font:30px Liberation Sans;white-space:nowrap">' + ''.join(f'<span style="display:inline-block;margin:0 4px;transform:{S[m]}">{ch}</span>' for s, m in parts for ch in (s[::-1] if m in ('X', 'R') else s)) + '</div>'
hat = lambda x1, y1, x2, y2, dx, dy, n: f'<path d="M{x1} {y1}L{x2} {y2}' + ''.join(f'M{x1 + (x2 - x1) * k / n} {y1 + (y2 - y1) * k / n}l{dx} {dy}' for k in range(n + 1)) + '" />'
S124 = svg(360, 200, hat(260, 30, 260, 165, 12, -8, 12) + '<text x=10 y=106 font-size=30 letter-spacing=9 fill=#000 stroke=none>K7L9X2M</text>' + t([(260, 22, 'X'), (260, 190, 'Y'), (320, 106, '?')]))
S158 = svg(300, 125, hat(14, 48, 285, 48, -8, 12, 18) + '<text x=50 y=34 font-size=30 letter-spacing=9 fill=#000 stroke=none>serenity</text>' + t([(148, 105, '?')]))
O124 = [[('K7L9X', 'Y'), ('2M', '')], [('K7L9X2M', 'Y')], [('K7L9X2M', 'X')], [('K7L9X2M', 'R')]]
O158 = [[('serenity', 'Y')], [('serenity', 'X')], [('sere', 'Y'), ('nity', '')], [('serenity', 'R')]]
J = [(V81, 'Q81_stem'), (T90, 'Q90_stem'), (V93, 'Q93_stem'), (T102, 'Q102_stem'), (venn7(), 'Q109_stem'), (V118, 'Q118_stem'), (S124, 'Q124_stem'), (T130, 'Q130_stem'), (T139, 'Q139_stem'), (T154, 'Q154_stem'), (S158, 'Q158_stem')]
for q, v in ((124, O124), (158, O158)): J += [(W(p), f'Q{q}_opt{i}') for i, p in enumerate(v, 1)]
render([(h, f'{O}{n}.png') for h, n in J])
