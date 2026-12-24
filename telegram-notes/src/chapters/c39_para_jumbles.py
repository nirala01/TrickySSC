from lib import *

S = STAR
ASKED = ["it is a process", "this shift", "these narratives", "this phenomenon", "consequently", "additionally", "as a result", "furthermore", "the first and the last sentences", "form a coherent paragraph"]

def J(ins, *lines): return ins + "<br>" + "<br>".join(lines)
ARR = "Arrange the sentences to form a coherent paragraph."
FIX = "S1 and S2 are fixed. Arrange A, B, C and D between them."
PART = "Arrange the parts to complete the sentence: "

EX = [
 ("Four sentences", "चार वाक्य", J(ARR, "1. Sparrows soon began to visit it every morning.", "2. Last spring Leela hung a small clay bowl of water on her balcony.", "3. Now half the balconies in the street have one.", "4. Her neighbours noticed the birds and asked her where she had bought the bowl."),
  ["2-1-4-3", "2-4-1-3", "1-2-3-4", "4-2-1-3"],
  "Only 2 names Leela and <b>a</b> bowl → first. 'It' (1) = the bowl. 'The birds' (4) needs the sparrows of 1 before it. 'Now … one' (3) ends the story → <b>(a)</b>.",
  "केवल 2 में Leela और <b>a</b> bowl का नाम पहली बार है → पहला वाक्य। 'It' (1) = bowl। 'The birds' (4) से पहले sparrows (1) चाहिए। 'Now … one' (3) अंत है → <b>(a)</b>।"),
 ("S1 and S2 fixed", "S1 और S2 तय", J(FIX, "S1. The bus broke down ten kilometres before the town.", "A. One of them, an old teacher, began to tell a story to pass the time.", "B. The driver opened the bonnet and shook his head.", "C. The passengers got down and sat under a banyan tree.", "D. 'It will take at least two hours,' he said.", "S2. When the engine finally started, nobody wanted the story to end."),
  ["ACBD", "BDCA", "BCAD", "DBCA"],
  "'He said' (D) must follow 'the driver' (B): <b>BD</b>. 'One of them' (A) must follow 'the passengers' (C): <b>CA</b>. A also joins S2 through 'the story' → <b>(b)</b>.",
  "'He said' (D) से पहले 'the driver' (B): <b>BD</b>। 'One of them' (A) से पहले 'the passengers' (C): <b>CA</b>। A 'the story' से S2 से भी जुड़ता है → <b>(b)</b>।"),
 ("Parts of one sentence", "एक वाक्य के टुकड़े", J(PART + "<b>The old bridge</b> …", "P. will be closed to heavy vehicles", "Q. are repaired", "R. that connects the two villages", "S. until the cracks in its pillars"),
  ["PRSQ", "RPQS", "SQRP", "RPSQ"],
  "'That' stands next to its noun: bridge + <b>R</b>. Then the main verb <b>P</b>. 'The cracks … are repaired' = <b>SQ</b> → <b>(d)</b>.",
  "'That' अपने noun के ठीक बाद: bridge + <b>R</b>। फिर मुख्य क्रिया <b>P</b>। 'The cracks … are repaired' = <b>SQ</b> → <b>(d)</b>।"),
 ("Time order", "समय का क्रम", J(ARR, "1. By the time he was thirty, he had his own workshop with six helpers.", "2. Kabir was only ten when he began to help his uncle repair motorcycles.", "3. Five years later he could take an engine apart and put it together again.", "4. Today that workshop trains young people from the whole district."),
  ["2-1-3-4", "3-2-1-4", "2-3-1-4", "2-3-4-1"],
  "Ages give the order: ten → five years later (15) → thirty → today → <b>(c)</b>. 'That workshop' (4) needs 'his own workshop' (1) before it.",
  "उम्र से क्रम मिलता है: ten → five years later (15) → thirty → today → <b>(c)</b>। 'That workshop' (4) से पहले 'his own workshop' (1) चाहिए।"),
 ("Connectors", "Connectors", J(ARR, "1. However, the paint cannot last if the wall behind it is damp.", "2. Fresh paint makes an old room look new in a single day.", "3. So a good painter first finds the leak and only then opens the tin.", "4. Within weeks the paint swells and begins to peel."),
  ["2-1-4-3", "2-4-1-3", "2-3-1-4", "1-2-4-3"],
  "Good side (2) → <b>However</b>, the problem (1) → what happens then (4) → <b>So</b>, the solution (3) → <b>(a)</b>.",
  "अच्छी बात (2) → <b>However</b>, समस्या (1) → उसका परिणाम (4) → <b>So</b>, समाधान (3) → <b>(a)</b>।"),
 ("If-sentence in parts", "If वाला वाक्य", J(PART + "<b>If you want to reach the fort</b> …", "P. before the crowd arrives", "Q. the ferry", "R. you should take", "S. that leaves at six"),
  ["PQRS", "PRQS", "RSQP", "QRPS"],
  "P completes the if-part. Then subject + verb <b>R</b>, object <b>Q</b>, and 'that' (S) next to 'ferry' → <b>(b)</b>.",
  "P से if वाला भाग पूरा। फिर subject + verb <b>R</b>, object <b>Q</b>, और 'that' (S) 'ferry' के बाद → <b>(b)</b>।"),
]
PR = [
 (J(ARR, "1. These letters travelled by horse, by boat and even on foot.", "2. Two hundred years ago, people waited months for letters from abroad.", "3. Today the same message crosses the world in a second.", "4. Some of them never arrived at all."), ["1-2-4-3", "2-1-4-3", "4-1-2-3", "3-2-4-1"], 1, "letters → these letters → some of them", "letters → these letters → some of them"),
 (J(FIX, "S1. Nisha had never cooked for more than two people.", "A. She therefore spent the whole of Saturday making lists.", "B. Then, last week, her father invited twenty guests for Sunday lunch.", "C. By evening the lists covered the kitchen table.", "D. Her mother looked at them and quietly offered to help.", "S2. Together they finished the cooking an hour before the guests arrived."), ["ABCD", "BCAD", "BACD", "DBAC"], 2, "cause → therefore; lists → the lists", "कारण → therefore; lists → the lists"),
 (J(PART + "<b>The scientist</b> …", "P. for twenty years", "Q. who had studied the volcano", "R. warned the villagers", "S. that it might erupt soon"), ["RSQP", "PQSR", "SQPR", "QPRS"], 3, "who + noun, time phrase, main verb, that-part", "who + noun, समय, मुख्य क्रिया, that वाला भाग"),
 (J(ARR, "1. He blamed the umpire, the groundsman and even his own coach.", "2. After the defeat, the captain came out to meet the reporters.", "3. The next morning, however, he sent a letter to all three.", "4. 'I was wrong to blame you,' it said."), ["2-1-3-4", "2-1-4-3", "1-2-3-4", "2-3-1-4"], 0, "the captain → he; a letter → it", "the captain → he; a letter → it"),
 (J(PART + "<b>My grandfather often said</b> …", "P. is soon broken", "Q. made in anger", "R. that a promise", "S. once the anger has passed"), ["RPQS", "QRPS", "RQPS", "RSPQ"], 2, "a promise made in anger + is soon broken + once …", "a promise made in anger + is soon broken + once …"),
 (J(ARR, "1. One of them suggested painting the steps like piano keys.", "2. Hardly anyone at the station used the stairs, because the escalator was next to them.", "3. Within a month, twice as many people were climbing them.", "4. A group of students was asked to change this habit."), ["4-2-1-3", "2-1-4-3", "2-3-4-1", "2-4-1-3"], 3, "this habit = 2; one of them = students", "this habit = 2; one of them = students"),
 (J(ARR, "1. That is why sailors feared it.", "2. The cape lay at the end of the land, where two seas met.", "3. The waves there could break a ship in minutes.", "4. Even so, they sailed round it for the sake of trade."), ["3-2-1-4", "2-3-1-4", "2-3-4-1", "1-3-2-4"], 1, "cape → the waves there → that is why → even so, they", "cape → the waves there → that is why → even so, they"),
]

def fig(lang):
    it = [("1", "A farmer found an old coin in his field."), ("2", "He took the coin to the local museum."), ("3", "The experts there said that it was 900 years old."), ("4", "Soon they began to dig the whole field.")]
    return svg_links(it, ["a farmer → He,  an old coin → the coin", "the local museum → there", "The experts → they"])

LINKS = [("he, she, it, they, his, their", "after the noun it stands for", "उस noun के बाद जिसकी जगह आया है"), (f"this, that, these, such {S}", "just after the thing or idea", "उस चीज़ या बात के ठीक बाद"), ("the + noun", "after a / an + the same noun", "a / an + उसी noun के बाद"),
         ("there, then", "after a place or a time", "स्थान या समय के बाद"), ("one of them, the other", "after a group or a pair", "समूह या जोड़े के बाद"), ("Dr Rao, the doctor", "after the full name", "पूरे नाम के बाद")]
CONN = [(f"however, but, yet", "turns the last idea round", "पिछली बात को पलटता है"), (f"consequently, as a result, so {S}", "after the cause", "कारण के बाद"), (f"additionally, furthermore {S}", "after the first point", "पहली बात के बाद"),
        ("for example", "after a general statement", "सामान्य कथन के बाद"), ("first … then … finally", "steps in order", "क्रम से कदम"), ("at last, thus, in short", "near the end", "अंत के पास")]

def two(rows, h, lang): return table(h, [[f"<b>{a}</b>", e if lang == "en" else hi] for a, e, hi in rows])

QEN = "'A boy found a purse.' Which can come next? 'The purse had no name in it' ✓ (a purse → <b>the</b> purse). 'He gave them to the police' ✗ (them = nothing said before)."
QHI = "'A boy found a purse.' इसके बाद क्या आ सकता है? 'The purse had no name in it' ✓ (a purse → <b>the</b> purse)। 'He gave them to the police' ✗ (them किसके लिए? पहले कुछ नहीं कहा गया)।"

EN = f"""
{box("key","Where it comes","<b>SSC CGL Tier 1:</b> 254 questions in 94 shifts (2025 and 2026), <b>2–3 per shift</b>. <b>SSC CGL Tier 2:</b> about 5 per paper. <b>SSC CHSL Tier 1:</b> about 1 per shift. "
 "You arrange jumbled sentences, or the jumbled parts of one sentence. Target time: <b>40–50 seconds</b>.")}
<p>{S} = asked in a real SSC paper (CGL 2025 or MTS 2025).</p>

<h2>The 5-step method</h2>
{steps(["Find the <b>opening</b> sentence: it names a person, thing or idea for the first time.",
        "Cross out the options that start with any other sentence. Often two are gone.",
        "Find one <b>sure pair</b>: a noun and its pronoun, a cause and its result.",
        "Keep the options where this pair stands together and in the right order.",
        "Read the chosen order once, from start to end."])}

<h2>1. The opening sentence</h2>
{table(["Can open", "Cannot open"], [
  ["A full name or a / an + noun: <b>A farmer</b> …, <b>Marie Curie</b> …", "He, she, it, they, this, these, such"],
  ["A general statement or definition: Research is …", "However, so, therefore, moreover, for example"],
  ["A time that sets the scene: Last spring …, In 1912 …", "The other, another, later, the next day"]])}
{box("trap","Trap","'The' can open when there is only one such thing or it is known to all: <b>The Sun</b>, <b>The human heart</b>. Do not cross it out blindly.")}

<h2>2. Link words: what must come before</h2>
{fig("en")}
{two(LINKS, ["Word", "Place"], "en")}

<h2>3. Connectors</h2>
{two(CONN, ["Connector", "Place"], "en")}

<h2>4. Order of time and thought</h2>
{ul(["<b>Time:</b> dates, ages, morning → evening, in the past → today → in future.",
     "<b>Thought:</b> general → particular, problem → cause → solution, question → answer.",
     "<b>Story:</b> who and where → what happened → what he or she did → the end."])}

<h2>5. Sure pairs</h2>
{ul(["Noun → pronoun: 'The driver …' → '\"It will take two hours,\" <b>he</b> said.'",
     "a / an → the: 'a letter' → '<b>the</b> letter'.",
     f"Idea → this + noun: cities are moving to solar power → '<b>This shift</b> …' {S}.",
     "Question → answer, and cause → '<b>That is why</b> …'."])}
{box("key","Quick check",QEN)}

<h2>6. Jumbled parts of one sentence</h2>
{ul(["Find the <b>subject</b> and its <b>main verb</b>. In 'The man P/Q/R/S', the verb part is the backbone.",
     "<b>who, which, that, whose</b> come just after their noun.",
     "Verb + its object, preposition + its noun: never break them.",
     "Time and place phrases usually go to the end; 'if / when / although' parts are complete only with their own verb."])}

<h2>7. Two fixed sentences (S1 and S2)</h2>
{ul([f"S1 and S2 stay in their places {S}. Ask: which sentence continues S1? Which one leads into S2?",
     "Work from both ends. The last link (into S2) is often easier than the first."])}

<h2>8. Using the options</h2>
{table(["You are sure of", "Options", "Left"], [
  ["2 is the opening", "2-1-4-3, <s>1-2-4-3</s>, 2-4-1-3, <s>3-2-1-4</s>", "two"],
  ["1 comes before 4", "2-1-4-3, <s>2-4-1-3</s>", "one: the answer"]])}

<h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["Making your own order first", "Start from the options; one of them must be right"],
  ["Trusting only one clue", "Check the second pair as well"],
  ["Joining a pronoun to the nearest noun", "Match he / she / it / they with the right noun"],
  ["Not reading the final order", "A wrong order sounds broken when you read it"]])}

<h2>Solved examples</h2>
{examples(EX, "en")}

<h2>Practice questions</h2>
{practice_mcq(PR, "en")}

<h2>Time strategy</h2>
{ul(["Opening sentence + one sure pair = 30 seconds. Do not test all four options in full.",
     "No clue after 50 seconds? Take an option with the most likely first sentence and move on."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL Tier 1:</b> 94 शिफ्ट (2025 और 2026) में 254 प्रश्न, <b>हर शिफ्ट में 2–3</b>। <b>SSC CGL Tier 2:</b> हर पेपर में लगभग 5। <b>SSC CHSL Tier 1:</b> हर शिफ्ट में लगभग 1। "
 "उलझे हुए वाक्यों को, या एक वाक्य के उलझे टुकड़ों को सही क्रम में लगाना होता है। लक्ष्य समय: <b>40–50 सेकंड</b>।")}
<p>{S} = असली SSC पेपर (CGL 2025 या MTS 2025) में पूछा गया।</p>

<h2>5-चरण विधि</h2>
{steps(["<b>पहला वाक्य</b> खोजिए: जिसमें व्यक्ति, चीज़ या विचार का नाम पहली बार आए।",
        "जो विकल्प किसी और वाक्य से शुरू हों, उन्हें काटिए। अक्सर दो हट जाते हैं।",
        "एक <b>पक्का जोड़ा</b> खोजिए: noun और उसका pronoun, कारण और उसका परिणाम।",
        "वही विकल्प रखिए जिसमें यह जोड़ा साथ और सही क्रम में हो।",
        "चुने हुए क्रम को शुरू से अंत तक एक बार पढ़िए।"])}

<h2>1. पहला वाक्य</h2>
{table(["शुरू में आ सकता है", "शुरू में नहीं आ सकता"], [
  ["पूरा नाम या a / an + noun: <b>A farmer</b> …, <b>Marie Curie</b> …", "He, she, it, they, this, these, such"],
  ["सामान्य कथन या परिभाषा: Research is …", "However, so, therefore, moreover, for example"],
  ["समय जो दृश्य बनाए: Last spring …, In 1912 …", "The other, another, later, the next day"]])}
{box("trap","जाल","'The' शुरू में आ सकता है जब चीज़ एक ही हो या सब जानते हों: <b>The Sun</b>, <b>The human heart</b>। इसे आँख बंद करके मत काटिए।")}

<h2>2. जोड़ने वाले शब्द: इनसे पहले क्या आएगा</h2>
{fig("hi")}
{two(LINKS, ["शब्द", "स्थान"], "hi")}

<h2>3. Connectors</h2>
{two(CONN, ["Connector", "स्थान"], "hi")}

<h2>4. समय और विचार का क्रम</h2>
{ul(["<b>समय:</b> तारीख, उम्र, सुबह → शाम, अतीत → आज → भविष्य।",
     "<b>विचार:</b> सामान्य → विशेष, समस्या → कारण → समाधान, प्रश्न → उत्तर।",
     "<b>कहानी:</b> कौन और कहाँ → क्या हुआ → उसने क्या किया → अंत।"])}

<h2>5. पक्के जोड़े</h2>
{ul(["Noun → pronoun: 'The driver …' → '\"It will take two hours,\" <b>he</b> said.'",
     "a / an → the: 'a letter' → '<b>the</b> letter'।",
     f"बात → this + noun: शहर solar power की ओर जा रहे हैं → '<b>This shift</b> …' {S}।",
     "प्रश्न → उत्तर, और कारण → '<b>That is why</b> …'।"])}
{box("key","त्वरित जाँच",QHI)}

<h2>6. एक वाक्य के उलझे टुकड़े</h2>
{ul(["<b>Subject</b> और उसकी <b>मुख्य क्रिया</b> खोजिए। 'The man P/Q/R/S' में क्रिया वाला टुकड़ा रीढ़ है।",
     "<b>who, which, that, whose</b> अपने noun के ठीक बाद आते हैं।",
     "क्रिया + उसका object, preposition + उसका noun: इन्हें कभी मत तोड़िए।",
     "समय और स्थान के टुकड़े प्रायः अंत में; 'if / when / although' वाला भाग अपनी क्रिया के साथ ही पूरा होता है।"])}

<h2>7. दो तय वाक्य (S1 और S2)</h2>
{ul([f"S1 और S2 अपनी जगह रहते हैं {S}। पूछिए: S1 को कौन-सा वाक्य आगे बढ़ाता है? S2 से ठीक पहले कौन-सा आएगा?",
     "दोनों सिरों से काम कीजिए। आखिरी जोड़ (S2 वाला) अक्सर पहले से आसान होता है।"])}

<h2>8. विकल्पों का उपयोग</h2>
{table(["जो पक्का है", "विकल्प", "बचे"], [
  ["2 पहला वाक्य है", "2-1-4-3, <s>1-2-4-3</s>, 2-4-1-3, <s>3-2-1-4</s>", "दो"],
  ["1, 4 से पहले है", "2-1-4-3, <s>2-4-1-3</s>", "एक: यही उत्तर"]])}

<h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["पहले अपना क्रम बनाना", "विकल्पों से शुरू कीजिए; सही क्रम उन्हीं में है"],
  ["केवल एक संकेत पर भरोसा", "दूसरा जोड़ा भी जाँचिए"],
  ["Pronoun को सबसे पास वाले noun से जोड़ना", "he / she / it / they को सही noun से मिलाइए"],
  ["अंतिम क्रम न पढ़ना", "गलत क्रम पढ़ते ही टूटा हुआ लगता है"]])}

<h2>हल उदाहरण</h2>
{examples(EX, "hi")}

<h2>अभ्यास प्रश्न</h2>
{practice_mcq(PR, "hi")}

<h2>समय रणनीति</h2>
{ul(["पहला वाक्य + एक पक्का जोड़ा = 30 सेकंड। चारों विकल्प पूरे मत जाँचिए।",
     "50 सेकंड में संकेत न मिले तो सबसे संभावित पहले वाक्य वाला विकल्प चुनकर आगे बढ़िए।"])}
"""

CHAPTER = {
  "slug": "para-jumbles", "subject": "english",
  "title": {"en": "Para Jumbles — Tricky Notes", "hi": "वाक्य क्रम (Para Jumbles) — ट्रिकी नोट्स"},
  "sub": {"en": "Opening sentence, link words, connectors, time order, sure pairs and option elimination, for both formats",
          "hi": "पहला वाक्य, जोड़ने वाले शब्द, connectors, समय का क्रम, पक्के जोड़े और विकल्प काटना, दोनों प्रकार के लिए"},
  "en": tidy(EN), "hi": tidy(HI), "dense": ("en", "hi"),
  "test": "ssc-cgl-sentence-rearrangement-para-jumbles-questions.html",
  "notes": "para-jumbles-notes.html", "hub": {"section": "english", "name": "Para Jumbles", "icon": "🔀"},
  "caption": {"en": ["Opening sentence: a new name, never 'he', 'this' or 'however'",
                     "a coin comes before the coin",
                     "who / which stand next to their noun",
                     "One sure pair is enough to cut two options"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Which sentence can best open a paragraph?", "hi": "अनुच्छेद की शुरुआत के लिए सबसे सही वाक्य कौन-सा है?"},
     "o": ["However, he refused to sign it.", "This made the workers angry.", "The Nile flows through several countries.", "Therefore, they were late again."], "a": 2, "e": "It names something new. However, this and therefore need a sentence before them."},
    {"q": {"en": "Which sentence should come just after 'Ravi bought an old camera'?", "hi": "'Ravi bought an old camera' के ठीक बाद कौन-सा वाक्य आएगा?"},
     "o": ["Its lens was scratched, but it still worked.", "Cameras were invented long ago.", "Similarly, she sold hers.", "They had to be repaired."], "a": 0, "e": "an old camera → its lens → it. 'She' and 'they' have no noun before them."},
    {"q": {"en": "Arrange: P. to the hospital  Q. the injured man  R. was taken  S. by a taxi driver", "hi": "क्रम में लगाइए: P. to the hospital  Q. the injured man  R. was taken  S. by a taxi driver"},
     "o": ["RQPS", "SPQR", "QPRS", "QRPS"], "a": 3, "e": "Subject (Q) + verb (R) + where (P) + by whom (S)."}],
}
