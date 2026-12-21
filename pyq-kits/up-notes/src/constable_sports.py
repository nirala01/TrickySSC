# Sheet: खेल / Sports, UP Police Constable, English and Hindi, full coverage.
# Run from pyq-kits/up-notes/src. Part 1 = full coverage; Part 2 = asked and likely.
import core,sys,os
from core import *
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sp_cov import P
from sp_cov2 import Q
import sp_old as O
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
    b+=lib.box('key',L('How to read this sheet','यह शीट कैसे पढ़ें'),L('<b>Part 1</b> covers the whole chapter in tables: players per side, who started each game and its terms, Indian and world trophies, Grand Slams, the Olympics and India’s firsts, Asian and Commonwealth Games, cricket, football, hockey, chess and badminton, nicknames, Indian athletes sport by sport, records, field sizes, national and traditional games, stadiums, and sports bodies, schemes and laws. A tag in the last column means a UP Police paper asked that fact. <b>Part 2</b> (at the end) lists what was asked in Constable June 2026, in SI and in Constable 2018, 2019 and 2024, then the 2026 results, a trick and a trap. Uttar Pradesh sports facts are on the UP GK sheet. Checked as of 20 December 2026.','<b>भाग 1</b> में पूरा अध्याय तालिकाओं में: प्रति टीम खिलाड़ी, खेल किसने शुरू किए और उनके शब्द, भारत और विश्व की ट्रॉफ़ियाँ, ग्रैंड स्लैम, ओलंपिक और भारत के "पहले", एशियाई और राष्ट्रमंडल खेल, क्रिकेट, फ़ुटबॉल, हॉकी, शतरंज और बैडमिंटन, उपनाम, खेल के हिसाब से भारतीय खिलाड़ी, रिकॉर्ड, मैदानों के माप, राष्ट्रीय और पारंपरिक खेल, स्टेडियम, और खेल संस्थाएँ, योजनाएँ और क़ानून। अंतिम कॉलम में टैग का अर्थ: यह तथ्य UP पुलिस के पेपर में पूछा गया। <b>भाग 2</b> (अंत में) में कांस्टेबल जून 2026, SI और कांस्टेबल 2018, 2019, 2024 में पूछे गए तथ्य, फिर 2026 के नतीजे, एक ट्रिक और एक ट्रैप। उत्तर प्रदेश के खेल तथ्य UP GK की शीट में हैं। 20 दिसंबर 2026 तक जाँचा गया।'))
    b+=Pt('Part 1: Full coverage','भाग 1: पूरा अध्याय')
    S=[('1. Basics: players, origins, terms','1. मूल बातें: खिलाड़ी, शुरुआत, शब्द',P['basic']),
       ('2. Trophies and Grand Slams','2. ट्रॉफ़ियाँ और ग्रैंड स्लैम',P['cups']),
       ('3. Olympics','3. ओलंपिक',P['olympic']),
       ('4. Asian and Commonwealth Games','4. एशियाई और राष्ट्रमंडल खेल',P['multi']),
       ('5. Cricket','5. क्रिकेट',P['cricket']),
       ('6. Football, hockey and other games','6. फ़ुटबॉल, हॉकी और अन्य खेल',P['other']),
       ('7. Indian athletes, sport by sport','7. खेल के हिसाब से भारतीय खिलाड़ी',Q['athletes']),
       ('8. Records and best medal tallies','8. रिकॉर्ड और सर्वश्रेष्ठ पदक',Q['records']),
       ('9. Fields, national games and traditional games','9. मैदान, राष्ट्रीय खेल और पारंपरिक खेल',Q['fields']),
       ('10. Stadiums and venues','10. स्टेडियम और स्थल',Q['venues']),
       ('11. Sports bodies, schemes and laws','11. खेल संस्थाएँ, योजनाएँ और क़ानून',Q['govt'])]
    for a,h,rows in S: b+=h3(a,h)+tb(rows,[pt,rem])
    Hd=['Topic|विषय','In one line|एक पंक्ति में']
    b+=Pt('Part 2: Asked and likely','भाग 2: पूछे गए और संभावित')
    b+=h3('A. Asked in Constable June 2026','A. कांस्टेबल जून 2026 में पूछे गए')+tb(O.A,Hd)
    b+=h3('B. Asked in SI','B. SI में पूछे गए')+tb(O.B,Hd)
    b+=lib.box('trick',s(O.TRICK[0]),s(O.TRICK[1]))
    b+=lib.box('trap',s(O.TRAP[0]),s(O.TRAP[1]))
    b+=h3('C1. Asked in Constable 2018, 2019 and 2024','C1. कांस्टेबल 2018, 2019 और 2024 में पूछे गए')+tb(O.C1,Hd)
    b+=h3('C2. Results of 2026 (checked 20 December 2026)','C2. 2026 के नतीजे (20 दिसंबर 2026 तक)')+tb(O.C3,Hd)
    return page(L('UP Police Constable: Sports','UP पुलिस कांस्टेबल: खेल'),L('Full chapter first, then the asked and likely rows','पहले पूरा अध्याय, फिर पूछे गए और संभावित'),L('General Knowledge · 6 Constable papers of June 2026 and 27 SI papers (23 of 2021, 4 of March 2026)','सामान्य ज्ञान · जून 2026 के 6 कांस्टेबल पेपर और 27 SI पेपर (2021 के 23, मार्च 2026 के 4)'),b,l,tight=True)
for l in('en','hi'): pdf('UP-Police-Constable-Sports-'+l.upper(),build(l))
