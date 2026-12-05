import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conv import clean
from concepts import CON_EN, CON_HI
HERE = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(f'{HERE}/raw/data.json'))
EN, HI = o['en'], o['hi']
PREFIX = 'ssc-gd-2026-26-may-shift-3'
PAPER = 'SSC GD Constable 2026 May 26 Shift 3'
SUBJ = {0:'General Intelligence & Reasoning',1:'General Knowledge & General Awareness',2:'Elementary Mathematics',3:'English Language'}
FIG = {17, 18, 19, 20}      # [FIGURE-BASED] stems
FIGOPT = {17, 18, 19, 20}   # options are figures too
def K(x): return r'\( ' + x + r' \)'
def T(s): return r'\text{' + s + '}'
def F(a, b, tail=''): return K(r'\dfrac{' + a + '}{' + b + '}' + tail)
# B1: the padded-colon number analogy (Q11), both languages; Q59 (1/3) as \dfrac (HI had it in \( \), stripped by stem())
REP = {
 11:[('2941 : 2971 :: 8877 : ? :: 9701 : 9731', K('2941 : 2971 :: 8877 : ? :: 9701 : 9731'))],
 59:[('(1/3)', F('1','3'))],
}
REP_EN = {}
REP_HI = {}
FIXED_STEM = {
 44: K(r'5\dfrac{1}{4} + 55\dfrac{1}{4} + 555\dfrac{1}{4} = ?'),
 45: K(r'7\dfrac{1}{2} + 77\dfrac{1}{6} + 777\dfrac{1}{12} + 7777\dfrac{1}{20} = ?'),
 47: K(r'\sqrt{\dfrac{0.456 \times 0.456}{0.000456 \times 0.000114}} = ?'),
}
FIXED_STEM_L = {}
FIXED_OPTS = {
 44: [K(r'614\dfrac{1}{4}'), K(r'616\dfrac{1}{4}'), K(r'615\dfrac{3}{4}'), K(r'616\dfrac{3}{4}')],
 45: [K(r'8639\dfrac{1}{5}'), K(r'8638\dfrac{3}{5}'), K(r'8638\dfrac{4}{5}'), K(r'8639\dfrac{3}{5}')],
 48: [K(r'20\sqrt{2}'), K(r'20\sqrt{3}'), '20', '40'],
 49: [K(r'50\sqrt{2}'), K(r'25\sqrt{2}'), K(r'25\sqrt{3}'), K(r'50\sqrt{3}')],
 50: [K(r'40\sqrt{3}'), K(r'40\sqrt{6}'), '40', K(r'40\sqrt{2}')],
}
# Q19: en/hi cidx A, gu cidx C; the digits rotate one place clockwise each step, so the next figure is 2|3 over 5|4 = option 3 (C).
# The source solution (all languages) describes a different figure (circle symbols) and is not evidence. README KEY CROSS-CHECK -> GU key C.
KEY_FIX = {19: 'C'}
# Q61-65 cloze (environment): Q62's stem carries the instruction -> one form for all five
CLOZE = {61: 1, 62: 2, 63: 3, 64: 4, 65: 5}
# Q67/Q74/Q76 underlines lost in all copies -> restored; Q69 underlines lost and all four words spelt right in every copy (key D) -> "terorism" restored
# Q31 the scheme was launched on 30 June 2025 (G.O. MS. No. 117, MA&UD) -> "In July 2025" -> "In 2025" (EN + HI)
EN_EDIT = {31:[('In July 2025, which', 'In 2025, which')], 67:[('began to annoy everyone', 'began to <u>annoy</u> everyone')],
           69:[('The summit emphasised multilateral cooperation to address pressing global issues such as climate change and terrorism.',
                'The summit emphasised <u>multilateral</u> <u>cooperation</u> to address <u>pressing</u> global issues such as climate change and <u>terorism</u>.')],
           74:[('We are all looking forward for your visit during', 'We are all <u>looking forward for your visit</u> during')],
           76:[('Her kindness does not go noticed;', '<u>Her kindness does not go noticed</u>;')]}
HI_EDIT = {}
OPT_FIX = {}
# Q23 option C as KaTeX (EN had "½mv^{2}" in plain text, HI \frac{1}{2}mv^2); Q59 fractions as \dfrac
# Q64 "OSS" -> "loss", Q68 "Milo"/"lcy" -> "Mild"/"Icy" (garbled in all copies); Q69 option A truncated, option D as in the sentence
OPT_FIX_EN = {23: {'Potential energy = ½mv^{2}, Kinetic energy = mgh': 'Potential energy = ' + K(r'\dfrac{1}{2}mv^{2}') + ', Kinetic energy = mgh'},
              59: {'(7/9) of cost price': F('7','9') + ' of cost price', '(9/8) of cost price': F('9','8') + ' of cost price',
                   '(3/4) of cost price': F('3','4') + ' of cost price', '(9/5) of cost price': F('9','5') + ' of cost price'},
              64: {'OSS': 'loss'}, 68: {'Milo': 'Mild', 'lcy': 'Icy'},
              69: {'multilatera': 'multilateral', 'terrorism': 'terorism'}}
# HI Q33 option A stray danda "केवल I।"
OPT_FIX_HI = {23: {r'स्थितिज ऊर्जा = \( \frac{1}{2}mv^2 \), गतिज ऊर्जा = mgh': 'स्थितिज ऊर्जा = ' + K(r'\dfrac{1}{2}mv^{2}') + ', गतिज ऊर्जा = mgh'},
              59: {r'क्रय मूल्य का \( (7/9) \)': 'क्रय मूल्य का ' + F('7','9'), r'क्रय मूल्य का \( (9/8) \)': 'क्रय मूल्य का ' + F('9','8'),
                   r'क्रय मूल्य का \( (3/4) \)': 'क्रय मूल्य का ' + F('3','4'), r'क्रय मूल्य का \( (9/5) \)': 'क्रय मूल्य का ' + F('9','5')},
              33: {'केवल I।': 'केवल I'}}
HI_STEM_FIX = {31: [('जुलाई 2025 में, किस', '2025 में, किस')]}
# Q72 the stem gave the keyed option away ("वाहन की जाँच" -> "वाहन निरीक्षण")
HPD_STEM = {72: [('जब पुलिस किसी वाहन की जाँच करती है, तो वह प्रक्रिया क्या होती है?',
                  'जब पुलिस नाके पर किसी गाड़ी के कागज़ात, नंबर प्लेट और उसकी हालत देखती है, तो इस प्रक्रिया को क्या कहते हैं?')]}
# Q62 options B and C were identical ("दफतर") -> C "दफ़तार"; Q63 option C "ज़ंग" (rust) is also a correct word -> "जंग्ग";
# Q73 option D truncated ("… ड्यूटी लगाई")
HPD_OPT = {62: {2: 'दफ़तार'}, 63: {2: 'जंग्ग'}, 73: {3: 'वह स्थान जहाँ कर्मचारी की ड्यूटी लगाई जाती है'}}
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

# one cloze passage for Q61-65 (environment); comps differ only in blank length and the instruction line (missing on Q62)
def _norm(c): return re.sub(r'\((\d)\)_+', r'(\1)_____', re.sub(r'^Read the passage below and choose the correct word for each blank\.\[BR\]', '', clean(c)))
PASSAGE_EN = _norm(EN[60]['comp'])
assert all(_norm(EN[i]['comp']) == PASSAGE_EN for i in range(60, 65)) and all(not EN[i]['comp'] for i in list(range(60)) + list(range(65, 80)))
assert all(PASSAGE_EN.count(f'({k})_____') == 1 for k in range(1, 6)) and '[BR]' not in PASSAGE_EN and PASSAGE_EN.startswith('In recent decades')
# HI Part D passage items are Q76-Q80 (hi[95..99]); comp has no instruction line
assert all(HI[i]['comp'] == HI[95]['comp'] for i in range(95, 100)) and all(not HI[i]['comp'] for i in range(80, 95))
HPD_PASSAGE = clean(HI[95]['comp'])
assert HPD_PASSAGE.startswith('अपराध स्थल') and '[BR]' not in HPD_PASSAGE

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
    assert [i + 1 for i in range(100) if not EN[i]['cidx'] == HI[i]['cidx'] == o['gu'][i]['cidx']] == [19], 'en/hi/gu keys differ'
    assert all(EN[i]['si'] == HI[i]['si'] for i in range(100))
    assert all(len(q['opts']) == 4 for q in EN[:80] + HI[80:])
    open(f'{HERE}/out/{PREFIX}-questions-EN.txt', 'w', encoding='utf-8').write(build_en())
    open(f'{HERE}/out/{PREFIX}-questions-HI-partD.txt', 'w', encoding='utf-8').write(build_hi_partd())
    json.dump(hi_q1_60(), open(f'{HERE}/hi_q1_60.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('ok')
