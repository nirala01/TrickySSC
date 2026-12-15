from lib import *

EN = f"""
{box("key","Where it comes in CGL","Ratio & Proportion gives 1–2 direct questions in Tier 1, and its 'parts' idea is used in Partnership, Ages, Mixtures, Time & Work and DI. Think in <b>parts</b>, not in x and y.")}

<h2>1. Kinds of ratios</h2>
{table(["Name", "Of a : b", "Example (4 : 9)"], [
  ["Duplicate", "a² : b²", "16 : 81"], ["Sub-duplicate", "√a : √b", "2 : 3"],
  ["Triplicate", "a³ : b³", "64 : 729"], ["Sub-triplicate", "∛a : ∛b", "∛4 : ∛9"],
  ["Inverse (reciprocal)", "b : a (= 1/a : 1/b)", "9 : 4"],
  ["Compounded with c : d", "ac : bd", "with 3 : 2 → 12 : 18 = 2 : 3"]])}

<h2>2. Proportion</h2>
{table(["Term", "Formula", "Example"], [
  ["a : b :: c : d", "<b>ad = bc</b> (product of extremes = product of means)", "2 : 3 :: 4 : 6"],
  ["Mean proportional of a and b", "<b>√(ab)</b>", "9 and 16 → 12"],
  ["Third proportional to a and b", "<b>b²/a</b>", "4 and 6 → 9"],
  ["Fourth proportional to a, b, c", "<b>bc/a</b>", "2, 3, 4 → 6"]])}

<h2>3. Joining ratios</h2>
{box("trick","Make the common term equal","A : B = 2 : 3 and B : C = 4 : 5. Make B equal (LCM 12): A : B = 8 : 12, B : C = 12 : 15 → <b>A : B : C = 8 : 12 : 15</b>.")}
{box("trick","Quick cross method for A : B : C","Given a : b and c : d → A : B : C = <b>ac : bc : bd</b>. For 2 : 3 and 4 : 5 → 8 : 12 : 15.")}

<h2>4. Dividing an amount</h2>
{box("ex","Example","Divide ₹1,560 in the ratio 3 : 4 : 5. Total parts = 12 → 1 part = 130 → shares <b>₹390, ₹520, ₹650</b>.")}
{box("ex","Example — inverse ratio","Divide ₹780 in the ratio 1/2 : 1/3 : 1/4. Multiply by LCM 12 → 6 : 4 : 3 (13 parts) → 1 part = 60 → <b>₹360, ₹240, ₹180</b>.")}

<h2>5. Adding or subtracting the same number</h2>
{box("ex","Example","What number added to both 7 and 11 makes the ratio 2 : 3? (7 + x)/(11 + x) = 2/3 → 21 + 3x = 22 + 2x → <b>x = 1</b>.")}
{box("trick","Difference stays the same","When the same number is added to both terms, the difference does not change. 7 and 11 differ by 4; in 2 : 3 the parts differ by 1 → 1 part = 4 → numbers become 8 and 12 → x = 1.")}

<h2>6. Income, expenditure and savings</h2>
<p>Income − Expenditure = Savings. Write incomes as 3x, 2x and expenditures as 5y, 3y.</p>
{box("ex","Example","Incomes of A and B are in the ratio 3 : 2 and expenditures 5 : 3. Each saves ₹1,000. 3x − 5y = 1,000 and 2x − 3y = 1,000 → y = 1,000, x = 2,000 → incomes <b>₹6,000 and ₹4,000</b>.")}

<h2>7. Coins</h2>
{box("ex","Example","A bag has ₹1, 50 p and 25 p coins in the ratio 5 : 6 : 8 by number; total ₹210. Value ratio = 5 × 1 : 6 × 0.5 : 8 × 0.25 = 5 : 3 : 2 → 10 parts = 210 → 1 part = 21. Value of ₹1 coins = 105 → <b>105 coins</b>; 50 p value 63 → <b>126 coins</b>; 25 p value 42 → <b>168 coins</b>.")}
{box("trap","Traps","Ratio of <b>numbers</b> ≠ ratio of <b>values</b> in coin questions. · 'A : B = 2 : 3' does not mean A = 2 — they are parts. · Compounded ratio multiplies; it does not add.")}

<h2>8. Practice questions</h2>
{practice([
 "A : B = 3 : 4 and B : C = 6 : 7. Find A : B : C.",
 "Find the mean proportional between 4 and 25.",
 "Find the third proportional to 9 and 12.",
 "Divide ₹2,400 between A, B, C in the ratio 2 : 3 : 7. What is C's share?",
 "Two numbers are in the ratio 3 : 5. If 9 is subtracted from each, the ratio becomes 12 : 23. Find the smaller number.",
 "The duplicate ratio of 2 : 5 is?"],
 "Answers:", ["9 : 12 : 14", "10", "16", "₹1,400", "33", "4 : 25"])}
"""

HI = f"""
{box("key","CGL में कहाँ आता है","अनुपात-समानुपात से Tier 1 में 1–2 सीधे प्रश्न आते हैं, और इसका 'भाग' वाला विचार साझेदारी, आयु, मिश्रण, समय-कार्य और DI में काम आता है। x और y नहीं, <b>भागों</b> में सोचिए।")}

<h2>1. अनुपात के प्रकार</h2>
{table(["नाम", "a : b का", "उदाहरण (4 : 9)"], [
  ["वर्गानुपात (Duplicate)", "a² : b²", "16 : 81"], ["वर्गमूलानुपात (Sub-duplicate)", "√a : √b", "2 : 3"],
  ["घनानुपात (Triplicate)", "a³ : b³", "64 : 729"], ["घनमूलानुपात (Sub-triplicate)", "∛a : ∛b", "∛4 : ∛9"],
  ["व्युत्क्रमानुपात", "b : a (= 1/a : 1/b)", "9 : 4"],
  ["c : d के साथ मिश्रित अनुपात", "ac : bd", "3 : 2 के साथ → 12 : 18 = 2 : 3"]])}

<h2>2. समानुपात</h2>
{table(["शब्द", "सूत्र", "उदाहरण"], [
  ["a : b :: c : d", "<b>ad = bc</b> (बाह्य पदों का गुणनफल = मध्य पदों का गुणनफल)", "2 : 3 :: 4 : 6"],
  ["a और b का मध्यानुपाती", "<b>√(ab)</b>", "9 और 16 → 12"],
  ["a और b का तृतीयानुपाती", "<b>b²/a</b>", "4 और 6 → 9"],
  ["a, b, c का चतुर्थानुपाती", "<b>bc/a</b>", "2, 3, 4 → 6"]])}

<h2>3. अनुपात जोड़ना</h2>
{box("trick","साझा पद बराबर कीजिए","A : B = 2 : 3 और B : C = 4 : 5। B बराबर कीजिए (LCM 12): A : B = 8 : 12, B : C = 12 : 15 → <b>A : B : C = 8 : 12 : 15</b>।")}
{box("trick","A : B : C की त्वरित विधि","a : b और c : d दिए हों → A : B : C = <b>ac : bc : bd</b>। 2 : 3 और 4 : 5 के लिए → 8 : 12 : 15।")}

<h2>4. राशि बाँटना</h2>
{box("ex","उदाहरण","₹1,560 को 3 : 4 : 5 में बाँटिए। कुल भाग = 12 → 1 भाग = 130 → हिस्से <b>₹390, ₹520, ₹650</b>।")}
{box("ex","उदाहरण — व्युत्क्रम अनुपात","₹780 को 1/2 : 1/3 : 1/4 में बाँटिए। LCM 12 से गुणा → 6 : 4 : 3 (13 भाग) → 1 भाग = 60 → <b>₹360, ₹240, ₹180</b>।")}

<h2>5. दोनों में समान संख्या जोड़ना/घटाना</h2>
{box("ex","उदाहरण","7 और 11 दोनों में कौन-सी संख्या जोड़ें कि अनुपात 2 : 3 हो जाए? (7 + x)/(11 + x) = 2/3 → 21 + 3x = 22 + 2x → <b>x = 1</b>।")}
{box("trick","अंतर वही रहता है","दोनों पदों में समान संख्या जोड़ने पर अंतर नहीं बदलता। 7 और 11 का अंतर 4; 2 : 3 में भागों का अंतर 1 → 1 भाग = 4 → संख्याएँ 8 और 12 → x = 1।")}

<h2>6. आय, व्यय और बचत</h2>
<p>आय − व्यय = बचत। आय को 3x, 2x और व्यय को 5y, 3y लिखिए।</p>
{box("ex","उदाहरण","A और B की आय का अनुपात 3 : 2 और व्यय का 5 : 3 है। दोनों ₹1,000 बचाते हैं। 3x − 5y = 1,000 और 2x − 3y = 1,000 → y = 1,000, x = 2,000 → आय <b>₹6,000 और ₹4,000</b>।")}

<h2>7. सिक्के</h2>
{box("ex","उदाहरण","एक थैले में ₹1, 50 पैसे और 25 पैसे के सिक्के संख्या में 5 : 6 : 8 में हैं; कुल ₹210। मूल्य अनुपात = 5 × 1 : 6 × 0.5 : 8 × 0.25 = 5 : 3 : 2 → 10 भाग = 210 → 1 भाग = 21। ₹1 सिक्कों का मूल्य 105 → <b>105 सिक्के</b>; 50 पैसे का मूल्य 63 → <b>126 सिक्के</b>; 25 पैसे का मूल्य 42 → <b>168 सिक्के</b>।")}
{box("trap","जाल","सिक्कों में <b>संख्या</b> का अनुपात ≠ <b>मूल्य</b> का अनुपात। · 'A : B = 2 : 3' का अर्थ A = 2 नहीं — ये भाग हैं। · मिश्रित अनुपात गुणा होता है, जोड़ा नहीं जाता।")}

<h2>8. अभ्यास प्रश्न</h2>
{practice([
 "A : B = 3 : 4 और B : C = 6 : 7। A : B : C ज्ञात कीजिए।",
 "4 और 25 का मध्यानुपाती ज्ञात कीजिए।",
 "9 और 12 का तृतीयानुपाती ज्ञात कीजिए।",
 "₹2,400 को A, B, C में 2 : 3 : 7 में बाँटिए। C का हिस्सा?",
 "दो संख्याएँ 3 : 5 में हैं। दोनों में से 9 घटाने पर अनुपात 12 : 23 हो जाता है। छोटी संख्या?",
 "2 : 5 का वर्गानुपात क्या है?"],
 "उत्तर:", ["9 : 12 : 14", "10", "16", "₹1,400", "33", "4 : 25"])}
"""

CHAPTER = {
  "slug": "ratio-proportion", "subject": "quant",
  "title": {"en": "Ratio & Proportion — Tricky Notes", "hi": "अनुपात और समानुपात — ट्रिकी नोट्स"},
  "sub": {"en": "Kinds of ratios, mean/third/fourth proportional, joining ratios, dividing amounts, income–savings and coins",
          "hi": "अनुपात के प्रकार, मध्य/तृतीय/चतुर्थ अनुपाती, अनुपात जोड़ना, राशि बाँटना, आय–बचत और सिक्के"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-ratio-proportion-questions.html", "notes": "ratio-proportion-notes.html", "hub": {"section": "quant", "name": "Ratio & Proportion", "icon": "⚖️"},
  "caption": {"en": ["a : b and c : d → A : B : C = ac : bc : bd",
                     "Mean proportional = √(ab) · Third = b²/a",
                     "Same number added → difference unchanged",
                     "Coins: number ratio ≠ value ratio"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "A : B = 2 : 3 and B : C = 4 : 5. Find A : B : C.", "hi": "A : B = 2 : 3 और B : C = 4 : 5। A : B : C ज्ञात कीजिए।"},
     "o": ["8 : 12 : 15", "2 : 3 : 5", "8 : 12 : 5", "6 : 12 : 15"], "a": 0, "e": "ac : bc : bd = 8 : 12 : 15."},
    {"q": {"en": "The mean proportional between 9 and 16 is…", "hi": "9 और 16 का मध्यानुपाती है…"},
     "o": ["12", "12.5", "13", "144"], "a": 0, "e": "√(9 × 16) = √144 = 12."},
    {"q": {"en": "What number added to both 7 and 11 makes the ratio 2 : 3?", "hi": "7 और 11 दोनों में कौन-सी संख्या जोड़ने पर अनुपात 2 : 3 होगा?"},
     "o": ["1", "2", "3", "5"], "a": 0, "e": "Difference 4 = 1 part → 8 and 12 → add 1."}],
}
