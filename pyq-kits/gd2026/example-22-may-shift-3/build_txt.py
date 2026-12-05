import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conv import clean
from concepts import CON_EN, CON_HI
HERE = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(f'{HERE}/raw/data.json'))
EN, HI = o['en'], o['hi']
PREFIX = 'ssc-gd-2026-22-may-shift-3'
PAPER = 'SSC GD Constable 2026 May 22 Shift 3'
SUBJ = {0:'General Intelligence & Reasoning',1:'General Knowledge & General Awareness',2:'Elementary Mathematics',3:'English Language'}
FIG = {6, 7, 17, 18, 19}      # [FIGURE-BASED] stems
FIGOPT = {6, 7, 17, 18, 19}   # options are figures too
def K(x): return r'\( ' + x + r' \)'
def T(s): return r'\text{' + s + '}'
def F(a, b, tail=''): return K(r'\dfrac{' + a + '}{' + b + '}' + tail)
REP = {
 8:[('LG500 : ? :: TK400 : NW308 :: VL700 : OY608', K(f"{T('LG500')} : ? :: {T('TK400')} : {T('NW308')} :: {T('VL700')} : {T('OY608')}"))],
 9:[('WDK120 : UBI360 :: RFK180 : ? :: ZXR500 : XVP740', K(f"{T('WDK120')} : {T('UBI360')} :: {T('RFK180')} : ? :: {T('ZXR500')} : {T('XVP740')}"))],
 10:[('9285 : 9332 :: 8622 : 8669 :: ? : 9333', K('9285 : 9332 :: 8622 : 8669 :: ? : 9333'))],
 11:[('131 : -190 :: 353 : ? :: 208 : -113', K('131 : -190 :: 353 : ? :: 208 : -113'))],
 54:[('(1/10)', K(r'\dfrac{1}{10}'))],
}
# Q20: EN prints "7: 8", HI "7 : 8" -> both KaTeX-wrapped; Q25: EN statements I./II. on their own lines (as in the HI copy)
REP_EN = {20:[('7: 8', K('7 : 8'))],
          25:[('of India? I. Improvement in Literacy. II. Reduction', 'of India?[BR]I. Improvement in Literacy.[BR]II. Reduction')]}
REP_HI = {20:[('7 : 8', K('7 : 8'))]}
FIXED_STEM = {
 43: K(r'\dfrac{8(2.5)^3 - 1}{(6)^2 - 5} = ?'),
 45: K(r'\dfrac{(\sqrt{8} + \sqrt{2})^2 + (\sqrt{8} - \sqrt{2})^2}{12\sqrt{10}} = ?'),
}
# Q44: EN source says "X = ..." then asks for "x" -> x in both (HI already x)
FIXED_STEM_L = {
 44: {'EN': r'If \( x = \sqrt{289} \times \sqrt{225} \times \sqrt{144} \), then what is the value of x?',
      'HI': r'यदि \( x = \sqrt{289} \times \sqrt{225} \times \sqrt{144} \) है, तो x का मान क्या है?'},
}
FIXED_OPTS = {
 45: [K(r'\dfrac{\sqrt{10}}{3}'), K(r'\dfrac{\sqrt{10}}{6}'), K(r'\dfrac{\sqrt{10}}{2}'), K(r'\dfrac{\sqrt{10}}{4}')],
 46: [K(r'40\sqrt{2}'), K(r'40\sqrt{3}'), K(r'40\sqrt{6}'), K(r'40\sqrt{5}')],
 60: [F('210','13'), F('220','13'), F('205','13'), F('230','13')],
}
KEY_FIX = {}
# Q15: at 1:50 the smaller angle is 115 deg (not an option); the official key 245 is the REFLEX angle -> stem asks for the reflex angle (key D kept)
# Q38: "Its summit held annually" -> "Its summit is held annually"
EN_EDIT = {15:[('What is the angle (in degrees)', 'What is the reflex angle (in degrees)')],
           38:[('Its summit held annually.', 'Its summit is held annually.')]}
HI_EDIT = {}
OPT_FIX = {}
# Q63 ("correctly spelt"): the EN/HI copies spell all four words correctly; the GU copy keeps the paper's misspellings
# (oblieque, obduriate, obstrusive) -> restored so only the key C "obsolete" is correct
OPT_FIX_EN = {63: {'oblique': 'oblieque', 'obdurate': 'obduriate', 'obtrusive': 'obstrusive'}}
OPT_FIX_HI = {}
# HI Q15 reflex angle (as EN); HI Q59 stray colon after क्रमशः
HI_STEM_FIX = {15: [('सुइयों के बीच का कोण (डिग्री में)', 'सुइयों के बीच का प्रतिवर्ती (वृहत्) कोण (डिग्री में)')],
               59: [('क्रमशः: 12', 'क्रमशः 12')]}
# HI Part D: Q68 "किसे दिखाकर" made पहचान पत्र arguable -> "किसमें दर्ज करता है" (key D हाज़िरी रजिस्टर kept)
HPD_STEM = {
 68: [('अपनी उपस्थिति किसे दिखाकर दर्ज करता है?', 'अपनी उपस्थिति किसमें दर्ज करता है?')],
}
# source HI Part D options are wrapped in '...' -> quotes stripped;
# Q73 options A and B identical ('मशीन को हाथ मत लगाना') -> B replaced by our own informal sentence (key C kept);
# Q80 संकलन / संग्रहण also mean "collecting" -> replaced by अभियोजन / जमानत so only सूचना संग्रह (key D) fits
HPD_OPT = {73: {1: 'मशीन से दूर रहो, वरना चोट लग जाएगी'}, 80: {0: 'अभियोजन', 2: 'जमानत'}}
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
        v = v.replace('m^{3}', 'm³')
        if re.fullmatch(r'\d+ : \d+', v): v = K(v)
        out.append(v)
    return out

def block(n, subj, concept, text, op, ans):
    return f"[Q{n}]\nSUBJECT: {subj}\nCONCEPT: {concept}\nTEXT: {text}\nA: {op[0]}\nB: {op[1]}\nC: {op[2]}\nD: {op[3]}\nANSWER: {ans}\n"

def header(lang): return f"# TRICKYSSC QUESTIONS\nEXAM: ssc-gd\nYEAR: 2026\nPAPER: {PAPER}\nLANG: {lang}\n"

# one RC passage for Q76-80 (all five copies identical); comp starts with the generic instruction line, which is dropped; two paragraphs
assert all(EN[i]['comp'] == EN[75]['comp'] for i in range(75, 80)) and all(not EN[i]['comp'] for i in range(75))
PASSAGE_EN, _n = re.subn(r'^Read the following passage carefully and answer the questions based on the passage:\s*\[BR\]', '', clean(EN[75]['comp']))
assert _n == 1 and PASSAGE_EN.startswith("Nuclear activities generate") and PASSAGE_EN.count('[BR]') == 1
PASSAGE_EN = PASSAGE_EN.replace('m^{3}', 'm³')
RC_INSTR = ''
assert all(HI[i]['comp'] == HI[93]['comp'] for i in range(93, 98)) and all(not HI[i]['comp'] for i in list(range(80, 93)) + list(range(98, 100)))
HPD_PASSAGE = clean(HI[93]['comp'])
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
