#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
update_mock_live.py — keep the mock pages' live state in sync with Firestore.

Designed to run unattended in GitHub Actions, the same way build_pyq_page.py
keeps the PYQ hub current. Reads the `mock_tests` collection over the Firestore
REST API (no credentials needed — the same public web API key the pages already
use), works out which mocks are published, and rewrites the static mock pages so
the HTML itself (what Google indexes) shows released mocks as live instead of
"Releasing soon".

TSSC-MOCKLIVE-V2 (2026-10-15): covers every series, not just CGL Tier I —
    SSC CGL  Tier I   -> ssc-cgl-mock-test.html, mock-list.html
    SSC CGL  Tier II  -> ssc-cgl-mock-test.html, mock-list.html, ssc-cgl-tier-2-mock-test.html
    SSC CHSL Tier I   -> ssc-chsl-mock-test.html
    SSC CHSL Tier II  -> ssc-chsl-tier-2-mock-test.html
    SSC GD   CBE      -> ssc-gd-mock-test.html + the four ssc-gd-*-mock-test.html subject pages (TSSC-GD-MOCK-V1)
    SSC MTS  CBE      -> ssc-mts-mock-test.html + the four ssc-mts-*-mock-test.html subject pages (TSSC-MTS-MOCK-V1)
CHSL Refresher cards (Mock 31-40, data-refresher) are never flipped here:
the page script opens each one as soon as it is published. They do count in the live badge.

    python update_mock_live.py                 # sync from Firestore
    python update_mock_live.py --live 36       # force CGL Tier I to 1..36, skip Firestore
    python update_mock_live.py --dry-run       # report only, write nothing

Exit codes: 0 = fine (whether or not anything changed), 1 = real failure.
It deliberately exits 0 and leaves the files untouched when Firestore is
unreachable — a flaky API call must never blank the live count on the site.
Cards only ever go locked -> live here, never back, so a partial read can't
re-lock anything.
"""
import argparse, json, os, re, sys, urllib.request

PROJECT = "trickyssc-17bb3"
API_KEY = "AIzaSyC4kjEYEZ6Zit9su9V5xpUhMd7vLhE90zA"   # public web key, same as the pages use
COLLECTION = "mock_tests"
NAME_RE = re.compile(r"(ssc-[a-z]+|rrb-ntpc-ug|rrb-ntpc|rrb-sm|rrb-group-d|up-police-constable|up-police-si)_(tier[12]|cbt1|paper[23]|p2sec|p2|sec)_mock(\d+)", re.I)   # TSSC-T2PAPER-V1: CGL Paper II / III ids are ssc-cgl_paper2_mockN / ssc-cgl_paper3_mockN   # TSSC-NTPC-MOCKLIVE-V1: NTPC ids are rrb-ntpc_cbt1_mockN

# (exam, tier) -> pages that carry that series' cards
SERIES = {
    ("ssc-cgl", "tier1"):  ["ssc-cgl-mock-test.html", "mock-list.html"],
    ("ssc-cgl", "tier2"):  ["ssc-cgl-mock-test.html", "mock-list.html",
                            "ssc-cgl-tier-2-mock-test.html"],
    # TSSC-T2PAPER-V1: CGL Tier II Paper II (Statistics, JSO) and Paper III (Finance & Economics, AAO)
    ("ssc-cgl", "paper2"): ["ssc-cgl-mock-test.html", "ssc-cgl-jso-statistics-mock-test.html"],
    ("ssc-cgl", "paper3"): ["ssc-cgl-mock-test.html", "ssc-cgl-aao-mock-test.html"],
    ("ssc-chsl", "tier1"): ["ssc-chsl-mock-test.html"],
    ("ssc-chsl", "tier2"): ["ssc-chsl-tier-2-mock-test.html"],
    # TSSC-GD-MOCK-V1: the GD series is a single CBE stored as tier1; its subject pages carry the same cards
    ("ssc-gd", "tier1"):   ["ssc-gd-mock-test.html", "ssc-gd-reasoning-mock-test.html", "ssc-gd-gk-mock-test.html",
                            "ssc-gd-maths-mock-test.html", "ssc-gd-english-mock-test.html"],
    # TSSC-MTS-MOCK-V1: the MTS series is one paper (two sessions) stored as tier1, like GD
    ("ssc-mts", "tier1"):  ["ssc-mts-mock-test.html", "ssc-mts-maths-mock-test.html", "ssc-mts-reasoning-mock-test.html",
                            "ssc-mts-gk-mock-test.html", "ssc-mts-english-mock-test.html"],
    # TSSC-NTPC-MOCKLIVE-V1: NTPC CBT-1 is one paper stored as tier1/cbt1; its cards are data-mock="rrb-ntpc_cbt1_mockN"
    ("rrb-ntpc", "tier1"): ["rrb-ntpc-mock-test.html", "rrb-ntpc-maths-mock-test.html", "rrb-ntpc-reasoning-mock-test.html",
                            "rrb-ntpc-gk-mock-test.html"],
    # TSSC-NTPCUG-V1: RRB NTPC Undergraduate CBT-1, same shape as the Graduate series; cards are data-mock="rrb-ntpc-ug_cbt1_mockN"
    ("rrb-ntpc-ug", "tier1"): ["rrb-ntpc-ug-mock-test.html", "rrb-ntpc-ug-maths-mock-test.html", "rrb-ntpc-ug-reasoning-mock-test.html",
                               "rrb-ntpc-ug-gk-mock-test.html"],
    # TSSC-SM-MOCK-V1: RRB Station Master CBT, one paper stored as tier1/cbt1; cards are data-mock="rrb-sm_cbt1_mockN"
    ("rrb-sm", "tier1"):   ["rrb-station-master-mock-test.html",   # TSSC-SM-SUBJMOCK-V1: + the four section-wise pages
                            "rrb-station-master-maths-science-mock-test.html", "rrb-station-master-data-interpretation-mock-test.html",
                            "rrb-station-master-logical-capability-mock-test.html", "rrb-station-master-mental-reasoning-mock-test.html"],
    # TSSC-UPP-MOCK-V1: UP Police Constable full mocks, one paper stored as tier1; cards are data-mock="up-police-constable_tier1_mockN"
    ("up-police-constable", "tier1"): ["up-police-constable-mock-test.html"],
    # TSSC-UPSI-MOCK-V1: UP Police SI full mocks, same layout; cards are data-mock="up-police-si_tier1_mockN"
    ("up-police-si", "tier1"): ["up-police-si-mock-test.html"],
    # TSSC-RRBGD-V1: RRB Group D. Full mocks are stored as cbt1 (cards data-mock="rrb-group-d_cbt1_mockN"). The sectional mocks
    # are separate tests stored as tier "sec" with one running number (cards data-mock="rrb-group-d_sec_mockN"): each subject
    # page carries its own 25 numbers (SEC_PAGE_RANGE below).
    ("rrb-group-d", "tier1"): ["rrb-group-d-mock-test.html"],
    ("rrb-group-d", "sec"):   ["rrb-group-d-maths-mock-test.html", "rrb-group-d-reasoning-mock-test.html",
                               "rrb-group-d-general-science-mock-test.html", "rrb-group-d-gk-mock-test.html"],
    # TSSC-CPO-V1: SSC CPO. Full mocks of Paper I are stored as tier1 (cards data-mock="ssc-cpo_tier1_mockN"); the sectional mocks
    # are separate tests stored as tier "sec" with one running number (cards data-mock="ssc-cpo_sec_mockN"):
    # Reasoning 1-25, General Awareness 26-50, Maths 51-75, English 76-100.
    ("ssc-cpo", "tier1"): ["ssc-cpo-mock-test.html"],
    ("ssc-cpo", "sec"):   ["ssc-cpo-reasoning-mock-test.html", "ssc-cpo-gk-mock-test.html",
                           "ssc-cpo-maths-mock-test.html", "ssc-cpo-english-mock-test.html"],
    # TSSC-CPO-P2-V2: SSC CPO Paper II. Full mocks are tier "p2", sectional mocks tier "p2sec" (Reasoning 1-30, General Awareness 31-60,
    # Maths 61-90, English 91-120); each list has its own page and its own count (barP2 / barP2sec)
    ("ssc-cpo", "p2"):    ["ssc-cpo-paper-2-mock-test.html"],
    ("ssc-cpo", "p2sec"): ["ssc-cpo-paper-2-sectional-mock-test.html"],
    # TSSC-UPP-SEC-V1: UP Police Constable sectional mocks, 50 a subject, same one-running-number rule (cards data-mock="up-police-constable_sec_mockN")
    ("up-police-constable", "sec"): ["up-police-constable-gk-mock-test.html", "up-police-constable-hindi-mock-test.html",
                                     "up-police-constable-numerical-ability-mock-test.html", "up-police-constable-reasoning-mock-test.html"],
    # TSSC-UPSI-SEC-V1: UP Police SI sectional mocks, 50 a section, same rule (cards data-mock="up-police-si_sec_mockN")
    ("up-police-si", "sec"): ["up-police-si-hindi-mock-test.html", "up-police-si-law-gk-mock-test.html",
                              "up-police-si-numerical-ability-mock-test.html", "up-police-si-reasoning-mock-test.html"],
}
# TSSC-RRBGD-V1: a "sec" page lists only these stored numbers; test 1 of each block of SEC_BLOCK is the free one
SEC_PAGE_RANGE = {"rrb-group-d-maths-mock-test.html": (1, 25), "rrb-group-d-reasoning-mock-test.html": (26, 50),
                  "rrb-group-d-general-science-mock-test.html": (51, 75), "rrb-group-d-gk-mock-test.html": (76, 100),
                  "ssc-cpo-reasoning-mock-test.html": (1, 25), "ssc-cpo-gk-mock-test.html": (26, 50),
                  "ssc-cpo-maths-mock-test.html": (51, 75), "ssc-cpo-english-mock-test.html": (76, 100),
                  "up-police-constable-gk-mock-test.html": (1, 50), "up-police-constable-hindi-mock-test.html": (51, 100),
                  "up-police-constable-numerical-ability-mock-test.html": (101, 150), "up-police-constable-reasoning-mock-test.html": (151, 200),
                  "up-police-si-hindi-mock-test.html": (1, 50), "up-police-si-law-gk-mock-test.html": (51, 100),
                  "up-police-si-numerical-ability-mock-test.html": (101, 150), "up-police-si-reasoning-mock-test.html": (151, 200)}
SEC_BLOCK = {"rrb-group-d": 25, "ssc-cpo": 25, "up-police-constable": 50, "up-police-si": 50}   # tests in each subject's block
# pages that show the "N Live" status bar for an exam's tiers
BAR_PAGES = {
    "ssc-cgl":  ["ssc-cgl-mock-test.html", "ssc-cgl-tier-2-mock-test.html",
                 "ssc-cgl-jso-statistics-mock-test.html", "ssc-cgl-aao-mock-test.html"],
    "ssc-chsl": ["ssc-chsl-mock-test.html", "ssc-chsl-tier-2-mock-test.html"],
    "ssc-gd":   ["ssc-gd-mock-test.html", "ssc-gd-reasoning-mock-test.html", "ssc-gd-gk-mock-test.html",
                 "ssc-gd-maths-mock-test.html", "ssc-gd-english-mock-test.html"],
    "ssc-mts":  ["ssc-mts-mock-test.html", "ssc-mts-maths-mock-test.html", "ssc-mts-reasoning-mock-test.html",
                 "ssc-mts-gk-mock-test.html", "ssc-mts-english-mock-test.html"],
    "rrb-ntpc": ["rrb-ntpc-mock-test.html", "rrb-ntpc-maths-mock-test.html", "rrb-ntpc-reasoning-mock-test.html",
                 "rrb-ntpc-gk-mock-test.html"],
    "rrb-ntpc-ug": ["rrb-ntpc-ug-mock-test.html", "rrb-ntpc-ug-maths-mock-test.html", "rrb-ntpc-ug-reasoning-mock-test.html",
                    "rrb-ntpc-ug-gk-mock-test.html"],
    "rrb-sm":   ["rrb-station-master-mock-test.html",
                 "rrb-station-master-maths-science-mock-test.html", "rrb-station-master-data-interpretation-mock-test.html",
                 "rrb-station-master-logical-capability-mock-test.html", "rrb-station-master-mental-reasoning-mock-test.html"],
    "up-police-constable": ["up-police-constable-mock-test.html"],
    "up-police-si": ["up-police-si-mock-test.html"],
    "rrb-group-d": ["rrb-group-d-mock-test.html"],   # the sectional pages carry their own bar (see run)
    "ssc-cpo": ["ssc-cpo-mock-test.html", "ssc-cpo-paper-2-mock-test.html", "ssc-cpo-paper-2-sectional-mock-test.html"],
}
ALL_PAGES = sorted({p for v in SERIES.values() for p in v})

# A not-yet-live card: exactly class="mock-card locked" (refresher cards carry
# an extra mc-is-ref class and are skipped on purpose).
CARD = re.compile(r'<div class="mock-card locked"(?P<attrs> [^>]*)>(?P<body>.*?)\n</div>', re.S)
# the "📅 Releasing soon" / "📅 Live 15 Oct 2026" overlay pill
LOCK = re.compile(r'\s*<div class="mc-lock"><span>[^<]*</span></div>')
# Free/Premium badge — every card already ships with the right one baked in;
# only cards that somehow lack one get it added.
BADGE = re.compile(r'<div class="mc-lock mc-(?:free|paid)-tag">')
FREE_TAG = ('\n  <div class="mc-lock mc-free-tag">'
            '<span><i class="mc-ico">&#10004;</i>Free</span></div>')
PAID_TAG = ('\n  <div class="mc-lock mc-paid-tag">'
            '<span><i class="mc-coin">&#129689;</i>Premium</span></div>'
            '\n  <button class="mc-locktag" type="button" '
            'aria-label="Premium mock — unlock to attempt">'
            '<i>&#128274;</i>Unlock</button>')
FREE_UPTO = {"ssc-cgl": 4, "ssc-chsl": 2, "ssc-gd": 2, "ssc-mts": 2, "rrb-ntpc": 3, "rrb-ntpc-ug": 3, "rrb-sm": 3, "up-police-constable": 2, "up-police-si": 2, "rrb-group-d": 3, "ssc-cpo": 3}   # TSSC-NTPC-MOCKLIVE-V1: NTPC Mock 1-3 free   # TSSC-MTS-MOCK-V1: MTS Mock 1-2 free   # TSSC-GDFREE-V1: GD Mock 1-2 free (all free till 7 Nov 2026, then the Rs 49 pass)


# ----------------------------------------------------------------- Firestore
def _val(f, key):
    v = f.get(key, {})
    for t in ("stringValue", "integerValue", "doubleValue", "booleanValue"):
        if t in v:
            return v[t]
    return None


def fetch_published():
    """{(exam, tier): set(seriesNum)} of published mocks, or None if unreadable."""
    base = ("https://firestore.googleapis.com/v1/projects/%s/databases/(default)"
            "/documents/%s?pageSize=300&key=%s" % (PROJECT, COLLECTION, API_KEY))
    out, token, pages = {}, None, 0
    while pages < 20:
        url = base + ("&pageToken=" + token if token else "")
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                data = json.load(r)
        except Exception as e:
            print("!! Firestore read failed (%s) — leaving pages unchanged" % e)
            return None
        for doc in data.get("documents", []):
            f = doc.get("fields", {})
            # same rule as the pages: a doc counts only when isPublished is true
            if _val(f, "isPublished") is not True:
                continue
            exam, tier, n = _val(f, "exam"), _val(f, "tier"), _val(f, "seriesNum")
            if not (exam and tier and n is not None):          # fall back to the doc id
                m = NAME_RE.search(doc.get("name", "").rsplit("/", 1)[-1])
                if not m:
                    continue
                exam, tier, n = m.group(1), m.group(2), m.group(3)
            try:
                n = int(float(n))
            except (TypeError, ValueError):
                continue
            tier = tier if tier in ("tier2", "paper2", "paper3", "sec", "p2", "p2sec") else "tier1"   # TSSC-T2PAPER-V1   # TSSC-RRBGD-V1: sectional mocks keep their own tier
            out.setdefault((exam.lower(), tier), set()).add(n)
        token = data.get("nextPageToken")
        pages += 1
        if not token:
            break
    if not out:
        print("!! No published mock docs found in %s — leaving pages unchanged" % COLLECTION)
        return None
    for k in sorted(out):
        print("   Firestore: %-8s %s  %d published (max %d)" % (k[0], k[1], len(out[k]), max(out[k])))
    return out


# --------------------------------------------------------------------- pages
CARD_TIER = {"rrb-ntpc": "cbt1", "rrb-ntpc-ug": "cbt1", "rrb-sm": "cbt1", "rrb-group-d": "cbt1"}   # TSSC-NTPC-MOCKLIVE-V1: the tier word used in an exam's card ids


def flip_cards(s, exam, tier, nums):
    """Turn locked cards of this series into live ones where published."""
    flipped = []
    prefix = "%s_%s_mock" % (exam, CARD_TIER.get(exam, tier) if tier == "tier1" else tier)   # TSSC-RRBGD-V1: "sec" keeps its own word

    def repl(m):
        attrs = m.group("attrs")
        dm = re.search(r'data-mock="([^"]+)"', attrs)
        if not dm or not dm.group(1).startswith(prefix) or "data-refresher" in attrs:
            return m.group(0)
        n = int(dm.group(1)[len(prefix):])
        if n not in nums:
            return m.group(0)
        body = LOCK.sub("", m.group("body"))
        if not BADGE.search(body):
            free_upto = 1 if tier.startswith("paper") else FREE_UPTO.get(exam, 0)   # TSSC-T2PAPER-V1: Mock 1 free
            is_free = ((n - 1) % SEC_BLOCK.get(exam, 25) == 0) if tier == "sec" else (n <= free_upto)   # TSSC-RRBGD-V1: test 1 of each subject
            body += FREE_TAG if is_free else PAID_TAG
        flipped.append(n)
        return '<div class="mock-card live resolved"%s>%s\n</div>' % (attrs, body)

    return CARD.sub(repl, s), flipped


def set_bar(s, tier, count):
    """Static status bar -> '● N Live' (only ever upwards from 'soon')."""
    bar_id = {"tier1": "barTier1", "tier2": "barTier2", "paper2": "barPaper2", "paper3": "barPaper3", "p2": "barP2", "p2sec": "barP2sec"}.get(tier, "barTier1")
    pat = re.compile(r'<span class="tb-status [a-z]+" id="%s">(?:<span class="tb-live-dot"></span>)?'
                     r'(?P<txt>[^<]*)</span>' % bar_id)
    m = pat.search(s)
    if not m:
        return s
    old = re.match(r"(\d+) Live", m.group("txt"))
    if old and int(old.group(1)) >= count:
        return s
    return s[:m.start()] + ('<span class="tb-status live" id="%s"><span class="tb-live-dot"></span>%d Live</span>'
                            % (bar_id, count)) + s[m.end():]


def cgl_tier1_counters(s, live):
    """The CGL Tier I counters the original script kept (tc1 / hero pill)."""
    s = re.sub(r'(<span class="tc" id="tc1">)\d+ live', r'\g<1>%d live' % live, s)
    s = re.sub(r'(<span class="hero-badge">[^<]*?)\d+( Tier I Mocks Live</span>)',
               r'\g<1>%d\g<2>' % live, s)
    return s


def current_cgl_t1_live(path):
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as fh:
        m = re.search(r'<span class="tc" id="tc1">(\d+) live', fh.read())
    return int(m.group(1)) if m else None


def run(published, dry):
    texts = {}
    for p in ALL_PAGES:
        with open(p, encoding="utf-8") as fh:
            texts[p] = fh.read()
    orig = dict(texts)

    for (exam, tier), pages in SERIES.items():
        nums = published.get((exam, tier), set())
        if not nums:
            continue
        for p in pages:
            texts[p], flipped = flip_cards(texts[p], exam, tier, nums)
            if flipped:
                print("   %-32s %s %s: flipped %s" % (p, exam, tier, sorted(flipped)))
        # every published mock counts, CHSL refresher and topper numbers included
        count = len(nums)
        if tier == "sec":   # TSSC-RRBGD-V1: each subject page shows the count of its own numbers
            for p in pages:
                lo, hi = SEC_PAGE_RANGE.get(p, (1, 10 ** 6))
                c = len([n for n in nums if lo <= n <= hi])
                if c:
                    texts[p] = set_bar(texts[p], tier, c)
            continue
        for p in BAR_PAGES.get(exam, []):
            texts[p] = set_bar(texts[p], tier, count)
        if (exam, tier) == ("ssc-cgl", "tier1"):
            for p in pages:
                texts[p] = cgl_tier1_counters(texts[p], max(nums))

    changed = [p for p in ALL_PAGES if texts[p] != orig[p]]
    for p in ALL_PAGES:
        print("   %-32s %s" % (p, "CHANGED" if p in changed else "no change"))
    if not dry:
        for p in changed:
            with open(p, "w", encoding="utf-8") as fh:
                fh.write(texts[p])
    return changed


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", type=int, help="force CGL Tier I to 1..N live, skip Firestore")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    missing = [f for f in ALL_PAGES if not os.path.exists(f)]
    if missing:
        # TSSC-GD-MOCK-V1: a series whose pages are not uploaded yet is skipped, not fatal
        print("!! missing files (skipped): %s" % missing)
        for k in list(SERIES):
            SERIES[k] = [p for p in SERIES[k] if os.path.exists(p)]
        for k in list(BAR_PAGES):
            BAR_PAGES[k] = [p for p in BAR_PAGES[k] if os.path.exists(p)]
        ALL_PAGES = [p for p in ALL_PAGES if os.path.exists(p)]
        if not ALL_PAGES:
            sys.exit(1)

    if a.live:
        if not 1 <= a.live <= 50:
            print("!! refusing an out-of-range live count: %s" % a.live)
            sys.exit(0)
        published = {("ssc-cgl", "tier1"): set(range(1, a.live + 1))}
    else:
        published = fetch_published()
        if published is None:
            sys.exit(0)                  # unreachable API: no change, no failure

    # never move the CGL Tier I counter backwards
    t1 = published.get(("ssc-cgl", "tier1"))
    have = [c for c in (current_cgl_t1_live(f) for f in SERIES[("ssc-cgl", "tier1")]) if c]
    if t1 and have and max(t1) < max(have):
        print("!! CGL Tier I: Firestore says %d but pages show %d — keeping the pages' count"
              % (max(t1), max(have)))
        published[("ssc-cgl", "tier1")] = set(range(1, max(have) + 1))

    changed = run(published, a.dry_run)
    print("\nCHANGED=%s" % ("true" if changed else "false"))
