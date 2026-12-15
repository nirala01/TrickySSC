from lib import *

EN = f"""
{box("key","Where it comes in CGL","Error spotting is asked in almost every English section — usually 2–3 questions in Tier 1 and more in Tier 2. Most errors come from <b>8 rule groups</b>. Learn these and you can spot the error in 20–30 seconds.")}

<h2>The 4-step scan</h2>
{steps(["Find the <b>subject</b> and the <b>verb</b> of each part — check they agree.",
        "Check the <b>tense</b> against time words (yesterday, since, by next year).",
        "Check <b>pronouns, articles and prepositions</b> — the small words.",
        "Only then check vocabulary and style. If nothing is wrong, mark 'No error'."])}

<h2>Rule 1 — Subject–verb agreement</h2>
{table(["Rule", "Correct sentence"], [
  ["<b>Each / every / either / neither / everyone</b> → singular verb", "Each of the boys <b>has</b> a pen."],
  ["<b>One of the</b> + plural noun → singular verb", "One of my friends <b>is</b> a doctor."],
  ["<b>Either…or / Neither…nor</b> → verb agrees with the <b>nearer</b> subject", "Neither the teacher nor the students <b>were</b> present."],
  ["<b>as well as / along with / together with / with</b> → verb agrees with the <b>first</b> subject", "The captain, along with his players, <b>was</b> praised."],
  ["<b>A number of</b> → plural; <b>The number of</b> → singular", "A number of books <b>are</b> missing. The number of books <b>is</b> small."],
  ["Two subjects joined by <b>and</b> for <b>one</b> person/thing → singular", "The secretary and treasurer <b>has</b> resigned. (one person)"],
  ["Amounts of time, money, distance as one unit → singular", "Ten kilometres <b>is</b> a long walk."]])}

<h2>Rule 2 — Nouns that never take 's'</h2>
<p><b>information, advice, furniture, luggage, baggage, equipment, scenery, machinery, poetry, news</b> — always singular, no 'a/an', no plural 's'.</p>
{box("trap","Trap","✗ She gave me many <i>advices</i>. ✓ She gave me <b>a lot of advice</b> / <b>a piece of advice</b>.<br>✗ The <i>sceneries</i> of Kashmir are lovely. ✓ The <b>scenery</b> of Kashmir <b>is</b> lovely.")}
<p>Always plural: <b>cattle, police, people, clergy</b> → 'The police <b>are</b> coming.'</p>

<h2>Rule 3 — Tense</h2>
{ul(["<b>No sooner … than</b> / <b>Hardly / Scarcely … when</b>: 'No sooner <b>had</b> I reached <b>than</b> it started raining.'",
     "<b>Since</b> (point of time) and <b>for</b> (period) take the perfect tense: 'I <b>have been living</b> here <b>since</b> 2015.'",
     "No 'will/shall' in an 'if/when/unless' time clause: ✗ If it <i>will rain</i>… ✓ If it <b>rains</b>, we will stay home.",
     "Unreal wish or condition: 'If I <b>were</b> you…', 'I wish I <b>were</b> rich.'",
     "<b>It is time / It is high time</b> + past tense: 'It is high time we <b>left</b>.'"])}

<h2>Rule 4 — Pronouns</h2>
{ul(["After prepositions use the object form: 'between you and <b>me</b>' (not I).",
     "<b>each other</b> for two, <b>one another</b> for more than two.",
     "<b>One</b> must be followed by <b>one's</b>: 'One should do <b>one's</b> duty.'",
     "Order of pronouns: second, third, first person (2-3-1) — '<b>You, he and I</b>'. For a fault, 1-2-3: '<b>I, you and he</b> are to blame.'",
     "Comparison: 'He is taller than <b>I</b> (am).'"])}

<h2>Rule 5 — Articles (go by sound, not spelling)</h2>
{table(["Use 'an'", "Use 'a'"], [
  ["an <b>hour</b>, an <b>honest</b> man, an <b>heir</b>", "a <b>university</b>, a <b>European</b>, a <b>one</b>-rupee coin"],
  ["an <b>MBA</b>, an <b>SP</b>, an <b>FIR</b> (letter sound 'em', 'es', 'ef')", "a <b>useful</b> book, a <b>uniform</b>"]])}
{ul(["<b>The</b> before rivers, oceans, mountain ranges, holy books, unique things: the Ganga, the Himalayas, the Gita, the sun.",
     "No article before names of languages and meals in general: 'He speaks <b>Hindi</b>.' 'We had <b>lunch</b>.'"])}

<h2>Rule 6 — Prepositions and extra words</h2>
{table(["Wrong", "Right"], [
  ["discuss <i>about</i> the plan", "<b>discuss</b> the plan"],
  ["return <i>back</i> / repeat <i>again</i> / revert <i>back</i>", "<b>return / repeat / revert</b>"],
  ["comprises <i>of</i> five rooms", "<b>comprises</b> five rooms / <b>consists of</b> five rooms"],
  ["senior <i>than</i> / prefer tea <i>than</i> coffee", "senior <b>to</b> / prefer tea <b>to</b> coffee"],
  ["The reason is <i>because</i>…", "The reason is <b>that</b>…"],
  ["Unless you do <i>not</i> work hard…", "<b>Unless</b> you work hard… (unless = if not)"],
  ["Lest he <i>may</i> fall / lest he <i>will</i> fall", "<b>Lest</b> he <b>should</b> fall"]])}

<h2>Rule 7 — Adjectives and comparison</h2>
{ul(["No double comparative: ✗ <i>more better</i> ✓ <b>better</b>.",
     "<b>superior, inferior, senior, junior, prior, prefer</b> take <b>to</b>, not 'than'.",
     "<b>elder/eldest</b> for family members; <b>older/oldest</b> for age in general. 'Elder' is never followed by 'than'.",
     "<b>Few</b> (countable) / <b>little</b> (uncountable); <b>fewer</b> mistakes, <b>less</b> water.",
     "Compare like with like: ✗ The climate of Shimla is better than Delhi. ✓ …than <b>that of</b> Delhi."])}

<h2>Rule 8 — Verb forms after certain words</h2>
{ul(["<b>let, make, see, hear, watch, help</b> + bare infinitive: 'Let him <b>go</b>' (not 'to go').",
     "<b>look forward to / object to / used to (habit) / with a view to</b> + <b>-ing</b>: 'I look forward to <b>meeting</b> you.'",
     "<b>Would rather / had better</b> + base verb: 'You had better <b>leave</b> now.'"])}

<h2>Solved examples</h2>
{box("ex","Example 1","(a) Neither the manager / (b) nor his assistants / (c) was present / (d) at the meeting.<br><b>Error: (c)</b>. With 'neither…nor', the verb follows the nearer subject 'assistants' → <b>were</b> present.")}
{box("ex","Example 2","(a) She gave me / (b) some valuable informations / (c) about the course / (d) No error.<br><b>Error: (b)</b>. 'Information' is uncountable → <b>some valuable information</b>.")}
{box("ex","Example 3","(a) No sooner did the bell ring / (b) when the students / (c) rushed out / (d) No error.<br><b>Error: (b)</b>. 'No sooner' pairs with <b>than</b>, not 'when'.")}
{box("ex","Example 4","(a) He is / (b) an university / (c) professor / (d) No error.<br><b>Error: (b)</b>. 'University' starts with a 'yu' sound → <b>a university</b>.")}
{box("ex","Example 5","(a) Let us discuss / (b) about this matter / (c) in the next meeting / (d) No error.<br><b>Error: (b)</b>. 'Discuss' takes no preposition → <b>discuss this matter</b>.")}

<h2>Practice questions</h2>
{practice([
 "(a) One of the students / (b) have not / (c) submitted the assignment / (d) No error.",
 "(a) The furnitures / (b) in this room / (c) are very old / (d) No error.",
 "(a) If it will rain tomorrow, / (b) the match / (c) will be cancelled / (d) No error.",
 "(a) He is senior / (b) than me / (c) by two years / (d) No error.",
 "(a) The teacher, along with / (b) the students, / (c) were going on a trip / (d) No error.",
 "(a) It is high time / (b) we start / (c) preparing for the exam / (d) No error."],
 "Answers:", ["(b) has not", "(a) The furniture… is", "(a) If it rains", "(b) senior to me", "(c) was going", "(b) we started"])}

{box("trick","Last-minute checklist","Subject–verb agreement · uncountable nouns · since/for · if-clause without 'will' · between you and <b>me</b> · a/an by sound · no 'about' after discuss · 'to' after senior/superior/prefer.")}
"""

HI = f"""
{box("key","CGL में कहाँ आता है","त्रुटि पहचान लगभग हर अंग्रेज़ी खंड में पूछी जाती है — आमतौर पर Tier 1 में 2–3 प्रश्न और Tier 2 में अधिक। ज़्यादातर त्रुटियाँ <b>8 नियम-समूहों</b> से आती हैं। इन्हें सीख लें तो 20–30 सेकंड में त्रुटि पकड़ सकते हैं।")}

<h2>4-चरण जाँच</h2>
{steps(["हर भाग का <b>कर्ता (subject)</b> और <b>क्रिया (verb)</b> ढूँढिए — क्या दोनों मेल खाते हैं?",
        "समय-सूचक शब्दों (yesterday, since, by next year) से <b>काल (tense)</b> जाँचिए।",
        "<b>सर्वनाम, आर्टिकल और प्रीपोज़िशन</b> — छोटे शब्द जाँचिए।",
        "उसके बाद शब्दावली और शैली। कुछ गलत न हो तो 'No error' चुनिए।"])}

<h2>नियम 1 — कर्ता और क्रिया का मेल</h2>
{table(["नियम", "सही वाक्य"], [
  ["<b>Each / every / either / neither / everyone</b> → एकवचन क्रिया", "Each of the boys <b>has</b> a pen."],
  ["<b>One of the</b> + बहुवचन संज्ञा → एकवचन क्रिया", "One of my friends <b>is</b> a doctor."],
  ["<b>Either…or / Neither…nor</b> → क्रिया <b>पास वाले</b> कर्ता के अनुसार", "Neither the teacher nor the students <b>were</b> present."],
  ["<b>as well as / along with / together with / with</b> → क्रिया <b>पहले</b> कर्ता के अनुसार", "The captain, along with his players, <b>was</b> praised."],
  ["<b>A number of</b> → बहुवचन; <b>The number of</b> → एकवचन", "A number of books <b>are</b> missing. The number of books <b>is</b> small."],
  ["<b>and</b> से जुड़े दो शब्द <b>एक ही</b> व्यक्ति/वस्तु के लिए → एकवचन", "The secretary and treasurer <b>has</b> resigned. (एक व्यक्ति)"],
  ["समय, पैसा, दूरी एक इकाई के रूप में → एकवचन", "Ten kilometres <b>is</b> a long walk."]])}

<h2>नियम 2 — ऐसी संज्ञाएँ जिनमें 's' नहीं लगता</h2>
<p><b>information, advice, furniture, luggage, baggage, equipment, scenery, machinery, poetry, news</b> — हमेशा एकवचन, न 'a/an', न बहुवचन 's'।</p>
{box("trap","जाल","✗ She gave me many <i>advices</i>. ✓ She gave me <b>a lot of advice</b> / <b>a piece of advice</b>.<br>✗ The <i>sceneries</i> of Kashmir are lovely. ✓ The <b>scenery</b> of Kashmir <b>is</b> lovely.")}
<p>हमेशा बहुवचन: <b>cattle, police, people, clergy</b> → 'The police <b>are</b> coming.'</p>

<h2>नियम 3 — काल (Tense)</h2>
{ul(["<b>No sooner … than</b> / <b>Hardly / Scarcely … when</b>: 'No sooner <b>had</b> I reached <b>than</b> it started raining.'",
     "<b>Since</b> (समय-बिंदु) और <b>for</b> (अवधि) के साथ perfect tense: 'I <b>have been living</b> here <b>since</b> 2015.'",
     "'if/when/unless' वाले उपवाक्य में 'will/shall' नहीं: ✗ If it <i>will rain</i>… ✓ If it <b>rains</b>, we will stay home.",
     "काल्पनिक इच्छा या शर्त: 'If I <b>were</b> you…', 'I wish I <b>were</b> rich.'",
     "<b>It is time / It is high time</b> + past tense: 'It is high time we <b>left</b>.'"])}

<h2>नियम 4 — सर्वनाम (Pronoun)</h2>
{ul(["प्रीपोज़िशन के बाद object रूप: 'between you and <b>me</b>' (I नहीं)।",
     "दो के लिए <b>each other</b>, दो से अधिक के लिए <b>one another</b>।",
     "<b>One</b> के बाद <b>one's</b>: 'One should do <b>one's</b> duty.'",
     "सर्वनामों का क्रम: द्वितीय, तृतीय, प्रथम पुरुष (2-3-1) — '<b>You, he and I</b>'। गलती स्वीकारने पर 1-2-3: '<b>I, you and he</b> are to blame.'",
     "तुलना: 'He is taller than <b>I</b> (am).'"])}

<h2>नियम 5 — आर्टिकल (वर्तनी नहीं, ध्वनि देखिए)</h2>
{table(["'an' लगेगा", "'a' लगेगा"], [
  ["an <b>hour</b>, an <b>honest</b> man, an <b>heir</b>", "a <b>university</b>, a <b>European</b>, a <b>one</b>-rupee coin"],
  ["an <b>MBA</b>, an <b>SP</b>, an <b>FIR</b> (अक्षर की ध्वनि 'एम', 'एस', 'एफ़')", "a <b>useful</b> book, a <b>uniform</b>"]])}
{ul(["नदियों, महासागरों, पर्वत श्रेणियों, धार्मिक ग्रंथों, अनोखी चीज़ों से पहले <b>the</b>: the Ganga, the Himalayas, the Gita, the sun।",
     "भाषाओं और सामान्य भोजन के नाम से पहले आर्टिकल नहीं: 'He speaks <b>Hindi</b>.' 'We had <b>lunch</b>.'"])}

<h2>नियम 6 — प्रीपोज़िशन और फालतू शब्द</h2>
{table(["गलत", "सही"], [
  ["discuss <i>about</i> the plan", "<b>discuss</b> the plan"],
  ["return <i>back</i> / repeat <i>again</i> / revert <i>back</i>", "<b>return / repeat / revert</b>"],
  ["comprises <i>of</i> five rooms", "<b>comprises</b> five rooms / <b>consists of</b> five rooms"],
  ["senior <i>than</i> / prefer tea <i>than</i> coffee", "senior <b>to</b> / prefer tea <b>to</b> coffee"],
  ["The reason is <i>because</i>…", "The reason is <b>that</b>…"],
  ["Unless you do <i>not</i> work hard…", "<b>Unless</b> you work hard… (unless = if not)"],
  ["Lest he <i>may</i> fall / lest he <i>will</i> fall", "<b>Lest</b> he <b>should</b> fall"]])}

<h2>नियम 7 — विशेषण और तुलना</h2>
{ul(["दोहरी तुलना नहीं: ✗ <i>more better</i> ✓ <b>better</b>।",
     "<b>superior, inferior, senior, junior, prior, prefer</b> के बाद <b>to</b>, 'than' नहीं।",
     "परिवार के सदस्यों के लिए <b>elder/eldest</b>; सामान्य आयु के लिए <b>older/oldest</b>। 'Elder' के बाद 'than' कभी नहीं।",
     "<b>Few</b> (गिनने योग्य) / <b>little</b> (न गिनने योग्य); <b>fewer</b> mistakes, <b>less</b> water।",
     "समान की तुलना समान से: ✗ The climate of Shimla is better than Delhi. ✓ …than <b>that of</b> Delhi."])}

<h2>नियम 8 — कुछ शब्दों के बाद क्रिया का रूप</h2>
{ul(["<b>let, make, see, hear, watch, help</b> + bare infinitive: 'Let him <b>go</b>' ('to go' नहीं)।",
     "<b>look forward to / object to / used to (आदत) / with a view to</b> + <b>-ing</b>: 'I look forward to <b>meeting</b> you.'",
     "<b>Would rather / had better</b> + मूल क्रिया: 'You had better <b>leave</b> now.'"])}

<h2>हल उदाहरण</h2>
{box("ex","उदाहरण 1","(a) Neither the manager / (b) nor his assistants / (c) was present / (d) at the meeting.<br><b>त्रुटि: (c)</b>। 'neither…nor' में क्रिया पास वाले कर्ता 'assistants' के अनुसार → <b>were</b> present।")}
{box("ex","उदाहरण 2","(a) She gave me / (b) some valuable informations / (c) about the course / (d) No error.<br><b>त्रुटि: (b)</b>। 'Information' अगणनीय है → <b>some valuable information</b>।")}
{box("ex","उदाहरण 3","(a) No sooner did the bell ring / (b) when the students / (c) rushed out / (d) No error.<br><b>त्रुटि: (b)</b>। 'No sooner' के साथ <b>than</b> आता है, 'when' नहीं।")}
{box("ex","उदाहरण 4","(a) He is / (b) an university / (c) professor / (d) No error.<br><b>त्रुटि: (b)</b>। 'University' की शुरुआत 'यू' ध्वनि से → <b>a university</b>।")}
{box("ex","उदाहरण 5","(a) Let us discuss / (b) about this matter / (c) in the next meeting / (d) No error.<br><b>त्रुटि: (b)</b>। 'Discuss' के बाद प्रीपोज़िशन नहीं → <b>discuss this matter</b>।")}

<h2>अभ्यास प्रश्न</h2>
{practice([
 "(a) One of the students / (b) have not / (c) submitted the assignment / (d) No error.",
 "(a) The furnitures / (b) in this room / (c) are very old / (d) No error.",
 "(a) If it will rain tomorrow, / (b) the match / (c) will be cancelled / (d) No error.",
 "(a) He is senior / (b) than me / (c) by two years / (d) No error.",
 "(a) The teacher, along with / (b) the students, / (c) were going on a trip / (d) No error.",
 "(a) It is high time / (b) we start / (c) preparing for the exam / (d) No error."],
 "उत्तर:", ["(b) has not", "(a) The furniture… is", "(a) If it rains", "(b) senior to me", "(c) was going", "(b) we started"])}

{box("trick","अंतिम चेकलिस्ट","कर्ता-क्रिया मेल · अगणनीय संज्ञाएँ · since/for · if-उपवाक्य में 'will' नहीं · between you and <b>me</b> · ध्वनि से a/an · discuss के बाद 'about' नहीं · senior/superior/prefer के बाद 'to'।")}
"""

CHAPTER = {
  "slug": "spotting-errors", "subject": "english",
  "title": {"en": "Spotting Errors — Tricky Notes", "hi": "त्रुटि पहचान (Spotting Errors) — ट्रिकी नोट्स"},
  "sub": {"en": "The 8 rule groups behind most CGL error questions — agreement, tense, pronouns, articles, prepositions and more",
          "hi": "CGL के ज़्यादातर त्रुटि-प्रश्नों के पीछे के 8 नियम-समूह — मेल, काल, सर्वनाम, आर्टिकल, प्रीपोज़िशन और अधिक"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-spot-the-error-questions.html", "notes": "spotting-errors-notes.html", "hub": {"section": "english", "name": "Spotting Errors", "icon": "✍️"},
  "caption": {"en": ["Neither…nor → verb follows the NEARER subject",
                     "One of the + plural noun → singular verb",
                     "information / advice / furniture never take 's'",
                     "No 'will' after if: If it rains, we will stay"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Choose the correct verb: Neither the teacher nor the students ___ present.",
           "hi": "सही क्रिया चुनिए: Neither the teacher nor the students ___ present."},
     "o": ["was", "were", "is", "has been"], "a": 1, "e": "With neither…nor, the verb agrees with the nearer subject 'students' → were."},
    {"q": {"en": "Which is correct?", "hi": "कौन-सा सही है?"},
     "o": ["an university", "a hour", "an MBA", "a honest man"], "a": 2, "e": "Articles go by sound: MBA starts with 'em' → an MBA."},
    {"q": {"en": "Spot the error: He gave me (a) / many useful advices (b) / before the exam (c) / No error (d).",
           "hi": "त्रुटि पहचानिए: He gave me (a) / many useful advices (b) / before the exam (c) / No error (d)."},
     "o": ["(a)", "(b)", "(c)", "(d)"], "a": 1, "e": "'Advice' is uncountable → a lot of useful advice."}],
}
