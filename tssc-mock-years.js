/* tssc-mock-years.js — TSSC-MOCKYEARS-V1 (2026-12-02)
 *
 * Year tabs on every mock list page (full mocks and subject-wise mocks), same as the app.
 * One year's series shows at a time (there is no "All years"); the newest series opens first.
 *
 * The years come from flutter_app/catalog.json, the file the app reads too:
 *     "mockYears": [{"y": "2027", "from": 1}]
 * "from" is the first STORED mock number of that year's series ("tier1" / "tier2" / "paper2" /
 * "paper3" give a different first number for that list). A mock sits under the year whose first
 * number is the highest one not above its own stored number (the number in data-mock).
 *
 * Every year's series is shown from Mock 1. The stored number only keeps the papers apart:
 * with {"y": "2028", "from": 61} the card  data-mock="ssc-gd_tier1_mock61"  is written as
 * "Mock 1" with data-n="1" (data-n = the number shown; search and the free-mock rule read it).
 *
 * The page's own search / "available only" filter keeps working: a card outside the picked year
 * is hidden by a class, not by the inline style those filters use.
 */
(function () {
  'use strict';
  if (window.__tsscMockYears) return;
  window.__tsscMockYears = true;

  var CAT_URL = 'https://trickyssc.com/flutter_app/catalog.json';
  var CACHE_KEY = 'tssc_mock_years_v1', CACHE_MS = 10 * 60 * 1000;
  var picked = '';   /* the year the visitor tapped; '' = newest */
  var panes = [];    /* {el, row, years:[{y, cards:[]}]} */

  function css() {
    if (document.getElementById('tssc-my-css')) return;
    var s = document.createElement('style');
    s.id = 'tssc-my-css';
    s.textContent =
      '.tssc-my-off{display:none!important;}' +
      '.tssc-my-row{display:flex;gap:.5rem;overflow-x:auto;padding:.15rem .1rem .8rem;-webkit-overflow-scrolling:touch;scrollbar-width:none;}' +
      '.tssc-my-row::-webkit-scrollbar{display:none;}' +
      '.tssc-my-chip{flex:0 0 auto;display:inline-flex;align-items:center;gap:.35rem;border:1px solid #E2E8F0;background:#fff;color:#0F172A;' +
      'border-radius:999px;padding:.5rem 1rem;font-weight:800;font-size:.86rem;line-height:1.1;font-family:inherit;cursor:pointer;box-shadow:0 3px 10px rgba(99,102,241,.08);}' +
      '.tssc-my-chip.on{background:#FF6B00;border-color:#FF6B00;color:#fff;box-shadow:0 5px 12px rgba(255,107,0,.30);}' +
      '.tssc-my-chip small{font-weight:700;font-size:.8rem;opacity:.85;}';
    document.head.appendChild(s);
  }

  /* ssc-cgl_tier2_mock7 -> {exam:'ssc-cgl', tier:'tier2'}; NTPC / Station Master use cbt1 = the first list */
  function parse(card) {
    var m = /^(.+?)_([a-z0-9]+)_mock(\d+)$/.exec(card.getAttribute('data-mock') || '');
    if (!m) return null;
    var n = parseInt(m[3], 10);   /* the stored number; data-n is the number shown (Mock 1, 2 ... in every year) */
    if (!(n > 0)) return null;
    return { exam: m[1], tier: (m[2] === 'paper2' || m[2] === 'paper3' || m[2] === 'tier2') ? m[2] : 'tier1', n: n };
  }

  function yearOf(list, tier, n) {
    var best = '', bestFrom = -1;
    for (var i = 0; i < list.length; i++) {
      var f = list[i][tier]; if (typeof f !== 'number') f = list[i].from;
      if (typeof f === 'number' && f <= n && f > bestFrom) { best = String(list[i].y); bestFrom = f; }
    }
    return best || String(list[0].y);
  }

  function paint() {
    panes.forEach(function (p) {
      var has = p.years.some(function (g) { return g.y === picked; });
      var show = has ? picked : p.years[0].y;
      p.years.forEach(function (g) {
        g.cards.forEach(function (c) { c.classList.toggle('tssc-my-off', g.y !== show); });
      });
      p.row.querySelectorAll('.tssc-my-chip').forEach(function (b) {
        b.classList.toggle('on', b.getAttribute('data-y') === show);
      });
    });
  }

  function build(cat) {
    var exams = (cat && cat.exams) || [];
    var byId = {};
    exams.forEach(function (e) { if (e && e.id && Array.isArray(e.mockYears) && e.mockYears.length) byId[e.id] = e.mockYears; });
    css();
    document.querySelectorAll('.tier-pane').forEach(function (el) {
      if (el.querySelector('.tssc-my-row')) return;
      var groups = {}, order = [];
      el.querySelectorAll('.mock-card').forEach(function (c) {
        var k = parse(c); if (!k || !byId[k.exam]) return;
        var y = yearOf(byId[k.exam], k.tier, k.n);
        if (!groups[y]) { groups[y] = { y: y, cards: [], first: k.n }; order.push(groups[y]); }
        groups[y].cards.push(c);
        if (k.n < groups[y].first) groups[y].first = k.n;
        c.setAttribute('data-year', y);
      });
      if (!order.length) return;
      order.sort(function (a, b) { return b.first - a.first; });   /* newest series first */
      var row = document.createElement('div');
      row.className = 'tssc-my-row';
      order.forEach(function (g) {
        var b = document.createElement('button');
        b.type = 'button';
        b.className = 'tssc-my-chip';
        b.setAttribute('data-y', g.y);
        b.innerHTML = '&#128197; ' + g.y + ' <small>(' + g.cards.length + ')</small>';
        b.addEventListener('click', function () { picked = g.y; paint(); });
        row.appendChild(b);
      });
      el.insertBefore(row, el.firstChild);
      panes.push({ el: el, row: row, years: order });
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
        var slim = { exams: (cat.exams || []).map(function (e) { return { id: e.id, mockYears: e.mockYears }; }) };
        try { sessionStorage.setItem(CACHE_KEY, JSON.stringify({ ts: Date.now(), cat: slim })); } catch (e) {}
        build(slim);
      })
      .catch(function (e) { if (window.console) console.warn('mock years not loaded:', e.message); });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', load); else load();
})();
