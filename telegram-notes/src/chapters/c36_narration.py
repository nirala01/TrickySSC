from lib import *

S = STAR
ASKED = ["i saw him last night", "have you done your homework", "how long have you been waiting", "you must work hard", "you should work harder", "do it right now", "open the window",
         "water boils at 100", "he will be here by noon", "my parents will arrive today", "i can solve this problem", "i like this pen", "i used to play the violin", "had completed the report",
         "had he known earlier", "let him not be disturbed", "would you help me", "we shall overcome", "i am reading a book", "i have seen that movie", "we have been working on this project", "might be exceeded"]

EX = [
 ("Statement, past simple", "कथन, past simple", "Meena said to me, \"I lost my keys yesterday.\"",
  ["Meena told me that she had lost her keys the previous day.", "Meena told me that she lost her keys yesterday.", "Meena said me that she had lost her keys the previous day.", "Meena told me that I had lost my keys the previous day."],
  "lost → <b>had lost</b>, I → <b>she</b>, my → <b>her</b>, yesterday → <b>the previous day</b> → <b>(a)</b>. (c) 'said me' is never right.",
  "lost → <b>had lost</b>, I → <b>she</b>, my → <b>her</b>, yesterday → <b>the previous day</b> → <b>(a)</b>। (c) 'said me' कभी सही नहीं होता।"),
 ("Yes/no question", "हाँ/नहीं वाला प्रश्न", "The clerk said to the woman, \"Do you have a ticket?\"",
  ["The clerk asked the woman that she had a ticket.", "The clerk asked the woman did she have a ticket.", "The clerk asked the woman if she had a ticket.", "The clerk asked the woman if she has a ticket."],
  "No question word → <b>if</b>. 'Do' disappears and have → had. After 'if' the order is subject + verb → <b>(c)</b>.",
  "प्रश्नवाचक शब्द नहीं है → <b>if</b>। 'Do' हट जाता है और have → had। 'if' के बाद क्रम subject + verb → <b>(c)</b>।"),
 ("Wh- question", "Wh- प्रश्न", "Father said to Rohan, \"Where did you go this morning?\"",
  ["Father asked Rohan where did he go that morning.", "Father asked Rohan where he had gone that morning.", "Father asked Rohan where you had gone that morning.", "Father asked Rohan that where he had gone that morning."],
  "did go → <b>had gone</b>, 'you' = Rohan → <b>he</b>, this → <b>that</b>. No 'that' before a question word → <b>(b)</b>.",
  "did go → <b>had gone</b>, 'you' = Rohan → <b>he</b>, this → <b>that</b>। प्रश्नवाचक शब्द से पहले 'that' नहीं → <b>(b)</b>।"),
 ("Negative command", "निषेध वाला आदेश", "The guard said to the visitors, \"Do not touch the paintings.\"",
  ["The guard told the visitors that do not touch the paintings.", "The guard told the visitors to not touched the paintings.", "The guard asked the visitors if they touched the paintings.", "The guard told the visitors not to touch the paintings."],
  "Command → <b>told + to + V1</b>; negative → <b>not to + V1</b> → <b>(d)</b>.", "आदेश → <b>told + to + V1</b>; निषेध → <b>not to + V1</b> → <b>(d)</b>।"),
 ("Exclamation", "विस्मय", "The captain said, \"Hurrah! We have won the cup.\"",
  ["The captain exclaimed with joy that they had won the cup.", "The captain said hurrah that they had won the cup.", "The captain exclaimed with sorrow that they had won the cup.", "The captain exclaimed with joy that they have won the cup."],
  "'Hurrah' goes and becomes <b>with joy</b>; have won → <b>had won</b> → <b>(a)</b>.", "'Hurrah' हटकर <b>with joy</b> बनता है; have won → <b>had won</b> → <b>(a)</b>।"),
 ("Indirect to direct", "Indirect से direct", "Choose the direct form: The doctor told me that I needed rest.",
  ["The doctor said to me, \"You will need rest.\"", "The doctor said to me, \"You need rest.\"", "The doctor said to me, \"I need rest.\"", "The doctor said to me, \"Do you need rest?\""],
  "Go one step <b>back up</b>: needed → need. The listener is 'me', so I → <b>you</b> → <b>(b)</b>.", "एक कदम <b>वापस</b> जाइए: needed → need। सुनने वाला 'me' है, इसलिए I → <b>you</b> → <b>(b)</b>।"),
]
PR = [
 ("Anil said to me, \"I will call you tomorrow.\"", ["Anil told me that I will call him tomorrow.", "Anil told me that he would call you the next day.", "Anil told me that he would call me the next day.", "Anil told me that I would call him the next day."], 2, "will → would, tomorrow → the next day", "will → would, tomorrow → the next day"),
 ("She said to the shopkeeper, \"How much does this bag cost?\"", ["She asked the shopkeeper how much that bag cost.", "She asked the shopkeeper how much did that bag cost.", "She asked the shopkeeper that how much that bag cost.", "She told the shopkeeper how much this bag costs."], 0, "subject before verb, this → that", "subject पहले, this → that"),
 ("Kavita said to me, \"Let us go for a walk.\"", ["Kavita ordered me to go for a walk.", "Kavita told me that let us go for a walk.", "Kavita suggested to me that we should go for a walk.", "Kavita asked me if we went for a walk."], 2, "let us = proposal → suggested", "let us = प्रस्ताव → suggested"),
 ("The old woman said to him, \"May God bless you!\"", ["The old woman prayed that God might bless him.", "The old woman said that God may bless you.", "The old woman asked if God blessed him.", "The old woman ordered God to bless him."], 0, "prayer → prayed that … might", "प्रार्थना → prayed that … might"),
 ("Choose the direct form: He asked me whether I was ready.", ["He said to me, \"Was I ready?\"", "He said to me, \"Are you ready?\"", "He said to me, \"You are ready.\"", "He said to me, \"Is he ready?\""], 1, "whether → yes/no question; was → are; I → you", "whether → हाँ/नहीं प्रश्न; was → are; I → you"),
 ("The guide said to us, \"Have you visited this fort before?\"", ["The guide asked us if we have visited this fort before.", "The guide asked us that we had visited that fort before.", "The guide told us that we had visited that fort before.", "The guide asked us if we had visited that fort before."], 3, "have visited → had visited, this → that", "have visited → had visited, this → that"),
 ("Choose the direct form: The coach advised the boys to drink more water.", ["The coach said to the boys, \"You should drink more water.\"", "The coach said to the boys, \"Did you drink more water?\"", "The coach said to the boys, \"They drink more water.\"", "The coach said to the boys, \"Let us drink more water.\""], 0, "advised → should", "advised → should"),
]

SHIFT = [("go / goes", "went"), ("is / are going", "was / were going"), ("has / have gone", "had gone"), ("went", "had gone"), ("was / were going", "had been going"), ("will go", "would go")]

def tenses(lang):
    h = ["Direct", "Indirect", "Example"] if lang == "en" else ["Direct", "Indirect", "उदाहरण"]
    return table(h, [
      ["Present simple", "Past simple", f"\"I like this pen.\" → He said that he <b>liked</b> that pen. {S}"],
      ["Present continuous", "Past continuous", f"\"I am reading a book.\" → He said that he <b>was reading</b> a book. {S}"],
      ["Present perfect", "Past perfect", f"\"I have seen that movie.\" → He said that he <b>had seen</b> that movie. {S}"],
      ["Present perfect cont.", "Past perfect cont.", f"\"We have been working …\" → They said that they <b>had been working</b> … {S}"],
      ["Past simple", "Past perfect", f"\"I saw him last night.\" → She said that she <b>had seen</b> him the previous night. {S}"],
      ["Past continuous", "Past perfect cont.", "\"I was waiting.\" → He said that he <b>had been waiting</b>."],
      ["Past perfect", "no change", f"\"I had completed the report.\" → She said that she <b>had completed</b> the report. {S}"],
      ["will / shall", "would", f"\"We shall overcome …\" → They said that they <b>would</b> overcome … {S}"]])

TIME = [["now", "then", "ago", "before"], ["today " + S, "that day", "this / these " + S, "that / those"], ["yesterday", "the previous day", "here " + S, "there"], ["tomorrow", "the next day", "come", "go"], ["last night " + S, "the previous night", "right now " + S, "at once"], ["next week", "the following week", "thus", "so"]]

def modals(lang):
    en = lang == "en"
    return table(["Direct", "Indirect", "Note" if en else "ध्यान दें"], [
      ["can, may", "could, might", f"\"I can solve this problem.\" → she <b>could</b> solve that problem {S}"],
      ["must (duty)" if en else "must (कर्तव्य)", "had to", f"\"You must work hard.\" → I <b>had to</b> work hard {S}"],
      ["must (law, rule, guess)" if en else "must (कानून, नियम, अनुमान)", "must", "\"He must be tired.\" → he <b>must</b> be tired"],
      ["should, ought to, might, could, would", "no change" if en else "कोई बदलाव नहीं", f"\"You should work harder.\" → I <b>should</b> work harder {S}"],
      ["used to, had better", "no change" if en else "कोई बदलाव नहीं", f"\"I used to play the violin …\" → she <b>used to</b> play … {S}"]])

EN = f"""
{box("key","Where it comes","<b>SSC CGL Tier 1:</b> 181 questions in 94 shifts (2025 and 2026), about <b>2 per shift</b>. <b>SSC CGL Tier 2:</b> about 3 per paper. <b>SSC CHSL Tier 1:</b> about 2–3 per shift in 2025. "
 "A sentence is given in direct speech and you choose the indirect form, or the reverse. Target time: <b>20–25 seconds</b>.")}
<p>{S} = asked in a real SSC paper (CGL 2025).</p>

<h2>The 5-step method</h2>
{steps(["Name the sentence: <b>statement, question, command</b> or <b>exclamation</b>. It fixes the reporting verb.",
        "Look at the reporting verb. 'Says / will say' → tense stays. 'Said' → tense moves one step back.",
        "Change the <b>pronouns</b> by the SON rule.",
        "Change <b>time and place words</b>.",
        "Check the word order: after if / whether / wh- word it is <b>subject + verb</b>, with no question mark."])}

<h2>1. Reporting verb and joining word</h2>
{table(["Sentence", "'said to' becomes", "Joined by"], [
  ["Statement", "told (said, if no listener)", "that (may be left out)"],
  ["Yes/no question", "asked, enquired of", "if / whether"],
  ["Wh- question", "asked, enquired of", "the wh- word itself"],
  ["Command, request, advice", "ordered / told, requested, advised", "to + V1 (not to + V1)"],
  ["Exclamation", "exclaimed with joy / sorrow / surprise", "that"],
  ["Wish, prayer", "wished, prayed", "that"]])}
{box("trap","Trap","'<b>said me</b>' and '<b>told to me</b>' are both wrong. Right: <b>said to me</b>, <b>told me</b>. Any option with the wrong pair goes out at once.")}

<h2>2. Pronouns: the SON rule</h2>
{table(["In the quotation", "Changes with", "Example"], [
  ["1st person (I, we, my)", "<b>S</b>ubject of 'said'", "<u>She</u> said, \"<b>I</b> am busy.\" → … that <b>she</b> was busy"],
  ["2nd person (you, your)", "<b>O</b>bject of 'said'", "He said to <u>me</u>, \"<b>You</b> are late.\" → … that <b>I</b> was late"],
  ["3rd person (he, they)", "<b>N</b>o change", "He said, \"<b>They</b> are here.\" → … that <b>they</b> were there"]])}

<h2>3. Tense shift (reporting verb in the past)</h2>
{svg_shift(SHIFT, ("Direct", "Indirect"))}
{tenses("en")}

<h2>4. Time and place words</h2>
{table(["Direct", "Indirect", "Direct", "Indirect"], TIME)}
{box("key","Quick check","I said, \"He will be here by noon.\" {S} → I said that he <b>would</b> be <b>there</b> by noon. Two changes; an option with only one of them is wrong.".replace("{S}", S))}

<h2>5. Questions</h2>
{ul([f"\"Have you done your homework?\" {S} → He asked me <b>if I had done</b> my homework.",
     f"\"How long have you been waiting?\" {S} → He asked <b>how long I had been waiting</b>.",
     f"\"Would you help me with this work?\" {S} → He asked <b>if I would help him</b> with that work.",
     "do / does goes and the verb takes the past form; did + V1 → had + V3: \"Did she call?\" → He asked if she <b>had called</b>."])}
{box("trap","Trap","'He asked what <u>was I</u> doing' and 'He asked <u>that</u> what I was doing' are the two favourite wrong options. Right: 'He asked what <b>I was</b> doing.'")}

<h2>6. Commands, requests, advice</h2>
{ul([f"\"Open the window.\" {S} → She <b>told me to open</b> the window.",
     f"\"Do it right now.\" {S} → He <b>told me to do</b> it at once.",
     "\"Please wait.\" → He <b>requested me to wait</b>. ('Please' and 'kindly' go out.)",
     "\"Don't smoke here.\" → He <b>forbade us to smoke</b> there, or <b>told us not to smoke</b> there. (Never 'forbade not to'.)"])}

<h2>7. Let</h2>
{table(["Use of let", "Indirect", "Example"], [
  ["Let us (proposal)", "suggested / proposed that … should", "\"Let us start.\" → He suggested that they <b>should start</b>."],
  ["Let him / me (permission)", "asked / requested to let", "\"Let me go.\" → He requested me <b>to let him go</b>."],
  ["Let him not … (order)", "said / advised that … should not", f"\"Let him not be disturbed.\" {S} → She advised that he <b>should not be disturbed</b>."]])}

<h2>8. Modals</h2>
{modals("en")}

<h2>9. When the tense does NOT change</h2>
{table(["Case", "Example"], [
  ["Reporting verb in present or future", "He <b>says</b>, \"I am ill.\" → He says that he <b>is</b> ill."],
  ["Universal truth, habit", f"\"Water boils at 100 degrees.\" {S} → He said that water <b>boils</b> (or boiled) at 100 degrees."],
  ["Past perfect", "\"I had left.\" → She said that she <b>had left</b>."],
  ["Unreal condition (had he known, if I were)", f"\"Had I known earlier, I would have …\" {S} → … that <b>had he known</b> earlier, he <b>would have</b> …"],
  ["Two past actions at the same time", "\"I was cooking while he was reading.\" → no change"]])}
{box("trick","SSC and universal truth","Books keep 'boils', but a CGL 2025 paper used 'boiled'. If only one of them is given, choose it when it has no other mistake.")}

<h2>10. Exclamations, wishes and prayers</h2>
{table(["Direct", "Indirect"], [
  ["\"Alas! I have lost my dog.\"", "He <b>exclaimed with sorrow</b> that he had lost his dog."],
  ["\"How clever you are!\"", "She exclaimed that he was <b>very</b> clever."],
  ["\"Good morning, sir.\"", "He <b>wished</b> his teacher good morning (or: respectfully wished him)."],
  ["\"May you live long!\"", "She <b>prayed</b> that he <b>might</b> live long."],
  ["\"Thank you,\" he said to me.", "He <b>thanked</b> me."]])}

<h2>11. Indirect to direct</h2>
{ul(["Move the tense one step <b>forward</b>: was → am / is, had seen → saw or have seen, would → will.",
     "that → comma and inverted commas; if → a yes/no question with a question mark.",
     "'told … to' → a command; 'suggested … should' → Let us."])}

<h2>Common traps</h2>
{table(["Wrong option", "Why it is wrong"], [
  ["He asked where did I live.", "Question order kept; should be 'where I lived'"],
  ["She said that she can swim.", "can not changed to could"],
  ["He told that he was tired.", "'told' needs a listener: told me that"],
  ["He said that he will come tomorrow.", "Neither will nor tomorrow is changed"]])}

<h2>Solved examples</h2>
{examples(EX, "en")}

<h2>Practice questions</h2>
<p>Choose the correct indirect form by the usual exam rules (the sentence is reported later), unless the direct form is asked.</p>
{practice_mcq(PR, "en")}

<h2>Time strategy</h2>
{ul(["Do not convert the whole sentence. Check one point at a time (verb, pronoun, time word, order) and cross out options.",
     "Usually the verb alone removes two options and the pronoun removes the third."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL Tier 1:</b> 94 शिफ्ट (2025 और 2026) में 181 प्रश्न, लगभग <b>हर शिफ्ट में 2</b>। <b>SSC CGL Tier 2:</b> हर पेपर में लगभग 3। <b>SSC CHSL Tier 1:</b> 2025 में हर शिफ्ट में लगभग 2–3। "
 "Direct speech का वाक्य देकर indirect रूप पूछते हैं, या इसका उल्टा। लक्ष्य समय: <b>20–25 सेकंड</b>।")}
<p>{S} = असली SSC पेपर (CGL 2025) में पूछा गया।</p>

<h2>5-चरण विधि</h2>
{steps(["वाक्य पहचानिए: <b>कथन, प्रश्न, आदेश</b> या <b>विस्मय</b>। इसी से reporting verb तय होता है।",
        "Reporting verb देखिए। 'Says / will say' → tense वही। 'Said' → tense एक कदम पीछे।",
        "SON नियम से <b>pronoun</b> बदलिए।",
        "<b>समय और स्थान के शब्द</b> बदलिए।",
        "शब्द-क्रम जाँचिए: if / whether / wh- शब्द के बाद <b>subject + verb</b>, और प्रश्नचिह्न नहीं।"])}

<h2>1. Reporting verb और जोड़ने वाला शब्द</h2>
{table(["वाक्य", "'said to' बनता है", "जोड़ने वाला शब्द"], [
  ["कथन (statement)", "told (सुनने वाला न हो तो said)", "that (छोड़ा भी जा सकता है)"],
  ["हाँ/नहीं वाला प्रश्न", "asked, enquired of", "if / whether"],
  ["Wh- प्रश्न", "asked, enquired of", "वही wh- शब्द"],
  ["आदेश, निवेदन, सलाह", "ordered / told, requested, advised", "to + V1 (not to + V1)"],
  ["विस्मय (exclamation)", "exclaimed with joy / sorrow / surprise", "that"],
  ["इच्छा, प्रार्थना", "wished, prayed", "that"]])}
{box("trap","जाल","'<b>said me</b>' और '<b>told to me</b>' दोनों गलत हैं। सही: <b>said to me</b>, <b>told me</b>। गलत जोड़ी वाला विकल्प तुरंत काटिए।")}

<h2>2. Pronoun: SON नियम</h2>
{table(["वाक्य के अंदर", "किसके अनुसार बदलेगा", "उदाहरण"], [
  ["1st person (I, we, my)", "'said' का <b>S</b>ubject", "<u>She</u> said, \"<b>I</b> am busy.\" → … that <b>she</b> was busy"],
  ["2nd person (you, your)", "'said' का <b>O</b>bject", "He said to <u>me</u>, \"<b>You</b> are late.\" → … that <b>I</b> was late"],
  ["3rd person (he, they)", "<b>N</b>o change (नहीं बदलता)", "He said, \"<b>They</b> are here.\" → … that <b>they</b> were there"]])}

<h2>3. Tense का बदलाव (reporting verb past में)</h2>
{svg_shift(SHIFT, ("Direct", "Indirect"))}
{tenses("hi")}

<h2>4. समय और स्थान के शब्द</h2>
{table(["Direct", "Indirect", "Direct", "Indirect"], TIME)}
{box("key","त्वरित जाँच","I said, \"He will be here by noon.\" {S} → I said that he <b>would</b> be <b>there</b> by noon. दो बदलाव हैं; जिस विकल्प में केवल एक हो, वह गलत है।".replace("{S}", S))}

<h2>5. प्रश्न (Questions)</h2>
{ul([f"\"Have you done your homework?\" {S} → He asked me <b>if I had done</b> my homework.",
     f"\"How long have you been waiting?\" {S} → He asked <b>how long I had been waiting</b>.",
     f"\"Would you help me with this work?\" {S} → He asked <b>if I would help him</b> with that work.",
     "do / does हट जाता है और verb past में जाता है; did + V1 → had + V3: \"Did she call?\" → He asked if she <b>had called</b>."])}
{box("trap","जाल","'He asked what <u>was I</u> doing' और 'He asked <u>that</u> what I was doing' सबसे आम गलत विकल्प हैं। सही: 'He asked what <b>I was</b> doing.'")}

<h2>6. आदेश, निवेदन, सलाह</h2>
{ul([f"\"Open the window.\" {S} → She <b>told me to open</b> the window.",
     f"\"Do it right now.\" {S} → He <b>told me to do</b> it at once.",
     "\"Please wait.\" → He <b>requested me to wait</b>. ('Please' और 'kindly' हट जाते हैं।)",
     "\"Don't smoke here.\" → He <b>forbade us to smoke</b> there, या <b>told us not to smoke</b> there. ('forbade not to' कभी नहीं।)"])}

<h2>7. Let</h2>
{table(["Let का प्रयोग", "Indirect", "उदाहरण"], [
  ["Let us (प्रस्ताव)", "suggested / proposed that … should", "\"Let us start.\" → He suggested that they <b>should start</b>."],
  ["Let him / me (अनुमति)", "asked / requested to let", "\"Let me go.\" → He requested me <b>to let him go</b>."],
  ["Let him not … (आदेश)", "said / advised that … should not", f"\"Let him not be disturbed.\" {S} → She advised that he <b>should not be disturbed</b>."]])}

<h2>8. Modals</h2>
{modals("hi")}

<h2>9. जब tense नहीं बदलता</h2>
{table(["स्थिति", "उदाहरण"], [
  ["Reporting verb present या future में", "He <b>says</b>, \"I am ill.\" → He says that he <b>is</b> ill."],
  ["सार्वभौमिक सत्य, आदत", f"\"Water boils at 100 degrees.\" {S} → He said that water <b>boils</b> (या boiled) at 100 degrees."],
  ["Past perfect", "\"I had left.\" → She said that she <b>had left</b>."],
  ["काल्पनिक शर्त (had he known, if I were)", f"\"Had I known earlier, I would have …\" {S} → … that <b>had he known</b> earlier, he <b>would have</b> …"],
  ["एक साथ चलते दो past कार्य", "\"I was cooking while he was reading.\" → कोई बदलाव नहीं"]])}
{box("trick","SSC और सार्वभौमिक सत्य","नियम 'boils' रखने का है, पर CGL 2025 के एक पेपर में 'boiled' आया। दोनों में से एक ही दिया हो और उसमें दूसरी गलती न हो, तो वही चुनिए।")}

<h2>10. विस्मय, इच्छा और प्रार्थना</h2>
{table(["Direct", "Indirect"], [
  ["\"Alas! I have lost my dog.\"", "He <b>exclaimed with sorrow</b> that he had lost his dog."],
  ["\"How clever you are!\"", "She exclaimed that he was <b>very</b> clever."],
  ["\"Good morning, sir.\"", "He <b>wished</b> his teacher good morning (या: respectfully wished him)."],
  ["\"May you live long!\"", "She <b>prayed</b> that he <b>might</b> live long."],
  ["\"Thank you,\" he said to me.", "He <b>thanked</b> me."]])}

<h2>11. Indirect से direct</h2>
{ul(["Tense एक कदम <b>आगे</b> लाइए: was → am / is, had seen → saw या have seen, would → will।",
     "that → comma और inverted commas; if → प्रश्नचिह्न वाला हाँ/नहीं प्रश्न।",
     "'told … to' → आदेश; 'suggested … should' → Let us।"])}

<h2>आम जाल</h2>
{table(["गलत विकल्प", "गलत क्यों"], [
  ["He asked where did I live.", "प्रश्न वाला क्रम रह गया; होना चाहिए 'where I lived'"],
  ["She said that she can swim.", "can को could नहीं बनाया"],
  ["He told that he was tired.", "'told' के बाद सुनने वाला चाहिए: told me that"],
  ["He said that he will come tomorrow.", "न will बदला, न tomorrow"]])}

<h2>हल उदाहरण</h2>
{examples(EX, "hi")}

<h2>अभ्यास प्रश्न</h2>
<p>परीक्षा के सामान्य नियमों से सही indirect रूप चुनिए (बात बाद में बताई जा रही है)। जहाँ direct form पूछा हो, वहाँ direct रूप चुनिए।</p>
{practice_mcq(PR, "hi")}

<h2>समय रणनीति</h2>
{ul(["पूरा वाक्य मत बदलिए। एक-एक बिंदु जाँचिए (verb, pronoun, समय का शब्द, क्रम) और विकल्प काटिए।",
     "अक्सर केवल verb से दो विकल्प और pronoun से तीसरा हट जाता है।"])}
"""

CHAPTER = {
  "slug": "direct-indirect-speech", "subject": "english",
  "title": {"en": "Direct & Indirect Speech — Tricky Notes", "hi": "नैरेशन (Direct & Indirect Speech) — ट्रिकी नोट्स"},
  "sub": {"en": "Tense chart, SON rule, time words, questions, commands, let, modals and no-change cases",
          "hi": "Tense chart, SON नियम, समय के शब्द, प्रश्न, आदेश, let, modals और बिना बदलाव वाले मामले"},
  "en": tidy(EN), "hi": tidy(HI), "dense": ("en", "hi"),
  "test": "ssc-cgl-direct-indirect-narration-questions.html",
  "notes": "direct-indirect-speech-notes.html", "hub": {"section": "english", "name": "Direct & Indirect Speech", "icon": "🗣️"},
  "caption": {"en": ["SON rule: 1st person with Subject, 2nd with Object, 3rd No change",
                     "Says → tense stays, said → one step back",
                     "After if / what / where: subject first, then verb",
                     "Never 'said me' or 'told to me'"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Choose the indirect form: The girl said, \"I am feeling cold.\"", "hi": "Indirect रूप चुनिए: The girl said, \"I am feeling cold.\""},
     "o": ["The girl said that she is feeling cold.", "The girl said that she was feeling cold.", "The girl said that I was feeling cold.", "The girl said that she had felt cold."], "a": 1, "e": "am feeling → was feeling, I → she."},
    {"q": {"en": "Choose the indirect form: He said to me, \"Why are you crying?\"", "hi": "Indirect रूप चुनिए: He said to me, \"Why are you crying?\""},
     "o": ["He asked me why was I crying.", "He asked me that why I was crying.", "He asked me why I am crying.", "He asked me why I was crying."], "a": 3, "e": "No 'that' before a wh- word; subject before verb; are → was."},
    {"q": {"en": "Which sentence is correct?", "hi": "कौन-सा वाक्य सही है?"},
     "o": ["She told me not to be late.", "She said me not to be late.", "She told to me not to be late.", "She told me to not being late."], "a": 0, "e": "told + listener + not to + V1."}],
}
