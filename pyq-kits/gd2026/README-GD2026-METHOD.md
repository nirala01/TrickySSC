# SSC GD 2026 PYQ kit — lives in the repo (no download needed)

Get it at the start of every chat (git clone works from the shell; github.io / raw URLs may be blocked):

    git clone --depth 1 --filter=blob:none --sparse https://github.com/nirala01/TrickySSC /home/claude/tssc-kit
    git -C /home/claude/tssc-kit sparse-checkout set --no-cone /pyq-kits/gd2026/
    # kit = /home/claude/tssc-kit/pyq-kits/gd2026

At the end of every chat: mark the shift `done` in SHIFTS.md, add its line under "## Done" below, and (Ashish's
standing yes, if given) commit + push ONLY pyq-kits/gd2026/ to main. Scripts: example-30-may-shift-2 is the newest (figure shift with THREE figure Qs Q8 (figure analogy), Q17, Q18 (figure series) — 15 images laid out at natural size as plain <img> tags on a cdn.testbook.com tab in one 1080×370 region (stem at x 8, options at x 510/655/800/945, row tops 4/124/244); one zoom save_to_disk after moving the mouse away; cut.py threshold 200 for options, 170 for stems, 140 for the Q18 stem (watermark specks on the ? box border); no image swap (all keys agree); EN cloze passage Q61–Q65 (learning a language) — the instruction sits in every stem ('Read the passage below …[BR](n)', asserted and replaced by the usual 'Choose the correct word for blank (n).'), blanks '(n)______' → '(n)_____', build_en now takes the label from CLOZE_LABEL; HI Part D passage Q76–Q80 from hi[95].comp, no instruction line; REP wraps the Q9/Q10 letter-number analogies (\text{}), Q12 analogy, Q19/Q20/Q54 ratios and makes Q20/Q44/Q55 fractions \dfrac; FIXED_STEM Q41/Q42/Q45, FIXED_OPTS Q43/Q44/Q45/Q55; OPT_FIX_EN keyed 'unable to cope with#C' replaces a repeated option; OPT_FIX_HI fixes HI Q24 option D digits ('20-20 मिनट' → 'प्रत्येक 20 मिनट', digit-set check); SOLFIG = set() (no solution figure) and controls.py has a 'stray Solution slot' control; controls.py retargeted, 117/117 caught); example-30-may-shift-1 is the one before (figure shift with FOUR figure Qs Q10, Q11 (figure analogy), Q19, Q20 (figure series) — 20 images + the Q2 option B image (4×11 px digit '1', typed via OPT_FIX '#B') laid out at natural size as plain <img> tags on a cdn.testbook.com tab in one 1220×490 region (stem at x 8, options at x 560/705/850/995, row tops 4/124/244/364, Q2 image at x 1200); one zoom save_to_disk after moving the mouse away; cut.py threshold 200 for options, 170 for stems; no image swap (all keys agree); EN cloze passage is Q74–Q78 (critical thinking, no instruction line, blanks '(n)_________' → '(n)_____'); HI Part D passage Q76–Q80 from hi[95].comp with the trailing '[BR]उपरोक्त गद्यांश …:' sliced off; REP wraps Q5/Q12 (\text{}) and Q14/Q15 analogies and makes Q53/Q55/Q59 fractions \dfrac; FIXED_STEM Q41/Q42/Q43/Q45/Q47/Q48; EN_EDIT turns 'Identify the error in the given following question :' (B1 stray colon) into '… in the following sentence.' (Q72/Q73); HPD_STEM Q61 strips the same ' :'; solfig.py draws fig/Q46_sol.png (rhombus 24/32 diagonals); controls.py retargeted, 119/119 caught); example-29-may-shift-3 is the one before (figure shift with FOUR figure Qs Q10, Q11 (figure analogy), Q19, Q20 (figure series) — 20 images + the Q3 option C image (7×10 px letter R, typed via OPT_FIX '#C') laid out at natural size as plain <img> tags on a cdn.testbook.com tab in one 1290×510 region; WIDER layout because the Q19 stem is 662×138 and the Q11 stem 528 px wide: stem at x 8, options at x 690/835/980/1125, row tops 4/124/244/390, Q3 image at x 1270; one zoom save_to_disk after moving the mouse away; cut.py threshold 200 for options, 170 for stems; cut.py SWAPS the Q11 option 2 and 3 images (rule: every letter-number pair swaps in place → U5 / 8 over X / V over 6 / 7W sat in slot 3; official key B in en/hi/gu); solfig.py draws fig/Q47_sol.png (rhombus with diagonals, 20-21-29 triangle) and figdocx.py adds it under 'Solution'; new helpers in build_txt: M(w,a,b) for mixed fractions and AN((a,b),…) for letter / letter-number analogies wrapped with \text{}; EN cloze passage Q61–Q65 (libraries), blanks '(n)_______' → '(n)_____', instruction stripped; HI Part D passage Q76–Q80 from hi[95].comp with the TRAILING '[BR]उपरोक्त गद्यांश के आधार पर प्रश्न का उत्तर दें:' sliced off; FIXED_STEM Q41/Q42/Q43/Q46/Q48, FIXED_OPTS Q43 (mixed fractions) and Q49 (N/9 → \dfrac); controls.py retargeted, 52 shift controls, 126/126 caught); example-29-may-shift-2 is the one before (figure shift with THREE figure Qs Q8 (figure analogy), Q17, Q18 (figure series) — 15 images laid out at natural size as plain <img> tags on a cdn.testbook.com tab in one 1100×370 region (stem at x 8, options at x 520/665/810/955, row tops 4/124/244), one zoom save_to_disk after moving the mouse away; cut.py threshold 200 for options, 170 for stems; no image swap (all keys agree); NEW: questions CSVs carry a `difficulty` column (easy / moderate / hard, the values admin-question-enrich stores; batch-uploader reads r.difficulty) set per item in concepts.DIFF / DIFF_HI, and a SOLUTION FIGURE — solfig.py draws fig/Q45_sol.png (path inside a square) and figdocx.py adds it as 'Q.45' / 'Solution' / picture (batch-uploader → solutionImage, test-gd.html shows it); checks.py has SOLFIG, LEVELS, the 'sol' docx slot and a 'see the figure' check; EN cloze passage Q61–Q65 (teamwork) with the instruction + [BR] stripped; HI Part D passage Q76–Q80 from hi[95].comp, its [BR] joined with a space; REP wraps the Q9/Q10 letter-number analogies with \text{} (TC helper), Q12 analogy, Q20/Q50 ratios; option ratio regex now also wraps 'a : b : c' (Q19/Q20); FIXED_STEM Q41/Q47, FIXED_STEM_L Q42/Q43, FIXED_OPTS Q42–Q44; controls.py retargeted, 47 new controls, 120/120 caught); example-29-may-shift-1 is the one before (figure-series shift with FOUR Qs Q17, Q18, Q19, Q20 — 20 images laid out at natural size as plain <img> tags on a cdn.testbook.com tab in one 1100×480 region (stem at x 8, options at x 510/655/800/945, row tops 4/124/244/364), one zoom save_to_disk after moving the mouse away; cut.py threshold 200 for options, 170 for stems; Q17 option 2 is a smaller 109×99 source image kept at natural size; no image swap (all four keys agree with the figures); EN cloze passage Q61–Q65 (sleep) with the instruction joined by a SPACE (no [BR]) and blanks "(n)____" widened to "(n)_____"; HI Part D passage Q74–Q78 from hi[93].comp, no instruction line; REP wraps the Q11 analogy and the Q55/Q56 ratios; FIXED_STEM Q41/Q44, FIXED_STEM_L Q42/Q43 (HI source had a broken \frac with a form-feed) /Q49/Q51/Q59, FIXED_OPTS Q43; OPT_FIX_HI turns the Q40 ordinal words into 5वाँ/2रा/3रा/4था (digit-set check); controls.py retargeted, 35 new controls, 109/109 caught); example-27-may-shift-3 is the one before (figure shift with FOUR figure Qs Q10, Q11 (figure analogy), Q19, Q20 (figure series) — 20 images + the Q3 option A/D images (5×10 px "J", 7×10 px "H", typed via OPT_FIX '#A'/'#D') laid out at natural size as plain <img> tags on a cdn.testbook.com tab in one 1120×480 region (stem at x 8, options at x 510/655/800/945, row tops 4/124/244/364, Q3 images at x 1100), one zoom save_to_disk after moving the mouse away; cut.py builds POS from ROWS, threshold 200 for options and 170 for all four stems (watermark ~200–230); no image swap (all keys agree with the figures); EN cloze passage is Q70–Q74 (blanks "____ A ____" → ___A___, words at (D)/(E) → "(D) <u>symbolism</u>"), with its own CLOZE_STEM per item (Q73/Q74 are word-meaning items) and the instruction line stripped; HI Part D passage Q76–Q80 from hi[95].comp with the TRAILING "[BR]उपरोक्त गद्यांश …:" sliced off (no HPD_INSTR in the stems); unq() now strips outer double quotes too (HI Q78 options); FIXED_STEM Q41/Q42 (×) /Q43/Q45, FIXED_STEM_L Q33 (reworded) and Q51, FIXED_OPTS Q45/Q47/Q51; REP wraps Q5/Q12/Q14/Q15 analogies and the Q54 ratio and makes Q55/Q59 fractions \dfrac; controls.py retargeted, 34 new controls, 107/107 caught); example-27-may-shift-1 is the one before (figure shift with FOUR figure Qs Q10, Q11 (figure analogy), Q19, Q20 (figure series) — 20 images + the Q73 option A image (10×11 px word "in", typed via OPT_FIX_EN '#A') laid out at natural size as plain <img> tags on a cdn.testbook.com tab in one 1120×480 region (stem at x 8, options at x 520/665/810/955, row tops 4/124/248/366, Q73 image at x 1100), one zoom save_to_disk after moving the mouse away; cut.py threshold 200, Q11/Q19 stems at 170 (darker watermark); cut.py SWAPS the Q20 option 2 and 3 images (dots move one quarter clockwise → \ with five dots lower-left sat in slot 3; official key B, en/hi/gu all B); NEW: build_txt.ADD_OPT appends our own 4th option to a 3-option item (Q75 'No error', key B kept) and the length assert allows exactly [75]; EN cloze passage Q61–Q65 (comp on all five, instruction only on Q61/Q63/Q65 and once joined by a space instead of [BR] — _norm() strips both); HI Part D passage Q76–Q80 from hi[95].comp with the '<u>उपरोक्त गद्यांश …:</u>[BR]' line stripped via HPD_INSTR and 'इसे' → 'इससे' fixed in the passage; REP wraps Q5 (letters, \text{}), Q12 (letter-number, \text{}), Q14/Q15 analogies and the Q59 (5/9); FIXED_STEM Q43, FIXED_STEM_L Q45/Q51, FIXED_OPTS Q51; HI_STEM_FIX Q27 blank; OPT_FIX_HI Q48 option D 11 → 15; HPD_OPT Q65/Q70/Q75/Q78; controls.py retargeted, 31 new controls, 105/105 caught); example-26-may-shift-3 is the one before (figure-series shift with FOUR Qs Q17, Q18, Q19, Q20 — 20 images laid out at natural size as plain <img> tags on a cdn.testbook.com tab in one 1060×490 region (stem at x 8, options at x 480/625/770/915, row tops 4/124/244/364), one zoom save_to_disk after moving the mouse away; cut.py threshold 200 for Q17/Q19, GREYSCALE with the watermark removed (p > 215 → white) for all of Q18/Q20 (serif letters); cut.py SWAPS the Q18 option 1 and 2 images (rule gives L H / K J / F G, official key A); KEY_FIX {19: 'C'} — en/hi cidx A, gu cidx C, and the source solution in all three languages describes a different figure (circle symbols), so build_txt's key assert now allows exactly [19]; EN cloze passage Q61–Q65 (blank length differs per copy and Q62's instruction sits in the stem — _norm() strips the instruction and makes every blank "(n)_____" before asserting all five equal); HI Part D passage Q76–Q80 from hi[95].comp with NO instruction line; source HI Part D options wrapped in quotes again (unq); FIXED_STEM Q44/Q45/Q47, FIXED_OPTS Q44/Q45 (\dfrac) and Q48–Q50 (EN roots were plain "20√2"); OPT_FIX_EN/HI keyed by the full source option for Q23 (½mv^{2} → \dfrac) and Q59 (fractions); REP wraps the Q11 analogy and the Q59 (1/3); HPD_STEM Q72, HPD_OPT Q62/Q63/Q73; controls.py retargeted, 27 new controls, 101/101 caught; the 'sqrt backslash dropped' control must hit a \sqrt with no letter before it (a\sqrt → asqrt slips past the checker); example-26-may-shift-2 is the one before (figure shift with FOUR figure Qs Q10, Q11 (figure analogy), Q19, Q20 (figure series) — 20 images + the Q3 option D image (6×10 px "Z", typed via OPT_FIX '#D') laid out at natural size as plain <img> tags on a cdn.testbook.com tab in one 1020×490 region (stem at x 8, options at x 400/545/690/835, row tops 4/124/244/364, Q3 image at x 1000), one zoom save_to_disk after moving the mouse away; cut.py thresholds every figure (200), Q10 stem at 235 (keeps the dots of ÷), Q19/Q20 stems at 170 (their watermark is darker, ~200–215, so the p > 215 greyscale route would have kept it); EN cloze passage Q61–Q65 (comp starts with the instruction line, stripped; blanks "(n)_______" kept as in the source); HI Part D passage Q76–Q80 from hi[95].comp with the trailing "[BR]उपरोक्त गद्यांश …:" stripped; REP wraps the Q5/Q12 letter(-number) analogies with \text{} and Q14/Q15/Q52 (B1); FIXED_STEM Q43/Q46, FIXED_STEM_L Q45/Q51, FIXED_OPTS Q51 (\dfrac); HI_STEM_FIX splits HI Q26 with [BR] so it keeps the || the EN stem has; HPD_STEM Q74/Q75, HPD_OPT Q65; controls.py retargeted, 31 new controls, 105/105 caught); example-26-may-shift-1 is the one before (figure-series shift with FOUR Qs Q17, Q18, Q19, Q20 — 20 images + the Q3 option A (6×10 px "F") and Q4 option B (15×10 px "KR") images, typed via OPT_FIX '#A'/'#B', laid out at natural size as plain <img> tags on a cdn.testbook.com tab in one 1200×490 region (stem at x 8, options at x 490/635/780/925, row tops 4/124/244/364, Q3/Q4 images at x 1100), one zoom save_to_disk after moving the mouse away; cut.py threshold 200 for all of Q17, GREYSCALE with the watermark removed for Q18 (serif letters, hollow squares), Q19 (hollow triangles) and Q20 (serif letters); Q18 options 1/2 and Q20 option 3 are smaller source images kept at natural size; NEW: the English passage is a CLOZE at Q61–Q65 (not RC at Q76–80) — build_txt.CLOZE gives every stem one form "Choose the correct word for blank (n)." and PASSAGE_EN is taken from en[62].comp with the instruction stripped (Q61/Q62 comp has no instruction and 6-underscore blanks; asserted equal after normalising to "(n)_____"); EN Q76–80 are standalone; HI Part D passage Q76–Q80 from hi[95].comp; FIXED_STEM_L for Q47, FIXED_STEM for Q48 (HI had stray brackets) and Q52, FIXED_OPTS for Q45/Q47; OPT_FIX_EN spaces the EN ratio options (Q55, Q59) so they are KaTeX-wrapped like HI; controls.py retargeted, 27 new controls, 101/101 caught); example-25-may-shift-3 is the one before (figure-series shift with THREE Qs Q18, Q19, Q20 — 15 images + the Q3 option A/D images (12×10 px "LL", 11×10 px "JJ", typed via OPT_FIX '#A'/'#D') laid out at natural size as plain <img> tags on a cdn.testbook.com tab in one 1200×380 region (stem at x 8, options at x 490/635/780/925, row tops 4/130/256, Q3 images at x 1100), one zoom save_to_disk after moving the mouse away; cut.py threshold 200 for the Q18 options, GREYSCALE with the watermark removed for the Q18 stem and all of Q19/Q20; Q19 option 2 is a smaller 99×92 source image kept at natural size; NEW: build_txt.HPD_KEY_FIX overrides a Hindi Part D key (Q69/Q75: en/hi/gu cidx all said D, the source solutions in all three languages say B/A); OPT_FIX merged into fx (the separate OPT_FIX line was dropped); OPT_FIX_HI '#D' fills an EMPTY source option (HI Q36); REP wraps Q9/Q58 fractions and Q10/Q11/Q57/Q60 ratios; FIXED_STEM for Q49/Q53, FIXED_OPTS for Q46/Q51/Q59; EN RC passage Q76–80 (curriculum) has NO instruction in comp; HI Part D passage Q73–Q77 from hi[92].comp; controls.py retargeted, 28 new controls, 102/102 caught); example-25-may-shift-2 is the one before (figure-series shift with THREE Qs Q18, Q19, Q20 — 15 images + the Q72 option B image (12×9 px word "at", typed via OPT_FIX_EN '#B') laid out at natural size as plain <img> tags on a cdn.testbook.com tab in one 1000×380 region (stem at x 8, options right after the stem, row tops 4/127/229, Q72 image at y 355), one zoom save_to_disk after moving the mouse away; cut.py threshold 200 for the Q18 options, GREYSCALE with the watermark removed for the Q18 stem and all of Q19/Q20; no image swap needed (all three figure keys agreed); EN RC passage Q76–80 has NO instruction in comp — each stem starts with "Read the following passage …:[BR]", stripped via RC_INSTR (now matched with || after stem() and sliced off BEFORE the remaining || → [BR]); passage CO2 → CO₂; HI Part D passage Q73–Q77 from hi[92].comp; REP wraps the stem ratios of Q52/Q54/Q59/Q60 (B1) and the Q10/Q11 letter-number analogies with \text{}; FIXED_STEM for Q44/Q46/Q49, FIXED_OPTS for Q44/Q47/Q48/Q56/Q60; OPT_FIX 'G#B' completes the truncated Q3 option; controls.py retargeted, 25 new controls, 100/100 caught); example-25-may-shift-1 is the one before (figure-series shift with THREE Qs Q18, Q19, Q20 — 15 images laid out at natural size as plain <img> tags on a cdn.testbook.com tab in one 1000×380 region (stem at x 8, options from x 383/396, row tops 4/126/249), one zoom save_to_disk after moving the mouse away; cut.py threshold 200 for the Q18 options, GREYSCALE with the watermark removed for the Q18 stem and all of Q19/Q20 (serif letters); cut.py SWAPS the Q19 option 1 and 3 images (wrong official key, see Done); Q20 options 3/4 are smaller source images (90×77, 83×82) kept at natural size; EN RC passage Q76–80 has FOUR paragraphs (three [BR]), comp starts with the instruction line (stripped); HI Part D passage Q73–Q77 from hi[92].comp (comp on all five); FIXED_STEM for Q49/Q53, FIXED_STEM_L for Q46, FIXED_OPTS for Q46 (descending order typed with \gt inside KaTeX — checks.py whitelist adds gt, ldots) and Q57; REP_EN splits the Q27/Q34/Q35/Q36 I./II. statements; REP_HI turns "x" into × (Q41, Q42); HPD_OPT replaces three identical Q64 options; controls.py retargeted, 21 new controls, 95/95 caught); example-22-may-shift-3 is the one before (figure shift with FIVE figure Qs Q6, Q7 (figure analogy), Q17, Q18, Q19 (figure series) — 25 images laid out at natural size as plain <img> tags on a cdn.testbook.com tab in one 1000×605 region (stem at x 8, options at x 390/535/680/825, row tops 4/124/244/364/484), one zoom save_to_disk after moving the mouse away; cut.py threshold 200 for Q6 options, Q18 options and Q19 options 1/3/4, GREYSCALE with the watermark removed for the Q6 stem, all of Q7 (serif letters), all of Q17 (hollow circles, arrow heads), the Q18/Q19 stems and the Q19 option 2 (a smaller 78×68 source image, kept at natural size); EN RC passage Q76–80 (two paragraphs, comp starts with the instruction line, stripped) has m<sup>3</sup> → build_txt writes "m³" in the passage and options; HI Part D passage Q74–Q78 from hi[93].comp, options wrapped in single quotes (unq strips them); FIXED_STEM for Q43/Q45, FIXED_STEM_L for Q44 (EN "X" → x), FIXED_OPTS for Q45/Q46/Q60; REP_EN splits the Q25 I./II. statements and wraps "7: 8" (Q20); EN_EDIT/HI_STEM_FIX turn Q15 into a reflex-angle question (the official key 245 is the reflex angle; the smaller angle 115 is not an option); OPT_FIX_EN restores the Q63 misspellings from the GU copy (EN/HI copies had all four words spelt right); HPD_OPT replaces a duplicated Q73 option and two synonym options in Q80; controls.py retargeted, 22 new controls, 95/95 caught); example-22-may-shift-2 is the one before (figure-series shift with THREE Qs Q18, Q19, Q20 — 15 images + the Q4 option D image (12×10 px "NI", typed via OPT_FIX '#D') laid out at natural size as plain <img> tags on a cdn.testbook.com tab in one 1000×380 region (stem at x 8, options at x 390/535/680/825, row tops 4/130/256, Q4 image at x 980), one zoom save_to_disk after moving the mouse away; cut.py threshold 200 for Q18/Q20 options, GREYSCALE with the watermark removed for the Q18 stem, all of Q19 (serif letters) and the Q20 stem (small hollow triangles); EN RC passage Q76–80 has TWO paragraphs (one [BR]) and comp starts with the instruction line (stripped); HI Part D passage Q73–Q77 from hi[92].comp, options wrapped in single quotes (unq strips them); FIXED_STEM for Q44, FIXED_STEM_L for Q45, FIXED_OPTS for Q44/Q45/Q48 (EN Q48 was plain "12√2" while HI was KaTeX); EN_EDIT restores a missing underline (Q62) and moves a full stop out of one (Q72); HI_STEM_FIX fixes a Hindi-only year (Q31); HPD_STEM re-anchors Q61 to a meaning; controls.py retargeted, 18 new controls, 92/92 caught); example-22-may-shift-1 is the one before (figure shift with FIVE figure Qs Q6, Q7 (figure analogy), Q17, Q18, Q19 (figure series) — 25 images laid out at natural size as plain <img> tags on a cdn.testbook.com tab in one 1020×605 region (stem at x 8, options at x 390/535/680/825, row tops 4/124/244/364/484), one zoom save_to_disk after moving the mouse away; cut.py threshold 200, GREYSCALE with the watermark removed for all of Q7 (serif letters/digits; options 2 and 4 are smaller source images, 89×70 and 77×76) and the Q17/Q18/Q19 stems; source HI Part D options are WRAPPED IN SINGLE QUOTES ('हथिनी') — build_txt.unq() strips them so the CSV matches earlier shifts; OPT_FIX_EN/HI keyed '#C'/'#D' swap two GK options so a WRONG official key (Q24, PM-DDKY ₹24,000 crore) becomes right; REP fixes a cluster in both languages (Q8 GJ534); REP_EN/REP_HI split "I. … II. …" statements; FIXED_STEM_L for Q43/Q44, FIXED_STEM for Q48; HPD_RANGE 74–78 from hi[93].comp; controls.py retargeted, 17 new controls, 91/91 caught); example-21-may-shift-3 is the one before (figure-series shift with THREE Qs Q18, Q19, Q20 — 15 images laid out at natural size as plain <img> tags on a cdn.testbook.com tab in one 1000×380 region (stem at x 8, options at x 390/535/680/825, row tops 4/130/256), one zoom save_to_disk after moving the mouse away; cut.py threshold 200 for Q18 options, GREYSCALE with the watermark removed for the Q18 stem and all of Q19/Q20 (small hollow squares/circles fill in at 200); the source Q18 option 2 was a 74×70 shrunken COPY of option 1 → cut.py writes option 1 MIRRORED as option 2 (distinct wrong option, key D kept); OPT_FIX keyed '57897#A'/'87661#D' swaps two GK options so a WRONG official key (Q29, PIB says 57,897) becomes right with the letter unchanged, plus EN_EDIT/HI_STEM_FIX drop "more than"; Q76 stem has its own [BR] — build_en turns the stem's || back into [BR] for passage items so the passage separator stays the only ||; HI Part D passage Q73–Q77 taken from hi[92].comp and its label built from HPD_RANGE; REP_HI rebuilds a source \frac (Q54) as \dfrac after stem() strips KaTeX; FIXED_OPTS for Q44/Q46/Q47, FIXED_STEM for Q45; controls.py anchors retargeted, 13 new controls, 87/87 caught); example-21-may-shift-2 is the one before (figure shift with FIVE figure Qs Q6, Q7 (figure analogy), Q17, Q18, Q19 (figure series) — 25 images + the Q74 option D image (10×11 px word "in", typed via OPT_FIX_EN '#D') laid out at natural size as plain <img> tags on a cdn.testbook.com tab in one 1020×605 region (stem at x 8, options at x 390/535/680/825, row tops 4/124/244/364/484), one zoom save_to_disk after moving the mouse away; cut.py threshold 200 for Q6, Q17–Q19 options, GREYSCALE with the watermark removed for all of Q7 (serif letters, hollow marks) and the Q17/Q18/Q19 stems; the HI Part D passage Q74–Q78 is MISSING in the source (comp empty in en/hi/gu) — build_txt.HPD_PASSAGE holds our own and HPD_RANGE places it; source options carry NO quotes (a repr() dump shows them) — HPD_OPT values and hi_sol_4 keys are bare; REP wraps letter-number analogies with \text{} (Q8, Q9); FIXED_STEM for Q44/Q47/Q48/Q49, FIXED_OPTS for the Q43 fractions; checks.py now also compares every questions-HI Q1–60 row with hi_q1_60.json; controls.py retargeted, 12 new controls, 86/86 caught); example-21-may-shift-1 is the one before (figure shift with THREE figure-series Qs Q18, Q19, Q20 — 15 images laid out at natural size in one 1090×380 region on a cdn.testbook.com tab (stem at x 8, options at x 510/655/800/945, row tops 4/130/256), one zoom save_to_disk after moving the mouse away; cut.py threshold 200 except the Q18 stem (small corner marks) saved GREYSCALE with only the watermark removed; EN RC passage Q76–80 has THREE paragraphs (two [BR]) and its comp starts with the instruction line (stripped by regex, RC_INSTR = ''); HI Part D passage is Q73–Q77 (from hi[92].comp); FIXED_OPTS types Q46 (\dfrac sums) and Q58 (\dfrac{200}{7} …); EN_EDIT + OPT_FIX_EN restore a misspelling the source never had (Q63: all copies spelt every underlined word correctly while the key says A); HPD_OPT completes a truncated Hindi option (Q70); controls.py anchors retargeted, 11 new controls for this paper, 85/85 caught); example-20-may-shift-3 is the one before (figure shift with FIVE figure Qs Q6, Q7 (figure analogy), Q17, Q18, Q19 (figure series) — 25 images laid out at natural size in one 1180×625 region as plain <img> tags on a cdn.testbook.com tab (no fetch needed: the Q7 stem is a 587×147 teal re-drawn image on storage.googleapis.com, which a cross-origin <img> still displays), stem at x 8, options at x 610/755/900/1045, row tops 4/122/273/389/504, one zoom save_to_disk after moving the mouse away; cut.py: threshold 200 for Q6, Q7 stem (teal becomes clean black, the "testbook" watermark disappears), Q17 and Q19, GREYSCALE with only the watermark removed (p > 215 → white) for the Q7 options (small serif letters) and all of Q18 (thin curved hooks); comp of the EN RC passage Q76–80 STARTS with the instruction line, stripped by regex (two paragraphs joined by one [BR]), the five stems carry no instruction (RC_INSTR = ''); HI Part D passage is Q74–Q78 (from hi[93].comp); the source's KaTeX wrappers are stripped by stem(), so every maths stem that needs KaTeX is rebuilt through FIXED_STEM (Q44, Q48, Q49) or FIXED_STEM_L (Q43, Q45) and the options through FIXED_OPTS; OPT_FIX_EN '#D' restores a misspelling the EN source had silently corrected (Q65); controls.py anchors retargeted, the 20-May-S2 controls replaced by 10 for this paper (Q17 option swap and Q7 stem replaced in docx, Q65 misspelling, HI Q64 key, HI Q61 duplicate option, Q73 split, Q75 underline, HI Q68 stem, Q43 plain fraction, HI passage label), 84/84 caught); example-20-may-shift-2 is the one before (figure shift with THREE figure-series Qs Q18, Q19, Q20 — 15 images fetched same-origin, laid out at natural size in one 1010×390 region (stem at x 8, options at x 440/585/730/875, rows about 127 px apart), one zoom save_to_disk after moving the mouse away, threshold 200, no padding; OPT_FIX_EN keyed '#A'/'#B' fixes SWAP two option texts so a non-idiomatic official key (Q66 "on bus") becomes the right word with the key letter unchanged, and '#C' restores a misspelling the EN source had silently corrected (Q63); EN RC passage Q76–80 instruction at the start of each stem, stripped via RC_INSTR; HI Part D passage is Q73–Q77 (from hi[92].comp); FIXED_STEM/FIXED_OPTS build the mixed-number telescoping item (Q45) and the \dfrac options (Q46); controls.py anchors retargeted, the Q37 photo controls dropped and 7 new controls added (Q20 option swap in docx, Q62 restored option, Q62 key, Q35 stem, Q66 option order, Q63 misspelling, Q72 underline), 81/81 caught); example-20-may-shift-1 is the one before (figure shift with FIVE figure Qs Q6, Q7 (figure analogy), Q17, Q18, Q19 (figure series) PLUS a GK photo Q37 (cricket umpire signal — stem image only, text options; FIG/FIGOPT split, figdocx skips the Figure slots for Q37) — 26 images fetched same-origin, laid out at natural size in one 1170×610 region (rows 120 px apart, stem at x 8, options at x 440/585/730/875, Q37 photo at x 1030), one zoom save_to_disk after moving the mouse away; cut.py is now kept in the example folder: threshold 200 for Q6/Q18/Q19, GREYSCALE with only the watermark removed (p > 215 → white) for Q7 (tiny arrow heads) and Q17 (thin diagonals), Q37 photo as cut; cut.py also SWAPS the Q17 option 1 and option 4 images (the figure the rule gives sat in slot 1 while the official key is option 4 — key D kept); EN RC passage Q76–80 is in comp with NO instruction, the instruction line sits at the start of each Q76–80 stem and is stripped via RC_INSTR; HI Part D passage is Q74–Q78; F(a, b, tail) builds '\dfrac{8}{7}(\sqrt{10} + \sqrt{3})' options; checks.py now also fails on duplicate options in the HI Part D txt; controls.py anchors retargeted + 5 new controls, 81/81 caught); example-19-may-shift-3 is the one before (figure shift with THREE figure-series Qs Q18, Q19, Q20 — 15 images fetched same-origin, laid out at natural size in one 960×400 region (stem at x 8, options at x 380/525/670/815, rows 127 px apart), one zoom save_to_disk after moving the mouse away, threshold 200, no padding; FIXED_OPTS builds \dfrac options via F(a, b); the source hangs the HI Part D passage on hi[95..99] (Q76–Q80) but the passage items are Q73–Q77 — build_txt.HPD_RANGE moves it; OPT_FIX_EN '…#C' replaces a duplicated RC option; controls.py anchors retargeted + 4 new controls, 78/78 caught); example-19-may-shift-2 is the one before (figure shift with FIVE figure Qs Q6, Q7 (figure analogy), Q17, Q18, Q19 (figure series) PLUS a GK photo Q38 (stem image only, text options — FIG/FIGOPT split as in 18-may-shift-2, figdocx skips the Figure slots for Q38) — 26 images fetched same-origin, laid out at natural size in one 1160×600 region (rows 120 px apart, stem at x 8, options at x 380/525/670/815, Q38 photo at x 980), one zoom save_to_disk after moving the mouse away, threshold 200 (the Q38 photo is cut without thresholding); HI Part D passage is Q74–Q78 (Q61–Q73, Q79, Q80 standalone); EN RC instruction inline, and a sentence the source repeats is dropped via DUP; OPT_FIX keys '84902#A' / '64900#C' swap two options so a WRONG official key (Q30) becomes right; FIXED_STEM uses \sqrt[3]{…} — checks.py now also flags a bare 'sqrt[' (the old regex only caught 'sqrt{'); controls.py anchors retargeted + 4 Q38/Q7 controls, 76/76 caught); example-19-may-shift-1 is the one before (figure shift with THREE figure-series Qs Q18, Q19, Q20 — 15 images fetched same-origin, laid out at natural size in one 960×410 region (one row per question, stem at x 8, options at x 380/525/670/815, rows 135 px apart), one zoom save_to_disk after moving the mouse away, threshold 200, no padding; EN RC instruction line sits inline before the passage (no [BR]) — PASSAGE_EN regex widened; HI Part D Q76–Q80 stems start with '<u>उपरोक्त गद्यांश के आधार पर प्रश्न का उत्तर दें:</u>[BR]', stripped via HPD_INSTR; FIXED_STEM/FIXED_OPTS for the mixed-fraction, fraction, root and ratio items; controls.py anchors retargeted); example-18-may-shift-3 is the one before (figure shift with FIVE figure Qs Q6, Q7 (figure analogy) and Q17, Q18, Q19 (figure series) — 25 images fetched same-origin, laid out at natural size in one 960×620 region (one row per question, stem at x 8, options at x 380/525/670/815, rows 120 px apart), one zoom save_to_disk after moving the mouse away; Q6/Q17/Q18/Q19 threshold 200, but Q7 (tiny hollow circles/squares and thin serif letters) is saved GREYSCALE with only the watermark removed (p > 215 → white) because every hard threshold filled the hollow marks or broke the letters; EN RC passage Q76–80 instruction line stripped by regex; HI Part D passage is Q76–Q80; FIXED_STEM_L for Q44 (KaTeX inside a sentence); controls.py anchors retargeted); example-18-may-shift-2 is the one before (figure shift with FOUR figure Qs Q11, Q12, Q18, Q19 PLUS a GK photo question Q39 — stem image only, text options: build_txt has FIG (all [FIGURE-BASED] stems) and FIGOPT (stems + figure options), checks.py and figdocx.py honour FIGOPT so Q39 gets '[figure]' + its photo and no 'Figure N' slots; the photo is cut WITHOUT thresholding; 21 images + 3 tiny letter-option images (Q2 C/D 'M'/'P', Q3 A 'MZ', typed via OPT_FIX '#C'-style keys) fetched same-origin, laid out at natural size in one 1300×500 region (Q39 photo and the letter images to the right of the four figure rows), one zoom save_to_disk after moving the mouse away, threshold 200, no padding; EN RC passage Q76–80 taken from Q77's copy (Q76's has 'and and'); HI Part D passage is Q76–Q80; controls.py anchors retargeted, 3 new Q39 controls); example-18-may-shift-1 is the one before (figure shift with FIVE figure Qs Q6, Q7 (figure analogy) and Q17, Q18, Q19 (figure series) — 25 images fetched same-origin, laid out at natural size in one 1000×620 region (one row per question), one zoom save_to_disk after moving the mouse away, threshold 200, no padding; EN RC passage Q76–80 instruction line "<u>Read the following passage …</u>" stripped by regex and Q76's "The following question refers to the passage provided:" prefix removed via EN_EDIT; HI Part D passage is Q74–Q78 (Q61–Q73, Q79, Q80 standalone) — build_txt takes HPD_PASSAGE from hi[93].comp; controls.py anchors retargeted); example-09-may-shift-3 is the one before (figure shift with FOUR figure Qs Q11, Q12, Q18, Q19 — 20 images + the Q1 option D image (typed "B") fetched same-origin, laid out at natural size in one 1000×600 region (one row per question), one zoom save_to_disk after moving the mouse away, threshold 200, no padding; the HI Part D Q76–Q80 passage is MISSING in the source again — build_txt.HPD_PASSAGE holds our own; EN RC passage Q76–80 has no instruction line; HI_STEM_FIX for a Hindi-only stem typo; controls.py anchors retargeted); example-09-may-shift-2 is the one before (figure shift with TWO figure Qs Q9, Q10 — 10 images fetched same-origin, laid out at natural size in one 1000×280 region, one zoom save_to_disk after moving the mouse away, threshold 200, no padding; EN RC passage Q76–80 instruction line stripped via INSTR; HI Part D passage is Q73–Q77 (Q61–Q72, Q78–Q80 standalone); a wrong official key is fixed by swapping option texts through OPT_FIX_EN ({'of': 'against', 'against': 'of'}); FIXED_OPTS builds 'HCF = \( \dfrac{1}{72} \), LCM = …' options; controls.py anchors retargeted); example-09-may-shift-1 is the one before (figure shift with
FOUR figure Qs Q11, Q12, Q18, Q19 — 20 images fetched same-origin, laid out at natural size in one 960×500 region (one row per question,
stem + 4 options), one zoom save_to_disk after moving the mouse away, threshold 200, no padding; EN RC passage Q76–80 has no instruction
line; HI Part D passage is Q76–Q80 (Q61–Q75 standalone); padded colons inside solution PROSE (e.g. "Time of A : time of B") trip the B1
check — reword or wrap; controls.py anchors retargeted); example-08-may-shift-3 is the one before (figure shift with
TWO figure Qs Q9, Q10 — 10 images fetched same-origin, laid out at natural size in one 1000×240 region, one zoom save_to_disk after moving the
mouse away, threshold 200, no padding; EN RC passage instruction line stripped via INSTR; HI Part D passage is Q73–Q77 (Q78–Q80 standalone);
HPD_OPT used to replace arguable Hindi Part D options; controls.py anchors retargeted); example-08-may-shift-2 is the one before (figure shift with FOUR figure Qs Q11, Q12, Q18, Q19 — 20 images + the Q3 option C
image (typed "FA") fetched same-origin, laid out at natural size in one 1200×530 region, one zoom save_to_disk after moving the mouse away,
threshold 200, no padding; EN RC passage Q76–80 has no instruction line; HI Part D passage is Q76–Q80 (Q61–Q75 standalone); Step headings
with pairs like "LI : HD" trip the solution B1 check — write "LI → HD"; controls.py anchors retargeted); example-08-may-shift-1 is the one before (figure shift with
TWO figure Qs Q9, Q10 — 10 images fetched same-origin, laid out at natural size in one 640×520 region, one zoom save_to_disk after moving the
mouse away, threshold 200, no padding; EN RC passage instruction line stripped via INSTR; HI Part D passage is Q75–Q79 (Q80 standalone);
checks.py whitelist adds \pm; controls.py anchors retargeted to this paper); example-07-may-shift-3 is the one before (figure shift with
FOUR figure Qs Q11, Q12, Q18, Q19 — 20 images + 6 small text-option images (Q2 A/C/D, Q4 C, Q5 A, Q66 D) laid out in one 960×480 region,
fetched same-origin, one zoom save_to_disk, threshold 200; OPT_FIX now merges into OPT_FIX_EN/HI ('#A'-style keys work in both);
FIXED_STEM_L for a stem that needs its own KaTeX in each language; ratio options "a : b" auto-wrapped (B1); HI Part D passage from comp;
controls.py anchors retargeted); example-07-may-shift-2 is the one before (figure shift with
TWO figure Qs Q9, Q10 — 10 images, fetched same-origin and laid out at natural size, one zoom save_to_disk, threshold 200; the HI Part D
Q76–Q80 passage is MISSING in the source again — build_txt.HPD_PASSAGE holds our own; EN RC instruction line stripped via INSTR;
Q3 option A image typed via OPT_FIX_EN/HI '#A'; controls.py anchors retargeted to this paper); example-07-may-shift-1 is the one before (figure shift with
FOUR figure Qs Q11, Q12, Q18, Q19 — 20 images + the Q66 option image; FASTER FIGURE ROUTE: open one cdn.testbook.com image URL in
Chrome, fetch() every image same-origin into data URLs, lay them out at natural size (dpr 1), one zoom save_to_disk after moving the
mouse away, crop by the logged positions, threshold 200; English RC passage Q76–80 and HI Part D passage Q76–Q80 both come from comp
with no instruction line; REP_EN/REP_HI split "I. … II. …" statements onto their own lines; OPT_FIX_EN keys '#C' type an option image);
example-06-may-shift-3 is the one before (figure shift with
TWO figure Qs Q9, Q10 — 10 images + Q71 option image laid out in one 1000×240 region, one zoom save_to_disk after moving the mouse away,
threshold 200; the HI Part D Q76–Q80 passage is MISSING in the source (comp empty in en/hi/gu) — build_txt.HPD_PASSAGE holds our own;
EN passage instruction line stripped via INSTR; checks.py needs PROMPT-5-chapter-tagging-addendum.md copied into the script folder);
example-06-may-shift-2 is the one before (figure shift with
FOUR figure Qs Q11, Q12, Q18, Q19 — 20 images laid out in one 1366×540 region, one zoom save_to_disk after moving the mouse away,
threshold 200; source option images Q2 A / Q3 D typed via OPT_FIX keyed '' / '#D'; Hindi Part D passage is Q74–Q78; English RC passage
has no instruction line; checks.py whitelist adds \sin); example-06-may-shift-1 is the one before (figure shift with TWO figure Qs Q9, Q10 — 10 images laid out in one 1130×264 region,
one zoom save_to_disk, threshold 200; FIXED_STEM for a nested root; RC passage Q76–80 with the generic instruction line dropped;
HPD_STEM/HPD_OPT for Hindi Part D fixes); example-05-may-shift-3 is the one before (figure shift with
FOUR figure Qs Q11, Q12, Q18, Q19 — 20 images laid out in one 1060×505 region, one zoom save_to_disk; Q2 option images typed via
FIXED_OPTS; RC passage Q76–80 (comp, all five identical); HI Part D passage Q76–Q80; run the scripts WITHOUT python -I, or base.py
cannot be imported — only the source data is untrusted and it is read as JSON); example-05-may-shift-2 is the one before (figure shift with
THREE figure Qs Q12, Q13, Q20 — 15 images laid out in one 1100×420 region, one zoom save_to_disk, move the mouse away first
or the cursor lands in the cut; cloze blanks "______ A ______" rebuilt; HPD_OPT used for spelling variants); example-05-may-shift-1
is the one before and the FIRST NO-FIGURE example (FIGQ = set(), checks.py fails if a figures.docx is present or [FIGURE-BASED] appears, docx controls
replaced by a 'stray figures docx' control; RC passage Q76–80 with the generic instruction line dropped; OPT_FIX_EN keys may be
'value#L' to fix one of two identical options); example-04-may-shift-3 is the one before
(figure shift; figures fetched same-origin from cdn.testbook.com, laid out absolutely, one zoom save_to_disk; Hindi Part D passage
label Q75–Q79 set in build_txt; cloze words (D)/(E) rebuilt as "(D) <u>pacing</u>"); example-04-may-shift-2 is the one before
(figure shift; REP_EN / REP_HI for language-specific stem anchors such as a source KaTeX fraction that only one language has;
checks.py exempts SSC bilingual HI options like 'आदित्य-एल1 (Aditya-L1)' from the digit-set test and knows \overline / \ldots);
example-30-apr-shift-3 is the one before that
(figure shift, paths relative to the script folder; HPD_OPT keyed by option INDEX; hi_sol_4 maps option keys through NFC so
composed/decomposed nukta letters in the source never break opt_bullets); example-30-apr-shift-2 is the one before; example-30-apr-shift-1 adds KEY_FIX (key override), HPD_OPT (Hindi
Part D option fix) and the cloze-passage blank rebuild; example-04-may-shift-1 is the first one.

# SSC GD 2026 PYQ conversion — method (set 2026-11-25, first paper: 04 May 2026 Shift 1, live)

## Source
- Question data: XamToppr's file store, `git clone --depth 1 https://github.com/xamtoppr/sscgdpyp2026.git`
  (github.io and cdn.testbook.com are blocked from the shell; git clone works).
  One HTML per shift: `SSC GD Constable 2026 Official Paper (Held On DD Mon, 2026 Shift N)_Multilingual.html`.
- Each file holds `Q_DATA_ALL = {en:[100], hi:[100], gu:[100]}`. Extract with node + vm (bracket-match the
  object literal). Fields: n, si (0 Reasoning, 1 GK, 2 Maths, 3 English, 4 Hindi), text, comp (passage),
  opts[4], cidx (0-3 = key), sol (Testbook's solution — DO NOT COPY, write our own).
- English paper = en[0..79] (si 0-3). Hindi paper Q1-60 = hi[0..59] (SSC's own Hindi — use it verbatim,
  do not translate). Hindi Part D = hi[80..99] (si 4) → global Q61-80 of the Hindi paper.
- 27 May Shift 2 has NO Hindi in the source — DROPPED by Ashish (2026-11-25). Do not build it.
- 27 May Shift 1 Q75 (English, error spotting) has only 3 options in the source (looking forward / to meet /
  my colleagues; key = "to meet"). Ashish's rule: add our own realistic 4th option D = `No error`, keep the
  official key B, and mention the added option in the delivery report. Same rule for any other item found
  with a missing option: write one realistic option, never change the key.
- Build order and status: SHIFTS.md (59 papers). The next shift = the first row marked `todo`.
- The data is copied from Testbook. Questions/options/keys are SSC's; solutions and figure watermarks are
  Testbook's. Figures: open the shift page in the user's Chrome (Claude in Chrome), rebuild the body with
  the figure <img>s at natural size (dpr 1), screenshot with save_to_disk, crop locally, threshold at 150
  to pure black/white (removes the faint Testbook watermark digits), save PNG. Never upscale.
- Dates/shifts were verified on 58/60 files against SSC's own response sheets (Part D only); keys for
  Part D can be spot-checked from the green "correct option" cells in those sheets.

## Output per shift (one folder, zip it)
ZIP LAYOUT (Ashish, 2026-11-25): the zip holds ONE folder named <prefix>/ (added first), and inside it the files in
this order: questions-EN.csv, questions-HI.csv, solutions-EN.csv, solutions-HI.csv, then questions-EN.txt,
questions-HI-partD.txt, then figures.docx (if any). Do not ask the user to attach the kit — clone it as shown above.
`ssc-gd-2026-<dd>-<mon>-shift-<n>` prefix: questions-EN.txt, questions-HI-partD.txt, figures.docx (only if
the shift has figure Qs), questions-EN.csv, questions-HI.csv, solutions-EN.csv, solutions-HI.csv.
PAPER line: `SSC GD Constable 2026 <Mon> <DD> Shift <n>`; docx title `SSC GD Constable 2026 – DD Mon 2026 – Shift n – Figures`.
Questions CSV header: `qNum,subject,chapterId,exam,year,text,option_A,option_B,option_C,option_D,correct`.

## Ashish's standing rules (on top of PROMPT-1/2/5-GD + addendum)
- Reasoning and Maths solutions: AT LEAST 4 `Step`/`चरण` headings (a genuine check step is fine).
- GK solutions: AT LEAST 5 bullets + an Exam Facts / अतिरिक्त तथ्य block with AT LEAST 2 facts.
  Check every fact; don't state past events as future (e.g. Asian Games 2026 already happened).
- English Part D: 2-3 context bullets + one bullet per option. Hindi Part D: same, in Hindi, `याद रखें:` trick.
- Solve every question independently; honest-key policy (carry the key, flag disagreements).
- B1 padded colons KaTeX-wrapped in question cells AND solutions/tricks.
- GD 2026 Hindi Part D has many official-terminology items (Police custody, Remand, Memorandum …) with no
  chapter id — tag `hindi.other` and report the count.
- Difficulty tags (from 29 May S2): questions CSVs end with a `difficulty` column — easy / moderate / hard (Q1–60 same in EN and HI). Solution figures where the maths needs one (geometry, mensuration paths, etc.): draw it (solfig.py), add 'Q.n' / 'Solution' / picture to the figures docx, and say "(see the figure)" / "(चित्र देखें)" in the solution.
- Run checks.py (0 failures) + controls.py (all caught) before delivery; then read the assembled text.
- Upload: Ashish drops the files into batch-uploader.html himself (file upload into his browser is not
  allowed from chat), then runs "Build SSC GD PYQ page". Claude can verify Firestore from his admin login
  and check the Pages deploy.

## Done
- 04 May 2026 Shift 1 — live (Q15 stem misprint flagged, key D carried; Q12 key C carried).
- 27 Apr 2026 Shift 2 — built 2026-11-25 (1 figure Q16; flags: Q23 Gaur dance key Holi carried, HI Q61 पिंजड़ा variant,
  Q72 option "0n" carried, Q10 "?" added, HI Q10 source cell rebuilt).
- 28 Apr 2026 Shift 1 — built 2026-11-25 (NO figure questions, so no figures.docx; flags: Q44 EN "6,25" read as 6.25 from
  the Hindi paper, Q20 Cyrillic "М" in SZHM normalised to Latin M, Q72 option "0n" carried, HI Part D Q66 बैज vs पहचान पत्र
  arguable — key A carried; HI Q46 source had a TAB for \t in \times — rebuilt; 6 hindi.other terminology items).
- 28 Apr 2026 Shift 2 — built 2026-11-25 (NO figure questions, no figures.docx). Corrections Ashish asked for: HI Part D Q71
  (source repeated Q70 "सूचना पट") REPLACED by our own item "नियंत्रण कक्ष" (key B); EN Q69/Q78 "0n" → "on", Q73 "al" → "at",
  Q78 "ät" → "at"; Q38 option D reworded to "Duty-free import of goods to develop the zone" (real SEZ developer incentive, key D kept);
  Q52 stem "5 times more than B" → "6 times B" (key 500% kept); HI Q51 option D 36 → 96; Q46 "*" → ×; 7 hindi.other.
  STANDING RULE from here: fix misprinted options (0n, al, ät …) to the intended word, replace a duplicated item with our own,
  and reword an ambiguous/wrong stem or option so the official key becomes right — never change the key letter; list each change.
- 28 Apr 2026 Shift 3 — built 2026-11-25 (figure Qs Q11, Q12 — stem + 4 options each). Source Q11 option 1 was Testbook's
  annotated SOLUTION image (handwritten arrows) — rebuilt as our own clean shaded heptagon in a frame (flood-filled copy of
  option 2's outline). Corrections: Q29 option A 1932 → 1950 (World Archery's own history: by 1950 the IOC recognised FITA;
  key A kept); Q30 stem had no question — added "Which satellite mission's data is best suited for this task?" (EN + HI);
  Q31 option "SSLP" → "SSLV"; Q61 missing blank inserted, option B "talk the wal" → "talk the wall"; Q73 option A
  "or" → "and"; Q77 passage "identify their ___B___ triggers" → "keep track of their ___B___ triggers" (unknown also fitted);
  Q78 option D "S0" → "too" (intended "so" would also have been correct); HI Q70 option A completed ("… इकट्ठा करना");
  HI Q72 "होगा:" → "होगी?"; HI Q74 stem reworded to "आधिकारिक लिखित रिपोर्ट" (पंचनामा was arguable); HI Q79 option D
  "गति और समयबद्धता से" → "सटीकता और समयबद्धता दोनों से". Carried verbatim: Q6 "atleast", Q42 "29 of 2". 6 hindi.other.
- 29 Apr 2026 Shift 1 — built 2026-11-25 (figure Qs Q12, Q13 — stem + 4 options each, all clean, threshold 150). Source Q68
  option A was a 10×11 px image of the word "in" — typed as text. Corrections: Q36 stem "largest saltwater lake" →
  "largest brackish-water (saltwater) lagoon" (EN) / "खारे पानी की लैगून झील" (HI) — Sambhar is the largest inland salt lake,
  so the old stem was arguable; key C Chilika kept. Q71 missing blank inserted ("tripped _____ the heap"); Q72 and Q75
  underlines restored (<u>aimed at bringing up</u>, <u>reaffirmed again his commitment</u>); Q78 option "shal" → "shall";
  HI Q63 option C "अकसर" (an accepted variant spelling of अक्सर) → "अकसार" so only the key B is correct; HI Q74
  "<u>सही</u> … क्या होगी:" → plain "सही … क्या होगी?". Hindi Part D passage is Q75–Q79 (Q80 standalone), not Q76–Q80.
  Carried verbatim: Q14 option D "U064", Q47 "What are the measure", option casing in Q64/Q65/Q78/Q80. All keys agreed.
  10 hindi.other (terminology / police-duty meaning items).
- 29 Apr 2026 Shift 2 — built 2026-11-26 (figure Qs Q11, Q12 — stem + 4 options each; Q12 stem has serif letters, cut at
  threshold 200, the rest at 150). All 80 EN keys and 20 HI Part D keys agreed. Corrections: Q32 stem adds "take g = 10 m/s²
  on Earth" (EN + HI) — 117 N is 700 ÷ 6, so g = 10 was assumed; Q38 stem "schools?" → "schools." (HI "की?" → "की।");
  Q66 options "Trivia" → "Trivial", "Usefu" → "Useful"; Q69 missing blank inserted ("blind _____ their own faults");
  Q72 option "10" → "on" (not "to": "look to the matter" is arguable); Q73 underline restored and options "n accordance
  for/on" → "in accordance for/on"; Q75 underline restored; Q76–80 cloze passage had bare letters for blanks — rebuilt as
  ___A___, ___B___, ___D___ and "(C) <u>cognitive</u>", "(E) <u>influence</u>"; Q80 stem adds "as it is used in the passage"
  (Weakness opposes the noun, Neglect the verb); HI Q72 "होगाः" → "होगी?"; HI Q77 option "एजसी" → "एजेंसी"; HI passage
  "चेन्" → "चेन". Carried verbatim: Q25 option "Kala Aur Budhdha Chand", option casing in Q65/Q67/Q68, HI Q62 "तीरथ",
  HI Q73 key ड्यूटी डायरी (रोज़नामचा/general diary is the formal term). 6 hindi.other.
  NOTE: in this file the English cloze passage sits INSIDE each Q76–80 stem (comp is empty) — split instruction /
  passage / question in build_txt.cloze(); the Hindi passage is in comp with a trailing "[BR]उपरोक्त गद्यांश …" line.
- 29 Apr 2026 Shift 3 — built 2026-11-26 (figure Qs Q12, Q13 — stem + 4 options each, all clean, threshold 200; every cut padded
  with a 4 px white margin because Q12 option 1 is natively 65×58 and the docx check needs ≥ 60 px — never upscale, pad instead).
  Figures were fetched same-origin: open one cdn.testbook.com image URL in Chrome, rebuild the page with all 10 imgs at natural
  size (dpr 1), one zoom with save_to_disk, crop locally. All 80 EN keys and 20 HI Part D keys agreed. Corrections: Q1 option
  "BZ1" → "BZJ" (EN + HI; ? = XVF + 4); Q37 stem "In June 2024" → "In August 2024" (EN) / "जून" → "अगस्त" (HI) — the PMAY-G
  2 crore rural houses were approved on 9 Aug 2024, the 10 Jun 2024 decision was 3 crore rural + urban, so option 3 was arguable;
  key 2 kept. Q71 option D "into" → "onto" ("translate from Sanskrit into English" is also right; key "to" kept); Q72 and Q75
  underlines restored; Q73 stray punctuation removed ("felt: ill", "when; he", "he; leaned", "distance: his"); Q79 options
  "shal" → "shall", "Wil" → "will"; Q76–80 one passage used for all five (source had uneven blank lengths/quote styles);
  HI Q29 option "पॉन्डिक्षेरी" → "पॉन्डिचेरी"; HI Part D Q67 stray space in 'कुख्यात '; HI Q74 "<u>सही</u> … क्या होगी:" →
  plain "सही … क्या होगी?". Hindi Part D passage is Q75–Q79 (Q80 standalone). Carried verbatim: Q24 "kalbelia", Q27 "literateur",
  Q58 options "25 percentage", Q60 "fourth proportion", option casing in Q63/Q66/Q68. Q5 (LCM) and Q6 (notes) sit in Reasoning
  but are tagged quant.lcm-hcf / quant.number-system. 8 hindi.other.
- 30 Apr 2026 Shift 1 — built 2026-11-26 (figure Qs Q11, Q12 — stem + 4 options each, all clean, threshold 200, native size, no padding
  needed). KEY: Q28 (5000 m race walk record 19:24.48) — source en/hi cidx = A "Tushar Panwar", but the source's own GU cidx = C and
  Testbook's solution in all three languages says Nitin Gupta, who set the record (20th National Youth Athletics Championships, Patna,
  10 Mar 2025) — so the official key is C; shipped C in EN + HI (KEY_FIX in build_txt.py). All other 79 EN and 20 HI Part D keys agreed.
  Corrections: Q17 option "SBlU" → "SBIU" (EN + HI); Q66 option "Concea" → "Conceal"; Q72 options "al"/"ïn"/"01" → "at"/"in"/"on";
  Q73 and Q75 underlines restored; Q76–80 passage blanks rebuilt as ___A___, ___B___, ___E___ and "(C) <u>gallantry</u>",
  "(D) <u>conspicuous</u>" (Q78/Q79 test those words), one passage for all five (Q80's copy had "different different"); HI Q11
  "(: :)" → "(::)" (B1); HI Q17 "रूप रूप" → "रूप"; HI Part D Q61 option A "बारात" (an accepted variant of बरात) → "बारत" so only the key
  B is correct; HI Q72 "<u>सही</u> … क्या होगा:" → plain "सही … क्या होगी?"; HI Q75 stem reworded to "…अपने सभी थानों और कार्यालयों को एक
  साथ भेजी जाने वाली आधिकारिक लिखित सूचना…" (key परिपत्र; the bare stem also fitted सूचना पत्र); HI Q76 stem was a copy of Q75 — replaced
  by "गद्यांश में भारत की आंतरिक सुरक्षा के लिए तैनात किन अर्धसैनिक बलों के उदाहरण दिए गए हैं?" (options/key C unchanged). Hindi Part D
  passage is Q76–Q80 (Q75 standalone). Carried verbatim: Q42 "(19 of 2)", Q30 option "Space tourism and station support" (best fit,
  key C), option casing in Q66/Q67. 11 hindi.other (Q65–Q75 police/office terminology and duty-meaning items).
- 30 Apr 2026 Shift 2 — built 2026-11-26 (figure Qs Q12, Q13 — stem + 4 options each, all clean, threshold 200, native size, no padding).
  All 80 EN and 20 HI Part D keys agreed (en/hi cidx = gu cidx = source solution line on all 100). Corrections: Q1 options A "A" and
  D "Y" were truncated in the source (EN + HI) — rebuilt as "IA" and "JY" (neither fits; key B IY kept); Q10 EN options "2400"/"1920"
  → "240O"/"192O" (the HI paper already had O); Q11 option "2160" → "216O" (EN + HI); Q14 EN option "J0310" → "JO310" (as in HI) and
  stem "?: MS710" → "? : MS710" inside the KaTeX span; Q29 stem had no distance information — added "An exoplanet orbits its star at
  the same distance at which the Earth orbits the Sun." (EN + HI), key "Similar temperature" kept; Q64 had NO misspelt word (all four
  correct) — option D "Unscrupulous" → "Unscrupilous" (the misspelling the key intends); Q68 "sentence ._____" → "sentence.||_____";
  Q72 and Q75 underlines restored; Q77 option "shal" → "shall"; Q76–80 one passage (Q76's copy), blanks ___A___/___B___/___C___ and
  "(D) <u>restriction</u>", "(E) <u>illustrates</u>". HI Part D: Q68 stem reworded to "सुरक्षा कर्मियों की ड्यूटी का समय, स्थान और कार्य
  तय करने वाली योजना क्या कहलाती है?" (प्रक्रिया also fitted the bare stem; key ड्यूटी प्लान); Q70 duplicate option D "खेल के लिए" →
  "यात्रा के लिए"; Q74 "<u>सही</u> … क्या होगी:" → plain "सही … क्या होगी?"; Q79 option C "आंतरिक" → "राष्ट्रीय" (BSF guards the
  borders, so "internal" was arguable; key C kept). Hindi Part D passage is Q75–Q79 (Q80 standalone). Carried verbatim: Q23 Nati
  "fast-paced, vigorous" (best fit), option casing in Q63/Q65, Q5 (LCM) and Q6 (SI) in Reasoning tagged quant.lcm-hcf /
  quant.simple-interest. 9 hindi.other (Q64–66, Q70–74, Q80); Q67–69 tagged hindi.anek-shabd.
- 30 Apr 2026 Shift 3 — built 2026-11-26 (figure Qs Q11, Q12 — stem + 4 options each, all clean, threshold 200, native size, no padding;
  Q11 option 3 is a TCS snip of a different size (105×128) but a clean letter figure — shipped as is). All 80 EN and 20 HI Part D keys
  agreed (en/hi cidx = gu cidx = source solution line). Corrections: Q7 option C was an image of the word "UNIFORM" — typed (EN + HI);
  Q33 stem "in February 2025" → "in November 2024" (EN) / "फरवरी 2025" → "नवंबर 2024" (HI) — K. Sanjay Murthy was named CAG on 18 Nov and
  sworn in on 21 Nov 2024; Q34 stem "The Manmohan Singh Committee (1991) is known for:" → "The economic reforms of 1991, launched under
  Finance Minister Manmohan Singh, are mainly known for:" (EN + HI; there is no such committee, key A kept); Q38 stem reworded to "According
  to a study published in 2024, about ___ … lack the diversity in diet suggested by the WHO" (EN + HI; it was a 2024 NMJI study, not a WHO
  suggestion; key 77% kept); Q63 bold word restored (<u>considerable</u>); Q65 EN option "Wretchedness" → "Wrechedness" (the HI/GU copies
  keep the misspelling the key intends; EN had all four correct); Q72 options "0n"/"ãI" → "on"/"at"; Q73 and Q75 underlines restored; Q74
  "C. … milk. D. They looked" split onto its own line; Q76–80 one passage (Q76's copy), blanks ___A___/___B___/___C___ and "(D) <u>vibrant</u>",
  "(E) <u>heritage</u>"; Q80 stem adds "as it is used in the passage" (inheritance is the legal sense). HI Part D: Q63 option D "ढांकना"
  (ढाँकना is an accepted variant) → "ढ़कना" so only the key A is correct; Q72 "<u>सही</u> … क्या होगी:" → plain "सही … क्या होगी?"; Q74 stem
  → "पुलिस विभाग के कार्य-नियमों की संकलित पुस्तक क्या कहलाती है?" (संहिता also fitted the bare stem; key नियमावली); Q75 stem → "अपराध होने पर
  पुलिस द्वारा अपराधियों के विरुद्ध उठाया गया कदम क्या कहलाता है?" (उपाय fitted the old "अपराध रोकने के लिए" stem better; key कार्रवाई); Q77
  zero-width space removed from option C; Q80 option "व्यापार बढाना" → "बढ़ाना"; passage "रहता है है कि" → "रहता है कि". Hindi Part D passage is
  Q76–Q80 (Q75 standalone). Carried verbatim: Q42 "(24 of 1)" / "(24 का 1)", Q39 "did … ultimately annexed", Q46 "One of the diagonal", option
  casing in Q63/Q65/Q67/Q68. 6 hindi.other (Q65, Q68–Q72).
- 04 May 2026 Shift 2 — built 2026-11-26 (figure Qs Q10, Q11 — stem + 4 options each, all clean, threshold 200, native size, no padding).
  All 80 EN and 20 HI Part D keys agreed (en/hi cidx = gu cidx on all 100). Source images typed as text: Q1 option D "PC" (EN + HI),
  Q69 option B "in". Corrections: Q35 stem "artificial intelligence action plan launched … in 2025" → "national artificial intelligence
  mission approved by the Union Cabinet in March 2024" (EN + HI; IndiaAI Mission was approved on 7 Mar 2024; key A kept); Q37 stem
  "provides" → "provided … until 2020" (EN + HI; MEIS was withdrawn from 1 Jan 2021); Q39 stem "fight with the British in Jhansi" →
  "Rani Lakshmi Bai of Jhansi fight against the British in 1857–58" (EN + HI; "with" was ambiguous); Q50 "5 times more than B" → "6 times B"
  (EN + HI; 80% fitted the other reading; key 83.33% kept); Q44 EN stem "0.63̅" → \( 0.6\overline{3} \) and EN options A/D "0.64"/"0.69" →
  recurring \( 0.6\overline{4} \) / \( 0.6\overline{9} \) as in the HI paper; Q47 EN option "4:3" padded and KaTeX-wrapped like the other
  three; Q61 missing blank inserted ("leave his friend to _____."); Q65 EN option "Valedictory" → "Validictory" (the HI/GU copies keep the
  misspelling the key intends; EN had all four correct); Q70 stem "stiches" → "stitches"; Q73 and Q75 underlines restored; Q76–80 passage
  blanks rebuilt as ___A___ … ___E___ (all five copies identical). HI Part D: Q64 option A "बीबी" (an accepted variant of बीवी) → "बीवि" so only
  the key B is correct; Q66/Q67 stray space in 'अस्वस्थ ' / 'आजाद '; Q72 "होगाः" → "होगी?"; Q74 stem "किसी क्षेत्र की स्थिति का निरीक्षण
  करना क्या कहलाता है?" (gave away the key) → "पुलिस अधिकारी द्वारा किसी थाने, चौकी या क्षेत्र की व्यवस्था को मौके पर जाकर जाँचना-परखना क्या
  कहलाता है?" (key निरीक्षण). Hindi Part D passage is Q76–Q80 (Q75 standalone). Carried verbatim: Q42 "(28 of 2)", Q46/Q47 "One of the
  diagonal", Q57 "A car cover", Q62 option "The lightening open", Q64 option "complain", Q33 key Visvesvaraya, HI Q5 masculine verbs for
  girls, HI Q70 option "आपरेशन". 4 hindi.other (Q65, Q70–Q72).
- 04 May 2026 Shift 3 — built 2026-11-26 (figure Qs Q12, Q13 — stem + 4 options each, all clean, threshold 200, native size, no padding).
  All 80 EN and 20 HI Part D keys agreed (en/hi cidx = gu cidx = source solution line on all 100). Corrections: Q29 stem "St. Paul's
  Cathedral" → "St. Paul's Cathedral, Kolkata" (EN) / "कोलकाता के सेंट पॉल्स कैथेड्रल" (HI) — Burne-Jones's west window is in Kolkata, not
  London; Q40 stem "In 2025, IMF in its World Economic Outlook" → "In July 2025, IMF in its World Economic Outlook Update" (EN + HI; April
  2025 said 6.2%, July 6.4%; key 6.4% kept); Q63 '"Fortunate" ?' → '"Fortunate"?'; Q64 had NO misspelt word (all four correct) — EN option A
  "Treacherous" → "Treachearous" (the HI/GU copies keep the misspelling the key intends); Q68 missing blank inserted ("_____ hearing the
  news"); Q72 and Q75 underlines restored; Q73 "storm. C. Entering" split onto its own line; Q76–80 one passage, blanks ___A___/___B___/___C___
  and "(D) <u>pacing</u>", "(E) <u>examined</u>", stray " ," removed; Q78 options "nm"/"ner" → "him"/"her" (EN + HI copy). HI Part D: Q63
  option A "कोशी" (Nepal's official spelling, an accepted variant) → "कौसी" so only the key B कोसी is correct; Q66 option D "अभियोग गठन" (also
  meant charge framing) → "अभियोग वापसी" (key B आरोप निर्धारण); Q67 stray space in 'कार्य '; Q68 stem "जब किसी कर्मी की ड्यूटी बदल दी जाती है"
  → "जब किसी कर्मी को उसके कार्यस्थल या पद से हटाकर दूसरे स्थान पर भेज दिया जाता है" (प्रमोशन also changes duty; key स्थानांतरण); Q74
  "<u>सही</u> … क्या होगी:" → plain "सही … क्या होगी?"; Q79 option B "आंतरिक सुरक्षा" → "राष्ट्रीय सुरक्षा" (border security is not internal;
  key B kept); Q80 option D "सीलिंग" (sealing IS a way to protect a scene) → "सजावट" (key B सुरक्षा). Hindi Part D passage is Q75–Q79 (Q80
  standalone). Carried verbatim: Q42 "(28 of 1)" (EN + HI), Q45/Q46 "One of the diagonal", Q57 "two number", Q66 option "sore" and Q68 option
  casing, Q70 key "Take the injured man…" (imperative active), Q73 "something alarming, her suitcase" comma splice. Q5 and Q6 sit in Reasoning
  but are tagged quant.number-system / quant.average. 8 hindi.other (Q64–66, Q69, Q71–74).
- 05 May 2026 Shift 1 — built 2026-11-26 (NO figure questions, so no figures.docx; zero figures confirmed three ways: no <img> in
  en[0..79] text/opts/comp or hi[0..99], no [FIGURE-BASED], keyword sweep). All 80 EN and 20 HI Part D keys agreed (en/hi cidx = gu cidx
  on all 100). Corrections: Q2 option A "N" was truncated in the source (EN + HI) — rebuilt as "NY" (does not fit; key C NX kept); Q22
  option A "Dhol, Harmonium, and Manjira" → "Dhol and Tirududi (jingle sticks)" (EN) / "ढोल और तिरुडुडी (घुँघरू वाली छड़ियाँ)" (HI) —
  harmonium and manjira are not the Gaur Maria accompaniment; key A kept; Q33 stem "Fred Darrington Award for Excellence in Art and
  Culture" → "Fred Darrington Sand Master Award" (EN + HI; the real name, Weymouth UK, April 2025; key A kept); Q34 stem adds "the
  longest river of peninsular India" (EN + HI; the Cauvery is also called Dakshin Ganga in some books; key Godavari kept); Q63
  options C and D were both "Exaggerate" (GU too) — C → "Exagerate" so only the key D is correct; Q66 option "Professiona" →
  "Professional"; Q7/Q40 statement II moved to its own line; Q68 "following. Something" → "following.||Something"; Q73/Q74
  jumbled sentences split onto their own lines; Q75 underline restored (<u>from the flea market with a gilded frame</u>); Q43/Q45/
  Q46/Q53–Q57 KaTeX rebuilt (EN plain "2 : 1", "(7/5)", "12\(\sqrt{3}\)" made like the HI paper); HI Q16 note "1 and 3" →
  "1 और 3"; HI Q51 option D 4900 → 4850 (as in EN/GU). HI Part D: Q67 stem → "…अच्छे कार्य के लिए प्रशंसा-पत्र या पदक दिया जाता है…"
  (key पुरस्कार); Q72 option B "गवाह से दोबारा पूछताछ" (sounded like re-examination) → "गवाह से विरोधी पक्ष द्वारा पूछताछ (जिरह)"
  (key B kept); Q73 stem → "अपराध होते समय घटनास्थल पर मौजूद रहकर घटना को अपनी आँखों से देखने वाले व्यक्ति…" (आरोपी/संदिग्ध also
  fitted "मौजूद व्यक्ति"; key साक्षी); Q74 stem "…किया गया कार्य…" → "किसी मामले में पुलिस द्वारा कानून के अनुसार उठाया गया कदम…"
  (option कार्य fitted the old stem; key कार्रवाई); Q75 stem "अतिरिक्त सुरक्षा लगाना" → "शांति बनाए रखने के लिए पुलिस बल की तैनाती और
  ज़रूरी प्रबंध करना" (सुरक्षा विस्तार also fitted; key सुरक्षा व्यवस्था); passage "विश्वास विश्वास" → "विश्वास"; Q77 option "शिक्षा
  शिक्षा का" → "शिक्षा का". Hindi Part D passage is Q76–Q80 (Q75 standalone). English Q76–80 is a reading-comprehension passage
  (not a cloze), tagged eng.reading-comprehension. Carried verbatim: Q5/Q6 hypothetical calendar data, Q42 "(33 of 2)", Q60 "fourth
  proportion", Q56 "two number", option casing in Q66/Q67/Q72, Q58/Q59 "Rs." in options, HI Q61–Q63 underlined अशुद्ध/शुद्ध. Q12
  (heads and legs) sits in Reasoning but is tagged quant.algebra. 9 hindi.other (Q64–Q72).
- 05 May 2026 Shift 2 — built 2026-11-26 (figure Qs Q12, Q13, Q20 — stem + 4 options each, all clean, threshold 200, native size, no padding;
  first shift with three figure questions). All 80 EN and 20 HI Part D keys agreed with my own solving (en/hi cidx = gu cidx on all 100).
  KEY NOTE: HI Part D Q64 — Testbook's solution text names कमज़ोर (A) but en/hi/gu cidx all say B कमजोर; both spellings are standard, so
  option A was made a misspelling and key B carried. Corrections: Q2 stem "GT : JY" → "GT : IY" (EN + HI; J is +3 while FR : HW is +2, +5,
  so no single rule gave the key KS); Q16 nonce words "Disgarge"/"Disguse" → "Disgorge"/"Disguise" (EN + HI; order and key 12345 unchanged);
  Q40 stem "In 2025, IMF in its World Economic Outlook" → "In July 2025, IMF in its World Economic Outlook Update" (EN + HI; April 2025 said
  6.3% for 2026, July 6.4%; key kept); Q61 missing blank inserted ("Rahul _____ on the Army…") and option "threw in the towe" → "towel"; Q63
  option C "Raucous" (also correctly spelt) → "Raucus"; Q64 bold word restored (<u>agony</u>); Q66 "Concea" → "Conceal"; Q71 and Q75
  underlines restored; Q73 "warren. D. One little boy" split onto its own line; Q76–80 one cloze passage, blanks ___A___/___B___/___C___ and
  "(D) <u>reminisce</u>", "(E) <u>evolves</u>"; Q80 option B "Grows" (evolve = develop/grow) → "Slows"; Q43/Q44/Q46/Q49/Q55/Q58/Q59 KaTeX
  rebuilt (EN plain "4/7", "2^{5} x 3^{2}", "4:7" made like the HI paper, all four Q46 ratios padded and wrapped); HI Q33 options B–D were
  English → "18 से 60 वर्ष" etc.; HI Q42 "22 x 2" → "22 × 2". HI Part D: Q62 option B "व्यक्ति" (a correct word) → "वयक्तिक"; Q63 options C
  "मसजिद" (older accepted variant) → "मसजीद" and D "मस्जिदों" (correct plural) → "मस्जीद"; Q64 option A "कमज़ोर" → "कमजौर"; Q70 option D
  "अग्रेषण" (forwarding also fitted "भेजी जाती है") → "आदेश"; Q71 option D "सील ज़ोन" (also a sealed-off area) → "पार्किंग ज़ोन"; Q75
  "<u>सही</u> … क्या होगी:" → plain "सही … क्या होगी?". Hindi Part D passage is Q76–Q80 (Q75 standalone). Carried verbatim: Q21 option
  "Panj Piaras", Q36 "chieftains", Q46/Q47 "One of the diagonal", Q52 "is Rs. 6000 and Rs. 8000", Q56 "employed in a work", Q73 "parent’s",
  Q75 option casing ("she made …"), Q80 option "Repeat", HI Q56 "A और B … लगाया गया है". 6 hindi.other (Q65–Q67, Q73–Q75); Q69–Q72 tagged
  hindi.anek-shabd.

- 05 May 2026 Shift 3 — built 2026-11-26 (figure Qs Q11, Q12, Q18, Q19 — stem + 4 options each, all clean, threshold 200, native size, no
  padding; first shift with four figure questions). All 80 EN and 20 HI Part D keys agreed with my own solving (en/hi cidx = gu cidx on all
  100). Source images typed as text: Q2 options A "J" and C "H" (EN + HI). Corrections: Q2 option B "∈" → "E" (EN + HI; key G kept); Q4 "? ,"
  → "?,"; Q40 stem "What position will it naturally attain?" → "In which position will the plane of the loop naturally settle with respect to
  the field lines?" (EN) / "क्षेत्र रेखाओं के सापेक्ष लूप का तल स्वाभाविक रूप से किस स्थिति में आ जाएगा?" (HI) — key "Perpendicular" is true of the
  plane, not of the loop's axis; Q63 four underlines restored and option D "melodies" → "meloudies" (the misspelt word as it stands in the
  sentence); Q64 EN option "silhouette" → "silouette" (the HI/GU copies keep the misspelling the key intends; EN had all four correct); Q71
  option "ower" → "over"; Q74 underline restored; Q75 had NO error after Testbook's clean-up — "for hours" → "for hour" in stem and option C
  (the error Testbook's own solution describes; key C kept); Q78 "harmfu" → "harmful"; RC passage "osteoporosis a condition" →
  "osteoporosis—a condition" (as quoted in Q79); B1 wraps Q3/Q5/Q13/Q14/Q15/Q20/Q54; Q43/Q44/Q45/Q48/Q50 KaTeX rebuilt (\frac → \dfrac,
  EN "x" → \times, split \sqrt spans joined); HI Q57 "5 गुना अधिक कुशल" / "3 गुना अधिक कुशल" → "5 गुना कुशल" / "3 गुना कुशल" (as in EN "5 times as
  efficient"). HI Part D: Q62 option A "गोलियों की बाढ़" (बाढ़ = a volley of fire, also correct) → "गोलियों के बौछार"; Q63 option C "कई बैंक
  कर्मचारियों ने प्रदर्शन किया" (also a correct sentence) → "बैंक के कई कर्मचारियों ने प्रदर्शन किए"; Q64 "कौन -सा" → "कौन-सा" and "<u>सही</u>" →
  plain "सही"; Q65 stem → "…उसके वर्तमान कार्यस्थल से हटाकर दूसरे स्थान पर नियुक्त कर दिया जाता है…" (तैनाती also fitted "भेजा जाता है"; key
  स्थानांतरण); Q68 stem "प्रशिक्षण देने की प्रक्रिया" (gave away the key) → "उनके काम के लिए आवश्यक कौशल, अभ्यास और जानकारी देने की प्रक्रिया" (key
  प्रशिक्षण); Q69 stem "समय पर ड्यूटी पर नहीं आता" (= late, not absent) → "अपनी निर्धारित ड्यूटी पर आता ही नहीं" (key अनुपस्थित). Hindi Part D
  passage is Q76–Q80. Carried verbatim: Q7 hypothetical day (21 Sep 2024 was really a Saturday), Q24 "Adhvarya", Q27 stem (3600/4000 is a
  distractor; key 1.1 times = 1 ÷ 0.9), Q55 "employee are matriculates", Q60 "Rs." in options, Q76 option "Was", HI Q61–Q63 underlined शुद्ध,
  HI Q72 अभियोजन दोष (the only prosecution-specific term). Q20 (ages) sits in Reasoning but is tagged quant.ages. 10 hindi.other (Q64, Q65,
  Q68–Q75).

- 06 May 2026 Shift 1 — built 2026-11-26 (figure Qs Q9, Q10 — stem + 4 options each, all clean, threshold 200, native size, no padding).
  All 80 EN and 20 HI Part D keys agreed with my own solving (en/hi cidx = gu cidx on all 100; Testbook's solution line for Q4 says
  "Option 3" but BF is option 2 and all three keys say B — carried B). Corrections: Q46 stem \( \sqrt{108900 + \sqrt{12321}} \) (= 330.17,
  no option fits) → \( \sqrt{\sqrt{108900} + \sqrt{12321}} \) = √441 = 21 (EN + HI; key A kept); Q26 stem "largest contributor to urban
  PM2.5 in India" → "According to source-apportionment studies of Delhi's air, … the largest overall contributor to PM2.5" (EN + HI;
  nationally the answer varies by study and city; CEEW's comparison of Delhi studies puts transport first; key C vehicle exhaust kept);
  Q33 statement II "Other Backward Caste" → "Other Backward Classes" (EN; HI already अन्य पिछड़ा वर्ग); Q8 option D "s" → "S" (as in HI);
  Q18 missing comma "UQL162 WUR243" → "UQL162, WUR243" (EN + HI); Q39/Q51 statement II moved to its own line (EN + HI); Q4/Q5 series
  split with ||; B1 wraps Q11–Q14, Q52, Q54, Q55; Q44/Q45/Q48 KaTeX rebuilt (\frac → \dfrac, "....." → \ldots), Q45/Q58 options and Q57
  "1/5" as \dfrac, Q55 option "7:13" padded and wrapped; Q63 had TWO correctly spelt words (Sanguine and spurious) — option D "spurious" →
  "spurrious" so only the key B is correct; Q66 option D "Āō" (garbage in EN/HI/GU) → "Aid" (a synonym; key impede kept); Q70 option A
  "Each wal" → "Each wall"; Q72 and Q75 underlines restored; RC passage instruction line dropped. HI Part D: Q72 "क्या होगा:" → "क्या होगी?";
  Q74 option D "नज़र के अंतर्गत बंद करना" (also describes custody) → "ज़मानत पर रिहा करना" (key C किसी को निगरानी में रखना). Hindi Part D passage is
  Q76–Q80 (Q75 standalone); Q61–Q63 are karak-error items (all key A कारक, as in the source). Carried verbatim: Q42 "18 of 1" / "18 का 1",
  Q47 "is build", Q50 "join", Q58 "A and B both the left", Q33 "is a target groups", Q64 option casing, Q77 key "these pathogens" (best
  fit), HI Q72 option "non governmental organization". 10 hindi.other (Q64–Q66, Q69–Q75); Q67/Q68 tagged hindi.shabd-bhed.

- 06 May 2026 Shift 2 — built 2026-11-26 (figure Qs Q11, Q12, Q18, Q19 — stem + 4 options each, all clean, threshold 200, native size, no padding;
  Q12 option 2 is a smaller TCS snip (80×74) but a clean figure — shipped as is). All 80 EN and 20 HI Part D keys agreed with my own solving
  except Q32 (en/hi/gu cidx all D). Source images typed as text: Q2 option A "I", Q3 option D "NN" (EN + HI). KEY: Q32 (theme states of the
  38th Surajkund International Crafts Mela 2025) — official key D "Punjab and Haryana" is wrong; the theme states were Odisha and Madhya
  Pradesh (then option B). Per the standing rule the key letter D was kept and the options rewritten: D → "Madhya Pradesh and Odisha",
  B → "Uttar Pradesh and Meghalaya" (the 2026 theme states) (EN + HI). Corrections: Q25 stem "0.5°" → "0.524°" (EN + HI; 0.5° gives
  3316 km, no option; 0.524° gives the keyed 3475 km) and "3.8×10^{8}" KaTeX-wrapped; Q28 stem "Which was the first Asian country" → "Which
  were the first Asian countries" (EN) / "पहले एशियाई देश कौन-से थे" (HI) — key "South Korea, Japan"; Q63 option B "inconsistent" →
  "inconsistant" (the misspelt word as it stands in the sentence); Q72 sentence C "He said in the car" → "He sat in the car"; HI Q37
  option C "राष्ट्रीय स्वास्थ्य नीति 2010" → "राष्ट्रीय फिटनेस नीति 2010" (as in EN); HI Q57 "2/1.5 गुना अधिक कार्यकुशल" → "2/1.5 गुना कार्यकुशल"
  (as in EN "times as efficient"); B1 wraps Q3/Q5/Q13/Q14/Q15 and Q20 options; Q43/Q44/Q45/Q47/Q50 KaTeX rebuilt (\frac → \dfrac, sup → ^{}).
  HI Part D: Q61 "दिए गये … <u>अशुद्धि</u> है:" → "दिए गए … अशुद्धि है?"; Q63 option B "पुनरुक्ति-संबंधी" (also describes "गुप्त रहस्य")
  → "लिंग-संबंधी" (key C अधिकपदत्व); Q70 duplicate option D "मीडिया को" → "आम जनता को"; Q72 stem "…मानसिक तैयारी में था…" (mere intent is not an
  attempt) → "जब कोई आरोपी अपराध करने के इरादे से उसकी ओर कदम उठा लेता है, पर अपराध पूरा नहीं होता, तो कानूनी भाषा में यह क्या कहलाता है?"
  (key प्रयास अपराध); Q80 option A "चेतावनी सूचना" (repeated the stem) → "सम्मन" (key अलर्ट). Hindi Part D passage is Q74–Q78 (Q79, Q80
  standalone); English Q76–80 is a reading-comprehension passage with no instruction line. Carried verbatim: Q31 option "Shubhman Gill",
  Q47 options B and D equal in value (15√15/50 = 3√15/10, both wrong), Q61 option "the sweets is made", option casing in Q62/Q68, HI Q62/Q63
  underlined शुद्ध/अशुद्धि. Q20 (ages) sits in Reasoning but is tagged quant.ages. 10 hindi.other (Q64–66, Q69–73, Q79, Q80).

- 06 May 2026 Shift 3 — built 2026-11-26 (figure Qs Q9, Q10 — stem + 4 options each, all clean, threshold 200, native size, no padding).
  All 80 EN and 20 HI Part D keys agreed with my own solving (en/hi cidx = gu cidx = source solution line on all 100). Source image typed as
  text: Q71 option A "in". HI PART D PASSAGE: the source has NO passage for HI Q76–Q80 (comp empty in all three languages; the five items
  only make sense with one) — our own passage written (community awareness → change in thinking → personal responsibility → durable,
  participation-based security) so every official key C/C/D/C/A is the only right answer; listed in the delivery report. Corrections:
  Q16 option C "TFIX T" → "TFIXT" (EN + HI); Q40 stem "The QUAD leader's summit-2025 will be held in ____." → "Which country was chosen to
  host the Quad Leaders' Summit due in 2025?" (EN) / "2025 में होने वाले क्वाड (QUAD) नेताओं के शिखर सम्मेलन की मेजबानी के लिए किस देश को चुना
  गया था?" (HI) — India was the host but no leaders' summit was held in 2025; key India kept; Q63 EN option A "Incipient" → "Incepient" (the
  HI/GU copies keep the misspelling the key intends; EN had two correct spellings); Q65 option D "Laure" → "Laurel"; Q66 option A
  "Additiona" → "Additional"; Q76–80 passage instruction line dropped and "'eminent'" → "'immanent'" (Husserl's term); B1 wraps Q11–Q14
  and Q55 options; Q41/Q44/Q46 KaTeX rebuilt, Q45 "\rm" removed, Q53/Q56/Q58 stem and Q57 option fractions → \dfrac; HI Q39 option
  "सब्सिडी (सब्सिडी)" → "सब्सिडी". HI Part D: Q61/Q63 "<u>अशुद्धि</u> है:" → "अशुद्धि है?" ("गये" → "गए"); Q62 restructured to "नीचे दिए गए
  वाक्य में कौन-सी अशुद्धि है?||इस विषय पर एक भी अच्छी पुस्तकें नहीं है।"; Q64/Q72 "<u>सही</u> … :" → plain "सही … ?" ("क्या होगा" → "क्या
  होगी"); Q65 stem → "वर्दी में ड्यूटी करने का आदेश होने पर भी जब कोई सुरक्षा कर्मी बिना वर्दी के ड्यूटी पर आता है, तो यह क्या है?" (गुप्त ड्यूटी
  fitted the bare stem; key अनुशासनहीनता); Q70 option B completed ("… नियंत्रण हो"); Q71 option D "परिवहन की निगरानी हेतु" (also a use of
  surveillance) → "वाहनों की मरम्मत हेतु" (key C). Carried verbatim: Q42 "42 of 1" / "42 का 1", Q48 "is build", Q50 "One of the diagonal",
  Q52 "is to tiled", Q47 "number is", Q54 options "Rs.1680"/"Rs. 1620", option casing in Q64/Q66/Q67. Q67/Q68 (तत्सम) tagged hindi.shabd-bhed.
  10 hindi.other (Q64–66, Q69–75).

- 07 May 2026 Shift 1 — built 2026-11-26 (figure Qs Q11, Q12, Q18, Q19 — stem + 4 options each, all clean, threshold 200, native size, no padding).
  All 80 EN and 20 HI Part D keys agreed with my own solving (en/hi cidx = gu cidx on all 100). Source image typed as text: Q66 option C
  "see". Corrections: Q35 stem "Launched in July 2025" → "Approved by the Union Cabinet in July 2025" (EN) / "जुलाई 2025 में शुरू की गई" →
  "जुलाई 2025 में केंद्रीय मंत्रिमंडल द्वारा स्वीकृत" (HI) — Cabinet approval was 16 Jul 2025, the PM launched it on 11 Oct 2025; key 6 kept;
  Q37 stem "December 2024" → "September 2024" (EN) / "दिसंबर" → "सितंबर" (HI) — Paryatan Mitra & Paryatan Didi was launched on World Tourism
  Day, 27 Sep 2024 (2 Dec 2024 was only a Lok Sabha reply); Q31 option D "D. Gukesh" (the same person as option A "Gukesh") → "R. Praggnanandhaa"
  (EN) / "आर. प्रज्ञानानंद (R. Praggnanandhaa)" (HI), key B Harikrishnan A Ra kept; Q40 statement II moved to its own line (EN + HI); Q48 EN
  option "480 x 530" → "480 × 530" (as in HI) and stem KaTeX-wrapped; Q43/Q44/Q45/Q47 KaTeX rebuilt (\frac → \dfrac), Q56 "2/3", "1/4" → \dfrac;
  B1 wraps Q2/Q3/Q13/Q14/Q15/Q20 stems and Q20/Q60 options; Q68 option "Uρ" (Greek rho) → "Up"; Q71 missing blank inserted ("experimenting
  _______ new types") and option "oy" → "of" ("on" would be arguable; key "with" kept); HI Q17 "दोपहर 1 AM" → "1 AM". HI Part D: Q61/Q62
  "दिए गये … <u>अशुद्धि</u> है:" → "दिए गए … अशुद्धि है?"; Q63 "<u>अशुद्ध</u> रूप … :" → "निम्नलिखित में से वाक्य के अशुद्ध रूप का चयन कीजिए।";
  Q65 stem "…तो वह क्या होता है?" → "…तो वह अपने अधिकारी को लिखित रूप में क्या देता है?" (key प्रार्थना पत्र); Q68 stem → "सुरक्षा कर्मियों की रोज़ की
  ड्यूटी का समय और पाली किस दस्तावेज़ में दर्ज की जाती है?" (तैनाती पत्र also fitted "समय निर्धारण"; key ड्यूटी चार्ट); Q71 option D stray "में"
  removed; Q72 option B "प्रमाणिकता परीक्षण" (also means checking validity) → "साक्ष्य संकलन" (key C साक्ष्य सत्यापन). English Q76–80 is a reading-
  comprehension passage (no instruction line); Hindi Part D passage is Q76–Q80 (Q75 standalone). Carried verbatim: Q27 "duration … including
  breaks, in terms of innings", Q41 "(18 of 2)" / "(18 का 2)", Q58 "a another train", Q53/Q54 "Rs.", Q62/Q65 option casing, Q31 option A
  "Gukesh". Q20 (ages) sits in Reasoning but is tagged quant.ages; Q66 (sea/see/scene) tagged eng.homonyms. 10 hindi.other (Q64, Q65, Q68–Q75).

- 07 May 2026 Shift 2 — built 2026-11-26 (figure Qs Q9, Q10 — stem + 4 options each, all clean, threshold 200, native size, no padding).
  All 80 EN and 20 HI Part D keys agreed with my own solving (en/hi cidx = gu cidx on all 100). Source image typed as text: Q3 option A
  "HI" (EN + HI). HI PART D PASSAGE: the source has NO passage for HI Q76–Q80 (comp empty in all three languages) — our own passage written
  (data from many sources → comparative study for analysis and identification → patterns of suspicious activity → strategy made in advance,
  not mere reaction → data as a strategic resource → pre-planning-based security thinking) so every official key A/B/C/D/A is the only right
  answer. Corrections: Q32 stem "Which act gave representation to Indians in the Central Legislative Assembly for the first time?" →
  "Which act, for the first time, provided for the election of Indian members to the Imperial (Central) Legislative Council and introduced
  separate electorates for Muslims?" (EN + HI) — the Central Legislative Assembly was created only by the GoI Act 1919, so the old stem
  fitted option D; key C 1909 kept; Q64 option "Carefu" → "Careful"; Q71 option "ïn" → "in"; Q37 statement II moved to its own line
  (EN + HI); RC passage instruction line dropped; B1 wraps Q11–Q14; Q44/Q45/Q46/Q48 stems rebuilt as KaTeX (\frac → \dfrac, ^2 → ^{2},
  × → \times), Q56 "45/20" and Q57 "1/4", "1/2" → \dfrac, Q51 option "A/3" → \dfrac{A}{3}; HI Q58 "8/5 गुना अधिक कार्यकुशल" → "8/5 गुना
  कार्यकुशल" (as in EN "times as efficient"). HI Part D: Q61 "चिन्ह" → "चिह्न" (twice); Q62/Q63 restructured to "नीचे दिए गए वाक्य में कौन-सी
  अशुद्धि है?||<sentence>।"; Q65 stem → "…अचानक आए किसी निजी काम के लिए एक-दो दिन की छुट्टी…" (विश्राम fitted "एक दिन की छुट्टी"; key
  आकस्मिक अवकाश); Q69 stem → "किसी संज्ञेय अपराध की सूचना मिलने पर पुलिस थाने में सबसे पहले दर्ज की जाने वाली आधिकारिक सूचना…" (option
  रिपोर्ट fitted "आधिकारिक रिपोर्ट"; key प्राथमिकी); Q72 "<u>सही</u> … क्या होगा:" → plain "सही … क्या होगी?". Carried verbatim: Q22 "union
  territory has", Q37 "religious group … Christian", Q54/Q55 "Rs." in options, Q66 option "ordinary" (lower case), Q67 option "Tetratlon",
  Q70 error segment, Q76–80 passage "need poor segment to participate", HI Q63 "रखियेगा", HI Q75 "का हिंदी में अर्थ". Q61 (कोष्ठक चिह्न)
  tagged hindi.vyakaran; Q67/Q68 (तत्सम/तद्भव) tagged hindi.shabd-bhed. 10 hindi.other (Q64–Q66, Q69–Q75).

- 07 May 2026 Shift 3 — built 2026-11-26 (figure Qs Q11, Q12, Q18, Q19 — stem + 4 options each, all clean, threshold 200, native size, no padding).
  en/hi/gu cidx agree on all 100. My own solving disagreed with TWO official keys — both fixed through the option texts, key letters kept:
  Q32 (National Cooperation Policy 2025 unveiled on 24 Jul 2025; official key A was "January") → options A/B swapped to A "July", B "January"
  (EN + HI); Q72 (Baldwin's "Thirty More Famous Stories Retold" has the order C-A-D-B; official key D was "CBAD") → options C/D swapped to
  C "CBAD", D "CADB". Source images typed as text: Q2 A/C/D "L"/"M"/"H", Q4 C "MZ", Q5 A "UW" (EN + HI), Q66 D "laud". Corrections: Q20 stem
  "The sum of their ages is 57.6 years ago from now, what was …" → "The sum of their ages is 57 years. What was the ratio … 6 years ago?"
  (HI "योग 57 है" → "57 वर्ष है"); Q63 option C "discrimination" (spelt correctly) → "discrmination", the underlined misspelling the key intends;
  B1 wraps Q3/Q4/Q13/Q14/Q15/Q20 stems and Q20/Q59/Q60 options; Q23 options "7.6 × 10^{6} s" → KaTeX; Q44/Q45/Q47/Q50 stems and Q48 (\frac →
  \dfrac, x² + y² wrapped) rebuilt; HI Q35 "घोषित घोषणा" → "की गई घोषणा", HI Q39 option "शार्ंगदेव" → "शारंगदेव", HI Q40 "सबसे सर्वोत्तम" → "सर्वोत्तम".
  HI Part D: Q61/Q62 "दिए गये … अशुद्धि है-/:" → "दिए गए … अशुद्धि है?"; Q61 option C "क्रिया" (the verb ले लो also changes) → "कारक" (key सर्वनाम);
  Q63 option A "युवा अवस्था" → "युवावस्था" and stem "निम्नलिखित में वाक्य … कीजिए:" → "निम्नलिखित में से वाक्य … कीजिए।" (यौवन + अवस्था is
  redundant; key A); Q67 stem → "पुलिस और सशस्त्र बलों में वरिष्ठ अधिकारी द्वारा जवानों की शिकायतें और समस्याएँ सीधे सुनकर … बैठक" (सभा fitted
  the bare stem; key दरबार); Q68 stem "कार्य के मूल्यांकन को क्या कहते हैं?" (gave the key away) → "किसी कर्मचारी के कार्य की गुणवत्ता और प्रदर्शन को
  परखकर उसका स्तर आँकने की प्रक्रिया …" (key मूल्यांकन); Q69 option B "पहचान" (a badge also identifies) → "उपस्थिति" (key रैंक और पद); Q72 option A
  "अपराध पूर्व अभ्यास" (a literal gloss of the stem) → "अपराध पश्चात विश्लेषण" (key ड्राई रन); Q73 "है ?" → "है?". English Q76–80 is a reading-
  comprehension passage (no instruction line); Hindi Part D passage is Q76–Q80 (Q75 standalone). Carried verbatim: Q61 option "the le monde",
  Q62/Q65/Q78 option casing, Q75 "with one foot limping", Q60 "Rs. X", Q24 key Jupiter ("stormy planet"), HI Q28 "नरेंद्र सिंह कपानी".
  Q20 (ages) sits in Reasoning but is tagged quant.ages; Q66 (lord/lured/load/laud) tagged eng.homonyms; Q65/Q66/Q73 tagged hindi.paryayvachi.
  9 hindi.other (Q64, Q67–Q72, Q74, Q75).

- 08 May 2026 Shift 1 — built 2026-11-26 (figure Qs Q9, Q10 — stem + 4 options each, all clean, threshold 200, native size, no padding).
  en/hi/gu cidx agree on all 100, and all 80 EN and 20 HI Part D keys agreed with my own solving. KEY NOTE: Q71 ("affectionate ____ all our
  family members") — cidx B "with" in all three languages, but Testbook's solution line says "to"; "affectionate to/towards" is also standard
  usage, so option C "to" → "at" and key B carried. Corrections: Q17 option "0X414" (zero) → "OX414" (EN + HI, as in the stem); Q22 EN option
  "Vijayakalakshmi Pandit" → "Vijaya Lakshmi Pandit" (HI already विजया लक्ष्मी पंडित); Q34 stem "5th Marine Census in the "Coastal state fisheries
  conference 2025"" → "5th Marine Fisheries Census at the "Coastal States Fisheries Meet 2025"" (EN) / "समुद्री जनगणना" → "समुद्री मत्स्य जनगणना" (HI)
  — Mumbai, 28 Apr 2025, key kept; Q63 (correctly spelt) had THREE correct words — EN "Gregarious"/"Gluttony" → "Gregarous"/"Glutony" (the HI/GU
  copies keep the misspellings the key intends; key D Gaffe); Q49 options normalised to "P − 14" etc.; Q76–80 RC passage instruction line dropped,
  "higher- income" → "higher-income"; B1 wraps Q11–Q14 and Q47 options; Q44/Q45/Q46/Q50 stems rebuilt as KaTeX (\frac → \dfrac, \rm removed,
  "......" → \ldots), Q57 "2/3" and Q60 options → \dfrac; HI Q57 "4 गुना अधिक कार्यकुशल" → "4 गुना कार्यकुशल" (as in EN "4 times as efficient").
  HI Part D: Q61–Q63 "चिन्ह" → "चिह्न" and "है-[BR]" → "है?||"; Q62 option C "पूर्ण विराम" (the sentence "हाँ, लिख सकता हूँ।" also ends with one)
  → "विस्मयादिबोधक चिह्न" (key A अल्पविराम); Q64 "का सही तकनीकी शब्द है:" → "का सही तकनीकी (अंग्रेज़ी) शब्द क्या है?"; Q65 stem "किसी महत्वपूर्ण सूचना
  को दीवार पर लगाने के लिए क्या उपयोग किया जाता है?" (पोस्टर also fitted) → "कार्यालय या थाने में … दीवार पर स्थायी रूप से लगाया गया बोर्ड क्या कहलाता
  है?" (key सूचना पट्ट); Q69 option B "जप्ती" → "जब्ती"; Q72 "क्या होगा:" → "क्या होगी?"; Q79 option D "केंद्रकृत" → "केंद्रीकृत". Hindi Part D passage
  is Q75–Q79 (Q80 standalone); English Q76–80 is a reading-comprehension passage. Carried verbatim: Q32 option "Council of Minister", Q33 option
  "Paris New Year", Q38 option "vladivostok", Q42 "(28 of 2)" / "(28 का 2)", Q47 "length 5 cm" shorter than the breadth, Q54 "Rs." in options,
  Q67 option "chiropodist" (lower case), Q80 option C repeating Q79's option C. 7 hindi.other (Q64, Q68–Q72, Q80); Q73/Q74 (meaning) tagged
  hindi.paryayvachi, Q61–Q63 (विराम चिह्न) hindi.vyakaran, Q65 hindi.anek-shabd.
- 08 May 2026 Shift 2 — built 2026-11-26 (figure Qs Q11, Q12, Q18, Q19 — stem + 4 options each, all clean, threshold 200, native size, no padding).
  en/hi/gu cidx agree on all 100, and all 80 EN and 20 HI Part D keys agreed with my own solving. Source image typed: Q3 option C "FA" (EN + HI).
  Corrections: Q2 stem "ABQ : CDS : ? : RJK : RMN : TOP" (single colons) → "ABQ : CDS :: ? : RJK :: RMN : TOP" (EN + HI, the form the stem
  describes; key PHI kept); Q28 stem "launched in 2025" → "launched by the Ministry of Ayush in 2021" (EN) / "2025 में शुरू की गई" → "आयुष मंत्रालय
  द्वारा 2021 में शुरू की गई" (HI) — AOGUSY was approved in March 2021, key C kept; Q47 stem exponent 1/2 → 2 (EN + HI; (√320)^(1/2) ≈ 4.23
  matched no option, key 320 needs the square); Q43/Q44/Q47/Q49 stems rebuilt as KaTeX (\frac → \dfrac), Q45 "x^{2}" put inside KaTeX and \rm
  removed, Q49 options normalised to \( 4\sqrt{3} \) etc.; B1 wraps Q2, Q4, Q13–Q15 stems and Q20 stem + options; Q61 option D "mmigrated here" →
  "immigrated here"; Q62 option A "resilience" → "resillience" (the underlined misspelling the key intends — the option showed the correct
  spelling); Q70 option A "The quest" → "The guest" (as in the sentence). HI Part D: Q61 sentence "मैंने नहीं जाना।" (also a correct past tense of
  जानना) → "मैंने घर जाना है।" and "है-" → "है?" (key सर्वनाम); Q62 "आप आपका काम करो।" (also a क्रिया error) → "आप आपका काम करें।" and "है:" → "है?"
  (key सर्वनाम); Q69 option C देशज (ढूँढना is listed as देशज in many books) → संकर so only the key तद्भव fits; Q72 option A "साक्ष्य मिटाना" (also
  means destroying evidence) → "साक्ष्य संकलन" (key साक्ष्य नाश); Q75 stem "'कानूनी रूप से पकड़ना' शब्द का उपयुक्त हिंदी अर्थ क्या है?" → "… के लिए
  उपयुक्त शब्द क्या है?" (key गिरफ़्तार). Hindi Part D passage is Q76–Q80 (Q61–Q75 standalone); English Q76–80 is an RC passage (Jaipur Literature
  Festival). Carried verbatim: Q8 hyphen minus signs, Q41 "38 of 1", Q52 "Rs." in options, Q60 "sold it a price", Q61 option "crossed the boarder",
  Q65 stem without full stop, Q75 option "changeable" (lower case), HI Q61/Q62 "दिए गये". Q20 (ages) sits in Reasoning but is tagged quant.ages.
  7 hindi.other (Q64–Q67, Q70–Q72); Q61–Q63 hindi.vakya-shuddhi, Q68/Q69 hindi.shabd-bhed, Q73/Q74 hindi.paryayvachi, Q75 hindi.anek-shabd.
- 08 May 2026 Shift 3 — built 2026-11-26 (figure Qs Q9, Q10 — stem + 4 options each, all clean, threshold 200, native size, no padding).
  en/hi/gu cidx agree on all 100, and all 80 EN and 20 HI Part D keys agreed with my own solving. Corrections: Q35 stem "has only _____" →
  "has only about _____" (EN) / "केवल _____" → "केवल लगभग _____" (HI) — Rajasthan had 5.66% of India's population in 2011, key 5.5% kept;
  Q39 EN option "Dada Bhai Naurauji" → "Dadabhai Naoroji"; Q65 had NO misspelt word (all four correct) — EN option A "Criticism" → "Critisism"
  (the GU copy keeps the misspelling the key intends); Q76 stem "according to the descriptions given below" → "according to the passage";
  Q76–80 RC passage instruction line dropped; B1 wraps Q11–Q14 stems, Q52 "3 : 7" and Q46/Q60 options; Q44/Q48 stems rebuilt as KaTeX
  (\frac → \dfrac), Q57 "1/3" and Q58 options → \dfrac, Q49 options normalised to \( 7\sqrt{8} \) etc. HI Part D: Q61 "चिन्ह … है-" →
  "चिह्न … है?"; Q62 sentence "लड़की ने जोर से हँस दी" (the real error was ने with intransitive हँसना — a कारक error, not among the options) →
  "लड़की जोर से हँस दिया" and option D क्रिया → वचन (key लिंग); Q63 option B सर्वनाम (सब is a pronoun, arguable) → क्रिया (key वचन); Q64
  "का सही तकनीकी शब्द है:" → "का सही तकनीकी (अंग्रेज़ी) शब्द क्या है?"; Q69 stem "सुरक्षा व्यवस्था की पूर्व योजना" (आकस्मिक योजना also fitted) →
  "सुरक्षा व्यवस्था के लक्ष्य और उपाय पहले से तय करने वाली समग्र योजना" (key रणनीति); Q72 "<u>सही</u> … क्या होगा:" → plain "सही … क्या होगी?";
  Q78 stem adds "आवागमन … अस्थायी" and option D रुकावट (a plain synonym of अवरोधक) → पहरा (key बैरिकेड); Q79 stem "भविष्य की कार्य योजना" (gave
  the key away) → "भविष्य में किए जाने वाले कार्यों की पहले से बनाई गई रूपरेखा" (key योजना). Hindi Part D passage is Q73–Q77 (Q78–Q80
  standalone); English Q76–80 is an RC passage (Act East Policy). Carried verbatim: Q37 "did … won", Q38 "recently is located", Q42 "(27 of 2)" /
  "18 of 2", Q49 "4 times of its breadth", Q64 option "LOSS", option casing in Q65/Q66/Q67, HI Q66 option "पराक". 9 hindi.other (Q64, Q65,
  Q68, Q69, Q71, Q72, Q78–Q80); Q61 hindi.vyakaran, Q62/Q63 hindi.vakya-shuddhi, Q66/Q67 hindi.upsarg-pratyay, Q70 hindi.sandhi.

- 09 May 2026 Shift 1 — built 2026-11-26 (figure Qs Q11, Q12, Q18, Q19 — stem + 4 options each, all clean, threshold 200, native size, no
  padding). en/hi/gu cidx agree on all 100, and all 80 EN and 20 HI Part D keys agreed with my own solving. NOTE Q12: the stem letters go
  P → Q :: O → ?, but all four options carry the same letter "C", so only the corner shapes decide (key D kept; the solution says so).
  Corrections: Q63 the source underlined "indigenous fauna" as one span and all four words were correctly spelt — four separate underlines
  restored and the keyed word set to the misspelling "indigenious" (stem + option A); Q66 option C "àl" (garbage in EN/HI/GU) → "alder";
  Q68 option B "0ff" → "off"; Q76 option C "graple" → "grapple" (the keyed form, as in the passage; all four options were otherwise wrong);
  Q40 statement II moved to its own line (EN + HI); B1 wraps Q3, Q5, Q13, Q14, Q15, Q20 stems and Q20/Q58/Q60 options; Q43/Q44/Q47/Q48 stems
  rebuilt as KaTeX (\frac → \dfrac, ^2 → ^{2}, "......" → \ldots, √5 → \sqrt{5}), Q45 "\rm" removed, Q47 options → KaTeX surds. HI Part D:
  Q61/Q62 "दिए गये … <u>अशुद्धि</u> है:" → "दिए गए … अशुद्धि है?"; Q63 "निम्नलिखित में वाक्य के <u>शुद्ध</u> रूप … :" → "निम्नलिखित में से वाक्य के
  शुद्ध रूप का चयन कीजिए।"; Q65 stem "जब कोई आदेश लिखित रूप में आता है" (gave the key away) → "जब किसी वरिष्ठ अधिकारी का ऐसा निर्देश, जिसका पालन
  करना ज़रूरी हो, कागज़ पर लिखकर और हस्ताक्षर करके जारी किया जाता है…" (key लिखित आदेश); Q67 stem "आगंतुक का नाम दर्ज करता है" (gave the key
  away) → "प्रवेश द्वार पर बाहर से आने वाले व्यक्ति का नाम, पता और आने का कारण रजिस्टर में लिखता है" (key आगंतुक पंजीकरण); Q71 option B completed
  ("… निगरानी की जाती है"); Q72 stem "अपराध को दबाने के लिए झूठी कहानी" (also fitted अपराध आवरण / झूठा बहाना) → "पूछताछ में ऐसी कहानी … जो पूरी तरह
  उसके मन से गढ़ी गई हो और जिसका कोई आधार न हो" and option C "झूठा बहाना" → "स्वीकारोक्ति" (key मनगढ़ंत कथा). Hindi Part D passage is Q76–Q80
  (Q75 standalone); English Q76–80 is an RC passage (spaceship development, no instruction line). Carried verbatim: Q41 hyphen minus signs,
  Q52 "Rs." in options, Q62/Q65/Q78 option casing, Q64 option "opulance" (lower case), Q73 "invalidated out of the Army" (Christie has
  "invalided"), Q75 underline already present, HI Q73–Q75 "का उपयुक्त हिंदी अर्थ". Q20 (ages) sits in Reasoning but is tagged quant.ages.
  7 hindi.other (Q64–Q67, Q70–Q72); Q61–Q63 hindi.vakya-shuddhi, Q68/Q69 hindi.shabd-bhed, Q73/Q75 hindi.anek-shabd, Q74 hindi.paryayvachi.

- 09 May 2026 Shift 2 — built 2026-11-26 (figure Qs Q9, Q10 — stem + 4 options each, all clean, threshold 200, native size, no padding).
  en/hi/gu cidx agree on all 100. My own solving disagreed with ONE official key — fixed through the option texts, key letter kept: Q71
  ("The police could not collect sufficient evidence ___ him to prove him guilty" needs "against"; official key C was "of") → options C/D
  swapped to C "against", D "of". All other 79 EN and 20 HI Part D keys agreed. Corrections: Q65 had NO misspelt word (all four correct) —
  EN option C "Ludicrous" → "Ludicurous" (the GU copy keeps the misspelling the key intends); Q78 stem "Why are …" → "According to the
  passage, why are …" and option B "within freshwater and marine ecosystems" (a near-paraphrase of the passage) → "only within marine
  ecosystems" (key D kept); Q76–80 RC passage instruction line dropped; Q26/Q33/Q40 statement II moved to its own line (EN + HI); B1 wraps
  Q11–Q14 stems and Q56/Q60 options; Q43 stem/options, Q44/Q46/Q48 stems and Q46/Q58 options rebuilt as KaTeX (\frac → \dfrac, ^3 → ^{3},
  "1/72" → \dfrac), Q45 "\rm" removed, Q47/Q57/Q58 stem fractions → \dfrac. HI Part D: Q61 option D "आवाारा" (doubled matra) → "आवरा"; Q61/Q72
  "<u>शुद्ध</u>"/"<u>सही</u>" → plain, Q72 "क्या होगा:" → "क्या होगी?"; Q62/Q63 "<u>अशुद्धि</u>" → plain and the sentence quoted ("मुझे मजा आती है" —
  इस वाक्य में …); Q64 "का सही शब्द" → "का सही अंग्रेज़ी शब्द"; Q67 stem "तय की गई कार्य प्रणाली" (नीति also fitted) → "किसी कार्य को करने का पहले से
  तय, चरण-दर-चरण तरीका" (key प्रक्रिया); Q69 stem "विधिवत पूछताछ" gave the key away → "अपराध के बारे में विधिवत सवाल-जवाब" (key पूछताछ); Q74/Q75
  stems made self-contained ("जोखिम मूल्यांकन में पहला चरण …", "खतरों की पहचान के बाद किसका विश्लेषण …"); Q78 option C अभिलेखन (also means
  official recording) → अन्वेषण (key पंजीकरण); Q79 stem "जाँच और मूल्यांकन" (निरीक्षण/जांच also fitted) → "किए गए पुलिस कार्य को दोबारा देखकर उसकी
  कमियों और उपलब्धियों का आकलन" (key समीक्षा); Q80 stem "कार्य रिकॉर्ड" (literally अभिलेख) → "रोज़ के कार्य और घटनाएँ क्रम से लिखने के लिए रखी
  जाने वाली बंधी हुई पुस्तक" (key रजिस्टर). Hindi Part D passage is Q73–Q77 (Q78–Q80 standalone); English Q76–80 is an RC passage (Pacific
  Salmon). Carried verbatim: Q22/Q32/Q33 "Which of the following organ/tiger reserve", Q35 "did … took place", Q40 "all the district", Q53
  "Rs." in options, Q66 option "LIFTED", Q64 option "offer" (lower case), Q80 stem "Discuss … which includes:", HI Q61 option "आ'वारा", HI Q70
  "=सच्चरित्र". Q37 key Devdutt Pattanaik kept (his "Indian Wisdom" box set, 2023; Monier-Williams's 1875 classic is not an option).
  8 hindi.other (Q64, Q67–Q69, Q72, Q78–Q80); Q61 hindi.vartani, Q62/Q63 hindi.vakya-shuddhi, Q65/Q66 hindi.upsarg-pratyay, Q70 hindi.sandhi,
  Q71 hindi.anek-shabd.

- 09 May 2026 Shift 3 — built 2026-11-26 (figure Qs Q11, Q12, Q18, Q19 — stem + 4 options each, all clean, threshold 200, native size, no
  padding). en/hi/gu cidx agree on all 100, and all 80 EN and 20 HI Part D keys agreed with my own solving. The Hindi Part D Q76–Q80 passage
  is MISSING in the source (comp empty in en/hi/gu) — our own passage (क्षेत्रीय विश्लेषण / स्थानीय सुरक्षा रणनीति) written to fit the five
  questions and their keys. Corrections: Q1 option D was an image of the letter "B" — typed (EN + HI); Q4 option A "L" was truncated (the
  other three are two-letter clusters) → "LT" (does not fit; key D LU kept); Q5 option C "{EI, GO, IN}" → "(EI, GO, IN)"; Q14 stem
  "CRT280 : ?: : RSV200" → "? ::" inside the KaTeX span; Q58 option A "3:2" padded and wrapped like the other three; Q63 four underlines
  restored (prolonged, cereals, promting, diversified); Q75 underline restored on "The employees, having completing the rigorous training
  program,"; HI Q24 "पुरस्कर" → "पुरस्कार"; B1 wraps Q2, Q4, Q13–Q15, Q20 stems and Q20/Q58 options; Q42/Q43/Q46 stems and Q44/Q48 stems
  rebuilt as KaTeX (\frac → \dfrac, √ → \sqrt), Q56 options → \dfrac. HI Part D: Q61/Q62 "दिए गये … है:" → "दिए गए … है?"; Q63 "चयन
  करें:" → "चयन कीजिए।" and option C "गूथ" (an accepted variant of गूँथ) → "गूँध" (गूँधना = to knead) so only the key A is correct; Q64 "है:"
  → "क्या है?"; Q65 stem "लगाए गए नियमों" (आदेश also fitted) → "लिखित रूप में तय किए गए नियमों के संग्रह" (key नियमावली); Q67 stem
  now says he left "अधिकारी के स्पष्ट आदेश के बावजूद बिना अनुमति" (key अवज्ञा; leaving early alone is not disobedience); Q72 stem
  "कानून की सीमाओं का उल्लंघन" (कानूनी अतिक्रमण / कानून भंग also fitted) → "'Violation of an Act' के लिए उपयुक्त हिंदी पारिभाषिक शब्द"
  (key अधिनियम उल्लंघन); Q75 option B "कानून की उपशाखा" → "कानून की किसी धारा का उप-भाग" (key B, now precise). English Q76–80 is an RC
  passage (India's startup ecosystem, no instruction line). Carried verbatim: Q10 "There is one children" / "sitting at left end" (they
  are standing), Q22 "The small percentage of argon", Q29 "…, is celebrated in which state?", Q32/Q35 "Which of the following year/country",
  Q37 no full stop, Q41 "28 of 2", Q54 "Rs." in the stem, Q60 "sold it a price", Q61 idiom "waiting for a raindrop in the drought" (not a
  standard idiom but the only fit; key B), option casing in Q62/Q65/Q78/Q79, HI Q61 "नये". Q20 (ages) sits in Reasoning but is tagged
  quant.ages. 7 hindi.other (Q64–Q67, Q70–Q72); Q61–Q63 hindi.vakya-shuddhi, Q68/Q69 hindi.shabd-bhed, Q73–Q75 hindi.anek-shabd.

- 18 May 2026 Shift 1 — built 2026-11-27 (FIVE figure Qs Q6, Q7, Q17, Q18, Q19 — stem + 4 options each, all clean, threshold 200, native size,
  no padding). en/hi/gu cidx agree on all 100, and all 80 EN and 20 HI Part D keys agreed with my own solving (Q17: one mark changes per step,
  anticlockwise top → left → bottom → right; Q18: one corner circle flips per step in reading order; Q19: symbols enter bottom-left and march
  clockwise, mirroring each step). Corrections: Q65 had NO misspelt word (all four correct) — EN option C "Miscellaneous" → "Miscellanious"
  (the GU copy keeps the misspelling the key intends); Q66 option "Partia" → "Partial"; Q75 underline restored; Q76 stem prefix "The following
  question refers to the passage provided:" dropped and the RC instruction line stripped; Q78 stem "In what ways does the passage reconceptualize
  the American Dream beyond just attaining material success?" (all four options were true of the passage) → "Which of the following restates
  what the passage directly says about the material side of the American Dream?" (key A); Q79 option B "Hard work and talent should be recognized
  regardless of background" (a near-paraphrase of the passage) → "Luck matters more than ability or achievement" (key D); Q11 "?: 1836" → "? : 1836";
  Q45 option A stray ")" removed and all options → \dfrac; Q44 stem/options and Q43/Q45/Q49 stems rebuilt as KaTeX; Q46 options → \( 10\sqrt{2} \)
  etc.; B1 wraps Q8–Q11, Q20 stems and Q20/Q48 options; HI Q57 "6 गुना अधिक कुशल" → "6 गुना कुशल" (EN "6 times as good"). HI Part D: Q63 options A and C
  were BOTH "खदान" → A "खद्दान" (key C); Q64 "कौन-सा एक उद्धरण का चिन्ह है?" → "कौन-सा उद्धरण चिह्न है?"; Q65 "का सही तकनीकी शब्द है:" → "के लिए सही
  तकनीकी (अंग्रेज़ी) शब्द क्या है?" and option D "Pattern of offence" (a literal gloss of the stem) → "Nature of offence" (key Modus operandi); Q66
  stem "ड्यूटी के समय का चार्ट" (समय पत्रक also fitted) → "ड्यूटी का समय, स्थान और पाली (शिफ्ट) दर्शाने वाली तालिका" (key ड्यूटी चार्ट); Q68 stem
  "गलती पर जो चेतावनी दी जाती है" (gave the key away, सजा also fitted) → "गलती पर उसे सुधार के लिए लिखित रूप में दी जाने वाली चेतावनी" (key चेतावनी पत्र);
  Q69 stem made specific ("अपराध होने के बाद … उसी स्थान पर पहुँचकर …") and option A छानबीन → गश्त (key घटनास्थल जांच); Q76 "इससे व्यवस्था में क्या
  वृद्धि होती है?" → "गद्यांश के अनुसार, संस्थाओं के नैतिक मानकों पर कार्य करने से व्यवस्था में किसकी वृद्धि होती है?"; Q79 stem "दी गई सुरक्षा जानकारी"
  (gave the key away) → "चोरी, ठगी या किसी खतरे से बचाव के बारे में दी जाने वाली जानकारी" and options A/B जन सूचना / सार्वजनिक सूचना → गुप्त सूचना /
  अपराध सूचना (key सुरक्षा सूचना); Q80 stem "किसी कार्य की लिखित पुष्टि" (पुष्टि पत्र / सत्यापन पत्र also fitted) → "किसी दस्तावेज़ या तथ्य को जाँचकर उसके
  सही होने की आधिकारिक पुष्टि करना" (key प्रमाणन). Hindi Part D passage is Q74–Q78 (Q79, Q80 standalone); English Q76–80 is an RC passage
  (the American Dream). Carried verbatim: Q32 option "choliya" (lower case), Q33 option "Rae Bareilly", Q42 "(18 of 2)" / "(18 का 2)", Q53/Q55
  "Rs." in the stem/options, Q66 option "complete" (lower case), Q64 option "ordinary" (lower case), Q4 "set of letter clusters are given". 5 hindi.other
  (Q65, Q70–Q73); Q61–Q63 hindi.vartani, Q64 hindi.vyakaran, Q66–Q69/Q79/Q80 hindi.anek-shabd, Q74–Q78 hindi.gadyansh.

- 18 May 2026 Shift 2 — built 2026-11-27 (figure Qs Q11, Q12, Q18, Q19 — stem + 4 options each, all clean, threshold 200, native size, no padding — and
  Q39, a GK photo of the instrument (stem only, text options, photo not thresholded)). en/hi/gu cidx agree on all 100, and all 80 EN and 20 HI Part D
  keys agreed with my own solving (Q11: the line turns 90° and gets the end mark at both ends, the loose symbol turns 180°; Q18: arc +45° clockwise,
  symbol sets alternate, square stays right, triangle up → right → down; Q19: the figure turns 45° clockwise and the dots swap colour each step).
  Source images typed as text: Q2 options C "M", D "P" and Q3 option A "MZ" (EN + HI). Corrections: Q36 stem "Dev Meena holds the national record …
  5.40 metres set in" → "Dev Meena set a men's pole vault national record of 5.40 metres in" (EN; Kuldeep Kumar's 5.41 m on 2 May 2026 came before
  this shift; the HI stem already said "बनाया"; key 2025 kept); Q38 option B "… concentric circles outside" (that is a straight wire, so no option was
  right) → "… like those of a bar magnet outside" (EN) / "… बाहर छड़ चुंबक जैसी रेखाएँ" (HI), key B kept; Q46 stem "= ?" → "≈ ?" and option A "5.05" →
  "5.06" (EN + HI; √25.6 = 5.0596; key A kept); Q49 EN "90 metres x 50 metres" → "×"; Q63 four underlines restored and option C "governance" →
  "governence" (the misspelling in the sentence); Q64 had NO misspelt word — EN option B "Inevitable" → "Inevitible" (the HI/GU copies keep the
  misspelling the key intends); Q66 missing blank inserted ("during the long summer _______."); Q72 options "ãl"/"01" → "at"/"on"; Q75 underline
  restored and options B "for the purpose of providing …" / C "in order to provide …" (both also correct replacements) → "in view to providing …" /
  "with a view to provide …" (key A kept); Q78 stem "What does the word "masquerade" means?" → "… mean as it is used in the passage?"; RC passage taken
  from Q77's copy (Q76's had "governments and and employment websites"); HI Q30 "अंतर्राज्यीय" → "अंतःराज्यीय" (EN says intra-state); B1 wraps Q3, Q5,
  Q13–Q15, Q20, Q53 stems; Q42–Q44/Q46/Q47 stems rebuilt as KaTeX (\frac → \dfrac, ^2 → ^{2}, "......" → \ldots), Q44/Q50/Q56 options → KaTeX,
  Q55/Q58/Q59 ratio options padded and wrapped. HI Part D: Q61 "दिए गये … है-" → "दिए गए … है?" and option A लिंग (का/की follows gender, so
  arguable) → काल (key कारक); Q62 "है:" → "है?" and sentence "मैंने नहीं जाना।" (also a correct past tense of जानना) → "मैंने घर नहीं जाना है।"
  (key कारक); Q63 "निम्नलिखित में … चयन करें:" → "निम्नलिखित में से … चयन कीजिए।" and option A "अँधेरा घिरा था" (अँधेरा घिरना is idiomatic) →
  "वहाँ घनी अँधेरा छाया था" (key B); Q65 stem → "…काम करने की निर्धारित अवधि क्या कहलाती है?" (key ड्यूटी समय); Q66 stem → "ड्यूटी के दौरान हुई
  घटनाओं और किए गए कार्यों का आधिकारिक लिखित रिकॉर्ड किसमें दर्ज किया जाता है?" (नोटबुक also fitted; key ड्यूटी डायरी); Q67 stem → "जब सुरक्षा
  कर्मी अपनी ड्यूटी का लिखित विवरण अपने अधिकारी को प्रस्तुत करता है…" ("विवरण मांगा जाता है" fitted जवाबदेही; key प्रतिवेदन); Q72 options B/C
  "न्याय में बाधा" / "साक्ष्य हस्तक्षेप" (both also describe threatening a witness) → "मानहानि" / "संपत्ति अपराध" (key गवाह उत्पीड़न); Q77 stem →
  "गद्यांश के अनुसार, नागरिकों के विश्वास से क्या बेहतर होता है?"; Q79 "यह मॉडल" → "गद्यांश में वर्णित सुरक्षा का मॉडल". Hindi Part D passage is
  Q76–Q80 (two sentences only, but every key is supported); English Q76–80 is an RC passage (job scams). Carried verbatim: Q6 "set of letter
  clusters are given", Q10 "one children", Q30 "which of the following state", Q48 "number is", Q49 "is build", Q53/Q55 "Rs." in the stem/options,
  Q62/Q65 option casing ("strong", "GROW"), Q67 option "kleptomania" (lower case), HI Q61 "क़मीज़". Q20 (ages) sits in Reasoning but is tagged
  quant.ages; Q66 (drought/draught) tagged eng.homonyms. 7 hindi.other (Q64–Q67, Q70–Q72); Q61–Q63 hindi.vakya-shuddhi, Q68/Q69 hindi.shabd-bhed,
  Q73–Q75 hindi.paryayvachi, Q76–Q80 hindi.gadyansh.

- 18 May 2026 Shift 3 — built 2026-11-27 (FIVE figure Qs Q6, Q7, Q17, Q18, Q19 — stem + 4 options each, native size, no padding; Q7 kept greyscale
  with the watermark lifted (p > 215 → white), the rest threshold 200). en/hi/gu cidx agree on all 100, and all 80 EN and 20 HI Part D keys agreed
  with my own solving EXCEPT Q40 (see below) (Q6: inner shape gets one more side and encloses the old one; Q7: letters turn 90° anticlockwise, two
  filled marks join the two hollow ones; Q17: both circles step 45° anticlockwise; Q18: the cross's arms open one by one clockwise → #; Q19: the
  figure turns 45° anticlockwise each step, so the fifth is the first turned 180°; Q8: reverse the letters and −3 each, −46; Q9: reverse, −5 +3 +1,
  +100). KEY: Q40 official key A "156th" was WRONG — EPI 2024 Table ES-1 ranks China 154th — so option A → "154th" (EN) / "154वाँ" (HI), key A kept;
  also stem "China ranked has been ____ in the Environment Performance Index 2024." → "China was ranked ____ in the Environmental Performance Index
  2024." and option D "111st" → "111th". Corrections: Q1 series term "DV" → "DY" (EN + HI; second letters fall −4 … −10, G − 8 = Y; key NC kept);
  Q3 option C "G|" → "GI" (EN + HI); Q10 "?: 5011" → "? : 5011" inside the KaTeX span; Q54 "If A is 4 times more than B" → "If A is 5 times B" (EN) /
  "से 4 गुना अधिक" → "का 5 गुना" (HI), key 80% kept; Q56 "The increased saving is Rs. 7500." (the increase in saving gives Rs. 30000, not an option)
  → "His saving after the increase is Rs. 7500." (EN) / "वृद्धि के बाद उसकी बचत 7500 रुपये है।" (HI), key Rs. 10000 kept; Q58 "1/6" → \( \dfrac{1}{6} \);
  Q43/Q49 stems and Q44 (FIXED_STEM_L) rebuilt as KaTeX; B1 wraps Q8–Q11, Q20, Q53 stems and Q59 options; Q61/Q62/Q67/Q68 "||" placed between the
  instruction and the meaning; Q63 EN option B "Abrogate" (also correctly spelt) → "Abrogiate" (the HI/GU copies keep the misspelling the key
  intends); Q75 underline restored; Q76–80 RC passage (inclusive education) with the instruction line dropped. HI Part D: Q61/Q62/Q63/Q65 "<u>सही</u>"
  / "<u>शुद्ध</u>" made plain; Q63 option B "घबड़ाना" (an accepted variant of घबराना) → "घभराना" so only the key A is correct; Q64 "कौन-सा एक
  विस्मयादिबोधक का चिन्ह है?" → "कौन-सा विस्मयादिबोधक चिह्न है?"; Q65 "'साक्ष्य का दबाव' का सही तकनीकी शब्द है?" → "'साक्ष्य का भार' के लिए सही
  तकनीकी (अंग्रेज़ी) शब्द है?" (key Weight of evidence); Q66 stem (gave the key away; स्थानांतरण also fitted "भेजा जाता है") → "सुरक्षा कर्मी को प्रशिक्षण
  पर भेजने के लिए जारी किया गया आधिकारिक लिखित आदेश क्या कहलाता है?" (key प्रशिक्षण आदेश); Q68 "किस दस्तावेज़ से पता चलता है कि कर्मी कहाँ तैनात है?"
  (ड्यूटी डायरी also fitted) → "किसी कर्मी को किसी विशेष स्थान या ड्यूटी पर तैनात करने के लिए जारी किया गया आधिकारिक दस्तावेज़ क्या कहलाता है?" (key तैनाती
  आदेश); Q79 stem → "गद्यांश के अनुसार, स्पष्ट समन्वय से किसकी स्थिति कम होती है?" and option C "देरी" (faster decisions also cut delay) → "अनुशासन"
  (key भ्रम). Hindi Part D passage is Q76–Q80 (Q61–Q75 standalone). Carried verbatim: Q4 "set of letter clusters are given", Q22 "Roof of the World"
  for Ladakh (textbook usage), Q27 option "Rs 20000 crores", Q28 "did … approved", Q37 "In which of the following year did Sushil Kumar won",
  Q47 "Which of the following number", Q52 "Each boy get", Q53/Q55/Q56 "Rs." in stems/options, Q56 option "Rs.10000", Q66 option "covered" (lower
  case), Q69 real name in the sentence, Q74 "even with the same height", HI Q69 संयुक्त कार्य (generic, not a जांच term), HI Q75 "'हत्या' शब्द का
  उपयुक्त हिंदी अर्थ". Q20 (ages) sits in Reasoning but is tagged quant.ages. 7 hindi.other (Q65, Q70–Q75); Q61–Q63 hindi.vartani, Q64
  hindi.vyakaran, Q66–Q69 hindi.anek-shabd, Q76–Q80 hindi.gadyansh.
- 19 May 2026 Shift 1 — built 2026-11-27 (figure-series Qs Q18, Q19, Q20 — stem + 4 options each, all clean, threshold 200, native size, no padding).
  en/hi/gu cidx agree on all 100, and all 80 EN and 20 HI Part D keys agreed with my own solving (Q18: outer stick and inner pin both turn 45°
  clockwise → stick up, bar down; Q19: rows shift down one place and letters swap sides, alternately → Z R / Y X / U V; Q20: arrows 5 → 1, triangle
  alternates filled top-right / hollow top-left → filled top-right; Q17: 360 s ÷ 12 s/h = 30 h → 9 PM the next day). Corrections: Q23 stem "Which
  Indian lake is of volcanic origin?" → "Which Indian lake was formed by a meteorite impact in the volcanic basalt rock of the Deccan Plateau?" (EN + HI;
  Lonar is an impact crater, not a volcanic one; key C Lonar kept); Q3 option C "lJ" → "IJ" and Q32 option B "||" → "II" (EN + HI); Q27 EN option
  "Policy thinks tank" → "Policy think tank"; Q40 "The titled" → "The report titled"; HI Q39 "रेडिनेंस" → "रेडीनेस" (twice); Q67 missing blank inserted
  ("_____ fire, you must call …"); Q72 and Q75 underlines restored; Q73 sentences A, C and S2 split onto their own lines; Q80 "is :" → "is:" (B1);
  B1 wraps Q10–Q13 stems, Q45/Q54 ratios; Q46 stem and options rebuilt as \dfrac (stem() strips the source KaTeX); Q47/Q50/Q58/Q59 options as KaTeX;
  RC passage Q76–80 (disaster risk reduction) with the inline instruction dropped. HI Part D: Q62 option B "कन्नड" (also widely written) → "कनड़" so only
  the key A कन्नड़ is correct; Q65–Q67 stray space inside the quotes removed ('अधिकारी ' → 'अधिकारी'); Q69 stem ("सबसे प्रचलित माध्यम" — रजिस्टर also
  fitted) → "अंगूठे के निशान या चेहरे की पहचान से सुरक्षा कर्मियों की उपस्थिति अपने-आप दर्ज करने वाला साधन क्या है?" (key बायोमेट्रिक मशीन); Q71 "कब किया
  जाता है?" → "क्यों किया जाता है?" (the options are purposes); Q72 "<u>सही</u> पारिभाषिक शब्दावली क्या होगी:" → "हिंदी शब्द के लिए सही अंग्रेज़ी पारिभाषिक शब्द क्या
  होगा?"; Q73 option C "जप्ती" → "ज़ब्ती"; Q74 option A "घेराव" (a protesters' gherao) → "घेराबंदी" (police cordon); Q76–Q80 instruction line stripped.
  Hindi Part D passage (deepfakes) is Q76–Q80 (Q61–Q75 standalone). Carried verbatim: Q5/Q6 "set of letter clusters are given", Q8 "Wickets … is compared",
  Q26 options "12m x 8m", Q30 "As of May 2025, who is", Q33 options "Lion"/"Tiger", Q34 "In which of the following year the …", Q36 "did … scored",
  Q42 "(18 of 1)", Q52 option spacing "N-5", Q56/Q57 "percent" options, Q58 "Rs. 182", option casing in Q63/Q64/Q65/Q66, Q65 "Tranquility",
  Q70 option D without a full stop. 9 hindi.other (Q64, Q68–Q75); Q61–Q63 hindi.vartani, Q65–Q67 hindi.vilom, Q76–Q80 hindi.gadyansh.

- 19 May 2026 Shift 2 — built 2026-11-27 (FIVE figure Qs Q6, Q7 (figure analogy), Q17, Q18, Q19 (figure series) — stem + 4 options each, all clean
  at threshold 200, native size, no padding — PLUS Q38 (kabaddi "toe touch" photo stem, text options; photo kept unthresholded). en/hi/gu cidx agree on
  all 100, and all 80 EN and 20 HI Part D keys agreed with my own solving EXCEPT Q30 (see below) (Q6: inner shape loses one side → pentagon; Q7:
  corner symbols move one corner anticlockwise and the centre pair swaps → X 9 / W 8, hollow | filled; Q17: filled arrow, hollow triangle and the
  alternating diamond/square all step 45° anticlockwise → arrow SW, triangle NW, diamond NE; Q18: one bracket flips per step clockwise (top, right,
  bottom) → the left one flips; Q19: bars 1, 1, 2, 2, 3 with hollow/filled alternating → three hollow; Q8: swap letters +3 each, −92 → WH110).
  KEY: Q30 official key C "64900" was WRONG — PIB (Sept 2025): 84,902 SSWs validated under NAMASTE till August 2025 (that was option A) — so
  options A and C swapped (A "64900", C "84902", EN + HI), key C kept. Corrections: Q3 sixth term "GJ" → "GI" (EN + HI; second letters fall −4 … −10,
  Q − 8 = I; key KM kept); Q44 radicand "0.00000030625" (no root among the options) → "0.000000030625" (EN + HI, KaTeX; key 0.000175 kept);
  Q22 "The Eastern Ghats are also known by which of the following names?" → "Which of the following hill ranges is a part of the Eastern Ghats in
  Andhra Pradesh?" (EN + HI; key Nallamalai kept); Q25 "Which plan was terminated one year before completion due to the Indo-China war?" (the Third
  Plan ran its full term; the Fifth Plan was the one ended a year early) → "Which Five-Year Plan was badly affected by the Indo-China war of 1962
  and was followed by the Plan Holidays (1966–69)?" (EN + HI; key Third Plan kept); Q56 "The increased saving is Rs. 4700." → "His saving after the
  increase is Rs. 4700." (EN) / "वृद्धि के बाद उसकी बचत 4700 रुपये है।" (HI), key Rs. 5000 kept; Q2 option B "7R" → "ZR"; Q12 options "In ta"/"Im ta"
  → "ln ta"/"lm ta" (EN + HI); Q4 option D spacing "(AW, YU, VN)"; Q20/Q55 options "1:3", "7:9", "3:1" spaced and wrapped; Q63 option D "Jocular"
  (also correctly spelt) → "Jokular" so only the key B Juvenile is correct; Q69 option D "n" → "in"; Q75 underline restored; Q35 statements I/II on
  their own lines; RC passage Q76–80 (material aid vs moral change) with the inline instruction dropped and the repeated sentence "As long as human
  nature remains as it is, …" kept once; B1 wraps Q8–Q11, Q20, Q58 stems; Q43/Q45/Q49 stems and Q45 options rebuilt as KaTeX (\sqrt[3], \dfrac).
  HI Part D: Q64 "कौन-सा एक अल्पविराम का चिन्ह है?" → "कौन-सा अल्पविराम का चिह्न है?"; Q65 "का सही तकनीकी शब्द है?" → "के लिए सही तकनीकी (अंग्रेज़ी)
  शब्द है?"; Q67 stem (नियुक्ति पत्र fitted "विशेष कार्य के लिए नियुक्त") → "किस पत्र द्वारा अधिकारी किसी कर्मी को उसके वर्तमान स्थान से हटाकर दूसरे स्थान पर
  कार्य के लिए भेजता है?" (key स्थानांतरण पत्र); Q72 option C "…जानकारी एकत्र" → "…जानकारी एकत्र करना"; Q79 stem → "पुलिस कर्मियों को जिस क्षेत्र में
  अपना कार्य करना होता है, उसे एक शब्द में क्या कहा जाता है?" and options B/D "सेवा क्षेत्र"/"ड्यूटी क्षेत्र" (also fitted) → "आवास क्षेत्र"/"विश्राम क्षेत्र"
  (key कार्यक्षेत्र); Q80 options B/C/D "जानकारी संग्रह"/"डेटा संकलन"/"विवरण संग्रह" (synonyms of the key) → "सूचना प्रसारण"/"सूचना विलोपन"/"सूचना वितरण"
  (key सूचना संकलन). Hindi Part D passage (training evaluation) is Q74–Q78 (Q61–Q73, Q79, Q80 standalone). Carried verbatim: Q4 "set of letter clusters
  are given", Q6/Q7 "(::)", Q15/Q16 "(approximately) (in PM/AM)", Q35 "which of the following season", Q38 "The given below skill", Q40 "in ___ .",
  Q47 "length and breadth … is", Q48 "Which of the following number", Q53/Q54/Q56/Q58 "Rs." in stems/options, Q57 "2 times as good a workman",
  Q67 option "obtuse" (lower case), Q68 Maelstrom key (best of the four). Q5 (calendar) tagged reason.calendar-clock, Q20 (ages) sits in Reasoning
  but is tagged quant.ages, Q73 tagged eng.error-spotting. 11 hindi.other (Q65–Q73, Q79, Q80); Q61–Q63 hindi.vartani, Q64 hindi.vyakaran,
  Q74–Q78 hindi.gadyansh.

- 19 May 2026 Shift 3 — built 2026-11-27 (figure-series Qs Q18, Q19, Q20 — stem + 4 options each, all clean, threshold 200, native size, no padding).
  en/hi/gu cidx agree on all 100, and all 80 EN and 20 HI Part D keys agreed with my own solving (Q18: one arrow reverses per figure, the place moving
  middle-left → bottom-left → bottom-right → middle-right; Q19: rows shift down, then letters swap sides, alternately → N M / L H / K A; Q20: squares
  1, 1, 2, 2, 3 with filled/hollow alternating → three filled; Q7/Q8 circular seating; Q14 BAY1340 should be BZY1339; Q15 VCL27 should be VBL27).
  Corrections: Q33 stem "the most influential environmentalist award on World environment Day 2025" → "the 'Most Impactful Environmentalist' award
  by the Green Society of India on World Environment Day 2025" (EN + HI; real award name, key Acharya Prashant kept); Q37 "First Indian to become Chief
  of the Army Staff in 1949" → "first Indian Commander-in-Chief of the Indian Army in 1949 … later made a Field Marshal" (EN + HI; the COAS title came
  in 1955; key Cariappa kept); Q63 four underlines restored (experts, pandemic, zoonotick, transmitted); Q70 underline restored; Q71 missing blank
  inserted ("terrified _____ the roaring") and option B "at" ("terrified at" is also used) → "for", key "by" kept; Q72 sentences A and D split onto
  their own lines; Q75 sentence "Regardless of …" was word for word option B (so B and D were both right) → "<u>Irregardless of the heavy rain and
  the muddy trails</u>" (Testbook's own solution discusses Regardless), key B kept; Q76 option C repeated option B ("…an isolated artistic creation")
  → "Literary work as a record of the author's private feelings"; Q9/Q46/Q59 options and Q58 "(1/2)" as \dfrac; B1 wraps Q10/Q11 analogies and
  Q60 "3 : 5"; Q35 statements I/II on their own lines; RC passage Q76–80 (sociological criticism) with the instruction line dropped. HI Part D: the
  source attached the passage (ethics in internal security) to Q76–Q80, but Q73–Q77 are the passage items and Q78–Q80 are standalone — passage
  moved to Q73–Q77; Q64 "कौन-सा एक योजक का चिन्ह है?" → "कौन-सा योजक चिह्न है?"; Q65/Q66 stray space inside the quotes; Q67 stem ("जिम्मेदारी को पूरा
  करना" is कर्तव्य-पालन) → "सुरक्षा कर्मी को सौंपी गई जिम्मेदारी को एक शब्द में क्या कहते हैं?" (key उत्तरदायित्व); Q71 option B "…मूल्यांकन लिए" →
  "…मूल्यांकन करने के लिए"; Q78 options B/D "फाइल कक्ष"/"रजिस्टर कक्ष" (also fitted) → "पूछताछ कक्ष"/"प्रतीक्षा कक्ष" (key अभिलेख कक्ष); Q79 stem
  (तलाशी also fitted "किसी स्थान की जांच") → "किसी वरिष्ठ पुलिस अधिकारी द्वारा थाने या किसी स्थान की व्यवस्था और कामकाज को देख-परखकर जाँचना
  क्या कहलाता है?" (key निरीक्षण); Q80 stem → "पुलिस और जनता के बीच आपसी बातचीत द्वारा विश्वास बढ़ाने की प्रक्रिया क्या कहलाती है?" and options B/C/D
  "सामाजिक संपर्क"/"लोक संपर्क"/"नागरिक संपर्क" (also fitted) → "भीड़ नियंत्रण"/"जन निगरानी"/"नाकाबंदी" (key जन संवाद). Carried verbatim: Q11 option
  digits, Q30 "Jaishankar" without initial, Q40 "did … played", Q44 "4:2", Q41/Q42 hyphen minus signs, Q60 "30 more boys gets admitted", Q61 option
  casing and D's full stop, Q65 "convince" (lower case), HI Q16 "सुबह 1 बजे". Q9 (tank) sits in Reasoning but is tagged quant.pipe-cistern.
  4 hindi.other (Q68, Q70–Q72); Q61–Q63 hindi.vartani, Q64 hindi.vyakaran, Q65/Q66 hindi.vilom, Q67/Q69/Q78–Q80 hindi.anek-shabd,
  Q73–Q77 hindi.gadyansh.

- 20 May 2026 Shift 1 — built 2026-11-27 (FIVE figure Qs Q6, Q7 (figure analogy), Q17, Q18, Q19 (figure series) — stem + 4 options each, native size, no padding;
  Q6/Q18/Q19 threshold 200, Q7 and Q17 greyscale with the watermark removed — PLUS Q37 (cricket umpire "dead ball" photo stem, text options; photo kept as cut).
  en/hi/gu cidx agree on all 100, and all 80 EN and 20 HI Part D keys agreed with my own solving EXCEPT Q17 (see below) (Q6: the bar is kept and an inverted
  copy is placed beside it → two half-black bars that are reverses of each other; Q7: outer arrow jumps to the opposite corner, inner arrow moves to the next
  corner clockwise → long arrow right, small arrow at the bottom; Q18: a line and a black dot are added alternately → the figure-4 chain ending in a black
  dot; Q19: dots 1, 2, 3, 4 → 5 and their side goes left, top, right, bottom → five dots in the left half; Q5: 1 Jan 1926 was a Friday; Q9: letters +3, +5,
  +7 then reversed, number +220 → YON450). KEY: Q17 — exactly one mark flips per step, moving anticlockwise (top-left circle, left square, bottom-left circle),
  so the fifth figure is figure 4 with ONLY the bottom-middle square flipped; that figure sat in option slot 1, while en/hi/gu cidx and the source solution all
  say option 4 (whose figure has the right-middle square flipped as well). The source's own logic line ("flip one by one … anti-clockwise") agrees with my
  reading, so the option 1 and option 4 IMAGES were swapped (cut.py) and the key D carried — verified by pixel analysis of all eight marks in every figure.
  Corrections: Q32 stem "According to the Census of India 2011" → "According to the provisional population totals of the Census of India 2011" (EN) /
  "… 2011 के अनंतिम (प्रोविज़नल) आँकड़ों के अनुसार" (HI) — Bihar's density is 1,102 in the provisional totals and 1,106 in the final ones; key Bihar kept; Q14
  missing comma restored ("BLA2027, CKB1854"; EN + HI); Q63 underline restored (<u>trepidition</u>); Q64 option "Wisper" → "Whisper"; Q65 option D "Paralle"
  (truncated, so C and D were both misspelt) → "Parallel", key C Privilage kept; Q69 missing blank inserted ("_____ bringing your identity proof"); Q73 sentence
  split into its four parts with " / "; Q75 underline restored (<u>in the same page</u>); RC passage Q76–80 (Einstein–Bohr double-slit debate), instruction line
  dropped from the five stems; B1 wraps Q8–Q11 analogies, Q20 "10 : 13", Q56 "9 : 11" and options "7:3"/"3:7" spaced and wrapped; Q43/Q44/Q45/Q49 stems and
  Q45 options rebuilt as KaTeX (\dfrac, \sqrt), Q57 "(3/4)" → \dfrac{3}{4}. HI Part D: Q62 — source solution text names तूफ़ान (A) but en/hi/gu cidx all say B तूफान;
  both spellings are standard, so option A → "तूफ़ाण" and key B carried; Q63 options C and D repeated A and B (उधम, ऊधम; GU copy too) → "उद्धम"/"ऊध्म", key B ऊधम;
  Q64 "कौन-सा एक अर्धविराम का चिन्ह है?" → "कौन-सा अर्धविराम का चिह्न है?"; Q65 "का सही तकनीकी शब्द है?" → "के लिए सही तकनीकी (अंग्रेज़ी) शब्द है?"; Q79 stem
  ("पुलिस द्वारा उपयोग किया जाने वाला संचार साधन" — वायरलेस सेट fitted at least as well as the key) → "पुलिस के नियंत्रण कक्ष, थानों और गश्ती वाहनों के बीच बिना तार के
  तुरंत संदेश भेजने और पाने की पूरी व्यवस्था क्या कहलाती है?" and option A "वायरलेस सेट" → "डाक प्रणाली" (key रेडियो प्रणाली). Hindi Part D passage (urban crime going
  digital) is Q74–Q78 (Q61–Q73, Q79, Q80 standalone). Carried verbatim: Q4 "set of letter clusters are given", Q5 "which of the following month had", Q6/Q7
  "(::)", Q15/Q16 "(approximately) (in AM)", Q36 "South Asian Federation Games" for the 2010 Games, Q48 "Which of the following number", Q54 "sold for a loss
  Rs. 69" and "Rs." options, Q55 "percent" options, Q61 option "square peg" and Q64/Q69 option casing, Q66 key Reasonable (best of the four), Q77 key "The
  uncertainty principle" (not stated in the passage — Bohr's reply used it; complementarity was what he defended), Q78–Q80 option full stops, HI Q17 "श्रृंखला",
  HI Q67/Q69 stems that contain the key word, HI Q73 "अपराधिक". Q20 (ages) sits in Reasoning but is tagged quant.ages; Q4 tagged reason.analogy-letter.
  6 hindi.other (Q65, Q68, Q70–Q73); Q61–Q63 hindi.vartani, Q64 hindi.vyakaran, Q66/Q67/Q69/Q79/Q80 hindi.anek-shabd, Q74–Q78 hindi.gadyansh.

- 20 May 2026 Shift 2 — built 2026-11-27 (figure-series Qs Q18, Q19, Q20 — stem + 4 options each, all clean, threshold 200, native size, no padding).
  en/hi/gu cidx agree on all 100, and all 80 EN and 20 HI Part D keys agreed with my own solving EXCEPT Q66 (see below) (Q18: the arrow and the solid
  shape each move 45° clockwise and the shape alternates diamond/square → arrow bottom-left, diamond top-left; Q19: the whole figure turns 45° clockwise
  per step → the fifth is the first turned through 180°; Q20: all four shapes move one quadrant clockwise, so the fifth equals the first; Q1 339 should be
  342; Q15 DHD88 should be DHC80; Q16 30° at about 6:27 or 6:38, only 6:38 offered). KEY: Q66 "The teachers are going on a tour ____ bus" — official key A
  "on" (en/hi/gu agree) is not idiomatic without an article; "by bus" is the standard phrase, so options A "on" and B "by" were SWAPPED (OPT_FIX_EN/HI
  '#A'/'#B') and the key letter B carried. Corrections: Q63 — the EN copy spelt all four words correctly (option C "Serendipity", key C) while the HI/GU
  copies keep the intended misspelling → C "Serendepity" restored; Q27 stem "Which crop is used as both food and fodder in India?" → "According to NCERT,
  which crop …" (EN + HI; jowar and barley are also fodder crops, NCERT names maize; key C kept); Q35 "… developed by which organization in May 2025?" →
  "… by which organization?" (EN + HI; CATS Warrior was engine-tested in Jan 2025 and shown at Aero India in Feb 2025; key HAL kept); Q72 and Q75
  underlines restored; Q73 S2 put on its own line; Q45 stem and options rebuilt as KaTeX mixed numbers (640\dfrac{1}{3} … → 3200\dfrac{5}{11}), Q46
  options as \dfrac; Q60 options "3:2"/"4:1" spaced like the others and wrapped; B1 wraps Q10–Q13 analogies; RC passage Q76–80 (hygiene and infectious
  disease) with the instruction dropped from the five stems. HI Part D: Q62 option B "सदृिश्य" (impossible letter sequence) → "सदृस्य"; Q72 option A
  "राष्ट्रीय चिन्ह्" → "राष्ट्रीय चिह्न"; Q65/Q66 stray space inside the quotes ('औपचारिक ', 'अमर '). Hindi Part D passage (coordination in internal
  security) is Q73–Q77 (Q61–Q72, Q78–Q80 standalone). Carried verbatim: Q4 option D "N", Q9 "Marks of 6 boys … is compared", Q16/Q17 "(approximately)
  (in AM/PM)", Q54 "will they be ringed", Q55–Q57 "Rs." in stems/options, Q57 "The increased saving is Rs. 5500" (only the saving AFTER the increase gives
  the key ₹10000 — the solution says so), Q59 "A car cover", Q78 options C/D with full stops (A/B without). Q16/Q17 tagged reason.calendar-clock. 7 hindi.other
  (Q64, Q67, Q68, Q70–Q72, Q79); Q61–Q63 hindi.vartani, Q65/Q66 hindi.vilom, Q69/Q78/Q80 hindi.anek-shabd, Q73–Q77 hindi.gadyansh.

- 20 May 2026 Shift 3 — built 2026-11-27 (FIVE figure Qs Q6, Q7 (figure analogy), Q17, Q18, Q19 (figure series) — stem + 4 options each, native size, no padding;
  Q6, Q7 stem, Q17, Q19 threshold 200; Q7 options and Q18 greyscale with the watermark removed). en/hi/gu cidx agree on all 100, and ALL 80 EN and 20 HI Part D
  keys agreed with my own solving — no key flagged (Q6: one side fewer and black → white, black heptagon → white hexagon; Q7: every corner letter and every
  mid-side element moves one place clockwise → G J E / R ▬ / I F H; Q17: quarter turn clockwise and half a line added per step (½, 1, 1½, 2 → 2½) → arrows on the
  left, two full lines + one short line; Q18: five hooks, exactly one flips per step in the order bottom-left, lower-right, middle-left → upper-right next;
  Q19: arrows 5, 4, 3, 2 → 1 and the triangle alternates black bottom-right / white bottom-left → black bottom-right; Q5: 1 Jan 1915 was a Friday, 1 Aug a Sunday
  (Tuesdays 3, 10, 17, 24, 31), 1 Dec a Wednesday (4 Tuesdays); Q9: letters reversed then −5, +3, +1, number +100 → ASU260; Q13 last term should be JH224;
  Q14 second term should be QJX400). Source solution line for Q25 says "78th Independence Day" while en/hi/gu cidx say 79th — the cidx is right (15 Aug 2025 was
  the 79th), nothing changed. Corrections: Q65 "Choose the misspelt word" — the EN copy spelt all four correctly (option D "Pronunciation", key D) while the HI/GU
  copies keep the intended misspelling → D "Pronounciation" restored; Q73 sentence split into its four parts with " / "; Q43 stem mixed numbers and options as
  \dfrac, Q44/Q45 stems and options as \sqrt KaTeX (source mixed "4√7" plain with KaTeX options), Q48/Q49 stems as KaTeX (15^2 … \times), Q57 "(100/7)" →
  \dfrac{100}{7}; B1 wraps Q8–Q11 analogies, Q20 "9 : 10" and its four options, Q54 "3 : 5"; RC passage Q76–80 (Vygotsky's socio-cultural theory, two
  paragraphs) with the instruction line dropped from comp. HI Part D: Q64 "कौन-सा एक पूर्ण विराम का चिन्ह है?" → "कौन-सा पूर्ण विराम का चिह्न है?"; Q68 "का सही
  शब्द है?" → "के लिए सही अंग्रेज़ी शब्द है?" (options are English terms). Hindi Part D passage (community participation in internal security) is Q74–Q78
  (Q61–Q73, Q79, Q80 standalone). Carried verbatim: Q4 "set of letter clusters are given", Q5 "which of the following month had", Q6/Q7 "(::)", Q8/Q9 "E.g.13",
  Q29 "In which of the following state", Q38 "The ______ became", Q39 "What is Pakistan rank", Q41/Q42 hyphen minus signs, Q43 "&", Q51 "Which among the
  following number", Q54 "Rs." stem/options, Q55/Q56 "percent" options, Q64 option "strong" (lower case), Q74 three-underscore blank, RC passage sentence "a zone
  in which what a child is incapable of doing, or can do with great effort, with assistance …", HI Q17–Q19 "श्रृंखला", HI Q61–Q63 "कौन-सा एक शब्द", HI Q65 stem
  that contains the key word, HI Q79 option D "व्यवस्था" (echoes the stem; key सुरक्षा तंत्र is the specific term), HI Q80 "जांच". Q30 (Attolu Eidu → Lakshadweep)
  could not be confirmed from an independent source beyond the key — the solution states only the key and general Lakshadweep facts. Q20 (ages) sits in
  Reasoning but is tagged quant.ages; Q4 tagged reason.analogy-letter; Q5/Q15/Q16 reason.calendar-clock; Q6/Q7 reason.figure-series. 6 hindi.other (Q66, Q68,
  Q70–Q73); Q61–Q63 hindi.vartani, Q64 hindi.vyakaran, Q65/Q67/Q69/Q79/Q80 hindi.anek-shabd, Q74–Q78 hindi.gadyansh.
- 21 May 2026 Shift 1 — built 2026-12-01 (figure-series Qs Q18, Q19, Q20 — stem + 4 options each, native size, no padding; threshold 200, Q18 stem greyscale with
  the watermark removed). en/hi/gu cidx agree on all 100, the source solutions' answer lines agree, and ALL 80 EN and 20 HI Part D keys agreed with my own solving —
  no key flagged (Q18: the four corner symbols move one corner clockwise and the shaded quarter moves anticlockwise, so figure 5 repeats figure 1; Q19: the line turns
  45° anticlockwise, squares 1→5 and triangles 5→1, squares end up on the left; Q20: 1, 1, 2, 2, 3 triangles alternating black/white → three black; Q14 fifth term should
  be EVE50.625; Q15 fifth term should be PKR320; Q16 10:24.5 ≈ 10:25; Q17 30 hours after 12 AM = 6:00 AM). Q29 (Daljit Singh Chaudhary, BSF DG) checked: additional charge
  3 Aug 2024 and MHA appointment order 29 Aug 2024, so "appointed in August 2024" stands. Corrections: Q63 "choose the misspelt word" — en/hi/gu all spelt the four
  underlined words correctly while the key is A → "electricity" changed to "electrisity" in the stem and option A (key A kept); Q62 option "Cance" → "Cancel";
  Q46 stem "(5/6)" → \dfrac{5}{6} and options as \dfrac sums; Q58 options "200/7" etc. → \dfrac; B1 wraps Q10, Q11 analogies and Q60 "3 : 2", "2 : 3"; RC passage
  Q76–80 (regulation and India's economy, three paragraphs) with the instruction line dropped. HI Part D: Q64 "कौन-सा एक प्रश्नवाचक का चिन्ह है?" → "कौन-सा
  प्रश्नवाचक चिह्न है?"; Q65 "'क्षम '" stray space removed; Q70 option A "जहाँ तक नियम या आदेश लागू" → "… लागू होते हैं". Hindi Part D passage (social
  surveillance in internal security) is Q73–Q77 (Q61–Q72, Q78–Q80 standalone). Carried verbatim: Q7 "Only one person stand", "eight to the right", Q18–Q20 "form the
  given alternatives", Q31 "which of the following state", Q57 "Rs." and "percent" options, Q60 "will becomes", Q62 "''renew''", Q68 option "to be marry", Q74 option
  "complexed", HI Q61/Q62 "<u>शुद्ध</u>", HI Q66 option "उपस्थिति दर्ज", HI Q68 key अपराध शाखा (crime-records unit; the only department among the options), HI Q80 stem
  that contains the key word. Q9 (percentage) sits in Reasoning but is tagged quant.percentage. 5 hindi.other (Q66, Q67, Q70–Q72); Q61–Q63 hindi.vartani, Q64
  hindi.vyakaran, Q65 hindi.vilom, Q68/Q69/Q78–Q80 hindi.anek-shabd, Q73–Q77 hindi.gadyansh.
- 21 May 2026 Shift 2 — built 2026-12-01 (FIVE figure Qs Q6, Q7 (figure analogy), Q17, Q18, Q19 (figure series) — stem + 4 options each, native size, no padding). en/hi/gu cidx
  agree on all 100 and ALL 80 EN and 20 HI Part D keys agreed with my own solving — no key flagged (Q6: water image; Q7: corners swap diagonally, side letters move one step
  clockwise; Q17: dot one corner clockwise, arrow one corner + quarter turn; Q18: one symbol added per figure on the next spoke anticlockwise; Q19: triangles +1, letters swap
  and shift sides alternately; Q14 wrong term FCR120 → FDR121; Q16 46 4/11 min). Q27 checked: DAJA's five pillars are Janbhagidari, Saturation, Cultural Inclusion,
  Convergence, Last-Mile Delivery (Testbook's solution confuses it with a DNT movement — ours does not); Q36 0.5% in 1993 per RBI / Economic Survey. Corrections: Q73 option A
  "I read a great story which was" → "that was" (the stem sentence says "that"; key B kept); Q74 option D was a 10×11 px image of "in" in en/hi/gu → typed; Q35 EN
  statements split onto two lines; B1 wraps Q8, Q9 (\text{} clusters), Q10, Q11, Q20 stem and options; Q43 options and Q44/Q47/Q48/Q49 stems typed as KaTeX; Q57 "1/4" →
  \dfrac{1}{4}. HI Q1–60: Q21 "__अरब सागर" → "______ अरब सागर", Q42 "(19 x 2)" → "(19 × 2)", Q52 missing "संख्या" inserted. HI Part D: Q61 options B and C were both
  "अभीमान" → C replaced by "अभिमाण" (key A kept); Q64 "विराम-चिन्ह" → "विराम-चिह्न" and blanks "_" → "______"; Q79 option "ज़प्ती" → "ज़ब्ती" (key A kept); the passage
  for Q74–Q78 is missing in the source (comp empty in all three languages) → our own passage on documentation in criminal investigation, written so every official key is
  the right answer. Carried verbatim: Q22 "cholas", Q28 "which of the following Indian state", Q61 option C ending in "!", option casing in Q64/Q66/Q69, Q54/Q55
  "Rs."/"percent" options, HI Q66 key रिपोर्ट, HI Q67 stem that contains the key word निर्देश. Q20 (ages) sits in Reasoning but is tagged quant.ages. 5 hindi.other
  (Q65, Q70–Q73); Q61–Q63 hindi.vartani, Q64 hindi.rikt-sthan, Q66–Q69/Q79/Q80 hindi.anek-shabd, Q74–Q78 hindi.gadyansh.
- 21 May 2026 Shift 3 — built 2026-12-01 (figure-series Qs Q18, Q19, Q20 — stem + 4 options each, native size, no padding). en/hi/gu cidx agree on all 100. All 20 HI Part D keys and 79 of 80 EN keys agreed with my own solving (Q18: each pin flips its stick every step, black pin moves to the top-right, white pin to the left side; Q19: whole figure turns 90° anticlockwise, circles 5→1, squares 1→5, the last circle left is white; Q20: one square added each time moving anticlockwise → corners + top-centre; Q15 wrong term BIL164 → DGN163; Q16 40°; Q17 11:06:00). WRONG KEY: Q29 Saksham Anganwadi — official key D 87,661, but PIB (25 Jul 2025, Lok Sabha reply) gives 57,897 upgraded as on 21.07.2025 (= option A) → option texts A/D swapped so key D carries 57897, and "more than" dropped from the stem (EN + HI). Q28 checked: Sahney took charge 13 Nov 2024; Q34 IIT Bombay (31 Dec 2024); Q35 28th Fed Cup, Kochi, 21–24 Apr 2025. Corrections: Q18 option 2 in the source was a 74×70 shrunken copy of option 1 → replaced by option 1 mirrored left-right (key D kept); Q36 option "Kaizen" → "Kazan" (EN) / "काज़ेन" → "कज़ान" (HI); Q65 option "King" → "Kind"; Q51 EN statements split onto two lines; B1 wraps Q10, Q11 (\text{} clusters), Q12, Q13, Q59, Q60 stems and Q55 options; Q44 stem/options, Q45 stem, Q54 "4/5" and Q46/Q47 surd options typed as KaTeX. HI Part D: Q63 options A and B were both "झाडू" (no nukta) with key A → A = "झाड़ू"; Q72 option "national calender" → "calendar" and "होगी:" → "होगी?"; Q65 "'उपस्थित '" stray space removed. Hindi Part D passage (information sharing in crime control) is Q73–Q77 (Q61–Q72, Q78–Q80 standalone). Carried verbatim: Q6/Q7 "set of letter clusters are given", Q8 "Height of no two students is same", Q9 "are same as", Q33 "It involved in", Q35 "____ th", Q36 "vladivostok", Q39 "How many total categories which are used", Q40 "between in 2020-24", Q50 EN "N-4" vs HI "N - 4", Q54/Q55/Q60 "percent"/"Rs.", option casing in Q62/Q63/Q64/Q67, HI Q78 key सेवा संख्या (पहचान संख्या is generic), HI Q79 key अलर्ट. 6 hindi.other (Q64, Q66, Q67, Q70–Q72); Q61–Q63 hindi.vartani, Q65 hindi.vilom, Q68/Q69/Q78–Q80 hindi.anek-shabd, Q73–Q77 hindi.gadyansh.

- 22 May 2026 Shift 1 — built 2026-12-02 (FIVE figure Qs Q6, Q7 (figure analogy), Q17, Q18, Q19 (figure series) — stem + 4 options each, native size, no padding). en/hi/gu cidx
  agree on all 100. All 20 HI Part D keys and 79 of 80 EN keys agreed with my own solving (Q6: 4 loose lines → closed square, so 3 lines → triangle; Q7: every character moves two
  border places clockwise → 4 5 / 2 / 3 E; Q17: squares 2→6 (sixth goes down the right side), circles 5→1, triangle alternates → up; Q18: the ⊓-arrow turns 45° clockwise and the
  black dot pair moves one side clockwise → ⊔ with the arrow up on the right, black dots at the bottom; Q19: whole figure turns 45° clockwise → fifth = first turned 180°; Q5: 1 Jan 1916
  Saturday, 1 Jun Thursday, 1 Dec Friday → neither month has five Wednesdays). WRONG KEY: Q24 PM Dhan-Dhaanya Krishi Yojana — official key D "Rs. 30000 crores" (source solution says
  the same), but the Cabinet decision of 16 Jul 2025 gives an annual outlay of ₹24,000 crore (= option C) → option texts C/D swapped so key D carries 24000 (EN + HI). Corrections:
  Q8 sixth cluster "HI534" broke the letter rule of the first pair (ZX → UW is −5, −1; LK → HI would be −4, −2, giving RR426, not an option) → "GJ534" (EN + HI; key QS426 kept);
  Q63 "correctly spelt" — the EN copy had option B "Niche" spelt right (two correct words) while HI/GU have "Nieche" → restored (key D Nemesis); Q44 EN "\rm X = …" but asks for 2x →
  lower-case x as in the HI paper; Q73 sentence split into its four parts with " / "; Q20 option "7:9" spaced and wrapped; EN Q5/Q37/Q38/Q50 and HI Q5 statements split onto two lines;
  Q43 stem/options as \dfrac mixed numbers, Q44/Q48 stems as KaTeX, Q53 "(1/5)" → \dfrac{1}{5}; B1 wraps Q8–Q11 analogies, Q20 "2 : 5", Q58 "1 : 2 : 3"; RC passage Q76–80 (tribals and
  forest laws) with the instruction line dropped from comp. HI Part D: every source option was wrapped in single quotes ('हथिनी') — stripped to match earlier shifts; Q64 "जिन चिन्हों" →
  "जिन चिह्नों" and option A "विराम-चिन्ह" → "विराम-चिह्न"; Q72 option C truncated ("… सुरक्षा सुनिश्चित") → "… सुनिश्चित करता है"; Q80 option C "सुरक्षीतीकरण" (impossible
  spelling) → "सुरक्षितीकरण" (key संरक्षण kept). Hindi Part D passage (balance of secrecy and transparency in internal security) is Q74–Q78 (Q61–Q73, Q79, Q80 standalone).
  Carried verbatim: Q4 "set of letter clusters are given", Q5 "which of the following month had", Q6/Q7 "(::)", Q8/Q9 "E.g.13", Q15/Q16 "(approximately) (in AM/PM)", Q27 "Other
  Backward Caste's", Q29 "which of the following state", Q34 "Which of the following statement", Q35 "The ___ th Asian Games scheduled for …" (the Games were held Sep–Oct 2026 — the
  solution says so), Q42 "(19 of 2)", Q43 "&", Q47 "Which of the following number", Q54/Q55 "Rs."/"percent", Q65 option "zodiac" and Q68 option "stoic" (lower case), Q74 long blank,
  HI Q17–Q19 "श्रृंखला", HI Q66 key प्रवेश नियम, HI Q69 key अधिकारी-प्रभारी. Q20 (ages) sits in Reasoning but is tagged quant.ages; Q4 tagged reason.analogy-letter; Q5/Q15/Q16
  reason.calendar-clock; Q6/Q7 reason.figure-analogy. 7 hindi.other (Q65–Q67, Q70–Q73); Q61–Q63 hindi.vartani, Q64 hindi.vyakaran, Q68/Q69/Q79/Q80 hindi.anek-shabd, Q74–Q78 hindi.gadyansh.

- 22 May 2026 Shift 2 — built 2026-12-02 (figure-series Qs Q18, Q19, Q20 — stem + 4 options each, native size, no padding; Q18/Q20 options threshold 200, Q18 stem, all of Q19
- 22 May 2026 Shift 3 — built 2026-12-04 (FIVE figure Qs Q6, Q7 (figure analogy), Q17, Q18, Q19 (figure series) — stem + 4 options each, native size; all keys agree en/hi/gu and with our own working. Corrections: Q15 stem "the angle" → "the reflex angle" (EN) / "प्रतिवर्ती (वृहत्) कोण" (HI) — at 1:50 the smaller angle is 115°, not an option, so key D 245 is kept as the reflex angle; Q63 ("correctly spelt") misspellings restored from the GU copy: oblieque, obduriate, obstrusive (key C obsolete); Q44 EN "X = …" → "x = …"; Q38 "Its summit held" → "Its summit is held"; Q25 EN statements split onto their own lines; Q20/Q10/Q11/Q8/Q9 padded colons KaTeX-wrapped; Q43/Q45/Q46/Q54/Q60 typed as KaTeX; Q76 passage/options m^{3} → m³; HI Q59 stray colon after क्रमशः removed. HI Part D: quotes stripped; Q68 stem "किसे दिखाकर दर्ज करता है" → "किसमें दर्ज करता है" (पहचान पत्र was arguable; key D हाज़िरी रजिस्टर kept); Q73 options A and B were identical → B replaced by our own "मशीन से दूर रहो, वरना चोट लग जाएगी" (key C kept); Q80 संकलन / संग्रहण also mean "collecting" → replaced by अभियोजन / जमानत (key D सूचना संग्रह kept). Carried verbatim: Q42 "29 of 2", Q73 name "Rosemerry", Q62 बरात (an accepted variant of बारात). 3 hindi.other (Q65, Q71, Q72).)
  and Q20 stem greyscale with the watermark removed). en/hi/gu cidx agree on all 100, the source solutions' answer lines agree, and ALL 80 EN and 20 HI Part D keys agreed with my own
  solving — no key flagged (Q18: strokes 1, 3, 6, 10 → 15 = five complete ⊓; Q19: circles 1–4 alternating black/white → five black, corner letters move one corner anticlockwise so
  figure 5 repeats figure 1's X A / T S; Q20: 9, 8, 7, 6 triangles → 3 + 2; Q4: first letters +2/+4, second +2/+3 → NI; Q14 wrong term should be NL52; Q15 should be GWM910; Q16 95° at
  ≈ 20.9 min). GK checked: Q23 BNSS s.193(2) two months; Q26 Jeetendra Mishra took WAC on 1 Jan 2025; Q29 Ambedkar Abhyaran, Sagar MP, Apr 2025; Q31 IndiaAI–NCG CATCH, Aug 2025;
  Q39 PGI 2.0 2023-24 — no State/UT in Daksh. Corrections: Q4 option D was a 12×10 px image of "NI" in en/hi/gu → typed; Q62 "the underlined word" with nothing underlined →
  <u>vanish</u>; Q65 option "dleness" → "Idleness"; Q72 full stop moved outside the underline; HI Q31 "अगस्त 2023" → "अगस्त 2025" (EN says August 2025, CATCH launched Aug 2025);
  Q44 stem/options as \dfrac, Q45 stem/options as \dfrac mixed numbers (and "?" added to the EN stem), Q48 EN options typed as \sqrt KaTeX like the HI paper, Q56 "40/25" and Q60 "1/3"
  → \dfrac; B1 wraps Q10, Q11 (\text{} clusters), Q12, Q13, Q59 stem and options, Q60 "7 : 2" and its options; RC passage Q76–80 (Orientalism, two paragraphs) with the
  instruction line dropped from comp. HI Part D: every source option wrapped in single quotes → stripped; Q61 "नीचे दिए गए विकल्पों में से शुद्ध शब्द" — आहार्य and आहारी are also
  correctly spelt words → stem anchored "… 'भोजन' के अर्थ वाला शुद्ध शब्द …" (key A आहार kept, all four options unchanged); Q64 "है:" → "है?"; Q72 option "national calender" →
  "calendar" and "होगी:" → "होगी?". Hindi Part D passage (reliability of information and verification in internal security) is Q73–Q77 (Q61–Q72, Q78–Q80 standalone). Carried
  verbatim: Q5/Q6 "set of letter clusters are given", Q9 "Age of 6 boys … is compared", "Age of no two boys is same", Q10–Q13 "E.g.13", Q16/Q17 "(approximately) (in minutes)",
  Q25 "in November 2024 which was conferred", Q27 "borrowed from United States of America", Q41/Q42 hyphen minus signs, Q42 "33 of 1", Q54/Q55 "Rs." and "percent", Q59 options not
  in lowest terms (57 : 36), Q62 option "stay" and Q64 option "violent" (lower case), Q71 key "about" ("at" is less natural for an ongoing separation — the solution says so), Q77 key
  "To influence Eastern knowledge and Western Superiority" (awkward but the best fit), HI Q4 "श्रृंखला", HI Q63 key मेढ़क (मेंढक not offered), HI Q64 key Closing submission ("Final
  argument" is close; समापन = closing — the solution says so), HI Q66 key क्षमा, HI Q78 key पंजीकरण. Q9 (ages) tagged reason.ranking-arrangement. 4 hindi.other (Q64, Q70–Q72);
  Q61–Q63 hindi.vartani, Q65/Q66 hindi.vilom, Q67–Q69/Q78–Q80 hindi.anek-shabd, Q73–Q77 hindi.gadyansh.

- 25 May 2026 Shift 1 — built 2026-12-04 (figure-series Qs Q18, Q19, Q20 — stem + 4 options each, native size, no padding; Q18 options threshold 200, Q18 stem and all of Q19/Q20
  greyscale with the watermark removed). en/hi/gu cidx agree on all 100, and all 20 HI Part D keys and 79 of 80 EN keys agreed with my own solving (Q18: exactly one pin flips per step,
  anticlockwise top → left → bottom, so the right pin flips next; Q20: the six letters move one place round the same ring → T R / OPLK; Q6/Q7 circular seating with right =
  anticlockwise; Q8 row E D A B C F G; Q14 correct term NJQ154; Q15 correct term WWU12; Q16 60/11 min ≈ 1:05; Q17 288 s fast → 6:04:48). WRONG KEY: Q19 — official key A (option 1
  "A C / K D B / H E"), but A and E move one corner clockwise, C and H swap, K alternates and B/D share a 4-step cycle, so figure 5 repeats figure 1 (A C / K B D / H E = source option 3)
  → cut.py SWAPS the option 1 and option 3 images so key A carries the right figure (EN + HI). GK checked: Q25 T. Raja Singh quit the BJP (primary membership) on 30 Jun 2025 and stayed
  an MLA → stem "resigned in June 2025" → "resigned from the BJP in June 2025" (EN) / "भाजपा (BJP) से इस्तीफा" (HI); Q26 Udhayanidhi sworn in 29 Sep 2024; Q28 Ecomark Rules notified
  26 Sep 2024. Corrections: Q63 the EN stem had two misspelt underlined words (censorshp, broadcastes) — the GU copy has "censorship" → fixed (key D broadcastes kept); Q64 ("misspelt")
  — EN/HI spelt all four words right, the GU copy keeps "Quintilion" → restored (key C); Q11 "?: 226" → "? : 226" inside the KaTeX span; Q27/Q34/Q35/Q36 EN statements split onto their own
  lines; Q46 stem and options as \dfrac with \gt; Q49/Q53 stems as KaTeX (Q53 "......" → \ldots); Q57 options "3:4"/"4:3" spaced like the others and wrapped; Q58 "1/4" → \dfrac{1}{4};
  HI Q41/Q42 "x" → ×; B1 wraps Q10, Q11 and Q60 options. HI Part D: Q64 options A, B and C were all "कुहराम" (an accepted spelling) with key D कोहराम → replaced by three real misspellings
  कोहरम / कौहराम / कोहाराम (key D kept); Q65 "'कलंक '" stray space; Q68 stem contained the key word निलंबित → "जब किसी पुलिस अधिकारी को विभागीय जाँच पूरी होने तक अस्थायी रूप से कार्य से
  हटा दिया जाता है …" (key C निलंबित); Q69 option A वर्गीकरण (classifying the offence also fitted) → गश्त (key C अपराध निर्धारण); Q78 stem "व्यक्ति या वस्तु की जांच" (सत्यापन/निरीक्षण also
  fitted) → "छिपाई गई वस्तु खोजने के लिए किसी व्यक्ति, वाहन या स्थान की जाँच …" (key D तलाशी). Hindi Part D passage (legal awareness in internal security) is Q73–Q77 (Q61–Q72, Q78–Q80
  standalone). Carried verbatim: Q9 "1:2"-style tight ratio options, Q23 mixed "-"/"–" in options, Q29 "Which of the following planet", Q36 "Which of the following statement", Q44 "4:2",
  Q51 "The length and breadth … is", Q54 "Rs." stem, Q63 option "journalists" (lower case), Q65 option "steady" and Q67 option "kerfuffle" (lower case), Q71 "No Improvement Required."
  vs option "No improvement required", HI Q43 options "7 दिन ; 10 दिन", HI Q79 key घेराव, HI Q80 key सेवा संख्या (पहचान संख्या is generic). Q9 (ratio) sits in Reasoning but is tagged
  quant.ratio-proportion. 4 hindi.other (Q66, Q70–Q72); Q61–Q64 hindi.vartani, Q65 hindi.vilom, Q67–Q69/Q78–Q80 hindi.anek-shabd, Q73–Q77 hindi.gadyansh.
- 25 May 2026 Shift 2 — built 2026-12-04 (figure-series Qs Q18, Q19, Q20 — stem + 4 options each, native size, no padding; Q18 options threshold 200, Q18 stem and all of Q19/Q20
  greyscale with the watermark removed). en/hi/gu cidx agree on all 100; all 20 HI Part D keys and all 80 EN keys agree with my own solving once the corrections below are in (Q18: all
  three symbols move 45° clockwise as the lines switch + / ×; Q19: triangles 1→5 and the whole figure turns 90° clockwise → circle above-left, 5 triangles below; Q20: every second figure
  swaps E ↔ U and P ↔ T → figure 5 = figure 1; Q16 7:10.9 ≈ 7:11; Q17 +144 s → 5:02:24; Q44 telescoping 37035 5/11). GK checked: Q25 A. Jayathilak (cabinet 23 Apr 2025, took over from
  Sarada Muraleedharan), Q26 Lt Gen Pratik Sharma took over 1 May 2025, Q29 Udhwa Lake (Feb 2025), Q31 IIT Guwahati (13 Feb 2025), Q40 GBCI 2025 rank 79 = Cayman Islands. Corrections:
  Q9 (circular seating) — "M sits third to the right of J" put M on K's seat (G second to the right of K and second to the left of J puts K third to the right) → "fourth to the right"
  (EN + HI), which also matches the key M (third to the left of J); Q28 option D "election of President" (both Houses are equal there too) → "Voting on Demands for Grants" / "अनुदान मांगों
  पर मतदान" (key B Constitutional Amendment Bills kept); Q3 option B truncated "G" → "IG"; Q72 option B was an image → typed "at"; Q73 option A "DCAN" → "DCAB"; Q67 blank "____" restored;
  Q71 and Q75 underlines restored; Q65 full stop moved out of the underline; HI Q38 double "कौन" removed. HI Part D: Q62 option B जहीन (nukta-less form is also accepted) → ज़हिन (key A ज़हीन);
  Q70 option B truncated → "किसी विषय पर जानकारी प्रदान करें"; Q80 option B क्षेत्र निर्धारण (also fitted) → घेराबंदी (key A सीमांकन); Q65/Q66 stray spaces; Q72 "क्या होगा:" → "क्या होगी?".
  Hindi Part D passage (internal-security policy, 2 sentences) is Q73–Q77 (Q61–Q72, Q78–Q80 standalone). Carried verbatim: Q47/Q48 near-identical square-diagonal items (official), Q62 options
  "slow"/"late"/"Weak" casing, Q71 instruction "No Improvement Required." vs option "No improvement required", Q54 "Rs." options, HI Part D Q64/Q72 English options, HI Q79 मूल्यांकन key
  (निरीक्षण/विश्लेषण are distinct processes). 4 hindi.other (Q64, Q70–Q72); Q61–Q63 hindi.vartani, Q65 hindi.vilom, Q66 hindi.paryayvachi, Q67–Q69/Q78–Q80 hindi.anek-shabd, Q73–Q77 hindi.gadyansh.

- 25 May 2026 Shift 3 — built 2026-12-04 (figure-series Qs Q18, Q19, Q20 — stem + 4 options each, native size, no padding; Q18 options threshold 200, Q18 stem and all of Q19/Q20
  greyscale with the watermark removed). en/hi/gu cidx agree on all 100. EN: all 80 keys agree with my own solving (Q19: columns slide down one place, then the left and right
  columns swap, alternately → F C / E D / A B; Q20: corner letters move one corner clockwise → figure 5 = figure 1; Q7 facing centre, right = anticlockwise → K2 G4 J6, M's
  neighbours G and K; Q14 correct term GTG368; Q15 correct term ENH1430; Q17 +360 s → 3:06:00) — EXCEPT Q18, where no single rule for the square pins fits all four figures;
  orientation alternates (fig 5 opens right, as all options do) and the official key A (square on the side pin only) is CARRIED and noted in the solution. HI Part D KEYS: Q69
  ("अपराध स्थल से भाग जाए") and Q75 ("इससे क्या बढ़ता है?") had cidx D (गवाह / दबाव) in en/hi/gu, but the source solutions in all three languages say भगोड़ा (B) and
  कार्यक्षमता (A), and D is plainly wrong → shipped B and A (HPD_KEY_FIX), options unchanged. GK checked: Q22 Alok Ranjan DG NCRB Sep 2024; Q23 M.R. Srinivasan died 20 May
  2025; Q26 TrailGuard AI cameras, Similipal (Feb 2025); Q32 CWG 2022 South Africa 9th; Q33 38th National Games — J&K 24 medals vs Chandigarh 19, A&N 10. Corrections: Q3 options
  A/D were tiny images "LL" / "JJ" (all copies) → typed; Q36 "Apis florae" → "Apis florea" (EN) / "ऐपिस फ्लोरी" → "ऐपिस फ्लोरिया" (HI), and HI option D was EMPTY → "ऐपिस मेलिफेरा";
  HI Q36 stem "किस मक्खी को लिटिल मक्खी" → "किस मधुमक्खी को 'लिटिल बी' (छोटी मधुमक्खी)"; HI Q8 garbled "C, F के बाईं ओर से दूसरे (दाईं ओर दूसरे)" → "C, F के दाईं ओर दूसरे" (as in EN/GU);
  HI Q45 options C/D 45%/50% → 62%/72% (as in EN/GU; key A 42%); Q43 EN "20 m x 15 m" → ×; Q63 — EN/HI lost the underlines AND spelt all four words right; the GU copy keeps
  "deforrestation" → underlines and misspelling restored (key A); Q64 ("misspelt") — all copies spelt all four right; the source solution names "Quicksilvar" → option D (key D);
  Q65 option "Rationa" → "Rational"; Q70 missing blank "oranges _____ the tree"; Q71 space before the underline; Q75 underline restored (<u>is not small feat</u>); Q55 EN options
  "x+7"/"X + 8" spaced like the HI paper; Q37 EN statements split; Q46/Q51/Q59 options, Q46/Q49/Q53/Q56 stems as KaTeX; Q9/Q58 fractions as \dfrac; B1 wraps Q10, Q11, Q57, Q60.
  HI Part D: every source option wrapped in single quotes → stripped; Q62 options A and B were both 'राज्यसूय' → B = 'राजसुय' (key C राजसूय); Q65 stray space; Q66 stem
  sharpened to "योग्यता की जाँच करके … योग्य होने का प्रमाण" (नियुक्ति was arguable; key प्रमाणीकरण); Q68 stem contained "जब्त" (gave the key away) → "कानूनी रूप से अपने अधिकार में
  लेने की प्रक्रिया" and option C जप्ती → ज़ब्ती (standard); Q75 stem "इससे" (no referent) → "गद्यांश के अनुसार, प्रभावी नेतृत्व से संगठनात्मक अनुशासन के साथ-साथ और क्या
  बढ़ता है?"; Q78 stem → "संगठित व्यवस्था (हेल्पलाइन, सहायता डेस्क आदि का पूरा ढाँचा)" and option A सहायता सेवा (also fitted) → सुरक्षा घेरा (key C सहायता तंत्र); Q79 stem
  contained the key "पहचान चिह्न" → "वह निशान, जिसे देखकर किसी पुलिसकर्मी या पुलिस वाहन को पहचाना जाता है" and options चिन्ह → चिह्न. Hindi Part D passage (leadership in
  internal security, 3 sentences) is Q73–Q77 (Q61–Q72, Q78–Q80 standalone). EN RC passage Q76–80 (curriculum and engagement) has no instruction in comp. Carried verbatim: Q21
  "commemorated in the Indian Parliament Museum", Q27 "Which of the following planet", Q36 "Which of the following bee", Q60 "30 more boys gets admitted", Q62 option "simplicity"
  (lower case), Q71 "No Improvement Required." vs option "No improvement required", Q78 title-case stem, Q72 Hawthorne passage, HI Q72 options "… में", HI Q80 key दैनिक लेखा
  (कार्य/ड्यूटी विवरण are close but lack "दैनिक"). Q9 (fractions) sits in Reasoning but is tagged quant.decimal-fraction. 3 hindi.other (Q70–Q72); Q61–Q64 hindi.vartani,
  Q65 hindi.vilom, Q66–Q69/Q78–Q80 hindi.anek-shabd, Q73–Q77 hindi.gadyansh.

- 26 May 2026 Shift 1 — built 2026-12-05 (figure-series Qs Q17, Q18, Q19, Q20 — stem + 4 options each, native size, no padding; Q17 threshold 200, Q18/Q19/Q20 greyscale with the watermark removed).
  en/hi/gu cidx agree on all 100, and all 80 EN keys agree with my own solving (Q2: ×3 then −1, −2, −3 repeating; Q4: first letters +3, second letters +2, +3, +4 … → LR; Q13: QPR500 should be
  OLR400; Q17: × figures alternate with + figures, symbols move one place anticlockwise every two steps; Q18: six symbols move one step along a fixed ring of places → S T □ / V O / X; Q19: 1, 3, 5, 7 → 9
  triangles; Q20: six letters rotate one step clockwise → E F A B / D C). Corrections: Q37 (Census) — statement II "Next census in India will be conducted by 2028" was arguably TRUE (Census 2027) while the
  key says Only I → reworded to "The reference date of the next census in India is 1 March 2028" (false; PIB: 1 March 2027) in EN + HI, statements split onto their own lines; Q35 "in December 2024" →
  "in 2024" (EN + HI) — Rangeen Machhli was launched on 12 Sep 2024; Q33 doubled "was"; Q66 "suffering from incurable cancer, but finally after surgery, he has finally" → "suffering from a serious illness,
  but after surgery, he has finally" (an incurable illness cannot "turn the corner"); Q70 — all copies lost the underlines, the stem had "prudance" while option B said "prudence" and option C was truncated
  "fisca" → underlines restored, options B "prudance" / C "fiscal" (key B); Q71 underline moved onto "include"; Q75 and Q76 underlines restored; Q3 option A and Q4 option B were tiny images "F" / "KR" (all
  copies) → typed; Q55/Q59 EN ratio options "7:1" → "7 : 1" (as HI); Q60 "Rs.1075" → "Rs. 1075"; Q45/Q47 options and Q47/Q48/Q52 stems as KaTeX; Q59 (13/15) as \dfrac; Q11 analogy KaTeX-wrapped (B1).
  HI: Q21 option "प्रत्याह्रा (रिकॉल)" → "प्रत्याह्वान (रिकॉल)"; Q24 "राग तरंगिनी" → "राग तरंगिणी"; Q29 "ली एंडर पेस" → "लिएंडर पेस"; Q48 stray "( … )" around the root removed. HI Part D: Q69 stem
  "जब अधिकारी ड्यूटी बदलता है, तो वह क्या करता है?" (key पुनः तैनाती did not answer "what does he do") → "जब किसी अधिकारी की ड्यूटी बदलकर उसे नए स्थान या नए कार्य पर लगाया जाता है, तो इसे क्या कहते हैं?".
  English cloze passage (social media) is Q61–Q65; Hindi Part D passage (night patrol, 3 sentences) is Q76–Q80 (Q61–Q75 standalone). GK checked: Q23 1969 Act / Hidayatullah; Q24 Raga Tarangini — Lochana;
  Q28 Chang'e-4 (2019); Q33 Air Corporations Act 1953; Q34 Kartarpur on the Ravi; Q40 Milkha Singh 1958 Tokyo. Carried verbatim: Q30 key "Heavy industry" (licensing applied to industry broadly; small-scale
  was protected — key defensible, noted in the solution), Q62 key "privacy" (addiction is plausible but privacy is the standard collocation with "mental health"), HI Part D Q66 key "Framing of charge" for
  'अभियुक्त को आरोप समझाना', Q68 option "simple" and Q77 "cobbler" lower case, Q74 option "Off", Q75 instruction "No Improvement Required." vs option "No improvement required", Q37 "Which of the following
  statement", HI Q43 options "रात 6:48 बजे". 7 hindi.other (Q64–Q67 legal terms, Q73–Q75); Q61–Q63 hindi.vartani, Q68 hindi.vilom, Q69–Q72 hindi.anek-shabd, Q76–Q80 hindi.gadyansh. Q9/Q10 tagged
  reason.word-formation (dictionary order), Q6/Q7 reason.ranking-arrangement.
- 26 May 2026 Shift 2 — built 2026-12-05 (figure Qs Q10, Q11 (figure analogy), Q19, Q20 (figure series) — stem + 4 options each, native size, no padding; threshold 200, Q10 stem 235, Q19/Q20 stems 170).
  en/hi/gu cidx agree on all 100, and all 80 EN keys agree with my own solving (Q5: first letter +6, second letter → opposite → QH; Q10: number of symbols = sides → pentagon; Q11: sides +2 with a plain
  cross → pentagon with a cross; Q19: arrows 1, 1, 2, 2 → 3 with a shaded top head (the option with an extra line above the head is the trap); Q20: letters rotate clockwise 1, 2, 1, 2 places → R S / Q P;
  Q51: HCF of fractions needs lowest terms first — 24/81 = 8/27 → HCF 8/27, the key; 8/81 is the trap). Corrections: Q3 option D was a tiny image "Z" (all copies) → typed; Q63 option "ist" → "list",
  Q65 "stressfu" → "stressful", Q77 "äre" → "are" (all copies garbled); Q67 — EN/HI copies lost the underlines and spelt all four words right while the key says D → underlines + "overuns" restored from
  the GU copy (stem and option D); Q73 and Q75 underlines restored; Q74 blank missing ("bent buying") → "bent _______ buying"; Q43/Q45/Q46/Q51 stems and Q51 options as KaTeX, Q55/Q59 fractions as \dfrac,
  Q5/Q12/Q14/Q15 analogies and the Q52 ratio KaTeX-wrapped (B1). HI: Q35 "जुलाई 2023" → "जुलाई 2025" (EN/GU say July 2025; DAJGUA launched 2 Oct 2024); Q26 statement/question split with || like EN.
  HI Part D: Q65 — two correctly spelt pairs (उत्कर्ष-भ्रष्ट and छुहारा-टोकरी) → option C "छुहारा-टोकरि"; Q74 stem "पुलिस द्वारा किसी क्षेत्र की सुरक्षा जाँच क्या कहलाती है?" gave the keyed option
  "सुरक्षा जांच" away → "किसी आयोजन से पहले पुलिस द्वारा विस्फोटक या संदिग्ध वस्तुओं के लिए किसी स्थान की जो जाँच की जाती है, वह क्या कहलाती है?"; Q75 every option was a kind of sign → stem
  "किसी खतरनाक क्षेत्र में लोगों को सावधान करने के लिए पुलिस द्वारा लगाए गए संकेतक क्या कहलाते हैं?" (key चेतावनी संकेत). English cloze passage (time management) is Q61–Q65; Hindi Part D passage
  (police reforms) is Q76–Q80. GK checked: Q34 China largest trading partner in FY 2025–26 (USD 151.1 bn; US FY22–FY25); Q37 BNSS Section 290; Q39 Godrej Agrovet–IIMA report (Mar 2025) 64.4%; Q40 THE Asia
  2025 Anna University 111; Q30 hockey quarters 2014. Carried verbatim: Q69 key "Unattractive" (antonym of Stylish), Q79/Q80 para-jumble keys PRQS/PQRS, HI Part D Q71 key घटना रजिस्टर, Q77 option
  "पुलिस को डर पैदा करना चाहिए". 2 hindi.other (Q69, Q73); Q61–Q65 hindi.vartani, Q66/Q67 hindi.paryayvachi, Q68/Q70/Q71/Q74/Q75 hindi.anek-shabd, Q72 hindi.sandhi, Q76–Q80 hindi.gadyansh.

- 26 May 2026 Shift 3 — built 2026-12-05 (FOUR figure-series Qs Q17–Q20 — stem + 4 options each, native size, no padding; threshold 200 for Q17/Q19, greyscale with the watermark removed for Q18/Q20).
  KEYS: Q19 — en/hi cidx A, gu cidx C; the four digits turn one place clockwise each step, so figure 5 = 2 | 3 over 5 | 4 = option 3; the source solution (all languages, "option 1") describes a different figure
  (bolt/triangle/square in a circle) → KEY_FIX C (README KEY CROSS-CHECK rule; gu key + my solving). Q18 — en/hi/gu all A, but rows shift down and reverse alternately → L H / K J / F G, which sat in slot 2 →
  option 1 and 2 images swapped, key A kept. Q20 — source solution says "option 2" (again a different figure); the letters turn one corner clockwise → A R / B K = option 1, key A carried. Q17 — arrow moves
  clockwise half a side (→ bottom corner, pointing up); the outside symbol goes inside the next triangle as its MIRROR image (p → q) → reversed u, option 1 = key A. All other 76 keys agree with my solving.
  Corrections: Q31 "In July 2025" → "In 2025" (Digi-Lakshmi launched 30 Jun 2025, G.O. MS. No. 117; EN + HI); Q64 option "OSS" → "loss"; Q68 "Milo"/"lcy" → "Mild"/"Icy"; Q69 — all copies lost the underlines
  and spelt all four words right while the key says D → underlines + "terorism" restored (stem and option D), option A "multilatera" → "multilateral"; Q67, Q74, Q76 underlines restored; Q23 option C as KaTeX
  (EN "½mv^{2}", HI \frac); Q44/Q45/Q47 stems and Q44/Q45/Q48–Q50 options typed as KaTeX; Q59 fractions as \dfrac; Q11 analogy KaTeX-wrapped (B1). HI: Q33 option A stray danda "केवल I।" → "केवल I".
  HI Part D: Q62 options B and C were both "दफतर" → C "दफ़तार"; Q63 option C "ज़ंग" (rust) is also a correct word → "जंग्ग"; Q72 stem "जब पुलिस किसी वाहन की जाँच करती है …" gave the keyed "वाहन निरीक्षण" away →
  "जब पुलिस नाके पर किसी गाड़ी के कागज़ात, नंबर प्लेट और उसकी हालत देखती है, तो इस प्रक्रिया को क्या कहते हैं?"; Q73 option D truncated "… ड्यूटी लगाई" → "… ड्यूटी लगाई जाती है".
  English cloze passage (environment) is Q61–Q65; Hindi Part D passage (crime-scene protection, 3 sentences) is Q76–Q80. GK checked: Q31 Digi-Lakshmi (AP, MEPMA, 9,034 CSCs); Q33 SHRESHTA Mode 2 covers residential
  + non-residential schools and hostels; Q40 golf golds 1982 (Lakshman Singh) and 2002 (Shiv Kapur), weightlifting none (Mirabai silver at Aichi-Nagoya 2026); Q27 women's kabaddi 15-min halves. Carried verbatim:
  Q63 key "renewable" (clean is close; renewable energy sources is the set phrase), Q80 PQRS-type key SQPR, Q66 option "meat out", Q68 "spicy"/"Warm" case, HI Part D Q69 key नियम (आदेश arguable), HI Q38 stem
  "ट्रम्पेट ही है". 8 hindi.other (Q64–Q67 legal terms, Q69, Q73–Q75); Q61–Q63 hindi.vartani, Q68 hindi.vilom, Q70–Q72 hindi.anek-shabd, Q76–Q80 hindi.gadyansh.
- 27 May 2026 Shift 1 — built 2026-12-05 (FOUR figure Qs Q10, Q11 (figure analogy), Q19, Q20 (figure series) — stem + 4 options each, native size, no padding; threshold 200, Q11/Q19 stems 170).
  KEYS: all 100 en/hi/gu keys agree. Q20 — the line alternates \ / and the dots grow 1→4 while moving one quarter clockwise (lower-left, upper-left, upper-right, lower-right) → figure 5 = \ with five dots
  lower-left, which sat in slot 3; official key B (source solution 'Option 2', image only) → option 2 and 3 images swapped, key B kept. Q10 inner shape +1 side (triangle → diamond, D); Q11 symbols = difference
  of sides (6 − 4 = 2 → % %, A); Q19 squares 3,3,2,2,1 and crosses 1,1,2,2,3 (D). All other keys agree with my solving.
  Corrections: Q75 had 3 options in every copy → D 'No error' added (key B, Ashish's rule) and the three parts underlined; Q66 'Undulate' and 'Uncouth' are also correct spellings → B 'Unduliate' (GU misprint),
  C 'Uncooth'; Q67 underlines lost and option C spelt right ('consensus') while the stem has 'concensus' → underlines + option C 'concensus'; Q72/Q74 underlines restored; Q73 option A was an image ('in') →
  typed, option D repeated 'by' → 'under'; Q35 'Mrichchhkatikam'/'Abhijananashakuntalam' → Mrichchhakatikam/Abhijnanashakuntalam; Q38 '23th' → '23rd'; Q78 'vindictive' → 'Vindictive'; Q43/Q45/Q51 typed as
  KaTeX, Q59 (5/9) as \dfrac, Q5/Q12/Q14/Q15 analogies KaTeX-wrapped (B1). HI: Q27 blank 'एक_ था' → 'एक ______ था'; Q48 option D '11' → '15' (EN/GU 15).
  HI Part D: Q65 option C 'देस' (valid tadbhav word) → 'देष-अदावत'; Q70 option D 'अनुशासन' also fits → 'पदोन्नति'; Q75 option B 'आदेश प्रवर्तन' = the key 'आदेश क्रियान्वयन' → 'आदेश निरस्तीकरण';
  Q78 key option added 'हिंसा' (not in the passage) → 'व्यवस्था के खिलाफ आक्रोश पैदा होता है'; passage 'इसे लोन वुल्फ …' → 'इससे'. English cloze passage (job interview) is Q61–Q65; Hindi Part D passage
  (online radicalisation) is Q76–Q80. GK checked: Q34 PIB 20 Nov 2024 — 64% PDS eKYC; Q39 PLFS 2023-24 Muslims 79.5% (all 80.9%); Q40 GGGI 2025 Bangladesh 24th (India 131st); Q36 no-detention scrapped
  for central schools Dec 2024. Carried verbatim: Q64 key 'listen to' (answer is close), Q71 HI Part D key मौखिक प्रमाण, Q74 key प्रवर्तन व्यवस्था. 8 hindi.other (Q68–Q75 official/police terms);
  Q61–Q65 hindi.vartani, Q66 hindi.paryayvachi, Q67 hindi.upsarg-pratyay, Q76–Q80 hindi.gadyansh.

- 27 May 2026 Shift 3 — built 2026-12-05 (FOUR figure Qs Q10, Q11 (figure analogy), Q19, Q20 (figure series) — stem + 4 options each, native size, no padding; threshold 200, stems 170).
  KEYS: all 100 en/hi/gu keys agree, and every figure key matches my solving: Q10 sides −1 (7 → 6, so 4 → 3 = triangle, D); Q11 whole box rotated 90° clockwise (7 top, 2 right, 5 bottom, 6 left, D);
  Q19 one more square each time, new square black/white in turn → five squares, new one white hanging at the right (D); Q20 letters move clockwise round the six boxes, one leaves and one enters → B Z C / V A E (C).
  Corrections: Q3 options A/D were images → typed J/H; Q5 option A '$B' (EN/GU) and 'PB' repeating D (HI) → 'PD'; Q13 'Recessim' (not a word) → 'Recession' (order 12453 unchanged); Q9 'G1.G6' spacing;
  Q38 statements split; Q57 'a another' → 'another'; Q33 stem reworded to 'By mid-2025 … had grown to about ______ crore' (RBI: 55.44 crore on 21 May 2025; 56.16 crore on 13 Aug 2025) so 55.22 is the only fit;
  Q62 all four underlined words were spelt right (key A) → underlines + 'indispensible'; Q63 'validate' → 'Validate'; Q67/Q69 underlines restored; Q68 option B 'oy' → 'by'; Q71 stem 'best noun' → 'best word' (options are adjectives);
  Q72 option B 'for' also fits 'a subject of fascination for … alike' → 'by'; Q73/Q74 stems reworded around the words 'symbolism'/'renowned'; Q76 stem sharpened to the dictionary sense of garrulous;
  Q77 'clear'/'opaque' capitalised; Q78 'decide if … an effective one' had an arguable error → 'decide whether … a effective one' (key D kept, options follow); Q41–Q45/Q47/Q51/Q54/Q55/Q59 typed as KaTeX.
  HI: Q24 'एम्मिटर' → 'अमीटर'; Q29 'होते है' → 'हैं'; Q34 'बुद्ध धर्म' → 'बौद्ध धर्म'; Q35 'होंगी' → 'थीं'; Q52 missing 'संख्या'; Q60 'रूपये' → 'रुपये'.
  HI Part D: Q62 ' :' (B1); Q66/Q67 stray space in the quoted word; Q66 option C 'उग्रता' (close to anger) → 'करुणा'; Q67 key 'योग्य' (loose) → 'निपुण'; Q69 stem 'उपस्थिति स्वीकृत करता है' → 'उपस्थिति रजिस्टर में … दर्ज करता है';
  Q71 stem anchored to an appeal against a decision ('पुनः जांच' also fitted the old stem); Q73 key option made precise; Q79 key added 'खुफिया जानकारी सुरक्षा बलों को मिलती है' (not in the passage) → passage wording.
  English cloze passage (flowers) is Q70–Q74; Hindi Part D passage (CAP in Naxal areas) is Q76–Q80. GK checked: Q35 PIB — 1,013 km across 23 cities by May 2025; Q40 Praja UGI 2024 — Kerala 59.31, Odisha 55.10;
  Q38 NCERT — both fertility and mortality decline in the last stage. 6 hindi.other (Q68–Q71, Q73, Q74); Q61/Q62 hindi.vakya-shuddhi, Q63–Q65 hindi.vartani, Q66/Q67 hindi.paryayvachi, Q72 hindi.sandhi, Q75 hindi.vilom, Q76–Q80 hindi.gadyansh.

- 29 May 2026 Shift 1 — built 2026-12-06 (FOUR figure-series Qs Q17–Q20 — stem + 4 options each, native size, no padding; threshold 200, stems 170).
  KEYS: all 100 en/hi/gu keys agree, and every figure key matches my solving: Q17 the small bottom shape moves up and grows (rectangle on top, D); Q18 black cell clockwise, small square anticlockwise
  and shaded/hollow in turn (B); Q19 letter rows shift down and swap within rows in turn → T P / S R / N O (A); Q20 letters move one box clockwise, four moves bring back N L / P O (A).
  Corrections: Q40 'by total medal count' is wrong (Canada 82 medals, India 66) → 'in the medal table' (India 3rd by golds; key C kept, EN + HI); Q37 option A 'PURNE'/'पूर्णे' → PURNIMA/पूर्णिमा;
  Q46 'A, 3 cm wide path is inside it' → 'A 3 cm wide path runs along the inside of it'; Q54 option 'Rs.10000' spacing; Q62 'typical'/'normal' also fit 'for ____ adults' → 'partial'/'sudden'; Q65 'CUE' → 'cure';
  Q67/Q68 option capitals; Q69 all four words were spelt right and not underlined (key D) → underlines + 'volatillity'; Q70 'Rea' → 'Real'; Q74/Q76 underlines restored; Q77 'Airman' (aviator) also fits → 'Mechanic', 'pilot' → 'Pilot';
  Q41–Q44/Q49/Q51/Q59 typed as KaTeX, Q11/Q55/Q56 wrapped (B1). HI: Q25 split with [BR] like EN; Q40 options पांचवा/दूसरा/तीसरा/चौथा → 5वाँ/2रा/3रा/4था (match EN digits); Q43 broken \frac rebuilt.
  HI Part D: Q63 option A 'दफ़ा' (also correct) → 'दफ्फा'; Q64 option C 'न्यायिक सौदेबाज़ी' (close to the key) → 'न्यायिक पुनर्विलोकन'; Q66/Q67 stray space in the quoted word; Q71 stem → written statement of duties;
  Q73 option A चिन्हित → चिह्नित; Q80 option C 'मेडिकल जांच से' (can also show time and method) → 'अफवाहों से'. English cloze passage (sleep) is Q61–Q65; Hindi Part D passage (intelligence and crime prevention) is Q74–Q78.
  GK checked: Q32 Zographetus mathewi — skipper butterfly, Kerala Western Ghats (July 2025); Q40 CWG 2018 medal table; Q37 APSARA-U LEU, criticality 10 Sep 2018. 10 hindi.other (Q64, Q65, Q68–Q73, Q79, Q80);
  Q61–Q63 hindi.vartani, Q66/Q67 hindi.paryayvachi, Q74–Q78 hindi.gadyansh.

- 29 May 2026 Shift 2 — built 2026-12-06 (THREE figure Qs Q8 (figure analogy), Q17, Q18 (figure series) — stem + 4 options each, native size, no padding; threshold 200, stems 170).
  KEYS: all 100 en/hi/gu keys agree, and every figure key matches my solving: Q8 each corner element moves one corner clockwise → T 9 / R ● (B); Q17 arrow turns 45° clockwise, triangle and circle swap sides in turn (D);
  Q18 triangles 1→5, arrow and R move one corner clockwise (B; option 4 has only 4 triangles). Q2 −388 (×2 − 1, ×2 − 2 alternately).
  Corrections: Q61 official key D 'habit' does not fit "a valuable ____" (ability to work in a team = skill; the source solution itself admits 'skill') → options rebuilt so key D stays: weakness / hobby / habit / skill ('strength' also fitted, 'ski|' misprint);
  Q62 option 'develop' (develop ideas also fits) → 'hide'; Q32 stem → 'statements is/are correct regarding the Directive Principles…', 'Nor' → 'nor'; Q33 reworded (15 crore = total rural households with taps in July 2024, not connections given since 2019);
  Q37 'PSLV- C5'; Q45 'A, 0.5 cm wide path is inside it' → 'A 0.5 cm wide path runs along the inside of it'; Q66 'asking five' → 'asking for five'; Q67/Q68 option capitals; Q73/Q75 underlines restored; Q74 blank inserted, 'ower' → 'over'; Q78 option D 'To wait patiently';
  Q41/Q42/Q43/Q44/Q47 typed as KaTeX, Q9/Q10/Q12/Q19/Q20/Q50/Q56 wrapped (B1). HI: Q23 'उसमें … कमी होती है'; Q33 reworded like EN; Q38 option C 'कथन (क्वथन)' → 'क्वथन (बॉयलिंग)'; Q45 'किनारों के साथ-साथ'.
  HI Part D: Q61 option B 'निर्दयी' (in common use) → 'निरदय'; Q64 options B and D were both 'वक़्त' and C 'वक्त' is also accepted → B 'वकत', C 'वक़त' (key D वक़्त); Q65 option B 'मुख्य साक्षी' (close to the key) → 'चश्मदीद गवाह'; Q66 option A leading comma;
  Q68/Q69 stray space in the quoted word; Q71 stem sharpened to bail (release during trial on the court's conditions). English cloze passage (teamwork) is Q61–Q65; Hindi Part D passage (prison reform) is Q76–Q80.
  GK checked: Q33 PIB 23 Jul 2024 — 15 crore rural tap connections; Q34 DAJGUA (2 Oct 2024) — 25 interventions, 17 ministries, health and education; Q40 'presumed … 1905 … YMCA Calcutta' (physical education texts); Q25 IAAF → World Athletics 2019.
  NEW: difficulty column (easy/moderate/hard) in both questions CSVs; Q45 solution figure in the figures docx ('Solution' slot). 8 hindi.other (Q65–Q67, Q70–Q72, Q74, Q75); Q61–Q64 hindi.vartani, Q68/Q69 hindi.paryayvachi, Q73 hindi.sandhi, Q76–Q80 hindi.gadyansh.

- 29 May 2026 Shift 3 — built 2026-12-06 (FOUR figure Qs Q10, Q11 (figure analogy), Q19, Q20 (figure series) — stem + 4 options each, native size, no padding; threshold 200, stems 170).
  KEYS: all 100 en/hi/gu keys agree. Figure keys against my solving: Q10 one more side (hexagon → heptagon, square → pentagon, C ✓); Q19 arrow shifts 45°, 90°, 135°, 180° anticlockwise and points out/in alternately → left side pointing left (A ✓);
  Q20 2, 3, 4, 5 symbols → 6 crosses (A ✓); Q11 every letter-number pair swaps in place (Q1 → 1Q, R/2 → 2/R …) → U5, 8 over X, V over 6, 7W, which sat in option slot 3 while the official key is B → option 2 and 3 IMAGES SWAPPED, key B kept.
  Corrections: Q3 option A '3' → 'S', option C image (letter R) typed; Q4 '? , VJ' → '?, VJ'; Q38 stem 'the proportion of population … to _____ crores' → 'the population … to about _____ crore' (10 crore 2011 → 23 crore 2036; share 8.4% → 15%);
  Q45 'number is' → 'numbers is'; Q47 'One of the diagonal' → 'One of its diagonals'; Q50 'age of 10th persons … remains same' fixed; Q59 options 'percentage' → 'percent';
  Q63 official key D 'applications', but 'job hunting' and 'job search' fit equally → options A/B changed to 'hunted' / 'searched' (key D kept); Q66 EN/HI copies had Vitiate / Veracity / Vermilion all spelt right (key A) → GU misspellings 'Veraicity', 'Vermelion' restored;
  Q67 four underlines restored and option B shown as printed ('sacrifise'); Q68/Q78 option capitals; Q72/Q74 underlines restored; Q73 blank inserted; Q75 option 'Wil' → 'will'; Q76 'in evenings' → 'in the evenings' (so 'than' is the only error).
  Q41/Q42/Q43/Q46/Q48 typed as KaTeX, Q43/Q49 options as \dfrac, Q5/Q12/Q14/Q15 analogies wrapped (B1). HI: Q22 options 'मन्नार आयोग' → 'राजमन्नार आयोग', 'सरकारी आयोग' → 'सरकारिया आयोग'; Q28 'रीढ़ की हड्डी (स्पाइनल कॉर्ड)' → 'मेरुरज्जु (स्पाइनल कॉर्ड)'; Q38 reworded like EN.
  HI Part D: Q63 option B 'महत्व' (in wide accepted use beside the key महत्त्व) → 'महत्तव'; Q71 stem sharpened to the sentence order (दंडादेश); Q75 stem repeated the answer ('चेतावनी देना') → reworded; option quotes stripped. English cloze passage (libraries) is Q61–Q65; Hindi Part D passage (NIA) is Q76–Q80.
  GK checked: Q38 Technical Group report (10 → 23 crore, 8.4 → 15%); Q40 Global Firepower 2025 top 5 USA, Russia, China, India, South Korea (Japan 8th, Pakistan 12th); Q36 ASLV five-stage all-solid (ISRO); Q34 Cabinet 11 Sep 2024 (70+ top-up ₹5 lakh); Q21 Article 216.
  Difficulty column in both questions CSVs; Q47 solution figure (rhombus) in the figures docx ('Solution' slot). 7 hindi.other (Q68–Q72, Q74, Q75); Q61–Q65 hindi.vartani, Q66/Q67 hindi.upsarg-pratyay, Q73 hindi.vilom, Q76–Q80 hindi.gadyansh.

- 30 May 2026 Shift 1 — built 2026-12-06 (FOUR figure Qs Q10, Q11 (figure analogy), Q19, Q20 (figure series) — stem + 4 options each, native size, no padding; threshold 200, stems 170).
  KEYS: all 100 en/hi/gu keys agree. Figure keys against my solving: Q10 one more side and shaded (triangle → shaded square, pentagon → shaded hexagon, C ✓); Q11 every letter pair reverses in place (DL / N over M / Q over P / SA, A ✓);
  Q19 dot moves one corner clockwise and one arrow turns each time in the order top, left, bottom, right (dot top-left, right arrow up, bottom arrow right, C ✓); Q20 flips down/up alternately and adds one small line (arrows down, open circle, 5 lines, D ✓).
  Corrections: Q2 option B (4×11 px image) typed '1'; Q17 option D 'CYE942' (not a term) → 'CYE899' (correct term WHQ470; key A XHR470 kept); Q30 'Which inland waterway is part of India's National Waterway network?' → NW-1 stem (Mahanadi NW-64 and Godavari NW-4 are also national waterways);
  Q38 'has increase' → 'has increased'; Q46 'One of the diagonal' → 'One of its diagonals'; Q52 '(in cm)' added; Q70 stem sharpened so that the person-noun Satirist is the only fit; Q61 EN/HI copies had 'xerophyte' spelt right beside key 'xanthic' → GU options Xenolithe / Xanthic / Xenniel / Xierophyte restored;
  Q62/Q67/Q69 underlines restored; Q71 option A repeated the given word 'Auspicious' → 'Favourable', 'ominous' → 'Ominous'; Q72/Q73 instruction ' :' → 'in the following sentence.', option capitals 'I went' / 'If you had told'.
  Q41/Q42/Q43/Q45/Q47/Q48 typed as KaTeX; Q53/Q55/Q59 fractions \dfrac; Q5/Q12/Q14/Q15 analogies wrapped (B1). HI: Q30/Q52 like EN; Q56 '6 गुना अधिक कुशल' / '2 गुना अधिक कुशल' → '6 गुना कुशल' / '2 गुना कुशल' (unambiguous, like EN).
  HI Part D: Q61 stray ' :' dropped; Q62 option 'निरोग' (dictionary variant) → 'नीरौग'; Q63 option 'सूई' (dictionary variant) → 'सुयी'; Q66/Q67 quote spaces and 'रूधिर' → 'रुधिर'; Q69 stem sharpened (शांति और व्यवस्था → कानून व्यवस्था); Q70 option 'उपस्थिति' → 'उपस्थिति पंजिका'; Q71 option 'संयुक्त छानबीन' (also fits) → 'प्रारंभिक जांच'; Q76 option 'नाग नागरिकों' → 'नागरिकों'.
  English cloze passage (critical thinking) is Q74–Q78; Hindi Part D passage (sleeper cells) is Q76–Q80.
  GK checked: Q32 SHS 2024 4S three pillars (PIB 11 Sep 2024); Q34 802 OSCs operational (PIB Dec 2024, LS reply 2025); Q40 NER District SDG Index 2023-24 — 121 of 131 districts (NITI 7 Jul 2025); Q38 NFHS-5 58.6%; Q22 CEC Act 2023 (6 years / 65).
  Difficulty column in both questions CSVs; Q46 solution figure (rhombus) in the figures docx ('Solution' slot). 6 hindi.other (Q68–Q71, Q73, Q74); Q61 hindi.vakya-shuddhi, Q62–Q65 hindi.vartani, Q66/Q67 hindi.paryayvachi, Q72 hindi.sandhi, Q75 hindi.vilom, Q76–Q80 hindi.gadyansh.

- 30 May 2026 Shift 2 — built 2026-12-07 (THREE figure Qs Q8 (figure analogy), Q17, Q18 (figure series) — stem + 4 options each, native size, no padding; threshold 200, stems 170, Q18 stem 140).
  KEYS: all 100 en/hi/gu keys agree. Figure keys against my solving: Q8 every element moves one place clockwise (T top, A right, M bottom, C left, C ✓); Q17 centre line alternates (— next) and one small square flips each time, moving anticlockwise round the border (bottom-middle flips to '/', B ✓);
  Q18 dots 1→2→3→4→5 and the dotted part turns top, left, bottom, right, top (5 dots in the upper part of the triangle, D ✓).
  Corrections: Q16 'If after 10 hours the clock shows 5 PM' → the clock was set right, then 10 hours later shows 5 PM (key 7:30 kept); Q20 "her's" → 'her'; Q31 'Loo is ____ … northern plane' → 'The Loo is a ____ … northern plains'; Q32 'statement … Directive principal of state policy … constitution is correct' → proper names, 'statements … is/are correct', option 'Nor' → 'nor';
  Q33 'The next census … will be conducted' (Census 2027's houselisting phase ran Apr–Sep 2026) → 'Census 2027, India's first digital census, is being conducted in how many phases?'; Q35 'pair of subject – list' → 'pairs of subject and list is/are'; Q44 '&' → 'and'; Q56 wage sentence reworded; Q77 'is called a:' (adjective options) → 'is described as:';
  Q29 option capital; Q61 option 'trave' → 'travel'; Q68 'cheerful'/'confident' and Q77 'clever'/'skeptical' capitalised; Q69 stem made parallel to Q68; Q73 underline restored and option C (a repeat of option A 'unable to cope with') → 'unable for coping with'.
  Q41/Q42/Q45 typed as KaTeX; Q43/Q44/Q45/Q55 options and Q20/Q44/Q55 stem fractions \dfrac; Q9/Q10/Q12 analogies and Q19/Q20/Q54 ratios wrapped (B1). HI: Q16/Q33 like EN; Q24 option D '20-20 मिनट की 3 अवधियां' → 'प्रत्येक 20 मिनट की 3 अवधियां' (EN-HI digit set).
  HI Part D: Q61 'दीवाल' (dictionary variant) → 'दीवर'; Q64 'खजूर' (also spelt right) → 'खजुर'; Q67 option → 'Closure of prosecution evidence'; Q68/Q69 quote spaces; Q70 stem sharpened (suspension pending inquiry); Q71 'सुरक्षा घेरे' → 'सुरक्षा घेरा' and three options that also described a taped-off scene → नाकाबंदी / तलाशी अभियान / गश्त;
  Q72 'साइबर विश्लेषण' / 'उपकरण जाँच' (also fit a phone-data check) → नार्को परीक्षण / डीएनए जाँच; Q74 stem → 'क्या किया जाना चाहिए?', options parallel, 'जलाना' (a proper way to destroy secret papers) → 'सोशल मीडिया पर साझा करना'; Q75 stem asks for the Hindi term of an English word.
  English cloze passage (learning a language) is Q61–Q65; Hindi Part D passage (disaster management) is Q76–Q80.
  GK checked: Q34 SC 9 May 2025, Wikimedia v ANI (Oka, Bhuyan JJ; LiveLaw); Q33 Census 2027 two phases (HLO Apr–Sep 2026, PE Feb 2027, reference 1 Mar 2027); Q32 Art 38 is the social-order article (statement I wrong); Q35 adoption/succession Concurrent Entry 5, trade within a State State Entry 26; Q37 SSLV ~120 t.
  Difficulty column in both questions CSVs; no solution figure in this paper. 9 hindi.other (Q65–Q67, Q70–Q75); Q61–Q64 hindi.vartani, Q68/Q69 hindi.paryayvachi, Q76–Q80 hindi.gadyansh.

## Checker notes (fixed in example-04-may-shift-1 on 2026-11-25)
- checks.py: the word "times" in prose ("3 times as efficient") is no longer flagged; bare `times` is checked only inside \( \).
- checks.py: each docx image is hash-compared with fig/Q<n>_stem/opt1..4.png, so swapped option images are caught.
- base.py: the verdict shows ₹ instead of "Rs." when it quotes an option (question cells stay verbatim).
- For a shift with NO figure questions: set FIGQ = set() in checks.py, skip check_docx, and fail if a figures.docx is present; confirm zero figures three ways (no <img> in en[0..79] text/opts/comp, no [FIGURE-BASED], keyword sweep). Drop the docx controls in controls.py and add a "stray figures docx" control.
- Figures (2026-11-25, 28 Apr S3): cdn.testbook.com blocks fetch() from the page (CORS), so canvas export fails. Lay the
  imgs out with position:absolute inside one viewport (dpr 1), then use the `zoom` action with save_to_disk on a region —
  it returns a lossless PNG at 1:1 in /tmp/claude-tool-results/…, readable from the workspace (a plain screenshot is JPEG).
  Keep each zoom region inside what was captured (a crop past the edge fills black rows). Thin serif letters break up at
  threshold 150 — use 200 for letter/symbol figures (the watermark sits at 240–250, so it still disappears).
- If an option image is Testbook's annotated solution picture (arrows, handwriting, much larger than the others), do not
  ship it: rebuild that option cleanly and list it in the report.
- KEY CROSS-CHECK (2026-11-26, 30 Apr S1): compare en/hi cidx with gu cidx for all 100 items AND with the "correct answer is …"
  line of the source solution. A mismatch in en/hi only (gu + solution agree) is a Testbook entry error — use the gu/solution key
  and list it. 30 Apr S1 Q28 was the first such case.
