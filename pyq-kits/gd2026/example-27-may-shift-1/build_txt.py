import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conv import clean
from concepts import CON_EN, CON_HI
HERE = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(f'{HERE}/raw/data.json'))
EN, HI = o['en'], o['hi']
PREFIX = 'ssc-gd-2026-27-may-shift-1'
PAPER = 'SSC GD Constable 2026 May 27 Shift 1'
SUBJ = {0:'General Intelligence & Reasoning',1:'General Knowledge & General Awareness',2:'Elementary Mathematics',3:'English Language'}
FIG = {10, 11, 19, 20}      # [FIGURE-BASED] stems
FIGOPT = {10, 11, 19, 20}   # options are figures too
def K(x): return r'\( ' + x + r' \)'
def T(s): return r'\text{' + s + '}'
def F(a, b, tail=''): return K(r'\dfrac{' + a + '}{' + b + '}' + tail)
# B1: padded-colon analogies (Q5 letters, Q12 letter-number, Q14/Q15 numbers), both languages; Q59 (5/9) as \dfrac
REP = {
 5:[('JH : HC :: ? : RS :: LZ : JU', K(T('JH') + ' : ' + T('HC') + ' :: ? : ' + T('RS') + ' :: ' + T('LZ') + ' : ' + T('JU')))],
 12:[('KLP40 : NOS240 :: AWV60 : DZY260 :: BDJ90 : ?', K(T('KLP40') + ' : ' + T('NOS240') + ' :: ' + T('AWV60') + ' : ' + T('DZY260') + ' :: ' + T('BDJ90') + ' : ?'))],
 14:[('5940 : 5984 :: 9316 : 9360 :: 3498 : ?', K('5940 : 5984 :: 9316 : 9360 :: 3498 : ?'))],
 15:[('726 : 2910 :: 283 : 1138 :: ? : 3458', K('726 : 2910 :: 283 : 1138 :: ? : 3458'))],
 59:[('(5/9)', F('5','9'))],
}
REP_EN = {}
REP_HI = {}
FIXED_STEM = {
 43: K(r'\sqrt{18.49} + \sqrt{0.1849} + \sqrt{0.001849} + \sqrt{0.00001849} = ?'),
}
FIXED_STEM_L = {
 45: {'EN': 'If ' + K(r'(3 + 4\sqrt{7})^{2} = 121 + K\sqrt{7}') + ', then what is the value of K?',
      'HI': 'यदि ' + K(r'(3 + 4\sqrt{7})^{2} = 121 + K\sqrt{7}') + ' है, तो K का मान क्या है?'},
 51: {'EN': 'What is the Highest Common Factor of ' + F('5','12') + ', ' + F('15','20') + ' and ' + F('25','30') + '?',
      'HI': F('5','12') + ', ' + F('15','20') + ' तथा ' + F('25','30') + ' का महत्तम समापवर्तक क्या है?'},
}
FIXED_OPTS = {
 51: [F('1','12'), F('5','20'), F('5','30'), F('5','12')],
}
KEY_FIX = {}
# Q61-65 cloze (job interview); Q62/Q63/Q64 stems carry their own instructions -> one form for all five
CLOZE = {61: 1, 62: 2, 63: 3, 64: 4, 65: 5}
# Q67 underlines lost in all copies (stem has "concensus", option C was spelt right) -> underlines + option C "concensus";
# Q72/Q74 underlines lost in all copies -> restored
EN_EDIT = {67:[('emphasised the need for reconciliation, mutual trust, and concensus on constitutional reforms.',
                '<u>emphasised</u> the need for <u>reconciliation</u>, mutual trust, and <u>concensus</u> on <u>constitutional</u> reforms.')],
           72:[('that the report is to be submitted by tomorrow.', 'that the report <u>is to be submitted by</u> tomorrow.')],
           74:[('Her obscure explanation of the compound theory made', 'Her <u>obscure explanation of the compound theory</u> made')],
           75:[('"I am looking forward to meet my colleagues tomorrow."', '"I am <u>looking forward</u> <u>to meet</u> <u>my colleagues</u> tomorrow."')]}
HI_EDIT = {}
OPT_FIX = {}
# Q35 misspelt titles fixed (Mrichchhakatikam, Abhijnanashakuntalam); Q38 "23th" -> "23rd"; Q66 — B "Undulate" and C "Uncouth" are also correctly spelt (only A is misspelt) -> B "Unduliate"
# (the GU copy's misprint) and C "Uncooth"; Q67 option C as in the sentence; Q73 option A was an image ("in") and
# option D repeated B ("by") -> "under"; Q78 "vindictive" -> "Vindictive"
OPT_FIX_EN = {35: {'Mrichchhkatikam': 'Mrichchhakatikam', 'Abhijananashakuntalam': 'Abhijnanashakuntalam'},
              38: {'23th September 1946': '23rd September 1946'},
              66: {'Undulate': 'Unduliate', 'Uncouth': 'Uncooth'},
              67: {'consensus': 'concensus'},
              73: {'#A': 'in', 'by#D': 'under'},
              78: {'vindictive': 'Vindictive'}}
# HI Q48 option D "11" -> "15" (EN/GU both 15)
OPT_FIX_HI = {48: {'11': '15'}}
# Q75 has only three options in every copy (Ashish's rule: add a realistic D, keep key B)
ADD_OPT = {75: 'No error'}
# HI Q27 blank "एक_ था" -> "एक ______ था"
HI_STEM_FIX = {27: [('एक_ था', 'एक ______ था')]}
HPD_STEM = {}
# Q65 option C "देस" is a valid (tadbhav) word -> "देष"; Q70 option D "अनुशासन" also fits "बिगड़ सकती" loosely -> "पदोन्नति";
# Q75 option B "आदेश प्रवर्तन" means the same as the key "आदेश क्रियान्वयन" -> "आदेश निरस्तीकरण"
# Q78 option A added "हिंसा", which the passage never mentions -> "व्यवस्था के खिलाफ आक्रोश पैदा होता है"
HPD_OPT = {65: {2: 'देष-अदावत'}, 70: {3: 'पदोन्नति'}, 75: {1: 'आदेश निरस्तीकरण'}, 78: {0: 'व्यवस्था के खिलाफ आक्रोश पैदा होता है'}}
HPD_KEY_FIX = {}
HPD_PASSAGE = None
HPD_RANGE = range(76, 81)
HPD_INSTR = '<u>उपरोक्त गद्यांश के आधार पर प्रश्न का उत्तर दें:</u>[BR]'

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
    if n in ADD_OPT: assert len(out) == 3; out.append(ADD_OPT[n])
    return out

def block(n, subj, concept, text, op, ans):
    return f"[Q{n}]\nSUBJECT: {subj}\nCONCEPT: {concept}\nTEXT: {text}\nA: {op[0]}\nB: {op[1]}\nC: {op[2]}\nD: {op[3]}\nANSWER: {ans}\n"

def header(lang): return f"# TRICKYSSC QUESTIONS\nEXAM: ssc-gd\nYEAR: 2026\nPAPER: {PAPER}\nLANG: {lang}\n"

# one cloze passage for Q61-65 (job interview); comp on all five, instruction on Q61/Q63/Q65 only, blank length differs
def _norm(c): return re.sub(r'\((\d)\)_+', r'(\1)_____', re.sub(r'^Read the passage below and choose the correct word for each blank\.(\[BR\]| )', '', clean(c)))
PASSAGE_EN = _norm(EN[60]['comp'])
assert all(_norm(EN[i]['comp']) == PASSAGE_EN for i in range(60, 65)) and all(not EN[i]['comp'] for i in list(range(60)) + list(range(65, 80)))
assert all(PASSAGE_EN.count(f'({k})_____') == 1 for k in range(1, 6)) and '[BR]' not in PASSAGE_EN and PASSAGE_EN.startswith('A job interview')
# HI Part D passage items are Q76-Q80 (hi[95..99]); "इसे ... की संभावना बढ़ जाती है" -> "इससे"
assert all(HI[i]['comp'] == HI[95]['comp'] for i in range(95, 100)) and all(not HI[i]['comp'] for i in range(80, 95))
HPD_PASSAGE = clean(HI[95]['comp'])
assert HPD_PASSAGE.count("इसे 'लोन वुल्फ अटैक'") == 1
HPD_PASSAGE = HPD_PASSAGE.replace("इसे 'लोन वुल्फ अटैक'", "इससे 'लोन वुल्फ अटैक'")
assert HPD_PASSAGE.startswith('आधुनिक समय में') and '[BR]' not in HPD_PASSAGE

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
        if n in HPD_RANGE: t = edit(t, (HPD_INSTR, ''), n, 'HPD_INSTR')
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
    assert [i + 1 for i, q in enumerate(EN[:80]) if len(q['opts']) != 4] == [75] and all(len(q['opts']) == 4 for q in HI[80:])
    open(f'{HERE}/out/{PREFIX}-questions-EN.txt', 'w', encoding='utf-8').write(build_en())
    open(f'{HERE}/out/{PREFIX}-questions-HI-partD.txt', 'w', encoding='utf-8').write(build_hi_partd())
    json.dump(hi_q1_60(), open(f'{HERE}/hi_q1_60.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('ok')
