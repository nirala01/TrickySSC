from lib import *

POW_EN = table(["n", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"], [
  ["n²", "4", "9", "16", "25", "36", "49", "64", "81", "100", "121", "144", "169", "196", "225"],
  ["n³", "8", "27", "64", "125", "216", "343", "512", "729", "1000", "1331", "1728", "2197", "2744", "3375"]])

PRIMES = "2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97"

EN = f"""
{box("key","Where it comes","<b>SSC CGL / CHSL:</b> 2–3 questions in every Tier 1 shift (number series, letter or letter-cluster series, alphanumeric series), and a few more in CGL Tier 2. "
 "<b>UP Police Constable:</b> the biggest reasoning chapter — 155 questions in 21 papers (2018–2026), about <b>7 per paper</b>. "
 "<b>UP Police SI:</b> 187 questions in 27 papers (2021 and 2026), about <b>7 per paper</b>, including word-cut series and counting in a sequence. "
 "They ask the next term, the missing term, the wrong term, two missing terms (A and B), or a term from an arranged sequence. Target time: <b>30–45 seconds per question</b>.")}

<h2>1. The 20-second scan (do it in this order)</h2>
{steps(["Look at the size of the jumps. Small, steady jumps → <b>addition/subtraction</b>. Jumps that grow fast → <b>multiplication</b>, squares or cubes.",
        "Write the <b>first differences</b> under the gaps. If they form a pattern (equal, +2 each time, ×2 each time), you are done.",
        "If not, take the <b>second differences</b> (differences of the differences).",
        "Try <b>×n ± k</b> (×2+1, ×3−1, ×1+1, ×2+2, ×3+3…).",
        "Check <b>squares, cubes, primes</b> near each term (n² ± 1, n³ + n…).",
        "Long series (7+ terms) or terms going up and down → split into <b>odd and even places</b>."])}
{svg_chain([7, 12, 22, 37, 57, "?"], ["+5", "+10", "+15", "+20", "+25"], ["+5", "+5", "+5", "+5"], "Differences grow by 5 each time → next = 57 + 25 = 82")}

<h2>2. Type 1 — Constant or growing difference</h2>
{ul(["<b>Constant difference</b> (arithmetic series): 51, 57, 63, 69… (+6). The n-th term = first + (n − 1) × difference.",
     "<b>Growing difference</b>: differences go +2, +4, +6… or +5, +10, +15… (second difference is constant).",
     "<b>Differences in their own series</b>: odd numbers (+1, +3, +5…), primes (+2, +3, +5, +7…), squares (+1, +4, +9…), cubes (+1, +8, +27…).",
     "<b>Falling differences</b>: 235, 190, 155, 130, 115, 110 → −45, −35, −25, −15, −5."])}
{box("trick","Quick check","88, 108, 130, 154, ? → differences 20, 22, 24 → next difference 26 → <b>180</b>.")}
{box("trap","Trap","When the series falls, the difference is negative. Write the sign every time: 12, 10, 6, 0, −8 has differences −2, −4, −6, −8.")}

<h2>3. Type 2 — Multiply and add</h2>
{ul(["<b>×n then ±k</b>: 2, 5, 11, 23, 47 → each term ×2 + 1.",
     "<b>Growing multiplier</b>: 3, 6, 18, 72, 360 → ×2, ×3, ×4, ×5 → next ×6 = 2160.",
     "<b>Multiplier and adder both grow</b>: 3, 4, 10, 33, 136 → ×1+1, ×2+2, ×3+3, ×4+4.",
     "<b>×k + odd numbers</b>: 3, 10, 33, 104 → ×3+1, ×3+3, ×3+5.",
     "<b>Halves and decimals</b>: 4, 6, 9, 13.5 → ×1.5 each time."])}
{svg_chain([3, 4, 10, 33, 136, "?"], ["×1+1", "×2+2", "×3+3", "×4+4", "×5+5"], label="Multiplier and adder grow together", box_w=48)}
{box("ex","From the figure","136 × 5 + 5 = <b>685</b>. When terms grow 3–4 times each step, test multiplication before differences.")}

<h2>4. Type 3 — Squares, cubes, primes and special numbers</h2>
{POW_EN}
{ul(["n² ± k: 3, 8, 15, 24, 35 → 2²−1, 3²−1, 4²−1…",
     "n³ ± n: 0, 6, 24, 60, 120 → n³ − n (also = (n−1) × n × (n+1)).",
     "n(n+1): 2, 6, 12, 20, 30, 42. Factorial: 1, 2, 6, 24, 120, 720.",
     f"Primes to 100: {PRIMES}. 1 is not prime; 2 is the only even prime.",
     "Powers: 2, 4, 8, 16, 32… · 3, 9, 27, 81, 243…"])}
{box("trick","Trick","If the terms sit close to squares or cubes (63, 80, 99, 120), compare each with the nearest perfect square: 64−1, 81−1, 100−1, 121−1.")}

<h2>5. Type 4 — Alternate (two series by turns)</h2>
{ul(["Terms go up and down, or the series is long (7–8 terms): split into the 1st, 3rd, 5th… and the 2nd, 4th, 6th… terms.",
     "Each half has its own rule: 14, 30, 19, 26, 24, 22 → odd places +5, even places −4.",
     "To find the next term, check whether it is in an odd place or an even place."])}
{svg_chain([14, 30, 19, 26, 24, 22, "?"], label="Odd places: 14 → 19 → 24 → 29 (+5) · Even places: 30 → 26 → 22 (−4)")}

<h2>6. Type 5 — Wrong term / odd term out</h2>
{ul(["Find the rule from the terms that fit, then check every term.",
     "Usually only one term breaks the rule; correcting it should make the whole series work.",
     "If two terms look wrong, your rule is wrong — try another one.",
     "Typical: 5, 11, 23, <b>48</b>, 95, 191 (×2 + 1 gives 47, not 48)."])}
{box("trap","Trap","Don't stop at the first term that looks odd. Check the answer choice by fixing it and making sure the terms on both sides now follow the same rule.")}

<h2>7. Type 6 — Two missing terms (A and B)</h2>
{ul(["Find both terms, then do what the question asks (A + B, B − A, A × B).",
     "25, 36, 49, A, 81, B, 121 → A = 64, B = 100 → B + A = 164.",
     "Write A and B on paper before calculating — a common mistake is doing B − A in the wrong order."])}

<h2>8. Type 7 — Letter series and letter clusters</h2>
{ul(["Know the places: <b>EJOTY</b> = 5, 10, 15, 20, 25. Reverse place = 27 − place (A = 26 from the end).",
     "Single letters: C, F, J, O, U → +3, +4, +5, +6.",
     "Clusters (ACE, FIL, KOS): check the first letters as one series, and the gap inside each cluster as another.",
     "Prime places: B, C, E, G, K, M → 2, 3, 5, 7, 11, 13.",
     "Past Z, start again from A (Z + 1 = A). Count wraps carefully."])}
{box("trick","Quick check","ACE (+2 inside), FIL (+3), KOS (+4) → first letters A, F, K, P (+5) → next cluster P, U, Z → <b>PUZ</b>.")}

<h2>9. Type 8 — Alphanumeric series</h2>
{ul(["Treat letters and numbers as two separate series: D7, H12, M18, S25 → letters +4, +5, +6, +7; numbers +5, +6, +7, +8.",
     "Letter with its own place: C3, E5, J10, X24 → the number is the letter's place.",
     "Letter with reverse place: Z26, W23… or a letter moving back while the number moves up (Z12, W24, T36, Q48 → N60).",
     "Mixed order (ZA8, Y7B, XC6) — follow each position separately."])}

<h2>10. Type 9 — Word-cut series (UP SI favourite)</h2>
{table(["Step", "Term", "What happened"], [
  ["1", "CONSTITUTIONAL", "Full word (14 letters)"],
  ["2", "ONSTITUTIONA", "1 letter removed from each end"],
  ["3", "NSTITUTION", "1 more from each end"],
  ["4", "STITUTIO", "1 more from each end"],
  ["5", "<b>TITUTI</b>", "Answer"]])}
{ul(["Count the letters of each term: 14, 12, 10, 8… tells you the rule at once.",
     "In the harder form, two series run by turns: terms 1, 3, 5 lose 1 letter from each end, terms 2, 4, 6 lose 2 from each end. Split them like an alternate number series.",
     "Some questions remove from both ends and then add one back — compare the first and last letters of each term."])}

<h2>11. Type 10 — Arranged sequences and counting</h2>
{ul(["<b>Counting</b>: 'How many 8s are immediately preceded by an odd number and immediately followed by an even number?' Go left to right and tick each 8 that meets <b>both</b> conditions.",
     "<b>Arrangement</b> (R K 5 9 # B 2…): 'the 5th to the right of the 12th from the left' = 17th from the left. Add for the same side, subtract for opposite sides.",
     "<b>Alphabet with vowels removed</b>: the 21 consonants are B C D F G H J K L M N P Q R S T V W X Y Z.",
     "<b>Digits changed and arranged</b>: first change every digit as told (odd +1, even −1…), then arrange, then pick the asked place."])}
{box("trap","Trap","'Immediately preceded by' means the term just <b>before</b>; 'immediately followed by' means the term just <b>after</b>. Mixing these up is the most common error.")}

<h2>Common traps</h2>
{table(["What you see", "What to watch"], [
  ["Next term vs missing term", "The '?' may be in the middle — check both sides of it"],
  ["Falling series", "Keep the minus signs in the differences"],
  ["Letter series crossing Z", "Z + 1 = A, Y + 3 = B"],
  ["Two missing terms", "B − A, not A − B"],
  ["Wrong term", "Fix it and re-check the whole series"],
  ["Decimals (×1.5, ×2.5)", "Check halves before calling it a wrong series"]])}

<h2>Solved examples</h2>
<div class="keep">{box("key","Example 1 — Growing difference","7, 12, 22, 37, 57, ?")}
<p>Differences 5, 10, 15, 20 → next 25. 57 + 25 = <b>82</b>.</p></div>
<div class="keep">{box("key","Example 2 — Multiply and add","3, 4, 10, 33, 136, ?")}
<p>×1+1, ×2+2, ×3+3, ×4+4 → 136 × 5 + 5 = <b>685</b>.</p></div>
<div class="keep">{box("key","Example 3 — Wrong term","Find the wrong term: 5, 11, 23, 48, 95, 191")}
<p>Rule ×2 + 1: 5 → 11 → 23 → 47 → 95 → 191. The wrong term is <b>48</b> (should be 47).</p></div>
<div class="keep">{box("key","Example 4 — Alternate series","14, 30, 19, 26, 24, 22, ?")}
<p>Odd places 14, 19, 24 (+5); even places 30, 26, 22 (−4). The 7th term is in an odd place: 24 + 5 = <b>29</b>.</p></div>
<div class="keep">{box("key","Example 5 — Letter clusters","ACE, FIL, KOS, ?")}
<p>First letters A, F, K → +5 → P. Gaps inside: +2, +3, +4 → next +5: P, U, Z. Answer: <b>PUZ</b>.</p></div>
<div class="keep">{box("key","Example 6 — Alphanumeric","D7, H12, M18, S25, ?")}
<p>Letters D(4) → H(8) → M(13) → S(19): +4, +5, +6 → +7 = 26 = Z. Numbers +5, +6, +7 → +8 = 33. Answer: <b>Z33</b>.</p></div>
<div class="keep">{box("key","Example 7 — Word-cut series","CONSTITUTIONAL, ONSTITUTIONA, NSTITUTION, STITUTIO, ?")}
<p>Letters 14 → 12 → 10 → 8: one letter goes from each end every step. Answer: <b>TITUTI</b>.</p></div>
<div class="keep">{box("key","Example 8 — Counting in a sequence","3 8 4 7 8 2 6 8 5 8 3 1 8 9 4 8 6 8 2<br>How many 8s are immediately preceded by an odd number and immediately followed by an even number?")}
<p>Check each 8: (3,8,4) ✓ · (7,8,2) ✓ · (6,8,5) ✗ · (5,8,3) ✗ · (1,8,9) ✗ · (4,8,6) ✗ · (6,8,2) ✗. Answer: <b>2</b>.</p></div>

<h2 class="pb">Practice questions</h2>
{practice([
 "2, 5, 11, 23, 47, ?",
 "121, 144, 169, ?, 225",
 "2, 5, 14, 41, 122, ?",
 "Find the wrong term: 1, 8, 27, 65, 125, 216",
 "Z, W, S, N, ?",
 "B2, E5, H8, K11, ?",
 "4, 6, 9, 13.5, ?",
 "3, 20, 6, 17, 12, 14, 24, ?",
 "If all vowels are removed from the English alphabet, which letter is 5th to the right of the 8th letter from the left?",
 "0, 6, 24, 60, 120, ?"],
 "Answers:", ["95 (×2 + 1)", "196 (14²)", "365 (×3 − 1)", "65 (should be 64)", "H (−3, −4, −5, −6)", "N14",
              "20.25 (×1.5)", "11 (even places −3)", "Q (8th = K)", "210 (n³ − n)"])}

<h2>Time strategy</h2>
{ul(["Give a series 30–45 seconds. Do the 20-second scan; if nothing clicks, mark it and come back.",
     "Use the options: put each option in the gap and see which one keeps the pattern.",
     "In UP Police papers series questions come in bulk (about 7). Do all of them in one go — they are the quickest marks in reasoning.",
     "Learn squares to 30, cubes to 15 and primes to 100 — they save more time than any trick."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL / CHSL:</b> हर Tier 1 शिफ्ट में 2–3 प्रश्न (संख्या श्रेणी, अक्षर या अक्षर-समूह श्रेणी, अक्षरांकीय श्रेणी), और CGL Tier 2 में कुछ अधिक। "
 "<b>UP पुलिस कांस्टेबल:</b> तर्कशक्ति का सबसे बड़ा अध्याय — 21 पेपर (2018–2026) में 155 प्रश्न, यानी लगभग <b>हर पेपर में 7</b>। "
 "<b>UP पुलिस SI:</b> 27 पेपर (2021 और 2026) में 187 प्रश्न, लगभग <b>हर पेपर में 7</b>, जिनमें कटे शब्दों की श्रेणी और क्रम में गिनती भी शामिल है। "
 "पूछा जाता है — अगला पद, लुप्त पद, गलत पद, दो लुप्त पद (A और B), या व्यवस्थित क्रम का कोई पद। लक्ष्य समय: <b>हर प्रश्न 30–45 सेकंड</b>।")}

<h2>1. 20 सेकंड की जाँच (इसी क्रम में कीजिए)</h2>
{steps(["छलांग का आकार देखिए। छोटी, एक-सी छलांग → <b>जोड़/घटाव</b>। तेज़ी से बढ़ती छलांग → <b>गुणा</b>, वर्ग या घन।",
        "अंतरालों के नीचे <b>पहला अंतर</b> लिखिए। यदि अंतर किसी पैटर्न में हैं (बराबर, हर बार +2, हर बार ×2), तो हल मिल गया।",
        "नहीं तो <b>दूसरा अंतर</b> (अंतरों का अंतर) निकालिए।",
        "<b>×n ± k</b> आज़माइए (×2+1, ×3−1, ×1+1, ×2+2, ×3+3…)।",
        "हर पद के पास <b>वर्ग, घन, अभाज्य संख्याएँ</b> देखिए (n² ± 1, n³ + n…)।",
        "लंबी श्रेणी (7+ पद) या ऊपर-नीचे जाते पद → <b>विषम और सम स्थानों</b> में बाँटिए।"])}
{svg_chain([7, 12, 22, 37, 57, "?"], ["+5", "+10", "+15", "+20", "+25"], ["+5", "+5", "+5", "+5"], "अंतर हर बार 5 बढ़ता है → अगला = 57 + 25 = 82")}

<h2>2. प्रकार 1 — समान या बढ़ता अंतर</h2>
{ul(["<b>समान अंतर</b> (समांतर श्रेणी): 51, 57, 63, 69… (+6)। n-वाँ पद = पहला पद + (n − 1) × अंतर।",
     "<b>बढ़ता अंतर</b>: अंतर +2, +4, +6… या +5, +10, +15… (दूसरा अंतर समान)।",
     "<b>अंतर खुद एक श्रेणी</b>: विषम संख्याएँ (+1, +3, +5…), अभाज्य (+2, +3, +5, +7…), वर्ग (+1, +4, +9…), घन (+1, +8, +27…)।",
     "<b>घटता अंतर</b>: 235, 190, 155, 130, 115, 110 → −45, −35, −25, −15, −5।"])}
{box("trick","त्वरित जाँच","88, 108, 130, 154, ? → अंतर 20, 22, 24 → अगला अंतर 26 → <b>180</b>।")}
{box("trap","जाल","जब श्रेणी घटती है तो अंतर ऋणात्मक होता है। हर बार चिह्न लिखिए: 12, 10, 6, 0, −8 के अंतर −2, −4, −6, −8 हैं।")}

<h2>3. प्रकार 2 — गुणा और जोड़</h2>
{ul(["<b>×n फिर ±k</b>: 2, 5, 11, 23, 47 → हर पद ×2 + 1।",
     "<b>बढ़ता गुणक</b>: 3, 6, 18, 72, 360 → ×2, ×3, ×4, ×5 → अगला ×6 = 2160।",
     "<b>गुणक और जोड़ दोनों बढ़ते हैं</b>: 3, 4, 10, 33, 136 → ×1+1, ×2+2, ×3+3, ×4+4।",
     "<b>×k + विषम संख्याएँ</b>: 3, 10, 33, 104 → ×3+1, ×3+3, ×3+5।",
     "<b>आधे और दशमलव</b>: 4, 6, 9, 13.5 → हर बार ×1.5।"])}
{svg_chain([3, 4, 10, 33, 136, "?"], ["×1+1", "×2+2", "×3+3", "×4+4", "×5+5"], label="गुणक और जोड़ साथ-साथ बढ़ते हैं", box_w=48)}
{box("ex","चित्र से","136 × 5 + 5 = <b>685</b>। जब पद हर बार 3–4 गुना बढ़ें, तो अंतर से पहले गुणा जाँचिए।")}

<h2>4. प्रकार 3 — वर्ग, घन, अभाज्य और विशेष संख्याएँ</h2>
{POW_EN}
{ul(["n² ± k: 3, 8, 15, 24, 35 → 2²−1, 3²−1, 4²−1…",
     "n³ ± n: 0, 6, 24, 60, 120 → n³ − n (यह (n−1) × n × (n+1) भी है)।",
     "n(n+1): 2, 6, 12, 20, 30, 42। क्रमगुणित (factorial): 1, 2, 6, 24, 120, 720।",
     f"100 तक अभाज्य: {PRIMES}। 1 अभाज्य नहीं है; 2 एकमात्र सम अभाज्य है।",
     "घात: 2, 4, 8, 16, 32… · 3, 9, 27, 81, 243…"])}
{box("trick","ट्रिक","यदि पद वर्गों या घनों के पास हों (63, 80, 99, 120), तो हर पद को निकटतम पूर्ण वर्ग से मिलाइए: 64−1, 81−1, 100−1, 121−1।")}

<h2>5. प्रकार 4 — एकांतर (बारी-बारी से दो श्रेणियाँ)</h2>
{ul(["पद ऊपर-नीचे जाएँ, या श्रेणी लंबी हो (7–8 पद): पहले, तीसरे, पाँचवें… और दूसरे, चौथे, छठे… पदों को अलग कीजिए।",
     "हर भाग का अपना नियम होता है: 14, 30, 19, 26, 24, 22 → विषम स्थान +5, सम स्थान −4।",
     "अगला पद निकालने से पहले देखिए कि वह विषम स्थान पर है या सम स्थान पर।"])}
{svg_chain([14, 30, 19, 26, 24, 22, "?"], label="विषम स्थान: 14 → 19 → 24 → 29 (+5) · सम स्थान: 30 → 26 → 22 (−4)")}

<h2>6. प्रकार 5 — गलत पद / विषम पद</h2>
{ul(["जो पद ठीक बैठते हैं उनसे नियम निकालिए, फिर हर पद जाँचिए।",
     "आमतौर पर केवल एक पद नियम तोड़ता है; उसे सुधारने पर पूरी श्रेणी ठीक हो जानी चाहिए।",
     "यदि दो पद गलत लगें, तो आपका नियम गलत है — दूसरा नियम आज़माइए।",
     "उदाहरण: 5, 11, 23, <b>48</b>, 95, 191 (×2 + 1 से 47 आता है, 48 नहीं)।"])}
{box("trap","जाल","पहला अजीब पद देखते ही मत रुकिए। विकल्प वाले पद को सुधारकर देखिए कि उसके दोनों ओर के पद अब एक ही नियम पर चलते हैं या नहीं।")}

<h2>7. प्रकार 6 — दो लुप्त पद (A और B)</h2>
{ul(["दोनों पद निकालिए, फिर जो पूछा है वह कीजिए (A + B, B − A, A × B)।",
     "25, 36, 49, A, 81, B, 121 → A = 64, B = 100 → B + A = 164।",
     "गणना से पहले A और B कागज़ पर लिखिए — B − A को उल्टे क्रम में करना आम गलती है।"])}

<h2>8. प्रकार 7 — अक्षर श्रेणी और अक्षर-समूह</h2>
{ul(["स्थान याद रखिए: <b>EJOTY</b> = 5, 10, 15, 20, 25। उल्टा स्थान = 27 − स्थान (अंत से A = 26)।",
     "एकल अक्षर: C, F, J, O, U → +3, +4, +5, +6।",
     "समूह (ACE, FIL, KOS): पहले अक्षरों को एक श्रेणी मानिए, और हर समूह के अंदर के अंतर को दूसरी।",
     "अभाज्य स्थान: B, C, E, G, K, M → 2, 3, 5, 7, 11, 13।",
     "Z के बाद फिर A से गिनिए (Z + 1 = A)। चक्कर सावधानी से गिनिए।"])}
{box("trick","त्वरित जाँच","ACE (अंदर +2), FIL (+3), KOS (+4) → पहले अक्षर A, F, K, P (+5) → अगला समूह P, U, Z → <b>PUZ</b>।")}

<h2>9. प्रकार 8 — अक्षरांकीय श्रेणी</h2>
{ul(["अक्षरों और संख्याओं को दो अलग श्रेणियाँ मानिए: D7, H12, M18, S25 → अक्षर +4, +5, +6, +7; संख्याएँ +5, +6, +7, +8।",
     "अक्षर अपने स्थान के साथ: C3, E5, J10, X24 → संख्या उस अक्षर का स्थान है।",
     "अक्षर उल्टे स्थान के साथ: Z26, W23… या अक्षर पीछे और संख्या आगे (Z12, W24, T36, Q48 → N60)।",
     "मिश्रित क्रम (ZA8, Y7B, XC6) — हर स्थान को अलग-अलग देखिए।"])}

<h2>10. प्रकार 9 — कटे शब्दों की श्रेणी (UP SI में खूब)</h2>
{table(["चरण", "पद", "क्या हुआ"], [
  ["1", "CONSTITUTIONAL", "पूरा शब्द (14 अक्षर)"],
  ["2", "ONSTITUTIONA", "दोनों सिरों से 1-1 अक्षर हटा"],
  ["3", "NSTITUTION", "दोनों सिरों से 1-1 और"],
  ["4", "STITUTIO", "दोनों सिरों से 1-1 और"],
  ["5", "<b>TITUTI</b>", "उत्तर"]])}
{ul(["हर पद के अक्षर गिनिए: 14, 12, 10, 8… — नियम तुरंत दिख जाता है।",
     "कठिन रूप में दो श्रेणियाँ बारी-बारी चलती हैं: पद 1, 3, 5 में हर सिरे से 1 अक्षर हटता है, पद 2, 4, 6 में हर सिरे से 2। इन्हें एकांतर संख्या श्रेणी की तरह अलग कीजिए।",
     "कुछ प्रश्नों में दोनों सिरों से हटाकर एक अक्षर वापस जोड़ा जाता है — हर पद का पहला और अंतिम अक्षर मिलाइए।"])}

<h2>11. प्रकार 10 — व्यवस्थित क्रम और गिनती</h2>
{ul(["<b>गिनती</b>: 'ऐसे कितने 8 हैं जिनके ठीक पहले विषम संख्या और ठीक बाद सम संख्या है?' बाएँ से दाएँ चलिए और केवल वही 8 गिनिए जो <b>दोनों</b> शर्तें पूरी करे।",
     "<b>व्यवस्था</b> (R K 5 9 # B 2…): 'बाएँ से 12वें के दाएँ 5वाँ' = बाएँ से 17वाँ। एक ही ओर हो तो जोड़िए, उल्टी ओर हो तो घटाइए।",
     "<b>स्वर हटाने पर वर्णमाला</b>: 21 व्यंजन — B C D F G H J K L M N P Q R S T V W X Y Z।",
     "<b>अंक बदलकर व्यवस्थित करना</b>: पहले हर अंक को बताए अनुसार बदलिए (विषम +1, सम −1…), फिर क्रम में लगाइए, फिर पूछा गया स्थान चुनिए।"])}
{box("trap","जाल","'ठीक पहले' का अर्थ है पहले वाला पद; 'ठीक बाद' का अर्थ है बाद वाला पद। इन्हें उलटना सबसे आम गलती है।")}

<h2>आम जाल</h2>
{table(["क्या दिखता है", "किस पर ध्यान दें"], [
  ["अगला पद बनाम लुप्त पद", "'?' बीच में भी हो सकता है — उसके दोनों ओर जाँचिए"],
  ["घटती श्रेणी", "अंतरों में ऋण चिह्न बनाए रखिए"],
  ["Z पार करती अक्षर श्रेणी", "Z + 1 = A, Y + 3 = B"],
  ["दो लुप्त पद", "B − A, न कि A − B"],
  ["गलत पद", "उसे सुधारकर पूरी श्रेणी फिर जाँचिए"],
  ["दशमलव (×1.5, ×2.5)", "श्रेणी को गलत कहने से पहले आधे जाँचिए"]])}

<h2>हल उदाहरण</h2>
<div class="keep">{box("key","उदाहरण 1 — बढ़ता अंतर","7, 12, 22, 37, 57, ?")}
<p>अंतर 5, 10, 15, 20 → अगला 25। 57 + 25 = <b>82</b>।</p></div>
<div class="keep">{box("key","उदाहरण 2 — गुणा और जोड़","3, 4, 10, 33, 136, ?")}
<p>×1+1, ×2+2, ×3+3, ×4+4 → 136 × 5 + 5 = <b>685</b>।</p></div>
<div class="keep">{box("key","उदाहरण 3 — गलत पद","गलत पद ज्ञात कीजिए: 5, 11, 23, 48, 95, 191")}
<p>नियम ×2 + 1: 5 → 11 → 23 → 47 → 95 → 191। गलत पद <b>48</b> है (47 होना चाहिए)।</p></div>
<div class="keep">{box("key","उदाहरण 4 — एकांतर श्रेणी","14, 30, 19, 26, 24, 22, ?")}
<p>विषम स्थान 14, 19, 24 (+5); सम स्थान 30, 26, 22 (−4)। 7वाँ पद विषम स्थान पर है: 24 + 5 = <b>29</b>।</p></div>
<div class="keep">{box("key","उदाहरण 5 — अक्षर-समूह","ACE, FIL, KOS, ?")}
<p>पहले अक्षर A, F, K → +5 → P। अंदर के अंतर +2, +3, +4 → अगला +5: P, U, Z। उत्तर: <b>PUZ</b>।</p></div>
<div class="keep">{box("key","उदाहरण 6 — अक्षरांकीय","D7, H12, M18, S25, ?")}
<p>अक्षर D(4) → H(8) → M(13) → S(19): +4, +5, +6 → +7 = 26 = Z। संख्याएँ +5, +6, +7 → +8 = 33। उत्तर: <b>Z33</b>।</p></div>
<div class="keep">{box("key","उदाहरण 7 — कटे शब्दों की श्रेणी","CONSTITUTIONAL, ONSTITUTIONA, NSTITUTION, STITUTIO, ?")}
<p>अक्षर 14 → 12 → 10 → 8: हर चरण में दोनों सिरों से एक-एक अक्षर हटता है। उत्तर: <b>TITUTI</b>।</p></div>
<div class="keep">{box("key","उदाहरण 8 — क्रम में गिनती","3 8 4 7 8 2 6 8 5 8 3 1 8 9 4 8 6 8 2<br>ऐसे कितने 8 हैं जिनके ठीक पहले विषम संख्या और ठीक बाद सम संख्या है?")}
<p>हर 8 जाँचिए: (3,8,4) ✓ · (7,8,2) ✓ · (6,8,5) ✗ · (5,8,3) ✗ · (1,8,9) ✗ · (4,8,6) ✗ · (6,8,2) ✗। उत्तर: <b>2</b>।</p></div>

<h2 class="pb">अभ्यास प्रश्न</h2>
{practice([
 "2, 5, 11, 23, 47, ?",
 "121, 144, 169, ?, 225",
 "2, 5, 14, 41, 122, ?",
 "गलत पद ज्ञात कीजिए: 1, 8, 27, 65, 125, 216",
 "Z, W, S, N, ?",
 "B2, E5, H8, K11, ?",
 "4, 6, 9, 13.5, ?",
 "3, 20, 6, 17, 12, 14, 24, ?",
 "यदि अंग्रेज़ी वर्णमाला से सभी स्वर हटा दिए जाएँ, तो बाएँ से 8वें अक्षर के दाएँ 5वाँ अक्षर कौन-सा होगा?",
 "0, 6, 24, 60, 120, ?"],
 "उत्तर:", ["95 (×2 + 1)", "196 (14²)", "365 (×3 − 1)", "65 (64 होना चाहिए)", "H (−3, −4, −5, −6)", "N14",
             "20.25 (×1.5)", "11 (सम स्थान −3)", "Q (8वाँ = K)", "210 (n³ − n)"])}

<h2>समय रणनीति</h2>
{ul(["हर श्रेणी को 30–45 सेकंड दीजिए। 20 सेकंड की जाँच कीजिए; कुछ न सूझे तो मार्क करके बाद में लौटिए।",
     "विकल्पों का उपयोग कीजिए: हर विकल्प को खाली जगह में रखकर देखिए कि कौन-सा पैटर्न बनाए रखता है।",
     "UP पुलिस के पेपर में श्रेणी के प्रश्न थोक में आते हैं (लगभग 7)। इन्हें एक साथ हल कीजिए — तर्कशक्ति के सबसे तेज़ अंक यहीं हैं।",
     "30 तक वर्ग, 15 तक घन और 100 तक अभाज्य संख्याएँ याद कीजिए — ये किसी भी ट्रिक से ज़्यादा समय बचाती हैं।"])}
"""

CHAPTER = {
  "slug": "number-letter-series", "subject": "reasoning",
  "title": {"en": "Number and Letter Series — Tricky Notes", "hi": "संख्या और अक्षर श्रेणी — ट्रिकी नोट्स"},
  "sub": {"en": "Differences, multiply-and-add, squares and cubes, alternate, wrong term, letter clusters, alphanumeric, word-cut and counting series — rules, traps, solved examples and practice",
          "hi": "अंतर, गुणा-जोड़, वर्ग और घन, एकांतर, गलत पद, अक्षर-समूह, अक्षरांकीय, कटे शब्द और गिनती वाली श्रेणी — नियम, जाल, हल उदाहरण और अभ्यास"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-reasoning-series-questions.html",
  "notes": "number-letter-series-notes.html", "hub": {"section": "reasoning", "name": "Series", "icon": "🔢"},
  "caption": {
    "en": ["Check differences first, then ×, then squares and cubes",
           "EJOTY = 5, 10, 15, 20, 25 — letter places in a flash",
           "Long series going up and down? Split odd and even places",
           "Wrong term: fix it and the whole series must work"],
    "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Find the next term: 3, 7, 15, 31, 63, ?",
           "hi": "अगला पद ज्ञात कीजिए: 3, 7, 15, 31, 63, ?"},
     "o": ["125", "126", "127", "128"], "a": 2, "e": "Each term ×2 + 1: 63 × 2 + 1 = 127."},
    {"q": {"en": "Find the next letter: C, F, J, O, ?",
           "hi": "अगला अक्षर ज्ञात कीजिए: C, F, J, O, ?"},
     "o": ["T", "U", "V", "W"], "a": 1, "e": "Gaps +3, +4, +5, then +6: O (15) + 6 = U (21)."},
    {"q": {"en": "Find the wrong term: 2, 6, 12, 20, 31, 42",
           "hi": "गलत पद ज्ञात कीजिए: 2, 6, 12, 20, 31, 42"},
     "o": ["6", "20", "31", "42"], "a": 2, "e": "Terms are n(n+1): 2, 6, 12, 20, 30, 42. So 31 should be 30."}],
}
