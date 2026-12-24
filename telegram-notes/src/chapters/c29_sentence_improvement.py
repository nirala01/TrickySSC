from lib import *

S = STAR
# text searched in the real papers for every starred item
ASKED = ["in accordance", "consistent with", "replete", "fraught", "comply", "conducive", "adapt", "with a view to", "confident", "accused", "prevent",
         "translate", "angry with", "criticised for", "look into", "held up", "put up with", "bringing about", "make do with", "called off",
         "once-in-a-lifetime", "letter and spirit", "laughing matter", "intents and purposes", "took pains", "proceed forward", "merge together",
         "used to", "suggested that", "insisted that", "avoid", "yesterday", "am liking", "three-fourths", "had i known", "where was the book",
         "not waste time", "having completing", "ride her bike", "the higher one ascends", "will have the effect", "told to me", "going to abroad", "which was formed", "had been made"]
FIX = [("in accordance " + S, "with"), ("consistent " + S, "with"), ("replete / fraught " + S, "with"), ("comply " + S, "with"),
       ("conducive " + S, "to"), ("adapt " + S, "to"), ("prone / immune", "to"), ("with a view " + S, "to + -ing"),
       ("confident " + S, "of"), ("accused " + S, "of"), ("devoid / capable", "of"), ("prevent someone " + S, "from + -ing"),
       ("insist", "on + -ing"), ("translate " + S, "into"), ("angry with a person " + S, "at a thing"), ("criticise someone " + S, "for")]

PHR = [("look into " + S, "investigate", "जाँच करना"), ("hold up " + S, "delay", "देर कराना"), ("put up with " + S, "tolerate", "सहना"),
       ("bring about " + S, "cause", "लाना, उत्पन्न करना"), ("make do with " + S, "manage with", "काम चलाना"), ("carry out", "do, perform", "पूरा करना"),
       ("call off " + S, "cancel", "रद्द करना"), ("break down", "stop working", "खराब हो जाना"), ("get over", "recover from", "उबरना"),
       ("run out of", "have none left", "खत्म हो जाना"),
       ("turn down", "refuse", "ठुकराना"), ("give in", "surrender", "हार मान लेना")]

EX = [
 ("Tense", "Tense (काल)", "By the time the fire engine reached the market, the shopkeepers <u>have put out</u> the fire.",
  ["has put out", "had put out", "will put out", "No improvement"],
  "Two past actions, and the fire was put out <b>first</b>. The earlier one takes <b>had + V3</b> → <b>(b)</b>.",
  "दो भूतकाल की घटनाएँ हैं और आग <b>पहले</b> बुझी। पहले हुई घटना में <b>had + V3</b> → <b>(b)</b>।"),
 ("Preposition", "Preposition", "The noisy hostel was not conducive <u>for serious study</u>.",
  ["with serious study", "of serious study", "to serious study", "No improvement"],
  "'Conducive' has one fixed partner: <b>conducive to</b> → <b>(c)</b>.",
  "'Conducive' के साथ हमेशा <b>to</b> आता है → <b>(c)</b>।"),
 ("Parallelism", "समान रूप (Parallelism)", "The trainer told us to go to bed early, to drink enough water and <u>avoiding fried food</u>.",
  ["to avoid fried food", "avoided fried food", "to avoiding fried food", "No improvement"],
  "The list runs <i>to go, to drink</i>, so the third item must also be <b>to + V1</b> → <b>(a)</b>.",
  "सूची में <i>to go, to drink</i> है, इसलिए तीसरा भाग भी <b>to + V1</b> होगा → <b>(a)</b>।"),
 ("Word order", "शब्द क्रम", "Nobody could tell me <u>when would the counter open</u>.",
  ["when will the counter open", "when the counter would open", "when the counter would opened", "No improvement"],
  "A question inside a statement takes statement order: wh- word + subject + verb → <b>(b)</b>.",
  "कथन के भीतर आया प्रश्न सामान्य क्रम लेता है: wh- शब्द + कर्ता + क्रिया → <b>(b)</b>।"),
 ("Conditional", "शर्त वाला वाक्य", "If the driver <u>would have braked</u> in time, the bus would not have hit the wall.",
  ["will have braked", "has braked", "had braked", "No improvement"],
  "Result = would have + V3, so the if-part must be <b>had + V3</b> → <b>(c)</b>. ",
  "परिणाम में would have + V3 है, इसलिए if वाले भाग में <b>had + V3</b> → <b>(c)</b>। इस रचना के if वाले भाग में 'would' नहीं आता।"),
 ("Extra word", "फालतू शब्द", "The guide asked the tourists to <u>ascend up</u> the stairs slowly.",
  ["ascend", "ascend upwards", "ascend to", "No improvement"],
  "'Ascend' already means 'go up', so 'up' is extra → <b>(a)</b>.",
  "'Ascend' का अर्थ ही 'ऊपर चढ़ना' है, इसलिए 'up' फालतू है → <b>(a)</b>।"),
 ("Modal", "Modal", "You <u>need not to carry</u> an umbrella; the sky is clear.",
  ["need not carrying", "need not carry", "do not need carry", "No improvement"],
  "'Need not' is a modal, so the plain verb follows → <b>(b)</b>.",
  "'Need not' modal है, इसलिए सीधे मूल क्रिया → <b>(b)</b>।"),
 ("Already correct", "पहले से सही", "Hardly <u>had the curtain risen when</u> the lights went out.",
  ["has the curtain risen than", "the curtain had risen when", "had the curtain rise when", "No improvement"],
  "Hardly + had + subject + V3 … <b>when</b>. Everything is in place → <b>(d)</b>.",
  "Hardly + had + कर्ता + V3 … <b>when</b>। सब कुछ सही जगह पर है → <b>(d)</b>।"),

]

PR = [
 ("Heavy snow <u>held on</u> the rescue team for nearly a day.", ["held in", "held over", "held up", "No improvement"], 2, "delayed = held up", "देर कराना = held up"),
 ("This bag <u>is belonging to</u> the girl in the front row.", ["belongs to", "belong to", "is belonged to", "No improvement"], 0, "'belong' is not used with -ing", "'belong' में -ing नहीं लगता"),
 ("The plans which <u>was approved</u> last week need more money.", ["is approved", "were approved", "has been approved", "No improvement"], 1, "'which' = plans (plural)", "'which' = plans (बहुवचन)"),
 ("Not only <u>did she finish the race</u>, but she also set a new record.", ["she finished the race", "she did finish the race", "did she finished the race", "No improvement"], 3, "not only + did + subject + V1", "not only + did + कर्ता + V1"),
 ("The boy admitted <u>to break</u> the window.", ["break", "to broke", "breaking", "No improvement"], 2, "admit + -ing", "admit + -ing"),
 ("The deeper they dug, <u>the hard the soil became</u>.", ["the harder the soil became", "the hardest the soil became", "hard became the soil", "No improvement"], 0, "the + comparative, the + comparative", "the + comparative, the + comparative"),
 ("<u>Walking along the beach, a shell cut my foot.</u>", ["Walking along the beach, my foot was cut by a shell.", "While I was walking along the beach, a shell cut my foot.", "A shell, walking along the beach, cut my foot.", "No improvement"], 1, "the walker must be 'I'", "चलने वाला 'I' होना चाहिए"),
 ("The inspector recommended that the lift <u>is repaired</u> at once.", ["to be repaired", "being repaired", "be repaired", "No improvement"], 2, "recommend that + subject + V1", "recommend that + कर्ता + V1"),
 ("He can hardly <u>cope up with</u> the extra work.", ["cope with", "cope up to", "cope upon", "No improvement"], 0, "'up' is extra", "'up' फालतू है"),
 ("If I <u>am the captain</u>, I would bowl first today.", ["will be the captain", "were the captain", "have been the captain", "No improvement"], 1, "unreal now → were … would", "अवास्तविक वर्तमान → were … would"),
]

COMPARE_Q = mcq("She has <u>been suffer from</u> fever for a week.", ["been suffering from", "been suffering with", "suffering from", "No improvement"])

EN = f"""
{box("key","Where it comes","<b>SSC CGL Tier 1:</b> 156 questions in 94 shifts (2025 and 2026), about <b>1–2 per shift</b>. "
 "<b>SSC CHSL Tier 1:</b> 200 questions in 84 shifts (2022–2025), about <b>2–3 per shift</b>. "
 "One part of a sentence is underlined; you choose the option that should replace it, or 'No improvement'. Target time: <b>25–35 seconds</b>.")}
<p>{S} = this word, phrase or rule was tested in a real SSC paper (CGL 2025, MTS 2025 or GD 2026).</p>

<h2>The 5-step method</h2>
{steps(["Read the <b>whole sentence</b>. The part that is not underlined is always right, so it holds the clue: a time word, a subject, a list, an 'if'.",
        "Decide <b>what is wrong</b> before you look at the options: verb, preposition, order or an extra word?",
        "Compare the options with each other and mark only the <b>place where they differ</b>.",
        "Cross out any option that repairs one fault but adds another.",
        "Put your choice back and read the full sentence once. If nothing was wrong at step 2, mark 'No improvement'."])}

<h2>1. How to compare options</h2>
{box("key","Look at the differences only", COMPARE_Q)}
{table(["Option", "What is different", "Result"], [
  ["(a) been suffering from", "-ing ✓, from ✓", "<b>Right</b>"],
  ["(b) been suffering with", "-ing ✓, with ✗", "Repairs the verb, spoils the preposition"],
  ["(c) suffering from", "'been' is missing", "'has suffering' is not a verb form"],
  ["(d) No improvement", "'been suffer' ✗", "has been needs V-ing here"]])}
{box("trick","Quick check","The options usually differ in <b>two</b> places. Settle the place you are sure of first; it removes two options at once.")}

<h2>2. Tense and verb form</h2>
{table(["Clue in the sentence", "What the underlined part needs"], [
  ["yesterday, last week, in 2019, ago " + S, "Simple past: The team <b>won</b> last week (not 'has won')."],
  ["Two past actions, one earlier " + S, "Earlier one = <b>had + V3</b>: The train <b>had left</b> before we came."],
  ["by next month, by 2030", "<b>will have + V3</b>: They <b>will have finished</b> the road by next month."],
  ["know, like, own, belong, believe " + S, "No -ing form: I <b>own</b> two bicycles (not 'am owning')."],
  ["avoid, enjoy, admit, finish, mind " + S, "<b>+ -ing</b>: She enjoys <b>painting</b>."],
  ["decide, refuse, hope, manage", "<b>+ to V1</b>: He refused <b>to pay</b>."],
  ["suggest / insist / demand / recommend that " + S, "<b>+ subject + V1</b>: I suggest that he <b>see</b> a dentist."],
  ["be / get used to " + S, "<b>+ -ing</b>: She is used to <b>driving</b> at night. But 'used to' for an old habit takes V1: We <b>used to live</b> here."]])}
{box("trap","Trap","'Suggest', 'recommend' and 'insist' never take 'to V1' after a person: ✗ He suggested me <i>to rest</i>. ✓ He suggested that I <b>rest</b>.")}

<h2>3. Agreement when the subject is hidden</h2>
{ul(["Cover the words between the subject and the verb: The colour <s>of these curtains</s> <b>is</b> bright.",
     f"<b>which / who / that</b> takes the number of the noun before it {S}: 'the rules which <b>were</b> changed', 'the rule which <b>was</b> changed'.",
     f"<b>Fractions and percentages</b> follow the noun after 'of' {S}: Two-thirds of the milk <b>is</b> sour. Two-thirds of the apples <b>are</b> sour.",
     "<b>There is / are</b> looks ahead: There <b>are</b> two pens and a book on the desk.",
     "<b>Many a</b> + singular noun + singular verb: Many a player <b>has</b> tried this shot."])}

<h2>4. Modals</h2>
{table(["Pattern", "Meaning", "Example"], [
  ["modal + V1", "plain use", "He <b>can swim</b> (not 'can swims' or 'can to swim')."],
  ["should have + V3", "it was right, but it was not done", "You <b>should have locked</b> the gate."],
  ["must have + V3", "I am almost sure it happened", "The ground is wet; it <b>must have rained</b>."],
  ["could have + V3", "it was possible, but it did not happen", "We <b>could have won</b> that match."],
  ["need not have + V3", "it was done, but it was not necessary", "You <b>need not have cooked</b>; we had eaten."]])}
{box("trap","Trap","'should of', 'must of' and 'could had' are always wrong. After a modal the word is <b>have</b>.")}

<h2>5. Conditionals</h2>
{svg_shift([("If + V1 (rains)", "will + V1"), ("If + V2 / were", "would + V1"), ("If + had + V3", "would have + V3"), ("Had + subject + V3", "would have + V3")], ("If-part", "Result part"))}
{ul(["Read the result part first. It tells you which form the if-part must take.",
     f"The if-part can drop 'if' and begin with <b>Had / Were / Should</b> {S}: <b>Had</b> I seen the board, I <b>would have stopped</b>."])}
{box("trap","Trap","'Would' does not stand in the if-part: ✗ If he <i>would come</i>, I would help. ✓ If he <b>came</b>, I would help.")}

<h2>6. Fixed prepositions</h2>
{vocab(["Word", "Goes with"], FIX, 2, True)}
{ul([f"Some verbs take <b>no</b> preposition: ask, order, enter (a room), reach, marry, resemble, tell {S}, lack.",
     f"<b>home, abroad, upstairs, here</b> take no 'to' {S}: They went <b>abroad</b>."])}

<h2>7. Phrasal verbs and fixed phrases</h2>
{vocab(["Phrasal verb", "Meaning"], [(a, b) for a, b, c in PHR], 3)}
{ul([f"Fixed phrases must keep every word: <b>once in a lifetime</b> {S}, <b>in letter and spirit</b> {S}, <b>no laughing matter</b> {S}, <b>for all intents and purposes</b> {S}, <b>take pains</b> {S}."])}
{box("trap","Trap","The options change only the small word: look <i>over</i> / <i>after</i> / <i>into</i> the matter. Think of the meaning (investigate), then choose.")}

<h2>8. Word order</h2>
{ul([f"<b>Question inside a statement</b> {S}: I know <b>where he lives</b> (not 'where does he live').",
     f"<b>-ing or V3 phrase at the start</b> {S} must describe the subject that follows: Having finished lunch, <b>we</b> left (not 'the bill was paid').",
     f"<b>not + to V1</b> {S}: He warned us <b>not to touch</b> the wire.",
     "<b>Never, seldom, rarely, only then, not only</b> at the start → helping verb before the subject: Never <b>have I</b> seen such rain.",
     "<b>enough</b> comes after an adjective but before a noun: <b>tall enough</b>, <b>enough time</b>."])}

<h2>9. Parallelism</h2>
{ul([f"Items joined by <b>and, or, but, than</b> take the same form {S}: He likes <b>reading</b> and <b>painting</b>.",
     "Pairs match on both sides: <b>not only … but also, either … or, both … and</b>: She is both <b>kind</b> and <b>brave</b>.",
     f"<b>the + comparative, the + comparative</b> {S}: The <b>earlier</b> you start, the <b>sooner</b> you finish."])}

<h2>10. Extra words</h2>
{table(["Wordy", "Better"], [
  ["proceed <i>forward</i> " + S + " / merge <i>together</i> " + S, "<b>proceed</b> / <b>merge</b>"],
  ["Since he was ill, <i>so</i> he slept " + S, "<b>Since</b> he was ill, he slept (one joining word)"],
  ["<i>Although</i> he tried, <i>but</i> he failed", "<b>Although</b> he tried, he failed"],
  ["<i>past</i> history / <i>free</i> gift / <i>final</i> conclusion", "<b>history / gift / conclusion</b>"],
  ["more <i>preferable</i> / most <i>unique</i>", "<b>preferable / unique</b>"]])}
{box("trick","Quick check","If two options are both correct in grammar, the <b>shorter</b> one is usually the answer: 'will have the effect of increasing' → 'will increase' " + S + ".")}

<h2>11. When 'No improvement' is right</h2>
{ul(["You read the sentence twice, tested verb, preposition, order and extra words, and found no fault.",
     "Every option changes a fixed phrase or adds a new mistake.",
     "The part looks strange but follows a rule: 'Had I known', 'lest he should', 'not only did he', 'the sooner the better'."])}
{box("trap","Trap","Do not change a correct part only because an option 'sounds better'. An improvement must repair a <b>fault</b> or remove an <b>extra word</b>.")}

<h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["An option repairs one fault and adds another", "Read the full sentence again with your choice"],
  ["Changing the meaning of the sentence", "The new part must say the same thing"],
  ["Looking only at the underlined words", "The clue is in the part that is not underlined"],
  ["Never marking 'No improvement'", "It is a real answer; use the tests in section 11"]])}

<h2>Solved examples</h2>
{examples(EX, "en")}

<h2>Practice questions</h2>
<p>Choose the best replacement for the underlined part.</p>
{practice_mcq(PR, "en")}

<h2>Time strategy</h2>
{ul(["Name the fault in the first reading and go straight to the option that repairs it. Fixed prepositions and phrasal verbs should take 10 seconds.",
     "Between two close options, check the verb form first, then the preposition, then the meaning.",
     "No fault found in 40 seconds? 'No improvement' is a sensible choice."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL Tier 1:</b> 94 शिफ्ट (2025 और 2026) में 156 प्रश्न, लगभग <b>हर शिफ्ट में 1–2</b>। "
 "<b>SSC CHSL Tier 1:</b> 84 शिफ्ट (2022–2025) में 200 प्रश्न, लगभग <b>हर शिफ्ट में 2–3</b>। "
 "वाक्य का एक भाग रेखांकित होता है; आपको वह विकल्प चुनना है जो उसकी जगह आए, या 'No improvement'। लक्ष्य समय: <b>25–35 सेकंड</b>।")}
<p>{S} = यह शब्द, वाक्यांश या नियम असली SSC पेपर (CGL 2025, MTS 2025 या GD 2026) में पूछा गया है।</p>

<h2>5-चरण विधि</h2>
{steps(["<b>पूरा वाक्य</b> पढ़िए। जो भाग रेखांकित नहीं है वह हमेशा सही होता है, इसलिए संकेत वहीं है: समय का शब्द, कर्ता, सूची या 'if'।",
        "विकल्प देखने से पहले तय कीजिए कि <b>गलती क्या है</b>: क्रिया, preposition, शब्द क्रम या फालतू शब्द?",
        "विकल्पों को आपस में मिलाइए और केवल <b>जहाँ वे अलग हैं</b> वही जगह देखिए।",
        "जो विकल्प एक गलती सुधारकर दूसरी जोड़ दे, उसे काट दीजिए।",
        "चुना हुआ विकल्प रखकर पूरा वाक्य एक बार पढ़िए। चरण 2 में कोई गलती नहीं मिली तो 'No improvement' चुनिए।"])}

<h2>1. विकल्पों की तुलना कैसे करें</h2>
{box("key","केवल अंतर देखिए", COMPARE_Q)}
{table(["विकल्प", "अंतर क्या है", "नतीजा"], [
  ["(a) been suffering from", "-ing ✓, from ✓", "<b>सही</b>"],
  ["(b) been suffering with", "-ing ✓, with ✗", "क्रिया सुधारी, preposition बिगाड़ा"],
  ["(c) suffering from", "'been' गायब है", "'has suffering' कोई क्रिया रूप नहीं है"],
  ["(d) No improvement", "'been suffer' ✗", "has been के बाद यहाँ V-ing चाहिए"]])}
{box("trick","त्वरित जाँच","विकल्प अक्सर <b>दो</b> जगह अलग होते हैं। जिस जगह आप पक्के हैं उसे पहले तय कीजिए; दो विकल्प एक साथ हट जाएँगे।")}

<h2>2. Tense और क्रिया का रूप</h2>
{table(["वाक्य में संकेत", "रेखांकित भाग में क्या चाहिए"], [
  ["yesterday, last week, in 2019, ago " + S, "Simple past: The team <b>won</b> last week ('has won' नहीं)।"],
  ["दो भूतकाल की घटनाएँ, एक पहले की " + S, "पहले वाली = <b>had + V3</b>: The train <b>had left</b> before we came."],
  ["by next month, by 2030", "<b>will have + V3</b>: They <b>will have finished</b> the road by next month."],
  ["know, like, own, belong, believe " + S, "-ing रूप नहीं: I <b>own</b> two bicycles ('am owning' नहीं)।"],
  ["avoid, enjoy, admit, finish, mind " + S, "<b>+ -ing</b>: She enjoys <b>painting</b>."],
  ["decide, refuse, hope, manage", "<b>+ to V1</b>: He refused <b>to pay</b>."],
  ["suggest / insist / demand / recommend that " + S, "<b>+ कर्ता + V1</b>: I suggest that he <b>see</b> a dentist."],
  ["be / get used to " + S, "<b>+ -ing</b>: She is used to <b>driving</b> at night. पर पुरानी आदत वाले 'used to' के बाद V1: We <b>used to live</b> here."]])}
{box("trap","जाल","'Suggest', 'recommend' और 'insist' के साथ व्यक्ति के बाद 'to V1' नहीं आता: ✗ He suggested me <i>to rest</i>. ✓ He suggested that I <b>rest</b>.")}

<h2>3. कर्ता छिपा हो तो क्रिया का मेल</h2>
{ul(["कर्ता और क्रिया के बीच के शब्द ढक दीजिए: The colour <s>of these curtains</s> <b>is</b> bright.",
     f"<b>which / who / that</b> अपने से पहले वाली संज्ञा का वचन लेता है {S}: 'the rules which <b>were</b> changed', 'the rule which <b>was</b> changed'।",
     f"<b>भिन्न और प्रतिशत</b> में क्रिया 'of' के बाद वाली संज्ञा से मिलती है {S}: Two-thirds of the milk <b>is</b> sour. Two-thirds of the apples <b>are</b> sour.",
     "<b>There is / are</b> में आगे की संज्ञा देखिए: There <b>are</b> two pens and a book on the desk.",
     "<b>Many a</b> + एकवचन संज्ञा + एकवचन क्रिया: Many a player <b>has</b> tried this shot."])}

<h2>4. Modals</h2>
{table(["रचना", "अर्थ", "उदाहरण"], [
  ["modal + V1", "सामान्य प्रयोग", "He <b>can swim</b> ('can swims' या 'can to swim' नहीं)।"],
  ["should have + V3", "करना चाहिए था, पर किया नहीं", "You <b>should have locked</b> the gate."],
  ["must have + V3", "लगभग पक्का है कि हुआ होगा", "The ground is wet; it <b>must have rained</b>."],
  ["could have + V3", "हो सकता था, पर हुआ नहीं", "We <b>could have won</b> that match."],
  ["need not have + V3", "किया गया, पर ज़रूरत नहीं थी", "You <b>need not have cooked</b>; we had eaten."]])}
{box("trap","जाल","'should of', 'must of' और 'could had' हमेशा गलत हैं। modal के बाद <b>have</b> आता है।")}

<h2>5. शर्त वाले वाक्य (Conditionals)</h2>
{svg_shift([("If + V1 (rains)", "will + V1"), ("If + V2 / were", "would + V1"), ("If + had + V3", "would have + V3"), ("Had + subject + V3", "would have + V3")], ("If वाला भाग", "परिणाम वाला भाग"))}
{ul(["पहले परिणाम वाला भाग पढ़िए। वही बताता है कि if वाले भाग में कौन-सा रूप आएगा।",
     f"if हटाकर वाक्य <b>Had / Were / Should</b> से भी शुरू हो सकता है {S}: <b>Had</b> I seen the board, I <b>would have stopped</b>."])}
{box("trap","जाल","if वाले भाग में 'would' नहीं आता: ✗ If he <i>would come</i>, I would help. ✓ If he <b>came</b>, I would help.")}

<h2>6. तय Prepositions</h2>
{vocab(["शब्द", "साथ में"], FIX, 2, True)}
{ul([f"कुछ क्रियाओं के बाद preposition <b>नहीं</b> आता: ask, order, enter (a room), reach, marry, resemble, tell {S}, lack।",
     f"<b>home, abroad, upstairs, here</b> से पहले 'to' नहीं {S}: They went <b>abroad</b>."])}

<h2>7. Phrasal verbs और तय वाक्यांश</h2>
{vocab(["Phrasal verb", "अर्थ"], [(a, c) for a, b, c in PHR], 3)}
{ul([f"तय वाक्यांश का हर शब्द वैसा ही रहता है: <b>once in a lifetime</b> {S}, <b>in letter and spirit</b> {S}, <b>no laughing matter</b> {S}, <b>for all intents and purposes</b> {S}, <b>take pains</b> {S}।"])}
{box("trap","जाल","विकल्पों में केवल छोटा शब्द बदलता है: look <i>over</i> / <i>after</i> / <i>into</i> the matter। पहले अर्थ सोचिए (जाँच करना), फिर चुनिए।")}

<h2>8. शब्द क्रम</h2>
{ul([f"<b>कथन के भीतर प्रश्न</b> {S}: I know <b>where he lives</b> ('where does he live' नहीं)।",
     f"<b>शुरू में -ing या V3 वाक्यांश</b> {S} आगे आने वाले कर्ता के बारे में होना चाहिए: Having finished lunch, <b>we</b> left ('the bill was paid' नहीं)।",
     f"<b>not + to V1</b> {S}: He warned us <b>not to touch</b> the wire.",
     "<b>Never, seldom, rarely, only then, not only</b> शुरू में हों → सहायक क्रिया कर्ता से पहले: Never <b>have I</b> seen such rain.",
     "<b>enough</b> विशेषण के बाद पर संज्ञा से पहले आता है: <b>tall enough</b>, <b>enough time</b>."])}

<h2>9. समान रूप (Parallelism)</h2>
{ul([f"<b>and, or, but, than</b> से जुड़े भाग एक ही रूप में होते हैं {S}: He likes <b>reading</b> and <b>painting</b>.",
     "जोड़ों में दोनों ओर एक जैसा रूप: <b>not only … but also, either … or, both … and</b>: She is both <b>kind</b> and <b>brave</b>.",
     f"<b>the + comparative, the + comparative</b> {S}: The <b>earlier</b> you start, the <b>sooner</b> you finish."])}

<h2>10. फालतू शब्द</h2>
{table(["फालतू शब्द के साथ", "सही"], [
  ["proceed <i>forward</i> " + S + " / merge <i>together</i> " + S, "<b>proceed</b> / <b>merge</b>"],
  ["Since he was ill, <i>so</i> he slept " + S, "<b>Since</b> he was ill, he slept (एक ही जोड़ने वाला शब्द)"],
  ["<i>Although</i> he tried, <i>but</i> he failed", "<b>Although</b> he tried, he failed"],
  ["<i>past</i> history / <i>free</i> gift / <i>final</i> conclusion", "<b>history / gift / conclusion</b>"],
  ["more <i>preferable</i> / most <i>unique</i>", "<b>preferable / unique</b>"]])}
{box("trick","त्वरित जाँच","दो विकल्प व्याकरण में सही हों तो अक्सर <b>छोटा</b> वाला उत्तर होता है: 'will have the effect of increasing' → 'will increase' " + S + "।")}

<h2>11. 'No improvement' कब सही है</h2>
{ul(["वाक्य दो बार पढ़ा, क्रिया, preposition, क्रम और फालतू शब्द जाँचे, और कोई गलती नहीं मिली।",
     "हर विकल्प किसी तय वाक्यांश को बदल रहा है या नई गलती जोड़ रहा है।",
     "भाग अजीब लगता है पर नियम से सही है: 'Had I known', 'lest he should', 'not only did he', 'the sooner the better'।"])}
{box("trap","जाल","सही भाग को केवल इसलिए मत बदलिए कि कोई विकल्प 'सुनने में अच्छा' लगता है। सुधार वही है जो <b>गलती</b> ठीक करे या <b>फालतू शब्द</b> हटाए।")}

<h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["विकल्प एक गलती सुधारकर दूसरी जोड़ देता है", "चुने विकल्प के साथ पूरा वाक्य फिर पढ़िए"],
  ["वाक्य का अर्थ बदल जाना", "नए भाग का अर्थ वही रहना चाहिए"],
  ["केवल रेखांकित शब्द देखना", "संकेत उस भाग में है जो रेखांकित नहीं है"],
  ["'No improvement' कभी न चुनना", "यह भी असली उत्तर होता है; भाग 11 की जाँच कीजिए"]])}

<h2>हल उदाहरण</h2>
{examples(EX, "hi")}

<h2>अभ्यास प्रश्न</h2>
<p>रेखांकित भाग की जगह सबसे सही विकल्प चुनिए।</p>
{practice_mcq(PR, "hi")}

<h2>समय रणनीति</h2>
{ul(["पहली बार पढ़ने में गलती पहचानिए और सीधे उसे सुधारने वाले विकल्प पर जाइए। तय preposition और phrasal verb वाले प्रश्न 10 सेकंड के हैं।",
     "दो मिलते-जुलते विकल्पों में पहले क्रिया का रूप, फिर preposition, फिर अर्थ जाँचिए।",
     "40 सेकंड में कोई गलती न मिले तो 'No improvement' चुनना ठीक है।"])}
"""

CHAPTER = {
  "slug": "sentence-improvement", "subject": "english",
  "title": {"en": "Sentence Improvement — Tricky Notes", "hi": "वाक्य सुधार (Sentence Improvement) — ट्रिकी नोट्स"},
  "sub": {"en": "How to compare options, tense, modals, conditionals, fixed prepositions, phrasal verbs, word order, parallelism, extra words and when 'No improvement' is right",
          "hi": "विकल्पों की तुलना, tense, modals, शर्त वाले वाक्य, तय prepositions, phrasal verbs, शब्द क्रम, समान रूप, फालतू शब्द और 'No improvement' कब सही है"},
  "en": tidy(EN), "hi": tidy(HI), "dense": ("en", "hi"),
  "test": "ssc-cgl-sentence-improvement-questions.html",
  "notes": "sentence-improvement-notes.html", "hub": {"section": "english", "name": "Sentence Improvement", "icon": "🛠️"},
  "caption": {"en": ["Compare only the place where the options differ",
                     "Result has 'would have' → if-part has 'had + V3'",
                     "conducive TO · replete WITH · confident OF",
                     "No fault found? 'No improvement' is a real answer"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Improve the part in CAPITALS: My uncle HAS BOUGHT this car in 2019.",
           "hi": "CAPITALS वाला भाग सुधारिए: My uncle HAS BOUGHT this car in 2019."},
     "o": ["had been buying", "bought", "buys", "No improvement"], "a": 1, "e": "A finished past time (in 2019) takes the simple past → bought."},
    {"q": {"en": "Improve the part in CAPITALS: The guard prevented the boys TO ENTER the hall.",
           "hi": "CAPITALS वाला भाग सुधारिए: The guard prevented the boys TO ENTER the hall."},
     "o": ["to entering", "enter into", "from entering", "No improvement"], "a": 2, "e": "prevent someone from + -ing."},
    {"q": {"en": "Improve the part in CAPITALS: She sings better than ANY OTHER GIRL in her class.",
           "hi": "CAPITALS वाला भाग सुधारिए: She sings better than ANY OTHER GIRL in her class."},
     "o": ["any girl", "all other girl", "any others girl", "No improvement"], "a": 3, "e": "'Any other' leaves her out of the comparison, so the sentence is already right."}],
}
