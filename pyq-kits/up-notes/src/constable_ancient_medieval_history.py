# Sheet 10: प्राचीन और मध्यकालीन इतिहास / Ancient and Medieval History, UP Police Constable, English and Hindi, full coverage.
# Built like making_constitution.py. Run from pyq-kits/up-notes/src. Part 1 = full coverage; Part 2 = asked and likely.
import core,sys,os
from core import *
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from am_cov1 import A
from am_cov2 import B
from am_cov3 import K
from am_battles import W
import am_old as O
core.CSS+='thead{break-after:avoid}tr{break-inside:avoid}tbody tr:first-child{break-before:avoid}.tight th,.tight td{padding:2px 6px!important}'
core.CSS+="\n.tg.l{background:#ece4fb;color:#5b2ca0}.part{background:#1F2A44;color:#fff;font-weight:700;font-size:12pt;padding:5px 11px;border-radius:7px;margin:12px 0 4px;border-left:7px solid #F26B1D;break-after:avoid}"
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
    b+=lib.box('key',L('How to read this sheet','यह शीट कैसे पढ़ें'),L('<b>Part 1</b> covers the whole chapter, from the Stone Age to the Third Battle of Panipat (1761), in tables. A tag in the last column means a UP Police paper asked that fact. <b>Part 2</b> (at the end) lists what was asked in Constable June 2026, in SI and in Constable 2018, 2019 and 2024, then what is likely, the trick and the trap. Each period ends with rows on economic life, social life and key terms (officers, departments, revenue, army). Art and culture (dances, paintings, temples in detail) has its own sheet; Uttar Pradesh’s own history is left for the separate UP sheet. Dates of ancient kings are the usual textbook dates. Checked as of 19 December 2026.','<b>भाग 1</b> में पूरा अध्याय, पाषाण युग से पानीपत के तीसरे युद्ध (1761) तक, तालिकाओं में। अंतिम कॉलम में टैग का अर्थ: यह तथ्य UP पुलिस के पेपर में पूछा गया। <b>भाग 2</b> (अंत में) में कांस्टेबल जून 2026, SI और कांस्टेबल 2018, 2019, 2024 में पूछे गए तथ्य, फिर संभावित, ट्रिक और ट्रैप। हर काल के अंत में आर्थिक जीवन, सामाजिक जीवन और मुख्य शब्दों (अधिकारी, विभाग, राजस्व, सेना) की पंक्तियाँ हैं। कला और संस्कृति (नृत्य, चित्रकला, मंदिरों का विस्तार) की अलग शीट है; उत्तर प्रदेश का अपना इतिहास अलग UP शीट में है। प्राचीन राजाओं की तिथियाँ पाठ्यपुस्तकों में चलने वाली तिथियाँ हैं। 19 दिसंबर 2026 तक जाँचा गया।'))
    b+=P('Part 1: Full coverage','भाग 1: पूरा अध्याय')
    S=[('1. Stone Age and metal ages','1. पाषाण युग और धातु युग','stone'),
       ('2. Indus Valley (Harappan) civilisation','2. सिंधु घाटी (हड़प्पा) सभ्यता','ivc'),
       ('3. Vedic age, epics and philosophy','3. वैदिक युग, महाकाव्य और दर्शन','vedic'),
       ('4. Buddhism and Jainism','4. बौद्ध और जैन धर्म','bud'),
       ('5. Mahajanapadas, Magadha and foreign invasions','5. महाजनपद, मगध और विदेशी आक्रमण','maha'),
       ('6. The Mauryas','6. मौर्य','maurya'),
       ('7. After the Mauryas and the Sangam age','7. मौर्यों के बाद और संगम युग','post'),
       ('8. The Guptas','8. गुप्त','gupta'),
       ('9. Harsha and the regional kingdoms','9. हर्ष और क्षेत्रीय राज्य','harsha'),
       ('10. Ghaznavids, Ghori and the Sultanate dynasties','10. ग़ज़नवी, ग़ोरी और सल्तनत के वंश','turk'),
       ('11. Slave dynasty','11. ग़ुलाम वंश','slave'),
       ('12. Khalji dynasty','12. ख़िलजी वंश','khalji'),
       ('13. Tughlaq, Sayyid and Lodi; Sultanate rule','13. तुग़लक, सैयद और लोदी; सल्तनत का शासन','tughlaq'),
       ('14. Vijayanagar, Bahmani and other states','14. विजयनगर, बहमनी और अन्य राज्य','south'),
       ('15. Bhakti, Sufi and the Sikh Gurus','15. भक्ति, सूफ़ी और सिख गुरु','bhakti'),
       ('16. The Mughals','16. मुगल','mughal'),
       ('17. The Marathas','17. मराठा','maratha'),
       ('18. Battles in order, to 1761','18. युद्ध क्रम से, 1761 तक','battles'),
       ('19. Foreign travellers','19. विदेशी यात्री','travel'),
       ('20. Books, authors and buildings','20. ग्रंथ, लेखक और भवन','books')]
    D={**A,**B}
    for a,h,k in S:
        if k=='battles': b+=h3(a,h)+tb(W,['Battle|युद्ध','Year|वर्ष','Between|किनके बीच','Winner and result|विजेता और परिणाम'])
        else: b+=h3(a,h)+tb(D[k]+K.get(k,[]),[pt,rem])
    H=['Topic|विषय','In one line|एक पंक्ति में']
    b+=P('Part 2: Asked and likely','भाग 2: पूछे गए और संभावित')
    b+=h3('A. Asked in Constable June 2026','A. कांस्टेबल जून 2026 में पूछे गए')+tb(O.A,H)
    b+=h3('B. Asked in SI','B. SI में पूछे गए')+tb(O.B,H)
    b+=h3('C1. Asked in Constable 2018, 2019 and 2024','C1. कांस्टेबल 2018, 2019 और 2024 में पूछे गए')+tb(O.C1,H)
    b+=h3('C2. Likely next','C2. अगली बार संभावित')+tb(O.C2,H)
    b+=lib.box('trick',s(O.TRICK[0]),s(O.TRICK[1]))
    b+=lib.box('trap',s(O.TRAP[0]),s(O.TRAP[1]))
    return page(L('UP Police Constable: Ancient and Medieval History','UP पुलिस कांस्टेबल: प्राचीन और मध्यकालीन इतिहास'),L('Full chapter first, then the asked and likely rows','पहले पूरा अध्याय, फिर पूछे गए और संभावित'),L('General Knowledge · 6 Constable papers of June 2026 and 27 SI papers (23 of 2021, 4 of March 2026)','सामान्य ज्ञान · जून 2026 के 6 कांस्टेबल पेपर और 27 SI पेपर (2021 के 23, मार्च 2026 के 4)'),b,l,tight=True)
for l in('en','hi'): pdf('UP-Police-Constable-Ancient-Medieval-History-'+l.upper(),build(l))
