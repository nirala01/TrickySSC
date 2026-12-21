# Sheet: Computer / कंप्यूटर, UP Police Constable, English and Hindi, short version.
# Run from pyq-kits/up-notes/src. Part 1 = the chapter in short tables; Part 2 = asked and likely.
import core,sys,os
from core import *
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cp_cov import K
import cp_old as O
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
    b+=lib.box('key',L('How to read this sheet','यह शीट कैसे पढ़ें'),L('A short sheet. <b>Part 1</b> covers computer basics, hardware, memory, software, number systems, MS Office, networks, the Internet, security and new technology. A tag in the last column means a UP Police paper asked that fact. <b>Part 2</b> (at the end) lists what was asked in Constable June 2026, in SI and in Constable 2018, 2019 and 2024, including the social media questions, with a trick and a trap. Checked as of 20 December 2026.','छोटी शीट। <b>भाग 1</b> में कंप्यूटर की मूल बातें, हार्डवेयर, मेमोरी, सॉफ़्टवेयर, संख्या पद्धति, एमएस ऑफ़िस, नेटवर्क, इंटरनेट, सुरक्षा और नई तकनीक। अंतिम कॉलम में टैग का अर्थ: यह तथ्य UP पुलिस के पेपर में पूछा गया। <b>भाग 2</b> (अंत में) में कांस्टेबल जून 2026, SI और कांस्टेबल 2018, 2019, 2024 में पूछे गए तथ्य, सोशल मीडिया के प्रश्नों सहित, एक ट्रिक और एक ट्रैप। 20 दिसंबर 2026 तक जाँचा गया।'))
    b+=Pt('Part 1: The chapter in short','भाग 1: संक्षेप में पूरा अध्याय')
    S=[('1. Basics, history and generations','1. मूल बातें, इतिहास और पीढ़ियाँ',K['basic']),
       ('2. Hardware','2. हार्डवेयर',K['hw']),
       ('3. Memory','3. मेमोरी',K['mem']),
       ('4. Software and operating systems','4. सॉफ़्टवेयर और ऑपरेटिंग सिस्टम',K['sw']),
       ('5. Number systems, programming and files','5. संख्या पद्धति, प्रोग्रामिंग और फ़ाइलें',K['data']),
       ('6. MS Office and shortcuts','6. एमएस ऑफ़िस और शॉर्टकट',K['office']),
       ('7. Networks and the Internet','7. नेटवर्क और इंटरनेट',K['net']),
       ('8. Security and cyber law','8. सुरक्षा और साइबर क़ानून',K['sec']),
       ('9. New technology','9. नई तकनीक',K['new'])]
    for a,h,rows in S: b+=h3(a,h)+tb(rows,[pt,rem])
    H=['Topic|विषय','In one line|एक पंक्ति में']
    b+=Pt('Part 2: Asked and likely','भाग 2: पूछे गए और संभावित')
    b+=h3('A. Asked in Constable June 2026','A. कांस्टेबल जून 2026 में पूछे गए')+tb(O.A,H)
    b+=h3('B. Asked in SI','B. SI में पूछे गए')+tb(O.B,H)
    b+=lib.box('trick',s(O.TRICK[0]),s(O.TRICK[1]))
    b+=h3('C. Asked in Constable 2018, 2019 and 2024','C. कांस्टेबल 2018, 2019 और 2024 में पूछे गए')+tb(O.C1,H)
    b+=lib.box('trap',s(O.TRAP[0]),s(O.TRAP[1]))
    return page(L('UP Police Constable: Computer','UP पुलिस कांस्टेबल: कंप्यूटर'),L('Short sheet: the chapter first, then the asked and likely rows','छोटी शीट: पहले अध्याय, फिर पूछे गए और संभावित'),L('General Knowledge · 6 Constable papers of June 2026 and 27 SI papers (23 of 2021, 4 of March 2026)','सामान्य ज्ञान · जून 2026 के 6 कांस्टेबल पेपर और 27 SI पेपर (2021 के 23, मार्च 2026 के 4)'),b,l,tight=True)
for l in('en','hi'): pdf('UP-Police-Constable-Computer-'+l.upper(),build(l))
