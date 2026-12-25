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
| set02 | 9 Dec 2025 | 2 | ssc-cpo-2025-09-dec-shift-2 | DONE (200/200) |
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
- set02 (9 Dec S2): 3 keys changed. Q34 B (22) → C (19) (left half 5 + right half 13 + the whole rectangle 1; also counted by program). Q149 B (20%) → D (10%) (a sum that doubles in 10 years at simple interest: R × 10 = 100). Q181 A "refusal" → D "mandate" ("equity emerges ... from the refusal to confront" says the opposite of the passage). All other Reasoning, Maths and English answers were solved and agree. Corrected: Q81 year 2025 → August 2024 (T.V. Somanathan took charge on 30 Aug 2024); Q60 choice A "Masked performances" → mask-like make-up (Kathakali has painted faces, so "masked" would also not be a feature); Q67 "Rasoolan Devi" → Rasoolan Bai; Q53 "the primary purpose" → a purpose; Q99 "launched" → introduced (the mission itself was launched on 20 Oct 2022); Q122 choice C "10.28" → 10.28%; Q129 the point was printed twice; Q26 choice "22." → 22; Hindi of Q109 (समांतर चतुर्भुज → घनाभ), Q115 and Q118 (समलंब → लंब पिरामिड), Q132 (the height of the cylinder is twice the HEIGHT of the cone). Reworded: Q3, Q9, Q18-22, Q33 (the choices are now figures 1-4), Q35 (table typed as text), Q85 (events numbered 1-4), Q95 "India's", Q109 "approximate", Q110 (closed tank, all six faces, by area), Q121 and Q123 (π = 22/7), Q126 "approximately", Q130 (√3 = 1.732), Q131 (depth as a percentage of the new height), Q134 (sides of the base), Q137 (θ acute), Q146 (side of the centre), Q151-155 instruction, Q157, Q159, Q173, Q185, Q186, Q189-191 "highlighted" → underlined. Doubtful, key kept: Q48, Q61 (Raslila is also danced in Manipur and Gujarat), Q68 and Q98 (whether the reason really explains the assertion), Q73, Q182 ("return" is possible), Q186 (wordy rather than wrong), Q191 (artificial new sense), Q195 (the given sentence is already correct), Q196, Q198. Notes: the PART-D page of the PDF prints 01:30 PM, the other parts 03:00 PM, all of them 09 Dec 2025 Shift-2; Q157 is the same question as Q160 of set01. Figures: Q10, Q11, Q32, Q33, Q34, Q36 redrawn. GK checked against reports: Q55, Q73, Q74, Q81, Q92.
