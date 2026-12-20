# RRB Station Master Topper mock kit (Mock 101–125)

Rules: `../BLUEPRINT.md`. What is done: `../LOG.md` (read it first, update it last).
Run everything from `pyq-kits/sm-topper-mocks/`. Needs: pillow, numpy, scipy, python-docx, playwright + google-chrome (figures). The dedup engine is the UP Police kit's (`../upp-mocks/kit/dedup.py`).

## Where the questions live

**Never commit a mock's questions, answers, solutions, figures or CSVs: this repo is public.** `mocks/`, `store/`, `kit/index/*.jsonl`, CSVs and docx files are in `.gitignore`.
They are kept in a private Claude page owned by Ashish, **"SM Topper mock store"** (made in the Mock 101 chat; link in the next-mock prompt). Never share that page.

- `mocks.jsonl` – every finished Topper mock, for the dedup → save as `kit/index/mocks.jsonl`
- `sm-live.jsonl` – the 100 live mocks and the Section Controller PYQs → save as `kit/index/sm-live.jsonl`
- `mNNN.json` – sources of mock NNN → `python3 kit/store.py unpack mNNN.json`

### The live mocks (once, in the Mock 101 chat)

The 100 live mocks exist only in Firestore, which this workspace cannot reach. In Ashish's signed-in Chrome, on `https://trickyssc.com/batch-uploader-sm-mock.html`, read the `questions` collection by `mockId` (`rrb-sm_cbt1_mock1_en` … `mock100_en`, 10 mocks at a time) with fields mockId, qNum, text, options, correct, chapter; do the same for the Section Controller PYQ papers. Save the rows as a JSON list and run `python3 kit/dedup.py live FILE.json`. Then put `kit/index/sm-live.jsonl` in the private page. `dedup.py` stops if this file is missing.
In the same read, look at one live mock's reading-comprehension and DI-set rows and make `build_mock.py` write passages and "Refer to the figure of Q.n" the same way (it writes `passage[BR][BR]question` now), and check the chapter names the live mocks use against `kit/valid_chapters.txt`.

## Steps for mock NNN (folder `mocks/mNNN`)

1. **Plan.** Topics from the blueprint tables; DI set 5 rotates (scatter, curve, Venn). Read one Section Controller shift for style. Make a balanced answer key first (about 25 each).
2. **Check ideas first.** `python3 kit/dedup.py find "question"` and `python3 kit/dedup.py word "word"` while writing.
3. **Write.**
   - `src_a.txt` Q1–60, `src_b.txt` Q61–80, `src_c.txt` Q81–100: `[Qn]`, `EN:`, `HI:`, `A:`–`D:` as `English | हिंदी`, `ANS:`, `META: subject;chapterId;difficulty;concept`
   - subject letter: `S` Q1–8, `M` Q9–30, `D` Q31–60, `L` Q61–65, `E` Q66–80 (English only, no `HI:`), `R` Q81–100
   - passage or caselet: `text || question` on its first question, `@SET question` on the others
   - DI figure sets Q31, 36, 41, 46, 51: `[FIGURE-BASED]` on the first question, `FIG: 31` on the other four (the build adds "Refer to the figure of Q.31")
   - `sol_a.txt` … `sol_c.txt`, both languages on one line (`English ¦ हिंदी`): maths, DI, reasoning at least 4 steps `S `, body lines, `T` trick; science 4 points `- ` + formula `F ` + `T`; reading comprehension `- ` the proving line, `- ` the reason, `T`
   - `draw.py` with `kit/figlib.py` → `fig/Qn_stem.png`, `Qn_opt1..4.png`, `Qn_sol.png`. Look at every figure.
   - **Solution figure** on every mensuration, geometry, trigonometry, chart (Q31–55) and ranking or arrangement question (`checks.py` stops without it).
4. **Re-solve** every maths, DI and reasoning answer in code from the question's data (`verify.py`).
5. **Dedup.** `python3 kit/dedup.py check mNNN`. REPEAT = replace, always. LOOK = replace, or write the reason in `mocks/mNNN/dedup_ok.json`. Then `python3 kit/dedup.py add mNNN`.
6. **Build.** `python3 kit/build_mock.py mNNN` → `mocks/mNNN/out/`: 4 CSVs + figures docx.
7. **Check.** `python3 kit/checks.py mNNN` must say `checks: none failed`. If a question changes after this, repeat 4–7.
8. **Store.** `python3 kit/store.py pack mNNN`, then add `store/mNNN.json` and `kit/index/mocks.jsonl` to the private page.
9. Update `../LOG.md` (numbers only, no question text), check `git status` shows no mock file, send the 4 CSVs and the docx, the uploader link (https://trickyssc.com/batch-uploader-sm-mock.html) and the prompt for the next mock.

## Level of every mock (the same for all 25)

Easy 9, moderate 52, hard 39.

| Part | Easy | Moderate | Hard |
|---|---|---|---|
| Science + Maths (Q1–30) | 3 | 15 | 12 |
| DI (Q31–60) | 2 | 16 | 12 |
| Logical Capability (Q61–80) | 2 | 11 | 7 |
| Mental Reasoning (Q81–100) | 2 | 10 | 8 |

A part may differ by one; the totals may not. Full mock only: no sectional cards.

## Names

- Files: `rrb-station-master-2026-mock-NNN-questions-EN.csv` (questions-HI, solutions-EN, solutions-HI, figures.docx)
- mockId: `rrb-sm_cbt1_mockN_en` / `_hi`, made by the uploader from the mock number
