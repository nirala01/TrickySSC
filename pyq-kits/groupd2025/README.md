# RRB Group D 2025 PYQ kit (Level-1)

100 questions, +1 / −1/3, 90 minutes, exam `rrb-group-d`, tier `tier1`, year `2025` for every shift of the cycle (so the site lists them together as "RRB Group D 2025"); heldOn is the real date.
Subjects in the CSVs, exactly, same on EN and HI files: Mathematics (25) / General Intelligence & Reasoning (30) / General Science (25) / General Awareness & Current Affairs (20). Each question takes its subject from the paper's own section. The paper's own question order is kept (the Blackbook papers print Science 1-25, Maths 26-50, Reasoning 51-80, GA 81-100).
Prefix: `rrb-group-d-2025-DD-mon-shift-N`.

## Sets
| Folder | Date | Shift | Prefix | Status |
|---|---|---|---|---|
| set01 | 03 Aug 2026 (9:00-10:30) | 1 | rrb-group-d-2025-03-aug-shift-1 | DONE (100/100) |
| set02 | 03 Aug 2026 (12:45-2:15) | 2 | rrb-group-d-2025-03-aug-shift-2 | DONE (100/100) |
| set03 | 03 Aug 2026 (4:30-6:00) | 3 | rrb-group-d-2025-03-aug-shift-3 | DONE (100/100) |
| set04 | 04 Aug 2026 (9:00-10:30) | 1 | rrb-group-d-2025-04-aug-shift-1 | DONE (100/100) |
| set05 | 04 Aug 2026 (12:45-2:15) | 2 | rrb-group-d-2025-04-aug-shift-2 | DONE (100/100) |
| set06 | 04 Aug 2026 (4:30-6:00) | 3 | rrb-group-d-2025-04-aug-shift-3 | DONE (100/100) |
| set07 | 05 Aug 2026 (9:00-10:30) | 1 | rrb-group-d-2025-05-aug-shift-1 | DONE (100/100) |
| set08 | 05 Aug 2026 (12:45-2:15) | 2 | rrb-group-d-2025-05-aug-shift-2 | DONE (100/100) |
| set09 | 05 Aug 2026 (4:30-6:00) | 3 | rrb-group-d-2025-05-aug-shift-3 | DONE (100/100) |
| set10 | 06 Aug 2026 (9:00-10:30) | 1 | rrb-group-d-2025-06-aug-shift-1 | DONE (100/100) |
| set11 | 06 Aug 2026 (12:45-2:15) | 2 | rrb-group-d-2025-06-aug-shift-2 | DONE (100/100) |
| set12 | 06 Aug 2026 (4:30-6:00) | 3 | rrb-group-d-2025-06-aug-shift-3 | DONE (100/100) |
| set13 | 09 Aug 2026 (9:00-10:30) | 1 | rrb-group-d-2025-09-aug-shift-1 | DONE (100/100) |
| set14 | 09 Aug 2026 (12:45-2:15) | 2 | rrb-group-d-2025-09-aug-shift-2 | DONE (100/100) |
| set15 | 09 Aug 2026 (4:30-6:00) | 3 | rrb-group-d-2025-09-aug-shift-3 | DONE (100/100) |
| set16 | 10 Aug 2026 (9:00-10:30) | 1 | rrb-group-d-2025-10-aug-shift-1 | DONE (100/100) |
| set17 | 10 Aug 2026 (12:45-2:15) | 2 | rrb-group-d-2025-10-aug-shift-2 | DONE (100/100) |
| set18 | 10 Aug 2026 (4:30-6:00) | 3 | rrb-group-d-2025-10-aug-shift-3 | DONE (100/100) |

Source: Blackbook app PDFs ("RRB Group D 2025 Level-1 (CEN 09/2025) - 48 Papers - QMaths"), English only; the ticks are Blackbook's key, not the board's. These are papers of the CEN 09/2025 cycle held from 3 Aug 2026, not of CEN 08/2024 (27 Nov 2025 - 16 Jan 2026).
**Uploader:** `metaFromPrefix` reads year 2025 from the prefix, so heldOn comes out as 2025-MM-DD. In step 2 of batch-uploader.html set heldOn to the real date (2026-08-03 for set01-03, 2026-08-04 for set04-06, 2026-08-05 for set07-09, 2026-08-06 for set10-12, 2026-08-09 for set13-15, 2026-08-10 for set16-18).

## Commands (from this folder)
`python3 kit/checks_src.py setNN`, `python3 kit/build_shift.py setNN PREFIX`, `python3 kit/checks.py setNN PREFIX` (must print "errors: none"), `python3 setNN/figs.py` (figures), `python3 kit/figdocx.py setNN PREFIX "title"`.

## Format
`src_*.txt`: `[Qn]`, `EN:`, `HI:` (`||` = new line in the stem), `A:`-`D:` as `english | hindi` (one text = both), `ANS:`, `META: section;chapterId;difficulty;concept` with section M / R / S / G and chapterId from kit/valid_chapters.txt (quant.* for M, reason.* for R, ga.* for S and G).
`sol_*.txt`: every line `English ¦ Hindi`. Maths / Reasoning: `S step title` then body lines, at least 3 steps, then `T trick`. Science / GK: `- point` x3+, `F exam fact` x2+, `T trick`. Never name an option by its letter in a solution (checks.py catches "option A" / "विकल्प A"); build_shift.py adds the verdict line. A body line must not start with "S ", "T ", "F " or "- " (it would be read as a marker; write "Hence S is ..." instead).
Figures in `setNN/fig`: `Qn_stem.png` (question, with `[FIGURE-BASED] ` at the start of EN and HI), `Qn_opt1..4.png`, `Qn_sol.png` (solution figure; required for quant.mensuration, quant.geometry and reason.direction-distance). tools/solfig.py draws pies, solids, sectors and direction paths; tools/cutlib.py cuts figures from page PNGs.
tools/blackbook: key.py (ticks from the green boxes), ext.py (English stems and options) and comp.py (joins them with the Hindi and solutions you write in WORKDIR/hiN_a..d.txt and writes src_/sol_ files); run them in this order, usage is at the top of each file. Maths set as pictures comes out empty: read the page image and give it with EN: and O:.
tools/digital (from the UPSI kit) is for digital response sheets, if any come.

## Doubtful keys
- set01: no key changed. Q93 stem: "in 2026" dropped (SACHET was built earlier; 2026 is only the news date). Q11 (sulphide ores: Zn, Fe, Pb in the middle; Cu, also a sulphide ore, is lower). Q12 (key A is the best of four loose statements). GA Q81-Q100 checked against news reports (Q85 Mumbai 17 Feb 2026, Q87 London 26 Oct 2026, Q88 Alcaraz, Q89 TARA 7 May 2026, Q90 TVK 108 seats, Q99 MP Sports Dept); Q82, Q84, Q91, Q92, Q95, Q98 kept as Blackbook's key.
- set02: no key changed. The PDF text layer puts the tick of Q62 and Q66 on the wrong line (it reads A); the page image ticks B (306, 310), which our solving confirms. Q89 printed "Operation Parhar" (Punjab Police's Operation Prahaar against gangs). Q84 (Gurindervir 10.09 s, 23 May 2026), Q85 (Sabalenka), Q93 (WB Annapurna Yojana, 3 June 2026), Q100 (Jesse Jackson, 17 Feb 2026) checked against news reports; Q81, Q86, Q88, Q92, Q94, Q98 kept as Blackbook's key.
- set03: one key changed: Q43 (source B 80/√3; the balloon is above the tower top, so height above A = 40/√3 + 40√3 = 160/√3, C). Q97 stem as printed mixes "Winter World University Games" with the Winter Olympics; reworded to the 2026 Winter Olympics (Norway). Q8 and Q77: the text layer misplaces the tick; the page image ticks B and A, which solving confirms. Q82 (A.N. Das, 1 May 2026), Q89 (9.37%), Q93 (Mundra, 6,008 cars) checked against official and news sources; Q84, Q88, Q96, Q98 kept as Blackbook's key.
- set04: no key changed. Q30 stem corrected: printed 120° sector does not make a cone of radius 9 cm with slant height 15 cm; changed to 216° (answer 216π unchanged). Q5 key "Fighting Inflammation" is the best of the four (WBCs fight infection). GA checked against official and news reports: Q81 (17 May 2026), Q82 Shirdi, Q85 PMEGP, Q90 Umroi, Q94, Q95 (99th Ramsar site), Q98 six months, Q100; Q83, Q84, Q86-Q89, Q91-Q93, Q96, Q97, Q99 kept as Blackbook's key.
- set05: no key changed. Q3 is the textbook equation (zinc with nitric acid does not normally give hydrogen; said in the solution). Q16: the printed wrong choice "air pushing the rocket forward" is loose; the key stays (both forces on the book side act downward). GA checked: Q87, Q89, Q90, Q92, Q94, Q96, Q99; the rest kept as Blackbook's key.
- set06: no key changed. Q77 option D reworded (it was printed "together NOT sufficient, but neither alone is sufficient"). Q82 name completed (Habtom Samuel). Q90 stem: "In April 2026" dropped, as in set01 Q93. Q98 stem: "recurve team" and "stage 2" added. GA checked: Q82, Q85, Q89, Q91, Q98, Q99; the rest kept as Blackbook's key.
- set04-06: every tick was read from the green box in the page (not from the text layer), and all Maths and Reasoning answers were solved and agree with it.
- set07: no key changed. Q2 stem: "(by mass)" added. Q89 stem: "SSF World Cup" corrected to ISSF and the grammar set right. GA checked against official and news reports: Q82, Q86, Q89, Q90, Q91, Q93, Q94, Q95; the rest kept as Blackbook's key.
- set08: one key changed: Q46 (source D 3√3/17; tan A = 3/4 gives √(1 + 10/17) = √(27/17) = 3√(3/17), which is C). Q1 stem: the 3 : 1 ratio added (the average cannot be found without it). Q90 stem: "In 2026" dropped (the AIIMS Jammu Gen Z Post Office opened on 17 Dec 2025). Q93 stem: "the area around" added (the zone is around the sanctuary). GA checked: Q90, Q92, Q93, Q95, Q97, Q99; the rest kept as Blackbook's key.
- set09: no key changed. Q49 is cut off at the right edge of the page; the full text was read from the image inside the PDF (sides 26√3 m and 24√3 m, √3 = 1.732). Q3 and Q83 stems: grammar / month made clear. GA checked: Q82, Q83, Q94, Q97; the rest kept as Blackbook's key.
- set07-09: every tick was read from the green box in the page, and all Maths and Reasoning questions were solved; only set08 Q46 differs.
- set10: no key changed. Q29: the correct value is 65.448, i.e. 65.4; the printed choice D said 65.5 and was corrected to 65.4 (key stays D). Q81 stem: "during 2026" changed to "appointed in May 2026", because Gobardhan Das and Rajiv Gauba were also named Full-time Members on 24 April 2026 (Joram Aniya: 2 May 2026). Q17 choice A: "from air to water" changed to "between air and water" (the light comes out of the water). Q50 is cut off at the right edge of the page; pi = 22/7 gives the keyed answer. GA checked: Q81, Q83, Q86, Q92, Q98, Q99; the rest kept as Blackbook's key.
- set11: no key changed. Q1: "always greater" is the best of the four (protium has A = Z; said in the solution). Q43: the printed class chart adds up to 90% only; "Others 10%" was added in the redrawn figure (the answer does not use it). Q50: sin + cos = √3 is not possible for a real angle; kept as an algebra question, said in the trick. GA checked: Q82, Q83, Q87, Q92, Q96, Q97, Q98, Q99; Q93 (livelihood) is Blackbook's key, the guidelines' release was checked but not this point; the rest kept as Blackbook's key.
- set12: no key changed. Q86 stem reworded (he went in June 2025 and stayed 18 days, into July). Q90 stem: "26th" dropped. GA checked: Q82, Q91, Q94, Q98, Q99; the rest kept as Blackbook's key.
- set10-12: every tick was read from the green box in the page, and all Maths and Reasoning questions were solved and agree with it.
- set13: no key changed. Q48 is cut off at the right edge of the page; the full text was read from the image inside the PDF. Q33: z = 0.697, nearest choice 0.69. Q10: Protista is right for Haeckel's three kingdoms (said in the solution). Q56 stem: grammar. GA checked against official and news reports: Q83, Q87, Q92, Q94, Q97, Q98, Q99, Q100; the rest kept as Blackbook's key.
- set14: no key changed. Q20 stem: "homogeneous mixture" added, because a colloid (also a choice) passes through ordinary filter paper too. Q97 stem: Egypt was named host in May 2026 (the event was in October). Q98: the ice leg was in Ladakh, the snow leg at Gulmarg, J&K (said in the solution). GA checked: Q83, Q85, Q94, Q95, Q97, Q98, Q100; the rest kept as Blackbook's key.
- set15: no key changed. Q81 stem: "2026 operational expansion" changed to the launch date 29 October 2024. Q84 stem: "In February 2026" dropped (the 15 companies were already named in 2025). Q86 stem: "was/will be" and the year dropped. Q100 stem: "In a historic first" changed to "In a rare move" (Sofia hosted it in 1985). Q23: at ground level the trade winds blow towards the equator; the key is about heating (said in the solution). GA checked: Q84, Q85, Q87, Q88, Q90, Q91; the rest kept as Blackbook's key.
- set13-15: every tick was read from the green box in the page, and all Maths and Reasoning questions were solved and agree with it.
- set16: one key changed: Q62 (source B, 4 km to the east; the path ends 4 km east of A, so he must drive 4 km to the west, A). Q82 stem: "domestic enforcement or emergency branch" reworded to "service". Q91 stem: "published" changed to "released" (first published earlier, released in March 2026). Q98 and Q100 stems: tense / grammar. GA checked against official and news reports: Q82, Q84, Q86, Q90, Q91, Q97, Q99; the rest kept as Blackbook's key.
- set17: no key changed. The PDF text layer runs Q48's "(Use pi = 22/7 ...)" line as a picture; it was added from the page. Q35 stem: grammar. Q22: the absolute refractive index is against vacuum; air is taken as vacuum (said in the solution). Q97 stem: "Division" added (the TOPS Division was restructured). GA checked: Q84, Q96, Q97, Q99, Q100; the rest kept as Blackbook's key.
- set18: no key changed. Q81 and Q82 both have Mammootty as the answer, as printed. Q44 stem: wording made clear (the second train is the faster one). Q91 stem: "journalists" changed to "Indians" (Anand RK is an illustrator). Q94 stem: the official name Bharat Audyogik Vikas Yojana used. Q96: the Bill was defeated on 17 April 2026 (said in the solution). GA checked: Q86, Q87, Q91, Q92, Q93, Q96, Q100, and for Q94 the scheme and its date; the rest kept as Blackbook's key.
- set16-18: every tick was read from the green box in the page, and all Maths and Reasoning questions were solved; only set16 Q62 differs.

## Next
Sets 01-03 are the three 03 Aug 2026 shifts, sets 04-06 the three 04 Aug 2026 shifts sets 07-09 the three 05 Aug 2026 shifts, sets 10-12 the three 06 Aug 2026 shifts sets 13-15 the three 09 Aug 2026 shifts and sets 16-18 the three 10 Aug 2026 shifts. One chat can take three PDFs (one day) at a time; the next set is set19. The source collection has 48 papers; the next set needs its PDF attached in a new chat (PDFs are not kept in the repo). Before trusting a tick, check the page image wherever an option wraps to two lines: the text layer often puts the tick on the wrong option.
