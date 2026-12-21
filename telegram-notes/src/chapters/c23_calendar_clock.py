from lib import *

ODD_EN = table(["Month", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], [
  ["Days", "31", "28/29", "31", "30", "31", "30", "31", "31", "30", "31", "30", "31"],
  ["Odd days", "3", "0/1", "3", "2", "3", "2", "3", "3", "2", "3", "2", "3"]])
ODD_HI = table(["माह", "जन", "फ़र", "मार्च", "अप्रै", "मई", "जून", "जुला", "अग", "सित", "अक्तू", "नव", "दिस"], [
  ["दिन", "31", "28/29", "31", "30", "31", "30", "31", "31", "30", "31", "30", "31"],
  ["विषम दिन", "3", "0/1", "3", "2", "3", "2", "3", "3", "2", "3", "2", "3"]])

MARK = (3, 9, 10, 17, 24, 31)
CAL_EN = svg_calendar("A 31-day month starting on Friday (holidays marked)", 5, 31, mark=MARK)
CAL_HI = svg_calendar("शुक्रवार से शुरू 31 दिन का माह (छुट्टियाँ चिह्नित)", 5, 31, mark=MARK,
                      day_names=("रवि", "सोम", "मंगल", "बुध", "गुरु", "शुक्र", "शनि"))

def _dirs(n, e, s, w_):
    cx, r = 260, 62; cy = r + 10
    return (f'<text x="{cx}" y="{cy-r-2}" font-size="11" font-weight="700" text-anchor="middle" fill="{ORANGE}">{n}</text>'
            f'<text x="{cx+r+6}" y="{cy+4}" font-size="11" font-weight="700" fill="{ORANGE}">{e}</text>'
            f'<text x="{cx}" y="{cy+r+12}" font-size="11" font-weight="700" text-anchor="middle" fill="{ORANGE}">{s}</text>'
            f'<text x="{cx-r-6}" y="{cy+4}" font-size="11" font-weight="700" text-anchor="end" fill="{ORANGE}">{w_}</text>')

CLK1_EN = svg_clock(8, 18, "8:18 → |30 × 8 − 5.5 × 18| = |240 − 99| = 141°")
CLK1_HI = svg_clock(8, 18, "8:18 → |30 × 8 − 5.5 × 18| = |240 − 99| = 141°")
CLK2_EN = svg_clock(4, 30, "12 points North → at 4:30 the hour hand points South-East (135°)", extra=_dirs("N", "E", "S", "W"), cap_gap=32)
CLK2_HI = svg_clock(4, 30, "12 उत्तर की ओर → 4:30 पर घंटे की सुई दक्षिण-पूर्व (135°)", extra=_dirs("उ", "पू", "द", "प"), cap_gap=32)

EN = f"""
{box("key","Where it comes","<b>SSC CGL / CHSL:</b> about 1 question in a Tier 1 shift — day of the week, same date in another year, angle between the hands, or a clock in a mirror. "
 "<b>UP Police Constable:</b> 30 questions in 21 papers (2018–2026), about <b>1–2 per paper</b>. "
 "<b>UP Police SI:</b> 26 questions in 27 papers (2021 and 2026), about <b>1 per paper</b> — day after n days, same date in another year, same calendar year, clock angle and clock directions. "
 "Target time: <b>30–45 seconds per question</b>.")}

<h2>1. Odd days — the key idea</h2>
{ul(["Days left over after full weeks are <b>odd days</b>: 45 days = 6 weeks + 3 → 3 odd days.",
     "<b>Day after n days</b> = today + (n mod 7). <b>Day n days before</b> = today − (n mod 7).",
     "Normal year = 365 days = 1 odd day. Leap year = 366 days = 2 odd days.",
     "Number the days: Sun = 0, Mon = 1, Tue = 2, Wed = 3, Thu = 4, Fri = 5, Sat = 6."])}
{ODD_EN}
{box("trick","Quick check","Today is Saturday. After 45 days → 45 = 42 + 3 → Saturday + 3 = <b>Tuesday</b>.")}

<h2>2. Type 1 — Leap years</h2>
{ul(["A year divisible by 4 is a leap year — <b>except</b> century years.",
     "A century year (1900, 2100) is a leap year only if divisible by <b>400</b>: 1600 and 2000 are leap; 1700, 1800, 1900, 2100 are not.",
     "From 2001 to 2100 there are 24 leap years (2100 is not one)."])}

<h2>3. Type 2 — Same date in another year</h2>
{ul(["Moving one year ahead: +1 day, or +2 days if a <b>29 February</b> falls in between.",
     "Moving one year back: −1 day, or −2 if a 29 February falls in between.",
     "Example: 16 May 2025 is Friday → 16 May 2024 was Thursday (29 Feb 2024 is before 16 May 2024, so it is not in between).",
     "For several years, add the odd days year by year."])}
{box("trap","Trap","For dates in January and February, the leap day of the <b>same</b> year is not crossed yet. 10 Jan 2024 → 10 Jan 2025 crosses 29 Feb 2024 (+2); 10 Mar 2024 → 10 Mar 2025 does not (+1).")}

<h2>4. Type 3 — Day of the week for any date</h2>
{table(["Years", "Odd days"], [["100", "5"], ["200", "3"], ["300", "1"], ["400", "0"], ["Normal year", "1"], ["Leap year", "2"]])}
{steps(["Take full years before the date: split into hundreds and the rest (1946 = 1600 + 300 + 46).",
        "Odd days of the 46 years: 11 leap × 2 + 35 normal × 1 = 57 → 57 mod 7 = 1.",
        "Add the odd days of the months of the given year up to the date.",
        "Total mod 7 → 0 = Sunday, 1 = Monday … 6 = Saturday."])}

<h2>5. Type 4 — Same calendar year</h2>
{ul(["Two years have the same calendar if they start on the same day <b>and</b> both are leap or both are normal.",
     "Normal year: add odd days year by year until the total is a multiple of 7; the next year with the same type matches (often after 6 or 11 years).",
     "Leap year: the same calendar comes after <b>28 years</b> (within one century). 2024 → 2052."])}

<h2>6. Type 5 — Days inside a month</h2>
{CAL_EN}
{ul(["Dates 7 apart fall on the same day: if the 5th is Thursday, so are the 12th, 19th and 26th.",
     "A 31-day month has 5 of the first three weekdays; a 30-day month 5 of the first two; a 29-day February 5 of the first one.",
     "Working days: total days − Sundays − other holidays (second Saturday, etc.)."])}
{box("ex","From the figure","Sundays: 3, 10, 17, 24, 31 (5 days). Second Saturday: 9. Working days = 31 − 6 = <b>25</b>.")}

<h2>7. Type 6 — Angle between the hands</h2>
{CLK1_EN}
{ul(["<b>Angle = |30H − 5.5M|</b> (H = hour, M = minutes). If it is more than 180°, take 360° − angle for the smaller angle.",
     "The minute hand moves 6° per minute; the hour hand 0.5° per minute; the gain is 5.5° per minute.",
     "Hands together: M = 60H/11 minutes past H. Opposite (180°): solve |30H − 5.5M| = 180.",
     "In 12 hours the hands are together 11 times, opposite 11 times and at right angles 22 times (in 24 hours: 22, 22, 44)."])}
{box("trick","Quick check","At 3:00 the angle is 90°. At 3:40: |90 − 220| = <b>130°</b>.")}

<h2>8. Type 7 — Clock in a mirror, faulty clocks and time zones</h2>
{ul(["<b>Mirror (vertical mirror)</b>: actual time = 11:60 − shown time. 3:40 in a mirror reads as 8:20. If the shown time is after 11:60, use 23:60.",
     "<b>Water image</b> of a clock: 18:30 − shown time (use 17:90 when needed).",
     "<b>Gaining/losing clock</b>: find how much it gains per hour and scale the elapsed time.",
     "<b>Time zones</b>: work in one city's time. Leave A at 9:00 (A time), fly 8 hours → 17:00 A time; if B is 3 hours behind A, that is 14:00 in B."])}

<h2>9. Type 8 — Clock and direction</h2>
{CLK2_EN}
{ul(["Fix where 12 points (North here). Each hour mark is 30°; East = 3, South = 6, West = 9.",
     "Find the hand's angle from 12 (hour hand at 4:30 = 4.5 × 30 = 135°) and read the direction: 45° NE, 135° SE, 225° SW, 315° NW."])}

<h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["1900 taken as a leap year", "Century years need ÷ 400"],
  ["Leap day counted wrongly", "Check whether 29 Feb lies between the two dates"],
  ["Angle above 180°", "Smaller angle = 360° − angle"],
  ["Mirror time", "11:60 − time, not 12:00 − time"],
  ["Counting the start day", "'After n days' does not count today"]])}

<h2>Solved examples</h2>
<div class="keep">{box("key","Example 1 — Day after n days","Today is Saturday. What day will it be after 45 days?")}
<p>45 = 6 × 7 + 3 → Saturday + 3 = <b>Tuesday</b>.</p></div>
<div class="keep">{box("key","Example 2 — Year before","16 May 2025 is a Friday. What day was 16 May 2024?")}
<p>No 29 February between 16 May 2024 and 16 May 2025 → 1 odd day back → <b>Thursday</b>.</p></div>
<div class="keep">{box("key","Example 3 — Any date","On which day did 15 August 1947 fall?")}
<p>1600 years → 0, 300 years → 1, 46 years → 11 × 2 + 35 = 57 → 1. 1947: Jan 3 + Feb 0 + Mar 3 + Apr 2 + May 3 + Jun 2 + Jul 3 + Aug 15 (1) = 17 → 3. Total 0 + 1 + 1 + 3 = 5 → <b>Friday</b>.</p></div>
<div class="keep">{box("key","Example 4 — Same calendar","Which year will have the same calendar as 2026?")}
<p>Odd days: 2026 (1), 2027 (1), 2028 (2), 2029 (1), 2030 (1), 2031 (1) → total 7. So 2037 starts on the same day and is also a normal year → <b>2037</b>.</p></div>
<div class="keep">{box("key","Example 5 — Working days","A 31-day month begins on a Friday. All Sundays and the second Saturday are holidays. How many working days are there?")}
<p>Sundays 3, 10, 17, 24, 31 and Saturday 9 → 6 holidays. 31 − 6 = <b>25</b>.</p></div>
<div class="keep">{box("key","Example 6 — Angle","Find the smaller angle between the hands at 8:18.")}
<p>|30 × 8 − 5.5 × 18| = |240 − 99| = <b>141°</b>.</p></div>
<div class="keep">{box("key","Example 7 — Hands together","At what time between 4 and 5 o'clock are the hands together?")}
<p>M = 60 × 4 / 11 = 240/11 = <b>21 9/11 minutes past 4</b>.</p></div>
<div class="keep">{box("key","Example 8 — Clock and direction","A clock is placed so that at 12:00 the minute hand points North. Where does the hour hand point at 4:30?")}
<p>4.5 × 30 = 135° clockwise from North → <b>South-East</b>.</p></div>

<h2 class="pb">Practice questions</h2>
{practice([
 "Today is Tuesday. What day was it 30 days ago?",
 "If 10 June 2031 is a Tuesday, what day will 10 June 2034 be?",
 "How many leap years are there from 2001 to 2100?",
 "Find the angle between the hands at 3:40.",
 "A clock shows 9:25 in a mirror. What is the actual time?",
 "The 5th of a month is a Thursday. What day is three days after the 20th?",
 "Which year will have the same calendar as 2024?",
 "At what time between 7 and 8 o'clock are the hands exactly opposite?",
 "February 2024 began on a Thursday. How many Thursdays did it have?",
 "A plane leaves city A at 9:00 a.m. (A time) and flies 8 hours to city B, which is 3 hours behind A. What is the local time in B when it lands?"],
 "Answers:", ["Sunday", "Saturday (+2 +1 +1)", "24", "130°", "2:35", "Monday (23rd)", "2052", "5 5/11 minutes past 7", "5", "2:00 p.m."])}

<h2>Time strategy</h2>
{ul(["Day questions: always reduce to n mod 7 first — 30 seconds.",
     "Year questions: count leap days carefully, year by year; don't use shortcuts across century years.",
     "Clock angle: one formula, |30H − 5.5M| — 20 seconds."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL / CHSL:</b> एक Tier 1 शिफ्ट में लगभग 1 प्रश्न — सप्ताह का दिन, दूसरे वर्ष में वही तारीख, सुइयों के बीच कोण, या दर्पण में घड़ी। "
 "<b>UP पुलिस कांस्टेबल:</b> 21 पेपर (2018–2026) में 30 प्रश्न, लगभग <b>हर पेपर में 1–2</b>। "
 "<b>UP पुलिस SI:</b> 27 पेपर (2021 और 2026) में 26 प्रश्न, लगभग <b>हर पेपर में 1</b> — n दिन बाद का दिन, दूसरे वर्ष में वही तारीख, समान कैलेंडर वर्ष, घड़ी का कोण और घड़ी से दिशा। "
 "लक्ष्य समय: <b>हर प्रश्न 30–45 सेकंड</b>।")}

<h2>1. विषम दिन — मूल विचार</h2>
{ul(["पूरे सप्ताहों के बाद बचे दिन <b>विषम दिन</b> हैं: 45 दिन = 6 सप्ताह + 3 → 3 विषम दिन।",
     "<b>n दिन बाद का दिन</b> = आज + (n ÷ 7 का शेष)। <b>n दिन पहले का दिन</b> = आज − (n ÷ 7 का शेष)।",
     "सामान्य वर्ष = 365 दिन = 1 विषम दिन। लीप वर्ष = 366 दिन = 2 विषम दिन।",
     "दिनों के अंक: रवि = 0, सोम = 1, मंगल = 2, बुध = 3, गुरु = 4, शुक्र = 5, शनि = 6।"])}
{ODD_HI}
{box("trick","त्वरित जाँच","आज शनिवार है। 45 दिन बाद → 45 = 42 + 3 → शनिवार + 3 = <b>मंगलवार</b>।")}

<h2>2. प्रकार 1 — लीप वर्ष</h2>
{ul(["4 से विभाज्य वर्ष लीप वर्ष है — शताब्दी वर्षों को <b>छोड़कर</b>।",
     "शताब्दी वर्ष (1900, 2100) तभी लीप है जब वह <b>400</b> से विभाज्य हो: 1600 और 2000 लीप हैं; 1700, 1800, 1900, 2100 नहीं।",
     "2001 से 2100 तक 24 लीप वर्ष हैं (2100 लीप नहीं)।"])}

<h2>3. प्रकार 2 — दूसरे वर्ष में वही तारीख</h2>
{ul(["एक वर्ष आगे: +1 दिन, या +2 दिन यदि बीच में <b>29 फ़रवरी</b> पड़े।",
     "एक वर्ष पीछे: −1 दिन, या −2 यदि बीच में 29 फ़रवरी पड़े।",
     "उदाहरण: 16 मई 2025 शुक्रवार है → 16 मई 2024 गुरुवार था (29 फ़रवरी 2024, 16 मई 2024 से पहले है, इसलिए बीच में नहीं)।",
     "कई वर्षों के लिए विषम दिन वर्ष-दर-वर्ष जोड़िए।"])}
{box("trap","जाल","जनवरी और फ़रवरी की तारीखों में <b>उसी</b> वर्ष का लीप दिन अभी पार नहीं हुआ होता। 10 जन 2024 → 10 जन 2025 में 29 फ़र 2024 पार होता है (+2); 10 मार्च 2024 → 10 मार्च 2025 में नहीं (+1)।")}

<h2>4. प्रकार 3 — किसी भी तारीख का दिन</h2>
{table(["वर्ष", "विषम दिन"], [["100", "5"], ["200", "3"], ["300", "1"], ["400", "0"], ["सामान्य वर्ष", "1"], ["लीप वर्ष", "2"]])}
{steps(["तारीख से पहले के पूरे वर्ष लीजिए: सैकड़ों और बाकी में बाँटिए (1946 = 1600 + 300 + 46)।",
        "46 वर्षों के विषम दिन: 11 लीप × 2 + 35 सामान्य × 1 = 57 → 57 ÷ 7 का शेष = 1।",
        "दिए गए वर्ष में तारीख तक के महीनों के विषम दिन जोड़िए।",
        "कुल ÷ 7 का शेष → 0 = रविवार, 1 = सोमवार … 6 = शनिवार।"])}

<h2>5. प्रकार 4 — समान कैलेंडर वर्ष</h2>
{ul(["दो वर्षों का कैलेंडर समान होता है यदि दोनों एक ही दिन से शुरू हों <b>और</b> दोनों लीप हों या दोनों सामान्य।",
     "सामान्य वर्ष: विषम दिन वर्ष-दर-वर्ष जोड़िए जब तक योग 7 का गुणज न हो; अगला उसी प्रकार का वर्ष मेल खाता है (अक्सर 6 या 11 वर्ष बाद)।",
     "लीप वर्ष: समान कैलेंडर <b>28 वर्ष</b> बाद आता है (एक ही शताब्दी में)। 2024 → 2052।"])}

<h2>6. प्रकार 5 — एक माह के अंदर के दिन</h2>
{CAL_HI}
{ul(["7 के अंतर वाली तारीखें एक ही दिन पड़ती हैं: 5 तारीख गुरुवार हो तो 12, 19 और 26 भी गुरुवार।",
     "31 दिन के माह में पहले तीन दिन (सप्ताह के) 5-5 बार आते हैं; 30 दिन के माह में पहले दो; 29 दिन की फ़रवरी में पहला एक।",
     "कार्यदिवस: कुल दिन − रविवार − अन्य छुट्टियाँ (दूसरा शनिवार आदि)।"])}
{box("ex","चित्र से","रविवार: 3, 10, 17, 24, 31 (5 दिन)। दूसरा शनिवार: 9। कार्यदिवस = 31 − 6 = <b>25</b>।")}

<h2>7. प्रकार 6 — सुइयों के बीच कोण</h2>
{CLK1_HI}
{ul(["<b>कोण = |30H − 5.5M|</b> (H = घंटा, M = मिनट)। 180° से अधिक आए तो छोटे कोण के लिए 360° − कोण लीजिए।",
     "मिनट की सुई 6° प्रति मिनट; घंटे की सुई 0.5° प्रति मिनट; अंतर 5.5° प्रति मिनट।",
     "सुइयाँ साथ: H बजकर 60H/11 मिनट। विपरीत (180°): |30H − 5.5M| = 180 हल कीजिए।",
     "12 घंटों में सुइयाँ 11 बार साथ, 11 बार विपरीत और 22 बार समकोण पर होती हैं (24 घंटे में: 22, 22, 44)।"])}
{box("trick","त्वरित जाँच","3:00 पर कोण 90° है। 3:40 पर: |90 − 220| = <b>130°</b>।")}

<h2>8. प्रकार 7 — दर्पण में घड़ी, खराब घड़ी और समय क्षेत्र</h2>
{ul(["<b>दर्पण (खड़ा दर्पण)</b>: असली समय = 11:60 − दिखा समय। दर्पण में 3:40 का प्रतिबिंब 8:20 दिखता है। दिखा समय 11:60 से अधिक हो तो 23:60 लीजिए।",
     "घड़ी का <b>जल प्रतिबिंब</b>: 18:30 − दिखा समय (ज़रूरत हो तो 17:90 लीजिए)।",
     "<b>तेज़/सुस्त घड़ी</b>: प्रति घंटा कितनी तेज़ है निकालिए और बीते समय को उसी अनुपात में बदलिए।",
     "<b>समय क्षेत्र</b>: एक ही शहर के समय में गणना कीजिए। A से 9:00 (A का समय) पर चले, 8 घंटे उड़े → A के समय 17:00; यदि B, A से 3 घंटे पीछे है तो B में 14:00।"])}

<h2>9. प्रकार 8 — घड़ी और दिशा</h2>
{CLK2_HI}
{ul(["तय कीजिए 12 किस दिशा में है (यहाँ उत्तर)। हर घंटे का निशान 30° है; पूर्व = 3, दक्षिण = 6, पश्चिम = 9।",
     "12 से सुई का कोण निकालिए (4:30 पर घंटे की सुई = 4.5 × 30 = 135°) और दिशा पढ़िए: 45° उत्तर-पूर्व, 135° दक्षिण-पूर्व, 225° दक्षिण-पश्चिम, 315° उत्तर-पश्चिम।"])}

<h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["1900 को लीप वर्ष मानना", "शताब्दी वर्ष को ÷ 400 चाहिए"],
  ["लीप दिन गलत गिनना", "देखिए 29 फ़रवरी दोनों तारीखों के बीच है या नहीं"],
  ["180° से बड़ा कोण", "छोटा कोण = 360° − कोण"],
  ["दर्पण का समय", "11:60 − समय, न कि 12:00 − समय"],
  ["शुरुआती दिन गिन लेना", "'n दिन बाद' में आज नहीं गिना जाता"]])}

<h2>हल उदाहरण</h2>
<div class="keep">{box("key","उदाहरण 1 — n दिन बाद","आज शनिवार है। 45 दिन बाद कौन-सा दिन होगा?")}
<p>45 = 6 × 7 + 3 → शनिवार + 3 = <b>मंगलवार</b>।</p></div>
<div class="keep">{box("key","उदाहरण 2 — पिछला वर्ष","16 मई 2025 शुक्रवार है। 16 मई 2024 को कौन-सा दिन था?")}
<p>16 मई 2024 और 16 मई 2025 के बीच 29 फ़रवरी नहीं → 1 विषम दिन पीछे → <b>गुरुवार</b>।</p></div>
<div class="keep">{box("key","उदाहरण 3 — कोई भी तारीख","15 अगस्त 1947 को कौन-सा दिन था?")}
<p>1600 वर्ष → 0, 300 वर्ष → 1, 46 वर्ष → 11 × 2 + 35 = 57 → 1। 1947: जन 3 + फ़र 0 + मार्च 3 + अप्रै 2 + मई 3 + जून 2 + जुला 3 + अग 15 (1) = 17 → 3। कुल 0 + 1 + 1 + 3 = 5 → <b>शुक्रवार</b>।</p></div>
<div class="keep">{box("key","उदाहरण 4 — समान कैलेंडर","किस वर्ष का कैलेंडर 2026 जैसा होगा?")}
<p>विषम दिन: 2026 (1), 2027 (1), 2028 (2), 2029 (1), 2030 (1), 2031 (1) → योग 7। इसलिए 2037 उसी दिन से शुरू होता है और सामान्य वर्ष भी है → <b>2037</b>।</p></div>
<div class="keep">{box("key","उदाहरण 5 — कार्यदिवस","31 दिन का एक माह शुक्रवार से शुरू होता है। सभी रविवार और दूसरा शनिवार छुट्टी हैं। कितने कार्यदिवस हैं?")}
<p>रविवार 3, 10, 17, 24, 31 और शनिवार 9 → 6 छुट्टियाँ। 31 − 6 = <b>25</b>।</p></div>
<div class="keep">{box("key","उदाहरण 6 — कोण","8:18 पर सुइयों के बीच छोटा कोण ज्ञात कीजिए।")}
<p>|30 × 8 − 5.5 × 18| = |240 − 99| = <b>141°</b>।</p></div>
<div class="keep">{box("key","उदाहरण 7 — सुइयाँ साथ","4 और 5 बजे के बीच किस समय सुइयाँ साथ होंगी?")}
<p>M = 60 × 4 / 11 = 240/11 = <b>4 बजकर 21 9/11 मिनट</b>।</p></div>
<div class="keep">{box("key","उदाहरण 8 — घड़ी और दिशा","एक घड़ी ऐसे रखी है कि 12:00 बजे मिनट की सुई उत्तर की ओर है। 4:30 बजे घंटे की सुई किस दिशा में होगी?")}
<p>4.5 × 30 = उत्तर से 135° दक्षिणावर्त → <b>दक्षिण-पूर्व</b>।</p></div>

<h2 class="pb">अभ्यास प्रश्न</h2>
{practice([
 "आज मंगलवार है। 30 दिन पहले कौन-सा दिन था?",
 "यदि 10 जून 2031 मंगलवार है, तो 10 जून 2034 को कौन-सा दिन होगा?",
 "2001 से 2100 तक कितने लीप वर्ष हैं?",
 "3:40 पर सुइयों के बीच कोण ज्ञात कीजिए।",
 "दर्पण में घड़ी 9:25 दिखाती है। असली समय क्या है?",
 "किसी माह की 5 तारीख गुरुवार है। 20 तारीख के तीन दिन बाद कौन-सा दिन होगा?",
 "किस वर्ष का कैलेंडर 2024 जैसा होगा?",
 "7 और 8 बजे के बीच किस समय सुइयाँ ठीक विपरीत होंगी?",
 "फ़रवरी 2024 गुरुवार से शुरू हुई। उसमें कितने गुरुवार थे?",
 "एक विमान शहर A से सुबह 9:00 (A का समय) चलकर 8 घंटे में शहर B पहुँचता है, जो A से 3 घंटे पीछे है। उतरते समय B का स्थानीय समय क्या है?"],
 "उत्तर:", ["रविवार", "शनिवार (+2 +1 +1)", "24", "130°", "2:35", "सोमवार (23 तारीख)", "2052", "7 बजकर 5 5/11 मिनट", "5", "दोपहर 2:00"])}

<h2>समय रणनीति</h2>
{ul(["दिन वाले प्रश्न: पहले हमेशा n ÷ 7 का शेष निकालिए — 30 सेकंड।",
     "वर्ष वाले प्रश्न: लीप दिन वर्ष-दर-वर्ष सावधानी से गिनिए; शताब्दी वर्षों के पार शॉर्टकट मत लगाइए।",
     "घड़ी का कोण: एक ही सूत्र, |30H − 5.5M| — 20 सेकंड।"])}
"""

CHAPTER = {
  "slug": "calendar-clock", "subject": "reasoning",
  "title": {"en": "Calendar and Clock — Tricky Notes", "hi": "कैलेंडर और घड़ी — ट्रिकी नोट्स"},
  "sub": {"en": "Odd days, leap years, same date in another year, any date's day, same calendar, clock angles, mirror clocks, time zones and clock directions — rules, traps, solved examples and practice",
          "hi": "विषम दिन, लीप वर्ष, दूसरे वर्ष में वही तारीख, किसी भी तारीख का दिन, समान कैलेंडर, घड़ी के कोण, दर्पण में घड़ी, समय क्षेत्र और घड़ी से दिशा — नियम, जाल, हल उदाहरण और अभ्यास"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-calendar-clock-questions.html",
  "notes": "calendar-clock-notes.html", "hub": {"section": "reasoning", "name": "Calendar & Clock", "icon": "📅"},
  "caption": {
    "en": ["Day after n days = today + (n mod 7)",
           "Next year same date: +1, or +2 if 29 Feb is crossed",
           "Clock angle = |30H − 5.5M|",
           "Mirror clock: 11:60 − shown time"],
    "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Today is Saturday. What day will it be after 41 days?", "hi": "आज शनिवार है। 41 दिन बाद कौन-सा दिन होगा?"},
     "o": ["Thursday", "Friday", "Sunday", "Tuesday"], "a": 1, "e": "41 = 35 + 6 → Saturday + 6 = Friday."},
    {"q": {"en": "What is the angle between the hands at 3 o'clock?", "hi": "3 बजे सुइयों के बीच कितना कोण होता है?"},
     "o": ["30°", "60°", "90°", "120°"], "a": 2, "e": "|30 × 3 − 5.5 × 0| = 90°."},
    {"q": {"en": "Which of these is NOT a leap year?", "hi": "इनमें से कौन-सा लीप वर्ष नहीं है?"},
     "o": ["1600", "2000", "2024", "1900"], "a": 3, "e": "A century year must be divisible by 400. 1900 is not."}],
}
