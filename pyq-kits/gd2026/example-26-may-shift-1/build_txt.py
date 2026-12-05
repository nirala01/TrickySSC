import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conv import clean
from concepts import CON_EN, CON_HI
HERE = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(f'{HERE}/raw/data.json'))
EN, HI = o['en'], o['hi']
PREFIX = 'ssc-gd-2026-26-may-shift-1'
PAPER = 'SSC GD Constable 2026 May 26 Shift 1'
SUBJ = {0:'General Intelligence & Reasoning',1:'General Knowledge & General Awareness',2:'Elementary Mathematics',3:'English Language'}
FIG = {17, 18, 19, 20}      # [FIGURE-BASED] stems
FIGOPT = {17, 18, 19, 20}   # options are figures too
def K(x): return r'\( ' + x + r' \)'
def T(s): return r'\text{' + s + '}'
def F(a, b, tail=''): return K(r'\dfrac{' + a + '}{' + b + '}' + tail)
REP = {
 11:[('8150 : 8203 :: 5260 : ? :: 5049 : 5102', K('8150 : 8203 :: 5260 : ? :: 5049 : 5102'))],
}
# Q33 doubled "was"; Q35 the app was launched on 12 Sep 2024 (not December 2024) -> "in 2024";
# Q37 statements split and statement II made unambiguous (Census 2027 reference date is 1 March 2027, so "by 2028" was arguably TRUE while the key says Only I)
# Q59 (13/15) as a fraction
REP_EN = {
 33:[('In which year was the Deccan Airways was nationalised?', 'In which year was Deccan Airways nationalised?')],
 35:[('(CIFA) in December 2024?', '(CIFA) in 2024?')],
 37:[('regarding CENSUS? I. The first modern population census in India was conducted between 1865 and 1872. II. Next census in India will be conducted by 2028.',
      'regarding CENSUS?[BR]I. The first modern population census in India was conducted between 1865 and 1872.[BR]II. The reference date of the next census in India is 1 March 2028.')],
 59:[('(13/15)', F('13','15'))],
}
REP_HI = {
 35:[('दिसंबर 2024 में', '2024 में')],
 37:[('II. भारत में अगली जनगणना 2028 तक की जाएगी।', 'II. भारत में अगली जनगणना की संदर्भ तिथि 1 मार्च 2028 है।')],
 59:[(r'\frac{13}{15}', F('13','15'))],
}
FIXED_STEM = {
 48: K(r'\sqrt{(42 + 31)^{2} - 4 \times 42 \times 31} = ?'),
 52: K(r'1^{3} + 2^{3} + 3^{3} + \ldots + 25^{3} = ?'),
}
FIXED_STEM_L = {
 47: {'EN': 'What is the value of ' + K(r'\sqrt{8 + 2\sqrt{15}}') + '?', 'HI': K(r'\sqrt{8 + 2\sqrt{15}}') + ' का मान क्या है?'},
}
FIXED_OPTS = {
 45: [F('5','6'), F('7','8'), F('11','12'), F('17','20')],
 47: [K(r'\sqrt{3} + 2\sqrt{5}'), K(r'3\sqrt{3} + \sqrt{5}'), K(r'\sqrt{3} + 5'), K(r'\sqrt{3} + \sqrt{5}')],
}
KEY_FIX = {}
# Q61-65 cloze: the five stems differ in the source ("Read the passage …[BR](1)", "(3)", "Choose the correct word for blank (4).") -> one form
CLOZE = {61: 1, 62: 2, 63: 3, 64: 4, 65: 5}
# Q66 "incurable cancer … finally … finally" (an incurable illness cannot "turn the corner") -> "serious illness", one "finally"
# Q70 the underlines were lost and the misspelling sat only in the stem (option B "prudence", option C "fisca") -> underlines restored, options fixed
# Q71 underline moved onto the word; Q75/Q76 underlines restored
EN_EDIT = {66:[('He was suffering from incurable cancer, but finally after surgery, he has finally _____',
                'He was suffering from a serious illness, but after surgery, he has finally _____')],
           70:[('The central bank stressed the importance of prudance in fiscal policy to maintain stability and avoid unnecessary pressure on the national currency.',
                'The central bank <u>stressed</u> the importance of <u>prudance</u> in <u>fiscal</u> policy to maintain stability and avoid unnecessary pressure on the national <u>currency</u>.')],
           71:[('<u>"include".</u>', '"<u>include</u>".')],
           75:[('was criticised to being excessively verbose.', 'was <u>criticised to being excessively verbose</u>.')],
           76:[('is not laughing matter,', '<u>is not laughing matter</u>,')]}
HI_EDIT = {}
# Q3 option A and Q4 option B were tiny images of "F" and "KR" (all copies) -> typed
OPT_FIX = {3: {'#A': 'F'}, 4: {'#B': 'KR'}}
# Q55/Q59 EN ratio options spaced like the HI paper; Q60 "Rs.1075" spacing; Q70 options as in the sentence
OPT_FIX_EN = {55: {'7:1': '7 : 1', '1:7': '1 : 7', '8:1': '8 : 1'}, 59: {'3:2': '3 : 2'}, 60: {'Rs.1075': 'Rs. 1075'},
              70: {'prudence': 'prudance', 'fisca': 'fiscal'}}
# HI Q21 "प्रत्याह्रा" -> प्रत्याह्वान; Q29 "ली एंडर पेस" -> लिएंडर पेस
OPT_FIX_HI = {21: {'प्रत्याह्रा (रिकॉल)': 'प्रत्याह्वान (रिकॉल)'}, 29: {'ली एंडर पेस': 'लिएंडर पेस'}}
HI_STEM_FIX = {24: [('राग तरंगिनी', 'राग तरंगिणी')]}
# HI Part D fixes (see README)
HPD_STEM = {
 69: [('जब अधिकारी ड्यूटी बदलता है, तो वह क्या करता है?',
       'जब किसी अधिकारी की ड्यूटी बदलकर उसे नए स्थान या नए कार्य पर लगाया जाता है, तो इसे क्या कहते हैं?')],
}
HPD_OPT = {}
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

# one cloze passage for Q61-65 (social media); comp of Q61/62 has no instruction, Q63-65 starts with it -> stripped; blanks set to "(n)_____"
PASSAGE_EN = re.sub(r'^Read the passage below and choose the correct word for each blank\.\[BR\]', '', clean(EN[62]['comp']))
assert PASSAGE_EN == re.sub(r'_+', '_____', clean(EN[60]['comp'])), 'cloze copies differ'
assert all(EN[i]['comp'] for i in range(60, 65)) and all(not EN[i]['comp'] for i in list(range(60)) + list(range(65, 80)))
assert all(PASSAGE_EN.count(f'({k})_____') == 1 for k in range(1, 6)) and '[BR]' not in PASSAGE_EN
# HI Part D passage items are Q76-Q80 (hi[95..99])
assert all(HI[i]['comp'] == HI[95]['comp'] for i in range(95, 100)) and all(not HI[i]['comp'] for i in range(80, 95))
HPD_PASSAGE = clean(HI[95]['comp'])
assert HPD_PASSAGE.startswith('रात की गश्त') and '[BR]' not in HPD_PASSAGE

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
