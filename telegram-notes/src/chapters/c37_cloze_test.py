from lib import *

S = STAR
ASKED = ["have been", "depends", "was locked", "herself", "skilled workforce", "disparity", "untamed", "incredible", "pacing", "chronic", "intricacy", "vibrant", "among", "privacy", "trigger", "renewable"]

P1 = ("Long before pipes reached the villages of western India, people depended <b>(1) ____</b> stepwells for water. These deep wells had long rows of stairs, so that a villager could walk down to the water <b>(2) ____</b> its level was very low. "
      "In summer the lower floors stayed pleasantly cool, and travellers often <b>(3) ____</b> there for a few hours before going on. Over the years, however, taps and tube wells made the stepwells seem useless, and many of them were <b>(4) ____</b> with rubbish. "
      "Today some towns have begun to clean and repair them, because falling groundwater levels have <b>(5) ____</b> people that old ideas can still solve new problems.")
E1 = [("Preposition", "Preposition", ["at", "on", "from", "with"], "'Depend' has one partner: depend <b>on</b> → <b>(b)</b>.", "'Depend' के साथ हमेशा <b>on</b> → <b>(b)</b>।"),
      ("Connector", "Connector", ["as though", "so that", "despite", "even when"], "Stairs help <u>at all times</u>, and low water is the hard case → <b>even when</b> → <b>(d)</b>. 'Despite' cannot stand before 'its level was'.",
       "सीढ़ियाँ <u>हर समय</u> काम आती हैं, और कम पानी कठिन स्थिति है → <b>even when</b> → <b>(d)</b>। 'Despite' के बाद 'its level was' नहीं आ सकता।"),
      ("Tense", "Tense", ["rested", "rest", "have rested", "resting"], "The verbs around it are past: had, stayed → <b>rested</b> → <b>(a)</b>.", "आसपास की क्रियाएँ past में हैं: had, stayed → <b>rested</b> → <b>(a)</b>।"),
      ("Vocabulary + collocation", "शब्द + collocation", ["decorated", "offered", "filled", "washed"], "They seemed useless, so the tone is negative; 'rubbish' goes with <b>filled with</b> → <b>(c)</b>.", "वे बेकार लगने लगीं, यानी भाव नकारात्मक है; 'rubbish' के साथ <b>filled with</b> → <b>(c)</b>।"),
      ("Verb pattern", "क्रिया का ढाँचा", ["forbidden", "reminded", "prevented", "hidden"], "Blank + <u>people that …</u> : only <b>remind</b> takes person + that → <b>(b)</b>.", "रिक्त स्थान + <u>people that …</u> : केवल <b>remind</b> के बाद व्यक्ति + that आता है → <b>(b)</b>।")]
P2 = ("A child growing up in a large city may never see more than a handful of stars. The reason is not the clouds <b>(1) ____</b> the glare of street lamps, hoardings and tall buildings. This wasted light does more than <b>(2) ____</b> us of a beautiful sight. "
      "Birds that travel at night lose their way, and young turtles crawl towards the road <b>(3) ____</b> the sea. Fortunately, the remedy is both cheap and <b>(4) ____</b>: lamps can be covered so that they shine only downwards, and shop lights can be switched off after closing time. "
      "Where towns have taken these steps, the stars have returned, and so has the sense of <b>(5) ____</b> with which people once looked up at them.")
E2 = [("Pair", "जोड़ा", ["and", "or", "so", "but"], "The pair is <b>not … but</b>: not this, but that → <b>(d)</b>.", "जोड़ा है <b>not … but</b>: यह नहीं, बल्कि वह → <b>(d)</b>।"),
      ("Verb + of", "क्रिया + of", ["deprive", "inform", "accuse", "prevent"], "<b>deprive</b> us <b>of</b> a sight = take it away → <b>(a)</b>. 'Inform of' and 'accuse of' fit the grammar but not the meaning; 'prevent' takes 'from'.",
       "<b>deprive</b> us <b>of</b> = हमसे छीन लेना → <b>(a)</b>। 'Inform of' और 'accuse of' व्याकरण में ठीक हैं, अर्थ में नहीं; 'prevent' के साथ 'from' आता है।"),
      ("Contrast", "विरोध", ["because of", "on behalf of", "instead of", "in spite of"], "Turtles should go to the sea but go to the road → <b>instead of</b> → <b>(c)</b>.", "कछुओं को समुद्र की ओर जाना चाहिए पर वे सड़क की ओर जाते हैं → <b>instead of</b> → <b>(c)</b>।"),
      ("Tone", "भाव (tone)", ["harmful", "simple", "doubtful", "complicated"], "'Fortunately', 'both cheap and …' → another good word. The steps after the colon are easy → <b>simple</b> → <b>(b)</b>.",
       "'Fortunately', 'both cheap and …' → एक और अच्छा शब्द। Colon के बाद के कदम आसान हैं → <b>simple</b> → <b>(b)</b>।"),
      ("Theme", "मूल विषय", ["wonder", "disgust", "duty", "boredom"], "The passage calls the sky 'a beautiful sight' → a feeling of <b>wonder</b> → <b>(a)</b>.", "गद्यांश आकाश को 'a beautiful sight' कहता है → <b>wonder</b> (आश्चर्य) → <b>(a)</b>।")]
P3 = ("Most of us stop reading aloud as soon as we leave primary school. This is a pity, for the habit has <b>(1) ____</b> benefits. When we read aloud, the eyes, the tongue and the ears work <b>(2) ____</b>, and the words stay longer in the memory. "
      "Mistakes that the silent reader jumps over are <b>(3) ____</b> at once, because an <u>ugly</u> sentence sounds ugly. Teachers of public speaking advise beginners to read one page aloud every day, <b>(4) ____</b> in front of a mirror. "
      "Ten minutes a day may not seem <b>(5) ____</b> time, yet in a few months the voice becomes clear and the fear of an audience begins to <u>fade</u>.")
PR = [("Blank (1)", ["much", "every", "several", "a little"], 2, "plural 'benefits'", "'benefits' बहुवचन है"),
      ("Blank (2)", ["together", "separately", "rarely", "against"], 0, "three organs, one task", "तीन अंग, एक काम"),
      ("Blank (3)", ["notice", "noticing", "to notice", "noticed"], 3, "are + V3 (passive)", "are + V3 (passive)"),
      ("Blank (4)", ["hardly", "preferably", "accidentally", "unfortunately"], 1, "advice: this way is better", "सलाह: ऐसा करना बेहतर"),
      ("Blank (5)", ["many", "few", "much", "a few"], 2, "'time' here is uncountable → much", "'time' यहाँ uncountable है → much"),
      ("As used in the passage, 'fade' most nearly means:", ["grow stronger", "return suddenly", "spread quickly", "disappear slowly"], 3, "the voice improves, so the fear goes", "आवाज़ सुधरती है, इसलिए डर घटता है"),
      ("Choose the antonym of 'ugly' as used in the passage.", ["loud", "pleasant", "foolish", "lengthy"], 1, "ugly to the ear ↔ pleasant", "कानों को बुरा ↔ pleasant"),
      ("Which word can replace 'pity' in 'This is a pity' without changing the meaning?", ["shame", "mercy", "charity", "kindness"], 0, "a pity = a shame, something sad", "a pity = a shame, अफ़सोस की बात")]
EX = [(f"Blank {i}", f"Blank {i}", f"Passage {k}, blank ({i})", o, e, h) for k, E in ((1, E1), (2, E2)) for i, (_, _, o, e, h) in enumerate(E, 1)]   # used by the checks

def solve(E, lang):
    out = ""
    for i, (te, th, o, e, h) in enumerate(E, 1):
        out += box("ex", (f"Blank {i} — {te}" if lang == "en" else f"रिक्त स्थान {i} — {th}"), mcq("", o, br=False).strip() + "<br>→ " + (e if lang == "en" else h))
    return out

LINK = [("however, yet, still", "contrast with the last idea", "पिछली बात से विरोध"), ("therefore, thus, as a result", "result", "परिणाम"), ("for instance, such as", "example", "उदाहरण"),
        ("similarly, likewise", "same kind of idea", "वैसी ही बात"), ("instead, rather", "this in place of that", "उसकी जगह यह"), ("otherwise, or else", "what will happen if not", "नहीं तो"),
        ("meanwhile", "at the same time", "इसी बीच"), ("in fact, indeed", "makes it stronger", "बात पर ज़ोर"), ("in short", "in a few words", "संक्षेप में"), ("on the whole", "all things considered", "कुल मिलाकर")]
COLL = [("pose a threat", "be a danger", "खतरा बनना"), ("play a role", "have a part", "भूमिका निभाना"), ("raise awareness", "make people know", "जागरूकता बढ़ाना"), ("meet a need", "satisfy it", "ज़रूरत पूरी करना"),
        ("draw a conclusion", "decide from facts", "निष्कर्ष निकालना"), ("gain access to", "be able to use", "पहुँच पाना"), ("lay the foundation", "start something lasting", "नींव रखना"), ("bridge the gap", "reduce a difference", "अंतर कम करना"),
        ("come into force", "begin (a law)", "लागू होना"), ("run a risk", "be in danger of", "जोखिम उठाना"), ("strike a balance", "find a middle way", "संतुलन बनाना"), ("bear in mind", "remember", "ध्यान रखना"),
        ("reap the benefits", "enjoy the results", "लाभ उठाना"), ("set an example", "be a model", "मिसाल कायम करना"), ("face a challenge", "deal with it", "चुनौती का सामना करना"), ("arouse curiosity", "make one curious", "जिज्ञासा जगाना")]

def gram(lang):
    en = lang == "en"
    h = ["Options look like", "Look at", "Example"] if en else ["विकल्प ऐसे हों", "क्या देखें", "उदाहरण"]
    rows = [("was / were / has been", "subject (one or many?) and the time words", "subject (एक या अनेक?) और समय के शब्द", f"Horses <b>have been</b> used for thousands of years {S}"),
            ("depend / depends / depended", "the verbs in the next sentences", "आसपास के वाक्यों की क्रियाएँ", f"It <b>depends</b> on trust (general truth) {S}"),
            ("a / an / the / no article", "first mention or known thing?", "पहली बार आया या पहले से ज्ञात?", f"… and <b>a</b> skilled workforce {S}"),
            ("in / on / among / across", "the word before the blank", "रिक्त स्थान से पहले का शब्द", f"popular <b>among</b> students {S}"),
            ("him / her / herself", "who does the action?", "काम कौन कर रहा है?", f"She told <b>herself</b> to stay calm {S}"),
            ("care / careful / carefully", "the job of the blank in the sentence", "वाक्य में रिक्त स्थान का काम", "He answered <b>carefully</b> (how? → adverb)"),
            ("lock / locked / locking", "active or passive?", "active या passive?", f"Her suitcase <b>was locked</b> {S}")]
    return table(h, [[f"<b>{a}</b>", e if en else hi, x] for a, e, hi, x in rows])

def clues(lang):
    en = lang == "en"
    rows = [("Same idea again", "वही बात दोहराई", "The two groups were unequal, and this ____ grew.", f"disparity {S}"),
            ("Opposite idea", "उल्टी बात", "Once a noisy market, the street is now ____.", "deserted, silent"),
            ("Cause and result", "कारण और परिणाम", "The bridge was weak, so lorries were ____.", "banned"),
            ("Example after the word", "शब्द के बाद उदाहरण", "____ energy, such as solar and wind power", f"renewable {S}"),
            ("Pair with 'and'", "'and' वाला जोड़ा", "safe and ____", "secure (same tone)" if en else "secure (वही भाव)")]
    return table(["Clue", "Sentence", "Fits"] if en else ["संकेत", "वाक्य", "सही शब्द"], [[e if en else h, s, f"<b>{f}</b>"] for e, h, s, f in rows])

def pbox(p, title): return box("key", title, p)

EN = f"""
{box("key","Where it comes","<b>SSC CGL Tier 1:</b> 171 questions in 94 shifts (2025 and 2026); some shifts have a 4–5 blank passage, some have none. <b>SSC CGL Tier 2:</b> about 4 questions per paper. "
 "<b>SSC CHSL Tier 1:</b> 5 blanks in almost every shift of 2022–2024, rare in 2025. Target time: <b>3 minutes</b> for a passage with 5 blanks.")}
<p>{S} = asked in a real SSC paper (GD 2026).</p>

<h2>The 5-step method</h2>
{steps(["<b>Read the whole passage first</b>, without looking at the options (30–40 seconds). Find the topic and the tone.",
        "Look at the options of each blank: are they forms of one word (<b>grammar</b>) or different words (<b>vocabulary</b>)?",
        "Fill the easy blanks first, in any order. Each filled blank helps the next.",
        "Read one sentence <b>before</b> and one <b>after</b> the blank. The clue is often there.",
        "Read the finished passage once. If a sentence sounds odd, change that blank."])}

<h2>1. Grammar blanks</h2>
{gram("en")}
{box("trap","Tense trap","Do not decide the tense from one sentence. If the story runs in the past, a lone present form is wrong, unless it states a general truth.")}

<h2>2. Vocabulary blanks: five clues</h2>
{clues("en")}

<h2>3. Connector blanks</h2>
<p>Cover the blank, say the relation between the two sentences in one word, then choose.</p>
{vocab(["Connector", "Relation"], [(a, e) for a, e, h in LINK], pairs=2)}
{box("key","Quick check","'He trained for a year. ____, he lost in the first round.' Relation = contrast → <b>However</b>, not 'Therefore'.")}

<h2>4. Tone</h2>
{ul(["<b>Praise:</b> remarkable, thriving, generous, " + f"vibrant {S}. <b>Blame or worry:</b> chronic {S}, alarming, neglected, reckless.",
     "Words that turn the tone: but, unfortunately, sadly, at last, fortunately.",
     "'and' joins two good words or two bad words; 'but' joins one of each."])}

<h2>5. Collocations seen in passages</h2>
{vocab(["Phrase", "Meaning"], [(a, e) for a, e, h in COLL], pairs=2)}

<h2>6. Words that point back</h2>
{ul(["<b>this, these, such, it, they</b> repeat something said just before. Name it, and you know if the next word is singular or plural.",
     "'<b>The former … the latter</b>' = the first … the second of two things.",
     "'<b>which</b>' for things, '<b>who</b>' for people, '<b>where</b>' for a place, '<b>whose</b>' for possession."])}

<h2>7. Meaning questions inside a cloze set</h2>
<p>About one question in eight in the GD 2026 sets asked for the <b>synonym or antonym</b> of a word in the passage.</p>
{table(["Word in the passage", "Asked", "Answer"], [[f"untamed {S}", "same meaning", "wild and uncontrolled"], [f"incredible {S}", "opposite", "ordinary"], [f"pacing {S}", "same meaning", "walking back and forth"]])}

<h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["Filling blank 1 before reading the passage", "Read to the end first"],
  ["A word fits the sentence but not the passage", "Check with the topic and the tone"],
  ["Two options look like synonyms", "Look at the preposition that follows"],
  ["A hard word 'must be right'", "The simple word is often the answer"]])}

<h2>Solved passage 1</h2>
{pbox(P1, "Passage 1")}
{solve(E1, "en")}

<h2>Solved passage 2</h2>
{pbox(P2, "Passage 2")}
{solve(E2, "en")}

<h2>Practice questions</h2>
{pbox(P3, "Passage 3")}
{practice_mcq(PR, "en")}

<h2>Time strategy</h2>
{ul(["40 seconds to read, 20 seconds for each blank, 40 seconds for the last reading.",
     "Stuck on a blank? Leave it. After the others are filled, two options usually fall by themselves."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL Tier 1:</b> 94 शिफ्ट (2025 और 2026) में 171 प्रश्न; कुछ शिफ्ट में 4–5 रिक्त स्थान वाला गद्यांश, कुछ में एक भी नहीं। <b>SSC CGL Tier 2:</b> हर पेपर में लगभग 4 प्रश्न। "
 "<b>SSC CHSL Tier 1:</b> 2022–2024 की लगभग हर शिफ्ट में 5, 2025 में बहुत कम। लक्ष्य समय: 5 रिक्त स्थान के लिए <b>3 मिनट</b>।")}
<p>{S} = असली SSC पेपर (GD 2026) में पूछा गया।</p>

<h2>5-चरण विधि</h2>
{steps(["<b>पहले पूरा गद्यांश पढ़िए</b>, विकल्प देखे बिना (30–40 सेकंड)। विषय और भाव (tone) पकड़िए।",
        "हर रिक्त स्थान के विकल्प देखिए: एक ही शब्द के रूप हैं (<b>grammar</b>) या अलग-अलग शब्द (<b>vocabulary</b>)?",
        "आसान रिक्त स्थान पहले भरिए, किसी भी क्रम में। हर भरा स्थान अगले में मदद करता है।",
        "रिक्त स्थान से एक वाक्य <b>पहले</b> और एक <b>बाद</b> का पढ़िए। संकेत अक्सर वहीं होता है।",
        "भरा हुआ गद्यांश एक बार पढ़िए। कोई वाक्य अटपटा लगे तो वही स्थान बदलिए।"])}

<h2>1. Grammar वाले रिक्त स्थान</h2>
{gram("hi")}
{box("trap","Tense का जाल","केवल एक वाक्य से tense तय मत कीजिए। कहानी past में चल रही हो तो अकेला present रूप गलत है, जब तक वह सामान्य सत्य न हो।")}

<h2>2. Vocabulary वाले रिक्त स्थान: पाँच संकेत</h2>
{clues("hi")}

<h2>3. Connector वाले रिक्त स्थान</h2>
<p>रिक्त स्थान ढँकिए, दोनों वाक्यों का संबंध एक शब्द में बोलिए, फिर विकल्प चुनिए।</p>
{vocab(["Connector", "संबंध"], [(a, h) for a, e, h in LINK], pairs=2)}
{box("key","त्वरित जाँच","'He trained for a year. ____, he lost in the first round.' संबंध = विरोध → <b>However</b>, 'Therefore' नहीं।")}

<h2>4. भाव (Tone)</h2>
{ul(["<b>तारीफ़:</b> remarkable, thriving, generous, " + f"vibrant {S}। <b>बुराई या चिंता:</b> chronic {S}, alarming, neglected, reckless।",
     "भाव बदलने वाले शब्द: but, unfortunately, sadly, at last, fortunately।",
     "'and' दो अच्छे या दो बुरे शब्द जोड़ता है; 'but' एक अच्छा और एक बुरा।"])}

<h2>5. गद्यांश में आने वाले collocations</h2>
{vocab(["वाक्यांश", "अर्थ"], [(a, h) for a, e, h in COLL], pairs=2)}

<h2>6. पीछे की ओर इशारा करने वाले शब्द</h2>
{ul(["<b>this, these, such, it, they</b> अभी-अभी कही गई बात दोहराते हैं। वह चीज़ पहचानिए, फिर पता चलेगा कि अगला शब्द एकवचन है या बहुवचन।",
     "'<b>The former … the latter</b>' = दो में से पहला … दूसरा।",
     "चीज़ों के लिए '<b>which</b>', लोगों के लिए '<b>who</b>', स्थान के लिए '<b>where</b>', अधिकार के लिए '<b>whose</b>'।"])}

<h2>7. Cloze में शब्दार्थ वाले प्रश्न</h2>
<p>GD 2026 के सेट में लगभग हर आठ में से एक प्रश्न ने गद्यांश के किसी शब्द का <b>synonym या antonym</b> पूछा।</p>
{table(["गद्यांश का शब्द", "क्या पूछा", "उत्तर"], [[f"untamed {S}", "समान अर्थ", "wild and uncontrolled (जंगली, बेकाबू)"], [f"incredible {S}", "विपरीत अर्थ", "ordinary (साधारण)"], [f"pacing {S}", "समान अर्थ", "walking back and forth (इधर-उधर टहलना)"]])}

<h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["गद्यांश पढ़े बिना पहला स्थान भरना", "पहले अंत तक पढ़िए"],
  ["शब्द वाक्य में ठीक, पर गद्यांश में नहीं", "विषय और भाव से मिलाइए"],
  ["दो विकल्प समानार्थी लगना", "उसके बाद आने वाला preposition देखिए"],
  ["'कठिन शब्द ही सही होगा'", "उत्तर अक्सर सरल शब्द होता है"]])}

<h2>हल गद्यांश 1</h2>
{pbox(P1, "Passage 1")}
{solve(E1, "hi")}

<h2>हल गद्यांश 2</h2>
{pbox(P2, "Passage 2")}
{solve(E2, "hi")}

<h2>अभ्यास प्रश्न</h2>
{pbox(P3, "Passage 3")}
{practice_mcq(PR, "hi")}

<h2>समय रणनीति</h2>
{ul(["पढ़ने के लिए 40 सेकंड, हर रिक्त स्थान के लिए 20 सेकंड, अंतिम बार पढ़ने के लिए 40 सेकंड।",
     "किसी स्थान पर अटकें तो छोड़ दीजिए। बाकी भर जाने पर अक्सर दो विकल्प अपने-आप हट जाते हैं।"])}
"""

CHAPTER = {
  "slug": "cloze-test", "subject": "english",
  "title": {"en": "Cloze Test — Tricky Notes", "hi": "क्लोज़ टेस्ट (Cloze Test) — ट्रिकी नोट्स"},
  "sub": {"en": "Read-first method, grammar and vocabulary blanks, connectors, tone, collocations and 2 passages solved blank by blank",
          "hi": "पहले पढ़ने की विधि, grammar और vocabulary वाले रिक्त स्थान, connectors, tone, collocations और 2 हल गद्यांश"},
  "en": tidy(EN), "hi": tidy(HI), "dense": ("en", "hi"),
  "test": "ssc-cgl-cloze-test-questions.html",
  "notes": "cloze-test-notes.html", "hub": {"section": "english", "name": "Cloze Test", "icon": "🧩"},
  "caption": {"en": ["Read the whole passage before filling blank 1",
                     "Options are forms of one word? It is a grammar blank",
                     "'and' joins the same tone, 'but' turns it",
                     "The clue is one sentence before or after the blank"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "The village has no doctor. ____, patients must travel 20 km to the town.", "hi": "रिक्त स्थान भरिए: The village has no doctor. ____, patients must travel 20 km to the town."},
     "o": ["However", "For instance", "As a result", "Similarly"], "a": 2, "e": "No doctor is the cause, the long journey is the result."},
    {"q": {"en": "Her speech was short but ____; people quoted it with admiration for weeks.", "hi": "रिक्त स्थान भरिए: Her speech was short but ____; people quoted it with admiration for weeks."},
     "o": ["memorable", "dull", "brief", "careless"], "a": 0, "e": "'But' turns the tone, and people admired it: memorable."},
    {"q": {"en": "The new law will ____ into force next month.", "hi": "रिक्त स्थान भरिए: The new law will ____ into force next month."},
     "o": ["take", "get", "bring", "come"], "a": 3, "e": "Fixed phrase: come into force = begin to apply."}],
}
