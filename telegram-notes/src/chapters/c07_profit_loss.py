from lib import *

EN = f"""
{box("key","Where it comes in CGL","Profit, Loss and Discount give 2–3 questions in Tier 1 and 4–6 in Tier 2. Almost all of them are solved in one line once you think in <b>multiplying factors</b> instead of formulas.")}

<h2>1. Basic terms</h2>
{table(["Term", "Meaning"], [
  ["CP (Cost Price)", "Price at which the seller buys"], ["SP (Selling Price)", "Price at which he sells"],
  ["MP (Marked Price)", "Price printed on the tag; discount is always on MP"],
  ["Profit % / Loss %", "Always on <b>CP</b> unless the question says otherwise"],
  ["Discount %", "Always on <b>MP</b>"]])}

<h2>2. Think in factors</h2>
{table(["Change", "Multiply by"], [
  ["Profit 20%", "6/5 (1.2)"], ["Profit 25%", "5/4"], ["Profit 12.5%", "9/8"], ["Profit 33⅓%", "4/3"],
  ["Loss 10%", "9/10"], ["Loss 20%", "4/5"], ["Discount 25%", "3/4"], ["Discount 16⅔%", "5/6"]])}
{box("trick","One-line method","SP = CP × (profit factor). MP × (discount factor) = SP. So <b>MP/CP = (100 + P)/(100 − D)</b>.<br>Marked 40% above CP, discount 20%: 1.4 × 0.8 = 1.12 → <b>12% profit</b>.")}

<h2>3. Shortcuts that come again and again</h2>
{table(["Situation", "Shortcut"], [
  ["SP of x articles = CP of y articles", "Profit % = <b>(y − x)/x × 100</b> (loss if x &gt; y)"],
  ["Two items sold at the same SP, one at r% gain and one at r% loss", "Always a <b>loss of r²/100 %</b>"],
  ["False weight: uses W' grams for W grams, sells at CP", "Profit % = <b>(W − W')/W' × 100</b>"],
  ["Successive discounts a% and b%", "Single discount = <b>a + b − ab/100</b>"],
  ["'Buy x, get y free'", "Discount % = <b>y/(x + y) × 100</b>"],
  ["Gain of ₹G is r% of CP", "CP = <b>G × 100 / r</b>"]])}
{box("trap","Traps","Profit % is on CP, not on SP. · Discount is on MP, not on CP. · 'Sold at a loss of 10%, what would be the SP for 10% gain?' — find CP first, never add 20% to SP.")}

<h2>4. Solved examples</h2>
{box("ex","Example 1","The SP of 12 articles equals the CP of 15 articles. Profit % = (15 − 12)/12 × 100 = <b>25%</b>.")}
{box("ex","Example 2","Two watches are sold at ₹990 each, one at 10% gain and the other at 10% loss. Overall: loss of 10²/100 = <b>1%</b>. (CPs are 900 and 1,100 → total 2,000; SP 1,980; loss ₹20.)")}
{box("ex","Example 3","A dishonest dealer sells at cost price but uses a 900 g weight for 1 kg. Profit % = 100/900 × 100 = <b>11.11%</b> (11 1/9%).")}
{box("ex","Example 4","An article is marked 40% above CP and sold at a 20% discount. Profit = 1.4 × 0.8 = 1.12 → <b>12%</b>.")}
{box("ex","Example 5","'Buy 4, get 1 free' = 1 free in 5 → discount = 1/5 = <b>20%</b>.")}
{box("ex","Example 6","A shopkeeper wants 20% profit after giving a 20% discount. How much above CP should he mark? MP/CP = 120/80 = 1.5 → mark <b>50% above CP</b>.")}

<h2>5. Practice questions</h2>
{practice([
 "CP ₹500, SP ₹600. Profit %?",
 "The SP of 20 articles equals the CP of 25 articles. Profit %?",
 "Two items are sold at ₹1,200 each — one at 20% gain, the other at 20% loss. Overall result?",
 "Marked 25% above CP and sold at a 10% discount. Profit %?",
 "A trader uses 800 g instead of 1 kg and sells at cost price. Profit %?",
 "Selling an article for ₹1,140 causes a 5% loss. At what price should it be sold for a 5% gain?"],
 "Answers:", ["20%", "25%", "4% loss", "12.5%", "25%", "₹1,260"])}

{box("trick","Revision line","MP/CP = (100 + P)/(100 − D) · same SP, r% gain and r% loss → r²/100 % loss · false weight: error ÷ weight actually given · buy x get y free: y/(x + y).")}
"""

HI = f"""
{box("key","CGL में कहाँ आता है","लाभ, हानि और छूट से Tier 1 में 2–3 और Tier 2 में 4–6 प्रश्न आते हैं। सूत्रों के बजाय <b>गुणक</b> में सोचें, तो लगभग सभी एक पंक्ति में हल हो जाते हैं।")}

<h2>1. मूल शब्द</h2>
{table(["शब्द", "अर्थ"], [
  ["क्रय मूल्य (CP)", "जिस मूल्य पर विक्रेता खरीदता है"], ["विक्रय मूल्य (SP)", "जिस मूल्य पर वह बेचता है"],
  ["अंकित मूल्य (MP)", "टैग पर छपा मूल्य; छूट हमेशा MP पर होती है"],
  ["लाभ % / हानि %", "जब तक प्रश्न कुछ और न कहे, हमेशा <b>CP</b> पर"],
  ["छूट %", "हमेशा <b>MP</b> पर"]])}

<h2>2. गुणक में सोचिए</h2>
{table(["परिवर्तन", "किससे गुणा करें"], [
  ["लाभ 20%", "6/5 (1.2)"], ["लाभ 25%", "5/4"], ["लाभ 12.5%", "9/8"], ["लाभ 33⅓%", "4/3"],
  ["हानि 10%", "9/10"], ["हानि 20%", "4/5"], ["छूट 25%", "3/4"], ["छूट 16⅔%", "5/6"]])}
{box("trick","एक-पंक्ति विधि","SP = CP × (लाभ गुणक)। MP × (छूट गुणक) = SP। अतः <b>MP/CP = (100 + P)/(100 − D)</b>।<br>CP से 40% अधिक अंकित, 20% छूट: 1.4 × 0.8 = 1.12 → <b>12% लाभ</b>।")}

<h2>3. बार-बार आने वाले शॉर्टकट</h2>
{table(["स्थिति", "शॉर्टकट"], [
  ["x वस्तुओं का SP = y वस्तुओं का CP", "लाभ % = <b>(y − x)/x × 100</b> (x &gt; y हो तो हानि)"],
  ["दो वस्तुएँ समान SP पर, एक r% लाभ और एक r% हानि पर", "हमेशा <b>r²/100 % की हानि</b>"],
  ["झूठा बाट: W ग्राम की जगह W' ग्राम, CP पर बेचता है", "लाभ % = <b>(W − W')/W' × 100</b>"],
  ["क्रमिक छूट a% और b%", "एकल छूट = <b>a + b − ab/100</b>"],
  ["'x खरीदो, y मुफ़्त'", "छूट % = <b>y/(x + y) × 100</b>"],
  ["₹G का लाभ CP का r% है", "CP = <b>G × 100 / r</b>"]])}
{box("trap","जाल","लाभ % CP पर होता है, SP पर नहीं। · छूट MP पर होती है, CP पर नहीं। · '10% हानि पर बेचा, 10% लाभ के लिए SP क्या हो?' — पहले CP निकालिए, SP में सीधे 20% मत जोड़िए।")}

<h2>4. हल उदाहरण</h2>
{box("ex","उदाहरण 1","12 वस्तुओं का SP, 15 वस्तुओं के CP के बराबर है। लाभ % = (15 − 12)/12 × 100 = <b>25%</b>।")}
{box("ex","उदाहरण 2","दो घड़ियाँ ₹990 प्रत्येक में बिकीं, एक 10% लाभ पर और दूसरी 10% हानि पर। कुल: 10²/100 = <b>1% हानि</b>। (CP 900 और 1,100 → कुल 2,000; SP 1,980; हानि ₹20।)")}
{box("ex","उदाहरण 3","एक बेईमान दुकानदार क्रय मूल्य पर बेचता है पर 1 kg की जगह 900 g का बाट रखता है। लाभ % = 100/900 × 100 = <b>11.11%</b> (11 1/9%)।")}
{box("ex","उदाहरण 4","एक वस्तु CP से 40% अधिक अंकित है और 20% छूट पर बिकती है। लाभ = 1.4 × 0.8 = 1.12 → <b>12%</b>।")}
{box("ex","उदाहरण 5","'4 खरीदो, 1 मुफ़्त' = 5 में 1 मुफ़्त → छूट = 1/5 = <b>20%</b>।")}
{box("ex","उदाहरण 6","दुकानदार 20% छूट देकर भी 20% लाभ चाहता है। CP से कितना अधिक अंकित करे? MP/CP = 120/80 = 1.5 → <b>CP से 50% अधिक</b>।")}

<h2>5. अभ्यास प्रश्न</h2>
{practice([
 "CP ₹500, SP ₹600। लाभ %?",
 "20 वस्तुओं का SP, 25 वस्तुओं के CP के बराबर है। लाभ %?",
 "दो वस्तुएँ ₹1,200 प्रत्येक में बिकीं — एक 20% लाभ पर, दूसरी 20% हानि पर। कुल परिणाम?",
 "CP से 25% अधिक अंकित करके 10% छूट पर बेचा। लाभ %?",
 "एक व्यापारी 1 kg की जगह 800 g देता है और क्रय मूल्य पर बेचता है। लाभ %?",
 "एक वस्तु ₹1,140 में बेचने पर 5% हानि होती है। 5% लाभ के लिए किस मूल्य पर बेचें?"],
 "उत्तर:", ["20%", "25%", "4% हानि", "12.5%", "25%", "₹1,260"])}

{box("trick","दोहराव पंक्ति","MP/CP = (100 + P)/(100 − D) · समान SP, r% लाभ और r% हानि → r²/100 % हानि · झूठा बाट: त्रुटि/दिया गया बाट · x खरीदो y मुफ़्त: y/(x + y)।")}
"""

CHAPTER = {
  "slug": "profit-loss", "subject": "quant",
  "title": {"en": "Profit, Loss & Discount — Tricky Notes", "hi": "लाभ, हानि और छूट — ट्रिकी नोट्स"},
  "sub": {"en": "Factor method, MP–CP link, false weights, same-SP gain/loss, buy-x-get-y — with solved examples",
          "hi": "गुणक विधि, MP–CP संबंध, झूठे बाट, समान SP पर लाभ/हानि, x खरीदो y मुफ़्त — हल उदाहरण सहित"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-profit-loss-questions.html", "notes": "profit-loss-notes.html", "hub": {"section": "quant", "name": "Profit & Loss", "icon": "💰"},
  "caption": {"en": ["MP/CP = (100 + P)/(100 − D)",
                     "Same SP, r% gain + r% loss → r²/100 % LOSS",
                     "SP of x = CP of y → profit (y − x)/x",
                     "Buy 4 get 1 free = 20% discount"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "The SP of 12 articles equals the CP of 15 articles. Profit %?", "hi": "12 वस्तुओं का SP, 15 वस्तुओं के CP के बराबर है। लाभ %?"},
     "o": ["20%", "25%", "15%", "30%"], "a": 1, "e": "(15 − 12)/12 × 100 = 25%."},
    {"q": {"en": "Marked 40% above CP, sold at a 20% discount. Profit %?", "hi": "CP से 40% अधिक अंकित, 20% छूट पर बेचा। लाभ %?"},
     "o": ["20%", "12%", "16%", "10%"], "a": 1, "e": "1.4 × 0.8 = 1.12 → 12%."},
    {"q": {"en": "A dealer uses 900 g for 1 kg and sells at cost price. His profit %?", "hi": "दुकानदार 1 kg की जगह 900 g देता है और क्रय मूल्य पर बेचता है। लाभ %?"},
     "o": ["10%", "11.11%", "9.09%", "12.5%"], "a": 1, "e": "100/900 × 100 = 11.11%."}],
}
