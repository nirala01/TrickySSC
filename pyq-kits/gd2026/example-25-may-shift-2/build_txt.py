import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conv import clean
from concepts import CON_EN, CON_HI
HERE = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(f'{HERE}/raw/data.json'))
EN, HI = o['en'], o['hi']
PREFIX = 'ssc-gd-2026-25-may-shift-2'
PAPER = 'SSC GD Constable 2026 May 25 Shift 2'
SUBJ = {0:'General Intelligence & Reasoning',1:'General Knowledge & General Awareness',2:'Elementary Mathematics',3:'English Language'}
FIG = {18, 19, 20}      # [FIGURE-BASED] stems
FIGOPT = {18, 19, 20}   # options are figures too
def K(x): return r'\( ' + x + r' \)'
def T(s): return r'\text{' + s + '}'
def F(a, b, tail=''): return K(r'\dfrac{' + a + '}{' + b + '}' + tail)
REP = {
 10:[('KH120 : GD500 :: JT320 : ? :: PO420 : LK800', K(T('KH120') + ' : ' + T('GD500') + ' :: ' + T('JT320') + ' : ? :: ' + T('PO420') + ' : ' + T('LK800')))],
 11:[('BKL780 : YHI540 :: ZMO600 : WJL360 :: ANP540 : ?', K(T('BKL780') + ' : ' + T('YHI540') + ' :: ' + T('ZMO600') + ' : ' + T('WJL360') + ' :: ' + T('ANP540') + ' : ?'))],
 12:[('8439 : 8482 :: 2724 : ? :: 39 : 82', K('8439 : 8482 :: 2724 : ? :: 39 : 82'))],
 13:[('175 : -101 :: 855 : ? :: 923 : 647', K('175 : -101 :: 855 : ? :: 923 : 647'))],
 52:[('3 : 5', K('3 : 5'))],
 54:[('3 : 8', K('3 : 8'))],
 59:[('14 : 11', K('14 : 11'))],
 60:[('(1/6)', K(r'\dfrac{1}{6}')), ('4 : 9', K('4 : 9')), ('3 : 5', K('3 : 5'))],
}
REP_EN = {}
REP_HI = {}
FIXED_STEM = {
 44: K(r'3\dfrac{1}{3} + 33\dfrac{1}{15} + 333\dfrac{1}{35} + \ldots + 33333\dfrac{1}{99} = ?'),
 46: K(r'50^{3} - 20^{3} - 3 \times 50 \times 20 \times 30 = ?'),
 49: K(r'1 + 3 + 5 + 7 + \ldots + 295 = ?'),
}
FIXED_STEM_L = {}
FIXED_OPTS = {
 44: [K(r'37035\dfrac{6}{11}'), K(r'37035\dfrac{5}{11}'), K(r'37036\dfrac{5}{11}'), K(r'37034\dfrac{6}{11}')],
 47: [K(r'5\sqrt{2}'), K(r'7\sqrt{2}'), K(r'4\sqrt{2}'), K(r'7\sqrt{3}')],
 48: [K(r'5\sqrt{2}'), K(r'4\sqrt{2}'), K(r'6\sqrt{2}'), K(r'7\sqrt{2}')],
 56: [K('3 : 2'), K('2 : 3'), K('1 : 5'), K('5 : 1')],
 60: [K('6 : 31'), K('7 : 30'), K('7 : 25'), K('5 : 24')],
}
KEY_FIX = {}
# Q9: "M sits third to the right of J" put M on K's seat (G second to the right of K and second to the left of J puts K third
#     to the right of J) -> "fourth to the right", which also matches the official key (third to the left of J = M)
# Q65: full stop moved out of the underline; Q67: the blank was missing; Q71/Q75: the underline was missing
# Q76-80 passage: CO2 -> CO₂
EN_EDIT = {9:[('M sits third to the right of J', 'M sits fourth to the right of J')],
           65:[('<u>Nervous.</u>', '<u>Nervous</u>.')],
           67:[('at the gate two hours', 'at the gate ____ two hours')],
           71:[('are disbursed judiciously and not misused', '<u>are disbursed judiciously and not misused</u>')],
           75:[('decided to merge together their individual businesses', '<u>decided to merge together their individual businesses</u>')]}
HI_EDIT = {}
# Q3 option B was a truncated "G" (all copies) -> "IG" (first letter right, second wrong); Q72 option B was an image of the word "at"
# Q73 option A "DCAN" (no sentence N) -> "DCAB"
OPT_FIX = {3: {'G#B': 'IG'}}
# Q28 option D "election of President" is ALSO a matter where the two Houses are equal -> "Voting on Demands for Grants" (Lok Sabha only), key B kept
OPT_FIX_EN = {28: {'election of President': 'Voting on Demands for Grants'}, 72: {'#B': 'at'}, 73: {'DCAN': 'DCAB'}}
OPT_FIX_HI = {28: {'राष्ट्रपति का निर्वाचन': 'अनुदान मांगों पर मतदान'}}
HI_STEM_FIX = {9: [('M, J के दाईं ओर तीसरे स्थान पर', 'M, J के दाईं ओर चौथे स्थान पर')],
               38: [('की अवधारणा के लेखक कौन थे?', 'की अवधारणा के लेखक थे?')]}
# HI Part D: Q65/Q66 stray spaces; Q72 grammar; Q62 जहीन (nukta optional) also correct -> ज़हिन; Q70 option B truncated;
# Q80 क्षेत्र निर्धारण also fitted "fixing the area's limits" -> घेराबंदी (key A सीमांकन kept)
HPD_STEM = {
 65: [("'चोर '", "'चोर'")],
 66: [("'अग्नि '", "'अग्नि'")],
 72: [('पारिभाषिक शब्दावली क्या होगा:', 'पारिभाषिक शब्दावली क्या होगी?')],
}
HPD_OPT = {62: {1: 'ज़हिन'}, 70: {1: 'किसी विषय पर जानकारी प्रदान करें'}, 80: {1: 'घेराबंदी'}}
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
        v = OPT_FIX.get(n, {}).get(v, v)
        fx = {**OPT_FIX.get(n, {}), **(OPT_FIX_EN if lang == 'EN' else OPT_FIX_HI).get(n, {})}
        v = fx.get(v + '#' + 'ABCD'[k], fx.get(v, v))
        if re.fullmatch(r'\d+ : \d+', v): v = K(v)
        out.append(v)
    return out

def block(n, subj, concept, text, op, ans):
    return f"[Q{n}]\nSUBJECT: {subj}\nCONCEPT: {concept}\nTEXT: {text}\nA: {op[0]}\nB: {op[1]}\nC: {op[2]}\nD: {op[3]}\nANSWER: {ans}\n"

def header(lang): return f"# TRICKYSSC QUESTIONS\nEXAM: ssc-gd\nYEAR: 2026\nPAPER: {PAPER}\nLANG: {lang}\n"

# one RC passage for Q76-80 (all five copies identical, no instruction in comp); each stem starts with the instruction line, stripped
assert all(EN[i]['comp'] == EN[75]['comp'] for i in range(75, 80)) and all(not EN[i]['comp'] for i in range(75))
PASSAGE_EN = clean(EN[75]['comp']).replace('CO2', 'CO₂')
assert PASSAGE_EN.startswith("We need a wide range") and '[BR]' not in PASSAGE_EN and 'CO₂' in PASSAGE_EN
RC_INSTR = 'Read the following passage carefully and answer the questions based on the passage:||'
# HI Part D passage items are Q73-Q77 (hi[92..96])
assert all(HI[i]['comp'] == HI[92]['comp'] for i in range(92, 97)) and all(not HI[i]['comp'] for i in list(range(80, 92)) + list(range(97, 100)))
HPD_PASSAGE = clean(HI[92]['comp'])
assert HPD_PASSAGE.startswith('आंतरिक सुरक्षा में') and '[BR]' not in HPD_PASSAGE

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
