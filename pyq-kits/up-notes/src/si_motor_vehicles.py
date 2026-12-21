# Sheet: SI special Act 19: Motor Vehicles Act, 1988 and traffic rules. English and Hindi, full coverage.
# Run from pyq-kits/up-notes/src. Part 1 = full coverage; Part 2 = asked and likely.
import core,sys,os
from core import *
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mv_cov1 import M
import mv_old as O
core.CSS+='thead{break-after:avoid}tr{break-inside:avoid}tbody tr:first-child{break-before:avoid}.tight th,.tight td{padding:2px 6px!important}'
core.CSS+="\n.tg.l{background:#ece4fb;color:#5b2ca0}.part{background:#1F2A44;color:#fff;font-weight:700;font-size:12pt;padding:5px 11px;border-radius:7px;margin:12px 0 4px;border-left:7px solid #F26B1D;break-after:avoid}"
core.CSS+="\n.wp table{table-layout:fixed;width:100%}.wp th:nth-child(1){width:8%}.wp th:nth-child(2){width:33%}.wp th:nth-child(3){width:45%}.wp th:nth-child(4){width:14%}.wp td,.wp th{white-space:normal!important;word-wrap:break-word}"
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
    b+=lib.box('key',L('How to read this sheet','यह शीट कैसे पढ़ें'),L('<b>Part 1</b> covers the whole Act: its history and amendments, key definitions, licences, registration, insurance and accident claims, road rules, every main offence with its fine, road signs and markings, and the bodies, schemes and data on road safety. A tag in the last column means a UP Police paper asked that fact; all 27 asked questions on this Act are from the SI papers (none from Constable). <b>Part 2</b> (at the end) lists them one per line, then a trick, a trap and what has changed since older books. Fines are as they stand on <b>20 December 2026</b>, after the 2019 amendment and the <b>Jan Vishwas Act 2026</b> (its road changes in force from 15 August 2026); the old figure is in brackets.','<b>भाग 1</b> में पूरा अधिनियम: इतिहास और संशोधन, मुख्य परिभाषाएँ, लाइसेंस, पंजीकरण, बीमा और दुर्घटना दावे, सड़क के नियम, हर मुख्य अपराध और उसका जुर्माना, सड़क चिह्न और रेखाएँ, और सड़क सुरक्षा की संस्थाएँ, योजनाएँ और आँकड़े। अंतिम कॉलम में टैग का अर्थ: यह तथ्य UP पुलिस के पेपर में पूछा गया; इस अधिनियम के सभी 27 पूछे गए प्रश्न SI पेपरों से हैं (कांस्टेबल में कोई नहीं)। <b>भाग 2</b> (अंत में) में ये एक-एक पंक्ति में, फिर एक ट्रिक, एक ट्रैप और पुरानी किताबों के बाद क्या बदला। जुर्माने <b>20 दिसंबर 2026</b> की स्थिति के हैं, यानी 2019 के संशोधन और <b>जन विश्वास अधिनियम 2026</b> (सड़क वाले बदलाव 15 अगस्त 2026 से लागू) के बाद के; पुराना आँकड़ा कोष्ठक में है।'))
    b+=Pt('Part 1: Full coverage','भाग 1: पूरा अध्याय')
    b+=h3('1. The Act and its amendments','1. अधिनियम और उसके संशोधन')+tb(M['act'],[pt,rem])
    b+=h3('2. Key definitions','2. मुख्य परिभाषाएँ')+tb(M['defn'],[sec,L('Meaning','अर्थ')])
    b+=h3('3. Driving licence','3. ड्राइविंग लाइसेंस')+tb(M['lic'],[pt,rem])
    b+=h3('4. Registration and number plates','4. पंजीकरण और नंबर प्लेट')+tb(M['reg'],[pt,rem])
    b+=h3('5. Insurance, compensation and claims','5. बीमा, प्रतिकर और दावे')+tb(M['ins'],[pt,rem])
    b+=h3('6. Rules of the road','6. सड़क के नियम')+tb(M['rules'],[pt,rem])
    b+=h3('7. Offences and fines (old figure in brackets)','7. अपराध और जुर्माना (पुराना आँकड़ा कोष्ठक में)')+'<div class="wp">'+tb(M['pen'],['Sec.|धारा',L('Offence','अपराध'),L('Punishment now','दंड अब')])+'</div>'
    b+='<p class="lg">'+L('Since 15 August 2026 many of these are <b>civil penalties</b>: paid like a fine, but not a criminal case. A state can raise any fine up to 10 times (Sec. 210A), so a state’s challan can be higher.','15 अगस्त 2026 से इनमें से कई <b>दीवानी दंड</b> हैं: जुर्माने की तरह भरे जाते हैं, पर आपराधिक मामला नहीं। राज्य कोई भी जुर्माना 10 गुना तक बढ़ा सकता है (धारा 210A), इसलिए किसी राज्य का चालान अधिक हो सकता है।')+'</p>'
    b+=h3('8. Road signs, markings and lights','8. सड़क चिह्न, रेखाएँ और लाइटें')+tb(M['signs'],[pt,rem])
    b+=h3('9. Bodies, schemes and road safety data','9. संस्थाएँ, योजनाएँ और सड़क सुरक्षा आँकड़े')+tb(M['org'],[pt,rem])
    b+=h3('10. Linked offences in the BNS','10. BNS के जुड़े अपराध')+tb(M['bns'],[pt,rem])
    Hd=['Asked about|क्या पूछा','Answer|उत्तर']
    b+=Pt('Part 2: Asked and likely','भाग 2: पूछे गए और संभावित')
    b+=h3('A. Asked in SI March 2026','A. SI मार्च 2026 में पूछे गए')+tb(O.A,Hd)
    b+=h3('B. Asked in SI 2021','B. SI 2021 में पूछे गए')+tb(O.B,Hd)
    b+=lib.box('trick',s(O.TRICK[0]),s(O.TRICK[1]))
    b+=lib.box('trap',s(O.TRAP[0]),s(O.TRAP[1]))
    b+=lib.box('key',L('Notes on the answers','उत्तरों पर टिप्पणी'),L('<b>14 Nov 21 S3 Q47</b> gives 1989 as the year of the original Act: that is the year it came into force; it was passed in 1988, so pick 1988 if both are given. <b>12 Nov 21 S3 Q77</b> (Sec. 141) was right for the old Act; since 1 April 2022 the no-fault claim is in Sec. 164. <b>15 Mar 26 S1 Q71</b> (“mandatory for all vehicles”) is the standard answer, though some government vehicles are exempt under Sec. 146(2) and (3).','<b>14 नव. 21 S3 Q47</b> में मूल अधिनियम का वर्ष 1989 दिया है: यह लागू होने का वर्ष है; पारित 1988 में हुआ, इसलिए दोनों विकल्प हों तो 1988 चुनें। <b>12 नव. 21 S3 Q77</b> (धारा 141) पुराने अधिनियम के अनुसार सही था; 1 अप्रैल 2022 से बिना-दोष दावा धारा 164 में है। <b>15 मार्च 26 S1 Q71</b> (“सभी वाहनों के लिए अनिवार्य”) मानक उत्तर है, यद्यपि धारा 146(2) और (3) में कुछ सरकारी वाहनों को छूट है।'))
    b+=h3('C. Changed since older books (checked 20 December 2026)','C. पुरानी किताबों के बाद जो बदला (20 दिसंबर 2026 तक)')+tb(O.C2,Hd)
    return page(L('SI Act 19: Motor Vehicles Act, 1988 and Traffic Rules','SI अधिनियम 19: मोटर वाहन अधिनियम, 1988 और यातायात नियम'),L('Full Act first, then the asked and likely rows','पहले पूरा अधिनियम, फिर पूछे गए और संभावित'),L('UP Police SI · special Acts · 27 SI papers (23 of 2021, 4 of March 2026) and 6 Constable papers of June 2026','UP पुलिस SI · विशेष अधिनियम · 27 SI पेपर (2021 के 23, मार्च 2026 के 4) और जून 2026 के 6 कांस्टेबल पेपर'),b,l,tight=True)
for l in('en','hi'): pdf('UP-SI-Act-19-Motor-Vehicles-Traffic-'+l.upper(),build(l))
