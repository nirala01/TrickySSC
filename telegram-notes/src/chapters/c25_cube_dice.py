from lib import *

NET_CROSS = svg_net([(1, 0, "A"), (0, 1, "B"), (1, 1, "C"), (2, 1, "D"), (3, 1, "E"), (1, 2, "F")])
NET_Z = svg_net([(0, 0, "1"), (1, 0, "2"), (1, 1, "3"), (2, 1, "4"), (2, 2, "5"), (3, 2, "6")])
NET_P3 = svg_net([(0, 0, "P"), (0, 1, "Q"), (1, 1, "R"), (2, 1, "S"), (3, 1, "T"), (3, 2, "U")], sz=30)
NET_P10 = svg_net([(0, 0, "@"), (1, 0, "#"), (2, 0, "$"), (2, 1, "%"), (3, 1, "&amp;"), (4, 1, "*")], sz=30)
V_TWO = svg_dice([("1", "2", "3"), ("1", "5", "2")], captions=["(i)", "(ii)"])
V_SAME = svg_dice([("1", "2", "3"), ("1", "6", "5")], captions=["(i)", "(ii)"])
V_THREE = svg_dice([("P", "Q", "R"), ("P", "R", "U"), ("Q", "P", "T")], captions=["(i)", "(ii)", "(iii)"])
V_P6 = svg_dice([("1", "3", "6"), ("1", "2", "3")], captions=["(i)", "(ii)"], a=36)
CUBE_EN = svg_grid_cube(4, "4 × 4 × 4 painted cube: dark = 3 faces, light = 2 faces, pale = 1 face (front view)")
CUBE_HI = svg_grid_cube(4, "4 × 4 × 4 रंगा घन: गहरा = 3 फलक, हल्का = 2 फलक, फीका = 1 फलक (सामने से)")

PAINT_EN = table(["Small cubes with", "Formula (n × n × n cube)", "n = 3", "n = 4", "n = 5"], [
  ["3 faces painted (corners)", "8", "8", "8", "8"],
  ["2 faces painted (edges)", "12 (n − 2)", "12", "24", "36"],
  ["1 face painted", "6 (n − 2)²", "6", "24", "54"],
  ["No face painted (inside)", "(n − 2)³", "1", "8", "27"],
  ["Total", "n³", "27", "64", "125"]])
PAINT_HI = table(["छोटे घन जिनके", "सूत्र (n × n × n घन)", "n = 3", "n = 4", "n = 5"], [
  ["3 फलक रंगे (कोने)", "8", "8", "8", "8"],
  ["2 फलक रंगे (किनारे)", "12 (n − 2)", "12", "24", "36"],
  ["1 फलक रंगा", "6 (n − 2)²", "6", "24", "54"],
  ["कोई फलक नहीं रंगा (अंदर)", "(n − 2)³", "1", "8", "27"],
  ["कुल", "n³", "27", "64", "125"]])

EN = f"""
{box("key","Where it comes","<b>SSC CGL / CHSL:</b> about 1 question in a Tier 1 shift — opposite face from two or three dice pictures, or from a net (the open sheet that folds into a cube). "
 "<b>UP Police Constable:</b> 12 questions in 21 papers (2018–2026) — dice, cube nets and box sheets. "
 "<b>UP Police SI:</b> 23 questions in 27 papers (2021 and 2026), about <b>1 per paper</b> — mostly 'which is opposite to …' from pictures, and coloured dice. "
 "Target time: <b>30–45 seconds per question</b>.")}

<h2>1. Basic facts</h2>
{ul(["A cube (dice) has <b>6 faces, 12 edges, 8 corners</b>. Each face touches 4 faces and is opposite 1.",
     "Faces seen together in one picture are <b>never</b> opposite each other.",
     "<b>Standard dice</b>: opposite faces add up to 7 → 1–6, 2–5, 3–4. Use this only when the question says 'standard dice' or the pictures fit it.",
     "In a picture we see three faces: top, front and right."])}

<h2>2. Type 1 — Opposite face from two pictures</h2>
{V_TWO}
{ul(["<b>Two faces common</b>: the remaining faces are opposite. In (i) and (ii), 1 and 2 are common → <b>3 is opposite 5</b>.",
     "<b>One face common in the same position</b>, all other faces different: faces in the same positions are opposite (see below).",
     "<b>Elimination</b>: if a face is seen next to four different faces, the sixth face is its opposite."])}
{V_SAME}
{box("ex","From the figure","1 is on top in both. Front: 2 and 6 → opposite. Right: 3 and 5 → opposite. So 1 is opposite the last face, 4.")}

<h2>3. Type 2 — Opposite face from three pictures</h2>
{V_THREE}
{steps(["Find the face that appears most often (P) and list every face seen with it: Q, R, U, T. The one not listed (S) is opposite P.",
        "Pictures (i) and (ii) share P and R → the other faces Q and U are opposite.",
        "The pair left over is opposite: R and T."])}
{box("trick","Quick check","P–S, Q–U, R–T. Every answer must use three pairs with all six letters once.")}

<h2>4. Type 3 — Opposite faces from a net</h2>
{NET_CROSS}
{ul(["In a straight line of squares, <b>alternate squares</b> are opposite: B–D, C–E.",
     "In a column, two squares with one square between them are opposite: A–F.",
     "A square can never be opposite a square it touches in the net."])}
{NET_Z}
{ul(["<b>Z rule</b>: in any four squares that make a Z or S shape, the two end squares are opposite.",
     "Here 1-2-3-4 is a Z → 1–4; 2-3-4-5 → 2–5; 3-4-5-6 → 3–6."])}
{box("trap","Trap","Don't pair squares that are diagonal to each other in the net without checking — use the line rule or the Z rule.")}

<h2>5. Type 4 — Coloured dice and 'definitely false'</h2>
{ul(["You are told three opposite pairs (Blue–Orange, Green–Brown, Yellow–Black).",
     "Every face is <b>adjacent</b> to all faces except its own opposite.",
     "So 'Yellow is adjacent to Black' is definitely false; 'Green is adjacent to Black' is true."])}

<h2>6. Type 5 — Painted cube cut into small cubes</h2>
{CUBE_EN}
{PAINT_EN}
{ul(["A cube painted on all faces and cut into n × n × n small cubes: use the table.",
     "Cuts: a cube cut into n pieces along each edge needs (n − 1) cuts per direction → 3(n − 1) cuts in all. 27 cubes need 6 cuts.",
     "Cuboid a × b × c (painted): corners 8, none painted (a − 2)(b − 2)(c − 2)."])}

<h2>7. Type 6 — Cube facts asked as GK-style reasoning</h2>
{ul(["A cube cut by a plane through its centre, perpendicular to a body diagonal → a <b>regular hexagon</b>.",
     "A plane parallel to a face → a square. A plane through two opposite edges → a rectangle.",
     "Sum of the dots on a standard dice = 21. If 1, 2, 3 are visible, the hidden faces add up to 21 − 6 = 15."])}

<h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["Assuming a standard dice", "Use sum 7 only when told"],
  ["Pairing two faces seen together", "Faces in one picture are never opposite"],
  ["Touching squares in a net", "Touching squares are adjacent, not opposite"],
  ["Painted cube: 2 faces", "12 (n − 2), not 12 n"],
  ["Counting cuts", "(n − 1) cuts per direction"]])}

<h2>Solved examples</h2>
<div class="keep">{box("key","Example 1 — Two common faces","Two positions of a dice are shown: (1, 2, 3) and (1, 5, 2) as (top, front, right). Which face is opposite 3?")}
<p>1 and 2 appear in both pictures → the remaining faces 3 and 5 are opposite. Answer: <b>5</b>.</p></div>
<div class="keep">{box("key","Example 2 — Same position","Pictures (1, 2, 3) and (1, 6, 5). Which face is opposite 2?")}
<p>1 is on top in both and all other faces differ → faces in the same position are opposite: front 2 and front 6. Answer: <b>6</b>.</p></div>
<div class="keep">{box("key","Example 3 — Three pictures","Using the three pictures with P, Q, R, S, T, U above, which letter is opposite U?")}
<p>(i) and (ii) share P and R, so Q and U are opposite. Answer: <b>Q</b>.</p></div>
<div class="keep">{box("key","Example 4 — Cross net","In the cross-shaped net above, which face is opposite C?")}
<p>B, C, D, E are in a line; alternate squares are opposite → C–E. Answer: <b>E</b>.</p></div>
<div class="keep">{box("key","Example 5 — Z net","In the staircase net above (1 to 6), which face is opposite 2?")}
<p>2-3-4-5 makes a Z → the ends 2 and 5 are opposite. Answer: <b>5</b>.</p></div>
<div class="keep">{box("key","Example 6 — Coloured dice","Blue is opposite Orange, Green is opposite Brown, Yellow is opposite Black. Which is definitely false?<br>(a) Green is adjacent to Black (b) Yellow is adjacent to Black (c) Blue is adjacent to Brown (d) Orange is adjacent to Green")}
<p>Yellow and Black are opposite, so they can never be adjacent. Answer: <b>(b)</b>.</p></div>
<div class="keep">{box("key","Example 7 — Painted cube","A cube painted on all faces is cut into 64 equal small cubes. How many small cubes have exactly two faces painted? How many have no face painted?")}
<p>64 = 4³, n = 4. Two faces: 12 × (4 − 2) = <b>24</b>. None: (4 − 2)³ = <b>8</b>.</p></div>
<div class="keep">{box("key","Example 8 — Standard dice","On a standard dice the top shows 3 and the front shows 2. What is on the bottom and on the back?")}
<p>Opposite faces add to 7: bottom = 7 − 3 = <b>4</b>, back = 7 − 2 = <b>5</b>.</p></div>

<h2 class="pb">Practice questions</h2>
{practice([
 "A painted cube is cut into 125 equal cubes. How many have no face painted?",
 "In the same 125-cube case, how many have exactly two faces painted?",
 f"Which face is opposite P in this net?{NET_P3}",
 "On a standard dice, 1, 2 and 3 are visible. What is the sum of the three hidden faces?",
 "Red is opposite Green, Blue opposite White, Pink opposite Black. Which is definitely false: (a) Red is adjacent to Blue (b) White is adjacent to Pink (c) Pink is adjacent to Black (d) Green is adjacent to White?",
 f"Two positions of a dice are shown. Which number is opposite 2?{V_P6}",
 "How many faces, edges and corners does a cube have?",
 "A painted cuboid 4 cm × 3 cm × 2 cm is cut into 1 cm cubes. How many cubes have no face painted?",
 "What shape do you get when a cube is cut through its centre by a plane perpendicular to a body diagonal?",
 f"Which symbol is opposite % in this net?{NET_P10}"],
 "Answers:", ["27", "36", "U (Q–S and R–T are alternate in the row)", "15", "(c)", "6 (1 and 3 common)", "6, 12, 8", "0 (2 − 2 = 0)", "A regular hexagon", "* (% and * are alternate in the row)"])}

<h2>Time strategy</h2>
{ul(["Dice from pictures: 30 seconds — look for two common faces first, then same-position, then elimination.",
     "Nets: apply the line rule and the Z rule; if stuck, fold in your mind around the square that has the most neighbours.",
     "Painted cubes: write n first; the table gives every answer in 10 seconds."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL / CHSL:</b> एक Tier 1 शिफ्ट में लगभग 1 प्रश्न — दो या तीन पासे के चित्रों से, या खुले खाके (जो मुड़कर घन बनता है) से विपरीत फलक। "
 "<b>UP पुलिस कांस्टेबल:</b> 21 पेपर (2018–2026) में 12 प्रश्न — पासा, घन के खाके और डिब्बे की शीट। "
 "<b>UP पुलिस SI:</b> 27 पेपर (2021 और 2026) में 23 प्रश्न, लगभग <b>हर पेपर में 1</b> — ज़्यादातर चित्रों से 'किसके विपरीत है', और रंगों वाला पासा। "
 "लक्ष्य समय: <b>हर प्रश्न 30–45 सेकंड</b>।")}

<h2>1. मूल तथ्य</h2>
{ul(["घन (पासे) में <b>6 फलक, 12 किनारे, 8 कोने</b> होते हैं। हर फलक 4 फलकों को छूता है और 1 के विपरीत होता है।",
     "एक चित्र में साथ दिखने वाले फलक <b>कभी</b> एक-दूसरे के विपरीत नहीं होते।",
     "<b>मानक पासा</b>: विपरीत फलकों का योग 7 → 1–6, 2–5, 3–4। इसे तभी लगाइए जब प्रश्न 'मानक पासा' कहे या चित्र इससे मेल खाएँ।",
     "चित्र में तीन फलक दिखते हैं: ऊपर, सामने और दाएँ।"])}

<h2>2. प्रकार 1 — दो चित्रों से विपरीत फलक</h2>
{V_TWO}
{ul(["<b>दो फलक समान</b>: बचे फलक विपरीत हैं। (i) और (ii) में 1 और 2 समान हैं → <b>3 के विपरीत 5</b>।",
     "<b>एक फलक समान और उसी स्थान पर</b>, बाकी सब अलग: एक ही स्थान वाले फलक विपरीत हैं (नीचे देखिए)।",
     "<b>निष्कासन</b>: यदि कोई फलक चार अलग फलकों के साथ दिखे, तो छठा फलक उसका विपरीत है।"])}
{V_SAME}
{box("ex","चित्र से","दोनों में 1 ऊपर है। सामने: 2 और 6 → विपरीत। दाएँ: 3 और 5 → विपरीत। इसलिए 1 के विपरीत बचा फलक 4 है।")}

<h2>3. प्रकार 2 — तीन चित्रों से विपरीत फलक</h2>
{V_THREE}
{steps(["सबसे ज़्यादा दिखने वाला फलक (P) लीजिए और उसके साथ दिखे सभी फलक लिखिए: Q, R, U, T। जो सूची में नहीं (S), वह P के विपरीत है।",
        "चित्र (i) और (ii) में P और R समान हैं → बाकी फलक Q और U विपरीत हैं।",
        "बचा जोड़ा विपरीत है: R और T।"])}
{box("trick","त्वरित जाँच","P–S, Q–U, R–T। हर उत्तर में तीन जोड़े हों और छहों अक्षर एक-एक बार आएँ।")}

<h2>4. प्रकार 3 — खाके से विपरीत फलक</h2>
{NET_CROSS}
{ul(["वर्गों की सीधी पंक्ति में <b>एक छोड़कर</b> वर्ग विपरीत होते हैं: B–D, C–E।",
     "स्तंभ में जिन दो वर्गों के बीच एक वर्ग हो, वे विपरीत हैं: A–F।",
     "खाके में जो वर्ग किसी वर्ग को छूता है, वह कभी उसका विपरीत नहीं होता।"])}
{NET_Z}
{ul(["<b>Z नियम</b>: जो चार वर्ग Z या S आकार बनाते हैं, उनके दोनों सिरे वाले वर्ग विपरीत होते हैं।",
     "यहाँ 1-2-3-4 Z है → 1–4; 2-3-4-5 → 2–5; 3-4-5-6 → 3–6।"])}
{box("trap","जाल","खाके में तिरछे पड़े वर्गों को बिना जाँचे जोड़ा मत बनाइए — पंक्ति नियम या Z नियम लगाइए।")}

<h2>5. प्रकार 4 — रंगों वाला पासा और 'निश्चित रूप से असत्य'</h2>
{ul(["तीन विपरीत जोड़े दिए जाते हैं (नीला–नारंगी, हरा–भूरा, पीला–काला)।",
     "हर फलक अपने विपरीत को छोड़कर सभी फलकों का <b>पड़ोसी</b> होता है।",
     "इसलिए 'पीला, काले का पड़ोसी है' निश्चित रूप से असत्य है; 'हरा, काले का पड़ोसी है' सत्य है।"])}

<h2>6. प्रकार 5 — रंगा घन, छोटे घनों में कटा</h2>
{CUBE_HI}
{PAINT_HI}
{ul(["सभी फलकों पर रंगा घन n × n × n छोटे घनों में कटे: तालिका लगाइए।",
     "कटाव: हर किनारे पर n टुकड़ों के लिए हर दिशा में (n − 1) कटाव → कुल 3(n − 1)। 27 घनों के लिए 6 कटाव।",
     "घनाभ a × b × c (रंगा): कोने 8, बिना रंग (a − 2)(b − 2)(c − 2)।"])}

<h2>7. प्रकार 6 — घन के तथ्य</h2>
{ul(["घन को केंद्र से होकर, विकर्ण के लंबवत समतल से काटें → <b>सम षट्भुज</b>।",
     "किसी फलक के समांतर समतल → वर्ग। दो विपरीत किनारों से होकर समतल → आयत।",
     "मानक पासे के बिंदुओं का योग = 21। यदि 1, 2, 3 दिख रहे हों, तो छिपे फलकों का योग 21 − 6 = 15।"])}

<h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["मानक पासा मान लेना", "योग 7 तभी लगाइए जब बताया जाए"],
  ["साथ दिखे दो फलकों को विपरीत मानना", "एक चित्र के फलक कभी विपरीत नहीं"],
  ["खाके में छूते वर्ग", "छूते वर्ग पड़ोसी हैं, विपरीत नहीं"],
  ["रंगा घन: 2 फलक", "12 (n − 2), न कि 12 n"],
  ["कटाव गिनना", "हर दिशा में (n − 1) कटाव"]])}

<h2>हल उदाहरण</h2>
<div class="keep">{box("key","उदाहरण 1 — दो समान फलक","पासे की दो स्थितियाँ (ऊपर, सामने, दाएँ): (1, 2, 3) और (1, 5, 2)। 3 के विपरीत कौन-सा फलक है?")}
<p>1 और 2 दोनों चित्रों में हैं → बचे फलक 3 और 5 विपरीत हैं। उत्तर: <b>5</b>।</p></div>
<div class="keep">{box("key","उदाहरण 2 — एक ही स्थान","चित्र (1, 2, 3) और (1, 6, 5)। 2 के विपरीत कौन-सा फलक है?")}
<p>दोनों में 1 ऊपर है और बाकी सब फलक अलग हैं → एक ही स्थान वाले फलक विपरीत: सामने 2 और सामने 6। उत्तर: <b>6</b>।</p></div>
<div class="keep">{box("key","उदाहरण 3 — तीन चित्र","ऊपर के P, Q, R, S, T, U वाले तीन चित्रों से बताइए कि U के विपरीत कौन-सा अक्षर है?")}
<p>(i) और (ii) में P और R समान हैं, इसलिए Q और U विपरीत हैं। उत्तर: <b>Q</b>।</p></div>
<div class="keep">{box("key","उदाहरण 4 — क्रॉस खाका","ऊपर के क्रॉस आकार वाले खाके में C के विपरीत कौन-सा फलक है?")}
<p>B, C, D, E एक पंक्ति में हैं; एक छोड़कर वर्ग विपरीत → C–E। उत्तर: <b>E</b>।</p></div>
<div class="keep">{box("key","उदाहरण 5 — Z खाका","ऊपर के सीढ़ीनुमा खाके (1 से 6) में 2 के विपरीत कौन-सा फलक है?")}
<p>2-3-4-5 एक Z बनाते हैं → सिरे 2 और 5 विपरीत हैं। उत्तर: <b>5</b>।</p></div>
<div class="keep">{box("key","उदाहरण 6 — रंगों वाला पासा","नीला, नारंगी के विपरीत; हरा, भूरे के विपरीत; पीला, काले के विपरीत है। कौन-सा निश्चित रूप से असत्य है?<br>(a) हरा, काले का पड़ोसी है (b) पीला, काले का पड़ोसी है (c) नीला, भूरे का पड़ोसी है (d) नारंगी, हरे का पड़ोसी है")}
<p>पीला और काला विपरीत हैं, इसलिए कभी पड़ोसी नहीं हो सकते। उत्तर: <b>(b)</b>।</p></div>
<div class="keep">{box("key","उदाहरण 7 — रंगा घन","सभी फलकों पर रंगे एक घन को 64 बराबर छोटे घनों में काटा गया। कितने छोटे घनों के ठीक दो फलक रंगे हैं? कितनों पर कोई रंग नहीं?")}
<p>64 = 4³, n = 4। दो फलक: 12 × (4 − 2) = <b>24</b>। कोई नहीं: (4 − 2)³ = <b>8</b>।</p></div>
<div class="keep">{box("key","उदाहरण 8 — मानक पासा","मानक पासे में ऊपर 3 और सामने 2 है। नीचे और पीछे क्या है?")}
<p>विपरीत फलकों का योग 7: नीचे = 7 − 3 = <b>4</b>, पीछे = 7 − 2 = <b>5</b>।</p></div>

<h2 class="pb">अभ्यास प्रश्न</h2>
{practice([
 "एक रंगे घन को 125 बराबर घनों में काटा गया। कितनों पर कोई रंग नहीं है?",
 "उसी 125 घनों वाली स्थिति में कितनों के ठीक दो फलक रंगे हैं?",
 f"इस खाके में P के विपरीत कौन-सा फलक है?{NET_P3}",
 "मानक पासे पर 1, 2 और 3 दिख रहे हैं। तीनों छिपे फलकों का योग क्या है?",
 "लाल, हरे के विपरीत; नीला, सफ़ेद के विपरीत; गुलाबी, काले के विपरीत है। कौन-सा निश्चित रूप से असत्य है: (a) लाल, नीले का पड़ोसी है (b) सफ़ेद, गुलाबी का पड़ोसी है (c) गुलाबी, काले का पड़ोसी है (d) हरा, सफ़ेद का पड़ोसी है?",
 f"पासे की दो स्थितियाँ दिखाई गई हैं। 2 के विपरीत कौन-सी संख्या है?{V_P6}",
 "घन में कितने फलक, किनारे और कोने होते हैं?",
 "4 सेमी × 3 सेमी × 2 सेमी के रंगे घनाभ को 1 सेमी के घनों में काटा गया। कितने घनों पर कोई रंग नहीं है?",
 "घन को केंद्र से होकर, विकर्ण के लंबवत समतल से काटने पर कौन-सा आकार बनता है?",
 f"इस खाके में % के विपरीत कौन-सा चिह्न है?{NET_P10}"],
 "उत्तर:", ["27", "36", "U (पंक्ति में Q–S और R–T एक छोड़कर)", "15", "(c)", "6 (1 और 3 समान)", "6, 12, 8", "0 (2 − 2 = 0)", "सम षट्भुज", "* (पंक्ति में % और * एक छोड़कर)"])}

<h2>समय रणनीति</h2>
{ul(["चित्रों से पासा: 30 सेकंड — पहले दो समान फलक देखिए, फिर एक ही स्थान, फिर निष्कासन।",
     "खाके: पंक्ति नियम और Z नियम लगाइए; अटकें तो सबसे ज़्यादा पड़ोसियों वाले वर्ग के चारों ओर मन में मोड़िए।",
     "रंगे घन: पहले n लिखिए; तालिका 10 सेकंड में हर उत्तर दे देती है।"])}
"""

CHAPTER = {
  "slug": "cube-dice", "subject": "reasoning",
  "title": {"en": "Cube and Dice — Tricky Notes", "hi": "घन और पासा — ट्रिकी नोट्स"},
  "sub": {"en": "Opposite faces from two or three pictures, cube nets, coloured dice, painted cubes and cube facts — rules, traps, solved examples and practice",
          "hi": "दो या तीन चित्रों से विपरीत फलक, घन के खाके, रंगों वाला पासा, रंगे घन और घन के तथ्य — नियम, जाल, हल उदाहरण और अभ्यास"},
  "en": EN, "hi": HI, "dense": ("hi",),
  "test": "ssc-cgl-dice-cube-cuboid-questions.html",
  "notes": "cube-dice-notes.html", "hub": {"section": "reasoning", "name": "Dice & Cube", "icon": "🎲"},
  "caption": {
    "en": ["Faces seen together are never opposite",
           "Two common faces → the other two are opposite",
           "Net: alternate squares in a line are opposite",
           "Painted cube: 8 · 12(n−2) · 6(n−2)² · (n−2)³"],
    "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "On a standard dice, which number is opposite 2?", "hi": "मानक पासे पर 2 के विपरीत कौन-सी संख्या है?"},
     "o": ["3", "4", "5", "6"], "a": 2, "e": "Opposite faces of a standard dice add up to 7: 7 − 2 = 5."},
    {"q": {"en": "A painted 3 × 3 × 3 cube is cut into 27 small cubes. How many have exactly two faces painted?",
           "hi": "3 × 3 × 3 के रंगे घन को 27 छोटे घनों में काटा गया। कितनों के ठीक दो फलक रंगे हैं?"},
     "o": ["6", "8", "12", "24"], "a": 2, "e": "12 × (3 − 2) = 12 — one on each edge."},
    {"q": {"en": "In a cube net with four squares in a straight line, the 1st and 3rd squares are…",
           "hi": "घन के खाके में चार वर्ग एक सीधी पंक्ति में हों, तो पहला और तीसरा वर्ग…"},
     "o": ["Adjacent", "Opposite", "The same face", "Cannot be said"], "a": 1, "e": "Alternate squares in a line become opposite faces."}],
}
