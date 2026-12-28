/* tssc-mock-years.js — TSSC-MOCKYEARS-V1 (2026-12-02), TSSC-LEVELS-V1 (2026-12-11)
 *
 * The year band and the Selection Level / Topper Level tabs on every mock list page, same as the app.
 * One year's series shows at a time (there is no "All years"); the newest series opens first.
 *
 * Everything comes from flutter_app/catalog.json, the file the app reads too:
 *     "mockYears":  [{"y": "2027", "from": 1}]
 *     "mockLevels": [{"y": "2026", "list": "tier2", "topper": 61, "sel": 60, "top": 40, "topFree": 2,
 *                     "sect": "same", "show": false, "nextSel": [], "nextTop": [{"n": 9, "on": "15 Dec"}]}]
 * mockYears "from" is the first STORED mock number of that year's series ("tier1" / "tier2" / "paper2" /
 * "paper3" give a different first number for that list). A mock sits under the year whose first number is
 * the highest one not above its own stored number (the number in data-mock).
 * mockLevels "topper" is the first STORED number of Topper Level in that year and list. A Topper card is
 * written in the page with data-level="top" and data-n = the number shown (stored 61 = Mock 1). The two
 * level tabs appear once a Topper mock is live (or "show" is true); until then Topper cards stay hidden.
 * sel / top = mocks planned ("8 of 40 live"); nextSel / nextTop = the mocks coming next with their day.
 * "listAll": true shows every Topper card (locked, with the page's own label) before any day is given.
 * sect "same" = section tests are the Selection Level mocks split into sections, so the notes are shown;
 * "separate" = no notes.
 *
 * The page's own search / "available only" filter keeps working: a card outside the picked year or level
 * is hidden by a class, not by the inline style those filters use.
 */
(function () {
  'use strict';
  if (window.__tsscMockYears) return;
  window.__tsscMockYears = true;

  var CAT_URL = 'https://trickyssc.com/flutter_app/catalog.json';
  var CACHE_KEY = 'tssc_mock_years_v2', CACHE_MS = 10 * 60 * 1000;
  var picked = '';   /* the year the visitor tapped; '' = newest */
  var topOn = false; /* Topper Level picked */
  var panes = [];    /* {el, head, exam, tier, years:[{y, cards:[], first}]} */
  var LV = {};       /* exam id -> mockLevels */
  var SECTIONAL = /-(quant|maths|reasoning|english|gk|computer|data-interpretation|logical-capability|maths-science|mental-reasoning)-mock-test\.html/.test(location.pathname);
  var timer = 0;

  function css() {
    if (document.getElementById('tssc-my-css')) return;
    var s = document.createElement('style');
    s.id = 'tssc-my-css';
    s.textContent =
      '.tssc-my-off{display:none!important;}' +
      '.tssc-my-head{margin:0 0 .9rem;font-family:inherit;}' +
      '.tssc-my-band{display:flex;align-items:center;justify-content:space-between;gap:.8rem;background:linear-gradient(135deg,#312E81,#1E1B4B);color:#fff;border-radius:16px;padding:.6rem .7rem .6rem 1rem;box-shadow:0 5px 14px rgba(30,27,75,.22);position:relative;}' +
      '.tssc-my-band small{display:block;font-size:.68rem;letter-spacing:.09em;color:#C7D2FE;font-weight:700;}' +
      '.tssc-my-band b{display:block;font-size:1.25rem;line-height:1.15;font-weight:800;}' +
      '.tssc-my-chg{border:0;background:#4338CA;color:#fff;font:inherit;font-weight:800;font-size:.84rem;border-radius:999px;padding:.55rem .95rem;min-height:44px;cursor:pointer;}' +
      '.tssc-my-menu{position:absolute;right:.5rem;top:calc(100% + .35rem);z-index:30;min-width:260px;max-width:92vw;background:#fff;color:#1E1B4B;border:1px solid #D1D5DB;border-radius:14px;padding:.35rem;box-shadow:0 12px 30px rgba(30,27,75,.2);}' +
      '.tssc-my-menu button{display:block;width:100%;text-align:left;border:0;background:#fff;color:inherit;font:inherit;border-radius:10px;padding:.6rem .8rem;min-height:48px;cursor:pointer;}' +
      '.tssc-my-menu button.on{background:#EEF2FF;}' +
      '.tssc-my-menu button b{display:block;font-size:1rem;}' +
      '.tssc-my-menu button span{display:block;font-size:.8rem;color:#4B5563;font-weight:600;}' +
      '.tssc-my-lv{display:flex;gap:.6rem;margin-top:.6rem;}' +
      '.tssc-my-lv button{flex:1;min-width:0;text-align:left;border:2px solid #D1D5DB;background:#fff;color:#1E1B4B;font:inherit;border-radius:16px;padding:.55rem .8rem;min-height:60px;cursor:pointer;}' +
      '.tssc-my-lv button b{display:block;font-size:1rem;font-weight:800;}' +
      '.tssc-my-lv button span{display:block;font-size:.8rem;font-weight:700;color:#4B5563;}' +
      '.tssc-my-lv button.on{color:#fff;border-color:transparent;}' +
      '.tssc-my-lv button.on span{color:#fff;}' +
      '.tssc-my-lv button.sel.on{background:linear-gradient(180deg,#D4571F,#C2410C);box-shadow:0 5px 12px rgba(194,65,12,.3);}' +
      '.tssc-my-lv button.top.on{background:linear-gradient(180deg,#7446C9,#5B21B6);box-shadow:0 5px 12px rgba(91,33,182,.3);}' +
      '.tssc-my-new{display:inline-block;margin-left:.35rem;padding:.1rem .45rem;border-radius:999px;background:#F59E0B;color:#1E1B4B;font-style:normal;font-size:.68rem;font-weight:900;letter-spacing:.03em;vertical-align:middle;animation:tsscMyBlink 1.1s ease-in-out infinite;}' +
      '@keyframes tsscMyBlink{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.35;transform:scale(.92)}}' +
      '.tssc-my-st{margin-top:.7rem;}' +
      '.tssc-my-st div{display:flex;justify-content:space-between;align-items:baseline;gap:.6rem;}' +
      '.tssc-my-st b{font-size:1.02rem;font-weight:800;color:#1E1B4B;}' +
      '.tssc-my-st span{font-size:.82rem;font-weight:700;color:#4B5563;text-align:right;}' +
      '.tssc-my-st i{display:block;height:6px;border-radius:999px;background:#DDE1F0;margin-top:.35rem;overflow:hidden;}' +
      '.tssc-my-st i u{display:block;height:6px;border-radius:999px;}' +
      '.tssc-my-note{margin-top:.7rem;background:#E8ECFF;border:1px solid #C7D2FE;border-radius:14px;padding:.6rem .8rem;font-size:.86rem;line-height:1.45;color:#312E81;font-weight:600;}' +
      '.tssc-dark .tssc-my-lv button{background:#1E293B;border-color:#334155;color:#E2E8F0;}' +
      '.tssc-dark .tssc-my-lv button span{color:#CBD5E1;}' +
      '.tssc-dark .tssc-my-st b{color:#E2E8F0;}.tssc-dark .tssc-my-st span{color:#CBD5E1;}.tssc-dark .tssc-my-st i{background:#334155;}' +
      '.tssc-dark .tssc-my-note{background:#1E293B;border-color:#3730A3;color:#C7D2FE;}' +
      '.tssc-dark .tssc-my-menu,.tssc-dark .tssc-my-menu button{background:#1E293B;color:#E2E8F0;}.tssc-dark .tssc-my-menu button.on{background:#312E81;}.tssc-dark .tssc-my-menu button span{color:#CBD5E1;}';
    document.head.appendChild(s);
  }

  /* ssc-cgl_tier2_mock7 -> {exam:'ssc-cgl', tier:'tier2', n:7}; NTPC / Station Master use cbt1 = the first list */
  function parse(card) {
    var m = /^(.+?)_([a-z0-9]+)_mock(\d+)$/.exec(card.getAttribute('data-mock') || '');
    if (!m) return null;
    var n = parseInt(m[3], 10);   /* the stored number; data-n is the number shown */
    if (!(n > 0)) return null;
    return { exam: m[1], tier: (m[2] === 'paper2' || m[2] === 'paper3' || m[2] === 'tier2' || m[2] === 'cbt2') ? m[2] : 'tier1', n: n };   /* TSSC-UGCBT2-V1: a CBT 2 list is its own list (mockLevels "list": "cbt2") */
  }

  function yearOf(list, tier, n) {
    var best = '', bestFrom = -1;
    for (var i = 0; i < list.length; i++) {
      var f = list[i][tier]; if (typeof f !== 'number') f = list[i].from;
      if (typeof f === 'number' && f <= n && f > bestFrom) { best = String(list[i].y); bestFrom = f; }
    }
    return best || String(list[0].y);
  }

  function levelDef(exam, tier, y) {
    var l = LV[exam] || [];
    for (var i = 0; i < l.length; i++) if (l[i] && l[i].list === tier && String(l[i].y) === y) return l[i];
    return null;
  }
  function isLive(c) { return c.classList.contains('live'); }
  function shownN(c) { return parseInt(c.getAttribute('data-n') || '0', 10); }
  function esc(t) { return String(t).replace(/[&<>"]/g, function (ch) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch]; }); }

  /* what one year of one pane holds: its Selection and Topper cards, and whether the level tabs show */
  function split(p, g) {
    var d = levelDef(p.exam, p.tier, g.y), sel = g.cards, top = [];
    if (d && d.topper > 0) {
      sel = []; g.cards.forEach(function (c) { (parse(c).n >= d.topper ? top : sel).push(c); });
    }
    var tabs = !!(d && d.topper > 0 && !SECTIONAL && (d.show === true || top.some(isLive)));
    return { d: d, sel: sel, top: top, tabs: tabs };
  }

  function paint() {
    panes.forEach(function (p) {
      var has = p.years.some(function (g) { return g.y === picked; });
      var show = has ? picked : p.years[0].y;
      var cur = null;
      p.years.forEach(function (g) {
        var s = split(p, g);
        if (g.y !== show) { g.cards.forEach(function (c) { c.classList.add('tssc-my-off'); c.classList.remove('tssc-lv-on'); }); return; }
        cur = s; cur.y = g.y;
        var top = s.tabs && topOn;
        var next = (s.d && (top ? s.d.nextTop : s.d.nextSel)) || [];
        var nextOn = {}; next.forEach(function (x) { if (x && x.n) nextOn[x.n] = x.on; });
        s.sel.forEach(function (c) { c.classList.toggle('tssc-my-off', top); });
        s.top.forEach(function (c) {
          /* a Topper mock that is not live yet shows only when the catalog gives its day */
          var on = top && (isLive(c) || nextOn[shownN(c)] !== undefined || (s.d && s.d.listAll === true));   /* TSSC-UGCBT2-V1: "listAll": true lists every Topper card before its day is known */
          c.classList.toggle('tssc-my-off', !on);
          c.classList.toggle('tssc-lv-on', on);   /* the page hides a Topper card that does not carry this class */
          if (on && !isLive(c) && nextOn[shownN(c)] !== undefined) {
            var lab = c.querySelector('.mc-lock:not(.mc-paid-tag) span'), txt = '📅 Live on ' + nextOn[shownN(c)];
            if (lab && lab.textContent !== txt) lab.textContent = txt;
          }
        });
        cur.top_ = top; cur.next = next;
      });
      head(p, show, cur);
    });
  }

  function head(p, show, s) {
    var many = p.years.length > 1, h = '';
    h += '<div class="tssc-my-band"><div><small>MOCK SERIES</small><b>' + esc(show) + '</b></div>' +
      (many ? '<button type="button" class="tssc-my-chg" aria-haspopup="true">Change year &#9662;</button>' : '') + '</div>';
    if (s) {
      var d = s.d, list = s.top_ ? s.top : s.sel, live = list.filter(isLive).length;
      if (s.tabs) {
        var same = d.sect !== 'separate';
        h += '<div class="tssc-my-lv">' +
          '<button type="button" class="sel' + (s.top_ ? '' : ' on') + '" data-lv="sel"><b>Selection Level</b><span>' + (same ? (d.sel || s.sel.length) + ' mocks &middot; Full + Sectional (same papers)' : (d.sel || s.sel.length) + ' full mocks') + '</span></button>' +   /* TSSC-LVCOUNT-V1 (2026-12-21): the number of mocks on both tabs */
          '<button type="button" class="top' + (s.top_ ? ' on' : '') + '" data-lv="top"><b>Topper Level' + (d.topNew !== false ? ' <em class="tssc-my-new">&#9733; NEW</em>' : '') + '</b><span>' + (same ? (d.top || s.top.length) + ' mocks &middot; Full mocks only' : (d.top || s.top.length) + ' full mocks') + '</span></button></div>';
      }
      var total = d ? (s.top_ ? d.top : d.sel) : 0;
      if (total > 0) {
        var nx = null; (s.next || []).forEach(function (x) { if (!nx && x && x.n > live) nx = x; });
        var right = nx ? ('Next: Mock ' + nx.n + ' on ' + esc(nx.on)) : (live >= total ? (SECTIONAL ? 'All section tests are live' : 'All mocks are live') : '');
        h += '<div class="tssc-my-st"><div><b>' + live + ' of ' + total + ' live</b><span>' + right + '</span></div>' +
          '<i><u style="width:' + Math.max(0, Math.min(100, Math.round(live * 100 / total))) + '%;background:' + (s.tabs ? (s.top_ ? '#5B21B6' : '#C2410C') : '#FF6B00') + '"></u></i></div>';
      }
      if (s.tabs && d.sect !== 'separate') {
        h += '<div class="tssc-my-note">' + (s.top_
          ? '<b>Full mocks only.</b> Topper Level mocks are not available as section tests in the ' + esc(show) + ' series.'
          : '<b>Same papers, two ways.</b> Attempt each Selection Level mock in full here, or section-wise on the subject-wise mock pages. They are not separate tests.') + '</div>';
      }
    }
    if (p.head.__html === h) return;
    p.head.__html = h;
    p.head.innerHTML = h;
    var chg = p.head.querySelector('.tssc-my-chg');
    if (chg) chg.addEventListener('click', function (ev) {
      ev.stopPropagation();
      var band = p.head.querySelector('.tssc-my-band'), old = band.querySelector('.tssc-my-menu');
      if (old) { old.remove(); return; }
      var m = document.createElement('div'); m.className = 'tssc-my-menu';
      p.years.forEach(function (g) {
        var sp = split(p, g), b = document.createElement('button');
        b.type = 'button'; if (g.y === show) b.className = 'on';
        var line = sp.tabs
          ? 'Selection ' + sp.sel.filter(isLive).length + (sp.d.sel ? ' of ' + sp.d.sel : '') + ' live · Topper ' + sp.top.filter(isLive).length + (sp.d.top ? ' of ' + sp.d.top : '') + ' live'
          : sp.sel.filter(isLive).length + ' mocks live';
        b.innerHTML = '<b>' + esc(g.y) + '</b><span>' + line + '</span>';
        b.addEventListener('click', function () { picked = g.y; topOn = false; paint(); });
        m.appendChild(b);
      });
      band.appendChild(m);
      setTimeout(function () { document.addEventListener('click', function off() { m.remove(); document.removeEventListener('click', off); }); }, 0);
    });
    p.head.querySelectorAll('.tssc-my-lv button').forEach(function (b) {
      b.addEventListener('click', function () { topOn = b.getAttribute('data-lv') === 'top'; paint(); });
    });
  }

  function build(cat) {
    var exams = (cat && cat.exams) || [];
    var byId = {};
    exams.forEach(function (e) {
      if (!e || !e.id) return;
      if (Array.isArray(e.mockYears) && e.mockYears.length) byId[e.id] = e.mockYears;
      if (Array.isArray(e.mockLevels)) LV[e.id] = e.mockLevels;
    });
    css();
    document.querySelectorAll('.tier-pane').forEach(function (el) {
      if (el.querySelector('.tssc-my-head')) return;
      var groups = {}, order = [], first = null;
      el.querySelectorAll('.mock-card').forEach(function (c) {
        var k = parse(c); if (!k || !byId[k.exam]) return;
        if (!first) first = k;
        var y = el.getAttribute('data-series-year') || yearOf(byId[k.exam], k.tier, k.n);   /* TSSC-CPO-P2-V2: a list can name its own year (SSC CPO Paper II = 2027) */
        if (!groups[y]) { groups[y] = { y: y, cards: [], first: k.n }; order.push(groups[y]); }
        groups[y].cards.push(c);
        if (k.n < groups[y].first) groups[y].first = k.n;
        c.setAttribute('data-year', y);
      });
      if (!order.length) return;
      order.sort(function (a, b) { return b.first - a.first; });   /* newest series first */
      var hd = document.createElement('div');
      hd.className = 'tssc-my-head';
      el.insertBefore(hd, el.firstChild);
      var p = { el: el, head: hd, exam: first.exam, tier: first.tier, years: order };
      panes.push(p);
      /* cards turn "live" a moment after the page opens (the page reads what is uploaded): paint again then */
      if (window.MutationObserver) {
        new MutationObserver(function () { clearTimeout(timer); timer = setTimeout(paint, 120); })
          .observe(el, { attributes: true, attributeFilter: ['class'], subtree: true });
      }
    });
    paint();
  }

  function load() {
    try {
      var c = JSON.parse(sessionStorage.getItem(CACHE_KEY) || 'null');
      if (c && Date.now() - c.ts < CACHE_MS && c.cat) { build(c.cat); return; }
    } catch (e) {}
    fetch(CAT_URL + '?t=' + Math.floor(Date.now() / 300000))
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (cat) {
        var slim = { exams: (cat.exams || []).map(function (e) { return { id: e.id, mockYears: e.mockYears, mockLevels: e.mockLevels }; }) };
        try { sessionStorage.setItem(CACHE_KEY, JSON.stringify({ ts: Date.now(), cat: slim })); } catch (e) {}
        build(slim);
      })
      .catch(function (e) { if (window.console) console.warn('mock years not loaded:', e.message); });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', load); else load();
})();
