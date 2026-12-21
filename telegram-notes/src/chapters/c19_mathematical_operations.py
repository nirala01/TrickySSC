from lib import *


def _tri(a, b, c, m, q=False):
    col = ORANGE if q else NAVY
    return ('<polygon points="50,8 94,90 6,90" fill="#fff3ea" stroke="#1F2A44" stroke-width="2.5"/>'
            f'<text x="50" y="44" font-size="17" font-weight="700" text-anchor="middle" fill="{NAVY}">{a}</text>'
            f'<text x="28" y="84" font-size="17" font-weight="700" text-anchor="middle" fill="{NAVY}">{b}</text>'
            f'<text x="72" y="84" font-size="17" font-weight="700" text-anchor="middle" fill="{NAVY}">{c}</text>'
            f'<text x="50" y="68" font-size="19" font-weight="700" text-anchor="middle" fill="{col}">{m}</text>')

TRI = svg_frames([_tri(3, 4, 5, 60), _tri(2, 6, 4, 48), _tri(5, 3, "?", 75, True)], ["1", "2", "3"], sz=84)

EN = f"""
{box("key","Where it comes","<b>SSC CGL / CHSL:</b> 1–2 questions in every Tier 1 shift — signs to be interchanged, * to be replaced with signs, symbols that stand for signs, and missing numbers in a figure. "
 "<b>UP Police Constable:</b> 30 questions in 21 papers (2018–2026), about <b>1–2 per paper</b>. "
 "<b>UP Police SI:</b> 84 questions in 27 papers (2021 and 2026), about <b>3 per paper</b> — balancing an equation and letters standing for signs are the favourites. "
 "Target time: <b>30–50 seconds per question</b>.")}

<h2>1. BODMAS first — every question depends on it</h2>
{table(["Order", "Operation", "Remember"], [
  ["1", "Brackets ( ) [ ] { }", "Innermost first"],
  ["2", "Orders: powers, roots", "2³ = 8, √49 = 7"],
  ["3", "Division and Multiplication", "Left to right, whichever comes first"],
  ["4", "Addition and Subtraction", "Left to right, whichever comes first"]])}
{box("trap","Trap","× does not come before ÷. 24 ÷ 4 × 2 = 6 × 2 = 12, not 24 ÷ 8 = 3. Work left to right inside the same level.")}

<h2>2. Type 1 — Letters or symbols stand for signs</h2>
{ul(["Rewrite the whole expression with real signs <b>before</b> calculating.",
     "Example: A = '+', B = '×', C = '−', D = '÷'. 18 D 3 A 4 B 5 C 7 → 18 ÷ 3 + 4 × 5 − 7.",
     "Word meanings: 'subtracted from' means the second number minus the first: 5 C 20 with C = 'subtracted from' = 20 − 5.",
     "Symbols as numbers (! = 6, @ = 4, # = 3): write the numbers in, then BODMAS."])}
{box("ex","Quick check","18 ÷ 3 + 4 × 5 − 7 = 6 + 20 − 7 = <b>19</b>.")}

<h2>3. Type 2 — Signs (and numbers) interchanged</h2>
{ul(["'If + and × are interchanged': write the new expression on paper, swapping each sign once. Don't swap twice.",
     "'Which two signs should be interchanged to make the equation correct?': try each option on the left side and compare with the right side.",
     "Signs and numbers swapped together (e.g. + and −, 6 and 4): do both swaps, then solve.",
     "Shortcut: look at the size of the answer. If the right side is small, the big number must be divided."])}
{box("trick","Quick check","(48 ÷ 4) − 5 + 6 = 9? It gives 13. Swap + and −, and 6 and 4 → (48 ÷ 6) + 5 − 4 = 8 + 5 − 4 = <b>9</b> ✓.")}

<h2>4. Type 3 — Replace * with signs (balance the equation)</h2>
{ul(["<b>One side form</b>: 48 * 6 * 7 * 15 with options like '÷ + ='. The '=' is one of the signs — its place is fixed by the option.",
     "<b>Two sides form</b>: 24 * 6 * 2 = 5 * 3 * 9. Fill the left side and the right side and check both are equal.",
     "Use the options, not trial of all 24 orders. Cut an option the moment one side fails.",
     "A quick filter: if the result must be a whole number, ÷ can only fall where it divides exactly."])}
{svg_chain([48, "÷", 6, "+", 7, "=", 15], label="Option '÷ + =' → 48 ÷ 6 + 7 = 8 + 7 = 15 ✓", box_w=36)}

<h2>5. Type 4 — Defined operations</h2>
{ul(["A new symbol is defined: a @ b = a² + b², a # b = a² − b², a ★ b = 2a + 3b.",
     "Solve brackets first: 3 @ (5 # 4) → 5 # 4 = 25 − 16 = 9 → 3 @ 9 = 9 + 81 = 90.",
     "Order matters: a ★ b and b ★ a can differ (2 ★ 3 = 13, 3 ★ 2 = 12).",
     "Step-by-step symbols ('+ means add 2 to the current number'): apply them one by one on the running total."])}

<h2>6. Type 5 — Pattern equations</h2>
{ul(["'If 3 # 4 = 25 and 5 # 12 = 169, then 6 # 8 = ?' — find the hidden rule from the given lines: here a² + b².",
     "Common hidden rules: a² + b², (a + b)², a × b + a, a² − b², (a + b) × (a − b), digits written side by side (4 # 3 = 712 → 4 + 3, 4 × 3).",
     "Test your rule on every given line, not just the first one."])}

<h2>7. Type 6 — Missing number in a figure or matrix</h2>
{TRI}
{ul(["The middle number is made from the outer numbers: product, sum, sum of squares, (a + b) × c…",
     "Triangle 1: 3 × 4 × 5 = 60 ✓; triangle 2: 2 × 6 × 4 = 48 ✓; so in triangle 3: 5 × 3 × ? = 75 → ? = <b>5</b>.",
     "In a 3 × 3 matrix, check rows first, then columns (row: a² + b² = c; column: a + b + c = 20…).",
     "Word problems in this chapter ('a mango costs ₹7, a guava ₹5…') are solved fastest by trying the options."])}

<h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["Calculating before replacing all signs", "Rewrite the full expression first"],
  ["× before ÷ (or + before −)", "Same level → left to right"],
  ["Swapping a sign back", "Each sign is changed once"],
  ["'Subtracted from'", "Means the second number minus the first"],
  ["Pattern checked on one line only", "Check every given line"]])}

<h2>Solved examples</h2>
<div class="keep">{box("key","Example 1 — Letters for signs","A = '+', B = '×', C = '−', D = '÷'. Find 18 D 3 A 4 B 5 C 7.")}
<p>18 ÷ 3 + 4 × 5 − 7 = 6 + 20 − 7 = <b>19</b>.</p></div>
<div class="keep">{box("key","Example 2 — Signs interchanged","If + and × are interchanged and ÷ and − are interchanged, find 12 × 4 − 2 + 3 ÷ 5.")}
<p>New expression: 12 + 4 ÷ 2 × 3 − 5 = 12 + 6 − 5 = <b>13</b>.</p></div>
<div class="keep">{box("key","Example 3 — Sign and number swap","Which swap makes (48 ÷ 4) − 5 + 6 = 9 correct?<br>(a) + and −, 6 and 4 (b) ÷ and ×, 4 and 5 (c) + and ÷, 6 and 4 (d) − and +, 5 and 6")}
<p>(a) (48 ÷ 6) + 5 − 4 = 9 ✓. (b) gives 242, (c) gives 52.75, (d) gives 13. Answer: <b>(a)</b>.</p></div>
<div class="keep">{box("key","Example 4 — Two-sided balance","24 * 6 * 2 = 5 * 3 * 9<br>(a) ÷ + × − (b) × − ÷ + (c) ÷ × + − (d) + ÷ − ×")}
<p>(a) 24 ÷ 6 + 2 = 6 and 5 × 3 − 9 = 6 ✓. Answer: <b>(a)</b>.</p></div>
<div class="keep">{box("key","Example 5 — One-sided balance","48 * 6 * 7 * 15<br>(a) × + = (b) ÷ + = (c) − × = (d) + ÷ =")}
<p>(b) 48 ÷ 6 + 7 = 15 ✓. Answer: <b>(b)</b>.</p></div>
<div class="keep">{box("key","Example 6 — Defined operations","a @ b = a² + b² and a # b = a² − b². Find 3 @ (5 # 4).")}
<p>5 # 4 = 25 − 16 = 9. 3 @ 9 = 9 + 81 = <b>90</b>.</p></div>
<div class="keep">{box("key","Example 7 — Pattern","If 3 # 4 = 25 and 5 # 12 = 169, then 6 # 8 = ?")}
<p>3² + 4² = 25, 5² + 12² = 169 → 6² + 8² = 36 + 64 = <b>100</b>.</p></div>
<div class="keep">{box("key","Example 8 — Missing number","In the three triangles above, the middle numbers are 60, 48 and 75. Find ?")}
<p>Middle = product of the corners. 5 × 3 × ? = 75 → ? = <b>5</b>.</p></div>

<h2 class="pb">Practice questions</h2>
{practice([
 "P = '+', Q = '×', R = '−', S = '÷'. Find 9 Q 6 S 3 P 8 R 5.",
 "If + means ×, × means −, − means ÷ and ÷ means +, find 8 + 3 × 12 − 4 ÷ 2.",
 "Choose the signs for 7 * 6 * 2 * 40: (a) × − = (b) + × = (c) × + = (d) − × =",
 "a ★ b = 2a + 3b. Find (2 ★ 3) ★ 1.",
 "If 2 # 3 = 13 and 4 # 5 = 41, then 6 # 7 = ?",
 "If $ = 8, % = 3 and & = 5, find $ + % × & − 10.",
 "Which two signs should be interchanged to make 16 ÷ 4 + 3 × 2 − 5 = 9 correct? (a) ÷ and × (b) + and − (c) × and + (d) ÷ and +",
 "18 * 3 * 4 = 2 * 7 * 4: (a) ÷ + × − (b) + × ÷ − (c) × ÷ − + (d) ÷ × + +",
 "Rows: (3, 4, 25), (5, 12, 169), (8, 6, ?). Find ?",
 "A mango costs ₹7 and a guava ₹5. A woman buys 7 fruits for ₹43. How many mangoes did she buy?"],
 "Answers:", ["21", "23", "(a) 7 × 6 − 2 = 40", "29", "85 (a² + b²)", "13", "(c) → 16 ÷ 4 × 3 + 2 − 5 = 9", "(a) 10 = 10", "100", "4 mangoes (and 3 guavas)"])}

<h2>Time strategy</h2>
{ul(["These are calculation questions — 30–50 seconds. Rewrite the signs neatly in one line; most mistakes are copying mistakes.",
     "With options, test the easiest option first and cut fast; you rarely need to check all four.",
     "If a question takes over a minute, mark it and come back — don't let BODMAS eat your time."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL / CHSL:</b> हर Tier 1 शिफ्ट में 1–2 प्रश्न — चिह्नों की अदला-बदली, * की जगह चिह्न लगाना, चिह्नों के लिए प्रतीक, और आकृति में लुप्त संख्या। "
 "<b>UP पुलिस कांस्टेबल:</b> 21 पेपर (2018–2026) में 30 प्रश्न, लगभग <b>हर पेपर में 1–2</b>। "
 "<b>UP पुलिस SI:</b> 27 पेपर (2021 और 2026) में 84 प्रश्न, लगभग <b>हर पेपर में 3</b> — समीकरण संतुलित करना और चिह्नों के लिए अक्षर सबसे ज़्यादा आते हैं। "
 "लक्ष्य समय: <b>हर प्रश्न 30–50 सेकंड</b>।")}

<h2>1. पहले BODMAS — हर प्रश्न इसी पर टिका है</h2>
{table(["क्रम", "संक्रिया", "याद रखें"], [
  ["1", "कोष्ठक ( ) [ ] { }", "सबसे अंदर वाला पहले"],
  ["2", "घात और मूल", "2³ = 8, √49 = 7"],
  ["3", "भाग और गुणा", "बाएँ से दाएँ, जो पहले आए"],
  ["4", "जोड़ और घटाव", "बाएँ से दाएँ, जो पहले आए"]])}
{box("trap","जाल","× हमेशा ÷ से पहले नहीं आता। 24 ÷ 4 × 2 = 6 × 2 = 12, न कि 24 ÷ 8 = 3। एक ही स्तर पर बाएँ से दाएँ चलिए।")}

<h2>2. प्रकार 1 — चिह्नों के लिए अक्षर या प्रतीक</h2>
{ul(["गणना से <b>पहले</b> पूरा व्यंजक असली चिह्नों से दोबारा लिखिए।",
     "उदाहरण: A = '+', B = '×', C = '−', D = '÷'। 18 D 3 A 4 B 5 C 7 → 18 ÷ 3 + 4 × 5 − 7।",
     "शब्दों के अर्थ: 'में से घटाया' (subtracted from) का अर्थ है दूसरी संख्या में से पहली: C = 'subtracted from' हो तो 5 C 20 = 20 − 5।",
     "संख्याओं के लिए प्रतीक (! = 6, @ = 4, # = 3): संख्याएँ रखिए, फिर BODMAS।"])}
{box("ex","त्वरित जाँच","18 ÷ 3 + 4 × 5 − 7 = 6 + 20 − 7 = <b>19</b>।")}

<h2>3. प्रकार 2 — चिह्नों (और संख्याओं) की अदला-बदली</h2>
{ul(["'यदि + और × आपस में बदल दिए जाएँ': नया व्यंजक कागज़ पर लिखिए, हर चिह्न एक ही बार बदलिए। दोबारा मत बदलिए।",
     "'कौन-से दो चिह्न बदलने पर समीकरण सही होगा?': हर विकल्प बाएँ पक्ष पर लगाइए और दाएँ पक्ष से मिलाइए।",
     "चिह्न और संख्या दोनों बदलें (जैसे + और −, 6 और 4): दोनों बदलाव कीजिए, फिर हल कीजिए।",
     "शॉर्टकट: उत्तर का आकार देखिए। दायाँ पक्ष छोटा हो तो बड़ी संख्या में भाग लगा होगा।"])}
{box("trick","त्वरित जाँच","(48 ÷ 4) − 5 + 6 = 9? इससे 13 आता है। + और −, तथा 6 और 4 बदलिए → (48 ÷ 6) + 5 − 4 = 8 + 5 − 4 = <b>9</b> ✓।")}

<h2>4. प्रकार 3 — * की जगह चिह्न (समीकरण संतुलित कीजिए)</h2>
{ul(["<b>एक पक्ष वाला रूप</b>: 48 * 6 * 7 * 15 और विकल्प '÷ + =' जैसे। '=' भी एक चिह्न है — उसका स्थान विकल्प तय करता है।",
     "<b>दो पक्ष वाला रूप</b>: 24 * 6 * 2 = 5 * 3 * 9। बायाँ और दायाँ पक्ष भरकर देखिए कि दोनों बराबर हैं।",
     "सभी 24 क्रम मत आज़माइए, विकल्पों का उपयोग कीजिए। एक पक्ष गलत होते ही विकल्प काटिए।",
     "जल्दी छँटाई: परिणाम पूर्ण संख्या होना हो, तो ÷ वहीं लगेगा जहाँ पूरा भाग जाए।"])}
{svg_chain([48, "÷", 6, "+", 7, "=", 15], label="विकल्प '÷ + =' → 48 ÷ 6 + 7 = 8 + 7 = 15 ✓", box_w=36)}

<h2>5. प्रकार 4 — परिभाषित संक्रियाएँ</h2>
{ul(["नया प्रतीक परिभाषित होता है: a @ b = a² + b², a # b = a² − b², a ★ b = 2a + 3b।",
     "पहले कोष्ठक हल कीजिए: 3 @ (5 # 4) → 5 # 4 = 25 − 16 = 9 → 3 @ 9 = 9 + 81 = 90।",
     "क्रम महत्वपूर्ण है: a ★ b और b ★ a अलग हो सकते हैं (2 ★ 3 = 13, 3 ★ 2 = 12)।",
     "कदम-दर-कदम प्रतीक ('+ का अर्थ है वर्तमान संख्या में 2 जोड़ो'): चलते हुए योग पर एक-एक करके लगाइए।"])}

<h2>6. प्रकार 5 — पैटर्न वाले समीकरण</h2>
{ul(["'यदि 3 # 4 = 25 और 5 # 12 = 169, तो 6 # 8 = ?' — दी गई पंक्तियों से छिपा नियम निकालिए: यहाँ a² + b²।",
     "आम छिपे नियम: a² + b², (a + b)², a × b + a, a² − b², (a + b) × (a − b), अंक साथ-साथ लिखे (4 # 3 = 712 → 4 + 3, 4 × 3)।",
     "अपना नियम केवल पहली नहीं, हर दी गई पंक्ति पर जाँचिए।"])}

<h2>7. प्रकार 6 — आकृति या आव्यूह में लुप्त संख्या</h2>
{TRI}
{ul(["बीच की संख्या बाहरी संख्याओं से बनती है: गुणनफल, योग, वर्गों का योग, (a + b) × c…",
     "त्रिभुज 1: 3 × 4 × 5 = 60 ✓; त्रिभुज 2: 2 × 6 × 4 = 48 ✓; तो त्रिभुज 3 में: 5 × 3 × ? = 75 → ? = <b>5</b>।",
     "3 × 3 आव्यूह में पहले पंक्तियाँ जाँचिए, फिर स्तंभ (पंक्ति: a² + b² = c; स्तंभ: a + b + c = 20…)।",
     "इस अध्याय के शाब्दिक प्रश्न ('एक आम ₹7 का, एक अमरूद ₹5 का…') विकल्प लगाकर सबसे जल्दी हल होते हैं।"])}

<h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["सभी चिह्न बदले बिना गणना", "पहले पूरा व्यंजक दोबारा लिखिए"],
  ["÷ से पहले × (या − से पहले +)", "एक ही स्तर → बाएँ से दाएँ"],
  ["चिह्न को वापस बदल देना", "हर चिह्न एक ही बार बदलता है"],
  ["'में से घटाया'", "दूसरी संख्या में से पहली"],
  ["पैटर्न केवल एक पंक्ति पर जाँचा", "हर पंक्ति पर जाँचिए"]])}

<h2>हल उदाहरण</h2>
<div class="keep">{box("key","उदाहरण 1 — चिह्नों के लिए अक्षर","A = '+', B = '×', C = '−', D = '÷'। 18 D 3 A 4 B 5 C 7 का मान ज्ञात कीजिए।")}
<p>18 ÷ 3 + 4 × 5 − 7 = 6 + 20 − 7 = <b>19</b>।</p></div>
<div class="keep">{box("key","उदाहरण 2 — चिह्नों की अदला-बदली","यदि + और × आपस में बदल दिए जाएँ तथा ÷ और − आपस में बदल दिए जाएँ, तो 12 × 4 − 2 + 3 ÷ 5 का मान क्या होगा?")}
<p>नया व्यंजक: 12 + 4 ÷ 2 × 3 − 5 = 12 + 6 − 5 = <b>13</b>।</p></div>
<div class="keep">{box("key","उदाहरण 3 — चिह्न और संख्या की अदला-बदली","कौन-सा बदलाव (48 ÷ 4) − 5 + 6 = 9 को सही करेगा?<br>(a) + और −, 6 और 4 (b) ÷ और ×, 4 और 5 (c) + और ÷, 6 और 4 (d) − और +, 5 और 6")}
<p>(a) (48 ÷ 6) + 5 − 4 = 9 ✓। (b) से 242, (c) से 52.75, (d) से 13 आता है। उत्तर: <b>(a)</b>।</p></div>
<div class="keep">{box("key","उदाहरण 4 — दो पक्ष संतुलन","24 * 6 * 2 = 5 * 3 * 9<br>(a) ÷ + × − (b) × − ÷ + (c) ÷ × + − (d) + ÷ − ×")}
<p>(a) 24 ÷ 6 + 2 = 6 और 5 × 3 − 9 = 6 ✓। उत्तर: <b>(a)</b>।</p></div>
<div class="keep">{box("key","उदाहरण 5 — एक पक्ष संतुलन","48 * 6 * 7 * 15<br>(a) × + = (b) ÷ + = (c) − × = (d) + ÷ =")}
<p>(b) 48 ÷ 6 + 7 = 15 ✓। उत्तर: <b>(b)</b>।</p></div>
<div class="keep">{box("key","उदाहरण 6 — परिभाषित संक्रियाएँ","a @ b = a² + b² और a # b = a² − b²। 3 @ (5 # 4) ज्ञात कीजिए।")}
<p>5 # 4 = 25 − 16 = 9। 3 @ 9 = 9 + 81 = <b>90</b>।</p></div>
<div class="keep">{box("key","उदाहरण 7 — पैटर्न","यदि 3 # 4 = 25 और 5 # 12 = 169, तो 6 # 8 = ?")}
<p>3² + 4² = 25, 5² + 12² = 169 → 6² + 8² = 36 + 64 = <b>100</b>।</p></div>
<div class="keep">{box("key","उदाहरण 8 — लुप्त संख्या","ऊपर के तीन त्रिभुजों में बीच की संख्याएँ 60, 48 और 75 हैं। ? ज्ञात कीजिए।")}
<p>बीच की संख्या = कोनों का गुणनफल। 5 × 3 × ? = 75 → ? = <b>5</b>।</p></div>

<h2 class="pb">अभ्यास प्रश्न</h2>
{practice([
 "P = '+', Q = '×', R = '−', S = '÷'। 9 Q 6 S 3 P 8 R 5 ज्ञात कीजिए।",
 "यदि + का अर्थ ×, × का अर्थ −, − का अर्थ ÷ और ÷ का अर्थ + हो, तो 8 + 3 × 12 − 4 ÷ 2 = ?",
 "7 * 6 * 2 * 40 के लिए चिह्न चुनिए: (a) × − = (b) + × = (c) × + = (d) − × =",
 "a ★ b = 2a + 3b। (2 ★ 3) ★ 1 ज्ञात कीजिए।",
 "यदि 2 # 3 = 13 और 4 # 5 = 41, तो 6 # 7 = ?",
 "यदि $ = 8, % = 3 और & = 5, तो $ + % × & − 10 ज्ञात कीजिए।",
 "कौन-से दो चिह्न बदलने पर 16 ÷ 4 + 3 × 2 − 5 = 9 सही होगा? (a) ÷ और × (b) + और − (c) × और + (d) ÷ और +",
 "18 * 3 * 4 = 2 * 7 * 4: (a) ÷ + × − (b) + × ÷ − (c) × ÷ − + (d) ÷ × + +",
 "पंक्तियाँ: (3, 4, 25), (5, 12, 169), (8, 6, ?)। ? ज्ञात कीजिए।",
 "एक आम ₹7 और एक अमरूद ₹5 का है। एक महिला ₹43 में 7 फल खरीदती है। उसने कितने आम खरीदे?"],
 "उत्तर:", ["21", "23", "(a) 7 × 6 − 2 = 40", "29", "85 (a² + b²)", "13", "(c) → 16 ÷ 4 × 3 + 2 − 5 = 9", "(a) 10 = 10", "100", "4 आम (और 3 अमरूद)"])}

<h2>समय रणनीति</h2>
{ul(["ये गणना वाले प्रश्न हैं — 30–50 सेकंड। चिह्न एक पंक्ति में साफ़ दोबारा लिखिए; ज़्यादातर गलतियाँ नकल करने में होती हैं।",
     "विकल्प हों तो सबसे आसान विकल्प पहले जाँचिए और जल्दी काटिए; चारों जाँचने की ज़रूरत कम पड़ती है।",
     "कोई प्रश्न एक मिनट से ज़्यादा ले, तो मार्क करके आगे बढ़िए — BODMAS को समय मत खाने दीजिए।"])}
"""

CHAPTER = {
  "slug": "mathematical-operations", "subject": "reasoning",
  "title": {"en": "Mathematical Operations — Tricky Notes", "hi": "गणितीय संक्रियाएँ — ट्रिकी नोट्स"},
  "sub": {"en": "BODMAS, letters for signs, interchanged signs, balancing with * signs, defined operations, pattern equations and missing numbers — rules, traps, solved examples and practice",
          "hi": "BODMAS, चिह्नों के लिए अक्षर, चिह्नों की अदला-बदली, * से संतुलन, परिभाषित संक्रियाएँ, पैटर्न समीकरण और लुप्त संख्या — नियम, जाल, हल उदाहरण और अभ्यास"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-mathematical-operations-questions.html",
  "notes": "mathematical-operations-notes.html", "hub": {"section": "reasoning", "name": "Mathematical Operations & Missing Number", "icon": "➗"},
  "caption": {
    "en": ["Rewrite ALL signs first, then calculate",
           "÷ and × are equal: go left to right",
           "Balance with options — cut as soon as one side fails",
           "Pattern sums: test the rule on every given line"],
    "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "A = '+', B = '−', C = '×', D = '÷'. Find 20 D 4 A 3 C 2 B 1.",
           "hi": "A = '+', B = '−', C = '×', D = '÷'। 20 D 4 A 3 C 2 B 1 ज्ञात कीजिए।"},
     "o": ["8", "9", "10", "11"], "a": 2, "e": "20 ÷ 4 + 3 × 2 − 1 = 5 + 6 − 1 = 10."},
    {"q": {"en": "If a @ b = a² − b², find 7 @ 5.", "hi": "यदि a @ b = a² − b², तो 7 @ 5 ज्ञात कीजिए।"},
     "o": ["4", "12", "24", "74"], "a": 2, "e": "49 − 25 = 24."},
    {"q": {"en": "Choose the signs to balance 9 * 3 * 4 * 31.", "hi": "9 * 3 * 4 * 31 को संतुलित करने वाले चिह्न चुनिए।"},
     "o": ["× + =", "+ × =", "÷ + =", "× − ="], "a": 0, "e": "9 × 3 + 4 = 27 + 4 = 31."}],
}
