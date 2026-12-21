# Sheet: भारत का भूगोल / Geography of India, UP Police Constable, English and Hindi, full coverage.
# Built like making_constitution.py. Run from pyq-kits/up-notes/src. Part 1 = full coverage; Part 2 = the first sheet's asked/likely rows.
import core,sys,os
from core import *
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo_india_cov import S,ST,UT
from geo_india_more import MORE
for _k,_v in MORE.items(): S[_k]=S[_k]+_v
from geo_india_full import FULL,TRAP2
for _k,_v in FULL.items(): S[_k]=S[_k]+_v
from geo_india_add import ADD,BR,RAM
for _k,_v in ADD.items(): S[_k]=S[_k]+_v
import geo_india_old as O
core.CSS+='thead{break-after:avoid}tr{break-inside:avoid}tbody tr:first-child{break-before:avoid}.tight th,.tight td{padding:2px 6px!important}'
core.CSS+="\n.tg.l{background:#ece4fb;color:#5b2ca0}.part{background:#1F2A44;color:#fff;font-weight:700;font-size:12pt;padding:5px 11px;border-radius:7px;margin:12px 0 4px;border-left:7px solid #F26B1D;break-after:avoid}"
core.CSS+="\nh3{font-size:10.5pt;color:#1F2A44;margin:6px 0 3px;break-after:avoid}.g2{display:grid;grid-template-columns:repeat(2,1fr);gap:0 14px;font-size:8.9pt;margin:4px 0}.g2 div{border-bottom:1px solid #e3e8ef;padding:2px 0;break-inside:avoid}.g2 b{color:#F26B1D;display:inline-block;min-width:20px}"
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
    b=b[:-4]+' '+tag('*',l)+L(' = asked in UP Constable 2018–2024, or likely next. “–” = for full coverage.',' = कांस्टेबल 2018–2024 में पूछा गया या आगे संभावित। “–” = पूरी जानकारी के लिए।')+'</p>'
    if l=='en': b=b.replace('Tag = the latest SI shift that asked it:','Tag = the latest paper that asked it: <span class="tg c">8 Jun 26 S1</span> Constable 2026,')
    b+=lib.box('key',L('How to read this sheet','यह शीट कैसे पढ़ें'),L('<b>Part 1</b> covers the whole chapter, topic by topic, in tables. A tag in the last column means a UP Police paper asked that fact. <b>Part 2</b> (at the end) keeps every row of the first sheet: asked in Constable June 2026, asked in SI, likely next, the trick and the trap. Uttar Pradesh’s own geography is left for the separate UP sheet. Figures are as of 18 December 2026.','<b>भाग 1</b> में पूरा अध्याय, विषयवार, तालिकाओं में। अंतिम कॉलम में टैग का अर्थ: यह तथ्य UP पुलिस के पेपर में पूछा गया। <b>भाग 2</b> (अंत में) में पहली शीट की हर पंक्ति: कांस्टेबल जून 2026 में पूछे गए, SI में पूछे गए, संभावित, ट्रिक और ट्रैप। उत्तर प्रदेश का भूगोल अलग UP शीट में है। आँकड़े 18 दिसंबर 2026 तक के।'))
    b+=P('Part 1: Full coverage','भाग 1: पूरा अध्याय')
    b+=h3('1. Location, size and borders','1. स्थिति, आकार और सीमाएँ')+tb(S['loc'],[pt,rem])
    b+=h3('2. Neighbours','2. पड़ोसी देश')+tb(S['nb'],['Country|देश','Border|सीमा','States/UTs on the border|सीमा वाले राज्य/केंद्रशासित','Line or note|रेखा या टिप्पणी'])
    b+=lib.box('trick',L('Trick: one state, three countries','ट्रिक: एक राज्य, तीन देश'),L('<b>Sikkim</b> touches Nepal, Bhutan, China. <b>West Bengal</b> touches Nepal, Bhutan, Bangladesh. <b>Arunachal</b> touches Bhutan, China, Myanmar. <b>Mizoram</b> touches Bangladesh and Myanmar.','<b>सिक्किम</b>: नेपाल, भूटान, चीन। <b>पश्चिम बंगाल</b>: नेपाल, भूटान, बांग्लादेश। <b>अरुणाचल</b>: भूटान, चीन, म्यांमार। <b>मिज़ोरम</b>: बांग्लादेश और म्यांमार।'))
    b+=h3('3. Seas, channels and islands','3. समुद्र, चैनल और द्वीप')+tb(S['sea'],[pt,rem])
    g=lambda xs:'<div class="g2">'+''.join(f'<div><b>{n+1}</b> {s(x)}</div>' for n,x in enumerate(xs))+'</div>'
    b+='<div style="break-inside:avoid">'+h3('4. 28 states and their capitals','4. 28 राज्य और राजधानियाँ')+g(ST)+'</div>'
    b+='<div style="break-inside:avoid">'+h3('5. 8 Union Territories','5. 8 केंद्रशासित प्रदेश')+g(UT)+L('<p class="lg">Kerala became <b>Keralam</b> from 25 August 2026. Amaravati became the capital of Andhra Pradesh by law in April 2026 (from 2 June 2024). J&K is still a UT on 18 December 2026.</p>','<p class="lg">25 अगस्त 2026 से केरल का नाम <b>केरलम</b>। अप्रैल 2026 के क़ानून से अमरावती आंध्र प्रदेश की राजधानी (2 जून 2024 से)। 18 दिसंबर 2026 को जम्मू-कश्मीर अभी केंद्रशासित प्रदेश है।</p>')+'</div>'
    b+=h3('6. The Himalaya','6. हिमालय')+tb(S['him'],[pt,rem])
    b+=h3('7. Peaks','7. चोटियाँ')+tb(S['peak'],['Peak|चोटी','Height|ऊँचाई','Where|कहाँ'])
    b+=h3('8. Passes','8. दर्रे')+tb(S['pass'],['Pass|दर्रा','Links|जोड़ता है'])
    b+=h3('9. Plains, plateaus, hills, desert and coasts','9. मैदान, पठार, पहाड़ियाँ, मरुस्थल और तट')+tb(S['land'],[pt,rem])
    b+=h3('10. Himalayan rivers','10. हिमालयी नदियाँ')+tb(S['hriv'],['River|नदी','Source|उद्गम','Remember|याद रखें'])
    b+=h3('11. Peninsular rivers','11. प्रायद्वीपीय नदियाँ')+tb(S['priv'],['River|नदी','Source|उद्गम','Remember|याद रखें'])
    b+=tb(S['rmisc'],[pt,rem])
    b+=h3('12. Waterfalls','12. जलप्रपात')+tb(S['fall'],['Waterfall|जलप्रपात','River and place|नदी और स्थान'])
    b+=h3('13. Lakes','13. झीलें')+tb(S['lake'],['Lake|झील','Remember|याद रखें'])
    b+=h3('14. Dams and river projects','14. बाँध और नदी परियोजनाएँ')+tb(S['dam'],['Dam|बाँध','River|नदी','State and fact|राज्य और तथ्य'])
    b+=h3('15. Climate','15. जलवायु')+tb(S['clim'],[pt,rem])
    b+=h3('16. Soils','16. मिट्टियाँ')+tb(S['soil'],['Soil|मिट्टी',rem])
    b+=h3('17. Forests','17. वन')+tb(S['forest'],[pt,rem])
    b+=h3('18. National parks and sanctuaries','18. राष्ट्रीय उद्यान और अभयारण्य')+tb(S['np'],['Park|उद्यान','State and fact|राज्य और तथ्य'])
    b+=h3('19. Conservation in numbers','19. संरक्षण के आँकड़े')+tb(S['cons'],[pt,rem])
    b+=h3('20. Biosphere reserves (18)','20. जीवमंडल आरक्षित क्षेत्र (18)')+tb(BR,['Reserve|आरक्षित क्षेत्र','State|राज्य','Year, UNESCO and fact|वर्ष, यूनेस्को और तथ्य'])
    b+=h3('21. Wetlands and Ramsar sites','21. आर्द्रभूमि और रामसर स्थल')+tb(RAM,[pt,rem])
    b+=h3('22. Agriculture','22. कृषि')+tb(S['agri'],[pt,rem])
    b+=h3('23. Minerals','23. खनिज')+tb(S['min'],['Mineral|खनिज','Where|कहाँ'])
    b+=h3('24. Energy','24. ऊर्जा')+tb(S['energy'],[pt,rem])
    b+=h3('25. Industries','25. उद्योग')+tb(S['ind'],[pt,rem])
    b+=h3('26. Transport','26. परिवहन')+tb(S['trans'],[pt,rem])
    b+=h3('27. Population','27. जनसंख्या')+tb(S['pop'],[pt,rem])
    b+=h3('28. Tribes','28. जनजातियाँ')+tb(S['tribe'],['Region|क्षेत्र','Tribes|जनजातियाँ'])
    b+=h3('29. Largest, longest, highest and nicknames','29. सबसे बड़े, लंबे, ऊँचे और उपनाम')+tb(S['sup'],[pt,rem])
    b+=lib.box('trap',L('Trap: old answers that changed','यहाँ ग़लती होती है: पुराने उत्तर जो बदल गए'),L('Coastline is now <b>11,098.81 km</b> (old 7,516.6 km). · Longest platform is <b>Hubballi</b> (Gorakhpur was the old answer). · Densest state is <b>Bihar</b> (West Bengal in older books). · Highest waterfall: <b>Kunchikal</b>; Jog is the old “highest” answer. · The Andaman capital is now <b>Sri Vijaya Puram</b>. · Andhra’s capital is <b>Amaravati</b>, not Hyderabad.','तटरेखा अब <b>11,098.81 किमी</b> (पुरानी 7,516.6 किमी)। · सबसे लंबा प्लेटफ़ॉर्म <b>हुबली</b> (पुराना उत्तर गोरखपुर)। · सबसे घना राज्य <b>बिहार</b> (पुरानी किताबों में प. बंगाल)। · सबसे ऊँचा प्रपात <b>कुंचिकल</b>; जोग पुराना उत्तर। · अंडमान की राजधानी अब <b>श्री विजय पुरम</b>। · आंध्र की राजधानी <b>अमरावती</b>, हैदराबाद नहीं।'))
    b+=lib.box('trap',s(TRAP2[0]),s('|'.join(TRAP2[1:])))
    # ---------- Part 2: the first sheet, kept whole ----------
    H=['Topic|विषय','In one line|एक पंक्ति में']
    b+=P('Part 2: Asked and likely (the first sheet, kept whole)','भाग 2: पूछे गए और संभावित (पहली शीट, पूरी)')
    b+=h3('A. Asked in Constable June 2026','A. कांस्टेबल जून 2026 में पूछे गए')+tb(O.A,H)
    b+=h3('B. Asked in SI','B. SI में पूछे गए')+tb(O.B,H)
    b+=lib.box('trick',s(O.TRICK[0]),s(O.TRICK[1]))
    b+=lib.box('trap',s(O.TRAP[0]),s(O.TRAP[1]))
    b+=h3('C1. Asked in Constable 2018, 2019 and 2024','C1. कांस्टेबल 2018, 2019 और 2024 में पूछे गए')+tb(O.C1,H)
    b+=h3('C2. Big lasting facts','C2. बड़े स्थायी तथ्य')+tb(O.C2,H)
    b+=h3('C3. Latest (as of 18 December 2026)','C3. ताज़ा स्थिति (18 दिसंबर 2026 तक)')+tb(O.C3,H)
    return page(L('UP Police Constable: Geography of India','UP पुलिस कांस्टेबल: भारत का भूगोल'),L('Full chapter first, then the asked and likely rows','पहले पूरा अध्याय, फिर पूछे गए और संभावित'),L('General Knowledge · 6 Constable papers of June 2026 and 27 SI papers (23 of 2021, 4 of March 2026)','सामान्य ज्ञान · जून 2026 के 6 कांस्टेबल पेपर और 27 SI पेपर (2021 के 23, मार्च 2026 के 4)'),b,l,tight=True)
for l in('en','hi'): pdf('UP-Police-Constable-India-Geography-'+l.upper(),build(l))
seen=set()
for c,r,d in LOG:
    if (c,r) not in seen: seen.add((c,r)); print(c[:40],'#',r,'#',d[0][:60],'#',d[1][:35])
