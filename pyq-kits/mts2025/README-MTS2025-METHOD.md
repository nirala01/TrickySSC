# SSC MTS 2025 PYQ kit — lives in the repo (no download needed)

Get it at the start of every chat (git clone works from the shell; github.io / raw URLs may be blocked):

    git clone --depth 1 --filter=blob:none --sparse https://github.com/nirala01/TrickySSC /home/claude/tssc-kit
    git -C /home/claude/tssc-kit sparse-checkout set --no-cone /pyq-kits/mts2025/
    K=/home/claude/tssc-kit/pyq-kits/mts2025
    mkdir -p /home/claude/w && cp -r $K/common /home/claude/w/ && cd /home/claude/w
    pip install --break-system-packages -q pymupdf python-docx matplotlib

Source data (all 16 shifts, English only, with keys) — split into src/<dd>-<mon>-s<n>.json:

    GIT_LFS_SKIP_SMUDGE=1 git clone -q --depth 1 --filter=blob:none --sparse https://github.com/akarohitmishra/repeatermock-subjectwise-db /home/claude/rm
    git -C /home/claude/rm sparse-checkout set SSC-MTS
    python3 common/fetch_src.py /home/claude/rm /home/claude/w/src

At the end of every chat: mark the shift `done` in SHIFTS.md, add its line under "## Done", copy the paper's
data.py / sol_en.py / hi.py / solfig.py to example-<dd>-<mon>-shift-<n>/, and (Ashish's standing yes) commit + push ONLY
pyq-kits/mts2025/ to main. End the reply with the ready-to-copy prompt for the next `todo` shift.

## Source facts
- GitHub JSON (repeatermock, copied from Testbook): question, options, `correct` (1-4), `chapter`, Testbook `solution`
  (DO NOT COPY — write our own). Paper order: Q1-20 Maths (MATH n 1-20), Q21-40 Reasoning (REAS), Q41-65 GA (GK 1-25),
  Q66-90 English (ENG 1-25). `common/srckey.py` maps it.
- The JSON text has broken KaTeX (`{ km}`, `sqrt 3`, `overline 72`, `times`, `div`, `\%`) and some stems are CUT
  (e.g. 04 Feb S3 Q29 ended in `<span c`); the RC passage is MISSING. So data.py types ALL 90 stems/options cleanly
  (instruction || content, [BR] line breaks, KaTeX \( \) for maths, padded ratios/analogies KaTeX-wrapped for B1).
- The Testbook PDF (Ashish uploads it; links in SHIFTS.md) has the full stems, the passage and the figures. Use
  `pymupdf` text (`page.get_text()`) for stems/passage; its Hindi text layer is garbled, so it is NOT used.
- Hindi: Ashish chose (2026-11-26) that Claude writes its own Hindi for Q1-65 (no SSC Hindi source). Q66-90 stay
  English in the HI files (identical rows, the assembler reuses the EN objects).
- Year: `year = 2025` (the exam cycle). The prefix `ssc-mts-2025-<dd>-<mon>-shift-<n>` makes batch-uploader guess the
  held-on date as 2025-<mm>-<dd>; ASHISH MUST SET THE DATE TO 2026-02-<dd> in the uploader table.

## Figures (common/figs.py)
- DI charts (pie / bar): REDRAW our own clean chart with matplotlib from the values in the PDF picture (FIGSRC
  'pie_pct' / 'pie_deg' / 'bar'). Read the values from the PDF image itself — the repeatermock solution tables can
  differ (04 Feb S3 Q5: JSON said A108/B72/C72/D48/E60, the PDF picture shows A72/B144/C108/D12/E24; same answer).
- Figure reasoning (analogy, series, mirror, paper folding …): FIGSRC ('pdf', stem_xref, [opt xrefs]) — the raster is
  pulled from the PDF with `doc.extract_image(xref)` and thresholded (THRESH 185) to pure black/white so the Testbook
  watermark vanishes. Find xrefs with `page.get_image_info(xrefs=True)`; xref 94-style images that repeat on every page
  are the watermark. Each option appears twice (EN/HI columns) — take the four distinct xrefs in A-D order.
- The Testbook PDF can reuse a WRONG image (04 Feb S3: Q7 batsman chart = Q6's vehicle chart). Then rebuild the chart
  with the values the solution/question fix and our own values for the rest, keep the key, and report it.
- When the PDF is read through Claude in Chrome (the shell cannot fetch cdn.testbook.com): in the PDF tab use pdf.js
  (`getOperatorList()` → `paintImageXObject` names → `page.objs.get(name).bitmap`), draw each picture on a canvas, threshold at
  185, pack to 1 bit per pixel, deflate (`CompressionStream`), base64, put the string in a `<pre>` and read it with
  get_page_text (~5 KB for 12 pictures). Save the PNGs in pNN/raw/ and use FIGSRC ('png', 'raw/qNN_stem.png', [4 option pngs]
  or None); keep raw/ in the example folder. Look at the charts in a screenshot of the canvases to read their values.
- Line chart: FIGSRC ('line', [(label, value)...], ylabel) — our own clean redraw, value written at each point.
- Double bar graph: FIGSRC ('bar2', [(label, v1, v2)...], ylabel, (name1, name2)) — white + grey bars with a legend.
- docx: title `SSC MTS 2025 – DD Mon 2026 – Shift n – Figures`, then `Q.N`, `[figure]`, picture, `Figure 1..4` + picture.

## Difficulty tags, Short trick and solution figures (Ashish, 2026-11-29 — as in the SSC CGL Tier 2 mocks; EVERY shift)
- DIFFICULTY: data.py ends with `DIFF = dict(easy=[...], hard=[...])`; every other question is `moderate`. assemble.py writes it
  to the `difficulty` column of both question CSVs (the uploader and the app read `easy` / `moderate` / `hard`). Grade each
  question on its own for an MTS candidate: easy = one direct step or a very common fact; moderate = two or three steps or a
  standard-book fact; hard = long working, a trap, or a fact few know. Rough shape of a paper: about a third easy, half
  moderate, the rest hard — a sanity check only, never a quota. Grade all shifts with the same eye.
- SHORT TRICK (Maths, Q1-20): sol_en.py ends with `ST = {1: r"...", … 20: r"..."}` and hi.py with `HST = {...}`. Each is 2-4
  short sentences that reach the answer the fast way, and the LAST sentence states the answer. assemble.py puts it first in the
  explanation as `<div class="sol-section"><strong>Short trick</strong></div><div class="sol-line">…</div>` (HI heading
  “शॉर्ट ट्रिक”); tssc-shorttrick.js on the site and SolutionBody in the app turn it into the yellow box, one arrow line per
  sentence, last line bold. So: end every sentence with a full stop / danda, no “i.e.”/“e.g.”, no padded colon outside
  KaTeX, no option letters. The `trick` column (the one-line “Quick Trick” panel) stays as before. Not for Q21-90.
- SOLUTION FIGURES: for every Maths question where a picture helps (geometry, mensuration, and figure questions whose
  solution adds angles or a construction line) write a function `qNN(F)` in pNN/solfig.py using common/solfig.py (seg, dash,
  poly, rect, circle, angle, right, tick, mid, text, pt). Given values black, values found in the solution blue (F.B),
  construction lines dashed. NO WORDS in a figure — EN and HI share the picture — only point names, numbers, units, symbols.
  figs.py draws fig/qNN_sol.png and adds it to the figures docx under a `Solution:` line after the question’s own figures
  (a question with only a solution figure gets `Q.N`, `Solution:`, picture). The uploader stores it as `solutionImage` and
  only warns that the docx has a figure for a question the CSV does not mark as a figure question — that warning is expected.
  A shift with no figure questions still gets a figures docx when it has solution figures. LOOK at every solution figure.

## Per paper (folder pNN with data.py, sol_en.py, hi.py, solfig.py, src.pdf if figures)
1. Write pNN/data.py (copy the example: META with prefix/src, FIG, FIGSRC, T for all 90, PASSAGE + PASSAGE_TEXT,
   CONCEPT, CHAPTER, FIXES, DIFF). Solve EVERY question yourself first; carry the key; fix misprints per the rules below.
2. `python3 -W error::SyntaxWarning common/build_txt.py pNN && python3 common/check_txt.py pNN/out/<prefix>-questions-EN.txt pNN/data.py`
3. `python3 common/figs.py pNN && python3 common/check_docx.py pNN/out/<prefix>-figures.docx pNN/out/<prefix>-questions-EN.txt pNN/data.py`
   (skip both only when FIG = {} AND there is no solfig.py; then there is no docx). Write pNN/solfig.py before this step.
   LOOK at every figure PNG, the solution figures too.
4. Write pNN/sol_en.py (M: Q1-40 (raw, trick); G: Q41-65 (raw, facts, trick); E: Q66-90 (context, {option: note}, trick))
   and pNN/hi.py (HQ: Q1-65 (stem_hi, {EN option: HI option}); HM: Q1-40; HG: Q41-65). Add ST (sol_en.py) and HST (hi.py)
   for Q1-20.
5. `python3 -W error::SyntaxWarning common/assemble.py pNN && python3 common/checks.py pNN && python3 common/controls.py pNN`
   → checks PASS, controls 55/55. Then READ the assembled text.
6. `bash common/package.sh pNN` → /mnt/user-data/outputs/<prefix>.zip (one folder: 4 CSVs, then .txt, then docx).

## Ashish's standing rules
- Maths and Reasoning solutions: AT LEAST 4 `Step`/`चरण` headings. GA: AT LEAST 5 bullets + Exam Facts / अतिरिक्त तथ्य
  (the checker wants 3 facts). English: 2-3 context bullets + one bullet per option (opt_bullets). Check every fact.
- Never change the key letter. Fix misprinted options to the intended word, replace an option so only the key is right,
  reword a wrong/ambiguous stem so the official key becomes right, complete a cut stem from the PDF — list every change.
- No option letters in Q1-65 solutions (SSC shuffles options). No Devanagari in EN files or inside \( \). ₹ not Rs.
- Chapter ids from common/chapters.py (same list as batch-uploader.html); fewer than 3 `.other`.
- Upload: Ashish drops the zip's files into batch-uploader.html himself (and fixes the held-on date), then runs
  "Build SSC MTS PYQ page".

## Done
- 04 Feb 2026 Shift 3 — built 2026-11-26 (figures Q4–Q7 redrawn charts, Q31/Q32 PDF rasters). Fixes: Q7 chart missing
  in both sources (PDF repeats Q6's graph) — rebuilt with Y3 10000, Y6 12000, Y7 11000 from the solution and our own
  Y1 9000, Y2 8000, Y4 13000, Y5 9500, key Y7 kept; Q5 chart from the PDF picture; Q29 cut stem completed from the PDF;
  Q61 "total decentralisation" → "total denationalisation"; Q69 option D "volatility" → "volatelity" (the misspelt
  underlined word); Q70 option D "Ignoreamus" → "Ignoramus" (two misspelt options); Q86–90 passage from the PDF;
  bare-expression stems Q1–3, Q18 given "Find the value of the following expression." All 90 keys agreed when solved.
- 05 Feb 2026 Shift 1 — built 2026-11-29 (no figures). The PDF was read through Claude in Chrome (open the SHIFTS.md link in a
  tab, `fetch(location.href)` → pdf.js `getTextContent()`), which also gives all 90 keys to compare. Fixes: Q3 fourth option
  “130” from the PDF (GitHub data had 3 options); Q33 cut stem completed (WSR280 : ? :: ACZ120 : ZAW480 :: YXV310 : XVS670);
  Q4 stem reordered; Q34 “Daintly” → “Dainty”; Q40 “acodemic” → “academic”; Q50 opening quote; Q81 “antisocial factors” →
  “antisocial elements”; Q56 option B “Interest of National debt” → “Salaries of government employees” (the original is also
  classed as a transfer payment in many texts — Ashish to confirm or revert); Q86–90 passage from the PDF; bare-expression
  stems Q1–3, Q15–18 given “Find the value of the following expression.” All 90 keys agreed (own solving, GitHub key, PDF key).
- controls.py: the three anchors tied to the 04 Feb paper (Q77 “English”/“passive”, Q10 option A digit 1) now pick a fitting row.
- 05 Feb 2026 Shift 2 — built 2026-11-28 (figures: Q1 pie and Q2 double bar redrawn; Q19, Q20 geometry and Q32, Q33 figure
  analogies as PDF rasters pulled through Claude in Chrome). Fixes: Q1 and Q2 charts from the PDF pictures (A 20/B 15/C 5/D 25/E 35;
  P 100/200, Q 80/120, R 120/150, S 30/100, T 50/100) — the GitHub solution tables differ, same answers; Q18 mixed fractions
  restored; Q12, Q13 ₹ added; Q34 “Addictim” → “Addiction”; Q68 the PDF prints options B and D both as “Acquaintance” — B kept as
  “Aquaintance” (GitHub data); Q85 “$1” → “S1”; opening quotes in Q48, Q50, Q51, Q57; Q86–90 passage from the PDF.
  All 90 keys agreed (own solving, GitHub key, PDF key).
- 05 Feb 2026 Shift 3 — built 2026-11-29 (figures: Q5 pie and Q6 bar redrawn; Q19, Q20 geometry and Q30 figure analogy as PDF
  rasters pulled through Claude in Chrome). Fixes: Q5 and Q6 charts from the PDF pictures (A 72°/B 144°/C 108°/D 12°/E 24°;
  A 120/B 150/C 100/D 180/E 130); Q16 mixed fractions, Q17 fraction with powers and Q18 square roots restored; Q9, Q10, Q60 ₹;
  Q26 has no starting weekday in the paper (solved from the calendar, 21 Sep 2018 = Friday); Q70 “bold word” → underlined;
  opening quotes in Q49, Q54, Q55; small grammar tidy-ups in Q41, Q43, Q44, Q47, Q64, Q66; Q86–90 passage from the PDF; bare-expression
  stems Q1–4, Q16–18 given “Find the value of the following expression.” All 90 keys agreed (own solving, GitHub key, PDF key).
- Chrome tips (05 Feb S3): returning PDF text straight from javascript_tool can be blocked — put it in a `<pre>` and use get_page_text
  (as for the pictures). Screenshots show Chrome’s own PDF viewer, not the canvases, so look at the decoded PNGs in the shell instead.
- 06 Feb 2026 Shift 2 — built 2026-11-28 (figures: Q1 line chart, Q2 and Q3 pies redrawn; Q19, Q20 geometry and Q38, Q39 figure
  series as PDF rasters pulled through Claude in Chrome). KEY CLASHES — the Testbook key (same in the PDF and the GitHub data) is
  wrong for three questions, so the option contents were swapped to keep the key letter: Q5 (14 : 13 gives ₹2,800; A and C texts
  swapped, key C), Q6 (135 × 0.8 = 108, so y = 0%; A and D texts swapped, key A), Q39 (rotation rule gives the picture printed at B;
  pictures A and B swapped, key A) — Ashish to confirm. Other fixes: charts from the PDF pictures (180/150/135/190/65/115;
  S1 22/S2 12/S3 18/S4 28/S5 20; H1 54°/H2 144°/H3 36°/H4 72°/H5 54°); Q10–Q12, Q16 roots and powers restored; Q67 option D kept as
  “Facination” (the PDF prints “Fascination” twice); Q83 “Grohol sky” → “Groholsky”; Q88 option C cut — completed “the emotional
  ones”; Q89 “mentally healthy individuals” → “individuals in mental health care”; Q28 uses \gt (added to the checks.py whitelist);
  Q86–90 passage from the PDF. The other 87 keys agreed (own solving, GitHub key, PDF key).
- Chrome tips (06 Feb S2): work out the picture order from the page positions (track save/restore/transform to get each image’s
  CTM), not from the resource names; a repeatermock image URL opened in its own tab can be seen with a screenshot/zoom, which
  settles which picture the source calls option 1. Send the line-art pictures and the charts as two separate deflate+base64 blobs
  (about 6–8 KB each) and compare a string hash on both sides before decoding.
- 2026-11-29 — difficulty tags, Short trick (Q1-20) and solution figures added to the kit and to the four shifts built so far
  (05 Feb S1, S2, S3 and 06 Feb S2; their example folders now carry DIFF, ST, HST and solfig.py). Nothing else in those shifts
  changed: questions, options, keys, old solution text and the `trick` column are byte-identical. Solution figures: 05 Feb S1
  Q6, 7, 8, 9, 11 (it now has a figures docx); 05 Feb S2 Q16, 17, 19, 20; 05 Feb S3 Q19, 20; 06 Feb S2 Q4, 13, 15, 16, 19, 20.
- 06 Feb 2026 Shift 3 — built 2026-11-29 (figures: Q1, Q2 pies, Q3 bar and Q4 double bar redrawn; Q19, Q20 geometry, Q29, Q30 figure
  analogies and Q38, Q39 figure series as PDF rasters pulled through Claude in Chrome; solution figures Q19, Q20). Fixes: charts from
  the PDF pictures (P 15/Q 25/R 12/S 25/T 23; B1 20/B2 12/B3 15/B4 18/B5 35; C1 80/C2 100/C3 90/C4 70/C5 110; D1 100/120, D2 200/180,
  D3 140/160, D4 80/120, D5 120/140); Q42 option B “13%” as in the PDF (GitHub data “11.8%”, the older NCERT figure — same key);
  Q10 mixed fractions, Q12, Q14 surds, Q16 squares restored; Q7, Q8 ₹; Q18 “prime natural numbers” → “prime numbers”; Q28 “facing
  opposite to the centre” → “facing away from the centre”; Q41 “gas-in-solid (solid foam)”; Q87 D “comunication” → “communication”;
  Q86–90 passage from the PDF; bare-expression stems Q12, Q14, Q16 given “Find the value of the following expression.”
  All 90 keys agreed (own solving, GitHub key, PDF key).
- Chrome tips (06 Feb S3): Q1–Q4 chart values are easiest to read from Chrome's own PDF viewer — type the page number in its toolbar
  and zoom the screenshot; the figure rasters still go through pdf.js → 1-bit → deflate → base64 with a hash per 100-char line.
- 09 Feb 2026 Shift 1 — built 2026-11-29 (no figure questions; solution figure Q9). PDF text read through Claude in Chrome (pdf.js loaded
  with `import()` from cdnjs inside the PDF tab, text put in a `<pre>` and read with get_page_text); all 90 PDF keys = GitHub keys = own
  solving. Fixes: Q5 option A “66.73%” → “66.74%” (66.737%); Q12 fractions from the GitHub data (PDF text shows “84108”); Q45 option D
  “Himachal Pradesh” → “Kerala” (Jhanjhar is also listed for HP in some lists; key Jharkhand kept); Q48 option C “Liquefied petroleum gas”
  → “Argon gas” (LPG is also a vehicle fuel; key CNG kept); Q50 stem reworded to the women’s share of candidates (797 of 8,337 ≈ 10%);
  Q54 closing quote; Q65 “musicians” → “musician”; Q82 “headache” → “head ache”; Q84 cut stem completed from the PDF (stray “?” before
  “Ummalido” dropped); Q27 premise (27 May 2024 as Sunday) kept as a supposition; small grammar tidy-ups; Q86–90 passage from the PDF.
- 09 Feb 2026 Shift 2 — built 2026-11-29 (figures: Q3, Q4 line charts, Q5 pie, Q6 bar and Q7 double bar redrawn; Q20 geometry and Q31, Q32
  figure analogies as PDF rasters; Q49 instrument photo (Sindhi Sarangi) as a greyscale picture — the first GA figure question, so
  check_docx.py now allows a stem-only picture in Q41–65; solution figures Q18, Q20). Chart values from the PDF pictures (AG 254/268/302/
  356/384; CR 74/96/79/60/76/75; A 90°/B 72°/C 54°/D 36°/E 54°/F 54°; P 70/Q 65/R 80/S 60/T 75; S1 100/80, S2 120/160, S3 180/100,
  S4 60/120, S5 140/200). Fixes: Q32 stem shows only five symbols in figures 1 and 3 (same in the repeatermock copy) — key kept, only it
  keeps the clockwise-shifted ring; Q41 reworded to “new undertakings … only by the State” (IPR 1948, ship building and telephones);
  Q55 “autobiography” → “a book written by”; Q57 “Kamayni” → “Kamayani”; Q42 “in the Krishna valley” added; Q70 option A “musician” →
  “musician’s”; Q86, Q88 options tidied; passage: duplicate “John Wain” removed, “class Origins” → “middle-class origins” (Q89 key);
  Q4 ₹; Q9, Q10, Q12 maths restored; Q86–90 passage from the PDF. All 90 keys agreed (own solving, GitHub key, PDF key).
- Chrome tips (09 Feb S2): a greyscale photo goes through as 2-bit Floyd–Steinberg (4 levels, 4 px per byte, deflate + base64, ~4 KB for
  120×213); crop off any caption strip baked into the picture. Chart values read from Chrome's own PDF viewer (page box + scroll + zoom).
- 09 Feb 2026 Shift 3 — built 2026-11-29 (figures: Q3 line chart, Q4 and Q5 pies, Q6 bar redrawn; Q18–Q20 geometry and Q30–Q32 figure
  analogies as PDF rasters; Q62 cricket umpire photo (decision change) as a picture; solution figures Q8, Q18, Q19, Q20). Chart values from
  the PDF pictures (ST 65/126/135/148/165/95; S1 54°/S2 126°/S3 72°/S4 36°/S5 48°/S6 24°; P1 20/P2 10/P3 15/P4 12/P5 43%; M 800/950/600/700/850).
  KEY CLASHES (PDF key = GitHub key, both wrong): Q31 — the rule keeps the inner diamond, but key picture 3 has a square (same as picture 2);
  pictures 3 and 4 swapped, key C kept. Q61 — women’s artistic gymnastics has 4 apparatus (Testbook’s own solution says 4, its key says 8);
  option texts B and D swapped (2, 8, 6, 4), key D kept — Ashish to confirm both. Other fixes: Q34 cut stem (PDF drops ADW80) restored from the
  GitHub data; Q56 statements made exact (“around the Earth/Sun”, “(nearly) uniform”); Q41 “Aybak” → “Aibak”; Q83 “San Felipet” → “San Felipe”;
  Q72 “Savory” → “Savoury”; Q64 options as 6th/14th/18th/8th; Q2, Q8–Q10, Q12, Q13 maths restored; Q86–90 passage from the PDF.
  The other 88 keys agreed (own solving, GitHub key, PDF key).
- Chrome tips (09 Feb S3): page.objs.get(name, callback) can hang inside a loop — wrap it in a Promise with a 1.5 s timeout (g_ names come
  from commonObjs). get_page_text trims a trailing space at the end of a 100-char line: on a line-hash mismatch, retry with a leading space.
- 10 Feb 2026 Shift 1 — built 2026-11-29 (no figure questions; solution figure Q9, the 15–20–25 right triangle). PDF text read through Claude in
  Chrome (pdf.js via `import()` from cdnjs, text in a `<pre>`, get_page_text); all 90 PDF keys = GitHub keys. KEY CLASH: Q33 — the two example
  pairs used different letter orders (TFK → HCQ, UZX → WUR) and key C “LSR84” broke the ×2 number rule (148 ÷ 2 = 74); first pair made
  “TFK89 : CHQ178” (letters −3, order 2nd-3rd-1st) and option C → “LSR74”, key C kept — Ashish to confirm. Other fixes: Q55 option A “918” →
  “927” (918 is also quoted for 2011; key 919 kept); Q54 “Indian Councils Act 1891” → “1892”; Q51 “two-thirds surface” → “most of its surface
  (about 71%)”; Q44 stem fitted to the singular options; Q3 ₹; Q11, Q12, Q15, Q18 maths restored; Q67, Q68, Q81 underlining; Q86–90 passage
  from the PDF. The other 89 keys agreed with own solving.
- 10 Feb 2026 Shift 2 — built 2026-11-29 (figures: Q3, Q4 line charts, Q5 pie, Q6, Q7 bars redrawn; Q19, Q20 geometry and Q31, Q32 figure
  analogies as PDF rasters; Q58 "bowled" photo (2-bit greyscale); solution figures Q19, Q20). Chart values from the PDF pictures (I 45/42/56/50/38;
  CR 74/96/79/60/76/75; A 12/B 10/C 15/D 14/E 31/F 18%; A 120/B 150/C 110/D 180/E 140; A 660/B 960/C 770/D 1125/E 990/F 600). KEY Q17: the GitHub
  copy keys C (P = 2), the PDF key B (P = 3, 38 not divisible by 4) is right — KEY_FIX {17: 'B'}. Fixes: Q41 option A "1957" → "1956" (Ministry of
  Coal: NCDC set up 1956); Q64 "in Asia" dropped and China/Russia → Japan/Sri Lanka (Russia and China hold larger reserves than India by USGS
  figures; key India kept) — Ashish to confirm; Q65 "is" → "was" (Zakir Hussain died Dec 2024); Q66 "apron strings"; Q90 option D (copy of Q86 D)
  replaced; Q20 picture had question text baked into its top strip (cropped); Q4, Q7 ₹; Q9 fractions with √35.97, Q12 fractions restored; Q13, Q14
  tables row by row; Q34 solved by reverse-then −3, −2, −1 (the −5, −2, +1 rule gives UTU120, not an option); Q86–90 passage from the PDF.
  The other 89 keys agreed (own solving, GitHub key, PDF key).
- Chrome tips (10 Feb S2): one 1-bit blob (12 line-art pictures, ~5.8 KB base64) + one 2-bit photo blob (~1.2 KB) with a 100-char line hash went
  through get_page_text cleanly in a single read.
- 10 Feb 2026 Shift 3 — built 2026-11-30 (figures: Q3 line chart, Q4 and Q5 pies, Q6 bar redrawn; Q19, Q20 geometry and Q30–Q32 figure
  analogies as PDF rasters; Q61 wicket-keeper and Q62 basketball-hoop photos (2-bit greyscale, text strip cropped off Q62); solution
  figures Q8, Q17, Q19, Q20). Chart values from the PDF pictures (ST 65/126/135/148/165/95 — same chart as 09 Feb S3 Q3; P 10/Q 20/R 18/
  S 12/T 30/U 10%; A 54°/B 36°/C 108°/D 72°/E 60°/F 30°; A 60/B 90/C 75/D 65/E 80). KEY Q50: the PDF key C (4) is wrong — meristematic
  tissues are of 3 types by position; GitHub key B kept (no KEY_FIX needed). Fixes: Q31 options C and D were the same picture in both
  sources — D replaced by a mirror of A (two circles), key C kept; Q69 underlined word was already correct — sentence now has
  “nonchallant”, key B kept; Q15 fourth option “9” from the PDF and stem “can be the value”; Q8 “correct to one decimal place”;
  Q28 “immediate right”; Q43 Aibak; Q41 Khaljis; Q55 census terms; Q9 options as KaTeX with \lt; Q24 “two sets”; Q66, Q67 C tidied;
  Q84 cut stem from the PDF; Q86–90 passage from the PDF. All 90 keys agreed with own solving except Q50 (PDF key).
- Chrome tips (10 Feb S3): solution-figure functions must be named with two digits (q08, not q8) or figs.py skips them; the photo with
  question text baked in (Q61) had a clean HI copy on the same page — use the cleaner of the two copies.
- 11 Feb 2026 Shift 1 — built 2026-11-30 (no figure questions; solution figure Q10, the 6 × 6 square = 3 × 12 rectangle). PDF text read through
  Claude in Chrome (pdf.js via `import()` from cdnjs, text in a `<pre>`, get_page_text); all 90 keys agreed (own solving, GitHub key, PDF key).
  Fixes: Q81 “in this life” → “in this lift”; Q83 cut stem (S1, A–D, S2 missing in the GitHub data) completed from the PDF; Q12 mixed fractions
  restored; Q29 kept as a supposition (2 Jan 2400 is really a Sunday — 1232 days = 0 odd days, key Thursday stands); Q65 “Arjun” → “Arjuna”;
  Q47, Q50, Q56, Q61, Q53, Q66 grammar; Q69, Q80 underlining; Q5, Q8 ₹; bare-expression stems Q1–3, Q13 given “Find the value of the following
  expression.”; Q49 key 95 (NASA's IAU count for 2025; later counts are higher, none in the options); Q86–90 passage from the PDF.
- 11 Feb 2026 Shift 2 — built 2026-11-30 (figures: Q3, Q4 line charts, Q5 pie, Q6 bar and Q7 double bar redrawn; Q18, Q20 geometry and Q31, Q32
  figure analogies as PDF rasters; solution figures Q18, Q20). Chart values from the PDF pictures (I 45/42/56/50/38 — same chart as 10 Feb S2 Q3;
  MT 132/176/214/246/298/321; A 12/B 10/C 15/D 14/E 31/F 18%; Y 78/85/69/74/90; S1 100/120, S2 200/140, S3 80/60, S4 120/140).
  KEY Q5: the PDF key A (168.4) is wrong — B + C + D + F = 57% = 205.2°; GitHub key C kept (no KEY_FIX needed). KEY CLASH Q63 (both sources
  key A “India”): India was in Group A of the 2025 Champions Trophy, Afghanistan in Group B — option texts A and D swapped (Afghanistan now A),
  key A kept — Ashish to confirm. Q18: the PDF picture prints 120° at C but the official answer 100° needs ∠DCE = 140° (Testbook's own
  solution) — the “2” of the lower label redrawn as “4” in raw/q18_stem.png and both angles written into the stem. Other fixes: Q60 option A
  “Agra Fort” (not a tomb) → “Humayun’s Tomb”; Q64 options 1st/2nd/3rd/4th (HI 1ले/2रे/3रे/4थे); Q80 options given “on his flute”; Q87 options
  reworded to answer “why”; Q13 table, Q33, Q34, Q84, Q85 cut stems completed from the PDF; Q9, Q10, Q15, Q16 maths restored; Q19 ₹; Q86–90
  passage from the PDF. Q32's logic is thin (outward arrows only at the top and the right) — key A kept. All other keys agreed (own solving,
  GitHub key, PDF key).
- controls.py: the “chapterId EN vs HI” control set Q45 to ga.polity, which changes nothing when Q45 already is polity (11 Feb S2) — it now
  picks ga.economics in that case.
- Chrome tips (11 Feb S2): page objects list via getOperatorList + CTM tracking gave every picture's page position in one pass; 12 line-art
  pictures as one 1-bit blob (~5.5 KB) and the five charts as one 2-bit greyscale blob (~17.7 KB) both went through get_page_text cleanly with
  a hash per 100-char line, and the charts were read from the decoded PNGs (no screenshot of Chrome's viewer needed).
- 11 Feb 2026 Shift 3 — built 2026-12-01 (figures: Q3 line chart, Q4 and Q5 pies (degrees), Q6 bar redrawn; Q18–Q20 geometry and Q30–Q32 figure
  analogies as PDF rasters; solution figures Q7, Q18, Q19, Q20). Chart values from the PDF pictures (C1 86/C2 89/C3 74/C4 89/C5 73/C6 95;
  S1 54°/S2 126°/S3 72°/S4 36°/S5 48°/S6 24°; M1 54°/M2 120°/M3 72°/M4 36°/M5 78°; Y1 78/Y2 85/Y3 69/Y4 74/Y5 90). All 90 keys agreed (own
  solving, GitHub key, PDF key). Fixes: Q60 option A “Javelin Throw” → “Polo” (a javelin is a spear, so it also uses no stick — two answers),
  key Shot put kept; Q73 options in the past tense (Released …); Q53 “near the south pole”; Q48 “Anekantavada”; Q41 “Amoghavarsha”; Q80 D
  grammar; Q6 “approximately” (7.246%); Q44 ₹ and “machinery and equipment”; Q7, Q9, Q10, Q11, Q13 maths restored (Q9 options B/C from the
  GitHub data — the PDF text drops the recurring bars); Q25, Q26 kept as suppositions (1 Mar 2025 was a Saturday, 30 Jun 2017 a Friday);
  Q32 thin logic (two inner shapes → one symbol) — key kept; Q33, Q34, Q83, Q84 cut stems and Q86–90 passage from the PDF.
- Chrome tips (11 Feb S3): the 18 line-art pictures went as one 1-bit blob (~8.9 KB base64, hash per 100-char line, clean first read);
  instead of a 15 KB 2-bit chart blob, the four chart values were read straight from Chrome's own PDF viewer (page box + scroll) — quicker.
  A passage question's stem must not contain `||` (the passage prefix adds one) — use [BR].
- 18 Feb 2026 Shift 3 — built 2026-11-30 (no Testbook PDF; LAST shift — the set of 16 is complete). Source for stems, passage and pictures:
  Adda247's "SSC MTS Similar Paper Held on 18 Feb 2026 S3 Hindi" PDF (the same 90 questions in another order, English section in
  English; all 90 keys = GitHub keys = own solving). Oliveboard's "18-Feb-2026-Shift-3.pdf" is RRB ALP, not MTS. Figures: Q2 line chart
  redrawn (B1 90/B2 130/B3 100/B4 75/B5 60); Q5 table typed into the stem (A 1000/500, B 2000/1000, C 5000/500, D 3000/1500, E 8000/5000)
  so FIG has 7 questions; Q13, Q14 geometry and Q27, Q28 figure analogies, Q37, Q38 figure series as rasters (Adda Q17/18/37/40/34/31;
  Q28 options 2 and 3 scaled down to match); solution figures Q13, Q14. Fixes: Q36 "will show" → "did it show" on that day + uniform
  gain (correct at 1:30 AM); Q35 "for the first time" and PM in the options; Q82 stem (missing) and Q84 cut stem, Q86–90 passage and
  question lines from the Adda PDF; Q89 reworded to one reason and option B "graduates" → "young people"; Q60 A "Ministry of Foreign
  Affairs" → "External Affairs"; Q46 Sama Veda; Q43 Sankardeva; Q6, Q7, Q9, Q11, Q17 maths restored; Q15 ₹; underlining Q70, Q73,
  Q81, Q85; bare-expression stems Q1, Q9 given "Find the value of the following expression."
- Chrome tips (18 Feb S3): Adda247 PDFs have no watermark on the pictures (the logo/watermark are separate g_ images — skip names
  starting with g_); 20 line-art pictures went as one 1-bit blob (~19 KB base64) and 2 geometry + table/chart as 5 KB 1-bit + 12 KB
  2-bit blobs, each read cleanly with get_page_text and a hash per 100-char line.
