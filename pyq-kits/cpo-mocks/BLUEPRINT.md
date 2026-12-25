# SSC CPO 2027 mock series – blueprint (50 full mocks + 100 sectional mocks)

Source: the 12 real papers of SSC CPO 2026 Paper I (23 Nov – 2 Dec 2026) in `pyq-kits/cpo2026`, 1,200 questions, counted by `kit/plan.py` and `kit/register.py`. The 2025 papers (200 questions, old pattern) are used only for the repeat check.
Rule: a student attempting any mock must feel he is attempting a CPO 2026 shift – same sections, same chapter mix, same question types and wording. Only the level changes.

## 1. Paper frame

100 questions, 100 marks, +1 / −0.25, English and Hindi, four sections of 25 questions with 15 minutes each (60 minutes). Mocks 1–3 are free, so they get the most care.

| Section | Letter | Numbers |
|---|---|---|
| General Intelligence & Reasoning | R | Q1–25 |
| General Knowledge & General Awareness | G | Q26–50 |
| Quantitative Aptitude | M | Q51–75 |
| English Comprehension (English only) | E | Q76–100 |

## 2. Levels (Ashish, 24 Dec 2026)

| Level | Full mocks | Sectional tests | Easy / moderate / hard of 100 | Reasoning | GA | Quant | English |
|---|---|---|---|---|---|---|---|
| Real papers | | | 58 / 34 / 8 | 16/8/1 | 13/9/3 | 17/6/2 | 13/10/2 |
| **Selection level** | 1–30 | 1–15 | 55 / 35 / 10 | 14/9/2 | 13/9/3 | 15/7/3 | 13/10/2 |
| **Topper level** | 31–50 | 16–25 | 35 / 45 / 20 | 9/11/5 | 8/12/5 | 10/10/5 | 8/12/5 |

The split is checked exactly. How the Topper level gets harder (chapters and counts never change):
- Reasoning: two rules in one series or code, more conditions in a decision question, closer options in judgement questions, drawings with two changes at once.
- General Awareness: 7–10 statement, pairs or NOT questions instead of 3–6; a section of the BNS or BNSS applied to a case; economics theory with an example to judge.
- Quant: two ideas in one figure, awkward numbers, charts that need two readings. Never beyond the syllabus of Class 10 plus the real papers.
- English: less common words, longer jumbled parts, comprehension questions that need inference.

## 3. Chapters

`PLAN.md` gives the chapter counts of every mock and test (`python3 kit/plan.py show m01`). A mock may differ from its row by one question in a chapter. `REGISTER.md` lists the question types the real papers used; write only those types.

### General Intelligence & Reasoning (Q1–25)

| Chapter | Average a paper | Real papers had | Asked as |
|---|---|---|---|
| `reason.statement-conclusion` | 3.00 | 2–5 | judgement of a situation, decision making, course of action, assumptions, inference |
| `reason.other` | 2.50 | 1–5 | emotional intelligence; short arithmetic reasoning; address matching |
| `reason.series` | 2.33 | 1–4 |  |
| `reason.coding-decoding` | 1.42 | 1–2 | letter shift, number code, row and column matrix |
| `reason.mathematical-operations` | 1.25 | 0–2 |  |
| `reason.figure-series` | 1.17 | 0–3 |  |
| `reason.venn-diagram` | 1.08 | 0–2 | mostly a drawn diagram with numbers |
| `reason.figure-analogy` | 0.92 | 0–2 |  |
| `reason.syllogism` | 0.92 | 0–2 |  |
| `reason.missing-number` | 0.83 | 0–2 |  |
| `reason.paper-folding` | 0.75 | 0–2 |  |
| `reason.analogy-word` | 0.75 | 0–2 |  |
| `reason.classification-number-pair` | 0.75 | 0–2 |  |
| `reason.blood-relation` | 0.67 | 0–1 |  |
| `reason.counting-figures` | 0.67 | 0–2 |  |
| `reason.analogy-letter` | 0.67 | 0–1 |  |
| `reason.classification-word` | 0.67 | 0–2 |  |
| `reason.dice` | 0.67 | 0–2 |  |
| `reason.figure-classification` | 0.58 | 0–1 |  |
| `reason.embedded-figure` | 0.58 | 0–1 |  |
| `reason.mirror-image` | 0.58 | 0–1 |  |
| `reason.figure-completion` | 0.50 | 0–1 |  |
| `reason.word-formation` | 0.42 | 0–2 |  |
| `reason.analogy-mixed` | 0.33 | 0–1 |  |
| `reason.ranking-arrangement` | 0.33 | 0–2 |  |
| `reason.analogy-number` | 0.33 | 0–2 |  |

Left out (seen in 1 of the 12 papers): `reason.analogy-number-set`, `reason.classification-number`, `reason.puzzle`, `reason.seating-arrangement`.

### General Knowledge & General Awareness (Q26–50)

| Chapter | Average a paper | Real papers had | Asked as |
|---|---|---|---|
| `ga.current-affairs` | 3.83 | 1–8 | reports and indices, defence, ISRO, appointments, schemes |
| `ga.polity` | 3.17 | 1–5 | Articles, committees, schedules + BNS / BNSS |
| `ga.economics` | 2.92 | 1–6 | demand, supply, elasticity, Five-Year Plans, 1991 reforms, budget |
| `ga.art-culture` | 2.58 | 1–4 |  |
| `ga.static-sports` | 2.58 | 2–3 | winners, venues, trophies, mostly of the last 12 months |
| `ga.geography-india` | 2.42 | 1–3 |  |
| `ga.biology` | 1.08 | 0–2 |  |
| `ga.geography-world` | 0.92 | 0–2 |  |
| `ga.history-modern` | 0.83 | 0–2 |  |
| `ga.history-ancient` | 0.75 | 0–2 |  |
| `ga.physics` | 0.67 | 0–2 |  |
| `ga.history-medieval` | 0.67 | 0–2 |  |
| `ga.static-awards` | 0.58 | 0–2 |  |
| `ga.static-schemes` | 0.58 | 0–2 |  |
| `ga.static-misc` | 0.50 | 0–2 |  |
| `ga.static-books-authors` | 0.42 | 0–2 |  |
| `ga.static-organizations` | 0.33 | 0–1 |  |

Left out (seen in 1 of the 12 papers): `ga.chemistry`, `ga.computer`.

### Quantitative Aptitude (Q51–75)

| Chapter | Average a paper | Real papers had | Asked as |
|---|---|---|---|
| `quant.mensuration` | 5.42 | 2–9 |  |
| `quant.geometry` | 4.25 | 3–8 |  |
| `quant.trigonometry` | 1.75 | 0–4 | values, identities |
| `quant.data-interpretation` | 1.58 | 0–4 | bar graph, pie chart, histogram, polygon or table |
| `quant.coordinate-geometry` | 1.08 | 0–3 |  |
| `quant.partnership` | 0.83 | 0–1 |  |
| `quant.time-work` | 0.83 | 0–1 |  |
| `quant.discount` | 0.75 | 0–2 |  |
| `quant.profit-loss` | 0.75 | 0–2 |  |
| `quant.algebraic-formula` | 0.75 | 0–2 |  |
| `quant.decimal-fraction` | 0.67 | 0–2 |  |
| `quant.compound-interest` | 0.67 | 0–2 |  |
| `quant.time-speed-distance` | 0.58 | 0–1 |  |
| `quant.height-distance` | 0.58 | 0–2 |  |
| `quant.mixture-alligation` | 0.58 | 0–1 |  |
| `quant.number-system` | 0.58 | 0–2 |  |
| `quant.simplification` | 0.50 | 0–2 |  |
| `quant.ratio-proportion` | 0.42 | 0–1 |  |
| `quant.statistics` | 0.42 | 0–2 |  |
| `quant.percentage` | 0.33 | 0–2 |  |
| `quant.average` | 0.33 | 0–1 |  |
| `quant.divisibility` | 0.33 | 0–2 |  |
| `quant.square-cube-root` | 0.25 | 0–1 |  |
| `quant.algebra` | 0.25 | 0–2 |  |
| `quant.simple-interest` | 0.25 | 0–1 |  |
| `quant.pipe-cistern` | 0.17 | 0–1 |  |

Left out (seen in 1 of the 12 papers): `quant.series-ap-gp`.

### English Comprehension (Q76–100)

| Chapter | Average a paper | Real papers had | Asked as |
|---|---|---|---|
| `eng.para-jumbles` | 3.33 | 3–5 | four parts, one order |
| `eng.spelling` | 2.75 | 2–4 | wrong or right spelling, in a sentence or alone |
| `eng.cloze-test` | 2.50 | 0–5 | 5 blanks in one passage, odd-numbered mocks |
| `eng.reading-comprehension` | 2.50 | 0–5 | 5 questions on one passage, even-numbered mocks |
| `eng.narration` | 1.92 | 0–4 |  |
| `eng.synonyms` | 1.92 | 1–2 |  |
| `eng.error-spotting` | 1.83 | 1–2 |  |
| `eng.idioms-phrases` | 1.75 | 1–2 |  |
| `eng.fill-blanks` | 1.67 | 0–2 |  |
| `eng.active-passive` | 1.33 | 0–2 |  |
| `eng.antonyms` | 1.25 | 1–2 |  |
| `eng.homonyms` | 0.92 | 0–2 | meaning of one word in two sentences |
| `eng.sentence-improvement` | 0.92 | 0–2 |  |
| `eng.one-word` | 0.42 | 0–2 |  |

### What makes it a CPO paper (checked by `checks.py`)

- **Judgement questions:** 3 to 6 in every Reasoning section, 1 or 2 of them on emotional intelligence. The right choice is lawful, calm, safe and polite; it is never the harshest or the laziest one. Only one choice may be defensible.
- **Drawings:** 6 to 9 Reasoning questions; the plan gives 7 or 8.
- **New criminal laws:** one BNS or BNSS question in two mocks of every three (8 of the 12 real papers had one). Check the section on the official text on indiacode.nic.in or mha.gov.in, never from memory.
- **Geometry-type maths:** mensuration, geometry, trigonometry and coordinate geometry are half of Quant. Do not replace them with arithmetic.
- **Passage:** one of 5 questions, 144–238 words in the real papers. Written by us, never copied from a book or a website.

## 4. Current affairs

- Every `ga.current-affairs` question carries the month of its event (`CA: YYYY-MM`). Other General Awareness questions on a recent event carry it too.
- Events come from the 10 months before the mock is built, at least 60% from the latest 6 months, nothing older than 12 months; the month before the build must be there. One event gets only one question in a mock. Every fact is checked by web search on the day it is written.
- `LOG.md` records the months of each mock. The next CPO exam is many months away: when its date is known, the current affairs questions of the old mocks are refreshed from that list.

## 5. Other rules

- Strict dedup, across all exams (`kit/dedup.py`); a repeat is rewritten, never explained away.
- Every Reasoning and Quant answer is solved again in code, separately from the solution text. Figure counting is counted in code from the drawing's own lines.
- Every question is tagged with its chapter, easy / moderate / hard and a concept line. Solutions carry a real short trick.
- Answers A–D are spread evenly inside every section (4 to 8 each); never the same letter four times running.
- Testbook was compared once (`TESTBOOK-NOTES.md`). Three things are taken, for the Topper level only.

## 6. Sectional mocks (25 for each section, 100 in all)

Separate tests with their own questions, never a full mock cut into sections. Built as 25 sets: set NN = Test NN of Reasoning, General Awareness, Quant and English. 25 questions, 15 minutes, +1 / −0.25, same chapter mix as the section in the full mock. Test 1 of every section is free.

## 7. Schedule (proposed 24 Dec 2026)

Mocks 1–3 in January 2027; Mocks 4–50 from mid-February, after the RRB Group D mocks; sectional sets after the first 20 full mocks; Paper II mocks later in a kit of their own.
