# SSC CPO Paper II mocks – log

Numbers only; never question text.

- 27 Dec 2026: kit made. No mock built yet. The plan is frozen with the first row below.
- 27 Dec 2026: uploader, test screen, list page and analysis page take Paper II (tested with dummy files, 160 questions). Free: Mock 1 and 2, Test 1 of each section.

## Full mocks

| Mock | Date | Level | Easy / moderate / hard | Drawings R / M | CA months | Dedup | Files in store | Uploaded |
|---|---|---|---|---|---|---|---|---|
| 1 | 27 Dec 2026 | Selection | 65 / 68 / 27 (R 8/9/3, G 7/9/4, M 8/8/4, E 42/42/16) | 6 / 1 | 2026-11, 2026-12 | clean | p01.json, r201 | no |
| 2 | 27 Dec 2026 | Selection | 65 / 68 / 27 (R 8/9/3, G 7/9/4, M 8/8/4, E 42/42/16) | 6 / 1 | 2026-11, 2026-12 | clean | p02.json, r202 | no |

### Notes for the next mock

- **Mock 1 took 85 questions of Paper I Mocks 26–28** and has 75 new ones (74 English, 1 General Awareness). Used numbers:
  - m26: 4, 6, 8, 9, 10, 11, 15, 16, 18, 28, 30, 32, 33, 34, 37, 39, 41, 42, 45, 47, 58, 59, 60, 62, 63, 65, 66, 67, 69, 70, 74, 75, 76, 84, 86–93, 96–100
  - m27: 3, 9, 20, 21, 23, 25, 32, 33, 37, 44, 46, 55, 56, 60, 65, 80, 86, 88, 89, 90, 94
  - m28: 3, 9, 10, 14, 22, 41, 44, 48, 52, 61, 73, 75, 79, 89, 90, 91, 94
- **Mock 2 took 81 questions of Paper I Mocks 26–28** and has 79 new ones (74 English, 3 Reasoning, 1 General Awareness, 1 Quant). Used numbers:
  - m26: 5, 13, 21, 22, 26, 27, 35, 48, 49, 52, 55, 57, 64, 71, 72, 73, 77, 94
  - m27: 5, 12, 15, 16, 18, 19, 24, 34, 38, 58, 63, 67, 68, 75, 76, 79, 81, 82, 84, 87, 91, 92
  - m28: 11, 13, 18, 23–25, 30, 31, 33, 35–37, 40, 42, 43, 45, 47, 49, 56, 60, 65, 68–70, 74, 78, 81–83, 85–88, 92, 93, 95–100
- Still free for Mock 3: the other 134 (easy / moderate / hard: Reasoning 26/10/2, General Awareness 25/9/3, Quant 29/5/2, English 19/2/2), among them the cloze passage m27 Q96–100. To write new: at least 1 hard Reasoning, 1 hard General Awareness, 3 moderate and 2 hard Quant, and about 77 English.
- `mocks/p01/assemble.py` in `p01.json` copies the chosen questions with their figures, joins the new ones, mixes the order and balances the letters: copy it and change only the lists. Better for Mock 3: the one in `p02.json`, which also spreads the English chapters by itself (`BLK` = places of the passages), takes the new questions of the other sections from `q_rgm.py` and can exchange two choices (`SWAP`) to balance the letters. Needs `shapely` for the drawings of m26–m28.
- Synonyms: the repeat check compares the tested word and the answer, but it missed one word that an earlier CPO mock had tested. Run `dedup.py word` on every tested word, idiom and spelling as well.
- Passage subjects used in Mock 1: right to repair, antivenom, unpaid housework, road mirrors (comprehension); PIN code, dark sky (cloze). In Mock 2: undertrials and bail, the drink against cholera, the fixed price, power for the Kolar mines, a mender of harmoniums (comprehension); flight recorders (cloze).
- A sign `$` may stand only once in a field: do not use it in coded relations.

## Sectional sets

| Set | Date | Level | Easy / moderate / hard | Drawings R / M | CA months | Dedup | Files in store | Uploaded |
|---|---|---|---|---|---|---|---|---|
| 1 | 27 Dec 2026 | Selection | 65 / 68 / 27 (R 8/9/3, G 7/9/4, M 8/8/4, E 42/42/16) | 6 / 1 | 2026-10, 2026-12 | clean | q01.json, r301 | no |

### Notes for the next set

- All 160 questions are new. The first repeat check stopped 10 questions and a second one, after Mocks 1 and 2 had been added to the bank by another chat, stopped 2 questions and 1 passage more. **Save `p2-mocks.jsonl` and `live_bank_added.txt` fresh again just before the last check.**
- Passage subjects used: heat at work, lost fishing nets, a library without fines, a gatekeeper on a night of storm (comprehension); a woman botanist, yeast in bread (cloze).
- Run `dedup.py word` on every spelling, homonym and place name before writing: most easy spellings and well-known rivers have been used.
- Copy from `q01.json`: `mk.py` (order, letters, source files), `mk_r.py`, `mk_g.py`, `mk_m.py`, `mk_e.py` (questions, one file for each section), `draw.py` (drawings) and `verify.py` (solves Reasoning and Quant again in code). A Reasoning question of the chapter `reason.other` needs its unit.
