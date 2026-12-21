from lib import *

SHAPE = ('<g stroke="#1F2A44" stroke-width="5" fill="none" stroke-linecap="round">'
         '<line x1="22" y1="82" x2="22" y2="22"/><line x1="22" y1="22" x2="72" y2="22"/>'
         '<polyline points="62,12 74,22 62,32"/></g>'
         '<circle cx="74" cy="72" r="9" fill="#F26B1D"/>'
         '<polygon points="40,58 54,84 26,84" fill="#1F2A44"/>')
T = {"plain": "", "mirror": "translate(100,0) scale(-1,1)", "water": "translate(0,100) scale(1,-1)", "turn": "translate(100,100) scale(-1,-1)"}
F = lambda m: f'<g transform="{T[m]}">{SHAPE}</g>'

FIG_EN = svg_frames([F("plain"), F("mirror"), F("water")], ["Figure", "Mirror image", "Water image"], sz=74)
FIG_HI = svg_frames([F("plain"), F("mirror"), F("water")], ["आकृति", "दर्पण प्रतिबिंब", "जल प्रतिबिंब"], sz=74)
OPT6 = svg_frames([F("water"), F("mirror"), F("turn"), F("plain")], ["(a)", "(b)", "(c)", "(d)"], sz=64)
OPT7 = svg_frames([F("plain"), F("mirror"), F("water"), F("turn")], ["(a)", "(b)", "(c)", "(d)"], sz=64)
GIVEN = svg_frames([F("plain")], ["X"], sz=64)

W1_EN = svg_mirror("MAP42", "mirror", "Word", "Mirror image")
W1_HI = svg_mirror("MAP42", "mirror", "शब्द", "दर्पण प्रतिबिंब")
W2_EN = svg_mirror("PEN47", "water", "Word", "Water image")
W2_HI = svg_mirror("PEN47", "water", "शब्द", "जल प्रतिबिंब")
OPT1 = svg_text_options([("(a)", "MAP42", "water"), ("(b)", "MAP42", "rev"), ("(c)", "MAP42", "mirror"), ("(d)", "MAP42", "turn")])
OPT2 = svg_text_options([("(a)", "PEN47", "water"), ("(b)", "PEN47", "mirror"), ("(c)", "PEN47", "turn"), ("(d)", "PEN47", "rev")])
OPT8 = svg_text_options([("(a)", "bdpb", "plain"), ("(b)", "bdpb", "mirror"), ("(c)", "bdpb", "water"), ("(d)", "bdpb", "turn")])

SYM_EN = table(["Mirror", "Capital letters that look the same", "Small letters that swap"], [
  ["Vertical mirror (left–right)", "A H I M O T U V W X Y", "b ↔ d, p ↔ q"],
  ["Water / horizontal mirror (up–down)", "B C D E H I K O X", "b ↔ p, d ↔ q, m ↔ w, n ↔ u"],
  ["Both", "H I O X", "Digits 0 and 8 look the same in both"]])
SYM_HI = table(["दर्पण", "जो बड़े अक्षर वैसे ही दिखते हैं", "छोटे अक्षर जो बदल जाते हैं"], [
  ["खड़ा दर्पण (बाएँ–दाएँ)", "A H I M O T U V W X Y", "b ↔ d, p ↔ q"],
  ["जल / पड़ा दर्पण (ऊपर–नीचे)", "B C D E H I K O X", "b ↔ p, d ↔ q, m ↔ w, n ↔ u"],
  ["दोनों", "H I O X", "अंक 0 और 8 दोनों में वैसे ही दिखते हैं"]])

EN = f"""
{box("key","Where it comes","<b>SSC CGL / CHSL:</b> 1 question in most Tier 1 shifts — mirror image of a figure or a word/number group, sometimes a water image. "
 "<b>UP Police Constable:</b> 15 questions in 21 papers (2018–2026), about <b>1 in every paper or two</b>. "
 "<b>UP Police SI:</b> 32 questions in 27 papers (2021 and 2026), about <b>1 per paper</b> — mirror images of words like OPERATION and of letter-digit groups like t4a7s93y, and water images. "
 "Target time: <b>15–30 seconds per question</b>.")}

<h2>1. The two images</h2>
{FIG_EN}
{ul(["<b>Mirror image</b> (mirror on the right or left, a vertical line): left and right swap; top and bottom stay.",
     "<b>Water image</b> (mirror below, a horizontal line): top and bottom swap; left and right stay.",
     "A mirror image is never a rotation. A figure turned 180° is a mirror image <b>and</b> a water image together — a common wrong option.",
     "If the question says 'mirror placed on line XY', look at the direction of XY: vertical XY = left–right swap, horizontal XY = up–down swap."])}

<h2>2. Type 1 — Mirror image of a word or number group</h2>
{W1_EN}
{ul(["The order of the letters is <b>reversed</b> and <b>each letter is flipped</b> left–right.",
     "Letters that look the same in a vertical mirror (A, H, I, M, O, T, U, V, W, X, Y) only change place.",
     "Check two letters that change shape (like P, 4, 2): in the mirror image P faces left and 4 is reversed.",
     "In options, the wrong ones are usually: the water image, the word turned 180°, or the letters reversed without flipping."])}
{box("trick","Fast check","Cover all options except the <b>first</b> and <b>last</b> character. In a mirror image, the last character of the word comes first, flipped.")}

<h2>3. Type 2 — Water image of a word or number group</h2>
{W2_EN}
{ul(["The order stays the same; each character is turned upside down.",
     "Letters that look the same in water: B, C, D, E, H, I, K, O, X.",
     "Small letters: b ↔ p and d ↔ q swap in water; in a vertical mirror b ↔ d and p ↔ q swap."])}
{SYM_EN}

<h2>4. Type 3 — Mirror image of a figure</h2>
{ul(["Pick 2–3 <b>marks</b> in the figure: an arrow head, a dot, a small triangle.",
     "For a vertical mirror, a mark on the left goes to the right at the same height; an arrow pointing right points left.",
     "For a horizontal mirror (water), a mark at the top goes to the bottom on the same side.",
     "Cut every option where even one mark is wrong — usually only one is left."])}
{box("trap","Trap","Don't rotate the figure in your mind. A mirror flips; it never turns. An option that looks like the figure turned 90° or 180° is wrong.")}

<h2>5. Type 4 — Mirror image of a clock</h2>
{ul(["Actual time = 11:60 − time seen in the mirror (also works the other way).",
     "3:40 → 11:60 − 3:40 = 8:20. If the time is after 11:60, use 23:60.",
     "Times that look the same in a mirror: 12:00 and 6:00."])}

<div class="keep"><h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["Choosing the 180° turned option", "Mirror only swaps left–right"],
  ["Reversing the order in a water image", "Water keeps the order"],
  ["Forgetting to flip each letter", "Order reversed AND each letter flipped"],
  ["b, d, p, q mixed up", "Mirror: b ↔ d, p ↔ q · Water: b ↔ p, d ↔ q"],
  ["Mirror line direction", "Vertical XY → left–right · Horizontal XY → up–down"]])}</div>

<h2>Solved examples</h2>
<div class="keep">{box("key","Example 1 — Mirror image of a word","Which is the mirror image of MAP42 (mirror on the right)?")}
{OPT1}
<p>(c): the order is reversed and every character is flipped left–right. (a) is the water image, (b) is only reversed, (d) is turned 180°. Answer: <b>(c)</b>.</p></div>
<div class="keep">{box("key","Example 2 — Water image","Which is the water image of PEN47?")}
{OPT2}
<p>(a): the order stays and every character is upside down. Answer: <b>(a)</b>.</p></div>
<div class="keep">{box("key","Example 3 — Word that looks the same","Which word looks the same in a vertical mirror? (a) MOM (b) DAD (c) NUN (d) POP")}
<p>The word must read the same backwards <b>and</b> use only mirror-symmetric letters. D, N and P are not symmetric. Answer: <b>(a) MOM</b>.</p></div>
<div class="keep">{box("key","Example 4 — Water image that looks the same","Which word looks the same in a water image? (a) CHECK (b) WATER (c) MOTHER (d) PAPER")}
<p>All of C, H, E, K look the same upside down, and water keeps the order. Answer: <b>(a) CHECK</b>.</p></div>
<div class="keep">{box("key","Example 5 — Clock","A clock seen in a mirror shows 4:20. What is the actual time?")}
<p>11:60 − 4:20 = <b>7:40</b>.</p></div>
<div class="keep">{box("key","Example 6 — Figure, mirror on the right","Which option is the mirror image of figure X (mirror placed on a vertical line to its right)?")}
{GIVEN}{OPT6}
<p>The arrow must now point left and the dot must move to the bottom-left, the triangle to the bottom-right. Only <b>(b)</b> fits; (a) is the water image, (c) is turned 180°.</p></div>
<div class="keep">{box("key","Example 7 — Figure, water image","Which option is the water image of figure X?")}
{OPT7}
<p>The arrow stays on the right side but moves to the bottom; the dot moves to the top-right. Answer: <b>(c)</b>.</p></div>
<div class="keep">{box("key","Example 8 — Small letters","What does 'bdpb' look like in a vertical mirror?")}
{OPT8}
<p>Order reversed (b p d b) and each letter flipped (b → d, p → q, d → b, b → d) → it reads 'dqbd', which is option <b>(b)</b>. (c) is the water image 'pqbp'.</p></div>

<h2 class="pb">Practice questions</h2>
{practice([
 "Which of these letters look the same in a vertical mirror: F, H, J, M, R?",
 "Which digits look the same in both a vertical and a horizontal mirror: 0, 3, 6, 8?",
 "A clock shows 10:15 in a mirror. What is the actual time?",
 "Which word looks the same in a water image: KICK, KITE, LAMP, MOON?",
 "In a vertical mirror, what does 'b' look like? And in water?",
 "What is the mirror image of WOW?",
 "Which letters look the same in both mirrors: B, H, K, O, X, T?",
 "A clock shows 8:50 in a mirror. What is the actual time?",
 "Which word reads the same in a vertical mirror: OTTO, ANNA, BOB, EYE?",
 "A figure has an arrow pointing up on its left side. In its water image, where is the arrow and which way does it point?"],
 "Answers:", ["H, M", "0 and 8", "1:45", "KICK", "d · p", "WOW (same)", "H, O, X", "3:10", "OTTO", "Left side, pointing down"])}

<h2>Time strategy</h2>
{ul(["These are quick marks: 15–20 seconds. Check the first and last characters, or 2–3 marks of a figure, and cut options.",
     "Decide the mirror direction before looking at the options.",
     "Learn the symmetric-letter lists — they settle half the questions without drawing."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL / CHSL:</b> अधिकतर Tier 1 शिफ्ट में 1 प्रश्न — आकृति या शब्द/संख्या-समूह का दर्पण प्रतिबिंब, कभी-कभी जल प्रतिबिंब। "
 "<b>UP पुलिस कांस्टेबल:</b> 21 पेपर (2018–2026) में 15 प्रश्न, लगभग <b>हर एक-दो पेपर में 1</b>। "
 "<b>UP पुलिस SI:</b> 27 पेपर (2021 और 2026) में 32 प्रश्न, लगभग <b>हर पेपर में 1</b> — OPERATION जैसे शब्दों और t4a7s93y जैसे अक्षर-अंक समूहों के दर्पण प्रतिबिंब, और जल प्रतिबिंब। "
 "लक्ष्य समय: <b>हर प्रश्न 15–30 सेकंड</b>।")}

<h2>1. दोनों प्रतिबिंब</h2>
{FIG_HI}
{ul(["<b>दर्पण प्रतिबिंब</b> (दर्पण दाएँ या बाएँ, खड़ी रेखा): बायाँ और दायाँ बदलते हैं; ऊपर और नीचे वही रहते हैं।",
     "<b>जल प्रतिबिंब</b> (दर्पण नीचे, पड़ी रेखा): ऊपर और नीचे बदलते हैं; बायाँ और दायाँ वही रहते हैं।",
     "दर्पण प्रतिबिंब कभी घुमाव नहीं होता। 180° घुमाई आकृति दर्पण <b>और</b> जल प्रतिबिंब दोनों एक साथ है — यह आम गलत विकल्प है।",
     "यदि प्रश्न कहे 'दर्पण रेखा XY पर रखा है', तो XY की दिशा देखिए: खड़ी XY = बाएँ–दाएँ बदलाव, पड़ी XY = ऊपर–नीचे बदलाव।"])}

<h2>2. प्रकार 1 — शब्द या संख्या-समूह का दर्पण प्रतिबिंब</h2>
{W1_HI}
{ul(["अक्षरों का क्रम <b>उल्टा</b> हो जाता है और <b>हर अक्षर</b> बाएँ–दाएँ पलट जाता है।",
     "जो अक्षर खड़े दर्पण में वैसे ही दिखते हैं (A, H, I, M, O, T, U, V, W, X, Y), केवल उनका स्थान बदलता है।",
     "आकार बदलने वाले दो अक्षर जाँचिए (जैसे P, 4, 2): दर्पण में P का मुँह बाईं ओर और 4 उल्टा दिखता है।",
     "विकल्पों में गलत विकल्प आमतौर पर होते हैं: जल प्रतिबिंब, 180° घूमा शब्द, या बिना पलटे उल्टे क्रम वाले अक्षर।"])}
{box("trick","तेज़ जाँच","विकल्पों में केवल <b>पहला</b> और <b>अंतिम</b> अक्षर देखिए। दर्पण प्रतिबिंब में शब्द का अंतिम अक्षर पलटकर सबसे पहले आता है।")}

<h2>3. प्रकार 2 — शब्द या संख्या-समूह का जल प्रतिबिंब</h2>
{W2_HI}
{ul(["क्रम वही रहता है; हर अक्षर उल्टा (ऊपर-नीचे) हो जाता है।",
     "जो अक्षर जल में वैसे ही दिखते हैं: B, C, D, E, H, I, K, O, X।",
     "छोटे अक्षर: जल में b ↔ p और d ↔ q बदलते हैं; खड़े दर्पण में b ↔ d और p ↔ q।"])}
{SYM_HI}

<h2>4. प्रकार 3 — आकृति का दर्पण प्रतिबिंब</h2>
{ul(["आकृति में 2–3 <b>निशान</b> चुनिए: तीर का सिरा, एक बिंदु, एक छोटा त्रिभुज।",
     "खड़े दर्पण में बाईं ओर का निशान उसी ऊँचाई पर दाईं ओर जाता है; दाईं ओर इशारा करता तीर बाईं ओर इशारा करता है।",
     "पड़े दर्पण (जल) में ऊपर का निशान उसी ओर नीचे जाता है।",
     "जिस विकल्प में एक भी निशान गलत हो उसे काटिए — आमतौर पर एक ही बचता है।"])}
{box("trap","जाल","मन में आकृति को मत घुमाइए। दर्पण पलटता है, घुमाता नहीं। जो विकल्प 90° या 180° घूमी आकृति जैसा दिखे, वह गलत है।")}

<h2>5. प्रकार 4 — घड़ी का दर्पण प्रतिबिंब</h2>
{ul(["असली समय = 11:60 − दर्पण में दिखा समय (उल्टा भी इसी से)।",
     "3:40 → 11:60 − 3:40 = 8:20। समय 11:60 से अधिक हो तो 23:60 लीजिए।",
     "दर्पण में वैसे ही दिखने वाले समय: 12:00 और 6:00।"])}

<div class="keep"><h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["180° घूमा विकल्प चुन लेना", "दर्पण केवल बाएँ–दाएँ बदलता है"],
  ["जल प्रतिबिंब में क्रम उल्टा करना", "जल में क्रम वही रहता है"],
  ["हर अक्षर पलटना भूलना", "क्रम उल्टा और हर अक्षर पलटा"],
  ["b, d, p, q में गड़बड़", "दर्पण: b ↔ d, p ↔ q · जल: b ↔ p, d ↔ q"],
  ["दर्पण रेखा की दिशा", "खड़ी XY → बाएँ–दाएँ · पड़ी XY → ऊपर–नीचे"]])}</div>

<h2>हल उदाहरण</h2>
<div class="keep">{box("key","उदाहरण 1 — शब्द का दर्पण प्रतिबिंब","MAP42 का दर्पण प्रतिबिंब (दर्पण दाईं ओर) कौन-सा है?")}
{OPT1}
<p>(c): क्रम उल्टा है और हर अक्षर बाएँ–दाएँ पलटा है। (a) जल प्रतिबिंब है, (b) केवल उल्टा क्रम, (d) 180° घूमा। उत्तर: <b>(c)</b>।</p></div>
<div class="keep">{box("key","उदाहरण 2 — जल प्रतिबिंब","PEN47 का जल प्रतिबिंब कौन-सा है?")}
{OPT2}
<p>(a): क्रम वही है और हर अक्षर उल्टा है। उत्तर: <b>(a)</b>।</p></div>
<div class="keep">{box("key","उदाहरण 3 — वैसा ही दिखने वाला शब्द","कौन-सा शब्द खड़े दर्पण में वैसा ही दिखता है? (a) MOM (b) DAD (c) NUN (d) POP")}
<p>शब्द उल्टा पढ़ने पर वही हो <b>और</b> केवल सममित अक्षर हों। D, N और P सममित नहीं हैं। उत्तर: <b>(a) MOM</b>।</p></div>
<div class="keep">{box("key","उदाहरण 4 — जल में वैसा ही","कौन-सा शब्द जल प्रतिबिंब में वैसा ही दिखता है? (a) CHECK (b) WATER (c) MOTHER (d) PAPER")}
<p>C, H, E, K सभी उल्टे होने पर वैसे ही दिखते हैं, और जल में क्रम वही रहता है। उत्तर: <b>(a) CHECK</b>।</p></div>
<div class="keep">{box("key","उदाहरण 5 — घड़ी","दर्पण में देखी घड़ी 4:20 दिखाती है। असली समय क्या है?")}
<p>11:60 − 4:20 = <b>7:40</b>।</p></div>
<div class="keep">{box("key","उदाहरण 6 — आकृति, दर्पण दाईं ओर","आकृति X का दर्पण प्रतिबिंब (उसकी दाईं ओर खड़ी रेखा पर दर्पण) कौन-सा विकल्प है?")}
{GIVEN}{OPT6}
<p>तीर अब बाईं ओर इशारा करे, बिंदु नीचे-बाएँ और त्रिभुज नीचे-दाएँ जाए। केवल <b>(b)</b> फिट है; (a) जल प्रतिबिंब है, (c) 180° घूमा।</p></div>
<div class="keep">{box("key","उदाहरण 7 — आकृति, जल प्रतिबिंब","आकृति X का जल प्रतिबिंब कौन-सा विकल्प है?")}
{OPT7}
<p>तीर दाईं ओर ही रहता है पर नीचे आ जाता है; बिंदु ऊपर-दाएँ चला जाता है। उत्तर: <b>(c)</b>।</p></div>
<div class="keep">{box("key","उदाहरण 8 — छोटे अक्षर","खड़े दर्पण में 'bdpb' कैसा दिखेगा?")}
{OPT8}
<p>क्रम उल्टा (b p d b) और हर अक्षर पलटा (b → d, p → q, d → b, b → d) → यह 'dqbd' पढ़ा जाता है, जो विकल्प <b>(b)</b> है। (c) जल प्रतिबिंब 'pqbp' है।</p></div>

<h2 class="pb">अभ्यास प्रश्न</h2>
{practice([
 "इनमें से कौन-से अक्षर खड़े दर्पण में वैसे ही दिखते हैं: F, H, J, M, R?",
 "कौन-से अंक खड़े और पड़े दोनों दर्पणों में वैसे ही दिखते हैं: 0, 3, 6, 8?",
 "दर्पण में घड़ी 10:15 दिखाती है। असली समय क्या है?",
 "कौन-सा शब्द जल प्रतिबिंब में वैसा ही दिखता है: KICK, KITE, LAMP, MOON?",
 "खड़े दर्पण में 'b' कैसा दिखता है? और जल में?",
 "WOW का दर्पण प्रतिबिंब क्या है?",
 "कौन-से अक्षर दोनों दर्पणों में वैसे ही दिखते हैं: B, H, K, O, X, T?",
 "दर्पण में घड़ी 8:50 दिखाती है। असली समय क्या है?",
 "कौन-सा शब्द खड़े दर्पण में वैसा ही पढ़ा जाता है: OTTO, ANNA, BOB, EYE?",
 "किसी आकृति के बाईं ओर ऊपर की ओर तीर है। उसके जल प्रतिबिंब में तीर कहाँ होगा और किस ओर इशारा करेगा?"],
 "उत्तर:", ["H, M", "0 और 8", "1:45", "KICK", "d · p", "WOW (वैसा ही)", "H, O, X", "3:10", "OTTO", "बाईं ओर, नीचे की ओर इशारा"])}

<h2>समय रणनीति</h2>
{ul(["ये जल्दी मिलने वाले अंक हैं: 15–20 सेकंड। पहला और अंतिम अक्षर, या आकृति के 2–3 निशान जाँचिए और विकल्प काटिए।",
     "विकल्प देखने से पहले दर्पण की दिशा तय कीजिए।",
     "सममित अक्षरों की सूचियाँ याद कीजिए — आधे प्रश्न बिना चित्र बनाए हल हो जाते हैं।"])}
"""

CHAPTER = {
  "slug": "mirror-water-image", "subject": "reasoning",
  "title": {"en": "Mirror and Water Image — Tricky Notes", "hi": "दर्पण और जल प्रतिबिंब — ट्रिकी नोट्स"},
  "sub": {"en": "Mirror and water images of words, number groups, small letters, figures and clocks, with symmetric-letter lists — rules, traps, solved examples and practice",
          "hi": "शब्दों, संख्या-समूहों, छोटे अक्षरों, आकृतियों और घड़ी के दर्पण और जल प्रतिबिंब, सममित अक्षरों की सूची — नियम, जाल, हल उदाहरण और अभ्यास"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-mirror-water-image-questions.html",
  "notes": "mirror-water-image-notes.html", "hub": {"section": "reasoning", "name": "Mirror & Water Image", "icon": "🪞"},
  "caption": {
    "en": ["Mirror: order reversed AND each letter flipped",
           "Water: order stays, each letter upside down",
           "Turned 180° is never the answer",
           "Mirror clock: 11:60 − time"],
    "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "A clock seen in a mirror shows 3:40. What is the actual time?", "hi": "दर्पण में घड़ी 3:40 दिखाती है। असली समय क्या है?"},
     "o": ["8:20", "9:20", "8:40", "4:20"], "a": 0, "e": "11:60 − 3:40 = 8:20."},
    {"q": {"en": "Which capital letter looks the same in a vertical mirror?", "hi": "कौन-सा बड़ा अक्षर खड़े दर्पण में वैसा ही दिखता है?"},
     "o": ["F", "J", "M", "R"], "a": 2, "e": "M is symmetric about a vertical line; F, J and R are not."},
    {"q": {"en": "Which capital letter looks the same in a water image?", "hi": "कौन-सा बड़ा अक्षर जल प्रतिबिंब में वैसा ही दिखता है?"},
     "o": ["B", "A", "M", "T"], "a": 0, "e": "B is symmetric about a horizontal line; A, M and T are not."}],
}
