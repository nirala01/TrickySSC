# RRB NTPC UG 2024 PYQ — convert one shift of the answer-key book (TrickySSC)

Source: the ONE 943-page book `RRB-NTPC-UG-2024.pdf` (no attachment needed — each set's pages are already in the repo as `pyq-kits/ntpc-ug2024-src/ug2024-setNN.pdf`) (Blackbook / rank.qmaths compilation of the official RRB response sheets, CEN 06/2024, 57 shifts held 7 Aug – 9 Sep 2025, English). Each chat converts ONE shift = "Set N" from the table below. The kit (this file, the scripts, the chapter list and the finished Set 1 as a worked example) is `pyq-kits/NTPC-UG2024-PYQ-KIT.zip` in the repo.

Do the whole set end to end without stopping to ask. Deliver one zip; then end with the ready-to-copy prompt for the next set (Set N+1). After Set 57 there is no next set.

## 0. Setup
```
mkdir -p /home/claude && cd /home/claude
curl -sLO https://raw.githubusercontent.com/nirala01/TrickySSC/main/pyq-kits/NTPC-UG2024-PYQ-KIT.zip
unzip -o NTPC-UG2024-PYQ-KIT.zip                       # gives tools/ p5/ ref-set01/ and this file
# if curl is blocked: git clone --depth 1 https://github.com/nirala01/TrickySSC repo && unzip -o repo/pyq-kits/NTPC-UG2024-PYQ-KIT.zip
# if the kit zip itself was attached instead, unzip that.
pip install --break-system-packages -q pymupdf python-docx pillow
mkdir -p w/sN out
curl -sLo w/sN/src.pdf https://raw.githubusercontent.com/nirala01/TrickySSC/main/pyq-kits/ntpc-ug2024-src/ug2024-setNN.pdf   # NN = two-digit set number
# if curl is blocked: take it from the git clone, repo/pyq-kits/ntpc-ug2024-src/ug2024-setNN.pdf
```
The per-set PDFs are the book pages FIRST–LAST of the table below, already cut. Do NOT ask the user to attach the book. Only if the book itself happens to be attached, you may cut it instead:
`python3 -I -c "import fitz,sys; d=fitz.open(sys.argv[1]); o=fitz.open(); o.insert_pdf(d,from_page=int(sys.argv[2])-1,to_page=int(sys.argv[3])-1); o.save(sys.argv[4])" <book.pdf> FIRST LAST w/sN/src.pdf`

## 1. The paper (official RRB response-sheet layout)
- Header table: Test Date DD/MM/2025, Test Time, Subject "RRB NTPC Under Graduate CBT I". Sections in order: General Awareness (40), Mathematics (30), General Intelligence and Reasoning (30); `Q.1` restarts in each section. The extractor numbers them 1–100 in paper order (GA 1–40, Maths 41–70, Reasoning 71–100) and takes the subject from the section bar; never re-classify.
- Key = the option printed in green (`#40c64b`, tick icon). The extractor must find exactly one green in each of the 100 questions (`bad []`).
- Options are `1.`–`4.` → A–D. Maths in images (fractions, roots, trig, mixed numbers) shows up as an empty stem/option with an image: render the page (`pdftoppm -r 100 -f P -l P -png w/sN/src.pdf w/sN/pg`), read it, and retype as KaTeX in `TEXT` / `OPTS` of `edits.py`. Superscripts are flattened in the text layer (`623 ÷ 622` = 62³ ÷ 62², `cm2`) — retype those too.
- Raw `<` / `>` symbols (symbol series, inequalities) must not stay: use `›` / `‹` in symbol series, words or ≤ ≥ elsewhere, and note it in FLAGS.
- A question that needs a picture (Venn diagram, figure series, mirror image, chart) gets `TEXT` starting `[FIGURE-BASED] ` and `FIGURES = {qNum: "qNN"}`; `build_figs_ug.py` crops its stem image into the figures docx.

## 2. Names (from the table)
- `META = dict(K=N, EXAM="rrb-ntpc-ug", YEAR="2025", DATE="DD/MM/2025", TIME="…", SHIFT=s, PAPER="RRB NTPC UG CBT-1 2025 Mon DD Shift s", PREFIX="<prefix from the table>")` — e.g. Set 1 → `rrb-ntpc-ug-2025-07-aug-shift-1`. YEAR is the year the exam was held (2025), like the other NTPC PYQs; the prefix MUST contain `ntpc-ug`.
- Shift: 9:00 AM = 1, 12:45 PM = 2, 4:30 PM = 3.
- Zip folder `Set-NN_<PREFIX>` (NN two digits); zip `Set-NN_<PREFIX>.zip`.

## 3. Steps
1. `python3 -W ignore tools/ug_extract.py w/sN/src.pdf` → header must show the table's date and time, `100`, `bad []`.
2. `python3 -W ignore tools/dump.py N` and **solve every Maths and Reasoning question yourself**. Check doubtful GA / current-affairs keys with web search.
3. Write `w/sN/edits.py` (shape of `ref-set01/edits.py`): META, CONCEPT (all 100), CH (chapterId, all 100, family must match the subject: `ga.*`, `quant.*`, `reason.*`, only ids in `p5/chapter_ids.txt`, at most 3 `.other`), TEXT and OPTS overrides, FIGURES, FLAGS.
   - `[BR]` for real line breaks (series lines, statements/conclusions, "(Left) … (Right)" strings, notes, triads). `||` + `[BR]` table rows only if the paper has a table.
   - KaTeX-wrap any `a : b` ratio/analogy (no space before a bare colon outside `\( \)`), and every fraction, power, root, π, θ.
   - `×` not `x` for the code-language operator.
4. `python3 -W ignore tools/build_txt_ug.py N` → `FAILURES: []`, subjects 40/30/30, `controls 14 / 14`.
5. If FIGURES is not empty: `python3 -W ignore tools/build_figs_ug.py N`, then view the PNG to confirm it is whole.
6. Author `w/sN/a1.py … a4.py` (dict `D`, same keys as `ref-set01`): **a1 = Q1–20 GA, a2 = Q21–40 GA, a3 = Q41–70 Maths, a4 = Q71–100 Reasoning** (each Q in exactly one file).
   - `es` / `hx`: Maths and Reasoning = at least 3 lines `Step n:` / `चरण n:`, every Maths step with KaTeX `\( … \)`; GA = at least 4 lines `-> …` plus `ef` / `hf` lists of 2+ extra exam facts.
   - `et` / `ht`: one-line trick. `hs`: full Hindi stem (same `[BR]` count, `||`, `[FIGURE-BASED]`, KaTeX as EN). `ho`: Hindi option map `{exact EN option: HI}`; leave out options that stay English (letters, numbers, acronyms). HI options keep exactly the same digits.
   - Never write "option A/B…" or "विकल्प A…" in a solution or trick (the verdict line is added automatically). No `Rs`, no `2 x 3` outside KaTeX, no Devanagari inside KaTeX, ₹ outside KaTeX, no `<`/`>`.
   - Official key is never changed. If your derivation disagrees, keep the key, say so plainly in both EN and HI solutions ("the official key marks … ; RRB may revise this key"), and add it to FLAGS. Printing errors: carry verbatim, explain in the solution.
7. `cd p5 && python3 -W error::SyntaxWarning assemble.py N && python3 checks.py N && python3 -W ignore controls.py N` → `FAILURES: 0` and `controls caught X/X`.
8. Replay the uploader's prefix detection (`const MONTHS` + `function metaFromPrefix` from the public repo's batch-uploader.html, run in node) on PREFIX → exam `rrb-ntpc-ug`, year 2025, the right heldOn and Shift.
9. Zip `Set-NN_<PREFIX>/` with `<PREFIX>-questions-EN.txt`, the four CSVs, and `<PREFIX>-figures.docx` if any. Send the zip.
10. After the zip is sent, delete this set's source PDF from the repo: `git rm pyq-kits/ntpc-ug2024-src/ug2024-setNN.pdf`, commit and push to main (Ashish gave a standing yes on 2026-12-08 for exactly this deletion and nothing else; get push access with add_repo nirala01/TrickySSC if needed). After Set 57 the folder is gone. If the PDF is already missing (set redone), ask him to attach the book and cut the pages as in section 0.

## 4. Report (short)
Set, date, shift, prefix; subjects 40/30/30; key A/B/C/D counts; figure questions; flagged keys and printing errors; checks and controls result. Then:
- Upload: `batch-uploader.html` → drop the four CSVs (+ figures docx, tick "upload figure images" if present). Exam auto-detects as `rrb-ntpc-ug`, tier `tier1`, keep the papers card ticked.
- Then run the GitHub workflow "Build RRB NTPC UG PYQ page" (or wait for the weekly run).

## 5. Next-set prompt to print at the end
```
Convert RRB NTPC UG 2024 PYQ Set <N+1>. No attachment needed — the set's PDF is in the repo. First download the kit: curl -sLO https://raw.githubusercontent.com/nirala01/TrickySSC/main/pyq-kits/NTPC-UG2024-PYQ-KIT.zip, unzip it in /home/claude, then follow PROMPT-NTPC-UG2024-SET.md in it end to end without asking, deliver the Set-<N+1> zip, and end with this same prompt for Set <N+2>.
```

## 6. Set table (57 shifts)
| Set | Date | Shift | Book pages | Prefix |
|---|---|---|---|---|
| 1 | 07/08/2025 | 1 | 4–20 | rrb-ntpc-ug-2025-07-aug-shift-1 |
| 2 | 07/08/2025 | 2 | 21–36 | rrb-ntpc-ug-2025-07-aug-shift-2 |
| 3 | 07/08/2025 | 3 | 37–53 | rrb-ntpc-ug-2025-07-aug-shift-3 |
| 4 | 08/08/2025 | 1 | 54–70 | rrb-ntpc-ug-2025-08-aug-shift-1 |
| 5 | 08/08/2025 | 2 | 71–86 | rrb-ntpc-ug-2025-08-aug-shift-2 |
| 6 | 08/08/2025 | 3 | 87–102 | rrb-ntpc-ug-2025-08-aug-shift-3 |
| 7 | 11/08/2025 | 1 | 103–119 | rrb-ntpc-ug-2025-11-aug-shift-1 |
| 8 | 11/08/2025 | 2 | 120–135 | rrb-ntpc-ug-2025-11-aug-shift-2 |
| 9 | 11/08/2025 | 3 | 136–151 | rrb-ntpc-ug-2025-11-aug-shift-3 |
| 10 | 12/08/2025 | 1 | 152–167 | rrb-ntpc-ug-2025-12-aug-shift-1 |
| 11 | 12/08/2025 | 2 | 168–183 | rrb-ntpc-ug-2025-12-aug-shift-2 |
| 12 | 12/08/2025 | 3 | 184–199 | rrb-ntpc-ug-2025-12-aug-shift-3 |
| 13 | 13/08/2025 | 1 | 200–216 | rrb-ntpc-ug-2025-13-aug-shift-1 |
| 14 | 13/08/2025 | 2 | 217–233 | rrb-ntpc-ug-2025-13-aug-shift-2 |
| 15 | 13/08/2025 | 3 | 234–250 | rrb-ntpc-ug-2025-13-aug-shift-3 |
| 16 | 14/08/2025 | 1 | 251–266 | rrb-ntpc-ug-2025-14-aug-shift-1 |
| 17 | 14/08/2025 | 2 | 267–282 | rrb-ntpc-ug-2025-14-aug-shift-2 |
| 18 | 14/08/2025 | 3 | 283–298 | rrb-ntpc-ug-2025-14-aug-shift-3 |
| 19 | 18/08/2025 | 1 | 299–315 | rrb-ntpc-ug-2025-18-aug-shift-1 |
| 20 | 18/08/2025 | 2 | 316–331 | rrb-ntpc-ug-2025-18-aug-shift-2 |
| 21 | 18/08/2025 | 3 | 332–347 | rrb-ntpc-ug-2025-18-aug-shift-3 |
| 22 | 19/08/2025 | 1 | 348–363 | rrb-ntpc-ug-2025-19-aug-shift-1 |
| 23 | 19/08/2025 | 2 | 364–379 | rrb-ntpc-ug-2025-19-aug-shift-2 |
| 24 | 19/08/2025 | 3 | 380–395 | rrb-ntpc-ug-2025-19-aug-shift-3 |
| 25 | 20/08/2025 | 1 | 396–411 | rrb-ntpc-ug-2025-20-aug-shift-1 |
| 26 | 20/08/2025 | 2 | 412–428 | rrb-ntpc-ug-2025-20-aug-shift-2 |
| 27 | 20/08/2025 | 3 | 429–444 | rrb-ntpc-ug-2025-20-aug-shift-3 |
| 28 | 21/08/2025 | 1 | 445–460 | rrb-ntpc-ug-2025-21-aug-shift-1 |
| 29 | 21/08/2025 | 2 | 461–477 | rrb-ntpc-ug-2025-21-aug-shift-2 |
| 30 | 21/08/2025 | 3 | 478–493 | rrb-ntpc-ug-2025-21-aug-shift-3 |
| 31 | 22/08/2025 | 1 | 494–510 | rrb-ntpc-ug-2025-22-aug-shift-1 |
| 32 | 22/08/2025 | 2 | 511–527 | rrb-ntpc-ug-2025-22-aug-shift-2 |
| 33 | 22/08/2025 | 3 | 528–544 | rrb-ntpc-ug-2025-22-aug-shift-3 |
| 34 | 28/08/2025 | 1 | 545–561 | rrb-ntpc-ug-2025-28-aug-shift-1 |
| 35 | 28/08/2025 | 2 | 562–577 | rrb-ntpc-ug-2025-28-aug-shift-2 |
| 36 | 28/08/2025 | 3 | 578–593 | rrb-ntpc-ug-2025-28-aug-shift-3 |
| 37 | 29/08/2025 | 1 | 594–610 | rrb-ntpc-ug-2025-29-aug-shift-1 |
| 38 | 29/08/2025 | 2 | 611–627 | rrb-ntpc-ug-2025-29-aug-shift-2 |
| 39 | 29/08/2025 | 3 | 628–644 | rrb-ntpc-ug-2025-29-aug-shift-3 |
| 40 | 01/09/2025 | 1 | 645–661 | rrb-ntpc-ug-2025-01-sep-shift-1 |
| 41 | 01/09/2025 | 2 | 662–678 | rrb-ntpc-ug-2025-01-sep-shift-2 |
| 42 | 01/09/2025 | 3 | 679–695 | rrb-ntpc-ug-2025-01-sep-shift-3 |
| 43 | 02/09/2025 | 1 | 696–712 | rrb-ntpc-ug-2025-02-sep-shift-1 |
| 44 | 02/09/2025 | 2 | 713–728 | rrb-ntpc-ug-2025-02-sep-shift-2 |
| 45 | 02/09/2025 | 3 | 729–745 | rrb-ntpc-ug-2025-02-sep-shift-3 |
| 46 | 03/09/2025 | 1 | 746–762 | rrb-ntpc-ug-2025-03-sep-shift-1 |
| 47 | 03/09/2025 | 2 | 763–779 | rrb-ntpc-ug-2025-03-sep-shift-2 |
| 48 | 03/09/2025 | 3 | 780–796 | rrb-ntpc-ug-2025-03-sep-shift-3 |
| 49 | 04/09/2025 | 1 | 797–812 | rrb-ntpc-ug-2025-04-sep-shift-1 |
| 50 | 04/09/2025 | 2 | 813–828 | rrb-ntpc-ug-2025-04-sep-shift-2 |
| 51 | 04/09/2025 | 3 | 829–844 | rrb-ntpc-ug-2025-04-sep-shift-3 |
| 52 | 08/09/2025 | 1 | 845–861 | rrb-ntpc-ug-2025-08-sep-shift-1 |
| 53 | 08/09/2025 | 2 | 862–877 | rrb-ntpc-ug-2025-08-sep-shift-2 |
| 54 | 08/09/2025 | 3 | 878–894 | rrb-ntpc-ug-2025-08-sep-shift-3 |
| 55 | 09/09/2025 | 1 | 895–910 | rrb-ntpc-ug-2025-09-sep-shift-1 |
| 56 | 09/09/2025 | 2 | 911–926 | rrb-ntpc-ug-2025-09-sep-shift-2 |
| 57 | 09/09/2025 | 3 | 927–943 | rrb-ntpc-ug-2025-09-sep-shift-3 |

## 7. Kit notes
- `tools/ug_extract.py` is the response-sheet extractor (same output shape as the 2026 QMaths one). Tested on all 57 shifts: 100 questions, 40/30/30, one green each. It normalises non-breaking hyphens.
- `tools/build_txt_ug.py` controls no longer assume Q2 ends with "?" or that the paper has "cm²"; `p5/controls.py` "wrong year" control works for any year.
