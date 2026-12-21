# Sheet 8: अर्थव्यवस्था, बैंकिंग, GST / Economy, Banking and GST, UP Police Constable, English and Hindi, full coverage.
# Built like making_constitution.py. Run from pyq-kits/up-notes/src. Part 1 = full coverage; Part 2 = asked and likely.
import core,sys,os
from core import *
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ec_cov1 import P as P1
from ec_cov2 import Q
from ec_cov3 import S as S3
from ec_cov4 import R
import ec_old as O
core.CSS+='thead{break-after:avoid}tr{break-inside:avoid}tbody tr:first-child{break-before:avoid}.tight th,.tight td{padding:2px 6px!important}'
core.CSS+="\n.tg.l{background:#ece4fb;color:#5b2ca0}.part{background:#1F2A44;color:#fff;font-weight:700;font-size:12pt;padding:5px 11px;border-radius:7px;margin:12px 0 4px;border-left:7px solid #F26B1D;break-after:avoid}"
core.CSS+="\n.wt table{table-layout:fixed;width:100%}.wt th:nth-child(1){width:19%}.wt th:nth-child(2){width:12%}.wt th:nth-child(3){width:30%}.wt th:nth-child(4){width:27%}.wt th:nth-child(5){width:12%}.wt td.k,.wt th{white-space:normal!important;word-wrap:break-word}"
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
    b+=lib.box('key',L('How to read this sheet','यह शीट कैसे पढ़ें'),L('<b>Part 1</b> covers the whole chapter in tables: basic ideas, markets and costs, national income, inflation, poverty and jobs, money and the RBI, banking, share markets, taxes and GST, the budget, planning and reforms, farming, industry and trade, government schemes, economists and reports, and a table of international institutions. A tag in the last column means a UP Police paper asked that fact. <b>Part 2</b> (at the end) lists what was asked in Constable June 2026, in SI and in Constable 2018, 2019 and 2024, then what is likely, the latest figures, the trick and the trap. Income Tax Act sections have their own sheet. Rates, figures and office holders checked as of 20 December 2026.','<b>भाग 1</b> में पूरा अध्याय तालिकाओं में: मूल अवधारणाएँ, बाज़ार और लागत, राष्ट्रीय आय, मुद्रास्फीति, ग़रीबी और रोज़गार, मुद्रा और रिज़र्व बैंक, बैंकिंग, शेयर बाज़ार, कर और GST, बजट, योजना और सुधार, कृषि, उद्योग और व्यापार, सरकारी योजनाएँ, अर्थशास्त्री और रिपोर्ट, और अंतर्राष्ट्रीय संस्थाओं की तालिका। अंतिम कॉलम में टैग का अर्थ: यह तथ्य UP पुलिस के पेपर में पूछा गया। <b>भाग 2</b> (अंत में) में कांस्टेबल जून 2026, SI और कांस्टेबल 2018, 2019, 2024 में पूछे गए तथ्य, फिर संभावित, ताज़ा आँकड़े, ट्रिक और ट्रैप। आयकर अधिनियम की धाराओं की अलग शीट है। दरें, आँकड़े और पदधारी 20 दिसंबर 2026 तक जाँचे गए।'))
    b+=P('Part 1: Full coverage','भाग 1: पूरा अध्याय')
    S=[('1. Basic ideas: demand and supply','1. मूल अवधारणाएँ: माँग और पूर्ति',P1['basic']),
       ('2. Markets, production, costs and revenue','2. बाज़ार, उत्पादन, लागत और आगम',P1['market']),
       ('3. Indian economy and national income','3. भारतीय अर्थव्यवस्था और राष्ट्रीय आय',P1['income']),
       ('4. Inflation, poverty and unemployment','4. मुद्रास्फीति, ग़रीबी और बेरोज़गारी',P1['infl']),
       ('5. Money, RBI and monetary policy','5. मुद्रा, रिज़र्व बैंक और मौद्रिक नीति',Q['money']),
       ('6. Banking in India','6. भारत में बैंकिंग',Q['bank']),
       ('7. Share markets, SEBI and insurance','7. शेयर बाज़ार, SEBI और बीमा',Q['mkt']),
       ('8. Taxes and GST','8. कर और GST',S3['tax']),
       ('9. Budget and public finance','9. बजट और लोक वित्त',S3['budget']),
       ('10. Planning, reforms and the public sector','10. योजना, सुधार और सार्वजनिक क्षेत्र',S3['plan']),
       ('11. Farming, industry and foreign trade','11. कृषि, उद्योग और विदेशी व्यापार',S3['trade']),
       ('12. Government schemes','12. सरकारी योजनाएँ',R['schemes']),
       ('13. Economists, books and reports','13. अर्थशास्त्री, पुस्तकें और रिपोर्ट',R['thinkers'])]
    for a,h,rows in S: b+=h3(a,h)+tb(rows,[pt,rem])
    b+=h3('14. International economic institutions','14. अंतर्राष्ट्रीय आर्थिक संस्थाएँ')+'<div class="wt">'+tb(R['world'],['Body (set up)|संस्था (स्थापना)','Headquarters|मुख्यालय','Main work|मुख्य काम','Reports and head (Dec 2026)|रिपोर्ट और प्रमुख (दिसंबर 2026)'])+'</div>'
    H=['Topic|विषय','In one line|एक पंक्ति में']
    b+=P('Part 2: Asked and likely','भाग 2: पूछे गए और संभावित')
    b+=h3('A. Asked in Constable June 2026','A. कांस्टेबल जून 2026 में पूछे गए')+tb(O.A,H)
    b+=h3('B. Asked in SI','B. SI में पूछे गए')+tb(O.B,H)
    b+=lib.box('trick',s(O.TRICK[0]),s(O.TRICK[1]))
    b+=h3('C1. Asked in Constable 2018, 2019 and 2024','C1. कांस्टेबल 2018, 2019 और 2024 में पूछे गए')+tb(O.C1,H)
    b+=lib.box('trap',s(O.TRAP[0]),s(O.TRAP[1]))
    b+=h3('C2. Big facts that stay','C2. बड़े स्थायी तथ्य')+tb(O.C2,H)
    b+=('<div style="break-before:page"></div>' if l=='en' else '')+h3('C3. Latest figures (20 December 2026)','C3. ताज़ा स्थिति (20 दिसंबर 2026 तक)')+tb(O.C3,H)
    return page(L('UP Police Constable: Economy, Banking and GST','UP पुलिस कांस्टेबल: अर्थव्यवस्था, बैंकिंग, GST'),L('Full chapter first, then the asked and likely rows','पहले पूरा अध्याय, फिर पूछे गए और संभावित'),L('General Knowledge · 6 Constable papers of June 2026 and 27 SI papers (23 of 2021, 4 of March 2026)','सामान्य ज्ञान · जून 2026 के 6 कांस्टेबल पेपर और 27 SI पेपर (2021 के 23, मार्च 2026 के 4)'),b,l,tight=True)
for l in('en','hi'): pdf('UP-Police-Constable-Economy-Banking-GST-'+l.upper(),build(l))
