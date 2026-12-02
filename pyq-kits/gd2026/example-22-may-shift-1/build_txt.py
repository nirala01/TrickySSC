import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conv import clean
from concepts import CON_EN, CON_HI
HERE = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(f'{HERE}/raw/data.json'))
EN, HI = o['en'], o['hi']
PREFIX = 'ssc-gd-2026-22-may-shift-1'
PAPER = 'SSC GD Constable 2026 May 22 Shift 1'
SUBJ = {0:'General Intelligence & Reasoning',1:'General Knowledge & General Awareness',2:'Elementary Mathematics',3:'English Language'}
FIG = {6, 7, 17, 18, 19}      # [FIGURE-BASED] stems
FIGOPT = {6, 7, 17, 18, 19}   # options are figures too
def K(x): return r'\( ' + x + r' \)'
def T(s): return r'\text{' + s + '}'
def F(a, b, tail=''): return K(r'\dfrac{' + a + '}{' + b + '}' + tail)
# Q8: the sixth cluster HI534 broke the letter rule shown by the first pair (ZX -> UW is -5, -1; L - 5 = G, K - 1 = J) -> GJ534 (EN + HI; key QS426 kept)
REP = {
 8:[('ZX212 : UW326 :: VT312 : ? :: LK420 : HI534', K(f"{T('ZX212')} : {T('UW326')} :: {T('VT312')} : ? :: {T('LK420')} : {T('GJ534')}"))],
 9:[('ZKP500 : WHM260 :: YXU600 : ? :: LTJ700 : IQG460', K(f"{T('ZKP500')} : {T('WHM260')} :: {T('YXU600')} : ? :: {T('LTJ700')} : {T('IQG460')}"))],
 10:[('1747 : 1693 :: 2564 : 2510 :: 4929 : ?', K('1747 : 1693 :: 2564 : 2510 :: 4929 : ?'))],
 11:[('765 : 994 :: 942 : ? :: 691 : 920', K('765 : 994 :: 942 : ? :: 691 : 920'))],
 20:[('2 : 5', K('2 : 5'))],
 53:[('(1/5)', K(r'\dfrac{1}{5}'))],
 58:[('1 : 2 : 3', K('1 : 2 : 3'))],
}
REP_EN = {
 5:[('I. June II. December', 'I. June[BR]II. December')],
 37:[('I. Mass Transport II. Logistics Infrastructure', 'I. Mass Transport[BR]II. Logistics Infrastructure')],
 38:[('I. Breast stroke II. Back stroke', 'I. Breast stroke[BR]II. Back stroke')],
 50:[('I. p = 27. II. 35', 'I. p = 27.[BR]II. 35')],
}
REP_HI = {5:[('I. जून II. दिसंबर', 'I. जून[BR]II. दिसंबर')]}
FIXED_STEM = {
 48: K(r'\sqrt{1156} + \sqrt{0.36} + \sqrt{0.0025} = ?'),
}
FIXED_STEM_L = {
 43: {'EN': r'Which of the following lies between \( 2\dfrac{1}{4} \) & \( 2\dfrac{3}{4} \)?',
      'HI': r'निम्नलिखित में से कौन \( 2\dfrac{1}{4} \) & \( 2\dfrac{3}{4} \) के बीच आता है?'},
 # EN source had "\rm X = …" but asked for 2x -> lower-case x as in the Hindi paper
 44: {'EN': r'If \( x = \sqrt{169} \times \sqrt{121} + \sqrt{64} \), then what is the value of 2x?',
      'HI': r'यदि \( x = \sqrt{169} \times \sqrt{121} + \sqrt{64} \) है, तो 2x का मान क्या है?'},
}
FIXED_OPTS = {
 43: [K(r'2\dfrac{9}{10}'), K(r'2\dfrac{5}{8}'), K(r'2\dfrac{7}{9}'), K(r'2\dfrac{5}{6}')],
}
KEY_FIX = {}
# Q73: sentence split into its four parts
EN_EDIT = {73:[('It is 14:25 hours now and the arrival time of the train is 14:30 hours, so we have to wait for five more minutes, and the train',
                'It is 14:25 hours now and the arrival / time of the train is 14:30 hours, so we / have to wait for five more minutes, and / the train')]}
HI_EDIT = {}
OPT_FIX = {20: {'7:9': '7 : 9'}}
# Q24: PM-DDKY annual outlay is Rs 24,000 crore (Cabinet, 16 Jul 2025) -> official key D (30000) was wrong; option texts C and D swapped so key D carries 24000
# Q63: the EN copy spelt option B "Niche" correctly (two correct words); the HI/GU copies have the intended misspelling "Nieche" -> restored
OPT_FIX_EN = {24: {'Rs. 24000 crores#C': 'Rs. 30000 crores', 'Rs. 30000 crores#D': 'Rs. 24000 crores'}, 63: {'Niche': 'Nieche'}}
OPT_FIX_HI = {24: {'24000 करोड़ रुपये#C': '30000 करोड़ रुपये', '30000 करोड़ रुपये#D': '24000 करोड़ रुपये'}}
HI_STEM_FIX = {}
HPD_STEM = {
 64: [('जिन चिन्हों का', 'जिन चिह्नों का')],
}
# source HI Part D options are wrapped in '...' (earlier shifts had none) -> quotes stripped
# Q64 'विराम-चिन्ह' -> 'विराम-चिह्न'; Q72 option C truncated -> completed; Q80 option C 'सुरक्षीतीकरण' (impossible spelling) -> 'सुरक्षितीकरण' (keys kept)
HPD_OPT = {64: {0: 'विराम-चिह्न'}, 72: {2: 'नियमों का समूह जो सुरक्षा सुनिश्चित करता है'}, 80: {2: 'सुरक्षितीकरण'}}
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
assert _n == 1 and PASSAGE_EN.startswith("Tribals may feel alienated") and '[BR]' not in PASSAGE_EN
RC_INSTR = ''
assert all(HI[i]['comp'] == HI[93]['comp'] for i in range(93, 98)) and all(not HI[i]['comp'] for i in list(range(80, 93)) + list(range(98, 100)))
HPD_PASSAGE = clean(HI[93]['comp'])
assert HPD_PASSAGE.startswith('आंतरिक सुरक्षा प्रणाली में गोपनीयता') and '[BR]' not in HPD_PASSAGE

def unq(s):
    s = s.strip()
    return s[1:-1].strip() if len(s) > 1 and s[0] == "'" and s[-1] == "'" else s

def build_en():
    out = [header('EN')]
    for i in range(80):
        q = EN[i]; n = i + 1
        t = stem(q, n, 'EN')
        if q['comp']:
            assert t.startswith(RC_INSTR), n
            t = t.replace('||', '[BR]')   # Q76 stem has its own line break; the only || is the passage separator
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
            t = f'PASSAGE (Q{HPD_RANGE[0]}–Q{HPD_RANGE[-1]}): ' + HPD_PASSAGE + ' || ' + t
        op = [HPD_OPT.get(n, {}).get(k, unq(clean(x).replace('​', ''))) for k, x in enumerate(q['opts'])]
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
