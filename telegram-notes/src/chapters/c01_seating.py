from lib import *

EN = f"""
{box("key","Where it comes in CGL","Seating usually appears as 1–2 questions in Tier 1 and a few more in Tier 2. Most questions have 6–8 people in a row or a circle and ask <i>who sits where</i>, <i>how many sit between</i> or <i>who sits opposite</i>. Target time: <b>60–90 seconds per question</b>.")}

<h2>1. Linear arrangement (one row)</h2>
{svg_row(list("ABCDE"), "Facing North ↑ · seats numbered left → right")}
{ul(["Facing <b>North</b>: the person's right = your right on paper.",
     "Facing <b>South</b>: the person's right = your <b>left</b> on paper. Draw the facing arrow before anything else.",
     "Number seats 1, 2, 3… from left to right. Facing North, '3rd to the right of A' = A's seat + 3.",
     "Total people in a row = (position from left) + (position from right) − 1.",
     "People between A and B = (difference of their seat numbers) − 1."])}
{box("trick","Quick check","R is 7th from the left and 9th from the right. Total = 7 + 9 − 1 = <b>15</b>. If R and S are at seats 3 and 11, people between them = 11 − 3 − 1 = <b>7</b>.")}

<h2>2. Two parallel rows (facing each other)</h2>
{svg_parallel(list("PQRS"), list("ABCD"), "Row 1 faces South ↓", "Row 2 faces North ↑")}
{ul(["Usually Row 1 faces South and Row 2 faces North, so people across from each other face each other.",
     "Left and right are <b>opposite</b> for the two rows. Work out each row separately.",
     "For Row 1 (facing South), the person's right end is <i>your</i> left end on paper.",
     "'Faces' / 'sits opposite' clues link the two rows — place them early."])}

<h2>3. Circular arrangement</h2>
{svg_circle(list("ABCDEFGH"), "Left = clockwise ↻", "Right = anticlockwise ↺", "all face centre")}
{ul(["Facing the <b>centre</b>: Left = clockwise, Right = anticlockwise.",
     "Facing <b>outside</b>: it reverses. Left = anticlockwise, Right = clockwise.",
     "With n people: 'k-th to the left' = '(n − k)-th to the right'. With 8 people, 3rd left = 5th right.",
     "With 8 people, the person exactly opposite is 4 seats away in either direction.",
     "'Between A and B' in a circle has two paths. Count the shorter one unless the question names a side."])}
{box("ex","From the figure (all face centre)","Who is 2nd to the left of A? Go clockwise 2 seats: B, then <b>C</b>. Who sits opposite A? <b>E</b>. Who is immediately right of A? One seat anticlockwise: <b>H</b>.")}

<h2>4. Square / rectangular table</h2>
{svg_square("C = corner seat", "M = middle of a side", "table")}
{ul(["Usually 8 people: 4 at the corners (C) and 4 at the middle of the sides (M).",
     "Often corner people face outside and middle people face the centre — but always read the question.",
     "Draw the square and mark C and M before placing anyone."])}

<h2>5. Mixed facing (some North, some South)</h2>
{ul(["Write ↑ or ↓ under each name the moment you learn it.",
     "Left/right flips for each person depending on their facing — this is the most common source of mistakes.",
     "Questions like 'How many face North?' or 'Who is immediately right of E?' come from this type."])}

<h2 class="pb">The 7-step method (works for every type)</h2>
{steps(["Draw the shape and mark the facing direction.",
        "Place the most definite clue first (extreme end, fixed seat, sits opposite).",
        "Next, take the clues linked to someone already placed.",
        "If a clue fits 2 places, draw Case 1 and Case 2 side by side. Don't guess.",
        "Use 'not' clues to cancel cases.",
        "Fill the remaining seats by elimination.",
        "Check every clue once against the final diagram before marking the answer."])}

<h2>Common traps</h2>
{table(["Phrase", "What it really means"], [
  ["Immediate right / left", "The very next seat only"],
  ["To the right / left (no 'immediate')", "Anywhere on that side, not necessarily next"],
  ["Second to the left", "Skip one person, then the seat after"],
  ["Sits between A and B", "A and B can be on either side — check both orders"],
  ["Neighbour", "Immediately next to, on either side"],
  ["Which is NOT true", "Check every option against the diagram"]])}

<h2>Solved example 1 — Linear</h2>
{box("key","Question","Seven friends A, B, C, D, E, F and G sit in a row facing North. D sits at an extreme end. E sits third to the right of D. A sits second to the left of E. G sits immediately to the right of E. C sits at an extreme end. B is not an immediate neighbour of G. <b>Who sits in the middle?</b>")}
{ul(["E is 3rd to the right of D, so D cannot be at the right end → D = 1, E = 4.",
     "A is 2nd to the left of E → A = 2. G is immediately right of E → G = 5.",
     "C is at the other end → C = 7. Seats 3 and 6 remain; B is not next to G (seat 5) → B = 3, F = 6."])}
{svg_row(list("DABEGFC"), "Final arrangement — facing North")}
<p><b>Answer: E</b> (seat 4).</p>

<div class="keep"><h2>Solved example 2 — Circular</h2>
{box("key","Question","Eight people P, Q, R, S, T, U, V and W sit around a circular table facing the centre. P sits opposite T. Q sits second to the right of P. R sits immediately to the left of T. S sits opposite R. V sits immediately to the left of W. <b>Who sits immediately to the right of P?</b>")}
{ul(["Number seats 1–8 clockwise. Facing centre: left = clockwise (+1), right = anticlockwise (−1).",
     "P = 1, T = 5 (opposite). Q is 2nd right of P → 1 − 2 → seat 7.",
     "R is immediately left of T → seat 6. S is opposite R → seat 2.",
     "Seats 3, 4, 8 remain. V is one seat clockwise from W → only W = 3, V = 4 fits. So U = 8."])}</div>
{svg_circle(list("PSWVTRQU"), "Left = clockwise ↻", "Right = anticlockwise ↺", "all face centre")}
<p><b>Answer: U</b> (one seat anticlockwise from P).</p>

<div class="keep"><h2>Solved example 3 — Mixed facing</h2>
{box("key","Question","A, B, C, D and E sit in a row. Some face North and some face South. C sits in the middle and faces North. B sits immediately to the right of C and faces South. E sits second to the right of B. A sits at the left end and faces the same direction as C. D faces opposite to B, and E faces the same direction as D. <b>Who is immediately to the right of E?</b>")}
{ul(["C = 3 (↑). C faces North, so C's right is your right → B = 4 (↓).",
     "B faces South, so B's right is <b>your left</b> → 2nd right of B = seat 2 → E = 2.",
     "A = 1 (↑), so D = 5. D faces North (opposite of B), E faces North too.",
     "E faces North, so E's right is your right → seat 3 = C."])}</div>
{svg_row(list("AECBD"), "Final arrangement (arrows = facing)", arrows=["↑","↑","↑","↓","↑"])}
<p><b>Answer: C</b>. Four people face North.</p>

<h2 class="pb">Practice questions</h2>
{practice([
 "Six people J, K, L, M, N, O sit in a row facing North. K is at the right end. M is third to the left of K. J is immediately left of M. O sits at an extreme end. N sits second to the right of M. Who sits between M and N?",
 "In a row of students, Ravi is 12th from the left and 18th from the right. How many students are in the row?",
 "Six friends A, B, C, D, E, F sit around a circle facing the centre. A is opposite D. B is immediately left of A. E is immediately right of D. C is not a neighbour of A. Who sits opposite B?",
 "Eight people sit around a circle facing the centre. X is 3rd to the left of Y. X is how many places to the right of Y?",
 "In a row of 40 students facing North, Mohan is 15th from the left. What is his position from the right?",
 "A, B, C, D sit at the four corners of a square table facing the centre. A is opposite C. B is immediately to the left of A. Who is immediately to the right of A?"],
 "Answers:", ["L (row: O J M L N K)", "29", "C", "5th to the right", "26th", "D"])}

<h2>Time strategy</h2>
{ul(["Spend 60–90 seconds per seating question.",
     "If no case closes within 2 minutes, mark it for review and move on.",
     "Stuck between 2 cases? Test the options against the remaining clues.",
     "Always re-read the facing direction. Most wrong answers come from mixing left and right."])}
"""

HI = f"""
{box("key","CGL में कहाँ आता है","बैठक व्यवस्था आमतौर पर Tier 1 में 1–2 प्रश्न और Tier 2 में कुछ अधिक प्रश्नों के रूप में आती है। ज़्यादातर प्रश्नों में 6–8 लोग एक पंक्ति या वृत्त में होते हैं और पूछा जाता है — <i>कौन कहाँ बैठा है</i>, <i>बीच में कितने हैं</i> या <i>सामने कौन है</i>। लक्ष्य समय: <b>हर प्रश्न 60–90 सेकंड</b>।")}

<h2>1. रैखिक व्यवस्था (एक पंक्ति)</h2>
{svg_row(list("ABCDE"), "उत्तर की ओर मुख ↑ · सीटें बाएँ → दाएँ")}
{ul(["मुख <b>उत्तर</b> की ओर: व्यक्ति का दायाँ = कागज़ पर आपका दायाँ।",
     "मुख <b>दक्षिण</b> की ओर: व्यक्ति का दायाँ = कागज़ पर आपका <b>बायाँ</b>। सबसे पहले दिशा का तीर बनाइए।",
     "सीटों को बाएँ से दाएँ 1, 2, 3… क्रमांक दीजिए। उत्तर मुख होने पर 'A के दाएँ तीसरा' = A की सीट + 3।",
     "पंक्ति में कुल व्यक्ति = (बाएँ से स्थान) + (दाएँ से स्थान) − 1।",
     "A और B के बीच व्यक्ति = (दोनों की सीट संख्या का अंतर) − 1।"])}
{box("trick","त्वरित जाँच","R बाएँ से 7वाँ और दाएँ से 9वाँ है। कुल = 7 + 9 − 1 = <b>15</b>। यदि R और S सीट 3 और 11 पर हैं, तो बीच में = 11 − 3 − 1 = <b>7</b>।")}

<h2>2. दो समानांतर पंक्तियाँ (आमने-सामने)</h2>
{svg_parallel(list("PQRS"), list("ABCD"), "पंक्ति 1 — दक्षिण ↓", "पंक्ति 2 — उत्तर ↑")}
{ul(["आमतौर पर पंक्ति 1 दक्षिण और पंक्ति 2 उत्तर की ओर देखती है, इसलिए आमने-सामने बैठे लोग एक-दूसरे को देखते हैं।",
     "दोनों पंक्तियों के लिए बायाँ-दायाँ <b>उल्टा</b> होता है। हर पंक्ति अलग से हल कीजिए।",
     "पंक्ति 1 (दक्षिण मुख) का दायाँ सिरा कागज़ पर <i>आपका</i> बायाँ सिरा है।",
     "'सामने है' वाले संकेत दोनों पंक्तियों को जोड़ते हैं — इन्हें पहले लगाइए।"])}

<h2>3. वृत्ताकार व्यवस्था</h2>
{svg_circle(list("ABCDEFGH"), "बायाँ = दक्षिणावर्त ↻", "दायाँ = वामावर्त ↺", "सभी केंद्र की ओर")}
{ul(["मुख <b>केंद्र</b> की ओर: बायाँ = दक्षिणावर्त (घड़ी की दिशा), दायाँ = वामावर्त।",
     "मुख <b>बाहर</b> की ओर: उल्टा हो जाता है। बायाँ = वामावर्त, दायाँ = दक्षिणावर्त।",
     "n लोगों में: 'बाएँ k-वाँ' = 'दाएँ (n − k)-वाँ'। 8 लोगों में बाएँ तीसरा = दाएँ पाँचवाँ।",
     "8 लोगों में ठीक सामने वाला व्यक्ति किसी भी ओर 4 सीट दूर होता है।",
     "वृत्त में 'A और B के बीच' के दो रास्ते होते हैं। जब तक दिशा न दी हो, छोटा रास्ता गिनिए।"])}
{box("ex","चित्र से (सभी केंद्र की ओर)","A के बाएँ दूसरा कौन है? दक्षिणावर्त 2 सीट: B, फिर <b>C</b>। A के ठीक सामने कौन है? <b>E</b>। A के ठीक दाएँ कौन है? एक सीट वामावर्त: <b>H</b>।")}

<h2>4. वर्गाकार / आयताकार मेज़</h2>
{svg_square("C = कोने की सीट", "M = भुजा के बीच की सीट", "मेज़")}
{ul(["आमतौर पर 8 लोग: 4 कोनों पर (C) और 4 भुजाओं के बीच में (M)।",
     "अक्सर कोने वाले बाहर और बीच वाले केंद्र की ओर देखते हैं — पर प्रश्न ज़रूर पढ़िए।",
     "किसी को बैठाने से पहले वर्ग बनाइए और C व M चिह्नित कीजिए।"])}

<h2>5. मिश्रित दिशा (कुछ उत्तर, कुछ दक्षिण)</h2>
{ul(["जैसे ही किसी की दिशा पता चले, नाम के नीचे ↑ या ↓ लिख दीजिए।",
     "हर व्यक्ति के लिए बायाँ-दायाँ उसकी दिशा के अनुसार बदलता है — सबसे ज़्यादा गलतियाँ यहीं होती हैं।",
     "'कितने उत्तर की ओर हैं?' या 'E के ठीक दाएँ कौन है?' जैसे प्रश्न इसी प्रकार से आते हैं।"])}

<h2 class="pb">7-चरण विधि (हर प्रकार में काम करती है)</h2>
{steps(["आकृति बनाइए और दिशा चिह्नित कीजिए।",
        "सबसे निश्चित संकेत पहले लगाइए (अंतिम सिरा, निश्चित सीट, सामने बैठा)।",
        "फिर वे संकेत लीजिए जो पहले से बैठे व्यक्ति से जुड़े हों।",
        "यदि कोई संकेत 2 जगह फिट हो, तो केस 1 और केस 2 साथ-साथ बनाइए। अनुमान मत लगाइए।",
        "'नहीं' वाले संकेतों से केस काटिए।",
        "बची सीटें निष्कासन से भरिए।",
        "उत्तर चुनने से पहले हर संकेत को अंतिम चित्र से एक बार मिलाइए।"])}

<h2>आम जाल</h2>
{table(["वाक्यांश", "वास्तविक अर्थ"], [
  ["ठीक दाएँ / ठीक बाएँ", "केवल ठीक अगली सीट"],
  ["दाएँ / बाएँ ('ठीक' नहीं)", "उस ओर कहीं भी, ज़रूरी नहीं कि अगली सीट"],
  ["बाएँ दूसरा", "एक व्यक्ति छोड़कर अगली सीट"],
  ["A और B के बीच बैठा है", "A और B किसी भी ओर हो सकते हैं — दोनों क्रम जाँचिए"],
  ["पड़ोसी", "किसी भी ओर ठीक बगल में"],
  ["कौन-सा सत्य नहीं है", "हर विकल्प को चित्र से मिलाइए"]])}

<h2>हल उदाहरण 1 — रैखिक</h2>
{box("key","प्रश्न","सात मित्र A, B, C, D, E, F और G एक पंक्ति में उत्तर की ओर मुख करके बैठे हैं। D एक अंतिम सिरे पर है। E, D के दाएँ तीसरे स्थान पर है। A, E के बाएँ दूसरे स्थान पर है। G, E के ठीक दाएँ है। C एक अंतिम सिरे पर है। B, G का ठीक पड़ोसी नहीं है। <b>बीच में कौन बैठा है?</b>")}
{ul(["E, D के दाएँ तीसरा है, इसलिए D दाएँ सिरे पर नहीं हो सकता → D = 1, E = 4।",
     "A, E के बाएँ दूसरा → A = 2। G, E के ठीक दाएँ → G = 5।",
     "C दूसरे सिरे पर → C = 7। सीट 3 और 6 बचीं; B, G (सीट 5) के बगल में नहीं → B = 3, F = 6।"])}
{svg_row(list("DABEGFC"), "अंतिम व्यवस्था — उत्तर की ओर मुख")}
<p><b>उत्तर: E</b> (सीट 4)।</p>

<div class="keep"><h2>हल उदाहरण 2 — वृत्ताकार</h2>
{box("key","प्रश्न","आठ व्यक्ति P, Q, R, S, T, U, V और W एक गोल मेज़ के चारों ओर केंद्र की ओर मुख करके बैठे हैं। P, T के सामने है। Q, P के दाएँ दूसरे स्थान पर है। R, T के ठीक बाएँ है। S, R के सामने है। V, W के ठीक बाएँ है। <b>P के ठीक दाएँ कौन है?</b>")}
{ul(["सीटें 1–8 दक्षिणावर्त क्रम में। केंद्र मुख: बायाँ = दक्षिणावर्त (+1), दायाँ = वामावर्त (−1)।",
     "P = 1, T = 5 (सामने)। Q, P के दाएँ दूसरा → 1 − 2 → सीट 7।",
     "R, T के ठीक बाएँ → सीट 6। S, R के सामने → सीट 2।",
     "सीट 3, 4, 8 बचीं। V, W से एक सीट दक्षिणावर्त है → केवल W = 3, V = 4 फिट होता है। अतः U = 8।"])}</div>
{svg_circle(list("PSWVTRQU"), "बायाँ = दक्षिणावर्त ↻", "दायाँ = वामावर्त ↺", "सभी केंद्र की ओर")}
<p><b>उत्तर: U</b> (P से एक सीट वामावर्त)।</p>

<div class="keep"><h2>हल उदाहरण 3 — मिश्रित दिशा</h2>
{box("key","प्रश्न","A, B, C, D और E एक पंक्ति में बैठे हैं। कुछ उत्तर और कुछ दक्षिण की ओर देख रहे हैं। C बीच में है और उत्तर की ओर देखता है। B, C के ठीक दाएँ है और दक्षिण की ओर देखता है। E, B के दाएँ दूसरे स्थान पर है। A बाएँ सिरे पर है और C की दिशा में देखता है। D, B की उल्टी दिशा में देखता है और E, D की दिशा में देखता है। <b>E के ठीक दाएँ कौन है?</b>")}
{ul(["C = 3 (↑)। C उत्तर की ओर है, तो C का दायाँ आपका दायाँ → B = 4 (↓)।",
     "B दक्षिण की ओर है, तो B का दायाँ <b>आपका बायाँ</b> है → B के दाएँ दूसरा = सीट 2 → E = 2।",
     "A = 1 (↑), इसलिए D = 5। D उत्तर की ओर (B का उल्टा), E भी उत्तर की ओर।",
     "E उत्तर की ओर है, तो E का दायाँ आपका दायाँ → सीट 3 = C।"])}</div>
{svg_row(list("AECBD"), "अंतिम व्यवस्था (तीर = दिशा)", arrows=["↑","↑","↑","↓","↑"])}
<p><b>उत्तर: C</b>। चार व्यक्ति उत्तर की ओर देख रहे हैं।</p>

<h2 class="pb">अभ्यास प्रश्न</h2>
{practice([
 "छह व्यक्ति J, K, L, M, N, O उत्तर की ओर मुख करके एक पंक्ति में बैठे हैं। K दाएँ सिरे पर है। M, K के बाएँ तीसरा है। J, M के ठीक बाएँ है। O एक अंतिम सिरे पर है। N, M के दाएँ दूसरा है। M और N के बीच कौन है?",
 "छात्रों की एक पंक्ति में रवि बाएँ से 12वाँ और दाएँ से 18वाँ है। पंक्ति में कितने छात्र हैं?",
 "छह मित्र A, B, C, D, E, F केंद्र की ओर मुख करके एक वृत्त में बैठे हैं। A, D के सामने है। B, A के ठीक बाएँ है। E, D के ठीक दाएँ है। C, A का पड़ोसी नहीं है। B के सामने कौन है?",
 "आठ व्यक्ति केंद्र की ओर मुख करके वृत्त में बैठे हैं। X, Y के बाएँ तीसरा है। X, Y के दाएँ कौन-से स्थान पर है?",
 "उत्तर मुख 40 छात्रों की पंक्ति में मोहन बाएँ से 15वाँ है। दाएँ से उसका स्थान क्या है?",
 "A, B, C, D एक वर्गाकार मेज़ के चारों कोनों पर केंद्र की ओर मुख करके बैठे हैं। A, C के सामने है। B, A के ठीक बाएँ है। A के ठीक दाएँ कौन है?"],
 "उत्तर:", ["L (पंक्ति: O J M L N K)", "29", "C", "दाएँ 5वाँ", "26वाँ", "D"])}

<h2>समय रणनीति</h2>
{ul(["हर बैठक व्यवस्था प्रश्न पर 60–90 सेकंड दीजिए।",
     "2 मिनट में कोई केस बंद न हो, तो रिव्यू के लिए मार्क करके आगे बढ़िए।",
     "2 केस में अटके हों? बचे संकेतों से विकल्पों को जाँचिए।",
     "दिशा हमेशा दोबारा पढ़िए। ज़्यादातर गलत उत्तर बायाँ-दायाँ मिलाने से होते हैं।"])}
"""

CHAPTER = {
  "slug": "seating-arrangement", "subject": "reasoning",
  "title": {"en": "Seating Arrangement — Tricky Notes", "hi": "बैठक व्यवस्था — ट्रिकी नोट्स"},
  "sub": {"en": "Linear, parallel rows, circle, square table and mixed facing — rules, traps, solved examples and practice",
          "hi": "रैखिक, समानांतर पंक्तियाँ, वृत्त, वर्गाकार मेज़ और मिश्रित दिशा — नियम, जाल, हल उदाहरण और अभ्यास"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-seating-arrangement-questions.html",
  "notes": "seating-arrangement-notes.html", "hub": {"section": "reasoning", "name": "Seating Arrangement", "icon": "🪑"},
  "caption": {
    "en": ["Facing South? Their right = your LEFT on paper.",
           "Circle facing centre: Left = clockwise ↻",
           "Total in a row = left rank + right rank − 1",
           "8 in a circle: opposite = 4 seats away"],
    "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "8 people sit in a circle facing the centre. 'K is 3rd to the left of M' means K is ___ to the right of M.",
           "hi": "8 लोग केंद्र की ओर मुख करके वृत्त में हैं। 'K, M के बाएँ तीसरा है' का अर्थ है K, M के दाएँ ___ है।"},
     "o": ["3rd", "4th", "5th", "6th"], "a": 2, "e": "With n people, k-th left = (n − k)-th right → 8 − 3 = 5th."},
    {"q": {"en": "Ravi is 12th from the left and 18th from the right in a row. How many people are in the row?",
           "hi": "रवि पंक्ति में बाएँ से 12वाँ और दाएँ से 18वाँ है। पंक्ति में कितने लोग हैं?"},
     "o": ["28", "29", "30", "31"], "a": 1, "e": "12 + 18 − 1 = 29."},
    {"q": {"en": "P faces South in a row. On your paper, P's right side is towards your…",
           "hi": "पंक्ति में P दक्षिण की ओर देख रहा है। कागज़ पर P का दायाँ आपके किस ओर होगा?"},
     "o": ["Right", "Left", "Top", "Bottom"], "a": 1, "e": "Facing South flips left and right: P's right = your left."}],
}
