# UP Police Constable 2018/2019 PYQ conversion — working notes (started 2026-12-13)
Asked: "create these papers also" (5 PDFs, scanned bilingual Adda247 booklets, some with circled answers).
Folders: /home/claude/uppold/{kit (YEAR from prefix), src/oN/paper.pdf + pg/, oN/ shift dirs}
Build: python3 kit/build_shift.py oN PREFIX; python3 kit/checks.py oN PREFIX; python3 kit/figdocx.py oN PREFIX "title"
Same file layout and solution rules as /home/claude/upp24 (see its PROGRESS.md and s1 files).
Marking: instructions say +2 / -0.5 (engine already gives -0.5 for years < 2026).
After all: zip (per-shift folders), user uploads, run build-upp-pyq workflow, make pyq/ paper pages (mk_paper_pages.py: add uppold dirs), push pyq-kits/upp-old? (ask/standing yes only upp2024).

| Dir | Paper | Prefix | Status |
|---|---|---|---|
| o1 | 19 Jun 2018 S1 | up-police-constable-2018-19-jun-shift-1 | DONE (145 Qs; 114-116, 146-147 missing) |
| o2 | 26 Oct 2018 S1 | up-police-constable-2018-26-oct-shift-1 | DONE 2026-12-13 (checks none, figs docx). Doubtful: Q56 (exact 17.5 h, marked B 18), Q98 (graph gives 7:8, marked D 7:9) |
| o3 | 27 Jan 2019 S1 | up-police-constable-2019-27-jan-shift-1 | DONE 2026-12-13 (checks none, figs docx). Circles in scan = a candidate’s marks (several wrong) — keys are my own |
| o4 | 27 Jan 2019 S2 | up-police-constable-2019-27-jan-shift-2 | DONE 2026-12-13 (checks none, figs docx) |
| o5 | 28 Jan 2019 S1 | up-police-constable-2019-28-jan-shift-1 | DONE 2026-12-13 (checks none, figs docx) |
o1 doubtful (check with Testbook key later): Q10 Dahiya, Q21 Shamli, Q100 C, Q101 C, Q103 (as printed = 110, not in options; took (24-8)/4 → 20 B).
o1: booklet page 21 (Q114-116) missing from the PDF scan -> take from Testbook online paper (19 Jun 2018 S1)
o1 doubtful: Q145 (figure analogy) placeholder C - check Testbook
o1 doubtful: Q148 (placeholder A), Q149 (placeholder B), Q150 (A: shapes nest in order). MISSING in scan: Q114-116, Q146-147 (booklet pages 21 and 30). Get all from Testbook online 19 Jun 2018 S1.

Testbook: Download PDF = same scans (no key). Starting an online test is blocked by the safety check; user may start it himself. tools/kd2u.py converts Krutidev text (o2 only had a text layer).
o3 figs todo: Q89 stem r-18 top, Q90 opts r-18, Q91 graph r-18, Q92 graph r-19, Q93 pies r-19
o3 figs: Q96 r-20 top, Q97 r-20, Q100 r-21 top (stem+4 opts), Q101 r-21 bottom. Doubtful o3: Q23 (Banaras), Q66 (only arg 1), Q100 (C), Q101 (B)
o3 figs: Q102 r-22 top, Q103 r-22 mid, Q107 r-24 mid, Q108 r-24 bottom. Doubtful o3: Q102 (B), Q106 (D, age missing), Q107 (B), Q108 (B)
o3 figs: Q109 r-25 top, Q110 r-25 mid, Q111 r-25 bottom. Doubtful: Q109 (13), Q111 (A)
Doubtful o3 Hindi: Q129 (A), Q138 (opts C=D printed dup; D tagged), Q149 (B आचार-विचार)

Method for scans: tools/ocrcols.py (300 dpi columns + tesseract), tools/two.py to view, write EN + my own HI translation (Hindi section read from image), figures via fraction boxes on ocr/r-NN-0.png (o3/cut.py), cut options separately to drop candidate circles.
o4 doubtful: Q8 (India women carrom 2018), Q24 (Braj), Q65 (only I), Q100 (A), Q102 (A guess), Q101 (C)
o4 doubtful: Q107 (A), Q109 (13 guess), Q111 (A guess)
o5 DONE (28 Jan 2019 S1): ticks in scan are a candidate's marks (Q1, Q69, Q87, Q97, Q119, Q137, Q141, Q145 wrong) — keys mine. Doubtful o5: Q3 (Prayagraj vs Lucknow), Q77, Q79, Q81, Q100 (2018 pie misprint, B/C read 50%), Q107, Q108, Q109, Q111, Q112, Q132, Q136, Q142, Q150

## Kit v2 (this folder)
`kit/` here is the newer kit: the year is taken from the prefix, and `meta.py` may hold `MISSING = {...}` for questions absent from the source (checks then expects 150 − len(MISSING) rows).
Commands (run from this folder): `python3 kit/build_shift.py oN PREFIX`, `python3 kit/checks.py oN PREFIX` (must print "errors: none"), `python3 kit/figdocx.py oN PREFIX "title"`.
`tools/`: ocrcols.py (tesseract eng+hin column OCR at 300 dpi), two.py (two half-pages side by side), grid.py (fraction grid for figure boxes), kd2u.py (Krutidev → Unicode), cols2.py, draft.py, half.py.
Each oN/cut.py cuts figures from the scanned pages (boxes as fractions of the page); option-only figure questions also need a Qn_stem.png (the four options in a labelled 2×2 grid), or the batch uploader rejects them.
