from lib import *


def relations(L):
    """Four common relation pictures. L = labels dict."""
    c, t = [], []
    # 1. one inside another inside another
    c += [(70, 92, 58, "", BLUE), (70, 100, 38, "", GREEN), (70, 108, 18, "", ORANGE)]
    t += [(70, 48, L["world"], 10.5, BLUE), (70, 76, L["india"], 10, GREEN), (70, 112, L["haryana"], 9, ORANGE), (70, 176, "(1)", 11, GREY)]
    # 2. two separate, third overlapping both
    c += [(178, 96, 28, "", BLUE), (238, 96, 28, "", GREEN), (208, 120, 24, "", ORANGE)]
    t += [(170, 84, L["men"], 10, BLUE), (246, 84, L["women"], 10, GREEN), (208, 132, L["doctors"], 9.5, ORANGE), (208, 176, "(2)", 11, GREY)]
    # 3. one inside, one separate
    c += [(320, 96, 42, "", BLUE), (320, 110, 18, "", ORANGE), (386, 96, 20, "", GREEN)]
    t += [(320, 80, L["fruits"], 10, BLUE), (320, 114, L["mangoes"], 8.5, ORANGE), (386, 100, L["veg"], 8.5, GREEN), (350, 176, "(3)", 11, GREY)]
    # 4. two separate inside one
    c += [(468, 96, 46, "", BLUE), (448, 108, 16, "", ORANGE), (490, 108, 16, "", GREEN)]
    t += [(468, 74, L["stat"], 10, BLUE), (448, 112, L["pen"], 9, ORANGE), (490, 112, L["pencil"], 8.5, GREEN), (468, 176, "(4)", 11, GREY)]
    return svg_circles(c, t, 540, 186)

REL_EN = relations(dict(world="World", india="India", haryana="Haryana", men="Men", women="Women", doctors="Doctors",
                        fruits="Fruits", mangoes="Mango", veg="Veg.", stat="Stationery", pen="Pen", pencil="Pencil"))
REL_HI = relations(dict(world="विश्व", india="भारत", haryana="हरियाणा", men="पुरुष", women="महिलाएँ", doctors="डॉक्टर",
                        fruits="फल", mangoes="आम", veg="सब्ज़ी", stat="लेखन सामग्री", pen="पेन", pencil="पेंसिल"))

def venn2(a, b, la, lb, lab):
    return svg_circles([(215, 86, 66, a, ORANGE, 160, 22), (305, 86, 66, b, BLUE, 360, 22)],
                       [(180, 90, la, 11, ORANGE), (260, 90, lab, 11, NAVY), (340, 90, lb, 11, BLUE)], 520, 160)

V2_EN = venn2("A", "B", "only A", "only B", "both")
V2_HI = venn2("A", "B", "केवल A", "केवल B", "दोनों")
R = dict(a=12, b=9, c=7, ab=5, ac=4, bc=3, abc=2)
V3_EN = svg_venn3(["Singers", "Dancers", "Actors"], R)
V3_HI = svg_venn3(["गायक", "नर्तक", "अभिनेता"], R)

EN = f"""
{box("key","Where it comes","<b>SSC CGL / CHSL:</b> 1 question in most Tier 1 shifts — choose the diagram that shows three classes, or read a number from a drawn diagram. "
 "<b>UP Police Constable:</b> 47 questions in 21 papers (2018–2026), about <b>2 per paper</b>. "
 "<b>UP Police SI:</b> 67 questions in 27 papers (2021 and 2026), about <b>2–3 per paper</b> — mostly 'which number shows only X and Y but not Z'. "
 "Target time: <b>20–40 seconds per question</b>.")}

<h2>1. Type 1 — Choose the diagram for three classes</h2>
{REL_EN}
{ul(["<b>(1) One inside another</b>: every Haryana place is in India, every Indian place is in the World.",
     "<b>(2) Two separate, one overlapping both</b>: men and women never overlap; some men and some women are doctors.",
     "<b>(3) One inside, one separate</b>: every mango is a fruit; no vegetable is a fruit here.",
     "<b>(4) Two separate inside one</b>: pens and pencils are different, both are stationery.",
     "Other shapes: three separate circles (Tiger, Rose, Iron), three overlapping (Teachers, Women, Mothers), a chain where A overlaps B and B overlaps C but A and C are separate."])}
{steps(["Take the classes two at a time and ask: inside, overlapping or separate?",
        "Start with the biggest class and place the others in it.",
        "Check with a real example: 'Can a woman be a doctor? Yes → overlap.'"])}
{box("trap","Trap","'Some' is enough for an overlap. Some mothers are teachers → the circles overlap. Don't draw one inside the other unless <b>every</b> member belongs.")}

<h2>2. Type 2 — Read a region in a drawn diagram</h2>
{V3_EN}
{table(["Region asked", "Where it is", "Number"], [
  ["Only singers", "Inside Singers, outside the other two", "12"],
  ["Singers and dancers but not actors", "Overlap of Singers and Dancers, outside Actors", "5"],
  ["All three", "Centre", "2"],
  ["Dancers who are not singers", "Dancers minus the Singers part", "9 + 3 = 12"],
  ["Exactly two activities", "The three 'two-only' regions", "5 + 4 + 3 = 12"],
  ["Only one activity", "The three 'only' regions", "12 + 9 + 7 = 28"]])}
{ul(["Read the question word by word: 'only', 'but not', 'and' each changes the region.",
     "For 'X but not Y': stay inside X, step outside Y; the third shape can be either unless stated.",
     "UP SI often uses a triangle, a circle, a square and a rectangle in place of circles — the reading is the same."])}
{box("ex","From the figure","How many are actors? 7 + 4 + 3 + 2 = <b>16</b>. How many are singers and actors but not dancers? <b>4</b>.")}

<h2>3. Type 3 — Two-set numbers</h2>
{V2_EN}
{ul(["<b>n(A or B) = n(A) + n(B) − n(both)</b>.",
     "Only A = n(A) − n(both). Neither = Total − n(A or B).",
     "If everyone takes at least one: both = n(A) + n(B) − Total.",
     "'B but not A' is the same as 'only B'."])}
{box("trick","Quick check","60 students, 35 Hindi, 30 English, all take at least one → both = 35 + 30 − 60 = <b>5</b>.")}

<h2>4. Type 4 — Three-set numbers</h2>
{ul(["<b>n(at least one) = A + B + C − (A∩B) − (B∩C) − (A∩C) + (A∩B∩C)</b>.",
     "Only A = A − (A∩B) − (A∩C) + (A∩B∩C).",
     "Exactly two = (sum of pair overlaps) − 3 × (all three).",
     "Fastest method: fill the diagram from the centre outwards — all three first, then the 'two-only' regions, then the 'only' regions."])}

<h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["'Some' drawn as inside", "Some = overlap; all = inside"],
  ["'X and Y' read as 'X and Y only'", "Without 'only', the centre is included"],
  ["Pair overlap includes the centre", "Subtract the centre to get 'two-only'"],
  ["Neither forgotten", "Total − (at least one)"],
  ["Shapes other than circles", "Name each shape before reading regions"]])}

<h2>Solved examples</h2>
<div class="keep">{box("key","Example 1 — Diagram for classes","Which diagram shows India, Haryana and World?")}
<p>Haryana is inside India, India is inside the World → <b>three circles one inside another</b> (figure 1).</p></div>
<div class="keep">{box("key","Example 2 — Diagram for classes","Which diagram shows Doctors, Men and Women?")}
<p>Men and Women are separate; Doctors overlap both → <b>figure 2</b>.</p></div>
<div class="keep">{box("key","Example 3 — Diagram for classes","Which diagram shows Fruits, Mangoes and Vegetables?")}
<p>Mangoes inside Fruits, Vegetables separate → <b>figure 3</b>.</p></div>
<div class="keep">{box("key","Example 4 — Region","In the Singers–Dancers–Actors diagram, which number shows people who are singers and dancers but not actors?")}
<p>Overlap of Singers and Dancers, outside Actors → <b>5</b>.</p></div>
<div class="keep">{box("key","Example 5 — Count from a diagram","In the same diagram, how many people do only one activity?")}
<p>12 + 9 + 7 = <b>28</b>.</p></div>
<div class="keep">{box("key","Example 6 — Two sets","In a class of 50, every student studies Hindi or English or both. 22 study only Hindi and 18 study English but not Hindi. How many study both?")}
<p>50 − 22 − 18 = <b>10</b>.</p></div>
<div class="keep">{box("key","Example 7 — Three sets","Of 100 people, 45 like tea, 40 coffee and 35 milk; 15 like tea and coffee, 12 coffee and milk, 10 tea and milk, and 5 like all three. How many like none?")}
<p>At least one = 45 + 40 + 35 − 15 − 12 − 10 + 5 = 88. None = 100 − 88 = <b>12</b>.</p></div>
<div class="keep">{box("key","Example 8 — Neither","250 students: 120 prepare for JEE, 150 for NEET and 40 for both. How many prepare for neither?")}
<p>Either = 120 + 150 − 40 = 230. Neither = 250 − 230 = <b>20</b>.</p></div>

<h2 class="pb">Practice questions</h2>
{practice([
 "Which diagram best shows Teachers, Women and Mothers?",
 "Which diagram best shows Pen, Pencil and Stationery?",
 "Which diagram best shows Moon, Sun and Stars?",
 "In the Singers–Dancers–Actors diagram, how many are only singers?",
 "In the same diagram, how many do exactly two activities?",
 "In the same diagram, how many dancers are not actors?",
 "In a group of 60, 35 speak Hindi and 30 speak English; everyone speaks at least one. How many speak both?",
 "120 people: 70 like cricket, 50 football, 20 both. How many like neither?",
 "30 play cricket, 25 hockey, 20 football; 10 play cricket and hockey, 8 hockey and football, 6 cricket and football, 4 all three. How many play exactly one game?",
 "Which diagram best shows Animals, Cats and Dogs?"],
 "Answers:", ["Three overlapping circles", "Two separate circles inside one", "Sun inside Stars, Moon separate", "12", "12 (5 + 4 + 3)",
              "14 (9 + 5)", "5", "20", "39 (18 + 11 + 10)", "Two separate circles inside one"])}

<h2>Time strategy</h2>
{ul(["Diagram-choice questions: 15–20 seconds — decide each pair (inside / overlap / separate) and match the picture.",
     "Region questions: put your finger on each shape named; 'only' and 'but not' are the words that decide the answer.",
     "Number questions: draw the diagram and fill from the centre; never add the pair numbers directly."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL / CHSL:</b> अधिकतर Tier 1 शिफ्ट में 1 प्रश्न — तीन वर्गों को दिखाने वाला आरेख चुनना, या बने हुए आरेख से संख्या पढ़ना। "
 "<b>UP पुलिस कांस्टेबल:</b> 21 पेपर (2018–2026) में 47 प्रश्न, लगभग <b>हर पेपर में 2</b>। "
 "<b>UP पुलिस SI:</b> 27 पेपर (2021 और 2026) में 67 प्रश्न, लगभग <b>हर पेपर में 2–3</b> — ज़्यादातर 'कौन-सी संख्या केवल X और Y को दिखाती है पर Z को नहीं'। "
 "लक्ष्य समय: <b>हर प्रश्न 20–40 सेकंड</b>।")}

<h2>1. प्रकार 1 — तीन वर्गों के लिए आरेख चुनिए</h2>
{REL_HI}
{ul(["<b>(1) एक के अंदर दूसरा</b>: हरियाणा का हर स्थान भारत में, भारत का हर स्थान विश्व में।",
     "<b>(2) दो अलग, तीसरा दोनों को काटता</b>: पुरुष और महिलाएँ कभी साझा नहीं; कुछ पुरुष और कुछ महिलाएँ डॉक्टर हैं।",
     "<b>(3) एक अंदर, एक अलग</b>: हर आम फल है; यहाँ कोई सब्ज़ी फल नहीं।",
     "<b>(4) एक के अंदर दो अलग</b>: पेन और पेंसिल अलग हैं, दोनों लेखन सामग्री हैं।",
     "अन्य आकार: तीन अलग वृत्त (बाघ, गुलाब, लोहा), तीनों एक-दूसरे को काटते (शिक्षक, महिलाएँ, माताएँ), श्रृंखला जिसमें A, B को और B, C को काटता है पर A और C अलग हैं।"])}
{steps(["वर्गों को दो-दो करके लीजिए और पूछिए: अंदर, आंशिक साझा या अलग?",
        "सबसे बड़े वर्ग से शुरू कीजिए और बाकी को उसमें रखिए।",
        "असली उदाहरण से जाँचिए: 'क्या कोई महिला डॉक्टर हो सकती है? हाँ → साझा।'"])}
{box("trap","जाल","साझा दिखाने के लिए 'कुछ' काफ़ी है। कुछ माताएँ शिक्षक हैं → वृत्त एक-दूसरे को काटते हैं। एक को दूसरे के अंदर तभी बनाइए जब <b>हर</b> सदस्य उसमें आता हो।")}

<h2>2. प्रकार 2 — बने आरेख में क्षेत्र पढ़िए</h2>
{V3_HI}
{table(["पूछा गया क्षेत्र", "कहाँ है", "संख्या"], [
  ["केवल गायक", "गायक के अंदर, बाकी दोनों से बाहर", "12"],
  ["गायक और नर्तक पर अभिनेता नहीं", "गायक-नर्तक का साझा भाग, अभिनेता से बाहर", "5"],
  ["तीनों", "बीच का भाग", "2"],
  ["नर्तक जो गायक नहीं", "नर्तक में से गायक वाला भाग हटाकर", "9 + 3 = 12"],
  ["ठीक दो गतिविधियाँ", "तीनों 'केवल दो' वाले भाग", "5 + 4 + 3 = 12"],
  ["केवल एक गतिविधि", "तीनों 'केवल' वाले भाग", "12 + 9 + 7 = 28"]])}
{ul(["प्रश्न शब्द-दर-शब्द पढ़िए: 'केवल', 'पर नहीं', 'और' — हर शब्द क्षेत्र बदल देता है।",
     "'X पर Y नहीं' के लिए: X के अंदर रहिए, Y से बाहर निकलिए; तीसरी आकृति के बारे में न कहा हो तो वह कोई भी हो सकती है।",
     "UP SI अक्सर वृत्तों की जगह त्रिभुज, वृत्त, वर्ग और आयत देता है — पढ़ने का तरीका वही है।"])}
{box("ex","चित्र से","कितने अभिनेता हैं? 7 + 4 + 3 + 2 = <b>16</b>। कितने गायक और अभिनेता हैं पर नर्तक नहीं? <b>4</b>।")}

<h2>3. प्रकार 3 — दो समुच्चय वाली संख्याएँ</h2>
{V2_HI}
{ul(["<b>n(A या B) = n(A) + n(B) − n(दोनों)</b>।",
     "केवल A = n(A) − n(दोनों)। कोई भी नहीं = कुल − n(A या B)।",
     "यदि हर व्यक्ति कम से कम एक चुने: दोनों = n(A) + n(B) − कुल।",
     "'B पर A नहीं' और 'केवल B' एक ही है।"])}
{box("trick","त्वरित जाँच","60 छात्र, 35 हिंदी, 30 अंग्रेज़ी, सभी कम से कम एक → दोनों = 35 + 30 − 60 = <b>5</b>।")}

<h2>4. प्रकार 4 — तीन समुच्चय वाली संख्याएँ</h2>
{ul(["<b>n(कम से कम एक) = A + B + C − (A∩B) − (B∩C) − (A∩C) + (A∩B∩C)</b>।",
     "केवल A = A − (A∩B) − (A∩C) + (A∩B∩C)।",
     "ठीक दो = (जोड़ों के साझा भागों का योग) − 3 × (तीनों)।",
     "सबसे तेज़ तरीका: आरेख को बीच से बाहर की ओर भरिए — पहले तीनों, फिर 'केवल दो' वाले भाग, फिर 'केवल' वाले भाग।"])}

<h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["'कुछ' को अंदर बना देना", "कुछ = साझा; सभी = अंदर"],
  ["'X और Y' को 'केवल X और Y' पढ़ना", "'केवल' न हो तो बीच का भाग भी शामिल है"],
  ["जोड़े के साझा भाग में बीच का भाग शामिल", "'केवल दो' के लिए बीच वाला घटाइए"],
  ["'कोई नहीं' भूलना", "कुल − (कम से कम एक)"],
  ["वृत्त के अलावा आकृतियाँ", "क्षेत्र पढ़ने से पहले हर आकृति का नाम लिखिए"]])}

<h2>हल उदाहरण</h2>
<div class="keep">{box("key","उदाहरण 1 — वर्गों का आरेख","कौन-सा आरेख भारत, हरियाणा और विश्व को दिखाता है?")}
<p>हरियाणा भारत के अंदर, भारत विश्व के अंदर → <b>एक के अंदर एक तीन वृत्त</b> (आकृति 1)।</p></div>
<div class="keep">{box("key","उदाहरण 2 — वर्गों का आरेख","कौन-सा आरेख डॉक्टर, पुरुष और महिलाएँ दिखाता है?")}
<p>पुरुष और महिलाएँ अलग; डॉक्टर दोनों को काटते हैं → <b>आकृति 2</b>।</p></div>
<div class="keep">{box("key","उदाहरण 3 — वर्गों का आरेख","कौन-सा आरेख फल, आम और सब्ज़ियाँ दिखाता है?")}
<p>आम फल के अंदर, सब्ज़ियाँ अलग → <b>आकृति 3</b>।</p></div>
<div class="keep">{box("key","उदाहरण 4 — क्षेत्र","गायक–नर्तक–अभिनेता आरेख में कौन-सी संख्या उन लोगों को दिखाती है जो गायक और नर्तक हैं पर अभिनेता नहीं?")}
<p>गायक और नर्तक का साझा भाग, अभिनेता से बाहर → <b>5</b>।</p></div>
<div class="keep">{box("key","उदाहरण 5 — आरेख से गिनती","उसी आरेख में कितने लोग केवल एक गतिविधि करते हैं?")}
<p>12 + 9 + 7 = <b>28</b>।</p></div>
<div class="keep">{box("key","उदाहरण 6 — दो समुच्चय","50 की कक्षा में हर छात्र हिंदी या अंग्रेज़ी या दोनों पढ़ता है। 22 केवल हिंदी और 18 अंग्रेज़ी पढ़ते हैं पर हिंदी नहीं। कितने दोनों पढ़ते हैं?")}
<p>50 − 22 − 18 = <b>10</b>।</p></div>
<div class="keep">{box("key","उदाहरण 7 — तीन समुच्चय","100 लोगों में 45 को चाय, 40 को कॉफ़ी और 35 को दूध पसंद है; 15 को चाय और कॉफ़ी, 12 को कॉफ़ी और दूध, 10 को चाय और दूध, और 5 को तीनों पसंद हैं। कितनों को कुछ भी पसंद नहीं?")}
<p>कम से कम एक = 45 + 40 + 35 − 15 − 12 − 10 + 5 = 88। कोई नहीं = 100 − 88 = <b>12</b>।</p></div>
<div class="keep">{box("key","उदाहरण 8 — कोई भी नहीं","250 छात्र: 120 JEE, 150 NEET और 40 दोनों की तैयारी करते हैं। कितने किसी की तैयारी नहीं करते?")}
<p>कम से कम एक = 120 + 150 − 40 = 230। कोई नहीं = 250 − 230 = <b>20</b>।</p></div>

<h2 class="pb">अभ्यास प्रश्न</h2>
{practice([
 "कौन-सा आरेख शिक्षक, महिलाएँ और माताएँ सबसे अच्छी तरह दिखाता है?",
 "कौन-सा आरेख पेन, पेंसिल और लेखन सामग्री सबसे अच्छी तरह दिखाता है?",
 "कौन-सा आरेख चंद्रमा, सूर्य और तारे सबसे अच्छी तरह दिखाता है?",
 "गायक–नर्तक–अभिनेता आरेख में केवल गायक कितने हैं?",
 "उसी आरेख में ठीक दो गतिविधियाँ कितने करते हैं?",
 "उसी आरेख में कितने नर्तक अभिनेता नहीं हैं?",
 "60 के समूह में 35 हिंदी और 30 अंग्रेज़ी बोलते हैं; हर व्यक्ति कम से कम एक बोलता है। कितने दोनों बोलते हैं?",
 "120 लोग: 70 को क्रिकेट, 50 को फ़ुटबॉल, 20 को दोनों पसंद। कितनों को कोई भी पसंद नहीं?",
 "30 क्रिकेट, 25 हॉकी, 20 फ़ुटबॉल खेलते हैं; 10 क्रिकेट और हॉकी, 8 हॉकी और फ़ुटबॉल, 6 क्रिकेट और फ़ुटबॉल, 4 तीनों खेलते हैं। ठीक एक खेल कितने खेलते हैं?",
 "कौन-सा आरेख जानवर, बिल्लियाँ और कुत्ते सबसे अच्छी तरह दिखाता है?"],
 "उत्तर:", ["तीनों एक-दूसरे को काटते वृत्त", "एक वृत्त के अंदर दो अलग वृत्त", "सूर्य तारों के अंदर, चंद्रमा अलग", "12", "12 (5 + 4 + 3)",
             "14 (9 + 5)", "5", "20", "39 (18 + 11 + 10)", "एक वृत्त के अंदर दो अलग वृत्त"])}

<h2>समय रणनीति</h2>
{ul(["आरेख चुनने वाले प्रश्न: 15–20 सेकंड — हर जोड़ा तय कीजिए (अंदर / साझा / अलग) और चित्र मिलाइए।",
     "क्षेत्र वाले प्रश्न: बताई गई हर आकृति पर उंगली रखिए; 'केवल' और 'पर नहीं' ही उत्तर तय करते हैं।",
     "संख्या वाले प्रश्न: आरेख बनाकर बीच से भरिए; जोड़ों की संख्याएँ सीधे मत जोड़िए।"])}
"""

CHAPTER = {
  "slug": "venn-diagram", "subject": "reasoning",
  "title": {"en": "Venn Diagram — Tricky Notes", "hi": "वेन आरेख — ट्रिकी नोट्स"},
  "sub": {"en": "Choosing the diagram for three classes, reading regions, two-set and three-set numbers — rules, traps, solved examples and practice",
          "hi": "तीन वर्गों का आरेख चुनना, क्षेत्र पढ़ना, दो और तीन समुच्चय की संख्याएँ — नियम, जाल, हल उदाहरण और अभ्यास"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-venn-diagram-questions.html",
  "notes": "venn-diagram-notes.html", "hub": {"section": "reasoning", "name": "Venn Diagram", "icon": "⭕"},
  "caption": {
    "en": ["Some = overlap · All = inside · None = separate",
           "'Only' and 'but not' decide the region",
           "n(A or B) = A + B − both",
           "Three sets: fill the diagram from the centre out"],
    "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Which diagram best shows Haryana, India and World?", "hi": "कौन-सा आरेख हरियाणा, भारत और विश्व को सबसे अच्छी तरह दिखाता है?"},
     "o": ["Three separate circles", "Three circles one inside another", "Two overlapping, one separate", "One inside, one separate"], "a": 1,
     "e": "Haryana is inside India and India is inside the World."},
    {"q": {"en": "60 students: 35 take Hindi, 30 take English, all take at least one. How many take both?",
           "hi": "60 छात्र: 35 हिंदी, 30 अंग्रेज़ी लेते हैं, सभी कम से कम एक लेते हैं। कितने दोनों लेते हैं?"},
     "o": ["5", "10", "15", "25"], "a": 0, "e": "35 + 30 − 60 = 5."},
    {"q": {"en": "70 like tea, 50 like coffee and 20 like both. How many like only tea?",
           "hi": "70 को चाय, 50 को कॉफ़ी और 20 को दोनों पसंद हैं। कितनों को केवल चाय पसंद है?"},
     "o": ["50", "70", "30", "20"], "a": 0, "e": "Only tea = 70 − 20 = 50."}],
}
