# UP Police SI mock kit

Rules: `../BLUEPRINT.md`. What is done: `../LOG.md` (read it first, update it last).
Run everything from `pyq-kits/upsi-mocks/`. Needs: pillow, numpy, scipy, python-docx, playwright + google-chrome (figures). The method is the Constable kit's (`../upp-mocks/kit`); the source format is the SI PYQ kit's (`../upsi/kit`).

## Where the questions live

**Never commit a mock's questions, answers, solutions, figures or CSVs: this repo is public.** `mocks/`, `store/`, `kit/index/*.jsonl`, CSVs and docx files are in `.gitignore`.
They are kept in a private Claude page owned by Ashish, **"UPSI mock store"** (link in the next-mock prompt; otherwise look for that title among his artifacts). Never share that page.

- `mocks.jsonl` – every finished SI mock, for the dedup → save as `kit/index/mocks.jsonl`
- `mNN.json` – sources of mock NN → `python3 kit/store.py unpack mNN.json` puts them in `mocks/mNN/` (Mock 1 is the format example)

The Constable mocks are in his other private page, **"UPP mock store"**: save its `mocks.jsonl` as `kit/index/upp-mocks.jsonl`. That store has a second index file since 24 Dec 2026: save `upp-old.jsonl` (the oldest 5,050 rows) as `kit/index/ext/upp-old.jsonl`; `dedup.py` does not warn when it is missing. `dedup.py` stops if either file is missing.
Read them with the artifact file tool (`read_file` with `paths`), add new ones with `publish_files` (mode patch).

## Steps for mock NN (folder `mocks/mNN`)

1. **Plan.** Template = T((NN − 1) mod 4 + 1) = `../upsi/2026/sT`; level from the table below. Take the topic of each place from the template shift, then correct the counts that leave the blueprint ranges (T3 has only 1 classification in Section 4; the blueprint wants 2). Make a balanced answer key first (`key.txt`, 160 letters, about 40 each).
2. **Check ideas first.** `python3 kit/dedup.py word "अथाह" "Section 66E"` lists every use of a word; `python3 kit/dedup.py find "question"` shows the nearest questions. Do this for Hindi words, books, Articles, sections, GK facts and the source words of reasoning questions.
3. **Write** (format at the top of `../upsi/kit/build_shift.py`):
   - `src_a.txt` Q1–40, `src_b.txt` Q41–80, `src_c.txt` Q81–120, `src_d.txt` Q121–160: `[Qn]`, `EN:`/`HI:` (Hindi section `H:` only), `A:`–`D:` as `English | हिंदी`, `ANS:`, `META: section;chapterId;difficulty;concept`
   - `sol_a.txt` … `sol_d.txt`, both languages on one line (`English ¦ हिंदी`). Hindi: `C` context, one note per option `A`–`D`, `T` (becomes याद रखें). Law and GK: 5 points `- `, 2 exam facts `F `, `T` trick. Maths and reasoning: at least 4 steps `S `, body lines, `T` trick. A body line must not begin with `S `, `T `, `F ` or `- ` ("T = 20" would be read as the trick; the build stops).
   - criminal law on BNS / BNSS / BSA; an old IPC / CrPC / Evidence Act section also gets the new section in the solution
   - `draw.py` with `kit/figlib.py` → `fig/Qn_stem.png`, `Qn_opt1..4.png` (19–27 images on 10–12 questions) and `Qn_sol.png`. `regions()` finds the place of every number in a Venn diagram and shows if a shape leaves slivers. Look at every figure.
   - **Solution figure** on every mensuration, direction, Venn, ranking and seating question (`checks.py` stops without it); also where a picture helps (blood relation, train, race, LCM, mirror and water image).
   - **Short trick** on every question; in maths and reasoning a real faster way. **Difficulty** on every question.
4. **Re-solve** every maths and reasoning answer in code from the question's data (`verify.py`; Mock 1's is the example), figure questions by eye and by the asserts in `draw.py`. Current affairs (1–2, latest months) and changed laws by web search.
5. **Dedup.** `python3 kit/dedup.py check mNN`. REPEAT = replace, always. LOOK = replace, or write in `mocks/mNN/dedup_ok.json` why it is a different question. Then `python3 kit/dedup.py add mNN`.
6. **Build.** `python3 kit/build_mock.py mNN` → `mocks/mNN/out/`: 4 CSVs + figures docx.
7. **Check.** `python3 kit/checks.py mNN` must say `checks: none failed`. If a question changes after this, repeat 4–7 (`add` replaces the old rows).
8. **Store.** `python3 kit/store.py pack mNN`, then add `store/mNN.json` (as `mNN.json`) and `kit/index/mocks.jsonl` (as `mocks.jsonl`) to the private page.
   - **Size.** The store reads one text file only up to 11,534,336 bytes. If `mocks.jsonl` would pass 11.5 MB, move its oldest rows unchanged to `kit/index/ext/upsi-old.jsonl` and add both files to the private page; then save `upsi-old.jsonl` to `kit/index/ext/` before every step 2, and to `../upp-mocks/kit/index/ext/` when the Constable kit is run. `dedup.py` reads every file in `kit/index/ext/`.
9. Update `../LOG.md` (numbers only, no question text), commit inside `pyq-kits/upsi-mocks/` only, check `git status` shows no mock file, send the 4 CSVs and the docx.

## Level of each mock (easy / moderate / hard)

| Mocks | Band | Easy | Moderate | Hard |
|---|---|---|---|---|
| 1–9 | A | 108 | 44 | 8 |
| 10–17 | A | 104 | 47 | 9 |
| 18–25 | A | 99 | 51 | 10 |
| 26–35 | B | 90 | 57 | 13 |
| 36–50 | C | 80 | 64 | 16 |
| 51–60 | A | 104 | 47 | 9 |
| 61–70 | A | 99 | 51 | 10 |
| 71–80 | B | 90 | 57 | 13 |
| 81–100 | C | 80 | 64 | 16 |

The full mocks go on to 100; the sectional sets stop at 50.

Release dates shown to students (Ashish, 27 Dec 2026): Mock 51–70 by 30 Jan 2027, 71–80 by 15 Feb 2027, 81–100 by 27 Feb 2027.

Hard questions in band A: Hindi 2–3, Law/GK 4–6, Numerical 0–1, Reasoning 1–2.

## Sectional sets (sNN)

A set is built like a full mock: same steps, source format, checks, dedup and private store. Only these things differ:

- Folder `mocks/sNN`, set number 01–50. All commands take `sNN` in place of `mNN` (`build_mock.py s01`, `checks.py s01`, `dedup.py check s01`, `dedup.py add s01`, `store.py pack s01`).
- 160 **new** questions: General Hindi Q1–40, Law / Constitution / GK Q41–80, Numerical Q81–120, Reasoning Q121–160. Never a full mock cut into sections.
- Topic counts: blueprint section 3. No template: inside each section the topics are mixed (never three of one chapter in a row; only the passage stays together).
- Each section is a test of its own: the four answers are spread evenly inside it (9–11 each), it has its own level, and no question or solution may mention another question's number (the uploader numbers every test from Q1).

| Sets | Hindi (E/M/H) | Law/GK | Numerical | Reasoning |
|---|---|---|---|---|
| 1–8 | 27/11/2 | 25/11/4 | 28/12/0 | 28/10/2 |
| 9–17 | 26/12/2 | 24/11/5 | 27/13/0 | 27/11/2 |
| 18–25 | 25/13/2 | 23/12/5 | 26/13/1 | 25/13/2 |
| 26–35 | 23/14/3 | 20/14/6 | 24/15/1 | 23/14/3 |
| 36–50 | 20/16/4 | 19/15/6 | 20/18/2 | 21/15/4 |

- **Wider dedup:** put the other private stores in `kit/index/ext/` (`groupd.jsonl`, `sm.jsonl`, `smlive.jsonl`; not in the repo). `dedup.py` then also reads them and the RRB Group D papers of 2022, 2024 and 2025. The script does not see a fact asked the other way round, the same logic with new names, or the same figure object: read the nearest questions of all 160 by eye.
- Files: `up-police-si-2026-sec-set-NN-questions-EN.csv` (and the rest). Drop all five in `batch-uploader-upsi-mock.html`: it splits the set into 4 tests of 40 questions and 30 minutes.
- Ids: `up-police-si_sec_mockN_en` / `_hi`, one running number: N = set number for Hindi, +50 Law/GK, +100 Numerical, +150 Reasoning. Students see Test 1–50 in every section. +2.5 / 0. Test 1 of every section is free.

## Names

- `NN` in the file names is two digits up to 99 and `100` for the last mock (`m100`, `m100.json`).
- **100 full mocks** (Ashish, 27 Dec 2026); the sectional sets stay at 50.
- Files: `up-police-si-2026-mock-NN-questions-EN.csv` (and questions-HI, solutions-EN, solutions-HI, figures.docx)
- mockId: `up-police-si_tier1_mockN_en` / `_hi` (same pattern as the Constable mocks)
- Subjects: the four names of the SI PYQ kit. Marking +2.5 / 0, 120 minutes, 400 marks.
- No Testbook comparison for this series.

## What the dedup compares with

`../upp-mocks/kit/index/bank.jsonl.gz` (in the repo; rebuilt by `python3 kit/dedup.py index`, outside this folder, so pushing it needs Ashish's yes): UP Police SI 2021 (23 shifts) and 2026, Constable 2018, 2019, 2024, 2026, SSC MTS 2025, SSC GD mocks 1–60, SSC CGL papers in `pyq/`, chapter-page examples, RRB NTPC papers. Plus all Constable mocks and all SI mocks (private files above).
Not covered, because they exist only in Firebase: SSC CGL / CHSL / MTS / NTPC / Station Master mocks and the chapter tests.
Stems that the real papers repeat word for word ("Choose the option that does not belong to the group") count as LOOK when the options are new, and as REPEAT when the answer or two options are the same.
