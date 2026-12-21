from lib import *

EN = f"""
{box("key","Where it comes in CGL","Polity gives 2–4 questions in almost every GK section. The same facts repeat: dates of the Constituent Assembly, borrowed features, key Articles, Schedules and writs. This sheet covers the ones asked most.")}

<h2>1. Making of the Constitution — dates to remember</h2>
{table(["Event", "Fact"], [
  ["Constituent Assembly — first meeting", "<b>9 December 1946</b> (temporary president: Sachchidananda Sinha)"],
  ["Permanent President of the Assembly", "<b>Dr. Rajendra Prasad</b> (11 December 1946)"],
  ["Objectives Resolution", "Moved by <b>Jawaharlal Nehru</b>, 13 December 1946"],
  ["Drafting Committee (29 August 1947)", "Chairman <b>Dr. B. R. Ambedkar</b>"],
  ["Constitution adopted", "<b>26 November 1949</b> — celebrated as Constitution Day (Samvidhan Divas)"],
  ["Came into force", "<b>26 January 1950</b> — Republic Day"],
  ["Time taken", "<b>2 years, 11 months, 18 days</b>"],
  ["Original size", "395 Articles, 22 Parts, 8 Schedules"]])}
{box("trick","Memory hook","<b>26 Nov</b> = adopted (Constitution Day) · <b>26 Jan</b> = in force (Republic Day). Today's figures usually quoted: <b>448 Articles, 25 Parts, 12 Schedules</b>.")}

<h2>2. Borrowed features (most asked)</h2>
{table(["Country / source", "Features taken"], [
  ["<b>Britain</b>", "Parliamentary system, rule of law, single citizenship, Cabinet system, bicameral Parliament, writs, Speaker"],
  ["<b>USA</b>", "Fundamental Rights, judicial review, independence of judiciary, impeachment of President, removal of SC/HC judges, Vice-President"],
  ["<b>Ireland</b>", "Directive Principles (DPSP), method of electing the President, nomination of members to Rajya Sabha"],
  ["<b>Canada</b>", "Federation with a strong Centre, residuary powers with the Centre, Governor appointed by the Centre, advisory jurisdiction of SC"],
  ["<b>Australia</b>", "Concurrent List, freedom of trade and commerce, joint sitting of both Houses"],
  ["<b>Germany (Weimar)</b>", "Suspension of Fundamental Rights during Emergency"],
  ["<b>USSR</b>", "Fundamental Duties, ideals of justice (social, economic, political) in the Preamble"],
  ["<b>France</b>", "Republic; liberty, equality, fraternity in the Preamble"],
  ["<b>South Africa</b>", "Procedure for amending the Constitution, election of Rajya Sabha members"],
  ["<b>Japan</b>", "'Procedure established by law'"],
  ["<b>Government of India Act 1935</b>", "Federal scheme, office of Governor, Public Service Commissions, emergency provisions — the largest single source"]])}
{box("trick","Trick","<b>Ireland → Directive</b> (both have 'I' and 'D' dreams). <b>USSR → Duties</b> (Soviet = duty to the state). <b>Australia → Concurrent</b> ('A' and 'C' — Australia Concurrent).")}

<h2>3. Parts you must know</h2>
{table(["Part", "Subject", "Articles"], [
  ["II", "Citizenship", "5–11"],
  ["III", "Fundamental Rights", "12–35"],
  ["IV", "Directive Principles of State Policy", "36–51"],
  ["IV-A", "Fundamental Duties (added by 42nd Amendment, 1976)", "51A"],
  ["V", "The Union (President, Parliament, Supreme Court, CAG)", "52–151"],
  ["VI", "The States", "152–237"],
  ["IX / IX-A", "Panchayats / Municipalities (73rd and 74th Amendments, 1992)", "243–243ZG"],
  ["XV", "Elections", "324–329"],
  ["XVIII", "Emergency Provisions", "352–360"],
  ["XX", "Amendment of the Constitution", "368"]])}

<h2>4. Most-asked Articles</h2>
{table(["Article", "What it says"], [
  ["14", "Equality before law"], ["17", "Abolition of untouchability"],
  ["19", "Six freedoms (speech, assembly, association, movement, residence, profession)"],
  ["21", "Protection of life and personal liberty"],
  ["21A", "Free and compulsory education for children aged 6–14 (86th Amendment, 2002)"],
  ["32", "Right to constitutional remedies — Ambedkar called it the 'heart and soul' of the Constitution"],
  ["40", "Organisation of village panchayats"], ["44", "Uniform Civil Code"],
  ["48A", "Protection of environment, forests and wildlife"], ["50", "Separation of judiciary from executive"],
  ["51A", "Fundamental Duties (now 11)"], ["52", "There shall be a President of India"],
  ["61", "Impeachment of the President"], ["72", "Pardoning power of the President"],
  ["76", "Attorney General of India"], ["110", "Definition of Money Bill"],
  ["112", "Annual Financial Statement (Budget)"], ["123", "Ordinance-making power of the President"],
  ["143", "Advisory jurisdiction of the Supreme Court"], ["148", "Comptroller and Auditor General (CAG)"],
  ["226", "Writ jurisdiction of High Courts"], ["280", "Finance Commission"],
  ["300A", "Right to property (a legal right, not a Fundamental Right — 44th Amendment, 1978)"],
  ["324", "Election Commission"], ["352", "National Emergency"],
  ["356", "President's Rule in a State"], ["360", "Financial Emergency"], ["368", "Power of Parliament to amend the Constitution"]])}

<h2>5. The 12 Schedules</h2>
{table(["Schedule", "Content"], [
  ["1st", "Names of States and Union Territories"], ["2nd", "Salaries and allowances (President, Governors, judges, CAG etc.)"],
  ["3rd", "Forms of oaths and affirmations"], ["4th", "Allocation of Rajya Sabha seats"],
  ["5th", "Administration of Scheduled Areas and Scheduled Tribes"], ["6th", "Tribal areas of Assam, Meghalaya, Tripura, Mizoram"],
  ["7th", "Union, State and Concurrent Lists (originally 97, 66 and 47 subjects)"], ["8th", "Official languages — now 22"],
  ["9th", "Land reform laws protected from judicial review (1st Amendment, 1951)"], ["10th", "Anti-defection law (52nd Amendment, 1985)"],
  ["11th", "Panchayats — 29 subjects (73rd Amendment)"], ["12th", "Municipalities — 18 subjects (74th Amendment)"]])}
{box("trick","Memory hook — 'Tears Of Old PM'","1st <b>T</b>erritory · 2nd <b>E</b>moluments · 3rd <b>A</b>ffirmations (oaths) · 4th <b>R</b>ajya Sabha · 5th <b>S</b>cheduled areas · 6th <b>O</b>ther tribal areas · 7th <b>F</b>ederal lists · 8th <b>O</b>fficial languages · 9th <b>L</b>and reforms · 10th <b>D</b>efection · 11th <b>P</b>anchayat · 12th <b>M</b>unicipality.")}

<h2>6. The five writs (Art. 32 and 226)</h2>
{table(["Writ", "Literal meaning", "Used when"], [
  ["Habeas Corpus", "'To have the body'", "A person is detained illegally — produce him before the court"],
  ["Mandamus", "'We command'", "A public official fails to do a public duty"],
  ["Prohibition", "'To forbid'", "A higher court stops a lower court from exceeding its jurisdiction (before the decision)"],
  ["Certiorari", "'To be certified'", "A higher court quashes an order of a lower court (after the decision)"],
  ["Quo Warranto", "'By what authority'", "Someone holds a public office without the right to it"]])}

<h2>7. Preamble facts</h2>
{ul(["Amended only once — <b>42nd Amendment (1976)</b> added <b>Socialist, Secular</b> and <b>Integrity</b>.",
     "Order of words: Sovereign, Socialist, Secular, Democratic, Republic.",
     "<b>Berubari case (1960)</b>: Preamble is not part of the Constitution. <b>Kesavananda Bharati case (1973)</b>: it <b>is</b> a part; also gave the 'basic structure' doctrine.",
     "Source of authority: 'We, the People of India'. Date mentioned in the Preamble: 26 November 1949."])}

{box("trap","Common traps","Right to Property is <b>not</b> a Fundamental Right now (Article 300A). · Fundamental Duties were added on the <b>Swaran Singh Committee</b>'s advice; the 11th duty (education of children 6–14) came with the 86th Amendment. · The Drafting Committee had <b>7 members</b>.")}

<h2>Practice questions</h2>
{practice([
 "Which Article is called the 'heart and soul' of the Constitution?",
 "The idea of Directive Principles was borrowed from which country?",
 "Which Schedule contains the anti-defection law?",
 "Which writ is issued against a person holding a public office without authority?",
 "Which Amendment added the words 'Socialist' and 'Secular' to the Preamble?",
 "On which date did the Constitution come into force?"],
 "Answers:", ["Article 32", "Ireland", "10th", "Quo Warranto", "42nd (1976)", "26 January 1950"])}
"""

HI = f"""
{box("key","CGL में कहाँ आता है","लगभग हर GK खंड में राजव्यवस्था से 2–4 प्रश्न आते हैं। वही तथ्य बार-बार आते हैं: संविधान सभा की तिथियाँ, उधार ली गई विशेषताएँ, मुख्य अनुच्छेद, अनुसूचियाँ और रिट। यह शीट सबसे ज़्यादा पूछे जाने वाले तथ्य कवर करती है।")}

<h2>1. संविधान निर्माण — याद रखने योग्य तिथियाँ</h2>
{table(["घटना", "तथ्य"], [
  ["संविधान सभा की पहली बैठक", "<b>9 दिसंबर 1946</b> (अस्थायी अध्यक्ष: सच्चिदानंद सिन्हा)"],
  ["सभा के स्थायी अध्यक्ष", "<b>डॉ. राजेंद्र प्रसाद</b> (11 दिसंबर 1946)"],
  ["उद्देश्य प्रस्ताव", "<b>जवाहरलाल नेहरू</b> द्वारा, 13 दिसंबर 1946"],
  ["प्रारूप समिति (29 अगस्त 1947)", "अध्यक्ष <b>डॉ. बी. आर. आंबेडकर</b>"],
  ["संविधान अंगीकृत", "<b>26 नवंबर 1949</b> — संविधान दिवस"],
  ["लागू हुआ", "<b>26 जनवरी 1950</b> — गणतंत्र दिवस"],
  ["लगा समय", "<b>2 वर्ष, 11 माह, 18 दिन</b>"],
  ["मूल आकार", "395 अनुच्छेद, 22 भाग, 8 अनुसूचियाँ"]])}
{box("trick","याद रखने की ट्रिक","<b>26 नवंबर</b> = अंगीकृत · <b>26 जनवरी</b> = लागू (गणतंत्र दिवस)। आज आमतौर पर बताए जाने वाले आँकड़े: <b>448 अनुच्छेद, 25 भाग, 12 अनुसूचियाँ</b>।")}

<h2>2. उधार ली गई विशेषताएँ (सबसे ज़्यादा पूछी जाने वाली)</h2>
{table(["देश / स्रोत", "ली गई विशेषताएँ"], [
  ["<b>ब्रिटेन</b>", "संसदीय व्यवस्था, विधि का शासन, एकल नागरिकता, मंत्रिमंडल प्रणाली, द्विसदनीय संसद, रिट, स्पीकर"],
  ["<b>अमेरिका</b>", "मौलिक अधिकार, न्यायिक समीक्षा, न्यायपालिका की स्वतंत्रता, राष्ट्रपति पर महाभियोग, SC/HC न्यायाधीशों को हटाना, उपराष्ट्रपति"],
  ["<b>आयरलैंड</b>", "नीति निदेशक तत्व (DPSP), राष्ट्रपति के निर्वाचन की पद्धति, राज्यसभा में सदस्यों का मनोनयन"],
  ["<b>कनाडा</b>", "सशक्त केंद्र वाला संघ, अवशिष्ट शक्तियाँ केंद्र के पास, केंद्र द्वारा राज्यपाल की नियुक्ति, SC का परामर्शी क्षेत्राधिकार"],
  ["<b>ऑस्ट्रेलिया</b>", "समवर्ती सूची, व्यापार-वाणिज्य की स्वतंत्रता, दोनों सदनों की संयुक्त बैठक"],
  ["<b>जर्मनी (वाइमर)</b>", "आपातकाल में मौलिक अधिकारों का निलंबन"],
  ["<b>सोवियत संघ (USSR)</b>", "मौलिक कर्तव्य, प्रस्तावना में न्याय (सामाजिक, आर्थिक, राजनीतिक) के आदर्श"],
  ["<b>फ्रांस</b>", "गणतंत्र; प्रस्तावना में स्वतंत्रता, समता, बंधुत्व"],
  ["<b>दक्षिण अफ्रीका</b>", "संविधान संशोधन की प्रक्रिया, राज्यसभा सदस्यों का निर्वाचन"],
  ["<b>जापान</b>", "'विधि द्वारा स्थापित प्रक्रिया'"],
  ["<b>भारत शासन अधिनियम 1935</b>", "संघीय ढाँचा, राज्यपाल का पद, लोक सेवा आयोग, आपातकालीन प्रावधान — सबसे बड़ा एकल स्रोत"]])}
{box("trick","ट्रिक","<b>आयरलैंड → निदेशक तत्व</b> · <b>USSR → कर्तव्य</b> (सोवियत = राज्य के प्रति कर्तव्य) · <b>ऑस्ट्रेलिया → समवर्ती</b>।")}

<h2>3. ज़रूरी भाग</h2>
{table(["भाग", "विषय", "अनुच्छेद"], [
  ["II", "नागरिकता", "5–11"],
  ["III", "मौलिक अधिकार", "12–35"],
  ["IV", "राज्य के नीति निदेशक तत्व", "36–51"],
  ["IV-A", "मौलिक कर्तव्य (42वाँ संशोधन, 1976)", "51A"],
  ["V", "संघ (राष्ट्रपति, संसद, सर्वोच्च न्यायालय, CAG)", "52–151"],
  ["VI", "राज्य", "152–237"],
  ["IX / IX-A", "पंचायत / नगरपालिका (73वाँ और 74वाँ संशोधन, 1992)", "243–243ZG"],
  ["XV", "निर्वाचन", "324–329"],
  ["XVIII", "आपातकालीन प्रावधान", "352–360"],
  ["XX", "संविधान संशोधन", "368"]])}

<h2>4. सबसे ज़्यादा पूछे जाने वाले अनुच्छेद</h2>
{table(["अनुच्छेद", "क्या कहता है"], [
  ["14", "विधि के समक्ष समता"], ["17", "अस्पृश्यता का अंत"],
  ["19", "छह स्वतंत्रताएँ (भाषण, सभा, संगठन, आवागमन, निवास, व्यवसाय)"],
  ["21", "प्राण और दैहिक स्वतंत्रता का संरक्षण"],
  ["21A", "6–14 वर्ष के बच्चों को निःशुल्क और अनिवार्य शिक्षा (86वाँ संशोधन, 2002)"],
  ["32", "संवैधानिक उपचारों का अधिकार — आंबेडकर ने इसे संविधान का 'हृदय और आत्मा' कहा"],
  ["40", "ग्राम पंचायतों का गठन"], ["44", "समान नागरिक संहिता"],
  ["48A", "पर्यावरण, वन और वन्यजीवों का संरक्षण"], ["50", "न्यायपालिका का कार्यपालिका से पृथक्करण"],
  ["51A", "मौलिक कर्तव्य (अब 11)"], ["52", "भारत का एक राष्ट्रपति होगा"],
  ["61", "राष्ट्रपति पर महाभियोग"], ["72", "राष्ट्रपति की क्षमादान शक्ति"],
  ["76", "भारत का महान्यायवादी"], ["110", "धन विधेयक की परिभाषा"],
  ["112", "वार्षिक वित्तीय विवरण (बजट)"], ["123", "राष्ट्रपति की अध्यादेश शक्ति"],
  ["143", "सर्वोच्च न्यायालय का परामर्शी क्षेत्राधिकार"], ["148", "नियंत्रक एवं महालेखा परीक्षक (CAG)"],
  ["226", "उच्च न्यायालयों का रिट क्षेत्राधिकार"], ["280", "वित्त आयोग"],
  ["300A", "संपत्ति का अधिकार (कानूनी अधिकार, मौलिक नहीं — 44वाँ संशोधन, 1978)"],
  ["324", "निर्वाचन आयोग"], ["352", "राष्ट्रीय आपातकाल"],
  ["356", "राज्य में राष्ट्रपति शासन"], ["360", "वित्तीय आपातकाल"], ["368", "संसद की संविधान संशोधन शक्ति"]])}

<h2>5. 12 अनुसूचियाँ</h2>
{table(["अनुसूची", "विषय"], [
  ["पहली", "राज्यों और केंद्रशासित प्रदेशों के नाम"], ["दूसरी", "वेतन और भत्ते (राष्ट्रपति, राज्यपाल, न्यायाधीश, CAG आदि)"],
  ["तीसरी", "शपथ और प्रतिज्ञान के प्रारूप"], ["चौथी", "राज्यसभा सीटों का आवंटन"],
  ["पाँचवीं", "अनुसूचित क्षेत्र और अनुसूचित जनजातियों का प्रशासन"], ["छठी", "असम, मेघालय, त्रिपुरा, मिज़ोरम के जनजातीय क्षेत्र"],
  ["सातवीं", "संघ, राज्य और समवर्ती सूची (मूल रूप से 97, 66 और 47 विषय)"], ["आठवीं", "भाषाएँ — अब 22"],
  ["नौवीं", "न्यायिक समीक्षा से सुरक्षित भूमि सुधार कानून (पहला संशोधन, 1951)"], ["दसवीं", "दल-बदल विरोधी कानून (52वाँ संशोधन, 1985)"],
  ["ग्यारहवीं", "पंचायत — 29 विषय (73वाँ संशोधन)"], ["बारहवीं", "नगरपालिका — 18 विषय (74वाँ संशोधन)"]])}
{box("trick","याद रखने की ट्रिक — 'TEARS OF OLD PM'","1 <b>T</b>erritory · 2 <b>E</b>moluments (वेतन) · 3 <b>A</b>ffirmations (शपथ) · 4 <b>R</b>ajya Sabha · 5 <b>S</b>cheduled areas · 6 <b>O</b>ther tribal areas · 7 <b>F</b>ederal lists · 8 <b>O</b>fficial languages · 9 <b>L</b>and reforms · 10 <b>D</b>efection · 11 <b>P</b>anchayat · 12 <b>M</b>unicipality।")}

<h2>6. पाँच रिट (अनुच्छेद 32 और 226)</h2>
{table(["रिट", "शाब्दिक अर्थ", "कब जारी होती है"], [
  ["बंदी प्रत्यक्षीकरण (Habeas Corpus)", "'शरीर प्रस्तुत करो'", "किसी को अवैध रूप से हिरासत में रखा गया हो — उसे अदालत में पेश करो"],
  ["परमादेश (Mandamus)", "'हम आदेश देते हैं'", "कोई लोक अधिकारी अपना सार्वजनिक कर्तव्य न निभाए"],
  ["प्रतिषेध (Prohibition)", "'मना करना'", "उच्च न्यायालय निचली अदालत को अधिकार-क्षेत्र से बाहर जाने से रोके (निर्णय से पहले)"],
  ["उत्प्रेषण (Certiorari)", "'प्रमाणित करना'", "उच्च न्यायालय निचली अदालत का आदेश रद्द करे (निर्णय के बाद)"],
  ["अधिकार पृच्छा (Quo Warranto)", "'किस अधिकार से'", "कोई व्यक्ति बिना अधिकार के लोक पद पर हो"]])}

<h2>7. प्रस्तावना के तथ्य</h2>
{ul(["केवल एक बार संशोधित — <b>42वाँ संशोधन (1976)</b> ने <b>समाजवादी, पंथनिरपेक्ष</b> और <b>अखंडता</b> शब्द जोड़े।",
     "शब्दों का क्रम: संप्रभु, समाजवादी, पंथनिरपेक्ष, लोकतांत्रिक, गणराज्य।",
     "<b>बेरुबारी मामला (1960)</b>: प्रस्तावना संविधान का भाग नहीं। <b>केशवानंद भारती मामला (1973)</b>: प्रस्तावना संविधान का भाग <b>है</b>; 'मूल ढाँचा' सिद्धांत भी इसी से।",
     "अधिकार का स्रोत: 'हम, भारत के लोग'। प्रस्तावना में उल्लिखित तिथि: 26 नवंबर 1949।"])}

{box("trap","आम जाल","संपत्ति का अधिकार अब मौलिक अधिकार <b>नहीं</b> है (अनुच्छेद 300A)। · मौलिक कर्तव्य <b>स्वर्ण सिंह समिति</b> की सिफ़ारिश पर जोड़े गए; 11वाँ कर्तव्य (6–14 वर्ष के बच्चों की शिक्षा) 86वें संशोधन से आया। · प्रारूप समिति में <b>7 सदस्य</b> थे।")}

<h2>अभ्यास प्रश्न</h2>
{practice([
 "किस अनुच्छेद को संविधान का 'हृदय और आत्मा' कहा गया है?",
 "नीति निदेशक तत्वों का विचार किस देश से लिया गया?",
 "दल-बदल विरोधी कानून किस अनुसूची में है?",
 "बिना अधिकार के लोक पद पर बैठे व्यक्ति के विरुद्ध कौन-सी रिट जारी होती है?",
 "किस संशोधन ने प्रस्तावना में 'समाजवादी' और 'पंथनिरपेक्ष' शब्द जोड़े?",
 "संविधान किस तिथि को लागू हुआ?"],
 "उत्तर:", ["अनुच्छेद 32", "आयरलैंड", "दसवीं", "अधिकार पृच्छा (Quo Warranto)", "42वाँ (1976)", "26 जनवरी 1950"])}
"""

CHAPTER = {
  "slug": "indian-polity-constitution", "subject": "gk",
  "title": {"en": "Indian Polity: Constitution at a Glance — Tricky Notes", "hi": "भारतीय राजव्यवस्था: संविधान एक नज़र में — ट्रिकी नोट्स"},
  "sub": {"en": "Making of the Constitution, borrowed features, key Parts and Articles, 12 Schedules, writs and Preamble",
          "hi": "संविधान निर्माण, उधार ली गई विशेषताएँ, मुख्य भाग और अनुच्छेद, 12 अनुसूचियाँ, रिट और प्रस्तावना"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-polity-questions.html", "notes": "indian-polity-constitution-notes.html", "hub": None,  # TSSC-SSCGK-V1: on the study-notes page Polity is now the full Constitution in 12 chapters (pyq-kits/up-notes/web/build_ssc.py)
 
  "caption": {"en": ["Adopted 26 Nov 1949 · In force 26 Jan 1950",
                     "Ireland → DPSP · USSR → Fundamental Duties",
                     "Art. 32 = 'heart and soul' (Ambedkar)",
                     "10th Schedule = anti-defection"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "The Directive Principles of State Policy were borrowed from the Constitution of…",
           "hi": "नीति निदेशक तत्व किस देश के संविधान से लिए गए?"},
     "o": ["USA", "Ireland", "Canada", "Australia"], "a": 1, "e": "DPSP come from the Irish Constitution."},
    {"q": {"en": "Which Schedule deals with the anti-defection law?", "hi": "दल-बदल विरोधी कानून किस अनुसूची में है?"},
     "o": ["8th", "9th", "10th", "11th"], "a": 2, "e": "10th Schedule, added by the 52nd Amendment (1985)."},
    {"q": {"en": "Which writ literally means 'we command'?", "hi": "किस रिट का शाब्दिक अर्थ 'हम आदेश देते हैं' है?"},
     "o": ["Habeas Corpus", "Mandamus", "Certiorari", "Quo Warranto"], "a": 1, "e": "Mandamus = 'we command', issued to make a public official do a public duty."}],
}
