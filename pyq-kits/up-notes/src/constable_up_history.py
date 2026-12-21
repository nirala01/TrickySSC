# Sheet: UP GK 2 / उत्तर प्रदेश सामान्य ज्ञान 2: history of UP and 1857. English and Hindi, full coverage.
# Run from pyq-kits/up-notes/src. Part 1 = full coverage; Part 2 = asked and likely.
import core,sys,os
from core import *
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from uh_cov1 import H
import uh_old as O
core.CSS+='thead{break-after:avoid}tr{break-inside:avoid}tbody tr:first-child{break-before:avoid}.tight th,.tight td{padding:2px 6px!important}'
core.CSS+="\n.tg.l{background:#ece4fb;color:#5b2ca0}.part{background:#1F2A44;color:#fff;font-weight:700;font-size:12pt;padding:5px 11px;border-radius:7px;margin:12px 0 4px;border-left:7px solid #F26B1D;break-after:avoid}"
core.CSS+="\n.w2 table{table-layout:fixed;width:100%}.w2 th:nth-child(1){width:24%}.w2 th:nth-child(2){width:76%}"
core.CSS+="\n.w3 table{table-layout:fixed;width:100%}.w3 th:nth-child(1){width:14%}.w3 th:nth-child(2){width:38%}.w3 th:nth-child(3){width:36%}.w3 th:nth-child(4){width:12%}.w3 td,.w3 th{white-space:normal!important;word-wrap:break-word}"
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
    b+=lib.box('key',L('How to read this sheet','यह शीट कैसे पढ़ें'),L('<b>Part 1</b> covers the history of Uttar Pradesh period by period: early sites, the mahajanapadas, Buddhist and Jain places, the Mauryas, Kushanas, Guptas, Harsha and Kannauj, the Sultans, the Sharqis of Jaunpur, the Mughals, the Rohillas, the Nawabs of Awadh, British rule, the revolt of 1857 place by place, and the freedom movement in UP. Each period ends with its economy, social life and key terms, and a table lists the battles fought in UP. A tag in the last column means a UP Police paper asked that fact. <b>Part 2</b> (at the end) lists what was asked in Constable June 2026, in SI and in Constable 2018, 2019 and 2024, then a trick and a trap. All-India history is on the Ancient and Medieval and Modern History sheets.','<b>भाग 1</b> में उत्तर प्रदेश का इतिहास काल के क्रम से: आरंभिक स्थल, महाजनपद, बौद्ध और जैन स्थल, मौर्य, कुषाण, गुप्त, हर्ष और कन्नौज, सल्तनत, जौनपुर के शर्की, मुग़ल, रुहेले, अवध के नवाब, अंग्रेज़ी शासन, 1857 का विद्रोह स्थान के अनुसार और UP में स्वतंत्रता आंदोलन। हर काल के अंत में अर्थव्यवस्था, सामाजिक जीवन और मुख्य शब्द हैं, और एक तालिका में UP में लड़े गए युद्ध। अंतिम कॉलम में टैग का अर्थ: यह तथ्य UP पुलिस के पेपर में पूछा गया। <b>भाग 2</b> (अंत में) में कांस्टेबल जून 2026, SI और कांस्टेबल 2018, 2019, 2024 में पूछे गए तथ्य, फिर एक ट्रिक और एक ट्रैप। पूरे भारत का इतिहास प्राचीन-मध्यकालीन और आधुनिक इतिहास की शीटों में है।'))
    b+=Pt('Part 1: Full coverage','भाग 1: पूरा अध्याय')
    b+=h3('1. Early sites and epic places','1. आरंभिक स्थल और महाकाव्य के स्थल')+tb(H['pre'],[pt,rem])
    b+=h3('2. Ancient UP: janapadas to Kannauj','2. प्राचीन UP: जनपद से कन्नौज तक')+tb(H['ancient'],[pt,rem])
    b+=h3('3. Medieval UP: Sultans, Sharqis, Mughals, Rohillas','3. मध्यकालीन UP: सल्तनत, शर्की, मुग़ल, रुहेले')+tb(H['medieval'],[pt,rem])
    b+=h3('4. The Nawabs of Awadh','4. अवध के नवाब')+tb(H['awadh'],[pt,rem])
    b+=h3('5. British rule and reform','5. अंग्रेज़ी शासन और सुधार')+tb(H['colonial'],[pt,rem])
    b+=h3('6. The revolt of 1857 in UP, place by place','6. UP में 1857 का विद्रोह, स्थान के अनुसार')+'<div class="w3">'+tb(H['r1857'],['Place|स्थान','Leader|नेता','British side, what happened|अंग्रेज़ी पक्ष, क्या हुआ'])+'</div>'
    b+=h3('7. The freedom movement in UP','7. UP में स्वतंत्रता आंदोलन')+tb(H['freedom'],[pt,rem])
    b+=h3('8. Battles fought in UP','8. UP में लड़े गए युद्ध')+'<div class="w2">'+tn(H['battles'],['Battle|युद्ध','Year and result|वर्ष और परिणाम'])+'</div>'
    Hd=['Topic|विषय','In one line|एक पंक्ति में']
    b+=Pt('Part 2: Asked and likely','भाग 2: पूछे गए और संभावित')
    b+=h3('A. Asked in Constable June 2026','A. कांस्टेबल जून 2026 में पूछे गए')+tb(O.A,Hd)
    b+=h3('B. Asked in SI','B. SI में पूछे गए')+tb(O.B,Hd)
    b+=lib.box('trick',s(O.TRICK[0]),s(O.TRICK[1]))
    b+=lib.box('trap',s(O.TRAP[0]),s(O.TRAP[1]))
    b+=h3('C1. Asked in Constable 2018, 2019 and 2024','C1. कांस्टेबल 2018, 2019 और 2024 में पूछे गए')+tb(O.C1,Hd)
    return page(L('UP GK 2: History of Uttar Pradesh and 1857','UP GK 2: उत्तर प्रदेश का इतिहास और 1857'),L('Full chapter first, then the asked and likely rows','पहले पूरा अध्याय, फिर पूछे गए और संभावित'),L('UP General Knowledge · 6 Constable papers of June 2026 and 27 SI papers (23 of 2021, 4 of March 2026)','उत्तर प्रदेश सामान्य ज्ञान · जून 2026 के 6 कांस्टेबल पेपर और 27 SI पेपर (2021 के 23, मार्च 2026 के 4)'),b,l,tight=True)
for l in('en','hi'): pdf('UP-Police-UP-GK-2-History-1857-'+l.upper(),build(l))
