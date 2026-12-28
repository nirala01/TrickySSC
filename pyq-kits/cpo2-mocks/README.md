# SSC CPO Paper II mock kit (30 full mocks + 30 sectional sets)

Rules: `BLUEPRINT.md`. Chapters, units and level of each paper: `PLAN.md` (`python3 kit/plan.py show p01`). Real English papers: `PYP-NOTES.md`. Types of the other sections: `../cpo-mocks/REGISTER.md`. Testbook: `TESTBOOK-NOTES.md`; no Chrome needed. What is done: `LOG.md` (read it first, update it last).

**The writing format, solution format, drawings and figure sets are those of the Paper I kit: read `../cpo-mocks/kit/README.md` too.** Below is only what differs. Run everything from `pyq-kits/cpo2-mocks/`.

## Where the questions live

**Never commit a mock's questions, answers, solutions, figures or CSVs: this repo is public.** `mocks/`, `store/`, the private index files, CSVs and docx files are in `.gitignore`. They are kept in the same private page as Paper I, **"CPO mock store"**. Never share that page.

## Before writing: save the private files, fresh for every mock

1. All files of the table in `../cpo-mocks/kit/README.md`, into **`../cpo-mocks/kit/index/`** (both kits read them there).
2. `p2-mocks.jsonl` of the CPO mock store into `kit/index/p2-mocks.jsonl`. Before Mock 1 it does not exist: make the file with one empty line.

## Steps for full mock NN (folder `mocks/pNN`, p01–p30)

1. `python3 kit/plan.py show pNN`. Read those chapters in the register, `PYP-NOTES.md`, and one real Paper I set (`../cpo2026/setNN`, number = (mock number − 1) mod 12 + 1) for the wording of the first three sections. Make a balanced key first.
2. `python3 kit/dedup.py find "question"` and `python3 kit/dedup.py word "word"` while writing.
3. Write `src_a.txt` Q1–20, `src_b.txt` Q21–40, `src_c.txt` Q41–60, `src_d.txt` Q61–160 (it may be split: `src_d1.txt`, `src_d2.txt` …), and `sol_*.txt` in the same way.
   - `UNIT:` on `reason.statement-conclusion`, `reason.other`, `ga.polity` and also on `eng.para-jumbles` (`parts of a sentence` or `sentences of a paragraph`).
   - Each passage in its own `pass_A_B.txt`, 5 questions in a row (`pass_61_65.txt`). 5 or 6 a mock. No chapter comes in one long run: spread the types over Q61–160 as the real paper does.
4. Draw, look at every figure, and solve every Reasoning and Quant answer again in code.
5. `python3 kit/dedup.py check pNN` until `DEDUP CLEAN` (the words in `PYP-NOTES.md` are checked by eye).
6. `python3 kit/build_mock.py pNN`, then `python3 kit/checks.py pNN` must say `checks: none failed`.
7. Save `live_bank_added.txt` and `p2-mocks.jsonl` fresh once more, then `python3 kit/dedup.py add pNN` and `python3 kit/store.py pack pNN`. Publish:
   - to "CPO mock store": `store/pNN.json` as `pNN.json`, `kit/index/p2-mocks.jsonl` as `p2-mocks.jsonl`
   - to "TrickySSC Challenge Kit Store": `../cpo-mocks/kit/index/live_bank_added.txt` as `cgl-aic/dedup/live_bank_added.txt` with its `manifest.json`, as in the Paper I kit. Codes: r201–r230 full mocks, r301–r330 sectional sets.
8. Update `LOG.md` (numbers only), commit inside `pyq-kits/cpo2-mocks/` only, look that `git status` shows no private file. Send the 4 CSVs and the docx, the uploader link and the prompt for the next mock (`PROMPTS.md`).

## Mocks 1–3: take the questions of Paper I Mocks 26–28 first (Ashish, 27 Dec 2026)

Paper I stopped at Mock 25. Mocks 26, 27 and 28 were built but never uploaded, so their 300 questions go into Paper II Mocks 1, 2 and 3. `dedup.py` already leaves them out of the repeat check (`MOVED`).

1. Save `m26.json`, `m27.json`, `m28.json` from the CPO mock store and unpack each: `python3 ../cpo-mocks/kit/store.py unpack FILE`; then run its `draw.py`. In Mocks 2 and 3 also read `kit/index/p2-mocks.jsonl`: a question already used in an earlier Paper II mock is gone.
2. Fill the plan row of pNN (`plan.py show pNN`) from the three papers together, by chapter and level. The pool has easy / moderate / hard: Reasoning 42/27/6, General Awareness 39/27/9, Quant 45/21/9, English 39/30/6. The three mocks need 24/27/9, 21/27/12, 24/24/12 and 126/126/48. So: use the moderate and hard ones first, leave the easiest out, and write the missing hard ones new.
3. Share the 75 English questions out, about 25 a mock, each passage with its 5 questions together. The other 75 or so of each mock are new, on `PYP-NOTES.md`.
4. Copy question, solution and figure as they are, renumber (file names of figures and passages too), and never raise the level label of an easy question to fit the row. Check again every current affairs fact that can have changed.
5. Everything else as above: the check must still say `DEDUP CLEAN`. A leftover easy question may go into a sectional set later; the log says which numbers of m26–m28 were used.

## Sectional sets (qNN, q01–q30)

160 **new** questions in folder `mocks/qNN`, same numbers and steps. `build_mock.py` writes four tests, each numbered from 1 (20, 20, 20, 100 questions).

## Names

- `ssc-cpo-2027-paper2-mock-NN-questions-EN.csv` (questions-HI, solutions-EN, solutions-HI, figures.docx)
- `ssc-cpo-2027-paper2-sec-reasoning-mock-NN-…`, `…-sec-gk-…`, `…-sec-maths-…`, `…-sec-english-…`

## Upload

Same uploader as Paper I: https://trickyssc.com/batch-uploader-cpo-mock.html (it knows Paper II by `paper2` in the file name, since 27 Dec 2026). Drop the CSVs and docx files, validate, run. Tick "dry run" for the first mock.

| | Stored id | Clocks | Free |
|---|---|---|---|
| Full mock N | `ssc-cpo_p2_mockN_en` / `_hi` | 20, 20, 20, 60 | 1 and 2 |
| Test N of a section | `ssc-cpo_p2sec_mockM_en` / `_hi`, M = N for Reasoning, N + 30 General Awareness, N + 60 Quant, N + 90 English | 20 (English 60) | Test 1 of each |

After the upload the card opens by itself (full mocks: https://trickyssc.com/ssc-cpo-paper-2-mock-test.html, sectional mocks: https://trickyssc.com/ssc-cpo-paper-2-sectional-mock-test.html); the test runs in `test-cpo.html`.

**App:** `flutter_app/catalog.json` already has both lists (cards `p2` and `p2sec` of `ssc-cpo`). When the first test of a list is uploaded, change that card's tag from COMING SOON to NEW and raise `v`: ask Ashish for his yes to push that file.
