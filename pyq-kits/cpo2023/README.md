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
| set01 | 3 Oct 2023 | 1 | ssc-cpo-2023-03-oct-shift-1 | DONE (200/200) |
| set02 | 3 Oct 2023 | 2 | ssc-cpo-2023-03-oct-shift-2 | DONE (200/200) |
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
- set01 (3 Oct S1): no key letter changed; all Reasoning, Maths and English answers were solved and agree. No Hindi PDF was given for set01-set03: the Hindi is translated. Corrected: Q6 "Conclusion:"; Q27 the lost minus sign in the list of signs; Q52 choice B "Anisrinivasan" → Anil Srinivasan; Q67 choices; Q68 "has given" → is given; Q72 "was held"; Q74 "1.5 times heavier than air"; Q80 "evaluation" → evolution of the solar system; Q85 "Chlamydomona"; Q86 "Mansoori" → Mussoorie; Q88 choice A singular; Q89 "Chalukayas"; Q96 "Allaudin"; Q121, Q143 typed; Q170 choices A-D ("Be very poor" → Very poor); Q176 choice B "avoid situation". Completed / reworded: Q2-Q50 standard sentences, Q52 (year of the report, "of Chennai"), Q53 "For a kharif crop like rice", Q58 "before the reforms of 1991", Q61 choices ("They are made to" → They ask us to), Q63 "then called the British Empire Games", Q69 "generally", Q70 "(other than hydrogen)" (hydrogen is a non-metal of the s-block; without this the key A is not exact), Q76 "the only one ranked behind India", Q78, Q81 "major controls of climate", Q87, Q93 "on the court", Q98, Q104 choices without %, Q105, Q106, Q108, Q112, Q116, Q124 and Q137 (tables redrawn as one table), Q117, Q120 "minor arc QR", Q122 value of π, Q131, Q132, Q138 "which lie on opposite sides of the chord" (needed for one answer), Q141, Q146 "per annum", Q148 (the whole question rewritten), Q149, Q168 and Q182 (the highlighted word is underlined), Q177 (the underlined part now means a person: "persons who have no means of livelihood", so that Pauper fits and Unemployed does not), Q178 "without a change of meaning" (the printed sentence is already correct), Q191-195 blanks numbered (1)-(5). Doubtful, key kept: Q44 (a nymph is the young form of some insects), Q52 (the "record" is a line of news reports, not of a record book), Q69 (since 2022 the RBI goes by the income of the household), Q91 (NCERT counts two phases, other books three), Q179 ("fortuitous" is only near an opposite), Q197 ("Pragmatic" is not a usual name for a structure). Figures: all redrawn (Q1, Q7, Q8, Q12, Q15, Q16, Q19, Q20, Q26, Q31, Q40, Q41, Q50, Q106, Q108, Q112, Q115, Q116, Q124, Q136, Q137, Q139). GK checked on the web: Q52, Q100.
- set02 (3 Oct S2): no key letter changed; all Reasoning, Maths and English answers were solved and agree. Repaired (the key letter stays): Q96 "the youngest recipient of the Padma Vibhushan award in dance in 1984" (Birju Maharaj got it in 1986) → "received the Padma Vibhushan in 1986, one of the youngest"; Q160 choice A "dissiminate that they are different" → "dissiminate the idea that ..." (the spelling error asked for stays); Q173 choice C "pen and ink" → pens and inks (fits "stinks"); Q185 "synonym of the word viable" (an adjective, the key is a noun) → nearest to "viability". Corrected: Q35 choice "x and +"; Q38 quotation marks; Q40 the lost minus sign in the list of signs; Q47 full stops; Q54 "Liquidation Refining" → Liquation; Q55 choices as full sentences; Q59 "Charles Towns" → Townes, "British scientist" → Hungarian-British; Q66 "Gymnosperms"; Q78, Q79 "India's rank in Tokyo Olympic 2020"; Q96 "Ehshan" → Eshan; Q97 "Department,Which"; Q104 "when divides"; Q112; Q117; Q141; Q149 "gm" → g; Q154 "popular seven wonders"; Q168. Completed / reworded: Q2, Q30, Q46, Q48, Q51-53, Q57, Q58 "a way of becoming a citizen", Q62 "mainly" (Kathak also has Krishna themes), Q68, Q69 "of the following", Q71 full name of GAIL, Q72 "average annual", Q73, Q74 "published in 1784", Q75 "In the vertical layers of a forest", Q77 (what I, m and r are), Q82, Q84 "at least", Q87, Q88, Q91, Q93 "of the Delhi Sultanate", Q98 "(for example, in human red blood cells)", Q99, Q101, Q105 "together", Q106 "votes cast", Q107, Q113, Q123 and Q124 value of π, Q108, Q110 "between two candidates", Q111 "solid", Q116, Q120, Q122, Q126, Q131, Q132, Q137, Q140 and Q144 typed, Q142 "Reema's starting point", Q145, Q147, Q151, Q153, Q171 (the word is underlined), Q191-195 blanks numbered (1)-(5) and "a cosmetics-specific" → "a cosmetics-specific search tool" in the passage, Q196-199, Q200 "as used in the passage (fraught with obstacles)". Doubtful, key kept: Q56 (rural cooperatives: line of a textbook), Q85 (textbook line on comparative advantage), Q157 ("arrest" is near), Q159 ("request" is only the nearest opposite of rejoinder), Q164 ("anti-serum" is near), Q194 ("maybe" is possible in speech). Figures: all redrawn (Q4, Q9, Q10, Q11, Q14, Q15, Q19, Q22, Q36, Q46, Q48, Q49, Q105, Q116, Q119, Q127, Q129, Q134, Q143, Q147, Q150). GK checked on the web: Q82, Q96.
- Added with set02: compile.py takes a body line that begins with "S ", "T " or "F " as a marker, also when it is a name ("T is to the north", "S rises"). checks_src.py shows it as "trick line" or "step without body": write "Town T ...", "Type S ...".
