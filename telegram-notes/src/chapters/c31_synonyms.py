from lib import *

S = STAR
ASKED = ["perfidious", "abnegate", "caustic", "deleterious", "callow", "apogee", "nonchalant", "implacable", "propitious", "garrulous", "luminous", "exiguous",
         "haphazard", "eulogy", "cogent", "invective", "ebullient", "trenchant", "condemn", "abhor", "reluctant", "compel", "confine", "hazardous", "solace",
         "brisk", "frigid", "devote", "seldom", "considerable", "juvenile", "vulnerable", "sturdy", "irrevocable", "seize", "deceive", "illuminate", "immense", "praise", "clever", "aroma"]

DIRECT = [("perfidious", "treacherous", "विश्वासघाती"), ("abnegate", "renounce, give up", "त्यागना"), ("caustic", "sarcastic, biting", "तीखा, चुभने वाला"),
          ("deleterious", "harmful", "हानिकारक"), ("callow", "inexperienced", "अनुभवहीन"), ("apogee", "peak, highest point", "चरम बिंदु"),
          ("nonchalant", "carefree, calm", "बेफ़िक्र"), ("implacable", "unyielding", "जिसे मनाया न जा सके"), ("propitious", "favourable", "अनुकूल, शुभ"),
          ("garrulous", "talkative", "बातूनी"), ("luminous", "radiant, bright", "चमकीला"), ("exiguous", "scanty, very small", "बहुत थोड़ा"),
          ("haphazard", "random", "बेतरतीब"), ("eulogy", "tribute, praise", "प्रशंसा, श्रद्धांजलि"), ("cogent", "convincing", "विश्वास दिलाने वाला"),
          ("invective", "tirade, abuse", "निंदा, गाली भरा भाषण"), ("ebullient", "enthusiastic", "उत्साह से भरा"), ("trenchant", "incisive, sharp", "पैना, तीक्ष्ण"),
          ("condemn", "criticise strongly", "निंदा करना"), ("abhor", "hate", "घृणा करना"), ("reluctant", "unwilling", "अनिच्छुक"),
          ("compel", "force", "मजबूर करना"), ("confine", "limit", "सीमित रखना"), ("hazardous", "dangerous", "खतरनाक"),
          ("solace", "comfort", "सांत्वना"), ("brisk", "quick", "तेज़, फुर्तीला"), ("frigid", "icy", "बहुत ठंडा"),
          ("devote", "dedicate", "समर्पित करना"), ("seldom", "rarely", "शायद ही कभी"), ("considerable", "significant, large", "काफ़ी अधिक"),
          ("juvenile", "childish, young", "बचकाना, किशोर"), ("vulnerable", "defenceless", "असुरक्षित"), ("sturdy", "strong", "मज़बूत"),
          ("irrevocable", "final, unchangeable", "जिसे बदला न जा सके"), ("seize", "grab", "झपटकर पकड़ना"), ("deceive", "trick", "धोखा देना")]

ROOTS = [("bene, bon", "good", "अच्छा", "beneficial (helpful), bonus (something extra)", "beneficial (लाभदायक), bonus (अतिरिक्त लाभ)"),
         ("mal", "bad", "बुरा", "malice (wish to harm), malady (illness)", "malice (द्वेष), malady (रोग)"),
         ("loqu, locut", "speak", "बोलना", "eloquent (speaking well), loquacious (talkative)", "eloquent (वाक्पटु), loquacious (बातूनी)"),
         ("luc, lum", "light", "प्रकाश", f"lucid (clear), illuminate {S} (light up, explain)", f"lucid (स्पष्ट), illuminate {S} (प्रकाश डालना)"),
         ("am", "love", "प्रेम", "amicable (friendly), amiable (pleasant)", "amicable (मैत्रीपूर्ण), amiable (मिलनसार)"),
         ("ver", "truth", "सत्य", "veracity (truthfulness), verify (check)", "veracity (सच्चाई), verify (जाँचना)"),
         ("cred", "believe", "विश्वास", "credible (believable), credulous (easily fooled)", "credible (विश्वसनीय), credulous (भोला, जल्दी मान लेने वाला)"),
         ("greg", "group", "समूह", "gregarious (fond of company), segregate (separate)", "gregarious (साथ पसंद करने वाला), segregate (अलग करना)"),
         ("bell, pug", "fight", "लड़ाई", "belligerent (aggressive), pugnacious (quarrelsome)", "belligerent (आक्रामक), pugnacious (झगड़ालू)"),
         ("ten, tain", "hold", "पकड़ना", "tenacious (holding firm), retain (keep)", "tenacious (दृढ़), retain (बनाए रखना)"),
         ("mort", "death", "मृत्यु", "mortal (sure to die), moribund (dying)", "mortal (नश्वर), moribund (मरणासन्न)"),
         ("somn", "sleep", "नींद", "somnolent (sleepy), insomnia (inability to sleep)", "somnolent (उनींदा), insomnia (अनिद्रा)"),
         ("acr, acu", "sharp", "तीखा", "acrid (bitter in smell), acute (sharp, severe)", "acrid (तीखी गंध वाला), acute (तीव्र)"),
         ("sol", "alone", "अकेला", "solitary (lonely), sole (only)", "solitary (एकाकी), sole (एकमात्र)")]

AFFIX = [("-ous", "full of", "से भरा", "perilous (dangerous), laborious (needing hard work)", "perilous (जोखिम भरा), laborious (मेहनत वाला)"),
         ("-less", "without", "के बिना", "ruthless (cruel), fruitless (without result)", "ruthless (निर्दयी), fruitless (निष्फल)"),
         ("-ify, -ise", "to make", "बनाना", "fortify (make strong), modernise (make modern)", "fortify (मज़बूत करना), modernise (आधुनिक बनाना)"),
         ("circum-", "around", "चारों ओर", "circumspect (careful), circumvent (go round)", "circumspect (सतर्क), circumvent (बचकर निकलना)")]

GROUPS = [
 ("brave", "साहसी", "courageous, valiant, gallant, intrepid, dauntless"), ("cowardly", "कायर, डरपोक", "timid, craven, timorous, faint-hearted"),
 ("happy", "प्रसन्न", "cheerful, elated, jubilant, blithe, ecstatic"), ("sad", "उदास", "gloomy, morose, melancholy, despondent"),
 ("angry", "क्रोधित", "furious, irate, enraged, indignant, livid"), ("talking a lot", "बातूनी", f"garrulous {S}, loquacious, voluble, chatty"),
 ("speaking little", "कम बोलने वाला", "reticent, taciturn, reserved, laconic"), ("hard-working", "मेहनती", "diligent, industrious, assiduous, sedulous"),
 ("lazy", "आलसी", "indolent, slothful, sluggish, lethargic"), ("rich", "धनी", "affluent, opulent, prosperous, wealthy"),
 ("poor", "निर्धन", "destitute, indigent, impoverished, needy"), ("praise (verb)", "प्रशंसा करना", f"applaud {S}, extol, laud, commend"),
 ("scold (verb)", "डाँटना", "rebuke, reprimand, admonish, berate, reproach"), ("clever", "चतुर", f"intelligent {S}, shrewd, astute, sharp-witted"),
 ("stubborn", "ज़िद्दी", "obstinate, adamant, headstrong, dogged"), ("cruel", "क्रूर", "ruthless, brutal, merciless, savage"),
 ("kind", "दयालु", "benevolent, compassionate, humane, gracious"), ("very large", "विशाल", f"immense {S}, colossal, enormous, gigantic"),
 ("very small", "अत्यंत छोटा", "minute, diminutive, minuscule, tiny"), ("make less (verb)", "कम करना", "mitigate, alleviate, assuage, abate"),
 ("disaster", "आपदा", "calamity, catastrophe, tragedy, cataclysm"), ("careful", "सावधान", "cautious, wary, circumspect, vigilant"),
]

TONE = [("thrifty", "miserly", "किफ़ायती / कंजूस"), ("famous", "notorious", "प्रसिद्ध / कुख्यात"), ("firm", "pig-headed", "दृढ़ / अड़ियल"), ("childlike", "childish", "बच्चे जैसा भोला / बचकाना"),
        ("curious", "nosy", "जिज्ञासु / ताक-झाँक करने वाला"), ("confident", "arrogant", "आत्मविश्वासी / घमंडी"), (f"aroma {S}", "stench", "सुगंध / दुर्गंध"), ("slender", "scrawny", "छरहरा / मरियल")]

NEAR = [("economical", "saving money", "economic", "of the economy", "किफ़ायती", "आर्थिक"), ("impeccable", "without fault", "imperfect", "with faults", "त्रुटिहीन", "दोषपूर्ण"),
        ("invaluable", "very valuable", "valueless", "worth nothing", "अमूल्य", "बेकार"), ("inflammable", "catches fire easily", "non-flammable", "does not burn", "ज्वलनशील", "जो न जले"),
        ("credulous", "believes too easily", "credible", "can be believed", "जल्दी मान लेने वाला", "विश्वसनीय"), ("precarious", "not safe, uncertain", "precious", "of great value", "अनिश्चित, असुरक्षित", "कीमती"),
        ("luxuriant", "growing thickly", "luxurious", "costly and comfortable", "घना, हरा-भरा", "विलासितापूर्ण")]

SENT = [("a <u>grave</u> mistake", "serious", "गंभीर"), ("a <u>sound</u> sleep", "deep", "गहरी"), ("a <u>novel</u> idea", "new", "नया"), ("a <u>minute</u> crack", "tiny", "सूक्ष्म"),
        ("a <u>fast</u> friend", "firm, loyal", "पक्का"), ("a <u>fine</u> of ₹500", "penalty", "जुर्माना"), ("<u>arrest</u> the decay", "stop", "रोकना"), ("a <u>plain</u> answer", "clear, simple", "स्पष्ट")]

EX = [
 ("Direct meaning", "सीधा अर्थ", "Select the synonym of <b>FRUGAL</b>.", ["generous", "greedy", "thrifty", "careless"],
  "Frugal = using little money or food, so <b>thrifty</b> → <b>(c)</b>. 'Greedy' is also about money, but it means wanting more.",
  "Frugal = कम खर्च करने वाला, यानी <b>thrifty</b> → <b>(c)</b>। 'Greedy' भी पैसे से जुड़ा है, पर उसका अर्थ लालची है।"),
 ("Root", "मूल शब्द (root)", "Select the synonym of <b>MALADY</b>.", ["melody", "illness", "anger", "marriage"],
  "<b>mal</b> = bad; malady = a bad state of health → <b>(b)</b>. 'Melody' only looks alike.",
  "<b>mal</b> = बुरा; malady = रोग → <b>(b)</b>। 'Melody' केवल देखने में मिलता है।"),
 ("Tone", "भाव (tone)", "Select the synonym of <b>OBSTINATE</b>.", ["stubborn", "obedient", "flexible", "polite"],
  "The word is negative. The other three are good qualities → <b>(a)</b>.", "शब्द नकारात्मक है। बाकी तीन अच्छे गुण हैं → <b>(a)</b>।"),
 ("Word in a sentence", "वाक्य में शब्द", "The engineer found a <u>minute</u> crack in the wing. The underlined word means:", ["long", "sudden", "sixty seconds", "tiny"],
  "Here 'minute' describes the crack, so it is an adjective = <b>tiny</b> → <b>(d)</b>.", "यहाँ 'minute' दरार की विशेषता बताता है, इसलिए विशेषण = <b>tiny</b> → <b>(d)</b>।"),
 ("Odd one out among options", "विकल्पों में अलग शब्द", "Select the synonym of <b>TRANQUIL</b>.", ["noisy", "restless", "peaceful", "stormy"],
  "Three options share the idea of disturbance; the one left out is <b>peaceful</b> → <b>(c)</b>.", "तीन विकल्प अशांति बताते हैं; अलग शब्द <b>peaceful</b> है → <b>(c)</b>।"),
 ("Degree of meaning", "अर्थ की तीव्रता", "Select the closest synonym of <b>FURIOUS</b>.", ["annoyed", "enraged", "worried", "upset"],
  "'Annoyed' and 'upset' are too weak. Same strength = <b>enraged</b> → <b>(b)</b>.", "'Annoyed' और 'upset' कमज़ोर शब्द हैं। बराबर तीव्रता वाला = <b>enraged</b> → <b>(b)</b>।"),
 ("Look-alike trap", "मिलती-जुलती वर्तनी का जाल", "Select the synonym of <b>IMPECCABLE</b>.", ["imperfect", "impolite", "impossible", "flawless"],
  "im- (not) + peccable (likely to do wrong) = without fault → <b>(d)</b>. The other three only begin with 'imp'.",
  "im- (नहीं) + peccable (गलती कर सकने वाला) = दोषरहित → <b>(d)</b>। बाकी तीन केवल 'imp' से शुरू होते हैं।"),
 ("Which is NOT a synonym", "कौन-सा समानार्थी नहीं है", "Which word is <b>not</b> a synonym of 'rebuke'?", ["commend", "reprimand", "reproach", "admonish"],
  "Rebuke = scold. 'Commend' means praise → <b>(a)</b>. Read the word 'not' twice.", "Rebuke = डाँटना। 'Commend' का अर्थ प्रशंसा करना है → <b>(a)</b>। 'not' शब्द दो बार पढ़िए।"),
]

PR = [
 ("Select the synonym of <b>DILIGENT</b>.", ["lazy", "hard-working", "hasty", "clever"], 1, "diligent = industrious", "diligent = मेहनती"),
 ("Select the synonym of <b>BENIGN</b>.", ["gentle", "harmful", "boring", "binding"], 0, "bene = good", "bene = अच्छा"),
 ("Select the synonym of <b>VERACITY</b>.", ["speed", "variety", "greed", "truthfulness"], 3, "ver = truth", "ver = सत्य"),
 ("He led a <u>solitary</u> life in the hills.", ["happy", "simple", "lonely", "short"], 2, "sol = alone", "sol = अकेला"),
 ("Select the synonym of <b>MITIGATE</b>.", ["lessen", "increase", "punish", "imitate"], 0, "make less severe", "कम करना"),
 ("Select the synonym of <b>OPULENT</b>.", ["opaque", "open", "wealthy", "poor"], 2, "opulent = rich", "opulent = धनी"),
 ("Her <u>novel</u> design won the prize.", ["printed", "new", "lengthy", "costly"], 1, "adjective: nov = new", "विशेषण: nov = नया"),
 ("Select the synonym of <b>CREDULOUS</b>.", ["credible", "honest", "doubtful", "gullible"], 3, "believes too easily", "जल्दी मान लेने वाला"),
 ("Select the synonym of <b>ADMONISH</b>.", ["scold", "admire", "admit", "praise"], 0, "admonish = warn, scold", "admonish = चेताना, डाँटना"),
 ("The police found <u>ample</u> evidence.", ["weak", "secret", "sufficient", "false"], 2, "ample = more than enough", "ample = पर्याप्त"),
 ("Select the synonym of <b>PRECARIOUS</b>.", ["precious", "insecure", "careful", "previous"], 1, "not safe", "असुरक्षित"),
 ("Select the synonym of <b>LACONIC</b>.", ["brief", "lazy", "lonely", "angry"], 0, "using few words", "कम शब्दों वाला"),
]

EN = f"""
{box("key","Where it comes","<b>SSC CGL Tier 1:</b> 87 questions in 94 shifts (2025 and 2026), about <b>1 per shift</b>. "
 "<b>SSC CHSL Tier 1:</b> 177 questions in 84 shifts (2022–2025), about <b>2 per shift</b>. "
 "You get one word (alone or in a sentence) and choose the option closest in meaning. Target time: <b>10–15 seconds</b>.")}
<p>{S} = asked in a real SSC paper (CGL 2025, MTS 2025 or GD 2026).</p>

<h2>The 4-step method</h2>
{steps(["Say the meaning in your own words <b>before</b> you read the options.",
        "Not sure? Look for a <b>root</b> or prefix you know, then decide the <b>tone</b>: good (+), bad (−) or neutral.",
        "Cross out the options with the opposite tone and the ones that only <b>look</b> like the word.",
        "Between two left, choose the one with the <b>same strength</b> and the same part of speech."])}

<h2>1. Words asked in real papers</h2>
<p>All 36 words below were asked. Learn the word with its answer.</p>
{vocab(["Word", "Synonym"], [(a, b) for a, b, c in DIRECT], 2)}

<h2>2. Roots: one root opens many words</h2>
{svg_root_tree("BENE", "good", [("benefit", "gain"), ("benefactor", "one who helps"), ("benign", "gentle, harmless"), ("benevolent", "kind")])}
{table(["Root", "Meaning", "Words"], [[f"<b>{a}</b>", b, d] for a, b, c, d, e in ROOTS])}
{box("key","Quick check","You meet 'malevolent' for the first time. mal = bad, vol = wish → wishing harm → <b>spiteful</b>.")}

<h2>3. Prefixes and suffixes</h2>
{table(["Part", "Meaning", "Words"], [[f"<b>{a}</b>", b, d] for a, b, c, d, e in AFFIX])}
{box("trap","Trap","'in-' does not always mean 'not'. <b>Invaluable</b> = very valuable. <b>Inflammable</b> = catches fire easily, the same as flammable.")}

<h2>4. Word groups (one meaning, many words)</h2>
{table(["Meaning", "Synonyms"], [[f"<b>{a}</b>", c] for a, b, c in GROUPS])}
{box("trick","Trick","Learn a <b>group</b>, not a single word. If the question gives one member of the group, the answer is another member.")}

<h2>5. The tone trick</h2>
<p>These pairs are close in meaning, but one is a compliment and the other is an insult. They are not exchangeable.</p>
{vocab(["Positive (+)", "Negative (−)"], [(a, b) for a, b, c in TONE], 2, False)}
{box("key","Quick check","'The <u>notorious</u> smuggler was caught.' The word is negative, so 'famous' is wrong and <b>infamous</b> is right.")}

<h2>6. Near-meaning and look-alike traps</h2>
{table(["Word", "Means", "Do not mix with", "Means"], [[f"<b>{a}</b>", b, f"<b>{c}</b>", d] for a, b, c, d, e, f in NEAR])}
{ul(["<b>Strength</b> matters: warm → hot → scorching; surprised → amazed → astounded. Choose the same step.",
     "<b>Part of speech</b> matters: the synonym of a verb is a verb."])}

<h2>7. Word used in a sentence</h2>
{vocab(["In the sentence", "Synonym"], [(a, b) for a, b, c in SENT], 2, False)}
{box("trap","Trap","The commonest meaning of the word is usually among the options. Put your choice in the sentence: 'a <u>grave</u> mistake' is not 'a tomb mistake'.")}

<h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["The antonym is among the options", "Tick 'synonym' in the question before you start"],
  ["An option with the same first letters", "Spelling is not meaning; test it with a root"],
  ["A word that is only connected (doctor – illness)", "Ask: can it replace the word in a sentence?"],
  ["A weaker or stronger word", "Match the strength"]])}

<h2>Solved examples</h2>
{examples(EX, "en")}

<h2>Practice questions</h2>
<p>Choose the synonym of the word in capitals or of the underlined word.</p>
{practice_mcq(PR, "en")}

<h2>Time strategy</h2>
{ul(["10–15 seconds. If you know the word, answer and move on; do not re-check.",
     "If you do not know it, spend 10 seconds on root and tone. If two options are left, take the better one; if all four are open, leave it.",
     "Daily habit: two word groups and four asked words a day finish this chapter in 11 days."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL Tier 1:</b> 94 शिफ्ट (2025 और 2026) में 87 प्रश्न, लगभग <b>हर शिफ्ट में 1</b>। "
 "<b>SSC CHSL Tier 1:</b> 84 शिफ्ट (2022–2025) में 177 प्रश्न, लगभग <b>हर शिफ्ट में 2</b>। "
 "एक शब्द (अकेला या वाक्य में) दिया होता है और सबसे नज़दीकी अर्थ वाला विकल्प चुनना होता है। लक्ष्य समय: <b>10–15 सेकंड</b>।")}
<p>{S} = असली SSC पेपर (CGL 2025, MTS 2025 या GD 2026) में पूछा गया।</p>

<h2>4-चरण विधि</h2>
{steps(["विकल्प पढ़ने से <b>पहले</b> शब्द का अर्थ अपने शब्दों में कहिए।",
        "पक्का नहीं है? जाना-पहचाना <b>root</b> या prefix खोजिए, फिर <b>भाव</b> तय कीजिए: अच्छा (+), बुरा (−) या सामान्य।",
        "उल्टे भाव वाले विकल्प और वे विकल्प काटिए जो केवल <b>देखने में</b> मिलते हैं।",
        "दो बचें तो वह चुनिए जिसकी <b>तीव्रता</b> और शब्द-भेद (noun, verb, adjective) वही हो।"])}

<h2>1. असली पेपरों में पूछे गए शब्द</h2>
<p>नीचे के सभी 36 शब्द पूछे जा चुके हैं। शब्द को उसके उत्तर के साथ याद कीजिए।</p>
{table(["शब्द", "Synonym", "हिंदी अर्थ"], [[f"<b>{a}</b>", b, c] for a, b, c in DIRECT])}

<h2>2. Roots: एक root से कई शब्द</h2>
{svg_root_tree("BENE", "अच्छा", [("benefit", "लाभ"), ("benefactor", "सहायता करने वाला"), ("benign", "सौम्य, हानिरहित"), ("benevolent", "दयालु")])}
{table(["Root", "अर्थ", "शब्द"], [[f"<b>{a}</b>", f"{c} ({b})", e] for a, b, c, d, e in ROOTS])}
{box("key","त्वरित जाँच","'malevolent' पहली बार दिखा। mal = बुरा, vol = इच्छा → बुरा चाहने वाला → <b>spiteful</b>।")}

<h2>3. Prefix और Suffix</h2>
{table(["भाग", "अर्थ", "शब्द"], [[f"<b>{a}</b>", f"{c} ({b})", e] for a, b, c, d, e in AFFIX])}
{box("trap","जाल","'in-' का अर्थ हमेशा 'नहीं' नहीं होता। <b>Invaluable</b> = बहुत कीमती। <b>Inflammable</b> = जल्दी आग पकड़ने वाला, यानी flammable जैसा ही।")}

<h2>4. शब्द-समूह (एक अर्थ, कई शब्द)</h2>
{table(["अर्थ", "Synonyms"], [[f"<b>{b}</b> ({a.replace(chr(32)+chr(40)+'verb'+chr(41), '')})", c] for a, b, c in GROUPS])}
{box("trick","ट्रिक","अकेला शब्द नहीं, पूरा <b>समूह</b> याद कीजिए। प्रश्न में समूह का एक शब्द हो तो उत्तर उसी समूह का दूसरा शब्द होगा।")}

<h2>5. भाव (Tone) की ट्रिक</h2>
<p>इन जोड़ों का अर्थ पास-पास है, पर एक तारीफ़ है और दूसरा बुराई। इन्हें एक-दूसरे की जगह नहीं रख सकते।</p>
{table(["अच्छा भाव (+)", "बुरा भाव (−)", "हिंदी अर्थ"], [[a, b, c] for a, b, c in TONE])}
{box("key","त्वरित जाँच","'The <u>notorious</u> smuggler was caught.' शब्द नकारात्मक है, इसलिए 'famous' गलत और <b>infamous</b> सही।")}

<h2>6. नज़दीकी अर्थ और मिलती वर्तनी के जाल</h2>
{table(["शब्द", "अर्थ", "इससे मत मिलाइए", "अर्थ"], [[f"<b>{a}</b>", e, f"<b>{c}</b>", f] for a, b, c, d, e, f in NEAR])}
{ul(["<b>तीव्रता</b> देखिए: warm → hot → scorching; surprised → amazed → astounded। उसी स्तर का शब्द चुनिए।",
     "<b>शब्द-भेद</b> देखिए: verb का synonym verb ही होगा।"])}

<h2>7. वाक्य में आया शब्द</h2>
{table(["वाक्य में", "Synonym", "हिंदी अर्थ"], [[a, b, c] for a, b, c in SENT])}
{box("trap","जाल","शब्द का सबसे आम अर्थ अक्सर विकल्पों में होता है। चुना शब्द वाक्य में रखकर देखिए: 'a <u>grave</u> mistake' में grave का अर्थ 'कब्र' नहीं, 'गंभीर' है।")}

<h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["विकल्पों में विलोम भी होता है", "शुरू करने से पहले प्रश्न में 'synonym' पर निशान लगाइए"],
  ["शुरू के अक्षर मिलते हैं", "वर्तनी मिलना अर्थ मिलना नहीं है; root से जाँचिए"],
  ["केवल जुड़ा हुआ शब्द (doctor – illness)", "पूछिए: क्या यह वाक्य में उस शब्द की जगह आ सकता है?"],
  ["कमज़ोर या ज़्यादा तेज़ शब्द", "तीव्रता मिलाइए"]])}

<h2>हल उदाहरण</h2>
{examples(EX, "hi")}

<h2>अभ्यास प्रश्न</h2>
<p>बड़े अक्षरों वाले या रेखांकित शब्द का synonym चुनिए।</p>
{practice_mcq(PR, "hi")}

<h2>समय रणनीति</h2>
{ul(["10–15 सेकंड। शब्द आता है तो उत्तर दीजिए और आगे बढ़िए; दोबारा मत जाँचिए।",
     "नहीं आता तो 10 सेकंड root और भाव पर दीजिए। दो विकल्प बचें तो बेहतर वाला चुनिए; चारों खुले हों तो छोड़ दीजिए।",
     "रोज़ की आदत: दो शब्द-समूह और चार पूछे गए शब्द। पूरा अध्याय 11 दिन में हो जाएगा।"])}
"""

CHAPTER = {
  "slug": "synonyms", "subject": "english",
  "title": {"en": "Synonyms — Tricky Notes", "hi": "समानार्थी शब्द (Synonyms) — ट्रिकी नोट्स"},
  "sub": {"en": "36 words asked in real papers, roots, prefixes and suffixes, 22 word groups, the tone trick, near-meaning traps and words used in a sentence",
          "hi": "असली पेपरों में पूछे गए 36 शब्द, roots, prefix और suffix, 22 शब्द-समूह, भाव की ट्रिक, नज़दीकी अर्थ के जाल और वाक्य में आए शब्द"},
  "en": tidy(EN), "hi": tidy(HI), "dense": ("en", "hi"),
  "test": "ssc-cgl-synonyms-questions.html",
  "notes": "synonyms-notes.html", "hub": {"section": "english", "name": "Synonyms", "icon": "🤝"},
  "caption": {"en": ["Say the meaning before you read the options",
                     "BENE = good · MAL = bad · LOQU = speak · VER = truth",
                     "Invaluable = VERY valuable, not useless",
                     "Same tone, same strength, same part of speech"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Select the synonym of AUDACIOUS.", "hi": "AUDACIOUS का समानार्थी चुनिए।"},
     "o": ["audible", "cautious", "bold", "quiet"], "a": 2, "e": "Audacious = daring, bold. 'Audible' (can be heard) only looks alike."},
    {"q": {"en": "'The old clerk gave a CURT reply.' Curt means:", "hi": "'The old clerk gave a CURT reply.' में Curt का अर्थ है:"},
     "o": ["polite", "rudely brief", "very long", "correct"], "a": 1, "e": "Curt = so short that it is rude."},
    {"q": {"en": "Which word is NOT a synonym of 'joyful'?", "hi": "कौन-सा शब्द 'joyful' का समानार्थी नहीं है?"},
     "o": ["elated", "jubilant", "cheerful", "morose"], "a": 3, "e": "Morose = gloomy and bad-tempered. The other three mean happy."}],
}
