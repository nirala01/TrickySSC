# UP Police SI mock series — build log

Numbers only. Never write question text here: this repo is public.

| Mock | Template | Level (E/M/H) | Built | Dedup | CSVs + checks | Uploaded |
|---|---|---|---|---|---|---|
| 1 | T1 | 108/44/8 | 2026-12-19 | 0 repeats, 23 looked at and kept, added to the index | passed | not yet |

**Next: Mock 2** – template T2 (14 March 2026 Shift 2), level 108/44/8.

## 2026-12-19 – kit + Mock 1
- Kit made: build_mock.py, checks.py (topic ranges tested on the four real shifts), dedup.py, store.py, figdocx.py, figlib.py, README.md. Private page "UPSI mock store" made for the sources.
- Mock 1: Hindi 40, law 24 + GK 16, maths 25 + reasoning 15, reasoning 33 + maths 7; every topic at the same place as in the real shift; hard by section 3 / 4 / 0 / 1; answers A40 B40 C40 D40.
- 20 question images on 12 questions, 23 solution figures.
- Dedup against 22,392 questions (the Constable kit's bank + Constable Mocks 1–3): repeats found while writing were replaced; final check 0 repeats. The 23 kept are standard stems or near topics, each with a written reason.
- Maths and reasoning re-solved: non-figure questions by code, figure, blood-relation and word questions by eye. 2 current affairs facts (October and December 2026) and the 2026 income-tax change checked by web search.

## 2026-12-19 – blueprint
- Research done (March 2026 cut-off, new notice, Testbook and others) and the four March 2026 shifts counted; `BLUEPRINT.md` written.
- Ashish: 50 full mocks in three bands, 200 sectionals (50 per section), chapter-wise mocks of 25 questions; no Testbook comparison, PYQs alone; standing yes to commit and push inside `pyq-kits/upsi-mocks/` only.
- Not built yet that morning: the kit (`kit/`), the private mock store page, the SI mock uploader, the mock list page, mock support in `test-upsi.html`, the auto-live workflow, the app catalog text. The Mock 1 chat sets up the kit and the store; everything outside this folder is listed for Ashish's yes first.

## 2026-12-19 – shared chapter tests
- Ashish: yes, a chapter common to Constable and SI is one test shown in both courses (blueprint section 7). The Constable blueprint gets the same note when the chapter work starts.

## 2026-12-19 – all Constable chapter tests in SI
- Ashish: make all Constable (chapter tests) available in SI also. SI = every Constable chapter test + SI-only tests; nothing is Constable-only (blueprint section 7).
