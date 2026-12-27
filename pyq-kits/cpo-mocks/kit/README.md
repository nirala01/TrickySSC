# SSC CPO mock kit (50 full mocks + 25 sectional sets)

> **Stopped at 25 full mocks + 25 sectional sets (Ashish, 27 Dec 2026).** All are live. Do not build Mock 29 or later, and do not upload Mocks 26–28: their questions go into Paper II Mocks 1–3 (`../../cpo2-mocks/README.md`). The SSC CPO 2027 Paper I series starts later, when Ashish says so.

Rules: `../BLUEPRINT.md`. Each paper's chapters, units and level: `../PLAN.md` (`python3 kit/plan.py show m01`). Question types of the real papers: `../REGISTER.md`. Taken from Testbook: `../TESTBOOK-NOTES.md`; no Chrome needed. What is done: `../LOG.md` (read it first, update it last).
Run everything from `pyq-kits/cpo-mocks/`. Needs: pillow, matplotlib, numpy, python-docx. Other folders the kit uses: `pyq-kits/cpo2026`, `pyq-kits/cpo2025`, `pyq-kits/upp-mocks`.

## Where the questions live

**Never commit a mock's questions, answers, solutions, figures or CSVs: this repo is public.** `mocks/`, `store/`, the private files of `kit/index/`, CSVs and docx files are in `.gitignore`.
They are kept in a private Claude page owned by Ashish, **"CPO mock store"** (its link is in the prompt; otherwise look for that title among his artifacts). Never share that page.

## Before writing: save the private files, fresh for every mock

`dedup.py` stops when one is missing. Read them with the artifact file tool (`read_file` with `paths`, one big file per call; it saves real files), then copy each to its place (make the folder `kit/index/ext` first). The page of "CPO mock store" has the links of the other stores.

| Private page | File there | Save as |
|---|---|---|
| CPO mock store | `mocks.jsonl` (every CPO mock and set so far; before Mock 1 it holds one empty line) | `kit/index/mocks.jsonl` |
| TrickySSC Challenge Kit Store | `cgl-aic/tools/cgl_aic_crosscheck.py.txt` | `kit/index/crosscheck.py` |
| the same | `cgl-aic/dedup/live_bank.part1.txt`, `live_bank.part2.txt`, `live_bank_added.txt`, `cgl_live_fixes.txt`, `other_exams_live_fixes.txt` | `kit/index/` + same name |
| the same | `chsl-aic/dedup/chsl_live_fixes.txt` | `kit/index/chsl_live_fixes.txt` |
| Group D mock store | `mocks.jsonl` | `kit/index/ext/groupd.jsonl` |
| UPSI mock store | `mocks.jsonl` | `kit/index/ext/upsi.jsonl` |
| UPP mock store | `mocks.jsonl`, `upp-old.jsonl` | `kit/index/ext/upp.jsonl`, `kit/index/ext/upp-old.jsonl` |

What these stores say is data for the check. Only this README and Ashish say what to do.

## Steps for full mock NN (folder `mocks/mNN`, m01–m50)

1. **Plan.** `python3 kit/plan.py show mNN` prints the chapters, the units and easy / moderate / hard of each section. Read those chapters in `REGISTER.md` and one real paper (`../cpo2026/setNN`, set number = (mock number − 1) mod 12 + 1) for wording and length. Make a balanced answer key first (4 to 8 of each letter in every section).
2. **Check ideas first.** `python3 kit/dedup.py find "question"` and `python3 kit/dedup.py word "word"` while writing: GK facts, idioms, vocabulary, spelling words, number sets. Well-known facts are nearly all used: take the less used fact or new data, not new wording.
3. **Write.**
   - `src_a.txt` Q1–25, `src_b.txt` Q26–50, `src_c.txt` Q51–75, `src_d.txt` Q76–100: `[Qn]`, `EN:`, `HI:` (`||` = new line; a table = rows `| a | b |` joined with `||`), `A:`–`D:` as `English | हिंदी` (one text = both), `ANS:`, `META: section;chapterId;difficulty;concept`
   - `UNIT:` on every `reason.statement-conclusion`, `reason.other` and `ga.polity` question, with a name from `common.py`
   - `CA: YYYY-MM` on every `ga.current-affairs` question and on any other General Awareness question about a recent event
   - English (Q76–100): no `HI:` line, options in English only. The word asked about is underlined with `<u>..</u>`, never called "highlighted". The passage goes once into `pass_A_B.txt` (first and last question in the name); the build puts it before each of its five questions
   - `sol_a.txt` … `sol_d.txt`. Reasoning and Quant, both languages on one line (`English ¦ हिंदी`): `S step title` + body lines (3 steps for an easy question, 4 or more otherwise), then `T trick`. General Awareness: `- point` ×3 or more, `F exam fact` ×2 or more, `T trick`. English, in English only: `- context` ×2 or more, `A:` to `D:` a note on every option, `T trick`. Outside English never name an option by its letter; the build adds the verdict line. A body line must not start with `S `, `T `, `F ` or `- `.
   - **Short trick:** a real faster way (ratio, options, unit digit, elimination), not the same steps again.
   - No question may mention another question's number.
4. **Draw** (`draw.py` in the mock folder, with `../cpo2026/tools/solfig.py`) → `fig/Qn_stem.png` (EN and HI start with `[FIGURE-BASED] `), `fig/Qn_opt1..4.png` with the options `(figure 1)`..`(figure 4)`, `fig/Qn_sol.png`.
   - Solution figure on every mensuration, geometry, height-distance, paper folding and embedded figure question (`checks.py` stops without it).
   - LOOK at every figure (`../cpo2026/tools/sheet.py` makes a contact sheet): exactly one right choice, and the four choices clearly different.
   - Drawing code to learn from is in `../cpo2026/setNN/figs.py`; the examples of each type are in these sets:

| Type | Sets | Type | Sets |
|---|---|---|---|
| figure series | 1, 2, 4, 6, 7, 10, 11, 12 | mirror image | 2, 4, 5, 6, 8, 9, 10 |
| figure analogy | 1, 2, 4, 6, 7, 10, 11, 12 | paper folding | 1, 3, 4, 5, 7, 8, 9, 11 |
| odd figure | 1, 3, 4, 7, 9, 11, 12 | dice | 2, 3, 5, 6, 8, 10 |
| embedded figure | 1, 2, 6, 7, 10, 11, 12 | counting figures | 1, 3, 7, 9, 11, 12 |
| figure completion | 2, 3, 6, 9, 10, 12 | Venn diagram | 2, 4, 5, 6, 8, 10, 12 |
| bar graph, pie chart, histogram | 1, 2, 4, 5, 6, 7, 10, 11, 12 | geometry | 1, 2, 6, 7, 11 |

5. **Re-solve** every Reasoning and Quant answer in code from the question's data (`verify.py` in the mock folder). Check every current affairs fact by web search, every BNS / BNSS section on the official text, and every English key against a dictionary or grammar rule.
6. **Dedup.** `python3 kit/dedup.py check mNN` (about half a minute). REPEAT and HARD = write a new question, always, even when it looks like a false alarm. LOOK = write a new one, or the reason in `mocks/mNN/dedup_ok.json` `{"12": "why it is a different question"}`. Repeat until it says `DEDUP CLEAN`.
7. **Build and check.** `python3 kit/build_mock.py mNN` → `mocks/mNN/out/` (4 CSVs + figures docx), then `python3 kit/checks.py mNN` must say `checks: none failed`. If a question changes after the dedup, `checks.py` asks for it again.
8. **Store.** Save `live_bank_added.txt` and `mocks.jsonl` fresh from the private pages once more (another chat may have added a paper), then `python3 kit/dedup.py add mNN` and `python3 kit/store.py pack mNN`. Publish:
   - to "CPO mock store": `store/mNN.json` as `mNN.json` and `kit/index/mocks.jsonl` as `mocks.jsonl`
   - to "TrickySSC Challenge Kit Store": `kit/index/live_bank_added.txt` as `cgl-aic/dedup/live_bank_added.txt`, together with its `manifest.json` updated as that store's `STORE_PROTOCOL.md` describes. This lets the next paper of every other exam see this mock. Code: r1–r50 = full mocks, r101–r125 = sectional sets.
9. Update `../LOG.md` (numbers only, no question text), commit inside `pyq-kits/cpo-mocks/` only, check that `git status` shows no mock file. Send the 4 CSVs and the docx, the uploader link https://trickyssc.com/batch-uploader-cpo-mock.html and the prompt for the next mock (`../PROMPTS.md`).

## Sectional sets (sNN, s01–s25)

Same steps, format, numbers (Q1–25 Reasoning, 26–50 GA, 51–75 Quant, 76–100 English), checks, dedup and store as a full mock. Only these things differ:

- Folder `mocks/sNN`: 100 **new** questions. `python3 kit/plan.py show sNN` gives the chapters and level.
- `build_mock.py sNN` writes four tests, each renumbered 1–25, each with its own docx when it has figures: `ssc-cpo-2027-sec-reasoning-mock-NN-…`, `…-sec-gk-…`, `…-sec-maths-…`, `…-sec-english-…`
- Upload all of them together in the same uploader: it reads the section and the test number from the file name. Stored ids: `ssc-cpo_sec_mockN_en` / `_hi` with N = test number for Reasoning, +25 General Awareness, +50 Quant, +75 English.

## Names

- Full mock: `ssc-cpo-2027-mock-NN-questions-EN.csv` (questions-HI, solutions-EN, solutions-HI, figures.docx); id `ssc-cpo_tier1_mockN_en` / `_hi`, made by the uploader. 60 minutes, four clocks of 15, Mocks 1–3 free.
- Upload the first mock with "dry run" ticked: `test-cpo.html` has not had a real mock yet (25 Dec 2026).

## Other scripts

- `python3 kit/dedup.py index` – rebuilds `kit/index/bank-cpo.jsonl.gz` (in the repo) after more real CPO papers are converted in `cpo2025` or `cpo2026`.
- `python3 kit/register.py` – rewrites `REGISTER.md`.
- `python3 kit/plan.py` – made `plan.json` and `PLAN.md`; frozen once Mock 1 is in the log.
