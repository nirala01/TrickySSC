"""Makes the website notes pages from the same source files as the PDFs.
   python3 build_web.py SRC_DIR OUT_DIR    (needs core.py of pyq-kits/up-notes/src on PYTHONPATH)"""
import sys,os,re,html,io,contextlib,json
import core
SRC,OUT=sys.argv[1:3]; ROOT=core.ROOT; S='https://trickyssc.com/'
UPD='18 December 2026'
MN={'Mar':'march','मार्च':'march','Jun':'june','जून':'june'}
# ---------- list of all notes: key, exam, group, English name, Hindi name, what is inside, source, langs, file ----------
C='Constitution';A='Special Acts';H='General Hindi'
N=[
('si',C,'Making of the Constitution','संविधान निर्माण, प्रस्तावना, अनुसूचियाँ','Making, sources, Preamble and 12 schedules','making_constitution','up-police-si-making-of-constitution-notes'),
('si',C,'Union, States and Citizenship','संघ, राज्य और नागरिकता','Articles 1 to 11, new states','union_states','up-police-si-union-states-citizenship-notes'),
('si',C,'Fundamental Rights and Writs','मौलिक अधिकार और रिट','Articles 12 to 35, five writs','fundamental_rights','up-police-si-fundamental-rights-notes'),
('si',C,'Directive Principles and Duties','नीति निदेशक तत्व और मौलिक कर्तव्य','Articles 36 to 51A','dpsp_duties','up-police-si-directive-principles-duties-notes'),
('si',C,'President, Vice President, Governor','राष्ट्रपति, उपराष्ट्रपति, राज्यपाल','Election, powers, emergency','president','up-police-si-president-governor-notes'),
('si',C,'Parliament','संसद','Lok Sabha, Rajya Sabha, Bills, Budget, committees','parliament','up-police-si-parliament-notes'),
('si',C,'Prime Minister, Chief Minister, State Legislature','प्रधानमंत्री, मुख्यमंत्री, राज्य विधानमंडल','Council of Ministers, Vidhan Sabha','pm_cm_legislature','up-police-si-prime-minister-chief-minister-notes'),
('si',C,'Supreme Court and High Courts','सर्वोच्च और उच्च न्यायालय','Judges, writs, PIL, big cases','supreme_court','up-police-si-supreme-court-high-court-notes'),
('si',C,'Panchayats and Municipalities','पंचायत और नगरपालिका','73rd and 74th Amendments','panchayats','up-police-si-panchayat-municipality-notes'),
('si',C,'Centre and State Relations','केंद्र-राज्य संबंध','Three lists, taxes, tribunals','centre_state','up-police-si-centre-state-relations-notes'),
('si',C,'Elections and Commissions','चुनाव और आयोग','Election Commission, UPSC, CAG','elections_bodies','up-police-si-elections-commissions-notes'),
('si',C,'Amendments','संविधान संशोधन','1st to 107th Amendment','amendments','up-police-si-constitution-amendments-notes'),
('si',A,'IT Act and Cyber Crime','आईटी अधिनियम और साइबर अपराध','Sections with today’s punishments','it_act_cyber_crime','up-police-si-it-act-cyber-crime-notes'),
('si',A,'Environment and Wildlife Acts','पर्यावरण और वन्यजीव अधिनियम','Ten Acts, NGT, conventions','environment_wildlife_acts','up-police-si-environment-wildlife-acts-notes'),
('si',A,'Income Tax Law and GST','आयकर क़ानून और GST','Old and new section numbers','income_tax_law','up-police-si-income-tax-notes'),
('si',A,'Land Acquisition and UP Revenue','भूमि अर्जन और UP भू-राजस्व','2013 Act, UP Revenue Code','land_acquisition_revenue','up-police-si-land-acquisition-revenue-notes'),
('con',C,'Constitution One-Liners','संविधान वन-लाइनर','Asked in Constable, then SI, then likely','constable_constitution_oneliners','up-police-constable-constitution-notes'),
]
HS={'Varnamala, Sangya to Avyay': ('hindi_varn_sangya_avyay', 'varnamala-sangya-avyay'), 'Sandhi, Samas, Upsarg, Pratyay': ('hindi_sandhi_samas_upsarg_pratyay', 'sandhi-samas-upsarg-pratyay'), 'Ling, Vachan, Karak, Vachya': ('hindi_ling_vachan_karak', 'ling-vachan-karak'), 'Vilom and Samshrut Bhinnarthak': ('hindi_vilom_samshrut', 'vilom-shabd'), 'Paryayvachi and Anekarthi': ('hindi_paryay_anekarthi', 'paryayvachi-anekarthi'), 'Ek Shabd, Tatsam, Tadbhav': ('hindi_ekshabd_tatsam', 'ek-shabd-tatsam-tadbhav'), 'Muhavare and Lokoktiyan': ('hindi_muhavare_lokokti', 'muhavare-lokoktiyan'), 'Ras, Chhand, Alankar': ('hindi_ras_chhand_alankar', 'ras-chhand-alankar'), 'Vartani and Vakya Shuddhi': ('hindi_vartani_vakya_gadyansh', 'vartani-vakya-shuddhi'), 'Sahitya 1: Adikal to Ritikal': ('hindi_sahitya1_adikal_bhakti_riti', 'hindi-sahitya-adikal-ritikal'), 'Sahitya 2: Modern Poetry': ('hindi_sahitya2_adhunik_kavita', 'hindi-sahitya-adhunik-kavya'), 'Sahitya 3: Prose': ('hindi_sahitya3_gadya', 'hindi-sahitya-gadya'), 'Sahitya 4: Awards': ('hindi_sahitya4_puraskar', 'hindi-sahitya-puraskar'), 'Sahitya 5: Bhasha and Rajbhasha': ('hindi_sahitya5_boli_rajbhasha_patrika', 'hindi-boliyan-rajbhasha')}
for e,h,d in [('Varnamala, Sangya to Avyay','वर्णमाला, संज्ञा से अव्यय','Parts of speech'),('Sandhi, Samas, Upsarg, Pratyay','संधि, समास, उपसर्ग, प्रत्यय','Word formation'),('Ling, Vachan, Karak, Vachya','लिंग, वचन, कारक, वाच्य, विराम','Grammar rules'),
 ('Vilom and Samshrut Bhinnarthak','विलोम और समश्रुत भिन्नार्थक','Opposites and word pairs'),('Paryayvachi and Anekarthi','पर्यायवाची और अनेकार्थी','Word lists'),('Ek Shabd, Tatsam, Tadbhav','एक शब्द, तत्सम, तद्भव, देशज','One-word answers'),
 ('Muhavare and Lokoktiyan','मुहावरे और लोकोक्तियाँ','Idioms and proverbs'),('Ras, Chhand, Alankar','रस, छंद, अलंकार','Rules with examples'),('Vartani and Vakya Shuddhi','वर्तनी, वाक्य शुद्धि, वाक्य भेद','Spelling and sentences'),
 ('Sahitya 1: Adikal to Ritikal','साहित्य 1: आदिकाल से रीतिकाल','Periods and poets'),('Sahitya 2: Modern Poetry','साहित्य 2: आधुनिक काव्य','Poets and works'),('Sahitya 3: Prose','साहित्य 3: गद्य','Novels, stories, plays'),
 ('Sahitya 4: Awards','साहित्य 4: पुरस्कार','Jnanpith, Akademi, Vyas'),('Sahitya 5: Bhasha and Rajbhasha','साहित्य 5: बोलियाँ और राजभाषा','Dialects, journals, terms')]: N.append(('both',H,e,h,d,HS[e][0],'up-police-'+HS[e][1]+'-notes'))
# Constable has its own copy of the General Hindi chapters, without SI wording
N+=[('con',)+n[1:6]+(n[6].replace('up-police-','up-police-constable-'),) for n in N if n[0]=='both']
# the 12 Constitution chapters also stand under Constable, without any SI wording; the one-liners come last, for revision
CE=[('con',C,n[2],n[3],n[4],n[5],n[6].replace('police-si','police-constable')) for n in N if n[0]=='si' and n[1]==C]
k1=next(i for i,n in enumerate(N) if n[5]=='constable_constitution_oneliners'); one=N.pop(k1); N[k1:k1]=CE+[one[:2]+('Constitution One-Liners (Revision)','संविधान वन-लाइनर (रिविज़न)')+one[4:]]
G,U,B,P='General Knowledge','UP GK','BNS and BNSS','Human Rights, Police and PIL'
NEW21=[
('both',G,'Awards and Honours','पुरस्कार और सम्मान','Bharat Ratna to Nobel, sports and film awards','constable_awards_honours','up-police-awards-honours-notes'),
('both',G,'Important Days','महत्वपूर्ण दिवस','Indian and world days by month','constable_important_days','up-police-important-days-notes'),
('both',G,'Books and Authors','पुस्तकें और लेखक','Old and new books, who wrote them','constable_books_authors','up-police-books-authors-notes'),
('both',G,'Organisations and Headquarters','संगठन और मुख्यालय','UN bodies, groupings, Indian bodies','constable_organisations_hq','up-police-organisations-headquarters-notes'),
('both',G,'Geography of India','भारत का भूगोल','Physical, rivers, states, parks','constable_india_geography','up-police-geography-of-india-notes'),
('both',G,'World Geography, Capitals, Currencies','विश्व का भूगोल, राजधानी, मुद्रा','Solar system to countries and currencies','constable_world_geography','up-police-world-geography-notes'),
('both',G,'Economy, Banking and GST','अर्थव्यवस्था, बैंकिंग, GST','RBI, banks, budget, GST, plans','constable_economy_banking_gst','up-police-economy-banking-gst-notes'),
('both',G,'Art, Culture, Dance, Festivals','कला, संस्कृति, नृत्य, त्योहार','Dance, music, painting, architecture','constable_art_culture','up-police-art-culture-notes'),
('both',G,'Ancient and Medieval History','प्राचीन और मध्यकालीन इतिहास','Indus to the Mughals and Marathas','constable_ancient_medieval_history','up-police-ancient-medieval-history-notes'),
('both',G,'Modern History and Freedom Struggle','आधुनिक इतिहास और स्वतंत्रता संग्राम','1757 to 1947','constable_modern_history','up-police-modern-history-notes'),
('both',G,'General Science','सामान्य विज्ञान','Biology, chemistry, physics, space','constable_general_science','up-police-general-science-notes'),
('both',G,'Computer','कंप्यूटर','Hardware, software, internet, terms','constable_computer','up-police-computer-notes'),
('both',G,'Sports','खेल','Players, records, cups, stadiums','constable_sports','up-police-sports-notes'),
('both',G,'Government Schemes','सरकारी योजनाएँ','Central schemes with years','constable_government_schemes','up-police-government-schemes-notes'),
('both',G,'Cyber Crime and Social Media','साइबर अपराध और सोशल मीडिया','Frauds, IT Act, helplines, apps','constable_cyber_social_media','up-police-cyber-crime-social-media-notes'),
('both',U,'UP at a Glance: Divisions, Districts, Police','उ.प्र. का परिचय: मंडल, ज़िले, पुलिस','Basics, 18 divisions, 75 districts','constable_up_general','up-police-up-gk-introduction-administration-notes'),
('both',U,'History of UP and 1857','उ.प्र. का इतिहास और 1857','Ancient to 1947, 1857 place by place','constable_up_history','up-police-up-gk-history-1857-notes'),
('both',U,'Geography, Rivers, Forests of UP','उ.प्र. का भूगोल, नदियाँ, वन','Rivers, soils, parks, Ramsar sites','constable_up_geography','up-police-up-gk-geography-notes'),
('both',U,'Art, Culture, Places, Education','उ.प्र. की कला, संस्कृति, स्थल, शिक्षा','Dances, ODOP, GI, places, universities','constable_up_culture','up-police-up-gk-culture-places-education-notes'),
('both',U,'Economy, Expressways, Schemes','उ.प्र. की अर्थव्यवस्था, एक्सप्रेसवे, योजनाएँ','Budget, farming, expressways, airports','constable_up_economy','up-police-up-gk-economy-transport-notes'),
('si',A,'Motor Vehicles Act and Traffic Rules','मोटर वाहन अधिनियम और यातायात नियम','Licence, fines table, 2019 and 2026 changes','si_motor_vehicles','up-police-si-motor-vehicles-act-notes'),
('si',A,'National Security Act','राष्ट्रीय सुरक्षा अधिनियम','Detention, time limits, Art. 22','si_national_security','up-police-si-national-security-act-notes'),
('si',A,'RTI, Corruption, Lokpal, CVC','RTI, भ्रष्टाचार, लोकपाल, CVC','RTI, PC Act, Lokpal, CVC, CBI','si_rti_corruption','up-police-si-rti-corruption-lokpal-notes'),
('si',A,'Laws for Women','महिलाओं के क़ानून','Dowry, DV, POSH, PCPNDT, BNS','si_women_laws','up-police-si-laws-for-women-notes'),
('si',A,'Laws for Children and SC/ST','बच्चों और SC/ST के क़ानून','POCSO, JJ, RTE, Atrocities Act','si_children_scst','up-police-si-laws-for-children-sc-st-notes'),
('si',A,'Other Acts','अन्य अधिनियम','RERA, disaster, NIA, property terms','si_other_acts','up-police-si-other-acts-notes'),
('si',B,'BNS: Offences and Punishments','BNS: अपराध और दंड','Chapter map, offences with IPC numbers','si_bns_offences','up-police-si-bns-offences-punishments-notes'),
('si',B,'BNSS: Procedure, Arrest, Bail','BNSS: प्रक्रिया, गिरफ़्तारी, ज़मानत','FIR to judgment, arrest rights, bail','si_bnss_procedure','up-police-si-bnss-procedure-arrest-bail-notes'),
('si',B,'IPC to BNS, CrPC to BNSS, and BSA','IPC से BNS, CrPC से BNSS और BSA','Number tables, evidence, maxims','si_bns_conversion_bsa','up-police-si-ipc-crpc-conversion-bsa-notes'),
('both',P,'Human Rights and NHRC','मानव अधिकार और NHRC','UDHR, conventions, 1993 Act, NHRC','si_human_rights','up-police-human-rights-nhrc-notes'),
('both',P,'Police Acts, Police System and PIL','पुलिस अधिनियम, पुलिस व्यवस्था और PIL','Reform bodies, forces, UP Police, PIL','si_police_pil','up-police-police-acts-system-pil-notes')]
N+=NEW21; NEWF={n[6] for n in NEW21}
# 21 Dec 2026: the official Mental Aptitude topics (14), in three chapters made here (src/ma_*.py)
M='Mental Aptitude'
NEWMA=[('both',M,'Public Interest, Law and Order, Crime Control, Rule of Law','जनहित, क़ानून-व्यवस्था, अपराध नियंत्रण, विधि का शासन','4 official topics','ma_law_order','up-police-mental-aptitude-law-order-rule-of-law-notes'),
('both',M,'Communal Harmony, Minorities, Gender Sensitivity','सांप्रदायिक सद्भाव, अल्पसंख्यक और वंचित वर्ग, जेंडर संवेदनशीलता','3 official topics','ma_harmony_gender','up-police-mental-aptitude-communal-harmony-gender-notes'),
('both',M,'Police System, Professional Knowledge, Adaptability, Mental Toughness','पुलिस व्यवस्था, व्यावसायिक जानकारी, अनुकूलन, मानसिक दृढ़ता','7 official topics','ma_police_profession','up-police-mental-aptitude-police-profession-conduct-notes')]
N+=NEWMA; NEWF|={n[6] for n in NEWMA}
LIVE=[n for n in N if n[6]]
# ---------- read one sheet through core.pdf ----------
def sheets(src):
    got={}; core.LOG.clear(); css=core.CSS; core.pdf=lambda name,h:got.__setitem__('en' if name.endswith('-EN') else 'hi',(h,len({r for _,r,_ in core.LOG})))
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(f'{SRC}/{src}.py',encoding='utf8').read(),src,'exec'),{'__name__':'x','__file__':os.path.abspath(f'{SRC}/{src}.py')})
    core.CSS=css; return got,sorted({r for _,r,_ in core.LOG})
esc=lambda x:html.escape(x,quote=True)
strip=lambda x:html.unescape(re.sub('<[^>]+>','',x)).strip()
def link(m):
    cls,txt=m[1],m[2]; k=re.match(r'(\d+) (\S+) (\d\d) S(\d)$',txt)
    if k and k[3]=='26' and k[2] in MN:
        ex='constable' if cls=='c' else 'si'; f=f'pyq/up-police-{ex}-{k[1]}-{MN[k[2]]}-2026-shift-{k[4]}.html'
        assert os.path.exists(ROOT+'/'+f),f
        return f'<a class="tg {cls}" href="{S}{f}">{txt}</a>'
    return m[0]
def convert(h,l):
    b=h[h.index('<body'):]; b=b[b.index('>')+1:b.rindex('<div class="end">')]
    b=re.sub(r'^<div class="mast">.*?</div>(?=\s*<)','',b[b.index('<div class="mast">'):],count=1,flags=re.S) if False else b[re.search(r'<div class="mast">(?:<div class="brand">.*?</div>)?.*?</div>',b,re.S).end():]
    b=re.sub(r'<p class="lg">.*?</p>','',b,count=1,flags=re.S)
    b=re.sub(r'<h3>(.*?)</h3>',r'<h4>\1</h4>',b,flags=re.S); b=re.sub(r'<h2[^>]*>(.*?)</h2>',r'<h3>\1</h3>',b,flags=re.S)
    toc=[]
    def part(m):
        nl=' class="nl"' if 'part nl' in m[0][:20] else ''; toc.append(m[1]); return f'<h2{nl} id="p{len(toc)}">{m[1]}</h2>'
    b=re.sub(r'<div class="part(?: nl)?"[^>]*>(.*?)</div>',part,b,flags=re.S)
    for x,y in (('How to use this sheet','How to use this chapter'),('यह शीट','यह अध्याय'),('इस शीट','इस अध्याय'),('पिछली शीटों','पिछले अध्यायों'),('शीटों','अध्यायों'),('शीट','अध्याय')): b=b.replace(x,y)
    b=re.sub(r'<span class="tg ([abcl])">(.*?)</span>',link,b)
    def row(m):
        x=m[1]; k='a' if re.search(r'class="tg [abc]"',x) else ('l' if 'class="tg l"' in x else 'o'); return f'<tr class="r{k}">{x}</tr>'
    b=re.sub(r'<tbody>(.*?)</tbody>',lambda m:'<tbody>'+re.sub(r'<tr>(.*?)</tr>',row,m[1],flags=re.S)+'</tbody>',b,flags=re.S)
    def tbl(m):
        n=len(re.findall(r'<th',m[0].split('</thead>')[0])); t='class=t' in m[0] or 'class="t"' in m[0]
        x=m[0]; h0=re.search(r'<th(?: [^>]*)?>(.*?)</th>',x)[1]
        if h0 in('Art.','अनु.'): x=re.sub(r'<td class="k">(?=\d)',f'<td class="k"><i class="ap">{h0} </i>',x)
        x=re.sub(r'<td class="?t"?>((?:(?!</td>).)*)</td>',lambda c:c[0] if re.search(r'class="(?:tg|no)\b',c[1]) or strip(c[1]) in('','–','-') else f'<td>{c[1]}</td>',x,flags=re.S)
        hs=[strip(y) for y in re.findall(r'<th(?: [^>]*)?>(.*?)</th>',x)]
        if len(hs)==6 and hs[:3]==hs[3:] or len(hs)==6 and hs[:2]*3==hs: return f'<div class="tw wide d{3 if hs[:3]==hs[3:] else 2}">{x}</div>'
        return f'<div class="tw {"facts" if t and n in(3,4,5) else "wide"}">{x}</div>'
    b=re.sub(r'<table>.*?</table>',tbl,b,flags=re.S)
    b=b.replace('<th></th>','')
    # practice questions open one by one
    q=re.findall(r'<div class="q"><b>Q\d+\.</b>\s*(.*?)</div>',b,re.S); a=re.search(r'<div class="ans"><b>.*?</b>\s*(.*?)</div>',b,re.S)
    if q and a:
        an=[re.sub(r'^\s*<b>Q\d+\.</b>\s*','',x).strip() for x in a[1].split('&nbsp;|&nbsp;')]; assert len(q)==len(an),(len(q),len(an))
        new='<div class="pq">'+''.join(f'<details><summary><b>{i+1}.</b> {x}</summary><p>{y}</p></details>' for i,(x,y) in enumerate(zip(q,an)))+'</div>'
        i=b.index('<div class="q">'); j=b.index(a[0])+len(a[0]); b=b[:i]+new+b[j:]
    return b,toc
def noSI(b,l):
    """Constable edition: SI paper tags become a plain "Asked" tag, SI wording goes. Constable June 2026 tags stay."""
    hi=l=='hi'; A='पूछा गया' if hi else 'Asked'
    b=re.sub(r'<(a|span) class="tg [ab]"[^>]*>.*?</\1>',f'<span class="tg a">{A}</span>',b,flags=re.S)
    b=re.sub(rf'(<span class="tg a">{A}</span>)(?:[\s,·]*<span class="tg a">{A}</span>)+',r'\1',b)
    for x,y in SIW: b=re.sub(x,y,b)
    k=[0]
    def gd(m): k[0]+=1; return f'<td class="k">गद्यांश {k[0]}</td>'
    b=re.sub(r'<td class="k">\d+ (?:मार्च|नव\.|दिसं\.) S\d[^<]*</td>',gd,b)  # reading passages were listed by SI shift
    return b
SIW=[(r'27 SI पेपरों में|SI के 27 पेपरों \(2021 और 2026\) में','UP पुलिस के पिछले पेपरों में'),(r'SI \(2021 और 2026\) की','UP पुलिस के पिछले पेपरों की'),(r'इन SI और जून 2026 के पेपरों','इन पेपरों'),(r'\(SI में पूछा\)','(पूछा गया)'),(r'\(SI में दो बार\)','(दो बार पूछा गया)'),
(r'SI, कांस्टेबल और दूसरी','कांस्टेबल और दूसरी'),(r'SI 2021 की एक पाली','2021 की एक पाली'),(r'SI 2021 ने','2021 के एक पेपर ने'),(r'में SI ने','में एक पेपर ने'),(r'<b>SI में पूछे गए</b>','<b>पूछे गए</b>'),(r'SI में ऐसे शब्द','पेपरों में ऐसे शब्द'),(r'SI पेपरों में आईं; पूछने की पाली [^।]*दी है।','UP पुलिस पेपरों में आईं।'),
(r'<b>15 नव\. S2 और 16 नव\. S1</b> में एक ही गद्यांश दोबारा आया','एक बार <b>एक ही गद्यांश दो पेपरों</b> में आया'),(r'<b>(?:SI )?\d+ (?:Mar|Nov|Dec|मार्च|नव\.) S\d Q\d+</b>:','<b>पूछा गया प्रश्न:</b>'),(r'<b>C (\d+ Jun S\d Q\d+)</b>',r'<b>\1</b>'),(r'\bSI की ','UP पुलिस पेपरों की '),
(r'(\d+) SI questions',r'\1 asked questions'),(r', all from SI papers|, सभी SI पेपरों से',''),(r', used because no SI paper asked about Art\. 11; it is not counted in the SI number',''),(r'; अनु\. 11 पर कोई SI प्रश्न नहीं था, इसलिए लिया गया; यह SI संख्या में नहीं गिना गया',''),
(r'(Asked in|कब पूछा)</th>','PYQ</th>'),(r'B\. Asked in SI papers','B. Asked in other UP Police papers'),(r' \(orange 2026, gr[ea]y 2021\)',' (orange)'),(r' \(नारंगी 2026, ग्रे 2021\)',' (नारंगी)'),(r'Q1–Q3 were asked in March 2026, Q10 in 2021, the rest are likely','Q1–Q3 and Q10 were asked in UP Police papers, the rest are likely'),(r'Q1–Q3 मार्च 2026 में, Q10 2021 में पूछे गए','Q1–Q3 और Q10 UP पुलिस पेपरों में पूछे गए'),
(r'orange and gr[ea]y rows','orange rows'),(r'asked in SI papers','asked in UP Police papers'),(r'The SI answer for districts','The exam answer for districts'),(r'the SI answer','the answer in older papers'),(r'SI papers \(2021\) gave','Older papers (2021) gave'),(r'2021 SI answer key','2021 answer key'),
(r'SI के (\d+) पूछे गए प्रश्न',r'\1 पूछे गए प्रश्न'),(r'(\d+) पूछे गए SI प्रश्न',r'\1 पूछे गए प्रश्न'),(r'(\d+) SI प्रश्न',r'\1 पूछे गए प्रश्न'),(r'नारंगी और (?:स्लेटी|धूसर|ग्रे) (टैग वाली )?पंक्तियाँ',r'नारंगी \1पंक्तियाँ'),
(r'SI पेपरों में पूछे गए','UP पुलिस पेपरों में पूछे गए'),(r'ज़िलों का SI उत्तर','ज़िलों का परीक्षा वाला उत्तर'),(r'SI का उत्तर','पुराने पेपरों का उत्तर'),(r'SI पेपरों \(2021\) में','पुराने पेपरों (2021) में'),(r'2021 SI उत्तर कुंजी','2021 की उत्तर कुंजी')]
TPL={k:open(f'{os.path.dirname(os.path.abspath(__file__))}/tpl/up-police-{v}-notes.html',encoding='utf8').read() for k,v in {'si':'si','con':'constable','both':'si'}.items()}
CSSN=open(os.path.dirname(os.path.abspath(__file__))+'/notes.css',encoding='utf8').read()
EX={'si':('UP Police SI','up-police-si.html','up-police-si-notes.html'),'con':('UP Police Constable','up-police-constable.html','up-police-constable-notes.html'),'both':('UP Police','','')}
def shell(ex,lang,title,desc,kw,url,ld,main,alt='',typ='article',css=''):
    t=TPL[ex]; i=t.index('</head>'); head,body=t[:i],t[i:]
    head=re.sub(r'<html lang="\w+">',f'<html lang="{lang}">',head)
    head=re.sub(r'<title>.*?</title>',lambda m:f'<title>{esc(title)}</title>',head)
    for n,v in (('name="description"',desc),('name="keywords"',kw),('property="og:title"',title),('property="og:description"',desc),('property="og:url"',S+url),('property="og:type"',typ)):
        head,c=re.subn(rf'<meta {n} content="[^"]*">',lambda m:f'<meta {n} content="{esc(v)}">',head); assert c==1,n
    head,c=re.subn(r'<link rel="canonical"[^>]*>',f'<link rel="canonical" href="{S}{url}">'+alt,head); assert c==1
    head=re.sub(r'<script type="application/ld\+json">.*?</script>\s*','',head,flags=re.S)
    if lang=='hi': head=head.replace('content="en_IN"','content="X"').replace('content="hi_IN"','content="en_IN"').replace('content="X"','content="hi_IN"')
    k=head.index('<style>'); head=head[:k]+'<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@graph":ld},ensure_ascii=False)+'</script>\n'+head[k:]+f'<style>/* TSSC-UPNOTES-V1 */\n{CSSN}{css}</style>\n'
    a=body.index('<div class="np-wrap">'); z=body.index('<!-- Nav auth sync'); body=body[:a]+main+'\n\n'+body[z:]
    open(f'{OUT}/{url}','w',encoding='utf8').write(head+body)
def crumb(ls): return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":S+u} for i,(n,u) in enumerate(ls)]}
W={'en':dict(asked='asked questions',all='All',a='Asked',l='Likely next',show='Show',inn='In this chapter',how='Tags show the latest paper that asked the fact.',o='SI 2026',g='SI 2021',c='Constable 2026',x='×3 = asked 3 times',lk='Not asked yet, good chance',upd='Checked on',home='Home',notes='Notes',nextt='Now practise it',none='No rows of this kind in this table.',top='Back to the top',err='Found a mistake? Tell us on',tap='Tap a question to see its answer.'),
'hi':dict(asked='पूछे गए प्रश्न',all='सभी',a='पूछे गए',l='संभावित',show='दिखाएँ',inn='इस अध्याय में',how='टैग बताता है कि यह तथ्य सबसे बाद में किस पेपर में पूछा गया।',o='SI 2026',g='SI 2021',c='कांस्टेबल 2026',x='×3 = 3 बार पूछा गया',lk='अभी नहीं पूछा, संभावना अच्छी',upd='जाँच की तिथि',home='होम',notes='नोट्स',nextt='अब अभ्यास करें',none='इस तालिका में ऐसी पंक्ति नहीं।',top='ऊपर जाएँ',err='कोई ग़लती दिखी? हमें बताएँ:',tap='उत्तर देखने के लिए प्रश्न पर टैप करें।')}
JS="""<script>/* TSSC-UPNOTES-V1: show all / asked / likely rows */
(function(){var r=document.querySelector('.un'),b=r.querySelectorAll('.flt button');
function set(k){r.setAttribute('data-f',k);b.forEach(function(x){x.setAttribute('aria-pressed',x.value===k)});
r.querySelectorAll('.tw').forEach(function(t){var any=k==='all'||t.querySelector(k==='a'?'.ra':'.rl');t.classList.toggle('none',!any)});
r.querySelectorAll('h3,h4').forEach(function(h){var n=h.nextElementSibling;h.classList.toggle('none',!!(n&&n.classList.contains('none')))});}
b.forEach(function(x){x.addEventListener('click',function(){set(x.value)})});})();</script>"""
CTA={'si':[('SI March 2026 papers','SI मार्च 2026 के पेपर','up-police-si-pyq.html','Free, with solutions','मुफ़्त, हल सहित'),('Law and GK questions asked','पूछे गए क़ानून और GK प्रश्न','up-police-si-law-gk-previous-year-questions.html','Only this subject','केवल यही विषय'),('All SI notes','SI के सभी नोट्स','up-police-si-notes.html','Every chapter, free','हर अध्याय, मुफ़्त')],
'con':[('Constable papers, 2018 to 2026','कांस्टेबल पेपर, 2018 से 2026','up-police-constable-pyq.html','Free, with solutions','मुफ़्त, हल सहित'),('GK questions asked','पूछे गए GK प्रश्न','up-police-constable-gk-previous-year-questions.html','Only this subject','केवल यही विषय'),('All Constable notes','कांस्टेबल के सभी नोट्स','up-police-constable-notes.html','Every chapter, free','हर अध्याय, मुफ़्त')]}
CTA['both']=[('SI Hindi questions asked','SI में पूछे गए हिंदी प्रश्न','up-police-si-hindi-previous-year-questions.html','',''),CTA['si'][2],CTA['con'][2]]
CTA['gk']=[CTA['con'][1],CTA['si'][2],CTA['con'][2]]
# TSSC-MOCKCTA-V1 (1 Jan 2027): mock test buttons come first in every chapter and list
MOCK={'si':('Free UP Police SI mock test', 'UP पुलिस SI फ्री मॉक टेस्ट', 'up-police-si-mock-test.html', 'Mock 1 and 2 are free', 'मॉक 1 और 2 मुफ़्त'),
'con':('Free UP Police Constable mock test', 'UP पुलिस कांस्टेबल फ्री मॉक टेस्ट', 'up-police-constable-mock-test.html', 'Mock 1 and 2 are free', 'मॉक 1 और 2 मुफ़्त')}
for _k,_m in (('si',('si',)),('con',('con',)),('both',('con','si')),('gk',('con','si'))): CTA[_k]=[MOCK[x] for x in _m]+CTA[_k]
def pat(ex,l,c=0):
    if ex=='si' and c: return '27 SI पेपर और जून 2026 के कांस्टेबल पेपर' if l=='hi' else '27 SI papers and the June 2026 Constable papers'
    if ex=='con': return 'UP पुलिस के पेपरों में पूछे गए तथ्य' if l=='hi' else 'Facts asked in UP Police papers'
    if ex=='both': return 'UP पुलिस SI और कांस्टेबल, दोनों के लिए' if l=='hi' else 'For UP Police SI and Constable'
    return '27 SI पेपर (2021 और 2026)' if l=='hi' else '27 real SI papers (2021 and 2026)'
HX={'si':'UP पुलिस SI','con':'UP पुलिस कांस्टेबल','both':'UP पुलिस'}
TG={'hi':('इस अध्याय की PDF चाहिए?','UP पुलिस नोट्स की PDF हमारे Telegram चैनल पर मुफ़्त मिलती है: 19 दिसंबर 2026 से रोज़ एक अध्याय।','Telegram से जुड़ें'),
'en':('Want this chapter as a PDF?','UP Police notes PDFs are free on our Telegram channel: one chapter a day from 19 December 2026.','Join Telegram'),
'hub':('Want these notes as PDFs?','Join our Telegram channel for the free PDFs: one chapter a day from 19 December 2026. <span lang="hi">रोज़ एक अध्याय की PDF, मुफ़्त।</span>','Join Telegram')}
def tg(k): a,b,c=TG[k]; return f'<aside class="tgb"><div><b>{a}</b><p>{b}</p></div><a href="https://t.me/trickyssc" target="_blank" rel="noopener">{c}</a></aside>'
TOP={'hi':('नोट्स की PDF चाहिए?','Telegram से जुड़ें, रोज़ एक अध्याय मुफ़्त (19 दिसंबर से)','Telegram से जुड़ें'),'en':('Want the notes PDF?','Join Telegram: one free chapter a day (from 19 December)','Join Telegram')}
def tgtop(l): a,b,c=TOP[l]; return f'<aside class="tgt"><div><b>{a}</b><p>{b}</p></div><a href="https://t.me/trickyssc" target="_blank" rel="noopener">{c}</a></aside>'
COUNT={}
for ex,grp,en,hi,dsc,src,file in LIVE:
    got,refs=sheets(src); n=len(refs); COUNT[file]=(n,list(got))
    for l,(h,_) in got.items():
        two=len(got)>1; url=file+('-hi' if l=='hi' and two else '')+'.html'; w=W[l]; e,eu,hu=EX[ex]
        b,toc=convert(h,l)
        if ex=='con': b=noSI(b,l); toc=[noSI(x,l) for x in toc]
        name=hi if l=='hi' else en
        na,nl=len(re.findall('<tr class="ra"',b)),len(re.findall('<tr class="rl"',b))
        if l=='hi': title=f'{name} नोट्स: {HX[ex]} | {n} पूछे गए प्रश्न'; desc=f'{HX[ex]} के लिए {name} के मुफ़्त नोट्स: {n} पूछे गए प्रश्न पेपर की तारीख़ के साथ, संभावित तथ्य और ट्रिक।'; h1=f'{name} नोट्स: {HX[ex]}'; kw=f'{name} नोट्स, {e} {en} notes in Hindi, {e} notes'
        else: title=f'{name} Notes for {e} | {n} Asked Questions'; desc=f'Free {name} notes for {e}: {n} questions really asked, each with its paper date, plus likely facts and tricks. In English and Hindi.'; h1=f'{name} Notes for {e}'; kw=f'{e} {name} notes, {e} constitution notes, {name} notes in Hindi' if file not in NEWF else f'{e} {name} notes, UP SI {name} notes in Hindi, UP Police SI law notes' if ex=='si' else f'{e} {name} notes, UP Police {name} notes in Hindi, UP Police SI and Constable notes'
        cr=f'<a href="{S}{eu}">{e}</a> &rsaquo; <a href="{S}{hu}">{w["notes"]}</a>' if ex!='both' else f'<a href="{S}up-police-si-notes.html">{"SI नोट्स" if l=="hi" else "SI Notes"}</a> &middot; <a href="{S}up-police-constable-notes.html">{"कांस्टेबल नोट्स" if l=="hi" else "Constable Notes"}</a>'
        cl=[('Home',''),(e,eu),('Notes',hu),(name,url)] if ex!='both' else [('Home',''),('UP Police SI Notes','up-police-si-notes.html'),(name,url)]
        alt=''
        if two:
            alt=''.join(f'\n<link rel="alternate" hreflang="{x}" href="{S}{file}{s}.html">' for x,s in (('en',''),('hi','-hi'),('x-default','')))
        sw=f'<a class="lang" href="{S}{file}{"" if l=="hi" else "-hi"}.html" hreflang="{"en" if l=="hi" else "hi"}">{"Read in English" if l=="hi" else "हिंदी में पढ़ें"}</a>' if two else ''
        lg=f'<p class="lg">{w["how"]} <span><i class="tg a">14 {"मार्च" if l=="hi" else "Mar"} 26 S1</i> {w["o"]}</span> <span><i class="tg b">13 {"नव." if l=="hi" else "Nov"} 21 S2</i> {w["g"]}</span> '+(f'<span><i class="tg c">8 {"जून" if l=="hi" else "Jun"} 26 S1</i> {w["c"]}</span> ' if 'tg c' in b else '')+f'<span><i class="tg l">{"संभावित" if l=="hi" else "Likely"}</i> {w["lk"]}</span> <span>{w["x"]}</span></p>'
        if ex=='con': lg='<p class="lg">'+(f'<span><i class="tg a">{"पूछा गया" if l=="hi" else "Asked"}</i> {"UP पुलिस के पेपर में" if l=="hi" else "in a UP Police paper"}</span> ')+(f'<span><i class="tg c">8 {"जून" if l=="hi" else "Jun"} 26 S1</i> {w["c"]}</span> ' if 'tg c' in b else '')+f'<span><i class="tg l">{"संभावित" if l=="hi" else "Likely"}</i> {w["lk"]}</span> <span>{w["x"]}</span></p>'
        if ex=='con': desc=desc.replace(', each with its paper date',' in UP Police papers').replace(' पेपर की तारीख़ के साथ','')
        tocn=[strip(x) for x in toc]
        if 'class="pq"' in b:
            m=[x for x in re.finditer(r'<h[34]>(.*?)</h[34]>',b) if x.start()<b.index('class="pq"')][-1:]
            i=b.index('<div class="pq">'); j=b.index('</details></div>',i)+len('</details></div>')
            b=b[:m[0].start() if m and i-m[0].end()<60 else i]+b[j:]   # no practice questions in study notes (18 Dec 2026)
        tl=''.join(f'<li><a href="#{"practice" if x is None else "p%d"%(i+1)}">{("अभ्यास प्रश्न" if l=="hi" else "Practice questions") if x is None else re.sub(r"^(?:(?:Part |भाग )?[A-Z][:.]|\d+[.]) ?","",x)}</a></li>' for i,x in enumerate(tocn))
        cta=''.join(f'<a href="{S}{u}"><b>{hh if l=="hi" else ee}</b><span>{dh if l=="hi" else de}</span></a>' for ee,hh,u,de,dh in CTA['gk' if ex=='both' and grp!=H else ex])
        main=f'''<div class="np-wrap un" data-f="all" lang="{l}">
  {tgtop(l)}
  <div class="crumb"><a href="{S}index.html">{w["home"]}</a> &rsaquo; {cr} &rsaquo; {name}</div>
  <header class="unh"><div><h1>{h1}</h1><p>{pat(ex,l,any(x.startswith('C ') for x in refs))}</p></div><div class="big"><b>{n}</b><span>{w["asked"]}</span></div>{sw}</header>
  <nav class="toc" aria-label="{w["inn"]}"><b>{w["inn"]}</b><ol>{tl}</ol></nav>
  {lg}
  <div class="flt" role="group" aria-label="{w["show"]}"><button value="all" aria-pressed="true">{w["all"]}</button><button value="a" aria-pressed="false">{w["a"]} <i>{na}</i></button><button value="l" aria-pressed="false">{w["l"]} <i>{nl}</i></button></div>
  <article>{b}</article>
  {tg(l)}
  <section class="cta"><h2>{w["nextt"]}</h2><div>{cta}</div></section>
  <p class="lg foot">{w["upd"]}: {("21 दिसंबर 2026" if l=="hi" else "21 December 2026") if file in NEWF else ("18 दिसंबर 2026" if l=="hi" else UPD)}. {w["err"]} <a href="https://t.me/trickyssc" target="_blank" rel="noopener">t.me/trickyssc</a></p>
</div>
{JS}'''
        ld=[{"@type":"Article","headline":h1,"description":desc,"inLanguage":l,"url":S+url,"dateModified":"2026-12-21" if file in NEWF else "2026-12-18","isAccessibleForFree":True,"publisher":{"@type":"Organization","name":"TrickySSC","url":S}},crumb(cl)]
        shell(ex,l,title,desc,kw,url,ld,main,alt); print(url,n,na,nl,len(main))
# ---------- two hub pages: every subject, every chapter = Notes ----------
# a chapter is (English name, Hindi name, notes file or '', practice page or ''); a notes file with -hi has both languages
def live(exs,grp): return [(n[2],n[3],n[6],'') for n in N if n[0] in exs and n[1]==grp]
PRACTICE={}  # notes file or English name -> practice page; filled when Duet's questions are checked
# ---------- maths and reasoning: UP Police pages made from the Tricky Notes chapters, with no practice questions (21 Dec 2026) ----------
# source page = <slug>-notes.html: from telegram-notes (every chapter written, also those whose Telegram day has not come) or the site root
import glob,importlib,shutil
sys.path.insert(0,ROOT+'/flutter_app/tool'); sys.path.insert(0,ROOT+'/telegram-notes/src')
import up_notes_json as APP, webpages
TD=f'{OUT}/_tricky'; os.makedirs(TD,exist_ok=True); shutil.copy(f'{ROOT}/ages-notes.html',TD)
for m in sorted(glob.glob(ROOT+'/telegram-notes/src/chapters/c*.py')):
    ch=importlib.import_module('chapters.'+os.path.basename(m)[:-3]).CHAPTER
    if ch.get('hub'): webpages.page(TD,ch,'en',clean=False); webpages.page(TD,ch,'hi',clean=False)
APP.P=OUT; TRK={}
def site(*ls):
    o=[]
    for a,b,s in ls:
        f=f'up-police-{s}-notes'; assert os.path.exists(f'{TD}/{s}-notes.html') or os.path.exists(f'{ROOT}/{s}-notes.html'),s
        TRK[f]=(a,b,s); APP.SRC.update({f:s+'-notes',f+'-hi':s+'-notes-hi'}); APP.NAME[f]=(a,b); o.append((a,b,f,''))
    return o
soon=lambda *ls:[(a,b,'','') for a,b in ls]
NUM=site(('Number System','संख्या पद्धति','number-system'),('LCM and HCF','ल.स. और म.स.','lcm-hcf'),('Decimals and Fractions','दशमलव और भिन्न','decimal-fraction'),('Simplification, Squares and Cubes','सरलीकरण, वर्ग और घन','square-cube-root'),('Percentage','प्रतिशत','percentage'),('Ratio and Proportion','अनुपात और समानुपात','ratio-proportion'),('Average','औसत','average'),('Ages','आयु','ages'),('Profit and Loss','लाभ और हानि','profit-loss'),('Discount','छूट (बट्टा)','discount'),('Simple Interest','साधारण ब्याज','simple-interest'),('Compound Interest','चक्रवृद्धि ब्याज','compound-interest'),('Partnership','साझेदारी','partnership'),('Mixture and Alligation','मिश्रण','mixture-alligation'),('Time and Work','समय और कार्य','time-work'),('Pipes and Cisterns','नल और टंकी','pipe-cistern'),('Time, Speed and Distance','समय, चाल और दूरी','time-speed-distance'),('Boats and Streams','नाव और धारा','boat-stream'),('Mensuration','क्षेत्रमिति','mensuration'),('Data Interpretation','आँकड़ों का विश्लेषण (DI)','data-interpretation'),('Series: AP and GP','समांतर और गुणोत्तर श्रेणी','series-ap-gp'),('Probability','प्रायिकता','probability'),('Statistics','सांख्यिकी','statistics'))
# reasoning, in reading order: words and numbers, then relations and arrangement, then logic, then figures
RSN=site(('Number and Letter Series','संख्या और अक्षर श्रेणी','number-letter-series'),('Analogy','सादृश्यता','analogy'),('Classification','वर्गीकरण (विषम चुनिए)','classification'),('Coding and Decoding','कूटलेखन','coding-decoding'),('Word Formation','शब्द निर्माण','word-formation'),('Mathematical Operations','गणितीय संक्रियाएँ','mathematical-operations'),
 ('Blood Relations','रक्त संबंध','blood-relation'),('Direction and Distance','दिशा और दूरी','direction-distance'),('Ranking and Order','क्रम और स्थान','ranking-order'),('Seating Arrangement','बैठक व्यवस्था','seating-arrangement'),('Calendar and Clock','कैलेंडर और घड़ी','calendar-clock'),
 ('Venn Diagram','वेन आरेख','venn-diagram'),('Syllogism','न्याय निगमन','syllogism'),('Statement and Conclusion','कथन और निष्कर्ष','statement-conclusion'),
 ('Mirror and Water Image','दर्पण और जल प्रतिबिंब','mirror-water-image'),('Figure Series and Completion','आकृति श्रेणी और पूर्ति','figure-series'),('Cube and Dice','घन और पासा','cube-dice'),('Counting Figures','आकृतियों की गिनती','counting-figures'))
GRPOF={c[2]:g for g,cs in (('Numerical Ability',NUM),('Reasoning',RSN)) for c in cs}
GHI={'Numerical Ability':'संख्यात्मक योग्यता','Reasoning':'तर्कशक्ति'}
for f,(en,hi,slug) in TRK.items():
    grp=GRPOF[f]
    for l in('hi','en'):
        pg=f+('-hi' if l=='hi' else ''); url=pg+'.html'; w=W[l]; del APP.FIGS[:]
        it,js,_=APP.tricky(pg); name=hi if l=='hi' else en; b=''; toc=[]
        for part in js['parts']:
            if part['title']: toc.append(part['title']); b+=f'<h2 id="p{len(toc)}">{part["title"]}</h2>'
            b+=part['html']
        for fn,svg in APP.FIGS: b=re.sub(r'<img src="'+re.escape(APP.FIG+fn)+r'"[^>]*>',lambda m:svg,b)
        assert APP.FIG not in b and not APP.PRAC.search(' '.join(toc)),(pg,toc)
        gn=GHI[grp] if l=='hi' else grp
        if l=='hi': title=f'{name} नोट्स: UP पुलिस SI और कांस्टेबल | ट्रिक और हल उदाहरण'; desc=f'UP पुलिस SI और कांस्टेबल के लिए {name} के मुफ़्त नोट्स: नियम, ट्रिक और हल उदाहरण। हिंदी और English में।'; h1=f'{name} नोट्स: UP पुलिस'
        else: title=f'{name} Notes for UP Police SI and Constable | Tricks and Solved Examples'; desc=f'Free {name} notes for UP Police SI and Constable: rules, tricks and solved examples. In Hindi and English.'; h1=f'{name} Notes for UP Police'
        kw=f'UP Police {en} notes, UP Police {grp} notes, {en} notes in Hindi, UP SI {en} notes'
        alt=''.join(f'\n<link rel="alternate" hreflang="{x}" href="{S}{f}{s}.html">' for x,s in (('en',''),('hi','-hi'),('x-default','')))
        sw=f'<a class="lang" href="{S}{f}{"" if l=="hi" else "-hi"}.html" hreflang="{"en" if l=="hi" else "hi"}">{"Read in English" if l=="hi" else "हिंदी में पढ़ें"}</a>'
        cr=f'<a href="{S}up-police-si-notes.html">{"SI नोट्स" if l=="hi" else "SI Notes"}</a> &middot; <a href="{S}up-police-constable-notes.html">{"कांस्टेबल नोट्स" if l=="hi" else "Constable Notes"}</a>'
        tl=''.join(f'<li><a href="#p{i+1}">{re.sub(r"^\d+[.] ?","",x)}</a></li>' for i,x in enumerate(toc))
        cta=''.join(f'<a href="{S}{u}"><b>{hh if l=="hi" else ee}</b><span>{dh if l=="hi" else de}</span></a>' for ee,hh,u,de,dh in (MOCK['con'],MOCK['si'],('All SI notes','SI के सभी नोट्स','up-police-si-notes.html#s4' if grp=='Reasoning' else 'up-police-si-notes.html#s3','Every chapter, free','हर अध्याय, मुफ़्त'),('All Constable notes','कांस्टेबल के सभी नोट्स','up-police-constable-notes.html#s4' if grp=='Reasoning' else 'up-police-constable-notes.html#s3','Every chapter, free','हर अध्याय, मुफ़्त'),('Constable papers, 2018 to 2026','कांस्टेबल पेपर, 2018 से 2026','up-police-constable-pyq.html','Free, with solutions','मुफ़्त, हल सहित')))
        main=f'''<div class="np-wrap un tk" lang="{l}">
  {tgtop(l)}
  <div class="crumb"><a href="{S}index.html">{w["home"]}</a> &rsaquo; {cr} &rsaquo; {gn} &rsaquo; {name}</div>
  <header class="unh"><div><h1>{h1}</h1><p>{gn} · {"UP पुलिस SI और कांस्टेबल, दोनों के लिए" if l=="hi" else "For UP Police SI and Constable"}</p></div>{sw}</header>
  <nav class="toc" aria-label="{w["inn"]}"><b>{w["inn"]}</b><ol>{tl}</ol></nav>
  <article>{b}</article>
  {tg(l)}
  <section class="cta"><h2>{"आगे पढ़ें" if l=="hi" else "Read next"}</h2><div>{cta}</div></section>
  <p class="lg foot">{w["upd"]}: {"21 दिसंबर 2026" if l=="hi" else "21 December 2026"}. {w["err"]} <a href="https://t.me/trickyssc" target="_blank" rel="noopener">t.me/trickyssc</a></p>
</div>'''
        ld=[{"@type":"Article","headline":h1,"description":desc,"inLanguage":l,"url":S+url,"dateModified":"2026-12-21","isAccessibleForFree":True,"publisher":{"@type":"Organization","name":"TrickySSC","url":S}},crumb([('Home',''),('UP Police SI Notes','up-police-si-notes.html'),(name,url)])]
        shell('both',l,title,desc,kw,url,ld,main,alt); print(url,len(toc),len(main))
GK=live(('both',),G)+soon(('Current Affairs 2026','करेंट अफेयर्स 2026'))
UP=live(('both',),U); MA=live(('both',),M); POL=live(('both',),P)
# ---------- the four official sections of each exam; a section holds one or more groups of chapters ----------
gN=('numerical','Numerical Ability','संख्यात्मक योग्यता',NUM); gM=('aptitude',M,'मानसिक अभिरुचि',MA); gR=('reasoning','Reasoning','तर्कशक्ति (IQ और रीज़निंग)',RSN)
gG=('gk',G,'सामान्य ज्ञान',GK); gU=('upgk',U,'उत्तर प्रदेश सामान्य ज्ञान',UP); gP=('police',P,'मानव अधिकार, पुलिस और PIL',POL)
N3=('Mental Ability topics (series, coding, direction, logical diagrams) are taught in <a href="#s4">Section 4, Reasoning</a>.','मानसिक योग्यता के विषय (श्रेणी, कूटलेखन, दिशा, तार्किक आरेख) <a href="#s4">खंड 4, तर्कशक्ति</a> में हैं।')
SECS={'si':[(1,'General Hindi','सामान्य हिंदी','40 questions · 100 marks',[('hindi',H,'सामान्य हिंदी',live(('both',),H))],None),
 (2,'Basic Law, Constitution and General Knowledge','मूल विधि, संविधान और सामान्य ज्ञान','40 questions · 100 marks',[('bns',B,'मूल विधि: BNS और BNSS',live(('si',),B)),('acts',A,'मूल विधि: विशेष अधिनियम',live(('si',),A)),gP,('constitution',C,'भारत का संविधान',live(('si',),C)),gG,gU],None),
 (3,'Numerical and Mental Ability','संख्यात्मक एवं मानसिक योग्यता','40 questions · 100 marks',[gN],N3),
 (4,'Mental Aptitude, IQ and Reasoning','मानसिक अभिरुचि, बुद्धिलब्धि और तार्किक परीक्षा','40 questions · 100 marks',[gM,gR],None)],
'con':[(1,'General Knowledge','सामान्य ज्ञान','',[gG,gU,('constitution',C,'भारत का संविधान',live(('con',),C)),gP],None),
 (2,'General Hindi','सामान्य हिंदी','',[('hindi',H,'सामान्य हिंदी',live(('con',),H))],None),
 (3,'Numerical and Mental Ability','संख्यात्मक एवं मानसिक योग्यता','',[gN],N3),
 (4,'Mental Aptitude, IQ and Reasoning','मानसिक अभिरुचि, बुद्धिलब्धि और तार्किक क्षमता','',[gM,gR],None)]}
SUB={p:[g for s in SECS[p] for g in s[4]] for p in SECS}
def chap(i,c):
    en,hi,f,pr=c; pr=pr or PRACTICE.get(f) or PRACTICE.get(en)
    two=f and (f in TRK or os.path.exists(f'{ROOT}/{f}-hi.html') or len(COUNT.get(f,(0,[0]))[1])>1)
    if f: nb=(f'<a class="nb" href="{S}{f}-hi.html">नोट्स हिंदी</a><a class="nb e" href="{S}{f}.html">Notes English</a>' if two else f'<a class="nb" href="{S}{f}.html">नोट्स</a>')
    else: nb='<span class="nb off">Notes soon</span>'
    u=f'{S}{f}{"-hi" if two else ""}.html'; ttl=f'<b>{en}</b><span lang="hi">{hi}</span>'
    cnt=f'<em>{COUNT[f][0]} asked questions</em>' if f in COUNT else ''
    pb=''   # no practice questions in study notes (18 Dec 2026); practice is in the paid chapter-wise mocks
    return f'<li><i>{i}</i>'+(f'<a class="ct" href="{u}">{ttl}{cnt}</a>' if f else f'<div class="ct">{ttl}</div>')+f'<div class="bt">{nb}{pb}</div></li>'
def keepold(p):
    t=TPL[p]; i=t.index('<h2',t.index('np-wrap">')); s=[x for x in re.split(r'(?=<h2 )',t[i:t.index('<div id="np-seo-content">')])]
    pick=lambda k:next(x for x in s if k in x[:260])
    return pick('exam pattern')
FAQ={'si':[('Are these notes free?','Yes. All chapter notes are free to read. Only the mock tests are paid.'),('Are the questions really from UP Police SI papers?','Yes. Every coloured tag names the paper and shift that asked the fact. We used 23 papers of 2021 and 4 papers of March 2026.'),('Where can I get the PDF?','On our Telegram channel, t.me/trickyssc. One chapter PDF is posted there every day from 19 December 2026, free.'),('Are the notes in Hindi?','Law, GK and UP GK chapters are in Hindi and English. General Hindi chapters are in Hindi.'),('Do the law notes have the new laws?','Yes. Punishments, seats and section numbers are updated to December 2026, and the old one is shown where old books still print it.')],
'con':[('Are these notes free?','Yes. All chapter notes are free to read. Only the mock tests are paid.'),('Are the questions really from UP Police papers?','Yes. A green tag names the Constable paper and shift of June 2026 that asked the fact. An orange Asked tag means another UP Police paper asked it.'),('Where can I get the PDF?','On our Telegram channel, t.me/trickyssc. One chapter PDF is posted there every day from 19 December 2026, free.'),('Are the notes in Hindi or English?','The Constitution, GK, UP GK and Human Rights chapters are in Hindi and English. General Hindi chapters are in Hindi.'),('What does the orange Asked tag mean?','The fact was asked in another UP Police recruitment paper. The board repeats many of the same facts. A green tag with a date is a Constable paper of June 2026.')]}
# TSSC-UPNOTES-V2 (21 Dec 2026): the two notes lists show section > topic > chapter. TOPICS splits a long group into topics
# (id, English, Hindi, chapter numbers inside the group); a group not listed here is one topic. The chapter-wise pages and the app keep SECS.
TOPICS={'gk':[('gk','History and Culture','इतिहास और संस्कृति',(9,10,8)),('geography','Geography','भूगोल',(5,6)),('economy','Economy and Schemes','अर्थव्यवस्था और योजनाएँ',(7,14)),('science','Science and Computer','विज्ञान और कंप्यूटर',(11,12,15)),('static-gk','Static GK','स्टैटिक GK',(4,3,2,1,13)),('current-affairs','Current Affairs','करेंट अफेयर्स',(16,))],
 'hindi':[('hindi-grammar','Grammar','व्याकरण',(1,2,3,9)),('hindi-words','Vocabulary','शब्द भंडार',(4,5,6,7)),('hindi-sahitya','Literature and Language','काव्य, साहित्य और भाषा',(8,10,11,12,13,14))],
 'numerical':[('numbers','Numbers','संख्याएँ',(1,2,3,4,21)),('percent-money','Percentage and Money','प्रतिशत और लेन-देन',(5,9,10,11,12,13)),('ratio-average','Ratio and Average','अनुपात और औसत',(6,7,8,14)),('time-work-speed','Time, Work and Speed','समय, कार्य और चाल',(15,16,17,18)),('mensuration-data','Mensuration and Data','क्षेत्रमिति और आँकड़े',(19,20,23,22))],
 'reasoning':[('reasoning','Series and Coding','श्रेणी और कूटलेखन',(1,2,3,4,5,6)),('arrangement','Relations and Arrangement','संबंध और क्रम',(7,8,9,10,11)),('logic','Logic','तर्क',(12,13,14)),('figures','Figures','आकृतियाँ',(15,16,17,18))]}
RENAME={'upgk':('Uttar Pradesh GK','उत्तर प्रदेश सामान्य ज्ञान'),'police':('Human Rights and Police','मानव अधिकार और पुलिस')}
HUBQ={'si':{n:(40,100) for n in (1,2,3,4)},'con':{1:(38,76),2:(37,74),3:(38,76),4:(37,74)}}      # questions, marks
TAB={'si':{1:'Hindi',2:'Law, GK',3:'Maths',4:'Reasoning'},'con':{1:'GK',2:'Hindi',3:'Maths',4:'Reasoning'}}
HUBCSS=open(os.path.dirname(os.path.abspath(__file__))+'/hub.css',encoding='utf8').read()
def topics(gs):
    o=[]
    for k,en,hi,cs in gs:
        if k not in TOPICS: o.append((k,)+(RENAME.get(k) or (en,hi))+(cs,)); continue
        used=[i for t in TOPICS[k] for i in t[3]]; assert sorted(used)==list(range(1,len(cs)+1)),(k,'every chapter must stand in exactly one topic of TOPICS',len(cs),sorted(used))
        o+=[(i,e,h,[cs[j-1] for j in ns]) for i,e,h,ns in TOPICS[k]]
    return o
def hubrow(i,c):
    en,hi,f,_=c
    if not f: hr=[S+'current-affairs-topic-wise.html?lang=hi&amp;src=up']; assert en.startswith('Current Affairs'),en
    else:
        two=f in TRK or os.path.exists(f'{ROOT}/{f}-hi.html') or len(COUNT.get(f,(0,[0]))[1])>1
        hr=[f'{S}{f}-hi.html',f'{S}{f}.html'] if two else [f'{S}{f}.html']
    q=f'<em>{COUNT[f][0]} questions asked</em>' if f in COUNT else ''
    return f'<li><i>{i}</i><a class="nm" href="{hr[0]}"><b>{en}</b><span lang="hi">{hi}</span>{q}</a><div class="bt2"><a class="h" href="{hr[0]}">हिंदी</a>'+(f'<a href="{hr[1]}">English</a>' if len(hr)>1 else '')+'</div></li>'
def hubtopic(k,t):
    i,en,hi,cs=t; rows=''.join(hubrow(j+1,c) for j,c in enumerate(cs))
    return f'\n<details class="tp" id="{i}" open><summary><i>{chr(64+k)}</i><span><b>{en}</b><span lang="hi">{hi}</span></span><em>{len(cs)} {"chapter" if len(cs)==1 else "chapters"}</em></summary><ol>{rows}</ol></details>'
for p in ('si','con'):
    e,eu,hu=EX[p]; mine=[n for n in N if n[0] in(p,'both')]
    subs=SUB[p]; tot=sum(len(x[3]) for x in subs); rd=sum(bool(c[2]) for x in subs for c in x[3])
    tot=sum(len(x[3]) for x in subs)
    jump=''.join(f'<a class="c{n}" href="#s{n}"><b>{TAB[p][n]}</b><span>{sum(len(g[3]) for g in gs)} chapters</span></a>' for n,en,hi,meta,gs,note in SECS[p])
    secs=''.join(f'\n<section class="sx c{n}" id="s{n}">'+''.join(f'<span class="anc" id="{g[0]}"></span>' for g in gs if g[0] in TOPICS and g[0]!=TOPICS[g[0]][0][0])
        +f'<h2><i>{n}</i><span><b>{en}</b><span lang="hi">{hi}</span></span><em>{HUBQ[p][n][0]} questions<br>{HUBQ[p][n][1]} marks</em></h2>'
        +''.join(hubtopic(k+1,t) for k,t in enumerate(topics(gs)))
        +(f'<p class="snote">{note[0]} <span lang="hi">{note[1]}</span></p>' if note else '')+'</section>' for n,en,hi,meta,gs,note in SECS[p])
    faq=''.join(f'<details class="np-faq"><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ[p])
    sub='Choose a section, then a topic, then a chapter. <span lang="hi">पहले खंड, फिर विषय, फिर अध्याय चुनिए।</span>'
    title=f'{e} Notes in Hindi, Free | Chapter-Wise with Asked Questions'; desc=(f'Free UP Police SI notes in Hindi and English: all four sections of the exam (General Hindi; Basic Law, Constitution and GK; Numerical Ability; Mental Aptitude and Reasoning), chapter by chapter, with the paper date of every asked question.' if p=='si' else 'Free UP Police Constable notes in Hindi and English: all four sections of the exam (General Knowledge, General Hindi, Numerical Ability, Mental Aptitude and Reasoning), chapter by chapter, with every asked fact marked.')
    kw=f'{e} notes, {e} notes in Hindi, {e} notes free, '+('UP SI constitution notes, UP SI mool vidhi notes' if p=='si' else 'UP Police Constable GK notes, UP Police Hindi notes')
    main=f'''<div class="np-wrap un hub">
  {tgtop('en')}
  <div class="crumb"><a href="{S}index.html">Home</a> &rsaquo; <a href="{S}{eu}">{e}</a> &rsaquo; Notes</div>
  <header class="unh"><div><h1>{e} Study Notes</h1><p>{sub}</p></div><div class="big"><b>{tot}</b><span>free chapters</span></div></header>
  <input class="fnd" id="fnd" type="search" placeholder="Find a chapter, e.g. Sandhi, Percentage, संसद" aria-label="Find a chapter">
  <nav class="tabs" aria-label="Sections of the exam">{jump}</nav>
  <p class="nof hid" id="nof">No chapter found. <span lang="hi">कोई अध्याय नहीं मिला।</span></p>
  {secs}
  <p class="lg"><span>Tags inside the notes:</span> {'<span><i class="tg a">14 Mar 26 S1</i> asked in SI 2026</span> <span><i class="tg b">13 Nov 21 S2</i> SI 2021</span>' if p=='si' else '<span><i class="tg a">Asked</i> in a UP Police paper</span>'} <span><i class="tg c">8 Jun 26 S1</i> Constable 2026</span> <span><i class="tg l">Likely</i> good chance next</span></p>
  <section class="cta"><h2>Now practise it</h2><div>{"".join(f'<a href="{S}{u}"><b>{ee}</b><span>{de}</span></a>' for ee,hh,u,de,dh in CTA[p][:3])}<a href="{S}{eu}"><b>{e} page</b><span>Papers, mocks and notes</span></a></div></section>
  {keepold(p)}
  <div id="np-seo-content"><h2>Frequently asked questions</h2>{faq}</div>
</div>'''
    ld=[{"@type":"CollectionPage","name":f"{e} Notes","description":desc,"url":S+hu,"isAccessibleForFree":True},crumb([('Home',''),(e,eu),('Notes',hu)]),{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ[p]]}]
    main+='''\n<script>/* TSSC-UPNOTES-V2 */(function(){var D=[].slice.call(document.querySelectorAll('.tp')),f=document.getElementById('fnd'),nf=document.getElementById('nof');
if(matchMedia('(max-width:760px)').matches)D.forEach(function(d,i){d.open=!i});
function go(){var d=document.getElementById(location.hash.slice(1));if(d&&d.classList.contains('tp')){d.open=true;d.scrollIntoView()}}addEventListener('hashchange',go);go();
f.addEventListener('input',function(){var q=f.value.trim().toLowerCase(),n=0;D.forEach(function(d){var h=0,all=q&&d.querySelector('summary').textContent.toLowerCase().indexOf(q)>-1;d.querySelectorAll('li').forEach(function(l){var ok=!q||all||l.textContent.toLowerCase().indexOf(q)>-1;l.classList.toggle('hid',!ok);if(ok)h++});d.classList.toggle('hid',!h);if(q&&h)d.open=true;n+=h});
document.querySelectorAll('.sx').forEach(function(s){s.classList.toggle('hid',!s.querySelector('.tp:not(.hid)'))});nf.classList.toggle('hid',n>0)})})();</script>'''
    shell(p,'en',title,desc,kw,hu,ld,main,typ='website',css=HUBCSS); print(hu,rd,'of',tot)
# subjects and chapters for the app (build_app.py reads this)
json.dump({p:[{'en':en,'hi':hi,'sec':n,'secEn':sen,'secHi':shi,'items':[{'en':c[0],'hi':c[1],'f':c[2],'src':TRK[c[2]][2]+'-notes' if c[2] in TRK else '','q':COUNT[c[2]][0] if c[2] in COUNT else 0} for c in cs]} for n,sen,shi,meta,gs,note in SECS[p] for k,en,hi,cs in gs] for p in SECS},open(f'{sys.argv[2]}/subjects-src.json','w',encoding='utf8'),ensure_ascii=False)

# ---------- chapter-wise test pages: the same sections, groups and chapters as the notes (21 Dec 2026) ----------
# every chapter row has id="ch-<notes file or name>"; when a chapter's tests are uploaded they are listed in that row
H2S="font-family:'Rajdhani',sans-serif;font-weight:800;font-size:1.25rem;color:#1A202C;margin:1.6rem 0 0.7rem;"
# TSSC-UPCW-V1: the maths and reasoning chapter tests already in the bank (SSC chapter tests,
# Level 1) shown under the matching UP chapter row. slug -> [(chapterId, name shown when a row has several)]
CWX={'number-letter-series':[('reason.series','')],
 'analogy':[('reason.analogy-word','Word analogy'),('reason.analogy-letter','Letter analogy'),('reason.analogy-number','Number analogy'),('reason.analogy-number-set','Number set analogy'),('reason.analogy-mixed','Mixed analogy')],
 'classification':[('reason.classification-word','Word odd one out'),('reason.classification-letter','Letter odd one out'),('reason.classification-number','Number odd one out'),('reason.classification-number-pair','Number pair odd one out'),('reason.classification-mixed','Mixed odd one out')],
 'mathematical-operations':[('reason.mathematical-operations','Mathematical operations'),('reason.missing-number','Missing number')],
 'ranking-order':[('reason.ranking-arrangement','')],
 'seating-arrangement':[('reason.seating-arrangement','Seating arrangement'),('reason.puzzle','Puzzle')],
 'mirror-water-image':[('reason.mirror-image','')],
 'figure-series':[('reason.figure-series','Figure series'),('reason.paper-folding','Paper folding and cutting')],
 'cube-dice':[('reason.dice','')],
 'square-cube-root':[('quant.square-cube-root','Square and cube root'),('quant.simplification','Simplification')]}
for _s in 'coding-decoding word-formation blood-relation direction-distance calendar-clock venn-diagram syllogism statement-conclusion'.split(): CWX[_s]=[('reason.'+_s,'')]
for _s in 'number-system lcm-hcf decimal-fraction percentage ratio-proportion average ages profit-loss discount simple-interest compound-interest partnership mixture-alligation time-work pipe-cistern time-speed-distance boat-stream mensuration data-interpretation series-ap-gp probability statistics'.split(): CWX[_s]=[('quant.'+_s,'')]
# TSSC-UPCW-V2 (24 Dec 2026): the UP Police chapter tests (questions: exam up-police), uploaded on 24 Dec 2026.
# notes slug = chapter id after "upch."; the Constable copies of a notes page ("constable-...") use the same tests
UPH='varnamala-sangya-avyay sandhi-samas-upsarg-pratyay ling-vachan-karak vilom-shabd paryayvachi-anekarthi ek-shabd-tatsam-tadbhav muhavare-lokoktiyan ras-chhand-alankar vartani-vakya-shuddhi hindi-sahitya-adikal-ritikal hindi-sahitya-adhunik-kavya hindi-sahitya-gadya hindi-sahitya-puraskar hindi-boliyan-rajbhasha'.split()
UPG=('awards-honours important-days books-authors organisations-headquarters geography-of-india world-geography economy-banking-gst art-culture '
 'up-gk-introduction-administration up-gk-history-1857 up-gk-geography up-gk-culture-places-education up-gk-economy-transport '
 'si-bns-offences-punishments si-bnss-procedure-arrest-bail si-ipc-crpc-conversion-bsa si-constitution-amendments si-it-act-cyber-crime si-environment-wildlife-acts '
 'si-income-tax si-land-acquisition-revenue si-motor-vehicles-act si-national-security-act si-rti-corruption-lokpal si-laws-for-women si-laws-for-children-sc-st si-other-acts '
 'human-rights-nhrc police-acts-system-pil mental-aptitude-law-order-rule-of-law mental-aptitude-communal-harmony-gender mental-aptitude-police-profession-conduct').split()
for _s in UPH+UPG: assert _s not in CWX,_s; CWX[_s]=[('upch.'+_s,'')]
CWX['constitution-amendments']=CWX['si-constitution-amendments']; CWX['counting-figures']=[('reason.counting-figures','')]
# reasoning chapters that have tests but no notes page yet: shown on the test pages only, after Statement and Conclusion
XROW=[('Statement and Argument','कथन और तर्क','reason.statement-argument'),('Statement and Assumption','कथन और पूर्वधारणा','reason.statement-assumption'),('Common Sense and Decision Making','सामान्य समझ और निर्णय क्षमता','reason.decision-making')]
XID={en:[(i,'')] for en,hi,i in XROW}
# TSSC-UPCW-V4 (24 Dec 2026): chapters with no UP tests of their own show the SSC chapter tests of the same subject (exam ssc-cgl, Level 1)
CWX.update({'ancient-medieval-history':[('ga.history-ancient','Ancient India'),('ga.history-medieval','Medieval India')],'modern-history':[('ga.history-modern','')],
 'general-science':[('ga.physics','Physics'),('ga.chemistry','Chemistry'),('ga.biology','Biology')],'sports':[('ga.static-sports','')],'government-schemes':[('ga.static-schemes','')],
 'computer':[('computer.fundamentals','Computer fundamentals'),('computer.memory-storage','Memory and storage'),('computer.os-windows','Operating system and Windows'),('computer.ms-office','MS Office'),('computer.internet-email','Internet and e-mail'),('computer.networking','Networking')],
 'cyber-crime-social-media':[('computer.cyber-security','')]})
# TSSC-UPCW-V5 (24 Dec 2026): the 11 Constitution topic chapters are one row, Polity, with the SSC polity chapter tests (ga.polity);
# Current Affairs 2026 is two rows: the yearly topic-wise MCQs (ca.*) and the Rank Booster, SSC and Railway sections together.
# The current affairs ids number their questions on through the tests (Test 2 starts at 26), so the list script finds their tests by the 8th question of each test.
XPOL=('Polity (Constitution, 11 topics)','राजव्यवस्था (संविधान के 11 विषय)'); XID[XPOL[0]]=[('ga.polity','')]
POLT=set('making-of-constitution union-states-citizenship fundamental-rights directive-principles-duties president-governor parliament prime-minister-chief-minister supreme-court-high-court panchayat-municipality centre-state-relations elections-commissions'.split())
XNOTE={XPOL[0]:'#constitution'}     # Notes button of the Polity row: the Constitution group of the course's notes page
XCA=[('Current Affairs 2026: Yearly MCQs','करेंट अफेयर्स 2026: वार्षिक MCQ',[('ca.international', 'International'), ('ca.national', 'National'), ('ca.economic', 'Economic'), ('ca.science-tech', 'Science and Technology'), ('ca.sports', 'Sports Affairs'), ('ca.awards', 'Awards and Honours'), ('ca.conferences', 'Conferences and Summits'), ('ca.appointments', 'Election and Appointments'), ('ca.military', 'Operations and Military Exercises'), ('ca.important-days', 'Important Days'), ('ca.economic-survey', 'Economic Survey'), ('ca.budget', 'Budget 2026')]),
 ('Current Affairs 2026: Rank Booster','करेंट अफेयर्स 2026: रैंक बूस्टर',[('rrb-booster.space', 'Space'), ('rrb-booster.science-tech', 'Science and Technology'), ('rrb-booster.environment', 'Environment and Ecology'), ('rrb-booster.economy', 'Economy and Banking'), ('rrb-booster.international', 'International Affairs and Summits'), ('rrb-booster.defence', 'Defence and Security'), ('rrb-booster.organisations', 'Organisations and Institutions'), ('rrb-booster.schemes', 'Government Schemes'), ('rrb-booster.railways', 'Railway News'), ('ssc-booster.awards', 'Awards and Honours'), ('ssc-booster.sports', 'Sports'), ('ssc-booster.persons', 'Persons in News and Appointments'), ('ssc-booster.reports', 'Reports and Indices and Important Days')])]
for _e,_h,_i in XCA: XID[_e]=_i
UPB={i[0] for s in UPH+UPG for i in CWX[s]}|{'reason.counting-figures'}|{r[2] for r in XROW}     # stored with exam up-police
def with_x(cs):
    o=[]; pol=False
    for c in cs:
        m=re.match(r'up-police-(?:si|constable)-(.+)-notes$',c[2] or '')
        if m and m[1] in POLT:
            if not pol: o.append(XPOL+('','')); pol=True
            continue
        if not c[2] and c[0]=='Current Affairs 2026': o+=[(en,hi,'','') for en,hi,i in XCA]; continue
        o.append(c)
        if c[2]=='up-police-statement-conclusion-notes': o+=[(en,hi,'','') for en,hi,i in XROW]
    return o
def nt_x(p,h): return f'<a href="{S}up-police-{"si" if p=="si" else "constable"}-notes.html{h}" style="font-size:0.82rem;font-weight:700;color:#C2500F;text-decoration:none;border:1.5px solid #FFD0AE;border-radius:999px;padding:0.2rem 0.7rem;white-space:nowrap;">Notes</a>'
def cw_of(c):
    if not c[2]: return XID.get(c[0])
    m=re.match(r'up-police-(?:constable-)?(.+)-notes$',c[2]); return CWX.get(m[1]) if m else None
def sub_of(i): return 'quant' if i.startswith('quant') else 'computer' if i.startswith('computer.') else 'gk' if i.startswith(('ga.','ca.','rrb-booster.','ssc-booster.')) else ('hindi' if i[5:] in UPH else ('gk' if i.startswith('upch.') else 'reasoning'))
def tests_block(p):
    o=f'<!-- TSSC-UPCH-SECTIONS -->\n  <h2 style="{H2S}">Chapters, section by section <span lang="hi" style="font:500 0.95rem Hind,sans-serif;color:#64748B;">खंड-वार अध्याय</span></h2>\n'
    o+='  <p style="font-size:0.92rem;color:#4A5568;line-height:1.6;margin:0 0 0.8rem;">The tests follow the four sections of the written exam. Open a section to see its chapters; each chapter has its notes and its tests. <span lang="hi">टेस्ट लिखित परीक्षा के चारों खंडों के क्रम में हैं। हर अध्याय के सामने उसके नोट्स और टेस्ट हैं।</span></p>\n'
    for n,en,hi,meta,gs,note in SECS[p]:
        o+=f'  <div id="s{n}" style="display:flex;gap:0.7rem;align-items:center;background:#FFF1E6;border-left:6px solid #FF6B00;border-radius:10px;padding:0.7rem 0.9rem;margin:1.2rem 0 0.5rem;scroll-margin-top:76px;"><span style="font:800 0.8rem Rajdhani,sans-serif;letter-spacing:0.04em;color:#fff;background:#1F2A44;border-radius:8px;padding:0.3rem 0.55rem;white-space:nowrap;">SECTION {n}</span><div><div style="font:800 1.15rem/1.25 Rajdhani,Hind,sans-serif;color:#1A202C;">{en}</div><div lang="hi" style="font-size:0.9rem;color:#475569;">खंड {n}: {hi}</div></div></div>\n'
        for k,gen,ghi,cs in gs:
            if len(gs)==1: gen,ghi='All chapters','सभी अध्याय'
            rows=''; cs=with_x(cs)
            for i,c in enumerate(cs,1):
                two=c[2] and (c[2] in TRK or len(COUNT.get(c[2],(0,[0]))[1])>1)
                nt=f'<a href="{S}{c[2]}{"-hi" if two else ""}.html" style="font-size:0.82rem;font-weight:700;color:#C2500F;text-decoration:none;border:1.5px solid #FFD0AE;border-radius:999px;padding:0.2rem 0.7rem;white-space:nowrap;">Notes</a>' if c[2] else ''
                if c[0] in XNOTE: nt=nt_x(p,XNOTE[c[0]])
                cw=cw_of(c)
                dc=f'data-sub="{sub_of(cw[0][0])}" data-cw="{",".join(a+"|"+b for a,b in cw)}"' if cw else ''
                tb='<button type="button" class="upch-b" disabled>Tests…</button><div class="upch-p" hidden></div>' if cw else '<span class="upch-t" style="font-size:0.8rem;font-weight:600;color:#64748B;white-space:nowrap;">Tests soon</span>'
                rows+=f'<li id="ch-{c[2] or re.sub(r"[^a-z0-9]+","-",c[0].lower())}" {dc} style="display:flex;flex-wrap:wrap;gap:0.6rem;align-items:center;padding:0.6rem 0.9rem;border-top:1px solid #E6EBF2;"><span style="font-weight:700;color:#C2500F;min-width:1.5rem;">{i}</span><span style="flex:1;min-width:0;"><b style="display:block;font-size:0.98rem;color:#1A202C;">{c[0]}</b><span lang="hi" style="font-size:0.88rem;color:#475569;">{c[1]}</span></span>{nt}{tb}</li>'
            o+=f'  <details id="{k}" style="background:#fff;border:1px solid #DDE4EE;border-radius:12px;margin:0.5rem 0;overflow:hidden;"><summary style="cursor:pointer;display:flex;justify-content:space-between;gap:1rem;align-items:center;padding:0.8rem 1rem;background:#1F2A44;color:#fff;"><span><b style="display:block;font:800 1.08rem/1.25 Rajdhani,Hind,sans-serif;">{gen}</b><span lang="hi" style="font-size:0.88rem;color:#CBD5E1;">{ghi}</span></span><span style="font-size:0.84rem;color:#FFD9BF;white-space:nowrap;">{len(cs)} chapters</span></summary><ol style="list-style:none;margin:0;padding:0;">{rows}</ol></details>\n'
    js=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'upch_tests.html'),encoding='utf8').read().replace('__UP__',p).replace('__UPEX__','up-police-si' if p=='si' else 'up-police-constable').replace('__APPID__','1:450627057220:web:366267bf437d94f20c6e11')
    return o+js+'  <!-- /TSSC-UPCH-SECTIONS -->\n  '
for p,fn in (('con','up-police-constable-chapter-wise-test.html'),('si','up-police-si-chapter-wise-test.html')):
    t=open(f'{ROOT}/{fn}',encoding='utf8').read()
    if '<!-- TSSC-UPCH-SECTIONS -->' in t: a=t.index('<!-- TSSC-UPCH-SECTIONS -->'); b=t.index('<!-- /TSSC-UPCH-SECTIONS -->')+len('<!-- /TSSC-UPCH-SECTIONS -->\n  ')
    else: a=t.rindex('<h2',0,t.index('>Chapters covered</h2>')); b=t.index('<h2',a+10)
    open(f'{OUT}/{fn}','w',encoding='utf8').write(t[:a]+tests_block(p)+t[b:]); print(fn,'sections written')
# TSSC-UPCW-V1: the same section -> chapter -> tests list for the app (trickyssc.com/chapter-tests/<dir>.json,
# read by flutter_app/lib/screens/course_chapter_tests.dart), so a chapter gets its tests with no app update
import json as _json
os.makedirs(f'{OUT}/chapter-tests',exist_ok=True)
for p,d in (('con','up-constable'),('si','up-si'),('con','upconstable'),('si','upsi')):   # the app reads the names without a hyphen (its "dir" check takes letters and digits only)
    secs=[]
    for n,en,hi,meta,gs,note in SECS[p]:
        chs=[]
        for k,gen,ghi,cs in gs:
            for c in with_x(cs):
                cw=cw_of(c) or []; up=[x for x in cw if x[0] in UPB]; cw=[x for x in cw if x[0] not in UPB]
                chs.append({'g':gen if len(gs)>1 else '','en':c[0],'hi':c[1],'sub':sub_of((cw+up)[0][0]) if cw+up else '','ids':[[a_,b_] for a_,b_ in cw],**({'upIds':[[a_,b_] for a_,b_ in up]} if up else {})})   # upIds: read by app builds from 24 Dec 2026; older builds look for SSC tests only and keep showing SOON
        secs.append({'n':n,'en':en,'hi':hi,'chapters':chs})
    open(f'{OUT}/chapter-tests/{d}.json','w',encoding='utf8').write(_json.dumps({'up':p,'sections':secs},ensure_ascii=False,separators=(',',':')))
    print('chapter-tests',d,sum(len(s['chapters']) for s in secs),'chapters,',sum(1 for s in secs for c in s['chapters'] if c['ids'] or c.get('upIds')),'with tests')
