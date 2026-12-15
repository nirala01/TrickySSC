from lib import *
from lib import _svg

TREE = svg_tree(
  {"T": (260, 22, "T", "f"), "S": (260, 82, "S", "m"),
   "P": (180, 145, "P", "m"), "Q": (260, 145, "Q", "u"), "R": (340, 145, "R", "f")},
  [("T", "S", "child"), ("S", "P", "child"), ("S", "Q", "child"), ("S", "R", "child"),
   ("P", "Q", "sib"), ("Q", "R", "sib")], h=168)

def legend(m, f, u, mar, sib):
    return _svg(520, 30,
      f'<rect x="20" y="8" width="14" height="14" fill="#eaf2fb" stroke="{NAVY}"/><text x="40" y="20" font-size="11" fill="{GREY}">{m}</text>'
      f'<circle cx="137" cy="15" r="7" fill="#fff3ea" stroke="{ORANGE}"/><text x="150" y="20" font-size="11" fill="{GREY}">{f}</text>'
      f'<rect x="230" y="8" width="14" height="14" rx="7" fill="#fff" stroke="#999" stroke-dasharray="3 2"/><text x="250" y="20" font-size="11" fill="{GREY}">{u}</text>'
      f'<line x1="330" y1="13" x2="356" y2="13" stroke="{ORANGE}" stroke-width="2"/><line x1="330" y1="17" x2="356" y2="17" stroke="{ORANGE}" stroke-width="2"/><text x="362" y="20" font-size="11" fill="{GREY}">{mar}</text>'
      f'<line x1="430" y1="15" x2="456" y2="15" stroke="{NAVY}" stroke-dasharray="4 3"/><text x="462" y="20" font-size="11" fill="{GREY}">{sib}</text>')

EN = f"""
{box("key","Where it comes in CGL","Blood relation gives 1–2 questions in Tier 1. Three types are asked: <b>direct statements</b>, <b>pointing / introducing</b> ('He is the son of my father's only son') and <b>coded relations</b> (A + B means A is the father of B).")}

<h2>1. Draw it — never solve in your head</h2>
{legend("Male", "Female", "Gender unknown", "Married", "Siblings")}
{ul(["Put each generation on its own level: grandparents on top, then parents, then children.",
     "Use a <b>square for male</b>, <b>circle for female</b>, and a dashed shape when gender is not given.",
     "Join a married couple with a double line, siblings with a dashed line, parent → child with a vertical line."])}
{box("trap","The biggest trap","Never assume gender from a name. 'A is the child of B' does not tell you A is a son. If the gender is unknown, the answer may be 'cannot be determined'.")}

<h2>2. Relation words you must know</h2>
{table(["Term", "Meaning"], [
  ["Paternal", "From the <b>father's</b> side (paternal uncle = father's brother)"],
  ["Maternal", "From the <b>mother's</b> side (maternal uncle = mother's brother)"],
  ["Brother-in-law", "Spouse's brother <b>or</b> sister's husband"],
  ["Sister-in-law", "Spouse's sister <b>or</b> brother's wife"],
  ["Nephew / Niece", "Son / daughter of your brother or sister"],
  ["Cousin", "Child of your uncle or aunt"],
  ["Grandson / Granddaughter", "Son's or daughter's son / daughter"],
  ["Only son / only daughter", "There is no other son / daughter — often means 'the person himself / herself'"]])}

<h2>3. Shortcut chains</h2>
{table(["Phrase", "Equals"], [
  ["My father's only son", "Me (if I am male)"],
  ["My mother's only son's wife", "My wife (if I am male)"],
  ["My grandfather's only son", "My father"],
  ["My father's sister's son", "My cousin"],
  ["My brother's father", "My father"],
  ["My mother's husband's son (not my brother)", "Me"]])}
{box("trick","Pointing questions — break from the end","'He is the son of the only son of my grandfather.' Read it backwards: my grandfather's only son = my <b>father</b> → father's son = my <b>brother</b> (or me). Always start from 'my' and move outward.")}

<h2>4. Coded relations</h2>
<p>Codes like <b>A + B</b> = A is the mother of B are solved left to right. Write each code above the chain, then read the first and last person.</p>
{box("ex","Example","A + B: A is the mother of B · A − B: A is the brother of B · A × B: A is the father of B · A ÷ B: A is the sister of B.<br><b>P × R + Q</b> → P is the father of R, R is the mother of Q. So P is Q's <b>maternal grandfather</b>.")}

<h2>5. Solved examples</h2>
{box("ex","Example 1 — Pointing","Pointing to a man, Reena said, 'He is the son of the only son of my grandfather.' How is the man related to Reena?<br>Grandfather's only son = Reena's father → his son = Reena's <b>brother</b>.")}
{box("ex","Example 2 — Introducing","Introducing a woman, Amit said, 'She is the wife of my mother's only son.' Amit is male, so his mother's only son = Amit. The woman is Amit's <b>wife</b>.")}
<div class="keep">{box("ex","Example 3 — Family tree","P is the brother of Q. R is the sister of Q. S is the father of P. T is the mother of S. How is T related to R?")}
{TREE}
<p>S is the father of P, Q and R. T is S's mother. So T is R's <b>paternal grandmother</b>. (Q's gender is unknown — it does not matter here.)</p></div>
{box("ex","Example 4 — Photograph","Pointing to a photograph, a man said, 'I have no brother or sister, but that man's father is my father's son.' My father's son = me (no brother). So that man's father = me → the photo is of his <b>son</b>.")}

<h2>6. Practice questions</h2>
{practice([
 "A is B's sister. C is B's mother. D is C's father. E is D's mother. How is A related to D?",
 "Ravi's father's only daughter's husband is Mohan. How is Mohan related to Ravi?",
 "Pointing to a girl, Raj said, 'She is the daughter of the only child of my father.' How is the girl related to Raj (Raj is male)?",
 "Using the codes above (+ mother, − brother, × father, ÷ sister), what does M ÷ N × O mean?",
 "Using the same codes, what does A + B − C mean?",
 "X is the husband of Y. Y is the daughter of Z. Z is the wife of W. How is W related to X?"],
 "Answers:", ["Granddaughter", "Brother-in-law (sister's husband)", "Daughter", "M is O's aunt (father's sister)", "A is C's mother", "Father-in-law"])}

{box("trick","Last-minute rules","Draw generations · square = male, circle = female · never assume gender · read pointing statements from the end · 'only son' usually = the speaker or the father.")}
"""

HI = f"""
{box("key","CGL में कहाँ आता है","रक्त संबंध से Tier 1 में 1–2 प्रश्न आते हैं। तीन प्रकार पूछे जाते हैं: <b>सीधे कथन</b>, <b>इशारा / परिचय</b> ('वह मेरे पिता के इकलौते पुत्र का पुत्र है') और <b>कूटबद्ध संबंध</b> (A + B का अर्थ A, B का पिता है)।")}

<h2>1. चित्र बनाइए — मन में हल मत कीजिए</h2>
{legend("पुरुष", "महिला", "लिंग अज्ञात", "विवाहित", "भाई-बहन")}
{ul(["हर पीढ़ी को अलग स्तर पर रखिए: ऊपर दादा-दादी, फिर माता-पिता, फिर बच्चे।",
     "<b>पुरुष के लिए वर्ग</b>, <b>महिला के लिए वृत्त</b>, और लिंग न दिया हो तो बिंदीदार आकृति।",
     "पति-पत्नी को दोहरी रेखा से, भाई-बहन को बिंदीदार रेखा से, माता-पिता → संतान को सीधी रेखा से जोड़िए।"])}
{box("trap","सबसे बड़ा जाल","नाम से लिंग कभी मत मानिए। 'A, B की संतान है' से यह पता नहीं चलता कि A पुत्र है। लिंग अज्ञात हो तो उत्तर 'निर्धारित नहीं किया जा सकता' भी हो सकता है।")}

<h2>2. ज़रूरी संबंध-शब्द</h2>
{table(["शब्द", "अर्थ"], [
  ["पैतृक (Paternal)", "<b>पिता</b> की ओर से (चाचा/ताऊ = पिता का भाई)"],
  ["मातृक (Maternal)", "<b>माता</b> की ओर से (मामा = माता का भाई)"],
  ["साला / जीजा / देवर (Brother-in-law)", "जीवनसाथी का भाई <b>या</b> बहन का पति"],
  ["साली / भाभी / ननद (Sister-in-law)", "जीवनसाथी की बहन <b>या</b> भाई की पत्नी"],
  ["भतीजा-भांजा / भतीजी-भांजी", "भाई या बहन का पुत्र / पुत्री"],
  ["चचेरा / ममेरा / फुफेरा भाई-बहन (Cousin)", "चाचा, मामा, बुआ या मौसी की संतान"],
  ["पोता / नाती, पोती / नातिन", "पुत्र या पुत्री का पुत्र / पुत्री"],
  ["इकलौता पुत्र / इकलौती पुत्री", "कोई दूसरा पुत्र / पुत्री नहीं — अक्सर 'स्वयं वही व्यक्ति'"]])}

<h2>3. शॉर्टकट शृंखलाएँ</h2>
{table(["वाक्यांश", "बराबर"], [
  ["मेरे पिता का इकलौता पुत्र", "मैं (यदि मैं पुरुष हूँ)"],
  ["मेरी माता के इकलौते पुत्र की पत्नी", "मेरी पत्नी (यदि मैं पुरुष हूँ)"],
  ["मेरे दादा का इकलौता पुत्र", "मेरे पिता"],
  ["मेरे पिता की बहन का पुत्र", "मेरा फुफेरा भाई"],
  ["मेरे भाई के पिता", "मेरे पिता"],
  ["मेरी माता के पति का पुत्र (मेरा भाई नहीं)", "मैं"]])}
{box("trick","इशारे वाले प्रश्न — अंत से तोड़िए","'वह मेरे दादा के इकलौते पुत्र का पुत्र है।' उल्टा पढ़िए: मेरे दादा का इकलौता पुत्र = मेरे <b>पिता</b> → पिता का पुत्र = मेरा <b>भाई</b> (या मैं)। हमेशा 'मेरे' से शुरू करके बाहर की ओर बढ़िए।")}

<h2>4. कूटबद्ध संबंध</h2>
<p><b>A + B</b> = A, B की माता है जैसे कूट बाएँ से दाएँ हल होते हैं। शृंखला के ऊपर हर कूट लिखिए, फिर पहला और अंतिम व्यक्ति पढ़िए।</p>
{box("ex","उदाहरण","A + B: A, B की माता है · A − B: A, B का भाई है · A × B: A, B का पिता है · A ÷ B: A, B की बहन है।<br><b>P × R + Q</b> → P, R का पिता है, R, Q की माता है। अतः P, Q का <b>नाना</b> है।")}

<h2>5. हल उदाहरण</h2>
{box("ex","उदाहरण 1 — इशारा","एक व्यक्ति की ओर इशारा करते हुए रीना ने कहा, 'वह मेरे दादा के इकलौते पुत्र का पुत्र है।' वह व्यक्ति रीना का कौन है?<br>दादा का इकलौता पुत्र = रीना के पिता → उनका पुत्र = रीना का <b>भाई</b>।")}
{box("ex","उदाहरण 2 — परिचय","एक महिला का परिचय कराते हुए अमित ने कहा, 'वह मेरी माता के इकलौते पुत्र की पत्नी है।' अमित पुरुष है, तो माता का इकलौता पुत्र = अमित। महिला अमित की <b>पत्नी</b> है।")}
<div class="keep">{box("ex","उदाहरण 3 — वंश-वृक्ष","P, Q का भाई है। R, Q की बहन है। S, P का पिता है। T, S की माता है। T, R की क्या लगती है?")}
{TREE}
<p>S, P, Q और R के पिता हैं। T, S की माता है। अतः T, R की <b>दादी</b> है। (Q का लिंग अज्ञात है — यहाँ इससे फ़र्क नहीं पड़ता।)</p></div>
{box("ex","उदाहरण 4 — फ़ोटो","एक फ़ोटो की ओर इशारा करते हुए एक व्यक्ति ने कहा, 'मेरा कोई भाई या बहन नहीं है, पर उस व्यक्ति के पिता मेरे पिता के पुत्र हैं।' मेरे पिता का पुत्र = मैं (भाई नहीं)। अतः उस व्यक्ति के पिता = मैं → फ़ोटो उसके <b>पुत्र</b> की है।")}

<h2>6. अभ्यास प्रश्न</h2>
{practice([
 "A, B की बहन है। C, B की माता है। D, C के पिता हैं। E, D की माता है। A, D की क्या लगती है?",
 "रवि के पिता की इकलौती पुत्री का पति मोहन है। मोहन, रवि का क्या लगता है?",
 "एक लड़की की ओर इशारा करते हुए राज ने कहा, 'वह मेरे पिता की इकलौती संतान की पुत्री है।' लड़की, राज (पुरुष) की क्या लगती है?",
 "ऊपर के कूट (+ माता, − भाई, × पिता, ÷ बहन) से M ÷ N × O का क्या अर्थ है?",
 "उन्हीं कूटों से A + B − C का क्या अर्थ है?",
 "X, Y का पति है। Y, Z की पुत्री है। Z, W की पत्नी है। W, X का क्या लगता है?"],
 "उत्तर:", ["नातिन (पुत्री की पुत्री)", "जीजा (बहन का पति)", "पुत्री", "M, O की बुआ है", "A, C की माता है", "ससुर"])}

{box("trick","अंतिम नियम","पीढ़ियाँ बनाइए · वर्ग = पुरुष, वृत्त = महिला · लिंग कभी मत मानिए · इशारे वाले कथन अंत से पढ़िए · 'इकलौता पुत्र' अक्सर = बोलने वाला या पिता।")}
"""

CHAPTER = {
  "slug": "blood-relation", "subject": "reasoning",
  "title": {"en": "Blood Relation — Tricky Notes", "hi": "रक्त संबंध — ट्रिकी नोट्स"},
  "sub": {"en": "Family-tree method, relation words, pointing questions and coded relations — with solved examples",
          "hi": "वंश-वृक्ष विधि, संबंध-शब्द, इशारे वाले प्रश्न और कूटबद्ध संबंध — हल उदाहरण सहित"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-blood-relation-questions.html", "notes": "blood-relation-notes.html", "hub": {"section": "reasoning", "name": "Blood Relation", "icon": "👪"},
  "caption": {"en": ["Square = male, circle = female — draw every question",
                     "Never assume gender from a name",
                     "Read pointing statements from the END",
                     "'My father's only son' = me (if male)"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Pointing to a man, Reena said, 'He is the son of the only son of my grandfather.' The man is Reena's…",
           "hi": "रीना ने एक व्यक्ति की ओर इशारा कर कहा, 'वह मेरे दादा के इकलौते पुत्र का पुत्र है।' वह रीना का…"},
     "o": ["Cousin", "Brother", "Uncle", "Nephew"], "a": 1, "e": "Grandfather's only son = her father; his son = her brother."},
    {"q": {"en": "If A + B means A is the mother of B and A × B means A is the father of B, then P × R + Q means P is Q's…",
           "hi": "यदि A + B का अर्थ A, B की माता और A × B का अर्थ A, B का पिता है, तो P × R + Q में P, Q का…"},
     "o": ["Father", "Paternal grandfather", "Maternal grandfather", "Uncle"], "a": 2, "e": "P is R's father and R is Q's mother → P is Q's maternal grandfather."},
    {"q": {"en": "'I have no brother or sister, but that man's father is my father's son.' The man is the speaker's…",
           "hi": "'मेरा कोई भाई-बहन नहीं, पर उस व्यक्ति के पिता मेरे पिता के पुत्र हैं।' वह व्यक्ति बोलने वाले का…"},
     "o": ["Son", "Nephew", "Father", "Himself"], "a": 0, "e": "My father's son = me, so that man's father is me → he is my son."}],
}
