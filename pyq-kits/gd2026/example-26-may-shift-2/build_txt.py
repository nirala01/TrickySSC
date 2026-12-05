import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conv import clean
from concepts import CON_EN, CON_HI
HERE = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(f'{HERE}/raw/data.json'))
EN, HI = o['en'], o['hi']
PREFIX = 'ssc-gd-2026-26-may-shift-2'
PAPER = 'SSC GD Constable 2026 May 26 Shift 2'
SUBJ = {0:'General Intelligence & Reasoning',1:'General Knowledge & General Awareness',2:'Elementary Mathematics',3:'English Language'}
FIG = {10, 11, 19, 20}      # [FIGURE-BASED] stems
FIGOPT = {10, 11, 19, 20}   # options are figures too
def K(x): return r'\( ' + x + r' \)'
def T(s): return r'\text{' + s + '}'
def F(a, b, tail=''): return K(r'\dfrac{' + a + '}{' + b + '}' + tail)
# B1: padded-colon analogies (Q5, Q12, Q14, Q15) and the Q52 ratio, both languages
REP = {
 5:[('? : WS :: XY : DB :: UE : AV', K('? : ' + T('WS') + ' :: ' + T('XY') + ' : ' + T('DB') + ' :: ' + T('UE') + ' : ' + T('AV')))],
 12:[('ART14 : EVX196 :: ? : RUX400 :: LPT17 : PTX289', K(T('ART14') + ' : ' + T('EVX196') + ' :: ? : ' + T('RUX400') + ' :: ' + T('LPT17') + ' : ' + T('PTX289')))],
 14:[('5497 : 5544 :: 6934 : 6981 :: 6377 : ?', K('5497 : 5544 :: 6934 : 6981 :: 6377 : ?'))],
 15:[('614 : 310 :: 308 : 157 :: 890 : ?', K('614 : 310 :: 308 : 157 :: 890 : ?'))],
 52:[('5 : 6', K('5 : 6'))],
}
# Q55/Q59 fractions as \dfrac (the HI copy had them inside \( \), stripped by stem())
REP_EN = {
 55:[('5/8 part', F('5','8') + ' part'), ('1/3 part', F('1','3') + ' part')],
 59:[('(5/11)', F('5','11'))],
}
REP_HI = {
 55:[('5/8 भाग', F('5','8') + ' भाग'), ('1/3 भाग', F('1','3') + ' भाग')],
 59:[('(5/11)', F('5','11'))],
}
FIXED_STEM = {
 43: K(r'\sqrt{30.25} + \sqrt{0.3025} + \sqrt{0.003025} + \sqrt{0.00003025} = ?'),
 46: K(r'11^{3} + 12^{3} + 13^{3} + \ldots + 40^{3} = ?'),
}
FIXED_STEM_L = {
 45: {'EN': 'If ' + K(r'\sqrt{18.49} + \sqrt{29 + x^{2}} = 19.3') + ', then what is the value of x?',
      'HI': 'यदि ' + K(r'\sqrt{18.49} + \sqrt{29 + x^{2}} = 19.3') + ' है, तो x का मान क्या है?'},
 51: {'EN': 'What is the Highest Common Factor of ' + F('8','9') + ', ' + F('16','27') + ' and ' + F('24','81') + '?',
      'HI': F('8','9') + ', ' + F('16','27') + ' तथा ' + F('24','81') + ' का महत्तम समापवर्तक क्या है?'},
}
FIXED_OPTS = {
 51: [F('8','81'), F('8','27'), F('24','27'), F('16','81')],
}
KEY_FIX = {}
# Q61-65 cloze (time management): the five stems differ in the source (Q65 is "…for each blank.[BR](5)") -> one form
CLOZE = {61: 1, 62: 2, 63: 3, 64: 4, 65: 5}
# Q67 the underlines were lost and every copy except GU spelt all four words right (key D) -> underlines + "overuns" restored from the GU copy
# Q73/Q75 underlines restored; Q74 the blank was missing ("bent buying")
EN_EDIT = {67:[('The minister assured that the infrastructure projects would be completed within the stipulated time frame despite the opposition raising concerns about cost overruns.',
                'The minister assured that the <u>infrastructure</u> projects would be completed within the <u>stipulated</u> time frame despite the <u>opposition</u> raising concerns about cost <u>overuns</u>.')],
           73:[('Many small investors got burns on their fingers in the stock', 'Many small investors <u>got burns on their fingers</u> in the stock')],
           74:[('The child is bent buying', 'The child is bent _______ buying')],
           75:[('"Yes my dear your sister\'s latest novel set', '"<u>Yes my dear your sister\'s latest novel</u> set')]}
HI_EDIT = {}
# Q3 option D was a tiny image of "Z" (all copies) -> typed
OPT_FIX = {3: {'#D': 'Z'}}
# Q63 "ist", Q65 "stressfu", Q77 "äre" (truncated / garbled in all copies); Q67 option D as in the sentence
OPT_FIX_EN = {63: {'ist': 'list'}, 65: {'stressfu': 'stressful'}, 77: {'äre': 'are'}, 67: {'overruns': 'overuns'}}
OPT_FIX_HI = {}
# HI Q35 "जुलाई 2023" (EN/GU July 2025; DAJGUA was launched in September 2024); HI Q26 statement and question split like EN
HI_STEM_FIX = {35: [('जुलाई 2023 में', 'जुलाई 2025 में')],
               26: [('चंद्र ग्रहण होता है। यदि', 'चंद्र ग्रहण होता है।[BR]यदि')]}
# HI Part D fixes (see README): Q74 the stem gave the keyed option away ("सुरक्षा जाँच"); Q75 every option was a kind of sign
HPD_STEM = {
 74: [('पुलिस द्वारा किसी क्षेत्र की सुरक्षा जाँच क्या कहलाती है?',
       'किसी आयोजन से पहले पुलिस द्वारा विस्फोटक या संदिग्ध वस्तुओं के लिए किसी स्थान की जो जाँच की जाती है, वह क्या कहलाती है?')],
 75: [('पुलिस द्वारा किसी क्षेत्र में लगाए गए संकेतक क्या कहलाते हैं?',
       'किसी खतरनाक क्षेत्र में लोगों को सावधान करने के लिए पुलिस द्वारा लगाए गए संकेतक क्या कहलाते हैं?')],
}
# Q65 option C "छुहारा-टोकरी" was also correctly spelt (two right pairs) -> one word misspelt
HPD_OPT = {65: {2: 'छुहारा-टोकरि'}}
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
    return out

def block(n, subj, concept, text, op, ans):
    return f"[Q{n}]\nSUBJECT: {subj}\nCONCEPT: {concept}\nTEXT: {text}\nA: {op[0]}\nB: {op[1]}\nC: {op[2]}\nD: {op[3]}\nANSWER: {ans}\n"

def header(lang): return f"# TRICKYSSC QUESTIONS\nEXAM: ssc-gd\nYEAR: 2026\nPAPER: {PAPER}\nLANG: {lang}\n"

# one cloze passage for Q61-65 (time management); every comp starts with the instruction line -> stripped
PASSAGE_EN = re.sub(r'^Read the passage below and choose the correct word for each blank\.\[BR\]', '', clean(EN[60]['comp']))
assert all(EN[i]['comp'] == EN[60]['comp'] for i in range(60, 65)) and all(not EN[i]['comp'] for i in list(range(60)) + list(range(65, 80)))
assert all(PASSAGE_EN.count(f'({k})_______') == 1 for k in range(1, 6)) and '[BR]' not in PASSAGE_EN and PASSAGE_EN.startswith('Time management')
# HI Part D passage items are Q76-Q80 (hi[95..99]); comp ends with the instruction line -> stripped
assert all(HI[i]['comp'] == HI[95]['comp'] for i in range(95, 100)) and all(not HI[i]['comp'] for i in range(80, 95))
HPD_PASSAGE = re.sub(r'\[BR\]उपरोक्त गद्यांश के आधार पर प्रश्न का उत्तर दें:$', '', clean(HI[95]['comp']))
assert HPD_PASSAGE.startswith('आंतरिक सुरक्षा') and '[BR]' not in HPD_PASSAGE

def unq(s):
    s = s.strip()
    return s[1:-1].strip() if len(s) > 1 and s[0] == "'" and s[-1] == "'" else s

def build_en():
    out = [header('EN')]
    for i in range(80):
        q = EN[i]; n = i + 1
        if n in CLOZE:
            t = f'PASSAGE (Q61–Q65): ' + PASSAGE_EN + f' || Choose the correct word for blank ({CLOZE[n]}).'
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
    assert all(EN[i]['cidx'] == HI[i]['cidx'] == o['gu'][i]['cidx'] for i in range(100)), 'en/hi/gu keys differ'
    assert all(EN[i]['si'] == HI[i]['si'] for i in range(100))
    assert all(len(q['opts']) == 4 for q in EN[:80] + HI[80:])
    open(f'{HERE}/out/{PREFIX}-questions-EN.txt', 'w', encoding='utf-8').write(build_en())
    open(f'{HERE}/out/{PREFIX}-questions-HI-partD.txt', 'w', encoding='utf-8').write(build_hi_partd())
    json.dump(hi_q1_60(), open(f'{HERE}/hi_q1_60.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('ok')
