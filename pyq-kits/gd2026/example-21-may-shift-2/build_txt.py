import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conv import clean
from concepts import CON_EN, CON_HI
HERE = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(f'{HERE}/raw/data.json'))
EN, HI = o['en'], o['hi']
PREFIX = 'ssc-gd-2026-21-may-shift-2'
PAPER = 'SSC GD Constable 2026 May 21 Shift 2'
SUBJ = {0:'General Intelligence & Reasoning',1:'General Knowledge & General Awareness',2:'Elementary Mathematics',3:'English Language'}
FIG = {6, 7, 17, 18, 19}      # [FIGURE-BASED] stems
FIGOPT = {6, 7, 17, 18, 19}   # options are figures too
def K(x): return r'\( ' + x + r' \)'
def T(s): return r'\text{' + s + '}'
def F(a, b, tail=''): return K(r'\dfrac{' + a + '}{' + b + '}' + tail)
REP = {
 8:[('KP130 : JO250 :: AK100 : ? :: PR250 : OQ370', K(f"{T('KP130')} : {T('JO250')} :: {T('AK100')} : ? :: {T('PR250')} : {T('OQ370')}"))],
 9:[('ADE100 : HFB150 :: BFG200 : ? :: KPS300 : VRL450', K(f"{T('ADE100')} : {T('HFB150')} :: {T('BFG200')} : ? :: {T('KPS300')} : {T('VRL450')}"))],
 10:[('8158 : 8205 :: 7854 : ? :: 4911 : 4958', K('8158 : 8205 :: 7854 : ? :: 4911 : 4958'))],
 11:[('137 : 279 :: 888 : ? :: 435 : 875', K('137 : 279 :: 888 : ? :: 435 : 875'))],
 20:[('3 : 8', K('3 : 8'))],
 57:[('1/4', K(r'\dfrac{1}{4}'))],
}
REP_EN = {35:[('I. Bombay II. Pune', 'I. Bombay[BR]II. Pune')]}
REP_HI = {}
FIXED_STEM = {
 44: K(r'\dfrac{\sqrt{20} + \sqrt{45}}{\sqrt{5}} = ?'),
 47: K(r'\dfrac{(173 + 258)^2 - (173 - 258)^2}{173 \times 258} = ?'),
 48: K(r'55 \times (40^2 + 30^2 - 1300) = ?'),
 49: K(r'1^3 + 2^3 + 3^3 + \ldots + 40^3 = ?'),
}
FIXED_STEM_L = {}
FIXED_OPTS = {
 43: [F('15', '17'), F('13', '15'), F('17', '19'), F('19', '21')],
}
KEY_FIX = {}
EN_EDIT = {}
HI_EDIT = {}
OPT_FIX = {}
# Q73 option A said "which was" while the sentence in the stem says "that was" -> matched to the stem (key B kept)
# Q74 option D is a 10x11 px image of the word "in" in en/hi/gu -> typed
OPT_FIX_EN = {73: {'I read a great story which was#A': 'I read a great story that was'}, 74: {'#D': 'in'}}
OPT_FIX_HI = {}
HI_STEM_FIX = {
 21: [('__अरब सागर', '______ अरब सागर')],
 42: [('(19 x 2)', '(19 × 2)')],
 52: [('छात्रों की वह अधिकतम ज्ञात कीजिए', 'छात्रों की वह अधिकतम संख्या ज्ञात कीजिए')],
}
HPD_STEM = {
 64: [('यदि विराम-चिन्ह का प्रयोग न किया जाए तो _ का _ हो जाता है।', 'यदि विराम-चिह्न का प्रयोग न किया जाए तो ______ का ______ हो जाता है।')],
}
# Q61: options B and C were the same 'अभीमान' in the source -> C replaced; Q79 'ज़प्ती' -> 'ज़ब्ती' (key A kept)
HPD_OPT = {61: {2: 'अभिमाण'}, 79: {0: 'ज़ब्ती'}}
# the Hindi Part D passage for Q74-Q78 is MISSING in the source (comp empty in en/hi/gu) -> our own passage
HPD_PASSAGE = ("किसी भी आपराधिक जाँच में दस्तावेज़ीकरण की भूमिका निर्णायक होती है। घटनास्थल का विवरण, गवाहों के बयान, ज़ब्त की गई वस्तुओं की सूची "
 "और जाँच की हर कार्रवाई का समय सहित लिखित रिकॉर्ड ही बाद में न्यायालय के सामने सच्चाई सिद्ध करता है। साक्ष्यों का व्यवस्थित संकलन न्यायिक प्रक्रिया "
 "को मजबूत बनाता है, क्योंकि सुव्यवस्थित फ़ाइल से न्यायालय घटनाओं की कड़ियाँ आसानी से जोड़ पाता है। इसके विपरीत, लापरवाहीपूर्ण दस्तावेज़ीकरण से "
 "रिकॉर्ड में विसंगतियाँ रह जाती हैं, जिनका लाभ अंततः अपराधी को मिल सकता है और वह संदेह का लाभ लेकर छूट सकता है। इसलिए जाँच प्रक्रिया में "
 "दस्तावेज़ प्रबंधन को सबसे प्रमुख पक्ष माना जाता है। हर पुलिसकर्मी से अपेक्षा की जाती है कि वह जल्दबाज़ी के बजाय सटीकता और व्यवस्थित कार्य को "
 "प्राथमिकता दे, क्योंकि एक छोटी-सी चूक भी पूरे मामले को कमज़ोर कर सकती है।")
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
        v = OPT_FIX.get(n, {}).get(v, v)
        fx = {**OPT_FIX.get(n, {}), **(OPT_FIX_EN if lang == 'EN' else OPT_FIX_HI).get(n, {})}
        v = fx.get(v + '#' + 'ABCD'[k], fx.get(v, v))
        if re.fullmatch(r'\d+ : \d+', v): v = K(v)
        out.append(v)
    return out

def block(n, subj, concept, text, op, ans):
    return f"[Q{n}]\nSUBJECT: {subj}\nCONCEPT: {concept}\nTEXT: {text}\nA: {op[0]}\nB: {op[1]}\nC: {op[2]}\nD: {op[3]}\nANSWER: {ans}\n"

def header(lang): return f"# TRICKYSSC QUESTIONS\nEXAM: ssc-gd\nYEAR: 2026\nPAPER: {PAPER}\nLANG: {lang}\n"

# one RC passage for Q76-80 (all five copies identical); comp starts with the generic instruction line, which is dropped
assert all(EN[i]['comp'] == EN[75]['comp'] for i in range(75, 80)) and all(not EN[i]['comp'] for i in range(75))
PASSAGE_EN, _n = re.subn(r'^Read the following passage carefully and answer the questions based on the passage:\s*\[BR\]', '', clean(EN[75]['comp']))
assert _n == 1 and PASSAGE_EN.startswith("It can be difficult to bring together") and '[BR]' not in PASSAGE_EN
RC_INSTR = ''
assert all(not HI[i]['comp'] for i in range(80, 100))

def build_en():
    out = [header('EN')]
    for i in range(80):
        q = EN[i]; n = i + 1
        t = stem(q, n, 'EN')
        if q['comp']:
            assert t.startswith(RC_INSTR), n
            t = 'PASSAGE (Q76–Q80): ' + PASSAGE_EN + ' || ' + t[len(RC_INSTR):]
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
            t = 'PASSAGE (Q74–Q78): ' + HPD_PASSAGE + ' || ' + t
        op = [HPD_OPT.get(n, {}).get(k, clean(x).replace('​', '')) for k, x in enumerate(q['opts'])]
        out.append(block(n, 'Hindi Language', CON_HI[n], t, op, 'ABCD'[q['cidx']]))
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
