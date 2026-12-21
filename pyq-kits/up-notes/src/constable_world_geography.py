# Sheet 7: विश्व का भूगोल / World Geography, UP Police Constable, English and Hindi, full coverage.
# Built like making_constitution.py. Run from pyq-kits/up-notes/src. Part 1 = full coverage; Part 2 = asked and likely.
import core,sys,os
from core import *
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from wg_cov1 import P as PP
from wg_cov2 import R
from wg_cov3 import X
import wg_old as O
core.CSS+='thead{break-after:avoid}tr{break-inside:avoid}tbody tr:first-child{break-before:avoid}.tight th,.tight td{padding:2px 6px!important}'
core.CSS+="\n.tg.l{background:#ece4fb;color:#5b2ca0}.part{background:#1F2A44;color:#fff;font-weight:700;font-size:12pt;padding:5px 11px;border-radius:7px;margin:12px 0 4px;border-left:7px solid #F26B1D;break-after:avoid}"
core.CSS+="\nh3{font-size:10.5pt;color:#1F2A44;margin:6px 0 3px;break-after:avoid}"
_t=core.tag
def tag(r,l,c=''):
    if r=='*': return '<span class="tg l">'+('Likely' if l=='en' else 'संभावित')+'</span>'
    return _t(r,l,c)
def build(l):
    i=0 if l=='en' else 1
    s=lambda x:x.split('|')[i] if '|' in x else x
    L=(lambda a,b:a) if l=='en' else (lambda a,b:b)
    ask=L('Asked in','कब पूछा')
    def tb(rows,head):
        h=[s(x) for x in head]+[ask]
        return T(h,[[s(c) for c in r[:-1]]+[tag(r[-1],l,s(r[0])+' '+s(r[-2])[:50])] for r in rows])
    P=lambda a,b:'<div class="part">'+L(a,b)+'</div>'
    h3=lambda a,b:'<h3>'+L(a,b)+'</h3>'
    pt,rem='Topic|विषय','Remember|याद रखें'
    b=legend(l,True) if l=='hi' else legend(l)
    b+=lib.box('key',L('How to read this sheet','यह शीट कैसे पढ़ें'),L('<b>Part 1</b> covers the whole chapter in tables: the Earth and the solar system, the Earth’s interior, landforms, the atmosphere and winds, climate, the oceans, then the continents, places, countries, people and the environment. A tag in the last column means a UP Police paper asked that fact. <b>Part 2</b> (at the end) lists what was asked in Constable June 2026, in SI and in Constable 2018, 2019 and 2024, then what is likely, the trick and the trap. India’s own geography has its own sheet. Figures and capitals checked as of 19 December 2026.','<b>भाग 1</b> में पूरा अध्याय तालिकाओं में: पृथ्वी और सौरमंडल, पृथ्वी का आंतरिक भाग, स्थलरूप, वायुमंडल और पवनें, जलवायु, महासागर, फिर महाद्वीप, स्थान, देश, लोग और पर्यावरण। अंतिम कॉलम में टैग का अर्थ: यह तथ्य UP पुलिस के पेपर में पूछा गया। <b>भाग 2</b> (अंत में) में कांस्टेबल जून 2026, SI और कांस्टेबल 2018, 2019, 2024 में पूछे गए तथ्य, फिर संभावित, ट्रिक और ट्रैप। भारत के भूगोल की अलग शीट है। आँकड़े और राजधानियाँ 19 दिसंबर 2026 तक जाँचे गए।'))
    b+=P('Part 1: Full coverage','भाग 1: पूरा अध्याय')
    PL=[]
    for r in R['places']:
        PL.append(r)
        k=r[0].split('|')[0]
        if k=='Rivers and their mouths': PL+=X['riv']
        if k=='Nicknames': PL+=X['nick']
    assert len(PL)==len(R['places'])+6
    S=[('1. Solar system and the Earth','1. सौरमंडल और पृथ्वी',PP['solar']),
       ('2. Inside the Earth: plates, earthquakes, volcanoes, rocks','2. पृथ्वी का आंतरिक भाग: प्लेटें, भूकंप, ज्वालामुखी, चट्टानें',PP['interior']),
       ('3. Landforms','3. स्थलरूप',PP['landforms']),
       ('4. Atmosphere, winds and weather','4. वायुमंडल, पवनें और मौसम',PP['atmos']),
       ('5. Climate zones and grasslands','5. जलवायु क्षेत्र और घास के मैदान',PP['climate']),
       ('6. Oceans','6. महासागर',PP['ocean']),
       ('7. Continents','7. महाद्वीप',R['cont']),
       ('8. Records, rivers, peaks, straits, canals and islands','8. रिकॉर्ड, नदियाँ, चोटियाँ, जलडमरूमध्य, नहरें और द्वीप',PL),
       ('9. Countries, capitals, currencies and landmarks','9. देश, राजधानियाँ, मुद्राएँ और प्रसिद्ध स्थल',R['countries']),
       ('10. Population, peoples and resources','10. जनसंख्या, लोग और संसाधन',R['human']),
       ('11. Industries, minerals and transport','11. उद्योग, खनिज और परिवहन',X['econ']),
       ('12. Environment','12. पर्यावरण',R['env'])]
    for a,h,rows in S: b+=h3(a,h)+tb(rows,[pt,rem])
    H=['Topic|विषय','In one line|एक पंक्ति में']
    b+=P('Part 2: Asked and likely','भाग 2: पूछे गए और संभावित')
    b+=h3('A. Asked in Constable June 2026','A. कांस्टेबल जून 2026 में पूछे गए')+tb(O.A,H)
    b+=h3('B. Asked in SI','B. SI में पूछे गए')+tb(O.B,H)
    b+=h3('C1. Asked in Constable 2018, 2019 and 2024','C1. कांस्टेबल 2018, 2019 और 2024 में पूछे गए')+tb(O.C1,H)
    b+=h3('C2. Likely next','C2. अगली बार संभावित')+tb(O.C2,H)
    b+=lib.box('trick',s(O.TRICK[0]),s(O.TRICK[1]))
    b+=lib.box('trap',s(O.TRAP[0]),s(O.TRAP[1]))
    return page(L('UP Police Constable: World Geography','UP पुलिस कांस्टेबल: विश्व का भूगोल'),L('Full chapter first, then the asked and likely rows','पहले पूरा अध्याय, फिर पूछे गए और संभावित'),L('General Knowledge · 6 Constable papers of June 2026 and 27 SI papers (23 of 2021, 4 of March 2026)','सामान्य ज्ञान · जून 2026 के 6 कांस्टेबल पेपर और 27 SI पेपर (2021 के 23, मार्च 2026 के 4)'),b,l,tight=True)
for l in('en','hi'): pdf('UP-Police-Constable-World-Geography-'+l.upper(),build(l))
