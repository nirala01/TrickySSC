# Sheet: SI special Act 22: Laws for women. English and Hindi, full coverage.
# Run from pyq-kits/up-notes/src. Part 1 = full coverage; Part 2 = asked and likely.
import core,sys,os
from core import *
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from wl_cov1 import W as M
import wl_old as O
core.CSS+='thead{break-after:avoid}tr{break-inside:avoid}tbody tr:first-child{break-before:avoid}.tight th,.tight td{padding:2px 6px!important}'
core.CSS+="\n.tg.l{background:#ece4fb;color:#5b2ca0}.part{background:#1F2A44;color:#fff;font-weight:700;font-size:12pt;padding:5px 11px;border-radius:7px;margin:12px 0 4px;border-left:7px solid #F26B1D;break-after:avoid}"
core.CSS+="\n.wp table{table-layout:fixed;width:100%}.wp th:nth-child(1){width:8%}.wp th:nth-child(2){width:33%}.wp th:nth-child(3){width:45%}.wp th:nth-child(4){width:14%}.wp td,.wp th{white-space:normal!important;word-wrap:break-word}"
core.CSS+="\n.w2 table{table-layout:fixed;width:100%}.w2 th:nth-child(1){width:26%}.w2 th:nth-child(2){width:74%}.w2 td,.w2 th{white-space:normal!important;word-wrap:break-word}"
core.CSS+="\n.qa table{table-layout:fixed;width:100%}.qa th:nth-child(1){width:48%}.qa th:nth-child(2){width:38%}.qa th:nth-child(3){width:14%}.qa td,.qa th{white-space:normal!important;word-wrap:break-word}"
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
    pt,rem,sec='Point|बिंदु','Remember|याद रखें','Section|धारा'
    b=legend(l,True) if l=='hi' else legend(l)
    b+=lib.box('key',L('How to read this sheet','यह शीट कैसे पढ़ें'),L('<b>Part 1</b> covers every law for women in the syllabus: the Constitution and the women’s quota, the old reform laws, dowry, domestic violence, harassment at work (POSH), sex selection (PCPNDT), trafficking, MTP, maternity and equal pay, marriage and maintenance, the BNS and BNSS sections, and the cases and schemes. A tag means a UP Police paper asked that fact. <b>Part 2</b> lists them one per line, then a trick, a trap, the Constable 2018–2024 rows and what has changed since older books. Punishments as on <b>21 December 2026</b>.','<b>भाग 1</b> में पाठ्यक्रम के महिलाओं से जुड़े सभी क़ानून: संविधान और महिला आरक्षण, पुराने सुधार क़ानून, दहेज, घरेलू हिंसा, कार्यस्थल पर उत्पीड़न (POSH), लिंग चयन (PCPNDT), दुर्व्यापार, MTP, प्रसूति और समान वेतन, विवाह और भरण-पोषण, BNS और BNSS की धाराएँ, और मामले व योजनाएँ। टैग का अर्थ: यह तथ्य UP पुलिस के पेपर में पूछा गया। <b>भाग 2</b> में ये एक-एक पंक्ति में, फिर एक ट्रिक, एक ट्रैप, कांस्टेबल 2018–2024 की पंक्तियाँ और पुरानी किताबों के बाद क्या बदला। दंड <b>21 दिसंबर 2026</b> की स्थिति के।'))
    b+=Pt('Part 1: Full coverage','भाग 1: पूरा अध्याय')
    b+=h3('1. Constitution, women’s quota and the NCW','1. संविधान, महिला आरक्षण और राष्ट्रीय महिला आयोग')+tb(M['const'],[pt,rem])
    b+=h3('2. Reform laws of the past','2. अतीत के सुधार क़ानून')+tb(M['hist'],[pt,rem])
    b+=h3('3. Dowry','3. दहेज')+tb(M['dowry'],[pt,rem])
    b+=h3('4. Domestic violence','4. घरेलू हिंसा')+tb(M['dv'],[pt,rem])
    b+=h3('5. Sexual harassment at the workplace (POSH)','5. कार्यस्थल पर यौन उत्पीड़न (POSH)')+tb(M['posh'],[pt,rem])
    b+=h3('6. Sex selection (PCPNDT)','6. लिंग चयन (PCPNDT)')+tb(M['pndt'],[pt,rem])
    b+=h3('7. Trafficking','7. दुर्व्यापार')+tb(M['traf'],[pt,rem])
    b+=h3('8. MTP, maternity, equal pay and work','8. MTP, प्रसूति, समान वेतन और कार्य')+tb(M['work'],[pt,rem])
    b+=h3('9. Marriage, divorce, maintenance and property','9. विवाह, तलाक, भरण-पोषण और संपत्ति')+tb(M['marr'],[pt,rem])
    b+=h3('10. BNS and BNSS: offences against women','10. BNS और BNSS: महिलाओं के विरुद्ध अपराध')+'<div class="wp">'+tb(M['bns'],['Sec.|धारा',L('Offence','अपराध'),L('Punishment','दंड')])+'</div>'
    b+=h3('11. Cases, conventions and schemes','11. मामले, अभिसमय और योजनाएँ')+tb(M['cases'],[pt,rem])
    Hd=['Asked about|क्या पूछा','Answer|उत्तर']
    b+=Pt('Part 2: Asked and likely','भाग 2: पूछे गए और संभावित')
    b+=h3('A. Asked in SI March 2026','A. SI मार्च 2026 में पूछे गए')+'<div class="qa">'+tb(O.A,Hd)+'</div>'
    b+=h3('B. Asked in Constable June 2026','B. कांस्टेबल जून 2026 में पूछे गए')+'<div class="qa">'+tb(O.AC,Hd)+'</div>'
    b+=h3('C. Asked in SI 2021','C. SI 2021 में पूछे गए')+'<div class="qa">'+tb(O.B,Hd)+'</div>'
    b+=lib.box('trick',s(O.TRICK[0]),s(O.TRICK[1]))
    b+=lib.box('trap',s(O.TRAP[0]),s(O.TRAP[1]))
    b+=h3('D. Asked in Constable 2018, 2019 and 2024','D. कांस्टेबल 2018, 2019 और 2024 में पूछे गए')+'<div class="qa">'+tb(O.C1,Hd)+'</div>'
    b+=h3('E. Changed since older books (checked 21 December 2026)','E. पुरानी किताबों के बाद जो बदला (21 दिसंबर 2026 तक)')+'<div class="qa">'+tb(O.C2,Hd)+'</div>'
    return page(L('SI Act 22: Laws for Women','SI अधिनियम 22: महिलाओं से जुड़े क़ानून'),L('Full topic first, then the asked and likely rows','पहले पूरा विषय, फिर पूछे गए और संभावित'),L('UP Police SI · special Acts · 27 SI papers (23 of 2021, 4 of March 2026) and 6 Constable papers of June 2026','UP पुलिस SI · विशेष अधिनियम · 27 SI पेपर (2021 के 23, मार्च 2026 के 4) और जून 2026 के 6 कांस्टेबल पेपर'),b,l,tight=True)
for l in('en','hi'): pdf('UP-SI-Act-22-Laws-for-Women-'+l.upper(),build(l))
