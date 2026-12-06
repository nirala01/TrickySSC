import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conv import clean
from concepts import CON_EN, CON_HI
HERE = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(f'{HERE}/raw/data.json'))
EN, HI = o['en'], o['hi']
PREFIX = 'ssc-gd-2026-29-may-shift-2'
PAPER = 'SSC GD Constable 2026 May 29 Shift 2'
SUBJ = {0:'General Intelligence & Reasoning',1:'General Knowledge & General Awareness',2:'Elementary Mathematics',3:'English Language'}
FIG = {8, 17, 18}      # [FIGURE-BASED] stems
FIGOPT = {8, 17, 18}   # options are figures too
def K(x): return r'\( ' + x + r' \)'
def T(s): return r'\text{' + s + '}'
def F(a, b, tail=''): return K(r'\dfrac{' + a + '}{' + b + '}' + tail)
def TC(*xs): return K(' : '.join(x if x in ('?', '::') else T(x) for x in xs))
# B1: letter-number analogies Q9/Q10, number analogy Q12, ratios Q20/Q50 (both languages)
REP = {
 9:[('XZ480 : TV240 :: KE300 : ? :: TO280 : PK40', TC('XZ480','TV240').replace(r' \)','') + ' :: ' + TC('KE300','?').replace(r'\( ','').replace(r' \)','') + ' :: ' + TC('TO280','PK40').replace(r'\( ',''))],
 10:[('KPT82 : GLO164 :: LMJ64 : ? :: HKI92 : DGD184', TC('KPT82','GLO164').replace(r' \)','') + ' :: ' + TC('LMJ64','?').replace(r'\( ','').replace(r' \)','') + ' :: ' + TC('HKI92','DGD184').replace(r'\( ',''))],
 12:[('485 : 1450 :: 487 : 1456 :: ? : 1228', K('485 : 1450 :: 487 : 1456 :: ? : 1228'))],
 20:[('3 : 1', K('3 : 1'))],
 50:[('7 : 9', K('7 : 9'))],
}
# Q32 stem: "statement is correct ... directive principal" -> statements is/are ... Directive Principles; Q33 reworded (15 crore is the
# total coverage reached in July 2024, not connections given since 2019); Q45 "A, 0.5 cm wide path is inside it" -> clean sentence
REP_EN = {32:[('Which of the following statement is correct regarding the directive principal of state policy of the Indian constitution?',
               'Which of the following statements is/are correct regarding the Directive Principles of State Policy of the Indian Constitution?')],
          33:[('Since the Jal Jeevan Mission launch in 2019, more than _______ crore rural households have been provided tap water connection till July 2024.',
               'Under the Jal Jeevan Mission (launched in 2019), the number of rural households with tap water connections crossed _______ crore in July 2024.')],
          45:[('A, 0.5 cm wide path is inside it.', 'A 0.5 cm wide path runs along the inside of it.')]}
REP_HI = {23:[('लोहे से समृद्ध है लेकिन नाइट्रोजन की कमी है?', 'लोहे से समृद्ध है लेकिन उसमें नाइट्रोजन की कमी होती है?')],
          33:[('2019 में जल जीवन मिशन की शुरुआत के बाद से, जुलाई 2024 तक _______ करोड़ से अधिक ग्रामीण परिवारों को नल के पानी का कनेक्शन प्रदान किया गया है।',
               '2019 में शुरू हुए जल जीवन मिशन के तहत, जुलाई 2024 में नल के पानी के कनेक्शन वाले ग्रामीण परिवारों की संख्या _______ करोड़ को पार कर गई।')],
          45:[('इसके अंदर 0.5 सेमी चौड़ा एक रास्ता है।', 'इसके अंदर किनारों के साथ-साथ 0.5 सेमी चौड़ा एक रास्ता है।')]}
FIXED_STEM = {
 41: K(r'87 - 43 + 68 - (29 + 21) + 36 \times 2 = ?'),
 47: K(r'\dfrac{(82.5)^{2} - (69.5)^{2}}{26} = ?'),
}
Q42E = K(r'\{[(6 + 2) \times (5 - 3)] + [(12 \div 4) \times (7 - 2)]\} \div [(9 - 3) \times (2 + 1)]')
FIXED_STEM_L = {
 42: {'EN': 'Evaluate: ' + Q42E, 'HI': 'मान ज्ञात कीजिए: ' + Q42E},
 43: {'EN': 'Which of the following is greater than ' + F('9','16') + '?',
      'HI': 'निम्नलिखित में से कौन ' + F('9','16') + ' से बड़ा है?'},
}
FIXED_OPTS = {
 42: [F('31','18'), F('18','31'), F('13','81'), F('81','13')],
 43: [F('11','20'), F('5','8'), F('27','50'), F('13','32')],
 44: [F('11','5'), K(r'2\dfrac{1}{4}'), F('13','6'), F('21','10')],
}
KEY_FIX = {}
CLOZE = {61: 1, 62: 2, 63: 3, 64: 4, 65: 5}
# Q66 "is asking five" -> "is asking for five"; Q73/Q75 underlines lost -> restored; Q74 blank missing -> inserted
EN_EDIT = {66:[('The girl is asking five Rolls-Royce', 'The girl is asking for five Rolls-Royce')],
           73:[('implemented in letter and in spirit.', 'implemented <u>in letter and in spirit</u>.')],
           74:[('The college was inundated thousands of singers.', 'The college was inundated ______ thousands of singers.')],
           75:[('which was formed without taking its potential long-term', '<u>which was formed without taking its potential</u> long-term')]}
HI_EDIT = {}
# Q37 'PSLV- C5' spacing; Q56 ratio options spaced so they are KaTeX-wrapped (B1)
OPT_FIX = {37: {'PSLV- C5': 'PSLV-C5'}, 56: {'1:1': '1 : 1', '2:1': '2 : 1', '3:2': '3 : 2'}}
# Q61 official key D 'habit' does not fit "a valuable ____" (the ability to work in a team is a skill): options rebuilt so key D = skill,
# 'strength' (also fits) -> weakness, 'tool' -> hobby, misprint 'ski|' -> habit; Q32 'Nor' -> 'nor'; Q67/Q68 capitals; Q74 'ower' -> 'over';
# Q62 option D 'develop' (develop ideas also fits) -> 'hide'; Q78 option D 'Wait patiently' -> 'To wait patiently' (like the other options)
OPT_FIX_EN = {61: {'strength': 'weakness', 'tool': 'hobby', 'ski|': 'habit', 'habit': 'skill'}, 62: {'develop': 'hide'}, 32: {'Neither I Nor II': 'Neither I nor II'},
              67: {'clumsy': 'Clumsy'}, 68: {'increase': 'Increase', 'stretch': 'Stretch'}, 74: {'ower': 'over'}, 78: {'Wait patiently': 'To wait patiently'}}
# HI Q38 option C 'कथन (क्वथन)' -> क्वथन (बॉयलिंग)
OPT_FIX_HI = {38: {'कथन (क्वथन) एक थोक परिघटना (बल्क फेनोमेनन) है।': 'क्वथन (बॉयलिंग) एक थोक परिघटना (बल्क फेनोमेनन) है।'}}
ADD_OPT = {}
HI_STEM_FIX = {}
# Q68/Q69 stray space in the quotes; Q71 stem sharpened to bail (release during trial on the court's conditions)
HPD_STEM = {68: [("'असभ्य '", "'असभ्य'")], 69: [("'उपाय '", "'उपाय'")],
            71: [('जब किसी आरोपी को अदालत से अस्थायी रूप से रिहा किया जाता है, तो वह क्या होता है?',
                  'जब किसी आरोपी को मुकदमा चलने तक अदालत की शर्तों पर अस्थायी रूप से रिहा किया जाता है, तो इसे क्या कहते हैं?')]}
# Q61 option B 'निर्दयी' (also in common use) -> 'निरदय'; Q64 options B/D were the same word 'वक़्त' and C 'वक्त' (no nukta) is also
# accepted -> B 'वकत', C 'वक़त'; Q65 option B 'मुख्य साक्षी' (close to the key) -> 'चश्मदीद गवाह'; Q66 option A leading comma dropped
HPD_OPT = {61: {1: 'निरदय'}, 64: {1: 'वकत', 2: 'वक़त'}, 65: {1: 'चश्मदीद गवाह'}, 66: {0: 'प्रमाण की सीमा'}}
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
        if re.fullmatch(r'\d+( : \d+)+', v): v = K(v)
        out.append(v)
    if n in ADD_OPT: assert len(out) == 3; out.append(ADD_OPT[n])
    return out

def block(n, subj, concept, text, op, ans):
    return f"[Q{n}]\nSUBJECT: {subj}\nCONCEPT: {concept}\nTEXT: {text}\nA: {op[0]}\nB: {op[1]}\nC: {op[2]}\nD: {op[3]}\nANSWER: {ans}\n"

def header(lang): return f"# TRICKYSSC QUESTIONS\nEXAM: ssc-gd\nYEAR: 2026\nPAPER: {PAPER}\nLANG: {lang}\n"

# one cloze passage for Q61-65 (teamwork); comp on all five copies, instruction line stripped
PASSAGE_EN = re.sub(r'^Read the passage below and choose the correct word for each blank\.\[BR\]', '', clean(EN[60]['comp']))
assert all(EN[i]['comp'] == EN[60]['comp'] for i in range(60, 65)) and all(not EN[i]['comp'] for i in list(range(60)) + list(range(65, 80)))
assert all(PASSAGE_EN.count(f'({k})____') == 1 for k in range(1, 6)) and '[BR]' not in PASSAGE_EN and PASSAGE_EN.startswith('In any workplace')
PASSAGE_EN = re.sub(r'\((\d)\)____', r'(\1)_____', PASSAGE_EN)
# HI Part D passage items are Q76-Q80 (hi[95..99]); its two paragraphs are joined with a space
assert all(HI[i]['comp'] == HI[95]['comp'] for i in range(95, 100)) and all(not HI[i]['comp'] for i in range(80, 95))
HPD_PASSAGE = clean(HI[95]['comp']).replace('[BR]', ' ')
assert HPD_PASSAGE.startswith('कारागार व्यवस्था') and HPD_PASSAGE.count('इससे समाज') == 1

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
