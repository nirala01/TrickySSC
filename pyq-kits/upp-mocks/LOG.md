# UP Police Constable mocks – build log

| Mock | Template | Level (E/M/H) | Built | Dedup | CSVs + checks | Uploaded |
|---|---|---|---|---|---|---|
| 1 | T1 | 105/41/4 | 2026-12-18 | 0 repeats, 14 looked at and kept, added to the index | passed | not yet |

**Next: Mock 2** – template T2 (Mixed part → Hindi → GK → Numerical core → Mixed rest), level 105/41/4.

## 2026-12-18 – kit + Mock 1
- Kit made: build_mock.py, checks.py, dedup.py, index (21,942 questions).
- Mock 1: GK 38, Hindi 37, maths 33, reasoning 42; 22 figure images (7 questions: 99, 104, 116, 120, 124, 136, 148); answers A39 B37 C37 D37.
- Dedup replaced: 60 L milk-water 7:3, cylinder 7 × 15, HCF 12 / product 2160, मितभाषी, sum of 20 odd numbers, series 9-19-39-79, three bells, work 20/30 days, and others.
- All maths and reasoning answers re-solved by code; current affairs checked by web search or the site's own current-affairs pages.
- Current affairs used: Swachh Survekshan 2025-26, IOA President, 20th Asian Games, H5N1 vaccine, Vindhyagiri / Project 17A, Ladakh organic UT, Youth Olympics Dakar, Nobel Peace 2026.
- Testbook "UP Police Constable Mock Test Series 2026-27": 15 full tests, 150 Q / 300 marks / 120 min, same frame as ours. Full Test 1 was listed for 18 Dec but not open yet, Full Test 2 for 31 Dec. Questions cannot be seen without starting a test, so the level was set from the June 2026 papers only. Compare once Ashish has attempted one.

## Missing on the site / app (needs Ashish's yes, outside this folder)
1. Mock uploader for this exam (copy of batch-uploader-sm-mock.html): ids `up-police-constable_tier1_mockN_en/_hi`, 150 Q, +2 / 0, 120 min, 4 subjects mixed, Mock 1–2 free, module `up-police-constable-mocks`, reads `chapterId`.
2. test-upp.html with `?mockId=` finds the mock card but then asks for questions by exam + year, not by mockId → "No Questions Found". It also has no pass check, so a paid mock would open for everyone.
3. up-police-constable-mock-test.html is still the "Coming soon" page: no mock cards, buy button or EN/HI chooser; it also says 50 sectional mocks (now 200).
4. update-mock-live.yml does not know this page, so cards would not turn live by themselves.
5. App: the catalog entry is there and lists mocks from Firebase by itself once the cards are published. Its text still says 50 sectional mocks, and the timing note says Numerical 38 · Reasoning 37 (the mocks have 32–35 and 40–43).
