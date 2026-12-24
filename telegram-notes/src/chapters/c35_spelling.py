import re
from lib import *

S = STAR
# words asked in real papers; the second list was asked through its misspelt form (key = right spelling)
ASKED = ["privilege|priviledge", "supersede", "indispensable|indispensible", "obfuscate|obfescate", "occasionally|occassionally", "meteorology", "embarrassment", "camouflage", "rendezvous", "surveillance",
         "bureaucracy", "serendipitous", "autonomy", "circadian", "innocuous", "expunge", "blatant", "myriad", "irascible", "volatility|volatelity", "germane", "acquaintance", "imbroglio",
         "hegemony", "histrionic", "fascination", "criticism", "excessive", "pernicious", "silhouette", "existence", "ostentatious", "governance", "inevitable", "nauseous", "quagmire", "indigenous",
         "opulence", "millionaire", "conscious", "nonchalant", "compatible", "necessary", "sobriquet", "illegally", "suspension", "occurrence", "unanimous", "treacherous", "exaggerate", "yachtsman",
         "committee", "rescind", "professional", "ambience", "resilience", "endurance", "egregious", "miscellaneous", "indelible", "deference", "restaurant", "subterranean", "juvenile", "acknowledge",
         "trepidation", "labyrinth", "pronunciation", "soliloquy", "resplendent", "obsolete", "rigorous", "ulterior", "consensus", "lieutenant", "sacrifice", "unscrupulous", "wretchedness", "embezzlement",
         "perseverance", "mnemonic", "independence", "inadvertent|inadvertant", "conscientious|consciencious", "quintessence|quintessance", "onomatopoeia|onomatopiea", "gratuitous|gratitous",
         "retribution|retribyution", "melodies", "sycophant", "aberration", "phlegmatic", "epitome", "acquiescence", "assassinate", "truculent", "ludicrous", "lineage", "maudlin"]
_A = {a.split("|")[0] for a in ASKED}
ASKED = [a.split("|")[-1] for a in ASKED]

def w(x):                       # "nece[ss]ary" -> tricky letters in bold orange, a star if asked
    plain = x.replace("[", "").replace("]", "")
    out = re.sub(r"\[(.+?)\]", r'<b style="color:#c2410c">\1</b>', x)
    return out + (f" {S}" if plain in _A else "")

def vt(rows, lang, pairs=2):
    return vocab(["Word", "Meaning"] if lang == "en" else ["शब्द", "अर्थ"], [(w(a), e if lang == "en" else h) for a, e, h in rows], pairs=pairs, first_bold=False)

IE = [("bel[ie]ve", "accept as true", "विश्वास करना"), ("ach[ie]ve", "gain by effort", "प्राप्त करना"), ("n[ie]ce", "brother's or sister's daughter", "भतीजी, भांजी"), ("s[ie]ge", "surrounding of a fort", "घेराबंदी"),
      ("rec[ei]ve", "get", "पाना"), ("dec[ei]ve", "cheat", "धोखा देना"), ("c[ei]ling", "inner roof", "भीतरी छत"), ("rec[ei]pt", "proof of payment", "रसीद"),
      ("n[ei]ghbour", "one living next door", "पड़ोसी"), ("fr[ei]ght", "goods carried", "माल, माल-भाड़ा"), ("surv[ei]llance", "close watch", "निगरानी"), ("h[ei]r", "one who inherits", "उत्तराधिकारी"),
      ("s[ei]ze", "take by force", "छीनना, पकड़ना"), ("w[ei]rd", "very strange", "अजीब"), ("prot[ei]n", "body-building food", "प्रोटीन"), ("l[ei]sure", "free time", "अवकाश, फुर्सत"),
      ("for[ei]gn", "of another country", "विदेशी"), ("forf[ei]t", "lose as a penalty", "दंड के रूप में खो देना"), ("consc[ie]nce", "sense of right and wrong", "अंतरात्मा"), ("suffic[ie]nt", "enough", "पर्याप्त")]
DOUBLE = [("a[cc]o[mm]odate", "have room for", "जगह देना"), ("co[mm]i[tt]ee", "a chosen working group", "समिति"), ("emba[rr]a[ss]ment", "shame, awkward feeling", "शर्मिंदगी"), ("po[ss]e[ss]ion", "a thing owned", "स्वामित्व, अपनी वस्तु"),
          ("a[ss]a[ss]inate", "murder a leader", "नेता की हत्या करना"), ("o[cc]u[rr]ence", "an event", "घटना"), ("mi[ll]e[nn]ium", "a thousand years", "सहस्राब्दी"), ("a[dd]re[ss]", "place where one lives", "पता"),
          ("ne[c]e[ss]ary", "needed", "आवश्यक"), ("o[cc]a[s]iona[ll]y", "sometimes", "कभी-कभी"), ("pro[f]e[ss]ional", "of a job, expert", "पेशेवर"), ("exa[gg]erate", "make bigger than true", "बढ़ा-चढ़ाकर कहना"),
          ("mi[ll]io[n]aire", "a very rich person", "लखपति, करोड़पति"), ("questio[nn]aire", "a list of questions", "प्रश्नावली"), ("ha[r]a[ss]", "trouble again and again", "परेशान करना"), ("di[s]a[pp]oint", "fail to meet one's hopes", "निराश करना"),
          ("re[c]o[mm]end", "suggest as good", "सिफ़ारिश करना"), ("para[ll]e[l]", "side by side, never meeting", "समानांतर"), ("a[b]e[rr]ation", "a change from the normal", "असामान्यता"), ("e[x]ce[ss]ive", "too much", "अत्यधिक")]
SILENT = [("[k]nowledge", "what one knows", "ज्ञान"), ("ac[k]nowledge", "admit, accept", "स्वीकार करना"), ("s[c]issors", "a cutting tool", "कैंची"), ("res[c]ind", "cancel a law or order", "रद्द करना"),
          ("de[b]t", "money owed", "कर्ज़"), ("su[b]tle", "hard to notice", "सूक्ष्म"), ("[p]neumonia", "a lung disease", "निमोनिया"), ("[m]nemonic", "a memory aid", "याद रखने की युक्ति"),
          ("autum[n]", "the season after summer", "पतझड़"), ("condem[n]", "criticise strongly", "निंदा करना"), ("r[h]yt[h]m", "a regular beat", "लय"), ("ex[h]ibition", "a public show", "प्रदर्शनी"),
          ("mor[t]gage", "a loan on property", "गिरवी"), ("[w]retchedness", "misery", "दुर्दशा"), ("p[h]legmatic", "calm, not excited", "शांत स्वभाव का"), ("ya[ch]tsman", "one who sails a yacht", "नौका चालक"),
          ("g[u]arantee", "a firm promise", "गारंटी"), ("l[ieu]tenant", "an army officer", "लेफ़्टिनेंट")]
ABLE = [("notic[eable]", "easily seen", "ध्यान देने योग्य"), ("manag[eable]", "that can be controlled", "संभालने योग्य"), ("indispens[able]", "absolutely necessary", "अनिवार्य"), ("inevit[able]", "sure to happen", "अवश्यंभावी"),
        ("irrit[able]", "easily annoyed", "चिड़चिड़ा"), ("vulner[able]", "easily hurt", "असुरक्षित"), ("irresist[ible]", "too strong to refuse", "जिसे रोका न जा सके"), ("access[ible]", "easy to reach", "सुलभ"),
        ("irasc[ible]", "easily angered", "क्रोधी"), ("compat[ible]", "able to exist together", "अनुकूल"), ("indel[ible]", "that cannot be removed", "अमिट"), ("respons[ible]", "having a duty", "ज़िम्मेदार")]
ANCE = [("acquaint[ance]", "a person one knows a little", "परिचित"), ("endur[ance]", "power to bear", "सहनशक्ति"), ("govern[ance]", "act of governing", "शासन"), ("mainten[ance]", "keeping in good order", "रखरखाव"),
        ("persever[ance]", "steady effort", "लगन"), ("hindr[ance]", "something that blocks", "रुकावट"), ("import[ance]", "great value", "महत्त्व"), ("ignor[ance]", "lack of knowledge", "अज्ञान"),
        ("exist[ence]", "being alive or real", "अस्तित्व"), ("resili[ence]", "power to recover", "लचीलापन"), ("opul[ence]", "great wealth", "वैभव"), ("defer[ence]", "respect", "आदर"),
        ("ambi[ence]", "mood of a place", "माहौल"), ("independ[ence]", "freedom", "स्वतंत्रता"), ("acqui[escence]", "silent agreement", "मौन सहमति"), ("quintess[ence]", "the perfect example", "सार, उत्तम नमूना")]
CESE = [("advi[c]e", "opinion given (noun)", "सलाह"), ("advi[s]e", "give an opinion (verb)", "सलाह देना"), ("practi[c]e", "repeated work (noun)", "अभ्यास"), ("practi[s]e", "do again and again (verb)", "अभ्यास करना"),
        ("licen[c]e", "a permit (noun)", "लाइसेंस"), ("licen[s]e", "give a permit (verb)", "अनुमति देना"), ("devi[c]e", "a tool (noun)", "यंत्र"), ("devi[s]e", "plan, invent (verb)", "युक्ति निकालना"),
        ("prophe[c]y", "a prediction (noun)", "भविष्यवाणी"), ("prophe[s]y", "predict (verb)", "भविष्यवाणी करना")]
MOST = [("bur[eau]cracy", "rule by officials", "नौकरशाही"), ("camou[fl]age", "hiding by colour or shape", "छद्मावरण"), ("con[s]ensus", "general agreement", "आम सहमति"), ("cons[cious]", "awake, aware", "सचेत"), ("consci[ent]ious", "careful about duty", "कर्तव्यनिष्ठ"),
        ("cri[tic]ism", "finding faults", "आलोचना"), ("egre[gi]ous", "shockingly bad", "अत्यंत बुरा"), ("embe[zz]lement", "stealing money in one's charge", "गबन"), ("epitom[e]", "a perfect example", "आदर्श नमूना"),
        ("fa[sc]ination", "strong attraction", "आकर्षण"), ("germ[a]ne", "relevant", "प्रासंगिक"), ("gratu[it]ous", "unnecessary; free", "अकारण; मुफ़्त"), ("heg[e]mony", "control by one group", "वर्चस्व"),
        ("histr[io]nic", "too dramatic", "नाटकीय"), ("i[ll]ega[ll]y", "against the law", "गैरकानूनी ढंग से"), ("imbro[gl]io", "a confused situation", "उलझन"), ("inadvert[e]nt", "not intended", "अनजाने में हुआ"),
        ("indi[ge]nous", "native", "देशज, मूल"), ("i[nn]o[c]uous", "harmless", "अहानिकर"), ("juv[e]nile", "young", "किशोर"), ("lab[y]rinth", "a maze", "भूलभुलैया"),
        ("lin[ea]ge", "family line", "वंश"), ("lud[i]crous", "so silly as to be funny", "हास्यास्पद"), ("m[au]dlin", "tearfully sentimental", "अति भावुक"), ("mel[o]d[ies]", "tunes", "धुनें"),
        ("met[eo]rology", "study of weather", "मौसम विज्ञान"), ("mi[sc]e[ll]aneous", "of many kinds", "विविध"), ("m[y]riad", "a very large number", "असंख्य"), ("naus[eo]us", "feeling sick", "मिचली वाला"),
        ("non[ch]alant", "calm and carefree", "बेफ़िक्र"), ("obfu[sc]ate", "make unclear", "अस्पष्ट करना"), ("onomatop[oei]a", "a word that copies a sound", "ध्वनि-अनुकरण शब्द"), ("ostenta[ti]ous", "showy", "दिखावटी"),
        ("perni[ci]ous", "very harmful", "हानिकारक"), ("privil[e]ge", "a special right", "विशेषाधिकार"), ("pro[nun]ciation", "way of speaking a word", "उच्चारण"), ("quagm[i]re", "soft wet land; a difficulty", "दलदल; मुश्किल"),
        ("rende[z]vous", "a meeting by plan", "तय मुलाक़ात"), ("resplend[e]nt", "shining", "देदीप्यमान"), ("rest[au]rant", "an eating place", "भोजनालय"), ("retri[bu]tion", "deserved punishment", "दंड, प्रतिशोध"),
        ("rig[or]ous", "strict, thorough", "कठोर"), ("sacr[i]fice", "giving up something", "बलिदान"), ("serendip[i]tous", "happening by lucky chance", "सुखद संयोग से हुआ"), ("si[lh]ouette", "a dark outline", "छायाकृति"),
        ("sobri[que]t", "a nickname", "उपनाम"), ("soli[lo]quy", "speaking to oneself on stage", "स्वगत कथन"), ("subte[rr]anean", "underground", "भूमिगत"), ("super[s]ede", "take the place of", "स्थान लेना"),
        ("suspen[s]ion", "stopping for a time", "निलंबन"), ("s[y]co[ph]ant", "a flatterer", "चापलूस"), ("tr[ea]cherous", "not to be trusted", "विश्वासघाती"), ("trepid[a]tion", "fear", "घबराहट"),
        ("tru[cu]lent", "ready to fight", "झगड़ालू"), ("[un]an[i]mous", "agreed by all", "सर्वसम्मत"), ("unscrup[u]lous", "without morals", "बेईमान"), ("vol[a]tility", "quick change", "अस्थिरता"), ("bl[a]tant", "open and shameless", "खुल्लमखुल्ला")]
TOTAL = sum(map(len, (IE, DOUBLE, SILENT, ABLE, ANCE, CESE, MOST)))

EX = [
 ("Find the misspelt word", "गलत वर्तनी खोजिए", "Which word is misspelt?", ["recommend", "successful", "begining", "disappear"],
  "be<b>gin</b> ends in one vowel + one consonant and the stress is on 'gin', so double the n: begi<b>nn</b>ing → <b>(c)</b>.",
  "be<b>gin</b> में अंत में एक स्वर + एक व्यंजन है और ज़ोर 'gin' पर है, इसलिए n दो बार: begi<b>nn</b>ing → <b>(c)</b>।"),
 ("Find the correct spelling", "सही वर्तनी खोजिए", "Which spelling is correct?", ["concieve", "greive", "recieve", "perceive"],
  "After c write <b>ei</b>: conceive, receive, per<b>cei</b>ve. After other letters write ie: grieve → <b>(d)</b>.",
  "c के बाद <b>ei</b>: conceive, receive, per<b>cei</b>ve। बाकी अक्षरों के बाद ie: grieve → <b>(d)</b>।"),
 ("Stress decides the double letter", "ज़ोर से दोहरा अक्षर तय", "Which word is spelt correctly?", ["offerred", "referred", "visitting", "occured"],
  "re<b>fer</b> and oc<b>cur</b> have the stress at the end → double r: refe<b>rr</b>ed, occu<b>rr</b>ed. <b>O</b>ffer and <b>vi</b>sit do not: offered, visiting → <b>(b)</b>.",
  "re<b>fer</b> और oc<b>cur</b> में ज़ोर अंत पर है → r दो बार: refe<b>rr</b>ed, occu<b>rr</b>ed। <b>O</b>ffer और <b>vi</b>sit में नहीं: offered, visiting → <b>(b)</b>।"),
 ("Underlined word in a sentence", "वाक्य में रेखांकित शब्द", "The two friends had an <u>arguement</u> over the bill.", ["argumant", "argument", "arguemant", "No replacement required"],
  "argue drops its e: arg<b>um</b>ent → <b>(b)</b>.", "argue का e हट जाता है: arg<b>um</b>ent → <b>(b)</b>।"),
 ("One wrong word in a sentence", "वाक्य में एक गलत शब्द", "The <u>principal</u> gave the <u>athletes</u> a <u>spacious</u> room for their <u>equiptment</u>. Which underlined word is misspelt?", ["equiptment", "spacious", "athletes", "principal"],
  "equip + ment = <b>equipment</b>, with no t in between → <b>(a)</b>.", "equip + ment = <b>equipment</b>, बीच में t नहीं → <b>(a)</b>।"),
 ("-ce or -se", "-ce या -se", "Choose the British spelling: You need a driving ____ before you can take the car out.", ["license", "licence", "lisence", "licance"],
  "After 'a driving' we need a noun, and in British spelling the noun has <b>c</b>: licen<b>c</b>e → <b>(b)</b>. 'License' is the verb.",
  "'a driving' के बाद noun चाहिए, और British वर्तनी में noun में <b>c</b> होता है: licen<b>c</b>e → <b>(b)</b>। 'License' verb है।"),
]
PR = [
 ("Which word is misspelt?", ["calendar", "grammar", "seperate", "similar"], 2, "sep<b>a</b>rate", "sep<b>a</b>rate"),
 ("Which spelling is correct?", ["definitely", "definately", "definitly", "defanitely"], 0, "de + finite + ly", "de + finite + ly"),
 ("Which word is misspelt?", ["foreign", "leisure", "height", "wierd"], 3, "w<b>ei</b>rd is an exception", "w<b>ei</b>rd अपवाद है"),
 ("Which spelling is correct?", ["accomodation", "accommodation", "acommodation", "accommadation"], 1, "double c, double m", "दो c, दो m"),
 ("He was asked to <u>proceed</u> to the next counter.", ["procede", "proseed", "preceed", "No replacement required"], 3, "only succeed, proceed, exceed have -ceed", "केवल succeed, proceed, exceed में -ceed"),
 ("Which word is misspelt?", ["visible", "edible", "comfortible", "terrible"], 2, "comfort + <b>able</b>", "comfort + <b>able</b>"),
 ("Which spelling is correct?", ["maintenance", "maintainance", "maintenence", "maintainence"], 0, "maint<b>en</b>ance", "maint<b>en</b>ance"),
 ("Which word is misspelt?", ["psychology", "goverment", "February", "library"], 1, "gover<b>n</b> + ment", "gover<b>n</b> + ment"),
 ("The match was <u>truely</u> exciting.", ["truley", "trully", "truly", "No replacement required"], 2, "true drops its e", "true का e हट जाता है"),
 ("Which spelling is correct?", ["rythm", "rhythm", "rhythem", "rythem"], 1, "<b>rh</b>y + <b>th</b>m", "<b>rh</b>y + <b>th</b>m"),
]

UK = [["colour, honour, labour", "color, honor, labor"], ["centre, theatre, litre", "center, theater, liter"], ["travelled, cancelled", "traveled, canceled"], ["defence, offence, pretence", "defense, offense, pretense"], ["cheque, programme, grey", "check, program, gray"], ["skilful, fulfil, enrol", "skillful, fulfill, enroll"]]

EN = f"""
{box("key","Where it comes","<b>SSC CGL Tier 1:</b> 204 questions in 94 shifts (2025 and 2026), about <b>2 per shift</b>. <b>SSC CHSL Tier 1:</b> 178 questions in 84 shifts (2022–2025), about <b>2 per shift</b>. "
 "You find the misspelt word, the correct spelling, or the right spelling for an underlined word in a sentence. Target time: <b>10–15 seconds</b>.")}
<p>{S} = asked in a real SSC paper (CGL 2025, MTS 2025 or GD 2026). The tables hold <b>{TOTAL} words</b>; the <b style="color:#c2410c">tricky letters</b> are in bold.</p>

<h2>The 4-step method</h2>
{steps(["Read what is asked: the <b>misspelt</b> word or the <b>correct</b> one. Many marks are lost here.",
        "Break the word into parts: dis + appoint, govern + ment, un + necessary.",
        "Check the weak spots only: ie/ei, double letters, a silent letter, the ending.",
        "If two spellings look right, write both on the rough sheet. The eye knows the right one."])}

<h2>1. ie or ei</h2>
{ul(["Sound 'ee': <b>i before e</b> (believe), <b>except after c</b> (receive).",
     "Sound 'ay' or 'air': always <b>ei</b> (neighbour, heir).",
     "Exceptions with ei: seize, weird, protein, caffeine. When c sounds 'sh', write <b>ie</b>: sufficient, ancient, conscience."])}
{vt(IE, "en")}

<h2>2. Double letters</h2>
{box("trick","1-1-1 rule","One vowel + one consonant at the end, stress on the <b>last</b> part → double it: admit → admi<b>tt</b>ed, prefer → prefe<b>rr</b>ed, control → contro<b>ll</b>ed. Stress not on the last part → single: enter → entered, limit → limited. British spelling still doubles <b>l</b>: trave<b>ll</b>ed.")}
{vt(DOUBLE, "en")}

<h2>3. Silent letters</h2>
{vt(SILENT, "en")}

<h2>4. -able or -ible</h2>
{ul(["A full word before it → mostly <b>-able</b>: comfortable, acceptable.",
     "Not a full word → mostly <b>-ible</b>: vis-ible, ed-ible, terr-ible.",
     "After soft c or g keep the <b>e</b>: noticeable, manageable, changeable."])}
{vt(ABLE, "en")}

<h2>5. -ance or -ence</h2>
{ul(["Verb ends in -y, -ure or -ear → <b>-ance</b>: rely → reliance, endure → endurance, appear → appearance.",
     "Verb ends in -ere, or in stressed -er or -ur → <b>-ence</b>: interfere → interference, prefer → preference, occur → occurrence. Exception: persevere → persever<b>ance</b>.",
     "Adjective in -ant gives -ance, adjective in -ent gives -ence: important, independent."])}
{vt(ANCE, "en")}

<h2>6. -ce or -se, -cede or -ceed</h2>
{box("key","Quick check","<b>C</b> for the noun, <b>S</b> for the verb. Think of 'advice' and 'advise': you can hear the difference, and the others follow it.")}
{vt(CESE, "en")}
{table(["Ending", "Words"], [["-sede", f"only <b>super[s]ede</b> {S}".replace("[s]", "s")], ["-ceed", "only <b>exceed, proceed, succeed</b>"], ["-cede", "all the others: precede, concede, recede, intercede"]])}

<h2>7. Adding an ending</h2>
{table(["Rule", "Right", "Wrong"], [
  ["Silent e goes before a vowel", "write → writing, use → usable", "writeing"],
  ["Silent e stays before a consonant", "hope → hopeful, care → careless", "hopful"],
  ["Exceptions", "argument, truly, ninth, wholly", "arguement, truely, nineth"],
  ["Consonant + y → i", "happy → happiness, melody → melodies " + S, "happyness"],
  ["-ful has one l; add -ly for two", "beautiful, beautifully", "beautifull"],
  ["-ic + ally", "basically, automatically (but publicly)", "basicly"]])}

<h2>8. British spelling is the right one in SSC</h2>
{table(["British (write this)", "American"], UK)}

<h2>9. Most-asked misspelt words</h2>
<p>Look at the coloured letters. That is where the wrong option changes the word.</p>
{vt(MOST, "en")}

<h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["Spelling by sound (pro<b>noun</b>ciation)", "Pro<b>nun</b>ciation: the 'o' of 'pronounce' goes"],
  ["Extra d in privi<b>ledg</b>e", "No 'ledge' in privi<b>leg</b>e"],
  ["con<b>c</b>ensus", "It comes from 'consent', so con<b>s</b>ensus"],
  ["'No replacement required' ignored", "The given word is sometimes right"]])}

<h2>Solved examples</h2>
{examples(EX, "en")}

<h2>Practice questions</h2>
<p>In Q5 and Q9 choose the correct spelling of the underlined word.</p>
{practice_mcq(PR, "en")}

<h2>Time strategy</h2>
{ul(["Give 10 seconds. If you are not sure, mark the word whose weak spot you cannot explain by a rule.",
     "Write 10 starred words a day by hand. Spelling is learnt by the hand, not by the eye."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL Tier 1:</b> 94 शिफ्ट (2025 और 2026) में 204 प्रश्न, लगभग <b>हर शिफ्ट में 2</b>। <b>SSC CHSL Tier 1:</b> 84 शिफ्ट (2022–2025) में 178 प्रश्न, लगभग <b>हर शिफ्ट में 2</b>। "
 "गलत वर्तनी वाला शब्द, सही वर्तनी, या वाक्य में रेखांकित शब्द की सही वर्तनी पूछते हैं। लक्ष्य समय: <b>10–15 सेकंड</b>।")}
<p>{S} = असली SSC पेपर (CGL 2025, MTS 2025 या GD 2026) में पूछा गया। तालिकाओं में <b>{TOTAL} शब्द</b> हैं; <b style="color:#c2410c">मुश्किल अक्षर</b> मोटे और रंगीन हैं।</p>

<h2>4-चरण विधि</h2>
{steps(["पहले देखिए क्या पूछा है: <b>misspelt</b> (गलत) शब्द या <b>correct</b> (सही)। कई अंक यहीं कटते हैं।",
        "शब्द को टुकड़ों में तोड़िए: dis + appoint, govern + ment, un + necessary।",
        "केवल कमज़ोर जगह जाँचिए: ie/ei, दोहरे अक्षर, मौन अक्षर, शब्द का अंत।",
        "दो वर्तनी सही लगें तो दोनों रफ़ शीट पर लिखिए। आँख सही वाली पहचान लेती है।"])}

<h2>1. ie या ei</h2>
{ul(["'ई' की ध्वनि: <b>पहले i, फिर e</b> (believe), पर <b>c के बाद ei</b> (receive)।",
     "'ए' या 'एयर' की ध्वनि: हमेशा <b>ei</b> (neighbour, heir)।",
     "ei वाले अपवाद: seize, weird, protein, caffeine। c की ध्वनि 'श' हो तो <b>ie</b>: sufficient, ancient, conscience।"])}
{vt(IE, "hi")}

<h2>2. दोहरे अक्षर (Double letters)</h2>
{box("trick","1-1-1 नियम","अंत में एक स्वर + एक व्यंजन और ज़ोर <b>आखिरी</b> हिस्से पर → व्यंजन दो बार: admit → admi<b>tt</b>ed, prefer → prefe<b>rr</b>ed, control → contro<b>ll</b>ed। ज़ोर आखिरी हिस्से पर नहीं → एक बार: enter → entered, limit → limited। British वर्तनी में <b>l</b> फिर भी दो बार: trave<b>ll</b>ed।")}
{vt(DOUBLE, "hi")}

<h2>3. मौन अक्षर (Silent letters)</h2>
{vt(SILENT, "hi")}

<h2>4. -able या -ible</h2>
{ul(["पहले पूरा शब्द हो → ज़्यादातर <b>-able</b>: comfortable, acceptable।",
     "पूरा शब्द न हो → ज़्यादातर <b>-ible</b>: vis-ible, ed-ible, terr-ible।",
     "नरम c या g के बाद <b>e</b> रखिए: noticeable, manageable, changeable।"])}
{vt(ABLE, "hi")}

<h2>5. -ance या -ence</h2>
{ul(["Verb के अंत में -y, -ure या -ear → <b>-ance</b>: rely → reliance, endure → endurance, appear → appearance।",
     "Verb के अंत में -ere, या ज़ोर वाला -er या -ur → <b>-ence</b>: interfere → interference, prefer → preference, occur → occurrence। अपवाद: persevere → persever<b>ance</b>।",
     "Adjective में -ant हो तो -ance, -ent हो तो -ence: important, independent।"])}
{vt(ANCE, "hi")}

<h2>6. -ce या -se, -cede या -ceed</h2>
{box("key","त्वरित जाँच","Noun में <b>C</b>, verb में <b>S</b>। 'advice' और 'advise' याद रखिए: इनमें अंतर सुनाई देता है, बाकी इसी के जैसे हैं।")}
{vt(CESE, "hi")}
{table(["अंत", "शब्द"], [["-sede", f"केवल <b>supersede</b> {S}"], ["-ceed", "केवल <b>exceed, proceed, succeed</b>"], ["-cede", "बाकी सब: precede, concede, recede, intercede"]])}

<h2>7. अंत में प्रत्यय जोड़ना</h2>
{table(["नियम", "सही", "गलत"], [
  ["स्वर से पहले मौन e हटता है", "write → writing, use → usable", "writeing"],
  ["व्यंजन से पहले मौन e रहता है", "hope → hopeful, care → careless", "hopful"],
  ["अपवाद", "argument, truly, ninth, wholly", "arguement, truely, nineth"],
  ["व्यंजन + y → i", "happy → happiness, melody → melodies " + S, "happyness"],
  ["-ful में एक l; -ly जुड़े तो दो", "beautiful, beautifully", "beautifull"],
  ["-ic + ally", "basically, automatically (पर publicly)", "basicly"]])}

<h2>8. SSC में British वर्तनी सही मानी जाती है</h2>
{table(["British (यही लिखिए)", "American"], UK)}

<h2>9. सबसे ज़्यादा पूछे गए शब्द</h2>
<p>रंगीन अक्षर देखिए। गलत विकल्प में यही अक्षर बदले जाते हैं।</p>
{vt(MOST, "hi")}

<h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["बोलने के हिसाब से लिखना (pro<b>noun</b>ciation)", "Pro<b>nun</b>ciation: 'pronounce' का 'o' हट जाता है"],
  ["privi<b>ledg</b>e में फ़ालतू d", "privi<b>leg</b>e में 'ledge' नहीं है"],
  ["con<b>c</b>ensus", "यह 'consent' से बना है, इसलिए con<b>s</b>ensus"],
  ["'No replacement required' को भूल जाना", "दिया हुआ शब्द कभी-कभी सही होता है"]])}

<h2>हल उदाहरण</h2>
{examples(EX, "hi")}

<h2>अभ्यास प्रश्न</h2>
<p>Q5 और Q9 में रेखांकित शब्द की सही वर्तनी चुनिए।</p>
{practice_mcq(PR, "hi")}

<h2>समय रणनीति</h2>
{ul(["10 सेकंड दीजिए। पक्का न हो तो वह शब्द चुनिए जिसकी कमज़ोर जगह किसी नियम से न समझाई जा सके।",
     "रोज़ 10 तारांकित शब्द हाथ से लिखिए। वर्तनी आँख से नहीं, हाथ से याद होती है।"])}
"""

CHAPTER = {
  "slug": "spelling-correction", "subject": "english",
  "title": {"en": "Spelling Correction — Tricky Notes", "hi": "वर्तनी (Spelling Correction) — ट्रिकी नोट्स"},
  "sub": {"en": f"ie/ei, double letters, silent letters, -able/-ible, -ance/-ence, -ce/-se and {TOTAL} words with the tricky letters marked",
          "hi": f"ie/ei, दोहरे अक्षर, मौन अक्षर, -able/-ible, -ance/-ence, -ce/-se और मुश्किल अक्षरों के साथ {TOTAL} शब्द"},
  "en": tidy(EN), "hi": tidy(HI), "dense": ("en", "hi"),
  "test": "ssc-cgl-spelling-correction-questions.html",
  "notes": "spelling-correction-notes.html", "hub": {"section": "english", "name": "Spelling Correction", "icon": "✍️"},
  "caption": {"en": ["i before e, except after c: believe, receive",
                     "Necessary = one c, double s",
                     "Noun has c, verb has s: advice / advise",
                     "Only supersede ends in -sede"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Which word is spelt correctly?", "hi": "किस शब्द की वर्तनी सही है?"},
     "o": ["Tommorow", "Tomorrow", "Tomorow", "Tommorrow"], "a": 1, "e": "Tomorrow = one m, double r."},
    {"q": {"en": "Which word is misspelt?", "hi": "किस शब्द की वर्तनी गलत है?"},
     "o": ["Dilemma", "Satellite", "Parallel", "Harrassment"], "a": 3, "e": "Harassment = one r, double s."},
    {"q": {"en": "Choose the correct British spelling: The coach told them to ____ every evening.", "hi": "सही British वर्तनी चुनिए: The coach told them to ____ every evening."},
     "o": ["practise", "practice", "practize", "practies"], "a": 0, "e": "After 'to' we need the verb. In British spelling the verb is 'practise' (s), the noun is 'practice' (c)."}],
}
