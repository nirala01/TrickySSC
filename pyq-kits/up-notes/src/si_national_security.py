# Sheet: SI special Act 20: National Security Act, 1980 and preventive detention. English and Hindi, full coverage.
# Run from pyq-kits/up-notes/src. Part 1 = full coverage; Part 2 = asked and likely.
import core,sys,os
from core import *
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ns_cov1 import N as M
import ns_old as O
core.CSS+='thead{break-after:avoid}tr{break-inside:avoid}tbody tr:first-child{break-before:avoid}.tight th,.tight td{padding:2px 6px!important}'
core.CSS+="\n.tg.l{background:#ece4fb;color:#5b2ca0}.part{background:#1F2A44;color:#fff;font-weight:700;font-size:12pt;padding:5px 11px;border-radius:7px;margin:12px 0 4px;border-left:7px solid #F26B1D;break-after:avoid}"
core.CSS+="\n.wp table{table-layout:fixed;width:100%}.wp th:nth-child(1){width:8%}.wp th:nth-child(2){width:33%}.wp th:nth-child(3){width:45%}.wp th:nth-child(4){width:14%}.wp td,.wp th{white-space:normal!important;word-wrap:break-word}"
core.CSS+="\n.w2 table{table-layout:fixed;width:100%}.w2 th:nth-child(1){width:26%}.w2 th:nth-child(2){width:74%}.w2 td,.w2 th{white-space:normal!important;word-wrap:break-word}"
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
    b+=lib.box('key',L('How to read this sheet','यह शीट कैसे पढ़ें'),L('<b>Part 1</b> covers the whole Act: what it is and where it comes from, the grounds for detention, every section, the deadlines in one table, Article 22 and the writs, the court cases, other detention and security laws (UP ones too), and the security agencies. A tag in the last column means a UP Police paper asked that fact. <b>Part 2</b> (at the end) lists what was asked, one per line, then a trick, a trap, the Constable 2024 rows and what has changed since older books. The Act’s text and its periods were checked on <b>20 December 2026</b>; no punishment in it has changed since 1984.','<b>भाग 1</b> में पूरा अधिनियम: यह क्या है और कहाँ से आया, हिरासत के आधार, हर धारा, सभी समय-सीमाएँ एक तालिका में, अनुच्छेद 22 और रिट, न्यायिक मामले, अन्य निरोध और सुरक्षा क़ानून (उ.प्र. के भी), और सुरक्षा एजेंसियाँ। अंतिम कॉलम में टैग का अर्थ: यह तथ्य UP पुलिस के पेपर में पूछा गया। <b>भाग 2</b> (अंत में) में पूछे गए तथ्य एक-एक पंक्ति में, फिर एक ट्रिक, एक ट्रैप, कांस्टेबल 2024 की पंक्तियाँ और पुरानी किताबों के बाद क्या बदला। अधिनियम का पाठ और उसकी समय-सीमाएँ <b>20 दिसंबर 2026</b> को जाँची गईं; 1984 के बाद इसका कोई दंड नहीं बदला।'))
    b+=Pt('Part 1: Full coverage','भाग 1: पूरा अध्याय')
    b+=h3('1. The Act','1. अधिनियम')+tb(M['act'],[pt,rem])
    b+=h3('2. Grounds and who can order detention','2. हिरासत के आधार और आदेश कौन दे')+tb(M['grounds'],[pt,rem])
    b+=h3('3. Section by section','3. धारा दर धारा')+tb(M['sec'],[sec,L('Meaning','अर्थ')])
    b+=h3('4. All the deadlines in one place','4. सभी समय-सीमाएँ एक जगह')+'<div class="w2">'+T([L('Time','समय'),L('What happens','क्या होता है')],[[s(a),s(b2)] for a,b2 in M['time']])+'</div>'
    b+=h3('5. Article 22 and the writs','5. अनुच्छेद 22 और रिट')+tb(M['art'],[pt,rem])
    b+=h3('6. Court cases','6. न्यायिक मामले')+tb(M['cases'],[L('Case|मामला'.split('|')[0],'मामला'),rem])
    b+=h3('7. Other detention and security laws','7. अन्य निरोध और सुरक्षा क़ानून')+tb(M['laws'],[L('Law','क़ानून'),rem])
    b+=h3('8. Security agencies','8. सुरक्षा एजेंसियाँ')+tb(M['org'],[L('Body','संस्था'),rem])
    b+=h3('9. Linked: arrest and custody','9. जुड़ा विषय: गिरफ़्तारी और हिरासत')+tb(M['link'],[pt,rem])
    Hd=['Asked about|क्या पूछा','Answer|उत्तर']
    b+=Pt('Part 2: Asked and likely','भाग 2: पूछे गए और संभावित')
    b+=h3('A. Asked in SI March 2026','A. SI मार्च 2026 में पूछे गए')+tb(O.A,Hd)
    b+=h3('B. Asked in Constable June 2026','B. कांस्टेबल जून 2026 में पूछे गए')+tb(O.AC,Hd)
    b+=h3('C. Asked in SI 2021','C. SI 2021 में पूछे गए')+tb(O.B,Hd)
    b+=lib.box('trick',s(O.TRICK[0]),s(O.TRICK[1]))
    b+=lib.box('trap',s(O.TRAP[0]),s(O.TRAP[1]))
    b+=h3('D. Asked in Constable 2018, 2019 and 2024','D. कांस्टेबल 2018, 2019 और 2024 में पूछे गए')+tb(O.C1,Hd)
    b+=h3('E. Changed since older books (checked 20 December 2026)','E. पुरानी किताबों के बाद जो बदला (20 दिसंबर 2026 तक)')+tb(O.C2,Hd)
    return page(L('SI Act 20: National Security Act, 1980 and Preventive Detention','SI अधिनियम 20: राष्ट्रीय सुरक्षा अधिनियम, 1980 और निवारक निरोध'),L('Full Act first, then the asked and likely rows','पहले पूरा अधिनियम, फिर पूछे गए और संभावित'),L('UP Police SI · special Acts · 27 SI papers (23 of 2021, 4 of March 2026) and 6 Constable papers of June 2026','UP पुलिस SI · विशेष अधिनियम · 27 SI पेपर (2021 के 23, मार्च 2026 के 4) और जून 2026 के 6 कांस्टेबल पेपर'),b,l,tight=True)
for l in('en','hi'): pdf('UP-SI-Act-20-National-Security-Act-'+l.upper(),build(l))
