# SSC CPO 2025 Paper I (Tier I) PYQ kit

200 questions, 200 marks, +1 / −0.25, four sections of 50 questions, 120 minutes in all (the 2026 pattern of 100 questions has its own kit, `cpo2026`). Exam `ssc-cpo`, tier `tier1`, year `2025`; heldOn is the real date (batch-uploader.html reads it correctly from the prefix).
Section names in the CSVs, exactly these, the same in the EN and HI files:

| Q | Section | Letter in META | Chapter ids |
|---|---|---|---|
| 1-50 | General Intelligence & Reasoning | R | reason.* |
| 51-100 | General Knowledge & General Awareness | G | ga.* |
| 101-150 | Quantitative Aptitude | M | quant.* |
| 151-200 | English Comprehension | E | eng.* |

If a PDF prints another order or starts every section again from 1, renumber in this order.
Prefix: `ssc-cpo-2025-DD-dec-shift-N` (example `ssc-cpo-2025-09-dec-shift-1`).

## Shifts
| Folder | Date | Shift | Prefix | Status |
|---|---|---|---|---|
| set01 | 9 Dec 2025 | 1 | ssc-cpo-2025-09-dec-shift-1 | DONE (200/200) |
| set02 | 9 Dec 2025 | 2 | ssc-cpo-2025-09-dec-shift-2 | to do |
| set03 | 10 Dec 2025 | 1 | ssc-cpo-2025-10-dec-shift-1 | to do |
| set04 | 10 Dec 2025 | 2 | ssc-cpo-2025-10-dec-shift-2 | to do |
| set05 | 11 Dec 2025 | 1 | ssc-cpo-2025-11-dec-shift-1 | to do |
| set06 | 11 Dec 2025 | 2 | ssc-cpo-2025-11-dec-shift-2 | to do |
| set07 | 12 Dec 2025 | 1 | ssc-cpo-2025-12-dec-shift-1 | to do |
| set08 | 12 Dec 2025 | 2 | ssc-cpo-2025-12-dec-shift-2 | to do |

## Source PDFs
Official response sheets (English + Hindi for Q1-150). Every question and option is a picture, so the text layer gives only the question numbers. Work:
1. `python3 tools/strip.py x.pdf OUTDIR`: renders the pages, takes out the pale watermark and the empty space and makes sheets `r_01.png` ... with two columns each; read every sheet.
2. Key: a GREEN or a YELLOW box at the left = the correct option. RED = the candidate's wrong choice, never the key.
3. Solve everything and compare. When a small sign is doubtful, look at the page itself at 200-250 dpi.
4. Use the official Hindi and correct only clear mistakes.

## Commands (from this folder)
`python3 setNN/figs.py` (figures), then `kit/pack.sh setNN PREFIX "SSC CPO 2025 - DD Dec 2025 - Shift N - Figures" OUTDIR`: it runs checks_src.py, build_shift.py, checks.py (must print "errors: none"), figdocx.py and zips the 4 CSVs + the figures docx.

## Format
`src_a..d.txt`: `[Qn]`, `EN:`, `HI:` (`||` = new line in the stem; a table = rows `| a | b |` joined with `||`), `A:`-`D:` as `english | hindi` (one text = both), `ANS:`, `META: section;chapterId;difficulty;concept`. Difficulty easy / moderate / hard (`hard` is the site's tag for difficult). chapterId from kit/valid_chapters.txt.
`sol_a..d.txt`: every line `English ¦ Hindi`. Reasoning / Maths: `S step title` + body lines, at least 3 steps, then `T trick` (a body line must not begin with "S " or "T "). GK: `- point` x3+, `F exam fact` x2+, `T trick`. Never name an option by its letter there.
English (Q151-200): no `HI:` line, options in English only; the HI files repeat the EN rows. Solution: `- context` x2+, `A:`-`D:` a note on every option, `T trick`. Bold or italic words of the paper are written underlined `<u>..</u>`. A cloze / RC passage goes once into `pass_151_155.txt` (first and last question in the name); a shift can have several passages.
Figures in `setNN/fig`: `Qn_stem.png` (stem starts with `[FIGURE-BASED] ` in EN and HI), `Qn_opt1..4.png` with options `(figure 1)`..`(figure 4)`, `Qn_sol.png` (required for quant.mensuration, quant.geometry, reason.direction-distance). LOOK at every figure (tools/sheet.py makes a contact sheet).

## Changes and doubts
- set01 (9 Dec S1): 4 keys / answers changed. Q6 D → C (T = R ≥ U ≥ V gives T ≥ V, so either T > V or T = V must be true: the either-or case). Q17 A → C (No B is C + All C are D gives "Some D are not B", so both conclusions follow). Q194 C → A ("she would arrive" is the indirect form of "I shall arrive"; "I would arrive" is not a simple statement of the future). Q135: the exact value is k = 3/2, which was not among the choices (the key marked choice D, "1"), so choice D is now 3/2 and the letter D stays. All other Reasoning, Maths and English answers were solved and agree. Corrected: Q148 choices B and D were both "14 square units", so D is now 16 square units; Q150 choice D "₹,400" → ₹1,400; Q195 closing quotation mark; Q149 Hindi "यदि" → साधारण ब्याज; Q56 Hindi of handball; Q109 Hindi "समलंब पिरामिड" → लंब पिरामिड. Reworded: Q3, Q5, Q11 "series" → table, Q16, Q21, Q22, Q25, Q43, Q54 "calling for" → conducting, Q60, Q68 (table typed as text), Q95 (UNESCO network, position of 2024), Q97, Q101 "simple" interest, Q103 "school" → college, Q109 "approximate", Q114, Q116, Q143-145 value of π added, Q119, Q151, Q186-188. Doubtful, key kept: Q27 (4 is the only non-Fibonacci number, but the row also leaves out 3 and 5), Q56 (since the 2025-26 season the goalkeeper has 8 seconds and the penalty is a corner kick; among the choices the keyed one is still the only fit, noted in the solution), Q83 (statement 2 on the power of FM can be argued), Q90 (the choice on foreign exchange is also reasonable), Q97 (turnover also counts since July 2020), Q100, Q173 ("colonized" is close), Q178 ("as" is also accepted today), Q182 ("If she be" is an old legal form), Q186-188 (three sentences keep the sense, one has an artificial new sense). Figures: Q18 and Q19 redrawn. GK checked against reports: Q64, Q72, Q76.
