from lib import *

S = STAR
ASKED = ["what is the tone of the author", "central theme of the passage", "most nearly mean", "what is implied by", "according to the passage", "best captures the essence", "analytical", "optimistic", "sarcastic", "dismissive", "reflective", "critical", "neutral", "alarmist", "ironic"]

P1 = ("To a visitor, a mangrove forest looks like a useless swamp: muddy, salty and full of <u>tangled</u> roots. For years, officials in many coastal districts saw it the same way, and cleared it to make room for shrimp farms and roads. The mistake became clear only when storms arrived. "
      "Villages standing behind thick mangroves lost some roofs; villages without them lost almost everything. The roots, it turned out, slow the waves before they reach the land, much as a crowd slows a man who is trying to run through it. "
      "They also hold the soil together and give young fish a place to hide, which is why the catch falls when the trees disappear. Several villages now plant mangroves with their own hands. The work is slow and brings no quick money. Yet the fishermen do not complain. "
      "'A wall of concrete begins to crack on the day it is finished,' one of them says. 'This wall grows.'")
E1 = [("Main idea", "मुख्य विचार", "What is the main idea of the passage?", ["Shrimp farms bring quick money to villages.", "Mangroves protect coastal life and are worth restoring.", "Storms destroy villages every year.", "Every village needs a concrete wall."],
       "The whole passage moves from 'useless' to 'protects' to 'people plant them again' → <b>(b)</b>. (a) and (c) are not said in the passage; (d) goes against the last lines.",
       "पूरा गद्यांश 'बेकार' से 'रक्षा करता है' और फिर 'लोग दोबारा लगा रहे हैं' तक जाता है → <b>(b)</b>। (a) और (c) गद्यांश में नहीं कहे गए; (d) अंतिम पंक्तियों के उल्टा है।"),
      ("Fact", "तथ्य", "Why did officials clear the mangroves?", ["to make room for shrimp farms and roads", "to protect villages from storms", "to catch more fish", "to build houses for fishermen"],
       "Sentence 2 gives it word for word → <b>(a)</b>.", "दूसरे वाक्य में सीधे लिखा है → <b>(a)</b>।"),
      ("Inference", "निष्कर्ष (inference)", "What does the fisherman's remark 'This wall grows' suggest?", ["Concrete walls are cheaper than trees.", "Mangroves grow only near walls.", "The villagers want to stop the work.", "The protection given by mangroves gets stronger with time."],
       "Concrete cracks (gets weaker) ↔ this wall grows (gets stronger) → <b>(d)</b>. It is not written directly, but the contrast proves it.",
       "Concrete में दरार आती है (कमज़ोर) ↔ यह दीवार बढ़ती है (मज़बूत) → <b>(d)</b>। सीधे नहीं लिखा, पर विरोध से सिद्ध होता है।"),
      ("Vocabulary", "शब्दार्थ", "The word 'tangled' in the passage most nearly means:", ["very deep", "broken", "twisted together", "poisonous"],
       "Roots that make a place hard to walk through and slow the waves are <b>twisted together</b> → <b>(c)</b>.", "जो जड़ें चलना कठिन करें और लहरों को रोकें, वे <b>आपस में उलझी</b> होंगी → <b>(c)</b>।"),
      ("Purpose of a detail", "किसी बात का उद्देश्य", "Why does the writer mention a crowd slowing a man?", ["to show that the villages are crowded", "to explain how the roots weaken the waves", "to describe people running from a storm", "to complain about visitors"],
       "'Much as' brings in a comparison. What is being compared? Roots and waves → <b>(b)</b>.", "'Much as' तुलना लाता है। तुलना किसकी? जड़ों और लहरों की → <b>(b)</b>।")]
P2 = ("Ask people how they are, and the answer is likely to be 'busy'. The word has become a <u>badge</u>. We answer messages during meals, listen to lectures while shopping online, and feel rather proud of it. But the mind does not really do two things at once; it jumps from one to the other, and each jump costs a little time and a little attention. "
      "A student who checks the phone 'for just a second' needs several minutes to return to the page in the same state of mind. None of this means that the phone is an enemy. It is a tool, and a good one. The trouble begins when the tool decides when we shall use it. "
      "A good cook does not leave the milk on the fire to answer every knock at the door. Perhaps we could treat our work with the same respect: one pot, one flame, and our full attention until it boils.")
E2 = [("Title", "शीर्षक", "Choose the best title for the passage.", ["How to Cook Without Stress", "The Enemy in Your Pocket", "One Thing at a Time", "Why Students Use Phones"],
       "The title must cover the whole passage. Cooking is only an example (a), 'enemy' is denied in the text (b), students are one detail (d) → <b>(c)</b>.",
       "शीर्षक पूरे गद्यांश को ढँके। (a) cooking केवल उदाहरण है, (b) 'enemy' को गद्यांश ने नकारा है, (d) students एक छोटी बात है → <b>(c)</b>।"),
      ("Tone", "भाव (tone)", "The tone of the passage is:", ["gently critical", "bitter and hopeless", "purely technical", "full of praise"],
       "It points out a fault ('feel rather proud of it') but politely ('Perhaps we could …') → <b>(a)</b>.", "दोष दिखाता है ('feel rather proud of it') पर नरमी से ('Perhaps we could …') → <b>(a)</b>।"),
      ("NOT true", "NOT true", "Which statement is NOT true according to the passage?", ["Many people are proud of being busy.", "Moving between tasks costs time.", "A phone can be a useful tool.", "The writer wants us to give up phones."],
       "Check each one: (a), (b) and (c) are all in the passage. 'None of this means that the phone is an enemy' goes against (d) → <b>(d)</b>.",
       "हर कथन जाँचिए: (a), (b), (c) गद्यांश में हैं। 'None of this means that the phone is an enemy' (d) को काटता है → <b>(d)</b>।"),
      ("Phrase in context", "संदर्भ में अर्थ", "'The word has become a badge' means that people:", ["wear the word on their clothes", "say it with pride", "are tired of hearing it", "do not know its meaning"],
       "A badge is worn to show something with pride, and the next sentence says 'proud of it' → <b>(b)</b>. (a) is the literal trap.",
       "Badge गर्व से दिखाया जाता है, और अगला वाक्य 'proud of it' कहता है → <b>(b)</b>। (a) शब्दशः अर्थ का जाल है।"),
      ("Fact, in other words", "तथ्य, दूसरे शब्दों में", "According to the passage, what happens when we try to do two things at once?", ["We finish both faster.", "The mind rests for a while.", "The mind keeps shifting between them.", "We forget both of them."],
       "'It jumps from one to the other' = keeps shifting → <b>(c)</b>. The right option often uses new words for the same idea.",
       "'It jumps from one to the other' = keeps shifting → <b>(c)</b>। सही विकल्प अक्सर वही बात नए शब्दों में कहता है।")]
P3 = ("Raghav had repaired clocks in the same narrow shop for forty years. When phones began to tell the time, his customers grew fewer, and his son begged him to close the shop and rest. Raghav only smiled and wound the old clock on the wall. "
      "One rainy evening a young woman brought him a wristwatch that had stopped. 'Three shops told me to throw it away,' she said. 'It was my grandmother's.' He worked on it past midnight, though he knew that the price he could ask would <u>hardly</u> pay for the electricity. "
      "When she came back the next day and heard it ticking, she did not speak for a while; she held it to her ear and wept. 'You see,' Raghav told his son that evening, 'they do not come to me to find out the time.'")
PR = [("Why did Raghav's customers grow fewer?", ["He raised his prices.", "He closed the shop early.", "He repaired clocks badly.", "People could see the time on their phones."], 3, "'When phones began to tell the time'", "'When phones began to tell the time'"),
      ("What does the advice of the three shops suggest?", ["They wanted to buy the watch.", "They thought the watch was not worth repairing.", "They knew her grandmother.", "They had no clocks to sell."], 1, "inference: 'throw it away'", "निष्कर्ष: 'throw it away'"),
      ("The word 'hardly' in the passage most nearly means:", ["scarcely", "strongly", "gladly", "completely"], 0, "the price was almost too small", "कीमत मुश्किल से पूरी पड़ती"),
      ("What does Raghav mean by his last remark?", ["His clocks do not show the right time.", "Customers come only when it rains.", "People bring him things that hold their memories.", "His son should learn to read a clock."], 2, "grandmother's watch, tears", "दादी की घड़ी, आँसू"),
      ("Which word best describes Raghav?", ["devoted", "greedy", "careless", "jealous"], 0, "40 years, worked past midnight", "40 साल, आधी रात के बाद तक काम"),
      ("Which statement is true according to the passage?", ["The woman bought a new watch.", "Raghav became rich through the repair.", "The son wanted his father to stop working.", "Raghav refused to repair the watch."], 2, "'begged him to close the shop and rest'", "'begged him to close the shop and rest'"),
      ("Choose the best title for the passage.", ["A Rainy Evening", "The Price of Electricity", "How to Repair a Watch", "More Than the Time"], 3, "it covers the last line and the whole story", "अंतिम पंक्ति और पूरी कहानी को ढँकता है")]
EX = [(t, h, f"Passage {k}: {q}", o, e, hi) for k, E in ((1, E1), (2, E2)) for t, h, q, o, e, hi in E]      # used by the checks

def solve(E, lang):
    return "".join(box("ex", (f"Question {i} — {te}" if lang == "en" else f"प्रश्न {i} — {th}"), mcq(q, o) + "<br>→ " + (e if lang == "en" else h)) for i, (te, th, q, o, e, h) in enumerate(E, 1))

TONE = [(f"analytical {S}", "breaks a topic into parts", "विश्लेषणात्मक"), (f"optimistic {S}", "hopeful", "आशावादी"), ("pessimistic", "expects the worst", "निराशावादी"), (f"critical {S}", "points out faults", "आलोचनात्मक"),
        (f"sarcastic {S}", "says the opposite to hurt or mock", "व्यंग्यात्मक, ताना"), (f"ironic {S}", "shows the opposite of what one expects", "विडंबनापूर्ण"), (f"neutral {S}", "takes no side", "तटस्थ"), (f"reflective {S}", "thinks quietly and deeply", "चिंतनशील"),
        (f"dismissive {S}", "treats as unimportant", "तुच्छ मानने वाला"), (f"alarmist {S}", "creates needless fear", "डर फैलाने वाला"), ("nostalgic", "misses the past", "अतीत को याद करने वाला"), 
        ("persuasive", "tries to make you agree", "मनाने वाला"), ("informative", "gives facts", "जानकारी देने वाला"), ("sceptical", "doubts what is said", "संदेह करने वाला"), ("sympathetic", "shares another's sorrow", "सहानुभूतिपूर्ण"),
        ("didactic", "teaches a lesson", "उपदेशात्मक"), ("indignant", "angry at something unfair", "अन्याय पर क्रोधित"), ("cynical", "believes people are selfish", "सबमें स्वार्थ देखने वाला")]

def types(lang):
    en = lang == "en"
    rows = [("Main idea", "मुख्य विचार", f"central theme {S}, main idea, best summarises", "first and last sentences", "पहला और अंतिम वाक्य"),
            ("Title", "शीर्षक", "suitable title", "idea present in every part", "जो बात हर भाग में हो"),
            ("Fact", "तथ्य", f"according to the passage {S}, why, when, who", "one line; find the key word", "एक पंक्ति; मुख्य शब्द खोजिए"),
            ("Inference", "निष्कर्ष", f"what is implied by {S}, suggests, can be inferred", "between the lines, but with proof", "लिखे हुए से निकला, पर प्रमाण के साथ"),
            ("Tone", "भाव", f"tone of the author {S}, attitude", "adjectives and the last lines", "विशेषण और अंतिम पंक्तियाँ"),
            ("Vocabulary", "शब्दार्थ", f"most nearly means {S}, opposite of", "the sentence around the word", "उस शब्द के आसपास का वाक्य"),
            ("True / NOT true", "सत्य / असत्य", "which statement is true, NOT true, except", "check all four options", "चारों विकल्प जाँचिए")]
    return table(["Type", "Words in the question", "Where the answer is"] if en else ["प्रकार", "प्रश्न के शब्द", "उत्तर कहाँ है"], [[f"<b>{a if en else b}</b>", c, d if en else e] for a, b, c, d, e in rows])

EN = f"""
{box("key","Where it comes","<b>SSC CGL Tier 1:</b> 289 questions in 94 shifts (2025 and 2026), about <b>3 per shift</b>; they come as one passage with up to 5 questions. <b>SSC CGL Tier 2:</b> about 12 per paper. "
 "<b>SSC CHSL Tier 1:</b> about 4 per shift in 2025, none in 2022–2024. Target time: <b>5 minutes</b> for a passage with 5 questions.")}
<p>{S} = asked in a real SSC paper (CGL 2025).</p>

<h2>The 5-step method</h2>
{steps(["<b>Read the questions first</b>, not the options (20 seconds). Underline the key words: a name, a year, a phrase.",
        "Read the passage <b>once</b> with care. After each part, say its point in 3–4 words.",
        "Answer <b>fact</b> and <b>vocabulary</b> questions first. Go back to the line; do not trust memory.",
        "Then do <b>inference</b>, and leave <b>main idea, title, tone</b> for the end.",
        "For every answer, put your finger on the proof. No proof in the passage → wrong option."])}

<h2>1. Question types</h2>
{types("en")}

<h2>2. Main idea and title</h2>
{ul(["Ask: 'What does the writer want me to believe at the end?'",
     "<b>Too narrow:</b> it covers one example only. <b>Too wide:</b> it could be the title of a whole book.",
     "Look at the last two sentences and at the sentence after 'but', 'yet' or 'however'."])}

<h2>3. Fact and inference</h2>
{table(["", "Fact", "Inference"], [["The answer is", "written in the passage", "proved by the passage"], ["Example line", "'He sold his only cow to pay the fee.'", "'He sold his only cow to pay the fee.'"], ["Right answer", "He sold a cow.", "He valued education and was not rich."], ["Wrong answer", "He sold two cows.", "He disliked animals. (no proof)"]])}
{box("trick","Inference test","Put 'because the passage says …' after the option. If you cannot finish the sentence with words from the passage, leave that option.")}

<h2>4. Tone words</h2>
{vocab(["Tone", "The writer …"], [(a, e) for a, e, h in TONE], pairs=2)}

<h2>5. Vocabulary in the passage</h2>
{ul(["Cover the word, put your own simple word there, then match it with the options.",
     "A common word may have an uncommon meaning: a <b>grave</b> mistake, to <b>table</b> a bill, a <b>spell</b> of rain.",
     "The dictionary meaning that you know may also be an option. Choose the one that fits <b>this</b> sentence."])}

<h2>6. Trap options</h2>
{table(["Trap", "How it looks", "Test"], [
  ["Extreme words", "all, never, only, always, completely", "Does the passage say it so strongly?"],
  ["Same words, new meaning", "copies a phrase but changes the link", "Read the full sentence again"],
  ["True, but not here", "a fact that you know from outside", "Is it in the passage?"],
  ["Half right", "'reflective and critical' " + S + ": one word fits", "Both words must fit"],
  ["Reversed cause", "gives the result as the reason", "What happened first?"]])}

<h2>Solved passage 1</h2>
{box("key", "Passage 1", P1)}
{solve(E1, "en")}

<h2>Solved passage 2</h2>
{box("key", "Passage 2", P2)}
{solve(E2, "en")}

<h2>Practice questions</h2>
{box("key", "Passage 3", P3)}
{practice_mcq(PR, "en")}

<h2>Time strategy</h2>
{ul(["Do the short questions of the section first and the passage last, but keep 5 minutes for it.",
     "One question taking more than a minute? Mark it and move on; the other questions of the passage are easier marks."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL Tier 1:</b> 94 शिफ्ट (2025 और 2026) में 289 प्रश्न, लगभग <b>हर शिफ्ट में 3</b>; ये एक गद्यांश पर 5 तक प्रश्नों के रूप में आते हैं। <b>SSC CGL Tier 2:</b> हर पेपर में लगभग 12। "
 "<b>SSC CHSL Tier 1:</b> 2025 में हर शिफ्ट में लगभग 4, 2022–2024 में एक भी नहीं। लक्ष्य समय: 5 प्रश्नों के गद्यांश के लिए <b>5 मिनट</b>।")}
<p>{S} = असली SSC पेपर (CGL 2025) में पूछा गया।</p>

<h2>5-चरण विधि</h2>
{steps(["<b>पहले प्रश्न पढ़िए</b>, विकल्प नहीं (20 सेकंड)। मुख्य शब्द पकड़िए: नाम, वर्ष, वाक्यांश।",
        "गद्यांश <b>एक बार</b> ध्यान से पढ़िए। हर भाग के बाद उसकी बात 3–4 शब्दों में बोलिए।",
        "पहले <b>तथ्य</b> और <b>शब्दार्थ</b> वाले प्रश्न कीजिए। पंक्ति पर वापस जाइए; याद पर भरोसा मत कीजिए।",
        "फिर <b>inference</b> कीजिए, और <b>मुख्य विचार, शीर्षक, tone</b> अंत में।",
        "हर उत्तर का प्रमाण गद्यांश में दिखना चाहिए। प्रमाण नहीं → विकल्प गलत।"])}

<h2>1. प्रश्नों के प्रकार</h2>
{types("hi")}

<h2>2. मुख्य विचार और शीर्षक</h2>
{ul(["पूछिए: 'लेखक अंत में मुझसे क्या मनवाना चाहता है?'",
     "<b>बहुत संकीर्ण:</b> केवल एक उदाहरण को ढँकता है। <b>बहुत चौड़ा:</b> पूरी किताब का शीर्षक हो सकता है।",
     "अंतिम दो वाक्य और 'but', 'yet' या 'however' के बाद वाला वाक्य देखिए।"])}

<h2>3. तथ्य और inference</h2>
{table(["", "तथ्य (Fact)", "Inference"], [["उत्तर", "गद्यांश में लिखा होता है", "गद्यांश से सिद्ध होता है"], ["पंक्ति", "'He sold his only cow to pay the fee.'", "'He sold his only cow to pay the fee.'"], ["सही उत्तर", "He sold a cow.", "He valued education and was not rich."], ["गलत उत्तर", "He sold two cows.", "He disliked animals. (प्रमाण नहीं)"]])}
{box("trick","Inference की जाँच","विकल्प के बाद 'क्योंकि गद्यांश कहता है …' जोड़िए। गद्यांश के शब्दों से वाक्य पूरा न हो तो वह विकल्प छोड़ दीजिए।")}

<h2>4. Tone के शब्द</h2>
{vocab(["Tone", "अर्थ"], [(a, h) for a, e, h in TONE], pairs=2)}

<h2>5. गद्यांश में शब्दार्थ</h2>
{ul(["शब्द ढँकिए, वहाँ अपना सरल शब्द रखिए, फिर विकल्पों से मिलाइए।",
     "आम शब्द का अलग अर्थ हो सकता है: a <b>grave</b> mistake (गंभीर), to <b>table</b> a bill (पेश करना), a <b>spell</b> of rain (दौर)।",
     "आपका याद किया हुआ अर्थ भी विकल्प में हो सकता है। वही चुनिए जो <b>इस</b> वाक्य में बैठे।"])}

<h2>6. जाल वाले विकल्प</h2>
{table(["जाल", "कैसा दिखता है", "जाँच"], [
  ["अति वाले शब्द", "all, never, only, always, completely", "क्या गद्यांश इतना ज़ोर देकर कहता है?"],
  ["वही शब्द, नया अर्थ", "वाक्यांश वही, संबंध बदला हुआ", "पूरा वाक्य फिर पढ़िए"],
  ["सच, पर यहाँ नहीं", "बाहर से पता कोई तथ्य", "क्या यह गद्यांश में है?"],
  ["आधा सही", "'reflective and critical' " + S + ": एक ही शब्द ठीक", "दोनों शब्द सही बैठने चाहिए"],
  ["उल्टा कारण", "परिणाम को कारण बताता है", "पहले क्या हुआ?"]])}

<h2>हल गद्यांश 1</h2>
{box("key", "Passage 1", P1)}
{solve(E1, "hi")}

<h2>हल गद्यांश 2</h2>
{box("key", "Passage 2", P2)}
{solve(E2, "hi")}

<h2>अभ्यास प्रश्न</h2>
{box("key", "Passage 3", P3)}
{practice_mcq(PR, "hi")}

<h2>समय रणनीति</h2>
{ul(["सेक्शन के छोटे प्रश्न पहले कीजिए और गद्यांश अंत में, पर उसके लिए 5 मिनट बचाइए।",
     "किसी एक प्रश्न में एक मिनट से ज़्यादा लगे तो उसे छोड़कर आगे बढ़िए; गद्यांश के बाकी प्रश्न आसान अंक हैं।"])}
"""

CHAPTER = {
  "slug": "reading-comprehension", "subject": "english",
  "title": {"en": "Reading Comprehension — Tricky Notes", "hi": "गद्यांश (Reading Comprehension) — ट्रिकी नोट्स"},
  "sub": {"en": "Question types, order of attack, inference test, tone-word table, trap options and 2 passages with every answer explained",
          "hi": "प्रश्नों के प्रकार, हल करने का क्रम, inference की जाँच, tone के शब्द, जाल वाले विकल्प और 2 पूरे हल गद्यांश"},
  "en": tidy(EN), "hi": tidy(HI), "dense": ("en", "hi"),
  "test": "ssc-cgl-reading-comprehension-questions.html",
  "notes": "reading-comprehension-notes.html", "hub": {"section": "english", "name": "Reading Comprehension", "icon": "📖"},
  "caption": {"en": ["Read the questions first, the options later",
                     "Fact and vocabulary first, title and tone last",
                     "No proof in the passage = wrong option",
                     "Doubt options with all, never, only, always"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "'The shop was full of customers, yet the owner looked at the door every minute.' What can be inferred?", "hi": "'The shop was full of customers, yet the owner looked at the door every minute.' इससे क्या निष्कर्ष निकलता है?"},
     "o": ["The shop had no customers.", "The owner was waiting for someone.", "The door was broken.", "The owner was asleep."], "a": 1, "e": "Looking at the door again and again shows that he expected someone. The other options have no proof."},
    {"q": {"en": "A writer who doubts every claim has a ____ tone.", "hi": "जो लेखक हर दावे पर शक करे, उसका tone होगा:"},
     "o": ["nostalgic", "humorous", "sympathetic", "sceptical"], "a": 3, "e": "Sceptical = doubting. Nostalgic = missing the past."},
    {"q": {"en": "'She gave a cool reply to the offer.' Here 'cool' most nearly means:", "hi": "'She gave a cool reply to the offer.' यहाँ 'cool' का निकटतम अर्थ है:"},
     "o": ["not enthusiastic", "slightly cold in temperature", "very fashionable", "loud"], "a": 0, "e": "A reply has no temperature. Here cool = without interest or warmth."}],
}
