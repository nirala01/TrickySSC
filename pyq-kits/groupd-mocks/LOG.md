# RRB Group D mocks – build log

## Full mocks

| Mock | Level (E/M/H) | Built | Dedup | CSVs + checks | Current affairs months | Uploaded |
|---|---|---|---|---|---|---|
| 1 (`m001`) | A1 78/21/1 | 2026-12-21 | done: 11 replaced (9 repeats, 2 same fact), 18 looked at and kept | 4 CSVs + figures docx (1 question figure, 11 solution figures), checks clean | Aug–Nov 2026 (other GA up to Dec 2026) | not yet – first upload with dry run |

**Next: Mock 2** (`m002`) – level A1. Data interpretation as a table written in lines (Mock 1 had a drawn pie chart). Shift read for Mock 1: set02.

## Sectional sets (one set = Test NN of Maths, Reasoning, General Science, General Awareness)

| Set | Level | Built | Dedup | CSVs + checks | Current affairs months | Uploaded |
|---|---|---|---|---|---|---|

**Next set: Sectional Set 1** (`s01`) – level A.

## 2026-12-22 – kit made
- Blueprint, plan and type register counted from the 42 converted shifts of August 2026 (4,200 questions): `kit/plan.py`, `kit/register.py`.
- Plan: 100 full mocks (A1 1–10, A2 11–20, A3 21–30, B1 31–50, B2 51–75, C 76–100) and 25 sectional sets (A 1–8, B 9–18, C 19–25).
- `build_mock.py`, `checks.py`, `dedup.py`, `store.py` tested on a paper made from a real shift: files built, the checks reported its differences from the plan, and the dedup found all 100 questions as repeats.
- Dedup index: 21,942 questions of other exams (UP Police kit's bank) + 4,800 of the real Group D papers (2025: 42 shifts, 2024: 6 shifts) + 12,720 private mock questions of other exams (`others.jsonl`: UP Police Constable 600, UP SI 320, Station Master Topper 1,000, Station Master live 10,800).
- Private page "Group D mock store" made with an empty `mocks.jsonl` and `others.jsonl`.
- Testbook comparison not done (login needed); see BLUEPRINT section 5.
- Not yet tried: a real upload through `batch-uploader-rrbgd-mock.html`.
