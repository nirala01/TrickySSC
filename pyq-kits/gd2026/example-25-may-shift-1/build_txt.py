import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conv import clean
from concepts import CON_EN, CON_HI
HERE = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(f'{HERE}/raw/data.json'))
EN, HI = o['en'], o['hi']
PREFIX = 'ssc-gd-2026-25-may-shift-1'
PAPER = 'SSC GD Constable 2026 May 25 Shift 1'
SUBJ = {0:'General Intelligence & Reasoning',1:'General Knowledge & General Awareness',2:'Elementary Mathematics',3:'English Language'}
FIG = {18, 19, 20}      # [FIGURE-BASED] stems
FIGOPT = {18, 19, 20}   # options are figures too
def K(x): return r'\( ' + x + r' \)'
def T(s): return r'\text{' + s + '}'
def F(a, b, tail=''): return K(r'\dfrac{' + a + '}{' + b + '}' + tail)
REP = {
 10:[('677 : 623 :: 4042 : ? :: 6057 : 6003', K('677 : 623 :: 4042 : ? :: 6057 : 6003'))],
 11:[('?: 226 :: 880 : 844 :: 1162 : 1126', K('? : 226 :: 880 : 844 :: 1162 : 1126'))],
 58:[('1/4', K(r'\dfrac{1}{4}'))],
}
# EN statements I./II. on their own lines (as in the HI copy)
REP_EN = {27:[('backbone. II. Urine', 'backbone.[BR]II. Urine')],
          34:[('I. Helmet II. Bat', 'I. Helmet[BR]II. Bat')],
          35:[('I. Inappropriate moisture II. Rodents', 'I. Inappropriate moisture[BR]II. Rodents')],
          36:[('regarding poultry? I. Poultry', 'regarding poultry?[BR]I. Poultry'), ('fowls. II. Poultry', 'fowls.[BR]II. Poultry')]}
# HI Q41/Q42 print "x" for the multiplication sign
REP_HI = {41:[('x 2', '× 2')], 42:[('19 x 1', '19 × 1')]}
FIXED_STEM = {
 49: K(r'(380 + 120)^{2} - (380 - 120)^{2} = ?'),
 53: K(r'21^{2} + 22^{2} + 23^{2} + \ldots + 50^{2} = ?'),
}
FIXED_STEM_L = {
 46: {'EN': 'Arrange the following values in descending order.||' + K(r'4\dfrac{1}{3}, \dfrac{14}{3}, 4\dfrac{1}{2}, \dfrac{29}{6}'),
      'HI': 'निम्नलिखित मानों को अवरोही क्रम में व्यवस्थित करें।||' + K(r'4\dfrac{1}{3}, \dfrac{14}{3}, 4\dfrac{1}{2}, \dfrac{29}{6}')},
}
def G(*xs): return K(r' \gt '.join(xs))
a, b, c, d = r'\dfrac{29}{6}', r'\dfrac{14}{3}', r'4\dfrac{1}{3}', r'4\dfrac{1}{2}'
FIXED_OPTS = {
 46: [G(a, b, c, d), G(c, d, b, a), G(a, b, d, c), G(c, d, a, b)],
 57: [K('3 : 4'), K('4 : 3'), K('5 : 1'), K('1 : 5')],
}
KEY_FIX = {}
# Q25: T. Raja Singh resigned from the BJP (primary membership) on 30 Jun 2025 and stayed an MLA -> "resigned from the BJP"
# Q63: two underlined words were misspelt in the EN copy (censorshp, broadcastes); the GU copy has "censorship" -> fixed (key D kept)
EN_EDIT = {25:[('resigned in June 2025', 'resigned from the BJP in June 2025')],
           63:[('<u>censorshp</u>', '<u>censorship</u>')]}
HI_EDIT = {}
OPT_FIX = {}
# Q64 ("misspelt"): the EN/HI copies spell all four words correctly; the GU copy keeps "Quintilion" -> restored (key C)
OPT_FIX_EN = {64: {'Quintillion': 'Quintilion'}}
OPT_FIX_HI = {}
HI_STEM_FIX = {25: [('हवाला देते हुए इस्तीफा', 'हवाला देते हुए भाजपा (BJP) से इस्तीफा')]}
# HI Part D: Q65 stray space; Q68 stem contained the key word निलंबित; Q78 "जांच" also fitted सत्यापन/निरीक्षण
HPD_STEM = {
 65: [("'कलंक '", "'कलंक'")],
 68: [('जब कोई पुलिस अधिकारी अस्थायी रूप से निलंबित होता है, तो उसे क्या कहा जाता है?',
       'जब किसी पुलिस अधिकारी को विभागीय जाँच पूरी होने तक अस्थायी रूप से कार्य से हटा दिया जाता है, तो उसे क्या कहा जाता है?')],
 78: [('पुलिस द्वारा व्यक्ति या वस्तु की जांच की प्रक्रिया क्या कहलाती है?',
       'पुलिस द्वारा छिपाई गई वस्तु खोजने के लिए किसी व्यक्ति, वाहन या स्थान की जाँच की प्रक्रिया क्या कहलाती है?')],
}
# Q64 options A, B and C were all "कुहराम" (an accepted spelling) with key D कोहराम -> three real misspellings so only D is correct;
# Q69 वर्गीकरण (classifying the offence) also fitted the stem -> गश्त (key C अपराध निर्धारण kept)
HPD_OPT = {64: {0: 'कोहरम', 1: 'कौहराम', 2: 'कोहाराम'}, 69: {0: 'गश्त'}}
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

# one RC passage for Q76-80 (all five copies identical); comp starts with the generic instruction line, which is dropped; four paragraphs
assert all(EN[i]['comp'] == EN[75]['comp'] for i in range(75, 80)) and all(not EN[i]['comp'] for i in range(75))
PASSAGE_EN, _n = re.subn(r'^Read the following passage carefully and answer the questions based on the passage:\s*\[BR\]', '', clean(EN[75]['comp']))
assert _n == 1 and PASSAGE_EN.startswith("The Amazon Rainforest") and PASSAGE_EN.count('[BR]') == 3
RC_INSTR = ''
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
