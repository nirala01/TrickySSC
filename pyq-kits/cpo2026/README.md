# SSC CPO 2026 Paper I (Tier I) PYQ kit

100 questions, 100 marks, +1 / −0.25, four sections of 25 questions and 15 minutes each. Exam `ssc-cpo`, tier `tier1`, year `2026`; heldOn is the real date (batch-uploader.html reads it correctly from the prefix).
Section names in the CSVs, exactly these, the same in the EN and HI files:

| Q | Section | Letter in META | Chapter ids |
|---|---|---|---|
| 1-25 | General Intelligence & Reasoning | R | reason.* |
| 26-50 | General Knowledge & General Awareness | G | ga.* |
| 51-75 | Quantitative Aptitude | M | quant.* |
| 76-100 | English Comprehension | E | eng.* |

If a PDF prints another order, put the sections in this order and keep the question order inside each section.
Prefix: `ssc-cpo-2026-DD-mon-shift-N` (example `ssc-cpo-2026-23-nov-shift-2`).

## Shifts
| Folder | Date | Shift | Prefix | Status |
|---|---|---|---|---|
| set01 | 23 Nov 2026 | 2 | ssc-cpo-2026-23-nov-shift-2 | DONE (100/100) |
| set02 | 23 Nov 2026 | 3 | ssc-cpo-2026-23-nov-shift-3 | DONE (100/100) |
| set03 | 25 Nov 2026 | 1 | ssc-cpo-2026-25-nov-shift-1 | DONE (100/100) |
| set04 | 25 Nov 2026 | 2 | ssc-cpo-2026-25-nov-shift-2 | DONE (100/100) |
| set05 | 25 Nov 2026 | 3 | ssc-cpo-2026-25-nov-shift-3 | todo |
| set06 | 26 Nov 2026 | 2 | ssc-cpo-2026-26-nov-shift-2 | todo |
| set07 | 26 Nov 2026 | 3 | ssc-cpo-2026-26-nov-shift-3 | todo |
| set08 | 27 Nov 2026 | 1 | ssc-cpo-2026-27-nov-shift-1 | todo |
| set09 | 27 Nov 2026 | 2 | ssc-cpo-2026-27-nov-shift-2 | todo |
| set10 | 27 Nov 2026 | 3 | ssc-cpo-2026-27-nov-shift-3 | todo |
| set11 | 28 Nov 2026 | 1 | ssc-cpo-2026-28-nov-shift-1 | todo |
| set12 | 02 Dec 2026 | 1 | ssc-cpo-2026-02-dec-shift-1 | DONE (100/100) |

## Source PDFs
English only. Every question, option and figure is a picture, so the text layer gives only the key table (last but one text page). Work:
1. `pdftoppm -r 100 -png x.pdf P/p` and read every page; solve everything, then compare with the key table.
2. `pdfimages -p -j x.pdf P/raw/i`: the pictures inside the PDF carry no watermark. Cut the figures from them with `pic()` / `stack()` of tools/cutlib.py.
3. A grey bar over a line means the words are lost in the source: complete the sentence and note it below.

## Commands (from this folder)
`python3 setNN/figs.py [P/raw]` (figures), then `kit/pack.sh setNN PREFIX "SSC CPO 2026 - DD Mon 2026 - Shift N - Figures" OUTDIR`: it runs checks_src.py, build_shift.py, checks.py (must print "errors: none"), figdocx.py and zips the 4 CSVs + the figures docx.

## Format
`src_a..d.txt`: `[Qn]`, `EN:`, `HI:` (`||` = new line in the stem; a table = rows `| a | b |` joined with `||`), `A:`-`D:` as `english | hindi` (one text = both), `ANS:`, `META: section;chapterId;difficulty;concept`. Difficulty easy / moderate / hard (`hard` is the site's tag for difficult). chapterId from kit/valid_chapters.txt.
`sol_a..d.txt`: every line `English ¦ Hindi`. Reasoning / Maths: `S step title` + body lines, at least 3 steps, then `T trick`. GK: `- point` x3+, `F exam fact` x2+, `T trick`. Never name an option by its letter there.
English (Q76-100): no `HI:` line, options in English only; the HI files repeat the EN rows. Solution: `- context` x2+, `A:`-`D:` a note on every option, `T trick`. Bold words of the paper are written underlined `<u>..</u>`. A cloze / RC passage goes once into `pass_96_100.txt` (first and last question in the name).
Figures in `setNN/fig`: `Qn_stem.png` (stem starts with `[FIGURE-BASED] ` in EN and HI), `Qn_opt1..4.png` with options `(figure 1)`..`(figure 4)`, `Qn_sol.png` (required for quant.mensuration, quant.geometry, reason.direction-distance). LOOK at every figure (tools/sheet.py makes a contact sheet).

## Changes and doubts
- set01 (23 Nov S2): no key changed; all Reasoning, Maths and English answers were solved and agree. Completed (grey bars in the source): Q43 "the legal position under the Bharatiya Nyaya Sanhita, 2023" and Q45 "programme in cancer care for member nations". Reworded: Q4 made a full question; Q15 "rows/columns" → columns; Q35 "Reason (B)" → (R); Q36 "given the GI Registry" → given the GI tag by the Registry; Q43 choice A "One can" → "A can"; Q47 "ISSF" dropped (it is the Asian championship); Q53 broken instruction line; Q59 "(fours)"; Q61 "in line with its foot"; Q77 "correct idiom" → meaning of the idiom. Figures: Q22 redrawn (rough scan), Q53, Q63, Q66 redrawn; the answer figures of Q23 and Q25 are numbered 1-4 instead of A-D. Loose questions, key kept: Q91 (the exact active form is not among the choices), Q92 ("has received their medal" is accepted today, the key follows the traditional rule), Q87 (key takes "expects that" with a present verb). GK checked against reports: Q45, Q46, Q47, Q50.
- set02 (23 Nov S3): no key letter changed; all Reasoning, Maths and English answers were solved and agree. Corrected: Q37 choice B was printed "Little Andaman region", which is wrong (Barren Island is in the Andaman Sea, north-east of Port Blair) → "Andaman Sea region", key stays B. Completed: Q10 (words lost in the source: "many people have already registered"), Q24 (question line added), Q28 ("by the time it reaches the ground"), Q59 ("(major) part"), Q65 (point P named). Reworded: Q1, Q2 choice D ("Cannot be determined"), Q40 "(rural and urban)", Q58, Q92 (option letters taken out of the instruction). Doubtful: Q7 (row 3 ÷ row 1 would give 64, also a choice; the keyed 8 is the only rule that uses all four rows), Q44 (statement 2 is taken as wrong; UNESCO speaks of Indian elements blended into the Gothic design), Q30 (statement 1: recent output data put Maharashtra beside or above Odisha; key follows the textbooks). Figures: Q13, Q61, Q64, Q69 redrawn; the legend of Q22 is written in the stem; the answer figures of Q23 are numbered 1-5 instead of A-E. GK checked against reports: Q38, Q45, Q46, Q50.
- set03 (25 Nov S1): no key letter changed; all Reasoning, Maths and English answers were solved and agree. Completed (lines half covered in the source): Q54 "which were purchased for ₹90,000 ... If C received ₹4,000 as his share", Q73 "The height of the tower" and "height-to-shadow ratios must be identical". Reworded: Q5 (asks for the related term, not a pair), Q8, Q13 (table typed as text), Q14 "ranks 11th from the top", Q54 "paid out of this profit", Q61 (repeated words dropped), Q72, Q74, Q80 and Q92 (segment letters taken out). Doubtful, key kept: Q80 (4-1-3-2 also reads well; the key 1-3-2-4 closes with the general sentence), Q60 (∠ADC is a straight angle, 180°, because D is on AC; ∠ADB would be 90°), Q29 (1952 is the year in most sources; some date the first men's nationals to 1955). Not needed for the answer: circle C1 in Q52, the money in Q54. Figures: Q9, Q11, Q23 redrawn. GK checked against reports: Q29, Q45, Q50.
- set04 (25 Nov S2): 2 keys changed. Q5 B → C (alphabetical order Plantation, Preservation, Processing, Proclamation: "Proce-" comes before "Procl-", so the third word is Processing). Q93 B → A (only "and he" is underlined and "also" follows it: "but he also injured himself" is right, "but also also injured" is not). Corrected: Q54 choice C was printed (3, 2.6); the exact point is (3, 8/3), so it now reads (3, 2.67) and the stem says "approximate". Completed (words covered or lost in the source): Q15 "and without unnecessary public escalation", Q41 "cross-border financial transactions", Q42 "essential minerals". Reworded: Q9 "skilled engineers" → "married skilled engineers" (the key 15, 18 is the part common to the circle and the rectangle; all skilled engineers would be 15, 12, 18, 6), Q7, Q10, Q11 (Image X / Image Y split into stem and option figures), Q23, Q33 "launched", Q48, Q53 "on the major arc", Q56 "₹1,000 or more", Q74 "right" pyramid, Q88 "homonym" → "word". Faulty question, key kept: Q59 (sin A + cos A = 3/2 is not possible for a real angle, the maximum is √2; the key −1/4 is only the algebraic result, noted in the solution). Doubtful, key kept: Q19 (I and II are a complementary pair, so strictly "III and either I or II", which is not a choice), Q24 (loose order). Figures: Q7, Q9, Q10, Q11, Q25, Q75 redrawn. GK checked against reports: Q30, Q32, Q36, Q37, Q38, Q40, Q42, Q47.
- set12 (2 Dec S1): no key changed; all Reasoning, Maths and English answers were solved and agree. Corrected: Q32 stem said that Deepak Mohanty is the PFRDA Chairperson in 2026, which is wrong (he served March 2023 - May 2025; S. Ramann took charge on 20 June 2025), so the stem now asks about his term; key stays A. Completed (grey bars in the source): Q53 "contributions. If A's total income" and Q55 "to reach station X. Find the total". Reworded: Q7, Q42 ("provisional totals" added: the choices use the provisional census figures), Q52, Q57 ("5% more" → 5 percentage points, 30%), Q58 ("closed" added), Q62, Q64, Q65 instruction lines, Q85, Q88 note. Loose, key kept: Q34 (the Skills Accelerator was announced in April 2025, but the MoU was signed in January 2026), Q47 (statement 2 is wrong because the partner is the Department of Consumer Affairs, not Telecommunications), Q40 (Wangchuk made ice stupas; Norphel, also a choice, is known for artificial glaciers). Figures: Q20, Q25, Q62, Q64, Q65, Q66 redrawn; Q21 and Q22 answer figures are numbered 1-4 instead of A-D. GK checked against reports: Q32, Q34, Q35, Q37, Q47.
