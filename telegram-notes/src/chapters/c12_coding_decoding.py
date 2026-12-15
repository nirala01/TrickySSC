from lib import *

ALPHA = table(["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M"],
              [[str(i) for i in range(1, 14)], [str(27 - i) for i in range(1, 14)]]) \
      + table(["N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"],
              [[str(i) for i in range(14, 27)], [str(27 - i) for i in range(14, 27)]])

OPP = table(["Pair", "Hook", "Pair", "Hook"], [
  ["A–Z", "AZ (A to Z)", "H–S", "High School"],
  ["B–Y", "BYe", "I–R", "Indian Railway"],
  ["C–X", "CraX", "J–Q", "Jack Queen"],
  ["D–W", "DeW", "K–P", "KP (Kevin Pietersen)"],
  ["E–V", "EVery", "L–O", "LOve"],
  ["F–U", "FUel", "M–N", "MaN"],
  ["G–T", "GT Road", "", ""]])

EN = f"""
{box("key","Where it comes in CGL","Coding-decoding gives 1–2 questions in Tier 1. The whole chapter rests on knowing <b>letter positions</b> instantly — forward, backward and opposite.")}

<h2>1. Alphabet positions (forward and reverse)</h2>
{ALPHA}
{box("trick","Must-know tricks","<b>EJOTY</b> = 5, 10, 15, 20, 25. · Reverse position = <b>27 − forward position</b>. · Opposite letters always add up to 27 (A + Z = 1 + 26).")}

<h2>2. Opposite letter pairs</h2>
{OPP}

<h2>3. The main types</h2>
{table(["Type", "How it works", "Example"], [
  ["Letter shift", "Each letter moves +n or −n (or +1, +2, +3 …)", "CAT → DBU (+1)"],
  ["Reverse", "Word written backwards (sometimes with a shift)", "APPLE → ELPPA"],
  ["Opposite letter", "Each letter replaced by its opposite", "BAD → YZW"],
  ["Position sum", "Add letter positions", "CAT = 3 + 1 + 20 = 24"],
  ["Letter–number", "Each letter gets a fixed digit; find it from given words", "ROSE = 6821"],
  ["Substitution", "Objects are called by other names", "sky is called sea…"],
  ["Sentence / language", "Common words get common codes", "'pit na sa' = 'you are good'"]])}

<h2>4. How to crack any letter code</h2>
{steps(["Write the positions of the word and its code one below the other.",
        "Find the difference for each letter (+1, −2, …). Check whether it is the same, increasing or alternating.",
        "If differences look random, check reverse order or opposite letters.",
        "Apply the same rule to the new word and check one option fully."])}

<h2>5. Solved examples</h2>
{box("ex","Example 1 — Shift","If CAT is written as DBU, how is DOG written? Each letter +1 → <b>EPH</b>.")}
{box("ex","Example 2 — Opposite","If BAD is coded as YZW, how is CAB coded? C↔X, A↔Z, B↔Y → <b>XZY</b>.")}
{box("ex","Example 3 — Position sum","If CAT = 24, what is DOG? D 4 + O 15 + G 7 = <b>26</b>.")}
{box("ex","Example 4 — Letter–number","If ROSE = 6821, CHAIR = 73456 and PREACH = 961473, what is SEARCH? From the words: S 2, E 1, A 4, R 6, C 7, H 3 → <b>214673</b>.")}
{box("ex","Example 5 — Language","'pit na sa' means 'you are good'; 'na ka la' means 'good and bad'; 'sa ti pa' means 'are they here'. Common to 1 and 2: na = good. Common to 1 and 3: sa = are. So 'you' = <b>pit</b>.")}
{box("ex","Example 6 — Substitution","If sky is called sea, sea is called water, water is called air and air is called cloud, where do fish live? Fish live in water, and water is called <b>air</b>.")}
{box("trap","Traps","In substitution, answer with the <b>code name</b>, not the real thing. · In language codes, the order of code words is jumbled — never match by position. · Check every letter, not just the first two, before choosing.")}

<h2>6. Practice questions</h2>
{practice([
 "If MOBILE is written as NPCJMF, how is PHONE written?",
 "If FISH is coded as URHS, how is BIRD coded?",
 "If BAT = 23, what is BALL?",
 "If GOLD is written as DLOG, how is SILVER written?",
 "'tom ka pa' means 'he is tall'; 'pa ro ka' means 'he is good'. What is the code for 'tall'?",
 "If red is called blue, blue is called green, green is called yellow, what is the colour of grass?"],
 "Answers:", ["QIPOF", "YRIW", "27", "REVLIS", "tom", "Yellow"])}
"""

HI = f"""
{box("key","CGL में कहाँ आता है","कूटलेखन-कूटवाचन से Tier 1 में 1–2 प्रश्न आते हैं। पूरा अध्याय <b>अक्षरों के स्थान</b> तुरंत जानने पर टिका है — आगे से, पीछे से और विपरीत।")}

<h2>1. वर्णमाला के स्थान (आगे और उल्टे)</h2>
{ALPHA}
{box("trick","ज़रूरी ट्रिक","<b>EJOTY</b> = 5, 10, 15, 20, 25। · उल्टा स्थान = <b>27 − आगे का स्थान</b>। · विपरीत अक्षरों का योग हमेशा 27 (A + Z = 1 + 26)।")}

<h2>2. विपरीत अक्षर जोड़े</h2>
{OPP.replace("<th>Pair</th>", "<th>जोड़ा</th>").replace("<th>Hook</th>", "<th>याद रखें</th>")}

<h2>3. मुख्य प्रकार</h2>
{table(["प्रकार", "कैसे काम करता है", "उदाहरण"], [
  ["अक्षर खिसकाना", "हर अक्षर +n या −n (या +1, +2, +3 …)", "CAT → DBU (+1)"],
  ["उल्टा", "शब्द पीछे से लिखा (कभी-कभी खिसकाव के साथ)", "APPLE → ELPPA"],
  ["विपरीत अक्षर", "हर अक्षर उसके विपरीत से बदला", "BAD → YZW"],
  ["स्थान योग", "अक्षरों के स्थान जोड़िए", "CAT = 3 + 1 + 20 = 24"],
  ["अक्षर–संख्या", "हर अक्षर का एक निश्चित अंक; दिए शब्दों से निकालिए", "ROSE = 6821"],
  ["प्रतिस्थापन", "वस्तुओं को दूसरे नाम से पुकारा जाता है", "sky को sea कहते हैं…"],
  ["वाक्य / भाषा", "समान शब्दों के समान कूट", "'pit na sa' = 'you are good'"]])}

<h2>4. कोई भी अक्षर कूट कैसे तोड़ें</h2>
{steps(["शब्द और उसके कूट के स्थान एक के नीचे एक लिखिए।",
        "हर अक्षर का अंतर (+1, −2, …) निकालिए। देखिए कि वह समान है, बढ़ रहा है या एकांतर है।",
        "अंतर बेतरतीब लगे तो उल्टा क्रम या विपरीत अक्षर जाँचिए।",
        "वही नियम नए शब्द पर लगाइए और एक विकल्प पूरा जाँचिए।"])}

<h2>5. हल उदाहरण</h2>
{box("ex","उदाहरण 1 — खिसकाव","यदि CAT को DBU लिखा जाता है, तो DOG को कैसे लिखेंगे? हर अक्षर +1 → <b>EPH</b>।")}
{box("ex","उदाहरण 2 — विपरीत","यदि BAD का कूट YZW है, तो CAB का कूट? C↔X, A↔Z, B↔Y → <b>XZY</b>।")}
{box("ex","उदाहरण 3 — स्थान योग","यदि CAT = 24, तो DOG = ? D 4 + O 15 + G 7 = <b>26</b>।")}
{box("ex","उदाहरण 4 — अक्षर–संख्या","यदि ROSE = 6821, CHAIR = 73456 और PREACH = 961473, तो SEARCH = ? शब्दों से: S 2, E 1, A 4, R 6, C 7, H 3 → <b>214673</b>।")}
{box("ex","उदाहरण 5 — भाषा","'pit na sa' = 'you are good'; 'na ka la' = 'good and bad'; 'sa ti pa' = 'are they here'। 1 और 2 में समान: na = good। 1 और 3 में समान: sa = are। अतः 'you' = <b>pit</b>।")}
{box("ex","उदाहरण 6 — प्रतिस्थापन","यदि sky को sea, sea को water, water को air और air को cloud कहा जाए, तो मछली कहाँ रहती है? मछली water में रहती है, और water को <b>air</b> कहा जाता है।")}
{box("trap","जाल","प्रतिस्थापन में उत्तर <b>कूट नाम</b> से दीजिए, असली चीज़ से नहीं। · भाषा कूट में कूट शब्दों का क्रम बदला होता है — स्थान से मिलान कभी मत कीजिए। · विकल्प चुनने से पहले केवल पहले दो नहीं, हर अक्षर जाँचिए।")}

<h2>6. अभ्यास प्रश्न</h2>
{practice([
 "यदि MOBILE को NPCJMF लिखा जाता है, तो PHONE को कैसे लिखेंगे?",
 "यदि FISH का कूट URHS है, तो BIRD का कूट क्या होगा?",
 "यदि BAT = 23, तो BALL = ?",
 "यदि GOLD को DLOG लिखा जाता है, तो SILVER को कैसे लिखेंगे?",
 "'tom ka pa' = 'he is tall'; 'pa ro ka' = 'he is good'। 'tall' का कूट क्या है?",
 "यदि लाल को नीला, नीले को हरा, हरे को पीला कहा जाए, तो घास का रंग क्या होगा?"],
 "उत्तर:", ["QIPOF", "YRIW", "27", "REVLIS", "tom", "पीला"])}
"""

CHAPTER = {
  "slug": "coding-decoding", "subject": "reasoning",
  "title": {"en": "Coding-Decoding — Tricky Notes", "hi": "कूटलेखन-कूटवाचन — ट्रिकी नोट्स"},
  "sub": {"en": "Letter positions, EJOTY, opposite pairs, 7 coding types, a 4-step cracking method and solved examples",
          "hi": "अक्षर स्थान, EJOTY, विपरीत जोड़े, 7 कूट प्रकार, 4-चरण विधि और हल उदाहरण"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-coding-decoding-questions.html", "notes": "coding-decoding-notes.html", "hub": {"section": "reasoning", "name": "Coding-Decoding", "icon": "🔐"},
  "caption": {"en": ["EJOTY = 5, 10, 15, 20, 25",
                     "Reverse position = 27 − position",
                     "Opposite pairs add to 27: A–Z, B–Y, C–X…",
                     "Substitution: answer with the CODE name"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "If BAD is coded as YZW, how is CAB coded?", "hi": "यदि BAD का कूट YZW है, तो CAB का कूट क्या होगा?"},
     "o": ["XZY", "XYZ", "DBC", "YZX"], "a": 0, "e": "Opposite letters: C→X, A→Z, B→Y."},
    {"q": {"en": "If CAT = 24 (sum of letter positions), then DOG = ?", "hi": "यदि CAT = 24 (अक्षर स्थानों का योग), तो DOG = ?"},
     "o": ["24", "26", "25", "27"], "a": 1, "e": "4 + 15 + 7 = 26."},
    {"q": {"en": "If sky is called sea, sea is called water, water is called air — where do fish live?", "hi": "यदि sky को sea, sea को water, water को air कहें — मछली कहाँ रहती है?"},
     "o": ["Water", "Sea", "Air", "Sky"], "a": 2, "e": "Fish live in water, and water is called air."}],
}
