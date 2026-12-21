# Sheet: SI special Act 24: Other Acts asked. English and Hindi, full coverage.
# Run from pyq-kits/up-notes/src. Part 1 = full coverage; Part 2 = asked and likely.
import core,sys,os
from core import *
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from oa_cov1 import A as M
import oa_old as O
core.CSS+='thead{break-after:avoid}tr{break-inside:avoid}tbody tr:first-child{break-before:avoid}.tight th,.tight td{padding:2px 6px!important}'
core.CSS+="\n.tg.l{background:#ece4fb;color:#5b2ca0}.part{background:#1F2A44;color:#fff;font-weight:700;font-size:12pt;padding:5px 11px;border-radius:7px;margin:12px 0 4px;border-left:7px solid #F26B1D;break-after:avoid}"
core.CSS+="\n.wp table{table-layout:fixed;width:100%}.wp th:nth-child(1){width:8%}.wp th:nth-child(2){width:33%}.wp th:nth-child(3){width:45%}.wp th:nth-child(4){width:14%}.wp td,.wp th{white-space:normal!important;word-wrap:break-word}"
core.CSS+="\n.w2 table{table-layout:fixed;width:100%}.w2 th:nth-child(1){width:26%}.w2 th:nth-child(2){width:74%}.w2 td,.w2 th{white-space:normal!important;word-wrap:break-word}"
core.CSS+="\n.qa table{table-layout:fixed;width:100%}.qa th:nth-child(1){width:48%}.qa th:nth-child(2){width:38%}.qa th:nth-child(3){width:14%}.qa td,.qa th{white-space:normal!important;word-wrap:break-word}"
core.CSS+="\n.w3 table{table-layout:fixed;width:100%}.w3 th:nth-child(1){width:14%}.w3 th:nth-child(2){width:72%}.w3 th:nth-child(3){width:14%}.w3 td,.w3 th{white-space:normal!important;word-wrap:break-word}"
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
    b+=lib.box('key',L('How to read this sheet','यह शीट कैसे पढ़ें'),L('<b>Part 1</b> covers the other Acts asked in the papers: RERA, Public Liability Insurance, Disaster Management, NIA and security laws, police laws and reform bodies, the armed police forces, the Human Rights Act and UN texts, farm, trade and IP laws, and property, land and tax terms missed by earlier sheets. A tag means a UP Police paper asked that fact. <b>Part 2</b> lists them one per line, then a trick, a trap, the Constable 2018–2024 rows and what has changed. Punishments and office holders as on <b>21 December 2026</b>.','<b>भाग 1</b> में पेपरों में पूछे गए अन्य अधिनियम: RERA, लोक दायित्व बीमा, आपदा प्रबंधन, NIA और सुरक्षा क़ानून, पुलिस क़ानून और सुधार निकाय, सशस्त्र पुलिस बल, मानव अधिकार अधिनियम और UN दस्तावेज़, कृषि, व्यापार और बौद्धिक संपदा क़ानून, और पिछली शीटों से छूटे संपत्ति, भूमि और कर शब्द। टैग का अर्थ: यह तथ्य UP पुलिस के पेपर में पूछा गया। <b>भाग 2</b> में ये एक-एक पंक्ति में, फिर एक ट्रिक, एक ट्रैप, कांस्टेबल 2018–2024 की पंक्तियाँ और क्या बदला। दंड और पदाधिकारी <b>21 दिसंबर 2026</b> की स्थिति के।'))
    b+=Pt('Part 1: Full coverage','भाग 1: पूरा अध्याय')
    b+=h3('1. Real estate: RERA, 2016','1. भू-संपदा: RERA, 2016')+tb(M['rera'],[pt,rem])
    b+=h3('2. Public Liability Insurance Act, 1991','2. लोक दायित्व बीमा अधिनियम, 1991')+tb(M['pli'],[pt,rem])
    b+=h3('3. Disaster Management','3. आपदा प्रबंधन')+tb(M['dm'],[pt,rem])
    b+=h3('4. NIA, terror laws, NSG and SPG','4. NIA, आतंकवाद क़ानून, NSG और SPG')+tb(M['sec'],[pt,rem])
    b+=h3('5. Police laws, reform bodies and ranks','5. पुलिस क़ानून, सुधार निकाय और पद')+tb(M['pol'],[pt,rem])
    b+=h3('6. Central Armed Police Forces','6. केंद्रीय सशस्त्र पुलिस बल')+'<div class="w3">'+tb(M['capf'],[L('Force','बल'),rem])+'</div>'
    b+=h3('7. Protection of Human Rights Act, 1993','7. मानव अधिकार संरक्षण अधिनियम, 1993')+tb(M['hr'],[pt,rem])
    b+=h3('8. UN human rights texts','8. संयुक्त राष्ट्र के मानव अधिकार दस्तावेज़')+tb(M['un'],[pt,rem])
    b+=h3('9. Farm, trade, IP and rural jobs laws','9. कृषि, व्यापार, बौद्धिक संपदा और ग्रामीण रोज़गार क़ानून')+tb(M['econ'],[pt,rem])
    b+=h3('10. Property, land, evidence and tax terms','10. संपत्ति, भूमि, साक्ष्य और कर शब्द')+tb(M['prop'],[pt,rem])
    Hd=['Asked about|क्या पूछा','Answer|उत्तर']
    b+=Pt('Part 2: Asked and likely','भाग 2: पूछे गए और संभावित')
    b+=h3('A. Asked in SI March 2026','A. SI मार्च 2026 में पूछे गए')+'<div class="qa">'+tb(O.A,Hd)+'</div>'
    b+=h3('B. Asked in SI 2021','B. SI 2021 में पूछे गए')+'<div class="qa">'+tb(O.B,Hd)+'</div>'
    b+=lib.box('trick',s(O.TRICK[0]),s(O.TRICK[1]))
    b+=lib.box('trap',s(O.TRAP[0]),s(O.TRAP[1]))
    b+=h3('C. Asked in Constable 2018, 2019 and 2024','C. कांस्टेबल 2018, 2019 और 2024 में पूछे गए')+'<div class="qa">'+tb(O.C1,Hd)+'</div>'
    b+=h3('D. Changed since older books (checked 21 December 2026)','D. पुरानी किताबों के बाद जो बदला (21 दिसंबर 2026 तक)')+'<div class="qa">'+tb(O.C2,Hd)+'</div>'
    return page(L('SI Act 24: Other Acts Asked','SI अधिनियम 24: पूछे गए अन्य अधिनियम'),L('Full topic first, then the asked and likely rows','पहले पूरा विषय, फिर पूछे गए और संभावित'),L('UP Police SI · special Acts · 27 SI papers (23 of 2021, 4 of March 2026) and 6 Constable papers of June 2026','UP पुलिस SI · विशेष अधिनियम · 27 SI पेपर (2021 के 23, मार्च 2026 के 4) और जून 2026 के 6 कांस्टेबल पेपर'),b,l,tight=True)
for l in('en','hi'): pdf('UP-SI-Act-24-Other-Acts-'+l.upper(),build(l))
