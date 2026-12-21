# RRB Station Master Topper mocks (101–125) — build log

Numbers only. Never write question text here: this repo is public.

| Mock | Level (E/M/H) | Built | Dedup | CSVs + checks | Uploaded |
|---|---|---|---|---|---|

**Next: Mock 101** (= Topper Level Mock 1). Before it is written: make the private page "SM Topper mock store" and pull the live mocks and PYQs into `kit/index/sm-live.jsonl` (README, "The live mocks"). No Testbook comparison.

## 2026-12-21 – blueprint + kit
- Ashish: 25 Topper level mocks, Mock 101–125 (first said 30), inside the Rs 49 pass, shown as live by 31 Dec 2026; a new kit in the repo.
- Rules agreed on 10 Dec 2026 are in `BLUEPRINT.md`: 8–10% easy, 35–40% hard; Logical Reasoning and Mental Reasoning limited to the notification's topics; solution figures on every mensuration, geometry and chart question.
- Kit made: build_mock.py, checks.py, dedup.py, store.py, figdocx.py, figlib.py, valid_chapters.txt. Tested on a dummy 100-question paper: 4 CSVs + docx built, checks passed, a planted repeat was caught.
- Not checked yet, because Firestore cannot be read from this workspace: how the live mocks write passages and set figures, and their chapter names. The Mock 101 chat checks both before the first upload.
- Ashish: the level is constant across the 25 and above all 100 live mocks; full mock only, no sectional cards. Set at easy 9 / moderate 52 / hard 39 in every mock (by part 3-15-12, 2-16-12, 2-11-7, 2-10-8).
- Set by the kit, not yet confirmed by Ashish: the DI layout (five figure sets of 5, a caselet of 3, data sufficiency 2); the split of Maths 22 and Science 8 by topic.
- Ashish (21 Dec 2026): PYQs only, push the kit, do the site changes.
- Site changes made the same day: 25 Topper Level cards on `rrb-station-master-mock-test.html` (stored 101–125, shown as Topper Level Mock 1–25, Premium, "Live on 31 Dec"), `mockLevels` for rrb-sm in `flutter_app/catalog.json` (Topper tab on the website and in the app, full mocks only, no free Topper mock), counts 100 → 125 on the Station Master pages, home page and pass popups, Topper title in the uploader and the player's lock screen, sitemap dates. The four section pages keep Mocks 1–100.
- First planned as (kept for the record): mock page to 125 mocks with a Topper level block for 101–125 "live by 31 Dec 2026" (the four section pages stay at 100), hub / exam info / FAQ counts, app catalog "125 mocks" with section tests kept to Mocks 1–100, sitemap dates.
- Ashish (21 Dec 2026, later): Topper Level Mock 1 (stored 101) is free — set in the catalog (`topFree` 1), the mock page, the player and the uploader.
