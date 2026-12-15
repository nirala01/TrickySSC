from lib import *

FR = [["1/2", "50%"], ["1/3", "33⅓%"], ["1/4", "25%"], ["1/5", "20%"], ["1/6", "16⅔%"], ["1/7", "14 2/7% (≈14.28%)"],
      ["1/8", "12.5%"], ["1/9", "11 1/9% (≈11.11%)"], ["1/10", "10%"], ["1/11", "9 1/11% (≈9.09%)"], ["1/12", "8⅓%"],
      ["1/15", "6⅔%"], ["1/16", "6.25%"], ["1/20", "5%"], ["1/25", "4%"]]
def frtable(h):
    rows = [FR[i] + (FR[i+8] if i+8 < len(FR) else ["", ""]) for i in range(8)]
    return table(h, rows)

EN = f"""
{box("key","Where it comes in CGL","Percentage is the base of Profit & Loss, Interest, DI and Ratio. Direct percentage questions are 1–2 in Tier 1, but the <b>fraction method</b> below speeds up almost half of Quant.")}

<h2>1. Learn these fractions by heart</h2>
{frtable(["Fraction", "Percent", "Fraction", "Percent"])}
{box("trick","Why it matters","'Increase by 12.5%' = multiply by <b>9/8</b>. 'Decrease by 16⅔%' = multiply by <b>5/6</b>. 'x is 20% more than y' → x : y = <b>6 : 5</b>. Fractions remove long multiplication.")}

<h2>2. Core formulas</h2>
{table(["Situation", "Formula / shortcut"], [
  ["Successive change a% then b%", "Net % = <b>a + b + ab/100</b> (use − sign for decrease)"],
  ["Increase x% then decrease x% (or reverse)", "Net <b>loss of x²/100 %</b> — always a loss"],
  ["A is r% more than B → B is less than A by", "<b>r/(100 + r) × 100 %</b>"],
  ["A is r% less than B → B is more than A by", "<b>r/(100 − r) × 100 %</b>"],
  ["Price rises r%, expenditure same → cut consumption by", "<b>r/(100 + r) × 100 %</b>"],
  ["Price falls r%, expenditure same → consumption can rise by", "<b>r/(100 − r) × 100 %</b>"],
  ["Population P grows r% a year for n years", "<b>P (1 + r/100)ⁿ</b>"],
  ["Population n years ago", "<b>P ÷ (1 + r/100)ⁿ</b>"]])}
{box("trap","Percent vs percentage points","Interest rate goes from 10% to 12%. That is a rise of <b>2 percentage points</b>, but a <b>20% increase</b> (2 out of 10). CGL options often include both.")}

<h2>3. Expenditure = Price × Consumption</h2>
<p>When two factors multiply (price × quantity, length × breadth, men × days), use the successive-change formula on the factors.</p>
{box("ex","Example","Price rises 20% and consumption falls 10%. Change in expenditure = 20 − 10 + (20 × −10)/100 = 10 − 2 = <b>+8%</b>.")}
{box("ex","Example","Length of a rectangle increases 20% and breadth decreases 20%. Area changes by −20²/100 = <b>−4%</b>.")}

<h2>4. Election and exam questions</h2>
{ul(["Two candidates: if the winner gets x% of valid votes, margin = (2x − 100)% of valid votes.",
     "Pass/fail: when one student gets a% and fails by m marks and another gets b% and passes with n extra marks, then (b − a)% of maximum = m + n."])}
{box("ex","Example","A candidate gets 60% of the valid votes and wins by 400 votes. Margin = 60% − 40% = 20% of valid votes = 400 → valid votes = <b>2,000</b>.")}
{box("ex","Example","A student scoring 30% fails by 30 marks; another scoring 40% gets 20 marks more than the pass mark. 10% of max = 30 + 20 = 50 → max = <b>500</b>; pass mark = 150 + 30 = <b>180</b>.")}

<h2>5. Solved examples</h2>
{box("ex","Example 1","Price of sugar rises by 25%. By how much should a family cut consumption to keep spending the same? 25/125 × 100 = <b>20%</b>. (Fraction view: price ×5/4, so consumption ×4/5.)")}
{box("ex","Example 2","A's salary is 25% more than B's. B's salary is how much less than A's? 25/125 × 100 = <b>20%</b>.")}
{box("ex","Example 3","The population of a town is 10,000 and grows 10% a year. After 2 years: 10,000 × 1.1 × 1.1 = <b>12,100</b>.")}
{box("ex","Example 4","After spending 75% of his income and then 20% of the rest, a man saves ₹4,000. Income? He keeps 25% × 80% = 20% of income = 4,000 → income = <b>₹20,000</b>.")}

<h2>6. Practice questions</h2>
{practice([
 "A number is increased by 20% and then decreased by 20%. Net change?",
 "Successive discounts of 20% and 10% equal a single discount of?",
 "40% of a number is 160. What is the number?",
 "If the price of rice falls by 20%, by how much can consumption increase without changing expenditure?",
 "Income of A is 20% less than that of B. B's income is how much more than A's?",
 "A town's population increases 5% a year. It is 4,410 now. What was it 2 years ago?"],
 "Answers:", ["−4%", "28%", "400", "25%", "25%", "4,000"])}

{box("trick","Revision line","Successive: a + b + ab/100 · Up r% then down r% → −r²/100 % · More-than ↔ less-than: r/(100 ± r) · Learn 1/2 to 1/20 as percents.")}
"""

HI = f"""
{box("key","CGL में कहाँ आता है","प्रतिशत, लाभ-हानि, ब्याज, DI और अनुपात का आधार है। सीधे प्रश्न Tier 1 में 1–2 आते हैं, पर नीचे दी गई <b>भिन्न विधि</b> आधे से ज़्यादा गणित को तेज़ कर देती है।")}

<h2>1. ये भिन्न ज़ुबानी याद कीजिए</h2>
{frtable(["भिन्न", "प्रतिशत", "भिन्न", "प्रतिशत"])}
{box("trick","क्यों ज़रूरी","'12.5% बढ़ाओ' = <b>9/8</b> से गुणा। '16⅔% घटाओ' = <b>5/6</b> से गुणा। 'x, y से 20% अधिक है' → x : y = <b>6 : 5</b>। भिन्न लंबे गुणा से बचाते हैं।")}

<h2>2. मुख्य सूत्र</h2>
{table(["स्थिति", "सूत्र / शॉर्टकट"], [
  ["क्रमिक परिवर्तन a% फिर b%", "कुल % = <b>a + b + ab/100</b> (कमी हो तो − चिह्न)"],
  ["x% वृद्धि फिर x% कमी (या उल्टा)", "कुल <b>x²/100 % की हानि</b> — हमेशा हानि"],
  ["A, B से r% अधिक → B, A से कितना कम", "<b>r/(100 + r) × 100 %</b>"],
  ["A, B से r% कम → B, A से कितना अधिक", "<b>r/(100 − r) × 100 %</b>"],
  ["मूल्य r% बढ़े, खर्च वही → खपत घटाएँ", "<b>r/(100 + r) × 100 %</b>"],
  ["मूल्य r% घटे, खर्च वही → खपत बढ़ा सकते हैं", "<b>r/(100 − r) × 100 %</b>"],
  ["जनसंख्या P, r% वार्षिक वृद्धि, n वर्ष बाद", "<b>P (1 + r/100)ⁿ</b>"],
  ["n वर्ष पहले की जनसंख्या", "<b>P ÷ (1 + r/100)ⁿ</b>"]])}
{box("trap","प्रतिशत बनाम प्रतिशत अंक","ब्याज दर 10% से 12% हुई। यह <b>2 प्रतिशत अंक</b> की वृद्धि है, पर <b>20% वृद्धि</b> (10 में से 2)। CGL के विकल्पों में अक्सर दोनों होते हैं।")}

<h2>3. खर्च = मूल्य × खपत</h2>
<p>जब दो राशियाँ गुणा होती हैं (मूल्य × मात्रा, लंबाई × चौड़ाई, आदमी × दिन), तो उन पर क्रमिक परिवर्तन सूत्र लगाइए।</p>
{box("ex","उदाहरण","मूल्य 20% बढ़ा और खपत 10% घटी। खर्च में परिवर्तन = 20 − 10 + (20 × −10)/100 = 10 − 2 = <b>+8%</b>।")}
{box("ex","उदाहरण","आयत की लंबाई 20% बढ़ी और चौड़ाई 20% घटी। क्षेत्रफल में परिवर्तन = −20²/100 = <b>−4%</b>।")}

<h2>4. चुनाव और परीक्षा वाले प्रश्न</h2>
{ul(["दो उम्मीदवार: विजेता को वैध मतों का x% मिले, तो अंतर = वैध मतों का (2x − 100)%।",
     "पास/फेल: एक छात्र a% लाकर m अंकों से फेल और दूसरा b% लाकर पास अंक से n अधिक, तो अधिकतम अंक का (b − a)% = m + n।"])}
{box("ex","उदाहरण","एक उम्मीदवार को 60% वैध मत मिले और वह 400 मतों से जीता। अंतर = 60% − 40% = वैध मतों का 20% = 400 → वैध मत = <b>2,000</b>।")}
{box("ex","उदाहरण","30% लाने वाला छात्र 30 अंकों से फेल; 40% लाने वाला पास अंक से 20 अधिक लाता है। अधिकतम का 10% = 30 + 20 = 50 → अधिकतम = <b>500</b>; पास अंक = 150 + 30 = <b>180</b>।")}

<h2>5. हल उदाहरण</h2>
{box("ex","उदाहरण 1","चीनी का मूल्य 25% बढ़ा। खर्च वही रखने के लिए खपत कितनी घटाएँ? 25/125 × 100 = <b>20%</b>। (भिन्न से: मूल्य ×5/4, तो खपत ×4/5।)")}
{box("ex","उदाहरण 2","A का वेतन B से 25% अधिक है। B का वेतन A से कितना कम है? 25/125 × 100 = <b>20%</b>।")}
{box("ex","उदाहरण 3","एक नगर की जनसंख्या 10,000 है और 10% वार्षिक बढ़ती है। 2 वर्ष बाद: 10,000 × 1.1 × 1.1 = <b>12,100</b>।")}
{box("ex","उदाहरण 4","एक व्यक्ति आय का 75% खर्च करता है, फिर बचे का 20%, और ₹4,000 बचाता है। आय? उसके पास बचता है 25% × 80% = आय का 20% = 4,000 → आय = <b>₹20,000</b>।")}

<h2>6. अभ्यास प्रश्न</h2>
{practice([
 "एक संख्या को 20% बढ़ाकर फिर 20% घटाया गया। कुल परिवर्तन?",
 "20% और 10% की क्रमिक छूट किस एकल छूट के बराबर है?",
 "किसी संख्या का 40% = 160। संख्या क्या है?",
 "चावल का मूल्य 20% घटे, तो खर्च बदले बिना खपत कितनी बढ़ सकती है?",
 "A की आय B से 20% कम है। B की आय A से कितनी अधिक है?",
 "एक नगर की जनसंख्या 5% वार्षिक बढ़ती है। अभी 4,410 है। 2 वर्ष पहले कितनी थी?"],
 "उत्तर:", ["−4%", "28%", "400", "25%", "25%", "4,000"])}

{box("trick","दोहराव पंक्ति","क्रमिक: a + b + ab/100 · r% बढ़ाकर r% घटाओ → −r²/100 % · अधिक ↔ कम: r/(100 ± r) · 1/2 से 1/20 तक प्रतिशत याद रखिए।")}
"""

CHAPTER = {
  "slug": "percentage", "subject": "quant",
  "title": {"en": "Percentage — Tricky Notes", "hi": "प्रतिशत — ट्रिकी नोट्स"},
  "sub": {"en": "Fraction table, successive change, price–consumption, elections and exam marks — with shortcuts",
          "hi": "भिन्न तालिका, क्रमिक परिवर्तन, मूल्य–खपत, चुनाव और परीक्षा अंक — शॉर्टकट सहित"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-percentage-questions.html", "notes": "percentage-notes.html", "hub": {"section": "quant", "name": "Percentage", "icon": "%"},
  "caption": {"en": ["Successive change: a + b + ab/100",
                     "Up x% then down x% → loss of x²/100 %",
                     "Price up r% → cut use by r/(100+r) × 100",
                     "1/8 = 12.5% · 1/6 = 16⅔% · 1/12 = 8⅓%"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Price of a commodity rises by 25%. By what % must consumption fall to keep expenditure the same?",
           "hi": "किसी वस्तु का मूल्य 25% बढ़ा। खर्च वही रखने के लिए खपत कितने % घटानी होगी?"},
     "o": ["20%", "25%", "15%", "22.5%"], "a": 0, "e": "25/125 × 100 = 20%."},
    {"q": {"en": "Two successive discounts of 20% and 10% equal a single discount of…", "hi": "20% और 10% की दो क्रमिक छूट किस एकल छूट के बराबर हैं?"},
     "o": ["30%", "28%", "27%", "32%"], "a": 1, "e": "20 + 10 − (20×10)/100 = 28%."},
    {"q": {"en": "A's income is 20% less than B's. B's income is how much more than A's?", "hi": "A की आय B से 20% कम है। B की आय A से कितनी अधिक है?"},
     "o": ["20%", "25%", "16⅔%", "24%"], "a": 1, "e": "20/(100 − 20) × 100 = 25%."}],
}
