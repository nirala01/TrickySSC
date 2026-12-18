# UP Police Constable mock kit

Rules: `../BLUEPRINT.md`. What is done: `../LOG.md` (read it first, update it last).
Run everything from `pyq-kits/upp-mocks/`. Needs: pillow, matplotlib, numpy, scipy, python-docx (and pdftotext only for `dedup.py index`).

## Steps for mock NN (folder `mocks/mNN`)

1. **Plan.** Template = T((NN − 1) mod 6 + 1), level from the table below. Pick topic counts inside the blueprint ranges.
2. **Check ideas first.** `python3 kit/dedup.py find "fact or question" "another"` shows the nearest questions already used. Do this for GK facts, Hindi words and reasoning source words before writing.
3. **Write** (same format as `pyq-kits/upp2026/sN`):
   - `src_a.txt`, `src_b.txt`, `src_c.txt` – `[Qn]`, `EN:`/`HI:` (General Hindi: `H:` only), `A:`–`D:` as `English | हिंदी`, `ANS:`
   - `meta.py` – subject, chapterId, level, concept; plus `MOCK, TEMPLATE, BAND, UP_GK, CYBER_GST, CA_SCITECH, CA_DEFENCE, VIRAM` (sets of question numbers)
   - `sol_en_*.py`, `sol_hi_*.py` – maths/reasoning at least 4 steps; GK 5 points + `## Exam Facts` (`## अतिरिक्त तथ्य`) + 2 points
   - `hindi_sol.py` – 2 points, one note per option, `याद रखें: …`
   - `draw.py` → `fig/Qn_stem.png`, `fig/Qn_opt1..4.png` (about 22 images). Look at every figure.
4. **Re-solve** every maths and reasoning answer in Python, separately from the solution text. Check current affairs by web search.
5. **Dedup.** `python3 kit/dedup.py check mNN`. REPEAT = replace the question, always. LOOK = replace it, or write why it is a different question in `mocks/mNN/dedup_ok.json`. Then `python3 kit/dedup.py add mNN`.
6. **Build.** `python3 kit/build_mock.py mNN` → `mocks/mNN/out/`: 4 CSVs + figures docx (not committed).
7. **Check.** `python3 kit/checks.py mNN` must say `checks: none failed`. If a question changes after this, repeat 5–7 (`add` replaces the old rows).
8. Update `../LOG.md`, commit inside `pyq-kits/upp-mocks/` only, send the CSVs and the docx.

## Level of each mock (easy / moderate / hard)

Band A must average 98 / 46 / 6 and rise from its first mock to its last, so it goes up in three steps:

| Mocks | Easy | Moderate | Hard |
|---|---|---|---|
| 1–8 | 105 | 41 | 4 |
| 9–17 | 98 | 46 | 6 |
| 18–25 | 91 | 51 | 8 |
| 26–35 | 80 | 58 | 12 |
| 36–50 | 70 | 64 | 16 |

## Names

- Files: `up-police-constable-2026-mock-NN-questions-EN.csv` (and questions-HI, solutions-EN, solutions-HI, figures.docx)
- mockId: `up-police-constable_tier1_mockN_en` / `_hi`. This is the id the app builds for this exam (`mockBase` in `flutter_app/lib/data.dart`: no `tierTag` in the catalog → `tier1`).
- Subjects: the four names of the PYQ kit. Marking +2 / 0, 120 minutes, Mock 1–2 free (catalog).
- Do NOT upload these CSVs with `batch-uploader.html`: it only makes previous-year papers, and every mock would get the same paper id and overwrite the last one. A mock uploader for this exam is needed (see LOG.md).

## What the dedup index holds

`index/bank.jsonl.gz` (rebuild with `python3 kit/dedup.py index`): UP Police Constable 2018, 2019, 2024, 2026; UP SI 2021, 2026; SSC MTS 2025; SSC GD mocks 1–60 (the cache keeps the first 160 letters of a question); SSC CGL papers in `pyq/`; solved examples on the chapter pages; RRB NTPC paper PDFs.
`index/mocks.jsonl`: every UP Police mock added so far.
Not in the repo, so not covered: SSC CGL / CHSL / MTS / NTPC / Station Master mocks, the chapter tests and the SSC GD 2026 question text – these exist only in Firebase. The daily current-affairs page quizzes are left out because they are news revision, not tests.
