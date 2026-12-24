from lib import *

S = STAR
ASKED = ["puissant", "evanescent", "lachrymose", "cacophony", "subterfuge", "extirpate", "placatory", "fulsome", "mendacious", "quixotic", "obsequious",
         "soporific", "oppugn", "demur", "zany", "incessant", "piquant", "abrogate", "reverence", "incandescent", "turpitude", "lassitude", "sagacious",
         "nugatory", "vindicate", "avaricious", "diaphanous", "arcane", "auspicious", "novice", "facilitate", "misconstrue", "persuade", "conceal", "refute",
         "generous", "disperse", "monochrome", "emigration", "hasten", "habitual", "familiar", "perishable", "optimistic", "shallowness", "lend",
         "inefficient", "inexperience", "existence", "genuine", "vacant", "stagnant"]

DIRECT = [("puissant", "powerful", "शक्तिशाली", "feeble", "कमज़ोर"), ("evanescent", "short-lived", "क्षणिक", "enduring", "स्थायी"),
          ("lachrymose", "tearful", "रुआँसा", "jovial", "हँसमुख"), ("cacophony", "harsh noise", "कर्कश शोर", "harmony", "मधुर मेल"),
          ("subterfuge", "deception", "छल", "candour", "स्पष्टवादिता"), ("extirpate", "destroy fully", "जड़ से मिटाना", "establish", "स्थापित करना"),
          ("placatory", "calming", "शांत करने वाला", "aggravating", "भड़काने वाला"), ("fulsome", "falsely praising", "चापलूसी भरा", "sincere", "सच्चा"),
          ("mendacious", "lying", "झूठा", "truthful", "सच्चा"), ("quixotic", "not practical", "अव्यावहारिक, आदर्शवादी", "pragmatic", "व्यावहारिक"),
          ("obsequious", "too obedient", "चापलूस", "assertive", "दृढ़ता से बोलने वाला"), ("soporific", "causing sleep", "नींद लाने वाला", "stimulating", "जगाने वाला"),
          ("oppugn", "attack, dispute", "विरोध करना", "defend", "बचाव करना"), ("demur", "object", "आपत्ति करना", "agree", "सहमत होना"),
          ("zany", "strangely funny", "सनकी, अजीब", "sensible", "समझदार"), ("incessant", "without a stop", "लगातार", "intermittent", "रुक-रुककर"),
          ("piquant", "spicy", "चटपटा", "bland", "फीका"), ("abrogate", "cancel (a law)", "रद्द करना", "uphold", "बनाए रखना"),
          ("reverence", "deep respect", "श्रद्धा", "contempt", "तिरस्कार"), ("incandescent", "glowing", "दहकता हुआ", "dusky", "धुँधला"),
          ("turpitude", "wickedness", "नीचता", "morality", "नैतिकता"), ("lassitude", "tiredness", "थकान", "vigour", "जोश"),
          ("sagacious", "wise", "बुद्धिमान", "foolish", "मूर्ख"), ("nugatory", "worthless", "निरर्थक", "significant", "महत्वपूर्ण"),
          ("vindicate", "clear of blame", "निर्दोष सिद्ध करना", "accuse", "आरोप लगाना"), ("avaricious", "greedy", "लालची", "magnanimous", "उदार"),
          ("diaphanous", "see-through", "पारदर्शी, झीना", "opaque", "अपारदर्शी"), ("arcane", "known to few", "रहस्यमय", "common", "आम"),
          ("auspicious", "lucky", "शुभ", "ominous", "अशुभ"), ("expert", "very skilled person", "विशेषज्ञ", "novice", "नौसिखिया"),
          ("facilitate", "make easy", "आसान बनाना", "impede", "बाधा डालना"), ("persuade", "talk into", "राज़ी करना", "dissuade", "रोकने के लिए समझाना"),
          ("confirm", "prove true", "पुष्टि करना", "refute", "ग़लत सिद्ध करना"), ("exhibit", "show", "दिखाना", "conceal", "छिपाना"),
          ("generous", "giving freely", "उदार", "stingy", "कंजूस"), ("concentrate", "bring together", "एकत्र करना", "disperse", "बिखेरना"),
          ("colourful", "of many colours", "रंगीन", "monochrome", "एकरंगा"), ("delay", "make late", "देर करना", "hasten", "जल्दी करना"),
          ("habitual", "usual", "आदतन", "occasional", "कभी-कभार का"), ("strange", "unknown", "अजनबी", "familiar", "परिचित"),
          ("perishable", "spoils quickly", "जल्दी खराब होने वाला", "durable", "टिकाऊ"), ("occupied", "in use", "भरा हुआ", "vacant", "खाली")]

PRE = [("un-", "fair, willing, lock, tidy", "fair (उचित), willing (इच्छुक), lock (ताला लगाना), tidy (साफ़-सुथरा)", "<b>un</b>fair, <b>un</b>willing, <b>un</b>lock, <b>un</b>tidy"),
       ("in-", f"accurate, sane, efficient {S}, experience {S}", f"accurate (सटीक), sane (स्वस्थ दिमाग वाला), efficient (कुशल) {S}, experience (अनुभव) {S}", "<b>in</b>accurate, <b>in</b>sane, <b>in</b>efficient, <b>in</b>experience"),
       ("im- (before m, p, b)", "mature, patient, balance", "mature (परिपक्व), patient (धैर्यवान), balance (संतुलन)", "<b>im</b>mature, <b>im</b>patient, <b>im</b>balance"),
       ("il- (before l)", "logical, literate, legal", "logical (तार्किक), literate (साक्षर), legal (वैध)", "<b>il</b>logical, <b>il</b>literate, <b>il</b>legal"),
       ("ir- (before r)", "regular, relevant, responsible", "regular (नियमित), relevant (प्रासंगिक), responsible (ज़िम्मेदार)", "<b>ir</b>regular, <b>ir</b>relevant, <b>ir</b>responsible"),
       ("dis-", "honest, obey, similar, advantage", "honest (ईमानदार), obey (आज्ञा मानना), similar (समान), advantage (लाभ)", "<b>dis</b>honest, <b>dis</b>obey, <b>dis</b>similar, <b>dis</b>advantage"),
       ("mis- (wrongly, bad, lack of)", f"trust, behave, construe {S}, fortune", f"trust (भरोसा), behave (व्यवहार करना), construe (अर्थ लगाना) {S}, fortune (सौभाग्य)", "<b>mis</b>trust, <b>mis</b>behave, <b>mis</b>construe, <b>mis</b>fortune"),
       ("non-", f"violent, fiction, existence {S}", f"violent (हिंसक), fiction (कल्पना-कथा), existence (अस्तित्व) {S}", "<b>non</b>-violent, <b>non</b>-fiction, <b>non</b>-existence")]

SWAP = [("export", "import", "निर्यात / आयात"), ("exhale", "inhale", "साँस छोड़ना / लेना"), ("immigration " + S, "emigration", "देश में आना / देश छोड़ना"), ("overestimate", "underestimate", "अधिक / कम आँकना"),
        ("internal", "external", "भीतरी / बाहरी"), ("introvert", "extrovert", "अंतर्मुखी / बहिर्मुखी"), ("majority", "minority", "बहुमत / अल्पमत"), ("inferior", "superior", "घटिया / श्रेष्ठ")]

PAIRS = [("abundant", "scarce", "प्रचुर / दुर्लभ"), ("ascend", "descend", "चढ़ना / उतरना"), ("barren", "fertile", "बंजर / उपजाऊ"), ("blunt", "sharp", "भोथरा / तेज़"),
         ("callous", "tender", "कठोर / कोमल"), ("chaos", "order", "अव्यवस्था / व्यवस्था"), ("compulsory", "optional", "अनिवार्य / ऐच्छिक"), ("condense", "expand " + S, "संक्षिप्त करना / फैलाना"),
         ("crude", "refined", "अपरिष्कृत / परिष्कृत"), ("cursory", "thorough", "सरसरी / गहन"), ("dearth", "plenty", "कमी / बहुतायत"), ("deteriorate", "improve", "बिगड़ना / सुधरना"),
         ("dormant", "active " + S, "सुप्त / सक्रिय"), ("dwindle", "grow", "घटना / बढ़ना"), ("exonerate", "convict", "दोषमुक्त करना / दोषी ठहराना"), ("extravagant", "economical", "फ़िज़ूलखर्च / किफ़ायती"),
         ("flexible", "rigid", "लचीला / कठोर"), ("genuine " + S, "fake", "असली / नकली"), ("humble", "haughty", "विनम्र / घमंडी"), ("lenient", "strict", "नरम / सख़्त"),
         ("asset", "liability", "संपत्ति / देनदारी"), ("meagre", "plentiful", "अल्प / भरपूर"), ("mourn", "rejoice", "शोक करना / आनंद मनाना"), ("natural", "artificial", "प्राकृतिक / कृत्रिम"),
         ("optimistic " + S, "pessimistic", "आशावादी / निराशावादी"), ("permanent", "temporary", "स्थायी / अस्थायी"), ("profound", "superficial", "गहरा / सतही"), ("prologue", "epilogue", "प्रस्तावना / उपसंहार"),
         ("prudent", "rash", "विवेकी / उतावला"), ("rural", "urban", "ग्रामीण / शहरी"), ("sacred", "profane", "पवित्र / अपवित्र"), ("superfluous", "essential " + S, "फालतू / आवश्यक"),
         ("tame", "wild", "पालतू / जंगली"), ("vague", "precise", "अस्पष्ट / सटीक"), ("verbose", "concise", "शब्दाडंबर वाला / संक्षिप्त"), ("virtue", "vice", "सद्गुण / दुर्गुण"),
         ("wane", "wax", "घटना (चाँद) / बढ़ना"), ("borrow", "lend " + S, "उधार लेना / उधार देना"), ("flowing", "stagnant " + S, "बहता / रुका हुआ"), ("depth", "shallowness " + S, "गहराई / उथलापन")]

TWO = [("light", "heavy (weight)", "dark (colour)", "भारी", "गहरा"), ("hard", "soft (to touch)", "easy (question)", "नरम", "आसान"), ("old", "young (person)", "new (thing)", "युवा", "नया"),
       ("dull", "bright (colour, student)", "sharp (pain, knife)", "चमकीला, तेज़", "तीखा, धारदार"), ("short", "long (road)", "tall (person)", "लंबा (रास्ता)", "लंबा (व्यक्ति)"), ("rough", "smooth (surface)", "gentle (manner)", "चिकना", "सौम्य")]

EX = [
 ("Direct opposite", "सीधा विलोम", "Select the antonym of <b>FERTILE</b>.", ["productive", "rich", "barren", "green"],
  "Fertile land gives good crops; land that gives none is <b>barren</b> → <b>(c)</b>.", "Fertile = उपजाऊ; जो कुछ न उगाए वह <b>barren</b> (बंजर) → <b>(c)</b>।"),
 ("Prefix", "Prefix", "Select the correct antonym of <b>LEGIBLE</b>.", ["illegible", "unlegible", "inlegible", "dislegible"],
  "Before <b>l</b> the prefix in- becomes <b>il-</b> → <b>(a)</b>. The other three are not words.", "<b>l</b> से पहले in- बदलकर <b>il-</b> हो जाता है → <b>(a)</b>। बाकी तीन शब्द होते ही नहीं।"),
 ("Synonym trap", "समानार्थी का जाल", "Select the antonym of <b>CANDID</b>.", ["frank", "honest", "open", "evasive"],
  "Candid = frank. Three options are its synonyms; the opposite is <b>evasive</b> (avoiding a straight answer) → <b>(d)</b>.",
  "Candid = स्पष्टवादी। तीन विकल्प इसी के समानार्थी हैं; उल्टा <b>evasive</b> (टालने वाला) है → <b>(d)</b>।"),
 ("3 + 1 trick with an unknown word", "अनजान शब्द पर 3 + 1 ट्रिक", "Select the antonym of <b>RECALCITRANT</b>.", ["defiant", "docile", "unruly", "rebellious"],
  "Suppose you do not know the word. Defiant, unruly and rebellious say one thing; <b>docile</b> (obedient) stands alone → <b>(b)</b>.",
  "मान लीजिए शब्द नहीं आता। Defiant, unruly और rebellious एक ही बात कहते हैं; <b>docile</b> (आज्ञाकारी) अकेला है → <b>(b)</b>।"),
 ("Tone", "भाव (tone)", "Select the antonym of <b>DETRIMENTAL</b>.", ["beneficial", "harmful", "risky", "damaging"],
  "The word is negative (causing harm), so the answer must be positive → <b>(a)</b>.", "शब्द नकारात्मक है (हानि करने वाला), इसलिए उत्तर सकारात्मक होगा → <b>(a)</b>।"),
 ("Word in a sentence", "वाक्य में शब्द", "'The bag is very <u>light</u>; a child can carry it.' The antonym of the underlined word is:", ["dark", "bright", "heavy", "dim"],
  "A child can carry it, so 'light' is about weight → <b>heavy</b> → <b>(c)</b>. 'Dark' is the opposite in another sense.",
  "बच्चा उठा सकता है, इसलिए 'light' यहाँ वज़न के लिए है → <b>heavy</b> → <b>(c)</b>। 'Dark' दूसरे अर्थ का विलोम है।"),
 ("A prefix that is not negative", "Prefix जो नकारात्मक नहीं", "Select the antonym of <b>INHABITED</b>.", ["populated", "occupied", "settled", "deserted"],
  "'Inhabited' means 'with people living in it'; here in- is not 'not'. Opposite = <b>deserted</b> → <b>(d)</b>.",
  "'Inhabited' = जहाँ लोग रहते हैं; यहाँ in- का अर्थ 'नहीं' नहीं है। विलोम = <b>deserted</b> (सुनसान) → <b>(d)</b>।"),
 ("Exact opposite, not a middle word", "पूरा उल्टा, बीच का शब्द नहीं", "Select the antonym of <b>ZENITH</b>.", ["summit", "nadir", "slope", "middle"],
  "Zenith = highest point; the lowest point is <b>nadir</b> → <b>(b)</b>. 'Middle' and 'slope' are only half-way.",
  "Zenith = सबसे ऊँचा बिंदु; सबसे नीचा बिंदु <b>nadir</b> है → <b>(b)</b>। 'Middle' और 'slope' बीच के शब्द हैं।"),
]

PR = [
 ("Select the antonym of <b>VERBOSE</b>.", ["wordy", "concise", "lengthy", "boring"], 1, "too many words × few words", "ज़्यादा शब्द × कम शब्द"),
 ("Select the antonym of <b>COMPULSORY</b>.", ["mandatory", "required", "necessary", "optional"], 3, "must × may choose", "अनिवार्य × ऐच्छिक"),
 ("Select the antonym of <b>LENIENT</b>.", ["strict", "mild", "kind", "soft"], 0, "lenient = not strict", "lenient = नरम"),
 ("Select the antonym of <b>PRUDENT</b>.", ["wise", "cautious", "rash", "sensible"], 2, "prudent = wise and careful", "prudent = विवेकी"),
 ("Select the correct antonym of <b>LOYAL</b>.", ["unloyal", "disloyal", "illoyal", "misloyal"], 1, "loyal takes dis-", "loyal में dis- लगता है"),
 ("Select the antonym of <b>DORMANT</b>.", ["active", "sleeping", "hidden", "inactive"], 0, "dormant = sleeping", "dormant = सुप्त"),
 ("Select the antonym of <b>ASSET</b>.", ["property", "wealth", "profit", "liability"], 3, "what you own × what you owe", "जो आपका है × जो चुकाना है"),
 ("Select the antonym of <b>SUPERFLUOUS</b>.", ["extra", "excessive", "essential", "needless"], 2, "not needed × needed", "फालतू × आवश्यक"),
 ("Select the antonym of <b>EXONERATE</b>.", ["acquit", "convict", "free", "pardon"], 1, "clear of blame × find guilty", "दोषमुक्त × दोषी ठहराना"),
 ("'The second sum was <u>hard</u>.' Antonym of the underlined word:", ["easy", "soft", "tough", "solid"], 0, "a hard sum, not a hard surface", "कठिन सवाल, कठोर सतह नहीं"),
 ("Select the antonym of <b>EPHEMERAL</b>.", ["brief", "fleeting", "passing", "lasting"], 3, "ephemeral = short-lived", "ephemeral = क्षणिक"),
 ("Select the antonym of <b>CURSORY</b>.", ["hasty", "quick", "thorough", "careless"], 2, "cursory = quick, not careful", "cursory = सरसरी"),
]

EN = f"""
{box("key","Where it comes","<b>SSC CGL Tier 1:</b> 113 questions in 94 shifts (2025 and 2026), about <b>1 per shift</b>. "
 "<b>SSC CHSL Tier 1:</b> 207 questions in 84 shifts (2022–2025), about <b>2–3 per shift</b>. "
 "You get one word and choose the option <b>opposite</b> in meaning. Target time: <b>10–15 seconds</b>.")}
<p>{S} = asked in a real SSC paper (CGL 2025, MTS 2025 or GD 2026).</p>

<h2>The 4-step method</h2>
{steps(["Underline the word <b>antonym</b> (or 'opposite') in the question. Many marks are lost here.",
        "Say the meaning, then say the opposite in your own words.",
        "Look at the options. If three of them mean the same, the fourth is the answer (section 1).",
        "Check that your answer is the <b>full</b> opposite and the same part of speech."])}

<h2>1. The 3 + 1 trick</h2>
<p>We checked the 26 antonym questions in 20 real CGL 2025 papers. In <b>25 of the 26</b>, three options were synonyms of each other and only one was opposite.</p>
{table(["Asked word " + "(CGL 2025)", "Three options with one meaning", "The one left out = answer"], [
  ["<b>incessant</b>", "constant, ceaseless, perpetual", "<b>intermittent</b>"],
  ["<b>abrogate</b>", "abolish, revoke, annul", "<b>uphold</b>"],
  ["<b>soporific</b>", "drowsy, sleep-inducing, sedative", "<b>stimulating</b>"]])}
{box("trick","Trick","You do not need to know the given word. Group the options by meaning and tick the one that stands alone.")}

<h2>2. Words asked in real papers</h2>
<p>All 42 words below were asked, with the answer that was right.</p>
{vocab(["Word (meaning)", "Antonym"], [(f"<b>{a}</b> ({b})", d) for a, b, c, d, e in DIRECT], 2, False)}

<h2>3. Opposites made with a prefix</h2>
{table(["Prefix", "Word", "Antonym"], [[f"<b>{a}</b>", b, d] for a, b, c, d in PRE])}
{ul(["The first letter decides il-, im- and ir-: <b>l</b> → il, <b>m, p, b</b> → im, <b>r</b> → ir.",
     "No rule separates un- from dis-. Learn the pair: <b>dis</b>loyal, <b>dis</b>obedient, but <b>un</b>grateful, <b>un</b>faithful."])}
{vocab(["Prefix changes", "Antonym"], [(a, b) for a, b, c in SWAP], 2, False)}
{box("trap","Trap","<b>Disinterested</b> = fair, not taking sides; <b>uninterested</b> = not interested. <b>Priceless</b> = very costly, so it is not the opposite of 'costly'.")}

<h2>4. Opposite pairs</h2>
{vocab(["Word", "Antonym"], [(a, b) for a, b, c in PAIRS], 3, True)}

<h2>5. The synonym trap</h2>
{ul(["The options carry two or three synonyms of the word, so a hurried reader ticks the first word that feels related.",
     "After you choose, ask: 'Can one thing be both?' If yes, it is not the opposite. A road can be both long and straight, but not both long and short.",
     "A <b>weak</b> opposite is wrong when a full opposite is present: hot × <b>cold</b> (not 'cool'), love × <b>hate</b> (not 'dislike')."])}

<h2>6. The tone trick</h2>
{ul(["Word is positive (+) → the antonym is negative (−), and the other way round.",
     "Not sure of the meaning? Listen to the family: <b>mal-, mis-, dis-</b> sound negative; <b>bene-, eu-, pro-</b> sound positive."])}
{box("key","Quick check","Antonym of <b>euphony</b> (eu = good, phon = sound): melody, discord, tune, music → the only negative one is <b>discord</b>.")}

<h2>7. One word, two opposites</h2>
{table(["Word", "Opposite 1", "Opposite 2"], [[f"<b>{a}</b>", b, c] for a, b, c, d, e in TWO])}
{box("trap","Trap","When the word is in a sentence, both opposites can be in the options. The noun next to it decides: a <b>light</b> bag × a heavy bag; a <b>light</b> blue shirt × a dark blue shirt.")}

<h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["Marking the synonym", "Underline 'antonym' before reading the options"],
  ["Made-up words (unlegible, dislegal)", "Use the first-letter rule for il-, im-, ir-"],
  ["in- that is not negative (inhabited)", "Ask what the word means without 'in'"],
  ["Different part of speech", "An adjective needs an adjective"]])}

<h2>Solved examples</h2>
{examples(EX, "en")}

<h2>Practice questions</h2>
{practice_mcq(PR, "en")}

<h2>Time strategy</h2>
{ul(["10 seconds if you know the word, 15 with the 3 + 1 trick.",
     "Never leave an antonym question before you have grouped the options; the trick works even on hard words.",
     "Learn synonyms and antonyms together: write one opposite next to every new word."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL Tier 1:</b> 94 शिफ्ट (2025 और 2026) में 113 प्रश्न, लगभग <b>हर शिफ्ट में 1</b>। "
 "<b>SSC CHSL Tier 1:</b> 84 शिफ्ट (2022–2025) में 207 प्रश्न, लगभग <b>हर शिफ्ट में 2–3</b>। "
 "एक शब्द दिया होता है और <b>उल्टे</b> अर्थ वाला विकल्प चुनना होता है। लक्ष्य समय: <b>10–15 सेकंड</b>।")}
<p>{S} = असली SSC पेपर (CGL 2025, MTS 2025 या GD 2026) में पूछा गया।</p>

<h2>4-चरण विधि</h2>
{steps(["प्रश्न में <b>antonym</b> (या 'opposite') शब्द को रेखांकित कीजिए। बहुत-से अंक यहीं कटते हैं।",
        "शब्द का अर्थ कहिए, फिर उसका उल्टा अपने शब्दों में कहिए।",
        "विकल्प देखिए। तीन का अर्थ एक जैसा हो तो चौथा उत्तर है (भाग 1)।",
        "जाँचिए कि उत्तर <b>पूरा</b> उल्टा है और शब्द-भेद (noun, verb, adjective) वही है।"])}

<h2>1. 3 + 1 ट्रिक</h2>
<p>हमने CGL 2025 के 20 असली पेपरों के 26 antonym प्रश्न जाँचे। <b>26 में से 25</b> में तीन विकल्प आपस में समानार्थी थे और केवल एक उल्टा था।</p>
{table(["पूछा गया शब्द (CGL 2025)", "एक ही अर्थ वाले तीन विकल्प", "अकेला बचा = उत्तर"], [
  ["<b>incessant</b> (लगातार)", "constant, ceaseless, perpetual", "<b>intermittent</b> (रुक-रुककर)"],
  ["<b>abrogate</b> (रद्द करना)", "abolish, revoke, annul", "<b>uphold</b> (बनाए रखना)"],
  ["<b>soporific</b> (नींद लाने वाला)", "drowsy, sleep-inducing, sedative", "<b>stimulating</b> (जगाने वाला)"]])}
{box("trick","ट्रिक","दिया गया शब्द आना ज़रूरी नहीं। विकल्पों को अर्थ के अनुसार समूह में बाँटिए और जो अकेला बचे उसे चुनिए।")}

<h2>2. असली पेपरों में पूछे गए शब्द</h2>
<p>नीचे के सभी 42 शब्द पूछे जा चुके हैं; साथ में वही उत्तर है जो सही था।</p>
{vocab(["शब्द (अर्थ)", "Antonym"], [(f"<b>{a}</b> ({c})", f"{d} ({e})") for a, b, c, d, e in DIRECT], 2, False)}

<h2>3. Prefix से बने विलोम</h2>
{table(["Prefix", "शब्द", "Antonym"], [[f"<b>{a.replace('before', '+').replace('wrongly, bad, lack of', 'ग़लत, बुरा, अभाव')}</b>", c, d] for a, b, c, d in PRE])}
{ul(["il-, im- और ir- पहला अक्षर तय करता है: <b>l</b> → il, <b>m, p, b</b> → im, <b>r</b> → ir।",
     "un- और dis- के बीच कोई नियम नहीं है। जोड़ी याद कीजिए: <b>dis</b>loyal, <b>dis</b>obedient, पर <b>un</b>grateful, <b>un</b>faithful।"])}
{table(["शब्द", "Antonym (prefix बदला)", "हिंदी अर्थ"], [[a, b, c] for a, b, c in SWAP])}
{box("trap","जाल","<b>Disinterested</b> = निष्पक्ष; <b>uninterested</b> = जिसे रुचि न हो। <b>Priceless</b> = बहुत कीमती, इसलिए यह 'costly' का विलोम नहीं है।")}

<h2>4. विलोम जोड़े</h2>
{vocab(["जोड़ा", "हिंदी अर्थ"], [(f"<b>{a}</b> × {b}", c) for a, b, c in PAIRS], 2, False)}

<h2>5. समानार्थी का जाल</h2>
{ul(["विकल्पों में शब्द के दो-तीन समानार्थी होते हैं, इसलिए जल्दी में पढ़ने वाला पहले जाने-पहचाने शब्द पर निशान लगा देता है।",
     "चुनने के बाद पूछिए: 'क्या एक चीज़ दोनों हो सकती है?' हाँ, तो वह विलोम नहीं है। सड़क long और straight दोनों हो सकती है, पर long और short दोनों नहीं।",
     "पूरा उल्टा शब्द मौजूद हो तो <b>हल्का</b> उल्टा गलत है: hot × <b>cold</b> ('cool' नहीं), love × <b>hate</b> ('dislike' नहीं)।"])}

<h2>6. भाव (Tone) की ट्रिक</h2>
{ul(["शब्द सकारात्मक (+) → विलोम नकारात्मक (−), और इसका उल्टा भी।",
     "अर्थ पक्का नहीं है? शब्द का परिवार देखिए: <b>mal-, mis-, dis-</b> नकारात्मक लगते हैं; <b>bene-, eu-, pro-</b> सकारात्मक।"])}
{box("key","त्वरित जाँच","<b>euphony</b> (eu = अच्छा, phon = ध्वनि) का विलोम: melody, discord, tune, music → अकेला नकारात्मक शब्द <b>discord</b> (बेसुरापन) है।")}

<h2>7. एक शब्द, दो विलोम</h2>
{table(["शब्द", "विलोम 1", "विलोम 2"], [[f"<b>{a}</b>", f"{b} — {d}", f"{c} — {e}"] for a, b, c, d, e in TWO])}
{box("trap","जाल","शब्द वाक्य में हो तो दोनों विलोम विकल्पों में हो सकते हैं। पास की संज्ञा तय करती है: a <b>light</b> bag × a heavy bag; a <b>light</b> blue shirt × a dark blue shirt।")}

<h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["समानार्थी पर निशान लगाना", "विकल्प पढ़ने से पहले 'antonym' को रेखांकित कीजिए"],
  ["गढ़े हुए शब्द (unlegible, dislegal)", "il-, im-, ir- के लिए पहले अक्षर का नियम लगाइए"],
  ["in- जो नकारात्मक नहीं (inhabited)", "देखिए कि 'in' के बिना शब्द का अर्थ क्या है"],
  ["अलग शब्द-भेद", "adjective का विलोम adjective ही होगा"]])}

<h2>हल उदाहरण</h2>
{examples(EX, "hi")}

<h2>अभ्यास प्रश्न</h2>
{practice_mcq(PR, "hi")}

<h2>समय रणनीति</h2>
{ul(["शब्द आता है तो 10 सेकंड, 3 + 1 ट्रिक से 15 सेकंड।",
     "विकल्पों को समूह में बाँटे बिना antonym का प्रश्न मत छोड़िए; यह ट्रिक कठिन शब्दों पर भी चलती है।",
     "Synonym और antonym साथ याद कीजिए: हर नए शब्द के आगे उसका एक विलोम लिखिए।"])}
"""

CHAPTER = {
  "slug": "antonyms", "subject": "english",
  "title": {"en": "Antonyms — Tricky Notes", "hi": "विलोम शब्द (Antonyms) — ट्रिकी नोट्स"},
  "sub": {"en": "The 3 + 1 trick, 42 words asked in real papers, opposite prefixes, 40 opposite pairs, the synonym trap and words with two opposites",
          "hi": "3 + 1 ट्रिक, असली पेपरों में पूछे गए 42 शब्द, विलोम बनाने वाले prefix, 40 विलोम जोड़े, समानार्थी का जाल और दो विलोम वाले शब्द"},
  "en": tidy(EN), "hi": tidy(HI), "dense": ("en", "hi"),
  "test": "ssc-cgl-antonyms-questions.html",
  "notes": "antonyms-notes.html", "hub": {"section": "english", "name": "Antonyms", "icon": "↔️"},
  "caption": {"en": ["Three options mean the same? The fourth is the answer",
                     "L → il · R → ir · M, P, B → im",
                     "Disinterested = fair, uninterested = bored",
                     "Hot × cold, not cool: choose the full opposite"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Select the antonym of SCARCE.", "hi": "SCARCE का विलोम चुनिए।"},
     "o": ["rare", "abundant", "limited", "few"], "a": 1, "e": "Three options mean 'not many'. The one left out, abundant, is the opposite."},
    {"q": {"en": "Which is the correct antonym of RATIONAL?", "hi": "RATIONAL का सही विलोम कौन-सा है?"},
     "o": ["unrational", "disrational", "irrational", "misrational"], "a": 2, "e": "Before r, the prefix in- becomes ir- → irrational."},
    {"q": {"en": "Select the antonym of HAUGHTY.", "hi": "HAUGHTY का विलोम चुनिए।"},
     "o": ["modest", "proud", "arrogant", "snobbish"], "a": 0, "e": "Haughty = proud and rude. Its opposite is modest."}],
}
