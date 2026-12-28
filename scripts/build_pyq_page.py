#!/usr/bin/env python3
"""
build_pyq_page.py
-----------------
Reads the `papers` collection from Firestore (public REST API, web key)
and writes a fully static, Google-crawlable SSC CGL PYQ page:

    ssc-cgl-pyq.html
    ssc-cgl-tier-2-pyq.html   (Tier II papers only, same data; added 2026-09-18)

- Every paper becomes a plain <a href="test.html?..."> link (no JS needed to see it).
- English + Hindi versions of the same paper are merged into one card
  with two language buttons.
- Papers are grouped by year (newest first) and sorted by date+shift.
- Includes FAQ + FAQPage/ItemList JSON-LD schema for SEO.

No service-account secret required. Uses only the Python standard library.
Run:  python3 scripts/build_pyq_page.py
"""

import json
import re
import urllib.request
import urllib.error
import html
import sys
import datetime
from collections import defaultdict

# ---------------------------------------------------------------------------
# CONFIG
# ---------------------------------------------------------------------------
PROJECT_ID = "trickyssc-17bb3"
API_KEY = "AIzaSyC4kjEYEZ6Zit9su9V5xpUhMd7vLhE90zA"  # public web key (safe)
COLLECTION = "papers"
SITE = "https://trickyssc.com"
OUTPUT_FILE = "ssc-cgl-pyq.html"
# Dedicated Tier II PYQ page, built from the same Firestore read (added 2026-09-18).
T2_OUTPUT_FILE = "ssc-cgl-tier-2-pyq.html"
T2_MOCK_URL = "https://trickyssc.com/ssc-cgl-tier-2-mock-test.html"

# Only include papers for this exam on this page.
EXAM_FILTER = "ssc-cgl"

REST_BASE = (
    f"https://firestore.googleapis.com/v1/projects/{PROJECT_ID}"
    f"/databases/(default)/documents/{COLLECTION}"
)

MONTHS = {
    "01": "January", "02": "February", "03": "March", "04": "April",
    "05": "May", "06": "June", "07": "July", "08": "August",
    "09": "September", "10": "October", "11": "November", "12": "December",
}


# ---------------------------------------------------------------------------
# MOCK-SERIES PROMO POPUP
# ---------------------------------------------------------------------------
# Injected verbatim just before </body> in the page template below.
# This page is rendered from scratch on every build, so the popup MUST live
# here — editing ssc-cgl-pyq.html by hand is undone by the next cron run.
#
# Two knobs inside the inline <script> at the bottom of this string:
#   PAID   — localStorage key the paywall sets on a successful unlock;
#            when present and truthy the popup is suppressed. No Firestore
#            read is made here, deliberately: this page must stay at zero
#            read cost per pageview.
#   EVERY  — false = once per 24h per device, true = every page load.
#
# NOTE: it is a plain string, not an f-string, so its CSS/JS braces need no
# doubling. It is interpolated into the f-string template as {MOCK_PROMO}.
# ---------------------------------------------------------------------------
# Subject-wise PYQ practice links (Quant / Reasoning / GK / English).
# Plain raw string (no brace doubling) interpolated into the template as
# {SUBJECT_LINKS}, right after the intro paragraph and before the tier buttons.
# ---------------------------------------------------------------------------
SUBJECT_LINKS = r"""
    <!-- TSSC:SUBJECT-PYQ-LINKS:START -->
    <style>
      .subj-pyq-links { display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:0.6rem; margin:0 0 1.4rem; }
      .subj-pyq-links a { position:relative; overflow:hidden; display:flex; align-items:center; gap:0.55rem; background:#fff; border:1.5px solid #E2E8F0; border-radius:12px; padding:0.7rem 0.9rem; color:#1A202C; font-family:'Rajdhani',sans-serif; font-weight:700; font-size:0.92rem; transition:all .2s; }
      .subj-pyq-links a:hover { transform:translateY(-2px); }
      .subj-pyq-links a.q:hover { border-color:#FF6B00; box-shadow:0 6px 18px rgba(255,107,0,.2); }
      .subj-pyq-links a.r:hover { border-color:#6366F1; box-shadow:0 6px 18px rgba(99,102,241,.2); }
      .subj-pyq-links a.g:hover { border-color:#00A86B; box-shadow:0 6px 18px rgba(0,168,107,.2); }
      .subj-pyq-links a.e:hover { border-color:#0EA5E9; box-shadow:0 6px 18px rgba(14,165,233,.2); }
      .subj-pyq-links .spl-new { margin-left:auto; background:linear-gradient(135deg,#EF4444,#F97316); color:#fff; font-size:0.62rem; font-weight:800; letter-spacing:1.5px; padding:0.18rem 0.5rem; border-radius:100px; animation:tsscSplBlink 1.15s ease-in-out infinite; }
      @keyframes tsscSplBlink { 0%,100%{opacity:1} 50%{opacity:.2} }
      @media (prefers-reduced-motion:reduce) { .subj-pyq-links .spl-new { animation:none; } }
    </style>
    <div style="font-family:'Rajdhani',sans-serif;font-weight:800;font-size:0.95rem;color:#1E293B;margin:0 0 0.55rem;">🧮 Practice one subject at a time — 25 Qs · 15 min per shift</div>
    <div class="subj-pyq-links">
      <a class="q" href="https://trickyssc.com/ssc-cgl-quant-previous-year-questions.html"><span style="font-size:1.2rem;">🧮</span>Quant Previous Year Questions<span class="spl-new">NEW</span></a>
      <a class="r" href="https://trickyssc.com/ssc-cgl-reasoning-previous-year-questions.html"><span style="font-size:1.2rem;">🧠</span>Reasoning Previous Year Questions<span class="spl-new">NEW</span></a>
      <a class="g" href="https://trickyssc.com/ssc-cgl-gk-previous-year-questions.html"><span style="font-size:1.2rem;">🌍</span>GK Previous Year Questions<span class="spl-new">NEW</span></a>
      <a class="e" href="https://trickyssc.com/ssc-cgl-english-previous-year-questions.html"><span style="font-size:1.2rem;">📖</span>English Previous Year Questions<span class="spl-new">NEW</span></a>
    </div>
    <!-- TSSC:SUBJECT-PYQ-LINKS:END -->
"""

MOCK_PROMO = r"""
<!-- TSSC:MOCK-PROMO:START -->
<style id="tsscMockPromoCSS">
/* TSSC-OFFERSPOPUP-V1 (2026-11-08) — the site-wide popup is now an offers board:
   SSC CGL Rs 49, SSC CHSL Rs 49, SSC GD Rs 49, CGL + CHSL combo Rs 79 and
   CHSL + GD combo Rs 79. Replaces TSSC-COMBOPOPUP-V1. Prices shown here are
   DISPLAY ONLY; what a buyer is charged comes from config/pricing. Rows that
   sell a series this browser already holds are hidden; single-exam rows that
   qualify for the add-on price link with ?upgrade=1. */
#tsscMP{position:fixed;inset:0;z-index:99999;display:none;align-items:center;justify-content:center;
  background:rgba(26,32,44,.5);backdrop-filter:blur(2px);padding:16px;}
#tsscMP.on{display:flex;animation:tsscMPin .22s ease-out;}
@keyframes tsscMPin{from{opacity:0}to{opacity:1}}
.tsscMP-box{position:relative;width:100%;max-width:410px;max-height:90vh;overflow-y:auto;overflow-x:hidden;
  border-radius:18px;background:#FFFFFF;border:1px solid #E2E8F0;text-align:center;
  box-shadow:0 12px 40px rgba(0,0,0,0.18);
  font-family:'Rajdhani',sans-serif;font-style:normal;color:#1A202C;
  animation:tsscMPup .26s cubic-bezier(.16,1,.3,1);}
.tsscMP-box *{font-style:normal;box-sizing:border-box;}
@keyframes tsscMPup{from{transform:translateY(12px);opacity:0}to{transform:none;opacity:1}}
.tsscMP-top{background:linear-gradient(135deg,#FF6B00,#FF8C38);color:#fff;
  padding:.62rem 2.6rem;font-weight:700;font-size:.86rem;letter-spacing:.5px;}
.tsscMP-x{position:absolute;top:8px;right:10px;width:30px;height:30px;border:0;border-radius:100px;
  background:rgba(255,255,255,.24);color:#fff;font-size:1rem;line-height:1;cursor:pointer;}
.tsscMP-x:hover{background:rgba(255,255,255,.42);}
.tsscMP-body{padding:.95rem 1rem 1.05rem;}
.tsscMP-clock{display:inline-block;margin:0 0 .55rem;padding:.26rem .8rem;border-radius:100px;
  background:#FEF2F2;border:1px solid #FECACA;color:#B91C1C;font-weight:700;font-size:.88rem;letter-spacing:.3px;}
.tsscMP-clock[hidden]{display:none;}
.tsscMP-eyebrow{font-weight:700;font-size:.8rem;letter-spacing:1.6px;color:#718096;margin:0;}
.tsscMP-big{font-family:'Baloo 2',sans-serif;font-weight:800;font-size:2.05rem;line-height:1.05;
  margin:.1rem 0 .15rem;color:#1A202C;}
.tsscMP-big span{color:#FF6B00;}
.tsscMP-kicker{font-weight:700;font-size:.95rem;color:#4A5568;margin:0 0 .75rem;line-height:1.3;}
.tsscMP-lbl{display:flex;align-items:center;gap:.5rem;margin:0 0 .45rem;font-weight:700;font-size:.78rem;
  letter-spacing:1.4px;color:#718096;text-transform:uppercase;}
.tsscMP-lbl::before,.tsscMP-lbl::after{content:"";flex:1;height:1px;background:#E2E8F0;}
.tsscMP-lbl[hidden]{display:none;}
/* TSSC-ALLPASS-V1 (2026-11-13) — Rs 99 All Mocks Pass row on top of the board:
   every existing + upcoming mock series for a year (grants 'all-mocks' plus each
   series key). Hidden from anyone who already holds a series (no double selling). */
.tsscMP-all{position:relative;display:flex;align-items:center;gap:.6rem;text-decoration:none;color:#fff;
  text-align:left;border-radius:14px;padding:.8rem .8rem .7rem;margin:.55rem 0 .8rem;
  background:linear-gradient(135deg,#1E1B4B,#4C1D95 55%,#9D174D);
  box-shadow:0 6px 18px rgba(76,29,149,.28);transition:transform .15s,box-shadow .15s;}
.tsscMP-all:hover{transform:translateY(-2px);box-shadow:0 10px 24px rgba(76,29,149,.36);}
.tsscMP-all[hidden]{display:none;}
.tsscMP-all .tag{position:absolute;top:-9px;left:12px;background:linear-gradient(120deg,#F59E0B,#FBBF24);color:#1A202C;
  border-radius:100px;padding:.05rem .55rem;font-weight:700;font-size:.68rem;letter-spacing:.8px;}
.tsscMP-all .who{flex:1;min-width:0;}
.tsscMP-all .nm{display:block;font-family:'Baloo 2',sans-serif;font-weight:800;font-size:1.15rem;line-height:1.15;color:#fff;}
.tsscMP-all .ct{display:block;font-weight:600;font-size:.82rem;color:#E9D5FF;line-height:1.25;margin-top:.1rem;}
.tsscMP-all .up{display:block;font-weight:700;font-size:.8rem;color:#FDE68A;line-height:1.25;margin-top:.2rem;}
.tsscMP-all .pr{text-align:right;flex:none;}
.tsscMP-all .was{display:block;font-weight:600;font-size:.82rem;color:#C4B5FD;text-decoration:line-through;line-height:1;}
.tsscMP-all .now{display:block;font-family:'Baloo 2',sans-serif;font-weight:800;font-size:1.85rem;line-height:1;color:#FDE68A;}
.tsscMP-all .sv{display:inline-block;margin-top:.15rem;background:#FDE68A;color:#4C1D95;border-radius:5px;
  padding:.05rem .4rem;font-weight:700;font-size:.72rem;letter-spacing:.3px;}
.tsscMP-sg.mts{background:#F0FDFA;border-color:#5EEAD4;} .tsscMP-sg.mts .n,.tsscMP-sg.mts .p{color:#0F766E;}
.tsscMP-sg.ntpc{background:#EFF6FF;border-color:#93C5FD;} .tsscMP-sg.ntpc .n,.tsscMP-sg.ntpc .p{color:#1D4ED8;}
.tsscMP-singles{flex-wrap:wrap} .tsscMP-singles .tsscMP-sg{flex:1 1 calc(50% - .4rem)}
/* TSSC-NTPCMAIN-V1 (2026-11-14) — RRB NTPC pass is a main row right under the All Mocks
   Pass so it is seen on the first screen; it no longer sits in the single-exam tiles. */
.tsscMP-cb.tsscMP-rail{background:linear-gradient(#fff,#fff) padding-box,linear-gradient(120deg,#1D4ED8,#0EA5E9) border-box;margin:.1rem 0 .8rem;}
.tsscMP-cb.tsscMP-rail:hover{box-shadow:0 8px 22px rgba(29,78,216,.2);}
.tsscMP-cb.tsscMP-rail .tag{background:linear-gradient(120deg,#1D4ED8,#0EA5E9);}
.tsscMP-cb.tsscMP-rail .nm{color:#1E3A8A;}
.tsscMP-cb.tsscMP-rail .now{color:#1D4ED8;}
.tsscMP-cb.tsscMP-rail .sv{background:#1D4ED8;}
/* TSSC-RAILMAIN-V1 (2026-11-22) — RRB Station Master and RRB NTPC Graduate banners on the first
   screen, right under the SSC CGL + SSC CHSL combo (their small tiles left "Explore all plans"). */
.tsscMP-cb.tsscMP-rb{margin:.8rem 0 .3rem;padding:.5rem .7rem .45rem;}
.tsscMP-cb.tsscMP-rb .nm{font-size:1rem;}
.tsscMP-cb.tsscMP-rb .now{font-size:1.45rem;}
.tsscMP-cb.tsscMP-rb.sm{background:linear-gradient(#fff,#fff) padding-box,linear-gradient(120deg,#0E7490,#06B6D4) border-box;}
.tsscMP-cb.tsscMP-rb.sm:hover{box-shadow:0 8px 22px rgba(14,116,144,.2);}
.tsscMP-cb.tsscMP-rb.sm .tag{background:linear-gradient(120deg,#0E7490,#06B6D4);}
.tsscMP-cb.tsscMP-rb.sm .nm{color:#164E63;}
.tsscMP-cb.tsscMP-rb.sm .now{color:#0E7490;}
.tsscMP-cb.tsscMP-rb.sm .sv{background:#0E7490;}
/* TSSC-SMBEST-V1 (2026-12-21) — Station Master: blinking BEST SELLER badge and mock count */
.tsscMP-cb.tsscMP-rb.sm .best,.tsscMP-cb.tsscMP-rb.sm .cnt{background:#DC2626;color:#fff;border-radius:100px;font-weight:700;
  white-space:nowrap;animation:tsscMPbest .7s ease-in-out infinite alternate;}
.tsscMP-cb.tsscMP-rb.sm .best{position:absolute;top:-11px;right:10px;padding:.1rem .6rem;font-size:.74rem;letter-spacing:.8px;}
.tsscMP-cb.tsscMP-rb.sm .cnt{display:inline-block;padding:.05rem .6rem;margin:.1rem 0 .12rem;font-size:.95rem;letter-spacing:.3px;}
@keyframes tsscMPbest{0%,30%{background:#DC2626;color:#fff;box-shadow:0 0 0 0 rgba(220,38,38,.55)}
  70%,100%{background:#FDE047;color:#7F1D1D;box-shadow:0 0 0 5px rgba(220,38,38,0)}}
@media(prefers-reduced-motion:reduce){.tsscMP-cb.tsscMP-rb.sm .best,.tsscMP-cb.tsscMP-rb.sm .cnt{animation:none}}
[data-mp-main] .tsscMP-rb + .tsscMP-singles,[data-mp-main] .tsscMP-rb ~ .tsscMP-singles{margin-top:.8rem;}
/* combo rows */
.tsscMP-cb{position:relative;display:flex;align-items:center;gap:.6rem;text-decoration:none;color:#1A202C;
  text-align:left;border-radius:12px;padding:.65rem .7rem .6rem;margin:0 0 .5rem;
  background:linear-gradient(#fff,#fff) padding-box,linear-gradient(120deg,#6D28D9,#DB2777,#F59E0B) border-box;
  border:2px solid transparent;transition:transform .15s,box-shadow .15s;}
.tsscMP-cb:hover{transform:translateY(-2px);box-shadow:0 8px 22px rgba(219,39,119,.18);}
.tsscMP-cb[hidden]{display:none;}
.tsscMP-cb .who{flex:1;min-width:0;}
.tsscMP-cb .nm{display:block;font-family:'Baloo 2',sans-serif;font-weight:800;font-size:1.08rem;line-height:1.15;}
.tsscMP-cb .nm i{color:#DB2777;font-weight:800;padding:0 .12rem;}
.tsscMP-cb .ct{display:block;font-weight:600;font-size:.82rem;color:#4A5568;line-height:1.25;margin-top:.1rem;}
.tsscMP-cb .pr{text-align:right;flex:none;}
.tsscMP-cb .was{display:block;font-weight:600;font-size:.82rem;color:#A0AEC0;text-decoration:line-through;line-height:1;}
.tsscMP-cb .now{display:block;font-family:'Baloo 2',sans-serif;font-weight:800;font-size:1.65rem;line-height:1;color:#00A86B;}
.tsscMP-cb .sv{display:inline-block;margin-top:.15rem;background:#00A86B;color:#fff;border-radius:5px;
  padding:.05rem .4rem;font-weight:700;font-size:.72rem;letter-spacing:.3px;}
.tsscMP-cb .tag{position:absolute;top:-9px;left:12px;background:linear-gradient(120deg,#6D28D9,#DB2777);color:#fff;
  border-radius:100px;padding:.05rem .55rem;font-weight:700;font-size:.68rem;letter-spacing:.8px;}
/* single-exam tiles */
.tsscMP-singles{display:flex;gap:.4rem;margin:0 0 .3rem;}
.tsscMP-sg{display:block;flex:1 1 0;min-width:0;text-decoration:none;border-radius:11px;padding:.5rem .3rem .45rem;text-align:center;
  border:1.5px solid #E2E8F0;background:#F8FAFC;color:#1A202C;transition:transform .15s,border-color .15s;}
.tsscMP-sg:hover{transform:translateY(-2px);}
.tsscMP-sg[hidden]{display:none;}
.tsscMP-sg .n{display:block;font-weight:700;font-size:.78rem;letter-spacing:.6px;}
.tsscMP-sg .c{display:block;font-weight:600;font-size:.76rem;color:#4A5568;line-height:1.2;}
.tsscMP-sg .p{display:block;margin-top:.15rem;font-family:'Baloo 2',sans-serif;font-weight:800;font-size:1.3rem;line-height:1.05;}
.tsscMP-sg.cgl{background:#EEF2FF;border-color:#A5B4FC;} .tsscMP-sg.cgl .n,.tsscMP-sg.cgl .p{color:#4338CA;}
.tsscMP-sg.chsl{background:#FFF7F0;border-color:#FDBA74;} .tsscMP-sg.chsl .n,.tsscMP-sg.chsl .p{color:#C2410C;}
.tsscMP-sg.gd{background:#FEF2F2;border-color:#FCA5A5;} .tsscMP-sg.gd .n,.tsscMP-sg.gd .p{color:#B91C1C;}
.tsscMP-sg.is-addon .p{font-family:'Rajdhani',sans-serif;font-size:.92rem;font-weight:700;padding:.2rem 0 .05rem;}
.tsscMP-band{background:linear-gradient(135deg,#FFF7F0,#FFEDD5);color:#CC5500;
  font-weight:700;font-size:.9rem;padding:.45rem .6rem;margin:.65rem -1rem .1rem;
  border-top:1px solid #FFEDD5;border-bottom:1px solid #FFEDD5;}
.tsscMP-free{font-size:.84rem;font-weight:600;color:#00875A;margin:.5rem 0 0;line-height:1.35;}
/* TSSC-SMALLPOP-V1 */
.tsscMP-box{max-width:380px;}
.tsscMP-big{font-size:1.7rem;}
.tsscMP-kicker{font-size:.86rem;margin-bottom:.9rem;}
[data-mp-main] .tsscMP-singles .tsscMP-sg{flex:1 1 0;}
.tsscMP-sg .c.t{font-weight:700;color:#1A202C;}
[data-mp-main] .tsscMP-all{padding-top:.75rem;padding-bottom:.6rem;margin-bottom:.85rem;}
[data-mp-main] .tsscMP-all .nm{font-size:1.08rem;}
[data-mp-main] .tsscMP-all .ct,[data-mp-main] .tsscMP-all .up{font-size:.78rem;}
[data-mp-main] .tsscMP-all .now{font-size:1.65rem;}
[data-mp-main][hidden],[data-mp-rest][hidden],.tsscMP-singles[hidden]{display:none;}
/* TSSC-MOREBTN-V2 (2026-11-22) — "Explore all plans" as a bold gradient button with a moving shine */
.tsscMP-more{display:block;position:relative;overflow:hidden;width:100%;margin:.7rem 0 0;padding:.6rem .8rem .55rem;
  border:0;border-radius:12px;cursor:pointer;text-align:center;font-family:inherit;
  background:linear-gradient(120deg,#6D28D9,#DB2777,#F59E0B,#DB2777,#6D28D9);background-size:300% 100%;
  box-shadow:0 6px 18px rgba(219,39,119,.32);transition:transform .15s,box-shadow .15s;
  animation:tsscMPflow 6s linear infinite;}
.tsscMP-more::after{content:"";position:absolute;top:0;bottom:0;left:-60%;width:45%;pointer-events:none;
  background:linear-gradient(100deg,transparent,rgba(255,255,255,.45),transparent);transform:skewX(-20deg);
  animation:tsscMPshine 2.8s ease-in-out infinite;}
.tsscMP-more:hover{transform:translateY(-2px) scale(1.01);box-shadow:0 10px 26px rgba(219,39,119,.42);}
.tsscMP-more:active{transform:scale(.98);}
.tsscMP-more[hidden]{display:none;}
.tsscMP-more[aria-expanded="true"]{animation:none;background-position:0 0;box-shadow:0 3px 10px rgba(109,40,217,.25);}
.tsscMP-more[aria-expanded="true"]::after{display:none;}
.tsscMP-more .t{display:block;font-family:'Baloo 2',sans-serif;font-weight:800;font-size:1.15rem;line-height:1.15;
  color:#fff;letter-spacing:.3px;text-shadow:0 1px 2px rgba(0,0,0,.18);}
.tsscMP-more .t b{display:inline-block;margin-left:.15rem;transition:transform .2s;}
.tsscMP-more[aria-expanded="true"] .t b{transform:rotate(180deg);}
.tsscMP-more .e{display:block;font-weight:700;font-size:.76rem;color:#FFF1F7;line-height:1.35;margin-top:.1rem;letter-spacing:.2px;}
@keyframes tsscMPflow{from{background-position:0 0}to{background-position:300% 0}}
@keyframes tsscMPshine{0%,55%{left:-60%}100%{left:130%}}
[data-mp-rest]{margin-top:1rem;}
[data-mp-rest] .tsscMP-singles .tsscMP-sg{flex:1 1 0;}
@media(max-width:360px){.tsscMP-big{font-size:1.75rem}.tsscMP-cb .nm{font-size:.98rem}.tsscMP-cb .now{font-size:1.45rem}
  .tsscMP-sg .p{font-size:1.15rem}}
@media(prefers-reduced-motion:reduce){#tsscMP.on,.tsscMP-box,.tsscMP-more{animation:none}.tsscMP-more::after{display:none}.tsscMP-cb,.tsscMP-sg,.tsscMP-more{transition:none}}
</style>

<div id="tsscMP" role="dialog" aria-modal="true" aria-labelledby="tsscMPh">
  <div class="tsscMP-box">
    <div class="tsscMP-top">&#127991;&#65039; MOCK TEST OFFERS</div>
    <button class="tsscMP-x" type="button" aria-label="Close">&times;</button>
    <div class="tsscMP-body">
      <div class="tsscMP-clock" data-mp-clock hidden></div>
      <h2 class="tsscMP-big" id="tsscMPh">Pick your <span>pass</span></h2>
      <div class="tsscMP-kicker">One payment &middot; full year &middot; Hindi &amp; English</div>

      <!-- TSSC-SMALLPOP-V1 (2026-11-21): the pop-up opens small with the All Mocks Pass (Rs 99) and the SSC CGL and SSC CHSL plans;
           every other plan sits behind "Explore all plans". A pass holder still sees only the upgrade row. -->
      <div data-mp-main>
      <a class="tsscMP-all" data-mp-grants="ssc-cgl-mocks ssc-chsl-mocks ssc-gd-mocks ssc-mts-mocks rrb-ntpc-mocks rrb-sm-mocks all-mocks" href="https://trickyssc.com/ssc-chsl-mock-test.html?pass=all">
        <span class="tag">&#11088; ALL ACCESS PASS</span>
        <span class="who">
          <span class="nm">All Mocks Pass &middot; 1 year</span>
          <span class="ct">1,035 mocks, some still being added: SSC CGL + CHSL + GD + MTS + RRB NTPC + NTPC UG + Station Master + Group D + UP Police Constable + UP Police SI</span>
          <span class="up">+ every new mock series added in the year</span>
        </span>
        <span class="pr"><span class="was">&#8377;294</span><span class="now">&#8377;99</span><span class="sv">1 YEAR</span></span>
      </a>
      <a class="tsscMP-cb" data-mp-grants="ssc-cgl-mocks ssc-chsl-mocks" href="https://trickyssc.com/ssc-chsl-mock-test.html?combo=1">
        <span class="tag">BEST VALUE &middot; COMBO</span>
        <span class="who">
          <span class="nm">SSC CGL <i>+</i> SSC CHSL</span>
          <span class="ct">270 mocks &middot; 150 CGL + 120 CHSL &middot; Tier 1 + Tier 2</span>
        </span>
        <span class="pr"><span class="was">&#8377;98</span><span class="now">&#8377;79</span><span class="sv">SAVE &#8377;19</span></span>
      </a>
      <!-- TSSC-RAILMAIN-V1 (2026-11-22): RRB Station Master, then RRB NTPC Graduate, under the CGL + CHSL combo -->
      <a class="tsscMP-cb tsscMP-rb sm" data-mp-grants="rrb-sm-mocks" href="https://trickyssc.com/rrb-station-master-mock-test.html">
        <span class="tag">&#128646; NEW &middot; RAILWAY</span>
        <span class="best">&#128293; BEST SELLER</span>
        <span class="who">
          <span class="nm">RRB Station Master</span>
          <span class="cnt">125 mocks</span>
          <span class="ct">100 Selection + 25 Topper Level</span>
        </span>
        <span class="pr"><span class="now">&#8377;49</span><span class="sv">1 YEAR</span></span>
      </a>
      <a class="tsscMP-cb tsscMP-rail tsscMP-rb" data-mp-grants="rrb-ntpc-mocks" href="https://trickyssc.com/rrb-ntpc-mock-test.html">
        <span class="tag">&#128646; RAILWAY &middot; GRADUATE LEVEL</span>
        <span class="who">
          <span class="nm">RRB NTPC Graduate</span>
          <span class="ct">100 mocks &middot; 60 CBT 1 + 40 CBT 2</span>
        </span>
        <span class="pr"><span class="now">&#8377;49</span><span class="sv">1 YEAR</span></span>
      </a>
      <div class="tsscMP-singles">
        <a class="tsscMP-sg cgl" data-mp-grants="ssc-cgl-mocks" data-mp-addon-if="ssc-chsl-mocks" href="https://trickyssc.com/ssc-cgl-mock-test.html">
          <span class="n">SSC CGL</span><span class="c">150 mocks</span><span class="c t">50 Tier 1 + 100 Tier 2</span><span class="p">&#8377;49</span>
        </a>
        <a class="tsscMP-sg chsl" data-mp-grants="ssc-chsl-mocks" data-mp-addon-if="ssc-cgl-mocks" href="https://trickyssc.com/ssc-chsl-mock-test.html">
          <span class="n">SSC CHSL</span><span class="c">120 mocks</span><span class="c t">80 Tier 1 + 40 Tier 2</span><span class="p">&#8377;49</span>
        </a>
      </div>
      </div>

      <button type="button" class="tsscMP-more" data-mp-more aria-expanded="false" aria-controls="tsscMPrest">
        <span class="t">&#127873; Explore all plans <b aria-hidden="true">&#9662;</b></span>
        <span class="e">SSC GD &middot; SSC MTS &middot; Railway combo</span>
      </button>
      <div id="tsscMPrest" data-mp-rest hidden>
      <!-- TSSC-NTPCMAIN-V1: RRB NTPC as a main row, seen without scrolling -->
      <!-- TSSC-RRBCOMBO-V1 (2026-11-18): the railway block — the 2-exam combo first, then each pass -->
      <a class="tsscMP-cb tsscMP-rail" data-mp-grants="rrb-ntpc-mocks rrb-sm-mocks" href="https://trickyssc.com/rrb-station-master-mock-test.html?combo=1" style="margin-bottom:.8rem">
        <span class="tag">&#128646; NEW &middot; RAILWAY COMBO</span>
        <span class="who">
          <span class="nm">RRB NTPC <i>+</i> Station Master</span>
          <span class="ct">235 mocks &middot; 110 NTPC + 125 Station Master</span>
        </span>
        <span class="pr"><span class="was">&#8377;98</span><span class="now">&#8377;79</span><span class="sv">SAVE &#8377;19</span></span>
      </a>
      <div class="tsscMP-lbl" data-mp-lbl="combo">&#128293; More combo offers</div>
      <a class="tsscMP-cb" data-mp-grants="ssc-chsl-mocks ssc-gd-mocks" href="https://trickyssc.com/ssc-gd-mock-test.html?combo=1">
        <span class="tag">NEW</span>
        <span class="who">
          <span class="nm">SSC CHSL <i>+</i> SSC GD</span>
          <span class="ct">180 mocks &middot; 120 CHSL + 60 GD</span>
        </span>
        <span class="pr"><span class="was">&#8377;98</span><span class="now">&#8377;79</span><span class="sv">SAVE &#8377;19</span></span>
      </a>
      <a class="tsscMP-cb" data-mp-grants="ssc-mts-mocks ssc-gd-mocks" href="https://trickyssc.com/ssc-mts-mock-test.html?combo=1">
        <span class="tag">NEW</span>
        <span class="who">
          <span class="nm">SSC MTS <i>+</i> SSC GD</span>
          <span class="ct">120 mocks &middot; 60 MTS + 60 GD</span>
        </span>
        <span class="pr"><span class="was">&#8377;98</span><span class="now">&#8377;79</span><span class="sv">SAVE &#8377;19</span></span>
      </a>

      <div class="tsscMP-lbl" data-mp-lbl="single">Single exam pass</div>
      <div class="tsscMP-singles">
        <a class="tsscMP-sg gd" data-mp-grants="ssc-gd-mocks" data-mp-addon-if="ssc-chsl-mocks" href="https://trickyssc.com/ssc-gd-mock-test.html">
          <span class="n">SSC GD</span><span class="c">60 mocks</span><span class="p">&#8377;49</span>
        </a>
        <a class="tsscMP-sg mts" data-mp-grants="ssc-mts-mocks" href="https://trickyssc.com/ssc-mts-mock-test.html">
          <span class="n">SSC MTS</span><span class="c">60 mocks</span><span class="p">&#8377;49</span>
        </a>
      </div>
      </div>

      <p class="tsscMP-free">Try first: CGL Mock 1&ndash;4 and CHSL Mock 1&ndash;2 are free</p>
    </div>
  </div>
</div>

<script>
(function(){
  var KEY='tsscComboPromoSeen', PAID='tssc_entitlement', DELAY=1500;
  var CHSL_T1_START=Date.parse('2026-11-30T00:00:00+05:30'),   // SSC CHSL 2026 Tier 1: 30 Nov - 31 Dec 2026
      CHSL_T1_END  =Date.parse('2027-01-01T00:00:00+05:30');
  var box=document.getElementById('tsscMP');
  if(!box) return;
  try{
    var p=localStorage.getItem(PAID);
    if(p && p!=='false' && p!=='null' && p!=='0') return;
  }catch(e){}
  // Once per browser session, shared across index / cgl-pyq / chsl-pyq.
  try{ if(sessionStorage.getItem(KEY)) return; }catch(e){}

  // What the mock pages found this session (TSSC-ENTCACHE-V2). No Firestore read here.
  var m=null;
  try{
    for(var i=0;i<sessionStorage.length;i++){
      var k=sessionStorage.key(i);
      if(k && k.indexOf('tssc_ent_v2_')===0){
        var o=JSON.parse(sessionStorage.getItem(k)||'null');
        if(o && o.m){ m=o.m; break; }
      }
    }
  }catch(e){}
  function owns(key){ return !!(m && m[key]===true); }

  // TSSC-OFFERSPOPUP-V1 — never sell a series this browser already holds;
  // single plans that qualify for the add-on price say so and open it.
  /* TSSC-UPGRADEONLY-V1 (2026-11-17) — a pass holder is shown only the upgrade to the All
     Mocks Pass (Rs 49 for 1 series held, Rs 20 for 2); 3 or more held: no popup. */
  var S5=['ssc-cgl-mocks','ssc-chsl-mocks','ssc-gd-mocks','ssc-mts-mocks','rrb-ntpc-mocks','rrb-ntpc-ug-mocks','rrb-sm-mocks','rrb-group-d-mocks','up-police-constable-mocks','up-police-si-mocks'], held=0;   /* TSSC-SYNC-V2: NTPC UG counted */
  for(var h5=0;h5<S5.length;h5++) if(owns(S5[h5])) held++;
  for(var u5=0;held && u5<S5.length;u5++) if(m[S5[u5]]===undefined) return;   /* saved before a newer course was added: not known yet, so no offer */
  if(owns('all-mocks') || held>=S5.length) return;   /* TSSC-SYNC-V2: 3+ held get the 2-series upgrade */
  var rows=box.querySelectorAll('[data-mp-grants]'), shown=0;
  for(var r=0;r<rows.length;r++){
    var el=rows[r], keys=(el.getAttribute('data-mp-grants')||'').split(' '), hit=false;
    /* TSSC-ALLUP-V1 — the All Mocks Pass row: Rs 99 for someone who holds nothing; for a
       pass holder it becomes the upgrade (they pay only the difference: 1 series held
       Rs 49, 2 held Rs 20 — display only, the charge comes from config/pricing);
       hidden for someone who already holds 3 or more series. */
    if(el.className.indexOf('tsscMP-all')!==-1){
      if(held>=S5.length){ el.hidden=true; continue; }
      if(held>0){
        var more=[49,20][Math.min(held,2)-1], set=function(c,t){ var x=el.querySelector(c); if(x) x.textContent=t; };
        set('.tag','\u2B50 UPGRADE FOR YOU');
        set('.nm','Upgrade to All Mocks Pass');
        set('.ct','You already hold '+(held===1?'a mock pass':held+' mock passes')+' \u2014 pay only the difference');
        set('.up','All SSC CGL, CHSL, GD, MTS, RRB NTPC, NTPC UG & Station Master mocks + every new series, for 1 year');
        set('.was','\u20B999'); set('.now','+\u20B9'+more); set('.sv','UPGRADE');
      }
      shown++; continue;
    }
    if(held>0){ el.hidden=true; continue; }               // TSSC-UPGRADEONLY-V1
    for(var q=0;q<keys.length;q++) if(keys[q] && owns(keys[q])) hit=true;
    if(hit){ el.hidden=true; continue; }
    shown++;
    var addIf=el.getAttribute('data-mp-addon-if');
    if(addIf && owns(addIf)){
      el.classList.add('is-addon');
      var pp=el.querySelector('.p'); if(pp) pp.textContent='Add-on price';
      el.href=el.href+(el.href.indexOf('?')===-1?'?':'&')+'upgrade=1';
    }
  }
  if(!shown) return;                                       // owns everything: nothing to sell
  var groups={combo:'[data-mp-rest] .tsscMP-cb:not(.tsscMP-rail)',single:'[data-mp-rest] .tsscMP-singles:not(.tsscMP-rails) .tsscMP-sg'};
  var rails=box.querySelector('.tsscMP-rails'); if(rails){ var rv=false, rk=rails.children; for(var r2=0;r2<rk.length;r2++) if(!rk[r2].hidden) rv=true; if(!rv) rails.hidden=true; }
  for(var g in groups){
    var lbl=box.querySelector('[data-mp-lbl="'+g+'"]'), any=false, els=box.querySelectorAll(groups[g]);
    for(var e2=0;e2<els.length;e2++) if(!els[e2].hidden) any=true;
    if(lbl && !any) lbl.hidden=true;
  }

  /* TSSC-SMALLPOP-V1 — small pop-up: CGL + CHSL plans, the rest opens under "Explore all plans".
     A pass holder (held>0) sees only the upgrade row, so for them the rest is open and the button is gone. */
  var mainEl=box.querySelector('[data-mp-main]'), restEl=box.querySelector('[data-mp-rest]'), moreBtn=box.querySelector('[data-mp-more]');
  function anyOn(root){ if(!root) return false; var a=root.querySelectorAll('[data-mp-grants]'); for(var i2=0;i2<a.length;i2++) if(!a[i2].hidden) return true; return false; }
  if(mainEl && restEl && moreBtn){
    var mainOn=anyOn(mainEl), restOn=anyOn(restEl);
    if(!mainOn) mainEl.hidden=true;
    var ms2=mainEl.querySelector('.tsscMP-singles'); if(ms2 && !anyOn(ms2)) ms2.hidden=true;
    if(held>0 || !mainOn){ restEl.hidden=!restOn; restEl.style.marginTop='0'; moreBtn.hidden=true; }
    else if(!restOn) moreBtn.hidden=true;
    moreBtn.addEventListener('click',function(){
      var open=restEl.hidden; restEl.hidden=!open; moreBtn.setAttribute('aria-expanded',open?'true':'false');
      var t=moreBtn.querySelector('.t'); if(t) t.firstChild.nodeValue=open?'Show fewer plans ':'\uD83C\uDF81 Explore all plans ';
      if(open){ try{ restEl.scrollIntoView({behavior:'smooth',block:'nearest'}); }catch(e){} }
    });
  }

  // Real countdown to the CHSL Tier 1 exam, not a fake offer timer.
  var clk=box.querySelector('[data-mp-clock]'), now=Date.now();
  if(clk){
    if(now<CHSL_T1_START){
      var d=Math.ceil((CHSL_T1_START-now)/86400000);
      clk.textContent='⏳ CHSL Tier 1 starts in '+d+(d===1?' day':' days');
      clk.hidden=false;
    } else if(now<CHSL_T1_END){
      clk.textContent='📝 CHSL Tier 1 is on — practise before your shift';
      clk.hidden=false;
    }
  }

  function close(){
    box.classList.remove('on');
    try{ sessionStorage.setItem(KEY,'1'); }catch(e){}
  }
  /* TSSC-PAID98-V1 — a pass holder who has already paid Rs 98 or more is not shown this popup */
  var p98=function(cb){ function go(){ try{ window.tsscPaid98().then(function(y){ if(!y) cb(); }, cb); }catch(e){ cb(); } } if(window.tsscPaid98){ go(); return; } var s=document.createElement('script'); s.src='/tssc-paid98.js'; s.onload=go; s.onerror=cb; document.head.appendChild(s); };
  /* TSSC-AICPOP-V2 — on the home page the All India Challenge pop-up comes first; this one opens when that
     one is closed (or is not shown today). If the challenge script never answers, open after 7 s anyway. */
  function openNow(){ box.classList.add('on'); }
  function openWhenFree(){
    if(!document.body.hasAttribute('data-aic-popup')){ setTimeout(openNow, DELAY); return; }
    var went=false;
    function go(){ if(went) return; went=true; setTimeout(openNow, 400); }
    window.addEventListener('tssc:aic-pop-done', go);
    if(window.__tsscAicPop==='none' || window.__tsscAicPop==='closed') go();
    setTimeout(function(){ if(!went && window.__tsscAicPop!=='open') go(); }, 7000);
  }
  if(held>0) p98(openWhenFree);
  else openWhenFree();
  box.querySelector('.tsscMP-x').addEventListener('click',close);
  box.addEventListener('click',function(e){ if(e.target===box) close(); });
  document.addEventListener('keydown',function(e){ if(e.key==='Escape') close(); });
  var links=box.querySelectorAll('a');
  for(var j=0;j<links.length;j++) links[j].addEventListener('click',function(){
    try{ sessionStorage.setItem(KEY,'1'); }catch(e){}
  });
})();
</script>
<!-- TSSC:MOCK-PROMO:END -->
"""


# ---------------------------------------------------------------------------
# 1. FETCH ALL PAPERS (with pagination)
# ---------------------------------------------------------------------------
def fetch_all_papers():
    papers = []
    page_token = None
    pages = 0
    while True:
        url = f"{REST_BASE}?pageSize=300&key={API_KEY}"
        if page_token:
            url += f"&pageToken={urllib.parse.quote(page_token)}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.load(resp)
        except urllib.error.HTTPError as e:
            sys.stderr.write(
                f"ERROR reading Firestore ({e.code}): {e.read().decode()[:300]}\n"
            )
            sys.exit(1)

        for doc in data.get("documents", []):
            fields = doc.get("fields", {})
            rec = {k: _unwrap(v) for k, v in fields.items()}
            papers.append(rec)

        page_token = data.get("nextPageToken")
        pages += 1
        if not page_token or pages > 20:  # safety cap
            break

    return papers


def _unwrap(value):
    """Convert a Firestore typed value into a plain Python value."""
    if "stringValue" in value:
        return value["stringValue"]
    if "integerValue" in value:
        return int(value["integerValue"])
    if "doubleValue" in value:
        return float(value["doubleValue"])
    if "booleanValue" in value:
        return value["booleanValue"]
    if "timestampValue" in value:
        return value["timestampValue"]
    if "nullValue" in value:
        return None
    return ""


# ---------------------------------------------------------------------------
# 2. ORGANIZE: merge EN/HI, group by year
# ---------------------------------------------------------------------------
# TSSC-HELDFIX: these two SSC CGL 2022 Tier II papers were uploaded with the wrong year.
# heldOn stays as stored (paperIds, test links and saved attempts use it); only the date
# shown on the page and the sort order use the real date.
HELD_FIX = {"2022-03-06": "2023-03-06", "2022-03-07": "2023-03-07",
            "2020-08-13": "2021-08-13", "2020-08-16": "2021-08-16"}   # CGL 2020 Tier I was held in August 2021


def real_date(held_on):
    return HELD_FIX.get(held_on, held_on)


def organize(papers):
    """
    Returns: { year: [ paper_group, ... ] } sorted newest year first,
    each paper_group sorted by (date desc, shift asc).
    A paper_group merges the EN and HI docs of the same paper.
    """
    # key that identifies "the same paper" regardless of language
    groups = {}
    for p in papers:
        if p.get("exam") != EXAM_FILTER:
            continue
        # TSSC:NO-PID-SKIP (2026-11-07) — a paper doc without paperId used to be
        # dropped here, so the page showed fewer papers than ssc-cgl.html (which
        # lists them anyway). test.html opens a paper by exam/year/tier/shift/
        # heldOn when paperId is absent, so keep it; skip only docs with no
        # shift and no date (nothing to identify or open).
        if not p.get("paperId") and not (p.get("shift") or p.get("heldOn")):
            continue

        key = (
            p.get("exam", ""),
            str(p.get("year", "")),
            p.get("tier", ""),
            p.get("shift", ""),
            p.get("heldOn", ""),
        )
        g = groups.setdefault(key, {
            "exam": p.get("exam", ""),
            "year": str(p.get("year", "")),
            "tier": p.get("tier", ""),
            "shift": p.get("shift", ""),
            "heldOn": p.get("heldOn", ""),
            "questionCount": p.get("questionCount", ""),
            "langs": {},  # 'en' -> paperId, 'hi' -> paperId
        })
        lang = (p.get("language") or "en").lower()
        g["langs"][lang] = p.get("paperId") or ""
        if p.get("questionCount"):
            g["questionCount"] = p.get("questionCount")

    # An old-pattern English paper is the same in both languages, so only its English version is listed: the
    # website and the app then open it directly, without asking for a language.
    for g in groups.values():
        if (old_t2(g) or ("",))[0] == "English Language" and "en" in g["langs"]:
            g["langs"].pop("hi", None)

    by_year = defaultdict(list)
    for g in groups.values():
        by_year[g["year"]].append(g)

    # sort within each year: newest date first, then shift ascending
    def shift_num(s):
        digits = "".join(ch for ch in str(s) if ch.isdigit())
        return int(digits) if digits else 0

    for yr in by_year:
        # newest date first; within the same date, shift ascending (1,2,3)
        by_year[yr].sort(
            key=lambda g: (real_date(g["heldOn"]), -shift_num(g["shift"])),
            reverse=True,
        )
        # the reverse=True above flips shift too; re-fix same-date ordering
        from itertools import groupby
        items = by_year[yr]
        fixed = []
        for _date, grp in groupby(items, key=lambda g: g["heldOn"]):
            same = list(grp)
            same.sort(key=lambda g: (shift_num(g["shift"]), str(g["shift"]).lower() != "quant"))  # 1,2,3 ascending; Quant before English
            fixed.extend(same)
        by_year[yr] = fixed

    # years newest first
    ordered = dict(
        sorted(by_year.items(), key=lambda kv: kv[0], reverse=True)
    )
    return ordered


# ---------------------------------------------------------------------------
# 3. URL + LABEL HELPERS
# ---------------------------------------------------------------------------
# TSSC-T2OLD-V1 (2026-12-22): Tier II papers of CGL 2019-2021 were one 2-hour paper per subject, 200 marks
# each. batch-uploader.html writes the subject ("Quant" / "English") where other papers have the shift.
T2_OLD = {"quant": ("Quantitative Aptitude", 100), "english": ("English Language", 200)}


def old_t2(group):
    """(name, questions) for an old-pattern Tier II paper, else None."""
    if group.get("exam") != "ssc-cgl" or not _is_tier2(group.get("tier", "")):
        return None
    return T2_OLD.get(str(group.get("shift", "")).strip().lower())


def test_url(group, lang):
    pid = group["langs"][lang]
    parts = {
        "exam": group["exam"],
        "year": group["year"],
        "tier": group["tier"],
        "shift": group["shift"],
        "heldOn": group["heldOn"],
        "lang": lang,
    }
    if pid:  # omitted when the doc has no paperId, same as ssc-cgl.html
        parts["paperId"] = pid
    qs = "&".join(
        f"{k}={urllib.parse.quote(str(v))}" for k, v in parts.items()
    )
    # Tier II papers run on a different engine, matching the live site.
    tv = str(group.get("tier", "")).lower()
    is_t2 = not (
        "tier1" in tv or "tier-1" in tv or tv == "tier i"
        or "paper1" in tv or "paper-1" in tv or tv == "paper i"
    )
    engine = "test-tier2.html" if is_t2 else "test.html"
    return f"{SITE}/{engine}?{qs}"


def pretty_date(held_on):
    # held_on like "2025-09-24"
    held_on = real_date(held_on)
    try:
        y, m, d = held_on.split("-")
        return f"{int(d)} {MONTHS.get(m, m)} {y}"
    except Exception:
        return held_on


def tier_label(tier):
    t = str(tier).lower()
    if "2" in t or "ii" in t:
        return "Tier II"
    return "Tier I"


# ---------------------------------------------------------------------------
# SHIFT-WISE QUESTION-PAPER PAGES (pyq/ folder)  — added 2026-11-06
# ---------------------------------------------------------------------------
# Some Tier I shifts also have a static HTML question-paper page in pyq/,
# e.g. pyq/ssc-cgl-12-september-2025-shift-1.html. When one exists for a
# paper, its row on ssc-cgl-pyq.html gets a visible "View Paper" link and
# its ItemList entry points to that page, so Google can find and rank it.
# Both name styles are recognised:
#   ssc-cgl-12-september-2025-shift-1.html
#   ssc-cgl-2026-tier-1-12-november-shift-1.html
# Tier II pages (name contains "tier-2") are ignored here.
PYQ_PAGE_DIR = "pyq"
_MONTH_NUM = {v.lower(): k for k, v in MONTHS.items()}


def find_shift_pages():
    """Return {(heldOn 'YYYY-MM-DD', shift number): 'pyq/<file>.html'}."""
    import os
    found = {}
    if not os.path.isdir(PYQ_PAGE_DIR):
        return found
    month_re = "|".join(_MONTH_NUM)
    for name in sorted(os.listdir(PYQ_PAGE_DIR)):
        low = name.lower()
        if not (low.startswith("ssc-cgl-") and low.endswith(".html")):
            continue
        if "tier-2" in low or "tier-ii" in low:
            continue
        m = re.search(rf"(\d{{1,2}})-({month_re})(?:-(\d{{4}}))?-shift-(\d+)\.html$", low)
        if not m:
            continue
        year = m.group(3)
        if not year:
            y = re.search(r"-(20\d\d)-", low)
            if not y:
                continue
            year = y.group(1)
        held = f"{year}-{_MONTH_NUM[m.group(2)]}-{int(m.group(1)):02d}"
        found[(held, int(m.group(4)))] = f"{PYQ_PAGE_DIR}/{name}"
    return found


def _shift_num(shift):
    m = re.search(r"(\d+)", str(shift))
    return int(m.group(1)) if m else 0


def latest_tier1_year(ordered):
    """Newest year that has at least one Tier I paper (e.g. '2026')."""
    for y, groups in ordered.items():  # already newest first
        if any(not _is_tier2(g["tier"]) for g in groups):
            return y
    return next(iter(ordered), "")


# ---------------------------------------------------------------------------
# 4. RENDER HTML
# ---------------------------------------------------------------------------
def render(ordered):
    total_papers = sum(len(v) for v in ordered.values())
    updated = datetime.datetime.utcnow().strftime("%d %b %Y")

    # Newest Tier I year drives the title, H1, description and FAQ, so the page
    # targets "SSC CGL <year> Tier 1 papers" and moves on to the next year by
    # itself as soon as that year's first Tier I paper is uploaded.
    LY = latest_tier1_year(ordered)
    year_keys_all = [y for y in ordered if str(y).isdigit()]
    oldest_year = min(year_keys_all) if year_keys_all else LY
    shift_pages = find_shift_pages()

    def page_for(g):
        """pyq/ question-paper page for this Tier I paper, or ''."""
        if _is_tier2(g["tier"]) or not g.get("heldOn"):
            return ""
        return shift_pages.get((g["heldOn"], _shift_num(g["shift"])), "")

    YEAR_COLORS = ['#FF6B00', '#6366F1', '#00A86B', '#0EA5E9',
                   '#E11D48', '#F59E0B', '#8B5CF6', '#10B981']

    def is_tier2(t):
        v = str(t).lower()
        return not (
            'tier1' in v or 'tier-1' in v or v == 'tier i'
            or 'paper1' in v or 'paper-1' in v or v == 'paper i'
        )

    tier1, tier2 = {}, {}
    for y, groups in ordered.items():
        g1 = [g for g in groups if not is_tier2(g["tier"])]
        g2 = [g for g in groups if is_tier2(g["tier"])]
        if g1:
            tier1[y] = g1
        if g2:
            tier2[y] = g2

    def shift_badge(shift):
        m = re.search(r'Shift[- ]?(\d+)', str(shift), re.I)
        if m:
            return (f'<span style="display:inline-flex;align-items:center;'
                    f'justify-content:center;width:20px;height:20px;'
                    f'border-radius:5px;background:#F1F5F9;'
                    f"font-family:'Rajdhani',sans-serif;font-weight:700;"
                    f'font-size:0.7rem;color:#475569;">S{m.group(1)}</span>')
        if shift:
            return (f'<span style="background:#F1F5F9;border-radius:5px;'
                    f"padding:0.1rem 0.35rem;font-family:'Rajdhani',sans-serif;"
                    f'font-weight:700;font-size:0.7rem;color:#475569;">'
                    f'{html.escape(str(shift))}</span>')
        return ''

    def render_tier(tier_map, tier_label, tier_id):
        """Build the year-grouped cards for one tier, matching the live design."""
        if not tier_map:
            return ('<div style="text-align:center;padding:3rem;background:white;'
                    'border-radius:16px;border:1px solid #E2E8F0;color:#718096;">'
                    '<div style="font-size:2rem;margin-bottom:0.5rem;">📭</div>'
                    '<div style="font-weight:700;margin-bottom:0.25rem;">'
                    'Coming Soon</div>'
                    '<div style="font-size:0.85rem;">Papers will appear here as '
                    'they are added.</div></div>')

        is_t2 = (tier_id == 't2')
        time_label = '135 min' if is_t2 else '60 min'
        marks_label = '390 marks' if is_t2 else '200 marks'

        year_keys = list(tier_map.keys())  # already sorted newest-first
        blocks = []
        for yi, year in enumerate(year_keys):
            accent = YEAR_COLORS[yi % len(YEAR_COLORS)]
            groups = tier_map[year]
            ycount = len(groups)

            rows = []
            for pi, g in enumerate(groups):
                shift = g["shift"] or ''
                shift_disp = shift if shift else 'Full Paper'
                old = old_t2(g)   # TSSC-T2OLD-V1
                if old:
                    shift_disp = old[0]
                row_time = '120 min' if old else time_label
                row_marks = '200 marks' if old else marks_label
                qc = g.get("questionCount") or (150 if is_t2 else 100)
                date_label = pretty_date(g["heldOn"]) if g["heldOn"] else ''
                is_last = (pi == len(groups) - 1)
                border_bottom = '' if is_last else 'border-bottom:1px solid #F1F5F9;'

                # language buttons — direct links (static, crawlable)
                # Unique id for this paper's language-chooser entry
                pick_id = re.sub(r'[^a-zA-Z0-9_-]', '_',
                                 f"{g['exam']}-{tier_id}-{year}-{g['shift']}-{g['heldOn']}")
                url_en = test_url(g, "en") if "en" in g["langs"] else ""
                url_hi = test_url(g, "hi") if "hi" in g["langs"] else ""
                pid_en = g["langs"].get("en", "")
                pid_hi = g["langs"].get("hi", "")
                pick_title = f"SSC CGL {tier_label} {year}"
                if shift:
                    pick_title += f" · {shift}"
                if date_label:
                    pick_title += f" · {date_label}"

                # Register this paper for the overlay (data-* attributes read by JS)
                reg = (
                    f'data-pick="{html.escape(pick_id)}" '
                    f'data-en="{html.escape(url_en)}" '
                    f'data-hi="{html.escape(url_hi)}" '
                    f'data-pid-en="{html.escape(pid_en)}" '
                    f'data-pid-hi="{html.escape(pid_hi)}" '
                    f'data-title="{html.escape(pick_title)}"'
                )

                # Visible "Attempt Test" button → opens language overlay.
                # Hidden crawlable <a> links keep the test URLs in the static
                # HTML so Google can still discover every paper.
                attempt_btn = (
                    f'<button class="pyq-attempt-btn" {reg} '
                    f'onclick="openLangChooser(this)" '
                    f'style="display:inline-flex;align-items:center;gap:0.35rem;'
                    f'background:linear-gradient(135deg,#FF6B00,#FF8C38);color:#fff;'
                    f'border:none;padding:0.55rem 1.05rem;border-radius:9px;'
                    f"font-family:'Rajdhani',sans-serif;font-weight:700;"
                    f'font-size:0.85rem;cursor:pointer;white-space:nowrap;'
                    f'box-shadow:0 3px 10px rgba(255,107,0,0.25);">'
                    f'▶ Attempt Test</button>'
                )
                hidden_links = ''
                if url_en:
                    hidden_links += f'<a href="{html.escape(url_en)}" style="display:none" aria-hidden="true" tabindex="-1">English</a>'
                if url_hi:
                    hidden_links += f'<a href="{html.escape(url_hi)}" style="display:none" aria-hidden="true" tabindex="-1">हिंदी</a>'

                # Attempted pill — JS flips it to "Attempted" after auth+sync.
                pill = (
                    f'<span class="attempt-pill todo" data-pill="{html.escape(pick_id)}">'
                    f'○ Not Attempted</span>'
                )
                # Visible link to the shift's static question-paper page, when
                # one exists in pyq/ (see find_shift_pages).
                paper_page = '' if is_t2 else page_for(g)
                view_link = ''
                if paper_page:
                    vl_title = f"SSC CGL {year} Tier 1 {shift} {date_label} question paper".strip()
                    view_link = (
                        f'<a href="{SITE}/{html.escape(paper_page)}" '
                        f'title="{html.escape(vl_title)}" '
                        f'style="display:inline-flex;align-items:center;gap:0.3rem;'
                        f'background:#fff;color:#FF6B00;border:1.5px solid #FFD2B0;'
                        f'padding:0.48rem 0.8rem;border-radius:9px;'
                        f"font-family:'Rajdhani',sans-serif;font-weight:700;"
                        f'font-size:0.82rem;white-space:nowrap;text-decoration:none;">'
                        f'📄 View Paper</a>'
                    )
                btns_html = view_link + attempt_btn + hidden_links

                rows.append(f"""
            <div style="display:flex;align-items:center;justify-content:space-between;gap:0.6rem;padding:0.85rem 1.1rem;{border_bottom}background:white;">
              <div style="display:flex;align-items:center;gap:0.7rem;min-width:0;">
                <div style="min-width:0;">
                  <div style="display:flex;align-items:center;gap:0.45rem;flex-wrap:wrap;">
                    <span style="font-family:'Rajdhani',sans-serif;font-weight:700;font-size:0.95rem;color:#1A202C;">{html.escape(shift_disp)}</span>
                    {shift_badge('Old pattern' if old else shift)}
                    {f'<span style="font-size:0.82rem;color:#475569;">{html.escape(date_label)}</span>' if date_label else ''}
                  </div>
                  <div style="display:flex;align-items:center;gap:0.5rem;margin-top:0.2rem;flex-wrap:wrap;">
                    <span style="font-size:0.72rem;color:#94A3B8;">📝 {qc} Qs</span>
                    <span style="font-size:0.72rem;color:#94A3B8;">·</span>
                    <span style="font-size:0.72rem;color:#94A3B8;">⏱ {row_time}</span>
                    <span style="font-size:0.72rem;color:#94A3B8;">·</span>
                    <span style="font-size:0.72rem;color:#94A3B8;">{row_marks}</span>
                    {pill}
                  </div>
                </div>
              </div>
              <div class="pyq-btns{' has-view' if view_link else ''}" style="display:flex;align-items:center;gap:0.4rem;flex-shrink:0;flex-wrap:wrap;justify-content:flex-end;">{btns_html}</div>
            </div>""")

            # Newest year opens by default; older years start collapsed.
            open_attr = ' open' if yi == 0 else ''

            # Tier I years get a real <h3> ("SSC CGL 2026 Tier 1 Question Papers")
            # and a one-line intro, so each year can rank for "ssc cgl <year>
            # tier 1 paper". Tier II keeps a plain <span>: on this page the
            # Tier II pane deliberately carries no Tier II headings (that intent
            # belongs to ssc-cgl-tier-2-pyq.html, which reuses this markup).
            if is_t2:
                title_html = f'<span class="yr-title">SSC CGL {tier_label} {year}</span>'
                intro_html = ''
            else:
                title_html = f'<h3 class="yr-title">SSC CGL {year} Tier 1 Question Papers</h3>'
                dates = sorted(g["heldOn"] for g in groups if g.get("heldOn"))
                held = ''
                if dates:
                    d0, d1 = pretty_date(dates[0]), pretty_date(dates[-1])
                    held = f' (held {d0})' if d0 == d1 else f' (held {d0} – {d1})'
                n_shift = f"{ycount} shift-wise paper{'s' if ycount != 1 else ''}"
                intro_html = (
                    f'<p class="yr-intro">{n_shift} from SSC CGL {year} Tier 1{html.escape(held)}, '
                    f'free to attempt online in English &amp; Hindi with answer key and '
                    f'step-by-step solutions.</p>'
                )
                # TSSC:YR-ADDING (2026-11-07) — newest Tier I year only: tell
                # visitors more shifts of this exam are still being uploaded.
                # Moves to the next year by itself once that year's papers land.
                if yi == 0:
                    intro_html = (
                        f'<div class="yr-adding"><span class="yr-adding-dot" aria-hidden="true"></span>'
                        f'<span><b>Papers are being added regularly</b> &middot; more SSC CGL {year} '
                        f'Tier 1 shifts are uploaded as they are ready. Check back soon.</span></div>'
                    ) + intro_html
            blocks.append(f"""
        <details class="yr-acc"{open_attr}>
          <summary class="yr-head">
            <span class="yr-badge" style="background:{accent};">{year}</span>
            {title_html}
            <span class="yr-count">{ycount} test{'s' if ycount != 1 else ''}</span>
            <span class="yr-chev" aria-hidden="true">▾</span>
          </summary>
          <div class="yr-body" style="border-left:3px solid {accent};">{intro_html}{''.join(rows)}</div>
        </details>""")
        return "".join(blocks)

    t1_html = render_tier(tier1, "Tier I", "t1")
    t2_html = render_tier(tier2, "Tier II", "t2")

    t1_count = sum(len(v) for v in tier1.values())
    t2_count = sum(len(v) for v in tier2.values())

    # ---- schema for SEO ----
    # Tier I first (newest year first), then Tier II. Each name states the exam
    # year and tier; when a paper was held in a later calendar year than its
    # exam year (e.g. CGL 2025 Tier 2 held on 19 January 2026) the date is
    # shown as "held …" so it is never read as a 2026 paper. Papers that have
    # a static question-paper page in pyq/ point to that page.
    item_list = []
    pos = 1
    for want_t2 in (False, True):
        for y, groups in ordered.items():
            for g in groups:
                if _is_tier2(g["tier"]) != want_t2:
                    continue
                lang = "en" if "en" in g["langs"] else next(iter(g["langs"]))
                tnum = "Tier 2" if want_t2 else "Tier 1"
                date_txt = pretty_date(g["heldOn"]) if g.get("heldOn") else ""
                held_year = str(real_date(g.get("heldOn", "")))[:4]
                if date_txt and held_year and held_year != str(y):
                    date_txt = f"(held {date_txt})"
                name = " ".join(p for p in (f"SSC CGL {y} {tnum}", date_txt,
                                            str(g["shift"] or "")) if p)
                pp = page_for(g)
                item_list.append({
                    "@type": "ListItem",
                    "position": pos,
                    "name": f"{name} — {'Question Paper' if pp else 'Free Online Test'}",
                    "url": f"{SITE}/{pp}" if pp else test_url(g, lang),
                })
                pos += 1

    itemlist_schema = {
        "@context": "https://schema.org", "@type": "ItemList",
        "name": f"SSC CGL {LY} Tier 1 Papers & Previous Year Question Papers — Free Online Tests",
        "numberOfItems": total_papers, "itemListElement": item_list,
    }

    # FAQ — one list feeds both the FAQPage schema and the visible FAQ, so the
    # two always match. The first two questions follow the newest Tier I year.
    ly_pages = any(k[0].startswith(f"{LY}-") for k in shift_pages)
    faqs = [
        (f"Where can I get the SSC CGL {LY} Tier 1 question paper?",
         f"All SSC CGL {LY} Tier 1 question papers on TrickySSC are on this page, shift-wise, "
         f"in the \"SSC CGL {LY} Tier 1 Question Papers\" section at the top of the list. "
         f"Attempt any shift free online in English or Hindi"
         + (", or open the full question paper for the shifts marked View Paper." if ly_pages else ".")),
        (f"Is the SSC CGL {LY} Tier 1 answer key available?",
         f"Yes. Every SSC CGL {LY} Tier 1 paper on TrickySSC comes with the correct answer key "
         f"and step-by-step solutions for each question, shown as soon as you submit the test."),
        ("Are SSC CGL previous year papers free on TrickySSC?",
         "Yes. All SSC CGL Tier 1 previous year question papers (PYQ) on TrickySSC are completely free to attempt online. No payment or subscription is required."),
        ("Can I attempt SSC CGL PYQ papers in Hindi and English?",
         "Yes. Every SSC CGL previous year paper is available in both English and Hindi. You can choose your preferred language before starting the test."),
        ("Do the SSC CGL PYQ tests include answer keys and solutions?",
         "Yes. Each paper comes with the correct answer key and step-by-step solutions so you can review every question after submitting the test."),
        ("Which SSC CGL years are available for practice?",
         f"TrickySSC provides shift-wise SSC CGL previous year papers from {oldest_year} to {LY}, "
         f"including the latest SSC CGL {LY} Tier 1 exam shifts, added regularly as new papers are processed."),
        ("Is the test interface similar to the real SSC CGL exam?",
         "Yes. The online test engine mirrors the real SSC CGL exam pattern with sectional layout, a question palette, a timer, and negative marking, so you practice in exam-like conditions."),
        ("Are SSC CGL PYQ tests free?",
         "Yes. Every SSC CGL PYQ test on TrickySSC is completely free to attempt online — no payment, subscription, or hidden charges."),
        ("Where can I attempt SSC CGL PYQ tests online?",
         "You can attempt SSC CGL PYQ tests online at TrickySSC (trickyssc.com). Shift-wise Tier I and Tier II previous year papers are available in a real exam-like interface with timer and solutions."),
        ("Which website provides free SSC CGL previous year paper tests?",
         "TrickySSC provides free SSC CGL previous year paper tests online, shift-wise, in both English and Hindi, with answer keys and step-by-step solutions for every question."),
    ]
    faq_schema = {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faqs
        ],
    }

    faq_items = "".join(
        f'\n        <details style="background:#fff;border:1px solid #E2E8F0;border-radius:11px;'
        f'padding:0.85rem 1.1rem;margin-bottom:0.6rem;"><summary style="cursor:pointer;'
        f'font-weight:700;font-size:0.92rem;color:#1A202C;">{html.escape(q)}</summary>'
        f'<p style="color:#4A5568;margin:0.6rem 0 0;font-size:0.88rem;">{html.escape(a)}</p></details>'
        for q, a in faqs
    )
    faq_visible = f"""
      <div style="margin-top:2rem;">
        <h2 style="font-family:'Rajdhani',sans-serif;font-weight:800;font-size:1.25rem;color:#1A202C;margin:0 0 0.8rem;display:flex;align-items:center;gap:0.5rem;"><span style="display:inline-block;width:3px;height:18px;background:linear-gradient(180deg,#FF6B00,#FF8C38);border-radius:2px;"></span>Frequently Asked Questions</h2>{faq_items}
      </div>"""

    seo_content = f"""
    <div style="margin-top:2rem;">
      <h2 style="font-family:'Rajdhani',sans-serif;font-weight:800;font-size:1.25rem;color:#1A202C;margin:0 0 0.8rem;display:flex;align-items:center;gap:0.5rem;"><span style="display:inline-block;width:3px;height:18px;background:linear-gradient(180deg,#FF6B00,#FF8C38);border-radius:2px;"></span>Free SSC CGL PYQ Tests</h2>
      <p style="color:#4A5568;margin:0;font-size:0.9rem;line-height:1.6;">All SSC CGL PYQ tests on TrickySSC are completely free. You can attempt every previous year paper online without downloading PDFs. Each test follows the actual SSC CGL exam pattern and includes detailed solutions.</p>
    </div>

    <div style="margin-top:2rem;">
      <h2 style="font-family:'Rajdhani',sans-serif;font-weight:800;font-size:1.25rem;color:#1A202C;margin:0 0 0.8rem;display:flex;align-items:center;gap:0.5rem;"><span style="display:inline-block;width:3px;height:18px;background:linear-gradient(180deg,#FF6B00,#FF8C38);border-radius:2px;"></span>What is SSC CGL?</h2>
      <p style="color:#4A5568;margin:0 0 0.7rem;font-size:0.9rem;line-height:1.6;">SSC CGL (Staff Selection Commission Combined Graduate Level Examination) is one of India's most prestigious government recruitment examinations. Conducted annually by the Staff Selection Commission (SSC), the exam recruits candidates for various Group B and Group C posts in central government ministries, departments, constitutional bodies, and organizations.</p>
      <p style="color:#4A5568;margin:0 0 0.7rem;font-size:0.9rem;line-height:1.6;">Through SSC CGL, candidates can secure highly sought-after posts such as Income Tax Inspector, Assistant Section Officer (ASO), Examiner, Preventive Officer, Central Excise Inspector, Auditor, Accountant, Tax Assistant, Divisional Accountant, and several other government positions. Due to excellent career growth, job security, government benefits, and attractive salary packages, SSC CGL attracts lakhs of aspirants every year.</p>
      <p style="color:#4A5568;margin:0;font-size:0.9rem;line-height:1.6;">Success in SSC CGL requires strong conceptual understanding, speed, accuracy, and continuous practice through previous year papers and mock tests. TrickySSC helps aspirants prepare effectively through SSC CGL Previous Year Papers, <a href="{SITE}/ssc-cgl-mock-test" style="color:#FF6B00;font-weight:600;">online mock tests</a>, chapter-wise practice tests, detailed solutions, and exam-oriented resources.</p>
    </div>

    <div style="margin-top:2rem;">
      <h2 style="font-family:'Rajdhani',sans-serif;font-weight:800;font-size:1.25rem;color:#1A202C;margin:0 0 0.8rem;display:flex;align-items:center;gap:0.5rem;"><span style="display:inline-block;width:3px;height:18px;background:linear-gradient(180deg,#FF6B00,#FF8C38);border-radius:2px;"></span>SSC CGL Previous Year Papers Online Test</h2>
      <p style="color:#4A5568;margin:0 0 0.7rem;font-size:0.9rem;line-height:1.6;">SSC CGL Previous Year Papers are among the most reliable resources for exam preparation. They provide direct insight into the actual exam pattern, difficulty level, question trends, and frequently asked concepts. Unlike random practice questions, PYQs help candidates understand exactly how SSC frames questions and what topics are repeatedly tested.</p>
      <p style="color:#4A5568;margin:0 0 0.7rem;font-size:0.9rem;line-height:1.6;">At TrickySSC, candidates can attempt SSC CGL Previous Year Papers online in a real exam-like environment. Instead of downloading PDFs and manually evaluating answers, aspirants can practice complete shift-wise papers, track performance, analyze mistakes, and improve speed through online testing.</p>
      <p style="color:#4A5568;margin:0 0 0.7rem;font-size:0.9rem;line-height:1.6;">Our SSC CGL PYQ Test Series includes papers from multiple years and examination shifts. Each paper follows the actual SSC pattern and helps candidates gain familiarity with Quantitative Aptitude, General Intelligence &amp; Reasoning, English Language, and General Awareness questions asked in recent examinations.</p>
      <p style="color:#4A5568;margin:0 0 0.5rem;font-size:0.9rem;line-height:1.6;">Regular practice of SSC CGL Previous Year Papers helps candidates:</p>
      <ul style="color:#4A5568;font-size:0.9rem;line-height:1.7;margin:0 0 0.7rem 1.2rem;padding:0;">
        <li>Understand actual SSC exam difficulty.</li>
        <li>Identify important and recurring concepts.</li>
        <li>Improve question selection strategy.</li>
        <li>Develop effective time management skills.</li>
        <li>Increase accuracy and confidence.</li>
        <li>Strengthen weak areas through repeated practice.</li>
        <li>Improve overall exam readiness.</li>
      </ul>
      <p style="color:#4A5568;margin:0;font-size:0.9rem;line-height:1.6;">Candidates preparing for SSC CGL Tier I and Tier II should make previous year paper practice a regular part of their preparation strategy.</p>
    </div>

    <div style="margin-top:2rem;">
      <h2 style="font-family:'Rajdhani',sans-serif;font-weight:800;font-size:1.25rem;color:#1A202C;margin:0 0 0.8rem;display:flex;align-items:center;gap:0.5rem;"><span style="display:inline-block;width:3px;height:18px;background:linear-gradient(180deg,#FF6B00,#FF8C38);border-radius:2px;"></span>Why Solve SSC CGL Previous Year Papers?</h2>
      <p style="color:#4A5568;margin:0 0 0.7rem;font-size:0.9rem;line-height:1.6;">SSC CGL Previous Year Papers offer a clear understanding of what candidates can expect in the actual examination. Since these papers contain real questions asked by SSC, they provide the most authentic preparation experience available.</p>
      <p style="color:#4A5568;margin:0 0 0.5rem;font-size:0.9rem;line-height:1.6;">Benefits of solving SSC CGL PYQs include:</p>
      <ul style="color:#4A5568;font-size:0.9rem;line-height:1.7;margin:0 0 0.7rem 1.2rem;padding:0;">
        <li>Understanding the latest exam pattern.</li>
        <li>Recognizing important and recurring topics.</li>
        <li>Learning exam-oriented solving techniques.</li>
        <li>Improving speed and accuracy.</li>
        <li>Building confidence before the examination.</li>
        <li>Identifying strengths and weaknesses.</li>
        <li>Practicing under actual exam conditions.</li>
        <li>Reducing examination anxiety through familiarity.</li>
      </ul>
      <p style="color:#4A5568;margin:0;font-size:0.9rem;line-height:1.6;">Many successful SSC candidates consider previous year paper practice one of the most important factors behind their success.</p>
    </div>

    <div style="margin-top:2rem;">
      <h2 style="font-family:'Rajdhani',sans-serif;font-weight:800;font-size:1.25rem;color:#1A202C;margin:0 0 0.8rem;display:flex;align-items:center;gap:0.5rem;"><span style="display:inline-block;width:3px;height:18px;background:linear-gradient(180deg,#FF6B00,#FF8C38);border-radius:2px;"></span>SSC CGL Exam Pattern</h2>
      <h3 style="font-family:'Rajdhani',sans-serif;font-weight:700;font-size:1.02rem;color:#0F4C81;margin:0 0 0.5rem;">Tier I Examination</h3>
      <div style="overflow-x:auto;margin:0 0 0.8rem;-webkit-overflow-scrolling:touch;">
        <table style="width:100%;border-collapse:collapse;min-width:420px;font-size:0.86rem;color:#334155;">
          <thead>
            <tr>
              <th style="background:linear-gradient(135deg,#FF6B00,#FF8C38);color:#fff;font-family:'Rajdhani',sans-serif;font-weight:700;border:1px solid #FF8C38;padding:0.55rem 0.7rem;text-align:left;">Subject</th>
              <th style="background:linear-gradient(135deg,#FF6B00,#FF8C38);color:#fff;font-family:'Rajdhani',sans-serif;font-weight:700;border:1px solid #FF8C38;padding:0.55rem 0.7rem;text-align:left;">Questions</th>
              <th style="background:linear-gradient(135deg,#FF6B00,#FF8C38);color:#fff;font-family:'Rajdhani',sans-serif;font-weight:700;border:1px solid #FF8C38;padding:0.55rem 0.7rem;text-align:left;">Marks</th>
            </tr>
          </thead>
          <tbody>
            <tr><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">General Intelligence &amp; Reasoning</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">25</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">50</td></tr>
            <tr style="background:#F8FAFC;"><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">General Awareness</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">25</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">50</td></tr>
            <tr><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Quantitative Aptitude</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">25</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">50</td></tr>
            <tr style="background:#F8FAFC;"><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">English Comprehension</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">25</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">50</td></tr>
            <tr style="background:#FFF7ED;font-weight:700;"><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Total</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">100</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">200</td></tr>
          </tbody>
        </table>
      </div>
      <p style="color:#4A5568;margin:0 0 0.5rem;font-size:0.9rem;line-height:1.6;">⏱ <strong>Duration:</strong> 60 Minutes</p>
      <p style="color:#4A5568;margin:0 0 0.4rem;font-size:0.9rem;line-height:1.6;"><strong>Key Highlights:</strong></p>
      <ul style="color:#4A5568;font-size:0.9rem;line-height:1.7;margin:0 0 0 1.2rem;padding:0;">
        <li>Objective-type online examination.</li>
        <li>100 questions carrying 200 marks.</li>
        <li>Negative marking of 0.50 marks for each incorrect answer.</li>
        <li>Qualifying candidates proceed to Tier II.</li>
      </ul>

      <h3 style="font-family:'Rajdhani',sans-serif;font-weight:700;font-size:1.02rem;color:#0F4C81;margin:1.4rem 0 0.5rem;">Tier II Examination</h3>
      <p style="color:#4A5568;margin:0 0 0.7rem;font-size:0.9rem;line-height:1.6;">Tier II is the main scoring stage of SSC CGL and plays a major role in final selection. It evaluates candidates across Mathematical Abilities, Reasoning, English, General Awareness, Computer Knowledge, and Data Entry Skills.</p>
      <div style="overflow-x:auto;margin:0 0 0.8rem;-webkit-overflow-scrolling:touch;">
        <table style="width:100%;border-collapse:collapse;min-width:620px;font-size:0.84rem;color:#334155;">
          <thead>
            <tr>
              <th style="background:linear-gradient(135deg,#FF6B00,#FF8C38);color:#fff;font-family:'Rajdhani',sans-serif;font-weight:700;border:1px solid #FF8C38;padding:0.55rem 0.7rem;text-align:left;">Section &amp; Module</th>
              <th style="background:linear-gradient(135deg,#FF6B00,#FF8C38);color:#fff;font-family:'Rajdhani',sans-serif;font-weight:700;border:1px solid #FF8C38;padding:0.55rem 0.7rem;text-align:left;">Subject</th>
              <th style="background:linear-gradient(135deg,#FF6B00,#FF8C38);color:#fff;font-family:'Rajdhani',sans-serif;font-weight:700;border:1px solid #FF8C38;padding:0.55rem 0.7rem;text-align:left;">Questions / Tasks</th>
              <th style="background:linear-gradient(135deg,#FF6B00,#FF8C38);color:#fff;font-family:'Rajdhani',sans-serif;font-weight:700;border:1px solid #FF8C38;padding:0.55rem 0.7rem;text-align:left;">Marks</th>
              <th style="background:linear-gradient(135deg,#FF6B00,#FF8C38);color:#fff;font-family:'Rajdhani',sans-serif;font-weight:700;border:1px solid #FF8C38;padding:0.55rem 0.7rem;text-align:left;">Duration</th>
              <th style="background:linear-gradient(135deg,#FF6B00,#FF8C38);color:#fff;font-family:'Rajdhani',sans-serif;font-weight:700;border:1px solid #FF8C38;padding:0.55rem 0.7rem;text-align:left;">Nature</th>
            </tr>
          </thead>
          <tbody>
            <tr><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Section I – Module I</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Mathematical Abilities</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">30</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">180</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">1 Hour</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Merit Ranking</td></tr>
            <tr style="background:#F8FAFC;"><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Section I – Module II</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Reasoning &amp; General Intelligence</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">30</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Included Above</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Included Above</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Merit Ranking</td></tr>
            <tr><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Section II – Module I</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">English Language &amp; Comprehension</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">45</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">210</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">1 Hour</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Merit Ranking</td></tr>
            <tr style="background:#F8FAFC;"><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Section II – Module II</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">General Awareness</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">25</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Included Above</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Included Above</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Merit Ranking</td></tr>
            <tr><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Section III – Module I</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Computer Knowledge Test</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">20</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">60</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">15 Minutes</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Qualifying</td></tr>
            <tr style="background:#F8FAFC;"><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Section III – Module II</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Data Entry Speed Test</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">One Task</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">—</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">15 Minutes</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Qualifying</td></tr>
            <tr style="background:#FFF7ED;"><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Paper II</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">Statistics</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">100</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">200</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">2 Hours</td><td style="border:1px solid #E2E8F0;padding:0.5rem 0.7rem;">For Statistical Investigator Posts</td></tr>
          </tbody>
        </table>
      </div>
      <h3 style="font-family:'Rajdhani',sans-serif;font-weight:700;font-size:1.02rem;color:#0F4C81;margin:1rem 0 0.4rem;">Tier II Weightage</h3>
      <ul style="color:#4A5568;font-size:0.9rem;line-height:1.7;margin:0 0 0.7rem 1.2rem;padding:0;">
        <li>Maths + Reasoning ~46%</li>
        <li>English ~35%</li>
        <li>General Awareness ~19%</li>
        <li>Computer Test · Qualifying</li>
        <li>Data Entry · Qualifying</li>
      </ul>
      <p style="color:#4A5568;margin:0;font-size:0.9rem;line-height:1.6;">Candidates should focus heavily on Mathematics, Reasoning, and English, as these sections contribute the majority of marks in the final merit calculation.</p>
    </div>

    <div style="margin-top:2rem;">
      <h2 style="font-family:'Rajdhani',sans-serif;font-weight:800;font-size:1.25rem;color:#1A202C;margin:0 0 0.8rem;display:flex;align-items:center;gap:0.5rem;"><span style="display:inline-block;width:3px;height:18px;background:linear-gradient(180deg,#FF6B00,#FF8C38);border-radius:2px;"></span>SSC CGL Syllabus</h2>
      <p style="color:#4A5568;margin:0 0 0.7rem;font-size:0.9rem;line-height:1.6;">SSC CGL primarily tests candidates across four major areas.</p>
      <h3 style="font-family:'Rajdhani',sans-serif;font-weight:700;font-size:1.02rem;color:#0F4C81;margin:0 0 0.3rem;">Quantitative Aptitude</h3>
      <p style="color:#4A5568;margin:0 0 0.8rem;font-size:0.9rem;line-height:1.6;">Percentage, Ratio &amp; Proportion, Profit &amp; Loss, Time &amp; Work, Time-Speed-Distance, Algebra, Geometry, Mensuration, Number System, Data Interpretation, and Arithmetic.</p>
      <h3 style="font-family:'Rajdhani',sans-serif;font-weight:700;font-size:1.02rem;color:#0F4C81;margin:0 0 0.3rem;">General Intelligence &amp; Reasoning</h3>
      <p style="color:#4A5568;margin:0 0 0.8rem;font-size:0.9rem;line-height:1.6;">Analogy, Classification, Coding-Decoding, Series, Blood Relations, Directions, Ranking, Syllogism, Statement-Based Questions, and Non-Verbal Reasoning.</p>
      <h3 style="font-family:'Rajdhani',sans-serif;font-weight:700;font-size:1.02rem;color:#0F4C81;margin:0 0 0.3rem;">English Language</h3>
      <p style="color:#4A5568;margin:0 0 0.8rem;font-size:0.9rem;line-height:1.6;">Reading Comprehension, Cloze Test, Error Spotting, Sentence Improvement, One Word Substitution, Vocabulary, Synonyms, Antonyms, and Grammar.</p>
      <h3 style="font-family:'Rajdhani',sans-serif;font-weight:700;font-size:1.02rem;color:#0F4C81;margin:0 0 0.3rem;">General Awareness</h3>
      <p style="color:#4A5568;margin:0;font-size:0.9rem;line-height:1.6;">History, Geography, Indian Polity, Economics, Science, Current Affairs, Static GK, Government Schemes, and National &amp; International Events.</p>
    </div>

    <div style="margin-top:2rem;">
      <h2 style="font-family:'Rajdhani',sans-serif;font-weight:800;font-size:1.25rem;color:#1A202C;margin:0 0 0.8rem;display:flex;align-items:center;gap:0.5rem;"><span style="display:inline-block;width:3px;height:18px;background:linear-gradient(180deg,#FF6B00,#FF8C38);border-radius:2px;"></span>SSC CGL Preparation Strategy</h2>
      <p style="color:#4A5568;margin:0 0 0.7rem;font-size:0.9rem;line-height:1.6;">A successful SSC CGL preparation strategy combines concept building, revision, previous year paper practice, and mock testing.</p>
      <p style="color:#4A5568;margin:0 0 0.7rem;font-size:0.9rem;line-height:1.6;">Candidates should first complete important concepts and then focus on solving SSC CGL Previous Year Papers to understand actual question trends. Mock tests should be used regularly to improve speed, accuracy, and exam temperament.</p>
      <p style="color:#4A5568;margin:0 0 0.4rem;font-size:0.9rem;line-height:1.6;">A recommended preparation approach is:</p>
      <ol style="color:#4A5568;font-size:0.9rem;line-height:1.7;margin:0 0 0.7rem 1.3rem;padding:0;">
        <li>Complete the syllabus topic-wise.</li>
        <li>Practice chapter-wise questions regularly.</li>
        <li>Solve SSC CGL Previous Year Papers consistently.</li>
        <li>Attempt full-length mock tests every week.</li>
        <li>Analyze mistakes after every test.</li>
        <li>Revise weak topics continuously.</li>
        <li>Focus on accuracy before speed.</li>
        <li>Track performance and monitor progress.</li>
      </ol>
      <p style="color:#4A5568;margin:0;font-size:0.9rem;line-height:1.6;">Consistent practice and performance analysis often contribute more to success than repeatedly studying new topics.</p>
    </div>"""

    # Titles lead with the words people actually search ("SSC CGL PYQ",
    # "previous year question paper", "with solution") - Search Console, Nov 2026.
    desc = (
        f"SSC CGL PYQ: {total_papers}+ previous year question papers "
        f"({oldest_year}–{LY}), Tier 1 & Tier 2, every shift as a free online "
        f"test in English & Hindi with answer key and step-by-step solutions."
    )
    page_title = (f"SSC CGL PYQ – Previous Year Question Paper "
                  f"{oldest_year}–{LY} Free with Solution")
    keywords = (
        f"SSC CGL {LY} Tier 1 paper, SSC CGL {LY} question paper, "
        f"SSC CGL {LY} Tier 1 question paper, SSC CGL {LY} answer key, "
        f"SSC CGL PYQ, SSC CGL previous year paper, SSC CGL previous year paper online free, "
        f"SSC CGL PYQ test, SSC CGL question paper with solution, SSC CGL Tier 1 PYQ, "
        f"SSC CGL free online test"
    )
    newest_year = max(year_keys_all) if year_keys_all else LY

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<script src="/tssc-dark.js"></script><!-- TSSC-DARK-V1: dark mode (Off by default) -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(page_title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="keywords" content="{html.escape(keywords)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{SITE}/{OUTPUT_FILE}">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(page_title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{SITE}/{OUTPUT_FILE}">
<meta property="og:site_name" content="TrickySSC">
<meta property="og:image" content="{SITE}/og-pyq.png">
<meta name="twitter:card" content="summary_large_image">
<link href="https://fonts.googleapis.com/css2?family=Rajdhani:wght@400;500;600;700&family=Baloo+2:wght@400;500;600;700;800&family=Hind:wght@300;400;500;600&display=swap" rel="stylesheet">
<script type="application/ld+json">
{json.dumps(faq_schema, ensure_ascii=False, indent=2)}
</script>
<script type="application/ld+json">
{json.dumps(itemlist_schema, ensure_ascii=False)}
</script>
<style>
  * {{ box-sizing:border-box; margin:0; padding:0; }}
  body {{ font-family:'Hind',sans-serif; background:#F0F2F7; color:#1A202C; }}
  a {{ text-decoration:none; }}
  nav.topbar {{ position:sticky; top:0; z-index:1000; background:#fff; box-shadow:0 2px 12px rgba(0,0,0,.08); border-bottom:1px solid #E2E8F0; padding:0 1.5rem; }}
  .nav-inner {{ max-width:1280px; margin:0 auto; display:flex; align-items:center; justify-content:space-between; height:64px; }}
  .logo {{ font-family:'Baloo 2',cursive; font-size:1.7rem; font-weight:800; letter-spacing:-.5px; color:#1A202C; }}
  .logo span {{ color:#FF6B00; }}
  .nav-links {{ display:flex; gap:.2rem; list-style:none; align-items:center; }}
  .nav-links a {{ padding:.5rem .75rem; font-size:.88rem; font-weight:500; color:#4A5568; border-radius:8px; }}
  .nav-links a:hover {{ background:#FFF7F0; color:#FF6B00; }}
  .nav-cta {{ background:#FF6B00; color:#fff !important; }}
  .nav-toggle {{ display:none; font-size:1.5rem; background:none; border:none; cursor:pointer; }}
  @media (max-width:900px) {{ .nav-links {{ display:none; }} .nav-toggle {{ display:block; }} }}
  details summary::-webkit-details-marker {{ display:none; }}
  .pyq-attempt-btn:hover {{ filter:brightness(1.05); }}
  /* ---- Language chooser overlay (matches ssc-cgl.html) ---- */
  #langChooser {{ display:none; position:fixed; inset:0; z-index:6000; background:rgba(15,23,42,0.55); backdrop-filter:blur(4px); animation:lcFade .18s ease; }}
  .lc-card {{ position:absolute; top:50%; left:50%; transform:translate(-50%,-50%); width:min(400px,92vw); background:#fff; border-radius:22px; box-shadow:0 30px 80px rgba(15,23,42,0.4); overflow:hidden; animation:lcPop .24s cubic-bezier(.2,.8,.3,1.2); }}
  .lc-head {{ padding:1.6rem 1.5rem 0.4rem; text-align:center; background:linear-gradient(180deg,#FBFCFE 0%,#fff 100%); border-bottom:1px solid #F1F5F9; }}
  .lc-icon {{ width:54px; height:54px; border-radius:16px; background:linear-gradient(135deg,#0EA5E9,#6366F1); display:flex; align-items:center; justify-content:center; font-size:1.6rem; margin:0 auto 0.8rem; box-shadow:0 8px 20px rgba(99,102,241,0.3); }}
  .lc-title {{ font-family:'Rajdhani',sans-serif; font-weight:800; font-size:1.3rem; color:#1A202C; line-height:1.2; }}
  .lc-sub {{ font-size:0.8rem; color:#94A3B8; margin-top:0.35rem; line-height:1.35; font-weight:600; }}
  .lc-body {{ padding:1.2rem 1.4rem 1.5rem; display:flex; flex-direction:column; gap:0.75rem; }}
  .lc-opt {{ display:flex; align-items:center; gap:0.95rem; width:100%; border:1.5px solid #EBEFF4; background:#fff; border-radius:15px; padding:0.85rem 1rem; cursor:pointer; text-align:left; transition:all .16s ease; font-family:'Rajdhani',sans-serif; }}
  .lc-opt.en:hover {{ border-color:#6366F1; background:#F6F7FF; transform:translateY(-2px); box-shadow:0 8px 22px rgba(99,102,241,0.14); }}
  .lc-opt.hi:hover {{ border-color:#FF6B00; background:#FFF8F2; transform:translateY(-2px); box-shadow:0 8px 22px rgba(255,107,0,0.14); }}
  .lc-badge {{ width:48px; height:48px; border-radius:14px; flex-shrink:0; display:flex; align-items:center; justify-content:center; font-family:'Rajdhani',sans-serif; font-weight:800; font-size:1.55rem; color:#fff; line-height:1; }}
  .lc-opt.en .lc-badge {{ background:linear-gradient(135deg,#0EA5E9,#6366F1); box-shadow:0 5px 14px rgba(14,165,233,0.32); }}
  .lc-opt.hi .lc-badge {{ background:linear-gradient(135deg,#FF6B00,#FF8C38); box-shadow:0 5px 14px rgba(255,107,0,0.32); }}
  .lc-opt-main {{ flex:1; min-width:0; display:flex; flex-direction:column; gap:0.12rem; }}
  .lc-opt-name {{ font-weight:800; font-size:1.08rem; color:#1A202C; line-height:1.2; }}
  .lc-opt-desc {{ font-size:0.74rem; color:#94A3B8; font-weight:600; margin-top:0.1rem; }}
  .lc-arrow {{ flex-shrink:0; width:26px; height:26px; border-radius:50%; display:flex; align-items:center; justify-content:center; background:#F1F5F9; color:#94A3B8; font-size:0.95rem; font-weight:800; }}
  .lc-cancel {{ margin-top:0.15rem; background:none; border:none; color:#94A3B8; font-family:'Rajdhani',sans-serif; font-weight:700; font-size:0.85rem; cursor:pointer; padding:0.55rem; border-radius:8px; }}
  .attempt-pill {{ display:inline-flex; align-items:center; gap:0.25rem; white-space:nowrap; font-family:'Rajdhani',sans-serif; font-weight:700; font-size:0.68rem; padding:0.18rem 0.55rem; border-radius:100px; border:1px solid transparent; letter-spacing:0.2px; line-height:1.3; }}
  .attempt-pill.done {{ background:#E8F5E9; color:#15803D; border-color:#BBF7D0; }}
  .attempt-pill.todo {{ background:#F1F5F9; color:#64748B; border-color:#E2E8F0; }}
  /* ---- Year accordion (SSC CGL Tier I 2025 / 2024 …) ---- */
  .yr-acc {{ margin-bottom:1rem; }}
  .yr-head {{ list-style:none; cursor:pointer; display:flex; align-items:center; gap:0.9rem; padding:1rem 1.15rem; background:#fff; border:1px solid #E2E8F0; border-radius:15px; box-shadow:0 2px 8px rgba(0,0,0,0.05); -webkit-user-select:none; user-select:none; transition:border-color .15s, box-shadow .15s, transform .12s; }}
  .yr-head::-webkit-details-marker {{ display:none; }}
  .yr-head::marker {{ content:''; }}
  .yr-head:hover {{ border-color:#CBD5E1; box-shadow:0 5px 16px rgba(0,0,0,0.09); }}
  .yr-head:active {{ transform:scale(0.995); }}
  .yr-head:focus:not(:focus-visible) {{ outline:none; }}
  .yr-head:focus-visible {{ outline:2px solid #FF6B00; outline-offset:2px; }}
  .yr-badge {{ width:46px; height:46px; border-radius:11px; display:inline-flex; align-items:center; justify-content:center; font-family:'Rajdhani',sans-serif; font-weight:800; font-size:0.92rem; color:#fff; letter-spacing:-0.3px; flex-shrink:0; }}
  .yr-title {{ font-family:'Rajdhani',sans-serif; font-weight:800; font-size:1.32rem; color:#1A202C; line-height:1.15; min-width:0; }}
  .yr-intro {{ margin:0; padding:0.75rem 1.1rem; background:#FFFAF5; border-bottom:1px solid #F1F5F9; font-size:0.84rem; line-height:1.5; color:#475569; }}
  .yr-adding {{ display:flex; align-items:center; gap:0.6rem; margin:0; padding:0.6rem 1.1rem; background:linear-gradient(90deg,#ECFDF5,#F0FDF4); border-bottom:1px solid #D1FAE5; font-size:0.84rem; line-height:1.45; color:#065F46; }}
  .yr-adding b {{ font-weight:700; color:#047857; }}
  .yr-adding-dot {{ flex-shrink:0; width:9px; height:9px; border-radius:50%; background:#10B981; box-shadow:0 0 0 0 rgba(16,185,129,0.6); animation:yrAddPulse 1.6s ease-out infinite; }}
  @keyframes yrAddPulse {{ 0%{{box-shadow:0 0 0 0 rgba(16,185,129,0.6);}} 70%{{box-shadow:0 0 0 8px rgba(16,185,129,0);}} 100%{{box-shadow:0 0 0 0 rgba(16,185,129,0);}} }}
  @media (prefers-reduced-motion:reduce) {{ .yr-adding-dot {{ animation:none; }} }}
  .yr-count {{ background:#F1F5F9; border-radius:20px; padding:0.3rem 0.8rem; font-family:'Rajdhani',sans-serif; font-weight:700; font-size:0.88rem; color:#64748B; white-space:nowrap; flex-shrink:0; }}
  .yr-chev {{ margin-left:auto; flex-shrink:0; width:32px; height:32px; border-radius:50%; background:#F8FAFC; color:#94A3B8; display:inline-flex; align-items:center; justify-content:center; font-size:1.05rem; line-height:1; transition:transform .2s ease; }}
  details[open] > .yr-head .yr-chev {{ transform:rotate(180deg); background:#FFF1E6; color:#FF6B00; }}
  details[open] > .yr-head {{ border-bottom-left-radius:0; border-bottom-right-radius:0; }}
  .yr-body {{ background:#fff; border:1px solid #E2E8F0; border-top:none; border-radius:0 0 15px 15px; overflow:hidden; box-shadow:0 2px 8px rgba(0,0,0,0.05); }}
  @media (max-width:480px) {{
    .yr-head {{ gap:0.7rem; padding:0.8rem 0.85rem; }}
    .yr-badge {{ width:40px; height:40px; font-size:0.82rem; border-radius:10px; }}
    .yr-title {{ font-size:1.12rem; }}
    .pyq-btns.has-view {{ flex-direction:column; align-items:stretch !important; flex-wrap:nowrap !important; }}
    .pyq-btns.has-view > a, .pyq-btns.has-view > button {{ justify-content:center; }}
    .yr-count {{ font-size:0.8rem; padding:0.24rem 0.65rem; }}
    .yr-chev {{ width:28px; height:28px; }}
  }}
  @keyframes lcFade {{ from{{opacity:0;}} to{{opacity:1;}} }}
  @keyframes lcPop {{ from{{opacity:0;transform:translate(-50%,-46%) scale(.96);}} to{{opacity:1;transform:translate(-50%,-50%) scale(1);}} }}
</style>
</head>
<body>

<nav class="topbar">
  <div class="nav-inner">
    <a href="{SITE}/index.html" class="logo">Tricky<span>SSC</span></a>
    <ul class="nav-links">
      <li><a href="{SITE}/index.html">Home</a></li>
      <li><a href="{SITE}/ssc-cgl.html">SSC CGL</a></li>
      <li><a href="{SITE}/ssc-cgl-pyq.html">PYQ Bank</a></li>
      <li><a href="{SITE}/ssc-cgl.html">Mock Tests</a></li>
      <li><a href="{SITE}/current-affairs.html">Current Affairs</a></li>
      <li><a href="{SITE}/login.html" class="nav-cta">Login</a></li>
    </ul>
    <button class="nav-toggle" onclick="var n=document.querySelector('.nav-links');n.style.display=(n.style.display==='flex'?'none':'flex')">☰</button>
  </div>
</nav>

<div style="background:#F0F2F7;min-height:100vh;padding-top:1.5rem;">

  <div style="max-width:960px;margin:0 auto;padding:0.2rem 1.25rem 0.2rem;">
    <h1 style="font-family:'Rajdhani',sans-serif;font-weight:800;font-size:clamp(1.1rem,4.2vw,1.55rem);line-height:1.25;color:#1A202C;margin:0;">SSC CGL {LY} Tier 1 Papers &amp; Previous Year Question Papers (PYQ) – Free Online Tests</h1>
  </div>

  <div style="background:#fff;border-bottom:1px solid #E8ECF2;padding:0.55rem 1.5rem;margin-top:0.6rem;">
    <div style="max-width:960px;margin:0 auto;display:flex;align-items:center;gap:0.4rem;font-size:0.79rem;color:#94A3B8;">
      <a href="{SITE}/index.html" style="color:#FF6B00;font-weight:600;">Home</a>
      <span style="color:#CBD5E1;">›</span>
      <a href="{SITE}/ssc-cgl.html" style="color:#FF6B00;font-weight:600;">SSC CGL</a>
      <span style="color:#CBD5E1;">›</span>
      <span style="color:#475569;font-weight:600;">PYQ Papers</span>
    </div>
  </div>

  <div style="max-width:960px;margin:0 auto;padding:1.5rem 1rem 3rem;">

    <!-- TSSC:TGJOIN — Join Telegram card (text and link live in /tssc-telegram.js) -->
    <div data-tg-join="pyq"><a href="https://t.me/trickyssc" target="_blank" rel="noopener">Join TrickySSC on Telegram</a></div>

    <div style="background:linear-gradient(135deg,#1E1B4B 0%,#1E3A5F 55%,#0F4C81 100%);border-radius:18px;padding:1.6rem 1.75rem;margin-bottom:1.25rem;position:relative;overflow:hidden;box-shadow:0 8px 32px rgba(15,30,60,0.2);">
      <div style="position:absolute;top:-30px;right:-30px;width:160px;height:160px;background:rgba(255,107,0,0.1);border-radius:50%;pointer-events:none;"></div>
      <div style="position:absolute;bottom:-40px;right:80px;width:100px;height:100px;background:rgba(99,102,241,0.12);border-radius:50%;pointer-events:none;"></div>
      <div style="display:flex;align-items:center;gap:1rem;position:relative;">
        <div style="width:50px;height:50px;background:linear-gradient(135deg,#FF6B00,#FFB347);border-radius:13px;display:flex;align-items:center;justify-content:center;font-size:1.5rem;flex-shrink:0;box-shadow:0 4px 16px rgba(255,107,0,0.45);">📋</div>
        <div>
          <div style="font-family:'Rajdhani',sans-serif;font-size:1.6rem;font-weight:800;color:#fff;margin:0;line-height:1.15;letter-spacing:0.2px;">SSC CGL Previous Year Papers</div>
          <p style="color:rgba(255,255,255,0.5);font-size:0.8rem;margin:0.25rem 0 0;letter-spacing:0.1px;">Tier I &amp; Tier II · {oldest_year}–{newest_year} · {total_papers}+ Papers</p>
        </div>
      </div>
      <div style="display:flex;gap:0.75rem;margin-top:1.1rem;position:relative;flex-wrap:wrap;">
        <div style="background:rgba(255,255,255,0.1);border:1px solid rgba(255,255,255,0.12);border-radius:8px;padding:0.3rem 0.7rem;display:flex;align-items:center;gap:0.35rem;"><span style="font-size:0.8rem;">📚</span><span style="font-family:'Rajdhani',sans-serif;font-weight:700;font-size:0.78rem;color:rgba(255,255,255,0.88);">{total_papers}+ Papers</span></div>
        <div style="background:rgba(255,255,255,0.1);border:1px solid rgba(255,255,255,0.12);border-radius:8px;padding:0.3rem 0.7rem;display:flex;align-items:center;gap:0.35rem;"><span style="font-size:0.8rem;">🌐</span><span style="font-family:'Rajdhani',sans-serif;font-weight:700;font-size:0.78rem;color:rgba(255,255,255,0.88);">Hindi &amp; English</span></div>
        <div style="background:rgba(255,255,255,0.1);border:1px solid rgba(255,255,255,0.12);border-radius:8px;padding:0.3rem 0.7rem;display:flex;align-items:center;gap:0.35rem;"><span style="font-size:0.8rem;">✅</span><span style="font-family:'Rajdhani',sans-serif;font-weight:700;font-size:0.78rem;color:rgba(255,255,255,0.88);">Step-by-step Solutions</span></div>
      </div>
    </div>

    <p style="color:#475569;font-size:0.9rem;line-height:1.55;margin:0 0 1.1rem;">Attempt <strong>free SSC CGL PYQ tests</strong> online — shift-wise Tier I &amp; <a href="{SITE}/{T2_OUTPUT_FILE}" style="color:#6366F1;font-weight:700;">Tier II previous year papers</a> in Hindi &amp; English, with answer keys, detailed solutions and a real exam timer.</p>
{SUBJECT_LINKS}

    <div style="display:grid;grid-template-columns:1fr 1fr;gap:0.75rem;margin-bottom:1.5rem;">
      <button id="t1-btn" onclick="switchTier('t1')" style="padding:0.9rem 1rem;border-radius:13px;border:2px solid #FF6B00;background:linear-gradient(135deg,#FF6B00,#FF8C38);color:white;font-family:'Rajdhani',sans-serif;font-weight:700;font-size:1rem;cursor:pointer;box-shadow:0 4px 16px rgba(255,107,0,0.28);display:flex;align-items:center;justify-content:center;gap:0.45rem;">🎯 Tier I</button>
      <button id="t2-btn" onclick="switchTier('t2')" style="padding:0.9rem 1rem;border-radius:13px;border:2px solid #E2E8F0;background:#fff;color:#64748B;font-family:'Rajdhani',sans-serif;font-weight:700;font-size:1rem;cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,0.04);display:flex;align-items:center;justify-content:center;gap:0.45rem;">📊 Tier II</button>
    </div>

    <div id="pane-t1" style="display:block;">
      <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:1rem;padding:0 0.1rem;">
        <h2 style="font-family:'Rajdhani',sans-serif;font-size:1rem;font-weight:800;color:#1E293B;margin:0;display:flex;align-items:center;gap:0.5rem;"><span style="display:inline-block;width:3px;height:16px;background:linear-gradient(180deg,#FF6B00,#FF8C38);border-radius:2px;flex-shrink:0;"></span>SSC CGL Tier I — Previous Year Papers</h2>
        <span style="font-size:0.75rem;color:#94A3B8;font-weight:600;background:#F1F5F9;padding:0.2rem 0.6rem;border-radius:20px;">{t1_count} Papers</span>
      </div>
      {t1_html}
    </div>

    <div id="pane-t2" style="display:none;">
      <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:1rem;padding:0 0.1rem;">
        <div style="font-family:'Rajdhani',sans-serif;font-size:1rem;font-weight:800;color:#1E293B;margin:0;display:flex;align-items:center;gap:0.5rem;"><span style="display:inline-block;width:3px;height:16px;background:linear-gradient(180deg,#6366F1,#8B5CF6);border-radius:2px;flex-shrink:0;"></span>Tier II papers</div>
        <span style="font-size:0.75rem;color:#94A3B8;font-weight:600;background:#F1F5F9;padding:0.2rem 0.6rem;border-radius:20px;">{t2_count} Papers</span>
      </div>
      <!-- Tier II search intent belongs to ssc-cgl-tier-2-pyq.html: this pane keeps the
           papers for users but carries no Tier II heading, and links there by name. -->
      <div style="display:flex;flex-wrap:wrap;align-items:center;gap:0.6rem;background:#F5F3FF;border:1.5px solid #DDD6FE;border-radius:13px;padding:0.8rem 1rem;margin-bottom:1rem;">
        <span style="flex:1 1 240px;font-size:0.86rem;color:#4C1D95;line-height:1.45;">Preparing for Tier II? The Tier II page has every paper plus the Paper I pattern, +3/&minus;1 marking and how to use these papers.</span>
        <a href="{SITE}/{T2_OUTPUT_FILE}" style="background:#6366F1;color:#fff;font-family:'Rajdhani',sans-serif;font-weight:700;font-size:0.86rem;padding:0.5rem 0.9rem;border-radius:9px;white-space:nowrap;">SSC CGL Tier 2 Previous Year Papers</a>
        <a href="{T2_MOCK_URL}" style="background:#fff;color:#6366F1;border:1.5px solid #6366F1;font-family:'Rajdhani',sans-serif;font-weight:700;font-size:0.86rem;padding:0.45rem 0.9rem;border-radius:9px;white-space:nowrap;">Tier 2 Mock Tests</a>
      </div>
      <!-- TSSC:T2-LIST:START -->{t2_html}<!-- TSSC:T2-LIST:END -->
    </div>

    <!-- TSSC:CHSL-XLINK-V1 (2026-10-18): send CGL visitors who also sit CHSL to the CHSL hubs -->
    <div style="margin-top:1.6rem;background:#F5F3FF;border:1px solid #DDD6FE;border-left:5px solid #7C3AED;border-radius:12px;padding:1rem 1.15rem;">
      <h2 style="font-family:'Rajdhani',sans-serif;font-weight:800;font-size:1.15rem;color:#1A202C;margin:0 0 0.35rem;">Also appearing for SSC CHSL 2026?</h2>
      <p style="color:#4A5568;margin:0 0 0.7rem;font-size:0.9rem;line-height:1.6;">SSC CHSL 2026 Tier 1 runs from 3 to 31 December 2026. Practise real CHSL shifts first, then fresh full-length papers on the same pattern.</p>
      <div style="display:flex;flex-wrap:wrap;gap:0.6rem;">
        <a href="https://trickyssc.com/ssc-chsl-pyq.html" style="flex:1 1 220px;text-align:center;text-decoration:none;color:#fff;background:linear-gradient(135deg,#FF6B00,#FF8C38);font-family:'Rajdhani',sans-serif;font-weight:800;font-size:0.98rem;padding:0.7rem 0.9rem;border-radius:10px;">SSC CHSL Previous Year Question Papers</a>
        <a href="https://trickyssc.com/ssc-chsl-mock-test.html" style="flex:1 1 220px;text-align:center;text-decoration:none;color:#fff;background:linear-gradient(135deg,#7C3AED,#EC4899);font-family:'Rajdhani',sans-serif;font-weight:800;font-size:0.98rem;padding:0.7rem 0.9rem;border-radius:10px;">SSC CHSL Mock Test 2026</a>
      </div>
    </div>


    <!-- TSSC-SM-XLINK-V1 (2026-11-18): send graduate visitors to RRB Station Master (CEN 08/2026) -->
    <div class="tssc-xlink" style="margin:1.6rem 0;background:#ECFEFF;border:1px solid #A5F3FC;border-left:5px solid #0E7490;border-radius:12px;padding:1rem 1.15rem;">
      <h2 style="font-family:'Rajdhani',sans-serif;font-weight:800;font-size:1.15rem;color:#1A202C;margin:0 0 0.35rem;">Graduate? RRB Station Master 2026 is open</h2>
      <p style="color:#4A5568;margin:0 0 0.7rem;font-size:0.9rem;line-height:1.6;">RRB Station Master has its own notification this year, CEN 08/2026, for graduates. Applications close on <b>25 November 2026</b> and the CBT is expected in January 2027: 100 questions in 120 minutes, with Maths, Basic Science, Data Interpretation and Reasoning but no General Awareness.</p>
      <div style="display:flex;flex-wrap:wrap;gap:0.6rem;">
        <a href="https://trickyssc.com/rrb-station-master-mock-test.html" style="flex:1 1 200px;text-align:center;text-decoration:none;color:#fff;font-family:'Rajdhani',sans-serif;font-weight:800;font-size:0.96rem;padding:0.7rem 0.9rem;border-radius:10px;background:linear-gradient(135deg,#0E7490,#22D3EE);">Station Master Mocks &mdash; 1&ndash;3 Free</a>
        <a href="https://trickyssc.com/rrb-station-master-pyq.html" style="flex:1 1 200px;text-align:center;text-decoration:none;color:#fff;font-family:'Rajdhani',sans-serif;font-weight:800;font-size:0.96rem;padding:0.7rem 0.9rem;border-radius:10px;background:linear-gradient(135deg,#FF6B00,#FF8C38);">Station Master Previous Year Papers</a>
        <a href="https://trickyssc.com/rrb-station-master-2026.html" style="flex:1 1 200px;text-align:center;text-decoration:none;color:#fff;font-family:'Rajdhani',sans-serif;font-weight:800;font-size:0.96rem;padding:0.7rem 0.9rem;border-radius:10px;background:linear-gradient(135deg,#1E3A5F,#0F4C81);">Exam Date, Vacancy &amp; Syllabus</a>
      </div>
    </div>
    <div style="margin-top:2.5rem;">
      <h2 style="font-family:'Rajdhani',sans-serif;font-weight:800;font-size:1.25rem;color:#1A202C;margin:0 0 0.8rem;display:flex;align-items:center;gap:0.5rem;"><span style="display:inline-block;width:3px;height:18px;background:linear-gradient(180deg,#FF6B00,#FF8C38);border-radius:2px;"></span>Practice Real SSC CGL Question Papers, Free</h2>
      <p style="color:#4A5568;margin:0 0 0.7rem;font-size:0.9rem;line-height:1.6;">SSC CGL previous year papers (PYQ) are the most reliable way to understand the actual exam pattern, difficulty level, and the topics SSC repeats every year. Instead of downloading PDFs and checking answers manually, you can attempt complete shift-wise papers online in a real exam-like interface — track your score, review mistakes, and build speed.</p>
      <p style="color:#4A5568;margin:0;font-size:0.9rem;line-height:1.6;">Every paper above is free, available in both English and Hindi, and includes the correct answer key with detailed solutions. Pick any shift to begin.</p>
    </div>

{seo_content}

    {faq_visible}

    <div style="margin-top:1.8rem;font-size:0.9rem;">
      Looking for more? Explore <a href="{SITE}/ssc-cgl.html" style="color:#FF6B00;font-weight:700;">SSC CGL mock tests &amp; full course</a> →
    </div>

    <div style="margin-top:2.5rem;padding-top:1.5rem;border-top:1px solid #E2E8F0;color:#94A3B8;font-size:0.82rem;text-align:center;">
      © TrickySSC — Free SSC CGL previous year papers, mock tests &amp; solutions in Hindi &amp; English.
    </div>

  </div>
</div>

<script>
  function switchTier(t) {{
    var p1=document.getElementById('pane-t1'), p2=document.getElementById('pane-t2');
    var b1=document.getElementById('t1-btn'), b2=document.getElementById('t2-btn');
    var on='padding:0.9rem 1rem;border-radius:13px;border:2px solid #FF6B00;background:linear-gradient(135deg,#FF6B00,#FF8C38);color:white;font-family:Rajdhani,sans-serif;font-weight:700;font-size:1rem;cursor:pointer;box-shadow:0 4px 16px rgba(255,107,0,0.28);display:flex;align-items:center;justify-content:center;gap:0.45rem;';
    var off='padding:0.9rem 1rem;border-radius:13px;border:2px solid #E2E8F0;background:#fff;color:#64748B;font-family:Rajdhani,sans-serif;font-weight:700;font-size:1rem;cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,0.04);display:flex;align-items:center;justify-content:center;gap:0.45rem;';
    if(t==='t1'){{ p1.style.display='block'; p2.style.display='none'; b1.style.cssText=on; b2.style.cssText=off; }}
    else {{ p2.style.display='block'; p1.style.display='none'; b2.style.cssText=on; b1.style.cssText=off; }}
  }}
</script>

<!-- Language chooser overlay -->
<div id="langChooser" onclick="if(event.target===this)closeLangChooser()">
  <div class="lc-card">
    <div class="lc-head">
      <div class="lc-icon">🌐</div>
      <div class="lc-title" id="lcTitle">Choose Your Language</div>
      <div class="lc-sub" id="lcSub"></div>
    </div>
    <div class="lc-body">
      <button class="lc-opt en" id="lcEn">
        <span class="lc-badge">A</span>
        <span class="lc-opt-main">
          <span class="lc-opt-name">English</span>
          <span class="lc-opt-desc">Attempt the paper in English</span>
        </span>
        <span class="lc-arrow">→</span>
      </button>
      <button class="lc-opt hi" id="lcHi">
        <span class="lc-badge">अ</span>
        <span class="lc-opt-main">
          <span class="lc-opt-name">हिंदी / Hindi</span>
          <span class="lc-opt-desc">पेपर हिंदी में हल करें</span>
        </span>
        <span class="lc-arrow">→</span>
      </button>
      <button class="lc-cancel" onclick="closeLangChooser()">Cancel</button>
    </div>
  </div>
</div>

<script>
  /* ---- Language chooser ---- */
  function openLangChooser(btn) {{
    var en = btn.getAttribute('data-en');
    var hi = btn.getAttribute('data-hi');
    var title = btn.getAttribute('data-title') || '';
    // single language → go straight in
    if(en && !hi){{ window.location = en; return; }}
    if(hi && !en){{ window.location = hi; return; }}
    if(!en && !hi) return;
    var m = document.getElementById('langChooser');
    document.getElementById('lcSub').textContent = title;
    var enB = document.getElementById('lcEn');
    var hiB = document.getElementById('lcHi');
    enB.style.display = en ? 'flex' : 'none';
    hiB.style.display = hi ? 'flex' : 'none';
    enB.onclick = function(){{ window.location = en; }};
    hiB.onclick = function(){{ window.location = hi; }};
    m.style.display = 'block';
    document.body.style.overflow = 'hidden';
  }}
  function closeLangChooser() {{
    var m = document.getElementById('langChooser');
    if(m) m.style.display = 'none';
    document.body.style.overflow = '';
  }}
  document.addEventListener('keydown', function(e){{
    if(e.key === 'Escape') closeLangChooser();
  }});
</script>

<!-- Firebase auth (name display) + attempts tracking (Attempted pills) -->
<script type="module">
import {{ initializeApp }} from "https://www.gstatic.com/firebasejs/10.7.1/firebase-app.js";
import {{ getAuth, onAuthStateChanged }} from "https://www.gstatic.com/firebasejs/10.7.1/firebase-auth.js";
import {{ getFirestore, doc, getDoc, collection, query, where, getDocs }} from "https://www.gstatic.com/firebasejs/10.7.1/firebase-firestore.js";

const _app = initializeApp({{
  apiKey: "{API_KEY}",
  authDomain: "{PROJECT_ID}.firebaseapp.com",
  projectId: "{PROJECT_ID}",
  storageBucket: "{PROJECT_ID}.firebasestorage.app",
  messagingSenderId: "450627057220",
  appId: "1:450627057220:web:366267bf437d94f20c6e11"
}});
const _auth = getAuth(_app);
const _db = getFirestore(_app);

/* ---- Nav user display: read real name from `users` (same as index.html) ---- */
function _setNavUser(name) {{
  document.querySelectorAll('a[href="{SITE}/login.html"], a[href="login.html"]').forEach(el => {{
    el.href = '{SITE}/dashboard.html';
    el.style.background = 'linear-gradient(135deg,#00A86B,#0EA5E9)';
    el.innerHTML = '👤 ' + name.split(' ')[0];
  }});
}}

/* ---- Attempted tracking ---- */
const __attempted = new Set();

// Instant, device-local source (same as ssc-cgl.html): test.html writes
// each attempted paper to localStorage 'tssc_attempted' keyed by paper id.
// This shows "Attempted" immediately, without waiting on auth or network, and
// works regardless of which account is currently signed in on this device.
function _loadLocalAttempts() {{
  try {{
    const seen = JSON.parse(localStorage.getItem('tssc_attempted') || '{{}}');
    Object.keys(seen).forEach(k => {{
      if(k.startsWith('p:')) __attempted.add(k.slice(2));
    }});
  }} catch(e) {{}}
}}

function _applyPills() {{
  document.querySelectorAll('.pyq-attempt-btn').forEach(btn => {{
    const pe = btn.getAttribute('data-pid-en');
    const ph = btn.getAttribute('data-pid-hi');
    const done = (pe && __attempted.has(pe)) || (ph && __attempted.has(ph));
    if(done) {{
      const pick = btn.getAttribute('data-pick');
      const pill = document.querySelector('.attempt-pill[data-pill="'+pick+'"]');
      if(pill) {{ pill.className = 'attempt-pill done'; pill.textContent = '✓ Attempted'; }}
      btn.innerHTML = '↻ Re-attempt';
    }}
  }});
}}

// Attempted status is applied only AFTER we know the user is logged in
// (see onAuthStateChanged below). Logged-out visitors see plain
// "Attempt Test" on every paper.

// Reset every paper to the not-attempted state (used on logout).
function _resetPills() {{
  __attempted.clear();
  document.querySelectorAll('.pyq-attempt-btn').forEach(btn => {{
    const pick = btn.getAttribute('data-pick');
    const pill = document.querySelector('.attempt-pill[data-pill="'+pick+'"]');
    if(pill) {{ pill.className = 'attempt-pill todo'; pill.textContent = '○ Not Attempted'; }}
    btn.innerHTML = '▶ Attempt Test';
  }});
}}

async function _syncAttempts(uid) {{
  if(!uid) return;
  const _ck = 'tssc_attempts_' + uid, _ttl = 10*60*1000;
  try {{
    const _c = sessionStorage.getItem(_ck);
    if(_c) {{
      const _o = JSON.parse(_c);
      if(Date.now() - (_o.ts||0) < _ttl && Array.isArray(_o.p)) {{
        _o.p.forEach(id => __attempted.add(id));
        _applyPills();
        if(Date.now() - (_o.ts||0) < _ttl) return;
      }}
    }}
  }} catch(e) {{}}
  try {{
    const snap = await getDocs(query(collection(_db,'attempts'), where('uid','==',uid)));
    snap.forEach(d => {{ const a = d.data()||{{}}; if(a.paperId) __attempted.add(a.paperId); }});
    try {{ sessionStorage.setItem(_ck, JSON.stringify({{ ts:Date.now(), p:[...__attempted] }})); }} catch(e) {{}}
    _applyPills();
  }} catch(e) {{ console.warn('[TrickySSC] attempts sync failed:', e.message); }}
}}

onAuthStateChanged(_auth, async user => {{
  if(!user) {{
    // Logged out → show plain "Attempt Test" everywhere, no attempted status.
    _resetPills();
    return;
  }}
  // Logged in → show attempted status. Device-local first (instant)...
  _loadLocalAttempts();
  _applyPills();
  // name from local cache first (instant)
  try {{ const s = localStorage.getItem('tssc_user'); if(s){{ const u = JSON.parse(s); if(u.name && u.name!=='Student') _setNavUser(u.name); }} }} catch(e) {{}}
  // then authoritative name from `users` collection
  try {{
    const snap = await getDoc(doc(_db,'users',user.uid));
    if(snap.exists()) {{
      const name = snap.data().name;
      if(name && name!=='Student') {{
        _setNavUser(name);
        try {{ const s=localStorage.getItem('tssc_user'); const u=s?JSON.parse(s):{{}}; localStorage.setItem('tssc_user',JSON.stringify({{...u,name,uid:user.uid}})); }} catch(e) {{}}
      }} else _setNavUser(user.displayName||user.email||'Student');
    }} else _setNavUser(user.displayName||user.email||'Student');
  }} catch(e) {{ _setNavUser(user.displayName||user.email||'Student'); }}
  // ...then authoritative attempts from Firestore for this account.
  _syncAttempts(user.uid);
}});
</script>
{MOCK_PROMO}
<script src="/tssc-getapp.js" defer></script>
</body>
</html>
"""
    return page, total_papers


# ---------------------------------------------------------------------------
# 5. DEDICATED TIER II PAGE  (ssc-cgl-tier-2-pyq.html, added 2026-09-18)
#
# Built from the SAME Firestore read as ssc-cgl-pyq.html, so a Tier II paper
# uploaded to `papers` appears on both pages on the next run. The page shell
# (CSS, nav, language chooser, login/attempted-pill scripts) is cut out of the
# main page just rendered, so the two pages can never drift apart; only the
# head, hero, prose and FAQ below are specific to this page. If anything here
# fails, main() catches it and ssc-cgl-pyq.html is still written.
# ---------------------------------------------------------------------------
def _is_tier2(t):
    v = str(t).lower()
    return not (
        'tier1' in v or 'tier-1' in v or v == 'tier i'
        or 'paper1' in v or 'paper-1' in v or v == 'paper i'
    )


def _slice(page, start, end, name, include_end=True):
    i = page.find(start)
    if i == -1:
        raise ValueError(f"tier-2 page: shell marker not found ({name})")
    j = page.find(end, i + len(start))
    if j == -1:
        raise ValueError(f"tier-2 page: shell end marker not found ({name})")
    return page[i:j + (len(end) if include_end else 0)]


def render_tier2_page(main_page, ordered):
    t2_groups = [g for groups in ordered.values() for g in groups
                 if _is_tier2(g["tier"])]
    n = len(t2_groups)
    # TSSC-T2OLD-V1: the text below counts new-pattern (Paper I, 150 Qs) and old-pattern papers apart
    old_groups = [g for g in t2_groups if old_t2(g)]
    n_old, n_new = len(old_groups), n - len(old_groups)
    if n == 0:
        raise ValueError("tier-2 page: no Tier II papers found, not writing")
    years = sorted({g["year"] for g in t2_groups}, reverse=True)
    years_txt = (", ".join(years[:-1]) + " and " + years[-1]) if len(years) > 1 else years[0]
    bilingual = all(("en" in g["langs"] and "hi" in g["langs"]) for g in t2_groups
                    if (old_t2(g) or ("",))[0] != "English Language")

    def _yrs(gs):
        ys = sorted({g["year"] for g in gs}, reverse=True)
        return (", ".join(ys[:-1]) + " and " + ys[-1]) if len(ys) > 1 else "".join(ys)
    new_years_txt = _yrs([g for g in t2_groups if not old_t2(g)])
    old_years_txt = _yrs(old_groups)
    old_kw = f"{n_old} old-pattern paper" + ("" if n_old == 1 else "s")
    lang_txt = "in both English and Hindi" if bilingual else "in English and Hindi"
    S = SITE

    # ---- shell pieces cut from the main page ----
    css = _slice(main_page, "<style>\n  * {", "</style>", "css")
    nav = _slice(main_page, '<nav class="topbar">', "</nav>", "nav")
    tail = _slice(main_page, "<!-- Language chooser overlay -->",
                  "<!-- TSSC:MOCK-PROMO:START -->", "tail", include_end=False)
    lst = _slice(main_page, "<!-- TSSC:T2-LIST:START -->",
                 "<!-- TSSC:T2-LIST:END -->", "t2 list")
    # Only a handful of years: open every year so all papers show at once.
    lst = lst.replace('<details class="yr-acc">', '<details class="yr-acc" open>')

    title = "SSC CGL Tier 2 Previous Year Papers – Free Test | TrickySSC"
    desc = (f"Attempt {n} SSC CGL Tier 2 previous year papers free online in "
            f"English & Hindi, with answer keys, step-by-step solutions, the "
            f"Tier II pattern and +3/−1 marking.")
    url = f"{S}/{T2_OUTPUT_FILE}"

    faqs = [
        ("Are SSC CGL Tier 2 previous year papers free on TrickySSC?",
         "Yes. Every SSC CGL Tier 2 previous year paper on this page is free to attempt online, with the answer key and step-by-step solutions. No payment is needed."),
        ("How many SSC CGL Tier 2 previous year papers are available?",
         (f"{n} Tier II papers are available right now, {lang_txt}: {n_new} Paper I papers from the {new_years_txt} exam cycles and {old_kw} (2 hours each) from {old_years_txt}." if n_old else f"{n} Tier II Paper I papers from the {years_txt} exam cycles are available right now, {lang_txt}.") + " New Tier II papers are added to this page automatically as they are uploaded."),
        ("What is the marking scheme in SSC CGL Tier 2?",
         "Each question carries 3 marks. One mark is deducted for every wrong answer in Section I, Section II and the Computer Knowledge module of Section III. Unattempted questions score zero."),
        *([("What are the old-pattern SSC CGL Tier 2 papers?",
            f"Up to CGL 2021, Tier II had a separate 2-hour paper for each subject: Quantitative Aptitude with 100 questions of 2 marks (0.50 cut for a wrong answer) and English with 200 questions of 1 mark (0.25 cut). Each paper carried 200 marks. The {old_years_txt} papers on this page run on that timing and marking.")] if n_old else []),
        ("Is the Computer section included in these Tier 2 papers?",
         "Yes. Each 150-question paper includes the 20 Computer Knowledge questions of Section III, Module I. The Data Entry Speed Test (typing) is a separate skill test and is not part of these online papers."),
        ("Why are there so few SSC CGL Tier 2 previous year papers?",
         "SSC holds Tier II on only a few days in each exam cycle, while Tier I runs for weeks across dozens of shifts. A full cycle therefore produces only a handful of Tier II papers, which is why each one is worth attempting carefully."),
        ("Can I attempt SSC CGL Tier 2 papers in Hindi?",
         f"Yes. The Tier II papers here are available {lang_txt}. Choose the language when you start the test."),
        ("Should I solve Tier 2 previous year papers or mock tests?",
         "Both. Previous year papers show exactly how SSC sets Tier II questions and how hard they are. Because only a few real papers exist, full-length Tier II mock tests are the way to keep practising the same pattern once you have finished them."),
        ("Is SSC CGL Tier 2 harder than Tier 1?",
         "Generally yes. Tier II has more questions per subject, deeper Maths and English, a 3-mark scheme with a 1-mark penalty, and it decides your final merit, while Tier I is only a screening stage."),
    ]
    faq_schema = {"@context": "https://schema.org", "@type": "FAQPage",
                  "mainEntity": [{"@type": "Question", "name": q,
                                  "acceptedAnswer": {"@type": "Answer", "text": a}}
                                 for q, a in faqs]}
    items = []
    for pos, g in enumerate(t2_groups, 1):
        lang = "en" if "en" in g["langs"] else next(iter(g["langs"]))
        items.append({"@type": "ListItem", "position": pos,
                      "name": f"SSC CGL Tier II {g['year']} {g['shift']} — Free Online Test",
                      "url": test_url(g, lang)})
    itemlist_schema = {"@context": "https://schema.org", "@type": "ItemList",
                       "name": "SSC CGL Tier 2 Previous Year Papers — Free Online Tests",
                       "numberOfItems": n, "itemListElement": items}
    crumb_schema = {"@context": "https://schema.org", "@type": "BreadcrumbList",
                    "itemListElement": [
                        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{S}/"},
                        {"@type": "ListItem", "position": 2, "name": "SSC CGL PYQ", "item": f"{S}/{OUTPUT_FILE}"},
                        {"@type": "ListItem", "position": 3, "name": "SSC CGL Tier 2 Previous Year Papers", "item": url}]}

    H2 = ("font-family:'Rajdhani',sans-serif;font-weight:800;font-size:1.25rem;color:#1A202C;"
          "margin:0 0 0.8rem;display:flex;align-items:center;gap:0.5rem;")
    BAR = ('<span style="display:inline-block;width:3px;height:18px;'
           'background:linear-gradient(180deg,#6366F1,#8B5CF6);border-radius:2px;"></span>')
    P = "color:#4A5568;margin:0 0 0.7rem;font-size:0.9rem;line-height:1.65;"
    TH = ("background:linear-gradient(135deg,#6366F1,#8B5CF6);color:#fff;font-family:'Rajdhani',sans-serif;"
          "font-weight:700;border:1px solid #8B5CF6;padding:0.55rem 0.7rem;text-align:left;")
    TD = "border:1px solid #E2E8F0;padding:0.5rem 0.7rem;"

    def h2(t):
        return f'<h2 style="{H2}">{BAR}{t}</h2>'

    def row(cells, shade=False):
        bg = ' style="background:#F8FAFC;"' if shade else ''
        return f"<tr{bg}>" + "".join(f'<td style="{TD}">{c}</td>' for c in cells) + "</tr>"

    pattern_rows = "".join([
        row(["Section I, Module I", "Mathematical Abilities", "30", "90", "Merit"]),
        row(["Section I, Module II", "Reasoning &amp; General Intelligence", "30", "90", "Merit"], True),
        row(["Section II, Module I", "English Language &amp; Comprehension", "45", "135", "Merit"]),
        row(["Section II, Module II", "General Awareness", "25", "75", "Merit"], True),
        row(["Section III, Module I", "Computer Knowledge", "20", "60", "Qualifying"]),
        row(["Section III, Module II", "Data Entry Speed Test", "One task", "&mdash;", "Qualifying"], True),
    ])

    faq_html = "".join(
        f'<details style="background:#fff;border:1px solid #E2E8F0;border-radius:11px;padding:0.85rem 1.1rem;margin-bottom:0.6rem;">'
        f'<summary style="cursor:pointer;font-weight:700;font-size:0.92rem;color:#1A202C;">{html.escape(q)}</summary>'
        f'<p style="color:#4A5568;margin:0.6rem 0 0;font-size:0.88rem;line-height:1.6;">{html.escape(a)}</p></details>'
        for q, a in faqs)

    subj = "".join(
        f'<a href="{S}/{f}" style="display:flex;align-items:center;gap:0.5rem;background:#fff;border:1.5px solid #E2E8F0;'
        f'border-radius:12px;padding:0.7rem 0.9rem;color:#1A202C;font-family:\'Rajdhani\',sans-serif;font-weight:700;font-size:0.92rem;">'
        f'<span style="font-size:1.15rem;">{ico}</span>{name}</a>'
        for ico, name, f in [
            ("🧮", "Tier 2 Maths Previous Year Questions", "ssc-cgl-tier-2-quant-previous-year-questions.html"),
            ("🧠", "Tier 2 Reasoning Previous Year Questions", "ssc-cgl-tier-2-reasoning-previous-year-questions.html"),
            ("📖", "Tier 2 English Previous Year Questions", "ssc-cgl-tier-2-english-previous-year-questions.html"),
            ("🌍", "Tier 2 GK Previous Year Questions", "ssc-cgl-tier-2-gk-previous-year-questions.html"),
        ])

    # TSSC-T2OLD-V1: a short section on the old pattern, only when such papers are listed
    old_html = ""
    if n_old:
        old_rows = "".join(
            f'<tr><td style="{TD}">{a}</td><td style="{TD}">{b}</td><td style="{TD}">{c}</td><td style="{TD}">{d}</td><td style="{TD}">{e}</td></tr>'
            for a, b, c, d, e in [
                ("Quantitative Aptitude", "100", "200", "2 hours", "+2 / &minus;0.50"),
                ("English Language and Comprehension", "200", "200", "2 hours", "+1 / &minus;0.25")])
        old_html = f"""<div style="margin-top:2rem;">
      {h2(f"Old Pattern Tier 2 Papers ({old_years_txt})")}
      <p style="{P}">Up to CGL 2021, SSC held a separate 2-hour Tier II paper for each subject. These papers are longer than one section of today's paper, so use them to build depth in Maths and English after you have done the new-pattern papers.</p>
      <div style="overflow-x:auto;margin:0 0 0.8rem;-webkit-overflow-scrolling:touch;">
        <table style="width:100%;border-collapse:collapse;min-width:520px;font-size:0.85rem;color:#334155;">
          <thead><tr><th style="{TH}">Paper</th><th style="{TH}">Questions</th><th style="{TH}">Marks</th><th style="{TH}">Time</th><th style="{TH}">Marking</th></tr></thead>
          <tbody>{old_rows}</tbody>
        </table>
      </div>
    </div>"""

    body = f"""
<div style="background:#F0F2F7;min-height:100vh;padding-top:1.5rem;">

  <div style="max-width:960px;margin:0 auto;padding:0.2rem 1.25rem 0.2rem;">
    <h1 style="font-family:'Rajdhani',sans-serif;font-weight:800;font-size:clamp(1.1rem,4.2vw,1.55rem);line-height:1.25;color:#1A202C;margin:0;">SSC CGL Tier 2 Previous Year Papers – Free Online Test with Solutions (Hindi &amp; English)</h1>
  </div>

  <div style="background:#fff;border-bottom:1px solid #E8ECF2;padding:0.55rem 1.5rem;margin-top:0.6rem;">
    <div style="max-width:960px;margin:0 auto;display:flex;align-items:center;gap:0.4rem;font-size:0.79rem;color:#94A3B8;flex-wrap:wrap;">
      <a href="{S}/index.html" style="color:#FF6B00;font-weight:600;">Home</a>
      <span style="color:#CBD5E1;">›</span>
      <a href="{S}/{OUTPUT_FILE}" style="color:#FF6B00;font-weight:600;">SSC CGL PYQ</a>
      <span style="color:#CBD5E1;">›</span>
      <span style="color:#475569;font-weight:600;">Tier II Papers</span>
    </div>
  </div>

  <div style="max-width:960px;margin:0 auto;padding:1.5rem 1rem 3rem;">

    <div style="background:linear-gradient(135deg,#1E1B4B 0%,#312E81 55%,#4338CA 100%);border-radius:18px;padding:1.6rem 1.75rem;margin-bottom:1.25rem;position:relative;overflow:hidden;box-shadow:0 8px 32px rgba(30,27,75,0.25);">
      <div style="position:absolute;top:-30px;right:-30px;width:160px;height:160px;background:rgba(139,92,246,0.18);border-radius:50%;pointer-events:none;"></div>
      <div style="display:flex;align-items:center;gap:1rem;position:relative;">
        <div style="width:50px;height:50px;background:linear-gradient(135deg,#8B5CF6,#C4B5FD);border-radius:13px;display:flex;align-items:center;justify-content:center;font-size:1.5rem;flex-shrink:0;box-shadow:0 4px 16px rgba(139,92,246,0.45);">📊</div>
        <div>
          <div style="font-family:'Rajdhani',sans-serif;font-size:1.6rem;font-weight:800;color:#fff;margin:0;line-height:1.15;">SSC CGL Tier II Previous Year Papers</div>
          <p style="color:rgba(255,255,255,0.6);font-size:0.82rem;margin:0.25rem 0 0;">{f"{years_txt} cycles · {n} papers · {n_new} new pattern (150 Qs) + {n_old} old pattern (2 hours)" if n_old else f"Paper I · {years_txt} cycles · {n} papers · 150 Qs each"}</p>
        </div>
      </div>
    </div>

    <p style="color:#475569;font-size:0.92rem;line-height:1.6;margin:0 0 1rem;">Attempt every <strong>SSC CGL Tier 2 previous year paper</strong> online, free, {lang_txt}. {f"The {new_years_txt} papers are the full 150-question Tier II Paper I with the real +3/&minus;1 marking. The {old_years_txt} papers are the old 2-hour Quant and English papers of 200 marks each. Every paper has" if n_old else "Each paper is the full 150-question Tier II Paper I with the real +3/&minus;1 marking,"} a timer, the answer key and step-by-step solutions. Tier II decides your final merit, and only a handful of real Tier II papers exist, so these are the most valuable papers you can practise before the December exam.</p>

    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:0.75rem;margin:0 0 1.6rem;">
      <a href="{S}/{OUTPUT_FILE}" style="display:flex;align-items:center;justify-content:center;gap:0.5rem;background:linear-gradient(135deg,#FF6B00,#FF8C38);color:#fff;font-family:'Rajdhani',sans-serif;font-weight:700;font-size:1rem;padding:0.9rem 1rem;border-radius:12px;box-shadow:0 4px 16px rgba(255,107,0,0.28);text-align:center;">📄 SSC CGL Previous Year Papers Free Online Test</a>
      <a href="{T2_MOCK_URL}" style="display:flex;align-items:center;justify-content:center;gap:0.5rem;background:linear-gradient(120deg,#6D28D9,#DB2777);color:#fff;font-family:'Rajdhani',sans-serif;font-weight:700;font-size:1rem;padding:0.9rem 1rem;border-radius:12px;box-shadow:0 4px 18px rgba(219,39,119,0.3);text-align:center;">🚀 Attempt SSC CGL Tier 2 Mock Test 2026</a>
    </div>

    <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:1rem;padding:0 0.1rem;">
      <h2 style="font-family:'Rajdhani',sans-serif;font-size:1rem;font-weight:800;color:#1E293B;margin:0;display:flex;align-items:center;gap:0.5rem;">{BAR}SSC CGL Tier II — Previous Year Papers</h2>
      <span style="font-size:0.75rem;color:#94A3B8;font-weight:600;background:#F1F5F9;padding:0.2rem 0.6rem;border-radius:20px;">{n} Papers</span>
    </div>
    {lst}

    <div style="margin-top:1.6rem;background:linear-gradient(135deg,#FDF2F8,#F5F3FF);border:1.5px solid #E9D5FF;border-radius:16px;padding:1.2rem 1.3rem;">
      <div style="font-family:'Rajdhani',sans-serif;font-weight:800;font-size:1.15rem;color:#4C1D95;margin:0 0 0.35rem;">Finished these {n} papers? Keep practising the same pattern.</div>
      <p style="color:#5B21B6;font-size:0.88rem;line-height:1.55;margin:0 0 0.8rem;">Real Tier II papers run out fast. Our 50 full-length Tier II mock tests follow the same 150-question Paper I pattern, with the 2026 sectional timing, Data Interpretation and complete GS and Computer coverage. Mock 1&ndash;4 are free.</p>
      <a href="{T2_MOCK_URL}" style="display:inline-flex;align-items:center;gap:0.4rem;background:linear-gradient(120deg,#6D28D9,#DB2777);color:#fff;font-family:'Rajdhani',sans-serif;font-weight:700;font-size:0.95rem;padding:0.65rem 1.1rem;border-radius:10px;">SSC CGL Tier 2 Mock Tests</a>
    </div>

    <div style="margin-top:2rem;">
      {h2("Practise Tier II One Subject at a Time")}
      <p style="{P}">Each Tier II paper is also split by section, so you can sit only its Maths, Reasoning, English or General Awareness part, with that subject's Tier II sectional clock, when you want to work on one weak area.</p>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:0.6rem;">{subj}</div>
    </div>

    <div style="margin-top:2rem;">
      {h2("What the SSC CGL Tier 2 Question Paper Contains")}
      <p style="{P}">Tier II Paper I is common to every SSC CGL post and is the paper these previous year tests reproduce. It is split into three sections. Section I combines Mathematical Abilities and Reasoning, Section II combines English Language and General Awareness, and Section III covers Computer Knowledge together with the Data Entry Speed Test. The 150 questions in each paper here are the 30 Maths, 30 Reasoning, 45 English, 25 General Awareness and 20 Computer questions of the real paper.</p>
      <p style="{P}">Compared with Tier I, every section is longer and deeper. Maths moves further into algebra, geometry, trigonometry and data interpretation. English carries 45 questions, including comprehension passages and cloze tests, and it is the single largest block of marks in the merit calculation. General Awareness is shorter than in Tier I but still asks static GK and current affairs together.</p>
    </div>

    <div style="margin-top:2rem;">
      {h2("How the Tier 2 Papers Are Structured")}
      <div style="overflow-x:auto;margin:0 0 0.8rem;-webkit-overflow-scrolling:touch;">
        <table style="width:100%;border-collapse:collapse;min-width:560px;font-size:0.85rem;color:#334155;">
          <thead><tr><th style="{TH}">Section &amp; Module</th><th style="{TH}">Subject</th><th style="{TH}">Questions</th><th style="{TH}">Marks</th><th style="{TH}">Nature</th></tr></thead>
          <tbody>{pattern_rows}</tbody>
        </table>
      </div>
      <p style="{P}">Section I (Maths and Reasoning) carries 180 marks and Section II (English and General Awareness) carries 210 marks, so the 390 merit marks divide roughly as 46% Maths and Reasoning, 35% English and 19% General Awareness. Section III is qualifying only: you must clear the Computer Knowledge module and the typing test, but those marks are not added to your merit score.</p>
    </div>

    {old_html}

    <div style="margin-top:2rem;">
      {h2("Marking Scheme and Negative Marking in Tier 2")}
      <p style="{P}">Every question in Tier II carries 3 marks, and 1 mark is deducted for each wrong answer in Section I, Section II and the Computer Knowledge module. That is a heavier penalty in proportion than Tier I, where a wrong answer costs half a mark against two marks for a right one. In practice it means a guess on Tier II needs better odds to be worth taking, so use the previous year papers to learn which question types you can answer with confidence and which ones to leave.</p>
    </div>

    <div style="margin-top:2rem;">
      {h2("How to Use SSC CGL Tier 2 Previous Year Papers")}
      <p style="{P}">Because real Tier II papers are so few, treat each one as a full rehearsal rather than a quick practice set.</p>
      <ol style="color:#4A5568;font-size:0.9rem;line-height:1.75;margin:0 0 0.7rem 1.3rem;padding:0;">
        <li>Attempt the paper in one sitting with the timer on, exactly as you would in the exam hall.</li>
        <li>After submitting, read the solution to every question you got wrong, skipped or guessed.</li>
        <li>Note which question types cost you the most marks, section by section.</li>
        <li>Go back to those chapters before attempting the next paper.</li>
        <li>Keep one or two papers for the final weeks so you can check your level close to the exam.</li>
        <li>Once the real papers are done, move on to full-length Tier II mock tests to keep the same rhythm.</li>
      </ol>
    </div>

    <div style="margin-top:2rem;">
      {h2("Tier 2 Previous Year Papers vs Tier 1 Previous Year Papers")}
      <p style="{P}">Tier I previous year papers are plentiful, because Tier I runs across dozens of shifts in every cycle. Tier II is different: it is held on only a few days, so each cycle adds just a handful of papers. Tier I practice builds speed on 100 short questions; Tier II practice has to build stamina across 150 questions, accuracy under a harsher penalty, and depth in English and Maths. If you have already worked through the Tier I papers, the Tier II papers are the right next step once your Tier I exam is done.</p>
    </div>

    <div style="margin-top:2rem;">
      {h2("SSC CGL Tier 2 Previous Year Papers in Hindi")}
      <p style="{P}">Every Tier II paper on this page can be attempted {lang_txt}. Pick हिंदी when you start a test to see the questions and solutions in Hindi; the English Language section naturally stays in English. एसएससी सीजीएल टियर 2 के पिछले वर्ष के प्रश्न पत्र यहाँ हिंदी में भी मुफ्त ऑनलाइन हल करें, उत्तर कुंजी और हल सहित।</p>
    </div>

    <div style="margin-top:2rem;">
      {h2("Frequently Asked Questions")}
      {faq_html}
    </div>

    <div style="margin-top:1.8rem;font-size:0.9rem;line-height:1.7;">
      More SSC CGL practice: <a href="{S}/{OUTPUT_FILE}" style="color:#FF6B00;font-weight:700;">all SSC CGL previous year papers</a>, <a href="{T2_MOCK_URL}" style="color:#6366F1;font-weight:700;">Tier 2 mock tests</a>, <a href="{S}/ssc-cgl-computer-mock-test.html" style="color:#6366F1;font-weight:700;">Computer mock tests</a> and <a href="{S}/ssc-cgl-chapterwise.html" style="color:#FF6B00;font-weight:700;">chapter-wise tests</a>.
    </div>

    <div style="margin-top:2.5rem;padding-top:1.5rem;border-top:1px solid #E2E8F0;color:#94A3B8;font-size:0.82rem;text-align:center;">
      © TrickySSC — Free SSC CGL Tier 2 previous year papers, mock tests &amp; solutions in Hindi &amp; English.
    </div>

  </div>
</div>
"""

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<script src="/tssc-dark.js"></script><!-- TSSC-DARK-V1: dark mode (Off by default) -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="SSC CGL Tier 2 Previous Year Papers – Free Online Test with Solutions">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="TrickySSC">
<meta property="og:image" content="{S}/og-pyq.png">
<meta name="twitter:card" content="summary_large_image">
<link href="https://fonts.googleapis.com/css2?family=Rajdhani:wght@400;500;600;700&family=Baloo+2:wght@400;500;600;700;800&family=Hind:wght@300;400;500;600&display=swap" rel="stylesheet">
<script type="application/ld+json">
{json.dumps(crumb_schema, ensure_ascii=False)}
</script>
<script type="application/ld+json">
{json.dumps(faq_schema, ensure_ascii=False, indent=2)}
</script>
<script type="application/ld+json">
{json.dumps(itemlist_schema, ensure_ascii=False)}
</script>
{css}
</head>
<body>

{nav}
{body}
{tail}
<script src="/tssc-getapp.js" defer></script>
</body>
</html>
"""
    return page, n


# ---------------------------------------------------------------------------
# MAIN
# ---------------------------------------------------------------------------
SITEMAP_FILE = "sitemap.xml"


def update_sitemap_lastmod(page_file=OUTPUT_FILE, insert_after=None,
                           changefreq="weekly", priority="0.8"):
    """Update only the <lastmod> of the page_file entry in sitemap.xml
    to today's date. Leaves every other entry and the file's formatting
    (including CRLF/LF line endings) untouched. Safe no-op if the sitemap is
    missing. If the entry is missing and insert_after is given, a new <url>
    block is added straight after insert_after's block; otherwise it skips."""
    import os
    if not os.path.exists(SITEMAP_FILE):
        print(f"  (sitemap: {SITEMAP_FILE} not found, skipping)", file=sys.stderr)
        return

    today = datetime.datetime.utcnow().strftime("%Y-%m-%d")
    page_url = f"{SITE}/{page_file}"

    # Read in binary to preserve the file's exact line endings (CRLF vs LF).
    with open(SITEMAP_FILE, "rb") as f:
        raw = f.read()
    uses_crlf = b"\r\n" in raw
    content = raw.decode("utf-8")
    if uses_crlf:
        content = content.replace("\r\n", "\n")  # normalize for editing

    # Locate the <url>…</url> block that contains our page's <loc>.
    loc_pos = content.find(f"<loc>{page_url}</loc>")
    if loc_pos == -1:
        anchor_pos = (content.find(f"<loc>{SITE}/{insert_after}</loc>")
                      if insert_after else -1)
        anchor_end = content.find("</url>", anchor_pos) if anchor_pos != -1 else -1
        if anchor_end == -1:
            print(f"  (sitemap: {page_file} entry not found, skipping)",
                  file=sys.stderr)
            return
        anchor_end += len("</url>")
        block = (f"\n  <url>\n    <loc>{page_url}</loc>\n"
                 f"    <lastmod>{today}</lastmod>\n"
                 f"    <changefreq>{changefreq}</changefreq>\n"
                 f"    <priority>{priority}</priority>\n  </url>")
        content = content[:anchor_end] + block + content[anchor_end:]
        if uses_crlf:
            content = content.replace("\n", "\r\n")
        with open(SITEMAP_FILE, "wb") as f:
            f.write(content.encode("utf-8"))
        print(f"  added {page_file} to {SITEMAP_FILE}", file=sys.stderr)
        return

    block_start = content.rfind("<url>", 0, loc_pos)
    block_end = content.find("</url>", loc_pos)
    if block_start == -1 or block_end == -1:
        print("  (sitemap: malformed entry, skipping)", file=sys.stderr)
        return
    block = content[block_start:block_end]

    # Replace the <lastmod>…</lastmod> inside just this block.
    new_block, n = re.subn(
        r"<lastmod>.*?</lastmod>",
        f"<lastmod>{today}</lastmod>",
        block,
        count=1,
    )

    if n == 0:
        # No <lastmod> present in the block — insert one right after </loc>.
        new_block = block.replace(
            "</loc>", f"</loc>\n    <lastmod>{today}</lastmod>", 1
        )

    if new_block == block:
        print(f"  (sitemap: {page_file} lastmod already {today}, no change)",
              file=sys.stderr)
        return

    content = content[:block_start] + new_block + content[block_end:]
    # Restore the file's original line-ending style.
    if uses_crlf:
        content = content.replace("\n", "\r\n")
    with open(SITEMAP_FILE, "wb") as f:
        f.write(content.encode("utf-8"))
    print(f"  updated {SITEMAP_FILE}: {page_file} lastmod → {today}",
          file=sys.stderr)


def main():
    import urllib.parse  # noqa (used in helpers)
    print("Fetching papers from Firestore…", file=sys.stderr)
    papers = fetch_all_papers()
    print(f"  fetched {len(papers)} raw documents", file=sys.stderr)

    ordered = organize(papers)
    page, total = render(ordered)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(page)

    years = ", ".join(ordered.keys()) or "(none)"
    print(f"  wrote {OUTPUT_FILE} — {total} papers across years: {years}",
          file=sys.stderr)

    # Keep the sitemap's "last updated" date for this page in sync, so Google
    # re-crawls it promptly after new papers are added.
    update_sitemap_lastmod()

    # Any shift-wise question-paper page in pyq/ that is not in the sitemap yet
    # is added once (existing entries are left untouched). Added 2026-11-06.
    try:
        with open(SITEMAP_FILE, encoding="utf-8") as f:
            sm = f.read()
        for _key, rel in sorted(find_shift_pages().items(), reverse=True):
            if f"<loc>{SITE}/{rel}</loc>" not in sm:
                update_sitemap_lastmod(rel, insert_after=OUTPUT_FILE,
                                       changefreq="monthly", priority="0.8")
    except FileNotFoundError:
        pass

    # Dedicated Tier II page. Isolated: a failure here must never stop the
    # main PYQ page above from being published.
    try:
        t2_page, t2_total = render_tier2_page(page, ordered)
        try:
            with open(T2_OUTPUT_FILE, encoding="utf-8") as f:
                t2_changed = f.read() != t2_page
        except FileNotFoundError:
            t2_changed = True
        with open(T2_OUTPUT_FILE, "w", encoding="utf-8") as f:
            f.write(t2_page)
        print(f"  wrote {T2_OUTPUT_FILE} — {t2_total} Tier II papers",
              file=sys.stderr)
        # Only bump lastmod when the page actually changed (the main page's
        # own run-date text changes daily, this one does not).
        if t2_changed:
            update_sitemap_lastmod(T2_OUTPUT_FILE, insert_after=OUTPUT_FILE,
                                   changefreq="weekly", priority="0.8")
    except Exception as e:  # noqa: BLE001
        print(f"  WARNING: {T2_OUTPUT_FILE} not built: {e}", file=sys.stderr)


# urllib.parse needed at module level for helpers
import urllib.parse  # noqa: E402

if __name__ == "__main__":
    main()
