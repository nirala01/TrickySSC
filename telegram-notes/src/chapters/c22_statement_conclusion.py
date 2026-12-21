from lib import *

SCALE_EN = svg_ranks(["Definitely true", "Probably true", "Data inadequate", "Probably false", "Definitely false"],
                     [(0, 0, "stated", "up"), (2, 2, "not enough facts", "up"), (4, 4, "contradicts", "up")], gap=128, w=660)
SCALE_HI = svg_ranks(["निश्चित सत्य", "संभवतः सत्य", "आँकड़े अपर्याप्त", "संभवतः असत्य", "निश्चित असत्य"],
                     [(0, 0, "लिखा है", "up"), (2, 2, "तथ्य कम", "up"), (4, 4, "उल्टा लिखा", "up")], gap=128, w=660)
CHAIN = svg_chain(["P", "≥", "Q", "&gt;", "R", "=", "S", "&lt;", "T"], box_w=32)

EN = f"""
{box("key","Where it comes","<b>SSC CGL / CHSL:</b> about 1 question in a Tier 1 shift — statement and conclusions, assumptions, or courses of action (more in CGL Tier 2). "
 "<b>UP Police Constable:</b> 26 questions in 21 papers (2018–2026), about <b>1 per paper</b>. "
 "<b>UP Police SI:</b> 73 questions in 27 papers (2021 and 2026), about <b>3 per paper</b> — strong and weak arguments, passage judgement, statement and conclusion, and inequalities (direct and coded). "
 "Target time: <b>30–60 seconds per question</b> (passages a little more).")}

<h2>1. The golden rule</h2>
{ul(["Take the statement as <b>true</b>, even if it differs from real life.",
     "Use only what is written, plus plain common sense. Don't add outside facts.",
     "Words like <b>all, only, always, never, definitely</b> in a conclusion make it extreme — such conclusions rarely follow.",
     "Words like <b>some, may, can, generally</b> make a conclusion soft — they follow more often."])}

<h2>2. Type 1 — Statement and conclusions</h2>
{ul(["A conclusion <b>follows</b> only if it must be true from the statement.",
     "'Every Monday is a working day. Today is a working day' does not mean today is Monday — other days can be working days too.",
     "A conclusion that only restates the statement in other words follows.",
     "Two opposite conclusions (one must be true) → <b>either</b>."])}
{box("trap","Trap","A conclusion can be sensible and still not follow. Ask: 'Does the statement <b>force</b> this?' — not 'Is this likely?'.")}

<h2>3. Type 2 — Statement and assumptions</h2>
{ul(["An assumption is the <b>unsaid belief</b> the speaker must hold to make the statement.",
     "Advertisements assume people want the result ('whiter teeth') and that people read ads; they do <b>not</b> assume other products are useless.",
     "Notices and requests ('Please travel by metro, it saves time') assume people will listen and that the reason given matters to them.",
     "Test: if the assumption were false, would the statement still make sense? If not, it is assumed."])}

<h2>4. Type 3 — Strong and weak arguments</h2>
{table(["Strong argument", "Weak argument"], [
  ["Directly about the question asked", "Off the point or only loosely related"],
  ["Gives a real, important reason (health, safety, law, environment, economy)", "Based on likes, habits or feelings ('everyone likes them')"],
  ["Holds true in general", "Copies others ('it is banned in a few countries')"],
  ["Has a clear result", "Uses only/all/always without support"]])}
{ul(["Judge each argument on its own; both, one or neither can be strong.",
     "Ban on hunting? 'Yes, species may become extinct' — strong. 'No, it is cheaper meat' — weak (a small benefit, not a real reason to allow harm)."])}

<h2>5. Type 4 — Courses of action</h2>
{ul(["A course of action should <b>solve or reduce the problem</b> and be <b>practical</b>.",
     "Extreme steps (close all schools, jail everyone, stop all trains) are not practical.",
     "Long-term fixes and immediate relief can both follow."])}

<h2>6. Type 5 — Passage judgement (UP SI)</h2>
{SCALE_EN}
{ul(["<b>Definitely true</b>: stated in the passage or follows directly.",
     "<b>Probably true</b>: likely from the facts given, but not stated.",
     "<b>Data inadequate</b>: the passage has nothing on it.",
     "<b>Probably false</b> / <b>Definitely false</b>: goes against the passage (likely / directly).",
     "Read the statement first, then find the line in the passage it depends on."])}

<h2>7. Type 6 — Inequalities (direct and coded)</h2>
{CHAIN}
{ul(["Join two letters only through a <b>chain in one direction</b>: P ≥ Q > R = S → P > S (one strict sign makes it strict).",
     "If the signs point in opposite directions (Q > S < T), Q and T have <b>no relation</b>.",
     "<b>Either</b>: two conclusions on the same pair that together cover every case — e.g. A ≥ C gives 'A > C' or 'A = C'.",
     "Coded form: first rewrite the code (% as >, $ as <, # as =, @ as ≥, &amp; as ≤), then solve as usual."])}
{box("trick","Quick check","P ≥ Q > R = S < T → P > S ✓, T > R ✓, Q ? T ✗ (opposite signs).")}

<h2>8. Type 7 — Data sufficiency and implied meaning</h2>
{ul(["Data sufficiency: decide whether statement I alone, II alone, both together or neither gives the answer. Don't calculate fully — just check if it <b>can</b> be found.",
     "Implied meaning: choose the plain idea behind the sentence ('Studying regularly leads to better results' → regular study improves performance)."])}

<h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["Using real-world knowledge", "Only the statement counts"],
  ["Accepting extreme words", "All / only / always need full support"],
  ["Weak 'copy-cat' arguments", "'Others do it' is not a reason"],
  ["Inequality across opposite signs", "No relation — the conclusion fails"],
  ["Passage: probably vs definitely", "Definitely = written; probably = likely but not written"]])}

<h2>Solved examples</h2>
<div class="keep">{box("key","Example 1 — Conclusion","Statement: Every Monday is a working day. Today is a working day.<br>I. Today is Monday. II. Only Monday is a working day.")}
<p>Other days can be working days, so neither is forced. Answer: <b>Neither follows</b>.</p></div>
<div class="keep">{box("key","Example 2 — Conclusion","Statement: All students who score above 90 get a scholarship. Riya scored 95.<br>I. Riya gets a scholarship. II. Riya is the topper.")}
<p>I must be true. Nothing says she is the topper. Answer: <b>Only I follows</b>.</p></div>
<div class="keep">{box("key","Example 3 — Assumption","Statement: 'Use XYZ toothpaste for whiter teeth.' — an advertisement.<br>I. People want whiter teeth. II. No other toothpaste whitens teeth.")}
<p>The ad works only if people want whiter teeth (I ✓). It does not claim others fail (II ✗). Answer: <b>Only I is implicit</b>.</p></div>
<div class="keep">{box("key","Example 4 — Arguments","Should there be a ban on hunting wild animals?<br>1. Yes, it could make some species extinct. 2. No, it provides cheaper meat.")}
<p>1 gives a serious, direct reason. 2 is a small, selfish benefit. Answer: <b>Only argument 1 is strong</b>.</p></div>
<div class="keep">{box("key","Example 5 — Arguments","Should advertising of junk food be banned?<br>1. Yes, it is banned in a few countries. 2. No, fast food satisfies cravings.")}
<p>1 only copies other countries; 2 is about taste, not about advertising. Answer: <b>Neither is strong</b>.</p></div>
<div class="keep">{box("key","Example 6 — Course of action","Statement: Many children in a district do not go to school because they work in the fields.<br>I. The government should run awareness drives and give mid-day meals. II. Parents of such children should be jailed.")}
<p>I reduces the problem and is practical; II is extreme. Answer: <b>Only I follows</b>.</p></div>
<div class="keep">{box("key","Example 7 — Inequality","Statement: P ≥ Q &gt; R = S &lt; T.<br>I. P &gt; S II. Q &gt; T")}
<p>P ≥ Q &gt; R = S → P &gt; S ✓. Q &gt; S &lt; T — opposite signs, no relation ✗. Answer: <b>Only I follows</b>.</p></div>
<div class="keep">{box("key","Example 8 — Coded inequality","A % B means A &gt; B, A $ B means A &lt; B, A # B means A = B, A @ B means A ≥ B, A &amp; B means A ≤ B.<br>Statement: A % B, B @ C, C # D. I. A % D II. D &amp; B")}
<p>A &gt; B ≥ C = D → A &gt; D ✓ and D ≤ B ✓. Answer: <b>Both follow</b>.</p></div>

<h2 class="pb">Practice questions</h2>
{practice([
 "All the players of the team are fit. Ravi is a player of the team. I: Ravi is fit. II: Ravi is the captain.",
 "Should plastic bags be banned? 1: Yes, they harm the environment and animals. 2: No, everybody likes using them.",
 "'Please travel by metro; it saves time.' Assumptions: I: The metro is faster than other ways. II: People want to save time.",
 "A ≥ B = C. I: A &gt; C. II: A = C.",
 "M &lt; N ≤ O = P &gt; Q. I: M &lt; P. II: Q &lt; N.",
 "Coded (same symbols as Example 8): X $ Y, Y # Z, Z &amp; W. I: X $ W. II: W % Y.",
 "Accidents at a level crossing have increased. I: Build an over-bridge or put a gate there. II: Stop all trains on that line.",
 "Some politicians are honest. I: All politicians are honest. II: No politician is honest.",
 "What is Raj's age? I: Raj is 5 years older than Sita. II: Sita is 20 years old.",
 "P ≤ Q ≤ R. I: R &gt; P. II: R = P."],
 "Answers:", ["Only I", "Only 1 is strong", "Both are implicit", "Either I or II", "Only I", "Only I (W may equal Y)", "Only I", "Neither",
              "Both I and II together are needed", "Either I or II"])}

<h2>Time strategy</h2>
{ul(["Statement questions: 30–45 seconds. Underline the key words (all, only, some, may) in the statement and in each conclusion.",
     "Arguments: decide 'serious and direct?' for each argument separately — don't let one argument colour the other.",
     "Inequalities: 20 seconds each — draw the chain once and answer all conclusions from it.",
     "Passages: read the statements first, then skim for the matching line."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL / CHSL:</b> एक Tier 1 शिफ्ट में लगभग 1 प्रश्न — कथन और निष्कर्ष, पूर्वधारणाएँ, या कार्यवाही (CGL Tier 2 में अधिक)। "
 "<b>UP पुलिस कांस्टेबल:</b> 21 पेपर (2018–2026) में 26 प्रश्न, लगभग <b>हर पेपर में 1</b>। "
 "<b>UP पुलिस SI:</b> 27 पेपर (2021 और 2026) में 73 प्रश्न, लगभग <b>हर पेपर में 3</b> — मज़बूत और कमज़ोर तर्क, गद्यांश निर्णय, कथन और निष्कर्ष, और असमिकाएँ (सीधी और कूटबद्ध)। "
 "लक्ष्य समय: <b>हर प्रश्न 30–60 सेकंड</b> (गद्यांश में थोड़ा अधिक)।")}

<h2>1. सुनहरा नियम</h2>
{ul(["कथन को <b>सत्य</b> मानिए, चाहे वह असल जीवन से अलग हो।",
     "केवल जो लिखा है, और साधारण समझ, उसी का उपयोग कीजिए। बाहर के तथ्य मत जोड़िए।",
     "निष्कर्ष में <b>सभी, केवल, हमेशा, कभी नहीं, निश्चित रूप से</b> जैसे शब्द उसे अतिवादी बनाते हैं — ऐसे निष्कर्ष कम ही निकलते हैं।",
     "<b>कुछ, शायद, सकता है, सामान्यतः</b> जैसे शब्द निष्कर्ष को नरम बनाते हैं — ये ज़्यादा बार निकलते हैं।"])}

<h2>2. प्रकार 1 — कथन और निष्कर्ष</h2>
{ul(["निष्कर्ष तभी <b>निकलता</b> है जब वह कथन से ज़रूर सत्य हो।",
     "'हर सोमवार कार्यदिवस है। आज कार्यदिवस है' का अर्थ यह नहीं कि आज सोमवार है — दूसरे दिन भी कार्यदिवस हो सकते हैं।",
     "जो निष्कर्ष कथन को ही दूसरे शब्दों में कहे, वह निकलता है।",
     "दो विपरीत निष्कर्ष (एक ज़रूर सत्य) → <b>या तो</b>।"])}
{box("trap","जाल","कोई निष्कर्ष समझदारी भरा होकर भी न निकले, ऐसा हो सकता है। पूछिए: 'क्या कथन इसे <b>मजबूर</b> करता है?' — न कि 'क्या यह संभव है?'।")}

<h2>3. प्रकार 2 — कथन और पूर्वधारणाएँ</h2>
{ul(["पूर्वधारणा वह <b>अनकहा विश्वास</b> है जो कथन देने वाले के मन में ज़रूर होता है।",
     "विज्ञापन मानते हैं कि लोग परिणाम चाहते हैं ('सफ़ेद दाँत') और विज्ञापन पढ़ते हैं; वे यह <b>नहीं</b> मानते कि बाकी उत्पाद बेकार हैं।",
     "सूचनाएँ और अनुरोध ('कृपया मेट्रो से यात्रा करें, समय बचता है') मानते हैं कि लोग बात सुनेंगे और दिया गया कारण उनके लिए मायने रखता है।",
     "जाँच: यदि पूर्वधारणा असत्य हो, तो क्या कथन का कोई अर्थ बचेगा? नहीं बचे, तो वह मानी गई है।"])}

<h2>4. प्रकार 3 — मज़बूत और कमज़ोर तर्क</h2>
{table(["मज़बूत तर्क", "कमज़ोर तर्क"], [
  ["सीधे पूछे गए प्रश्न से जुड़ा", "मुद्दे से हटकर या ढीला जुड़ा"],
  ["असली, महत्वपूर्ण कारण (स्वास्थ्य, सुरक्षा, क़ानून, पर्यावरण, अर्थव्यवस्था)", "पसंद, आदत या भावना पर आधारित ('सबको पसंद हैं')"],
  ["आमतौर पर सत्य", "दूसरों की नकल ('कुछ देशों में प्रतिबंधित है')"],
  ["साफ़ परिणाम बताता है", "बिना आधार के केवल/सभी/हमेशा"]])}
{ul(["हर तर्क को अलग से परखिए; दोनों, एक या कोई भी मज़बूत हो सकता है।",
     "शिकार पर प्रतिबंध? 'हाँ, प्रजातियाँ विलुप्त हो सकती हैं' — मज़बूत। 'नहीं, सस्ता मांस मिलता है' — कमज़ोर (छोटा लाभ, नुकसान की अनुमति का असली कारण नहीं)।"])}

<h2>5. प्रकार 4 — कार्यवाही</h2>
{ul(["कार्यवाही समस्या को <b>हल करे या घटाए</b> और <b>व्यावहारिक</b> हो।",
     "अतिवादी कदम (सारे स्कूल बंद, सबको जेल, सारी ट्रेनें बंद) व्यावहारिक नहीं हैं।",
     "दीर्घकालिक समाधान और तुरंत राहत — दोनों निकल सकते हैं।"])}

<h2>6. प्रकार 5 — गद्यांश निर्णय (UP SI)</h2>
{SCALE_HI}
{ul(["<b>निश्चित सत्य</b>: गद्यांश में लिखा है या सीधे निकलता है।",
     "<b>संभवतः सत्य</b>: दिए तथ्यों से संभव है, पर लिखा नहीं।",
     "<b>आँकड़े अपर्याप्त</b>: गद्यांश में उसके बारे में कुछ नहीं।",
     "<b>संभवतः असत्य</b> / <b>निश्चित असत्य</b>: गद्यांश के विरुद्ध (संभवतः / सीधे)।",
     "पहले कथन पढ़िए, फिर गद्यांश में वह पंक्ति खोजिए जिस पर वह टिका है।"])}

<h2>7. प्रकार 6 — असमिकाएँ (सीधी और कूटबद्ध)</h2>
{CHAIN}
{ul(["दो अक्षरों को केवल <b>एक दिशा की श्रृंखला</b> से जोड़िए: P ≥ Q > R = S → P > S (एक भी कठोर चिह्न हो तो परिणाम कठोर)।",
     "यदि चिह्न उल्टी दिशाओं में हों (Q > S < T), तो Q और T में <b>कोई संबंध नहीं</b>।",
     "<b>या तो</b>: एक ही जोड़े पर दो निष्कर्ष जो मिलकर हर स्थिति ढक लें — जैसे A ≥ C से 'A > C' या 'A = C'।",
     "कूटबद्ध रूप: पहले कूट बदलिए (% को >, $ को <, # को =, @ को ≥, &amp; को ≤), फिर सामान्य रूप से हल कीजिए।"])}
{box("trick","त्वरित जाँच","P ≥ Q > R = S < T → P > S ✓, T > R ✓, Q ? T ✗ (उल्टे चिह्न)।")}

<h2>8. प्रकार 7 — पर्याप्तता और निहित अर्थ</h2>
{ul(["आँकड़ों की पर्याप्तता: तय कीजिए कि केवल कथन I, केवल II, दोनों मिलकर या कोई भी उत्तर देता है। पूरी गणना मत कीजिए — बस देखिए कि उत्तर <b>निकल सकता</b> है या नहीं।",
     "निहित अर्थ: वाक्य के पीछे का सीधा विचार चुनिए ('नियमित पढ़ाई से अच्छे परिणाम' → नियमित अध्ययन प्रदर्शन सुधारता है)।"])}

<h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["दुनिया का ज्ञान लगाना", "केवल कथन मान्य है"],
  ["अतिवादी शब्द मान लेना", "सभी / केवल / हमेशा को पूरा आधार चाहिए"],
  ["कमज़ोर 'नकल' वाले तर्क", "'दूसरे करते हैं' कोई कारण नहीं"],
  ["उल्टे चिह्नों के पार असमिका", "कोई संबंध नहीं — निष्कर्ष नहीं निकलता"],
  ["गद्यांश: संभवतः बनाम निश्चित", "निश्चित = लिखा है; संभवतः = संभव पर लिखा नहीं"]])}

<h2>हल उदाहरण</h2>
<div class="keep">{box("key","उदाहरण 1 — निष्कर्ष","कथन: हर सोमवार कार्यदिवस है। आज कार्यदिवस है।<br>I. आज सोमवार है। II. केवल सोमवार कार्यदिवस है।")}
<p>दूसरे दिन भी कार्यदिवस हो सकते हैं, इसलिए कोई भी मजबूर नहीं। उत्तर: <b>कोई भी नहीं निकलता</b>।</p></div>
<div class="keep">{box("key","उदाहरण 2 — निष्कर्ष","कथन: 90 से अधिक अंक लाने वाले सभी छात्रों को छात्रवृत्ति मिलती है। रिया ने 95 अंक पाए।<br>I. रिया को छात्रवृत्ति मिलती है। II. रिया टॉपर है।")}
<p>I ज़रूर सत्य है। उसके टॉपर होने की बात कहीं नहीं। उत्तर: <b>केवल I निकलता है</b>।</p></div>
<div class="keep">{box("key","उदाहरण 3 — पूर्वधारणा","कथन: 'सफ़ेद दाँतों के लिए XYZ टूथपेस्ट इस्तेमाल करें।' — एक विज्ञापन।<br>I. लोग सफ़ेद दाँत चाहते हैं। II. कोई और टूथपेस्ट दाँत सफ़ेद नहीं करता।")}
<p>विज्ञापन तभी काम करता है जब लोग सफ़ेद दाँत चाहें (I ✓)। वह दूसरों को विफल नहीं बताता (II ✗)। उत्तर: <b>केवल I निहित है</b>।</p></div>
<div class="keep">{box("key","उदाहरण 4 — तर्क","क्या वन्य जीवों के शिकार पर प्रतिबंध होना चाहिए?<br>1. हाँ, इससे कुछ प्रजातियाँ विलुप्त हो सकती हैं। 2. नहीं, इससे सस्ता मांस मिलता है।")}
<p>1 गंभीर, सीधा कारण देता है। 2 छोटा, स्वार्थी लाभ है। उत्तर: <b>केवल तर्क 1 मज़बूत है</b>।</p></div>
<div class="keep">{box("key","उदाहरण 5 — तर्क","क्या जंक फ़ूड के विज्ञापन पर प्रतिबंध होना चाहिए?<br>1. हाँ, कुछ देशों में यह प्रतिबंधित है। 2. नहीं, फ़ास्ट फ़ूड से भूख की चाह पूरी होती है।")}
<p>1 केवल दूसरे देशों की नकल है; 2 स्वाद के बारे में है, विज्ञापन के बारे में नहीं। उत्तर: <b>कोई भी मज़बूत नहीं</b>।</p></div>
<div class="keep">{box("key","उदाहरण 6 — कार्यवाही","कथन: एक ज़िले में कई बच्चे स्कूल नहीं जाते क्योंकि वे खेतों में काम करते हैं।<br>I. सरकार जागरूकता अभियान चलाए और मध्याह्न भोजन दे। II. ऐसे बच्चों के माता-पिता को जेल भेजा जाए।")}
<p>I समस्या घटाता है और व्यावहारिक है; II अतिवादी है। उत्तर: <b>केवल I अपनाने योग्य है</b>।</p></div>
<div class="keep">{box("key","उदाहरण 7 — असमिका","कथन: P ≥ Q &gt; R = S &lt; T।<br>I. P &gt; S II. Q &gt; T")}
<p>P ≥ Q &gt; R = S → P &gt; S ✓। Q &gt; S &lt; T — उल्टे चिह्न, कोई संबंध नहीं ✗। उत्तर: <b>केवल I निकलता है</b>।</p></div>
<div class="keep">{box("key","उदाहरण 8 — कूटबद्ध असमिका","A % B का अर्थ A &gt; B, A $ B का अर्थ A &lt; B, A # B का अर्थ A = B, A @ B का अर्थ A ≥ B, A &amp; B का अर्थ A ≤ B।<br>कथन: A % B, B @ C, C # D। I. A % D II. D &amp; B")}
<p>A &gt; B ≥ C = D → A &gt; D ✓ और D ≤ B ✓। उत्तर: <b>दोनों निकलते हैं</b>।</p></div>

<h2 class="pb">अभ्यास प्रश्न</h2>
{practice([
 "टीम के सभी खिलाड़ी फ़िट हैं। रवि टीम का खिलाड़ी है। I: रवि फ़िट है। II: रवि कप्तान है।",
 "क्या प्लास्टिक थैलियों पर प्रतिबंध होना चाहिए? 1: हाँ, ये पर्यावरण और जीवों को नुकसान पहुँचाती हैं। 2: नहीं, सबको इन्हें इस्तेमाल करना पसंद है।",
 "'कृपया मेट्रो से यात्रा करें; इससे समय बचता है।' पूर्वधारणाएँ: I: मेट्रो दूसरे साधनों से तेज़ है। II: लोग समय बचाना चाहते हैं।",
 "A ≥ B = C। I: A &gt; C। II: A = C।",
 "M &lt; N ≤ O = P &gt; Q। I: M &lt; P। II: Q &lt; N।",
 "कूटबद्ध (उदाहरण 8 वाले चिह्न): X $ Y, Y # Z, Z &amp; W। I: X $ W। II: W % Y।",
 "एक रेलवे फाटक पर दुर्घटनाएँ बढ़ गई हैं। I: वहाँ ओवरब्रिज बनाया जाए या फाटक लगाया जाए। II: उस लाइन की सारी ट्रेनें बंद की जाएँ।",
 "कुछ नेता ईमानदार हैं। I: सभी नेता ईमानदार हैं। II: कोई नेता ईमानदार नहीं है।",
 "राज की आयु क्या है? I: राज, सीता से 5 वर्ष बड़ा है। II: सीता 20 वर्ष की है।",
 "P ≤ Q ≤ R। I: R &gt; P। II: R = P।"],
 "उत्तर:", ["केवल I", "केवल 1 मज़बूत", "दोनों निहित हैं", "या तो I या II", "केवल I", "केवल I (W, Y के बराबर हो सकता है)", "केवल I", "कोई भी नहीं",
             "I और II दोनों मिलकर चाहिए", "या तो I या II"])}

<h2>समय रणनीति</h2>
{ul(["कथन वाले प्रश्न: 30–45 सेकंड। कथन और हर निष्कर्ष में मुख्य शब्द (सभी, केवल, कुछ, शायद) रेखांकित कीजिए।",
     "तर्क: हर तर्क के लिए अलग से तय कीजिए 'गंभीर और सीधा?' — एक तर्क का असर दूसरे पर मत पड़ने दीजिए।",
     "असमिकाएँ: हर एक 20 सेकंड — श्रृंखला एक बार बनाइए और सभी निष्कर्ष उसी से दीजिए।",
     "गद्यांश: पहले कथन पढ़िए, फिर मिलती पंक्ति के लिए गद्यांश सरसरी नज़र से देखिए।"])}
"""

CHAPTER = {
  "slug": "statement-conclusion", "subject": "reasoning",
  "title": {"en": "Statement and Conclusion — Tricky Notes", "hi": "कथन और निष्कर्ष — ट्रिकी नोट्स"},
  "sub": {"en": "Conclusions, assumptions, strong and weak arguments, courses of action, passage judgement, inequalities and data sufficiency — rules, traps, solved examples and practice",
          "hi": "निष्कर्ष, पूर्वधारणाएँ, मज़बूत और कमज़ोर तर्क, कार्यवाही, गद्यांश निर्णय, असमिकाएँ और पर्याप्तता — नियम, जाल, हल उदाहरण और अभ्यास"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-statement-conclusion-questions.html",
  "notes": "statement-conclusion-notes.html", "hub": {"section": "reasoning", "name": "Statement & Conclusion", "icon": "📜"},
  "caption": {
    "en": ["Take the statement as true — no outside facts",
           "All / only / always in a conclusion? Usually it fails",
           "Strong argument = serious, direct, general reason",
           "Inequality: opposite signs mean no relation"],
    "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "K > L ≥ M < N. I: K > M. II: L > N.", "hi": "K > L ≥ M < N। I: K > M। II: L > N।"},
     "o": ["Only I", "Only II", "Either I or II", "Neither"], "a": 0, "e": "K > L ≥ M gives K > M. L and N meet across opposite signs (M < N), so no relation."},
    {"q": {"en": "Should hunting of wild animals be banned? 1: Yes, species may become extinct. 2: No, it gives cheaper meat.",
           "hi": "क्या वन्य जीवों का शिकार प्रतिबंधित हो? 1: हाँ, प्रजातियाँ विलुप्त हो सकती हैं। 2: नहीं, इससे सस्ता मांस मिलता है।"},
     "o": ["Only 1 is strong", "Only 2 is strong", "Both are strong", "Neither is strong"], "a": 0, "e": "1 gives a serious, direct reason; 2 is a small selfish benefit."},
    {"q": {"en": "Every Monday is a working day. Today is a working day. I: Today is Monday. II: Only Monday is a working day.",
           "hi": "हर सोमवार कार्यदिवस है। आज कार्यदिवस है। I: आज सोमवार है। II: केवल सोमवार कार्यदिवस है।"},
     "o": ["Only I", "Only II", "Both", "Neither"], "a": 3, "e": "Other days can also be working days, so neither is forced."}],
}
