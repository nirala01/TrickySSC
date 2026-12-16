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

## 2021 (exam 12 Nov - 2 Dec 2021, 18 days x 3 = 54 shifts; 10 papers received on 15 Dec 2026)
Same pattern as 2026: 160 questions, 4 x 40, 2.5 marks each, 400 marks, 2 hours.
| Folder | Shift | Prefix | Status |
|---|---|---|---|
| 2021/s1 | 13 Nov S2 | up-police-si-2021-13-nov-shift-2 | DONE (160/160) |
| 2021/s2 | 13 Nov S3 | up-police-si-2021-13-nov-shift-3 | DONE (160/160) |
| 2021/s3 | 14 Nov S2 | up-police-si-2021-14-nov-shift-2 | DONE (160/160) |
| 2021/s4 | 16 Nov S1 | up-police-si-2021-16-nov-shift-1 | DONE (160/160) |
| 2021/s5 | 16 Nov S2 | up-police-si-2021-16-nov-shift-2 | DONE (160/160) |
| 2021/s6 | 17 Nov S1 | up-police-si-2021-17-nov-shift-1 | DONE (160/160) |
| 2021/s7 | 20 Nov S2 | up-police-si-2021-20-nov-shift-2 | DONE (160/160) |
| 2021/s8 | 23 Nov S2 | up-police-si-2021-23-nov-shift-2 | DONE (160/160) |
| 2021/s9 | 01 Dec S1 | up-police-si-2021-01-dec-shift-1 | DONE (160/160) |
| 2021/s10 | 02 Dec S1 | up-police-si-2021-02-dec-shift-1 | DONE (160/160) |
| 2021/s11 | 12 Nov S2 | up-police-si-2021-12-nov-shift-2 | DONE (160/160) |
| 2021/s12 | 12 Nov S3 | up-police-si-2021-12-nov-shift-3 | DONE (160/160) |
| 2021/s13 | 13 Nov S1 | up-police-si-2021-13-nov-shift-1 | DONE (160/160) |
| 2021/s14 | 14 Nov S1 | up-police-si-2021-14-nov-shift-1 | DONE (160/160) |
| 2021/s15 | 14 Nov S3 | up-police-si-2021-14-nov-shift-3 | DONE (160/160) |
| 2021/s16 | 15 Nov S1 | up-police-si-2021-15-nov-shift-1 | DONE (160/160) |
| 2021/s17 | 15 Nov S2 | up-police-si-2021-15-nov-shift-2 | DONE (160/160) |
| 2021/s18 | 15 Nov S3 | up-police-si-2021-15-nov-shift-3 | DONE (160/160) |
| 2021/s19 | 16 Nov S3 | up-police-si-2021-16-nov-shift-3 | DONE (160/160) |
| 2021/s20 | 17 Nov S2 | up-police-si-2021-17-nov-shift-2 | DONE (160/160) |
| 2021/s21 | 17 Nov S3 | up-police-si-2021-17-nov-shift-3 | DONE (160/160) |
| 2021/s22 | 20 Nov S1 | up-police-si-2021-20-nov-shift-1 | DONE (160/160) |
| 2021/s23 | 20 Nov S3 | up-police-si-2021-20-nov-shift-3 | DONE (160/160) |

On Testbook's public pages but not received: 12 Nov S1, 21 Nov S3, 22 Nov S1, 22 Nov S2, 24 Nov S3, 25 Nov S3, 27 Nov S2, 28 Nov S2, 28 Nov S3, 29 Nov S2, 1 Dec S2, 2 Dec S2, 2 Dec S3. (14 Nov S2 and 16 Nov S2 were received but are not named on those pages.)

These PDFs are digital response sheets, not scans: each question prints "(Correct Answer)" = the board's answer key, and "(Chosen option)" = the candidate's mark. draft.json keeps the board's key only. Solve independently, then compare; put every difference below.
Files per shift: `draft.json` = extracted questions (English and digits from the PDF text, Hindi by OCR, so read the Hindi). Write one notes file (format at the top of tools/digital/comp.py; tools/digital/tm.py has solved templates for repeated maths types), run `python3 tools/digital/comp.py 2021/sN notes.txt`, fix what it prints (flag, num, hi?, TEMPLATE, MARKER; "no hindi" is only a reminder), then the usual kit commands. ext.py, fmt.py, hin.sh and figs.py made the drafts from the PDFs. cid.py decodes "(cid:nnn)" glyph codes left in a draft (run once on s3, s5, s7). tm2.py has more solved templates; comp.py also takes short forms (chapter `q.` `r.` `h.` `g.` `l.` `a.`, difficulty `e m h`, Hindi and GK lines without markers, `!R old => new`, `!ES` / `!HS` for the statement part).
In argument / conclusion / syllogism / passage questions the paper gives a lettered list (A)-(E) and options that are only letters; the CSV options carry the meaning itself and the list is left out of the question.

## Doubtful keys
- 2026/s1: Q1 (B "की बजाय" also questioned by some), Q25 (asks "वाच्य" but options are sentence types), Q37 (A vs B), Q94 (3 counting the first toll), Q117 (g)
- 2026/s2: Q10 (C; A differs only in word order), Q14 (B vs the wider A), Q38 (C vs B), Q53 (SIA - A), Q68 (Tamil Nadu)
- 2026/s3: Q20 (paper calls the epic 'Haldighati' a novel), Q45 (B yellow; many undivided roads use broken white), Q85 (A; D if college is taken as a building), Q133 (A, +64)
- 2026/s4: Q26 (C; A also has an object), Q39 (paper calls 'Ityalam' a satirical poem; author Agyeya is certain), Q68 (D Ashok Kumar Pandey; A Subhash Kumar also speaks of personal grudge), Q129 (D; paper puts profit and investment on the same scale), Q154 (C 230 = total of the two skills)
- 2021/s1: none differ from the board's key; weaker wording in Q34 (52 letters), Q55 (Revenue Code 2006, assent 2012), Q124 (sides changed), Q159 (F <= G not taken because F < G is strict)
- 2021/s2: one key changed from the board's key: Q5 (board A छाया; the plural is छायाएँ, so D none of these). Others kept: Q9 (the non-standard letter shape is lost in the print), Q18 (asks अनेकार्थी but means a synonym), Q115 (sum is faulty: A = 25000 is more than the total 19500; board's 25000 kept) Q121: the sign $ is now & in src_d.txt (a pair of $ signs turns into maths on the site); rebuild if the old CSVs were uploaded.
- 2021/s3: one key changed from the board's key: Q20 (board B लु; the suffix is आलु, C). Others kept: Q1 (paper prints Nandkishore Naval; the poet is Nandkishore Acharya), Q12 (A भक्ति; some books equate उज्ज्वल रस with शृंगार), Q24 (the word चंदन is lost in the print, restored from the key), Q55 (552 before the 104th Amendment), Q97 (third share 8:4 does not fit; A and B give 64800), Q139 (T > R is strict, so T >= R not taken), Q155 (riots were in September 1924; the exact day differs)
- 2021/s4: none differ from the board's key; Q1 (D; आभोग and गोकर्ण are rare senses), Q6 (sub-dialect name read as निबट्ठा), Q28 (reads गरीबों को वस्त्र दो, checked in another copy), Q60 (C; B also fits hot pursuit), Q121 (C, keeping 3 on top; 5 is also possible on a free turn), Q125 (A)
- 2021/s5: two keys changed from the board's key: Q40 (board A पूर्णभूत; 'लिख चुका हूँ' is आसन्नभूत, D) and Q77 (board A Wellesley; Cornwallis started the Zamindari system, C). Others kept: Q15 (युद्ध for शांति), Q142 (Ocean). Figures: Q112 option 1 and Q121 option 2 redrawn exactly as in another copy of the PDF
- 2021/s6: none differ from the board's key. Q127, Q133 and Q136 were lost in every PDF copy; figures redrawn 15 Dec 2026 from the data on Testbook (options and board keys B, C, B fit; order of the Q127 option figures is ours). Weaker: Q13 and Q14 (अल्प विराम; अर्द्ध विराम also fits Q14), Q49 (D; eminent domain can cover other property too), Q87 (C, reading S as 'subtract from')
- 2021/s7: none differ from the board's key. Q29 letters read from another copy of the PDF (घ् ग् ड् ठ् त्). Weaker: Q21 (A; C प्रस्ताव also has प्र), Q47 (915 is the board's figure), Q68 (board: Beijing; the SCO was formed in Shanghai, which is not an option), Q135 (C, pattern 11-12-13)
- 2021/s8: none differ from the board's key. The 13 figures are blank in every public PDF copy (Adda, Prepp, Testbook), and Testbook's test changes the numbers and options. 12 are back with the official question, options and key: Q113 and Q127 as on Testbook; Q82 92 109 share a bar chart worked back from the three official answers; Q86 uses Testbook's word 'genius'; the figures of Q100 101 148 150 152 153 are OUR OWN, drawn to fit the official options and key, not the exam's originals. Q139 (added 15 Dec 2026): stem and four option figures are OUR OWN, made for the board's key C; nothing of the original survives. Weaker: Q35, Q46 (board's view, joint patta); Q108 wording corrected (Rs.225936 is the price after both discounts, not before)
- 2021/s9: none differ from the board's key. English and Hindi lines cut off in the PDF at Q41 46 52 67 71 73 74 80 83 88 92 102 104 108 110 111 114 123 125 126 128 131 149 153 154 156 157 and the passage of Q38-40 were completed, then checked against Testbook's full text (all agree). Weaker: Q9, Q57 (older app behaviour), Q137 (19.3% = six notified minorities)
- 2021/s10: none differ from the board's key. Weaker: Q17 (D; ने also comes in संदिग्ध भूत), Q37 (दृक / दृग), Q62 (board: only Krishna Iyer). Passage of Q24-26: cut words completed
- All 2021 shifts, gap check of 15 Dec 2026: 12 figures with a pink background (s1 115, s2 97 145 159, s3 108, s4 111 142, s6 103 104, s10 100 155) turned back to true colours; EEE 20% label on the s10 pie made readable; s5 Q121 options cropped; broken Hindi and stray marks fixed in s1, s2, s3, s6, s8, s9. s2 Q148 keeps 'Table' as printed (it is the answer).

## Standing rule (Ashish, 15 Dec 2026)
Complete incomplete questions yourself. If the board's key looks wrong, solve it and put your own answer; list every change under Doubtful keys.
- 2021/s12: none differ from the board's key. Weaker: Q5 (passage names all three classes only in part), Q38 (जीमूतवाहन is an Indra name in old lexicons), Q54 (D5 / Digital Nations), Q98 (20(3/4) read as 20 x 3/4), Q122 (6 km taken on the straight line back to the start)
- 2021/s13: none differ from the board's key. Weaker: Q28 (व्यास सम्मान of Kunwar Narain was for 'कोई दूसरा नहीं', 1995; आत्मजयी is his only book in the options), Q115 (third ratio 4:6 does not fit; A and B give 15882.75), Q125 (seven with Assam Rifles)
- 2021/s14: one key changed from the board's key: Q8 (board C अनुप्रास; repetition of words is यमक, A). Others kept: Q57 (A any land; D agricultural land is also used in books), Q132 (O < E is strict, so O <= E not taken), Q159 (right face of the third dice is blank)
- 2021/s15: all keys agree with the board. Weak questions: Q47 (Act passed in 1988, in force 1989; 1988 not in options), Q61 (Anglo-Indian seat ended in Jan 2020; stem now says before 2020), Q72 (revenue department functions, wording loose; stem made clearer), Q148 (logic by gap 2/0)
- 2021/s16: all keys agree with the board. Weak questions: Q18 (पूर्वकालिक kept; some books call it संयुक्त), Q51 (stem reworded: revenue taken directly from the cultivator), Q53 (thug offence dropped in BNS), Q69 (B explains A, wording loose), Q75 (amount now Rs 1000), Q117 ($ sign printed, changed to Rs)
- 2021/s17: all keys agree with the board. Weak questions: Q2 (Henna film and मलबे का मालिक: link not confirmed from any source, board key kept), Q31 (C is loosely worded), Q39, Q62 (farm act repealed in 2021; stem now says so), Q104 (5:4:7 is only approximate)
- 2021/s18: all keys agree with the board. Weak questions: Q36 (A तादात्म्य is also close, board key B kept), Q60 (asks whose law was modified: Mendeleev), Q132 (stem made clear as UP)
- 2021/s19: all keys agree with the board. Weak questions: Q29 (लिखना is सकर्मक, but no कर्म is given, भाववाच्य kept), Q107 (neither follows, since the subject of the centum is not told), Q109 (middle letter logic N to O)
- 2021/s20: Q32 key changed D → C (पहुँचना is अकर्मक; बाजार is a place, not कर्म); Q55 SEBI was formed in 1988 and got legal power in 1992 (key 1992 kept); Q142 option A figure re-cut from the page
- 2021/s21: Q26 key changed B → C (gender does not change in the आज्ञार्थक form: तुम जाओ; it does change in the past: गया/गई); weak, board key kept: Q19 (तर्कसिद्ध / तर्कसम्मत), Q38 (भाववाच्य / कर्मवाच्य), Q64, Q139 (quote not traced), Q155; Q88 option A picture cleaned
- 2021/s22: Q19 key (D) is printed on the page but was split in the text, read from print; Q112 is worked as 'subtracted from 40' = 40 − 38 = 2 (board key kept); weak, board key kept: Q13 (द्विगु / बहुव्रीहि), Q39 ('वह' as सार्वनामिक विशेषण), Q128 (quote not traced); Q57 IPC age 16 (BNS: 18)
- 2021/s23: no key changed; weak, board key kept: Q12 (असुरक्षित and अत्याचार also have two prefixes), Q27 (वृत्यनुप्रास), Q70; Q140 paper is of 2021 (Uttarakhand has a UCC from 2025); Q157 options B and D pictures cut from the page
- 2021/s11: the PDF is cut at the right edge, so these were completed here to fit the board key: passage 34-36, Q52, Q56, Q62, Q63, Q82, Q93, Q96, Q100, Q101, Q113, Q115, Q129, Q133, Q146, Q148 ('sixth from the left'), Q149, Q156 (last walks 2 km and 7 km); Q143 figure redrawn (only the first picture and option (1) are visible in the PDF); no key changed; weak, board key kept: Q4 (स्थायी is also तत्सम), Q33 (उदार - कठोर / अनुदार)

## Next
2021: s1 to s23 are done; 31 of the 54 shifts are left. Prepp (https://prepp.in/up-police-exam/practice-papers) has PDFs for 28 of them: parts 2, 3 and 4 of the PDF zip, to be attached by Ashish. No PDF there for 12 Nov S1 (it is on Testbook), 30 Nov S1 and 1 Dec S3. The Prepp PDF of 12 Nov S2 has no usable text layer (read by OCR) and is cut at the right edge; check the others for the same. Then 2017.
All 4 shifts of 2026 are done. Website test pages, PYQ pages, builder and dashboard links pushed 14 Dec 2026; still to do after the CSV upload: SI hub, home page card, pyq counts, sitemap.xml, app catalog. The scans are not kept in the repo: ask for the PDFs in the new chat.
Hindi solution notes: a `C` line before the `A` note is context, after it is option (C) (fixed in build_shift.py with 2026/s3; checks.py tests it).
