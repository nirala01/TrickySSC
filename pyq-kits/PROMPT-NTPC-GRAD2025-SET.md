# RRB NTPC GRADUATE 2025 PYQ — convert one shift of the answer-key book (TrickySSC)

Source: the ONE 791-page book `RRB-NTPC-GR-CBT1-EN-Official-Answer-Key.pdf` (Blackbook / rank.qmaths compilation of the official RRB response sheets, CEN 05/2024 Graduate Level CBT-1, 47 shifts held 5–24 June 2025, English). **No attachment needed** — each set's pages are already in the repo as `pyq-kits/ntpc-grad2025-src/grad2025-setNN.pdf`. 17 shifts of this book are already live; this kit is the 20 more Ashish chose (every exam day covered, all three 24 June shifts). Each chat converts ONE shift = "Set N" from the table below. The kit (this file, the scripts, the chapter list and a worked UG example for file shapes) is `pyq-kits/NTPC-GRAD2025-PYQ-KIT.zip` in the repo.

Do the whole set end to end without stopping to ask. Deliver one zip; then end with the ready-to-copy prompt for the next set (Set N+1). After Set 20 there is no next set.

## 0. Setup
```
mkdir -p /home/claude && cd /home/claude
curl -sLO https://raw.githubusercontent.com/nirala01/TrickySSC/main/pyq-kits/NTPC-GRAD2025-PYQ-KIT.zip
unzip -o NTPC-GRAD2025-PYQ-KIT.zip                     # gives tools/ p5/ ref-ug-set01/ and this file
# if curl is blocked: git clone --depth 1 https://github.com/nirala01/TrickySSC repo && unzip -o repo/pyq-kits/NTPC-GRAD2025-PYQ-KIT.zip
pip install --break-system-packages -q pymupdf python-docx pillow
mkdir -p w/sN out
curl -sLo w/sN/src.pdf https://raw.githubusercontent.com/nirala01/TrickySSC/main/pyq-kits/ntpc-grad2025-src/grad2025-setNN.pdf   # NN = two-digit set number
# if curl is blocked: take it from the git clone, repo/pyq-kits/ntpc-grad2025-src/grad2025-setNN.pdf
```
The per-set PDFs are the book pages FIRST–LAST of the table, already cut. Do NOT ask the user to attach the book. Only if the book itself happens to be attached, you may cut it instead:
`python3 -I -c "import fitz,sys; d=fitz.open(sys.argv[1]); o=fitz.open(); o.insert_pdf(d,from_page=int(sys.argv[2])-1,to_page=int(sys.argv[3])-1); o.save(sys.argv[4])" <book.pdf> FIRST LAST w/sN/src.pdf`

## 1. The paper (official RRB response-sheet layout) — DIFFERENT FROM UG
- Header: Test Date DD/06/2025, Test Time, Subject "RRB NTPC Graduate Level I". **ONE section** ("Section : RRB NTPC Graduate Level I"), Q.1–Q.100, with General Awareness, Maths and Reasoning **mixed in random order**. Keep the paper order (Q1–Q100 as printed); do NOT reorder by subject.
- The subject is decided by YOU through the chapter id: `build_txt_grad.py` sets SUBJECT from the family of `CH[n]` — `ga.*` → General Awareness, `quant.*` → Mathematics, `reason.*` → General Intelligence and Reasoning. The paper is always GA 40 / Maths 30 / Reasoning 30, and the builder fails if your tags don't give exactly that. Computer, science, polity, history, current affairs, static GK = GA. Number/letter series, coding, analogies, seating, syllogism, mathematical operations (symbol swaps), dice, Venn = Reasoning. Arithmetic, algebra, geometry, mensuration, trigonometry, statistics (mean/median/mode) = Maths. If the count is off by one, re-check borderline items (e.g. a digit-operation puzzle is Reasoning; a pure "find the value" is Maths).
- Key = the option printed in green (`#40c64b`, tick icon); the extractor must find exactly one green in each of the 100 questions (`bad []`). Tested on all 20 sets: 100 questions, one green each, header date/time correct.
- Options are `1.`–`4.` → A–D. Maths in images (fractions, roots, surds, trig) shows as an empty stem/option with an image: render the page (`pdftoppm -r 100 -f P -l P -png w/sN/src.pdf w/sN/pg`), read it, and retype as KaTeX in `TEXT` / `OPTS` of `edits.py`. Superscripts are flattened in the text layer (`cm2`, `2x2 + Kx`, `16th`) — retype those (KaTeX powers; ordinals as 16th).
- Raw `<` / `>` (symbol series, inequalities) must not stay: `›` / `‹` in symbol series, words or ≤ ≥ elsewhere; note it in FLAGS.
- A question that needs a picture (Venn, figure series, mirror image, chart) gets `TEXT` starting `[FIGURE-BASED] ` and `FIGURES = {qNum: "qNN"}`; `build_figs_grad.py` crops its stem image into the figures docx.

## 2. Names (from the table)
- `META = dict(K=N, EXAM="rrb-ntpc", YEAR="2025", DATE="DD/06/2025", TIME="…", SHIFT=s, PAPER="RRB NTPC Graduate CBT-1 2025 Jun DD Shift s", PREFIX="<prefix from the table>")` — e.g. Set 1 → `rrb-ntpc-2025-05-jun-shift-1`. EXAM is `rrb-ntpc` (Graduate), NOT `rrb-ntpc-ug`; the prefix must NOT contain `ug`. This matches the 17 June-2025 Graduate PYQs already live (paper ids `rrb-ntpc_2025_tier1_shift-s_2025-06-DD_en`).
- Shift: 9:00 AM = 1, 12:45 PM = 2, 4:30 PM = 3.
- Zip folder `Set-NN_<PREFIX>` (NN two digits); zip `Set-NN_<PREFIX>.zip`.

## 3. Steps
1. `python3 -W ignore tools/grad_extract.py w/sN/src.pdf` → header must show the table's date and time, `100`, `bad []`.
2. `python3 -W ignore tools/dump.py N` and **solve every Maths and Reasoning question yourself**. Check doubtful GA / current-affairs keys with web search.
3. Write `w/sN/edits.py` (shape of `ref-ug-set01/edits.py`): META, CONCEPT (all 100), CH (chapterId, all 100; only ids in `p5/chapter_ids.txt`; the family decides the subject — see §1; at most 3 `.other`), TEXT and OPTS overrides, FIGURES, FLAGS.
   - `[BR]` for real line breaks (series lines, statements/conclusions, "(Left) … (Right)" strings, notes, conditions, triads). `||` + `[BR]` table rows when the paper has a table (e.g. the coding table "Number/symbol | 2 | @ | …").
   - KaTeX-wrap any `a : b` ratio/analogy (no space before a bare colon outside `\( \)`; analogies like `# : VEC :: BNW : %` go inside KaTeX or drop the spaces), and every fraction, power, root, π, θ.
   - `×` not `x` for the code-language operator.
4. `python3 -W ignore tools/build_txt_grad.py N` → `FAILURES: []`, subjects 40/30/30, controls all caught (`controls 15 / 15`, 16 if the paper has `||`).
5. If FIGURES is not empty: `python3 -W ignore tools/build_figs_grad.py N`, then view the PNG to confirm it is whole.
6. Author `w/sN/a1.py … a4.py` (dict `D`, same keys as `ref-ug-set01`), split **by subject, not by number** (the paper is mixed): **a1 = the first 20 GA questions in paper order, a2 = the other 20 GA, a3 = all 30 Maths, a4 = all 30 Reasoning** (each Q in exactly one file).
   - `es` / `hx`: Maths and Reasoning = at least 4 lines `Step n:` / `चरण n:` (checker minimum is 3), every Maths step with KaTeX `\( … \)`; GA = at least 5 lines `-> …` (checker minimum 4) plus `ef` / `hf` lists of 2+ extra exam facts.
   - Add short tricks in `et` / `ht` (one line) and keep difficulty-worthy steps clear, as in the other recent PYQ kits.
   - `hs`: full Hindi stem (same `[BR]` count, `||`, `[FIGURE-BASED]`, KaTeX as EN). `ho`: Hindi option map `{exact EN option: HI}`; leave out options that stay English (letters, numbers, acronyms). HI options keep exactly the same digits.
   - Never write "option A/B…" or "विकल्प A…" in a solution or trick (the verdict line is added automatically). No `Rs`, no `2 x 3` outside KaTeX, no Devanagari inside KaTeX, ₹ outside KaTeX, no `<`/`>`.
   - Official key is never changed. If your derivation disagrees, keep the key, say so plainly in both EN and HI solutions ("the official key marks … ; RRB may revise this key"), and add it to FLAGS. Printing errors: carry verbatim, explain in the solution.
7. `cd p5 && python3 -W error::SyntaxWarning assemble.py N && python3 checks.py N && python3 -W ignore controls.py N` → `FAILURES: 0` and `controls caught X/X`.
8. Replay the uploader's prefix detection (`const MONTHS` + `function metaFromPrefix` from the public repo's batch-uploader.html, run in node) on PREFIX → exam `rrb-ntpc`, year 2025, heldOn 2025-06-DD, the right Shift.
9. Zip `Set-NN_<PREFIX>/` with the four CSVs first, then `<PREFIX>-questions-EN.txt`, and `<PREFIX>-figures.docx` if any. Send the zip.
10. After the zip is sent, delete this set's source PDF from the repo: `git rm pyq-kits/ntpc-grad2025-src/grad2025-setNN.pdf`, commit and push to main (only this deletion, nothing else; same as the UG 2024 sets; get push access with add_repo nirala01/TrickySSC if needed). After Set 20 the folder is gone. If the PDF is already missing (set redone), ask him to attach the book and cut the pages as in §0.

## 4. Report (short)
Set, date, shift, prefix; subjects 40/30/30; key A/B/C/D counts; figure questions; flagged keys and printing errors; checks and controls result. Then:
- Upload: `batch-uploader.html` → drop the four CSVs (+ figures docx, tick "upload figure images" if present). Exam auto-detects as `rrb-ntpc`, tier `tier1`, keep the papers card ticked.
- Then run the GitHub workflow that builds the RRB NTPC (Graduate) PYQ page (or wait for the weekly run).

## 5. Next-set prompt to print at the end
```
Convert RRB NTPC Graduate 2025 PYQ Set <N+1>. No attachment needed — the set's PDF is in the repo. First download the kit: curl -sLO https://raw.githubusercontent.com/nirala01/TrickySSC/main/pyq-kits/NTPC-GRAD2025-PYQ-KIT.zip, unzip it in /home/claude, then follow PROMPT-NTPC-GRAD2025-SET.md in it end to end without asking, deliver the Set-<N+1> zip, and end with this same prompt for Set <N+2>.
```

## 6. Set table (20 shifts)
| Set | Date | Shift | Time | Book pages | Prefix |
|---|---|---|---|---|---|
| 1 | 05/06/2025 | 1 | 9:00 AM - 10:30 AM | 4–20 | rrb-ntpc-2025-05-jun-shift-1 |
| 2 | 05/06/2025 | 2 | 12:45 PM - 2:15 PM | 21–37 | rrb-ntpc-2025-05-jun-shift-2 |
| 3 | 06/06/2025 | 1 | 9:00 AM - 10:30 AM | 56–72 | rrb-ntpc-2025-06-jun-shift-1 |
| 4 | 06/06/2025 | 3 | 4:30 PM - 6:00 PM | 89–104 | rrb-ntpc-2025-06-jun-shift-3 |
| 5 | 09/06/2025 | 1 | 9:00 AM - 10:30 AM | 105–120 | rrb-ntpc-2025-09-jun-shift-1 |
| 6 | 10/06/2025 | 2 | 12:45 PM - 2:15 PM | 171–187 | rrb-ntpc-2025-10-jun-shift-2 |
| 7 | 11/06/2025 | 1 | 9:00 AM - 10:30 AM | 205–221 | rrb-ntpc-2025-11-jun-shift-1 |
| 8 | 12/06/2025 | 2 | 12:45 PM - 2:15 PM | 273–289 | rrb-ntpc-2025-12-jun-shift-2 |
| 9 | 13/06/2025 | 2 | 12:45 PM - 2:15 PM | 323–338 | rrb-ntpc-2025-13-jun-shift-2 |
| 10 | 14/06/2025 | 1 | 9:00 AM - 10:30 AM | 355–370 | rrb-ntpc-2025-14-jun-shift-1 |
| 11 | 16/06/2025 | 1 | 9:00 AM - 10:30 AM | 387–402 | rrb-ntpc-2025-16-jun-shift-1 |
| 12 | 17/06/2025 | 2 | 12:45 PM - 2:15 PM | 454–470 | rrb-ntpc-2025-17-jun-shift-2 |
| 13 | 18/06/2025 | 1 | 9:00 AM - 10:30 AM | 487–503 | rrb-ntpc-2025-18-jun-shift-1 |
| 14 | 19/06/2025 | 1 | 9:00 AM - 10:30 AM | 537–553 | rrb-ntpc-2025-19-jun-shift-1 |
| 15 | 20/06/2025 | 2 | 12:45 PM - 2:15 PM | 604–620 | rrb-ntpc-2025-20-jun-shift-2 |
| 16 | 21/06/2025 | 1 | 9:00 AM - 10:30 AM | 638–654 | rrb-ntpc-2025-21-jun-shift-1 |
| 17 | 23/06/2025 | 1 | 9:00 AM - 10:30 AM | 688–705 | rrb-ntpc-2025-23-jun-shift-1 |
| 18 | 24/06/2025 | 1 | 9:00 AM - 10:30 AM | 740–757 | rrb-ntpc-2025-24-jun-shift-1 |
| 19 | 24/06/2025 | 2 | 12:45 PM - 2:15 PM | 758–774 | rrb-ntpc-2025-24-jun-shift-2 |
| 20 | 24/06/2025 | 3 | 4:30 PM - 6:00 PM | 775–791 | rrb-ntpc-2025-24-jun-shift-3 |

Already live (not in this kit): 05 S3, 06 S2, 09 S3, 10 S1, 11 S2, 12 S1, 12 S3, 13 S1, 14 S2, 16 S3, 17 S1, 18 S2, 18 S3, 19 S3, 20 S1, 21 S2, 23 S3. Left out by choice (10): 09 S2, 10 S3, 11 S3, 13 S3, 16 S2, 17 S3, 19 S2, 20 S3, 21 S3, 23 S2.

## 7. Kit notes
- `tools/grad_extract.py` = the UG 2024 response-sheet extractor with the single mixed section accepted (subject '?' until edits.CH sets it). Tested on all 20 sets.
- `tools/build_txt_grad.py` = UG builder + subject from CH family + a 40/30/30 check + a "subject count" control; the "wrong exam" control now flips rrb-ntpc → rrb-ntpc-ug.
- `p5/` (assemble, checks, controls, chapter list) is unchanged from the UG 2024 kit — every rule keys on the subject, never on the question number.
- `ref-ug-set01/` is the finished UG Set 1, for the SHAPE of edits.py and a1–a4 only (its subjects are positional; yours are not).
