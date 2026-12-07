import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conv import clean
from concepts import CON_EN, CON_HI
HERE = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(f'{HERE}/raw/data.json'))
EN, HI = o['en'], o['hi']
PREFIX = 'ssc-gd-2026-29-may-shift-3'
PAPER = 'SSC GD Constable 2026 May 29 Shift 3'
SUBJ = {0:'General Intelligence & Reasoning',1:'General Knowledge & General Awareness',2:'Elementary Mathematics',3:'English Language'}
FIG = {10, 11, 19, 20}      # [FIGURE-BASED] stems
FIGOPT = {10, 11, 19, 20}   # options are figures too
def K(x): return r'\( ' + x + r' \)'
def T(s): return r'\text{' + s + '}'
def F(a, b, tail=''): return K(r'\dfrac{' + a + '}{' + b + '}' + tail)
def M(w, a, b): return K(w + r'\dfrac{' + a + '}{' + b + '}')
def AN(*pairs): return K(' :: '.join((a if a == '?' else T(a)) + ' : ' + (b if b == '?' else T(b)) for a, b in pairs))
# B1: letter analogy Q5, letter-number analogy Q12 (\text{}), number analogies Q14/Q15 (both languages); Q4 stray space before the comma
REP = {
 4:[('? , VJ', '?, VJ')],
 5:[('YJ : UE :: ? : PX :: KB : GW', AN(('YJ','UE'),('?','PX'),('KB','GW')))],
 12:[('AKT82 : EOY164 :: LMN61 : PQS122 :: CJP93 : ?', AN(('AKT82','EOY164'),('LMN61','PQS122'),('CJP93','?')))],
 14:[('4244 : 4197 :: 6679 : 6632 :: ? : 2367', K('4244 : 4197 :: 6679 : 6632 :: ? : 2367'))],
 15:[('198 : 386 :: 502 : 994 :: ? : 1600', K('198 : 386 :: 502 : 994 :: ? : 1600'))],
}
# Q38 stem said "the proportion of population ... is projected to increase to ___ crores" — a number in crore is a population, not a
# proportion (report: 10 crore in 2011 -> 23 crore in 2036, share 8.4% -> 15%) -> reworded; Q45 'number is' -> 'numbers is';
# Q47 'One of the diagonal' -> 'One of its diagonals'; Q50 'age of 10th persons' -> 'age of a 10th person'
REP_EN = {38:[('the proportion of population of the elder ages (60 years and above) is projected to increase to _____ crores in 2036.',
               'the population of the older ages (60 years and above) is projected to increase to about _____ crore in 2036.')],
          45:[('Which of the following number is divisible', 'Which of the following numbers is divisible')],
          47:[('One of the diagonal is 40 cm.', 'One of its diagonals is 40 cm.')],
          50:[('If the age of 10th persons is added, then the average remains same.', 'If the age of a 10th person is added, then the average remains the same.')]}
# HI Q28 'रीढ़ की हड्डी (स्पाइनल कॉर्ड)' — spinal cord is मेरुरज्जु (रीढ़ की हड्डी is the vertebral column, i.e. the answer itself)
REP_HI = {38:[('2036 में बुजुर्ग आयु (60 वर्ष और उससे अधिक) की जनसंख्या का अनुपात बढ़कर _____ करोड़ होने का अनुमान है।',
               '2036 में वृद्ध आयु वर्ग (60 वर्ष और उससे अधिक) की जनसंख्या बढ़कर लगभग _____ करोड़ होने का अनुमान है।')],
          28:[('रीढ़ की हड्डी (स्पाइनल कॉर्ड) की रक्षा किसके द्वारा की जाती है:', 'मेरुरज्जु (स्पाइनल कॉर्ड) की रक्षा किसके द्वारा की जाती है?')]}
FIXED_STEM = {
 41: K(r'(78 + 45) - 64 \times 2 + 93 = ?'),
 42: K(r'87 - 45 + (61 + 18) \times 2 - 49 = ?'),
 43: K(r'666\dfrac{1}{3} + 666\dfrac{1}{15} + 666\dfrac{1}{35} + \ldots + 666\dfrac{1}{143} = ?'),
 46: K(r'\sqrt{1024} + \sqrt{0.49} + \sqrt{0.0049} = ?'),
 48: K(r'1 + 3 + 5 + 7 + \ldots + 355 = ?'),
}
FIXED_STEM_L = {}
FIXED_OPTS = {
 43: [M('3997','1','13'), M('3996','6','13'), M('3996','7','13'), M('3997','6','13')],
 49: [F('N','12'), F('N','9'), F('N','3'), F('N','7')],
}
KEY_FIX = {}
CLOZE = {61: 1, 62: 2, 63: 3, 64: 4, 65: 5}
# Q67 underlines lost and the misspelling kept only in the stem -> restored; Q72/Q74 underlines restored; Q73 blank missing -> inserted;
# Q76 'in evenings' -> 'in the evenings' (so that 'than' is the only error)
EN_EDIT = {67:[('their dedication, sacrifise, and relentless service during the pandemic.',
                'their <u>dedication</u>, <u>sacrifise</u>, and <u>relentless</u> service during the <u>pandemic</u>.')],
           72:[('continued to drag their foot on implementing', 'continued to <u>drag their foot</u> on implementing')],
           73:[('The chairman is with the officers', 'The chairman is ______ with the officers')],
           74:[('Three-fourth of the cake has been eaten by the guests', '<u>Three-fourth of the cake has been eaten</u> by the guests')],
           76:[('watching TV in evenings.', 'watching TV in the evenings.')]}
HI_EDIT = {}
# Q3 option A '3' (a digit in a letter series) -> 'S'; option C is a 7x10 px image of the letter R -> typed
OPT_FIX = {3: {'3': 'S', '#C': 'R'}}
# Q63 official key D 'applications', but 'job hunting' and 'job search' fit equally well -> those two options changed to forms that do
# not fit (hunted / searched), key D kept; Q66 EN/HI copies had all of Vitiate / Veracity / Vermilion spelt right (key A) -> the
# misspellings of the GU copy restored (Veraicity, Vermelion); Q67 option B shows the word as printed in the sentence; Q59 'percentage'
# -> 'percent'; Q68/Q78 capitals; Q75 'Wil' -> 'will'
OPT_FIX_EN = {59: {'12 percentage': '12 percent', '15 percentage': '15 percent', '13.33 percentage': '13.33 percent', '18 percentage': '18 percent'},
              63: {'hunting': 'hunted', 'search': 'searched'},
              66: {'Veracity': 'Veraicity', 'Vermilion': 'Vermelion'}, 67: {'sacrifice': 'sacrifise'},
              68: {'onerous': 'Onerous', 'simple': 'Simple'}, 75: {'Wil': 'will'}, 78: {'common': 'Common'}}
# HI Q22 'मन्नार आयोग' / 'सरकारी आयोग' -> राजमन्नार / सरकारिया
OPT_FIX_HI = {22: {'मन्नार आयोग (Rajamannar Commission)': 'राजमन्नार आयोग (Rajamannar Commission)',
                   'सरकारी आयोग (Sarkaria Commission)': 'सरकारिया आयोग (Sarkaria Commission)'}}
ADD_OPT = {}
HI_STEM_FIX = {}
# Q71 stem sharpened to the sentence order (दंडादेश); Q75 stem repeated the answer word for word ('चेतावनी देना') -> reworded
HPD_STEM = {71: [('किसी केस में अदालत के निर्णय के बाद जो आदेश जारी होता है, वह क्या कहलाता है?',
                  'किसी आपराधिक मामले में दोष सिद्ध होने के बाद अदालत सज़ा का जो आदेश जारी करती है, वह क्या कहलाता है?')],
            75: [('पुलिस द्वारा किसी व्यक्ति को चेतावनी देना क्या कहलाता है?',
                  'पुलिस द्वारा किसी व्यक्ति को भविष्य में वही गलती न दोहराने के लिए सावधान करना क्या कहलाता है?')]}
# Q63 option B 'महत्व' is in wide accepted use beside the key 'महत्त्व' -> 'महत्तव'
HPD_OPT = {63: {1: 'महत्तव'}}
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

# one cloze passage for Q61-65 (libraries); comp on all five copies, instruction line stripped (Q62/Q63 also carry an instruction in the stem)
PASSAGE_EN = re.sub(r'^Read the passage below and choose the correct word for each blank\.\[BR\]', '', clean(EN[60]['comp']))
assert all(EN[i]['comp'] == EN[60]['comp'] for i in range(60, 65)) and all(not EN[i]['comp'] for i in list(range(60)) + list(range(65, 80)))
assert all(PASSAGE_EN.count(f'({k})_______') == 1 for k in range(1, 6)) and '[BR]' not in PASSAGE_EN and PASSAGE_EN.startswith('Libraries have always')
PASSAGE_EN = re.sub(r'\((\d)\)_______', r'(\1)_____', PASSAGE_EN)
# HI Part D passage items are Q76-Q80 (hi[95..99]); the trailing '[BR]उपरोक्त गद्यांश के आधार पर प्रश्न का उत्तर दें:' line is sliced off
assert all(HI[i]['comp'] == HI[95]['comp'] for i in range(95, 100)) and all(not HI[i]['comp'] for i in range(80, 95))
HPD_PASSAGE = clean(HI[95]['comp'])
assert HPD_PASSAGE.endswith('[BR]उपरोक्त गद्यांश के आधार पर प्रश्न का उत्तर दें:')
HPD_PASSAGE = HPD_PASSAGE[:HPD_PASSAGE.rindex('[BR]')]
assert HPD_PASSAGE.startswith('आतंकवाद से संबंधित') and '[BR]' not in HPD_PASSAGE and HPD_PASSAGE.endswith('पाई जा सकती है।')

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
