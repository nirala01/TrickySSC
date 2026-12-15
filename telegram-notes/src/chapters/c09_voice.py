from lib import *

TENSE = table(["Tense", "Active", "Passive"], [
  ["Simple present", "He <b>writes</b> a letter.", "A letter <b>is written</b> by him."],
  ["Present continuous", "He <b>is writing</b> a letter.", "A letter <b>is being written</b> by him."],
  ["Present perfect", "He <b>has written</b> a letter.", "A letter <b>has been written</b> by him."],
  ["Simple past", "He <b>wrote</b> a letter.", "A letter <b>was written</b> by him."],
  ["Past continuous", "He <b>was writing</b> a letter.", "A letter <b>was being written</b> by him."],
  ["Past perfect", "He <b>had written</b> a letter.", "A letter <b>had been written</b> by him."],
  ["Simple future", "He <b>will write</b> a letter.", "A letter <b>will be written</b> by him."],
  ["Future perfect", "He <b>will have written</b> a letter.", "A letter <b>will have been written</b> by him."],
  ["Modals", "He <b>can / must / should write</b> a letter.", "A letter <b>can / must / should be written</b> by him."]])
PRON = table(["Subject", "I", "We", "You", "He", "She", "They", "It"],
             [["Object", "me", "us", "you", "him", "her", "them", "it"]])
PREP = table(["Verb", "Preposition", "Verb", "Preposition"], [
  ["known", "<b>to</b>", "pleased / satisfied", "<b>with</b>"],
  ["surprised / shocked", "<b>at</b>", "interested", "<b>in</b>"],
  ["filled / covered", "<b>with</b>", "married / engaged", "<b>to</b>"],
  ["made (of material)", "<b>of</b>", "made (from raw material)", "<b>from</b>"]])

EN = f"""
{box("key","Where it comes in CGL","Voice gives 1–2 questions in Tier 1 English and more in Tier 2. Every question is the same idea: the <b>object becomes the subject</b>, the verb becomes <b>be + past participle (V3)</b>, and the old subject moves after <b>by</b>.")}

<h2>1. The basic rule</h2>
{steps(["Find the object of the active sentence and make it the subject.",
        "Use the correct form of <b>be</b> for the tense, then <b>V3</b> (past participle).",
        "Put the old subject after <b>by</b>, changing the pronoun to its object form.",
        "Keep the tense the same. Only the form of the verb changes."])}

<h2>2. Tense chart (learn this table)</h2>
{TENSE}
{box("trap","No passive for these","Present perfect continuous, past perfect continuous, future continuous and future perfect continuous are normally <b>not</b> changed into the passive. If an option shows 'has been being written', it is wrong.")}

<h2>3. Pronoun change after 'by'</h2>
{PRON}

<h2>4. Special types</h2>
{table(["Type", "Active", "Passive"], [
  ["Imperative (order)", "Open the door.", "<b>Let the door be opened.</b>"],
  ["Imperative (request)", "Please help me.", "<b>You are requested to help me.</b>"],
  ["Imperative (advice)", "Work hard.", "<b>You are advised to work hard.</b>"],
  ["Let sentence", "Let him do this work.", "<b>Let this work be done by him.</b>"],
  ["Yes/No question", "Did he write a letter?", "<b>Was a letter written by him?</b>"],
  ["Wh- question", "Who wrote this letter?", "<b>By whom was this letter written?</b>"],
  ["Wh- question", "Why did you beat him?", "<b>Why was he beaten by you?</b>"],
  ["Two objects", "He gave me a book.", "<b>I was given a book by him.</b> / <b>A book was given to me by him.</b>"],
  ["Negative", "She did not sing a song.", "<b>A song was not sung by her.</b>"]])}

<h2>5. 'by' is not always used</h2>
{PREP}
{box("ex","Example","Active: His behaviour surprised me. → Passive: I was surprised <b>at</b> his behaviour (not 'by').")}
{ul(["When the doer is unknown or obvious, drop 'by…': 'Someone has stolen my bag' → 'My bag <b>has been stolen</b>.'",
     "'People say that…' → 'It <b>is said</b> that…'."])}

<h2>6. Quick checks in the exam</h2>
{box("trick","Three-second test","1) Tense same? 2) Verb in V3 after the right 'be'? 3) Singular/plural agrees with the <b>new</b> subject? — 'He writes letters' → 'Letters <b>are</b> written by him' (plural subject → are).")}
{box("trap","Traps","Intransitive verbs (sleep, go, die, arrive) have no object, so no passive. · Don't change the tense: 'is writing' must become 'is <b>being</b> written', not 'was being written'. · In questions, the passive must also be a question.")}

<h2>7. Solved examples</h2>
{box("ex","Example 1","They are building a new bridge. → A new bridge <b>is being built</b> by them.")}
{box("ex","Example 2","Who taught you English? → <b>By whom were you taught English?</b>")}
{box("ex","Example 3","Do not insult the poor. → <b>Let the poor not be insulted.</b>")}
{box("ex","Example 4","The police had arrested the thief before noon. → The thief <b>had been arrested</b> by the police before noon.")}
{box("ex","Example 5","Can you solve this problem? → <b>Can this problem be solved by you?</b>")}

<h2>8. Practice questions (change the voice)</h2>
{practice([
 "She sings a song.",
 "The workers were repairing the road.",
 "Will you help me?",
 "Shut the window.",
 "Everybody knows him.",
 "They have completed the project."],
 "Answers:", ["A song is sung by her.", "The road was being repaired by the workers.", "Will I be helped by you?",
              "Let the window be shut.", "He is known to everybody.", "The project has been completed by them."])}
"""

TENSE_HI = TENSE.replace("Tense", "काल").replace("Simple present", "सामान्य वर्तमान").replace("Present continuous", "अपूर्ण वर्तमान") \
  .replace("Present perfect", "पूर्ण वर्तमान").replace("Simple past", "सामान्य भूत").replace("Past continuous", "अपूर्ण भूत") \
  .replace("Past perfect", "पूर्ण भूत").replace("Simple future", "सामान्य भविष्य").replace("Future perfect", "पूर्ण भविष्य") \
  .replace("<td>Modals</td>", "<td>मोडल</td>")
PRON_HI = PRON.replace("<th>Subject</th>", "<th>कर्ता रूप</th>").replace("<td>Object</td>", "<td>कर्म रूप</td>")
PREP_HI = PREP.replace("<th>Verb</th>", "<th>क्रिया</th>").replace("<th>Preposition</th>", "<th>प्रीपोज़िशन</th>")

HI = f"""
{box("key","CGL में कहाँ आता है","वाच्य (Voice) से Tier 1 अंग्रेज़ी में 1–2 और Tier 2 में अधिक प्रश्न आते हैं। हर प्रश्न का विचार एक ही है: <b>कर्म कर्ता बन जाता है</b>, क्रिया <b>be + V3 (past participle)</b> बन जाती है, और पुराना कर्ता <b>by</b> के बाद चला जाता है।")}

<h2>1. मूल नियम</h2>
{steps(["Active वाक्य का कर्म (object) ढूँढिए और उसे कर्ता बनाइए।",
        "काल के अनुसार <b>be</b> का सही रूप, फिर <b>V3</b> लगाइए।",
        "पुराने कर्ता को <b>by</b> के बाद रखिए और सर्वनाम को कर्म रूप में बदलिए।",
        "काल वही रहता है। केवल क्रिया का रूप बदलता है।"])}

<h2>2. काल तालिका (यह तालिका याद कीजिए)</h2>
{TENSE_HI}
{box("trap","इनका passive नहीं बनता","Present perfect continuous, past perfect continuous, future continuous और future perfect continuous को सामान्यतः passive में <b>नहीं</b> बदला जाता। विकल्प में 'has been being written' दिखे तो वह गलत है।")}

<h2>3. 'by' के बाद सर्वनाम परिवर्तन</h2>
{PRON_HI}

<h2>4. विशेष प्रकार</h2>
{table(["प्रकार", "Active", "Passive"], [
  ["आज्ञार्थक (आदेश)", "Open the door.", "<b>Let the door be opened.</b>"],
  ["आज्ञार्थक (अनुरोध)", "Please help me.", "<b>You are requested to help me.</b>"],
  ["आज्ञार्थक (सलाह)", "Work hard.", "<b>You are advised to work hard.</b>"],
  ["Let वाला वाक्य", "Let him do this work.", "<b>Let this work be done by him.</b>"],
  ["हाँ/नहीं प्रश्न", "Did he write a letter?", "<b>Was a letter written by him?</b>"],
  ["Wh- प्रश्न", "Who wrote this letter?", "<b>By whom was this letter written?</b>"],
  ["Wh- प्रश्न", "Why did you beat him?", "<b>Why was he beaten by you?</b>"],
  ["दो कर्म", "He gave me a book.", "<b>I was given a book by him.</b> / <b>A book was given to me by him.</b>"],
  ["नकारात्मक", "She did not sing a song.", "<b>A song was not sung by her.</b>"]])}

<h2>5. हमेशा 'by' नहीं लगता</h2>
{PREP_HI}
{box("ex","उदाहरण","Active: His behaviour surprised me. → Passive: I was surprised <b>at</b> his behaviour ('by' नहीं)।")}
{ul(["जब कर्ता अज्ञात या स्पष्ट हो, तो 'by…' हटा दीजिए: 'Someone has stolen my bag' → 'My bag <b>has been stolen</b>.'",
     "'People say that…' → 'It <b>is said</b> that…'।"])}

<h2>6. परीक्षा में त्वरित जाँच</h2>
{box("trick","तीन-सेकंड जाँच","1) काल वही है? 2) सही 'be' के बाद V3 है? 3) एकवचन/बहुवचन <b>नए</b> कर्ता से मेल खाता है? — 'He writes letters' → 'Letters <b>are</b> written by him' (बहुवचन कर्ता → are)।")}
{box("trap","जाल","अकर्मक क्रियाओं (sleep, go, die, arrive) में कर्म नहीं होता, इसलिए passive नहीं। · काल मत बदलिए: 'is writing' → 'is <b>being</b> written', 'was being written' नहीं। · प्रश्नवाचक वाक्य का passive भी प्रश्नवाचक ही होगा।")}

<h2>7. हल उदाहरण</h2>
{box("ex","उदाहरण 1","They are building a new bridge. → A new bridge <b>is being built</b> by them.")}
{box("ex","उदाहरण 2","Who taught you English? → <b>By whom were you taught English?</b>")}
{box("ex","उदाहरण 3","Do not insult the poor. → <b>Let the poor not be insulted.</b>")}
{box("ex","उदाहरण 4","The police had arrested the thief before noon. → The thief <b>had been arrested</b> by the police before noon.")}
{box("ex","उदाहरण 5","Can you solve this problem? → <b>Can this problem be solved by you?</b>")}

<h2>8. अभ्यास प्रश्न (वाच्य बदलिए)</h2>
{practice([
 "She sings a song.",
 "The workers were repairing the road.",
 "Will you help me?",
 "Shut the window.",
 "Everybody knows him.",
 "They have completed the project."],
 "उत्तर:", ["A song is sung by her.", "The road was being repaired by the workers.", "Will I be helped by you?",
            "Let the window be shut.", "He is known to everybody.", "The project has been completed by them."])}
"""

CHAPTER = {
  "dense": ("hi",),
  "slug": "active-passive-voice", "subject": "english",
  "title": {"en": "Active & Passive Voice — Tricky Notes", "hi": "Active और Passive Voice (वाच्य) — ट्रिकी नोट्स"},
  "sub": {"en": "Tense chart, pronoun changes, imperatives, questions, two objects and prepositions other than 'by'",
          "hi": "काल तालिका, सर्वनाम परिवर्तन, आज्ञार्थक, प्रश्नवाचक, दो कर्म और 'by' के अलावा प्रीपोज़िशन"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-active-passive-voice-questions.html", "notes": "active-passive-voice-notes.html", "hub": {"section": "english", "name": "Active & Passive Voice", "icon": "🔁"},
  "caption": {"en": ["Passive = be + V3; object becomes subject",
                     "is writing → is BEING written",
                     "Open the door → Let the door be opened",
                     "known TO · pleased WITH · surprised AT"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Passive of: 'They are building a bridge.'", "hi": "Passive बनाइए: 'They are building a bridge.'"},
     "o": ["A bridge was being built by them.", "A bridge is being built by them.", "A bridge is built by them.", "A bridge has been built by them."],
     "a": 1, "e": "Present continuous → is being + V3."},
    {"q": {"en": "Passive of: 'Who wrote this letter?'", "hi": "Passive बनाइए: 'Who wrote this letter?'"},
     "o": ["By whom this letter was written?", "By whom was this letter written?", "Who was this letter written by him?", "By whom is this letter written?"],
     "a": 1, "e": "Wh- question in the past → By whom was … written?"},
    {"q": {"en": "Passive of: 'Everybody knows him.'", "hi": "Passive बनाइए: 'Everybody knows him.'"},
     "o": ["He is known by everybody.", "He is known to everybody.", "He was known to everybody.", "He knows everybody."],
     "a": 1, "e": "'Known' takes the preposition 'to'."}],
}
