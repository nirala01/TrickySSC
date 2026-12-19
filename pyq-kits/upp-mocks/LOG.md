# UP Police Constable mocks – build log

| Mock | Template | Level (E/M/H) | Built | Dedup | CSVs + checks | Uploaded |
|---|---|---|---|---|---|---|
| 1 | T1 | 105/41/4 | 2026-12-18 | 0 repeats, 14 looked at and kept, added to the index | passed | not yet |
| 2 | T2 | 105/41/4 | 2026-12-19 | 0 repeats, 9 looked at and kept, added to the index | passed | not yet |
| 3 | T3 | 105/41/4 | 2026-12-19 | 0 repeats, 10 looked at and kept, added to the index | passed | not yet |

**Next: Mock 4** – template T4 (Mixed → Hindi → GK → Numerical core), level 105/41/4.

## 2026-12-18 – kit + Mock 1
- Kit made: build_mock.py, checks.py, dedup.py, index (21,942 questions).
- Mock 1: GK 38, Hindi 37, maths 33, reasoning 42; 22 figure images (7 questions: 99, 104, 116, 120, 124, 136, 148); answers A39 B37 C37 D37.
- Dedup: repeats found while writing were replaced; final check 0 repeats.
- All maths and reasoning answers re-solved by code; current affairs checked by web search or the site's own current-affairs pages.
- Current affairs used are in the private store with the questions.
- No Testbook comparison: the blueprint was changed the same day to build from the June 2026 papers only. (Their Full Test 1 was not open yet when looked at.)

## 2026-12-18 – uploader, test page, list page, app text (Ashish said yes to all five)
1. `batch-uploader-upp-mock.html` made: 150 Q, +2 / 0, 120 min, Mock 1–2 free, module `up-police-constable-mocks`, reads `chapterId`.
2. `test-upp.html?mockId=` opens a mock by its id and checks the pass from Mock 3 on.
3. `up-police-constable-mock-test.html` is the real list of 50 mocks; a card opens by itself once its mock is uploaded.
4. `update-mock-live.yml` / `update_mock_live.py` keep that page in step.
5. App catalog text corrected (200 sectional mocks, Numerical 32–35, Reasoning 40–43).

## 2026-12-18 – mock questions are no longer pushed
Ashish: mock source files must not go into the public repo. They moved to the private page "UPP mock store" (kit/README.md). Mock 1's files were removed from the repo; they remain in old commits.

## 2026-12-19 – no pass for now, 200 sectional tests
Ashish: no UP Police pass is sold for now. A locked mock (Mock 3 on) says "Available soon / जल्द उपलब्ध होगा" on the list page and the test page. Every UP Police Constable page now says 200 sectional tests, 50 per subject, in English and Hindi. `mock-test.html` and `mock-test-tier2.html` send UP Police mock links to `test-upp.html`.

## 2026-12-19 – solution figures added to the kit
From Mock 2 on every mensuration, geometry, direction and seating solution carries a figure (`fig/Qn_sol.png`); `figdocx.py` puts it in the docx and `checks.py` stops without it. Difficulty tags and a short trick on every question were already in the kit. Mock 1 got its 14 solution figures the same day (`draw_sol.py` in its private source file shows the drawing style); only its figures docx changed.

## 2026-12-19 – Mock 2
- GK 38, Hindi 37, maths 33, reasoning 42; 23 question figure images (8 questions), 21 solution figures; answers A37 B38 C38 D37.
- Dedup: 13 repeats and 5 near matches found while writing were replaced; final check 0 repeats, 9 looked at and kept.
- All maths and reasoning answers re-solved (code, and figure questions by eye); 7 current affairs facts (July–December 2026) checked by web search.
- Sources and the new index are in the private store (`m02.json`, `mocks.jsonl`).

## 2026-12-19 – Mock 3
- GK 38, Hindi 37, maths 33, reasoning 42; 22 question figure images (7 questions), 21 solution figures; answers A38 B37 C37 D38.
- Dedup: 18 questions replaced while writing (repeats and near matches); final check 0 repeats, 10 looked at and kept.
- All maths and reasoning answers re-solved (64 by code, 11 by eye); 7 current affairs facts (October–December 2026) and the 2026 award question checked by web search.
- `dedup.py` made stricter: a bilingual answer now also matches a bank that has one language only, and ँ/ं and dotted/undotted Hindi letters count as one spelling. Re-checked with it, Mock 2 has one real repeat (Q71, same fact as an SSC GD mock question); to be replaced before Mock 2 is uploaded if Ashish agrees.
- Sources and the new index are in the private store (`m03.json`, `mocks.jsonl`).
