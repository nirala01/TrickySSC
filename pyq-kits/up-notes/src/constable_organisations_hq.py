# Sheet: संगठन और मुख्यालय / Organisations and HQs, UP Police Constable, English and Hindi, full coverage.
# Run from pyq-kits/up-notes/src. Part 1 = full coverage; Part 2 = asked and likely.
import core,sys,os
from core import *
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from org_cov1 import G
from org_cov2 import H
import org_old as O
core.CSS+='thead{break-after:avoid}tr{break-inside:avoid}tbody tr:first-child{break-before:avoid}.tight th,.tight td{padding:2px 6px!important}'
core.CSS+="\n.tg.l{background:#ece4fb;color:#5b2ca0}.part{background:#1F2A44;color:#fff;font-weight:700;font-size:12pt;padding:5px 11px;border-radius:7px;margin:12px 0 4px;border-left:7px solid #F26B1D;break-after:avoid}"
core.CSS+="\nh3{font-size:10.5pt;color:#1F2A44;margin:6px 0 3px;break-after:avoid}"
core.CSS+="\n.wt table{table-layout:fixed;width:100%}.wt th:nth-child(1){width:20%}.wt th:nth-child(2){width:14%}.wt th:nth-child(3){width:20%}.wt th:nth-child(4){width:34%}.wt th:nth-child(5){width:12%}.wt td.k,.wt th{white-space:normal!important;word-wrap:break-word}"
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
    W=['Body|संस्था','HQ|मुख्यालय','Set up|स्थापना','Work|काम']
    b=legend(l,True) if l=='hi' else legend(l)
    b+=lib.box('key',L('How to read this sheet','यह शीट कैसे पढ़ें'),L('<b>Part 1</b> covers the whole chapter in tables: the UN and its organs, UN agencies, funds and programmes, groupings with India, other world bodies, treaties, sports bodies, then Indian constitutional and statutory bodies, money and trade bodies, police and security forces, research institutes and full forms. A tag in the last column means a UP Police paper asked that fact. <b>Part 2</b> (at the end) lists what was asked in Constable June 2026, in SI and in Constable 2018, 2019 and 2024, then HQs by city, the latest heads, a trick and a trap. Uttar Pradesh bodies are on the UP GK sheet. Checked as of 20 December 2026.','<b>भाग 1</b> में पूरा अध्याय तालिकाओं में: संयुक्त राष्ट्र और उसके अंग, UN की एजेंसियाँ, कोष और कार्यक्रम, भारत वाले समूह, अन्य विश्व संगठन, संधियाँ, खेल संस्थाएँ, फिर भारत के संवैधानिक और वैधानिक निकाय, पैसे और व्यापार की संस्थाएँ, पुलिस और सुरक्षा बल, अनुसंधान संस्थान और पूर्ण रूप। अंतिम कॉलम में टैग का अर्थ: यह तथ्य UP पुलिस के पेपर में पूछा गया। <b>भाग 2</b> (अंत में) में कांस्टेबल जून 2026, SI और कांस्टेबल 2018, 2019, 2024 में पूछे गए तथ्य, फिर शहर के हिसाब से मुख्यालय, ताज़ा प्रमुख, एक ट्रिक और एक ट्रैप। उत्तर प्रदेश की संस्थाएँ UP GK की शीट में हैं। 20 दिसंबर 2026 तक जाँचा गया।'))
    b+=Pt('Part 1: Full coverage','भाग 1: पूरा अध्याय')
    b+=h3('1. United Nations','1. संयुक्त राष्ट्र')+tb(G['un'],[pt,rem])
    b+=h3('2. UN specialised agencies and the WTO','2. UN की विशेष एजेंसियाँ और WTO')+'<div class="wt">'+tb(G['agency'],W)+'</div>'
    b+=h3('3. UN funds, programmes and offices','3. UN के कोष, कार्यक्रम और कार्यालय')+'<div class="wt">'+tb(G['fund'],W)+'</div>'
    S=[('4. Groupings with India','4. भारत वाले समूह',G['group']),
       ('5. Other world bodies','5. अन्य विश्व संगठन',G['world']),
       ('6. Treaties and conventions','6. संधियाँ और अभिसमय',G['treaty']),
       ('7. Sports bodies','7. खेल संस्थाएँ',G['sport']),
       ('8. Indian constitutional and statutory bodies','8. भारत के संवैधानिक और वैधानिक निकाय',H['const']),
       ('9. Money, trade and industry bodies','9. पैसे, व्यापार और उद्योग की संस्थाएँ',H['money']),
       ('10. Police, security and investigation','10. पुलिस, सुरक्षा और जाँच',H['police']),
       ('11. Research institutes and surveys','11. अनुसंधान संस्थान और सर्वेक्षण',H['inst']),
       ('12. Full forms','12. पूर्ण रूप',H['abbr'])]
    for a,h,rows in S: b+=h3(a,h)+tb(rows,[pt,rem])
    Hd=['Topic|विषय','In one line|एक पंक्ति में']
    b+=Pt('Part 2: Asked and likely','भाग 2: पूछे गए और संभावित')
    b+=h3('A. Asked in Constable June 2026','A. कांस्टेबल जून 2026 में पूछे गए')+tb(O.A,Hd)
    b+=h3('B. Asked in SI','B. SI में पूछे गए')+tb(O.B,Hd)
    b+=lib.box('trick',s(O.TRICK[0]),s(O.TRICK[1]))
    b+=h3('C1. Asked in Constable 2018, 2019 and 2024','C1. कांस्टेबल 2018, 2019 और 2024 में पूछे गए')+tb(O.C1,Hd)
    b+=h3('C2. Headquarters by city','C2. शहर के हिसाब से मुख्यालय')+tb(O.C2,['City|शहर','Bodies|संगठन'])
    b+=h3('C3. Latest (20 December 2026)','C3. ताज़ा (20 दिसंबर 2026 तक)')+tb(O.C3,Hd)
    b+=lib.box('trap',s(O.TRAP[0]),s(O.TRAP[1]))
    return page(L('UP Police Constable: Organisations and HQs','UP पुलिस कांस्टेबल: संगठन और मुख्यालय'),L('Full chapter first, then the asked and likely rows','पहले पूरा अध्याय, फिर पूछे गए और संभावित'),L('General Knowledge · 6 Constable papers of June 2026 and 27 SI papers (23 of 2021, 4 of March 2026)','सामान्य ज्ञान · जून 2026 के 6 कांस्टेबल पेपर और 27 SI पेपर (2021 के 23, मार्च 2026 के 4)'),b,l,tight=True)
for l in('en','hi'): pdf('UP-Police-Constable-Organisations-HQ-'+l.upper(),build(l))
