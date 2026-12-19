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

## 2026-12-19 – site pages for the SI mocks (Ashish said yes)
1. `up-police-si-mock-test.html` is the real list of 50 mocks (160 Q, 400 marks, 120 min; Mock 1–2 free; later ones "Available soon / जल्द उपलब्ध होगा"). A card opens by itself once its mock is uploaded.
2. `batch-uploader-upsi-mock.html` made: 160 Q, four sections of 40, +2.5 / 0, 120 min, Mock 1–2 free, module `up-police-si-mocks`, reads `chapterId`.
3. `test-upsi.html?mockId=` opens a mock by its id and checks the pass from Mock 3 on; sections and the 35% / 50% check come from the subject names, as on the PYQs.
4. `update_mock_live.py` / `update-mock-live.yml` keep the SI mock page in step.
5. Four sectional pages (coming soon): `up-police-si-{hindi,law-gk,numerical-ability,reasoning}-mock-test.html`; the hub `up-police-si-sectional-mock-test.html` links to them.
6. `mock-test.html`, `mock-test-tier2.html`, `test-upp.html` send an SI mock link to `test-upsi.html`.
7. Chapter-wise page, SI hub FAQ, app catalog sectional card (200 mocks, 40 Q, 30 min) and sitemap updated.

Names: files `up-police-si-2026-mock-NN-questions-EN.csv` (questions-HI, solutions-EN, solutions-HI, figures.docx); mockId `up-police-si_tier1_mockN_en` / `_hi`; subjects `General Hindi`, `Basic Law, Constitution & General Knowledge`, `Numerical & Mental Ability`, `Mental Aptitude, IQ & Reasoning`.
Not tested end to end: no SI mock is uploaded yet, so Mock 1's upload is the first real test of the uploader and the test page.

## 2026-12-19 – "Pass available soon" on locked mocks (Constable and SI)
Ashish: a paid mock (Mock 3 on) shows its Premium tag and lock, and a tap says "Pass available soon / पास जल्द उपलब्ध होगा" on the mock list pages, the test pages and in the app (catalog key `passSoon`, app builds from 19 Dec 2026). Full Access and All Mocks Pass holders keep their access. A mock that is not uploaded yet still says "Coming soon".

## 19 Dec 2026 (evening): chapter-wise mocks removed

Ashish asked to remove chapter-wise mocks from SI and Constable. The card is off both course pages and the app (catalog v44), the nav chip is off every UP Police page, and `up-police-si-chapter-wise-test.html` / `up-police-constable-chapter-wise-test.html` now redirect to the course pages (out of the sitemap). Section 7 of BLUEPRINT.md (chapter-wise) is not being built unless he asks again. Chapter-wise PYQs stay.
