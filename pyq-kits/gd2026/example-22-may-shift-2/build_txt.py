import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conv import clean
from concepts import CON_EN, CON_HI
HERE = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(f'{HERE}/raw/data.json'))
EN, HI = o['en'], o['hi']
PREFIX = 'ssc-gd-2026-22-may-shift-2'
PAPER = 'SSC GD Constable 2026 May 22 Shift 2'
SUBJ = {0:'General Intelligence & Reasoning',1:'General Knowledge & General Awareness',2:'Elementary Mathematics',3:'English Language'}
FIG = {18, 19, 20}      # [FIGURE-BASED] stems
FIGOPT = {18, 19, 20}   # options are figures too
def K(x): return r'\( ' + x + r' \)'
def T(s): return r'\text{' + s + '}'
def F(a, b, tail=''): return K(r'\dfrac{' + a + '}{' + b + '}' + tail)
def M(w, a, b): return K(w + r'\dfrac{' + a + '}{' + b + '}')
REP = {
 10:[('AD642 : CG142 :: KO900 : MR400 :: LP850 : ?', K(f"{T('AD642')} : {T('CG142')} :: {T('KO900')} : {T('MR400')} :: {T('LP850')} : ?"))],
 11:[('BK90 : HG225 :: DL100 : JH250 :: KW120 : ?', K(f"{T('BK90')} : {T('HG225')} :: {T('DL100')} : {T('JH250')} :: {T('KW120')} : ?"))],
 12:[('6505 : 6544 :: 8369 : ? :: 55 : 94', K('6505 : 6544 :: 8369 : ? :: 55 : 94'))],
 13:[('? : 218 :: 388 : 70 :: 827 : 509', K('? : 218 :: 388 : 70 :: 827 : 509'))],
 56:[('40/25', K(r'\dfrac{40}{25}'))],
 59:[('(4x + 3y) : (4x - 3y) = 14 : 5', K('(4x + 3y) : (4x - 3y) = 14 : 5')), ('x : y', K('x : y'))],
 60:[('7 : 2', K('7 : 2')), ('1/3', K(r'\dfrac{1}{3}'))],
}
REP_EN = {}
REP_HI = {}
FIXED_STEM = {
 44: K(r'\dfrac{5}{6} - \left( \dfrac{1}{3} \times \dfrac{2}{5} \right) = ?'),
}
FIXED_STEM_L = {
 45: {'EN': r'Which of the following lies between \( 3\dfrac{1}{5} \) & \( 3\dfrac{3}{5} \)?',
      'HI': r'निम्नलिखित में से कौन \( 3\dfrac{1}{5} \) & \( 3\dfrac{3}{5} \) के बीच आता है?'},
}
FIXED_OPTS = {
 44: [F('3','11'), F('7','10'), F('11','15'), F('3','5')],
 45: [M('3','7','11'), M('3','2','5'), M('3','7','10'), M('3','9','11')],
 48: [K(r'12\sqrt{2}'), K(r'9\sqrt{2}'), K(r'11\sqrt{2}'), K(r'13\sqrt{2}')],
}
KEY_FIX = {}
# Q62: the stem asks for "the underlined word" but no word was underlined -> <u>vanish</u>; Q72: full stop moved outside the underline (options have none)
EN_EDIT = {62:[('made the rabbit vanish in', 'made the rabbit <u>vanish</u> in')],
           72:[('<u>an attempt to fish into troubled waters.</u>', '<u>an attempt to fish into troubled waters</u>.')]}
HI_EDIT = {}
# Q4: option D was a 12x10 px image of the letters "NI" (same image in en/hi/gu) -> typed
OPT_FIX = {4: {'#D': 'NI'}}
# Q65: option D "dleness" (first letter lost) -> "Idleness"
OPT_FIX_EN = {65: {'dleness': 'Idleness'}}
OPT_FIX_HI = {}
# HI Q31: Hindi copy says "अगस्त 2023" while EN says August 2025 (CATCH was launched in Aug 2025) -> 2025
HI_STEM_FIX = {31: [('अगस्त 2023', 'अगस्त 2025')]}
# HI Part D: Q61 आहार्य / आहारी are also correctly spelt words -> stem anchored to the meaning 'भोजन' (key A आहार kept);
# Q64/Q72 stems end in ':' -> '?'
HPD_STEM = {
 61: [('विकल्पों में से <u>शुद्ध</u> शब्द', "विकल्पों में से 'भोजन' के अर्थ वाला <u>शुद्ध</u> शब्द")],
 64: [('पारिभाषिक शब्द है:', 'पारिभाषिक शब्द है?')],
 72: [('शब्दावली क्या होगी:', 'शब्दावली क्या होगी?')],
}
# source HI Part D options are wrapped in '...' -> quotes stripped; Q72 option A "national calender" -> "calendar"
HPD_OPT = {72: {0: 'national calendar'}}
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

# one RC passage for Q76-80 (all five copies identical); comp starts with the generic instruction line, which is dropped; two paragraphs
assert all(EN[i]['comp'] == EN[75]['comp'] for i in range(75, 80)) and all(not EN[i]['comp'] for i in range(75))
PASSAGE_EN, _n = re.subn(r'^Read the following passage carefully and answer the questions based on the passage:\s*\[BR\]', '', clean(EN[75]['comp']))
assert _n == 1 and PASSAGE_EN.startswith("Orientalism is the study") and PASSAGE_EN.count('[BR]') == 1
RC_INSTR = ''
assert all(HI[i]['comp'] == HI[92]['comp'] for i in range(92, 97)) and all(not HI[i]['comp'] for i in list(range(80, 92)) + list(range(97, 100)))
HPD_PASSAGE = clean(HI[92]['comp'])
assert HPD_PASSAGE.startswith('सूचना की विश्वसनीयता') and '[BR]' not in HPD_PASSAGE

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
