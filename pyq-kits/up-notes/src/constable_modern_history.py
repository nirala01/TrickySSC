# Sheet: आधुनिक इतिहास और स्वतंत्रता संग्राम / Modern History and the Freedom Struggle, UP Police Constable, English and Hindi, full coverage.
# Built like making_constitution.py. Run from pyq-kits/up-notes/src. Part 1 = full coverage; Part 2 = asked and likely.
import core,sys,os
from core import *
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mh_cov1 import M
from mh_cov2 import N
import mh_old as O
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
    b+=lib.box('key',L('How to read this sheet','यह शीट कैसे पढ़ें'),L('<b>Part 1</b> covers the whole chapter, from the Europeans to 1947 and just after, in tables. A tag in the last column means a UP Police paper asked that fact. <b>Part 2</b> (at the end) lists what was asked in Constable June 2026, in SI and in Constable 2018, 2019 and 2024, then what is likely, the trick and the trap. Uttar Pradesh’s own history is left for the separate UP sheet. Checked as of 19 December 2026.','<b>भाग 1</b> में पूरा अध्याय, यूरोपीयों से 1947 और उसके ठीक बाद तक, तालिकाओं में। अंतिम कॉलम में टैग का अर्थ: यह तथ्य UP पुलिस के पेपर में पूछा गया। <b>भाग 2</b> (अंत में) में कांस्टेबल जून 2026, SI और कांस्टेबल 2018, 2019, 2024 में पूछे गए तथ्य, फिर संभावित, ट्रिक और ट्रैप। उत्तर प्रदेश का अपना इतिहास अलग UP शीट में है। 19 दिसंबर 2026 तक जाँचा गया।'))
    b+=P('Part 1: Full coverage','भाग 1: पूरा अध्याय')
    b+=h3('1. The Europeans','1. यूरोपीय')+tb(M['eu'],['Company|कंपनी','Came|आगमन','Remember|याद रखें'])
    b+=h3('2. Indian states of the 18th century','2. 18वीं सदी के भारतीय राज्य')+tb(M['states'],['State|राज्य',rem])
    b+=h3('3. Battles, wars and treaties','3. युद्ध और संधियाँ')+tb(M['wars'],[pt,rem])
    b+=h3('4. Governors-General and Viceroys','4. गवर्नर-जनरल और वायसराय')+tb(M['gg'],['Name|नाम','Years|वर्ष','Remember|याद रखें'])
    b+=h3('5. British Acts','5. ब्रिटिश अधिनियम')+tb(M['acts'],['Act|अधिनियम',rem])
    b+=h3('6. Land revenue and economy','6. भू-राजस्व और अर्थव्यवस्था')+tb(M['econ'],[pt,rem])
    b+=h3('7. Education, press and social laws','7. शिक्षा, प्रेस और सामाजिक क़ानून')+tb(M['edu'],[pt,rem])
    b+=h3('8. Peasant and tribal revolts','8. किसान और जनजातीय विद्रोह')+tb(M['revolts'],[pt,rem])
    b+=h3('9. The Revolt of 1857','9. 1857 का विद्रोह')+tb(M['r1857'],[pt,rem])
    b+=h3('10. Social and religious reform','10. सामाजिक और धार्मिक सुधार')+tb(M['reform'],['Region|क्षेत्र',rem])
    b+=h3('11. Political bodies before the Congress','11. कांग्रेस से पहले के राजनीतिक संगठन')+tb(M['assoc'],[pt,rem])
    b+=h3('12. The Indian National Congress','12. भारतीय राष्ट्रीय कांग्रेस')+tb(N['inc'],[pt,rem])
    b+=h3('13. 1905 to 1918','13. 1905 से 1918')+tb(N['early'],[pt,rem])
    b+=h3('14. The Gandhian era to 1947','14. गांधी युग से 1947 तक')+tb(N['gandhi'],[pt,rem])
    b+=h3('15. Revolutionaries','15. क्रांतिकारी')+tb(N['revo'],[pt,rem])
    b+=h3('16. Leaders, books, papers and symbols','16. नेता, पुस्तकें, पत्र और प्रतीक')+tb(N['people'],[pt,rem])
    b+=h3('17. Just after independence','17. स्वतंत्रता के ठीक बाद')+tb(N['after'],[pt,rem])
    H=['Topic|विषय','In one line|एक पंक्ति में']
    b+=P('Part 2: Asked and likely','भाग 2: पूछे गए और संभावित')
    b+=h3('A. Asked in Constable June 2026','A. कांस्टेबल जून 2026 में पूछे गए')+tb(O.A,H)
    b+=h3('B. Asked in SI','B. SI में पूछे गए')+tb(O.B,H)
    b+=h3('C1. Asked in Constable 2018, 2019 and 2024','C1. कांस्टेबल 2018, 2019 और 2024 में पूछे गए')+tb(O.C1,H)
    b+=h3('C2. Likely next','C2. अगली बार संभावित')+tb(O.C2,H)
    b+=lib.box('trick',s(O.TRICK[0]),s(O.TRICK[1]))
    b+=lib.box('trap',s(O.TRAP[0]),s(O.TRAP[1]))
    return page(L('UP Police Constable: Modern History and the Freedom Struggle','UP पुलिस कांस्टेबल: आधुनिक इतिहास और स्वतंत्रता संग्राम'),L('Full chapter first, then the asked and likely rows','पहले पूरा अध्याय, फिर पूछे गए और संभावित'),L('General Knowledge · 6 Constable papers of June 2026 and 27 SI papers (23 of 2021, 4 of March 2026)','सामान्य ज्ञान · जून 2026 के 6 कांस्टेबल पेपर और 27 SI पेपर (2021 के 23, मार्च 2026 के 4)'),b,l,tight=True)
for l in('en','hi'): pdf('UP-Police-Constable-Modern-History-'+l.upper(),build(l))
