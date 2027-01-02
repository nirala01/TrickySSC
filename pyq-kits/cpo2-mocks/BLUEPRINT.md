# SSC CPO 2027 Paper II mock series – blueprint (30 full mocks + 30 tests for each section)

Sources: the SSC CPO 2026 notification (pattern and syllabus), the two latest real Paper II papers (`PYP-NOTES.md`), the 12 real papers of SSC CPO 2026 Paper I (`../cpo2026`), and one comparison with Testbook (`TESTBOOK-NOTES.md`).

**No Paper II has been held on the new pattern yet** (27 Dec 2026). Until 2025 it was 200 questions of English only. So:
- **English** (100 questions) follows the real Paper II papers.
- **Reasoning, General Awareness and Quant** follow the CPO 2026 Paper I papers, one step harder: the notification gives both papers one syllabus and says that Paper II is more difficult.
- When SSC holds the first new Paper II, compare it with this file before writing another mock, and tell Ashish what differs.

## 1. Paper frame

160 questions, 320 marks, +2 / −0.50, 120 minutes, four parts with their own clocks.

| Section | Letter | Numbers | Marks | Minutes | Language |
|---|---|---|---|---|---|
| General Intelligence & Reasoning | R | Q1–20 | 40 | 20 | English and Hindi |
| General Knowledge & General Awareness | G | Q21–40 | 40 | 20 | English and Hindi |
| Quantitative Aptitude | M | Q41–60 | 40 | 20 | English and Hindi |
| English Comprehension | E | Q61–160 | 200 | 60 | English only |

## 2. Levels

Easy / moderate / hard, checked exactly. Each level is one step above the same level of the Paper I mocks.

| Level | Full mocks | Tests of each section | Whole paper | Reasoning | GA | Quant | English |
|---|---|---|---|---|---|---|---|
| Real Paper I 2026 | | | 58 / 34 / 8 % | | | | |
| **Selection level** | 1–20 | 1–20 | 41 / 42 / 17 % | 8/9/3 | 7/9/4 | 8/8/4 | 42/42/16 |
| **Topper level** | 21–30 | 21–30 | 26 / 48 / 26 % | 5/10/5 | 4/10/6 | 5/9/6 | 28/48/24 |

How it gets harder (chapters and counts never change):
- Reasoning: two rules in one series or code, one condition more in a decision question, close choices in judgement questions. A question must still be possible in one minute; at most 3 may need two.
- General Awareness: 4–7 statement, assertion-reason, pairs or NOT questions of 20 (Topper 7–10); economics and law applied to a small case.
- Quant: two ideas in one figure, charts that need two readings. Never beyond Class 10 and the types in the Paper I register.
- English: inference, tone and central idea in the comprehension; subjunctive, inversion and conditionals in the grammar; less common words. English has only 36 seconds a question, so long passages are balanced by short questions.

## 3. Chapters

`PLAN.md` has the counts of every paper (`python3 kit/plan.py show p01`). A mock may differ from its row by one question in a chapter (two where the plan has 6 or more; passages not at all).
Question types of Reasoning, General Awareness and Quant: `../cpo-mocks/REGISTER.md`. Types of English: `PYP-NOTES.md`. Write only those types.

### Reasoning (Q1–20)

| Chapter | Average a mock | Least–most | Asked as |
|---|---|---|---|
| `reason.statement-conclusion` | 2.4 | 1–4 | judgement, decision making, course of action, assumption, inference |
| `reason.other` | 2.0 | 0–4 | emotional intelligence, short arithmetic reasoning, matching |
| `reason.series` | 1.9 | 0–4 |  |
| `reason.coding-decoding` | 1.1 | 0–2 |  |
| `reason.mathematical-operations` | 1.0 | 0–2 |  |
| `reason.figure-series` | 0.9 | 0–3 |  |
| `reason.venn-diagram` | 0.9 | 0–2 |  |
| `reason.figure-analogy` | 0.7 | 0–2 |  |
| `reason.syllogism` | 0.7 | 0–2 |  |
| `reason.missing-number` | 0.7 | 0–2 |  |
| `reason.paper-folding` | 0.6 | 0–2 |  |
| `reason.analogy-word` | 0.6 | 0–2 |  |
| `reason.classification-number-pair` | 0.6 | 0–2 |  |
| `reason.blood-relation` | 0.5 | 0–1 |  |
| `reason.counting-figures` | 0.5 | 0–2 |  |
| `reason.analogy-letter` | 0.5 | 0–1 |  |
| `reason.classification-word` | 0.5 | 0–2 |  |
| `reason.dice` | 0.5 | 0–2 |  |
| `reason.figure-classification` | 0.5 | 0–1 |  |
| `reason.embedded-figure` | 0.5 | 0–1 |  |
| `reason.mirror-image` | 0.5 | 0–1 |  |
| `reason.figure-completion` | 0.4 | 0–1 |  |
| `reason.word-formation` | 0.3 | 0–2 |  |
| `reason.analogy-mixed` | 0.3 | 0–1 |  |
| `reason.ranking-arrangement` | 0.3 | 0–2 |  |
| `reason.analogy-number` | 0.3 | 0–2 |  |

### General Awareness (Q21–40)

| Chapter | Average a mock | Least–most | Asked as |
|---|---|---|---|
| `ga.current-affairs` | 3.1 | 0–7 | reports, defence, space, appointments, schemes |
| `ga.polity` | 2.5 | 0–4 | Constitution + BNS / BNSS |
| `ga.economics` | 2.3 | 0–5 |  |
| `ga.art-culture` | 2.1 | 0–4 |  |
| `ga.static-sports` | 2.1 | 1–3 | mostly of the last 12 months |
| `ga.geography-india` | 1.9 | 0–3 |  |
| `ga.biology` | 0.9 | 0–2 |  |
| `ga.geography-world` | 0.7 | 0–2 |  |
| `ga.history-modern` | 0.7 | 0–2 |  |
| `ga.history-ancient` | 0.6 | 0–2 |  |
| `ga.physics` | 0.5 | 0–2 |  |
| `ga.history-medieval` | 0.5 | 0–2 |  |
| `ga.static-awards` | 0.5 | 0–2 |  |
| `ga.static-schemes` | 0.5 | 0–2 |  |
| `ga.static-misc` | 0.4 | 0–2 |  |
| `ga.static-books-authors` | 0.3 | 0–2 |  |
| `ga.static-organizations` | 0.3 | 0–1 |  |

### Quant (Q41–60)

| Chapter | Average a mock | Least–most | Asked as |
|---|---|---|---|
| `quant.mensuration` | 4.3 | 1–8 |  |
| `quant.geometry` | 3.4 | 2–7 |  |
| `quant.trigonometry` | 1.4 | 0–4 |  |
| `quant.data-interpretation` | 1.3 | 0–4 |  |
| `quant.coordinate-geometry` | 0.9 | 0–3 |  |
| `quant.partnership` | 0.7 | 0–1 |  |
| `quant.time-work` | 0.7 | 0–1 |  |
| `quant.discount` | 0.6 | 0–2 |  |
| `quant.profit-loss` | 0.6 | 0–2 |  |
| `quant.algebraic-formula` | 0.6 | 0–2 |  |
| `quant.decimal-fraction` | 0.5 | 0–2 |  |
| `quant.compound-interest` | 0.5 | 0–2 |  |
| `quant.time-speed-distance` | 0.5 | 0–1 |  |
| `quant.height-distance` | 0.5 | 0–2 |  |
| `quant.mixture-alligation` | 0.5 | 0–1 |  |
| `quant.number-system` | 0.5 | 0–2 |  |
| `quant.simplification` | 0.4 | 0–2 |  |
| `quant.ratio-proportion` | 0.3 | 0–1 |  |
| `quant.statistics` | 0.3 | 0–2 |  |
| `quant.percentage` | 0.3 | 0–2 |  |
| `quant.average` | 0.3 | 0–1 |  |
| `quant.divisibility` | 0.3 | 0–2 |  |
| `quant.square-cube-root` | 0.2 | 0–1 |  |
| `quant.algebra` | 0.2 | 0–2 |  |
| `quant.simple-interest` | 0.2 | 0–1 |  |
| `quant.pipe-cistern` | 0.1 | 0–1 |  |

### English (Q61–160)

Average of the two real papers, halved from 200 to 100 questions. The latest paper counts three times as much as the older one, because the new agency set it.

| Chapter | Average a mock | Least–most | Asked as |
|---|---|---|---|
| `eng.reading-comprehension` | 20.0 | 10–25 | 4 or 5 passages of 5 questions |
| `eng.para-jumbles` | 10.8 | 8–12 | about 5 with parts of one sentence, about 6 with sentences of a paragraph |
| `eng.narration` | 9.1 | 7–14 | both directions; questions, let, may, requests, negatives |
| `eng.cloze-test` | 8.8 | 5–15 | 1 or 2 passages of 5 blanks |
| `eng.active-passive` | 8.4 | 7–13 | both directions; modals, going to, have to, two objects, questions, "is said to have" |
| `eng.spelling` | 7.9 | 1–10 | right or wrong spelling; common words and technical ones |
| `eng.sentence-improvement` | 6.1 | 4–11 | underlined part; "No improvement required" as a choice in about half |
| `eng.fill-blanks` | 6.0 | 4–7 | grammar, prepositions, collocation, the right word by meaning |
| `eng.idioms-phrases` | 5.0 | 5–5 | meaning, or the idiom that fits |
| `eng.error-spotting` | 4.8 | 3–10 | four parts, or three parts and "No error" |
| `eng.synonyms` | 4.5 | 3–5 | hard words, some in a sentence |
| `eng.one-word` | 3.9 | 3–4 |  |
| `eng.antonyms` | 2.6 | 1–3 | hard words |
| `eng.homonyms` | 2.2 | 0–3 | the right word of a pair that sounds alike |

Passages by turns: 20 comprehension + 10 cloze, 25 + 5, 20 + 10, 20 + 5.

### Checked by `checks.py`

- 6 drawings in Reasoning (5 to 7 allowed), at least 2 judgement or emotional-intelligence questions. The right choice is lawful, calm, safe and polite; only one choice may be defensible.
- One BNS or BNSS question in two mocks of every three. Check the section on the official text (indiacode.nic.in, mha.gov.in), never from memory.
- Mensuration, geometry, trigonometry and coordinate geometry stay half of Quant.
- From Full Mock 28 and Sectional Set 19 on: 2 drawings in Quant (3 at most). One is a chart, histogram or frequency polygon; one is a geometry or mensuration question with its figure in the stem ("In the given figure ..."). The 12 papers of CPO 2026 Paper I had 25 drawings in 300 Quant questions (1.7 in 20): 18 charts, 2 of statistics, 5 of geometry (parallel lines, triangle with a point on a side, tangents, concentric circles). The stem must need the drawing: at least one fact (a point, a parallel line, an equal angle) is shown in the figure and not written. The drawing is true to scale, letters clear on a phone, and never gives the answer away.
- Comprehension passages 150–330 words, cloze passages 90–220. Written by us, never copied. In one paper the passages differ in subject: one on current policy or law, one on science or health, one on society or economy, the rest a story, history or biography.
- Answers: 3 to 7 of each letter in Reasoning, GA and Quant, 20 to 30 in English; never the same letter four times running.

## 4. Current affairs

Same rules as Paper I: `CA: YYYY-MM` on every question about a recent event, events from the 10 months before the build, 60% from the latest 6, nothing older than 12, one question for one event, every fact checked by web search that day. `LOG.md` keeps the months. When the Paper II date is known, old mocks are refreshed from that list.

## 5. Other rules

- Strict dedup across all exams, Paper I mocks and tests included. A repeat is rewritten, never explained away.
- Every Reasoning and Quant answer is solved again in code. Every English key is checked against a grammar rule or a dictionary; a jumble must have one possible order only.
- Every question has its chapter, level and concept line, and a full solution with a real short trick.

## 6. Tests of one section (30 for each, 120 in all)

Separate tests with their own questions, never a full mock cut into sections. Built as 30 sets: set NN = Test NN of all four sections. Reasoning, GA, Quant: 20 questions, 40 marks, 20 minutes. English: 100 questions, 200 marks, 60 minutes. +2 / −0.50.

## 7. Release

The site says "Available by 15 March 2027" for all 30 full mocks and 120 tests, and they are part of the SSC CPO pass. Free: full mocks 1 and 2, and Test 1 of each section (Ashish, 27 Dec 2026). Order: full mocks 1–10, sets 1–10, then by turns.
