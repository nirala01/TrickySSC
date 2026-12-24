from lib import *

S = STAR
ASKED = ["fratricide", "filicide", "plutocracy", "aristocracy", "monarchy", "agoraphobia", "glossophobia", "aerophobia", "mysophobia", "entomologist", "ornithologist",
         "palaeontologist", "anthropologist", "philology", "orology", "graphologist", "kleptomania", "omnipotent", "censure", "ascetic", "abeyance", "cartographer",
         "glutton", "paradox", "encomium", "arson", "dissident", "ennui", "amnesty", "illegible", "antediluvian", "stoic", "charlatan", "pacifist", "heresy", "cacophony",
         "pedant", "abscond", "eulogy", "polyglot", "cynic", "cannibal", "eccentric", "amateur", "junta", "pauper", "notorious", "montage", "homonym", "calligraphy",
         "pseudonym", "jockey", "taxidermy", "anagram", "hedonist", "anarchist", "botanist", "raconteur", "doppelganger", "ostracism", "blasphemy", "ambiguous", "neologism",
         "pantheist", "bohemian", "lexicographer", "circumlocution", "nonagenarian", "mercenary", "clique", "zenith", "cosmopolitan", "dilettante", "precursor", "gazebo",
         "incorrigible", "nocturnal", "garrulous", "ambidextrous", "spectator", "uxorious", "fugitive", "satirist", "bilingual", "gullible", "decathlon"]
_A = set(ASKED)

CIDE = [("homicide", "of a person", "मानव हत्या"), ("fratricide", "of one's brother", "भाई की हत्या"), ("sororicide", "of one's sister", "बहन की हत्या"),
        ("patricide", "of one's father", "पिता की हत्या"), ("matricide", "of one's mother", "माता की हत्या"), ("filicide", "of one's own child", "अपनी संतान की हत्या"),
        ("regicide", "of a king", "राजा की हत्या"), ("genocide", "of a whole race or people", "पूरी जाति का संहार"), ("infanticide", "of a baby", "शिशु हत्या"), ("uxoricide", "of one's wife", "पत्नी की हत्या")]
CRACY = [("democracy", "by the people", "जनता का शासन"), ("autocracy", "by one person with full power", "एक व्यक्ति का निरंकुश शासन"), ("aristocracy", "by nobles", "कुलीनों का शासन"),
         ("plutocracy", "by the rich", "धनिकों का शासन"), ("theocracy", "by priests, in God's name", "धर्मगुरुओं का शासन"), ("bureaucracy", "by officials", "अधिकारियों का शासन"),
         ("monarchy", "by a king or queen", "राजतंत्र"), ("oligarchy", "by a small group", "थोड़े लोगों का शासन"), ("anarchy", "no government, disorder", "अराजकता"), ("junta", "by army officers who seized power", "सत्ता हथियाने वाले सैनिक अधिकारी")]
PHOBIA = [("acrophobia", "heights", "ऊँचाई का डर"), ("aerophobia", "flying", "उड़ान का डर"), ("agoraphobia", "open or crowded places", "खुली या भीड़ वाली जगह का डर"), ("claustrophobia", "closed, narrow places", "बंद, सँकरी जगह का डर"),
          ("glossophobia", "public speaking", "मंच पर बोलने का डर"), ("hydrophobia", "water", "पानी का डर"), ("mysophobia", "dirt and germs", "गंदगी और कीटाणु का डर"), ("nyctophobia", "darkness", "अँधेरे का डर"),
          ("pyrophobia", "fire", "आग का डर"), ("xenophobia", "strangers, foreigners", "विदेशियों का डर या घृणा")]
LOGY = [("anthropology", "human beings and societies", "मानव विज्ञान"), ("entomologist", "insects", "कीट विज्ञानी"), ("ornithologist", "birds", "पक्षी विज्ञानी"), ("palaeontologist", "fossils", "जीवाश्म विज्ञानी"),
        ("philology", "language in old texts", "भाषा का ऐतिहासिक अध्ययन"), ("orology", "mountains", "पर्वतों का अध्ययन"), ("graphologist", "handwriting", "लिखावट विशेषज्ञ"), ("ichthyology", "fishes", "मछलियों का अध्ययन"),
        ("etymology", "origin of words", "शब्दों की उत्पत्ति"), ("cardiology", "the heart", "हृदय विज्ञान"), ("seismology", "earthquakes", "भूकंप विज्ञान"), ("dermatology", "the skin", "त्वचा विज्ञान")]
MISC = [("kleptomania", "a strong urge to steal", "चोरी की सनक"), ("pyromania", "a strong urge to start fires", "आग लगाने की सनक"), ("bibliomania", "a craze for collecting books", "किताबें जुटाने की सनक"), ("megalomania", "a craze for power", "सत्ता की सनक"),
        ("philanthropist", "one who loves and helps mankind", "परोपकारी"), ("bibliophile", "a lover of books", "पुस्तक प्रेमी"), ("philatelist", "a stamp collector", "डाक टिकट संग्रहकर्ता"), ("philogynist", "one who likes women", "स्त्रियों का प्रशंसक"),
        ("omnipotent", "all-powerful", "सर्वशक्तिमान"), ("omnipresent", "present everywhere", "सर्वव्यापी"), ("omniscient", "knowing everything", "सर्वज्ञ"), ("omnivorous", "eating plants and meat", "सर्वाहारी")]
PEOPLE = [("ascetic", "lives a simple life without comforts", "तपस्वी"), ("hedonist", "lives for pleasure", "सुखवादी"), ("stoic", "bears pain without complaint", "सुख-दुख में अविचल"), ("cynic", "thinks all people are selfish", "सबको स्वार्थी मानने वाला"),
          ("pacifist", "is against war", "शांतिवादी"), ("anarchist", "wants no government", "अराजकतावादी"), ("dissident", "opposes official policy", "विरोधी, असहमत"), ("mercenary", "fights only for money", "भाड़े का सैनिक"),
          ("charlatan", "pretends to have skill", "ढोंगी, नीम-हकीम"), ("dilettante", "takes only a shallow interest", "सतही शौक रखने वाला"), ("amateur", "does it for love, not money", "शौकिया, गैर-पेशेवर"), ("pedant", "shows off rules and learning", "किताबी ज्ञान दिखाने वाला"),
          ("polyglot", "speaks many languages", "बहुभाषी"), ("bilingual", "speaks two languages", "द्विभाषी"), ("raconteur", "tells stories well", "अच्छा किस्सागो"), ("satirist", "mocks faults in writing", "व्यंग्यकार"),
          ("cartographer", "makes maps", "नक्शा बनाने वाला"), ("lexicographer", "makes dictionaries", "कोशकार"), ("botanist", "studies plants", "वनस्पति विज्ञानी"), ("jockey", "rides in horse races", "घुड़दौड़ का सवार"),
          ("glutton", "eats too much", "पेटू"), ("cannibal", "eats human flesh", "नरभक्षी"), ("pauper", "is very poor", "कंगाल"), ("fugitive", "runs from the law", "भगोड़ा"),
          ("nonagenarian", "is 90 to 99 years old", "90–99 वर्ष का व्यक्ति"), ("spectator", "watches a show or match", "दर्शक"), ("eccentric", "behaves in an odd way", "सनकी, अजीब"), ("cosmopolitan", "feels at home in any country", "विश्व नागरिक"), ("pantheist", "sees God in all nature", "प्रकृति में ईश्वर देखने वाला"), ("doppelganger", "looks exactly like another", "हमशक्ल")]
PLACES = [("aviary", "birds", "पक्षीशाला"), ("apiary", "bees", "मधुमक्खी पालन स्थान"), ("aquarium", "fish", "मछलीघर"), ("kennel", "dogs", "कुत्ताघर"),
          ("granary", "grain", "अन्न भंडार"), ("orchard", "fruit trees", "फलों का बाग"), ("arsenal", "weapons", "शस्त्रागार"), ("archives", "old public records", "अभिलेखागार"),
          ("mint", "making of coins", "टकसाल"), ("tannery", "leather making", "चमड़ा कारखाना"), ("hangar", "aeroplanes", "विमान शाला"), ("gazebo", "a garden shelter with a view", "बगीचे का मंडप")]
DEATH = [("morgue", "dead bodies are kept until identified", "मुर्दाघर"), ("cemetery", "the dead are buried", "कब्रिस्तान"), ("crematorium", "the dead are burnt", "श्मशान"),
         ("elegy", "a sad poem for the dead", "शोकगीत"), ("epitaph", "words on a tombstone", "समाधि लेख"), ("obituary", "a death notice in a newspaper", "मृत्यु समाचार"),
         ("autopsy", "examination of a dead body", "शव परीक्षण"), ("posthumous", "happening after one's death", "मरणोपरांत"), ("taxidermy", "stuffing dead animals to look alive", "मृत जानवरों को भरकर सजाने की कला"), ("mortuary", "bodies wait here for the funeral", "शवगृह")]
COLL = [("pack", "wolves, hounds", "भेड़ियों का झुंड"), ("flock", "sheep, birds", "भेड़ों, पक्षियों का झुंड"), ("herd", "cattle, elephants", "मवेशियों का झुंड"), ("pride", "lions", "शेरों का झुंड"),
        ("shoal", "fish", "मछलियों का झुंड"), ("swarm", "bees, insects", "मधुमक्खियों का झुंड"), ("fleet", "ships, vehicles", "जहाज़ों का बेड़ा"), ("constellation", "stars", "तारामंडल"),
        ("anthology", "poems, stories", "कविताओं, कहानियों का संकलन"), ("clique", "a small closed group of friends", "गुट, मंडली")]
WORDS = sorted([("abscond", "run away secretly to avoid arrest", "फ़रार होना"), ("abeyance", "a state of being stopped for a time", "स्थगन"), ("ambiguous", "having more than one meaning", "अनेकार्थी, अस्पष्ट"), ("amnesty", "a general pardon by the state", "आम माफ़ी"),
         ("anagram", "a word made by rearranging letters", "वर्ण बदलकर बना शब्द"), ("antediluvian", "very old, from before the Flood", "बहुत पुराना"), ("arson", "the crime of setting fire to property", "आगज़नी"), ("blasphemy", "insulting God", "ईश-निंदा"),
         ("cacophony", "harsh, unpleasant sounds", "कर्कश शोर"), ("calligraphy", "beautiful handwriting", "सुलेख"), ("circumlocution", "using too many words", "घुमा-फिराकर कहना"), ("decathlon", "an athletic contest of ten events", "दस खेलों की प्रतियोगिता"),
         ("encomium", "a speech of high praise", "गुणगान"), ("ennui", "tired boredom", "ऊब"), ("heresy", "a belief against the accepted religion", "धर्म-विरोधी मत"), ("homonym", "same sound or spelling, other meaning", "समरूप भिन्नार्थक शब्द"),
         ("illegible", "that cannot be read", "जो पढ़ा न जा सके"), ("incorrigible", "that cannot be corrected", "जो सुधर न सके"), ("neologism", "a newly made word", "नया गढ़ा शब्द"), ("nocturnal", "active at night", "रात में सक्रिय"),
         ("ostracism", "shutting out from a group", "सामाजिक बहिष्कार"), ("paradox", "a true statement that seems false", "विरोधाभास"), ("pseudonym", "a false name used by a writer", "छद्म नाम"), ("zenith", "the highest point", "शिखर, चरम"), ("ambidextrous", "able to use both hands equally well", "दोनों हाथों से कुशल"), ("bohemian", "free and unconventional in lifestyle", "रूढ़ि से मुक्त"),
         ("censure", "strong official criticism", "कड़ी निंदा"), ("eulogy", "a speech praising one who has died", "श्रद्धांजलि भाषण"), ("garrulous", "talking too much", "बातूनी"), ("gullible", "easily cheated", "भोला"),
         ("montage", "film shots joined to tell a story", "जोड़े गए दृश्यों की शृंखला"), ("notorious", "famous for something bad", "कुख्यात"), ("precursor", "one that comes before another", "पूर्वगामी"), ("uxorious", "too fond of one's wife", "पत्नी-भक्त")])

PAIRS = [("autobiography", "biography", "one's own life story, written by oneself", "a life story written by another", "आत्मकथा", "जीवनी"),
         ("aquatic", "amphibian", "living in water", "living on land and in water", "जलीय", "उभयचर"),
         ("illegible", "eligible", "cannot be read", "fit to be chosen", "अपठनीय", "योग्य"),
         ("emigrant", "immigrant", "leaves a country", "comes into a country", "देश छोड़ने वाला", "देश में आने वाला"),
                 ("misogynist", "misogamist", "hates women", "hates marriage", "स्त्री-द्वेषी", "विवाह से घृणा करने वाला"),
         ("atheist", "agnostic", "says there is no God", "says we cannot know", "नास्तिक", "अज्ञेयवादी"),
         ("optimist", "optician", "sees the bright side", "makes or sells spectacles", "आशावादी", "चश्मा बनाने वाला"),
         ("veteran", "veterinarian", "has long experience", "an animal doctor", "अनुभवी", "पशु चिकित्सक")]
TOTAL = sum(map(len, (CIDE, CRACY, PHOBIA, LOGY, MISC, PEOPLE, PLACES, DEATH, COLL, WORDS)))

def vt(rows, lang, h=None, ask=None):
    ask = _A if ask is None else ask
    head = ["Word", h or "Meaning"] if lang == "en" else ["शब्द", h or "अर्थ"]
    return vocab(head, [(w + (f" {S}" if w in ask else ""), me if lang == "en" else mh) for w, me, mh in rows], pairs=2)

EX = [
 ("Use the root", "Root से हल", "A person who studies the <b>origin of words</b>.", ["entomologist", "etymologist", "ornithologist", "ichthyologist"],
  "etym- = true meaning of a word → <b>(b)</b>. Trap: an <b>entomologist</b> studies insects.", "etym- = शब्द का मूल अर्थ → <b>(b)</b>। जाल: <b>entomologist</b> कीट पढ़ता है।"),
 ("Full meaning, not half", "पूरा अर्थ मिलाइए", "Government by a <b>small group</b> of people.", ["oligarchy", "democracy", "monarchy", "theocracy"],
  "olig- = few → <b>(a)</b>. A monarchy is rule by one.", "olig- = थोड़े → <b>(a)</b>। Monarchy एक का शासन है।"),
 ("Fear words", "डर वाले शब्द", "An abnormal fear of <b>closed, narrow</b> places.", ["agoraphobia", "acrophobia", "xenophobia", "claustrophobia"],
  "claustr- = closed → <b>(d)</b>. Agoraphobia is almost the opposite: open or crowded places.", "claustr- = बंद → <b>(d)</b>। Agoraphobia लगभग उल्टा है: खुली या भीड़ वाली जगह।"),
 ("Two words differ by one idea", "एक बात का अंतर", "The words written on a <b>tombstone</b>.", ["elegy", "epitaph", "obituary", "autopsy"],
  "All four are about death. Elegy = poem, obituary = newspaper notice, autopsy = examination, <b>epitaph</b> = on the tomb → <b>(b)</b>.",
  "चारों मृत्यु से जुड़े हैं। Elegy = कविता, obituary = अखबार की सूचना, autopsy = जाँच, <b>epitaph</b> = समाधि पर → <b>(b)</b>।"),
 ("One root, four endings", "एक root, चार अंत", "Present <b>everywhere</b> at the same time.", ["omnipotent", "omnivorous", "omnipresent", "omniscient"],
  "omni = all. potent = power, vorous = eating, scient = knowing, <b>present</b> = present → <b>(c)</b>.", "omni = सब। potent = शक्ति, vorous = खाना, scient = जानना, <b>present</b> = उपस्थित → <b>(c)</b>।"),
 ("In a sentence", "वाक्य में", "His novel was published <u>after his death</u>.", ["posthumously", "anonymously", "simultaneously", "prematurely"],
  "post = after → <b>(a)</b>. Anonymously = without a name.", "post = बाद → <b>(a)</b>। Anonymously = बिना नाम के।"),
]
PR = [
 ("The killing of one's own father:", ["regicide", "patricide", "matricide", "genocide"], 1, "patr- = father", "patr- = पिता"),
 ("A place where bees are kept:", ["aviary", "kennel", "granary", "apiary"], 3, "apis = bee; aviary is for birds", "apis = मधुमक्खी; aviary पक्षियों के लिए"),
 ("One who believes that there is no God:", ["atheist", "agnostic", "pantheist", "heretic"], 0, "a- (not) + the (God)", "a- (नहीं) + the (ईश्वर)"),
 ("A collection of poems by different writers:", ["autobiography", "chronicle", "anthology", "epitaph"], 2, "collection of poems or stories", "कविताओं या कहानियों का संकलन"),
 ("One who helps mankind, usually with money:", ["philatelist", "philanthropist", "misanthrope", "bibliophile"], 1, "phil = love, anthrop = man", "phil = प्रेम, anthrop = मानव"),
 ("Government by priests:", ["plutocracy", "bureaucracy", "aristocracy", "theocracy"], 3, "theo = God", "theo = ईश्वर"),
 ("A person who comes to live permanently in a foreign country:", ["immigrant", "tourist", "fugitive", "ambassador"], 0, "im- = into", "im- = अंदर"),
 ("The scientific study of earthquakes:", ["geology", "meteorology", "seismology", "orology"], 2, "seism = shaking", "seism = कंपन"),
 ("A strong, uncontrollable urge to set things on fire:", ["pyrophobia", "pyromania", "kleptomania", "arson"], 1, "mania = urge; arson is the crime", "mania = सनक; arson अपराध है"),
 ("One who looks at the bright side of things:", ["optician", "stoic", "pessimist", "optimist"], 3, "optimist = hopeful", "optimist = आशावादी"),
]

ROOT_HEAD = {"en": ["Root", "Meaning", "Examples"], "hi": ["Root", "अर्थ", "उदाहरण"]}
ROOTS = [("bio", "life", "जीवन", "biography, biology"), ("graph", "write", "लिखना", "calligraphy, autograph"), ("theo", "God", "ईश्वर", "theocracy, atheist"),
         ("anthrop", "human", "मानव", "philanthropist, misanthrope"), ("miso", "hate", "घृणा", "misogynist, misogamist"), ("poly / mono", "many / one", "अनेक / एक", "polyglot, monologue"),
         ("in-, il-, ir-", "not", "नहीं", "incurable, illegible, irreparable"), ("post / ante", "after / before", "बाद / पहले", "posthumous, antenatal")]

def fig(lang):
    b = [("omnipotent", "power"), ("omnipresent", "present"), ("omniscient", "knowing"), ("omnivorous", "eating")]
    if lang == "hi":
        b = [("omnipotent", "शक्ति"), ("omnipresent", "उपस्थित"), ("omniscient", "ज्ञान"), ("omnivorous", "खाना")]
    return svg_root_tree("omni", "all" if lang == "en" else "सब", b)

EN = f"""
{box("key","Where it comes","<b>SSC CGL Tier 1:</b> 130 questions in 94 shifts (2025 and 2026), <b>1–2 per shift</b>. <b>SSC CHSL Tier 1:</b> 110 questions in 84 shifts (2022–2025), <b>1–2 per shift</b>. "
 "A group of words is given and you choose the one word for it. Sometimes the group is underlined in a sentence. Target time: <b>10–15 seconds</b>.")}
<p>{S} = asked in a real SSC paper (CGL 2025, MTS 2025 or GD 2026). The tables hold <b>{TOTAL} words</b>.</p>

<h2>The 4-step method</h2>
{steps(["Find the <b>key word</b> in the group: fear of <u>heights</u>, study of <u>birds</u>, killing of a <u>king</u>.",
        "Decide what is asked: a <b>person</b> (-ist, -er), a <b>subject</b> (-logy), a <b>place</b> or a <b>quality</b>.",
        "Match the root in the options: phobia = fear, cide = killing, cracy = rule.",
        "Check the <b>whole</b> meaning, because a half-match is often among the options."])}

<h2>1. Roots that open most words</h2>
{fig("en")}
{table(ROOT_HEAD["en"], [[f"<b>{r}</b>", e, x] for r, e, h, x in ROOTS])}

<h2>2. -cide: killing</h2>
{vt(CIDE, "en", "Killing …")}

<h2>3. -cracy, -archy: rule and government</h2>
{vt(CRACY, "en", "Rule …")}
{box("key","Quick check","Rule by the rich? pluto = wealth → <b>plutocracy</b>. Rule by nobles → <b>aristocracy</b>. The two are often given together.")}

<h2>4. -phobia: fear</h2>
{vt(PHOBIA, "en", "Fear of …")}

<h2>5. -logy: study, -logist: one who studies</h2>
{vt(LOGY, "en", "About", _A | {"anthropology"})}
{box("trap","-logy or -logist?","'The study of birds' = ornitho<b>logy</b>. 'One who studies birds' = ornitho<b>logist</b>. Both may be in the options.")}

<h2>6. -mania, phil-, omni-</h2>
{vt(MISC, "en")}

<h2>7. People: one who …</h2>
{vt(PEOPLE, "en", "One who …")}

<h2>8. Places: a place for …</h2>
{vt(PLACES, "en", "Place for …")}

<h2>9. Collections: a group of …</h2>
{vt(COLL, "en", "Group of …")}

<h2>10. Death and the dead</h2>
{vt(DEATH, "en")}

<h2>11. Acts, ideas and qualities</h2>
{vt(WORDS, "en")}

<h2>12. Look-alike pairs</h2>
{table(["Word", "Meaning", "Do not mix with", "Meaning"], [[f"<b>{a}</b>", ma, f"<b>{b}</b>", mb] for a, b, ma, mb, ha, hb in PAIRS])}

<h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["Half meaning (theist for 'does not believe')", "Match every word of the group"],
  ["Same root, other ending (-logy / -logist)", "Ask: person or subject?"],
  ["Same topic, other thing (elegy / epitaph)", "Ask: poem, notice or stone?"],
  ["Opposite word (optimist / pessimist)", "Check the tone"]])}

<h2>Solved examples</h2>
{examples(EX, "en")}

<h2>Practice questions</h2>
<p>Choose one word for the group of words.</p>
{practice_mcq(PR, "en")}

<h2>Time strategy</h2>
{ul(["Roots first: they open words that you have never seen before.",
     "Learn the tables in sections 7 and 11 first, 7 words a day. Every word there is starred."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL Tier 1:</b> 94 शिफ्ट (2025 और 2026) में 130 प्रश्न, <b>हर शिफ्ट में 1–2</b>। <b>SSC CHSL Tier 1:</b> 84 शिफ्ट (2022–2025) में 110 प्रश्न, <b>हर शिफ्ट में 1–2</b>। "
 "शब्दों का समूह देकर उसके लिए एक शब्द पूछते हैं। कभी-कभी यह समूह वाक्य में रेखांकित होता है। लक्ष्य समय: <b>10–15 सेकंड</b>।")}
<p>{S} = असली SSC पेपर (CGL 2025, MTS 2025 या GD 2026) में पूछा गया। तालिकाओं में <b>{TOTAL} शब्द</b> हैं।</p>

<h2>4-चरण विधि</h2>
{steps(["समूह का <b>मुख्य शब्द</b> खोजिए: fear of <u>heights</u>, study of <u>birds</u>, killing of a <u>king</u>।",
        "देखिए क्या पूछा है: <b>व्यक्ति</b> (-ist, -er), <b>विषय</b> (-logy), <b>स्थान</b> या <b>गुण</b>।",
        "विकल्पों में root मिलाइए: phobia = डर, cide = हत्या, cracy = शासन।",
        "<b>पूरा</b> अर्थ जाँचिए, क्योंकि आधा सही विकल्प अक्सर दिया होता है।"])}

<h2>1. ज़्यादातर शब्द खोलने वाले roots</h2>
{fig("hi")}
{table(ROOT_HEAD["hi"], [[f"<b>{r}</b>", h, x] for r, e, h, x in ROOTS])}

<h2>2. -cide: हत्या</h2>
{vt(CIDE, "hi")}

<h2>3. -cracy, -archy: शासन</h2>
{vt(CRACY, "hi")}
{box("key","त्वरित जाँच","धनिकों का शासन? pluto = धन → <b>plutocracy</b>। कुलीनों का शासन → <b>aristocracy</b>। दोनों अक्सर साथ दिए जाते हैं।")}

<h2>4. -phobia: डर</h2>
{vt(PHOBIA, "hi")}

<h2>5. -logy: अध्ययन, -logist: अध्ययन करने वाला</h2>
{vt(LOGY, "hi", None, _A | {"anthropology"})}
{box("trap","-logy या -logist?","'The study of birds' = ornitho<b>logy</b> (विषय)। 'One who studies birds' = ornitho<b>logist</b> (व्यक्ति)। दोनों विकल्पों में हो सकते हैं।")}

<h2>6. -mania, phil-, omni-</h2>
{vt(MISC, "hi")}

<h2>7. व्यक्ति (People)</h2>
{vt(PEOPLE, "hi")}

<h2>8. स्थान (Places)</h2>
{vt(PLACES, "hi")}

<h2>9. समूह (Collections)</h2>
{vt(COLL, "hi")}

<h2>10. मृत्यु से जुड़े शब्द (Death)</h2>
{vt(DEATH, "hi")}

<h2>11. कार्य, विचार और गुण</h2>
{vt(WORDS, "hi")}

<h2>12. मिलते-जुलते शब्द</h2>
{table(["शब्द", "अर्थ", "इससे न मिलाएँ", "अर्थ"], [[f"<b>{a}</b>", ha, f"<b>{b}</b>", hb] for a, b, ma, mb, ha, hb in PAIRS])}

<h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["आधा अर्थ ('does not believe' के लिए theist)", "समूह का हर शब्द मिलाइए"],
  ["वही root, अलग अंत (-logy / -logist)", "पूछिए: व्यक्ति या विषय?"],
  ["वही विषय, अलग चीज़ (elegy / epitaph)", "पूछिए: कविता, सूचना या पत्थर?"],
  ["उल्टा शब्द (optimist / pessimist)", "भाव (tone) जाँचिए"]])}

<h2>हल उदाहरण</h2>
{examples(EX, "hi")}

<h2>अभ्यास प्रश्न</h2>
<p>शब्दों के समूह के लिए एक शब्द चुनिए।</p>
{practice_mcq(PR, "hi")}

<h2>समय रणनीति</h2>
{ul(["पहले roots: इनसे वे शब्द भी खुल जाते हैं जो आपने पहले कभी नहीं देखे।",
     "पहले भाग 7 और 11 की तालिकाएँ याद कीजिए, रोज़ 7 शब्द। वहाँ का हर शब्द तारांकित है।"])}
"""

CHAPTER = {
  "slug": "one-word-substitution", "subject": "english",
  "title": {"en": "One Word Substitution — Tricky Notes", "hi": "एक शब्द (One Word Substitution) — ट्रिकी नोट्स"},
  "sub": {"en": f"{TOTAL} words grouped by root and theme: -cide, -cracy, -phobia, -logy, people, places, death, look-alike pairs",
          "hi": f"Root और विषय के अनुसार {TOTAL} शब्द: -cide, -cracy, -phobia, -logy, व्यक्ति, स्थान, मृत्यु, मिलते-जुलते शब्द"},
  "en": tidy(EN), "hi": tidy(HI), "dense": ("en", "hi"),
  "test": "ssc-cgl-one-word-substitution-questions.html",
  "notes": "one-word-substitution-notes.html", "hub": {"section": "english", "name": "One Word Substitution", "icon": "🎯"},
  "caption": {"en": ["-cide = killing, -cracy = rule, -phobia = fear, -logy = study",
                     "Person or subject? -logist or -logy",
                     "Apiary = bees, aviary = birds",
                     "Epitaph is on the tomb, elegy is a poem"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "One word for 'an abnormal fear of heights':", "hi": "'An abnormal fear of heights' के लिए एक शब्द:"},
     "o": ["Hydrophobia", "Acrophobia", "Claustrophobia", "Nyctophobia"], "a": 1, "e": "acro = height. Hydro = water, claustr = closed place, nyct = night."},
    {"q": {"en": "One word for 'one who collects postage stamps':", "hi": "'One who collects postage stamps' के लिए एक शब्द:"},
     "o": ["Philanthropist", "Numismatist", "Philatelist", "Bibliophile"], "a": 2, "e": "Philatelist = stamps. Numismatist = coins, bibliophile = books."},
    {"q": {"en": "One word for 'that cannot be corrected or reformed':", "hi": "'That cannot be corrected or reformed' के लिए एक शब्द:"},
     "o": ["Incorrigible", "Illegible", "Inaudible", "Invincible"], "a": 0, "e": "Incorrigible = beyond correction. Illegible = unreadable, inaudible = cannot be heard, invincible = cannot be defeated."}],
}
