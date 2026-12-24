"""One-off: proofread the Hindi notes against the English (notes-hi-build branch only). Writes notes_fix.json."""
import sys, re, json, concurrent.futures as cf
from pathlib import Path
sys.path.insert(0, 'scripts')
import ca_hindi as C
SYS = """You are the senior science editor of a Hindi-medium exam publisher (SSC, Railway). You get one chapter of study notes in English and its Hindi translation, both as HTML. Find the mistakes in the Hindi that would mislead or embarrass: a wrong technical term (the NCERT Hindi term is the standard), a fact, number, name or direction that differs from the English, meaning reversed, an omission, words left in English that should be Hindi (such as table headings "Term", "Meaning"), wrong gender / case / agreement, broken or unnatural sentences, spelling mistakes, stray characters.
Terms to hold to: base = क्षारक, alkali = क्षार (all alkalis are bases: सभी क्षार क्षारक होते हैं, पर सभी क्षारक क्षार नहीं), alkali metal = क्षार धातु; kinematics = शुद्धगतिकी, dynamics = गतिकी; streamlined = धारारेखीय; fermi = फ़र्मी.
Do not report style preferences, synonyms that are equally correct, or changes that only add or remove English in brackets.
Return ONLY a JSON array. Each item: {"find": "<exact text copied from the Hindi HTML, long enough to occur only once, tags included if they fall inside>", "replace": "<the corrected text, same tags>", "why": "<a few words in English>"}. Every fix must keep the HTML valid. If nothing is wrong return []."""
hi = json.loads(Path('notes_hi.json').read_text(encoding='utf8'))
def job(f, k, en, h):
    pe = C.split_html(en, 10 ** 9)[0]
    for a in range(3):
        try:
            r = json.loads(C.unfence(C.call(SYS, f'<english>\n{pe}\n</english>\n\n<hindi>\n{h}\n</hindi>', max_tokens=30000)))
            return [dict(x, f=f, k=k) for x in r]
        except ValueError as e: C.log(f, k, 'bad json', a)
    return []
pool = cf.ThreadPoolExecutor(6); jobs = []
for f in hi:
    t = Path(f + '-notes.html').read_text(encoding='utf8')
    ch = re.findall(r'<details class="chap" id="c\d+"><summary><i>\d+</i>(.*?)</summary><div class="cb">(.*?)</div></details>', t, re.S)
    for k, ((a, b), c) in enumerate(zip(ch, hi[f])):
        # half a chapter at a time keeps the reading careful
        eh, hh = re.split(r'(?=<h3>)', b), re.split(r'(?=<h3>)', c['html'])
        n = len(eh)
        if len(hh) != n: groups = [(b, c['html'])]
        else:
            groups = []; e = h = ''
            for x, y in zip(eh, hh):
                if e and len(e) + len(x) > 7000: groups.append((e, h)); e = h = ''
                e += x; h += y
            groups.append((e, h))
        for e, h in groups: jobs.append(pool.submit(job, f, k, e, h))
fix = [x for j in jobs for x in j.result()]
Path('notes_fix.json').write_text(json.dumps(fix, ensure_ascii=False, indent=1), encoding='utf8')
C.log(len(jobs), 'parts,', len(fix), 'corrections', C.MODEL, C.SPEND)
