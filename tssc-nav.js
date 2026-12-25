/* ============================================================================
   tssc-nav.js — one menu for every page (TSSC-NAV-V1)
   Computers: a one-line top bar. Phones: the home page's side menu, opened by the three lines.
   Loaded by tssc-dark.js (the one script every student page has), which also decides the pages that do not get it.
   The page's old menu stays in its HTML (links for search engines, scripts that write to it) and is only hidden.
   ========================================================================== */
(function () {
  'use strict';
  if (window.__tsscNav || window.self !== window.top) return;
  var file = (location.pathname.split('/').pop() || 'index.html').toLowerCase();
  window.__tsscNav = 1;
  var S = '/';

  /* ---------- which exam is this page about? ---------- */
  var EX = [['up-police-constable', 'UP Constable'], ['up-police-si', 'UP Police SI'], ['rrb-ntpc-ug', 'NTPC UG'], ['rrb-ntpc', 'RRB NTPC'], ['rrb-station-master', 'Station Master'], ['rrb-group-d', 'Group D'],
    ['ssc-cpo', 'SSC CPO'], ['ssc-chsl', 'SSC CHSL'], ['ssc-cgl', 'SSC CGL'], ['ssc-mts', 'SSC MTS'], ['ssc-gd', 'SSC GD']], ex = null;
  for (var i = 0; i < EX.length; i++) if (file.indexOf(EX[i][0]) === 0) { ex = EX[i]; break; }
  if (/^ssc-cgl-(chapterwise|study-notes)/.test(file)) ex = null;     // these two serve every exam
  var up = ex && ex[0].indexOf('up-police') === 0;
  var U = {
    mock: ex ? S + ex[0] + '-mock-test.html' : S + 'index.html#mock',
    pyq: ex && ex[0] === 'ssc-mts' ? S + 'ssc-mts.html#pyq' : ex ? S + ex[0] + '-pyq.html' : S + 'index.html#pyq',
    ch: up ? S + ex[0] + '-chapter-wise-test.html' : S + 'ssc-cgl-chapterwise.html',
    pch: up ? S + ex[0] + '-chapter-wise-pyq.html' : S + 'ssc-pyq-chapterwise.html',
    notes: up ? S + ex[0] + '-notes.html' : S + 'ssc-cgl-study-notes.html',
    ca: up ? S + 'current-affairs-topic-wise.html?lang=hi&src=up' : S + 'current-affairs.html',
    top: S + 'top-questions.html', typ: S + 'typing-test.html', plans: S + 'plans-and-passes.html'
  };
  var cur = /mock-test|sectional|live-mock|mock-list/.test(file) ? 'mock' : /chapter-wise-pyq|pyq-chapterwise/.test(file) ? 'pch' : /chapterwise|chapter-wise/.test(file) ? 'ch' : /pyq|previous-year/.test(file) ? 'pyq' :
    /notes/.test(file) ? 'notes' : /current-affairs|^\d\d-\d\d-\d{4}/.test(file) ? 'ca' : /top-questions/.test(file) ? 'top' : /typing-test/.test(file) ? 'typ' : /plans/.test(file) ? 'plans' : /challenge/.test(file) ? 'aic' : /^trickyssc-app/.test(file) ? 'app' : '';

  var COURSES = [['SSC exams', [['ssc-cgl', 'SSC CGL', '#C2410C'], ['ssc-chsl', 'SSC CHSL', '#4338CA'], ['ssc-mts', 'SSC MTS', '#0F766E'], ['ssc-gd', 'SSC GD Constable', '#15803D'], ['ssc-cpo', 'SSC CPO', '#1E3A8A', 1]]],
    ['Railway exams', [['rrb-ntpc', 'RRB NTPC (Graduate)', '#1D4ED8'], ['rrb-ntpc-ug', 'RRB NTPC UG (12th Level)', '#4338CA', 1], ['rrb-station-master', 'RRB Station Master', '#0E7490', 1], ['rrb-group-d', 'RRB Group D', '#1D4ED8', 1]]],
    ['UP Police', [['up-police-constable', 'UP Police Constable', '#B45309', 1], ['up-police-si', 'UP Police SI', '#1E3A8A', 1]]]];
  var AIC = [['ssc-chsl-tier-1-all-india-challenge-mock', 'SSC CHSL Tier 1 · every Saturday', '#7C3AED'], ['ssc-cgl-tier-2-all-india-challenge-mock', 'SSC CGL Tier 2 · every Sunday', '#BE185D']];
  function ic(d) { return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + d + '</svg>'; }
  var I = { typ: '<rect x="2" y="6" width="20" height="12" rx="2"/><path d="M6 10h.01M10 10h.01M14 10h.01M18 10h.01M7 14h10"/>', home: '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/>', cap: '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>', mock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>', pyq: '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 13h7M9 17h7"/>', ch: '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>', pch: '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h4"/>', top: '<path d="M12 3l2.7 5.6 6.1.8-4.5 4.2 1.1 6-5.4-3-5.4 3 1.1-6L3.2 9.4l6.1-.8z"/>', aic: '<path d="M8 21h8M12 17v4M7 4h10v5a5 5 0 01-10 0z"/><path d="M17 5h3v2a3 3 0 01-3 3M7 5H4v2a3 3 0 003 3"/>', ca: '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9h10M7 13h10M7 17h6"/>', notes: '<path d="M4 4h12l4 4v12H4z"/><path d="M8 10h8M8 14h8"/>', plans: '<path d="M3 12l9-9h8v8l-9 9z"/><circle cx="15.5" cy="8.5" r="1.5"/>', app: '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>', dash: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>', find: '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>' };
  function dots(l) { return l.map(function (c) { return '<a href="' + S + c[0] + '.html"' + (c[3] ? ' data-new' : '') + (ex && ex[0] === c[0] ? ' class="cur"' : '') + '><span class="tnv-dot" style="--c:' + c[2] + '"></span>' + c[1] + '</a>'; }).join(''); }
  function ti(k) { return '<span class="tnv-i i-' + k + '">' + ic(I[k]) + '</span>'; }
  function top(k, t) { return '<a class="tnv-a' + (cur === k ? ' on' : '') + '" href="' + U[k] + '">' + ti(k) + t + '</a>'; }
  function row(k, t, h, x) { return '<a class="tss-i' + (cur === k ? ' on' : '') + (k === 'top' || k === 'typ' ? ' tss-newi' : '') + '" href="' + (h || U[k]) + '">' + ic(I[k]) + t + (x && ex ? '<span class="tnv-ex">' + ex[1] + '</span>' : '') + '</a>'; }
  var pr = cur === 'ch' || cur === 'pch' || cur === 'top' || cur === 'typ' || cur === 'aic';

  var css = 'nav.tssc-nav,.tssc-mobile-menu,#tsscMobileMenu,body>nav.nav,body>nav.topbar,body>nav.site-nav,body>header.nav,body>header.bar,body>header.site-head,.tnv-old{display:none!important}' +
  '.tnv,.tnv *,.tss,.tss *{box-sizing:border-box}.tnv{position:sticky;top:0;z-index:1500;background:#fff;border-bottom:1px solid #E2E8F0;box-shadow:0 1px 6px rgba(15,23,42,.05);font-family:"Hind",system-ui,sans-serif;text-align:left}' +
  '.tnv-in{max-width:1240px;height:63px;margin:0 auto;padding:0 20px;display:flex;align-items:center;gap:4px}' +
  '.tnv a{text-decoration:none}.tnv .tnv-logo{font:800 24px/1 "Baloo 2","Hind",sans-serif;color:#1A202C;margin-right:14px;letter-spacing:0;white-space:nowrap}.tnv .tnv-logo span{color:#FF6B00}' +
  '.tnv .tnv-a,.tnv .tnv-b{display:inline-flex;align-items:center;gap:6px;height:40px;padding:0 12px;border:0;border-radius:9px;background:transparent;color:#334155;font:600 15.5px/1 "Hind",system-ui,sans-serif;white-space:nowrap;cursor:pointer;text-transform:none;letter-spacing:0;margin:0}' +
  '.tnv .tnv-a:hover,.tnv .tnv-b:hover,.tnv .tnv-g.open .tnv-b{background:#FFF1E6;color:#C2410C}.tnv .tnv-a.on,.tnv .tnv-b.on{color:#C2410C;box-shadow:inset 0 -3px 0 #FF6B00;border-radius:9px 9px 0 0}' +
  '.tnv .tnv-b svg{width:12px;height:12px;transition:transform .15s}.tnv .tnv-g.open .tnv-b svg{transform:rotate(180deg)}' +
  '.tnv-g{position:relative}.tnv-m{position:absolute;left:0;top:46px;display:none;background:#fff;border:1px solid #E2E8F0;border-radius:14px;box-shadow:0 16px 44px rgba(15,23,42,.16);padding:12px;z-index:5}.tnv-g.open .tnv-m{display:block}.tnv-m:before{content:"";position:absolute;left:0;right:0;top:-8px;height:8px}' +
  '.tnv-m.c3{display:none;grid-template-columns:repeat(3,auto);gap:6px 14px}.tnv-g.open .tnv-m.c3{display:grid}.tnv-m h6{margin:4px 10px 6px;font:700 13px/1.3 "Hind",sans-serif;color:#64748B}' +
  '.tnv-m a{display:flex;align-items:center;gap:10px;padding:9px 10px;border-radius:8px;color:#1A202C;font:500 15px/1.25 "Hind",sans-serif;white-space:nowrap}.tnv-m a:hover,.tnv-m a.cur{background:#FFF1E6;color:#C2410C}.tnv-m a svg{width:18px;height:18px;color:#C2410C;flex:none}' +
  '.tnv-m a[data-new]:after,.tss-drop a[data-new]:after{content:"NEW";margin-left:auto;font:700 10px/1.5 "Hind",sans-serif;color:#1D4ED8;background:#DBEAFE;border-radius:5px;padding:1px 5px}.tnv-dot{width:8px;height:8px;border-radius:50%;background:var(--c);flex:none}' +
  '.tnv-r{margin-left:auto;display:flex;align-items:center;gap:8px}.tnv .tnv-ico{width:40px;height:40px;border:1px solid #E2E8F0;border-radius:10px;background:#fff;color:#334155;display:inline-flex;align-items:center;justify-content:center;cursor:pointer;padding:0;font-size:17px}.tnv .tnv-ico svg{width:18px;height:18px}.tnv .tnv-ico:hover{border-color:#FF6B00;color:#C2410C}' +
  '.tnv .tnv-plan{display:inline-flex;align-items:center;height:40px;padding:0 14px;border:1.5px solid #C2410C;border-radius:10px;color:#C2410C;font:600 15px/1 "Hind",sans-serif;white-space:nowrap}.tnv .tnv-plan:hover,.tnv .tnv-plan.on{background:#FFF1E6}' +
  '.tnv .tnv-user{display:inline-flex;align-items:center;gap:8px;height:40px;padding:0 16px;border-radius:10px;background:#C2410C;color:#fff;font:600 15px/1 "Hind",sans-serif;white-space:nowrap;max-width:170px;overflow:hidden;text-overflow:ellipsis}.tnv .tnv-user.in{background:#0F766E;padding:0 14px 0 6px}.tnv-user i{font:700 14px/28px "Hind",sans-serif;width:28px;height:28px;border-radius:8px;background:#fff;color:#0F766E;text-align:center}' +
  '.tnv-menu{display:none;flex-direction:column;justify-content:center;gap:5px;width:44px;height:44px;padding:0 10px;border:0;border-radius:10px;background:transparent;color:#1A202C;cursor:pointer}.tnv-menu i{display:block;height:2.5px;border-radius:2px;background:currentColor}' +
  '.tnv-find{display:none;border-top:1px solid #EEF2F7;padding:10px 20px}.tnv.find .tnv-find{display:block}.tnv-find form{max-width:760px;margin:0 auto}' +
  '.tnv a:focus-visible,.tnv button:focus-visible,.tss a:focus-visible,.tss button:focus-visible{outline:3px solid #1D4ED8;outline-offset:2px}' +
  /* search box and side menu: same look as the home page */
  '.tsh-search{position:relative;display:flex;align-items:center;gap:8px;height:44px;padding:0 14px;border:1px solid #CBD5E1;border-radius:12px;background:#F8FAFC}.tsh-search svg{color:#64748B;flex:none}.tsh-search input{flex:1;min-width:0;border:0;background:transparent;outline:0;font:500 15px "Hind",sans-serif;color:#1A202C;height:100%;padding:0;margin:0;box-shadow:none}.tsh-search:focus-within{border-color:#FF6B00;background:#fff}' +
  '.tsx-res{position:absolute;left:0;right:0;top:calc(100% + 6px);background:#fff;border:1px solid #E2E8F0;border-radius:12px;box-shadow:0 14px 40px rgba(15,23,42,.16);padding:6px;z-index:3000;max-height:60vh;overflow:auto}.tsx-res[hidden]{display:none!important}.tsx-res a{display:block;padding:8px 10px;border-radius:8px;text-decoration:none;color:#1A202C}.tsx-res a:hover,.tsx-res a.k{background:#FFF7ED}.tsx-res b{display:block;font:600 14.5px/1.3 "Hind",sans-serif}.tsx-res small{display:block;font-size:12px;color:#64748B}.tsx-res a:not(.tsx-chip){display:grid;grid-template-columns:auto 1fr;column-gap:10px;align-items:start}.tsx-res a:not(.tsx-chip) small{grid-column:2}.tsx-res .tsx-tag{grid-row:1/span 2;margin-top:2px;font:700 10.5px "Hind",sans-serif;border-radius:6px;padding:2px 6px;width:84px;text-align:center;overflow:hidden;white-space:nowrap}.tsx-res mark{background:#FFEDD5;color:inherit}.tsx-res .tsx-rh{padding:8px 10px 4px;font:700 12px "Hind",sans-serif;color:#64748B}.tsx-res .tsx-chips{display:flex;flex-wrap:wrap;gap:6px;padding:2px 8px 8px}.tsx-res a.tsx-chip{padding:6px 11px;border:1px solid #E2E8F0;border-radius:999px;font:600 13px "Hind",sans-serif}.tsx-res .tsx-more{display:block;width:100%;padding:9px;border:0;border-top:1px solid #F1F5F9;background:none;font:700 13.5px "Hind",sans-serif;color:#C2410C;cursor:pointer}.tsx-res .none{padding:10px;font-size:14px;color:#64748B}' +
  'aside.tss{position:fixed;left:0;top:0;bottom:0;width:min(84vw,320px);background:#fff;font-family:"Hind",system-ui,sans-serif;overflow-y:auto;padding:14px 12px 28px;z-index:100001;box-shadow:12px 0 40px rgba(15,23,42,.25);transform:translateX(-105%);transition:transform .22s ease;visibility:hidden;text-align:left}aside.tss.open{transform:none;visibility:visible}' +
  '.tss-brand{display:flex;flex-wrap:wrap;align-items:center;padding:4px 8px 14px;margin-bottom:6px;border-bottom:1px solid #F1F5F9}.tss-brand b{flex:1 0 70%;font:800 20px/1.2 "Baloo 2","Hind",sans-serif;color:#1A202C}.tss-brand small{order:3;flex-basis:100%;font-size:12.5px;color:#64748B}.tss-x{width:36px;height:36px;border:0;border-radius:18px;background:#F1F5F9;color:#334155;font:600 22px/1 system-ui,sans-serif;cursor:pointer;padding:0}' +
  '.tss-list{display:flex;flex-direction:column;gap:2px}.tss-i{display:flex;align-items:center;gap:12px;width:100%;min-height:46px;padding:9px 12px;border:0;border-radius:10px;background:transparent;color:#334155;font:600 15.5px/1.2 "Hind",sans-serif;text-decoration:none;cursor:pointer;text-align:left}.tss-i svg{flex:0 0 18px;width:18px;height:18px}.tss-i:hover{background:#FFF7ED;color:#C2410C}.tss-i.on{background:#1A202C;color:#fff;box-shadow:inset 3px 0 0 #FF6B00}html.tssc-dark .tss-i.on{background:#EA580C;color:#fff;box-shadow:none}' +
  '.tss-car{margin-left:auto;font-size:11px;transition:transform .2s}.tss-cbtn[aria-expanded="true"] .tss-car{transform:rotate(180deg)}.tss-newi:after{content:"NEW";margin-left:auto;font:700 10px/1.6 "Hind",sans-serif;color:#fff;background:#DC2626;border-radius:99px;padding:1px 7px}.tnv-ex{margin-left:auto;font:600 12px/1.6 "Hind",sans-serif;color:#C2410C;background:#FFF1E6;border-radius:6px;padding:1px 7px;white-space:nowrap}.tss-i.on .tnv-ex{background:#fff}' +
  '.tss-drop[hidden]{display:none!important}.tss-drop a{display:flex;align-items:center;gap:10px;padding:10px 12px 10px 42px;border-radius:8px;color:#334155;font:500 14.5px/1.25 "Hind",sans-serif;text-decoration:none}.tss-drop a:hover,.tss-drop a.cur{background:#FFF7ED;color:#C2410C}' +
  '.tss-dark{margin-top:8px;border-top:1px solid #F1F5F9;border-radius:0;padding-top:14px}.tss-sw{margin-left:auto;width:40px;height:22px;border-radius:11px;background:#CBD5E1;position:relative}.tss-sw:after{content:"";position:absolute;top:3px;left:3px;width:16px;height:16px;border-radius:50%;background:#fff;transition:left .2s}html.tssc-dark .tss-sw{background:#FF6B00}html.tssc-dark .tss-sw:after{left:21px}' +
  '.tss-scrim{position:fixed;inset:0;background:rgba(15,23,42,.45);z-index:100000}.tss-scrim[hidden]{display:none}body.tss-lock{overflow:hidden}body.tss-lock #tsscGetAppBar,body.tss-lock .tgf,body.tss-lock .ytf{display:none!important}#tsscDarkBtn{display:none!important}' +
  '@media(max-width:1120px){.tnv .tnv-plan{padding:0 11px}.tnv .tnv-a,.tnv .tnv-b{padding:0 9px;font-size:15px}.tnv .tnv-logo{margin-right:6px}}' +
  '@media(max-width:960px){.tnv-in{padding:0 12px 0 6px}.tnv .tnv-a,.tnv-g,.tnv .tnv-plan,.tnv .tnv-moon{display:none}.tnv-menu{display:inline-flex}.tnv .tnv-user{height:38px}}' +
  '.un nav.tabs,.tier-tabs{top:64px!important}' +
  '.tnv-r{min-width:0}.tnv .tnv-user{flex:0 1 auto;min-width:0;max-width:150px}.tnv .tnv-user i{flex:none}.tnv .tnv-user span{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;line-height:1.5}.tnv .tnv-ico,.tnv .tnv-plan{flex:none}' +
  '@media print{.tnv,.tss,.tss-scrim{display:none!important}}';
  css += '.tnv-i svg{width:18px!important;height:18px!important;transform:none!important;display:block}';
  css += '.tnv .tnv-a,.tnv .tnv-b{font-weight:700;font-size:16.5px;color:#0F172A;height:42px;padding:0 10px;gap:7px;border-radius:11px}.tnv-i{display:block;color:var(--k);flex:none}.i-home{--k:#15803D}.i-cap{--k:#C2410C}.i-mock{--k:#1D4ED8}.i-pyq{--k:#6D28D9}.i-ch{--k:#0F766E}.i-notes{--k:#B45309}.i-ca{--k:#BE185D}.tnv .tnv-a.on,.tnv .tnv-b.on{background:#FFEDD5;color:#9A3412;border-radius:11px 11px 0 0;box-shadow:inset 0 -4px 0 #FF6B00}@media(max-width:1180px){.tnv-i{display:none}}';
  css += '@media(max-width:1120px){.tnv .tnv-a,.tnv .tnv-b{padding:0 8px;font-size:15.5px}}';
  /* room for Home (2026-12-21): wider bar, a little less space between items, icons only where all of it fits on one line */
  css += '.tnv-in{max-width:1320px}.tnv .tnv-a,.tnv .tnv-b{padding:0 8px}@media(max-width:1240px){.tnv-i{display:none}}@media(max-width:1040px){.tnv-in{gap:2px}.tnv .tnv-a,.tnv .tnv-b{padding:0 6px;font-size:15px}.tnv .tnv-logo{margin-right:4px}.tnv-r{gap:6px}}';

  function build() {
    var f = document.createElement('link'); f.rel = 'stylesheet'; f.href = 'https://fonts.googleapis.com/css2?family=Baloo+2:wght@800&family=Hind:wght@500;600;700&display=swap'; document.head.appendChild(f);
    var st = document.createElement('style'); st.id = 'tssc-nav-css'; st.textContent = css; document.head.appendChild(st);
    var olds = document.querySelectorAll('body>nav,body>header.nav,body>header.site-header');
    for (var i = 0; i < olds.length; i++) if (olds[i].querySelector('.logo,.nav-inner,.nav-in,.main-nav')) olds[i].classList.add('tnv-old');
    /* pages whose old menu did not stay on top: keep "jump to" headings clear of this one */
    var stuck = [].some.call(document.querySelectorAll('nav.tssc-nav,.tnv-old,body>nav.nav,body>nav.topbar,body>nav.site-nav,body>header.nav,body>header.bar,body>header.site-head'), function (e) { return /sticky|fixed/.test(getComputedStyle(e).position); });
    if (!stuck) document.documentElement.style.scrollPaddingTop = '76px';
    var form = '<form class="tsh-search" role="search" onsubmit="return false">' + ic(I.find).replace('<svg', '<svg width="18" height="18"') + '<input type="search" class="tsx-q" placeholder="Search mocks, PYQs, chapters, notes…" aria-label="Search TrickySSC" autocomplete="off" enterkeyhint="go"><div class="tsx-res" hidden></div></form>';
    var car = ic('<path d="M5 9l7 7 7-7"/>').replace('stroke-width="2"', 'stroke-width="3"');
    var h = document.createElement('header'); h.className = 'tnv'; h.id = 'tsscNav';
    h.innerHTML = '<div class="tnv-in"><button class="tnv-menu" type="button" aria-label="Open menu" aria-expanded="false"><i></i><i></i><i></i></button><a class="tnv-logo" href="' + S + 'index.html">Tricky<span>SSC</span></a>' +
      '<a class="tnv-a" href="' + S + 'index.html">' + ti('home') + 'Home</a>' +
      '<div class="tnv-g"><button class="tnv-b' + (ex && !cur ? ' on' : '') + '" type="button" aria-expanded="false">' + ti('cap') + 'Courses' + car + '</button><div class="tnv-m c3">' + COURSES.map(function (g) { return '<div><h6>' + g[0] + '</h6>' + dots(g[1]) + '</div>'; }).join('') + '</div></div>' +
      top('mock', 'Mock tests') + top('pyq', 'PYQs') +
      '<div class="tnv-g"><button class="tnv-b' + (pr ? ' on' : '') + '" type="button" aria-expanded="false">' + ti('ch') + 'Practice' + car + '</button><div class="tnv-m"><a href="' + U.ch + '">' + ic(I.ch) + 'Chapter tests</a><a href="' + U.pch + '">' + ic(I.pch) + 'PYQ chapter tests</a><a href="' + U.top + '">' + ic(I.top) + 'Top Questions</a><a data-new href="' + U.typ + '">' + ic(I.typ) + 'Free typing test</a><h6 style="margin-top:10px">All India Challenge</h6>' + dots(AIC) + '</div></div>' +
      top('notes', 'Notes') + top('ca', 'Current affairs') +
      '<div class="tnv-r"><button class="tnv-ico tnv-s" type="button" aria-label="Search">' + ic(I.find) + '</button><button class="tnv-ico tnv-moon" type="button" aria-label="Dark mode on / off">🌙</button><a class="tnv-plan' + (cur === 'plans' ? ' on' : '') + '" href="' + U.plans + '">Plans</a><a class="tnv-user" href="' + S + 'login.html">Login</a></div></div><div class="tnv-find">' + form + '</div>';
    document.body.insertBefore(h, document.body.firstChild);
    var early = document.getElementById('tssc-nav-early'); if (early) early.remove();
    var p = document.createElement('aside'); p.className = 'tss'; p.id = 'tssPanel'; p.setAttribute('aria-label', 'TrickySSC menu');
    p.innerHTML = '<div class="tss-brand"><b>TrickySSC</b><small>Free SSC, Railway &amp; UP Police exam prep</small><button class="tss-x" type="button" aria-label="Close menu">×</button></div><div class="tss-list">' +
      row('home', 'Home', S + 'index.html') + '<button class="tss-i tss-cbtn" type="button" aria-expanded="false">' + ic(I.cap) + 'Courses <span class="tss-car">▼</span></button><div class="tss-drop" hidden>' + COURSES.map(function (g) { return dots(g[1]); }).join('') + '</div>' +
      row('mock', 'Mock tests', 0, 1) + row('pyq', 'Previous year papers', 0, 1) + row('ch', 'Chapter tests') + row('pch', 'PYQ chapter tests') + row('top', 'Top Questions') + row('typ', 'Free typing test') +
      '<button class="tss-i tss-cbtn" type="button" aria-expanded="false">' + ic(I.aic) + 'All India Challenge <span class="tss-car">▼</span></button><div class="tss-drop" hidden>' + dots(AIC) + '</div>' +
      row('ca', 'Current affairs') + row('notes', 'Study notes') + row('plans', 'Plans &amp; passes') + row('app', 'App &amp; channels', S + 'trickyssc-app.html') + row('dash', 'My Dashboard', S + 'dashboard.html') +
      '<button class="tss-i tss-dark" type="button"><span style="width:18px;text-align:center">🌙</span>Dark mode<span class="tss-sw"></span></button></div>';
    var sc = document.createElement('div'); sc.className = 'tss-scrim'; sc.hidden = true;
    document.body.appendChild(sc); document.body.appendChild(p);

    var $ = function (q) { return h.querySelector(q); }, mb = $('.tnv-menu');
    function drawer(o) { p.classList.toggle('open', o); sc.hidden = !o; document.body.classList.toggle('tss-lock', o); mb.setAttribute('aria-expanded', o); if (o) try { p.querySelector('.tss-i').focus({ preventScroll: true }); } catch (e) {} else mb.focus({ preventScroll: true }); }
    mb.onclick = function () { drawer(true); }; sc.onclick = p.querySelector('.tss-x').onclick = function () { drawer(false); };
    var x0 = null; p.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true }); p.addEventListener('touchend', function (e) { if (x0 !== null && e.changedTouches[0].clientX - x0 < -60) drawer(false); x0 = null; });
    p.addEventListener('click', function (e) { var b = e.target.closest('.tss-cbtn'); if (b) { var d = b.nextElementSibling; d.hidden = !d.hidden; b.setAttribute('aria-expanded', !d.hidden); } else if (e.target.closest('a') && p.classList.contains('open')) drawer(false); });
    var gs = h.querySelectorAll('.tnv-g');
    function shut(k) { gs.forEach(function (g) { if (g !== k) { g.classList.remove('open'); g.firstChild.setAttribute('aria-expanded', false); } }); }
    gs.forEach(function (g) {
      var hov = matchMedia('(hover:hover)').matches;
      function set(o) { shut(g); g.classList.toggle('open', o); g.firstChild.setAttribute('aria-expanded', o); }
      if (hov) { g.onmouseenter = function () { set(true); }; g.onmouseleave = function () { set(false); }; }
      g.firstChild.onclick = function (e) { e.stopPropagation(); set(hov && e.detail ? true : !g.classList.contains('open')); };
    });
    document.addEventListener('click', function (e) { if (!e.target.closest('.tnv-g')) shut(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { shut(); h.classList.remove('find'); if (p.classList.contains('open')) drawer(false); } });
    function dark() { if (window.tsscTheme) { tsscTheme.set(tsscTheme.dark() ? 'light' : 'dark'); moon(); } }
    function moon() { $('.tnv-moon').textContent = window.tsscTheme && tsscTheme.dark() ? '☀️' : '🌙'; }
    $('.tnv-moon').onclick = dark; p.querySelector('.tss-dark').onclick = dark; moon();
    function search() { if (window.__tnS) return; window.__tnS = 1; var s = document.createElement('script'); s.src = '/tssc-search.js'; document.head.appendChild(s); }
    $('.tnv-s').onclick = function () { h.classList.toggle('find'); search(); if (h.classList.contains('find')) $('.tsx-q').focus(); };
    $('.tsx-q').addEventListener('focus', search, { once: true });
    /* signed in: the name, linking to the dashboard */
    function who() {
      var u = {}; try { u = JSON.parse(localStorage.getItem('tssc_user') || '{}') || {}; } catch (e) {}
      var out = document.documentElement.classList.contains('tssc-auth-out'), n = !out && u.name ? String(u.name).trim().split(/\s+/)[0] : '', a = $('.tnv-user');
      a.className = 'tnv-user' + (n ? ' in' : ''); a.href = S + (n ? 'dashboard.html' : 'login.html'); a.textContent = '';
      if (n) { var b = document.createElement('i'); b.textContent = n.charAt(0).toUpperCase(); a.appendChild(b); }
      var t = document.createElement('span'); t.textContent = n || 'Login'; a.appendChild(t);
    }
    who(); new MutationObserver(who).observe(document.documentElement, { attributes: true, attributeFilter: ['class'] }); addEventListener('storage', who);
  }
  if (document.body && document.readyState !== 'loading') build(); else document.addEventListener('DOMContentLoaded', build);
})();
