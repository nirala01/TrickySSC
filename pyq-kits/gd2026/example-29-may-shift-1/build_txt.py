import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conv import clean
from concepts import CON_EN, CON_HI
HERE = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(f'{HERE}/raw/data.json'))
EN, HI = o['en'], o['hi']
PREFIX = 'ssc-gd-2026-29-may-shift-1'
PAPER = 'SSC GD Constable 2026 May 29 Shift 1'
SUBJ = {0:'General Intelligence & Reasoning',1:'General Knowledge & General Awareness',2:'Elementary Mathematics',3:'English Language'}
FIG = {17, 18, 19, 20}      # [FIGURE-BASED] stems
FIGOPT = {17, 18, 19, 20}   # options are figures too
def K(x): return r'\( ' + x + r' \)'
def T(s): return r'\text{' + s + '}'
def F(a, b, tail=''): return K(r'\dfrac{' + a + '}{' + b + '}' + tail)
# B1: the Q11 number analogy (both languages); Q13 is reworded nowhere (wrong term RHJ894 is the item)
REP = {
 11:[('5394 : 5345 :: 3516 : ? :: 84 : 35', K('5394 : 5345 :: 3516 : ? :: 84 : 35'))],
 55:[('7 : 11', K('7 : 11'))],
 56:[('5 : 7', K('5 : 7'))],
}
# Q40 "by total medal count" is wrong (Canada 82 medals > India 66) -> "in the medal table" (ranked by golds, India 3rd);
# Q46 "A, 3 cm wide path is inside it" -> clean sentence
REP_EN = {40:[("What was India's overall rank by total medal count at the 2018 Commonwealth Games?",
               "What was India's overall rank in the medal table at the 2018 Commonwealth Games?")],
          46:[('A, 3 cm wide path is inside it.', 'A 3 cm wide path runs along the inside of it.')]}
REP_HI = {40:[('2018 राष्ट्रमंडल खेलों में कुल पदक संख्या के आधार पर भारत की समग्र रैंक क्या थी?',
               '2018 राष्ट्रमंडल खेलों की पदक तालिका में भारत की समग्र रैंक क्या थी?')],
          25:[('10 वर्ष पूरे किए। अमृत', '10 वर्ष पूरे किए।[BR]अमृत')]}
FIXED_STEM = {
 41: K(r'87 - 43 + 92 - (38 + 17) + 41 \times 2 = ?'),
 44: K(r'\dfrac{0.25 \times 0.25 + 0.015}{0.2 \times 0.2 + 0.01} = ?'),
}
FIXED_STEM_L = {
 42: {'EN': 'Evaluate: ' + K(r'[(a + b)^{5} - (a - b)^{3}] \div (4ab)') + ' for a = 2, b = 5.',
      'HI': 'मान ज्ञात कीजिए।||' + K(r'[(a + b)^{5} - (a - b)^{3}] \div (4ab)') + ', जहां a = 2 है, b = 5 है।'},
 43: {'EN': 'Which of the following is greater than ' + F('13','24') + '?',
      'HI': 'निम्नलिखित में से कौन ' + F('13','24') + ' से बड़ा है?'},
 49: {'EN': 'If ' + K(r'x = \dfrac{3 + \sqrt{8}}{3 - \sqrt{8}}') + ', ' + K(r'y = \dfrac{3 - \sqrt{8}}{3 + \sqrt{8}}') + ', then what is the value of ' + K(r'x^{2} + y^{2}') + '?',
      'HI': 'यदि ' + K(r'x = \dfrac{3 + \sqrt{8}}{3 - \sqrt{8}}') + ', ' + K(r'y = \dfrac{3 - \sqrt{8}}{3 + \sqrt{8}}') + ' है, तो ' + K(r'x^{2} + y^{2}') + ' का मान क्या है?'},
 51: {'EN': 'The average of three values is 30. The first value is ' + F('1','3') + ' of the third value. The third value is 15 more than the second value. What is the first value?',
      'HI': 'तीन मानों का औसत 30 है। पहला मान, तीसरे मान का ' + F('1','3') + ' है। तीसरा मान, दूसरे मान से 15 अधिक है। पहला मान क्या है?'},
 59: {'EN': 'An article is sold at a 25 percent loss. The discount given is equal to ' + F('5','9') + ' of the selling price. The cost price of the article is what percent of its marked price?',
      'HI': 'एक वस्तु 25 प्रतिशत की हानि पर बेची जाती है। दी गई छूट का मान, विक्रय मूल्य के ' + F('5','9') + ' के समान है। वस्तु का क्रय मूल्य उसके अंकित मूल्य का कितना प्रतिशत है?'},
}
FIXED_OPTS = {
 43: [F('26','51'), F('27','50'), F('25','46'), F('7','13')],
}
KEY_FIX = {}
CLOZE = {61: 1, 62: 2, 63: 3, 64: 4, 65: 5}
# Q69: all four words were spelt right and not underlined (key D) -> underlines + "volatillity";
# Q74/Q76: underlines lost -> restored
EN_EDIT = {69:[('announced a dividend for its shareholders, citing a remarkable rise in profits despite the volatility of',
                'announced a <u>dividend</u> for its <u>shareholders</u>, citing a <u>remarkable</u> rise in profits despite the <u>volatillity</u> of')],
           74:[('asked to look onto the matter of', 'asked to <u>look onto the matter</u> of')],
           76:[('and several key decisions were made by the time', 'and <u>several key decisions were made</u> by the time')]}
HI_EDIT = {}
# Q37 option A 'PURNE' is a misprint of the reactor PURNIMA
OPT_FIX = {}
# Q62 "typical"/"normal" also fit "for ____ adults" -> "partial"/"sudden"; Q65 "CUE" -> "cure"; Q67/Q68/Q77 capitals;
# Q69 option D follows the restored misspelling; Q70 "Rea" -> "Real"; Q77 "Airman" (an aviator) also fits -> "Mechanic"
OPT_FIX_EN = {62: {'typical': 'partial', 'normal': 'sudden'}, 65: {'CUE': 'cure'}, 67: {'stopped': 'Stopped'}, 68: {'support': 'Support'},
              69: {'volatility': 'volatillity'}, 70: {'Rea': 'Real'}, 37: {'PURNE': 'PURNIMA'}, 54: {'Rs.10000': 'Rs. 10000'}, 77: {'pilot': 'Pilot', 'Airman': 'Mechanic'}}
# HI Q40 ordinal words (and 'पांचवा' misspelt) -> digit ordinals like the EN options
OPT_FIX_HI = {37: {'पूर्णे': 'पूर्णिमा'}, 40: {'पांचवा': '5वाँ', 'दूसरा': '2रा', 'तीसरा': '3रा', 'चौथा': '4था'}}
ADD_OPT = {}
HI_STEM_FIX = {}
# Q66/Q67 stray space in the quotes; Q71 sharpened (role -> written statement of duties); Q73 चिन्हित -> चिह्नित
HPD_STEM = {66: [("'उन्नति '", "'उन्नति'")], 67: [("'उपद्रव '", "'उपद्रव'")],
            71: [('पुलिस विभाग में प्रत्येक अधिकारी की भूमिका क्या कहलाती है?', 'पुलिस विभाग में प्रत्येक अधिकारी के कर्तव्यों और दायित्वों का लिखित ब्यौरा क्या कहलाता है?')]}
# Q63 option A "दफ़ा" (nukta form) is also correct -> "दफ्फा"; Q64 option C "न्यायिक सौदेबाज़ी" is close to the key -> "न्यायिक पुनर्विलोकन";
# Q73 option A चिन्हित -> चिह्नित; Q80 option C "मेडिकल जांच से" can also show time and method -> "अफवाहों से"
HPD_OPT = {63: {0: 'दफ्फा'}, 64: {2: 'न्यायिक पुनर्विलोकन'}, 73: {0: 'किसी स्थान या वस्तु को चिह्नित करना'}, 80: {2: 'अफवाहों से'}}
HPD_KEY_FIX = {}
HPD_PASSAGE = None
HPD_RANGE = range(74, 79)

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

# one cloze passage for Q61-65 (sleep); comp on all five copies, instruction line stripped
PASSAGE_EN = re.sub(r'^Read the passage below and choose the correct word for each blank\. ', '', clean(EN[60]['comp']))
assert all(EN[i]['comp'] == EN[60]['comp'] for i in range(60, 65)) and all(not EN[i]['comp'] for i in list(range(60)) + list(range(65, 80)))
assert all(PASSAGE_EN.count(f'({k})____') == 1 for k in range(1, 6)) and '[BR]' not in PASSAGE_EN and PASSAGE_EN.startswith('Sleep is')
PASSAGE_EN = re.sub(r'\((\d)\)____', r'(\1)_____', PASSAGE_EN)
# HI Part D passage items are Q74-Q78 (hi[93..97])
assert all(HI[i]['comp'] == HI[93]['comp'] for i in range(93, 98)) and all(not HI[i]['comp'] for i in list(range(80, 93)) + [98, 99])
HPD_PASSAGE = clean(HI[93]['comp'])
assert HPD_PASSAGE.startswith('खुफिया जानकारी') and '[BR]' not in HPD_PASSAGE

def unq(s):
    s = s.strip()
    return s[1:-1].strip() if len(s) > 1 and s[0] == s[-1] and s[0] in "'\"" else s

def build_en():
    out = [header('EN')]
    for i in range(80):
        q = EN[i]; n = i + 1
        if n in CLOZE:
            t = 'PASSAGE (Q61–Q65): ' + PASSAGE_EN + f' || Choose the correct word for blank ({CLOZE[n]}).'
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
