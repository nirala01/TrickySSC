# Sheet: UP GK 5 / उत्तर प्रदेश सामान्य ज्ञान 5: economy, farming, industry, energy, transport, schemes and 2026. English and Hindi, full coverage.
# Run from pyq-kits/up-notes/src. Part 1 = full coverage; Part 2 = asked and likely.
import core,sys,os
from core import *
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ue_cov1 import E
import ue_old as O
core.CSS+='thead{break-after:avoid}tr{break-inside:avoid}tbody tr:first-child{break-before:avoid}.tight th,.tight td{padding:2px 6px!important}'
core.CSS+="\n.tg.l{background:#ece4fb;color:#5b2ca0}.part{background:#1F2A44;color:#fff;font-weight:700;font-size:12pt;padding:5px 11px;border-radius:7px;margin:12px 0 4px;border-left:7px solid #F26B1D;break-after:avoid}"
core.CSS+="\n.w2 table{table-layout:fixed;width:100%}.w2 th:nth-child(1){width:24%}.w2 th:nth-child(2){width:76%}"
core.CSS+="\n.w3 table{table-layout:fixed;width:100%}.w3 th:nth-child(1){width:13%}.w3 th:nth-child(2){width:44%}.w3 th:nth-child(3){width:31%}.w3 th:nth-child(4){width:12%}.w3 td,.w3 th{white-space:normal!important;word-wrap:break-word}"
core.CSS+="\n.w4 table{table-layout:fixed;width:100%}.w4 th:nth-child(1){width:15%}.w4 th:nth-child(2){width:51%}.w4 th:nth-child(3){width:19%}.w4 th:nth-child(4){width:15%}.w4 td,.w4 th{white-space:normal!important;word-wrap:break-word}"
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
    b+=lib.box('key',L('How to read this sheet','यह शीट कैसे पढ़ें'),L('<b>Part 1</b> covers the economy of Uttar Pradesh: its size and the 2026-27 budget, the four economic regions, farming, industry and corridors, power plants and solar, railways, roads, metro, waterways and broadcasting, all expressways in a table, airports, state schemes, and what happened in UP in 2026. A tag in the last column means a UP Police paper asked that fact. <b>Part 2</b> (at the end) lists what was asked, then the facts that have changed since older books, a trick and a trap. Figures and events checked as of 20 December 2026.','<b>भाग 1</b> में उत्तर प्रदेश की अर्थव्यवस्था: आकार और 2026-27 का बजट, चार आर्थिक क्षेत्र, कृषि, उद्योग और कॉरिडोर, बिजलीघर और सौर ऊर्जा, रेल, सड़कें, मेट्रो, जलमार्ग और प्रसारण, सभी एक्सप्रेसवे एक तालिका में, हवाई अड्डे, राज्य की योजनाएँ, और 2026 में UP में क्या हुआ। अंतिम कॉलम में टैग का अर्थ: यह तथ्य UP पुलिस के पेपर में पूछा गया। <b>भाग 2</b> (अंत में) में पूछे गए तथ्य, फिर पुरानी किताबों के बाद बदले तथ्य, एक ट्रिक और एक ट्रैप। आँकड़े और घटनाएँ 20 दिसंबर 2026 तक जाँची गईं।'))
    b+=Pt('Part 1: Full coverage','भाग 1: पूरा अध्याय')
    b+=h3('1. Size, budget and regions','1. आकार, बजट और क्षेत्र')+tb(E['econ'],[pt,rem])
    b+=h3('2. Farming','2. कृषि')+tb(E['farm'],[pt,rem])
    b+=h3('3. Industry','3. उद्योग')+tb(E['industry'],[pt,rem])
    b+=h3('4. Energy','4. ऊर्जा')+tb(E['energy'],[pt,rem])
    b+=h3('5. Railways, roads, metro, waterways and broadcasting','5. रेल, सड़कें, मेट्रो, जलमार्ग और प्रसारण')+tb(E['transport'],[pt,rem])
    b+=h3('6. Expressways','6. एक्सप्रेसवे')+'<div class="w4">'+tn([r+('',) for r in E['xway']],['Expressway|एक्सप्रेसवे','Route|मार्ग','Length|लंबाई','Opened|खुला'])+'</div>'
    b+=h3('7. Airports','7. हवाई अड्डे')+tb(E['air'],[pt,rem])
    b+=h3('8. State schemes','8. राज्य की योजनाएँ')+tb(E['schemes'],[pt,rem])
    b+=h3('9. UP in 2026 (checked 20 December 2026)','9. 2026 में UP (20 दिसंबर 2026 तक)')+tb(E['y2026'],[pt,rem])
    Hd=['Topic|विषय','In one line|एक पंक्ति में']
    b+=Pt('Part 2: Asked and likely','भाग 2: पूछे गए और संभावित')
    b+=h3('A. Asked in Constable June 2026','A. कांस्टेबल जून 2026 में पूछे गए')+tb(O.A,Hd)
    b+=h3('B. Asked in SI','B. SI में पूछे गए')+tb(O.B,Hd)
    b+=lib.box('trick',s(O.TRICK[0]),s(O.TRICK[1]))
    b+=lib.box('trap',s(O.TRAP[0]),s(O.TRAP[1]))
    b+=h3('C1. Asked in Constable 2018, 2019 and 2024','C1. कांस्टेबल 2018, 2019 और 2024 में पूछे गए')+tb(O.C1,Hd)
    b+=h3('C2. Changed since older books (checked 20 December 2026)','C2. पुरानी किताबों के बाद जो बदला (20 दिसंबर 2026 तक)')+tb(O.C2,Hd)
    return page(L('UP GK 5: Economy, Transport, Schemes and 2026 in Uttar Pradesh','UP GK 5: उत्तर प्रदेश की अर्थव्यवस्था, परिवहन, योजनाएँ और 2026'),L('Full chapter first, then the asked and likely rows','पहले पूरा अध्याय, फिर पूछे गए और संभावित'),L('UP General Knowledge · 6 Constable papers of June 2026 and 27 SI papers (23 of 2021, 4 of March 2026)','उत्तर प्रदेश सामान्य ज्ञान · जून 2026 के 6 कांस्टेबल पेपर और 27 SI पेपर (2021 के 23, मार्च 2026 के 4)'),b,l,tight=True)
for l in('en','hi'): pdf('UP-Police-UP-GK-5-Economy-Transport-2026-'+l.upper(),build(l))
