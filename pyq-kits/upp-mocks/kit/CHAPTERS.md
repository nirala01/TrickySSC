# Chapter-wise tests (UP Police Constable and SI, shared, free)

One chapter of `SECS` in `pyq-kits/up-notes/web/build_web.py` = one set of tests. Rules: Ashish's chapter prompt and `../../upsi-mocks/BLUEPRINT.md` section 7.
Constable and shared chapters are built here; SI-only chapters (Constitution, BNS and BNSS, Special Acts) in `pyq-kits/upsi-mocks/`.
Questions, answers, solutions, figures and CSVs never go into this public repo: `chapters/` is in `.gitignore`; sources go to the private page "UPP mock store" as `ch-KEY.json`.

## Folder `chapters/KEY/` (KEY = notes file name without `up-police-` and `-notes`)

- `src_a.txt`, `src_b.txt`, ...: questions numbered **1 to 25 × tests**, in order (Test 1 = Q1-25, Test 2 = Q26-50, ...). Same format as the mocks: `[Qn]`, `EN:`, `HI:` (General Hindi: `H:` only), `A:`-`D:` as `English | हिंदी` (a number or a name that is the same in both: one value), `ANS:`. A figure question starts with `[FIGURE-BASED] `.
- `meta.py`:
  - `CHAPTER` – the chapterId written to every row (reasoning: `reason.*`; any other chapter: `upch.KEY`)
  - `SUBJECT` – uploader subject key: `reasoning`, `gk`, `hindi` (`quant`, `english` for the others)
  - `TESTS` – number of tests: 6, or 4 if the chapter is narrow or has under 20 real questions (Ashish, 23 Dec 2026; the first 6 chapters used the older count)
  - `M = {n: (S, bank chapterId, 'easy'|'moderate'|'hard', concept)}` – S = G (GK), H (Hindi), N (maths), R (reasoning)
  - `SRC = {n: 'where the fact was checked'}` – GK, UP GK and law questions only (a web page, or `notes` for a fact only from the notes sheet)
  - `NOTES_GAP = {n: 'fact missing from the notes'}`
- `sol_en_*.py`, `sol_hi_*.py`: `S = {n: dict(raw=..., trick=...)}`. `raw` lines: `Step k: ...` (reasoning, at least 4 steps) or `-> ...` points (GK, at least 4) and `## Exam Facts` / `## अतिरिक्त तथ्य` with 1-2 points. Every solution names the nearest wrong option in one line (`Nearest wrong option:` / `निकटतम गलत विकल्प:`). `trick` = a short real trick.
- **General Hindi** has one file `hindi_sol.py` in place of `sol_en_*` and `sol_hi_*` (Hindi on both papers): `H[n] = (points, {option text: note}, 'याद रखें: ...', nearest wrong option)`. `points` = two `-> ` lines; one of them names the grammar rule (the word `नियम` must be there). Every option has a note; the correct one starts with `सही — `. Notes gap in Hindi = a rule or affix missing from the notes, not a new example word.
- `fig/Qn_stem.png` (and `Qn_sol.png` for a solution figure), drawn by `draw.py`; look at every figure.
- `dedup_ok.json` – reasons for kept LOOK hits (inside the chapter, the key is `"a/b"`).

## Level

Inside a chapter the tests rise slowly. The first 60% of the tests at paper level (25 questions: 18 easy / 6 moderate / 1 hard), the rest a little harder (6 tests: Test 5 = 15/8/2, Test 6 = 14/9/2; 4 tests: Test 4 = 15/8/2; 10 tests: Tests 7-8 = 15/8/2, Tests 9-10 = 14/9/2). Answer letters 6/6/6/7 in each test, never the same letter four times in a row.

## Steps for chapter KEY

1. Plan (tests, level, sub-topic split counted from the PYQs of the chapter's ids). New chapterId into `kit/valid_chapters.txt`.
2. Write (Pass 1). While writing, `python3 kit/dedup.py find "fact"`.
3. `python3 kit/dedup.py check ch-KEY` (needs `kit/index/mocks.jsonl` and `kit/index/si-mocks.jsonl` from the two private stores; run `python3 kit/dedup.py index` after a pull). REPEAT = replace. LOOK = replace or a written reason. Also compare with the `mocks.jsonl` of the private Group D and Station Master stores (and SM `sm-live.jsonl`): append them, with an id prefix, to a copy of `kit/index/si-mocks.jsonl` for one check, then put the original back. Fetch `mocks.jsonl` again just before `add`: mock chats add to the store while a chapter is built. Then `python3 kit/revcheck.py KEY` for facts asked the other way round (put the extra stores in `kit/index/ext/`, which `dedup.py` also reads), and read every pair by eye.
4. `python3 kit/build_chapter.py KEY` → `chapters/KEY/out/`: per test `up-police-KEY-test-NN-EN.csv`, `-HI.csv` (and `-figures.docx`), the columns of `batch-uploader-chapter.html`.
5. `python3 kit/chapter_checks.py KEY` must say `checks: none failed`.
6. Pass 2 (a separate solve from question and options only, compared with the key), quality gate A-F of the prompt. Any change: repeat 3-5.
7. `python3 kit/dedup.py add ch-KEY`; `python3 kit/store.py pack ch-KEY`; add `store/ch-KEY.json` and the new `mocks.jsonl` to the private page.
8. `../LOG.md` and `../CORRECTIONS.md` (numbers and ids only). Commit inside this folder only.
