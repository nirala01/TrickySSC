import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conv import clean
from concepts import CON_EN, CON_HI
HERE = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(f'{HERE}/raw/data.json'))
EN, HI = o['en'], o['hi']
PREFIX = 'ssc-gd-2026-27-may-shift-3'
PAPER = 'SSC GD Constable 2026 May 27 Shift 3'
SUBJ = {0:'General Intelligence & Reasoning',1:'General Knowledge & General Awareness',2:'Elementary Mathematics',3:'English Language'}
FIG = {10, 11, 19, 20}      # [FIGURE-BASED] stems
FIGOPT = {10, 11, 19, 20}   # options are figures too
def K(x): return r'\( ' + x + r' \)'
def T(s): return r'\text{' + s + '}'
def F(a, b, tail=''): return K(r'\dfrac{' + a + '}{' + b + '}' + tail)
# B1: padded-colon analogies (Q5 letters, Q12 letter-number, Q14/Q15 numbers) and the Q54 ratio, both languages;
# Q13 "Recessim" (not a word) -> "Recession" (order unchanged); Q55/Q59 fractions as \dfrac
REP = {
 5:[('YA : CG :: ? : TH :: RL : VR', K(T('YA') + ' : ' + T('CG') + ' :: ? : ' + T('TH') + ' :: ' + T('RL') + ' : ' + T('VR')))],
 12:[('CLR22 : GPW44 :: TKU33 : ? :: ADJ55 : EHO110', K(T('CLR22') + ' : ' + T('GPW44') + ' :: ' + T('TKU33') + ' : ? :: ' + T('ADJ55') + ' : ' + T('EHO110')))],
 13:[('3. Recessim', '3. Recession')],
 14:[('2794 : 2739 :: 102 : 47 :: 7618 : ?', K('2794 : 2739 :: 102 : 47 :: 7618 : ?'))],
 15:[('13 : 121 :: 15 : 169 :: 19 : ?', K('13 : 121 :: 15 : 169 :: 19 : ?'))],
 54:[('1 : 5', K('1 : 5'))],
 55:[('4/7', F('4','7')), ('2/5', F('2','5'))],
 59:[('(15/17)', F('15','17'))],
}
# EN Q9 missing space "G1.G6"; EN Q38 statements on separate lines (HI already split)
REP_EN = {57:[('crosses a another train', 'crosses another train')], 9:[('next to G1.G6', 'next to G1. G6')], 38:[(' II. Mortality', '[BR]II. Mortality')]}
REP_HI = {}
FIXED_STEM = {
 41: K(r'45 + 76 - (32 + 18) + 27 \times 2 = ?'),
 42: K(r'91 - 37 + (26 + 14) \times 2 - 61 + 23 = ?'),
 43: K(r'\dfrac{8(2.5)^{3} + 1}{(5)^{2} - 4} = ?'),
 45: K(r'\dfrac{(\sqrt{6} + \sqrt{2})^{2} + (\sqrt{6} - \sqrt{2})^{2}}{32} = ?'),
}
# Q33 reworded: RBI put the count at 55.44 crore (21 May 2025); "about ... crore by mid-2025" keeps 55.22 the only fit
FIXED_STEM_L = {
 33: {'EN': 'By mid-2025, the number of Jan Dhan accounts in India had grown to about ______ crore.',
      'HI': '2025 के मध्य तक भारत में जन धन खातों की संख्या बढ़कर लगभग ______ करोड़ हो गई थी।'},
 51: {'EN': 'What is the Highest Common Factor of ' + K(r'2^{4} \times 3^{6} \times 5^{3} \times 7^{4}') + ' and ' + K(r'2^{3} \times 3^{4} \times 5 \times 11^{3}') + '?',
      'HI': K(r'2^{4} \times 3^{6} \times 5^{3} \times 7^{4}') + ' तथा ' + K(r'2^{3} \times 3^{4} \times 5 \times 11^{3}') + ' का महत्तम समापवर्तक क्या है?'},
}
FIXED_OPTS = {
 45: [F('3','4'), F('1','2'), '1', F('5','4')],
 47: [K('4 : 3'), K('2 : 3'), K('3 : 5'), K('3 : 8')],
 51: [K(r'2^{3} \times 3^{4} \times 5'), K(r'2 \times 3 \times 5 \times 7 \times 11'), K(r'2^{4} \times 3^{6} \times 5^{3}'), K(r'2 \times 3^{3} \times 5^{2}')],
}
KEY_FIX = {}
# Q70-74 cloze (flowers): blanks A-C, words tested at (D) symbolism and (E) renowned
CLOZE_STEM = {70: 'Choose the word that best fits blank (A) and completes the sentence.',
              71: 'Choose the word that best fits blank (B).',
              72: 'Choose the correct preposition to fill in blank (C).',
              73: 'What is the most likely meaning of the word "symbolism" at (D)?',
              74: 'Which of the following is closest in meaning to the word "renowned" at (E)?'}
# Q62: all four underlined words were spelt right (key A) -> underlines + "indispensible"; Q67/Q69 underlines lost -> restored;
# Q76 sharpened to the dictionary sense of "garrulous"; Q78 "if"/"an effective one" were arguable -> "whether" + "a effective one"
EN_EDIT = {62:[('as indispensable, transformative, and strategic, though some critics called them premature.',
                'as <u>indispensible</u>, <u>transformative</u>, and <u>strategic</u>, though some critics called them <u>premature</u>.')],
           67:[('were held back for several hours due', 'were <u>held back for several hours</u> due')],
           69:[('tricks, eagerly looked forward to perform for', 'tricks, <u>eagerly looked forward to perform</u> for')],
           76:[('A person who continually repeats trivial things is________.', 'A person who talks continually and too much, especially about trivial things, is ________.')],
           78:[('given following question :', 'following sentence:'), ('decide if the plan was an effective one.', 'decide whether the plan was a effective one.')]}
HI_EDIT = {}
# Q3 options A and D were images ("J", "H")
OPT_FIX = {3: {'#A': 'J', '#D': 'H'}}
# Q5 option A "$B" (EN/GU) / "PB" repeating D (HI) -> "PD"; Q50 spacing; Q62 option A as in the sentence; Q63/Q77 capitals;
# Q68 option B "oy" -> "by"; Q72 option B "for" also fits "fascination ... alike" -> "by"; Q78 options follow the new sentence
OPT_FIX_EN = {5: {'$B#A': 'PD'}, 50: {'x+1': 'x + 1'}, 62: {'indispensable': 'indispensible'}, 63: {'validate': 'Validate'},
              68: {'oy': 'by'}, 72: {'for': 'by'}, 77: {'clear': 'Clear', 'opaque': 'Opaque'},
              78: {'the committee was': 'The committee was', 'if the plan was': 'whether the plan was', 'an effective one': 'a effective one'}}
# HI Q5 option A repeated D; Q24 "एम्मिटर" -> "अमीटर"; Q34 "बुद्ध धर्म" -> "बौद्ध धर्म"; Q60 "रूपये" -> "रुपये"
OPT_FIX_HI = {5: {'PB#A': 'PD'}, 24: {'एम्मिटर': 'अमीटर'}, 34: {'बुद्ध धर्म': 'बौद्ध धर्म'},
              60: {'240 रूपये': '240 रुपये', '280 रूपये': '280 रुपये', '320 रूपये': '320 रुपये', '360 रूपये': '360 रुपये'}}
ADD_OPT = {}
# HI Q29 "होते है" -> "होते हैं"; Q35 "होंगी" (future) -> "थीं"; Q52 missing "संख्या"; Q60 "रूपये" -> "रुपये"
HI_STEM_FIX = {29: [('पॉइंट होते है?', 'पॉइंट होते हैं?')], 35: [('परिचालन में होंगी, जो', 'परिचालन में थीं, जो')],
               52: [('छात्रों की वह अधिकतम ज्ञात', 'छात्रों की वह अधिकतम संख्या ज्ञात')],
               60: [('2000 रूपये', '2000 रुपये'), ('1200 रूपये', '1200 रुपये')]}
# Q66/Q67 stray space inside the quotes; Q69 "उपस्थिति स्वीकृत करता है" -> "उपस्थिति रजिस्टर में ... दर्ज करता है";
# Q71 "पुनः समीक्षा के लिए भेजा जाना" also fits "पुनः जांच" -> stem anchored to an appeal against a decision
HPD_STEM = {62: [('चयन कीजिए :', 'चयन कीजिए:')], 66: [("'क्रोध '", "'क्रोध'")], 67: [("'प्रवीण '", "'प्रवीण'")],
            69: [('जब सुरक्षा कर्मी अपनी उपस्थिति स्वीकृत करता है', 'जब सुरक्षा कर्मी उपस्थिति रजिस्टर में अपनी उपस्थिति दर्ज करता है')],
            71: [('किसी केस की पुनः समीक्षा के लिए भेजा जाना क्या कहलाता है?', 'किसी निर्णय के विरुद्ध उच्च न्यायालय या उच्च अधिकारी से पुनः समीक्षा की प्रार्थना करना क्या कहलाता है?')]}
# Q66 option C "उग्रता" is close to anger -> "करुणा"; Q67 key "योग्य" is only loosely प्रवीण -> "निपुण";
# Q73 key made precise; Q79 key added "खुफिया जानकारी सुरक्षा बलों को मिलती है" (not in the passage) -> passage wording
HPD_OPT = {66: {2: 'करुणा'}, 67: {0: 'निपुण'}, 73: {0: 'अदालत में मामले के पक्षों को सुनने की प्रक्रिया'},
           79: {1: 'ग्रामीण उनका साथ देना और उन्हें सूचना देना बंद कर देते हैं'}}
HPD_KEY_FIX = {}
HPD_PASSAGE = None
HPD_RANGE = range(76, 81)

def edit(t, pair, n, tag):
    a, b = pair
    if a not in t: raise SystemExit(f'Q{n} {tag}: anchor missing {a!r}')
    return t.replace(a, b, 1)

def stem(q, n, lang):
    if n in FIXED_STEM: return FIXED_STEM[n]
    if n in FIXED_STEM_L: return FIXED_STEM_L[n][lang]
    t = clean(q['text']).replace('​', '')
    t = re.sub(r'\\\(\s*(.*?)\s*\\\)', lambda m: m.group(1), t)
    for pair in REP.get(n, []): t = edit(t, pair, n, lang)
    for pair in (REP_EN if lang == 'EN' else REP_HI).get(n, []): t = edit(t, pair, n, lang + '_REP')
    for pair in (EN_EDIT if lang == 'EN' else HI_EDIT).get(n, []): t = edit(t, pair, n, lang + '_EDIT')
    if lang == 'HI':
        for pair in HI_STEM_FIX.get(n, []): t = edit(t, pair, n, 'HI_FIX')
    if '[BR]' in t and '||' not in t: t = t.replace('[BR]', '||', 1)
    if n in FIG: t = '[FIGURE-BASED] ' + t
    return t

def opts(q, n, lang):
    if n in FIGOPT: return [f'(figure {i})' for i in range(1, 5)]
    if n in FIXED_OPTS: return FIXED_OPTS[n]
    out = []
    for k, x in enumerate(q['opts']):
        v = clean(x).replace('​', '').strip()
        fx = {**OPT_FIX.get(n, {}), **(OPT_FIX_EN if lang == 'EN' else OPT_FIX_HI).get(n, {})}
        v = fx.get(v + '#' + 'ABCD'[k], fx.get(v, v))
        if re.fullmatch(r'\d+ : \d+', v): v = K(v)
        out.append(v)
    if n in ADD_OPT: assert len(out) == 3; out.append(ADD_OPT[n])
    return out

def block(n, subj, concept, text, op, ans):
    return f"[Q{n}]\nSUBJECT: {subj}\nCONCEPT: {concept}\nTEXT: {text}\nA: {op[0]}\nB: {op[1]}\nC: {op[2]}\nD: {op[3]}\nANSWER: {ans}\n"

def header(lang): return f"# TRICKYSSC QUESTIONS\nEXAM: ssc-gd\nYEAR: 2026\nPAPER: {PAPER}\nLANG: {lang}\n"

# one cloze passage for Q70-74 (flowers); comp on all five copies, instruction line stripped
def _p(c): return re.sub(r'^Complete the passage by filling in the blanks with the most appropriate words\.\[BR\]', '', clean(c))
PASSAGE_EN = _p(EN[69]['comp'])
assert all(_p(EN[i]['comp']) == PASSAGE_EN for i in range(69, 74)) and all(not EN[i]['comp'] for i in list(range(69)) + list(range(74, 80)))
for L in 'ABC':
    a = f'____ {L} ____'
    assert PASSAGE_EN.count(a) == 1, a
    PASSAGE_EN = PASSAGE_EN.replace(a, f'___{L}___')
for L, w in (('D', 'symbolism'), ('E', 'renowned')):
    a = f'____ {L} ____ ({w})'
    assert PASSAGE_EN.count(a) == 1, a
    PASSAGE_EN = PASSAGE_EN.replace(a, f'({L}) <u>{w}</u>')
a = 'the lily known for its elegance and (D) <u>symbolism</u> thrives'
assert PASSAGE_EN.count(a) == 1
PASSAGE_EN = PASSAGE_EN.replace(a, 'the lily, known for its elegance and (D) <u>symbolism</u>, thrives')
assert '[BR]' not in PASSAGE_EN and '____' not in PASSAGE_EN and PASSAGE_EN.startswith('Flowers, in their')
# HI Part D passage items are Q76-Q80 (hi[95..99]); trailing instruction line stripped
assert all(HI[i]['comp'] == HI[95]['comp'] for i in range(95, 100)) and all(not HI[i]['comp'] for i in range(80, 95))
HPD_PASSAGE = clean(HI[95]['comp'])
assert HPD_PASSAGE.endswith('[BR]उपरोक्त गद्यांश के आधार पर प्रश्न का उत्तर दें:')
HPD_PASSAGE = HPD_PASSAGE[:-len('[BR]उपरोक्त गद्यांश के आधार पर प्रश्न का उत्तर दें:')]
assert HPD_PASSAGE.startswith('नक्सल प्रभावित') and '[BR]' not in HPD_PASSAGE

def unq(s):
    s = s.strip()
    return s[1:-1].strip() if len(s) > 1 and s[0] == s[-1] and s[0] in "'\"" else s

def build_en():
    out = [header('EN')]
    for i in range(80):
        q = EN[i]; n = i + 1
        if n in CLOZE_STEM:
            t = 'PASSAGE (Q70–Q74): ' + PASSAGE_EN + ' || ' + CLOZE_STEM[n]
        else:
            t = stem(q, n, 'EN')
        out.append(block(n, SUBJ[q['si']], CON_EN[n], t, opts(q, n, 'EN'), KEY_FIX.get(n, 'ABCD'[q['cidx']])))
    return '\n'.join(out)

def build_hi_partd():
    out = [header('HI')]
    for i in range(80, 100):
        q = HI[i]; n = i - 19
        t = clean(q['text'])
        for pair in HPD_STEM.get(n, []): t = edit(t, pair, n, 'HPD')
        if '[BR]' in t: t = t.replace('[BR]', '||', 1)
        if n in HPD_RANGE:
            t = f'PASSAGE (Q{HPD_RANGE[0]}–Q{HPD_RANGE[-1]}): ' + HPD_PASSAGE + ' || ' + t
        op = [HPD_OPT.get(n, {}).get(k, unq(clean(x).replace('​', ''))) for k, x in enumerate(q['opts'])]
        out.append(block(n, 'Hindi Language', CON_HI[n], t, op, HPD_KEY_FIX.get(n, 'ABCD'[q['cidx']])))
    return '\n'.join(out)

def hi_q1_60():
    D = {}
    for i in range(60):
        q = HI[i]; n = i + 1
        t = stem(q, n, 'HI')
        if not re.search('[ऀ-ॿ]', t): t = 'निम्नलिखित व्यंजक का मान ज्ञात कीजिए।||' + t
        D[n] = dict(TEXT=t, opts=opts(q, n, 'HI'), ANSWER=KEY_FIX.get(n, 'ABCD'[q['cidx']]))
    return D

if __name__ == '__main__':
    os.makedirs(f'{HERE}/out', exist_ok=True)
    assert [i + 1 for i in range(100) if not EN[i]['cidx'] == HI[i]['cidx'] == o['gu'][i]['cidx']] == [], 'en/hi/gu keys differ'
    assert all(EN[i]['si'] == HI[i]['si'] for i in range(100))
    assert all(len(q['opts']) == 4 for q in EN[:80]) and all(len(q['opts']) == 4 for q in HI[80:])
    open(f'{HERE}/out/{PREFIX}-questions-EN.txt', 'w', encoding='utf-8').write(build_en())
    open(f'{HERE}/out/{PREFIX}-questions-HI-partD.txt', 'w', encoding='utf-8').write(build_hi_partd())
    json.dump(hi_q1_60(), open(f'{HERE}/hi_q1_60.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('ok')
