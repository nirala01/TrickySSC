# Sheet: UP GK 1 / उत्तर प्रदेश सामान्य ज्ञान 1: introduction, districts, administration and police. English and Hindi, full coverage.
# Run from pyq-kits/up-notes/src. Part 1 = full coverage; Part 2 = asked and likely.
import core,sys,os
from core import *
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from up_cov1 import U
import up_old as O
core.CSS+='thead{break-after:avoid}tr{break-inside:avoid}tbody tr:first-child{break-before:avoid}.tight th,.tight td{padding:2px 6px!important}'
core.CSS+="\n.tg.l{background:#ece4fb;color:#5b2ca0}.part{background:#1F2A44;color:#fff;font-weight:700;font-size:12pt;padding:5px 11px;border-radius:7px;margin:12px 0 4px;border-left:7px solid #F26B1D;break-after:avoid}"
core.CSS+="\n.w2 table{table-layout:fixed;width:100%}.w2 th:nth-child(1){width:24%}.w2 th:nth-child(2){width:76%}"
core.CSS+="\n.w3 table{table-layout:fixed;width:100%}.w3 th:nth-child(1){width:18%}.w3 th:nth-child(2){width:41%}.w3 th:nth-child(3){width:41%}.w3 td,.w3 th{white-space:normal!important;word-wrap:break-word}"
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
    b+=lib.box('key',L('How to read this sheet','यह शीट कैसे पढ़ें'),L('<b>Part 1</b> covers Uttar Pradesh as a state: its names, capitals and symbols, where it lies and which districts touch each neighbour, the 18 divisions and their 75 districts, the units of administration and who runs them, the legislature, the firsts, today’s office holders, the UP land and education laws, the UP Police, and the Census. A tag in the last column means a UP Police paper asked that fact. <b>Part 2</b> (at the end) lists what was asked in Constable June 2026, in SI and in Constable 2018, 2019 and 2024, then the numbers that have changed since a paper was set, a trick and a trap. History, geography, culture and the economy of UP are on the next four UP GK sheets. Office holders and counts checked as of 20 December 2026.','<b>भाग 1</b> में उत्तर प्रदेश राज्य के रूप में: नाम, राजधानियाँ और प्रतीक, स्थिति और हर पड़ोसी से लगे ज़िले, 18 मंडल और उनके 75 ज़िले, प्रशासन की इकाइयाँ और उन्हें कौन चलाता है, विधानमंडल, "पहले", आज के पदाधिकारी, UP के भूमि और शिक्षा क़ानून, UP पुलिस और जनगणना। अंतिम कॉलम में टैग का अर्थ: यह तथ्य UP पुलिस के पेपर में पूछा गया। <b>भाग 2</b> (अंत में) में कांस्टेबल जून 2026, SI और कांस्टेबल 2018, 2019, 2024 में पूछे गए तथ्य, फिर वे संख्याएँ जो पेपर के बाद बदल गईं, एक ट्रिक और एक ट्रैप। UP का इतिहास, भूगोल, संस्कृति और अर्थव्यवस्था अगली चार UP GK शीटों में हैं। पदाधिकारी और संख्याएँ 20 दिसंबर 2026 तक जाँची गईं।'))
    b+=Pt('Part 1: Full coverage','भाग 1: पूरा अध्याय')
    b+=h3('1. The state: names, capitals, the 2000 split','1. राज्य: नाम, राजधानियाँ, 2000 का बँटवारा')+tb(U['basic'],[pt,rem])
    b+=h3('2. State symbols','2. राजकीय प्रतीक')+tb(U['symbols'],[pt,rem])
    b+=h3('3. Location, neighbours and edge districts','3. स्थिति, पड़ोसी और किनारे के ज़िले')+tb(U['location'],[pt,rem])
    b+=h3('4. Borders: which districts touch each neighbour','4. सीमाएँ: हर पड़ोसी से कौन से ज़िले लगे हैं')+'<div class="w3">'+tn(U['borders'],['Neighbour|पड़ोसी','UP districts on this border|इस सीमा पर UP के ज़िले','Its districts that touch UP|उसके ज़िले जो UP से लगे'])+'</div>'
    b+=h3('5. The 18 divisions and their 75 districts','5. 18 मंडल और उनके 75 ज़िले')+'<div class="w2">'+tn(U['divisions'],['Division (districts)|मंडल (ज़िले)','Districts|ज़िले'])+'</div>'
    b+=h3('6. Units of administration and who runs them','6. प्रशासन की इकाइयाँ और उन्हें कौन चलाता है')+tb(U['units'],[pt,rem])
    b+=h3('7. Legislature and seats','7. विधानमंडल और सीटें')+tb(U['legis'],[pt,rem])
    b+=h3('8. Firsts','8. "पहले"')+tb(U['firsts'],[pt,rem])
    b+=h3('9. Office holders today (checked 20 December 2026)','9. आज के पदाधिकारी (20 दिसंबर 2026 तक जाँचे गए)')+tb(U['now'],[pt,rem])
    b+=h3('10. UP land and education laws','10. UP के भूमि और शिक्षा क़ानून')+tb(U['acts'],[pt,rem])
    b+=h3('11. UP Police','11. UP पुलिस')+tb(U['police'],[pt,rem])
    b+=h3('12. Census 2011 and Census 2027','12. जनगणना 2011 और जनगणना 2027')+tb(U['census'],[pt,rem])
    Hd=['Topic|विषय','In one line|एक पंक्ति में']
    b+=Pt('Part 2: Asked and likely','भाग 2: पूछे गए और संभावित')
    b+=h3('A. Asked in Constable June 2026','A. कांस्टेबल जून 2026 में पूछे गए')+tb(O.A,Hd)
    b+=h3('B. Asked in SI','B. SI में पूछे गए')+tb(O.B,Hd)
    b+=lib.box('trick',s(O.TRICK[0]),s(O.TRICK[1]))
    b+=lib.box('trap',s(O.TRAP[0]),s(O.TRAP[1]))
    b+=h3('C1. Asked in Constable 2018, 2019 and 2024','C1. कांस्टेबल 2018, 2019 और 2024 में पूछे गए')+tb(O.C1,Hd)
    b+=('<div style="break-before:page"></div>' if l=='en' else '')
    b+=h3('C2. Changed since the paper was set (checked 20 December 2026)','C2. पेपर के बाद जो बदला (20 दिसंबर 2026 तक)')+tb(O.C2,Hd)
    return page(L('UP GK 1: Uttar Pradesh, Districts, Administration and Police','UP GK 1: उत्तर प्रदेश, ज़िले, प्रशासन और पुलिस'),L('Full chapter first, then the asked and likely rows','पहले पूरा अध्याय, फिर पूछे गए और संभावित'),L('UP General Knowledge · 6 Constable papers of June 2026 and 27 SI papers (23 of 2021, 4 of March 2026)','उत्तर प्रदेश सामान्य ज्ञान · जून 2026 के 6 कांस्टेबल पेपर और 27 SI पेपर (2021 के 23, मार्च 2026 के 4)'),b,l,tight=True)
for l in('en','hi'): pdf('UP-Police-UP-GK-1-Introduction-Administration-'+l.upper(),build(l))
