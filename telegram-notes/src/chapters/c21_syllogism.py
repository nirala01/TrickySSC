from lib import *


def basics(L):
    c = [(70, 88, 46, "", BLUE), (70, 98, 20, "", ORANGE),
         (186, 88, 30, "", ORANGE), (228, 88, 30, "", BLUE),
         (318, 88, 26, "", ORANGE), (378, 88, 26, "", BLUE),
         (458, 88, 30, "", ORANGE), (500, 88, 30, "", BLUE)]
    t = [(70, 54, "B", 12, BLUE), (70, 103, "A", 12, ORANGE),
         (176, 92, "A", 12, ORANGE), (238, 92, "B", 12, BLUE),
         (318, 92, "A", 12, ORANGE), (378, 92, "B", 12, BLUE),
         (446, 92, "A ★", 12, ORANGE), (510, 92, "B", 12, BLUE),
         (70, 156, L[0], 10.5, NAVY), (207, 156, L[1], 10.5, NAVY), (348, 156, L[2], 10.5, NAVY), (479, 156, L[3], 10.5, NAVY),
         (479, 140, L[4], 9, GREY, False)]
    return svg_circles(c, t, 550, 166)

B_EN = basics(["All A are B", "Some A are B", "No A is B", "Some A are not B", "★ = A outside B"])
B_HI = basics(["सभी A, B हैं", "कुछ A, B हैं", "कोई A, B नहीं", "कुछ A, B नहीं हैं", "★ = B से बाहर का A"])

def cases(L):
    c = [(110, 86, 50, "", BLUE), (110, 96, 22, "", ORANGE), (176, 86, 26, "", GREEN),
         (370, 86, 50, "", BLUE), (350, 98, 22, "", ORANGE), (394, 96, 26, "", GREEN)]
    t = [(110, 50, L[0], 11, BLUE), (110, 100, L[1], 10.5, ORANGE), (206, 58, L[2], 10.5, GREEN),
         (370, 50, L[0], 11, BLUE), (342, 102, L[1], 10.5, ORANGE), (448, 62, L[2], 10.5, GREEN),
         (130, 156, L[3], 10.5, NAVY), (385, 156, L[4], 10.5, NAVY)]
    return svg_circles(c, t, 520, 166)

C_EN = cases(["Plates", "Cups", "Spoons", "Case 1: no spoon is a cup", "Case 2: some spoons are cups"])
C_HI = cases(["प्लेट", "कप", "चम्मच", "स्थिति 1: कोई चम्मच कप नहीं", "स्थिति 2: कुछ चम्मच कप हैं"])

RULES_EN = table(["Statement 1", "Statement 2", "Definite conclusion (A–C)"], [
  ["All A are B", "All B are C", "All A are C"],
  ["All A are B", "No B is C", "No A is C"],
  ["Some A are B", "All B are C", "Some A are C"],
  ["Some A are B", "No B is C", "Some A are not C"],
  ["No A is B", "All B are C", "Some C are not A"],
  ["No A is B", "Some B are C", "Some C are not A"],
  ["All A are B", "Some B are C", "No definite conclusion"],
  ["Some + Some, No + No", "—", "No definite conclusion"]])
RULES_HI = table(["कथन 1", "कथन 2", "निश्चित निष्कर्ष (A–C)"], [
  ["सभी A, B हैं", "सभी B, C हैं", "सभी A, C हैं"],
  ["सभी A, B हैं", "कोई B, C नहीं", "कोई A, C नहीं"],
  ["कुछ A, B हैं", "सभी B, C हैं", "कुछ A, C हैं"],
  ["कुछ A, B हैं", "कोई B, C नहीं", "कुछ A, C नहीं हैं"],
  ["कोई A, B नहीं", "सभी B, C हैं", "कुछ C, A नहीं हैं"],
  ["कोई A, B नहीं", "कुछ B, C हैं", "कुछ C, A नहीं हैं"],
  ["सभी A, B हैं", "कुछ B, C हैं", "कोई निश्चित निष्कर्ष नहीं"],
  ["कुछ + कुछ, कोई नहीं + कोई नहीं", "—", "कोई निश्चित निष्कर्ष नहीं"]])

EN = f"""
{box("key","Where it comes","<b>SSC CGL / CHSL:</b> 1 question in most Tier 1 shifts — two or three statements and two conclusions, 'take the statements as true even if they differ from known facts'. "
 "<b>UP Police Constable:</b> 10 questions in 21 papers (2018–2026) — rare. "
 "<b>UP Police SI:</b> 46 questions in 27 papers (2021 and 2026), about <b>2 per paper</b>, with all four answer types: only I, only II, either, neither (and both). "
 "Target time: <b>30–45 seconds per question</b>.")}

<h2>1. The four statements as diagrams</h2>
{B_EN}
{ul(["<b>All A are B</b>: A sits fully inside B. B may be bigger.",
     "<b>Some A are B</b>: at least one A is a B. It does <b>not</b> say that some A are not B.",
     "<b>No A is B</b>: the circles never touch.",
     "<b>Some A are not B</b>: at least one A is outside B.",
     "Always take the statements as true, even when they sound silly ('All bats are balloons')."])}
{box("trap","Trap","Draw the <b>smallest</b> picture the statement allows. 'Some A are B' does not mean the circles stay apart elsewhere — A may even be fully inside B. A conclusion follows only if it is true in <b>every</b> possible picture.")}

<h2>2. Type 1 — Two statements: the rule table</h2>
{RULES_EN}
{ul(["Line the statements up so the common (middle) term is at the end of the first and the start of the second: A–B, B–C.",
     "If a statement is in the wrong order, convert it first (see section 3).",
     "If the table says 'no definite conclusion', check whether the two conclusions make an either–or pair (section 4)."])}

<h2>3. Type 2 — Conversion (turning a statement around)</h2>
{table(["Statement", "Turned around", "Not allowed"], [
  ["All A are B", "Some B are A", "All B are A"],
  ["Some A are B", "Some B are A", "—"],
  ["No A is B", "No B is A", "—"],
  ["Some A are not B", "No conversion", "Some B are not A"]])}
{box("trick","Quick check","'All songs are lyrics' → 'Some lyrics are songs' follows, but 'All lyrics are songs' does not.")}

<h2>4. Type 3 — Either I or II</h2>
{ul(["The two conclusions use the <b>same two terms</b>, and one of them must be true.",
     "Pairs that make 'either': <b>Some</b> + <b>No</b> (Some spoons are cups / No spoon is a cup), <b>All</b> + <b>Some … not</b>.",
     "Use 'either' only when <b>neither</b> conclusion follows by itself.",
     "'No bat is a wicket' and 'Some wickets are bats' are also a pair — 'Some wickets are bats' means the same as 'Some bats are wickets'."])}
{C_EN}
{box("ex","From the figure","All cups are plates; some plates are spoons. In case 1 no spoon is a cup, in case 2 some spoons are cups. Neither is sure, but one of them is always true → <b>either I or II</b>.")}

<h2>5. Type 4 — Three statements</h2>
{steps(["Draw the first two statements, then add the third circle.",
        "Check each conclusion: is it true in every drawing you can make?",
        "If you can draw one picture where the conclusion fails, it does not follow.",
        "Conclusions about terms from the first and third statements usually need the middle statement to link them."])}

<h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["All A are B → All B are A", "Only Some B are A follows"],
  ["Some + Some → Some", "No conclusion between the end terms"],
  ["Choosing 'either' when one follows", "Either is used only when neither follows alone"],
  ["Using real-world facts", "Only the given statements count"],
  ["Missing the pair in reverse words", "Some W are B = Some B are W"]])}

<h2>Solved examples</h2>
<div class="keep">{box("key","Example 1 — All + All","Statements: All songs are lyrics. All lyrics are goods.<br>Conclusions: I. All songs are goods. II. All goods are lyrics.")}
<p>All + All → All songs are goods (I ✓). Goods may be bigger than lyrics (II ✗). Answer: <b>Only I follows</b>.</p></div>
<div class="keep">{box("key","Example 2 — Some + All","Statements: Some girls are students. All students are boys.<br>Conclusions: I. Some girls are boys. II. No girl is a boy.")}
<p>Some + All → Some girls are boys (I ✓, so II ✗). Answer: <b>Only I follows</b>.</p></div>
<div class="keep">{box("key","Example 3 — Some + Some","Statements: Some reds are pinks. Some pinks are browns.<br>Conclusions: I. Some reds are browns. II. Some pinks are reds.")}
<p>Some + Some gives nothing between reds and browns (I ✗). II is just statement 1 turned around (✓). Answer: <b>Only II follows</b>.</p></div>
<div class="keep">{box("key","Example 4 — No + No","Statements: No bud is a flower. No flower is colourful.<br>Conclusions: I. All buds are colourful. II. Some colourful things are buds.")}
<p>No + No gives nothing. I and II are not a complementary pair (I is 'All', II is 'Some'). Answer: <b>Neither follows</b>.</p></div>
<div class="keep">{box("key","Example 5 — Either","Statements: All cups are plates. Some plates are spoons.<br>Conclusions: I. Some spoons are cups. II. No spoon is a cup.")}
<p>All + Some → nothing definite. I and II are a Some/No pair on the same terms (see the figure). Answer: <b>Either I or II follows</b>.</p></div>
<div class="keep">{box("key","Example 6 — Three statements","Statements: All pilots are doctors. Some doctors are singers. No singer is a dancer.<br>Conclusions: I. Some doctors are pilots. II. Some dancers are pilots.")}
<p>I is statement 1 turned around (✓). Pilots and dancers are not linked (II ✗). Answer: <b>Only I follows</b>.</p></div>
<div class="keep">{box("key","Example 7 — Some + No","Statements: Some teachers are writers. No writer is a painter.<br>Conclusions: I. Some teachers are not painters. II. Some painters are teachers.")}
<p>Some + No → Some teachers are not painters (I ✓). II is not sure. Answer: <b>Only I follows</b>.</p></div>
<div class="keep">{box("key","Example 8 — All + No","Statements: All apples are fruits. No fruit is a stone.<br>Conclusions: I. No apple is a stone. II. Some stones are apples.")}
<p>All + No → No apple is a stone (I ✓, so II ✗). Answer: <b>Only I follows</b>.</p></div>

<h2 class="pb">Practice questions</h2>
{practice([
 "All deer are bears. All rats are deer. I: All rats are bears. II: All bears are deer.",
 "Some men are women. Some women are people. I: Some men are people. II: Some women are men.",
 "Some rats are bears. All bears are deer. I: Some rats are deer. II: No rat is a deer.",
 "No cat is a dog. All dogs are pets. I: Some pets are not cats. II: No pet is a cat.",
 "All roses are flowers. Some flowers are red. I: Some roses are red. II: No rose is red.",
 "All books are pens. No pen is a pencil. I: No book is a pencil. II: Some pens are books.",
 "Some kings are queens. No queen is a minister. I: Some ministers are kings. II: Some kings are not ministers.",
 "All A are B. All B are C. All C are D. I: All A are D. II: Some D are B.",
 "No bat is a ball. No ball is a wicket. I: No bat is a wicket. II: Some wickets are bats.",
 "Some cars are buses. All buses are trucks. Some trucks are vans. I: Some cars are trucks. II: Some vans are buses."],
 "Answers:", ["Only I", "Only II", "Only I", "Only I", "Either I or II", "Both", "Only II", "Both", "Either I or II", "Only I"])}

<h2>Time strategy</h2>
{ul(["Give 30–45 seconds: write the statements as short symbols (A → B, A ∩ B, A ✕ B) and use the rule table.",
     "Check conversions first — many conclusions are just a statement turned around.",
     "Before marking 'neither', look for an either–or pair on the same two terms."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL / CHSL:</b> अधिकतर Tier 1 शिफ्ट में 1 प्रश्न — दो या तीन कथन और दो निष्कर्ष, 'कथनों को सत्य मानिए चाहे वे ज्ञात तथ्यों से भिन्न हों'। "
 "<b>UP पुलिस कांस्टेबल:</b> 21 पेपर (2018–2026) में 10 प्रश्न — कम। "
 "<b>UP पुलिस SI:</b> 27 पेपर (2021 और 2026) में 46 प्रश्न, लगभग <b>हर पेपर में 2</b>, जिनमें सभी उत्तर प्रकार आते हैं: केवल I, केवल II, या तो, कोई नहीं (और दोनों)। "
 "लक्ष्य समय: <b>हर प्रश्न 30–45 सेकंड</b>।")}

<h2>1. चारों कथन आरेख के रूप में</h2>
{B_HI}
{ul(["<b>सभी A, B हैं</b>: A पूरा B के अंदर। B बड़ा हो सकता है।",
     "<b>कुछ A, B हैं</b>: कम से कम एक A, B है। इसका अर्थ यह <b>नहीं</b> कि कुछ A, B नहीं हैं।",
     "<b>कोई A, B नहीं</b>: वृत्त कभी नहीं छूते।",
     "<b>कुछ A, B नहीं हैं</b>: कम से कम एक A, B से बाहर है।",
     "कथनों को हमेशा सत्य मानिए, चाहे वे अजीब लगें ('सभी बल्ले गुब्बारे हैं')।"])}
{box("trap","जाल","कथन जितनी अनुमति दे, उतना <b>न्यूनतम</b> चित्र बनाइए। 'कुछ A, B हैं' का अर्थ यह नहीं कि बाकी जगह वृत्त अलग रहेंगे — A पूरा B के अंदर भी हो सकता है। निष्कर्ष तभी निकलता है जब वह <b>हर</b> संभव चित्र में सत्य हो।")}

<h2>2. प्रकार 1 — दो कथन: नियम तालिका</h2>
{RULES_HI}
{ul(["कथनों को ऐसे रखिए कि साझा (मध्य) पद पहले कथन के अंत में और दूसरे के शुरू में हो: A–B, B–C।",
     "यदि कोई कथन उल्टे क्रम में हो, तो पहले उसे पलटिए (भाग 3 देखिए)।",
     "यदि तालिका कहे 'कोई निश्चित निष्कर्ष नहीं', तो देखिए कि दोनों निष्कर्ष 'या तो–या' जोड़ा बनाते हैं या नहीं (भाग 4)।"])}

<h2>3. प्रकार 2 — रूपांतरण (कथन को पलटना)</h2>
{table(["कथन", "पलटने पर", "अनुमति नहीं"], [
  ["सभी A, B हैं", "कुछ B, A हैं", "सभी B, A हैं"],
  ["कुछ A, B हैं", "कुछ B, A हैं", "—"],
  ["कोई A, B नहीं", "कोई B, A नहीं", "—"],
  ["कुछ A, B नहीं हैं", "कोई रूपांतरण नहीं", "कुछ B, A नहीं हैं"]])}
{box("trick","त्वरित जाँच","'सभी गीत, गीतिकाएँ हैं' → 'कुछ गीतिकाएँ, गीत हैं' निकलता है, पर 'सभी गीतिकाएँ, गीत हैं' नहीं।")}

<h2>4. प्रकार 3 — या तो I या II</h2>
{ul(["दोनों निष्कर्षों में <b>वही दो पद</b> हों, और दोनों में से एक सत्य होना ही चाहिए।",
     "'या तो' बनाने वाले जोड़े: <b>कुछ</b> + <b>कोई नहीं</b> (कुछ चम्मच कप हैं / कोई चम्मच कप नहीं), <b>सभी</b> + <b>कुछ … नहीं</b>।",
     "'या तो' तभी चुनिए जब <b>कोई भी</b> निष्कर्ष अकेले न निकलता हो।",
     "'कोई बल्ला विकेट नहीं' और 'कुछ विकेट बल्ले हैं' भी जोड़ा हैं — 'कुछ विकेट बल्ले हैं' = 'कुछ बल्ले विकेट हैं'।"])}
{C_HI}
{box("ex","चित्र से","सभी कप प्लेट हैं; कुछ प्लेट चम्मच हैं। स्थिति 1 में कोई चम्मच कप नहीं, स्थिति 2 में कुछ चम्मच कप हैं। दोनों में से कोई निश्चित नहीं, पर एक हमेशा सत्य है → <b>या तो I या II</b>।")}

<h2>5. प्रकार 4 — तीन कथन</h2>
{steps(["पहले दो कथनों का चित्र बनाइए, फिर तीसरा वृत्त जोड़िए।",
        "हर निष्कर्ष जाँचिए: क्या वह आपके बनाए हर चित्र में सत्य है?",
        "यदि एक भी चित्र ऐसा बने जिसमें निष्कर्ष असत्य हो, तो वह नहीं निकलता।",
        "पहले और तीसरे कथन के पदों वाले निष्कर्ष को जोड़ने के लिए आमतौर पर बीच वाला कथन चाहिए।"])}

<h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["सभी A, B हैं → सभी B, A हैं", "केवल 'कुछ B, A हैं' निकलता है"],
  ["कुछ + कुछ → कुछ", "छोर के पदों में कोई निष्कर्ष नहीं"],
  ["एक निकलने पर भी 'या तो' चुनना", "'या तो' तभी जब अकेले कोई न निकले"],
  ["दुनिया के तथ्य लगाना", "केवल दिए गए कथन मान्य हैं"],
  ["उल्टे शब्दों वाला जोड़ा न पहचानना", "कुछ W, B हैं = कुछ B, W हैं"]])}

<h2>हल उदाहरण</h2>
<div class="keep">{box("key","उदाहरण 1 — सभी + सभी","कथन: सभी गीत गीतिकाएँ हैं। सभी गीतिकाएँ वस्तुएँ हैं।<br>निष्कर्ष: I. सभी गीत वस्तुएँ हैं। II. सभी वस्तुएँ गीतिकाएँ हैं।")}
<p>सभी + सभी → सभी गीत वस्तुएँ हैं (I ✓)। वस्तुएँ गीतिकाओं से बड़ी हो सकती हैं (II ✗)। उत्तर: <b>केवल I निकलता है</b>।</p></div>
<div class="keep">{box("key","उदाहरण 2 — कुछ + सभी","कथन: कुछ लड़कियाँ छात्र हैं। सभी छात्र लड़के हैं।<br>निष्कर्ष: I. कुछ लड़कियाँ लड़के हैं। II. कोई लड़की लड़का नहीं है।")}
<p>कुछ + सभी → कुछ लड़कियाँ लड़के हैं (I ✓, इसलिए II ✗)। उत्तर: <b>केवल I निकलता है</b>।</p></div>
<div class="keep">{box("key","उदाहरण 3 — कुछ + कुछ","कथन: कुछ लाल गुलाबी हैं। कुछ गुलाबी भूरे हैं।<br>निष्कर्ष: I. कुछ लाल भूरे हैं। II. कुछ गुलाबी लाल हैं।")}
<p>कुछ + कुछ से लाल और भूरे में कुछ नहीं निकलता (I ✗)। II केवल कथन 1 को पलटना है (✓)। उत्तर: <b>केवल II निकलता है</b>।</p></div>
<div class="keep">{box("key","उदाहरण 4 — कोई नहीं + कोई नहीं","कथन: कोई कली फूल नहीं है। कोई फूल रंगीन नहीं है।<br>निष्कर्ष: I. सभी कलियाँ रंगीन हैं। II. कुछ रंगीन वस्तुएँ कलियाँ हैं।")}
<p>कोई नहीं + कोई नहीं से कुछ नहीं निकलता। I और II पूरक जोड़ा नहीं हैं (I 'सभी' है, II 'कुछ')। उत्तर: <b>कोई भी नहीं निकलता</b>।</p></div>
<div class="keep">{box("key","उदाहरण 5 — या तो","कथन: सभी कप प्लेट हैं। कुछ प्लेट चम्मच हैं।<br>निष्कर्ष: I. कुछ चम्मच कप हैं। II. कोई चम्मच कप नहीं है।")}
<p>सभी + कुछ → कुछ निश्चित नहीं। I और II उन्हीं पदों पर कुछ/कोई नहीं का जोड़ा हैं (चित्र देखिए)। उत्तर: <b>या तो I या II निकलता है</b>।</p></div>
<div class="keep">{box("key","उदाहरण 6 — तीन कथन","कथन: सभी पायलट डॉक्टर हैं। कुछ डॉक्टर गायक हैं। कोई गायक नर्तक नहीं है।<br>निष्कर्ष: I. कुछ डॉक्टर पायलट हैं। II. कुछ नर्तक पायलट हैं।")}
<p>I कथन 1 को पलटना है (✓)। पायलट और नर्तक जुड़े नहीं हैं (II ✗)। उत्तर: <b>केवल I निकलता है</b>।</p></div>
<div class="keep">{box("key","उदाहरण 7 — कुछ + कोई नहीं","कथन: कुछ शिक्षक लेखक हैं। कोई लेखक चित्रकार नहीं है।<br>निष्कर्ष: I. कुछ शिक्षक चित्रकार नहीं हैं। II. कुछ चित्रकार शिक्षक हैं।")}
<p>कुछ + कोई नहीं → कुछ शिक्षक चित्रकार नहीं हैं (I ✓)। II निश्चित नहीं। उत्तर: <b>केवल I निकलता है</b>।</p></div>
<div class="keep">{box("key","उदाहरण 8 — सभी + कोई नहीं","कथन: सभी सेब फल हैं। कोई फल पत्थर नहीं है।<br>निष्कर्ष: I. कोई सेब पत्थर नहीं है। II. कुछ पत्थर सेब हैं।")}
<p>सभी + कोई नहीं → कोई सेब पत्थर नहीं (I ✓, इसलिए II ✗)। उत्तर: <b>केवल I निकलता है</b>।</p></div>

<h2 class="pb">अभ्यास प्रश्न</h2>
{practice([
 "सभी हिरण भालू हैं। सभी चूहे हिरण हैं। I: सभी चूहे भालू हैं। II: सभी भालू हिरण हैं।",
 "कुछ पुरुष महिलाएँ हैं। कुछ महिलाएँ लोग हैं। I: कुछ पुरुष लोग हैं। II: कुछ महिलाएँ पुरुष हैं।",
 "कुछ चूहे भालू हैं। सभी भालू हिरण हैं। I: कुछ चूहे हिरण हैं। II: कोई चूहा हिरण नहीं है।",
 "कोई बिल्ली कुत्ता नहीं है। सभी कुत्ते पालतू हैं। I: कुछ पालतू बिल्लियाँ नहीं हैं। II: कोई पालतू बिल्ली नहीं है।",
 "सभी गुलाब फूल हैं। कुछ फूल लाल हैं। I: कुछ गुलाब लाल हैं। II: कोई गुलाब लाल नहीं है।",
 "सभी किताबें पेन हैं। कोई पेन पेंसिल नहीं है। I: कोई किताब पेंसिल नहीं है। II: कुछ पेन किताबें हैं।",
 "कुछ राजा रानियाँ हैं। कोई रानी मंत्री नहीं है। I: कुछ मंत्री राजा हैं। II: कुछ राजा मंत्री नहीं हैं।",
 "सभी A, B हैं। सभी B, C हैं। सभी C, D हैं। I: सभी A, D हैं। II: कुछ D, B हैं।",
 "कोई बल्ला गेंद नहीं है। कोई गेंद विकेट नहीं है। I: कोई बल्ला विकेट नहीं है। II: कुछ विकेट बल्ले हैं।",
 "कुछ कारें बसें हैं। सभी बसें ट्रक हैं। कुछ ट्रक वैन हैं। I: कुछ कारें ट्रक हैं। II: कुछ वैन बसें हैं।"],
 "उत्तर:", ["केवल I", "केवल II", "केवल I", "केवल I", "या तो I या II", "दोनों", "केवल II", "दोनों", "या तो I या II", "केवल I"])}

<h2>समय रणनीति</h2>
{ul(["30–45 सेकंड दीजिए: कथनों को छोटे चिह्नों में लिखिए (A → B, A ∩ B, A ✕ B) और नियम तालिका लगाइए।",
     "पहले रूपांतरण जाँचिए — कई निष्कर्ष केवल किसी कथन को पलटना होते हैं।",
     "'कोई नहीं' चुनने से पहले उन्हीं दो पदों पर 'या तो' वाला जोड़ा खोजिए।"])}
"""

CHAPTER = {
  "slug": "syllogism", "subject": "reasoning",
  "title": {"en": "Syllogism — Tricky Notes", "hi": "न्याय निगमन (सिलॉजिज़्म) — ट्रिकी नोट्स"},
  "sub": {"en": "Statements as diagrams, the two-statement rule table, conversion, either–or pairs and three-statement questions — rules, traps, solved examples and practice",
          "hi": "कथनों के आरेख, दो कथनों की नियम तालिका, रूपांतरण, 'या तो–या' जोड़े और तीन कथन वाले प्रश्न — नियम, जाल, हल उदाहरण और अभ्यास"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-syllogism-questions.html",
  "notes": "syllogism-notes.html", "hub": {"section": "reasoning", "name": "Syllogism", "icon": "🧠"},
  "caption": {
    "en": ["All + All = All · Some + All = Some",
           "Some + Some and No + No give no conclusion",
           "All A are B turns into Some B are A — never All B are A",
           "Either–or: same two terms, Some + No, and neither follows alone"],
    "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "All A are B. All B are C. Conclusions: I. All A are C. II. All C are A.",
           "hi": "सभी A, B हैं। सभी B, C हैं। निष्कर्ष: I. सभी A, C हैं। II. सभी C, A हैं।"},
     "o": ["Only I", "Only II", "Both", "Neither"], "a": 0, "e": "All + All gives All A are C. C may be bigger, so II does not follow."},
    {"q": {"en": "Some cats are pets. Some pets are dogs. I. Some cats are dogs. II. Some pets are cats.",
           "hi": "कुछ बिल्लियाँ पालतू हैं। कुछ पालतू कुत्ते हैं। I. कुछ बिल्लियाँ कुत्ते हैं। II. कुछ पालतू बिल्लियाँ हैं।"},
     "o": ["Only I", "Only II", "Both", "Neither"], "a": 1, "e": "Some + Some gives nothing for cats–dogs; II is statement 1 turned around."},
    {"q": {"en": "All roses are flowers. Some flowers are red. I. Some roses are red. II. No rose is red.",
           "hi": "सभी गुलाब फूल हैं। कुछ फूल लाल हैं। I. कुछ गुलाब लाल हैं। II. कोई गुलाब लाल नहीं है।"},
     "o": ["Only I", "Only II", "Either I or II", "Neither"], "a": 2, "e": "Neither is sure, but they are a Some/No pair on the same terms, so one must be true."}],
}
