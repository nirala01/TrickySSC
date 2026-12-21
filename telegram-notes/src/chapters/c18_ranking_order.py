from lib import *

EN = f"""
{box("key","Where it comes","<b>SSC CGL / CHSL:</b> about 1 question in a Tier 1 shift — position in a row or queue, people between two persons, height/weight order, or time and day sequence. "
 "<b>UP Police Constable:</b> 33 questions in 21 papers (2018–2026), about <b>1–2 per paper</b>. "
 "<b>UP Police SI:</b> 54 questions in 27 papers (2021 and 2026), about <b>2 per paper</b> — total in a row or queue, shifting places, and people standing between two persons. "
 "Target time: <b>30–45 seconds per question</b>.")}

<h2>1. The two formulas you always use</h2>
{svg_ranks(["1", "2", "…", "*R", "…", "2", "1"], [(0, 3, "7th from left", "up"), (3, 6, "13th from right", "down")])}
{ul(["<b>Total = (position from left) + (position from right) − 1</b>. R is counted twice, so subtract 1: 7 + 13 − 1 = 19.",
     "<b>Position from the other end = Total − position + 1</b>. 15th from the top in a class of 40 → 40 − 15 + 1 = 26th from the bottom.",
     "Top/bottom, front/back and left/right all work the same way.",
     "The person in the exact middle of n people (n odd) is at (n + 1) ÷ 2 from both ends. 9th from either end in the middle → 9 + 9 − 1 = 17."])}
{box("trick","Quick check","Ram is 9th from the top and 93rd from the bottom → 9 + 93 − 1 = <b>101</b> students.")}

<h2>2. Type 1 — People between two persons</h2>
{svg_ranks(["*V", "…", "…", "7 girls", "…", "…", "*S"], [(0, 0, "6th from front", "up"), (6, 6, "9th from back", "up"), (1, 5, "7 between", "down")], gap=60)}
{ul(["<b>No overlap</b> (each is counted from their own end): Total = a + b + (people between). Vani 6th from the front, Swathi 9th from the back, 7 between → 6 + 9 + 7 = 22.",
     "<b>Overlap</b> (the two counts cross each other): change both positions to the same end first. B's position from the left = Total − (B from right) + 1; then between = difference − 1.",
     "<b>Minimum total</b> (overlap allowed): if a + b > Total possible, the people cross; draw it before answering.",
     "When the question says 'exactly in the middle of P and Q', the gap on both sides is equal."])}
{box("trap","Trap","'There are 7 between them' does not tell you which side each person is on. If the total is given, check both cases (no overlap / overlap) against the total.")}

<h2>3. Type 2 — Exchange of places</h2>
{ul(["When A and B swap, A takes B's old place exactly.",
     "So A's new position from the left = B's old position from the left. Use B's old position from the right to get the total.",
     "Example: A 10th from left, B 8th from right; after swapping, A is 15th from left → B was 15th from left and 8th from right → Total = 15 + 8 − 1 = 22."])}

<h2>4. Type 3 — Shifting places</h2>
{ul(["'D is 12th from the right. Shifted 5 places to the left, D is at the extreme left' → D was 1 + 5 = 6th from the left → Total = 6 + 12 − 1 = 17.",
     "Shift towards the left: position from left goes <b>down</b>, position from right goes <b>up</b> by the same number.",
     "Always write the old and new positions from <b>both</b> ends in a little table."])}

<h2>5. Type 4 — People join or leave</h2>
{ul(["If k people join <b>ahead</b> of a person, their rank from the top increases by k; the total increases by k.",
     "If k people leave from ahead, the rank from the top falls by k; rank from the bottom does not change.",
     "Example: 40 students, a boy is 12th; 10 boys join and his rank drops by one → new rank 13th of 50 → 50 − 13 + 1 = <b>38th</b> from the last.",
     "Boys/girls ranks: 'There are 9 girls ahead of Kishore (ranked 19th)' → 18 people ahead, 9 of them boys."])}

<h2>6. Type 5 — Comparison (taller, heavier, richer)</h2>
{ul(["Write every statement as an inequality using the first letter of each name: M &gt; T, D &gt; M, T = Mo, T &gt; G.",
     "Join them into one chain: D &gt; M &gt; T = Mo &gt; G.",
     "If two chains don't join, the answer may be 'cannot be determined' — don't force it.",
     "Questions: tallest, shortest, who is in the middle, how many are taller than X."])}
{svg_ranks(["*D", "M", "T = Mo", "G"], [(0, 0, "tallest", "up"), (3, 3, "shortest", "up")], gap=90, label="Height chain: D > M > T = Mo > G")}

<h2>7. Type 6 — Time and day sequence</h2>
{ul(["<b>Clock time</b>: write each time on a line and move step by step: 'The train was due at 10:20 and came 25 minutes late' → 10:45.",
     "Watch the words: 'late' = after, 'early / before' = before.",
     "<b>Days</b>: number them Mon = 1 … Sun = 7 (or 0). Day before yesterday = today − 2; day after tomorrow = today + 2.",
     "'3 days after tomorrow' = today + 4."])}
{table(["Phrase", "Means"], [
  ["Day before yesterday", "Today − 2"], ["Yesterday", "Today − 1"], ["Tomorrow", "Today + 1"],
  ["Day after tomorrow", "Today + 2"], ["n days after tomorrow", "Today + (n + 1)"], ["n days before yesterday", "Today − (n + 1)"]])}

<h2>8. Type 7 — Position in the alphabet or a sequence</h2>
{ul(["'k-th to the right of the m-th from the left' = (m + k)-th from the left. Opposite sides → subtract.",
     "Backward alphabet (Z … A): the m-th from the right is the m-th letter of the normal alphabet (A, B, C…).",
     "Symbol/number sequences (R K 5 9 # B…) follow the same rule — count carefully and mark the letters with a pencil."])}

<h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["Forgetting the −1 in the total", "The person is counted from both ends"],
  ["Overlap in 'people between'", "Convert both persons to the same end"],
  ["Shift direction", "Left shift lowers the left-end position"],
  ["Rank from top vs from bottom", "Use Total − rank + 1"],
  ["Day sequence", "'n days after tomorrow' = today + n + 1"]])}

<h2>Solved examples</h2>
<div class="keep">{box("key","Example 1 — Total","R is 7th from the left and 13th from the right in a row. How many people are in the row?")}
<p>7 + 13 − 1 = <b>19</b>.</p></div>
<div class="keep">{box("key","Example 2 — People between (no overlap)","Vani is 6th from the front of a line and Swathi is 9th from the back. There are 7 girls between them. How many girls are in the line?")}
<p>6 + 9 + 7 = <b>22</b>.</p></div>
<div class="keep">{box("key","Example 3 — Overlap","In a row of 30, A is 18th from the left and B is 20th from the right. How many people are between A and B?")}
<p>B from the left = 30 − 20 + 1 = 11. Between 11th and 18th: 18 − 11 − 1 = <b>6</b>.</p></div>
<div class="keep">{box("key","Example 4 — Exchange","A is 10th from the left and B is 8th from the right. They exchange places and A becomes 15th from the left. How many people are in the row?")}
<p>A is now in B's old seat, so B was 15th from the left and 8th from the right: 15 + 8 − 1 = <b>22</b>.</p></div>
<div class="keep">{box("key","Example 5 — Shift","D is 12th from the right end. If D moves 5 places to the left, D will be at the extreme left. How many people are in the row?")}
<p>D was 6th from the left (1 + 5). Total = 6 + 12 − 1 = <b>17</b>.</p></div>
<div class="keep">{box("key","Example 6 — People join","In a class of 40, a boy is 12th from the top. When 10 boys join, his rank drops by one. What is his new rank from the last?")}
<p>New total 50, new rank 13 from the top → 50 − 13 + 1 = <b>38th</b> from the last.</p></div>
<div class="keep">{box("key","Example 7 — Comparison","Mani is taller than Tony but shorter than Deepak. Tony is as tall as Mohan and taller than Gokul. Who is the shortest?")}
<p>Chain: Deepak &gt; Mani &gt; Tony = Mohan &gt; Gokul. Answer: <b>Gokul</b>.</p></div>
<div class="keep">{box("key","Example 8 — Day sequence","If the day before yesterday was Thursday, what day will it be the day after tomorrow?")}
<p>Today = Thursday + 2 = Saturday. Day after tomorrow = Saturday + 2 = <b>Monday</b>.</p></div>

<h2 class="pb">Practice questions</h2>
{practice([
 "A player is 9th from the top and 93rd from the bottom. How many players are there?",
 "In a row of 800 people, Rachna is 350th from the left. There are 400 people between her and a person on her right. What is that person's position from the right?",
 "Jatin is 210th from the left and Ojas is 145th from the right. There are 60 people between them (no overlap). How many people are in the row?",
 "In a row of 35 boys, Raju moves 4 places to the left and becomes 9th from the left. What was his earlier position from the right?",
 "C is in the exact middle of a row and is 14th from the right. How many people are in the row?",
 "A train was due at 10:20. It came 25 minutes late, which was 15 minutes after Ravi reached the station. When did Ravi reach?",
 "A is taller than B, B is taller than C, D is taller than A and E is shorter than C. Who is in the middle?",
 "If 3 days after tomorrow is Friday, what day was yesterday?",
 "In the alphabet written backwards (Z to A), which letter is 10th to the left of the 4th letter from the right?",
 "In a class of 45, Riya is 10th from the top. If 4 students ranked above her leave, what is her rank from the bottom?"],
 "Answers:", ["101", "50th", "415", "23rd (was 13th from left)", "27", "10:30", "B (D > A > B > C > E)", "Sunday (today Monday)", "N", "36th (6th of 41)"])}

<h2>Time strategy</h2>
{ul(["Most ranking questions are one formula — give them 30 seconds and draw a 3-box sketch.",
     "For 'between' and 'shift' questions, always write both persons' positions from the same end before calculating.",
     "Comparison chains: write symbols (&gt;, =) instead of words — it halves the time."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL / CHSL:</b> एक Tier 1 शिफ्ट में लगभग 1 प्रश्न — पंक्ति या कतार में स्थान, दो व्यक्तियों के बीच लोग, लंबाई/वज़न का क्रम, या समय और दिन का क्रम। "
 "<b>UP पुलिस कांस्टेबल:</b> 21 पेपर (2018–2026) में 33 प्रश्न, लगभग <b>हर पेपर में 1–2</b>। "
 "<b>UP पुलिस SI:</b> 27 पेपर (2021 और 2026) में 54 प्रश्न, लगभग <b>हर पेपर में 2</b> — पंक्ति या कतार में कुल व्यक्ति, स्थान खिसकाना, और दो व्यक्तियों के बीच खड़े लोग। "
 "लक्ष्य समय: <b>हर प्रश्न 30–45 सेकंड</b>।")}

<h2>1. हमेशा काम आने वाले दो सूत्र</h2>
{svg_ranks(["1", "2", "…", "*R", "…", "2", "1"], [(0, 3, "बाएँ से 7वाँ", "up"), (3, 6, "दाएँ से 13वाँ", "down")])}
{ul(["<b>कुल = (बाएँ से स्थान) + (दाएँ से स्थान) − 1</b>। R दोनों ओर से गिना गया, इसलिए 1 घटाइए: 7 + 13 − 1 = 19।",
     "<b>दूसरे सिरे से स्थान = कुल − स्थान + 1</b>। 40 की कक्षा में ऊपर से 15वाँ → 40 − 15 + 1 = नीचे से 26वाँ।",
     "ऊपर/नीचे, आगे/पीछे और बाएँ/दाएँ — सब एक ही तरह काम करते हैं।",
     "n लोगों (n विषम) में ठीक बीच वाला दोनों सिरों से (n + 1) ÷ 2 पर होता है। बीच वाला किसी भी सिरे से 9वाँ → 9 + 9 − 1 = 17।"])}
{box("trick","त्वरित जाँच","राम ऊपर से 9वाँ और नीचे से 93वाँ है → 9 + 93 − 1 = <b>101</b> छात्र।")}

<h2>2. प्रकार 1 — दो व्यक्तियों के बीच लोग</h2>
{svg_ranks(["*V", "…", "…", "7 लड़कियाँ", "…", "…", "*S"], [(0, 0, "आगे से 6वीं", "up"), (6, 6, "पीछे से 9वीं", "up"), (1, 5, "बीच में 7", "down")], gap=60)}
{ul(["<b>बिना टकराव</b> (दोनों अपने-अपने सिरे से गिने गए): कुल = a + b + (बीच के लोग)। वाणी आगे से 6वीं, स्वाति पीछे से 9वीं, बीच में 7 → 6 + 9 + 7 = 22।",
     "<b>टकराव (overlap)</b> (दोनों गिनतियाँ एक-दूसरे को पार करती हैं): पहले दोनों स्थान एक ही सिरे से लिखिए। B का बाएँ से स्थान = कुल − (B दाएँ से) + 1; फिर बीच वाले = अंतर − 1।",
     "<b>न्यूनतम कुल</b> (टकराव संभव): यदि a + b संभव कुल से अधिक हो तो लोग एक-दूसरे को पार करते हैं; उत्तर से पहले चित्र बनाइए।",
     "जब प्रश्न कहे 'P और Q के ठीक बीच में', तो दोनों ओर का अंतर बराबर होता है।"])}
{box("trap","जाल","'उनके बीच 7 हैं' से यह पता नहीं चलता कि कौन किस ओर है। कुल दिया हो तो दोनों स्थितियाँ (बिना टकराव / टकराव) कुल से मिलाइए।")}

<h2>3. प्रकार 2 — स्थानों की अदला-बदली</h2>
{ul(["जब A और B स्थान बदलते हैं, तो A ठीक B के पुराने स्थान पर पहुँचता है।",
     "इसलिए A का नया बाएँ से स्थान = B का पुराना बाएँ से स्थान। कुल निकालने के लिए B का पुराना दाएँ से स्थान उपयोग कीजिए।",
     "उदाहरण: A बाएँ से 10वाँ, B दाएँ से 8वाँ; अदला-बदली के बाद A बाएँ से 15वाँ → B बाएँ से 15वाँ और दाएँ से 8वाँ था → कुल = 15 + 8 − 1 = 22।"])}

<h2>4. प्रकार 3 — स्थान खिसकाना</h2>
{ul(["'D दाएँ से 12वाँ है। 5 स्थान बाएँ खिसकने पर D बिल्कुल बाएँ सिरे पर' → D बाएँ से 1 + 5 = 6वाँ था → कुल = 6 + 12 − 1 = 17।",
     "बाईं ओर खिसकना: बाएँ से स्थान उतना <b>घटता</b> है, दाएँ से स्थान उतना <b>बढ़ता</b> है।",
     "पुराने और नए स्थान <b>दोनों</b> सिरों से एक छोटी तालिका में लिखिए।"])}

<h2>5. प्रकार 4 — लोग जुड़ें या जाएँ</h2>
{ul(["यदि k लोग किसी के <b>आगे</b> जुड़ें, तो ऊपर से उसका रैंक k बढ़ता है; कुल भी k बढ़ता है।",
     "यदि आगे से k लोग चले जाएँ, तो ऊपर से रैंक k घटता है; नीचे से रैंक नहीं बदलता।",
     "उदाहरण: 40 छात्र, एक लड़का 12वाँ; 10 लड़के जुड़े और उसका रैंक एक गिरा → 50 में नया रैंक 13वाँ → 50 − 13 + 1 = अंतिम से <b>38वाँ</b>।",
     "लड़के/लड़कियों के रैंक: 'किशोर (19वाँ) से आगे 9 लड़कियाँ हैं' → आगे 18 लोग, जिनमें 9 लड़के।"])}

<h2>6. प्रकार 5 — तुलना (लंबा, भारी, अमीर)</h2>
{ul(["हर कथन को नाम के पहले अक्षर से असमिका में लिखिए: M &gt; T, D &gt; M, T = Mo, T &gt; G।",
     "इन्हें एक श्रृंखला में जोड़िए: D &gt; M &gt; T = Mo &gt; G।",
     "यदि दो श्रृंखलाएँ न जुड़ें, तो उत्तर 'निर्धारित नहीं किया जा सकता' हो सकता है — ज़बरदस्ती मत जोड़िए।",
     "प्रश्न: सबसे लंबा, सबसे छोटा, बीच में कौन, X से कितने लंबे हैं।"])}
{svg_ranks(["*D", "M", "T = Mo", "G"], [(0, 0, "सबसे लंबा", "up"), (3, 3, "सबसे छोटा", "up")], gap=90, label="लंबाई श्रृंखला: D > M > T = Mo > G")}

<h2>7. प्रकार 6 — समय और दिन का क्रम</h2>
{ul(["<b>घड़ी का समय</b>: हर समय को एक रेखा पर लिखकर कदम-दर-कदम चलिए: 'ट्रेन 10:20 पर आनी थी और 25 मिनट देर से आई' → 10:45।",
     "शब्दों पर ध्यान दीजिए: 'देर से' = बाद में, 'जल्दी / पहले' = पहले।",
     "<b>दिन</b>: सोम = 1 … रवि = 7 (या 0) क्रमांक दीजिए। परसों (बीता) = आज − 2; परसों (आने वाला) = आज + 2।",
     "'कल के 3 दिन बाद' = आज + 4।"])}
{table(["वाक्यांश", "अर्थ"], [
  ["बीता परसों (day before yesterday)", "आज − 2"], ["बीता कल", "आज − 1"], ["आने वाला कल", "आज + 1"],
  ["आने वाला परसों (day after tomorrow)", "आज + 2"], ["कल के n दिन बाद", "आज + (n + 1)"], ["बीते कल के n दिन पहले", "आज − (n + 1)"]])}

<h2>8. प्रकार 7 — वर्णमाला या क्रम में स्थान</h2>
{ul(["'बाएँ से m-वें के दाएँ k-वाँ' = बाएँ से (m + k)-वाँ। उल्टी ओर हो तो घटाइए।",
     "उल्टी वर्णमाला (Z … A) में दाएँ से m-वाँ अक्षर, सामान्य वर्णमाला का m-वाँ अक्षर (A, B, C…) होता है।",
     "प्रतीक/संख्या क्रम (R K 5 9 # B…) में भी यही नियम — ध्यान से गिनिए और पेंसिल से अक्षर चिह्नित कीजिए।"])}

<h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["कुल में −1 भूलना", "व्यक्ति दोनों सिरों से गिना जाता है"],
  ["'बीच के लोग' में टकराव", "दोनों को एक ही सिरे से लिखिए"],
  ["खिसकने की दिशा", "बाएँ खिसकने पर बाएँ से स्थान घटता है"],
  ["ऊपर से बनाम नीचे से रैंक", "कुल − रैंक + 1 लगाइए"],
  ["दिनों का क्रम", "'कल के n दिन बाद' = आज + n + 1"]])}

<h2>हल उदाहरण</h2>
<div class="keep">{box("key","उदाहरण 1 — कुल","R पंक्ति में बाएँ से 7वाँ और दाएँ से 13वाँ है। पंक्ति में कितने लोग हैं?")}
<p>7 + 13 − 1 = <b>19</b>।</p></div>
<div class="keep">{box("key","उदाहरण 2 — बीच के लोग (बिना टकराव)","वाणी कतार में आगे से 6वीं और स्वाति पीछे से 9वीं है। उनके बीच 7 लड़कियाँ हैं। कतार में कितनी लड़कियाँ हैं?")}
<p>6 + 9 + 7 = <b>22</b>।</p></div>
<div class="keep">{box("key","उदाहरण 3 — टकराव","30 लोगों की पंक्ति में A बाएँ से 18वाँ और B दाएँ से 20वाँ है। A और B के बीच कितने लोग हैं?")}
<p>B बाएँ से = 30 − 20 + 1 = 11। 11वें और 18वें के बीच: 18 − 11 − 1 = <b>6</b>।</p></div>
<div class="keep">{box("key","उदाहरण 4 — अदला-बदली","A बाएँ से 10वाँ और B दाएँ से 8वाँ है। वे स्थान बदलते हैं और A बाएँ से 15वाँ हो जाता है। पंक्ति में कितने लोग हैं?")}
<p>A अब B के पुराने स्थान पर है, तो B बाएँ से 15वाँ और दाएँ से 8वाँ था: 15 + 8 − 1 = <b>22</b>।</p></div>
<div class="keep">{box("key","उदाहरण 5 — खिसकना","D दाएँ सिरे से 12वाँ है। यदि D 5 स्थान बाएँ खिसके तो वह बिल्कुल बाएँ सिरे पर होगा। पंक्ति में कितने लोग हैं?")}
<p>D बाएँ से 6वाँ था (1 + 5)। कुल = 6 + 12 − 1 = <b>17</b>।</p></div>
<div class="keep">{box("key","उदाहरण 6 — लोग जुड़े","40 की कक्षा में एक लड़का ऊपर से 12वाँ है। 10 लड़कों के जुड़ने पर उसका रैंक एक गिर जाता है। अंतिम से उसका नया रैंक क्या है?")}
<p>नया कुल 50, ऊपर से नया रैंक 13 → 50 − 13 + 1 = अंतिम से <b>38वाँ</b>।</p></div>
<div class="keep">{box("key","उदाहरण 7 — तुलना","मणि, टोनी से लंबा पर दीपक से छोटा है। टोनी, मोहन जितना लंबा है और गोकुल से लंबा है। सबसे छोटा कौन है?")}
<p>श्रृंखला: दीपक &gt; मणि &gt; टोनी = मोहन &gt; गोकुल। उत्तर: <b>गोकुल</b>।</p></div>
<div class="keep">{box("key","उदाहरण 8 — दिन का क्रम","यदि बीता परसों गुरुवार था, तो आने वाला परसों कौन-सा दिन होगा?")}
<p>आज = गुरुवार + 2 = शनिवार। आने वाला परसों = शनिवार + 2 = <b>सोमवार</b>।</p></div>

<h2 class="pb">अभ्यास प्रश्न</h2>
{practice([
 "एक खिलाड़ी ऊपर से 9वाँ और नीचे से 93वाँ है। कुल कितने खिलाड़ी हैं?",
 "800 लोगों की पंक्ति में रचना बाएँ से 350वीं है। उसके और उसके दाईं ओर के एक व्यक्ति के बीच 400 लोग हैं। उस व्यक्ति का दाएँ से स्थान क्या है?",
 "जतिन बाएँ से 210वाँ और ओजस दाएँ से 145वाँ है। उनके बीच 60 लोग हैं (टकराव नहीं)। पंक्ति में कितने लोग हैं?",
 "35 लड़कों की पंक्ति में राजू 4 स्थान बाएँ खिसककर बाएँ से 9वाँ हो जाता है। दाएँ से उसका पहले का स्थान क्या था?",
 "C पंक्ति के ठीक बीच में है और दाएँ से 14वाँ है। पंक्ति में कितने लोग हैं?",
 "एक ट्रेन 10:20 पर आनी थी। वह 25 मिनट देर से आई, जो रवि के स्टेशन पहुँचने के 15 मिनट बाद था। रवि कब पहुँचा?",
 "A, B से लंबा है, B, C से लंबा है, D, A से लंबा है और E, C से छोटा है। बीच में कौन है?",
 "यदि कल के 3 दिन बाद शुक्रवार है, तो बीता कल कौन-सा दिन था?",
 "उल्टी लिखी वर्णमाला (Z से A) में दाएँ से 4वें अक्षर के बाएँ 10वाँ अक्षर कौन-सा है?",
 "45 की कक्षा में रिया ऊपर से 10वीं है। यदि उससे ऊपर के 4 छात्र चले जाएँ, तो नीचे से उसका रैंक क्या होगा?"],
 "उत्तर:", ["101", "50वाँ", "415", "23वाँ (बाएँ से 13वाँ था)", "27", "10:30", "B (D > A > B > C > E)", "रविवार (आज सोमवार)", "N", "36वाँ (41 में 6वीं)"])}

<h2>समय रणनीति</h2>
{ul(["ज़्यादातर क्रम-रैंकिंग प्रश्न एक सूत्र वाले होते हैं — 30 सेकंड दीजिए और 3 डिब्बों का छोटा चित्र बनाइए।",
     "'बीच' और 'खिसकने' वाले प्रश्नों में गणना से पहले दोनों व्यक्तियों के स्थान एक ही सिरे से लिखिए।",
     "तुलना श्रृंखला में शब्दों की जगह चिह्न (&gt;, =) लिखिए — समय आधा हो जाता है।"])}
"""

CHAPTER = {
  "slug": "ranking-order", "subject": "reasoning",
  "title": {"en": "Ranking and Order — Tricky Notes", "hi": "क्रम और रैंकिंग — ट्रिकी नोट्स"},
  "sub": {"en": "Position in a row or queue, people between, exchange and shifting, people joining, comparison chains and time/day sequence — rules, traps, solved examples and practice",
          "hi": "पंक्ति या कतार में स्थान, बीच के लोग, अदला-बदली और खिसकना, लोगों का जुड़ना, तुलना श्रृंखला और समय/दिन क्रम — नियम, जाल, हल उदाहरण और अभ्यास"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-time-sequence-ranking-questions.html",
  "notes": "ranking-order-notes.html", "hub": {"section": "reasoning", "name": "Ranking & Order", "icon": "🏅"},
  "caption": {
    "en": ["Total = left rank + right rank − 1",
           "Other end = Total − rank + 1",
           "People between, no overlap: a + b + between",
           "'n days after tomorrow' = today + n + 1"],
    "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Ravi is 11th from the left and 15th from the right in a row. How many people are in the row?",
           "hi": "रवि पंक्ति में बाएँ से 11वाँ और दाएँ से 15वाँ है। पंक्ति में कितने लोग हैं?"},
     "o": ["24", "25", "26", "27"], "a": 1, "e": "11 + 15 − 1 = 25."},
    {"q": {"en": "In a row of 30, Ajay is 12th from the left. What is his position from the right?",
           "hi": "30 की पंक्ति में अजय बाएँ से 12वाँ है। दाएँ से उसका स्थान क्या है?"},
     "o": ["18th", "19th", "20th", "17th"], "a": 1, "e": "30 − 12 + 1 = 19th."},
    {"q": {"en": "If the day before yesterday was Thursday, what will be the day after tomorrow?",
           "hi": "यदि बीता परसों गुरुवार था, तो आने वाला परसों कौन-सा दिन होगा?"},
     "o": ["Sunday", "Monday", "Tuesday", "Saturday"], "a": 1, "e": "Today = Saturday; Saturday + 2 = Monday."}],
}
