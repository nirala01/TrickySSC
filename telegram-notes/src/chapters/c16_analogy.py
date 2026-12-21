from lib import *

REL_EN = table(["Relation", "Example pair", "Also asked"], [
  ["Worker : tool", "Carpenter : Saw", "Surgeon : Scalpel, Farmer : Plough, Tailor : Needle"],
  ["Worker : place", "Doctor : Hospital", "Teacher : School, Chef : Kitchen, Pilot : Cockpit"],
  ["Worker : product", "Poet : Poem", "Sculptor : Statue, Cobbler : Shoes, Author : Book"],
  ["Animal : young one", "Hen : Chick", "Cow : Calf, Horse : Foal, Kangaroo : Joey, Deer : Fawn, Fox : Kit"],
  ["Animal : group", "Lions : Pride", "Bees : Swarm, Fish : Shoal, Wolves : Pack, Leopards : Leap"],
  ["Animal : home / sound", "Bee : Hive, Lion : Roar", "Horse : Stable, Spider : Web, Snake : Hiss"],
  ["Instrument : measures", "Thermometer : Temperature", "Barometer : Air pressure, Seismograph : Earthquakes, Odometer : Distance"],
  ["Unit : quantity", "Ampere : Current", "Ohm : Resistance, Joule : Energy, Pascal : Pressure, Knot : Speed of ships"],
  ["Study : subject", "Ornithology : Birds", "Entomology : Insects, Botany : Plants, Seismology : Earthquakes"],
  ["Opposites", "Loyal : Inconstant", "Vapid : Lively, Tangible : Immaterial, Oblivious : Aware"],
  ["Synonyms", "Brave : Bold", "Huge : Enormous, Abandon : Desert"],
  ["Country : capital / currency / national animal", "Japan : Tokyo, Japan : Yen", "Sri Lanka : Elephant (national animal), Australia : Kangaroo"],
  ["Part : whole", "Petal : Flower", "Page : Book, Wheel : Car"],
  ["Cause : effect", "Fire : Ash", "Virus : Disease, Rain : Flood"]])

REL_HI = table(["संबंध", "उदाहरण जोड़ा", "यह भी पूछा गया"], [
  ["कारीगर : औज़ार", "बढ़ई : आरी", "सर्जन : स्केलपेल, किसान : हल, दर्ज़ी : सुई"],
  ["कारीगर : कार्यस्थल", "डॉक्टर : अस्पताल", "शिक्षक : विद्यालय, रसोइया : रसोई, पायलट : कॉकपिट"],
  ["कारीगर : उत्पाद", "कवि : कविता", "मूर्तिकार : मूर्ति, मोची : जूते, लेखक : पुस्तक"],
  ["पशु : उसका बच्चा", "मुर्गी : चूज़ा", "गाय : बछड़ा, घोड़ा : बछेड़ा (Foal), कंगारू : जॉय, हिरण : छौना (Fawn), लोमड़ी : किट"],
  ["पशु : समूह", "शेर : Pride", "मधुमक्खी : Swarm, मछली : Shoal, भेड़िये : Pack, तेंदुए : Leap"],
  ["पशु : घर / आवाज़", "मधुमक्खी : छत्ता, शेर : दहाड़", "घोड़ा : अस्तबल, मकड़ी : जाला, साँप : फुफकार"],
  ["यंत्र : क्या मापता है", "थर्मामीटर : तापमान", "बैरोमीटर : वायुदाब, सीस्मोग्राफ़ : भूकंप, ओडोमीटर : दूरी"],
  ["मात्रक : राशि", "एम्पियर : विद्युत धारा", "ओम : प्रतिरोध, जूल : ऊर्जा, पास्कल : दाब, नॉट : जहाज़ की चाल"],
  ["अध्ययन : विषय", "ऑर्निथोलॉजी : पक्षी", "एंटोमोलॉजी : कीट, बॉटनी : पौधे, सीस्मोलॉजी : भूकंप"],
  ["विलोम", "Loyal : Inconstant", "Vapid : Lively, Tangible : Immaterial, Oblivious : Aware"],
  ["पर्यायवाची", "Brave : Bold", "Huge : Enormous, Abandon : Desert"],
  ["देश : राजधानी / मुद्रा / राष्ट्रीय पशु", "जापान : टोक्यो, जापान : येन", "श्रीलंका : हाथी (राष्ट्रीय पशु), ऑस्ट्रेलिया : कंगारू"],
  ["अंश : पूर्ण", "पंखुड़ी : फूल", "पृष्ठ : पुस्तक, पहिया : कार"],
  ["कारण : परिणाम", "आग : राख", "विषाणु : रोग, वर्षा : बाढ़"]])

EN = f"""
{box("key","Where it comes","<b>SSC CGL / CHSL:</b> 1–2 questions in every Tier 1 shift — word, number, letter or number-set analogy (figure analogy also comes; it is in the Figure Series notes). "
 "<b>UP Police Constable:</b> 91 questions in 21 papers (2018–2026), about <b>4 per paper</b>, most of them word analogies. "
 "<b>UP Police SI:</b> 114 questions in 27 papers (2021 and 2026), about <b>4 per paper</b>, with many letter and letter-number analogies. "
 "Target time: <b>20–40 seconds per question</b>.")}

<h2>1. How every analogy works</h2>
{steps(["Read the first pair and say the link in one short sentence: 'A carpenter <i>uses</i> a saw.'",
        "Put the third term into the same sentence: 'A surgeon <i>uses</i> a ___.'",
        "If two options fit, make the sentence more exact (uses to cut / works in / makes).",
        "Check the <b>order</b>: A : B :: C : ? keeps the same direction. Young : animal is not the same as animal : young."])}
{box("trap","Trap","Doctor : Hospital is <i>worker : place</i>, but Doctor : Patient is <i>worker : person served</i>. The same word can take part in different links — build the sentence from the given pair only.")}

<h2>2. Type 1 — Word analogy (most common relations)</h2>
{REL_EN}
{box("trick","Trick","For English opposites (Vapid : Lively, Tedious : ?), first decide whether the pair is <b>same</b> or <b>opposite</b> in meaning, then cut the options of the wrong kind. Usually only one option is left.")}

<h2>3. Type 2 — Number analogy</h2>
{ul(["<b>Digits</b>: sum (46 → 10), product (46 → 24), sum × k, product ± 1, half of the digit sum, difference of digits.",
     "<b>Whole number</b>: n², n³, n² ± n, n³ ± 1, n × (n + 1), × k ± c. Example: 7 : 56 :: 11 : 132 (n² + n).",
     "<b>Squares and cubes of the next number</b>: 4 : 25 (5²), 6 : 49 (7²).",
     "SSC note: <i>'Operations should be performed on the whole numbers, without breaking them into digits.'</i> When you see this note, digit rules are not allowed — use ×, +, squares, cubes on the whole number."])}
{svg_chain([7, 56, "::", 11, "?"], label="7 → 7² + 7 = 56 · 11 → 11² + 11 = 132")}

<h2>4. Type 3 — Number-set analogy (triplets)</h2>
{ul(["The set is like (4, 20, 5): find how the middle number comes from the outer two — here 4 × 5 = 20.",
     "Common links: product of the outer numbers, (first + third) × k, first² + third, consecutive primes (43, 47, 53).",
     "Check your rule on <b>both</b> given sets before trying the options."])}
{box("ex","Quick check","(4, 20, 5), (6, 42, 7) → middle = first × third. So (9, ?, 10) → <b>90</b>.")}

<h2>5. Type 4 — Letter analogy</h2>
{svg_letter_map(list("DRUM"), list("GUXP"), ["+3", "+3", "+3", "+3"], "DRUM → GUXP: every letter moves 3 places forward")}
{ul(["<b>Fixed shift</b>: every letter +k (DRUM → GUXP is +3).",
     "<b>Changing shift</b>: +1, +2, +3, +4 or −4, −3, −2, −1 from left to right.",
     "<b>Reverse</b>: GOLD → DLOG. <b>Each half reversed</b>: MOTHER → TOM | REH. <b>Halves swapped</b>: LAMP → MP | LA.",
     "<b>Pairs exchanged</b>: PEACH → EP | AH | C. <b>Opposite letters</b>: A ↔ Z, B ↔ Y (sum of places = 27).",
     "Two-letter clusters (DK : LS): find the shift of each letter (D → L is +8, K → S is +8)."])}
{box("trap","Trap","Always count the shift letter by letter; questions often move the first two letters by +2 and the last two by +1. One wrong letter in an option is enough to reject it.")}

<h2>6. Type 5 — Letter-number (mixed) analogy</h2>
{ul(["Turn letters into places first: A = 1 … Z = 26 (EJOTY = 5, 10, 15, 20, 25).",
     "Common links: sum of places (CAB → 3 + 1 + 2 = 6), square of the place (E → 25), cube, place × k, places written side by side (JK → 10/11 → 100/121 as squares).",
     "Word to list of places: CORNER → [3, 15, 18, 14, 5, 18] — just the places of the letters in order."])}

<h2>7. Type 6 — Choose the pair with the same relation</h2>
{ul(["The question gives one pair (Pen : Write) and four pairs as options.",
     "Make the sentence: 'A pen is used to write.' Test each option in that sentence: 'A knife is used to cut' ✓.",
     "Reject pairs in the reverse order (Write : Pen) and pairs that are only 'related' without the same link."])}

<h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["Order reversed in an option", "Keep A : B and C : ? in the same direction"],
  ["Two options look right", "Make the link sentence more exact"],
  ["Digit rule when the SSC note forbids it", "Use whole-number operations only"],
  ["Letter shift across Z", "Z + 1 = A; count on your fingers or use places"],
  ["Young ones and group names", "Learn the list — they repeat in UP Police papers"]])}

<h2>Solved examples</h2>
<div class="keep">{box("key","Example 1 — Word","Carpenter : Saw :: Surgeon : ?<br>(a) Hospital (b) Scalpel (c) Patient (d) Medicine")}
<p>A carpenter <i>cuts with</i> a saw; a surgeon cuts with a scalpel. Answer: <b>(b) Scalpel</b>. Hospital is a place, patient is a person — wrong links.</p></div>
<div class="keep">{box("key","Example 2 — Number (digits)","46 : 24 :: 73 : ?")}
<p>4 × 6 = 24, so 7 × 3 = <b>21</b>.</p></div>
<div class="keep">{box("key","Example 3 — Number (whole number)","7 : 56 :: 11 : ? (do not break numbers into digits)")}
<p>7² + 7 = 56 → 11² + 11 = 121 + 11 = <b>132</b>.</p></div>
<div class="keep">{box("key","Example 4 — Number set","(4, 20, 5) and (6, 42, 7) are alike. Which fits (9, ?, 10)?")}
<p>Middle = first × third: 4 × 5 = 20, 6 × 7 = 42 → 9 × 10 = <b>90</b>.</p></div>
<div class="keep">{box("key","Example 5 — Letter shift","DRUM : GUXP :: BELL : ?")}
<p>Each letter +3. B → E, E → H, L → O, L → O. Answer: <b>EHOO</b>.</p></div>
<div class="keep">{box("key","Example 6 — Halves reversed","MOTHER : TOMREH :: FATHER : ?")}
<p>MOT → TOM and HER → REH: each half is written backwards. FAT → TAF, HER → REH. Answer: <b>TAFREH</b>.</p></div>
<div class="keep">{box("key","Example 7 — Letter-number","CAB : 6 :: FED : ?")}
<p>Sum of places: 3 + 1 + 2 = 6 → 6 + 5 + 4 = <b>15</b>.</p></div>
<div class="keep">{box("key","Example 8 — Same-relation pair","Pen : Write<br>(a) Read : Book (b) Knife : Cut (c) Ink : Pen (d) Paper : Tree")}
<p>'A pen is used to write.' Only 'A knife is used to cut' fits. Answer: <b>(b)</b>. (a) is in the reverse direction.</p></div>

<h2 class="pb">Practice questions</h2>
{practice([
 "Lion : Cub :: Horse : ?",
 "Thermometer : Temperature :: Barometer : ?",
 "Bee : Swarm :: Fish : ?",
 "23 : 6 :: 47 : ?",
 "9 : 730 :: 6 : ?",
 "(3, 15, 5) and (8, ?, 2) follow the same rule. Find ?",
 "BEG : DGI :: FKN : ?",
 "GOLD : DLOG :: IRON : ?",
 "E : 25 :: H : ?",
 "Doctor : Hospital :: Teacher : ?",
 "AZ : BY :: CX : ?"],
 "Answers:", ["Foal", "Air pressure", "Shoal", "28 (2 × 3, 4 × 7)", "217 (n³ + 1)", "16 (first × third)", "HMP (+2)", "NORI (reversed)",
              "64 (8²)", "School", "DW (opposite letters)"])}

<h2>Time strategy</h2>
{ul(["Word analogies should take 15–20 seconds; if the word is new to you, cut the options by kind (place, person, tool) and move on.",
     "Number and letter analogies: test the two or three common rules quickly; check your rule on the options, not only on the question pair.",
     "Revise the young-one, group-name and instrument lists the night before the exam — they are pure memory marks."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL / CHSL:</b> हर Tier 1 शिफ्ट में 1–2 प्रश्न — शब्द, संख्या, अक्षर या संख्या-समूह सादृश्यता (आकृति सादृश्यता भी आती है; वह आकृति श्रेणी के नोट्स में है)। "
 "<b>UP पुलिस कांस्टेबल:</b> 21 पेपर (2018–2026) में 91 प्रश्न, लगभग <b>हर पेपर में 4</b>, ज़्यादातर शब्द सादृश्यता। "
 "<b>UP पुलिस SI:</b> 27 पेपर (2021 और 2026) में 114 प्रश्न, लगभग <b>हर पेपर में 4</b>, जिनमें अक्षर और अक्षर-संख्या सादृश्यता बहुत हैं। "
 "लक्ष्य समय: <b>हर प्रश्न 20–40 सेकंड</b>।")}

<h2>1. हर सादृश्यता कैसे काम करती है</h2>
{steps(["पहला जोड़ा पढ़िए और संबंध एक छोटे वाक्य में बोलिए: 'बढ़ई आरी का <i>उपयोग करता</i> है।'",
        "तीसरे पद को उसी वाक्य में रखिए: 'सर्जन ___ का <i>उपयोग करता</i> है।'",
        "यदि दो विकल्प फिट हों, तो वाक्य और सटीक बनाइए (काटने के लिए उपयोग / काम करता है / बनाता है)।",
        "<b>क्रम</b> जाँचिए: A : B :: C : ? में दिशा एक-सी रहती है। बच्चा : पशु, पशु : बच्चा जैसा नहीं है।"])}
{box("trap","जाल","डॉक्टर : अस्पताल <i>कारीगर : कार्यस्थल</i> है, पर डॉक्टर : मरीज़ <i>कारीगर : सेवा पाने वाला</i> है। एक ही शब्द अलग-अलग संबंधों में आ सकता है — वाक्य केवल दिए गए जोड़े से बनाइए।")}

<h2>2. प्रकार 1 — शब्द सादृश्यता (सबसे आम संबंध)</h2>
{REL_HI}
{box("trick","ट्रिक","अंग्रेज़ी विलोम (Vapid : Lively, Tedious : ?) में पहले तय कीजिए कि जोड़ा <b>समान</b> अर्थ का है या <b>विपरीत</b> अर्थ का, फिर गलत प्रकार के विकल्प काटिए। आमतौर पर एक ही विकल्प बचता है।")}

<h2>3. प्रकार 2 — संख्या सादृश्यता</h2>
{ul(["<b>अंक</b>: योग (46 → 10), गुणनफल (46 → 24), योग × k, गुणनफल ± 1, अंकों के योग का आधा, अंकों का अंतर।",
     "<b>पूरी संख्या</b>: n², n³, n² ± n, n³ ± 1, n × (n + 1), × k ± c। उदाहरण: 7 : 56 :: 11 : 132 (n² + n)।",
     "<b>अगली संख्या का वर्ग और घन</b>: 4 : 25 (5²), 6 : 49 (7²)।",
     "SSC नोट: <i>'संक्रियाएँ पूरी संख्याओं पर की जानी चाहिए, संख्याओं को अंकों में तोड़े बिना।'</i> यह नोट दिखे तो अंकों वाले नियम नहीं चलेंगे — पूरी संख्या पर ×, +, वर्ग, घन लगाइए।"])}
{svg_chain([7, 56, "::", 11, "?"], label="7 → 7² + 7 = 56 · 11 → 11² + 11 = 132")}

<h2>4. प्रकार 3 — संख्या-समूह सादृश्यता (तीन संख्याएँ)</h2>
{ul(["समूह (4, 20, 5) जैसा होता है: देखिए बीच की संख्या बाहरी दो से कैसे बनी — यहाँ 4 × 5 = 20।",
     "आम संबंध: बाहरी संख्याओं का गुणनफल, (पहली + तीसरी) × k, पहली² + तीसरी, क्रमागत अभाज्य (43, 47, 53)।",
     "विकल्प आज़माने से पहले अपना नियम दिए गए <b>दोनों</b> समूहों पर जाँचिए।"])}
{box("ex","त्वरित जाँच","(4, 20, 5), (6, 42, 7) → बीच की संख्या = पहली × तीसरी। तो (9, ?, 10) → <b>90</b>।")}

<h2>5. प्रकार 4 — अक्षर सादृश्यता</h2>
{svg_letter_map(list("DRUM"), list("GUXP"), ["+3", "+3", "+3", "+3"], "DRUM → GUXP: हर अक्षर 3 स्थान आगे")}
{ul(["<b>एक-सा खिसकाव</b>: हर अक्षर +k (DRUM → GUXP में +3)।",
     "<b>बदलता खिसकाव</b>: बाएँ से दाएँ +1, +2, +3, +4 या −4, −3, −2, −1।",
     "<b>उल्टा</b>: GOLD → DLOG। <b>हर आधा उल्टा</b>: MOTHER → TOM | REH। <b>आधे आपस में बदले</b>: LAMP → MP | LA।",
     "<b>जोड़े आपस में बदले</b>: PEACH → EP | AH | C। <b>विपरीत अक्षर</b>: A ↔ Z, B ↔ Y (स्थानों का योग = 27)।",
     "दो अक्षरों के समूह (DK : LS): हर अक्षर का खिसकाव निकालिए (D → L +8, K → S +8)।"])}
{box("trap","जाल","खिसकाव हमेशा अक्षर-दर-अक्षर गिनिए; अक्सर पहले दो अक्षर +2 और बाद के दो +1 खिसकते हैं। विकल्प में एक भी अक्षर गलत हो तो उसे छोड़ दीजिए।")}

<h2>6. प्रकार 5 — अक्षर-संख्या (मिश्रित) सादृश्यता</h2>
{ul(["पहले अक्षरों को स्थान में बदलिए: A = 1 … Z = 26 (EJOTY = 5, 10, 15, 20, 25)।",
     "आम संबंध: स्थानों का योग (CAB → 3 + 1 + 2 = 6), स्थान का वर्ग (E → 25), घन, स्थान × k, स्थान साथ-साथ लिखे (JK → 10/11 → वर्ग 100/121)।",
     "शब्द से स्थानों की सूची: CORNER → [3, 15, 18, 14, 5, 18] — क्रम से अक्षरों के स्थान।"])}

<h2>7. प्रकार 6 — समान संबंध वाला जोड़ा चुनिए</h2>
{ul(["प्रश्न में एक जोड़ा (Pen : Write) और विकल्पों में चार जोड़े होते हैं।",
     "वाक्य बनाइए: 'पेन से लिखा जाता है।' हर विकल्प को इसी वाक्य में रखिए: 'चाकू से काटा जाता है' ✓।",
     "उल्टे क्रम वाले जोड़े (Write : Pen) और केवल 'संबंधित' पर अलग संबंध वाले जोड़े छोड़िए।"])}

<h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["विकल्प में क्रम उल्टा", "A : B और C : ? की दिशा एक रखिए"],
  ["दो विकल्प सही लगते हैं", "संबंध वाला वाक्य और सटीक बनाइए"],
  ["SSC नोट के बावजूद अंकों वाला नियम", "केवल पूरी संख्या की संक्रियाएँ लगाइए"],
  ["Z पार करता अक्षर खिसकाव", "Z + 1 = A; स्थानों से गिनिए"],
  ["पशुओं के बच्चे और समूह के नाम", "सूची याद कीजिए — UP पुलिस पेपर में बार-बार आती है"]])}

<h2>हल उदाहरण</h2>
<div class="keep">{box("key","उदाहरण 1 — शब्द","बढ़ई : आरी :: सर्जन : ?<br>(a) अस्पताल (b) स्केलपेल (c) मरीज़ (d) दवा")}
<p>बढ़ई आरी से <i>काटता</i> है; सर्जन स्केलपेल से काटता है। उत्तर: <b>(b) स्केलपेल</b>। अस्पताल स्थान है, मरीज़ व्यक्ति — संबंध गलत।</p></div>
<div class="keep">{box("key","उदाहरण 2 — संख्या (अंक)","46 : 24 :: 73 : ?")}
<p>4 × 6 = 24, तो 7 × 3 = <b>21</b>।</p></div>
<div class="keep">{box("key","उदाहरण 3 — संख्या (पूरी संख्या)","7 : 56 :: 11 : ? (संख्याओं को अंकों में न तोड़ें)")}
<p>7² + 7 = 56 → 11² + 11 = 121 + 11 = <b>132</b>।</p></div>
<div class="keep">{box("key","उदाहरण 4 — संख्या समूह","(4, 20, 5) और (6, 42, 7) एक जैसे हैं। (9, ?, 10) में क्या आएगा?")}
<p>बीच की संख्या = पहली × तीसरी: 4 × 5 = 20, 6 × 7 = 42 → 9 × 10 = <b>90</b>।</p></div>
<div class="keep">{box("key","उदाहरण 5 — अक्षर खिसकाव","DRUM : GUXP :: BELL : ?")}
<p>हर अक्षर +3। B → E, E → H, L → O, L → O। उत्तर: <b>EHOO</b>।</p></div>
<div class="keep">{box("key","उदाहरण 6 — आधे उल्टे","MOTHER : TOMREH :: FATHER : ?")}
<p>MOT → TOM और HER → REH: हर आधा उल्टा लिखा गया। FAT → TAF, HER → REH। उत्तर: <b>TAFREH</b>।</p></div>
<div class="keep">{box("key","उदाहरण 7 — अक्षर-संख्या","CAB : 6 :: FED : ?")}
<p>स्थानों का योग: 3 + 1 + 2 = 6 → 6 + 5 + 4 = <b>15</b>।</p></div>
<div class="keep">{box("key","उदाहरण 8 — समान संबंध वाला जोड़ा","Pen : Write<br>(a) Read : Book (b) Knife : Cut (c) Ink : Pen (d) Paper : Tree")}
<p>'पेन से लिखा जाता है।' केवल 'चाकू से काटा जाता है' फिट होता है। उत्तर: <b>(b)</b>। (a) उल्टी दिशा में है।</p></div>

<h2 class="pb">अभ्यास प्रश्न</h2>
{practice([
 "शेर : शावक (Cub) :: घोड़ा : ?",
 "थर्मामीटर : तापमान :: बैरोमीटर : ?",
 "मधुमक्खी : Swarm :: मछली : ?",
 "23 : 6 :: 47 : ?",
 "9 : 730 :: 6 : ?",
 "(3, 15, 5) और (8, ?, 2) एक ही नियम पर हैं। ? ज्ञात कीजिए।",
 "BEG : DGI :: FKN : ?",
 "GOLD : DLOG :: IRON : ?",
 "E : 25 :: H : ?",
 "डॉक्टर : अस्पताल :: शिक्षक : ?",
 "AZ : BY :: CX : ?"],
 "उत्तर:", ["बछेड़ा (Foal)", "वायुदाब", "Shoal", "28 (2 × 3, 4 × 7)", "217 (n³ + 1)", "16 (पहली × तीसरी)", "HMP (+2)", "NORI (उल्टा)",
             "64 (8²)", "विद्यालय", "DW (विपरीत अक्षर)"])}

<h2>समय रणनीति</h2>
{ul(["शब्द सादृश्यता पर 15–20 सेकंड लगने चाहिए; शब्द नया हो तो विकल्पों को प्रकार (स्थान, व्यक्ति, औज़ार) से काटिए और आगे बढ़िए।",
     "संख्या और अक्षर सादृश्यता: दो-तीन आम नियम जल्दी आज़माइए; अपना नियम केवल प्रश्न वाले जोड़े पर नहीं, विकल्पों पर भी जाँचिए।",
     "परीक्षा से पहली रात पशुओं के बच्चे, समूह के नाम और यंत्रों की सूची दोहराइए — ये सीधे याद वाले अंक हैं।"])}
"""

CHAPTER = {
  "slug": "analogy", "subject": "reasoning",
  "title": {"en": "Analogy — Tricky Notes", "hi": "सादृश्यता — ट्रिकी नोट्स"},
  "sub": {"en": "Word, number, number-set, letter and letter-number analogies and same-relation pairs — rules, traps, solved examples and practice",
          "hi": "शब्द, संख्या, संख्या-समूह, अक्षर और अक्षर-संख्या सादृश्यता तथा समान संबंध वाले जोड़े — नियम, जाल, हल उदाहरण और अभ्यास"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-mixed-analogy-questions.html",
  "notes": "analogy-notes.html", "hub": {"section": "reasoning", "name": "Analogy", "icon": "🔗"},
  "caption": {
    "en": ["Say the link as a sentence, then fit the third word in",
           "Keep the order: A : B :: C : ? never flips",
           "SSC note 'don't break into digits' = whole-number rules only",
           "Letter analogy: count the shift letter by letter"],
    "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Kangaroo : Joey :: Cat : ?", "hi": "कंगारू : जॉय :: बिल्ली : ?"},
     "o": ["Puppy", "Kitten", "Calf", "Cub"], "a": 1, "e": "Animal : its young one. A cat's young one is a kitten."},
    {"q": {"en": "34 : 12 :: 56 : ?", "hi": "34 : 12 :: 56 : ?"},
     "o": ["11", "30", "28", "25"], "a": 1, "e": "Product of digits: 3 × 4 = 12, so 5 × 6 = 30."},
    {"q": {"en": "ACE : BDF :: GIK : ?", "hi": "ACE : BDF :: GIK : ?"},
     "o": ["HJL", "HIJ", "IKM", "GJL"], "a": 0, "e": "Each letter moves +1: G → H, I → J, K → L."}],
}
