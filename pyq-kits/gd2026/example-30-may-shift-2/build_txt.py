import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conv import clean
from concepts import CON_EN, CON_HI
HERE = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(f'{HERE}/raw/data.json'))
EN, HI = o['en'], o['hi']
PREFIX = 'ssc-gd-2026-30-may-shift-2'
PAPER = 'SSC GD Constable 2026 May 30 Shift 2'
SUBJ = {0:'General Intelligence & Reasoning',1:'General Knowledge & General Awareness',2:'Elementary Mathematics',3:'English Language'}
FIG = {8, 17, 18}      # [FIGURE-BASED] stems
FIGOPT = {8, 17, 18}   # options are figures too
def K(x): return r'\( ' + x + r' \)'
def T(s): return r'\text{' + s + '}'
def F(a, b, tail=''): return K(r'\dfrac{' + a + '}{' + b + '}' + tail)
def M(w, a, b): return K(w + r'\dfrac{' + a + '}{' + b + '}')
def AN(*pairs): return K(' :: '.join((a if a == '?' else T(a)) + ' : ' + (b if b == '?' else T(b)) for a, b in pairs))
# B1: letter-number analogies Q9/Q10 (\text{}), number analogy Q12, ratios Q19/Q20/Q54; fractions Q20/Q44/Q55 as \dfrac (both languages)
REP = {
 9:[('DK400 : CL372 :: RU128 : ? :: JF178 : IG150', AN(('DK400','CL372'),('RU128','?'),('JF178','IG150')))],
 10:[('BQR120 : USC180 :: AKT60 : ? :: RFS200 : VHS300', AN(('BQR120','USC180'),('AKT60','?'),('RFS200','VHS300')))],
 12:[('78 : -241 :: 223 : ? :: 162 : -157', K('78 : -241 :: 223 : ? :: 162 : -157'))],
 19:[('15 : 8', K('15 : 8'))],
 20:[('14 : 11', K('14 : 11')), ('(1/4)', F('1','4'))],
 44:[('(13/6)', F('13','6')), ('(9/4)', F('9','4'))],
 54:[('6 : 5', K('6 : 5'))],
 55:[('3/7', F('3','7'))],
}
# Q16 'If after 10 hours the clock shows 5 PM' -> says the clock was set right first; Q20 "her's" -> 'her'; Q31 'northern plane' ->
# 'northern plains'; Q32 'statement … Directive principal of state policy … constitution' -> proper names, 'statements … is/are';
# Q33 'The next census' (Census 2027's first phase ran Apr-Sep 2026) -> 'Census 2027'; Q35 'pair of subject – list' -> 'pairs';
# Q56 wage sentence reworded; Q77 'is called a:' with adjective options -> 'is described as:'
REP_EN = {16:[('If after 10 hours the clock shows 5 PM, then what', 'The clock was set right, and 10 hours later it shows 5 PM. What')],
          20:[("of her's age", 'of her age')],
          31:[('Loo is ____ and ____ local wind of northern plane of India.', 'The Loo is a ____ and ____ local wind of the northern plains of India.')],
          32:[('Which of the following statement regarding the Directive principal of state policy of the Indian constitution is correct?',
               'Which of the following statements regarding the Directive Principles of State Policy of the Indian Constitution is/are correct?')],
          33:[('The next census of India will be conducted in how many phases?', "Census 2027, India's first digital census, is being conducted in how many phases?")],
          35:[('which of the following pair of subject – list is correct?', 'which of the following pairs of subject and list is/are correct?')],
          56:[('Wages received by X out of total wages received by X, Y and Z are Rs. 7200.', 'Out of the total wages paid to X, Y and Z, X receives Rs. 7200.')],
          44:[(' & ', ' and ')],
          77:[('is called a:', 'is described as:')]}
REP_HI = {16:[('यदि 10 घंटे के बाद घड़ी शाम के 5 बजे (5 PM) दिखाती है, तो वास्तविक', 'घड़ी को सही समय पर मिलाया गया और 10 घंटे बाद वह शाम के 5 बजे (5 PM) दिखाती है। वास्तविक')],
          33:[('भारत की अगली जनगणना कितने चरणों में आयोजित की जाएगी?', 'भारत की पहली डिजिटल जनगणना, जनगणना 2027, कितने चरणों में आयोजित की जा रही है?')]}
FIXED_STEM = {
 41: K(r'91 + (74 - 23) + 64 - 58 + 35 = ?'),
 42: K(r'\left[ (0.86 \div 0.04)^{2} + (3.5 + 0.5)^{3} \div (2.5 - 0.5)^{3} \right] \times 2 = ?'),
 45: K(r'\dfrac{(\sqrt{8} + \sqrt{2})^{2} + (\sqrt{8} - \sqrt{2})^{2}}{60} = ?'),
}
FIXED_STEM_L = {}
FIXED_OPTS = {43: [F('10','11'), F('11','12'), F('7','8'), F('13','14')],
              44: [F('31','14'), F('15','7'), F('19','8'), F('25','9')],
              45: [F('1','2'), F('1','3'), F('3','2'), F('4','3')],
              55: [F('165','39'), F('180','37'), F('180','39'), F('165','37')]}
KEY_FIX = {}
CLOZE = {61: 1, 62: 2, 63: 3, 64: 4, 65: 5}
CLOZE_LABEL = 'PASSAGE (Q61–Q65): '
# Q69 stem made parallel to Q68; Q73 underline lost in the source -> restored
EN_EDIT = {69:[('Choose the word that is the antonym of Streaming.', 'Choose the word that is the most appropriate antonym of the word "Streaming".')],
           73:[('The poor villagers are unable to cope up with the rising cost of living.', 'The poor villagers are <u>unable to cope up with</u> the rising cost of living.')]}
HI_EDIT = {}
OPT_FIX = {}
# Q29 capital; Q61 option A 'trave' -> 'travel'; Q68/Q77 option capitals; Q73 option C repeated option A 'unable to cope with' -> a wrong form
OPT_FIX_EN = {29: {'village-level governance': 'Village-level governance'},
              32: {'Neither I Nor II': 'Neither I nor II'},
              61: {'trave': 'travel'},
              68: {'cheerful': 'Cheerful', 'confident': 'Confident'},
              73: {'unable to cope with#C': 'unable for coping with'},
              77: {'clever': 'Clever', 'skeptical': 'Skeptical'}}
# HI Q24 option D '20-20 मिनट की 3 अवधियां' (digits differ from the EN option) -> 'प्रत्येक 20 मिनट की 3 अवधियां', same meaning
OPT_FIX_HI = {24: {'20-20 मिनट की 3 अवधियां (पीरियड)': 'प्रत्येक 20 मिनट की 3 अवधियां (पीरियड)'}}
ADD_OPT = {}
HI_STEM_FIX = {}
# Q68/Q69 stray space inside the quotes; Q70 stem sharpened (suspension = temporary removal pending inquiry; निष्कासन is permanent);
# Q74 stem made a 'what should be done' item; Q75 stem asks for the Hindi term of an English word
HPD_STEM = {68: [("'उग्र '", "'उग्र'")],
            69: [("'उचित '", "'उचित'")],
            70: [('जब कर्मी को नियम भंग करने पर रोका जाए, तो वह क्या है?',
                  'नियम भंग करने पर जब किसी कर्मचारी को जाँच पूरी होने तक अस्थायी रूप से कार्य से अलग कर दिया जाए, तो यह क्या कहलाता है?')],
            74: [('"गोपनीय दस्तावेज़" के साथ कैसा व्यवहार किया जाता है?', '"गोपनीय दस्तावेज़" के साथ क्या किया जाना चाहिए?')],
            75: [('नीचे दिए गए शब्द की सही पारिभाषिक शब्दावली क्या होगी:', 'नीचे दिए गए अंग्रेज़ी शब्द का सही हिंदी पारिभाषिक शब्द क्या होगा?')]}
# Q61 'दीवाल' (dictionary variant) -> 'दीवर'; Q64 'खजूर' is also spelt right beside the key 'खारिज' -> 'खजुर';
# Q67 option B sharpened to 'Closure of prosecution evidence'; Q71 'सुरक्षा घेरे' -> 'सुरक्षा घेरा', and 'अपराध पट्टी' / 'सीलिंग ज़ोन' /
# 'चेतावनी पट्टी' also describe a taped-off scene -> नाकाबंदी / तलाशी अभियान / गश्त; Q72 'साइबर विश्लेषण' and 'उपकरण जाँच' also fit
# a phone-data check -> नार्को परीक्षण / डीएनए जाँच; Q74 options made parallel, 'जलाना' (a proper way to destroy secret papers) ->
# 'सोशल मीडिया पर साझा करना'
HPD_OPT = {61: {3: 'दीवर'}, 64: {2: 'खजुर'}, 67: {1: 'Closure of prosecution evidence'},
           71: {0: 'सुरक्षा घेरा', 1: 'नाकाबंदी', 2: 'तलाशी अभियान', 3: 'गश्त'},
           72: {1: 'नार्को परीक्षण', 2: 'डीएनए जाँच'},
           74: {0: 'खुले में रखना', 3: 'सोशल मीडिया पर साझा करना'}}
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

# one cloze passage for Q61-Q65 (learning a new language); comp on all five copies, the instruction sits in each stem
PASSAGE_EN = clean(EN[60]['comp'])
assert all(EN[i]['comp'] == EN[60]['comp'] for i in range(60, 65)) and all(not EN[i]['comp'] for i in list(range(60)) + list(range(65, 80)))
assert all(PASSAGE_EN.count(f'({k})______') == 1 for k in range(1, 6)) and '[BR]' not in PASSAGE_EN and PASSAGE_EN.startswith('Learning a new language')
assert all(clean(EN[59 + k]['text']) == f'Read the passage below and choose the correct word for each blank.[BR]({k})' for k in range(1, 6))
PASSAGE_EN = re.sub(r'\((\d)\)______', r'(\1)_____', PASSAGE_EN)
# HI Part D passage items are Q76-Q80 (hi[95..99]); no instruction line
assert all(HI[i]['comp'] == HI[95]['comp'] for i in range(95, 100)) and all(not HI[i]['comp'] for i in range(80, 95))
HPD_PASSAGE = clean(HI[95]['comp'])
assert HPD_PASSAGE.startswith('आपदा प्रबंधन आंतरिक') and '[BR]' not in HPD_PASSAGE and HPD_PASSAGE.endswith('कम की जा सकती है।')

def unq(s):
    s = s.strip()
    return s[1:-1].strip() if len(s) > 1 and s[0] == s[-1] and s[0] in "'\"" else s

def build_en():
    out = [header('EN')]
    for i in range(80):
        q = EN[i]; n = i + 1
        if n in CLOZE:
            t = CLOZE_LABEL + PASSAGE_EN + f' || Choose the correct word for blank ({CLOZE[n]}).'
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
