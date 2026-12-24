from lib import *

S = STAR
ASKED = ["skin of one's teeth", "tooth and nail", "under another's|under the thumb", "toe the line", "finger in every pie", "tug at the heartstrings", "safe pair of hands", "drag their feet",
         "fingers burnt", "toes curl", "let sleeping dogs lie", "dog's breakfast", "dog eat dog", "pig in a poke", "pearls before swine", "bull by the horns",
         "run with the hare", "weasel asleep", "fly in the ointment", "albatross", "viper in the bosom", "crow flies", "whale of a time", "white feather", "in the red",
         "blue streak", "humble pie", "pinch of salt", "salt of the earth", "top banana", "your oyster", "dangle a carrot", "stinking fish", "chew the cud", "dime a dozen",
         "king’s ransom", "palm with silver", "bang for one’s buck", "well heeled", "penny drops", "heaven and earth", "asleep at the switch", "two strings", "steal a march",
         "laurels", "throw in the towel", "in the works", "walk the talk", "tick all the boxes", "square peg", "bite at a time", "turn the corner", "fit the bill", "a cut above",
         "bury the hatchet", "blow hot and cold", "cold water on", "make no bones", "gall and wormwood", "high dudgeon", "vent one's spleen", "one's own horn", "down a peg",
         "nineteen to the dozen", "first stone", "turn over a new leaf", "hobson's choice", "coals to newcastle", "fiddle while rome burns", "mad as a hatter",
         "hamlet without the prince", "hold a candle to", "hat into the ring", "keep at bay", "damp squib", "flash in the pan", "water under the bridge", "under the weather",
         "drop of a hat", "under the wire", "whole nine yards", "weather the storm", "vicious circle", "spade a spade", "waiting in the wings", "moon"]
ASKED = [a.split("|")[-1] for a in ASKED]

BODY = [
 ("by the skin of one's teeth", 1, "by a very small margin", "बाल-बाल", "teeth have no skin: nothing to spare", "दाँत पर चमड़ी होती ही नहीं"),
 ("tooth and nail", 1, "with full force", "पूरी ताकत से", "animals fight with both", "जानवर दोनों से लड़ते हैं"),
 ("under someone's thumb", 1, "fully controlled by someone", "किसी के पूरे वश में", "pressed down by a thumb", "अँगूठे के नीचे दबा"),
 ("toe the line", 1, "obey the rules", "नियम का पालन करना", "a runner's toe at the start line", "धावक का पंजा रेखा पर"),
 ("have a finger in every pie", 1, "be involved in many things", "हर काम में शामिल होना", "one hand, many dishes", "एक हाथ, कई पकवान"),
 ("tug at the heartstrings", 1, "cause strong feelings of love or pity", "भावुक कर देना", "tug = pull", "tug = खींचना"),
 ("a safe pair of hands", 1, "a person you can rely on", "भरोसेमंद व्यक्ति", "a fielder who drops no catch", "कैच न छोड़ने वाला"),
 ("drag one's feet", 1, "delay on purpose", "जानबूझकर देर करना", "slow, heavy steps", "घिसटते कदम"),
 ("burn one's fingers", 1, "suffer from a risky act", "जोखिम से नुकसान उठाना", "you touched the fire", "आग को छू लिया"),
 ("make one's toes curl", 1, "cause great embarrassment", "बहुत शर्मिंदा करना", "the body shrinks with shame", "शर्म से सिकुड़ना"),
 ("turn a blind eye", 0, "ignore on purpose", "अनदेखी करना", "can see, will not see", "देखकर भी न देखना"),
 ("get cold feet", 0, "lose courage", "हिम्मत हारना", "feet too cold to move", "पैर जम गए"),
 ("pull someone's leg", 0, "joke with someone", "मज़ाक करना", "it is play, not a fight", "यह खेल है, लड़ाई नहीं"),
 ("see eye to eye", 0, "agree fully", "पूरी तरह सहमत होना", "both look the same way", "दोनों की नज़र एक"),
 ("give the cold shoulder", 0, "be unfriendly, ignore", "रूखा व्यवहार करना", "you turn away from him", "मुँह फेर लेना"),
]
ANIMAL = [
 ("let sleeping dogs lie", 1, "do not disturb a calm matter", "शांत मामला न छेड़ना", "a woken dog bites", "जागा कुत्ता काटेगा"),
 ("a dog's breakfast", 1, "a complete mess", "भारी गड़बड़", "food thrown about", "बिखरा हुआ खाना"),
 ("dog eat dog", 1, "cruel competition", "निर्दयी होड़", "even its own kind", "अपनों को भी न छोड़ना"),
 ("a pig in a poke", 1, "something bought unseen", "बिना देखे खरीदी चीज़", "poke = bag", "poke = थैला"),
 ("cast pearls before swine", 1, "give good things to one who cannot value them", "अयोग्य को कीमती चीज़ देना", "swine = pigs", "swine = सूअर"),
 ("take the bull by the horns", 1, "face a problem boldly", "समस्या का डटकर सामना", "hold the dangerous end", "सींग से पकड़ना"),
 ("run with the hare and hunt with the hounds", 1, "support both sides", "दोनों पक्षों से मिले रहना", "hare and hounds are enemies", "दोनों आपस में दुश्मन"),
 ("a fly in the ointment", 1, "a small thing that spoils something good", "मज़ा बिगाड़ने वाली छोटी बात", "one fly, whole jar wasted", "एक मक्खी, पूरा मरहम बेकार"),
 ("an albatross around one's neck", 1, "a lasting burden", "गले पड़ा बोझ", "a huge bird hung on you", "गले में बड़ा पक्षी"),
 ("a viper in the bosom", 1, "one who betrays a helper", "आस्तीन का साँप", "viper = snake", "viper = साँप"),
 ("as the crow flies", 1, "in a straight line", "सीधी दूरी में", "a crow needs no road", "कौए को सड़क नहीं चाहिए"),
 ("have a whale of a time", 1, "enjoy very much", "खूब मज़े करना", "whale = huge fun", "whale = बहुत बड़ा मज़ा"),
 ("catch a weasel asleep", 1, "catch a very alert person off guard", "चौकन्ने व्यक्ति को असावधान पकड़ना", "a weasel is always watchful", "weasel हमेशा चौकन्ना"),
 ("a wild goose chase", 0, "a useless search", "बेकार की खोज", "the goose flies away", "हंस उड़ जाता है"),
 ("the lion's share", 0, "the largest part", "सबसे बड़ा हिस्सा", "the king eats first", "राजा पहले खाता है"),
 ("smell a rat", 0, "suspect something wrong", "दाल में काला लगना", "you smell it before you see it", "दिखने से पहले गंध"),
 ("let the cat out of the bag", 0, "reveal a secret", "राज़ खोल देना", "a cat out will not go back", "निकली बिल्ली वापस नहीं जाती"),
]
COLOUR = [
 ("show the white feather", 1, "act like a coward", "कायरता दिखाना", "white tail feather = a poor fighting cock", "सफ़ेद पंख वाला मुर्गा = कमज़ोर लड़ाकू"),
 ("in the red", 1, "in debt, making a loss", "घाटे या कर्ज़ में", "losses are written in red ink", "घाटा लाल स्याही से"),
 ("talk a blue streak", 1, "talk fast and non-stop", "तेज़ और लगातार बोलना", "streak = lightning", "streak = बिजली की लकीर"),
 ("a white elephant", 0, "costly but of no use", "महँगी पर बेकार चीज़", "it eats a lot, does no work", "खाए बहुत, काम न करे"),
 ("once in a blue moon", 0, "very rarely", "बहुत ही कम, शायद ही कभी", "a blue moon is rare", "नीला चाँद दुर्लभ है"),
 ("red tape", 0, "too many official rules", "लालफ़ीताशाही", "files tied with red tape", "लाल फ़ीते से बँधी फ़ाइलें"),
 ("a red-letter day", 0, "a very important, happy day", "यादगार दिन", "holidays are red on calendars", "छुट्टी कैलेंडर में लाल"),
 ("the black sheep", 0, "a member who brings shame", "कुल का कलंक", "one black in a white flock", "सफ़ेद झुंड में एक काली"),
 ("green with envy", 0, "very jealous", "ईर्ष्या से भरा", "envy makes one look ill", "जलन से रंग बदलना"),
 ("out of the blue", 0, "suddenly, unexpectedly", "अचानक", "blue = clear sky, no warning", "साफ़ आसमान से बिजली"),
]
FOOD = [
 ("eat humble pie", 1, "admit you were wrong", "गलती मानकर झुकना", "humble = not proud", "humble = विनम्र"),
 ("with a pinch of salt", 1, "with some doubt", "पूरा भरोसा न करके", "salt helps you swallow it", "नमक से गले उतरे"),
 ("the salt of the earth", 1, "a very good, honest person", "नेक, ईमानदार व्यक्ति", "salt was precious", "नमक कीमती था"),
 ("the top banana", 1, "the most important person", "सबसे बड़ा व्यक्ति, मुखिया", "first in the bunch", "गुच्छे में सबसे ऊपर"),
 ("the world is your oyster", 1, "you have many chances", "अवसर ही अवसर", "open it, find a pearl", "खोलो और मोती पाओ"),
 ("dangle a carrot", 1, "tempt with a reward", "लालच देना", "a carrot before a donkey", "गधे के आगे गाजर"),
 ("cry stinking fish", 1, "speak badly of your own work", "अपनी ही चीज़ की बुराई", "a seller who shouts 'bad fish'", "अपनी मछली को सड़ी कहना"),
 ("chew the cud", 1, "think deeply", "गहराई से सोचना", "a cow chews slowly", "गाय की तरह धीरे चबाना"),
 ("a piece of cake", 0, "very easy", "बहुत आसान काम", "eating cake is easy", "केक खाना आसान"),
 ("spill the beans", 0, "tell a secret", "भेद खोलना", "beans out of the jar", "डिब्बे से दाने बिखरे"),
 ("sour grapes", 0, "saying you never wanted what you could not get", "अंगूर खट्टे हैं", "the fox and the grapes", "लोमड़ी और अंगूर"),
 ("a hot potato", 0, "a matter no one wants to handle", "विवादित मुद्दा", "too hot to hold", "हाथ जले तो छोड़ दो"),
]
MONEY = [
 ("a dime a dozen", 1, "very common, of little value", "बहुत आम और सस्ता", "dime = a small US coin", "dime = छोटा सिक्का"),
 ("a king's ransom", 1, "a very large sum", "बहुत बड़ी रकम", "the price to free a king", "राजा को छुड़ाने की कीमत"),
 ("cross someone's palm with silver", 1, "pay or bribe", "पैसे या रिश्वत देना", "silver on the palm", "हथेली पर चाँदी"),
 ("more bang for your buck", 1, "more value for money", "पैसे का ज़्यादा फ़ायदा", "buck = dollar", "buck = डॉलर"),
 ("well heeled", 1, "rich", "धनी", "good heels on the shoes", "जूतों की अच्छी एड़ी"),
 ("the penny drops", 1, "you understand at last", "आखिर बात समझ में आना", "the coin falls, the machine starts", "सिक्का गिरा, मशीन चली"),
 ("make ends meet", 0, "earn just enough to live", "मुश्किल से गुज़ारा करना", "income reaches expenses", "आय खर्च तक पहुँचे"),
 ("pay through the nose", 0, "pay too much", "बहुत ज़्यादा दाम देना", "it hurts to pay", "देते हुए दर्द"),
 ("cost an arm and a leg", 0, "be very expensive", "बहुत महँगा होना", "you lose two limbs", "दो अंग कीमत में गए"),
 ("tighten one's belt", 0, "spend less", "खर्च घटाना", "less food, tighter belt", "कम खाना, कसी पेटी"),
]
WORK = [
 ("move heaven and earth", 1, "try everything possible", "एड़ी-चोटी का ज़ोर लगाना", "the biggest things to move", "सबसे बड़ी चीज़ें हिलाना"),
 ("have two strings to one's bow", 1, "have a second skill or plan", "दूसरा उपाय या हुनर होना", "one breaks, use the other", "एक टूटे तो दूसरा"),
 ("steal a march on", 1, "get ahead secretly by acting first", "चुपके से पहले कदम उठाकर आगे निकलना", "an army that marches at night", "रात में आगे बढ़ी सेना"),
 ("win one's laurels", 1, "earn honour", "सम्मान पाना", "laurel = winner's crown", "laurel = विजेता का ताज"),
 ("throw in the towel", 1, "give up", "हार मान लेना", "a boxer's trainer stops the fight", "बॉक्सर का कोच तौलिया फेंके"),
 ("throw a spanner in the works", 1, "spoil a plan", "काम में अड़ंगा डालना", "a tool dropped into a machine", "मशीन में गिरा औज़ार"),
 ("asleep at the switch", 1, "not alert on duty", "ड्यूटी में लापरवाह", "a sleeping railway switchman", "सोया हुआ रेल कर्मचारी"),
 ("walk the talk", 1, "do what you say", "कही बात करके दिखाना", "feet follow the tongue", "ज़ुबान के पीछे कदम"),
 ("tick all the boxes", 1, "meet every need", "हर शर्त पूरी करना", "a full checklist", "पूरी सूची पर निशान"),
 ("a square peg in a round hole", 1, "a person in an unsuitable job", "काम के लिए अनुपयुक्त व्यक्ति", "it will never fit", "कभी फ़िट नहीं होगा"),
 ("turn the corner", 1, "begin to improve", "हालत सुधरने लगना", "the bad road is behind you", "खराब रास्ता पीछे छूटा"),
 ("fit the bill", 1, "be exactly what is needed", "ज़रूरत के बिल्कुल अनुकूल", "the right name on the poster", "पोस्टर पर सही नाम"),
 ("burn the midnight oil", 0, "work or study late", "देर रात तक काम करना", "old lamps used oil", "पुराने दीये तेल से जलते थे"),
 ("cut corners", 0, "do a job in the quickest or cheapest way", "जल्दी या सस्ते में काम निपटाना", "a short way across the corner", "कोना काटकर छोटा रास्ता"),
 ("call it a day", 0, "stop working", "काम बंद करना", "the day is over", "दिन पूरा हुआ"),
 ("learn the ropes", 0, "learn how to do a job", "काम के गुर सीखना", "a new sailor learns ropes", "नया नाविक रस्सी सीखे"),
]
TALK = [
 ("bury the hatchet", 1, "end a quarrel", "झगड़ा खत्म करना", "hatchet = small axe", "hatchet = कुल्हाड़ी"),
 ("blow hot and cold", 1, "keep changing your mind", "बार-बार मन बदलना", "one mouth, two winds", "एक मुँह, दो हवा"),
 ("throw cold water on", 1, "discourage", "उत्साह ठंडा करना", "the fire goes out", "आग बुझ गई"),
 ("make no bones about", 1, "say openly and honestly", "साफ़-साफ़ कहना", "soup with no bones: no trouble", "बिना हड्डी का सूप"),
 ("gall and wormwood", 1, "deep bitterness", "गहरी कड़वाहट", "both taste very bitter", "दोनों बहुत कड़वे"),
 ("in high dudgeon", 1, "angry and offended", "बहुत नाराज़", "dudgeon = anger", "dudgeon = क्रोध"),
 ("vent one's spleen", 1, "let out anger", "भड़ास निकालना", "spleen = old seat of anger", "spleen = क्रोध की जगह"),
 ("take someone down a peg or two", 1, "make a proud person humble", "घमंड तोड़ना", "a flag lowered by pegs", "झंडा नीचे करना"),
 ("cast the first stone", 1, "be the first to blame", "सबसे पहले दोष देना", "a story from the Bible", "बाइबिल की कथा"),
 ("turn over a new leaf", 1, "change for the better", "नई अच्छी शुरुआत", "leaf = page", "leaf = पन्ना"),
 ("call a spade a spade", 1, "speak plainly", "खरी बात कहना", "no fancy name for it", "सीधा नाम लेना"),
 ("beat about the bush", 0, "avoid the main point", "घुमा-फिराकर बात करना", "never entering the bush", "झाड़ी के चारों ओर घूमना"),
 ("read between the lines", 0, "find the hidden meaning", "छिपा अर्थ समझना", "the message is not printed", "जो छपा नहीं, वह पढ़ना"),
]
STORY = [
 ("Hobson's choice", 1, "no real choice at all", "नाम का विकल्प", "Hobson: 'this horse or none'", "यही घोड़ा लो या कुछ नहीं"),
 ("carry coals to Newcastle", 1, "take a thing where there is plenty", "उल्टे बाँस बरेली को", "Newcastle had coal mines", "वहाँ कोयले की खानें थीं"),
 ("fiddle while Rome burns", 1, "waste time in a crisis", "संकट में मौज करना", "the story of Emperor Nero", "सम्राट नीरो की कथा"),
 ("mad as a hatter", 1, "completely crazy", "पूरी तरह पागल", "hat makers used mercury", "टोपी वाले पारा लगाते थे"),
 ("Hamlet without the Prince", 1, "an event without its main person", "बिना दूल्हे की बारात", "Hamlet IS the prince", "Hamlet ही राजकुमार है"),
 ("not fit to hold a candle to", 1, "far below in quality", "किसी के सामने कुछ नहीं", "not even good as a helper", "सहायक लायक भी नहीं"),
 ("throw one's hat into the ring", 1, "enter a contest", "मुकाबले में उतरना", "ring = boxing ring", "ring = अखाड़ा"),
 ("a damp squib", 1, "a great disappointment", "उम्मीद से फीका", "a wet firecracker", "गीला पटाखा"),
 ("a flash in the pan", 1, "a short success", "क्षणिक सफलता", "a gun that sparks, does not fire", "चिंगारी हुई, गोली नहीं चली"),
 ("water under the bridge", 1, "past and finished", "बीती बात", "that water has gone", "वह पानी बह गया"),
 ("under the weather", 1, "slightly ill", "तबीयत ठीक न होना", "bad weather, bad health", "मौसम खराब, सेहत खराब"),
 ("at the drop of a hat", 1, "at once", "तुरंत", "a dropped hat started races", "टोपी गिरी, दौड़ शुरू"),
 ("the whole nine yards", 1, "everything", "सब कुछ", "the full length", "पूरी लंबाई"),
 ("weather the storm", 1, "come safely through trouble", "संकट से निकल आना", "a ship that did not sink", "जहाज़ डूबा नहीं"),
 ("ask for the moon", 1, "ask for the impossible", "असंभव माँगना", "no one can give it", "कोई दे नहीं सकता"),
]
THEMES = [("Body parts", "शरीर के अंग", BODY), ("Animals", "जानवर", ANIMAL), ("Colours", "रंग", COLOUR), ("Food", "भोजन", FOOD), ("Money", "पैसा", MONEY),
          ("Work and effort", "काम और मेहनत", WORK), ("Talk and quarrel", "बातचीत और झगड़ा", TALK), ("Stories, places and nature", "कहानियाँ, स्थान और प्रकृति", STORY)]
TOTAL = sum(len(x[2]) for x in THEMES)

def theme_tables(lang):
    out = ""
    for i, (te, th, rows) in enumerate(THEMES):
        if lang == "en":
            out += f"<h2>{i+2}. {te}</h2>" + table(["Idiom", "Meaning", "Memory hook"], [[f"<b>{a}</b>{' ' + S if st else ''}", me, he] for a, st, me, mh, he, hh in rows])
        else:
            out += f"<h2>{i+2}. {th} ({te})</h2>" + table(["Idiom", "अर्थ", "याद रखने का तरीका"], [[f"<b>{a}</b>{' ' + S if st else ''}", mh, hh] for a, st, me, mh, he, hh in rows])
    return out

EX = [
 ("Meaning given, find the idiom", "अर्थ दिया है, idiom खोजिए", "Which idiom means 'to reveal a secret by mistake'?", ["to smell a rat", "to go on a wild goose chase", "to let the cat out of the bag", "to buy a pig in a poke"],
  "Secret + reveal = something comes <b>out</b> of a closed bag → <b>(c)</b>.", "राज़ + खुलना = बंद थैले से कुछ <b>बाहर</b> आया → <b>(c)</b>।"),
 ("Missing word", "छूटा हुआ शब्द", "After years of silence, the two brothers decided to bury the ____.", ["axe", "sword", "hammer", "hatchet"],
  "An idiom is fixed word for word. Only <b>hatchet</b> is used → <b>(d)</b>, though an axe is almost the same tool.",
  "Idiom का हर शब्द तय होता है। केवल <b>hatchet</b> आता है → <b>(d)</b>, भले ही axe लगभग वही औज़ार है।"),
 ("Idiom in a sentence", "वाक्य में idiom", "The new stadium has turned out to be <u>a white elephant</u>.", ["a costly but useless thing", "a very large building", "a place for tourists", "a rare animal"],
  "'Turned out to be' hints at disappointment → <b>(a)</b>. Options (b) and (d) only play on 'elephant'.",
  "'Turned out to be' निराशा का संकेत है → <b>(a)</b>। (b) और (d) केवल 'elephant' शब्द से खेलते हैं।"),
 ("Look-alike idioms", "मिलते-जुलते idioms", "He is <u>burning the candle at both ends</u> and will soon fall ill.", ["wasting his talent", "tiring himself by working day and night", "helping two people", "making two enemies"],
  "A candle lit at both ends finishes fast → he is using up his strength → <b>(b)</b>. Do not mix it with 'burn the midnight oil', which only means working late.",
  "दोनों सिरों से जलती मोमबत्ती जल्दी खत्म होती है → वह अपनी ताकत खत्म कर रहा है → <b>(b)</b>। इसे 'burn the midnight oil' (केवल देर तक काम करना) से मत मिलाइए।"),
 ("Origin helps", "कहानी से अर्थ", "'The prize was worthless anyway,' said the losing team. This is a case of:", ["a hot potato", "crocodile tears", "sour grapes", "a piece of cake"],
  "The fox called the grapes sour because it could not reach them. Losing, then running down the prize = <b>sour grapes</b> → <b>(c)</b>.",
  "लोमड़ी अंगूर तक नहीं पहुँची तो उन्हें खट्टा कहा। हारकर इनाम की बुराई करना = <b>sour grapes</b> → <b>(c)</b>।"),
 ("Same words, different idiom", "वही शब्द, अलग idiom", "On his small salary he can hardly <u>make ends meet</u>.", ["finish his work", "meet his relatives", "reach his office", "earn enough to live"],
  "'Small salary' is the clue: income must reach expenses → <b>(d)</b>. ('Meet one's end' is another phrase; it means to die.)",
  "'Small salary' संकेत है: आय को खर्च तक पहुँचना है → <b>(d)</b>। ('Meet one's end' अलग वाक्यांश है; उसका अर्थ मरना है।)"),
]

PR = [
 ("Looking for the lost map was <u>a wild goose chase</u>.", ["a bird hunt", "a fast race", "a hopeless search", "a family trip"], 2, "nothing is found", "कुछ नहीं मिलता"),
 ("He <u>got cold feet</u> just before his speech.", ["lost courage", "fell ill", "forgot his shoes", "became angry"], 0, "fear at the last moment", "आखिरी समय का डर"),
 ("The eldest partner took <u>the lion's share</u> of the profit.", ["an equal part", "the largest part", "no part", "a hidden part"], 1, "the king takes most", "राजा सबसे ज़्यादा लेता है"),
 ("Which idiom means 'to do a job in the quickest or cheapest way, without proper care'?", ["to call it a day", "to learn the ropes", "to cut corners", "to walk the talk"], 2, "cut corners", "cut corners"),
 ("Stop <u>beating about the bush</u> and tell me what happened.", ["avoiding the main point", "wasting your money", "shouting", "hiding in the garden"], 0, "go to the point", "सीधी बात पर आइए"),
 ("For a trained swimmer, crossing this lake is a piece of ____.", ["bread", "cake", "pie", "butter"], 1, "fixed word: cake = very easy", "तय शब्द: cake = बहुत आसान"),
 ("The plan was delayed by <u>red tape</u>.", ["a shortage of money", "bad weather", "a broken machine", "too many official rules"], 3, "office files", "सरकारी फ़ाइलें"),
 ("When you study this letter, you must <u>read between the lines</u>.", ["read very slowly", "read aloud", "find the hidden meaning", "correct the mistakes"], 2, "not printed, only hinted", "लिखा नहीं, संकेत है"),
 ("The quarrel over the parking place was only <u>a storm in a teacup</u>.", ["a sudden rain", "great excitement over a small matter", "a fight at a tea stall", "a serious crime"], 1, "a cup is too small for a storm", "प्याले में तूफ़ान कैसा"),
 ("His resignation came <u>out of the blue</u>.", ["after long talks", "with great sadness", "by post", "without any warning"], 3, "clear sky, no sign", "साफ़ आसमान, कोई संकेत नहीं"),
]

EN = f"""
{box("key","Where it comes","<b>SSC CGL Tier 1:</b> 172 questions in 94 shifts (2025 and 2026), about <b>2 per shift</b>. "
 "<b>SSC CHSL Tier 1:</b> 144 questions in 84 shifts (2022–2025), about <b>2 per shift</b>. "
 "An idiom is given (alone or in a sentence) and you choose its meaning, or the meaning is given and you choose the idiom. Target time: <b>10–20 seconds</b>.")}
<p>{S} = asked in a real SSC paper (CGL 2025, MTS 2025 or GD 2026). This chapter has <b>{TOTAL} idioms</b> in 8 groups.</p>

<h2>The 4-step method</h2>
{steps(["Cross out the option that repeats the <b>words</b> of the idiom. It is the literal trap.",
        "Read the sentence for <b>tone</b>: is the person praised, blamed, happy or in trouble?",
        "Picture the scene. 'Throw in the towel': a boxing ring, a tired boxer → giving up.",
        "Put your meaning in place of the idiom and read the sentence once."])}

<h2>1. The literal-meaning trap</h2>
{table(["Idiom", "Trap option (from the words)", "Real meaning"], [
  ["<b>make no bones about it</b> " + S, "remove the bones", "speak openly"],
  ["<b>cry stinking fish</b> " + S, "sell bad fish", "run down your own work"],
  ["<b>well heeled</b> " + S, "wearing good shoes", "rich"],
  ["<b>chew the cud</b> " + S, "eat slowly", "think deeply"]])}
{box("trick","Trick","The right option almost never uses a word from the idiom. If two options are left, take the one about <b>people and behaviour</b>, not about things.")}

{theme_tables("en")}
{box("trap","Fixed-word trap","The options may change one word: turn the <i>angle</i> / <b>corner</b> {S}, threw in the <i>gloves</i> / <b>towel</b> {S}, with a <i>jar</i> / <b>pinch</b> of salt {S}. The idiom has only one form.".replace("{S}", S))}

<h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["Literal option", "Cross it out first"],
  ["Half-right option ('work' for 'work late')", "Match the full meaning"],
  ["Same first word, other idiom (blow hot and cold / blow one's top)", "Learn the whole phrase"],
  ["Wrong tone (praise for blame)", "Read the sentence, not only the idiom"]])}

<h2>Solved examples</h2>
{examples(EX, "en")}

<h2>Practice questions</h2>
<p>Choose the meaning of the idiom, or the idiom or word that fits.</p>
{practice_mcq(PR, "en")}

<h2>Time strategy</h2>
{ul(["If you know it, answer in 5–10 seconds. If not, use step 1 and step 2; two options usually go.",
     "Learn one group a day, starting with the starred idioms. Say the hook aloud, then the meaning."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL Tier 1:</b> 94 शिफ्ट (2025 और 2026) में 172 प्रश्न, लगभग <b>हर शिफ्ट में 2</b>। "
 "<b>SSC CHSL Tier 1:</b> 84 शिफ्ट (2022–2025) में 144 प्रश्न, लगभग <b>हर शिफ्ट में 2</b>। "
 "Idiom (अकेला या वाक्य में) देकर अर्थ पूछते हैं, या अर्थ देकर idiom। लक्ष्य समय: <b>10–20 सेकंड</b>।")}
<p>{S} = असली SSC पेपर (CGL 2025, MTS 2025 या GD 2026) में पूछा गया। इस अध्याय में 8 समूहों में <b>{TOTAL} idioms</b> हैं।</p>

<h2>4-चरण विधि</h2>
{steps(["जो विकल्प idiom के <b>शब्दों</b> को ही दोहराए, उसे काट दीजिए। वह शब्दशः अर्थ का जाल है।",
        "वाक्य का <b>भाव</b> देखिए: व्यक्ति की तारीफ़ है, बुराई है, खुशी है या परेशानी?",
        "दृश्य सोचिए। 'Throw in the towel': बॉक्सिंग रिंग, थका हुआ बॉक्सर → हार मान लेना।",
        "Idiom की जगह अपना अर्थ रखकर वाक्य एक बार पढ़िए।"])}

<h2>1. शब्दशः अर्थ का जाल</h2>
{table(["Idiom", "जाल वाला विकल्प (शब्दों से)", "असली अर्थ"], [
  ["<b>make no bones about it</b> " + S, "remove the bones", "साफ़-साफ़ कहना (speak openly)"],
  ["<b>cry stinking fish</b> " + S, "sell bad fish", "अपनी ही चीज़ की बुराई करना"],
  ["<b>well heeled</b> " + S, "wearing good shoes", "धनी (rich)"],
  ["<b>chew the cud</b> " + S, "eat slowly", "गहराई से सोचना (think deeply)"]])}
{box("trick","ट्रिक","सही विकल्प में idiom का कोई शब्द लगभग कभी नहीं होता। दो विकल्प बचें तो वह चुनिए जो चीज़ों के बारे में नहीं, <b>लोगों और व्यवहार</b> के बारे में हो।")}

{theme_tables("hi")}
{box("trap","तय शब्द का जाल","विकल्पों में एक शब्द बदला होता है: turn the <i>angle</i> / <b>corner</b> {S}, threw in the <i>gloves</i> / <b>towel</b> {S}, with a <i>jar</i> / <b>pinch</b> of salt {S}। Idiom का एक ही रूप सही होता है।".replace("{S}", S))}

<h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["शब्दशः अर्थ वाला विकल्प", "सबसे पहले उसे काटिए"],
  ["आधा सही विकल्प ('work late' की जगह 'work')", "पूरा अर्थ मिलाइए"],
  ["पहला शब्द वही, idiom दूसरा (blow hot and cold / blow one's top)", "पूरा वाक्यांश याद कीजिए"],
  ["गलत भाव (बुराई की जगह तारीफ़)", "केवल idiom नहीं, पूरा वाक्य पढ़िए"]])}

<h2>हल उदाहरण</h2>
{examples(EX, "hi")}

<h2>अभ्यास प्रश्न</h2>
<p>Idiom का अर्थ चुनिए, या सही idiom या शब्द चुनिए।</p>
{practice_mcq(PR, "hi")}

<h2>समय रणनीति</h2>
{ul(["आता है तो 5–10 सेकंड में उत्तर दीजिए। नहीं आता तो चरण 1 और 2 लगाइए; अक्सर दो विकल्प हट जाते हैं।",
     "रोज़ एक समूह याद कीजिए, पहले तारांकित idioms। पहले याद रखने का तरीका बोलिए, फिर अर्थ।"])}
"""

CHAPTER = {
  "slug": "idioms-phrases", "subject": "english",
  "title": {"en": "Idioms & Phrases — Tricky Notes", "hi": "मुहावरे (Idioms & Phrases) — ट्रिकी नोट्स"},
  "sub": {"en": f"{TOTAL} idioms in 8 groups with meaning and memory hook, the literal-meaning trap, solved examples and practice",
          "hi": f"8 समूहों में {TOTAL} idioms, अर्थ और याद रखने के तरीके के साथ, शब्दशः अर्थ का जाल, हल उदाहरण और अभ्यास"},
  "en": tidy(EN), "hi": tidy(HI), "dense": ("en", "hi"),
  "test": "ssc-cgl-idioms-phrases-questions.html",
  "notes": "idioms-phrases-notes.html", "hub": {"section": "english", "name": "Idioms & Phrases", "icon": "💬"},
  "caption": {"en": ["Cross out the option that repeats the idiom's words",
                     "Hobson's choice = no choice at all",
                     "In the red = in loss or debt",
                     "Bury the hatchet = end a quarrel"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "What does 'to shed crocodile tears' mean?", "hi": "'to shed crocodile tears' का अर्थ क्या है?"},
     "o": ["to cry loudly", "to show false sorrow", "to be afraid of water", "to weep with joy"], "a": 1, "e": "Crocodile tears = pretended sadness."},
    {"q": {"en": "'We have painted enough; let us CALL IT A DAY.' The phrase means:", "hi": "'We have painted enough; let us CALL IT A DAY.' वाक्यांश का अर्थ है:"},
     "o": ["start again", "ring someone up", "stop working", "fix a date"], "a": 2, "e": "Call it a day = stop work for the day."},
    {"q": {"en": "Which idiom means 'to begin a friendly talk with strangers'?", "hi": "किस idiom का अर्थ है 'अजनबियों से दोस्ताना बातचीत शुरू करना'?"},
     "o": ["to break the ice", "to break the bank", "to skate on thin ice", "to smell a rat"], "a": 0, "e": "Break the ice = remove the first shyness and start talking."}],
}
