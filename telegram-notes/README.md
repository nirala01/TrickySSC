# Telegram daily Tricky Notes (TSSC-TGNOTES-V1)

One chapter a day on t.me/trickyssc: English + Hindi PDF at **6:00 PM IST**, and 3 quiz polls on that chapter at **8:30 AM IST** the next day.
At 6 PM the same run first puts the chapter live on the website: `<slug>-notes.html` + `-hi.html`, marked live on `ssc-cgl-study-notes.html` (Computer section added on its first day) and added to `sitemap.xml`. Quant chapters that already had notes pages are replaced by the Tricky Notes version on their day. Missed days are caught up on the next run.
Posted by `.github/workflows/telegram-notes.yml` (uses the `TELEGRAM_BOT_TOKEN` / `TELEGRAM_CHAT_ID` secrets).

- Runs start hours early and wait for the posting time, because GitHub starts scheduled runs late. `posted.json` = what went out (written by the workflow); a late run sends the missed chapter, never a repeat.
- `schedule.json` — date → chapter, with caption tricks, links and quiz. A day with no entry posts nothing.
- `pdf/` — `<slug>-en.pdf` and `<slug>-hi.pdf`.
- `src/chapters/cNN_*.py` — chapter content (EN + HI HTML, caption, quiz). `src/lib.py` — template and diagrams.
- `publish.py` + `src/webpages.py` — website pages, hub and sitemap (pure Python, runs in Actions).
- `src/build.py` — renders the PDFs with headless Chrome (needs Noto Sans + Noto Sans Devanagari) and refreshes `schedule.json` metadata.

Subject rotation: Mon Quant · Tue Reasoning · Wed English · Thu GK · Fri Quant · Sat Reasoning · Sun Computer/GK.

| Batch | Dates | Chapters |
|---|---|---|
| 1 | 15–28 Dec 2026 | Seating Arrangement, Spotting Errors, Polity (Constitution), Percentage, Blood Relation, Computer Fundamentals, Profit & Loss, Direction & Distance, Active–Passive Voice, Physics (units/laws), Time & Work, Coding-Decoding, Networking & Internet, Ratio & Proportion |
| English | Wed and Fri, 6 Jan – 10 Feb 2027 | Sentence Improvement, Fill in the Blanks, Synonyms, Antonyms, Idioms & Phrases, One Word Substitution, Spelling Correction, Direct & Indirect Speech, Cloze Test, Reading Comprehension, Para Jumbles |

## UP Police notes (TSSC-UPNOTES-TG-V1)

`up/` - one UP Police SI / Constable chapter a day in the morning (`.github/workflows/telegram-up-notes.yml`), Hindi PDF, plus English for law chapters.
`up/queue.json` = order, caption facts, page and PDFs · `up/pdf/` = the PDFs · `up/posted.json` = what went out (written by the workflow).
New chapter: put its PDFs in `up/pdf/` and add it at the end of the queue.
Before posting Amendments, Elections and PM/CM, recheck the 129th and 130th Bills; before Panchayats, the UP panchayat case.
