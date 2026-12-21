from lib import *


def _bx(l1, l2, l3, n, odd=False):
    col = ORANGE if odd else NAVY
    return (f'<text x="22" y="28" font-size="22" font-weight="700" text-anchor="middle" fill="{NAVY}">{l1}</text>'
            f'<text x="78" y="28" font-size="22" font-weight="700" text-anchor="middle" fill="{NAVY}">{l2}</text>'
            f'<text x="50" y="90" font-size="22" font-weight="700" text-anchor="middle" fill="{NAVY}">{l3}</text>'
            f'<circle cx="50" cy="55" r="15" fill="#fff3ea" stroke="{col}" stroke-width="2"/>'
            f'<text x="50" y="62" font-size="19" font-weight="700" text-anchor="middle" fill="{col}">{n}</text>')

BOXES = [_bx("A", "C", "E", 9), _bx("B", "D", "F", 12), _bx("C", "E", "G", 15), _bx("D", "F", "H", 20, True)]

EN = f"""
{box("key","Where it comes","<b>SSC CGL / CHSL:</b> 1–2 questions in every Tier 1 shift — odd word, odd number, odd number pair or set, odd letter cluster (figure odd-one-out is in the Figure Series notes). "
 "<b>UP Police Constable:</b> 56 questions in 21 papers (2018–2026), about <b>3 per paper</b>. "
 "<b>UP Police SI:</b> 78 questions in 27 papers (2021 and 2026), about <b>3 per paper</b> — many with letters and a number drawn in a box or circle. "
 "Target time: <b>20–40 seconds per question</b>.")}

<h2>1. The rule of classification</h2>
{steps(["Find what <b>three (or four) options share</b>. Don't hunt for the odd one first — find the group.",
        "Say the common property in one line: 'all are flowers', 'all are primes', 'all pairs have a gap of 3'.",
        "The option that breaks that line is the answer.",
        "If two options look odd, your property is too broad — make it narrower (metal → metal that is solid at room temperature)."])}
{box("trap","SSC note","SSC often adds: <i>'The odd one out is not based on the number of consonants/vowels or their position in the letter cluster.'</i> When you see it, don't use vowel counts — use places, gaps and order.")}

<h2>2. Type 1 — Word classification</h2>
{table(["Basis", "Example group", "Odd one"], [
  ["Category", "Rose, Lotus, Lily, Mango", "Mango (fruit)"],
  ["Property inside the category", "Iron, Copper, Zinc, Mercury", "Mercury (liquid metal)"],
  ["Meaning (synonyms)", "Plan, Devise, Prepare, Damage", "Damage"],
  ["Use / function", "Bag, Bottle, Purse, Tiger", "Tiger (not a container)"],
  ["Living / non-living", "Paddy, Wheat, Maize, Meat", "Meat (not a crop)"],
  ["Part of a set", "Ears, Eyes, Nose, Lips, Toes", "Toes (not on the face)"],
  ["Place / subject", "Venus, Mars, Mercury, Moon", "Moon (not a planet)"]])}
{box("trick","Trick","Look for the most <b>exact</b> group. Copper, Iron and Zinc are all metals, but so is Mercury — the real group is 'solid metals'.")}

<h2>3. Type 2 — Number classification</h2>
{ul(["<b>Prime / composite</b>: 13, 17, 23, 27, 29 → 27 = 3³ is not prime.",
     "<b>Squares and cubes</b>: 1331, 1728, 2197, 2744 are 11³–14³; 3365 is not a cube (15³ = 3375).",
     "<b>Multiples</b>: 21, 35, 49, 63 are multiples of 7. Check divisibility: 7 → double the last digit and subtract from the rest.",
     "<b>Digit rules</b>: digit sum equal, digits in increasing order, first digit + last digit = middle digit.",
     "<b>Odd / even</b>, and the only even prime 2 — a common trick option."])}
{box("trick","Divisibility in 5 seconds","3 and 9: digit sum · 4: last two digits · 8: last three digits · 11: (sum of odd places) − (sum of even places) is 0 or a multiple of 11.")}

<h2>4. Type 3 — Number pairs and sets</h2>
{ul(["Pair: find the link from the first number to the second: n : n², n : n³, n : 2n + 1, fraction equal to 11/5.",
     "Set (a, b, c): find the link — b = a × c, c = a + b, all three consecutive primes.",
     "Example: 3 : 27, 4 : 64, 5 : 125, 6 : 36 → the first three are n : n³, so <b>6 : 36</b> is odd."])}

<h2>5. Type 4 — Single letters</h2>
{ul(["Vowels A, E, I, O, U vs consonants: E, O, K, I, U → K is the only consonant.",
     "Place in the alphabet: odd places (A, C, E…), even places, prime places (B, C, E, G, K, M, Q, S, W), multiples of 5 (EJOTY)."])}

<h2>6. Type 5 — Letter pairs and clusters</h2>
{svg_letter_map(["B", "M", "K", "L", "W"], ["E", "P", "N", "J", "Z"], ["+3", "+3", "+3", "−2", "+3"], "Pairs BE, MP, KN, LJ, WZ: four have a gap of +3, LJ goes back")}
{ul(["Pairs: find the gap of each pair (BE +3) and check the direction (forward / backward).",
     "Opposite pairs: AZ, BY, CX… (places add up to 27).",
     "Clusters of three: gaps inside (ABC +1 +1, MNP +1 +2), reverse order (ZYX), first-and-last opposite.",
     "Write the places above the letters if the gap is not obvious."])}

<h2>7. Type 6 — Alphanumeric and letters-with-number figures</h2>
{ul(["Alphanumeric terms: B4, D16, H64, J100 → the number is the square of the letter's place; F38 should be F36.",
     "UP SI figures: letters are written around a box or circle with a number inside. The number is usually the <b>sum</b> (sometimes product or sum × k) of the letter places.",
     "Work out the rule from three figures; the figure where it fails is the answer."])}
{svg_frames(BOXES, ["1", "2", "3", "4"], title="Number in the middle = sum of the letter places")}
{box("ex","From the figure","A + C + E = 1 + 3 + 5 = 9 ✓ · B + D + F = 2 + 4 + 6 = 12 ✓ · C + E + G = 3 + 5 + 7 = 15 ✓ · D + F + H = 4 + 6 + 8 = 18, but the figure shows 20 → figure <b>4</b> is the odd one.")}

<h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["Group too broad", "Narrow it until only one option is left out"],
  ["Two answers look possible", "Choose the property that is most exact and most common in exams"],
  ["Gap direction ignored", "+3 forward and −3 backward are different groups"],
  ["Near squares/cubes", "Know squares to 30 and cubes to 15 by heart"],
  ["Vowel counting when SSC forbids it", "Read the note above the question"]])}

<h2>Solved examples</h2>
<div class="keep">{box("key","Example 1 — Word (property)","Iron, Copper, Mercury, Zinc")}
<p>All are metals, but Mercury is the only one that is liquid at room temperature. Answer: <b>Mercury</b>.</p></div>
<div class="keep">{box("key","Example 2 — Word (meaning)","Plan, Devise, Prepare, Damage")}
<p>Plan, Devise and Prepare mean getting something ready; Damage means harm. Answer: <b>Damage</b>.</p></div>
<div class="keep">{box("key","Example 3 — Primes","13, 17, 23, 27, 29")}
<p>27 = 3 × 9 is not prime. Answer: <b>27</b>.</p></div>
<div class="keep">{box("key","Example 4 — Cubes","1331, 1728, 2197, 2744, 3365")}
<p>11³, 12³, 13³, 14³ — and 15³ is 3375, not 3365. Answer: <b>3365</b>.</p></div>
<div class="keep">{box("key","Example 5 — Letter pairs","BE, MP, KN, LJ, WZ")}
<p>BE, MP, KN, WZ go +3; LJ goes back 2. Answer: <b>LJ</b>.</p></div>
<div class="keep">{box("key","Example 6 — Letter clusters","ABC, EFG, IJK, MNP")}
<p>Three are consecutive letters (+1, +1); MNP skips O. Answer: <b>MNP</b>.</p></div>
<div class="keep">{box("key","Example 7 — Alphanumeric","B4, D16, F38, H64, J100")}
<p>Number = (place)²: B 2² = 4, D 4² = 16, H 8² = 64, J 10² = 100, but F 6² = 36. Answer: <b>F38</b>.</p></div>
<div class="keep">{box("key","Example 8 — Equal fractions","1815/825, 759/345, 649/295, 283/105")}
<p>1815/825 = 759/345 = 649/295 = 2.2 (= 11/5). 283/105 is not 2.2. Answer: <b>283/105</b>.</p></div>

<h2 class="pb">Practice questions</h2>
{practice([
 "Rose, Lotus, Lily, Mango",
 "Cricket, Hockey, Football, Chess",
 "25, 36, 49, 63, 81",
 "11, 19, 29, 39, 41",
 "64, 125, 216, 300, 343",
 "A, E, I, K, U",
 "CF, HK, MP, RT",
 "BDF, GIK, LNP, QSV",
 "Z26, X24, V22, T21",
 "21, 35, 49, 63, 74",
 "3 : 27, 4 : 64, 5 : 125, 6 : 36"],
 "Answers:", ["Mango (fruit)", "Chess (indoor, not a team game)", "63 (not a square)", "39 (not prime)", "300 (not a cube)",
              "K (consonant)", "RT (gap 2)", "QSV (+2, +3)", "T21 (T = 20)", "74 (not a multiple of 7)", "6 : 36 (not n : n³)"])}

<h2>Time strategy</h2>
{ul(["Give 20–30 seconds. Find the group from the first three options, then check the rest.",
     "If one option looks 'odd' for a silly reason (longest word, starts with a vowel), it is usually a trap — look for a real property.",
     "Number classification: check prime, square, cube and multiple of 7, 11, 13 in that order."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL / CHSL:</b> हर Tier 1 शिफ्ट में 1–2 प्रश्न — विषम शब्द, विषम संख्या, विषम संख्या-युग्म या समूह, विषम अक्षर-समूह (आकृति वाला विषम पद आकृति श्रेणी के नोट्स में है)। "
 "<b>UP पुलिस कांस्टेबल:</b> 21 पेपर (2018–2026) में 56 प्रश्न, लगभग <b>हर पेपर में 3</b>। "
 "<b>UP पुलिस SI:</b> 27 पेपर (2021 और 2026) में 78 प्रश्न, लगभग <b>हर पेपर में 3</b> — कई में डिब्बे या वृत्त में अक्षर और एक संख्या बनी होती है। "
 "लक्ष्य समय: <b>हर प्रश्न 20–40 सेकंड</b>।")}

<h2>1. वर्गीकरण का नियम</h2>
{steps(["पता कीजिए कि <b>तीन (या चार) विकल्पों में क्या समान है</b>। पहले विषम मत खोजिए — पहले समूह खोजिए।",
        "समान गुण एक पंक्ति में बोलिए: 'सभी फूल हैं', 'सभी अभाज्य हैं', 'हर जोड़े में 3 का अंतर है'।",
        "जो विकल्प इस पंक्ति को तोड़े, वही उत्तर है।",
        "यदि दो विकल्प विषम लगें, तो आपका गुण बहुत व्यापक है — उसे संकरा कीजिए (धातु → कमरे के ताप पर ठोस धातु)।"])}
{box("trap","SSC नोट","SSC अक्सर जोड़ता है: <i>'विषम पद व्यंजनों/स्वरों की संख्या या अक्षर-समूह में उनके स्थान पर आधारित नहीं है।'</i> यह दिखे तो स्वर गिनना छोड़िए — स्थान, अंतर और क्रम देखिए।")}

<h2>2. प्रकार 1 — शब्द वर्गीकरण</h2>
{table(["आधार", "उदाहरण समूह", "विषम"], [
  ["श्रेणी", "गुलाब, कमल, लिली, आम", "आम (फल)"],
  ["श्रेणी के अंदर का गुण", "लोहा, तांबा, जस्ता, पारा", "पारा (द्रव धातु)"],
  ["अर्थ (पर्यायवाची)", "Plan, Devise, Prepare, Damage", "Damage"],
  ["उपयोग / कार्य", "बैग, बोतल, पर्स, बाघ", "बाघ (पात्र नहीं)"],
  ["फसल / अन्य", "धान, गेहूँ, मक्का, मांस", "मांस (फसल नहीं)"],
  ["एक समूह का हिस्सा", "कान, आँख, नाक, होंठ, पैर की उंगलियाँ", "पैर की उंगलियाँ (चेहरे पर नहीं)"],
  ["स्थान / विषय", "शुक्र, मंगल, बुध, चंद्रमा", "चंद्रमा (ग्रह नहीं)"]])}
{box("trick","ट्रिक","सबसे <b>सटीक</b> समूह खोजिए। तांबा, लोहा और जस्ता धातु हैं, पर पारा भी धातु है — असली समूह है 'ठोस धातुएँ'।")}

<h2>3. प्रकार 2 — संख्या वर्गीकरण</h2>
{ul(["<b>अभाज्य / भाज्य</b>: 13, 17, 23, 27, 29 → 27 = 3³ अभाज्य नहीं है।",
     "<b>वर्ग और घन</b>: 1331, 1728, 2197, 2744 क्रमशः 11³–14³ हैं; 3365 घन नहीं है (15³ = 3375)।",
     "<b>गुणज</b>: 21, 35, 49, 63 सभी 7 के गुणज हैं। 7 से विभाज्यता: अंतिम अंक का दुगुना बाकी संख्या से घटाइए।",
     "<b>अंकों के नियम</b>: अंकों का योग बराबर, अंक बढ़ते क्रम में, पहला + अंतिम अंक = बीच का अंक।",
     "<b>सम / विषम</b>, और एकमात्र सम अभाज्य 2 — आम जाल वाला विकल्प।"])}
{box("trick","5 सेकंड में विभाज्यता","3 और 9: अंकों का योग · 4: अंतिम दो अंक · 8: अंतिम तीन अंक · 11: (विषम स्थानों का योग) − (सम स्थानों का योग) 0 या 11 का गुणज।")}

<h2>4. प्रकार 3 — संख्या-युग्म और समूह</h2>
{ul(["युग्म: पहली संख्या से दूसरी कैसे बनी — n : n², n : n³, n : 2n + 1, 11/5 के बराबर भिन्न।",
     "समूह (a, b, c): संबंध खोजिए — b = a × c, c = a + b, तीनों क्रमागत अभाज्य।",
     "उदाहरण: 3 : 27, 4 : 64, 5 : 125, 6 : 36 → पहले तीन n : n³ हैं, इसलिए <b>6 : 36</b> विषम है।"])}

<h2>5. प्रकार 4 — एकल अक्षर</h2>
{ul(["स्वर A, E, I, O, U बनाम व्यंजन: E, O, K, I, U → केवल K व्यंजन है।",
     "वर्णमाला में स्थान: विषम स्थान (A, C, E…), सम स्थान, अभाज्य स्थान (B, C, E, G, K, M, Q, S, W), 5 के गुणज (EJOTY)।"])}

<h2>6. प्रकार 5 — अक्षर-युग्म और अक्षर-समूह</h2>
{svg_letter_map(["B", "M", "K", "L", "W"], ["E", "P", "N", "J", "Z"], ["+3", "+3", "+3", "−2", "+3"], "युग्म BE, MP, KN, LJ, WZ: चार में +3 का अंतर, LJ पीछे जाता है")}
{ul(["युग्म: हर युग्म का अंतर निकालिए (BE +3) और दिशा जाँचिए (आगे / पीछे)।",
     "विपरीत युग्म: AZ, BY, CX… (स्थानों का योग 27)।",
     "तीन अक्षरों के समूह: अंदर के अंतर (ABC +1 +1, MNP +1 +2), उल्टा क्रम (ZYX), पहला-अंतिम विपरीत।",
     "अंतर साफ़ न दिखे तो अक्षरों के ऊपर स्थान लिखिए।"])}

<h2>7. प्रकार 6 — अक्षरांकीय और अक्षर-संख्या वाली आकृतियाँ</h2>
{ul(["अक्षरांकीय पद: B4, D16, H64, J100 → संख्या अक्षर के स्थान का वर्ग है; F38 की जगह F36 होना चाहिए।",
     "UP SI की आकृतियाँ: डिब्बे या वृत्त के चारों ओर अक्षर और बीच में एक संख्या। संख्या आमतौर पर अक्षरों के स्थानों का <b>योग</b> (कभी गुणनफल या योग × k) होती है।",
     "तीन आकृतियों से नियम निकालिए; जिस आकृति में नियम न चले वही उत्तर है।"])}
{svg_frames(BOXES, ["1", "2", "3", "4"], title="बीच की संख्या = अक्षरों के स्थानों का योग")}
{box("ex","चित्र से","A + C + E = 1 + 3 + 5 = 9 ✓ · B + D + F = 2 + 4 + 6 = 12 ✓ · C + E + G = 3 + 5 + 7 = 15 ✓ · D + F + H = 4 + 6 + 8 = 18, पर आकृति में 20 है → आकृति <b>4</b> विषम है।")}

<h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["समूह बहुत व्यापक", "इतना संकरा कीजिए कि एक ही विकल्प बाहर रहे"],
  ["दो उत्तर संभव लगते हैं", "वह गुण चुनिए जो सबसे सटीक और परीक्षा में सबसे आम हो"],
  ["अंतर की दिशा अनदेखी", "+3 आगे और −3 पीछे अलग समूह हैं"],
  ["वर्ग/घन के पास की संख्याएँ", "30 तक वर्ग और 15 तक घन याद रखिए"],
  ["SSC मना करे तब भी स्वर गिनना", "प्रश्न के ऊपर का नोट पढ़िए"]])}

<h2>हल उदाहरण</h2>
<div class="keep">{box("key","उदाहरण 1 — शब्द (गुण)","लोहा, तांबा, पारा, जस्ता")}
<p>सभी धातुएँ हैं, पर केवल पारा कमरे के ताप पर द्रव है। उत्तर: <b>पारा</b>।</p></div>
<div class="keep">{box("key","उदाहरण 2 — शब्द (अर्थ)","Plan, Devise, Prepare, Damage")}
<p>Plan, Devise और Prepare का अर्थ है कुछ तैयार करना; Damage का अर्थ है नुकसान। उत्तर: <b>Damage</b>।</p></div>
<div class="keep">{box("key","उदाहरण 3 — अभाज्य","13, 17, 23, 27, 29")}
<p>27 = 3 × 9 अभाज्य नहीं है। उत्तर: <b>27</b>।</p></div>
<div class="keep">{box("key","उदाहरण 4 — घन","1331, 1728, 2197, 2744, 3365")}
<p>11³, 12³, 13³, 14³ — और 15³ = 3375 है, 3365 नहीं। उत्तर: <b>3365</b>।</p></div>
<div class="keep">{box("key","उदाहरण 5 — अक्षर-युग्म","BE, MP, KN, LJ, WZ")}
<p>BE, MP, KN, WZ में +3; LJ में 2 पीछे। उत्तर: <b>LJ</b>।</p></div>
<div class="keep">{box("key","उदाहरण 6 — अक्षर-समूह","ABC, EFG, IJK, MNP")}
<p>तीन में लगातार अक्षर हैं (+1, +1); MNP में O छूटा है। उत्तर: <b>MNP</b>।</p></div>
<div class="keep">{box("key","उदाहरण 7 — अक्षरांकीय","B4, D16, F38, H64, J100")}
<p>संख्या = (स्थान)²: B 2² = 4, D 4² = 16, H 8² = 64, J 10² = 100, पर F 6² = 36। उत्तर: <b>F38</b>।</p></div>
<div class="keep">{box("key","उदाहरण 8 — बराबर भिन्न","1815/825, 759/345, 649/295, 283/105")}
<p>1815/825 = 759/345 = 649/295 = 2.2 (= 11/5)। 283/105 का मान 2.2 नहीं है। उत्तर: <b>283/105</b>।</p></div>

<h2 class="pb">अभ्यास प्रश्न</h2>
{practice([
 "गुलाब, कमल, लिली, आम",
 "क्रिकेट, हॉकी, फ़ुटबॉल, शतरंज",
 "25, 36, 49, 63, 81",
 "11, 19, 29, 39, 41",
 "64, 125, 216, 300, 343",
 "A, E, I, K, U",
 "CF, HK, MP, RT",
 "BDF, GIK, LNP, QSV",
 "Z26, X24, V22, T21",
 "21, 35, 49, 63, 74",
 "3 : 27, 4 : 64, 5 : 125, 6 : 36"],
 "उत्तर:", ["आम (फल)", "शतरंज (इनडोर, टीम खेल नहीं)", "63 (वर्ग नहीं)", "39 (अभाज्य नहीं)", "300 (घन नहीं)",
             "K (व्यंजन)", "RT (अंतर 2)", "QSV (+2, +3)", "T21 (T = 20)", "74 (7 का गुणज नहीं)", "6 : 36 (n : n³ नहीं)"])}

<h2>समय रणनीति</h2>
{ul(["20–30 सेकंड दीजिए। पहले तीन विकल्पों से समूह खोजिए, फिर बाकी जाँचिए।",
     "यदि कोई विकल्प किसी हल्के कारण से 'विषम' लगे (सबसे लंबा शब्द, स्वर से शुरू), तो वह अक्सर जाल होता है — असली गुण खोजिए।",
     "संख्या वर्गीकरण: इसी क्रम में जाँचिए — अभाज्य, वर्ग, घन, और 7, 11, 13 के गुणज।"])}
"""

CHAPTER = {
  "slug": "classification", "subject": "reasoning",
  "title": {"en": "Classification (Odd One Out) — Tricky Notes", "hi": "वर्गीकरण (विषम पद) — ट्रिकी नोट्स"},
  "sub": {"en": "Odd word, number, number pair, letter, letter pair and alphanumeric terms, and letters-with-number figures — rules, traps, solved examples and practice",
          "hi": "विषम शब्द, संख्या, संख्या-युग्म, अक्षर, अक्षर-युग्म और अक्षरांकीय पद, तथा अक्षर-संख्या वाली आकृतियाँ — नियम, जाल, हल उदाहरण और अभ्यास"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-mixed-classification-questions.html",
  "notes": "classification-notes.html", "hub": {"section": "reasoning", "name": "Classification", "icon": "🧩"},
  "caption": {
    "en": ["Find the group first — the odd one falls out",
           "Two answers look odd? Make the group narrower",
           "Pairs: check the gap AND its direction",
           "Letters + number figure: number = sum of letter places"],
    "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Find the odd one: Mercury, Venus, Moon, Mars", "hi": "विषम पद चुनिए: बुध, शुक्र, चंद्रमा, मंगल"},
     "o": ["Mercury", "Venus", "Moon", "Mars"], "a": 2, "e": "Mercury, Venus and Mars are planets; the Moon is a satellite."},
    {"q": {"en": "Find the odd number: 17, 23, 31, 39", "hi": "विषम संख्या चुनिए: 17, 23, 31, 39"},
     "o": ["17", "23", "31", "39"], "a": 3, "e": "39 = 3 × 13 is not prime; the others are prime."},
    {"q": {"en": "Find the odd letter pair: AD, EH, IL, MO", "hi": "विषम अक्षर-युग्म चुनिए: AD, EH, IL, MO"},
     "o": ["AD", "EH", "IL", "MO"], "a": 3, "e": "AD, EH, IL have a gap of +3; MO has a gap of +2."}],
}
