from lib import *

N_ = "#1F2A44"; O_ = "#F26B1D"


def draw(segs, labels=(), unit=22, w=520, ox=None, oy=10, h=None, cap=""):
    xs = [p[0] for s in segs for p in s]; ys = [p[1] for s in segs for p in s]
    W = (max(xs) - min(xs)) * unit; H = (max(ys) - min(ys)) * unit
    ox = (w - W) / 2 - min(xs) * unit if ox is None else ox; oy = oy - min(ys) * unit
    s = [f'<line x1="{ox+a[0]*unit:.1f}" y1="{oy+a[1]*unit:.1f}" x2="{ox+b[0]*unit:.1f}" y2="{oy+b[1]*unit:.1f}" stroke="{N_}" stroke-width="2.2"/>' for a, b in segs]
    for (x, y, t) in labels:
        s.append(f'<text x="{ox+x*unit:.1f}" y="{oy+y*unit:.1f}" font-size="12" font-weight="700" text-anchor="middle" fill="{O_}">{t}</text>')
    hh = h or (H + 20 + (18 if cap else 0))
    if cap:
        s.append(f'<text x="{w/2}" y="{hh-6}" font-size="11" text-anchor="middle" fill="{GREY}">{cap}</text>')
    return svg_shape("".join(s), w, hh)


def grid(m, n, unit=26, cap=""):
    segs = [((0, r), (n, r)) for r in range(m + 1)] + [((c, 0), (c, m)) for c in range(n + 1)]
    return draw(segs, unit=unit, cap=cap)


SQ = [((0, 0), (4, 0)), ((4, 0), (4, 4)), ((4, 4), (0, 4)), ((0, 4), (0, 0))]
DIAG = [((0, 0), (4, 4)), ((4, 0), (0, 4))]
MID = [((2, 0), (2, 4)), ((0, 2), (4, 2))]
DIAM = [((2, 0), (4, 2)), ((4, 2), (2, 4)), ((2, 4), (0, 2)), ((0, 2), (2, 0))]


def apex(n_inner, horiz=0, unit=22, cap=""):
    k = n_inner + 1; half = k
    A, B, C = (0, 0), (-half, 6), (half, 6)
    segs = [(A, B), (A, C), (B, C)] + [(A, (-half + 2 * i, 6)) for i in range(1, k)]
    for j in range(1, horiz + 1):
        y = 6 * j / (horiz + 1); segs.append(((-half * y / 6, y), (half * y / 6, y)))
    return draw(segs, unit=unit, cap=cap)


G44_EN = grid(4, 4, cap="4 × 4 grid")
G44_HI = grid(4, 4, cap="4 × 4 जाल")
G34 = grid(3, 4, unit=24)
G23 = grid(2, 3, unit=30)
T3_EN = apex(3, cap="3 lines from the top → base in 4 parts")
T3_HI = apex(3, cap="ऊपर से 3 रेखाएँ → आधार 4 भागों में")
T3H = apex(3, horiz=1)
SQD = draw(SQ + DIAG, unit=26)
SQDM = draw(SQ + DIAG + MID, unit=24)
SQDD = draw(SQ + DIAM + DIAG, unit=28)
MED = draw([((0, 6), (8, 6)), ((8, 6), (4, 0)), ((4, 0), (0, 6)), ((0, 6), (6, 3)), ((8, 6), (2, 3)), ((4, 0), (4, 6))], unit=18)

SUMSQ = table(["n × n grid", "2 × 2", "3 × 3", "4 × 4", "5 × 5", "8 × 8 (chessboard)"], [
  ["Squares = 1² + 2² + … + n²", "5", "14", "30", "55", "204"],
  ["Rectangles = [n(n+1)/2]²", "9", "36", "100", "225", "1296"]])
SUMSQ_HI = table(["n × n जाल", "2 × 2", "3 × 3", "4 × 4", "5 × 5", "8 × 8 (शतरंज)"], [
  ["वर्ग = 1² + 2² + … + n²", "5", "14", "30", "55", "204"],
  ["आयत = [n(n+1)/2]²", "9", "36", "100", "225", "1296"]])

EN = f"""
{box("key","Where it comes","<b>SSC CGL / CHSL:</b> about 1 question in a Tier 1 shift — count triangles or squares, or a paper-folding / embedded-figure picture. "
 "<b>UP Police Constable:</b> 26 questions in 21 papers (2018–2026), about <b>1 per paper</b> — counting figures plus a few paper-folding and embedded-figure questions. "
 "<b>UP Police SI:</b> 24 questions in 27 papers (2021 and 2026), about <b>1 per paper</b> — almost all are 'how many squares are there in the given figure'. "
 "Target time: <b>30–60 seconds per question</b>.")}

<h2>1. The golden method: count by size</h2>
{steps(["Name every point where lines meet (in your head or with tiny letters).",
        "Count the <b>smallest</b> pieces first.",
        "Then shapes made of <b>2 pieces</b>, then 3, 4… up to the whole figure.",
        "Add the counts. Never count by looking 'all over' — you will miss or double-count."])}
{box("trap","Trap","A shape must have straight sides that are really drawn. Two pieces that only touch at a corner do not make a bigger shape.")}

<h2>2. Type 1 — Squares in a grid</h2>
{G44_EN}
{SUMSQ}
{ul(["n × n grid: squares = 1² + 2² + … + n² (4 × 4 → 16 + 9 + 4 + 1 = 30).",
     "m × n grid (m &lt; n): squares = m·n + (m−1)(n−1) + (m−2)(n−2) + … (3 × 4 → 12 + 6 + 2 = 20).",
     "Rectangles in an m × n grid = C(m+1, 2) × C(n+1, 2) — this count includes the squares.",
     "UP SI figures often add extra lines or small squares to a grid: count the grid by the formula, then add the extra squares one size at a time."])}

<h2>3. Type 2 — Triangles with lines from one top point</h2>
{T3_EN}
{ul(["If the base is cut into n parts by lines from the top point, triangles = n(n + 1)/2. Here n = 4 → 10.",
     "If h horizontal lines also cross all the slanting lines, multiply by (h + 1): 10 × 2 = 20.",
     "Same rule for lines from one corner of a square or rectangle fan."])}

<h2>4. Type 3 — Squares with diagonals and inner shapes</h2>
{SQD}
{ul(["Square with both diagonals: 4 small + 4 half-square triangles = <b>8</b>.",
     "Square with both diagonals and both middle lines: <b>16</b> triangles.",
     "Triangle with its three medians (lines from each corner to the middle of the opposite side): <b>16</b> triangles.",
     "For any new figure, use the count-by-size method and write the totals in a small table."])}

<h2>5. Type 4 — Rectangles, lines and cubes</h2>
{ul(["<b>Rectangles</b>: choose 2 vertical lines and 2 horizontal lines → C(vertical, 2) × C(horizontal, 2).",
     "<b>Straight lines</b>: count horizontal, vertical and slanting lines separately; a line that runs straight through several points counts once.",
     "<b>Cubes in a stack</b>: count layer by layer from the top; include hidden cubes that must be there to support the ones you see."])}

<h2>6. Type 5 — Paper folding and punching</h2>
{ul(["Each fold doubles the layers, so one punch makes 2, 4, 8… holes after 1, 2, 3 folds.",
     "Unfold step by step: every hole is copied as a mirror image across the fold line.",
     "A punch exactly on a fold line makes one hole that opens into a bigger (double) hole."])}

<h2>7. Type 6 — Embedded (hidden) figures</h2>
{ul(["The given small figure appears inside one option <b>exactly as it is</b> — same size, same turn (not mirrored, not rotated unless the question allows).",
     "Look for its most unusual part (a sharp corner, a curve, a long line) and search for that first."])}

<h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["Missing the big shapes", "Count up to the whole figure"],
  ["Counting the same shape twice", "Count each size once, in order"],
  ["Rectangles vs squares", "Rectangle formula includes the squares"],
  ["Apex rule with horizontal lines", "Multiply by (number of horizontal lines + 1)"],
  ["Embedded figure turned", "It must appear in the same position"]])}

<h2>Solved examples</h2>
<div class="keep">{box("key","Example 1 — Squares in a 4 × 4 grid","How many squares are there in the 4 × 4 grid above?")}
<p>1 × 1: 16, 2 × 2: 9, 3 × 3: 4, 4 × 4: 1 → <b>30</b>.</p></div>
<div class="keep">{box("key","Example 2 — Squares in a 3 × 4 grid","How many squares are there in this figure?")}
{G34}
<p>1 × 1: 12, 2 × 2: 2 × 3 = 6, 3 × 3: 1 × 2 = 2 → <b>20</b>.</p></div>
<div class="keep">{box("key","Example 3 — Triangles from the top","How many triangles are there in the figure in section 3?")}
<p>The base is in 4 parts → 4 × 5 / 2 = <b>10</b>.</p></div>
<div class="keep">{box("key","Example 4 — With a horizontal line","How many triangles are there in this figure?")}
{T3H}
<p>10 triangles reach the base and 10 reach the horizontal line → 10 × 2 = <b>20</b>.</p></div>
<div class="keep">{box("key","Example 5 — Square with diagonals","How many triangles are there in the square with both diagonals (section 4)?")}
<p>4 smallest triangles + 4 triangles made of 2 pieces (half the square) = <b>8</b>.</p></div>
<div class="keep">{box("key","Example 6 — Square, inner diamond and diagonals","How many triangles are there in this figure?")}
{SQDD}
<p>Smallest corner triangles: 8. Pieces of the diamond: 4. Quarter-square triangles (2 corner pieces + 1 diamond piece): 4. Half-square triangles: 4. Total = 8 + 4 + 4 + 4 = <b>20</b>.</p></div>
<div class="keep">{box("key","Example 7 — Rectangles","How many rectangles (squares included) are there in a 2 × 3 grid?")}
{G23}
<p>3 horizontal lines and 4 vertical lines → C(3, 2) × C(4, 2) = 3 × 6 = <b>18</b> (8 of them are squares).</p></div>
<div class="keep">{box("key","Example 8 — Paper folding","A square sheet is folded in half and then in half again. One hole is punched through all layers. How many holes are there when it is opened?")}
<p>Two folds → 4 layers → <b>4</b> holes, placed as mirror images across both fold lines.</p></div>

<h2 class="pb" style="break-before:page">Practice questions</h2>
{practice([
 "How many squares are there in a 5 × 5 grid?",
 "How many squares and how many rectangles are there on a chessboard (8 × 8)?",
 "A triangle has 5 lines drawn from its top point to the base. How many triangles are there?",
 "In the same triangle, 2 horizontal lines cross all the slanting lines. How many triangles now?",
 f"How many triangles are there in a triangle with its three medians?{MED}",
 f"How many triangles are there in this square (diagonals and middle lines)?{SQDM}",
 "How many triangles are formed when only one diagonal is drawn in a square?",
 "A square sheet is folded once along a diagonal and one hole is punched in the folded triangle. How many holes are there when it is opened?",
 "How many rectangles are there in a 3 × 3 grid?",
 "How many squares are there in a 2 × 5 grid?"],
 "Answers:", ["55", "204 squares, 1296 rectangles", "21 (base in 6 parts)", "63 (21 × 3)", "16", "16", "2", "2", "36", "14 (10 + 4)"])}

<h2>Time strategy</h2>
{ul(["Formula figures (grids, apex fans): 15–20 seconds.",
     "Mixed figures: 45–60 seconds with the count-by-size table; if the figure is very busy, mark it and return.",
     "Check that your answer is among the options — if not, you missed a size group."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL / CHSL:</b> एक Tier 1 शिफ्ट में लगभग 1 प्रश्न — त्रिभुज या वर्ग गिनना, या कागज़ मोड़ने / छिपी आकृति वाला चित्र। "
 "<b>UP पुलिस कांस्टेबल:</b> 21 पेपर (2018–2026) में 26 प्रश्न, लगभग <b>हर पेपर में 1</b> — आकृतियों की गिनती और कुछ कागज़ मोड़ने व छिपी आकृति वाले प्रश्न। "
 "<b>UP पुलिस SI:</b> 27 पेपर (2021 और 2026) में 24 प्रश्न, लगभग <b>हर पेपर में 1</b> — लगभग सभी 'दी गई आकृति में कितने वर्ग हैं'। "
 "लक्ष्य समय: <b>हर प्रश्न 30–60 सेकंड</b>।")}

<h2>1. सुनहरा तरीका: आकार के अनुसार गिनिए</h2>
{steps(["जहाँ-जहाँ रेखाएँ मिलती हैं, उन बिंदुओं को नाम दीजिए (मन में या छोटे अक्षरों से)।",
        "पहले <b>सबसे छोटे</b> टुकड़े गिनिए।",
        "फिर <b>2 टुकड़ों</b> से बनी आकृतियाँ, फिर 3, 4… पूरी आकृति तक।",
        "गिनतियाँ जोड़िए। 'पूरी आकृति में इधर-उधर देखकर' कभी मत गिनिए — कुछ छूटेगा या दोबारा गिना जाएगा।"])}
{box("trap","जाल","आकृति की भुजाएँ सीधी और सच में खिंची होनी चाहिए। केवल कोने पर छूने वाले दो टुकड़े मिलकर बड़ी आकृति नहीं बनाते।")}

<h2>2. प्रकार 1 — जाल (ग्रिड) में वर्ग</h2>
{G44_HI}
{SUMSQ_HI}
{ul(["n × n जाल: वर्ग = 1² + 2² + … + n² (4 × 4 → 16 + 9 + 4 + 1 = 30)।",
     "m × n जाल (m &lt; n): वर्ग = m·n + (m−1)(n−1) + (m−2)(n−2) + … (3 × 4 → 12 + 6 + 2 = 20)।",
     "m × n जाल में आयत = C(m+1, 2) × C(n+1, 2) — इस गिनती में वर्ग भी शामिल हैं।",
     "UP SI की आकृतियों में अक्सर जाल में अतिरिक्त रेखाएँ या छोटे वर्ग होते हैं: जाल को सूत्र से गिनिए, फिर अतिरिक्त वर्ग एक-एक आकार करके जोड़िए।"])}

<h2>3. प्रकार 2 — एक शीर्ष बिंदु से खिंची रेखाओं वाले त्रिभुज</h2>
{T3_HI}
{ul(["यदि शीर्ष से खिंची रेखाएँ आधार को n भागों में बाँटें, तो त्रिभुज = n(n + 1)/2। यहाँ n = 4 → 10।",
     "यदि h क्षैतिज रेखाएँ सभी तिरछी रेखाओं को काटें, तो (h + 1) से गुणा कीजिए: 10 × 2 = 20।",
     "वर्ग या आयत के एक कोने से खिंची रेखाओं पर भी यही नियम।"])}

<h2>4. प्रकार 3 — विकर्ण और भीतरी आकृतियों वाले वर्ग</h2>
{SQD}
{ul(["दोनों विकर्णों वाला वर्ग: 4 छोटे + 4 आधे-वर्ग वाले त्रिभुज = <b>8</b>।",
     "दोनों विकर्ण और दोनों मध्य रेखाओं वाला वर्ग: <b>16</b> त्रिभुज।",
     "तीनों माध्यिकाओं वाला त्रिभुज (हर कोने से सामने की भुजा के मध्य तक रेखा): <b>16</b> त्रिभुज।",
     "किसी भी नई आकृति के लिए आकार-अनुसार तरीका लगाइए और योग एक छोटी तालिका में लिखिए।"])}

<h2>5. प्रकार 4 — आयत, रेखाएँ और घन</h2>
{ul(["<b>आयत</b>: 2 खड़ी और 2 पड़ी रेखाएँ चुनिए → C(खड़ी, 2) × C(पड़ी, 2)।",
     "<b>सीधी रेखाएँ</b>: पड़ी, खड़ी और तिरछी रेखाएँ अलग गिनिए; कई बिंदुओं से सीधी गुज़रने वाली रेखा एक ही गिनी जाती है।",
     "<b>ढेर में घन</b>: ऊपर से परत-दर-परत गिनिए; दिखने वाले घनों को सहारा देने वाले छिपे घन भी जोड़िए।"])}

<h2>6. प्रकार 5 — कागज़ मोड़ना और छेद करना</h2>
{ul(["हर मोड़ परतें दोगुनी करता है, इसलिए 1, 2, 3 मोड़ के बाद एक छेद से 2, 4, 8… छेद बनते हैं।",
     "कदम-दर-कदम खोलिए: हर छेद मोड़ रेखा के पार दर्पण प्रतिबिंब की तरह दोहराया जाता है।",
     "ठीक मोड़ रेखा पर किया छेद खुलने पर एक बड़ा (दोहरा) छेद बनता है।"])}

<h2>7. प्रकार 6 — छिपी (अंतर्निहित) आकृतियाँ</h2>
{ul(["दी गई छोटी आकृति किसी विकल्प में <b>बिल्कुल वैसी ही</b> दिखती है — वही आकार, वही दिशा (न दर्पण, न घूमी, जब तक प्रश्न अनुमति न दे)।",
     "उसका सबसे अलग भाग (नुकीला कोना, वक्र, लंबी रेखा) पहचानिए और पहले उसे खोजिए।"])}

<h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["बड़ी आकृतियाँ छोड़ देना", "पूरी आकृति तक गिनिए"],
  ["एक आकृति दो बार गिनना", "हर आकार एक बार, क्रम से"],
  ["आयत बनाम वर्ग", "आयत के सूत्र में वर्ग शामिल हैं"],
  ["क्षैतिज रेखाओं के साथ शीर्ष नियम", "(क्षैतिज रेखाएँ + 1) से गुणा"],
  ["छिपी आकृति घूमी हुई", "वह उसी दिशा में होनी चाहिए"]])}

<h2>हल उदाहरण</h2>
<div class="keep">{box("key","उदाहरण 1 — 4 × 4 जाल में वर्ग","ऊपर के 4 × 4 जाल में कितने वर्ग हैं?")}
<p>1 × 1: 16, 2 × 2: 9, 3 × 3: 4, 4 × 4: 1 → <b>30</b>।</p></div>
<div class="keep">{box("key","उदाहरण 2 — 3 × 4 जाल में वर्ग","इस आकृति में कितने वर्ग हैं?")}
{G34}
<p>1 × 1: 12, 2 × 2: 2 × 3 = 6, 3 × 3: 1 × 2 = 2 → <b>20</b>।</p></div>
<div class="keep">{box("key","उदाहरण 3 — शीर्ष से त्रिभुज","भाग 3 की आकृति में कितने त्रिभुज हैं?")}
<p>आधार 4 भागों में → 4 × 5 / 2 = <b>10</b>।</p></div>
<div class="keep">{box("key","उदाहरण 4 — एक क्षैतिज रेखा के साथ","इस आकृति में कितने त्रिभुज हैं?")}
{T3H}
<p>10 त्रिभुज आधार तक और 10 क्षैतिज रेखा तक → 10 × 2 = <b>20</b>।</p></div>
<div class="keep">{box("key","उदाहरण 5 — विकर्णों वाला वर्ग","दोनों विकर्णों वाले वर्ग (भाग 4) में कितने त्रिभुज हैं?")}
<p>4 सबसे छोटे त्रिभुज + 2 टुकड़ों से बने 4 त्रिभुज (आधा वर्ग) = <b>8</b>।</p></div>
<div class="keep">{box("key","उदाहरण 6 — वर्ग, भीतरी समचतुर्भुज और विकर्ण","इस आकृति में कितने त्रिभुज हैं?")}
{SQDD}
<p>कोनों के सबसे छोटे त्रिभुज: 8। समचतुर्भुज के टुकड़े: 4। चौथाई-वर्ग वाले त्रिभुज (कोने के 2 टुकड़े + समचतुर्भुज का 1 टुकड़ा): 4। आधे-वर्ग वाले त्रिभुज: 4। कुल = 8 + 4 + 4 + 4 = <b>20</b>।</p></div>
<div class="keep">{box("key","उदाहरण 7 — आयत","2 × 3 जाल में कितने आयत (वर्ग सहित) हैं?")}
{G23}
<p>3 पड़ी और 4 खड़ी रेखाएँ → C(3, 2) × C(4, 2) = 3 × 6 = <b>18</b> (इनमें 8 वर्ग हैं)।</p></div>
<div class="keep">{box("key","उदाहरण 8 — कागज़ मोड़ना","एक वर्गाकार कागज़ को आधा मोड़ा गया और फिर आधा। सभी परतों में एक छेद किया गया। खोलने पर कितने छेद होंगे?")}
<p>दो मोड़ → 4 परतें → <b>4</b> छेद, दोनों मोड़ रेखाओं के पार दर्पण की तरह।</p></div>

<h2 class="pb">अभ्यास प्रश्न</h2>
{practice([
 "5 × 5 जाल में कितने वर्ग हैं?",
 "शतरंज की बिसात (8 × 8) में कितने वर्ग और कितने आयत हैं?",
 "एक त्रिभुज के शीर्ष से आधार तक 5 रेखाएँ खींची गई हैं। कितने त्रिभुज हैं?",
 "उसी त्रिभुज में 2 क्षैतिज रेखाएँ सभी तिरछी रेखाओं को काटती हैं। अब कितने त्रिभुज हैं?",
 f"तीनों माध्यिकाओं वाले त्रिभुज में कितने त्रिभुज हैं?{MED}",
 f"इस वर्ग (विकर्ण और मध्य रेखाएँ) में कितने त्रिभुज हैं?{SQDM}",
 "वर्ग में केवल एक विकर्ण खींचने पर कितने त्रिभुज बनते हैं?",
 "एक वर्गाकार कागज़ को एक विकर्ण पर मोड़कर बने त्रिभुज में एक छेद किया गया। खोलने पर कितने छेद होंगे?",
 "3 × 3 जाल में कितने आयत हैं?",
 "2 × 5 जाल में कितने वर्ग हैं?"],
 "उत्तर:", ["55", "204 वर्ग, 1296 आयत", "21 (आधार 6 भागों में)", "63 (21 × 3)", "16", "16", "2", "2", "36", "14 (10 + 4)"])}

<h2>समय रणनीति</h2>
{ul(["सूत्र वाली आकृतियाँ (जाल, शीर्ष से रेखाएँ): 15–20 सेकंड।",
     "मिश्रित आकृतियाँ: आकार-अनुसार तालिका के साथ 45–60 सेकंड; आकृति बहुत भरी हो तो मार्क करके बाद में लौटिए।",
     "देखिए कि आपका उत्तर विकल्पों में है — न हो तो किसी आकार का समूह छूट गया है।"])}
"""

CHAPTER = {
  "slug": "counting-figures", "subject": "reasoning",
  "title": {"en": "Counting Figures — Tricky Notes", "hi": "आकृतियों की गिनती — ट्रिकी नोट्स"},
  "sub": {"en": "Squares in grids, triangles from one point, squares with diagonals, rectangles, paper folding and embedded figures — rules, traps, solved examples and practice",
          "hi": "जाल में वर्ग, एक बिंदु से त्रिभुज, विकर्णों वाले वर्ग, आयत, कागज़ मोड़ना और छिपी आकृतियाँ — नियम, जाल, हल उदाहरण और अभ्यास"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-paper-folding-embedded-figures-questions.html",
  "notes": "counting-figures-notes.html", "hub": {"section": "reasoning", "name": "Counting Figures, Paper Folding & Embedded Figures", "icon": "🔺"},
  "caption": {
    "en": ["Count by size: smallest first, then 2, 3… pieces",
           "n × n grid squares = 1² + 2² + … + n²",
           "Lines from the top: n(n+1)/2 triangles",
           "Each paper fold doubles the holes"],
    "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "How many squares are there in a 4 × 4 grid?", "hi": "4 × 4 जाल में कितने वर्ग हैं?"},
     "o": ["16", "25", "30", "36"], "a": 2, "e": "16 + 9 + 4 + 1 = 30."},
    {"q": {"en": "A triangle has 3 lines from its top point to the base. How many triangles are there?",
           "hi": "एक त्रिभुज के शीर्ष से आधार तक 3 रेखाएँ हैं। कितने त्रिभुज हैं?"},
     "o": ["6", "8", "10", "12"], "a": 2, "e": "The base is in 4 parts: 4 × 5 / 2 = 10."},
    {"q": {"en": "How many triangles are there in a square with both diagonals drawn?", "hi": "दोनों विकर्णों वाले वर्ग में कितने त्रिभुज हैं?"},
     "o": ["4", "6", "8", "10"], "a": 2, "e": "4 small triangles + 4 half-square triangles = 8."}],
}
