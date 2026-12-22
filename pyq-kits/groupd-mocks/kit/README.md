# RRB Group D mock kit (100 full mocks + 25 sectional sets)

Rules: `../BLUEPRINT.md`. Each paper's chapters and level: `../PLAN.md` (`python3 kit/plan.py show m001`). Question types of the real papers: `../REGISTER.md`. The three things taken from Testbook: `../TESTBOOK-NOTES.md`; no Chrome needed. What is done: `../LOG.md` (read it first, update it last).
Run everything from `pyq-kits/groupd-mocks/`. Needs: pillow, matplotlib, numpy, python-docx. The dedup engine is the UP Police kit's (`../upp-mocks/kit/dedup.py`), so clone those folders too: `pyq-kits/groupd-mocks`, `pyq-kits/groupd2025`, `pyq-kits/upp-mocks`.

## Where the questions live

**Never commit a mock's questions, answers, solutions, figures or CSVs: this repo is public.** `mocks/`, `store/`, `kit/index/mocks.jsonl`, `kit/index/others.jsonl`, CSVs and docx files are in `.gitignore`.
They are kept in a private Claude page owned by Ashish, **"Group D mock store"** (its link is in the next-mock prompt; otherwise look for that title among his artifacts). Never share that page.

- `mocks.jsonl` – every finished Group D mock and sectional set → save as `kit/index/mocks.jsonl`
- `others.jsonl` – mocks of other exams that are not in the repo (UP Police Constable, UP SI, Station Master) → save as `kit/index/others.jsonl`
- `mNNN.json` / `sNN.json` – sources of one mock or set → `python3 kit/store.py unpack m001.json`

Read them with the artifact file tool (`read_file` with `paths`, which saves real files) and add new ones with `publish_files` (mode patch). `dedup.py` stops if either index file is missing.

## Steps for full mock NNN (folder `mocks/mNNN`, m001–m100)

1. **Plan.** `python3 kit/plan.py show mNNN` prints the chapters (with the Science units) and the easy / moderate / hard of each subject. Read those chapters in `REGISTER.md` and one real shift (`../groupd2025/setNN/src_*.txt`; take a different shift each time: set number = mock number mod 42 + 1) for wording and length. Make a balanced answer key first.
2. **Check ideas first.** `python3 kit/dedup.py find "question"` and `python3 kit/dedup.py word "word"` while writing: science facts, current affairs, source words and number sets. The match is by words, so also read the weaker hits: the same fact in other words scores only 0.2–0.5.
3. **Write** (same format as the PYQ kit, `../groupd2025/README.md`):
   - `src_a.txt` Q1–25 Science, `src_b.txt` Q26–50 Maths, `src_c.txt` Q51–80 Reasoning, `src_d.txt` Q81–100 General Awareness (the section order of the real papers): `[Qn]`, `EN:`, `HI:` (`||` = new line), `A:`–`D:` as `English | हिंदी`, `ANS:`, `META: section;chapterId;difficulty;concept` (section M / R / S / G)
   - `CA: YYYY-MM` on every `ga.current-affairs` question, and on any other General Awareness question about a recent event (month of the event)
   - `sol_a.txt` … `sol_d.txt`, both languages on one line (`English ¦ हिंदी`): Maths / Reasoning `S step title` + body lines (3 steps for an easy question, 4 or more otherwise) + `T trick`; Science / General Awareness `- point` ×3 or more, `F exam fact` ×2 or more, `T trick`. Never name an option by its letter; the build adds the verdict line. A body line must not start with `S `, `T `, `F ` or `- `.
   - `draw.py` with `../groupd2025/tools/solfig.py` → `fig/Qn_stem.png` (with `[FIGURE-BASED] ` at the start of EN and HI), `fig/Qn_sol.png`. Look at every figure.
   - **Chart:** the data interpretation question is a drawn bar graph or pie chart in every second mock, a table written as lines in the others.
   - **Solution figure** on every mensuration, geometry, height-distance, direction and seating question (`checks.py` stops without it); add one wherever a picture makes the solution clearer (puzzle table, speed-distance line).
   - **Short trick:** in maths and reasoning a real faster way (ratio, options, unit digit, formula shortcut), not the same steps again.
   - No question may mention another question's number.
4. **Re-solve** every maths and reasoning answer in code from the question's data (`verify.py` in the mock folder). Check every current affairs fact by web search, and every science key against NCERT.
5. **Dedup.** `python3 kit/dedup.py check mNNN`. REPEAT = replace the question, always. LOOK = replace it, or write why it is a different question in `mocks/mNNN/dedup_ok.json`. Then `python3 kit/dedup.py add mNNN`.
6. **Build.** `python3 kit/build_mock.py mNNN` → `mocks/mNNN/out/`: 4 CSVs + figures docx.
7. **Check.** `python3 kit/checks.py mNNN` must say `checks: none failed`. If a question changes after this, repeat 4–7 (`add` replaces the old rows).
8. **Store.** `python3 kit/store.py pack mNNN`, then add `store/mNNN.json` and the new `kit/index/mocks.jsonl` (as `mocks.jsonl`) to the private page.
9. Update `../LOG.md` (numbers only, no question text; write the current affairs months), commit inside `pyq-kits/groupd-mocks/` only, check `git status` shows no mock file. Send the 4 CSVs and the docx, the uploader link https://trickyssc.com/batch-uploader-rrbgd-mock.html and the prompt for the next mock.

## Sectional sets (sNN, s01–s25)

A set is built exactly like a full mock: same steps, format, checks, dedup and private store. Only these things differ:

- Folder `mocks/sNN`. 100 **new** questions: Maths Q1–25 (`src_a`), Reasoning Q26–50 (`src_b`), Science Q51–75 (`src_c`), General Awareness Q76–100 (`src_d`). Never a full mock cut into sections.
- `python3 kit/plan.py show sNN` gives the chapters and level of the four tests.
- `build_mock.py sNN` writes four tests, each renumbered 1–25, each with its own docx when it has figures:
  `rrb-group-d-2027-sec-maths-mock-NN-…`, `…-sec-reasoning-mock-NN-…`, `…-sec-science-mock-NN-…`, `…-sec-gk-mock-NN-…`
- Upload all of them together in the same uploader: it reads the subject and the test number from the file name. Stored ids: `rrb-group-d_sec_mockN_en` / `_hi` with N = test number for Maths, +25 Reasoning, +50 Science, +75 General Awareness. 25 questions, 23 minutes, +1 / −1/3, Test 1 free.

## Names

- Full mock files: `rrb-group-d-2027-mock-NN-questions-EN.csv` (questions-HI, solutions-EN, solutions-HI, figures.docx); mockId `rrb-group-d_cbt1_mockN_en` / `_hi`, made by the uploader. 100 questions, 90 minutes, +1 / −1/3, Mock 1–3 free.
- Subjects in the CSVs, the same on EN and HI: Mathematics / General Intelligence & Reasoning / General Science / General Awareness & Current Affairs.
- Upload the first mock with "dry run" ticked: the uploader and `test-rrbgd.html` have not had a real upload yet (19 Dec 2026).

## What the dedup compares with

`../upp-mocks/kit/index/bank.jsonl.gz` (repo): UP Police and UP SI papers, SSC MTS 2025, SSC GD mocks 1–60, chapter tests, SSC CGL papers in `pyq/`, RRB NTPC paper PDFs.
`index/bank-groupd.jsonl.gz` (repo; rebuild with `python3 kit/dedup.py index` after more shifts are converted): the RRB Group D papers in `groupd2025` and `groupd2024`.
`index/mocks.jsonl` and `index/others.jsonl` (private).
Not covered, because they exist only in Firebase: SSC CGL / CHSL / MTS / NTPC mocks and the SSC GD 2026 papers.

## Other scripts

- `python3 kit/register.py` – rewrites `REGISTER.md` from the converted shifts; run it when more shifts are done.
- `python3 kit/plan.py` – made `plan.json` and `PLAN.md`. Frozen once Mock 1 is built.
