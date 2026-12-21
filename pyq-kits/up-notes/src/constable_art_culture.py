# Sheet 9: कला और संस्कृति / Art and Culture, UP Police Constable, English and Hindi, full coverage.
# Run from pyq-kits/up-notes/src. Part 1 = full coverage; Part 2 = asked and likely.
import core,sys,os
from core import *
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ac_cov1 import D
from ac_cov2 import E
import ac_old as O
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
    Pt=lambda a,b:'<div class="part">'+L(a,b)+'</div>'
    h3=lambda a,b:'<h3>'+L(a,b)+'</h3>'
    pt,rem='Topic|विषय','Remember|याद रखें'
    b=legend(l,True) if l=='hi' else legend(l)
    b+=lib.box('key',L('How to read this sheet','यह शीट कैसे पढ़ें'),L('<b>Part 1</b> covers the whole chapter in tables: classical and folk dances, theatre and puppets, martial arts, music and instruments, painting, sculpture and crafts, architecture, festivals, fairs and calendars, religions and languages, and cultural bodies and UNESCO heritage. A tag in the last column means a UP Police paper asked that fact. <b>Part 2</b> (at the end) lists what was asked in Constable June 2026, in SI and in Constable 2018, 2019 and 2024, then the latest heritage facts, a trick and a trap. Uttar Pradesh crafts and fairs are on the UP GK sheet. Checked as of 20 December 2026.','<b>भाग 1</b> में पूरा अध्याय तालिकाओं में: शास्त्रीय और लोक नृत्य, रंगमंच और कठपुतली, युद्ध कलाएँ, संगीत और वाद्य, चित्रकला, मूर्तिकला और शिल्प, स्थापत्य, त्योहार, मेले और पंचांग, धर्म और भाषाएँ, सांस्कृतिक संस्थाएँ और UNESCO धरोहर। अंतिम कॉलम में टैग का अर्थ: यह तथ्य UP पुलिस के पेपर में पूछा गया। <b>भाग 2</b> (अंत में) में कांस्टेबल जून 2026, SI और कांस्टेबल 2018, 2019, 2024 में पूछे गए तथ्य, फिर ताज़ा धरोहर तथ्य, एक ट्रिक और एक ट्रैप। उत्तर प्रदेश के शिल्प और मेले UP GK की शीट में हैं। 20 दिसंबर 2026 तक जाँचा गया।'))
    b+=Pt('Part 1: Full coverage','भाग 1: पूरा अध्याय')
    S=[('1. Dance, theatre and martial arts','1. नृत्य, रंगमंच और युद्ध कलाएँ',D['dance']),
       ('2. Music','2. संगीत',D['music']),
       ('3. Painting','3. चित्रकला',D['paint']),
       ('4. Sculpture, crafts and textiles','4. मूर्तिकला, शिल्प और वस्त्र',D['craft']),
       ('5. Architecture','5. स्थापत्य',E['arch']),
       ('6. Festivals, fairs and calendars','6. त्योहार, मेले और पंचांग',E['fest']),
       ('7. Religions, philosophy and languages','7. धर्म, दर्शन और भाषाएँ',E['faith']),
       ('8. Cultural bodies and UNESCO heritage','8. सांस्कृतिक संस्थाएँ और UNESCO धरोहर',E['inst'])]
    for a,h,rows in S: b+=h3(a,h)+tb(rows,[pt,rem])
    H=['Topic|विषय','In one line|एक पंक्ति में']
    b+=Pt('Part 2: Asked and likely','भाग 2: पूछे गए और संभावित')
    b+=h3('A. Asked in Constable June 2026','A. कांस्टेबल जून 2026 में पूछे गए')+tb(O.A,H)
    b+=h3('B. Asked in SI','B. SI में पूछे गए')+tb(O.B,H)
    b+=lib.box('trick',s(O.TRICK[0]),s(O.TRICK[1]))
    b+=h3('C1. Asked in Constable 2018, 2019 and 2024','C1. कांस्टेबल 2018, 2019 और 2024 में पूछे गए')+tb(O.C1,H)
    b+=h3('C2. Latest heritage (20 December 2026)','C2. ताज़ा धरोहर (20 दिसंबर 2026 तक)')+tb(O.C3,H)
    b+=lib.box('trap',s(O.TRAP[0]),s(O.TRAP[1]))
    return page(L('UP Police Constable: Art and Culture','UP पुलिस कांस्टेबल: कला और संस्कृति'),L('Full chapter first, then the asked and likely rows','पहले पूरा अध्याय, फिर पूछे गए और संभावित'),L('General Knowledge · 6 Constable papers of June 2026 and 27 SI papers (23 of 2021, 4 of March 2026)','सामान्य ज्ञान · जून 2026 के 6 कांस्टेबल पेपर और 27 SI पेपर (2021 के 23, मार्च 2026 के 4)'),b,l,tight=True)
for l in('en','hi'): pdf('UP-Police-Constable-Art-Culture-'+l.upper(),build(l))
