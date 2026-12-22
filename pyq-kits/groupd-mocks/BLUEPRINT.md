# RRB Group D 2027 mock series — blueprint (100 full mocks + 100 sectional mocks)

Source: the 42 converted shifts of the August 2026 exam (CEN 09/2025) in `pyq-kits/groupd2025/`, 4,200 questions, counted by `kit/plan.py` and `kit/register.py`.
Rule: a student attempting any mock must feel he is attempting an August 2026 shift — same subjects, same chapter mix, same question types and wording. Only the level changes across the bands.

## 1. Paper frame (every full mock)

100 questions, 100 marks, 90 minutes, +1 / −1/3, English and Hindi. Mock 1–3 free.

| Section | Questions | Numbers in the mock |
|---|---|---|
| General Science | 25 | Q1–25 |
| Mathematics | 25 | Q26–50 |
| General Intelligence & Reasoning | 30 | Q51–80 |
| General Awareness & Current Affairs | 20 | Q81–100 |

The sections come in the order of the real papers (Ashish, 22 Dec 2026).

Figures: the real papers have about one chart a paper (the data interpretation question) and no figure reasoning. Do not add mirror images, paper folding, embedded figures, Venn diagrams or dice: they did not come.

## 2. Chapters

`PLAN.md` gives the exact chapter counts of every mock and every sectional test (`python3 kit/plan.py show m001`). A mock may differ from its row by one question in a chapter; a chapter outside these tables may not be used.
`REGISTER.md` lists, chapter by chapter, the question types the real papers used. Write only those types.

### Mathematics (Q26–50)

| Chapter | Average a paper | Real papers had | Asked as |
|---|---|---|---|
| `quant.mensuration` | 2.16 | 1–4 |  |
| `quant.percentage` | 2.04 | 1–3 |  |
| `quant.compound-interest` | 1.87 | 1–3 |  |
| `quant.time-speed-distance` | 1.83 | 1–3 |  |
| `quant.statistics` | 1.73 | 1–2 | mean, median, mode, missing frequency |
| `quant.trigonometry` | 1.61 | 0–2 | ratios, identities, values |
| `quant.ratio-proportion` | 1.46 | 0–3 |  |
| `quant.profit-loss` | 1.03 | 0–2 |  |
| `quant.discount` | 1.03 | 1–2 |  |
| `quant.simple-interest` | 1.01 | 0–2 |  |
| `quant.data-interpretation` | 0.98 | 0–1 | one bar graph, pie chart or table |
| `quant.average` | 0.89 | 0–2 |  |
| `quant.geometry` | 0.84 | 0–2 |  |
| `quant.simplification` | 0.82 | 0–4 |  |
| `quant.divisibility` | 0.72 | 0–3 | divisibility rules, missing digit |
| `quant.time-work` | 0.62 | 0–2 |  |
| `quant.lcm-hcf` | 0.58 | 0–2 |  |
| `quant.ages` | 0.58 | 0–2 |  |
| `quant.pipe-cistern` | 0.53 | 0–1 |  |
| `quant.algebraic-formula` | 0.50 | 0–2 | identities, x + 1/x |
| `quant.mixture-alligation` | 0.48 | 0–2 |  |
| `quant.height-distance` | 0.41 | 0–2 |  |
| `quant.partnership` | 0.41 | 0–2 |  |
| `quant.other` | 0.26 | 0–2 | laws of indices |
| `quant.algebra` | 0.22 | 0–1 |  |
| `quant.boat-stream` | 0.19 | 0–1 |  |
| `quant.number-system` | 0.19 | 0–2 |  |

Left out (seen in fewer than 1 paper in 8): `quant.coordinate-geometry`, `quant.decimal-fraction`, `quant.race`, `quant.square-cube-root`.

### General Intelligence & Reasoning (Q51–80)

| Chapter | Average a paper | Real papers had | Asked as |
|---|---|---|---|
| `reason.word-formation` | 3.79 | 2–6 | letter-shift rules on a word, position checks in a letter series |
| `reason.series` | 3.76 | 2–5 | letter series, letter-number series |
| `reason.mathematical-operations` | 3.14 | 1–5 | interchange signs or numbers, digit operations on numbers |
| `reason.analogy-letter` | 2.55 | 1–3 | letter-cluster analogy |
| `reason.puzzle` | 2.31 | 1–3 | floors, boxes, days of the week |
| `reason.seating-arrangement` | 2.12 | 2–3 | circle facing the centre, row |
| `reason.blood-relation` | 2.00 | 2–2 |  |
| `reason.classification-letter` | 2.00 | 2–2 | odd letter-cluster |
| `reason.coding-decoding` | 1.48 | 0–6 |  |
| `reason.ranking-arrangement` | 1.26 | 0–4 |  |
| `reason.analogy-number` | 1.10 | 0–2 |  |
| `reason.direction-distance` | 1.02 | 0–3 |  |
| `reason.syllogism` | 0.95 | 0–3 |  |
| `reason.analogy-number-set` | 0.90 | 0–2 | number sets (a, b, c) |
| `reason.missing-number` | 0.79 | 0–1 | number series |
| `reason.other` | 0.43 | 0–4 | data sufficiency, digit arrangement |
| `reason.analogy-mixed` | 0.40 | 0–2 |  |

### General Science (Q1–25)

| Chapter | Average a paper | Real papers had | Asked as |
|---|---|---|---|
| `ga.physics` | 9.12 | 8–10 |  |
| `ga.chemistry` | 8.05 | 7–9 |  |
| `ga.biology` | 7.52 | 6–9 |  |
| `ga.geography-world` | 0.31 | 0–2 | earth and atmosphere: water cycle, winds, pressure belts |

**Physics units (Class 9–10 NCERT), about per paper:** Light: reflection, refraction, lenses, mirrors, eye 2.3; Motion: speed, velocity, acceleration, graphs 2.2; Electricity: current, resistance, Ohm, power, circuits 1.9; Work, energy and power 0.8; Force and laws of motion, momentum 0.7; Sound 0.6; Other: simple machines, units, heat, sources of energy 0.4; Magnetic effects of current 0.2; Gravitation, pressure, buoyancy, density 0.1.

**Chemistry units (Class 9–10 NCERT), about per paper:** Carbon and its compounds 2.1; Acids, bases and salts, pH 1.3; Atoms, molecules, mole concept 1.2; Metals and non-metals, metallurgy, corrosion 1.0; Structure of the atom 0.9; Chemical reactions and equations 0.8; Matter: states, mixtures, solutions, separation 0.5; Other: uses of chemicals, symbols, everyday chemistry 0.1; Periodic classification 0.1.

**Biology units (Class 9–10 NCERT), about per paper:** Life processes: nutrition, respiration, circulation, excretion 2.2; Environment, ecosystem, natural resources 1.1; Cell and tissues 1.1; Reproduction 0.7; Heredity and evolution 0.7; Other: plant physiology, human body facts, biodiversity 0.6; Control and coordination: nervous system, hormones 0.6; Diversity of living organisms, classification 0.5; Health, diseases, vitamins 0.1.

### General Awareness & Current Affairs (Q81–100)

| Chapter | Average a paper | Real papers had | Asked as |
|---|---|---|---|
| `ga.current-affairs` | 8.60 | 3–13 |  |
| `ga.static-sports` | 3.21 | 1–4 | mostly winners and venues of the last 12 months |
| `ga.static-awards` | 1.67 | 0–5 | mostly awards of the last 12 months |
| `ga.static-schemes` | 1.59 | 0–4 | new and running government schemes |
| `ga.economics` | 1.52 | 0–4 |  |
| `ga.polity` | 1.30 | 0–3 |  |
| `ga.static-days-events` | 0.68 | 0–2 |  |
| `ga.static-organizations` | 0.60 | 0–2 |  |
| `ga.static-books-authors` | 0.58 | 0–2 |  |
| `ga.geography-india` | 0.24 | 0–1 |  |

Left out (seen in fewer than 1 paper in 8): `ga.biology`, `ga.computer`, `ga.geography-world`, `ga.static-misc`.

General Science is NCERT Class 9–10: about 22 of 25 are direct one-line questions, 1–2 are statement-based, 1 asks NOT / incorrect, about 2 Physics questions are small numericals (v = u + at, Ohm's law, power, mirror formula).
General Awareness is almost all one-line and recent: about 9 current affairs, 3 sports, and the awards, schemes and economy questions are also mostly from the last year.

## 3. Level

Real shifts: easy 57–86 of 100, on average 73 easy / 25 moderate / 2 hard.

| Band | Mocks | Easy | Moderate | Hard | Feel |
|---|---|---|---|---|---|
| A1 | 1–10 | 78 | 21 | 1 | the easier real shifts |
| A2 | 11–20 | 73 | 25 | 2 | the average real shift |
| A3 | 21–30 | 66 | 31 | 3 | the hardest real shifts (14 Aug 2026) |
| B1 | 31–50 | 60 | 35 | 5 | one notch above the exam |
| B2 | 51–75 | 55 | 38 | 7 | one notch above, rising |
| C | 76–100 | 48 | 42 | 10 | topper level |

The split by subject is in `PLAN.md` and is checked exactly. Inside a band the level rises gently from its first mock to its last.

How bands B and C get harder (chapters and counts never change):
- Maths: one more step, awkward numbers, two ideas joined (percentage inside profit, ratio inside mixture), DI needing two steps. Never beyond Class 10.
- Reasoning: longer puzzles and seating with one more condition, two-rule letter shifts and series, closer options.
- Science: statement-based and assertion-reason forms, numericals with a unit change, less-asked lines of the same NCERT chapters. Never Class 11–12.
- General Awareness: statement-based questions, two facts in one question (who + where), closer options.

## 4. Current affairs

- Every `ga.current-affairs` question carries the month of its event (`CA: YYYY-MM`). Other General Awareness questions about a recent event carry it too.
- Events come from the 10 months before the mock is built, at least 60% from the latest 6 months; nothing older than 12 months. Every fact is checked by web search on the day it is written.
- `LOG.md` records the months used by each mock. When the exam date is known, mocks whose current affairs have gone stale are refreshed from that list.

## 5. Other rules

- Strict dedup: no question repeated in any mock, any sectional test, the real papers or another exam (`kit/dedup.py`).
- Every maths and reasoning answer is solved again in code, separately from the solution text.
- Solutions: maths and reasoning in steps (3 for an easy question, 4 or more otherwise) + a real short trick; science and general awareness 3 points + 2 exam facts + a memory trick. A figure in the solution of every mensuration, geometry, height-distance, direction and seating question.
- Every question is tagged with its chapter, easy / moderate / hard and a concept line.
- Answers A–D are spread evenly inside each subject; never the same letter four times running.
- Testbook: compared on 22 Dec 2026. Ashish's decision: take only three things (`TESTBOOK-NOTES.md`) and nothing else; in everything else the mocks follow the real papers and this plan. (1) Two-step maths questions in the harder bands. (2) More NOT / incorrect and statement questions in Science in Mocks 31–100. (3) Current affairs up to the latest month, and one event gets only one question in a mock.

## 6. Sectional mocks (25 per subject, 100 in all)

Separate tests with their own questions — never a full mock cut into sections. Built as 25 sets: set NN = Test NN of Mathematics, Reasoning, General Science and General Awareness.

| Subject | Tests | Questions | Time | Chapter mix |
|---|---|---|---|---|
| Mathematics | 25 | 25 | 23 min | the full mock's Maths section |
| Reasoning | 25 | 25 | 23 min | the Reasoning section scaled from 30 to 25 |
| General Science | 25 | 25 | 23 min | the Science section |
| General Awareness | 25 | 25 | 23 min | the General Awareness section scaled from 20 to 25 |

Marking +1 / −1/3. Test 1 of every subject is free.

| Level | Tests | Maths | Reasoning | Science | General Awareness |
|---|---|---|---|---|---|
| A — real-paper level | 1–8 | 17/7/1 | 20/5/0 | 22/3/0 | 12/12/1 |
| B — one notch above | 9–18 | 13/10/2 | 16/8/1 | 19/6/0 | 10/12/3 |
| C — topper level | 19–25 | 10/12/3 | 13/9/3 | 16/7/2 | 8/13/4 |

(easy / moderate / hard of 25.) Volume: 10,000 questions in the full mocks + 10,000 in the sectional tests.
