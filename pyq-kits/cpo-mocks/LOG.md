# SSC CPO mocks – build log

Numbers only, never question text (public repo). Update after every mock and set.

## Full mocks

| Mock | Level (E/M/H) | Built | Dedup | CSVs + checks | Current affairs months | Uploaded |
|---|---|---|---|---|---|---|
| 1 | 55 / 35 / 10 | 25 Dec 2026 | clean (12 look-alike pairs read and kept) | done, none failed | Oct – Dec 2026 | not yet |
| 2 | 55 / 35 / 10 | 25 Dec 2026 | clean (20 look-alike pairs read and kept) | done, none failed | Sep – Dec 2026 | not yet |
| 3 | 55 / 35 / 10 | 25 Dec 2026 | clean in 6 of 6 runs (17 look-alike pairs read and kept) | done, none failed | Feb – Dec 2026 | not yet |
| 4 | 55 / 35 / 10 | 25 Dec 2026 | clean in 6 of 6 runs (15 look-alike pairs read and kept) | done, none failed | Nov – Dec 2026 | not yet |
| 5 | 55 / 35 / 10 | 25 Dec 2026 | clean in 6 of 6 runs (13 look-alike pairs read and kept) | done, none failed | Nov – Dec 2026 | not yet |
| 6 | 55 / 35 / 10 | 25 Dec 2026 | clean in 6 of 6 runs (12 look-alike pairs read and kept) | done, none failed | Oct – Dec 2026 | not yet |
| 7 | 55 / 35 / 10 | 25 Dec 2026 | clean in 6 of 6 runs (13 look-alike pairs read and kept) | done, none failed | Oct – Dec 2026 | not yet |

## Sectional sets

| Set | Level (E/M/H) | Built | Dedup | CSVs + checks | Current affairs months | Uploaded |
|---|---|---|---|---|---|---|
| 1 | 55 / 35 / 10 | 25 Dec 2026 | clean (19 look-alike pairs read and kept) | done, none failed | Sep – Dec 2026 | not yet |
| 2 | 55 / 35 / 10 | 25 Dec 2026 | clean in 6 of 6 runs (15 look-alike pairs read and kept) | done, none failed | Oct – Dec 2026 | not yet |
| 3 | 55 / 35 / 10 | 25 Dec 2026 | clean in 6 of 6 runs (10 look-alike pairs read and kept) | done, none failed | May – Dec 2026 | not yet |
| 4 | 55 / 35 / 10 | 25 Dec 2026 | clean in 6 of 6 runs (2 look-alike pairs read and kept) | done, none failed | Sep – Dec 2026 | not yet |
| 5 | 55 / 35 / 10 | 25 Dec 2026 | clean in 6 of 6 runs (6 look-alike pairs read and kept) | done, none failed | Oct – Dec 2026 | not yet |

## Notes for the next chat

- 25 Dec 2026: kit made. Tried with the real paper of 25 Nov Shift 3 as test data: the build, the checks and the repeat check work, and the real uploader page read the full mock and the four sectional tests with 0 errors (Firebase switched off). A real upload has not been done yet, so the first one goes up with "dry run" ticked.
- 25 Dec 2026, Mock 1: 22 questions with figures (10 in the question, 12 solution only). The uploader page read the files with 0 errors and 1 harmless warning: solution-only figures are "not marked as figure questions" in the CSV. The first repeat check stopped 21 of 100 questions, mostly discount, mensuration and coding sums with numbers already used, so try new sums with `kit/dedup.py find` and `word` before writing them.
- 25 Dec 2026, Sectional Set 1 (Test 1 of the four sections): 21 questions with figures (Reasoning 7, Quant 14, of which 12 have a solution figure only); General Awareness and English have no docx. The uploader page read all four tests with 0 errors and the same harmless warning as Mock 1. Checked against Mock 1 too. The repeat check does not catch every repeat of a fact or a word pair between CPO papers written on the same day (it passed one biology fact and one word analogy that Mock 1 already had), so also read the question lines of the newest `mNN.json` / `sNN.json` in the store before the last check.
- 25 Dec 2026, Mock 2: 21 questions with figures (Reasoning 8, Quant 13, of which 11 have a solution figure only). Checked against Mock 1 and Sectional Set 1; four questions that the repeat check had passed were rewritten after reading the question lines of Set 1.
- 25 Dec 2026, Sectional Set 2 (Test 2 of the four sections): 19 questions with figures (Reasoning 8, Quant 11, of which 10 have a solution figure only); General Awareness and English have no docx. Checked against Mocks 1–2 and Set 1. The uploader page was not opened this time.
- What saved time in Set 2: almost every Article of the Constitution, every common Quant sum with round numbers and most six-letter code words are already used. Count them first (`kit/dedup.py word`), take the zero ones, and give Quant sums unusual numbers. Current affairs up to 18 Dec 2026 are nearly all used by the Group D and NTPC mocks: look for smaller events.
- In `sol_*.txt` a body line that begins with the letter T, S or F and a space ("T = 20") is read as a tag: begin it with another word.
- **Run the repeat check several times.** Part B (`crosscheck.py`) does not give the same result every time: one real repeat (a spelling word) came up in only some runs. Before `add`, run `for i in 1 2 3 4 5 6; do PYTHONHASHSEED=$i python3 kit/dedup.py check mNN | tail -1; done` and go on only when all runs say DEDUP CLEAN.
- `checks.py` counts a General Awareness question as a NOT or pairs question when its English text has the word "not" or "match" anywhere (also "a tennis match"), so word the direct ones without them.
- 25 Dec 2026, Mock 3: 18 questions with figures (Reasoning 7, Quant 11 with a solution figure only). Checked against Mocks 1–2 and Sectional Sets 1–2. Set 2 was added to the store while this mock was being written: eight questions of the same kind as its questions were rewritten although the repeat check had passed them. So fetch `mocks.jsonl` again just before `add`, and read the question lines of any new paper. The uploader page was not opened this time.
- A table in `src_c.txt` needs a space on both sides of every `||`, also after the last row (`| a | b | || | c | d | ||text`); with `||||` the build moves the pipes of the rows.
- 25 Dec 2026, Sectional Set 3 (Test 3 of the four sections): 19 questions with figures (Reasoning 7, Quant 12, of which 10 have a solution figure only); General Awareness and English have no docx. Checked against Mocks 1–3 and Sets 1–2. The uploader page was not opened this time.
- What cost time in Set 3: common picks of names, words and sums collide exactly, even whole number sets. Before writing, count 50 to 100 candidate words in one go, take those with 0 hits, and look for side and number sets that no question has. `live_bank_added.txt` changed again before the last step (a paper of another exam came in), and two questions of the set had to be rewritten: always fetch it fresh, then run `check` once more before `add`.
- A body line that begins with a sector or point name ("S = 28%") is also read as a tag: write "Sector S = ...". A code line that begins "T + 2" needs a word before it.
- 25 Dec 2026, Mock 4: 20 questions with figures (Reasoning 8, Quant 12, of which 10 have a solution figure only). Checked against Mocks 1–3 and Sectional Sets 1–3. Set 3 came into the store just before this mock was added: five questions that met its questions or numbers were rewritten and the check was run again. So look at the version of both stores right before publishing, not only before `add`. The uploader page was not opened this time.
- Coding questions: count each code word in all earlier papers first (whole word, capital letters); nearly every common five-letter word is used. State constitution facts one Article at a time are nearly all used by the UPSI mocks: take a case or a second clause of the Article.
- 25 Dec 2026, Sectional Set 4 (Test 4 of the four sections): 20 questions with figures (Reasoning 8, Quant 12, of which 11 have a solution figure only); General Awareness and English have no docx. Checked against Mocks 1–4 and Sets 1–3. Mock 4 came into the store just before this set was added: one idiom was the same and one mensuration sum was of the same kind, so both were rewritten. The uploader page was not opened this time.
- Easy geometry and trigonometry one-liners (regular polygon angles, chord and centre distance, ratios from a known triplet) are nearly used up: join two small facts in one question instead, and count the triplet first.
- 25 Dec 2026, Mock 5: 18 questions with figures (Reasoning 7, Quant 11, of which 10 have a solution figure only). Checked against Mocks 1–4 and Sectional Sets 1–4. Set 4 came into the store while this mock was being checked: one sports fact, one idiom, one cone sum, one line-distance sum and one code word were the same or of the same kind, so all five were rewritten. The uploader page was not opened this time.
- Two chats that write on the same day pick the same newest news item. Take a rule of a rare sport or a rule of the House for the static places, and keep the news of the last two days only when the word count is zero in the freshest `mocks.jsonl` and `live_bank_added.txt`.
- 25 Dec 2026, Mock 6: 20 questions with figures (Reasoning 8, Quant 12, of which 10 have a solution figure only). Checked against Mocks 1–5 and Sectional Sets 1–4. The repeat check stopped three questions (two code words, one letter-number series), and a paper of another exam that came into the bank before the last step had a solid sum of the same kind, so four questions were rewritten. The uploader page was not opened this time.
- `publish_files` does not take files from `/tmp`: keep the updated `manifest.json` in a folder under `/home/claude` (outside the repo).
- 25 Dec 2026, Sectional Set 5 (Test 5 of the four sections): 19 questions with figures (Reasoning 7, Quant 12, of which 9 have a solution figure only); General Awareness and English have no docx. Checked against Mocks 1–6 and Sets 1–4. Mock 6 came into the store just before this set was added. The repeat check passed all of it, but reading the question lines showed five questions of the same fact, word or sum (two General Awareness facts, one Article, one synonym, one solid sum), so all five were rewritten. One idiom that a live CGL mock already had was changed too. The uploader page was not opened this time.
- The repeat check says DEDUP CLEAN even when two CPO papers ask the same General Awareness fact or the same synonym in other words. The reading of the newest paper's question lines (`@rN` at the end of `live_bank_added.txt`) is the step that finds them: never leave it out.
- 25 Dec 2026, Mock 7: 18 questions with figures (Reasoning 7, Quant 11, of which 10 have a solution figure only). Checked against Mocks 1–6 and Sectional Sets 1–5. The repeat check stopped two questions (one code word, one irrigation fact) and three more were changed after reading its look-alike pairs. Set 5 came into the store while this mock was being built: seven questions met its questions (one biology fact, one economics idea, one figure series rule, two Quant sums, two English grammar points) although the repeat check had not seen them, so all seven were rewritten. The uploader page was not opened this time.
- A fact with a word count of zero is what every chat of the same day picks. When a new set comes into the store, read its question lines one by one, also for the zero-count facts.
- Next: Mock 8, Sectional Set 6.
