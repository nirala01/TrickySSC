from lib import *

COUNTS = ["T×2", "R×2", "A×2", "N×2", "O×2", "S×1", "F×1", "M×1", "I×1"]
SWAP_SRC = list("ADMINISTRATION"); SWAP_DST = list("DAIMINTSARITNO")
SWAP_MV = ["→" if i % 2 == 0 else "←" for i in range(14)]
HALF_SRC = list("PRODUCTIVE"); HALF_DST = list("UDORPEVITC")
PAIRS = [(0, 5), (2, 3), (3, 5)]

DICT_EN = table(["Word", "Same start", "First different letter", "Place"], [
  ["Infant", "Inf", "<b>a</b>", "1"], ["Infection", "Inf", "<b>e</b> (then c)", "2"],
  ["Inferior", "Inf", "<b>e</b> (then r)", "3"], ["Infinite", "Inf", "<b>i</b>", "4"], ["Inflation", "Inf", "<b>l</b>", "5"]])
DICT_HI = table(["शब्द", "एक जैसा आरंभ", "पहला अलग अक्षर", "स्थान"], [
  ["Infant", "Inf", "<b>a</b>", "1"], ["Infection", "Inf", "<b>e</b> (फिर c)", "2"],
  ["Inferior", "Inf", "<b>e</b> (फिर r)", "3"], ["Infinite", "Inf", "<b>i</b>", "4"], ["Inflation", "Inf", "<b>l</b>", "5"]])

EN = f"""
{box("key","Where it comes","<b>SSC CGL / CHSL:</b> 0–1 question in a Tier 1 shift — dictionary order, a word that can or cannot be formed, or a jumbled word. "
 "<b>UP Police Constable:</b> 68 questions in 21 papers (2018–2026), about <b>3 per paper</b> — mostly 'which word can / cannot be formed from the letters of …' and rearranging letters into a meaningful word. "
 "<b>UP Police SI:</b> 82 questions in 27 papers (2021 and 2026), about <b>3 per paper</b> — letters changing places in pairs, halves reversed, letters changed then arranged, small and capital letters, dictionary order and word formation. "
 "Target time: <b>20–40 seconds per question</b>.")}

<h2>1. Type 1 — Which word can / cannot be formed</h2>
{svg_ranks(COUNTS, label="TRANSFORMATION — count each letter once")}
{ul(["Write the letter count of the given word once (above). Then check each option against it.",
     "An option fails if it uses a letter that is <b>not there</b>, or uses a letter <b>more times</b> than it appears.",
     "Check the rare letters first (E, U, G, double letters) — most wrong options fail on one of them.",
     "Unless the question says otherwise, each letter may be used only as many times as it appears."])}
{box("key","Quick check","From TRANSFORMATION: FORMAT ✓, STATION ✓, MOTION ✓ (O appears twice), ROTATE ✗ — there is no E.")}
{box("trap","Trap","'Without repeating any letter' still lets you use a letter twice if the given word has it twice: MOTION from TRANSFORMATION is fine.")}

<h2>2. Type 2 — Rearrange letters into a meaningful word</h2>
{ul(["Count the letters and vowels first; the right option must have exactly the same letters.",
     "Look for common endings and starts: -TION, -MENT, -ING, -ER, PRE-, UN-, CON-.",
     "Numbered letters (1. D 2. G 3. R 4. A 5. N): find the word first (GRAND), then write the numbers in that order (2, 3, 4, 5, 1).",
     "'Name of a country / fruit / animal': the category tells you what to look for — think of names with that many letters."])}
{box("trap","Trap","Options often have one letter changed (ENVIROMENT, ENVIORNMENT). Match the spelling letter by letter with the given letters.")}

<h2>3. Type 3 — Dictionary order and letters in order</h2>
{DICT_EN}
{ul(["Compare letter by letter from the start; the <b>first different letter</b> decides the order.",
     "A shorter word that is the start of a longer word comes first: Pre before Present.",
     "'Which word has its letters in alphabetical order?' — each letter must come after the one before it: ALMOST ✓ (A L M O S T)."])}

<h2>4. Type 4 — Letters changing places, halves reversed</h2>
{svg_letter_map(SWAP_SRC, SWAP_DST, SWAP_MV, "ADMINISTRATION: 1st↔2nd, 3rd↔4th, … in pairs", gap=34)}
{ul(["In pairs: swap 1–2, 3–4, 5–6 … If the word has an odd number of letters, the last letter stays.",
     "Halves reversed: split the word into two equal halves, reverse the half (or halves) the question names.",
     "Position from the right in a word of n letters = n − (position from the left) + 1.",
     "Work only on the letters the question asks about — you rarely need the whole new word."])}
{svg_letter_map(HALF_SRC, HALF_DST, ["", "", "", "", "", "", "", "", "", ""], "PRODUCTIVE: both halves reversed → UDORP | EVITC")}
{box("trap","Trap","Read 'from the left' and 'from the right' carefully, and count positions in the <b>new</b> word, not the old one.")}

<h2>5. Type 5 — Letters changed, then arranged</h2>
{ul(["Change the letters as told (vowel → next letter, consonant → previous letter, and so on). Write the new letters in a row.",
     "Then arrange them as told (alphabetically, reversed) and pick the position asked.",
     "Small and capital letters: mark which letters change, then reverse or arrange — the case goes with the letter.",
     "Vowels removed: cross out A, E, I, O, U first, then arrange what is left."])}
{box("key","Quick check","INSTRUMENT, vowels removed: N S T R M N T → arranged M N N R S T T. The 4th letter from the left is R.")}

<h2>6. Type 6 — Pairs of letters</h2>
{svg_letter_pairs("MASTER", PAIRS, "MASTER: 3 pairs (MR, ST, TR) — alphabet numbers shown below")}
{ul(["Question: how many pairs of letters have as many letters between them in the word as in the English alphabet?",
     "Write the alphabet number under each letter. For every two letters, the gap in the word must equal the difference of their numbers.",
     "Check both directions (forward like S→T and backward like T→R) — both count.",
     "Start with each letter and check only the letters to its right, so no pair is counted twice."])}
{box("trap","Trap","Adjacent letters count only if they are next to each other in the alphabet too (S T ✓, A S ✗).")}

<h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["Using a letter more times than given", "Write the letter count first"],
  ["One-letter spelling change in options", "Match letter by letter"],
  ["Odd number of letters in pair swap", "The last letter stays where it is"],
  ["Counting position in the old word", "Count in the new word"],
  ["Missing backward letter pairs", "Check both directions"]])}

<h2>Solved examples</h2>
<div class="keep">{box("key","Example 1 — Cannot be formed","Which word cannot be formed from the letters of TRANSFORMATION? (a) FORMAT (b) STATION (c) MOTION (d) ROTATE")}
<p>TRANSFORMATION has no E, so ROTATE cannot be formed → <b>(d)</b>.</p></div>
<div class="keep">{box("key","Example 2 — Jumbled word","Rearrange TNEAMPLARI into a meaningful word.")}
<p>10 letters with A twice and the ending -MENT → <b>PARLIAMENT</b>.</p></div>
<div class="keep">{box("key","Example 3 — Numbered letters","1. D 2. G 3. R 4. A 5. N — which order of numbers gives a meaningful word?")}
<p>The word is GRAND = G R A N D → <b>2, 3, 4, 5, 1</b>.</p></div>
<div class="keep">{box("key","Example 4 — Dictionary order","Arrange in dictionary order: Infection, Infant, Inferior, Inflation, Infinite. Which comes third?")}
<p>Infant, Infection, Inferior, Infinite, Inflation (see the table in section 3) → <b>Inferior</b>.</p></div>
<div class="keep">{box("key","Example 5 — Pair swap","The 1st and 2nd letters of ADMINISTRATION change places, so do the 3rd and 4th, and so on. Which letter is 7th from the right in the new word?")}
<p>New word DAIMINTSARITNO (14 letters). 7th from the right = 14 − 7 + 1 = 8th from the left = <b>S</b>.</p></div>
<div class="keep">{box("key","Example 6 — Halves reversed","Both halves of PRODUCTIVE are written in reverse order. Which letter is 4th from the right?")}
<p>PRODU | CTIVE → UDORP | EVITC. 4th from the right = <b>V</b>.</p></div>
<div class="keep">{box("key","Example 7 — Changed, then arranged","In DRAGON, each vowel becomes the next letter and each consonant the previous letter; the new letters are then arranged alphabetically. Which letter is 3rd from the left?")}
<p>D→C, R→Q, A→B, G→F, O→P, N→M → C Q B F P M. Arranged: B C F M P Q → <b>F</b>.</p></div>
<div class="keep">{box("key","Example 8 — Pairs of letters","How many pairs of letters in MASTER have as many letters between them in the word as in the alphabet?")}
<p>M(13)–R(18): 5 apart in both ✓, S(19)–T(20) ✓, T(20)–R(18): 2 apart in both ✓ → <b>3</b> (see the figure in section 6).</p></div>

<h2 class="pb" style="break-before:page">Practice questions</h2>
{practice([
 "Which word cannot be formed from EXAMINATION? (a) NATION (b) TAXI (c) MEAT (d) EXAMPLE",
 "Which word cannot be formed from CONSTITUTION? (a) TUITION (b) UNIT (c) COTTON (d) NOTICE",
 "Rearrange EUTRPEATMRE into a meaningful word.",
 "Arrange in dictionary order: Pressure, Present, Preserve, Prestige, Presence. Which comes second?",
 "In PERFORMANCE the letters change places in pairs (1st↔2nd, 3rd↔4th …). Which letter is 5th from the left?",
 "The second half of ELECTRONIC is written in reverse. Which letter is 3rd from the right?",
 "How many pairs of letters in FOREST have as many letters between them in the word as in the alphabet?",
 "How many such pairs are there in DEPTH?",
 "In INSTRUMENT the vowels are removed and the rest are arranged alphabetically. Which letter is 4th from the left?",
 "Which word has its letters in alphabetical order? (a) ABHOR (b) ADMIT (c) APPLE (d) ACTOR",
 "1. T 2. E 3. G 4. R 5. I — which order gives a meaningful word?"],
 "Answers:", ["(d) — no P or L", "(d) — no E", "TEMPERATURE", "Present (Presence, Present, Preserve…)", "R (EPFRROAMCNE)",
              "N (ELECTCINOR)", "1 (ST)", "3 (DE, DH, EH)", "R (M N N R S T T)", "(a) ABHOR", "1, 5, 3, 2, 4 (TIGER)"])}

<h2>Time strategy</h2>
{ul(["Can / cannot be formed: check rare letters and double letters first — 15–20 seconds.",
     "Pair swap, halves and positions: write only the part of the new word you need — 30 seconds.",
     "Dictionary order: compare from the first different letter, and write the order with numbers, not whole words.",
     "Jumbled words: if no word comes in 20 seconds, check the options letter by letter instead."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL / CHSL:</b> एक Tier 1 शिफ्ट में 0–1 प्रश्न — शब्दकोश क्रम, कौन-सा शब्द बन सकता / नहीं बन सकता, या उलझे अक्षरों से शब्द। "
 "<b>UP पुलिस कांस्टेबल:</b> 21 पेपर (2018–2026) में 68 प्रश्न, लगभग <b>हर पेपर में 3</b> — ज़्यादातर '… के अक्षरों से कौन-सा शब्द बन सकता / नहीं बन सकता' और अक्षरों को सार्थक शब्द में सजाना। "
 "<b>UP पुलिस SI:</b> 27 पेपर (2021 और 2026) में 82 प्रश्न, लगभग <b>हर पेपर में 3</b> — जोड़ों में अक्षरों की अदला-बदली, आधा शब्द उल्टा, अक्षर बदलकर क्रम में लगाना, छोटे-बड़े अक्षर, शब्दकोश क्रम और शब्द निर्माण। "
 "लक्ष्य समय: <b>हर प्रश्न 20–40 सेकंड</b>।")}

<h2>1. प्रकार 1 — कौन-सा शब्द बन सकता / नहीं बन सकता</h2>
{svg_ranks(COUNTS, label="TRANSFORMATION — हर अक्षर एक बार गिनिए")}
{ul(["दिए गए शब्द के अक्षरों की गिनती एक बार लिख लीजिए (ऊपर)। फिर हर विकल्प को उससे मिलाइए।",
     "विकल्प गलत है यदि उसमें ऐसा अक्षर है जो <b>है ही नहीं</b>, या कोई अक्षर दिए गए से <b>ज़्यादा बार</b> है।",
     "पहले दुर्लभ अक्षर देखिए (E, U, G, दोहरे अक्षर) — ज़्यादातर गलत विकल्प इन्हीं में से किसी पर फँसते हैं।",
     "जब तक प्रश्न कुछ और न कहे, हर अक्षर उतनी ही बार लिया जा सकता है जितनी बार वह शब्द में है।"])}
{box("key","झटपट जाँच","TRANSFORMATION से: FORMAT ✓, STATION ✓, MOTION ✓ (O दो बार है), ROTATE ✗ — E नहीं है।")}
{box("trap","जाल","'किसी अक्षर को दोहराए बिना' का मतलब यह नहीं कि दो बार वाला अक्षर एक ही बार ले सकते हैं: TRANSFORMATION से MOTION बन जाता है।")}

<h2>2. प्रकार 2 — अक्षरों को सार्थक शब्द में सजाना</h2>
{ul(["पहले अक्षर और स्वर गिनिए; सही विकल्प में बिल्कुल वही अक्षर होने चाहिए।",
     "आम अंत और आरंभ खोजिए: -TION, -MENT, -ING, -ER, PRE-, UN-, CON-।",
     "क्रमांक वाले अक्षर (1. D 2. G 3. R 4. A 5. N): पहले शब्द खोजिए (GRAND), फिर उसी क्रम में संख्याएँ लिखिए (2, 3, 4, 5, 1)।",
     "'किसी देश / फल / जानवर का नाम': श्रेणी बताती है कि क्या खोजना है — उतने अक्षरों वाले नाम सोचिए।"])}
{box("trap","जाल","विकल्पों में अक्सर एक अक्षर बदला होता है (ENVIROMENT, ENVIORNMENT)। दिए गए अक्षरों से वर्तनी अक्षर-दर-अक्षर मिलाइए।")}

<h2>3. प्रकार 3 — शब्दकोश क्रम और क्रम में अक्षर</h2>
{DICT_HI}
{ul(["आरंभ से अक्षर-दर-अक्षर मिलाइए; <b>पहला अलग अक्षर</b> क्रम तय करता है।",
     "जो छोटा शब्द किसी लंबे शब्द का आरंभ है, वह पहले आता है: Pre, Present से पहले।",
     "'किस शब्द के अक्षर वर्णमाला क्रम में हैं?' — हर अक्षर अपने पिछले अक्षर के बाद आना चाहिए: ALMOST ✓ (A L M O S T)।"])}

<h2>4. प्रकार 4 — अक्षरों की अदला-बदली, आधा शब्द उल्टा</h2>
{svg_letter_map(SWAP_SRC, SWAP_DST, SWAP_MV, "ADMINISTRATION: पहला↔दूसरा, तीसरा↔चौथा, … जोड़ों में", gap=34)}
{ul(["जोड़ों में: 1–2, 3–4, 5–6 … की अदला-बदली। शब्द में अक्षर विषम हों तो अंतिम अक्षर वहीं रहता है।",
     "आधा शब्द उल्टा: शब्द को दो बराबर भागों में बाँटिए, प्रश्न में बताया गया भाग (या दोनों) उल्टा लिखिए।",
     "n अक्षरों वाले शब्द में दाएँ से स्थान = n − (बाएँ से स्थान) + 1।",
     "केवल वही अक्षर निकालिए जो पूछे गए हैं — पूरा नया शब्द लिखने की ज़रूरत कम ही पड़ती है।"])}
{svg_letter_map(HALF_SRC, HALF_DST, ["", "", "", "", "", "", "", "", "", ""], "PRODUCTIVE: दोनों आधे उल्टे → UDORP | EVITC")}
{box("trap","जाल","'बाएँ से' और 'दाएँ से' ध्यान से पढ़िए, और स्थान <b>नए</b> शब्द में गिनिए, पुराने में नहीं।")}

<h2>5. प्रकार 5 — अक्षर बदलकर क्रम में लगाना</h2>
{ul(["बताए अनुसार अक्षर बदलिए (स्वर → अगला अक्षर, व्यंजन → पिछला अक्षर आदि)। नए अक्षर एक पंक्ति में लिखिए।",
     "फिर बताए अनुसार सजाइए (वर्णमाला क्रम, उल्टा) और पूछा गया स्थान चुनिए।",
     "छोटे और बड़े अक्षर: पहले चिह्नित कीजिए कि कौन-से अक्षर बदलेंगे, फिर उल्टा या क्रम में लगाइए — छोटा/बड़ा रूप अक्षर के साथ जाता है।",
     "स्वर हटाना: पहले A, E, I, O, U काटिए, फिर बचे अक्षर सजाइए।"])}
{box("key","झटपट जाँच","INSTRUMENT, स्वर हटाने पर: N S T R M N T → क्रम में M N N R S T T। बाएँ से चौथा अक्षर R है।")}

<h2>6. प्रकार 6 — अक्षरों के जोड़े</h2>
{svg_letter_pairs("MASTER", PAIRS, "MASTER: 3 जोड़े (MR, ST, TR) — नीचे वर्णमाला क्रमांक")}
{ul(["प्रश्न: कितने अक्षर-जोड़ों के बीच शब्द में उतने ही अक्षर हैं जितने अंग्रेज़ी वर्णमाला में?",
     "हर अक्षर के नीचे उसका वर्णमाला क्रमांक लिखिए। किन्हीं दो अक्षरों के लिए, शब्द में उनका अंतर क्रमांकों के अंतर के बराबर होना चाहिए।",
     "दोनों दिशाएँ देखिए (आगे जैसे S→T और पीछे जैसे T→R) — दोनों गिने जाते हैं।",
     "हर अक्षर से शुरू करके केवल उसके दाईं ओर के अक्षर जाँचिए, ताकि कोई जोड़ा दो बार न गिना जाए।"])}
{box("trap","जाल","पास-पास के अक्षर तभी गिने जाते हैं जब वे वर्णमाला में भी पास-पास हों (S T ✓, A S ✗)।")}

<h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["किसी अक्षर को दिए गए से ज़्यादा बार लेना", "पहले अक्षरों की गिनती लिखिए"],
  ["विकल्पों में एक अक्षर की वर्तनी बदली", "अक्षर-दर-अक्षर मिलाइए"],
  ["जोड़ों की अदला-बदली में विषम अक्षर", "अंतिम अक्षर अपनी जगह रहता है"],
  ["पुराने शब्द में स्थान गिनना", "नए शब्द में गिनिए"],
  ["पीछे की दिशा वाले जोड़े छोड़ना", "दोनों दिशाएँ जाँचिए"]])}

<h2>हल उदाहरण</h2>
<div class="keep">{box("key","उदाहरण 1 — नहीं बन सकता","TRANSFORMATION के अक्षरों से कौन-सा शब्द नहीं बन सकता? (a) FORMAT (b) STATION (c) MOTION (d) ROTATE")}
<p>TRANSFORMATION में E नहीं है, इसलिए ROTATE नहीं बन सकता → <b>(d)</b>।</p></div>
<div class="keep">{box("key","उदाहरण 2 — उलझा शब्द","TNEAMPLARI को सार्थक शब्द में सजाइए।")}
<p>10 अक्षर, A दो बार और अंत -MENT → <b>PARLIAMENT</b>।</p></div>
<div class="keep">{box("key","उदाहरण 3 — क्रमांक वाले अक्षर","1. D 2. G 3. R 4. A 5. N — संख्याओं का कौन-सा क्रम सार्थक शब्द बनाता है?")}
<p>शब्द GRAND = G R A N D → <b>2, 3, 4, 5, 1</b>।</p></div>
<div class="keep">{box("key","उदाहरण 4 — शब्दकोश क्रम","शब्दकोश क्रम में लगाइए: Infection, Infant, Inferior, Inflation, Infinite। तीसरा कौन-सा है?")}
<p>Infant, Infection, Inferior, Infinite, Inflation (भाग 3 की तालिका देखिए) → <b>Inferior</b>।</p></div>
<div class="keep">{box("key","उदाहरण 5 — जोड़ों की अदला-बदली","ADMINISTRATION के पहले और दूसरे अक्षर आपस में स्थान बदलते हैं, तीसरे और चौथे भी, और इसी तरह आगे। नए शब्द में दाएँ से 7वाँ अक्षर कौन-सा है?")}
<p>नया शब्द DAIMINTSARITNO (14 अक्षर)। दाएँ से 7वाँ = 14 − 7 + 1 = बाएँ से 8वाँ = <b>S</b>।</p></div>
<div class="keep">{box("key","उदाहरण 6 — आधे उल्टे","PRODUCTIVE के दोनों आधे भाग उल्टे क्रम में लिखे जाते हैं। दाएँ से चौथा अक्षर कौन-सा है?")}
<p>PRODU | CTIVE → UDORP | EVITC। दाएँ से चौथा = <b>V</b>।</p></div>
<div class="keep">{box("key","उदाहरण 7 — बदलकर क्रम में","DRAGON में हर स्वर अगले अक्षर से और हर व्यंजन पिछले अक्षर से बदला जाता है; फिर नए अक्षर वर्णमाला क्रम में लगाए जाते हैं। बाएँ से तीसरा अक्षर कौन-सा है?")}
<p>D→C, R→Q, A→B, G→F, O→P, N→M → C Q B F P M। क्रम में: B C F M P Q → <b>F</b>।</p></div>
<div class="keep">{box("key","उदाहरण 8 — अक्षरों के जोड़े","MASTER में कितने अक्षर-जोड़ों के बीच शब्द में उतने ही अक्षर हैं जितने वर्णमाला में?")}
<p>M(13)–R(18): दोनों में 5 का अंतर ✓, S(19)–T(20) ✓, T(20)–R(18): दोनों में 2 का अंतर ✓ → <b>3</b> (भाग 6 का चित्र देखिए)।</p></div>

<h2 class="pb">अभ्यास प्रश्न</h2>
{practice([
 "EXAMINATION से कौन-सा शब्द नहीं बन सकता? (a) NATION (b) TAXI (c) MEAT (d) EXAMPLE",
 "CONSTITUTION से कौन-सा शब्द नहीं बन सकता? (a) TUITION (b) UNIT (c) COTTON (d) NOTICE",
 "EUTRPEATMRE को सार्थक शब्द में सजाइए।",
 "शब्दकोश क्रम में लगाइए: Pressure, Present, Preserve, Prestige, Presence। दूसरा कौन-सा है?",
 "PERFORMANCE में अक्षर जोड़ों में स्थान बदलते हैं (पहला↔दूसरा, तीसरा↔चौथा …)। बाएँ से पाँचवाँ अक्षर कौन-सा है?",
 "ELECTRONIC का दूसरा आधा भाग उल्टा लिखा जाता है। दाएँ से तीसरा अक्षर कौन-सा है?",
 "FOREST में कितने अक्षर-जोड़ों के बीच शब्द में उतने ही अक्षर हैं जितने वर्णमाला में?",
 "DEPTH में ऐसे कितने जोड़े हैं?",
 "INSTRUMENT से स्वर हटाकर बचे अक्षर वर्णमाला क्रम में लगाए जाते हैं। बाएँ से चौथा अक्षर कौन-सा है?",
 "किस शब्द के अक्षर वर्णमाला क्रम में हैं? (a) ABHOR (b) ADMIT (c) APPLE (d) ACTOR",
 "1. T 2. E 3. G 4. R 5. I — कौन-सा क्रम सार्थक शब्द बनाता है?"],
 "उत्तर:", ["(d) — P और L नहीं हैं", "(d) — E नहीं है", "TEMPERATURE", "Present (Presence, Present, Preserve…)", "R (EPFRROAMCNE)",
             "N (ELECTCINOR)", "1 (ST)", "3 (DE, DH, EH)", "R (M N N R S T T)", "(a) ABHOR", "1, 5, 3, 2, 4 (TIGER)"])}

<h2>समय रणनीति</h2>
{ul(["बन सकता / नहीं बन सकता: पहले दुर्लभ और दोहरे अक्षर देखिए — 15–20 सेकंड।",
     "जोड़ों की अदला-बदली, आधे भाग और स्थान: नए शब्द का केवल ज़रूरी भाग लिखिए — 30 सेकंड।",
     "शब्दकोश क्रम: पहले अलग अक्षर से मिलाइए, और क्रम पूरे शब्दों की जगह संख्याओं से लिखिए।",
     "उलझे शब्द: 20 सेकंड में शब्द न सूझे तो विकल्पों को अक्षर-दर-अक्षर जाँचिए।"])}
"""

CHAPTER = {
  "slug": "word-formation", "subject": "reasoning",
  "title": {"en": "Word Formation — Tricky Notes", "hi": "शब्द निर्माण — ट्रिकी नोट्स"},
  "sub": {"en": "Words that can or cannot be formed, jumbled words, dictionary order, letters changing places, letters changed then arranged and letter pairs — rules, traps, solved examples and practice",
          "hi": "बन सकने / न बन सकने वाले शब्द, उलझे शब्द, शब्दकोश क्रम, अक्षरों की अदला-बदली, अक्षर बदलकर क्रम में लगाना और अक्षरों के जोड़े — नियम, जाल, हल उदाहरण और अभ्यास"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-word-analogy-questions.html",
  "notes": "word-formation-notes.html", "hub": {"section": "reasoning", "name": "Word Formation", "icon": "🔤"},
  "caption": {
    "en": ["Count the letters of the given word first",
           "A letter can't be used more times than it appears",
           "Dictionary order: the first different letter decides",
           "From the right = n − (from the left) + 1"],
    "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Which word cannot be formed from the letters of COMPUTER?", "hi": "COMPUTER के अक्षरों से कौन-सा शब्द नहीं बन सकता?"},
     "o": ["COURT", "ROUTE", "TEMPO", "CUTTER"], "a": 3, "e": "COMPUTER has only one T; CUTTER needs two."},
    {"q": {"en": "In dictionary order, which comes first: Rope, Robot, Roast, Rocket?", "hi": "शब्दकोश क्रम में पहले कौन-सा आएगा: Rope, Robot, Roast, Rocket?"},
     "o": ["Rope", "Robot", "Roast", "Rocket"], "a": 2, "e": "The third letters are p, b, a, c — 'a' comes first, so Roast."},
    {"q": {"en": "How many pairs of letters in GOLDEN have as many letters between them in the word as in the alphabet?",
           "hi": "GOLDEN में कितने अक्षर-जोड़ों के बीच शब्द में उतने ही अक्षर हैं जितने वर्णमाला में?"},
     "o": ["1", "2", "3", "4"], "a": 1, "e": "GD (3 apart in both) and DE → 2."}],
}
