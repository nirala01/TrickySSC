# SSC CPO Paper II mocks – log

Numbers only; never question text.

- 27 Dec 2026: kit made. No mock built yet. The plan is frozen with the first row below.
- 27 Dec 2026: uploader, test screen, list page and analysis page take Paper II (tested with dummy files, 160 questions). Free: Mock 1 and 2, Test 1 of each section.

## Full mocks

| Mock | Date | Level | Easy / moderate / hard | Drawings R / M | CA months | Dedup | Files in store | Uploaded |
|---|---|---|---|---|---|---|---|---|
| 1 | 27 Dec 2026 | Selection | 65 / 68 / 27 (R 8/9/3, G 7/9/4, M 8/8/4, E 42/42/16) | 6 / 1 | 2026-11, 2026-12 | clean | p01.json, r201 | no |

### Notes for the next mock

- **Mock 1 took 85 questions of Paper I Mocks 26–28** and has 75 new ones (74 English, 1 General Awareness). Used numbers:
  - m26: 4, 6, 8, 9, 10, 11, 15, 16, 18, 28, 30, 32, 33, 34, 37, 39, 41, 42, 45, 47, 58, 59, 60, 62, 63, 65, 66, 67, 69, 70, 74, 75, 76, 84, 86–93, 96–100
  - m27: 3, 9, 20, 21, 23, 25, 32, 33, 37, 44, 46, 55, 56, 60, 65, 80, 86, 88, 89, 90, 94
  - m28: 3, 9, 10, 14, 22, 41, 44, 48, 52, 61, 73, 75, 79, 89, 90, 91, 94
- Still free for Mocks 2 and 3: the other 215, among them the passages m27 Q96–100 (cloze) and m28 Q96–100 (comprehension). Hard ones left: Reasoning 3, General Awareness 6, Quant 5, English 4 (one of them inside each passage).
- `mocks/p01/assemble.py` in `p01.json` copies the chosen questions with their figures, joins the new ones, mixes the order and balances the letters: copy it for Mocks 2 and 3 and change only the lists. Needs `shapely` for the drawings of m26–m28.
- Synonyms: the repeat check compares the tested word and the answer, but it missed one word that an earlier CPO mock had tested. Run `dedup.py word` on every tested word, idiom and spelling as well.
- Passage subjects used in Mock 1: right to repair, antivenom, unpaid housework, road mirrors (comprehension); PIN code, dark sky (cloze).

## Sectional sets

| Set | Date | Level | Easy / moderate / hard | Drawings R / M | CA months | Dedup | Files in store | Uploaded |
|---|---|---|---|---|---|---|---|---|
