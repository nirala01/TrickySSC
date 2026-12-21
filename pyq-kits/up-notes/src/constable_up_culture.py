# Sheet: UP GK 4 / उत्तर प्रदेश सामान्य ज्ञान 4: art, culture, fairs, places, nicknames, education and institutes. English and Hindi, full coverage.
# Run from pyq-kits/up-notes/src. Part 1 = full coverage; Part 2 = asked and likely.
import core,sys,os
from core import *
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from uc_cov1 import C
import uc_old as O
core.CSS+='thead{break-after:avoid}tr{break-inside:avoid}tbody tr:first-child{break-before:avoid}.tight th,.tight td{padding:2px 6px!important}'
core.CSS+="\n.tg.l{background:#ece4fb;color:#5b2ca0}.part{background:#1F2A44;color:#fff;font-weight:700;font-size:12pt;padding:5px 11px;border-radius:7px;margin:12px 0 4px;border-left:7px solid #F26B1D;break-after:avoid}"
core.CSS+="\n.w2 table{table-layout:fixed;width:100%}.w2 th:nth-child(1){width:24%}.w2 th:nth-child(2){width:76%}"
core.CSS+="\n.w3 table{table-layout:fixed;width:100%}.w3 th:nth-child(1){width:13%}.w3 th:nth-child(2){width:44%}.w3 th:nth-child(3){width:31%}.w3 th:nth-child(4){width:12%}.w3 td,.w3 th{white-space:normal!important;word-wrap:break-word}"
core.CSS+="\n.w4 table{table-layout:fixed;width:100%}.w4 th:nth-child(1){width:17%}.w4 th:nth-child(2){width:33%}.w4 th:nth-child(3){width:17%}.w4 th:nth-child(4){width:33%}.w4 td,.w4 th{white-space:normal!important;word-wrap:break-word}"
core.CSS+="\n.w5 table{table-layout:fixed;width:100%}.w5 th:nth-child(1){width:76%}.w5 th:nth-child(2){width:24%}.w5 td,.w5 th{white-space:normal!important}"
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
    def tn(rows,head):  # plain table, no tag column
        return T([s(x) for x in head],[[s(c) for c in r[:-1]] for r in rows])
    Pt=lambda a,b:'<div class="part">'+L(a,b)+'</div>'
    h3=lambda a,b:'<h3>'+L(a,b)+'</h3>'
    pt,rem='Topic|विषय','Remember|याद रखें'
    b=legend(l,True) if l=='hi' else legend(l)
    b+=lib.box('key',L('How to read this sheet','यह शीट कैसे पढ़ें'),L('<b>Part 1</b> covers the culture of Uttar Pradesh: dance, music, theatre, languages, writers and painting, ODOP and GI crafts, fairs and festivals, holy places, UNESCO sites and museums, places to see district by district, district nicknames, education and universities, institutes and their cities, and sport. A tag in the last column means a UP Police paper asked that fact. <b>Part 2</b> (at the end) lists what was asked in Constable June 2026, in SI and in Constable 2018, 2019 and 2024, then recent changes, a trick and a trap. Changing facts checked as of 20 December 2026.','<b>भाग 1</b> में उत्तर प्रदेश की संस्कृति: नृत्य, संगीत, रंगमंच, भाषाएँ, लेखक और चित्रकला, ODOP और GI शिल्प, मेले और पर्व, तीर्थ स्थल, UNESCO स्थल और संग्रहालय, ज़िलेवार दर्शनीय स्थल, ज़िलों के उपनाम, शिक्षा और विश्वविद्यालय, संस्थान और उनके नगर, और खेल। अंतिम कॉलम में टैग का अर्थ: यह तथ्य UP पुलिस के पेपर में पूछा गया। <b>भाग 2</b> (अंत में) में कांस्टेबल जून 2026, SI और कांस्टेबल 2018, 2019, 2024 में पूछे गए तथ्य, फिर हाल के बदलाव, एक ट्रिक और एक ट्रैप। बदलने वाले तथ्य 20 दिसंबर 2026 तक जाँचे गए।'))
    b+=Pt('Part 1: Full coverage','भाग 1: पूरा अध्याय')
    b+=h3('1. Dance','1. नृत्य')+tb(C['dance'],[pt,rem])
    b+=h3('2. Music','2. संगीत')+tb(C['music'],[pt,rem])
    b+=h3('3. Theatre, languages, writers and painting','3. रंगमंच, भाषाएँ, लेखक और चित्रकला')+tb(C['lit'],[pt,rem])
    b+=h3('4. Crafts: ODOP and GI','4. शिल्प: ODOP और GI')+tb(C['crafts'],[pt,rem])
    b+=h3('5. Fairs and festivals','5. मेले और पर्व')+tb(C['fairs'],[pt,rem])
    b+=h3('6. Holy places, UNESCO sites and museums','6. तीर्थ स्थल, UNESCO स्थल और संग्रहालय')+tb(C['places'],[pt,rem])
    b+=h3('7. Places to see, district by district','7. ज़िलेवार दर्शनीय स्थल')+'<div class="w2">'+tn([r+('',) for r in C['tour']],['District|ज़िला','Places|स्थल'])+'</div>'
    b+=h3('8. District nicknames','8. ज़िलों के उपनाम')+'<div class="w4">'+tn([r+('',) for r in C['nick']],['District|ज़िला','Nickname|उपनाम','District|ज़िला','Nickname|उपनाम'])+'</div>'
    b+=h3('9. Education and universities','9. शिक्षा और विश्वविद्यालय')+tb(C['edu'],[pt,rem])
    b+=h3('10. Institutes and their cities','10. संस्थान और उनके नगर')+'<div class="w5">'+tn([r+('',) for r in C['inst']],['Institute|संस्थान','City|नगर'])+'</div>'
    b+=h3('11. Sport and society','11. खेल और समाज')+tb(C['sport'],[pt,rem])
    Hd=['Topic|विषय','In one line|एक पंक्ति में']
    b+=Pt('Part 2: Asked and likely','भाग 2: पूछे गए और संभावित')
    b+=h3('A. Asked in Constable June 2026','A. कांस्टेबल जून 2026 में पूछे गए')+tb(O.A,Hd)
    b+=h3('B. Asked in SI','B. SI में पूछे गए')+tb(O.B,Hd)
    b+=lib.box('trick',s(O.TRICK[0]),s(O.TRICK[1]))
    b+=lib.box('trap',s(O.TRAP[0]),s(O.TRAP[1]))
    b+=h3('C1. Asked in Constable 2018, 2019 and 2024','C1. कांस्टेबल 2018, 2019 और 2024 में पूछे गए')+tb(O.C1,Hd)
    b+=h3('C2. Recent changes (checked 20 December 2026)','C2. हाल के बदलाव (20 दिसंबर 2026 तक)')+tb(O.C2,Hd)
    return page(L('UP GK 4: Art, Culture, Places and Education of Uttar Pradesh','UP GK 4: उत्तर प्रदेश की कला, संस्कृति, स्थल और शिक्षा'),L('Full chapter first, then the asked and likely rows','पहले पूरा अध्याय, फिर पूछे गए और संभावित'),L('UP General Knowledge · 6 Constable papers of June 2026 and 27 SI papers (23 of 2021, 4 of March 2026)','उत्तर प्रदेश सामान्य ज्ञान · जून 2026 के 6 कांस्टेबल पेपर और 27 SI पेपर (2021 के 23, मार्च 2026 के 4)'),b,l,tight=True)
for l in('en','hi'): pdf('UP-Police-UP-GK-4-Culture-Places-Education-'+l.upper(),build(l))
