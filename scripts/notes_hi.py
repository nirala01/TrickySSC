"""One-off: Hindi text of the Physics, Chemistry and Biology notes pages (kept on the notes-hi-build branch only)."""
import sys, re, json, html, concurrent.futures as cf
from pathlib import Path
sys.path.insert(0, 'scripts')
import ca_hindi as C
RULES = """You translate science study notes (Physics, Chemistry, Biology) from English into Hindi for SSC and Railway exam students.

Write the clear, standard Hindi of NCERT Hindi-medium science textbooks and SSC Hindi question papers, in Devanagari: simple, natural sentences, not word-for-word, correct gender and case.
- Keep every fact exactly: names, numbers, dates, units, formulas, order of items. Add nothing, drop nothing.
- Use the NCERT Hindi term. When a technical term is the point being taught (usually in bold, or the first cell of a table row), give the English once in brackets after it: <b>जड़त्व (Inertia)</b>, प्रकाश संश्लेषण (Photosynthesis). Do not add the English to ordinary words, and do not repeat it again and again.
- Terms: force बल, work कार्य, energy ऊर्जा, power शक्ति, velocity वेग, speed चाल, acceleration त्वरण, momentum संवेग, impulse आवेग, inertia जड़त्व, mass द्रव्यमान, weight भार, density घनत्व, pressure दाब, friction घर्षण, gravity गुरुत्व, current विद्युत धारा, potential difference विभवांतर, resistance प्रतिरोध, magnetic field चुंबकीय क्षेत्र, wave तरंग, frequency आवृत्ति, wavelength तरंगदैर्ध्य, refraction अपवर्तन, reflection परावर्तन, dispersion वर्ण विक्षेपण, scattering प्रकीर्णन, convex उत्तल, concave अवतल, lens लेंस, mirror दर्पण, heat ऊष्मा, temperature ताप, latent heat गुप्त ऊष्मा, specific heat विशिष्ट ऊष्मा, element तत्व, compound यौगिक, mixture मिश्रण, atom परमाणु, molecule अणु, valency संयोजकता, acid अम्ल, base क्षार, salt लवण, oxidation ऑक्सीकरण, reduction अपचयन, catalyst उत्प्रेरक, isotope समस्थानिक, alloy मिश्रधातु, ore अयस्क, metal धातु, non-metal अधातु, cell कोशिका, tissue ऊतक, nucleus (cell) केंद्रक, nucleus (atom) नाभिक, chromosome गुणसूत्र, gene जीन, enzyme एंजाइम, hormone हार्मोन, gland ग्रंथि, blood रक्त, heart हृदय, kidney वृक्क (गुर्दा), liver यकृत, disease रोग, vaccine टीका, bacteria जीवाणु, virus विषाणु, fungus कवक, algae शैवाल, species जाति, genus वंश, kingdom जगत, evolution विकास, heredity आनुवंशिकता.
- "Exam trap." -> "परीक्षा में ध्यान दें।"  "Exam note" -> "परीक्षा नोट"  "Glossary" -> "शब्दावली"  "Introduction" -> "परिचय"  "Memory trick" -> "याद रखने की ट्रिक".
- An English memory trick (letters, initials) stays in English letters, with its meaning explained in Hindi.
- Chemical formulas, equations, symbols, unit symbols (m, kg, J, °C, Pa, m/s²), SI prefixes, abbreviations (DNA, ATP, LPG, ISRO, NCERT) and Latin scientific names stay exactly as they are in Latin letters. Unit names in words go to Devanagari (न्यूटन, जूल, वाट, मीटर).
- Section numbers such as P1.1, C2.3, B7.10 stay exactly as they are.
- Digits stay 0-9, never Devanagari digits. "9.8 m/s²", "10⁻¹⁹", "1859–62" stay as they are. % stays %.
- People and places in Devanagari (न्यूटन, रॉबर्ट हुक, लद्दाख). Use the official Hindi name of institutions where one exists.
- End Hindi sentences with । (not a full stop). Never end on "। ।"."""
C.HTML_TASK = RULES + """

You get a piece of HTML. Return the SAME HTML with only the human-readable text translated into Hindi.
- Every tag stays, in the same order, with the same attributes. Bold stays on the same idea.
- Return only the HTML, no code fences, no comments of your own."""
C.JSON_TASK = RULES + """

You get a JSON array of objects whose string values are chapter titles. Translate every value into Hindi (no English in brackets) and return a JSON array of the same length, order and keys. Return only the JSON array, no code fences."""
NUM = lambda h: sorted(re.findall(r'\d+(?:\.\d+)?', re.sub(r'<[^>]+>', ' ', h)))
def missing(a, b):
    b = list(b); out = []
    for x in a:
        if x in b: b.remove(x)
        else: out.append(x)
    return out
def piece(h):
    want = C.tagseq(h); best = None
    for k in range(4):
        out = C.unfence(C.call(C.HTML_TASK, h, max_tokens=min(32000, 4000 + len(h) * 3)))
        bad = (C.tagseq(out) != want) * 100 + (not C.has_hindi(out)) * 100 + len(missing(NUM(h), NUM(out))) + 3 * len(re.findall('[०-९]', out))
        if best is None or bad < best[0]: best = (bad, out)
        if bad == 0: break
    if best[0]: C.log('  check:', best[0], missing(NUM(h), NUM(best[1]))[:8], re.sub(r'<[^>]+>', ' ', h)[:80])
    return best[1]
pool = cf.ThreadPoolExecutor(8); out = {}
for f in ('physics', 'chemistry', 'biology'):
    t = Path(f + '-notes.html').read_text(encoding='utf8')
    ch = re.findall(r'<details class="chap" id="c\d+"><summary><i>\d+</i>(.*?)</summary><div class="cb">(.*?)</div></details>', t, re.S)
    titles = C.tr_json([{'t': html.unescape(a)} for a, _ in ch])
    jobs = [[pool.submit(piece, p) for p in C.split_html(b, 4500)] for _, b in ch]
    out[f] = [{'title': x['t'], 'html': ''.join(j.result() for j in js)} for x, js in zip(titles, jobs)]
    C.log(f, len(ch), 'chapters'); Path('notes_hi.json').write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding='utf8')
C.log(C.MODEL, C.SPEND)
