# Sheet: SI special Act 21: RTI Act, Prevention of Corruption Act, Lokpal, CVC and CBI. English and Hindi, full coverage.
# Run from pyq-kits/up-notes/src. Part 1 = full coverage; Part 2 = asked and likely.
import core,sys,os
from core import *
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from rc_cov1 import R as M
import rc_old as O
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
    b+=lib.box('key',L('How to read this sheet','यह शीट कैसे पढ़ें'),L('<b>Part 1</b> covers four connected laws and bodies: the <b>RTI Act</b> and the Information Commissions, the <b>Prevention of Corruption Act</b> with every offence and its punishment, the <b>Lokpal and Lokayuktas</b>, and the <b>CVC</b> and <b>CBI</b>. A tag means a UP Police paper asked that fact; all 25 asked questions here are from SI papers. <b>Part 2</b> (at the end) lists them one per line, then a trick, a trap and what has changed since older books. Checked on <b>20 December 2026</b>.','<b>भाग 1</b> में चार जुड़े क़ानून और संस्थाएँ: <b>RTI अधिनियम</b> और सूचना आयोग, <b>भ्रष्टाचार निवारण अधिनियम</b> का हर अपराध और दंड, <b>लोकपाल और लोकायुक्त</b>, और <b>CVC</b> व <b>CBI</b>, अंत में जुड़े क़ानून। अंतिम कॉलम में टैग का अर्थ: यह तथ्य UP पुलिस के पेपर में पूछा गया; यहाँ के सभी 25 पूछे गए प्रश्न SI पेपरों से हैं (कांस्टेबल में कोई नहीं)। <b>भाग 2</b> (अंत में) में ये एक-एक पंक्ति में, फिर एक ट्रिक, एक ट्रैप और पुरानी किताबों के बाद क्या बदला। पदधारी और दंड <b>20 दिसंबर 2026</b> तक जाँचे गए।'))
    b+=Pt('Part 1: Full coverage','भाग 1: पूरा अध्याय')
    b+=h3('1. Right to Information Act, 2005','1. सूचना का अधिकार अधिनियम, 2005')+tb(M['rti'],[pt,rem])
    b+=h3('2. Information Commissions','2. सूचना आयोग')+tb(M['cic'],[pt,rem])
    b+=h3('3. Prevention of Corruption Act, 1988: the law','3. भ्रष्टाचार निवारण अधिनियम, 1988: क़ानून')+tb(M['pcap'],[pt,rem])
    b+=h3('4. Corruption offences and punishments (after 2018)','4. भ्रष्टाचार के अपराध और दंड (2018 के बाद)')+'<div class="wp">'+tb(M['pca'],['Sec.|धारा',L('Offence','अपराध'),L('Punishment','दंड')])+'</div>'
    b+=h3('5. Lokpal and Lokayuktas','5. लोकपाल और लोकायुक्त')+tb(M['lok'],[pt,rem])
    b+=h3('6. Central Vigilance Commission','6. केंद्रीय सतर्कता आयोग')+tb(M['cvc'],[pt,rem])
    b+=h3('7. Central Bureau of Investigation','7. केंद्रीय अन्वेषण ब्यूरो')+tb(M['cbi'],[pt,rem])
    b+=h3('8. Related laws','8. जुड़े क़ानून')+tb(M['other'],[L('Law','क़ानून'),rem])
    Hd=['Asked about|क्या पूछा','Answer|उत्तर']
    b+=Pt('Part 2: Asked and likely','भाग 2: पूछे गए और संभावित')
    b+=h3('A. Asked in SI March 2026','A. SI मार्च 2026 में पूछे गए')+tb(O.A,Hd)
    b+=h3('B. Asked in SI 2021','B. SI 2021 में पूछे गए')+tb(O.B,Hd)
    b+=lib.box('trick',s(O.TRICK[0]),s(O.TRICK[1]))
    b+=lib.box('trap',s(O.TRAP[0]),s(O.TRAP[1]))
    b+=h3('C. Changed since older books (checked 20 December 2026)','C. पुरानी किताबों के बाद जो बदला (20 दिसंबर 2026 तक)')+tb(O.C2,Hd)
    return page(L('SI Act 21: RTI Act, Prevention of Corruption Act, Lokpal, CVC and CBI','SI अधिनियम 21: सूचना का अधिकार, भ्रष्टाचार निवारण, लोकपाल, CVC और CBI'),L('Full topic first, then the asked and likely rows','पहले पूरा विषय, फिर पूछे गए और संभावित'),L('UP Police SI · special Acts · 27 SI papers (23 of 2021, 4 of March 2026) and 6 Constable papers of June 2026','UP पुलिस SI · विशेष अधिनियम · 27 SI पेपर (2021 के 23, मार्च 2026 के 4) और जून 2026 के 6 कांस्टेबल पेपर'),b,l,tight=True)
for l in('en','hi'): pdf('UP-SI-Act-21-RTI-Corruption-Lokpal-CVC-'+l.upper(),build(l))
