# UP Police SI and Constable notes kit

Full chapters as PDF: SI chapters in English and Hindi, Constable one-line lists and Hindi chapters in Hindi.
Model to copy: `src/president.py` (PDFs in `samples/`). Build: `python3 src/president.py`; the PDFs go to `out/`.
Needs: `pip install playwright`, Chrome or Chromium, and the Noto Sans Devanagari font (`fonts-noto-core`).

## Three layers in every chapter
1. **Asked**: every fact asked in the 27 SI papers, with its shift tag. `core.tag()` stops the build if a tag does not exist.
2. **Likely next** (purple tag, `'*'`): facts next to the asked ones.
3. **Full syllabus** (`''`, shown as a dash): everything else the official syllabus needs.

Also: comparison table, one or two tricks, one trap, 10 practice questions with answers. About 5 to 8 pages.

## Steps for each chapter
1. `python3 src/unseen.py SI "regex"`: list the asked questions. Read the full questions in `pyq-kits/upsi/`.
2. Write the chapter. Check every Act, Article, date, punishment and office holder on an official or good source.
3. `python3 src/unseen.py A "regex"`: score the draft on unseen papers. Add what is missing.
4. `python3 src/unseen.py B "regex"`: final score, once. Write it in the chapter report, with what was missed. Target 80% without current affairs. If set B has fewer than 10 on-topic questions (Fundamental Rights has only 1), do not read SSC CGL questions in step 3: use set A1 there and set A2 for the final score. SSC CGL has no Hindi, so for Hindi chapters keep some Constable papers unread for the final score.
5. Read the build log: each tag's concept and answer must match its row.
6. Look at every page of both PDFs as images: no cut text, no table split with only one row on a page.

The President chapter scored 11 of 20 on set A as a first draft, and 19 of 24 on set B after the fixes (19 of 22 without current affairs). So never skip steps 3 and 4.

## Rules
- Simple English. Hindi in common exam words. Short rows.
- If sources differ, give the standard exam answer and add a short note.
- Never invent a tag, a fact or a score. Say plainly what could not be checked.
- Official syllabus: SI law is BNS and BNSS only (no BSA) plus the special Acts; no police-aptitude topic.
- Do not publish or push anything without Ashish's yes.

## Chapter list
**Constitution (12):** 1 Making, Preamble, sources, schedules; 2 Union, states, citizenship; 3 Fundamental Rights and writs; 4 Directive Principles and Fundamental Duties; 5 President, Vice President and Governor (**done**); 6 Parliament; 7 Prime Minister, Chief Minister, ministers, state legislature; 8 Supreme Court, High Courts, PIL, key judgments; 9 Panchayats and municipalities; 10 Centre-State relations and law-making powers; 11 Elections, constitutional bodies, All India Services; 12 Amendments.

**Then:** special Acts 10; Hindi 14 (5 on literature); one-line GK for Constable 14; UP GK 5; BNS and BNSS 3; human rights, police and PIL 2.

## 21 December 2026: GK, UP GK, Acts, BNS and Police chapters live
- Duet's sheets (Constable GK 15 + Current Affairs, UP GK 5, SI Acts 19–24) copied into `src/` from UP-Notes-All-Sheets.zip; each main file imports its `*_cov*` / `*_old` helpers from `src/`.
- Made here: `lawsheet.py` (shared builder), `si_bns_offences.py`, `si_bnss_procedure.py`, `si_bns_conversion_bsa.py` (BNS 1–3, they replace Duet's combined Act 25 sheet), `si_human_rights.py`, `si_police_pil.py`. Unseen score: SSC CGL 2025 new-law questions 8/10, SSC GD 2026 3 on-topic, 2 covered (the miss was current affairs).
- `web/build_web.py`: `NEW21` list; GK, UP GK and Human Rights/Police are shared pages (`both`) shown under SI and Constable; Acts and BNS are SI. Current Affairs 2026 stays "soon" (Hindi only, not yet updated).
- App: `flutter_app/tool/up_notes_json.py` rerun; new chapters open their web page from the Study Notes list (no in-app copy yet).

## 21 December 2026 (evening): four official sections, Mental Aptitude, maths and reasoning as UP pages
- `web/build_web.py`: `SECS` = the four sections of each exam, each with its groups of chapters. The two notes lists, the two chapter-wise test pages (block `TSSC-UPCH-SECTIONS`) and the app list (`subjects.json`: `sec`, `secEn`, `secHi`) are all made from it.
- Mental Aptitude (14 official topics) in three chapters made here: `src/ma_law_order.py`, `ma_harmony_gender.py`, `ma_police_profession.py` (builder `lawsheet.py`).
- Maths and reasoning: `up-police-<slug>-notes.html` (+ `-hi`), made from the Tricky Notes chapter of the same slug with no practice questions and no SSC-only box. All 18 reasoning chapters are read straight from `telegram-notes/src/chapters`, so a chapter shows here before its Telegram day. The conversion is `tricky()` in `flutter_app/tool/up_notes_json.py` (shared with the app).
- Reasoning chapter numbers in the app never change: `RSN_ORDER` in `up_notes_json.py`; add a new chapter at its end.
- Build: `PYTHONPATH=src python3 web/build_web.py src OUT`, then `python3 flutter_app/tool/up_notes_json.py OUT APPOUT flutter_app/notes`; copy `OUT/up-police-*.html` to the root and `APPOUT` into `flutter_app/notes`.

## 21 December 2026 (night): new look of the two notes lists (TSSC-UPNOTES-V2)
- `up-police-constable-notes.html` and `up-police-si-notes.html` now show three levels: section (solid colour bar), topic (light bar, A, B, C), chapter (numbered cards with Hindi and English buttons), with a chapter search and a sticky section bar. Styles: `web/hub.css` (only these two pages get it).
- Topics are set in `TOPICS` of `web/build_web.py`: chapter numbers inside each group. A new GK, Hindi, maths or reasoning chapter must be added to one topic there, or the build stops.
- The chapter-wise test pages and the app list still use `SECS` as before. Old links such as `#hindi`, `#numerical` and `#gk` still work.
- Current Affairs 2026 opens the yearly current affairs page until its own notes are ready.
