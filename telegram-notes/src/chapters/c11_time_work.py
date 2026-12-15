from lib import *

EN = f"""
{box("key","Where it comes in CGL","Time & Work (with Pipes) gives 1–2 questions in Tier 1 and 2–3 in Tier 2. Almost every question becomes easy with the <b>LCM (total work) method</b> — no fractions.")}

<h2>1. The LCM method</h2>
{steps(["Take total work = LCM of the given days.",
        "Efficiency (work per day) of each person = total work ÷ his days.",
        "Add efficiencies of people working together.",
        "Time = remaining work ÷ combined efficiency."])}
{box("ex","Example 1","A does a job in 12 days and B in 18 days. Together? Work = LCM(12, 18) = 36. A = 3/day, B = 2/day. Together 5/day → 36/5 = <b>7.2 days</b>.")}
{box("trick","Two-person shortcut","Together time = <b>ab/(a + b)</b>. For 12 and 18: 216/30 = 7.2 days.")}

<h2>2. Finding one person's time</h2>
{box("ex","Example 2","A and B together finish a job in 10 days; A alone in 15 days. B alone? Work = 30. A + B = 3/day, A = 2/day → B = 1/day → <b>30 days</b>.")}

<h2>3. Efficiency ratios</h2>
{ul(["'A is twice as efficient as B' → efficiency 2 : 1 → time 1 : 2.",
     "Efficiency and time are <b>inversely</b> proportional.",
     "'A is 50% more efficient than B' → efficiency 3 : 2 → time 2 : 3."])}
{box("ex","Example 3","A is twice as efficient as B. Together they finish in 14 days. A alone? Efficiency 2 : 1 → work = 3 × 14 = 42 → A alone = 42/2 = <b>21 days</b>.")}

<h2>4. Men–Days–Hours (MDH) rule</h2>
<p class="f">M₁ × D₁ × H₁ / W₁ = M₂ × D₂ × H₂ / W₂</p>
{box("ex","Example 4","12 men finish a work in 18 days. How many days will 27 men take? 12 × 18 = 27 × D → D = <b>8 days</b>.")}
{box("ex","Example 5","10 men working 6 hours a day build 20 m of wall in 8 days. How many days will 8 men working 5 hours a day take to build 30 m? (10 × 8 × 6)/20 = (8 × D × 5)/30 → 24 = 40D/30 → D = <b>18 days</b>.")}

<h2>5. Someone leaves or joins</h2>
{box("ex","Example 6","A can do a job in 20 days and B in 30 days. They start together, but A leaves after 5 days. How long does B take to finish the rest? Work = 60; A = 3, B = 2. In 5 days they do 25. Remaining 35 by B = <b>17.5 days</b>.")}
{box("trap","Trap","Read carefully: 'A leaves 5 days <b>before the work is finished</b>' is different from 'A leaves <b>after 5 days</b>'. For the first type, assume B works all the days and A works (total − 5) days.")}

<h2>6. Working on alternate days</h2>
{box("ex","Example 7","A takes 10 days and B 15 days. They work on alternate days, starting with A. Work = 30; A = 3, B = 2. Every 2 days = 5 units → 6 pairs = 12 days = 30 units. Finished in <b>12 days</b>.")}
{box("trick","Check the last day","If the work ends in the middle of a pair, finish the leftover with the person whose turn it is. Don't round up the pairs blindly.")}

<h2>7. Wages</h2>
<p>Wages are shared in the ratio of <b>work done</b> = efficiency × days worked. If all work the same days, share in the ratio of efficiencies.</p>
{box("ex","Example 8","A takes 10 days and B 15 days. Working together they earn ₹1,500. Efficiency 3 : 2 → A gets <b>₹900</b>, B gets <b>₹600</b>.")}

<h2>8. Pipes and cisterns = the same idea</h2>
{ul(["A filling pipe has <b>positive</b> efficiency; a leak or emptying pipe has <b>negative</b> efficiency.",
     "Pipe A fills a tank in 6 hours, pipe B empties it in 12 hours. Tank = 12 units; A = +2, B = −1 → net +1 → <b>12 hours</b>."])}

<h2>9. Practice questions</h2>
{practice([
 "A can do a job in 15 days and B in 10 days. Together they take?",
 "A and B together take 12 days; A alone takes 20 days. B alone takes?",
 "15 men can finish a work in 24 days. In how many days will 18 men finish it?",
 "A is 50% more efficient than B. If B takes 30 days, how long does A take?",
 "A takes 12 days and B 24 days. They work together for 4 days, then A leaves. How many more days will B take?",
 "A pipe fills a tank in 4 hours; a leak empties the full tank in 12 hours. With both open, how long to fill?"],
 "Answers:", ["6 days", "30 days", "20 days", "20 days", "12 days", "6 hours"])}

{box("trick","Revision line","Total work = LCM · efficiency = work/days · together = ab/(a + b) · MDH/W constant · leak = negative efficiency · wages ∝ work done.")}
"""

HI = f"""
{box("key","CGL में कहाँ आता है","समय और कार्य (पाइप सहित) से Tier 1 में 1–2 और Tier 2 में 2–3 प्रश्न आते हैं। <b>LCM (कुल कार्य) विधि</b> से लगभग हर प्रश्न आसान हो जाता है — भिन्नों की ज़रूरत नहीं।")}

<h2>1. LCM विधि</h2>
{steps(["कुल कार्य = दिए गए दिनों का LCM मानिए।",
        "हर व्यक्ति की क्षमता (प्रति दिन कार्य) = कुल कार्य ÷ उसके दिन।",
        "साथ काम करने वालों की क्षमताएँ जोड़िए।",
        "समय = बचा कार्य ÷ संयुक्त क्षमता।"])}
{box("ex","उदाहरण 1","A एक कार्य 12 दिन में और B 18 दिन में करता है। साथ में? कार्य = LCM(12, 18) = 36। A = 3/दिन, B = 2/दिन। साथ में 5/दिन → 36/5 = <b>7.2 दिन</b>।")}
{box("trick","दो व्यक्तियों का शॉर्टकट","साथ में समय = <b>ab/(a + b)</b>। 12 और 18 के लिए: 216/30 = 7.2 दिन।")}

<h2>2. एक व्यक्ति का समय निकालना</h2>
{box("ex","उदाहरण 2","A और B साथ में एक कार्य 10 दिन में करते हैं; A अकेला 15 दिन में। B अकेला? कार्य = 30। A + B = 3/दिन, A = 2/दिन → B = 1/दिन → <b>30 दिन</b>।")}

<h2>3. क्षमता का अनुपात</h2>
{ul(["'A, B से दोगुना कुशल है' → क्षमता 2 : 1 → समय 1 : 2।",
     "क्षमता और समय <b>व्युत्क्रमानुपाती</b> होते हैं।",
     "'A, B से 50% अधिक कुशल है' → क्षमता 3 : 2 → समय 2 : 3।"])}
{box("ex","उदाहरण 3","A, B से दोगुना कुशल है। साथ में वे 14 दिन में कार्य पूरा करते हैं। A अकेला? क्षमता 2 : 1 → कार्य = 3 × 14 = 42 → A अकेला = 42/2 = <b>21 दिन</b>।")}

<h2>4. आदमी–दिन–घंटे (MDH) नियम</h2>
<p class="f">M₁ × D₁ × H₁ / W₁ = M₂ × D₂ × H₂ / W₂</p>
{box("ex","उदाहरण 4","12 आदमी एक कार्य 18 दिन में पूरा करते हैं। 27 आदमी कितने दिन लेंगे? 12 × 18 = 27 × D → D = <b>8 दिन</b>।")}
{box("ex","उदाहरण 5","10 आदमी 6 घंटे प्रतिदिन काम करके 8 दिन में 20 m दीवार बनाते हैं। 8 आदमी 5 घंटे प्रतिदिन काम करके 30 m कितने दिन में बनाएँगे? (10 × 8 × 6)/20 = (8 × D × 5)/30 → 24 = 40D/30 → D = <b>18 दिन</b>।")}

<h2>5. कोई छोड़े या जुड़े</h2>
{box("ex","उदाहरण 6","A एक कार्य 20 दिन में और B 30 दिन में करता है। दोनों साथ शुरू करते हैं, पर 5 दिन बाद A छोड़ देता है। बचा कार्य B कितने दिन में करेगा? कार्य = 60; A = 3, B = 2। 5 दिन में 25 हुआ। बचा 35, B से = <b>17.5 दिन</b>।")}
{box("trap","जाल","ध्यान से पढ़िए: 'A कार्य <b>समाप्त होने से 5 दिन पहले</b> छोड़ता है' और 'A <b>5 दिन बाद</b> छोड़ता है' अलग हैं। पहले प्रकार में मानिए कि B सभी दिन और A (कुल − 5) दिन काम करता है।")}

<h2>6. एकांतर दिनों पर कार्य</h2>
{box("ex","उदाहरण 7","A 10 दिन और B 15 दिन लेता है। वे एकांतर दिनों पर काम करते हैं, A से शुरुआत। कार्य = 30; A = 3, B = 2। हर 2 दिन = 5 इकाई → 6 जोड़े = 12 दिन = 30 इकाई। <b>12 दिन</b> में पूरा।")}
{box("trick","अंतिम दिन जाँचिए","यदि कार्य किसी जोड़े के बीच में खत्म हो, तो बचा कार्य उसी से पूरा कीजिए जिसकी बारी है। जोड़ों को आँख मूँदकर पूरा मत गिनिए।")}

<h2>7. मज़दूरी</h2>
<p>मज़दूरी <b>किए गए कार्य</b> के अनुपात में बँटती है = क्षमता × काम के दिन। सबने बराबर दिन काम किया हो तो क्षमताओं के अनुपात में।</p>
{box("ex","उदाहरण 8","A 10 दिन और B 15 दिन लेता है। साथ काम करके ₹1,500 कमाते हैं। क्षमता 3 : 2 → A को <b>₹900</b>, B को <b>₹600</b>।")}

<h2>8. पाइप और टंकी = वही विचार</h2>
{ul(["भरने वाले पाइप की क्षमता <b>धनात्मक</b>; रिसाव या खाली करने वाले की <b>ऋणात्मक</b>।",
     "पाइप A टंकी 6 घंटे में भरता है, पाइप B 12 घंटे में खाली करता है। टंकी = 12 इकाई; A = +2, B = −1 → कुल +1 → <b>12 घंटे</b>।"])}

<h2>9. अभ्यास प्रश्न</h2>
{practice([
 "A एक कार्य 15 दिन में और B 10 दिन में करता है। साथ में कितने दिन?",
 "A और B साथ में 12 दिन लेते हैं; A अकेला 20 दिन। B अकेला कितने दिन?",
 "15 आदमी एक कार्य 24 दिन में करते हैं। 18 आदमी कितने दिन में करेंगे?",
 "A, B से 50% अधिक कुशल है। B 30 दिन लेता है, तो A कितने दिन लेगा?",
 "A 12 दिन और B 24 दिन लेता है। वे 4 दिन साथ काम करते हैं, फिर A छोड़ देता है। B को और कितने दिन लगेंगे?",
 "एक पाइप टंकी 4 घंटे में भरता है; एक रिसाव भरी टंकी 12 घंटे में खाली करता है। दोनों खुले हों तो कितने समय में भरेगी?"],
 "उत्तर:", ["6 दिन", "30 दिन", "20 दिन", "20 दिन", "12 दिन", "6 घंटे"])}

{box("trick","दोहराव पंक्ति","कुल कार्य = LCM · क्षमता = कार्य/दिन · साथ में = ab/(a + b) · MDH/W स्थिर · रिसाव = ऋणात्मक क्षमता · मज़दूरी ∝ किया गया कार्य।")}
"""

CHAPTER = {
  "slug": "time-work", "subject": "quant",
  "title": {"en": "Time & Work — Tricky Notes", "hi": "समय और कार्य — ट्रिकी नोट्स"},
  "sub": {"en": "LCM method, efficiency ratios, MDH rule, leaving/joining, alternate days, wages and pipes",
          "hi": "LCM विधि, क्षमता अनुपात, MDH नियम, छोड़ना/जुड़ना, एकांतर दिन, मज़दूरी और पाइप"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-time-work-questions.html", "notes": "time-work-notes.html", "hub": {"section": "quant", "name": "Time & Work", "icon": "🛠️"},
  "caption": {"en": ["Total work = LCM of days — no fractions",
                     "Together: ab/(a + b)",
                     "M₁D₁H₁/W₁ = M₂D₂H₂/W₂",
                     "Leak = negative efficiency"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "A does a job in 12 days, B in 18 days. Together they take…", "hi": "A एक कार्य 12 दिन में, B 18 दिन में करता है। साथ में कितने दिन?"},
     "o": ["7 days", "7.2 days", "8 days", "15 days"], "a": 1, "e": "Work 36; 3 + 2 = 5 per day → 36/5 = 7.2."},
    {"q": {"en": "12 men finish a work in 18 days. How many days will 27 men take?", "hi": "12 आदमी एक कार्य 18 दिन में करते हैं। 27 आदमी कितने दिन लेंगे?"},
     "o": ["6", "8", "9", "10"], "a": 1, "e": "12 × 18 = 27 × D → D = 8."},
    {"q": {"en": "A pipe fills a tank in 4 h; a leak empties it in 12 h. With both open, the tank fills in…", "hi": "पाइप टंकी 4 घंटे में भरता है; रिसाव 12 घंटे में खाली करता है। दोनों खुले हों तो टंकी भरेगी…"},
     "o": ["5 h", "6 h", "8 h", "3 h"], "a": 1, "e": "Tank 12; +3 − 1 = 2 per hour → 6 h."}],
}
