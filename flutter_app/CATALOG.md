# Adding a course to the app without an app update (TSSC-OPENCAT-V1)

The app reads `flutter_app/catalog.json` every time it opens. A course added there appears on its own.
Raise `"v"` by 1 with every change. Give a course that uses `papers`, `group` or `hide` `"minApp": "2.0.162"`,
so older app versions do not show it half-working.

## 1. The course entry (inside `"exams"`)

| key | meaning |
|---|---|
| `k` | short key, unique (`nda`) |
| `id` | exam id: lower-case letters and hyphens only (`nda`). Every mock is saved with `exam` = this id |
| `name`, `sub`, `icon`, `icon3d`, `c1`, `c2` | what the course card shows |
| `pass`, `passName`, `play` | entitlement key, name in My orders, Play product id |
| `mocks`, `free`, `meta` | "60 mocks", number of free mocks, "120 Qs · 150 min" |
| `mockYears` | year tabs, e.g. `[{"y": "2027", "from": 1}]` |
| `pyqPages` | PYQ list pages on trickyssc.com (`[]` = none) |
| `subjects` | subject mocks offered (`[]` = none) |
| `group` | courses with the same group sit behind one card (`"defence"`) |
| `sectNote` | `false` = drop the "not new mocks" note from the exam-wide places (Home band, View details, Plans, checkout); app 2.0.233+. The lists inside follow their own year: `mockLevels` `"sect": "same"` keeps the notes, `"separate"` shows none |
| `hide` | Home cards the course does not have: `pyq`, `chapters`, `chapterPyq`, `subjects`, `ca` |
| `papers` | the course's own papers, see below |

A course whose pattern is one of the built-in ones needs no `papers`:
`timing` = `sections` (one clock per subject) / `sessions` (two halves) / `single` (one clock), with `pos`, `neg`, `unitMin`.
With `sections`, `"fullMin": 60` puts full mocks and previous-year papers on one 60-minute clock with free movement between the section tabs (SSC GD, app builds from 20 Dec 2026); `0` goes back to a clock per section.

## 2. Own papers (`"papers"`) - any pattern

Each paper has its own mock list (a tab on the Mocks screen), marking and clock.

```json
"papers": [
  {"tag": "maths", "name": "Maths", "sub": "Paper I · Mathematics", "qs": 120, "min": 150,
   "pos": 2.5, "neg": 0.83, "free": 2, "timing": "single"},
  {"tag": "gat", "name": "GAT", "sub": "Paper II · General Ability Test", "qs": 150, "min": 150,
   "pos": 4, "neg": 1.33, "free": 2, "timing": "single",
   "parts": [{"name": "English", "match": ["English"]},
             {"name": "General Knowledge", "match": ["General Knowledge", "GK", "Physics", "Chemistry"]}]}
]
```

| key | meaning |
|---|---|
| `tag` | lower-case letters / digits. The mock id is `<exam id>_<tag>_mock<N>_<en or hi>` and the mock's `tier` field is the tag |
| `name`, `sub` | tab name, line under each mock |
| `qs`, `min` | questions and minutes shown on the card; `min` is also the clock |
| `pos`, `neg` | marks for a correct answer, marks cut for a wrong one |
| `free` | free mocks of this paper (left out = the course's `free`) |
| `timing` | `single` = one clock for the paper · `parts` = every part on its own clock, in order, no going back · `sections` = every subject on its own clock of `min` minutes |
| `parts` | optional. Each: `name`, `match` (the questions' subject names) or `from` / `to` (question numbers), and its own `min`, `pos`, `neg` when they differ from the paper's |

### A list beside the built-in one (`"extraPapers"`, app 2.0.204+)

Same shape as `papers`, but the course keeps its own first list (Tier 1 / CBT 1). Used for RRB NTPC **CBT 2**:
mock ids `rrb-ntpc_cbt2_mock<N>_<en or hi>`, `tier` = `cbt2`. The tab shows at once; while it has no mock it shows the
paper's `"soon"` line. `"levels": [{"to": 10, "name": "Exam level"}, ...]` puts a label on mocks 1-10, and so on.
Do NOT move such a course to `papers`: older apps would lose its Tier 1 dashboard.

Year tabs for such a course: `"mockYears": [{"y": "2027", "from": 1}]`, or per paper `{"y": "2028", "maths": 41, "gat": 41}`.

## 3. Group cards (top level `"groups"`)

```json
"groups": {"defence": {"name": "Defence", "sub": "NDA, CDS, AFCAT", "title": "Defence exams"}}
```
A group card appears once two or more live courses share the group.

## 4. Extra Home cards (`"cards"`, app 2.0.210+) - TSSC-CARDS-V1

A new card on a course's Home screen, with no app update. Inside the course entry:

```json
"cards": [
  {"key": "topq", "title": "Top Questions", "sub": "Most asked in the exam", "icon": "star",
   "c1": "F59E0B", "c2": "B45309", "tag": "FREE",
   "details": ["The questions asked again and again.", "Short sets of 25 questions."],
   "list": {"tag": "topq", "name": "Top Questions", "item": "Set", "sub": "25 questions", "qs": 25, "min": 20,
            "pos": 2, "neg": 0.5, "free": 9999, "timing": "single", "soon": "The first sets are on the way."}}
]
```

| key | meaning |
|---|---|
| `title`, `sub` | the two lines on the card |
| `icon` | star, fire, bolt, trophy, repeat, timer, bulb, book, target, chart, check, pencil, calendar, rocket, brain |
| `c1`, `c2` | the card's two colours |
| `tag` | small label: `FREE`, `NEW`, `PREMIUM` (left out = none) |
| `details` | the lines under "View details" |
| `list` | the card's own list of tests, written like a paper (section 2). `item` = what one test is called (`Set`). `free` = how many are free (`9999` = all free; a smaller number = the rest open with the course's pass) |
| `url` | instead of `list`: a page on trickyssc.com the card opens (`https://...`) |
| `open` | instead of `list` (app builds after 2.0.216): one of the app's own screens. `"topq"` = Top Questions (chapter-wise, groups, from trickyssc.com/top-questions/). Give a `url` too: an older app opens that page instead |

### Tabs and notes inside a card (inside `list`)

| key | meaning |
|---|---|
| `tabs` | the list in parts, like the website page: `[{"name": "Quant", "from": 1, "to": 100}, {"name": "Reasoning", "from": 101, "to": 200}]`. `from` / `to` are stored test numbers; every tab shows its own Set 01, 02 ... and its own free ones. A tab may add its own `"qs"` and `"min"` (app builds from 20 Dec 2026, TSSC-TABMIN-V1): `{"name": "GK", "from": 1, "to": 50, "qs": 38, "min": 30}`; an older app uses the list's `min` for every tab |
| `read` | a folder on trickyssc.com with notes, e.g. `"read": "app-cards/toptricks"`. Each item then has **Read here** beside **Attempt test** |

Notes files (plain files in the repo, no app update):

- `app-cards/toptricks/index.json` = `{"items": [{"n": 1, "title": "Percentage shortcuts", "sub": "10 tricks"}]}` - the items that have notes, with their names
- `app-cards/toptricks/1.json` = `{"parts": [{"title": "Trick 1", "html": "<p>...</p>"}]}` - the notes of item 1 (same shape as the current affairs notes)

An item may have notes only, a test only, or both. A locked item (beyond `free`, no pass) has both buttons locked.

Tests of a card list: id `<exam id>_<tag>_mock<N>_<en or hi>`, `exam` = the exam id, `tier` = the tag, `seriesNum` = N.
They are shown as "Top Questions Set 01", use the normal test screen, analysis and solutions, and have their own
group on the dashboard. They never appear on the Mocks screen and are never part of a year's series.

Upload a card's tests only after app 2.0.210 is the minimum version (`minVersion`): an older app does not know the
tag and would count such a test as a Tier 1 mock.

## 4a. Live and coming (`"coming"`, app builds from 26 Dec 2026) - TSSC-COMING-V1

The Home cards (Full Mock Tests, Subject Mocks, Sectional Mocks) show "42 live · 18 coming · Next by 28 Dec",
and each of those lists ends with a box: "18 more mocks coming", the batches with their days, "42 of 60 live".
Live is counted from the uploaded mocks, so nothing is typed after an upload: coming = total - live.

```json
"coming": [
  {"list": "tier1", "total": 100, "next": [{"to": 70, "by": "20 Jan"}, {"to": 85, "by": "31 Jan"}, {"to": 100, "by": "15 Feb"}]},
  {"list": "sec", "total": 200, "next": [{"to": 200, "by": "31 Jan", "what": "All sections"}]}
]
```

| key | meaning |
|---|---|
| `list` | `tier1` / `tier2` / `paper2` / `paper3`, a paper's tag, or a card list's tag (`sec`) |
| `total` | mocks planned in that list |
| `next` | batches still to come: `to` = last mock number of the batch as the list shows it; `by` = the day as text (`20 Jan`; left out = "Coming soon"); `what` = own words for the batch (optional) |
| `y` | the year tab the entry is for (optional) |
| `level` | `sel` / `top`: one level of a list with the two level tabs (optional) |

A day that has passed is not shown. A list without an entry uses `mockLevels` (`sel`, `top`, `nextSel`, `nextTop`),
then `liveCount`, then the tabs of a `sec` card list; with none of these only the live count is shown.
A new exam, a bigger total or a new date is an edit of this key: no app update. Older apps do not read it. Raise `v`.

## 4b. Selection Level / Topper Level (`"mockLevels"`, app builds from 10 Dec 2026) - TSSC-LEVELS-V1

Inside the course entry, one line per list and year:

```json
"mockLevels": [{"y": "2026", "list": "tier2", "topper": 61, "sel": 60, "top": 40, "topFree": 2, "sect": "same",
                "show": false, "nextSel": [], "nextTop": [{"n": 9, "on": "15 Dec"}, {"n": 10, "on": "17 Dec"}]}]
```

| key | meaning |
|---|---|
| `y` | the year tab (same text as in `mockYears`) |
| `list` | `tier1`, `tier2`, `paper2`, `paper3` or a paper's `tag` |
| `topper` | first STORED mock number of Topper Level. Stored 61 is shown as "Topper Level Mock 1"; file names and ids keep 61 |
| `sel`, `top` | mocks planned in each level: the list shows "8 of 40 live" (0 = not shown) |
| `topFree` | free Topper mocks (default 2) |
| `sect` | `same` = section tests are the Selection Level full mocks split into sections: notes are shown and Topper Level has no section tests. `separate` = section tests are papers of their own: no notes, both levels on the Subject mocks screen |
| `show` | `true` = show the two level tabs before the first Topper mock is live. Otherwise they appear with the first Topper upload |
| `nextSel`, `nextTop` | the mocks coming next: `n` = the number shown in that level, `on` = the day as text. Shown as "Next: Mock 9 on 15 Dec" and as dashed "Live on" cards; an entry drops off once that mock is live |

A course with no levels can use `nextSel` too, to show release dates (RRB Group D): `topper` 0, one entry per release batch,
`n` = the LAST mock of the batch (the card stays until the whole batch is live) and `on` = `"or before 20 Jan\nMocks 51–70"`.
The app draws the first three entries only. Keep `sel` 0 there: `tssc-mock-years.js` reads the sectional pages (`sec`) as the
first list and would print the full-mock count on them.

Upload Topper mocks only after an app that knows `mockLevels` is the minimum version (`minVersion`): an older app
lists them as Mock 61 onwards and offers them as section tests.

## 5. What still needs an app update

A kind of screen the app does not have (a card opens a list of tests, with optional tabs and notes, or a web page): typing / skill tests, written (descriptive) answers, audio questions.
Chapter tests and Chapter PYQs are the SSC bank; a course of another kind should `hide` them.

## 6. Any course without an app update (app 2.0.255+) - TSSC-OPEN-V2

New courses never need a forced update. `minVersion` stays for serious bugs only. A course that needs a newer
build carries its own `"minApp"`; older apps simply do not list it, and when Google Play has a newer version
for the phone the course list shows one quiet line ("2 new courses are in the latest app · Update").

### Subjects (top level `"subjects"`)

The app has six built-in subjects (codes `Q R E G C S` = Quant, Reasoning, English, Gen. Awareness, Computer,
Statistics). Any other subject, or another name for one of them, is written here:

```json
"subjects": [
  {"key": "B", "name": "Banking Awareness", "short": "Banking Awareness",
   "match": ["banking awareness", "बैंकिंग"], "ch": ["banking"], "exams": ["sbi-po"]}
]
```

| key | meaning |
|---|---|
| `key` | the subject's code on the dashboard. A new subject takes a new code; a built-in code renames that subject for the listed exams |
| `name` | name on the dashboard, in chapter analysis and in My Revision |
| `short` | name on the test screen (left out = `name`) |
| `match` | lower-case words looked for in the questions' subject names. Checked in the order written and BEFORE the built-in rules, so the narrower subject goes first ("banking awareness" before anything with "aware") |
| `ch` | chapter id prefixes of the subject (`banking` for `banking.rbi`) |
| `exams` | exam ids it applies to. Left out = every course, so always give it unless every course should change |

### Qualifying marks (`"qual"` inside a course)

`"qual": {"each": 35, "all": 50}` = 35% in every section and 50% in the whole paper. The Test analysis of a full
paper then shows a "Qualifying check" card. Either number can be left out.

### Sectional mocks with their own questions

A Home card with a `list` that has `tabs`, and `"place": "mocks"`:
`{"title": "Sectional Mocks", "place": "mocks", "tag": "PREMIUM", "list": {"tag": "sec", "item": "Test", "qs": 40, "min": 30, "pos": 2.5, "neg": 0, "free": 1, "tabs": [{"name": "Hindi", "from": 1, "to": 100}, {"name": "Law", "from": 101, "to": 200}]}}`
Test ids are `<exam id>_sec_mock<N>_<en|hi>`; every tab counts from 1 and has its own free tests.

### Something the app has no screen for

- A card with only a `"url"` opens that page inside the app (a browser sheet over the app; Google sign-in works there).
- A whole course with `"web": "https://trickyssc.com/page.html"` (and `"minApp": "2.0.255"`): its card on the
  course list opens that page inside the app. Use it for a kind of course the app cannot show yet.

### Courses on trial (top level `"trial"`)

`"trial": [ {course}, ... ]` - written like any course. Only the admin accounts see them, and older apps, the
payment Worker and the website never read the key. Move the course into `"exams"` when it is ready.

## passSoon (TSSC-PASSSOON-V1, app builds from 19 Dec 2026)

`"passSoon": true` on a course means no pass is on sale for it yet. A locked mock then says "Pass available soon / पास जल्द उपलब्ध होगा" instead of "This mock is locked". Full Access holders are not affected. Remove the key when the course's pass goes on sale. Older app versions ignore it and keep the old words.

## A course's own chapter-wise PYQs (TSSC-UPCH-APP-V1, app builds from 19 Dec 2026)

A card with `"open": "chpyq"` and `"dir": "upp"` opens the Chapter PYQs screens on `trickyssc.com/pyq-chapters/upp/` (`index.json` and one `<chapter>.json` each, built by the "Build UP Police chapter-wise PYQs" workflow). Results use the same keys as the website (`cwp_ssc_upp_…`). Give a `url` too: an older app opens that page instead.

## UP Police courses (`"group": "up"`) (TSSC-UPSYNC-V1, app builds from 19 Dec 2026)

The Home headings read "Paid · Mock tests" and "Free · Papers, notes & current affairs", as on the website. Current Affairs shows the yearly topic-wise current affairs only (no daily card), starts in Hindi with its own language choice, and ends with a "UP yearly current affairs · coming soon" card. Other courses are unchanged.

## New content with no app update: where each kind goes (21 Dec 2026)

| What you make | Where it goes | App update |
|---|---|---|
| A new month in the yearly current affairs (December) | add the month to `ca-topics/index.json` (`months`) and to each topic's notes file; questions with that month | none |
| A new current affairs set (UP current affairs, a yearly special) | `ca-topics/sets.json` + one file per set, see below | none, in app builds from 21 Dec 2026 (TSSC-CASETS-V1) |
| New notes chapters, a new subject or section | `flutter_app/notes/<course>/subjects.json` + `<n>.json` (made by `tool/up_notes_json.py`) | none |
| SSC and Railway Study Notes (card `notes`, `"read": "flutter_app/notes/ssc"`, in all eight SSC and Railway courses) | run `python3 flutter_app/tool/ssc_notes_json.py` after a notes page or the hub `ssc-cgl-study-notes.html` changes: it reads the hub and its pages and rewrites `flutter_app/notes/ssc/` | none |
| A new set of tests on Home | a card in `catalog.json` (`cards`, section 4) | none |
| Notes beside tests | `read` folder of the card (section 4) | none |
| A page of the website | a card with `url` | none |
| A whole new course | `catalog.json` (sections 1 to 6) | none |

### Current affairs sets (TSSC-CASETS-V1)

`ca-topics/sets.json`:

```json
{"sets": [{"file": "up-ca", "groups": ["up"]}]}
```

`groups` / `exams` = the courses that see the set (both left out = every course). `ca-topics/up-ca.json`:

```json
{"title": "UP yearly current affairs", "titleHi": "यूपी वार्षिक करेंट अफेयर्स",
 "sub": "Uttar Pradesh, January to December 2026", "subHi": "उत्तर प्रदेश, जनवरी से दिसंबर 2026",
 "period": "Jan to Dec 2026", "months": ["2026-01", "2026-12"], "about": "", "aboutHi": "",
 "sections": [{"id": "upca.schemes", "name": "Schemes", "nameHi": "योजनाएँ", "ready": true}]}
```

Each section is a normal topic: notes in `ca-topics/<id>.json` (Hindi in `ca-topics/hi/<id>.json`), questions uploaded as chapter-test rows with `chapterId` = the id and `year` = the month. `ready: false` shows the section as coming soon.
The set shows as a card at the end of the Current Affairs screen. For UP Police it takes the place of the "coming soon" card. An app older than 21 Dec 2026 does not show sets.

### Chapter-wise tests of a course by exam section (TSSC-UPCW-V1, app builds from 21 Dec 2026)

A card with `"open": "chmock"` and `"dir": "upconstable"` opens the section-wise chapter list read from
`trickyssc.com/chapter-tests/upconstable.json` (app builds before 2.0.329 take a `dir` of letters and digits only: a name with a hyphen shows "Releasing soon") (written by `pyq-kits/up-notes/web/build_web.py`, never by hand).
Each chapter row lists the chapter ids of the chapter-test bank it uses (`ids`); a row with no ids shows SOON.
Only Level 1 tests are shown, marked the course's way (UP Police: +2 Constable / +2.5 SI, no negative, 20 minutes),
and saved as that course's own attempts (`exam` = the course id, `up` = con / si, key ends `_UPCON` / `_UPSI`).
To give a chapter its tests later: add its ids to `CWX` in `build_web.py`, rebuild, push. No app update.
Tests stored with exam `up-police` go into `upIds` instead of `ids` (TSSC-UPCW-V2; the builder does it from `UPH`, `UPG` and `XROW`): app builds before 24 Dec 2026 cannot open them and show SOON.
From build 2.0.327 (TSSC-UPCW-V3) the app has no chapter ids of its own: it finds the exam of a chapter's rows from the rows (a UP course takes `up-police` rows first, then `ssc-cgl`, then whatever the chapter has). An id entry may name the exam as a third value: `["x.y", "", "some-exam"]`. So a new chapter, with any id, needs only `build_web.py` and a push.
An older app shows the card's `list.soon` line instead.

### Study Notes for SSC and Railway (TSSC-SSCNOTES-APP-V1, 21 Dec 2026)

`flutter_app/notes/ssc/subjects.json` is made from the website's notes hub by `tool/ssc_notes_json.py`. Two keys the notes screen reads (app builds from 21 Dec 2026; an older app ignores them):

| key | meaning |
|---|---|
| `"enFirst": true` (top level) | a chapter with English and Hindi opens on the English tab |
| `"for": ["ssc-cgl"]` (on a subject) | the subject shows only in those courses (Finance and Accounts = SSC CGL only); an older app shows it in every course |

A page that holds many chapters (Polity, Physics, Chemistry, Biology, Computer, Finance) becomes one app chapter per chapter; practice questions are left out.

### Reorganising notes with no app update (TSSC-NOTEPARTS-V1, app builds from 24 Dec 2026)

Every notes file the app reads (`ca-topics/<id>.json`, `flutter_app/notes/<course>/<n>.json`, a card's `<read>/<n>.json`) is
`{"parts": [{"title", "html"}]}`. Three optional keys on a part and one on the file change the layout:

```json
{"open": "last",
 "parts": [{"tab": "November 2026", "label": "NEWS", "color": "#0E7490", "title": "What's in news", "html": "..."},
           {"tab": "November 2026", "label": "FACTS", "color": "#1D4ED8", "title": "Facts", "html": "..."},
           {"tab": "December 2026", "label": "REMEMBER", "color": "#B45309", "title": "Remember", "html": "..."}]}
```

| key | meaning |
|---|---|
| `tab` | parts with the same `tab` stand under one tab (a month, a unit). Two or more tabs = a row of tabs on top; a part with no `tab` shows under every tab |
| `open` (file) | `"last"` opens the last tab first (the newest month); left out = the first tab |
| `label` | a small tag above the part's title (NEWS, FACTS, REMEMBER) |
| `color` | the part's side line and tag colour, `#RRGGBB` |

Inside `html` any headings, lists, tables and bold text work as before. A new month = new parts with that month's `tab`.
An older app ignores these keys and shows every part one under another, so the same file is safe for every version.
