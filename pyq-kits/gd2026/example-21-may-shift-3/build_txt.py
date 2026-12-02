import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conv import clean
from concepts import CON_EN, CON_HI
HERE = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(f'{HERE}/raw/data.json'))
EN, HI = o['en'], o['hi']
PREFIX = 'ssc-gd-2026-21-may-shift-3'
PAPER = 'SSC GD Constable 2026 May 21 Shift 3'
SUBJ = {0:'General Intelligence & Reasoning',1:'General Knowledge & General Awareness',2:'Elementary Mathematics',3:'English Language'}
FIG = {18, 19, 20}      # [FIGURE-BASED] stems
FIGOPT = {18, 19, 20}   # options are figures too
def K(x): return r'\( ' + x + r' \)'
def T(s): return r'\text{' + s + '}'
def F(a, b, tail=''): return K(r'\dfrac{' + a + '}{' + b + '}' + tail)
REP = {
 10:[('JB10 : KC38 :: AF28 : ? :: DG70 : EH98', K(f"{T('JB10')} : {T('KC38')} :: {T('AF28')} : ? :: {T('DG70')} : {T('EH98')}"))],
 11:[('ILP90 : JJS490 :: ? : KKT520 :: AKT190 : BIW590', K(f"{T('ILP90')} : {T('JJS490')} :: ? : {T('KKT520')} :: {T('AKT190')} : {T('BIW590')}"))],
 12:[('7432 : 7484 :: 6163 : ? :: 7890 : 7942', K('7432 : 7484 :: 6163 : ? :: 7890 : 7942'))],
 13:[('464 : 1387 :: 845 : 2530 :: ? : 1864', K('464 : 1387 :: 845 : 2530 :: ? : 1864'))],
 44:[('(11/12)', K(r'\dfrac{11}{12}'))],
 59:[('4 : 9', K('4 : 9'))],
 60:[('7 : 5', K('7 : 5'))],
}
REP_EN = {51:[('p = 30. II. 54', 'p = 30.[BR]II. 54')], 54:[('4/5', K(r'\dfrac{4}{5}'))]}
REP_HI = {54:[(r'\frac{4}{5}', K(r'\dfrac{4}{5}'))]}
FIXED_STEM = {
 45: K(r'\dfrac{0.07}{0.35} - \dfrac{0.021}{0.7} = ?'),
}
FIXED_STEM_L = {}
FIXED_OPTS = {
 44: [K(r'\dfrac{1}{2} + \dfrac{1}{4}'), K(r'\dfrac{3}{4} + \dfrac{1}{4}'), K(r'\dfrac{1}{3} + \dfrac{7}{12}'), K(r'\dfrac{1}{6} + \dfrac{1}{2}')],
 46: [K(r'21\sqrt{3}'), K(r'21\sqrt{6}'), K(r'21\sqrt{2}'), '21'],
 47: [K(r'22\sqrt{5}'), K(r'22\sqrt{2}'), K(r'22\sqrt{3}'), '22'],
}
KEY_FIX = {}
# Q29: PIB (25 Jul 2025): 57,897 AWCs upgraded as on 21.07.2025 -> official key D (87661) was wrong; option texts A and D swapped
# so key D now carries 57897, and "more than" dropped from the stem (EN + HI)
EN_EDIT = {29:[('As of July 2025, more than ____ Anganwadi Centres have been upgraded', 'As of July 2025, ____ Anganwadi Centres had been upgraded')]}
HI_EDIT = {}
OPT_FIX = {29: {'57897#A': '87661', '87661#D': '57897'}}
# Q36 option "Kaizen" -> "Kazan" (16th BRICS summit city); Q65 option "King" -> "Kind" (keys kept)
OPT_FIX_EN = {36: {'Kaizen': 'Kazan'}, 65: {'King': 'Kind'}}
OPT_FIX_HI = {36: {'काज़ेन': 'कज़ान'}}
HI_STEM_FIX = {
 29: [('______ से अधिक आंगनवाड़ी केंद्रों को सक्षम आंगनवाड़ी केंद्रों में उन्नत किया गया है।', '______ आंगनवाड़ी केंद्रों को सक्षम आंगनवाड़ी केंद्रों में उन्नत किया जा चुका था।')],
}
HPD_STEM = {
 65: [("'उपस्थित '", "'उपस्थित'")],
 72: [('क्या होगी:[BR]', 'क्या होगी?[BR]')],
}
# Q63: options A and B were both 'झाडू' (no nukta) while the key is A -> A = 'झाड़ू'; Q72 'national calender' -> 'calendar' (keys kept)
HPD_OPT = {63: {0: 'झाड़ू'}, 72: {0: 'national calendar'}}
# Hindi Part D passage Q73-Q77 comes from hi[92].comp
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

# one RC passage for Q76-80 (all five copies identical); comp starts with the generic instruction line, which is dropped
assert all(EN[i]['comp'] == EN[75]['comp'] for i in range(75, 80)) and all(not EN[i]['comp'] for i in range(75))
PASSAGE_EN, _n = re.subn(r'^Read the following passage carefully and answer the questions based on the passage:\s*\[BR\]', '', clean(EN[75]['comp']))
assert _n == 1 and PASSAGE_EN.startswith("The Himalayas represent a highly fragile region") and '[BR]' not in PASSAGE_EN
RC_INSTR = ''
assert all(HI[i]['comp'] == HI[92]['comp'] for i in range(92, 97)) and all(not HI[i]['comp'] for i in list(range(80, 92)) + list(range(97, 100)))
HPD_PASSAGE = clean(HI[92]['comp'])
assert HPD_PASSAGE.startswith('अपराध नियंत्रण में सूचना तंत्र') and '[BR]' not in HPD_PASSAGE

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
