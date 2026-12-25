# SSC CPO 2023 Paper I (Tier I) PYQ kit

200 questions, 200 marks, +1 / −0.25, four sections of 50 questions, 120 minutes in all. Exam `ssc-cpo`, tier `tier1`, year `2023`; heldOn is the real date (batch-uploader.html reads it from the prefix). 9 shifts, 3-5 October 2023: Shift 1 = 9:00-11:00 AM, Shift 2 = 12:30-2:30 PM, Shift 3 = 4:00-6:00 PM.
Section names in the CSVs, exactly these, the same in the EN and HI files:

| Q | Section | Letter in META | Chapter ids |
|---|---|---|---|
| 1-50 | General Intelligence & Reasoning | R | reason.* |
| 51-100 | General Knowledge & General Awareness | G | ga.* |
| 101-150 | Quantitative Aptitude | M | quant.* |
| 151-200 | English Comprehension | E | eng.* |

The PDFs start every section again from 1: renumber in this order.
Prefix: `ssc-cpo-2023-DD-oct-shift-N` (example `ssc-cpo-2023-03-oct-shift-1`).

## Shifts
| Folder | Date | Shift | Prefix | Status |
|---|---|---|---|---|
| set01 | 3 Oct 2023 | 1 | ssc-cpo-2023-03-oct-shift-1 | to do |
| set02 | 3 Oct 2023 | 2 | ssc-cpo-2023-03-oct-shift-2 | to do |
| set03 | 3 Oct 2023 | 3 | ssc-cpo-2023-03-oct-shift-3 | to do |
| set04 | 4 Oct 2023 | 1 | ssc-cpo-2023-04-oct-shift-1 | to do |
| set05 | 4 Oct 2023 | 2 | ssc-cpo-2023-04-oct-shift-2 | to do |
| set06 | 4 Oct 2023 | 3 | ssc-cpo-2023-04-oct-shift-3 | to do |
| set07 | 5 Oct 2023 | 1 | ssc-cpo-2023-05-oct-shift-1 | to do |
| set08 | 5 Oct 2023 | 2 | ssc-cpo-2023-05-oct-shift-2 | to do |
| set09 | 5 Oct 2023 | 3 | ssc-cpo-2023-05-oct-shift-3 | to do |

## Source PDFs
Official response sheets in English. The text can be read from the PDF; figures, tables and most Maths formulas are pictures. The exam date and time are on page 1. Work:
1. `python3 tools/readpdf.py N x.pdf WORK` (N = 1, 2, 3 ...; needs `pip install pymupdf`): takes the key from the GREEN TICK (never from "Chosen Option"), the text with its underlined words, and cuts a picture of every question with a figure into `WORK/qN/`. Look at every picture.
2. Solve everything and compare with the key.
3. Write one compact file per section and run `CPOWORK=WORK python3 tools/compile.py N setNN a.txt b.txt c.txt d.txt`: it takes the English text and the key from the PDF and makes `src_*.txt` and `sol_*.txt`. Compact format: `[Qn] chapter;e|m|h;concept` (chapter without `reason.` / `ga.` / `quant.` / `eng.`), then only what is needed: `E:` English stem if it must be typed or changed, `H:` Hindi of the paragraphs that are not standard ones (standard sentences are in tools/hindi_common.py), `O:` Hindi options divided by ` ~ `, `a=`..`d=` a changed option, `K:` a changed key, `F1:` stem figure, `F4:` option figures; then the solution lines of the format below. Step titles found in hindi_common.py and lines with only numbers and units need no Hindi.
Hindi of Q1-150: from the Hindi PDF of the same shift if there is one (match question by question first), otherwise translated.

## Commands (from this folder)
`python3 setNN/figs.py` (figures; helpers for dice, Venn circles, mirror words, tables and bar charts are in tools/cpofig.py), then `kit/pack.sh setNN PREFIX "SSC CPO 2023 - DD Oct 2023 - Shift N - Figures" OUTDIR`: it runs checks_src.py, build_shift.py, checks.py (must print "errors: none"), figdocx.py and zips the 4 CSVs + the figures docx.

## Format
`src_a..d.txt`: `[Qn]`, `EN:`, `HI:` (`||` = new line in the stem; a table = rows `| a | b |` joined with `||`), `A:`-`D:` as `english | hindi` (one text = both), `ANS:`, `META: section;chapterId;difficulty;concept`. Difficulty easy / moderate / hard (`hard` is the site's tag for difficult). chapterId from kit/valid_chapters.txt.
`sol_a..d.txt`: every line `English ¦ Hindi`. Reasoning / Maths: `S step title` + body lines, at least 3 steps, then `T trick` (a body line must not begin with "S " or "T "). GK: `- point` x3+, `F exam fact` x2+, `T trick`. Never name an option by its letter there.
English (Q151-200): no `HI:` line, options in English only; the HI files repeat the EN rows. Solution: `- context` x2+, `A:`-`D:` a note on every option, `T trick`. Bold or italic words of the paper are written underlined `<u>..</u>`. A cloze / RC passage goes once into `pass_151_155.txt` (first and last question in the name); a shift can have several passages.
Figures in `setNN/fig`: `Qn_stem.png` (stem starts with `[FIGURE-BASED] ` in EN and HI), `Qn_opt1..4.png` with options `(figure 1)`..`(figure 4)`, `Qn_sol.png` (required for quant.mensuration, quant.geometry, reason.direction-distance). LOOK at every figure (tools/sheet.py makes a contact sheet).

## Changes and doubts
