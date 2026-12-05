import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conv import clean
from concepts import CON_EN, CON_HI
HERE = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(f'{HERE}/raw/data.json'))
EN, HI = o['en'], o['hi']
PREFIX = 'ssc-gd-2026-25-may-shift-3'
PAPER = 'SSC GD Constable 2026 May 25 Shift 3'
SUBJ = {0:'General Intelligence & Reasoning',1:'General Knowledge & General Awareness',2:'Elementary Mathematics',3:'English Language'}
FIG = {18, 19, 20}      # [FIGURE-BASED] stems
FIGOPT = {18, 19, 20}   # options are figures too
def K(x): return r'\( ' + x + r' \)'
def T(s): return r'\text{' + s + '}'
def F(a, b, tail=''): return K(r'\dfrac{' + a + '}{' + b + '}' + tail)
REP = {
 9:[('1/3', F('1','3')), ('1/4', F('1','4'))],
 10:[('7109 : 7164 :: 6293 : ? :: 2735 : 2790', K('7109 : 7164 :: 6293 : ? :: 2735 : 2790'))],
 11:[('1244 : ? :: 3388 : 3345 :: 724 : 681', K('1244 : ? :: 3388 : 3345 :: 724 : 681'))],
 46:[('(7/12)', F('7','12'))],
 57:[('13 : 10', K('13 : 10'))],
 58:[('(1/2)', F('1','2')), ('1/3', F('1','3'))],
 60:[('3 : 2', K('3 : 2'))],
}
# Q43 EN plain "x" for the wall size -> × (the HI paper already has ×); Q56 A^2 typed as KaTeX
REP_EN = {37:[('I. Proteins II. Chlorophyll', 'I. Proteins[BR]II. Chlorophyll')], 43:[('20 m x 15 m', '20 m × 15 m'), ('30 m x 20 m', '30 m × 20 m')], 56:[('A^{2}', K('A^{2}'))]}
REP_HI = {56:[('A^2', K('A^{2}'))]}
FIXED_STEM = {
 49: K(r'38^{2} + 41^{2} - 29^{2} - 36^{2} = ?'),
 53: K(r'11^{2} + 12^{2} + 13^{2} + \ldots + 25^{2} = ?'),
}
FIXED_STEM_L = {}
FIXED_OPTS = {
 46: [F('2','3'), F('5','8'), F('11','8'), F('13','24')],
 51: [K(r'13\sqrt{2}'), K(r'12\sqrt{2}'), K(r'12\sqrt{3}'), K(r'11\sqrt{3}')],
 59: [F('37','5'), F('133','20'), F('25','3'), F('46','5')],
}
KEY_FIX = {}
# Q63: the EN/HI copies lost the underlines AND spelt all four words right; the GU copy keeps "deforrestation" (key A) -> restored
# Q70: the blank was missing; Q71: space before the underline; Q75: the underline was missing
EN_EDIT = {63:[('unchecked deforestation in the Amazon could accelerate climate, biodiversity, and ecosystem degradation.',
                'unchecked <u>deforrestation</u> in the Amazon could <u>accelerate</u> climate, <u>biodiversity</u>, and ecosystem <u>degradation</u>.')],
           70:[('oranges the tree', 'oranges _____ the tree')],
           71:[('The police<u> has arrested', 'The police <u>has arrested')],
           75:[('Mount Everest is not small feat;', 'Mount Everest <u>is not small feat</u>;')]}
HI_EDIT = {}
# Q3 options A and D were tiny images of "LL" and "JJ" (all copies) -> typed
OPT_FIX = {3: {'#A': 'LL', '#D': 'JJ'}}
# Q36 "Apis florae" -> Apis florea (the little bee); HI option D was EMPTY in the source -> ऐपिस मेलिफेरा
# Q55 EN options spaced like the HI paper ("X + 8" -> "x + 8"); Q63 option restored to the misspelling; Q64 ("misspelt") — all copies spelt
# all four right, the source solution names "Quicksilvar" as the misspelling of the key -> option D "Quicksilvar"; Q65 "Rationa" -> "Rational"
OPT_FIX_EN = {36: {'Apis florae': 'Apis florea'}, 55: {'x+7': 'x + 7', 'x+3': 'x + 3', 'X + 8': 'x + 8'},
              63: {'deforestation': 'deforrestation'}, 64: {'Quicksilver': 'Quicksilvar'}, 65: {'Rationa': 'Rational'}}
# HI Q45 options C/D were 45% / 50% while EN/GU have 62% / 72% -> matched to EN/GU (key A 42% unaffected)
OPT_FIX_HI = {36: {'ऐपिस फ्लोरी': 'ऐपिस फ्लोरिया', '#D': 'ऐपिस मेलिफेरा'}, 45: {'45%#C': '62%', '50%#D': '72%'}}
HI_STEM_FIX = {36: [('किस मक्खी को लिटिल मक्खी कहा जाता है?', "किस मधुमक्खी को 'लिटिल बी' (छोटी मधुमक्खी) कहा जाता है?")],
               8: [('C, F के बाईं ओर से दूसरे (दाईं ओर दूसरे) स्थान पर है।', 'C, F के दाईं ओर दूसरे स्थान पर है।')]}
# HI Part D fixes (see README)
HPD_STEM = {
 65: [("'सदाचार '", "'सदाचार'")],
 66: [('किस प्रक्रिया में कर्मी को आगे काम करने के लिए योग्य ठहराया जाता है?',
       'किस प्रक्रिया में किसी कर्मी की योग्यता की जाँच करके उसे आगे काम करने के लिए योग्य होने का प्रमाण दिया जाता है?')],
 68: [('अपराध से संबंधित वस्तु को जब्त करने की प्रक्रिया क्या कहलाती है?',
       'अपराध से संबंधित वस्तु को पुलिस द्वारा कानूनी रूप से अपने अधिकार में लेने की प्रक्रिया क्या कहलाती है?')],
 75: [('इससे क्या बढ़ता है?', 'गद्यांश के अनुसार, प्रभावी नेतृत्व से संगठनात्मक अनुशासन के साथ-साथ और क्या बढ़ता है?')],
 78: [('पुलिस द्वारा नागरिकों की मदद के लिए बनाई गई व्यवस्था क्या कहलाती है?',
       'पुलिस द्वारा नागरिकों की मदद के लिए बनाई गई संगठित व्यवस्था (हेल्पलाइन, सहायता डेस्क आदि का पूरा ढाँचा) क्या कहलाती है?')],
 79: [('पुलिस द्वारा जारी पहचान चिह्न को क्या कहा जाता है?',
       'पुलिस द्वारा जारी वह निशान, जिसे देखकर किसी पुलिसकर्मी या पुलिस वाहन को पहचाना जाता है, क्या कहलाता है?')],
}
HPD_OPT = {62: {1: 'राजसुय'}, 68: {2: 'ज़ब्ती'}, 78: {0: 'सुरक्षा घेरा'},
           79: {0: 'प्रतीक चिह्न', 1: 'सेवा चिह्न', 3: 'अधिकारी चिह्न'}}
# en/hi/gu cidx say D for Q69 and Q75, but the source's own solutions (all three languages) say भगोड़ा (B) and कार्यक्षमता (A)
HPD_KEY_FIX = {69: 'B', 75: 'A'}
HPD_PASSAGE = None
HPD_RANGE = range(73, 78)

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

# one RC passage for Q76-80 (curriculum engagement; all five copies identical, no instruction in comp); each stem starts with the instruction line, stripped
assert all(EN[i]['comp'] == EN[75]['comp'] for i in range(75, 80)) and all(not EN[i]['comp'] for i in range(75))
PASSAGE_EN = clean(EN[75]['comp'])
assert PASSAGE_EN.startswith("Curriculum is usually") and '[BR]' not in PASSAGE_EN
RC_INSTR = 'Read the following passage carefully and answer the questions based on the passage:||'
# HI Part D passage items are Q73-Q77 (hi[92..96])
assert all(HI[i]['comp'] == HI[92]['comp'] for i in range(92, 97)) and all(not HI[i]['comp'] for i in list(range(80, 92)) + list(range(97, 100)))
HPD_PASSAGE = clean(HI[92]['comp'])
assert HPD_PASSAGE.startswith('आंतरिक सुरक्षा में नेतृत्व') and '[BR]' not in HPD_PASSAGE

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
            t = t[len(RC_INSTR):].replace('||', '[BR]')   # the only || is the passage separator
            t = 'PASSAGE (Q76–Q80): ' + PASSAGE_EN + ' || ' + t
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
