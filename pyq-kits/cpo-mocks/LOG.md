# SSC CPO mocks – build log

Numbers only, never question text (public repo). Update after every mock and set.

## Full mocks

| Mock | Level (E/M/H) | Built | Dedup | CSVs + checks | Current affairs months | Uploaded |
|---|---|---|---|---|---|---|
| 1 | 55 / 35 / 10 | 25 Dec 2026 | clean (12 look-alike pairs read and kept) | done, none failed | Oct – Dec 2026 | not yet |

## Sectional sets

| Set | Level (E/M/H) | Built | Dedup | CSVs + checks | Current affairs months | Uploaded |
|---|---|---|---|---|---|---|
| 1 | 55 / 35 / 10 | 25 Dec 2026 | clean (19 look-alike pairs read and kept) | done, none failed | Sep – Dec 2026 | not yet |

## Notes for the next chat

- 25 Dec 2026: kit made. Tried with the real paper of 25 Nov Shift 3 as test data: the build, the checks and the repeat check work, and the real uploader page read the full mock and the four sectional tests with 0 errors (Firebase switched off). A real upload has not been done yet, so the first one goes up with "dry run" ticked.
- 25 Dec 2026, Mock 1: 22 questions with figures (10 in the question, 12 solution only). The uploader page read the files with 0 errors and 1 harmless warning: solution-only figures are "not marked as figure questions" in the CSV. The first repeat check stopped 21 of 100 questions, mostly discount, mensuration and coding sums with numbers already used, so try new sums with `kit/dedup.py find` and `word` before writing them.
- 25 Dec 2026, Sectional Set 1 (Test 1 of the four sections): 21 questions with figures (Reasoning 7, Quant 14, of which 12 have a solution figure only); General Awareness and English have no docx. The uploader page read all four tests with 0 errors and the same harmless warning as Mock 1. Checked against Mock 1 too. The repeat check does not catch every repeat of a fact or a word pair between CPO papers written on the same day (it passed one biology fact and one word analogy that Mock 1 already had), so also read the question lines of the newest `mNN.json` / `sNN.json` in the store before the last check.
- Next: Mock 2, Sectional Set 2.
