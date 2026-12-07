import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conv import clean
from concepts import CON_EN, CON_HI
HERE = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(f'{HERE}/raw/data.json'))
EN, HI = o['en'], o['hi']
PREFIX = 'ssc-gd-2026-30-may-shift-1'
PAPER = 'SSC GD Constable 2026 May 30 Shift 1'
SUBJ = {0:'General Intelligence & Reasoning',1:'General Knowledge & General Awareness',2:'Elementary Mathematics',3:'English Language'}
FIG = {10, 11, 19, 20}      # [FIGURE-BASED] stems
FIGOPT = {10, 11, 19, 20}   # options are figures too
def K(x): return r'\( ' + x + r' \)'
def T(s): return r'\text{' + s + '}'
def F(a, b, tail=''): return K(r'\dfrac{' + a + '}{' + b + '}' + tail)
def M(w, a, b): return K(w + r'\dfrac{' + a + '}{' + b + '}')
def AN(*pairs): return K(' :: '.join((a if a == '?' else T(a)) + ' : ' + (b if b == '?' else T(b)) for a, b in pairs))
# B1: letter analogy Q5, letter-number analogy Q12 (\text{}), number analogies Q14/Q15; fractions Q53/Q55/Q59 as \dfrac (both languages)
REP = {
 5:[('? : MA :: LT : OG :: ON : RM', AN(('?','MA'),('LT','OG'),('ON','RM')))],
 12:[('DJP64 : GFU4 :: ASU125 : DOZ5 :: BKL216 : ?', AN(('DJP64','GFU4'),('ASU125','DOZ5'),('BKL216','?')))],
 14:[('2564 : 2511 :: 72 : 19 :: 8941 : ?', K('2564 : 2511 :: 72 : 19 :: 8941 : ?'))],
 15:[('2646 : 885 :: ? : 330 :: 1578 : 529', K('2646 : 885 :: ? : 330 :: 1578 : 529'))],
 53:[('3/7', F('3','7'))],
 55:[('(1/2)', F('1','2'))],
 59:[('(3/5)', F('3','5'))],
}
# Q30 'Which inland waterway is part of India's National Waterway network?' — Mahanadi (NW-64, NW-5 delta) and Godavari (NW-4) are also
# national waterways since the 2016 Act -> stem anchored to NW-1; Q38 'has increase' -> 'has increased'; Q46 'One of the diagonal' ->
# 'One of its diagonals'; Q52 units added; Q70 stem sharpened so that the person-noun 'Satirist' is the only fit
REP_EN = {30:[("Which inland waterway is part of India's National Waterway network?",
               "Which river system forms National Waterway 1 (NW-1), India's longest national waterway?")],
          38:[('has increase from 44%', 'has increased from 44%')],
          46:[('One of the diagonal is 24 cm.', 'One of its diagonals is 24 cm.')],
          52:[('What can be the dimensions of the rectangular floor?', 'What can be the dimensions (in cm) of the rectangular floor?')],
          70:[('A person who is sharply sarcastic, biting in wit is a', 'A writer or speaker who uses sharp sarcasm and biting wit to ridicule the faults of people or society is a')]}
# HI Q56 '6 गुना अधिक कुशल' / '2 गुना अधिक कुशल' ("6 times MORE efficient" can be read as 7 times) -> '6 गुना कुशल' like the EN stem
REP_HI = {30:[('कौन सा अंतर्देशीय जलमार्ग भारत के राष्ट्रीय जलमार्ग नेटवर्क का हिस्सा है?',
               'कौन सी नदी प्रणाली भारत का सबसे लंबा राष्ट्रीय जलमार्ग, राष्ट्रीय जलमार्ग-1 (NW-1), बनाती है?')],
          52:[('आयताकार फर्श की विमाएं क्या हो सकती हैं?', 'आयताकार फर्श की विमाएँ (सेमी में) क्या हो सकती हैं?')],
          56:[('6 गुना अधिक कुशल', '6 गुना कुशल'), ('2 गुना अधिक कुशल', '2 गुना कुशल')]}
FIXED_STEM = {
 41: K(r'88 - 43 + (55 + 12) - 27 \times 2 + 96 = ?'),
 42: K(r'63 + 89 - (38 + 26) \times 2 + 51 + 17 = ?'),
 43: K(r'\dfrac{(0.8)^4 - (0.5)^4}{(0.8)^2 + (0.5)^2} = ?'),
 45: K(r'\sqrt{625} + \sqrt{0.25} + \sqrt{0.0004} = ?'),
 47: K(r'11^{3} + 12^{3} + 13^{3} + \ldots + 25^{3} = ?'),
 48: K(r'2 + 4 + 6 + 8 + \ldots + 390 = ?'),
}
FIXED_STEM_L = {}
FIXED_OPTS = {}
KEY_FIX = {}
CLOZE = {74: 1, 75: 2, 76: 3, 77: 4, 78: 5}
# Q62/Q67/Q69 underlines lost in the source -> restored; Q72/Q73 instruction 'in the given following question :' (stray space before the
# colon) -> 'in the following sentence.'
EN_EDIT = {62:[('demanded accountability, citing falsified data, embezzelment of funds, and corruption in high offices.',
                'demanded <u>accountability</u>, citing <u>falsified</u> data, <u>embezzelment</u> of funds, and <u>corruption</u> in high offices.')],
           67:[('The committee members cooperatively resigned in protest against the management', 'The committee members <u>cooperatively resigned in protest against</u> the management')],
           69:[('captivating, it was impossible for the reader', 'captivating, <u>it was impossible</u> for the reader')],
           72:[('Identify the error in the given following question :', 'Identify the error in the following sentence.')],
           73:[('Identify the error in the given following question :', 'Identify the error in the following sentence.')]}
HI_EDIT = {}
# Q2 option B is a 4x11 px image of the digit 1 -> typed; Q17 option D 'CYE942' is not a term of the series (the first term is CYE899) -> fixed
OPT_FIX = {2: {'#B': '1'}, 17: {'CYE942': 'CYE899'}}
# Q61 the EN/HI copies had 'xerophyte' spelt right beside the key 'xanthic' -> the GU copy's options restored (Xenolithe, Xanthic,
# Xenniel, Xierophyte); Q71 option A repeated the given word 'Auspicious' -> 'Favourable' (a synonym), 'ominous' capitalised;
# Q72/Q73 sentence-initial capitals
OPT_FIX_EN = {61: {'xenolithe': 'Xenolithe', 'xanthic': 'Xanthic', 'xennie': 'Xenniel', 'xerophyte': 'Xierophyte'},
              71: {'Auspicious': 'Favourable', 'ominous': 'Ominous'},
              72: {'i went to my school': 'I went to my school'}, 73: {'if you had told': 'If you had told'}}
OPT_FIX_HI = {}
ADD_OPT = {}
HI_STEM_FIX = {}
# Q61 stray space before the colon; Q66/Q67 stray space inside the quotes and 'रूधिर' -> 'रुधिर'; Q69 stem sharpened (any duty is
# 'ड्यूटी'; the duty of keeping public peace and order is 'कानून व्यवस्था')
HPD_STEM = {61: [('निम्न में से शुद्ध वाक्य का चयन कीजिए :', 'निम्न में से शुद्ध वाक्य का चयन कीजिए।')],
            66: [("'सेना '", "'सेना'")],
            67: [("'रूधिर '", "'रुधिर'")],
            69: [('कर्मचारी को सार्वजनिक स्थल पर शांति बनाए रखने की जिम्मेदारी क्या कहलाती है?',
                  'सार्वजनिक स्थलों पर शांति और व्यवस्था बनाए रखने का पुलिस का दायित्व क्या कहलाता है?')]}
# Q62 'निरोग' and Q63 'सूई' are dictionary variants in wide use beside the keys नीरोग / सुई -> replaced by clear misspellings;
# Q70 'उपस्थिति' -> 'उपस्थिति पंजिका' (the stem asks for a document); Q71 'संयुक्त छानबीन' also fits a joint inquiry -> 'प्रारंभिक जांच';
# Q76 option A 'नाग नागरिकों' -> 'नागरिकों'
HPD_OPT = {62: {1: 'नीरौग'}, 63: {0: 'सुयी'}, 70: {1: 'उपस्थिति पंजिका'}, 71: {1: 'प्रारंभिक जांच'},
           76: {0: 'वे सामान्य नागरिकों की तरह समाज के बीच छिपे रहते हैं'}}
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
        if re.fullmatch(r'\d+( : \d+)+', v): v = K(v)
        out.append(v)
    if n in ADD_OPT: assert len(out) == 3; out.append(ADD_OPT[n])
    return out

def block(n, subj, concept, text, op, ans):
    return f"[Q{n}]\nSUBJECT: {subj}\nCONCEPT: {concept}\nTEXT: {text}\nA: {op[0]}\nB: {op[1]}\nC: {op[2]}\nD: {op[3]}\nANSWER: {ans}\n"

def header(lang): return f"# TRICKYSSC QUESTIONS\nEXAM: ssc-gd\nYEAR: 2026\nPAPER: {PAPER}\nLANG: {lang}\n"

# one cloze passage for Q74-Q78 (critical thinking); comp on all five copies, no instruction line
PASSAGE_EN = clean(EN[73]['comp'])
assert all(EN[i]['comp'] == EN[73]['comp'] for i in range(73, 78)) and all(not EN[i]['comp'] for i in list(range(73)) + list(range(78, 80)))
assert all(PASSAGE_EN.count(f'({k})_________') == 1 for k in range(1, 6)) and '[BR]' not in PASSAGE_EN and PASSAGE_EN.startswith('Critical thinking allows')
PASSAGE_EN = re.sub(r'\((\d)\)_________', r'(\1)_____', PASSAGE_EN)
# HI Part D passage items are Q76-Q80 (hi[95..99]); the trailing '[BR]उपरोक्त गद्यांश के आधार पर प्रश्न का उत्तर दें:' line is sliced off
assert all(HI[i]['comp'] == HI[95]['comp'] for i in range(95, 100)) and all(not HI[i]['comp'] for i in range(80, 95))
HPD_PASSAGE = clean(HI[95]['comp'])
assert HPD_PASSAGE.endswith('[BR]उपरोक्त गद्यांश के आधार पर प्रश्न का उत्तर दें:')
HPD_PASSAGE = HPD_PASSAGE[:HPD_PASSAGE.rindex('[BR]')]
assert HPD_PASSAGE.startswith('आतंकवाद का एक नया') and '[BR]' not in HPD_PASSAGE and HPD_PASSAGE.endswith('जरूर करवाएं।')

def unq(s):
    s = s.strip()
    return s[1:-1].strip() if len(s) > 1 and s[0] == s[-1] and s[0] in "'\"" else s

def build_en():
    out = [header('EN')]
    for i in range(80):
        q = EN[i]; n = i + 1
        if n in CLOZE:
            t = 'PASSAGE (Q74–Q78): ' + PASSAGE_EN + f' || Choose the correct word for blank ({CLOZE[n]}).'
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
    assert [i + 1 for i in range(100) if not EN[i]['cidx'] == HI[i]['cidx'] == o['gu'][i]['cidx']] == [], 'en/hi/gu keys differ'
    assert all(EN[i]['si'] == HI[i]['si'] for i in range(100))
    assert all(len(q['opts']) == 4 for q in EN[:80]) and all(len(q['opts']) == 4 for q in HI[80:])
    open(f'{HERE}/out/{PREFIX}-questions-EN.txt', 'w', encoding='utf-8').write(build_en())
    open(f'{HERE}/out/{PREFIX}-questions-HI-partD.txt', 'w', encoding='utf-8').write(build_hi_partd())
    json.dump(hi_q1_60(), open(f'{HERE}/hi_q1_60.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('ok')
