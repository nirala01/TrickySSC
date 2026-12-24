from lib import *

S = STAR
ASKED = ["nevertheless", "owing to", "besides", "in case of", "too", "not until", "scarcely had", "in spite of", "whose", "bear", "pear", "break", "brake",
         "allusions", "elude", "altar", "rite", "drought", "shear", "sew", "maze", "plain", "scythe", "night", "lieu", "dint", "lacking", "genius", "brood",
         "absorbed", "acquit", "complain", "appeal against", "at the instance of", "inundate", "heir", "desirous", "deprived", "part", "robbed", "invest", "bent on",
         "resorted", "violation", "bordered on", "arrive at", "take after", "call on", "knock", "body and soul", "each of the datasets", "be signed",
         "bank", "match", "date", "seal", "fair", "current", "stern", "vault", "digest", "compact", "blatant"]

PREP = [("acquit <b>of</b> " + S, "declare not guilty", "बरी करना"), ("appeal <b>against</b> " + S, "ask to change a decision", "के विरुद्ध अपील"),
        ("absorbed <b>in</b> " + S, "fully busy with", "में मग्न"), ("lacking <b>in</b> " + S, "without enough of", "की कमी"),
        ("invest <b>in</b> " + S, "put money into", "में निवेश"), ("heir <b>to</b> " + S, "one who inherits", "का उत्तराधिकारी"),
        ("resort <b>to</b> " + S, "turn to as a last way", "का सहारा लेना"), ("brood <b>over</b> " + S, "keep thinking sadly about", "के बारे में दुखी होकर सोचते रहना"),
        ("complain <b>of</b> pain " + S, "report an illness", "दर्द की शिकायत"), ("desirous <b>of</b> " + S, "wanting", "का इच्छुक"),
        ("deprived <b>of</b> " + S, "not having", "से वंचित"), ("rob someone <b>of</b> " + S, "steal from", "से लूटना"),
        ("part <b>with</b> a thing " + S, "give it away", "वस्तु छोड़ना"), ("inundated <b>with</b> " + S, "flooded with", "की बाढ़ आना"),
        ("a genius <b>for</b> " + S, "natural talent in", "की प्रतिभा"), ("bent <b>on</b> " + S, "determined to", "पर अड़ा हुआ"),
        ("border <b>on</b> " + S, "be almost", "के करीब होना"), ("averse <b>to</b>", "not liking", "के ख़िलाफ़, अनिच्छुक")]

FIXED = [("<b>in lieu of</b> " + S, "instead of", "के बदले"), ("<b>by dint of</b> " + S, "by means of", "के बल पर"),
         ("<b>at the instance of</b> " + S, "at the request of", "के कहने पर"), ("<b>in violation of</b> " + S, "breaking (a rule)", "का उल्लंघन करके"),
         ("<b>body and soul</b> " + S, "with full energy", "तन-मन से"), ("<b>at great cost</b>", "with much expense, effort or loss", "भारी कीमत पर")]

COLL = [("make", "a mistake, a decision, progress, an effort, a promise", "गलती, निर्णय, प्रगति, प्रयास, वादा"),
        ("do", "homework, a favour, business, harm, justice", "गृहकार्य, एहसान, कारोबार, हानि, न्याय"),
        ("take", "a break, a risk, care, part in, an oath", "विराम, जोखिम, ध्यान, भाग, शपथ"),
        ("pay", "attention, a visit, a fine, a price, tribute", "ध्यान, भेंट, जुर्माना, कीमत, श्रद्धांजलि"),
        ("catch", "a cold, fire, a train, someone's eye", "सर्दी, आग, ट्रेन, नज़र"),
        ("commit", "a crime, an error, a sin, a theft", "अपराध, त्रुटि, पाप, चोरी"),
        ("heavy", "rain, traffic, losses, a smoker", "वर्षा, यातायात, नुकसान, धूम्रपान करने वाला"),
        ("strong", "tea, wind, evidence, criticism", "चाय, हवा, सबूत, आलोचना")]

PHR = [("take after " + S, "look or behave like", "किसी पर जाना, जैसा होना"), ("call on " + S, "visit", "मिलने जाना"), ("knock down " + S, "make fall", "गिरा देना"),
       ("arrive at " + S, "reach (a decision)", "(निर्णय पर) पहुँचना"), ("put off", "postpone", "टालना"), ("break out", "start suddenly (war, disease)", "अचानक फैलना"),
       ("break into", "enter by force", "सेंध लगाना"), ("look up to", "respect", "आदर करना"), ("look down on", "think someone is low", "नीचा समझना"),
       ("do away with", "remove, end", "समाप्त करना"), ("bring up", "raise a child", "पालना-पोसना"), ("set up", "start, establish", "स्थापित करना"),
       ("come across", "find by chance", "संयोग से मिलना"), ("keep up with", "stay level with", "साथ चल पाना"), ("give up", "stop doing", "छोड़ देना"), ("turn up", "appear, arrive", "आ पहुँचना")]

PAIRS = [
 ("accept", "to receive", "स्वीकार करना", "except", "leaving out", "को छोड़कर"),
 ("advice", "noun: a suggestion", "सलाह", "advise", "verb: to suggest", "सलाह देना"),
 ("affect", "verb: to influence", "प्रभावित करना", "effect", "noun: a result", "प्रभाव"),
 ("allude", "to refer indirectly", "इशारा करना", "elude " + S, "to escape from", "बच निकलना"),
 ("allusion " + S, "an indirect mention", "संकेत", "illusion", "a false idea", "भ्रम"),
 ("altar " + S, "table for worship", "वेदी", "alter", "to change", "बदलना"),
 ("bare", "without cover", "नंगा, खुला", "bear " + S, "to carry, to suffer", "सहना, उठाना"),
 ("berth", "a sleeping place in a train", "शायिका", "birth", "being born", "जन्म"),
 ("brake " + S, "it stops a vehicle", "ब्रेक", "break " + S, "to smash; a pause", "तोड़ना; विराम"),
 ("canvas", "strong rough cloth", "मोटा कपड़ा", "canvass", "to ask for votes", "वोट माँगना"),
 ("cite", "to quote", "उद्धृत करना", "site", "a place", "स्थल"),
 ("coarse", "rough", "खुरदरा", "course", "a route; a class", "मार्ग; पाठ्यक्रम"),
 ("complement", "to complete", "पूरा करना", "compliment", "praise", "प्रशंसा"),
 ("confidant", "a trusted friend", "विश्वासपात्र", "confident", "sure", "आश्वस्त"),
 ("council", "a governing group", "परिषद", "counsel", "advice; a lawyer", "परामर्श; वकील"),
 ("dairy", "a place for milk", "डेयरी", "diary", "a daily record", "डायरी"),
 ("desert", "dry sandy land", "रेगिस्तान", "dessert", "a sweet dish after a meal", "भोजन के बाद मीठा"),
 ("draught", "a current of cold air", "हवा का झोंका", "drought " + S, "no rain for long", "सूखा"),
 ("elicit", "to draw out", "निकलवाना", "illicit", "illegal", "अवैध"),
 ("eligible", "qualified", "योग्य", "illegible", "impossible to read", "अपठनीय"),
 ("emigrant", "one who leaves a country", "देश छोड़ने वाला", "immigrant", "one who enters a country", "देश में आने वाला"),
 ("ensure", "to make certain", "पक्का करना", "insure", "to cover against loss", "बीमा करना"),
 ("fare", "money for travel", "किराया", "fair " + S, "just; a public event", "उचित; मेला"),
 ("flair", "natural talent", "सहज प्रतिभा", "flare", "a sudden bright flame", "भड़कती लौ"),
 ("formally", "in an official way", "औपचारिक रूप से", "formerly", "in the past", "पहले"),
 ("hoard", "a hidden store", "छिपाकर रखा भंडार", "horde", "a large crowd", "भारी भीड़"),
 ("human", "a person", "मानव", "humane", "kind", "दयालु"),
 ("industrial", "of factories", "औद्योगिक", "industrious", "hard-working", "मेहनती"),
 ("ingenious", "clever, inventive", "सूझबूझ वाला", "ingenuous", "innocent, frank", "भोला, निष्कपट"),
 ("its", "belonging to it", "उसका", "it's", "it is / it has", "यह है / यह … चुका है"),
 ("loose", "not tight", "ढीला", "lose", "to be without; not to win", "खोना, हारना"),
 ("maize", "a grain, corn", "मक्का", "maze " + S, "confusing paths", "भूलभुलैया"),
 ("moral", "about right and wrong", "नैतिक", "morale", "team spirit", "मनोबल"),
 ("pair " + S, "two of a kind", "जोड़ी", "pear", "a fruit", "नाशपाती"),
 ("personal", "private", "निजी", "personnel", "the staff", "कर्मचारी वर्ग"),
 ("plain " + S, "flat land; simple", "मैदान; सादा", "plane", "an aircraft", "विमान"),
 ("practice", "noun (British)", "अभ्यास", "practise", "verb (British)", "अभ्यास करना"),
 ("pray", "to speak to God", "प्रार्थना करना", "prey", "a hunted animal", "शिकार"),
 ("precede", "to come before", "पहले आना", "proceed", "to go on", "आगे बढ़ना"),
 ("principal", "head of a college; main", "प्राचार्य; मुख्य", "principle", "a rule, a belief", "सिद्धांत"),
 ("quiet", "silent", "शांत", "quite", "fairly, completely", "काफ़ी, बिल्कुल"),
 ("rein", "strap to guide a horse", "लगाम", "reign", "the rule of a king", "शासनकाल"),
 ("right", "correct", "सही", "rite " + S, "a religious ceremony", "धार्मिक संस्कार"),
 ("sew " + S, "to join with thread", "सिलना", "sow " + S, "to plant seeds", "बोना"),
 ("shear " + S, "to cut wool", "ऊन काटना", "sheer", "complete; very steep", "निरा; खड़ा"),
 ("stationary", "not moving", "स्थिर", "stationery", "paper, pens", "लेखन सामग्री"),
 ("storey", "a floor of a building", "मंज़िल", "story", "a tale", "कहानी"),
 ("waive", "to give up a claim or fee", "माफ़ करना, छोड़ना", "wave", "to move the hand", "हाथ हिलाना"),
 ("weather", "rain, heat, cold", "मौसम", "whether", "if", "कि क्या"),
 ("yoke", "bar on the necks of oxen", "जुआ", "yolk", "yellow part of an egg", "अंडे की ज़र्दी"),
]

HOMO = [("bank " + S, "a place for money", "the side of a river", "पैसे का बैंक", "नदी का किनारा"), ("match " + S, "a game", "a stick that gives fire", "खेल", "माचिस की तीली"),
        ("date " + S, "a day", "a sweet fruit", "तारीख", "खजूर"), ("seal " + S, "to close tightly; a stamp", "a sea animal", "बंद करना; मुहर", "समुद्री जीव"),
        ("fair " + S, "just; light in colour", "a public event", "उचित; गोरा", "मेला"), ("current " + S, "of the present time", "a flow of water or electricity", "वर्तमान", "धारा"),
        ("stern " + S, "strict", "the back part of a ship", "कठोर", "जहाज़ का पिछला भाग"), ("vault " + S, "a strong room; an arched roof", "a jump using the hands", "तिजोरी; मेहराबी छत", "हाथ टिकाकर छलाँग"),
        ("digest " + S, "to break down food", "a short collection of writing", "पचाना", "सार-संग्रह"), ("compact " + S, "small and closely packed", "an agreement", "छोटा, सघन", "समझौता")]

EX = [
 ("Contrast clue", "विरोध का संकेत", "The old bridge looks weak; ____, it has carried heavy trucks for sixty years.", ["therefore", "however", "similarly", "otherwise"],
  "'Looks weak' and 'has carried heavy trucks' are opposite ideas, so a contrast word is needed → <b>(b)</b>.",
  "'Looks weak' और 'has carried heavy trucks' उल्टे विचार हैं, इसलिए विरोध दिखाने वाला शब्द → <b>(b)</b>।"),
 ("Preposition", "Preposition", "The new clerk is averse ____ working on Sundays.", ["for", "with", "to", "at"],
  "Fixed partner: <b>averse to</b> + noun or -ing → <b>(c)</b>.", "तय जोड़ी: <b>averse to</b> + संज्ञा या -ing → <b>(c)</b>।"),
 ("Collocation", "शब्दों की जोड़ी", "The company had to ____ a heavy price for ignoring safety rules.", ["give", "do", "make", "pay"],
  "The natural pair is <b>pay a price</b> → <b>(d)</b>. The other verbs are not used with 'price' in this sense.",
  "स्वाभाविक जोड़ी <b>pay a price</b> है → <b>(d)</b>। इस अर्थ में 'price' के साथ दूसरी क्रियाएँ नहीं आतीं।"),
 ("Connector pair", "जोड़े वाला connector", "The box was ____ heavy that two men could not lift it.", ["so", "too", "very", "such"],
  "'That' comes later, and an adjective alone takes <b>so … that</b> → <b>(a)</b>. 'Such' needs a noun.",
  "आगे 'that' है और अकेले विशेषण के साथ <b>so … that</b> आता है → <b>(a)</b>। 'Such' को संज्ञा चाहिए।"),
 ("Confusing pair", "मिलते-जुलते शब्द", "The strike did not ____ the price of milk.", ["effect", "affect", "infect", "defect"],
  "A verb meaning 'influence' is needed → <b>affect</b> → <b>(b)</b>. Memory hook: <b>A</b>ffect = <b>A</b>ction, <b>E</b>ffect = <b>E</b>nd result.",
  "'प्रभावित करना' अर्थ वाली क्रिया चाहिए → <b>affect</b> → <b>(b)</b>। याद रखिए: <b>A</b>ffect = <b>A</b>ction, <b>E</b>ffect = <b>E</b>nd result।"),
 ("Phrasal verb", "Phrasal verb", "The meeting was ____ until Monday because the chairman was ill.", ["put on", "put out", "put off", "put up"],
  "Moved to a later day = <b>put off</b> (postponed) → <b>(c)</b>.", "आगे की तारीख पर टालना = <b>put off</b> → <b>(c)</b>।"),
 ("Vocabulary", "शब्द भंडार", "Her lecture was so ____ that half the audience fell asleep.", ["gripping", "brief", "witty", "tedious"],
  "The result (fell asleep) tells you the word is negative: long and boring = <b>tedious</b> → <b>(d)</b>.",
  "परिणाम (सो गए) बताता है कि शब्द नकारात्मक है: उबाऊ = <b>tedious</b> → <b>(d)</b>।"),
 ("Homonym", "Homonym", "In which sentence does 'bark' have the same meaning as in 'The bark of this tree is rough'?",
  ["The dog's bark woke the child.", "Deer often eat the bark of young trees.", "The officer began to bark orders.", "I heard a bark behind the gate."],
  "Here 'bark' = the outer cover of a tree → <b>(b)</b>. In the others it is a sound or a shout.",
  "यहाँ 'bark' = पेड़ की छाल → <b>(b)</b>। बाकी में यह आवाज़ या चिल्लाना है।"),
]

PR = [
 ("Not until the nurse arrived ____ the child stop crying.", ["had", "did", "was", "has"], 1, "not until … did + V1", "not until … did + V1"),
 ("The scholarship is for students ____ parents earn less than ₹3 lakh a year.", ["who", "whom", "which", "whose"], 3, "possession → whose", "संबंध → whose"),
 ("The thief was charged ____ stealing a motorcycle.", ["with", "of", "for", "by"], 0, "charge with (but accuse of)", "charge with (पर accuse of)"),
 ("His uncle gave him a useful piece of ____.", ["advise", "advices", "advice", "advised"], 2, "noun, no plural", "संज्ञा, बहुवचन नहीं"),
 ("The minister will ____ the foundation stone of the hospital on Friday.", ["lay", "lie", "keep", "do"], 0, "lay a foundation stone", "lay a foundation stone"),
 ("The college ____ will not give up a ____ he has followed all his life.", ["principle, principal", "principal, principle", "principal, principal", "principle, principle"], 1, "head = principal; belief = principle", "प्रमुख = principal; सिद्धांत = principle"),
 ("Measles has broken ____ in three villages.", ["up", "in", "down", "out"], 3, "break out = start suddenly", "break out = अचानक फैलना"),
 ("____ he was the richest man in town, he travelled by bus.", ["Because", "Unless", "Although", "Since"], 2, "contrast", "विरोध"),
 ("The club decided to ____ the late fee for students.", ["wave", "waive", "weave", "wade"], 1, "give up a fee = waive", "शुल्क छोड़ना = waive"),
 ("The evidence against him was so ____ that the judge set him free.", ["weak", "strong", "clear", "solid"], 0, "set free → weak evidence", "छोड़ दिया → कमज़ोर सबूत"),
 ("In which sentence does 'address' mean 'speak to'?", ["Write your address on the form.", "Her address changed last year.", "The parcel has the wrong address.", "The colonel will address the cadets at noon."], 3, "verb = speak to", "क्रिया = संबोधित करना"),
]

EN = f"""
{box("key","Where it comes","<b>SSC CGL Tier 1:</b> 169 fill-in-the-blank questions and 86 homonym questions in 94 shifts (2025 and 2026), about <b>2 + 1 per shift</b>. "
 "<b>SSC CHSL Tier 1:</b> 96 + 59 questions in 84 shifts (2022–2025), about <b>1 + 1 per shift</b>. "
 "One word is missing, or you match the meaning of a homonym. Target time: <b>15–25 seconds</b>.")}
<p>{S} = tested in a real SSC paper (CGL 2025, MTS 2025 or GD 2026).</p>

<h2>The 4-step method</h2>
{steps(["Read the sentence to the end. The clue is often <b>after</b> the blank.",
        "Decide the <b>job</b> of the blank: noun, verb, adjective, preposition or connector?",
        "Think of your own word first, or at least its <b>tone</b> (good or bad).",
        "Match it with the options and read the sentence once with your choice."])}

<h2>1. Clue words</h2>
{table(["Clue in the sentence", "The blank must be"], [
  ["but, although, yet, however, despite, unlike", "<b>opposite</b> in tone to the other part"],
  ["and, also, moreover, a comma list", "<b>same</b> in tone as its neighbours"],
  ["so, therefore, because, that is why", "a <b>cause or a result</b> that fits"],
  ["so ___ that …, too ___ to …", "decided by the <b>result</b> at the end"],
  ["a definition after a comma or a colon", "the word that has <b>that meaning</b>"]])}
{box("key","Quick check","'Although he was tired, he looked ____.' → 'although' asks for the opposite of tired → <b>fresh</b>.")}
{box("trap","Trap","A word can fit the grammar and still spoil the meaning. Test the <b>sense</b> of the whole sentence, not only the words next to the blank.")}

<h2>2. Words that go together (collocations)</h2>
{table(["Word", "Goes with"], [[f"<b>{a}</b>", b] for a, b, c in COLL])}
{box("key","Quick check","You <b>make</b> a promise but <b>do</b> a favour. You <b>take</b> a risk but <b>pay</b> a fine.")}

<h2>3. Connectors</h2>
{table(["Use", "Words", "Followed by"], [
  ["Contrast", f"although, though, while / <b>despite, in spite of</b> {S} / however, nevertheless {S}", "clause / noun or -ing / new sentence"],
  ["Reason", f"because, since, as / <b>because of, owing to</b> {S}", "clause / noun"],
  ["Addition", f"moreover, furthermore / <b>besides</b> {S}, in addition to", "new sentence / noun or -ing"],
  ["Condition", f"if, unless, provided / <b>in case of</b> {S}", "clause / noun"]])}
{ul([f"Pairs: <b>so … that</b>, <b>such a … that</b>, <b>too … to</b> {S}, <b>scarcely … when</b> {S}, <b>not until … did</b> {S}, <b>rather … than</b>, <b>the same … as</b>."])}
{box("trap","Trap","'Despite' never takes 'of', and never a clause: ✗ despite <i>of</i> the rain, ✗ despite <i>it rained</i>. ✓ despite the rain / although it rained.")}

<h2>4. Prepositions</h2>
{vocab(["Phrase", "Meaning"], [(a, b) for a, b, c in PREP], 2, False)}
{vocab(["Fixed phrase", "Meaning"], [(a, b) for a, b, c in FIXED], 2, False)}
{box("trap","Same word, two prepositions","agree <b>with</b> a person, <b>to</b> a proposal · die <b>of</b> a disease, <b>from</b> a wound · made <b>of</b> wood (still visible), <b>from</b> milk (changed) · part <b>from</b> a friend, <b>with</b> a thing · charge <b>with</b>, accuse <b>of</b>.")}

<h2>5. Phrasal verbs</h2>
{vocab(["Phrasal verb", "Meaning"], [(a, b) for a, b, c in PHR], 2)}

<h2>6. Grammar blanks</h2>
{ul([f"<b>Each of / one of</b> + plural noun + <b>singular</b> verb {S}: Each of the roads <b>is</b> closed.",
     f"<b>whose</b> = of whom, of which {S}. <b>who</b> does the action, <b>whom</b> receives it.",
     f"<b>It is important / necessary / vital that</b> + subject + <b>V1</b> {S}: It is vital that he <b>be</b> told.",
     "After a preposition the verb takes <b>-ing</b>: He left without <b>paying</b>."])}

<h2>7. Confusing pairs (learn both words together)</h2>
{table(["Word", "Meaning", "Word", "Meaning"], [[f"<b>{p[0]}</b>", p[1], f"<b>{p[3]}</b>", p[4]] for p in PAIRS])}
{box("trick","Memory hooks","station<b>e</b>ry = <b>e</b>nvelopes · princip<b>al</b> = your p<b>al</b> · compl<b>e</b>ment = compl<b>e</b>te · de<b>ss</b>ert = <b>s</b>weet <b>s</b>tuff · advi<b>c</b>e, practi<b>c</b>e = noun; advi<b>s</b>e, practi<b>s</b>e = verb (in A–Z order <b>c</b> comes before <b>s</b>, and noun before verb).")}

<h2>8. One word, two meanings (homonyms)</h2>
{table(["Word", "Meaning 1", "Meaning 2"], [[f"<b>{h[0]}</b>", h[1], h[2]] for h in HOMO])}
{ul(["First say the meaning in your own words. Then look for the option with that meaning.",
     "Read the question twice: it may ask for the <b>same</b> meaning or for a <b>different</b> meaning."])}

<h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["Stopping at the first option that fits", "Read all four; only one fits the sense"],
  ["Translating word for word", "Learn the English pair: 'married to'"],
  ["Right word, wrong form (advise / advice)", "Check the job of the blank: noun or verb"],
  ["Missing hardly, unless or without", "Underline it; it turns the meaning round"]])}

<h2>Solved examples</h2>
{examples(EX, "en")}

<h2>Practice questions</h2>
{practice_mcq(PR, "en")}

<h2>Time strategy</h2>
{ul(["Preposition and pair questions: 10–15 seconds. You know it or you do not, so do not sit on it.",
     "Vocabulary blanks: use the tone. It usually removes two options even if you do not know every word."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL Tier 1:</b> 94 शिफ्ट (2025 और 2026) में रिक्त स्थान के 169 और homonym के 86 प्रश्न, लगभग <b>हर शिफ्ट में 2 + 1</b>। "
 "<b>SSC CHSL Tier 1:</b> 84 शिफ्ट (2022–2025) में 96 + 59 प्रश्न, लगभग <b>हर शिफ्ट में 1 + 1</b>। "
 "एक शब्द गायब होता है, या homonym का अर्थ मिलाना होता है। लक्ष्य समय: <b>15–25 सेकंड</b>।")}
<p>{S} = असली SSC पेपर (CGL 2025, MTS 2025 या GD 2026) में पूछा गया।</p>

<h2>4-चरण विधि</h2>
{steps(["वाक्य अंत तक पढ़िए। संकेत अक्सर रिक्त स्थान के <b>बाद</b> होता है।",
        "तय कीजिए कि रिक्त स्थान का <b>काम</b> क्या है: संज्ञा, क्रिया, विशेषण, preposition या connector?",
        "पहले अपना शब्द सोचिए, या कम से कम उसका <b>भाव</b> (अच्छा या बुरा)।",
        "विकल्पों से मिलाइए और चुना शब्द रखकर वाक्य एक बार पढ़िए।"])}

<h2>1. संकेत शब्द</h2>
{table(["वाक्य में संकेत", "रिक्त स्थान कैसा होगा"], [
  ["but, although, yet, however, despite, unlike", "दूसरे भाग से <b>उल्टे</b> भाव का"],
  ["and, also, moreover, अल्पविराम वाली सूची", "आसपास के शब्दों जैसे <b>समान</b> भाव का"],
  ["so, therefore, because, that is why", "मेल खाता <b>कारण या परिणाम</b>"],
  ["so ___ that …, too ___ to …", "अंत में दिए <b>परिणाम</b> से तय"],
  ["अल्पविराम या कोलन के बाद परिभाषा", "वही शब्द जिसका <b>यह अर्थ</b> है"]])}
{box("key","त्वरित जाँच","'Although he was tired, he looked ____.' → 'although' को tired का उल्टा चाहिए → <b>fresh</b>।")}
{box("trap","जाल","कोई शब्द व्याकरण में ठीक बैठकर भी अर्थ बिगाड़ सकता है। केवल पास के शब्द नहीं, पूरे वाक्य का <b>अर्थ</b> जाँचिए।")}

<h2>2. साथ आने वाले शब्द (Collocations)</h2>
{table(["शब्द", "साथ में", "हिंदी अर्थ"], [[f"<b>{a}</b>", b, c] for a, b, c in COLL])}
{box("key","त्वरित जाँच","promise के साथ <b>make</b>, पर favour के साथ <b>do</b>। risk के साथ <b>take</b>, पर fine के साथ <b>pay</b>।")}

<h2>3. Connectors (जोड़ने वाले शब्द)</h2>
{table(["प्रयोग", "शब्द", "इनके बाद"], [
  ["विरोध", f"although, though, while / <b>despite, in spite of</b> {S} / however, nevertheless {S}", "उपवाक्य / संज्ञा या -ing / नया वाक्य"],
  ["कारण", f"because, since, as / <b>because of, owing to</b> {S}", "उपवाक्य / संज्ञा"],
  ["जोड़ना", f"moreover, furthermore / <b>besides</b> {S}, in addition to", "नया वाक्य / संज्ञा या -ing"],
  ["शर्त", f"if, unless, provided / <b>in case of</b> {S}", "उपवाक्य / संज्ञा"]])}
{ul([f"जोड़े: <b>so … that</b>, <b>such a … that</b>, <b>too … to</b> {S}, <b>scarcely … when</b> {S}, <b>not until … did</b> {S}, <b>rather … than</b>, <b>the same … as</b>।"])}
{box("trap","जाल","'Despite' के बाद न 'of' आता है, न उपवाक्य: ✗ despite <i>of</i> the rain, ✗ despite <i>it rained</i>। ✓ despite the rain / although it rained।")}

<h2>4. Prepositions</h2>
{vocab(["वाक्यांश", "अर्थ"], [(a, c) for a, b, c in PREP], 2, False)}
{vocab(["तय वाक्यांश", "अर्थ"], [(a, c) for a, b, c in FIXED], 2, False)}
{box("trap","एक शब्द, दो prepositions","agree <b>with</b> व्यक्ति, <b>to</b> प्रस्ताव · die <b>of</b> बीमारी, <b>from</b> घाव · made <b>of</b> wood (लकड़ी दिखती है), <b>from</b> milk (रूप बदल गया) · part <b>from</b> मित्र, <b>with</b> वस्तु · charge <b>with</b>, accuse <b>of</b>।")}

<h2>5. Phrasal verbs</h2>
{vocab(["Phrasal verb", "अर्थ"], [(a, c) for a, b, c in PHR], 2)}

<h2>6. व्याकरण वाले रिक्त स्थान</h2>
{ul([f"<b>Each of / one of</b> + बहुवचन संज्ञा + <b>एकवचन</b> क्रिया {S}: Each of the roads <b>is</b> closed.",
     f"<b>whose</b> = जिसका, जिसकी {S}। <b>who</b> काम करता है, <b>whom</b> पर काम होता है।",
     f"<b>It is important / necessary / vital that</b> + कर्ता + <b>V1</b> {S}: It is vital that he <b>be</b> told.",
     "Preposition के बाद क्रिया में <b>-ing</b>: He left without <b>paying</b>."])}

<h2>7. मिलते-जुलते शब्द (दोनों शब्द साथ याद कीजिए)</h2>
{table(["शब्द", "अर्थ", "शब्द", "अर्थ"], [[f"<b>{p[0]}</b>", p[2], f"<b>{p[3]}</b>", p[5]] for p in PAIRS])}
{box("trick","याद रखने का तरीका","station<b>e</b>ry = <b>e</b>nvelopes · princip<b>al</b> = your p<b>al</b> · compl<b>e</b>ment = compl<b>e</b>te · de<b>ss</b>ert = <b>s</b>weet <b>s</b>tuff · advi<b>c</b>e, practi<b>c</b>e = संज्ञा (noun); advi<b>s</b>e, practi<b>s</b>e = क्रिया (verb) — A–Z क्रम में <b>c</b>, <b>s</b> से पहले और noun, verb से पहले।")}

<h2>8. एक शब्द, दो अर्थ (Homonyms)</h2>
{table(["शब्द", "अर्थ 1", "अर्थ 2"], [[f"<b>{h[0]}</b>", f"{h[3]} ({h[1]})", f"{h[4]} ({h[2]})"] for h in HOMO])}
{ul(["पहले दिए गए वाक्य में शब्द का अर्थ अपने शब्दों में कहिए। फिर उसी अर्थ वाला विकल्प खोजिए।",
     "प्रश्न दो बार पढ़िए: <b>समान</b> अर्थ पूछा है या <b>अलग</b> अर्थ।"])}

<h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["पहला ठीक लगने वाला विकल्प चुन लेना", "चारों पढ़िए; अर्थ में एक ही ठीक बैठता है"],
  ["हिंदी अनुवाद से चुनना", "अंग्रेज़ी की जोड़ी याद कीजिए: 'married to'"],
  ["सही शब्द का गलत रूप (advise / advice)", "रिक्त स्थान का काम देखिए: संज्ञा या क्रिया"],
  ["hardly, unless, without छूट जाना", "रेखांकित कीजिए; यह अर्थ उल्टा कर देता है"]])}

<h2>हल उदाहरण</h2>
{examples(EX, "hi")}

<h2>अभ्यास प्रश्न</h2>
{practice_mcq(PR, "hi")}

<h2>समय रणनीति</h2>
{ul(["Preposition और जोड़ी वाले प्रश्न: 10–15 सेकंड। आता है तो तुरंत, नहीं आता तो रुकिए मत।",
     "शब्द भंडार वाले प्रश्न: भाव देखिए। हर शब्द न आता हो तब भी दो विकल्प हट जाते हैं।"])}
"""

CHAPTER = {
  "slug": "fill-in-the-blanks", "subject": "english",
  "title": {"en": "Fill in the Blanks — Tricky Notes", "hi": "रिक्त स्थान (Fill in the Blanks) — ट्रिकी नोट्स"},
  "sub": {"en": "Clue words, connectors, collocations, prepositions, phrasal verbs, 50 confusing pairs and homonyms, with traps, solved examples and practice",
          "hi": "संकेत शब्द, connectors, collocations, prepositions, phrasal verbs, 50 मिलते-जुलते शब्द-जोड़े और homonyms, जाल, हल उदाहरण और अभ्यास के साथ"},
  "en": tidy(EN), "hi": tidy(HI), "dense": ("en", "hi"),
  "test": "ssc-cgl-fill-in-the-blanks-questions.html",
  "notes": "fill-in-the-blanks-notes.html", "hub": {"section": "english", "name": "Fill in the Blanks", "icon": "🧩"},
  "caption": {"en": ["Read to the end: the clue is often after the blank",
                     "Affect = action · Effect = end result",
                     "Despite + noun, although + clause",
                     "PrinciPAL is a person, principLE is a ruLE"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Fill in the blank: The bus remained ____ for an hour in the traffic jam.", "hi": "रिक्त स्थान भरिए: The bus remained ____ for an hour in the traffic jam."},
     "o": ["stationery", "stationary", "station", "stationer"], "a": 1, "e": "Stationary = not moving. Stationery = paper, pens and envelopes."},
    {"q": {"en": "Fill in the blank: The new traffic rule will come ____ force on 1 April.", "hi": "रिक्त स्थान भरिए: The new traffic rule will come ____ force on 1 April."},
     "o": ["into", "at", "on", "for"], "a": 0, "e": "Fixed phrase: come into force = begin to apply."},
    {"q": {"en": "Fill in the blank: Young players look ____ to her as a model of courage.", "hi": "रिक्त स्थान भरिए: Young players look ____ to her as a model of courage."},
     "o": ["down", "after", "over", "up"], "a": 3, "e": "Look up to = respect. Look down on = think someone is low."}],
}
