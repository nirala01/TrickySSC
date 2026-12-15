# UP Police SI (Daroga) PYQ kit

160 questions, 4 sections x 40, 2.5 marks each, no negative marking, 2 hours (400 marks). Q1-40 General Hindi (Hindi only), Q41-80 Basic Law / Constitution / GK, Q81-120 Numerical & Mental Ability, Q121-160 Mental Aptitude / IQ / Reasoning.

## 2026 (Testbook lists exactly these 4 shifts)
| Folder | Shift | Prefix | Status |
|---|---|---|---|
| 2026/s1 | 14 Mar S1 | up-police-si-2026-14-mar-shift-1 | DONE (160/160) |
| 2026/s2 | 14 Mar S2 | up-police-si-2026-14-mar-shift-2 | DONE (160/160) |
| 2026/s3 | 15 Mar S1 | up-police-si-2026-15-mar-shift-1 | DONE (160/160) |
| 2026/s4 | 15 Mar S2 | up-police-si-2026-15-mar-shift-2 | DONE (160/160) |

Commands (from this folder): `python3 2026/sN/cut.py <page PNG folder>`, `python3 kit/checks_src.py 2026/sN`, `python3 kit/build_shift.py 2026/sN PREFIX`, `python3 kit/checks.py 2026/sN PREFIX` (must print "errors: none"), `python3 kit/figdocx.py 2026/sN PREFIX "title"`.

Format: `src_*.txt` holds questions + key + `META: section;chapterId;difficulty;concept`; `sol_*.txt` holds both languages on one line (`English ¦ Hindi`), see the header of kit/build_shift.py. `missing.txt` in a shift folder lists absent question numbers.
tools/tables.py redraws tables and Venn diagrams (scans carry a candidate's pencil marks), tools/cutlib.py cuts figures, tools/sheet.py makes a contact sheet for checking.
Keys are solved independently; ticks in the scans are a candidate's marks. New chapter IDs: law.* and apt.* at the end of kit/valid_chapters.txt (in the site's chapter lists since 14 Dec 2026, shown under one subject "Law & Police Aptitude").

## Doubtful keys
- 2026/s1: Q1 (B "की बजाय" also questioned by some), Q25 (asks "वाच्य" but options are sentence types), Q37 (A vs B), Q94 (3 counting the first toll), Q117 (g)
- 2026/s2: Q10 (C; A differs only in word order), Q14 (B vs the wider A), Q38 (C vs B), Q53 (SIA - A), Q68 (Tamil Nadu)
- 2026/s3: Q20 (paper calls the epic 'Haldighati' a novel), Q45 (B yellow; many undivided roads use broken white), Q85 (A; D if college is taken as a building), Q133 (A, +64)
- 2026/s4: Q26 (C; A also has an object), Q39 (paper calls 'Ityalam' a satirical poem; author Agyeya is certain), Q68 (D Ashok Kumar Pandey; A Subhash Kumar also speaks of personal grudge), Q129 (D; paper puts profit and investment on the same scale), Q154 (C 230 = total of the two skills)

## Next
All 4 shifts of 2026 are done. Website test pages, PYQ pages, builder and dashboard links pushed 14 Dec 2026; still to do after the CSV upload: SI hub, home page card, pyq counts, sitemap.xml, app catalog. Then 2021 and 2017 with a fresh Testbook shift check for each. The scans are not kept in the repo: ask for the PDFs in the new chat.
Hindi solution notes: a `C` line before the `A` note is context, after it is option (C) (fixed in build_shift.py with 2026/s3; checks.py tests it).
