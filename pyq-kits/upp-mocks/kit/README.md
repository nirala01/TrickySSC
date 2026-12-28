# UP Police Constable mock kit

Rules: `../BLUEPRINT.md`. What is done: `../LOG.md` (read it first, update it last).
Run everything from `pyq-kits/upp-mocks/`. Needs: pillow, matplotlib, numpy, scipy, python-docx (and pdftotext only for `dedup.py index`).

## Where the questions live

**Never commit a mock's questions, answers, solutions, figures or CSVs: this repo is public** (Ashish, 18 Dec 2026). `mocks/`, `store/`, `kit/index/mocks.jsonl`, CSVs and docx files are in `.gitignore`.
They are kept in a private Claude page owned by Ashish, **"UPP mock store"** (its link is in the next-mock prompt; otherwise look for that title among his artifacts):

- `mocks.jsonl` – all finished mocks, for the dedup. Save it to `kit/index/mocks.jsonl` **before** step 2; `dedup.py` stops without it.
- `mNN.json` – the sources of mock NN. `python3 kit/store.py unpack mNN.json` puts them back in `mocks/mNN/` (Mock 1 is the format example).

Read them with the artifact file tool (`read_file` with `paths`, which saves real files) and add new ones with `publish_files` (mode patch). Never share that page.

## Steps for mock NN (folder `mocks/mNN`)

1. **Plan.** Template = T((NN − 1) mod 6 + 1), level from the table below. Pick topic counts inside the blueprint ranges.
2. **Check ideas first.** `python3 kit/dedup.py find "fact or question" "another"` shows the nearest questions already used. Do this for GK facts, Hindi words and reasoning source words before writing. The match is by words, so also read the weaker hits: the same fact in other words scores only 0.2–0.5.
3. **Write** (same format as `pyq-kits/upp2026/sN`):
   - `src_a.txt`, `src_b.txt`, `src_c.txt` – `[Qn]`, `EN:`/`HI:` (General Hindi: `H:` only), `A:`–`D:` as `English | हिंदी`, `ANS:`
   - `meta.py` – subject, chapterId, level, concept; plus `MOCK, TEMPLATE, BAND, UP_GK, CYBER_GST, CA_SCITECH, CA_DEFENCE, VIRAM` (sets of question numbers)
   - `sol_en_*.py`, `sol_hi_*.py` – maths/reasoning at least 4 steps; GK 5 points + `## Exam Facts` (`## अतिरिक्त तथ्य`) + 2 points
   - `hindi_sol.py` – 2 points, one note per option, `याद रखें: …`
   - `draw.py` → `fig/Qn_stem.png`, `fig/Qn_opt1..4.png` (about 22 images), and `fig/Qn_sol.png` for solutions. Look at every figure.
   - **Solution figures:** every mensuration, geometry, direction-distance and seating question has one (`checks.py` stops without it); add one wherever a picture makes the solution clearer (Venn, clock, ranking, speed-distance). Labelled drawing with the given values and the answer, numbers and symbols or both languages, since EN and HI share it.
   - **Short trick:** every question has one in the `trick` column. In maths and reasoning it must be a real faster way (ratio, options, unit digit, formula shortcut), not the same steps again.
   - **Difficulty:** every question is tagged easy / moderate / hard in `meta.py`; the totals must match the level table below.
4. **Re-solve** every maths and reasoning answer in Python, separately from the solution text. Check current affairs by web search.
5. **Dedup.** `python3 kit/dedup.py check mNN`. REPEAT = replace the question, always. LOOK = replace it, or write why it is a different question in `mocks/mNN/dedup_ok.json`. Then `python3 kit/dedup.py add mNN`.
6. **Build.** `python3 kit/build_mock.py mNN` → `mocks/mNN/out/`: 4 CSVs + figures docx.
7. **Check.** `python3 kit/checks.py mNN` must say `checks: none failed`. If a question changes after this, repeat 5–7 (`add` replaces the old rows).
8. **Store.** `python3 kit/store.py pack mNN`, then add `store/mNN.json` and the new `kit/index/mocks.jsonl` (as `mocks.jsonl`) to the private page.
   - **Size.** The store reads one text file only up to 11,534,336 bytes. If `mocks.jsonl` would pass 11.5 MB, split it before saving: move the oldest rows (about the first 5,000 lines) unchanged to `kit/index/ext/upp-old.jsonl`, keep the rest in `mocks.jsonl`, and add both to the private page (`upp-old.jsonl` and `mocks.jsonl`). `dedup.py` and `revcheck.py` read every file in `kit/index/ext/`.
   - If the private page has `upp-old.jsonl`, save it to `kit/index/ext/upp-old.jsonl` before step 2, together with `mocks.jsonl`. Without it the oldest mocks are not compared. When `upp-old.jsonl` itself would pass 11.5 MB, start `upp-old2.jsonl` the same way (Mocks 51–100 will need a new split).
9. Update `../LOG.md` (numbers only, no question text), commit inside `pyq-kits/upp-mocks/` only, check `git status` shows no mock file, send the CSVs and the docx.

## Level of each mock (easy / moderate / hard)

Band A must average 98 / 46 / 6 and rise from its first mock to its last, so it goes up in three steps:

| Mocks | Easy | Moderate | Hard |
|---|---|---|---|
| 1–8 | 105 | 41 | 4 |
| 9–17 | 98 | 46 | 6 |
| 18–25 | 91 | 51 | 8 |
| 26–35 | 80 | 58 | 12 |
| 36–50 | 70 | 64 | 16 |
| 51–60 | 98 | 46 | 6 |
| 61–70 | 91 | 51 | 8 |
| 71–80 | 80 | 58 | 12 |
| 81–100 | 70 | 64 | 16 |

The full mocks go on to 100; the sectional sets stop at 50.

Release dates shown to students (Ashish, 27 Dec 2026): Mock 51–70 by 30 Jan 2027, 71–80 by 15 Feb 2027, 81–100 by 27 Feb 2027.

## Sectional sets (sNN)

A set is built exactly like a full mock: same steps, format, checks, dedup and private store. Only these things differ:

- Folder `mocks/sNN`, set number 01–50. All commands take `sNN` in place of `mNN` (`build_mock.py s01`, `checks.py s01`, `dedup.py check s01`, `dedup.py add s01`, `store.py pack s01`).
- 150 **new** questions, grouped by subject (no template order): General Knowledge Q1–38, General Hindi Q39–75, Numerical Q76–109, Reasoning Q110–150. Never a full mock cut into sections.
- Topic counts: blueprint section 3 with Numerical exactly 34 and Reasoning exactly 41.
- Level = the full-mock row of the same number, shared out so that each subject is right by itself (easy / moderate / hard):

| Sets | GK (38) | Hindi (37) | Numerical (34) | Reasoning (41) | Total |
|---|---|---|---|---|---|
| 1–8 | 27/10/1 | 26/10/1 | 24/9/1 | 28/12/1 | 105/41/4 |
| 9–17 | 25/12/1 | 24/11/2 | 22/11/1 | 27/12/2 | 98/46/6 |
| 18–25 | 23/13/2 | 22/13/2 | 21/11/2 | 25/14/2 | 91/51/8 |
| 26–35 | 20/15/3 | 20/14/3 | 18/13/3 | 22/16/3 | 80/58/12 |
| 36–50 | 18/16/4 | 17/16/4 | 16/14/4 | 19/18/4 | 70/64/16 |

- Inside each subject the questions are mixed by topic and the four answers are spread evenly, because each subject is a test of its own. No question may mention another question's number: they are renumbered on upload.
- `meta.py` needs no `TEMPLATE`; the other sets of question numbers stay.
- Files: `up-police-constable-2026-sec-set-NN-questions-EN.csv` (and the rest). Drop all five in `batch-uploader-upp-mock.html`: it splits the set into 4 tests.
- Ids: `up-police-constable_sec_mockN_en` / `_hi`, one running number: N = set number for GK, +50 Hindi, +100 Numerical, +150 Reasoning. Students see Test 1–50 in every subject. Times 30 / 30 / 27 / 33 minutes, +2 / 0. Test 1 of every subject is free.

## Names

- `NN` in the file names is two digits up to 99 and `100` for the last mock (`m100`, `m100.json`).
- **100 full mocks** (Ashish, 27 Dec 2026); the sectional sets stay at 50.
- Files: `up-police-constable-2026-mock-NN-questions-EN.csv` (and questions-HI, solutions-EN, solutions-HI, figures.docx)
- mockId: `up-police-constable_tier1_mockN_en` / `_hi`. This is the id the app builds for this exam (`mockBase` in `flutter_app/lib/data.dart`: no `tierTag` in the catalog → `tier1`).
- Subjects: the four names of the PYQ kit. Marking +2 / 0, 120 minutes, Mock 1–2 free (catalog).
- Upload with `batch-uploader-upp-mock.html` (all 4 CSVs + the docx). Not with `batch-uploader.html`: it only makes previous-year papers.
- No Testbook comparison for this series.

## What the dedup index holds

`index/bank.jsonl.gz` (rebuild with `python3 kit/dedup.py index`): UP Police Constable 2018, 2019, 2024, 2026; UP SI 2021, 2026; SSC MTS 2025; SSC GD mocks 1–60 (the cache keeps the first 160 letters of a question); SSC CGL papers in `pyq/`; solved examples on the chapter pages; RRB NTPC paper PDFs.
`index/mocks.jsonl` (private, not in the repo): every UP Police mock added so far.
Not in the repo, so not covered: SSC CGL / CHSL / MTS / NTPC / Station Master mocks, the chapter tests and the SSC GD 2026 question text – these exist only in Firebase. The daily current-affairs page quizzes are left out because they are news revision, not tests.
