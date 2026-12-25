# SSC CPO 2024 Paper I (Tier I) PYQ kit

200 questions, 200 marks, +1 / −0.25, four sections of 50 questions, 120 minutes in all. Exam `ssc-cpo`, tier `tier1`, year `2024`; heldOn is the real date (batch-uploader.html reads it from the prefix). 9 shifts, 27-29 June 2024: Shift 1 = 9:00-11:00 AM, Shift 2 = 12:30-2:30 PM, Shift 3 = 4:00-6:00 PM.
Section names in the CSVs, exactly these, the same in the EN and HI files:

| Q | Section | Letter in META | Chapter ids |
|---|---|---|---|
| 1-50 | General Intelligence & Reasoning | R | reason.* |
| 51-100 | General Knowledge & General Awareness | G | ga.* |
| 101-150 | Quantitative Aptitude | M | quant.* |
| 151-200 | English Comprehension | E | eng.* |

The PDFs start every section again from 1: renumber in this order.
Prefix: `ssc-cpo-2024-DD-jun-shift-N` (example `ssc-cpo-2024-27-jun-shift-1`).

## Shifts
| Folder | Date | Shift | Prefix | Status |
|---|---|---|---|---|
| set01 | 27 Jun 2024 | 1 | ssc-cpo-2024-27-jun-shift-1 | DONE (200/200) |
| set02 | 27 Jun 2024 | 2 | ssc-cpo-2024-27-jun-shift-2 | DONE (200/200) |
| set03 | 27 Jun 2024 | 3 | ssc-cpo-2024-27-jun-shift-3 | to do |
| set04 | 28 Jun 2024 | 1 | ssc-cpo-2024-28-jun-shift-1 | to do |
| set05 | 28 Jun 2024 | 2 | ssc-cpo-2024-28-jun-shift-2 | to do |
| set06 | 28 Jun 2024 | 3 | ssc-cpo-2024-28-jun-shift-3 | to do |
| set07 | 29 Jun 2024 | 1 | ssc-cpo-2024-29-jun-shift-1 | to do |
| set08 | 29 Jun 2024 | 2 | ssc-cpo-2024-29-jun-shift-2 | to do |
| set09 | 29 Jun 2024 | 3 | ssc-cpo-2024-29-jun-shift-3 | to do |

## Source PDFs
Official response sheets in English (now and then one question is in Hindi). The text can be read from the PDF; figures, tables and most Maths formulas are pictures. The exam date and time are on page 1. Work:
1. `python3 tools/readpdf.py N x.pdf WORK` (N = 1, 2, 3 ...; needs `pip install pymupdf`): takes the key from the GREEN TICK (never from "Chosen Option"), the text with its underlined words, and cuts a picture of every question with a figure into `WORK/qN/`. Look at every picture.
2. Solve everything and compare with the key.
3. Write one compact file per section and run `CPOWORK=WORK python3 tools/compile.py N setNN a.txt b.txt c.txt d.txt`: it takes the English text and the key from the PDF and makes `src_*.txt` and `sol_*.txt`. Compact format: `[Qn] chapter;e|m|h;concept` (chapter without `reason.` / `ga.` / `quant.` / `eng.`), then only what is needed: `E:` English stem if it must be typed or changed, `H:` Hindi of the paragraphs that are not standard ones (standard sentences are in tools/hindi_common.py), `O:` Hindi options divided by ` ~ `, `a=`..`d=` a changed option, `K:` a changed key, `F1:` stem figure, `F4:` option figures; then the solution lines of the format below. Step titles found in hindi_common.py and lines with only numbers and units need no Hindi.
No Hindi PDF was given: the Hindi of Q1-150 is translated.

## Commands (from this folder)
`python3 setNN/figs.py` (figures; helpers for dice, Venn circles, mirror words, tables and bar charts are in tools/cpofig.py), then `kit/pack.sh setNN PREFIX "SSC CPO 2024 - DD Jun 2024 - Shift N - Figures" OUTDIR`: it runs checks_src.py, build_shift.py, checks.py (must print "errors: none"), figdocx.py and zips the 4 CSVs + the figures docx.

## Format
`src_a..d.txt`: `[Qn]`, `EN:`, `HI:` (`||` = new line in the stem; a table = rows `| a | b |` joined with `||`), `A:`-`D:` as `english | hindi` (one text = both), `ANS:`, `META: section;chapterId;difficulty;concept`. Difficulty easy / moderate / hard (`hard` is the site's tag for difficult). chapterId from kit/valid_chapters.txt.
`sol_a..d.txt`: every line `English ¦ Hindi`. Reasoning / Maths: `S step title` + body lines, at least 3 steps, then `T trick` (a body line must not begin with "S " or "T "). GK: `- point` x3+, `F exam fact` x2+, `T trick`. Never name an option by its letter there.
English (Q151-200): no `HI:` line, options in English only; the HI files repeat the EN rows. Solution: `- context` x2+, `A:`-`D:` a note on every option, `T trick`. Bold or italic words of the paper are written underlined `<u>..</u>`. A cloze / RC passage goes once into `pass_151_155.txt` (first and last question in the name); a shift can have several passages.
Figures in `setNN/fig`: `Qn_stem.png` (stem starts with `[FIGURE-BASED] ` in EN and HI), `Qn_opt1..4.png` with options `(figure 1)`..`(figure 4)`, `Qn_sol.png` (required for quant.mensuration, quant.geometry, reason.direction-distance). LOOK at every figure (tools/sheet.py makes a contact sheet).

## Changes and doubts
- set01 (27 Jun S1): 1 key changed. Q188 B "was greater than" → C "is greater than" ("is great than": only the degree is wrong, nothing asks for a change of tense). All other Reasoning, Maths and English answers were solved and agree. Completed: Q10 and Q17 are printed in Hindi in the English sheet, the English is translated. Corrected: Q18 choice "44. 54"; Q60 "were competed"; Q66 "Odishi" → Odissi; Q72 formula typed with subscripts, "3-methyl hexane"; Q81 "biosphere" → biosphere reserve; Q89 "the pioneer of widow remarriages"; Q95 "Asada" → Ashadha; Q99 choice "D - III" → d; Q161 "logger heads"; Q170 "a/an ... citizen" → a ... citizens; Q176 "centre implanting" → centre embedding; Q200 "repeatedly drill machine". Completed / reworded: Q35 (relations in full), Q51, Q64, Q79 "NOT started in the Tenth Plan (2002-07)" (the Drought Prone Areas Programme of 1973-74 also ran in it), Q96 and Q99 (typed as lists), Q97 choices B and D "falling backward / forward", Q108, Q117 "sold in a year", Q121 (letters in brackets), Q122 value of π, Q136 "using only the identities", Q138 minor arc, Q145 "Q lies on BC", Q146 "positive value", Q160 "The practice of ...", Q163, Q166 "highlighted" → underlined, Q167 "highest points", Q191-195 blanks numbered (1)-(5), Q197 choice A "Only modern people can imagine the existence of ancient nations" (the passage says this too, so it was also right) → "Ancient people imagined that their nations were ancient". Doubtful, key kept: Q10 (strictly he can also be a cousin), Q136 (tan t + cot t = 1 is not possible for a real angle, the identity still gives 1/√3), Q171 ("agree to it" → "accept it" is the only weak place), Q173 ("summery" is near to it), Q186 ("a book" is wrong only because the clause makes it definite), Q189 ("assess" is near). Figures: all redrawn (Q1-3, Q6, Q14, Q17, Q19, Q22, Q23, Q33, Q37, Q44, Q48-50, Q69, Q94, Q101, Q108, Q117, Q123, Q129, Q132, Q143). GK checked on the web: Q60, Q73, Q79.
- set02 (27 Jun S2): 1 key changed. Q93 A (1) → C (2): the question asks for a hydrogen MOLECULE, H₂ has two electrons in the K shell (one is right only for an atom). All other Reasoning, Maths and English answers were solved and agree. Corrected: Q72 and Q77 wording, Q75 "Omnivorous", Q83 "Who is the highest run scorer", "Jaspreet" → Jasprit; Q88 choice A "MukhiyaSukrasha" → Mukhya Suraksha; Q91 "variety"; Q94 choices "C= A/2s" typed in full; Q102 "proportion" → proportional; Q138 "their age"; Q160-190 small slips of grammar ("dare devil", "Deja-vu", "In the question four alternatives are given"); passage 191-195 "the right hands". Completed / reworded: Q2 "Fathers", Q5, Q7 and Q28 (relations), Q24, Q33 (typed), Q51-54, Q58, Q65 and Q98 "was / belonged" (both have died), Q82 and Q86 "was", Q84, Q90, Q101 (figure described, E is the point of intersection), Q105 "between two candidates", Q108 value of π, Q122 "total production", Q133 "on the worth of the watch", Q134 "beginning of 2012", Q137 "at least one student", Q148, Q155 "a study of the statistics of population" (statistics alone is not demography), Q158-159, Q162, Q163, Q166 and Q183 (underlined part), Q177, Q186, Q190, Q191-195 blanks numbered (1)-(5). Doubtful, key kept: Q61 (Dashavatara is mainly known from the Konkan coast of Maharashtra and Goa), Q79 (NCERT line on industry), Q90 (text of the Election Commission's FAQ; the full rules have more conditions), Q151 ("crash and burn" is near), Q159, Q167 ("his/her" after "one" is American usage). Figures: all redrawn (Q2, Q5, Q12, Q13, Q15, Q17, Q20, Q22, Q31, Q34, Q36, Q40, Q44, Q63, Q106, Q110, Q122, Q132, Q137, Q139, Q142). GK checked on the web: Q70.
