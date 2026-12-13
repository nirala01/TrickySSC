/* ============================================================================
   tssc-search.js — TSSC-SEARCH-V2 (2026-12-13)
   The search boxes on the home page (.tsx-q). Searches every page in the sitemaps
   (/search-index.json, rebuilt by the "Build search index" GitHub Action) plus the
   home page's own sections.
   - understands short forms: maths = quant, GK = GA = general awareness, PYQ = previous
     year paper, CA = current affairs, Tier 1 = Tier I, SM = Station Master, ...
   - forgives small spelling mistakes (geomtry, reasonig, mensuraton)
   - ranks exam pages and mock / PYQ hubs first, single papers and daily CA pages after
   - Popular and Recent searches when the box is empty; "/" jumps to the box on a computer
   - each search is sent to Google Analytics as a "search" event (see what students look for)
   ========================================================================== */
(function () {
  'use strict';
  var INPUTS = document.querySelectorAll('.tsx-q');
  if (!INPUTS.length) return;

  var CAT = {
    exam:    ['Exam',            '#9A3412', '#FFEDD5'],
    mock:    ['Mock test',       '#1D4ED8', '#DBEAFE'],
    pyq:     ['PYQ',             '#166534', '#DCFCE7'],
    chapter: ['Chapter test',    '#6D28D9', '#EDE9FE'],
    notes:   ['Notes',           '#0E7490', '#CFFAFE'],
    ca:      ['Current affairs', '#9D174D', '#FCE7F3'],
    top:     ['Top Questions',   '#B45309', '#FEF3C7'],
    home:    ['On this page',    '#334155', '#F1F5F9'],
    page:    ['Page',            '#334155', '#F1F5F9']
  };
  /* phrases first (several words -> one word), then single-word synonyms */
  var PHRASES = [
    [/\bprevious years?( question)?( papers?)?\b|\bquestion papers?\b|\bold papers?\b|\bpast papers?\b|\bpyqs\b/g, 'pyq'],
    [/\bcurrent affairs?\b|\bkarent afe?yars?\b|करें?ट अफेयर्स|करंट अफेयर्स/g, 'ca'],
    [/\bgeneral awareness\b|\bgeneral knowledge\b|\bgeneral studies\b|\bstatic gk\b/g, 'gk'],
    [/\bgeneral intelligence\b|\blogical reasoning\b/g, 'reasoning'],
    [/\bquantitative aptitude\b|\bmathematical abilit(y|ies)\b/g, 'maths'],
    [/\bmock tests?\b|\btest series\b|\bpractice sets?\b/g, 'mock'],
    [/\bstation masters?\b|\bsection controllers?\b/g, 'stationmaster'],
    [/\bup police\b|\buttar pradesh police\b/g, 'uppolice'],
    [/\bstudy notes?\b|\bshort notes?\b/g, 'notes'],
    [/\bchapter ?wise\b|\btopic ?wise\b/g, 'chapter'],
    [/\b(tier|paper|phase|cbt) ?- ?/g, '$1 '],
    [/\b(tier|paper|phase|cbt) (iii|ii|i)\b/g, function (m, a, b) { return a + ' ' + ({ i: '1', ii: '2', iii: '3' })[b]; }],
    [/\b(tier|paper|phase|cbt) (\d)\b/g, '$1$2'],                     // "tier 1" is one word, so Tier 2 pages don't match it
    [/\bntpc ?ug\b|\bntpc undergraduate\b|\bntpc 12th\b/g, 'ntpc ug']
  ];
  var WORD = {
    math: 'maths', mathematics: 'maths', quant: 'maths', quants: 'maths', ganit: 'maths', 'गणित': 'maths', aptitude: 'maths',
    ga: 'gk', gs: 'gk', 'सामान्य': 'gk',
    gi: 'reasoning', reason: 'reasoning', 'रीजनिंग': 'reasoning', tarkshakti: 'reasoning',
    eng: 'english', 'अंग्रेजी': 'english',
    mocks: 'mock', 'मॉक': 'mock',
    paper: 'pyq', papers: 'pyq',
    sm: 'stationmaster', upp: 'uppolice',
    note: 'notes', 'हिंदी': 'hindi', hin: 'hindi',
    combined: '', graduate: 'graduate', '10+2': 'chsl',
    sylabus: 'syllabus', syllabuss: 'syllabus', vacancies: 'vacancy', salaries: 'salary'
  };
  var STOP = { the: 1, of: 1, for: 1, and: 1, in: 1, on: 1, a: 1, an: 1, to: 1, ki: 1, ka: 1, ke: 1, with: 1, free: 1, online: 1, questions: 1, question: 1, test: 1, tests: 1, ssc: 0 };

  function norm(s) {
    s = (' ' + String(s || '').toLowerCase() + ' ').replace(/&amp;/g, ' and ').replace(/[’'`]/g, '');
    s = s.replace(/[^0-9a-zऀ-ॿ+]+/g, ' ');
    for (var i = 0; i < PHRASES.length; i++) s = s.replace(PHRASES[i][0], PHRASES[i][1]);
    return s;
  }
  function toks(s, keepStop) {
    var out = [], w = norm(s).split(' ');
    for (var i = 0; i < w.length; i++) {
      var t = w[i]; if (!t) continue;
      if (WORD.hasOwnProperty(t)) { t = WORD[t]; if (!t) continue; }
      if (!keepStop && STOP[t]) continue;
      if (t.length > 4 && /[a-z]s$/.test(t) && !/ss$/.test(t)) t = t.slice(0, -1);   // tests -> test
      out.push(t);
    }
    return out;
  }
  function near(a, b) {                       // true when a and b differ by at most 1 (2 for long words) edits
    var max = a.length >= 8 ? 2 : 1;
    if (Math.abs(a.length - b.length) > max) return false;
    var prev = [], cur, i, j;
    for (j = 0; j <= b.length; j++) prev[j] = j;
    for (i = 1; i <= a.length; i++) {
      cur = [i]; var best = i;
      for (j = 1; j <= b.length; j++) {
        cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
        if (cur[j] < best) best = cur[j];
      }
      if (best > max) return false;
      prev = cur;
    }
    return prev[b.length] <= max;
  }

  /* ---------- the index ---------- */
  var PAGES = null, LOADING = false, WAIT = [];
  function prep(p) {
    var lab = (CAT[p.c] || CAT.page)[0];
    p.T = toks(p.t, true); p.S = toks((p.x || '') + ' ' + (p.s || '') + ' ' + lab + ' ' + p.u.replace(/\?.*$/, '').replace(/[-_.\/]+/g, ' '));
    p.TJ = ' ' + p.T.join(' ') + ' ';
    p.hi = /[\u0900-\u097f]/.test(p.t) || /-hi\.html$|\/hi\//.test(p.u);
    return p;
  }
  function homeEntries() {
    return [
      { u: '#mock', t: 'All mock tests', x: 'Every exam, free mocks first', c: 'home', r: 3, s: 'mock all exams full length sectional' },
      { u: '#pyq', t: 'Previous year papers (PYQ Bank)', x: 'Every exam, every shift', c: 'home', r: 3, s: 'pyq papers bank all exams' },
      { u: '/plans-and-passes.html', t: 'Plans & passes', x: '₹49 pass · ₹79 combos · ₹99 Full Access', c: 'page', r: 2, s: 'price pricing pass buy full access combo upgrade payment' },
      { u: '/my-orders.html', t: 'My orders', x: 'Your payments and active passes', c: 'page', r: 1, s: 'order payment receipt pass unlock locked refund' },
      { u: '/dashboard.html', t: 'My Dashboard', x: 'Your scores, rank and analysis', c: 'page', r: 1, s: 'result score analysis rank report performance' },
      { u: '/contact.html', t: 'Contact TrickySSC', x: 'Email and WhatsApp help', c: 'page', r: 0, s: 'help support whatsapp email problem complaint' }
    ].map(prep);
  }
  function fallback() {                       // the index did not load: search the links on this page
    var out = [], seen = {}, all = document.querySelectorAll('section a[href], footer a[href], #tssPanel a[href]');
    for (var i = 0; i < all.length; i++) {
      var a = all[i], h = a.getAttribute('href') || '', t = (a.textContent || '').replace(/\bNEW\b/g, ' ').replace(/\s+/g, ' ').trim();
      if (!h || h === '#' || /^(javascript|mailto|tel):/i.test(h) || t.length < 3 || t.length > 90 || seen[h]) continue;
      seen[h] = 1; out.push(prep({ u: h, t: t, c: 'page' }));
    }
    return out;
  }
  function load(cb) {
    if (PAGES) { cb && cb(); return; }
    cb && WAIT.push(cb);
    if (LOADING) return; LOADING = true;
    var done = function (list) {
      PAGES = homeEntries().concat(list);
      var w = WAIT; WAIT = []; w.forEach(function (f) { f(); });
    };
    try {
      fetch('/search-index.json?d=' + new Date().toISOString().slice(0, 10)).then(function (r) { return r.ok ? r.json() : null; })
        .then(function (j) { done(j && j.pages ? j.pages.map(prep) : fallback()); })
        .catch(function () { done(fallback()); });
    } catch (e) { done(fallback()); }
  }

  /* ---------- scoring ---------- */
  function search(q, limit) {
    var qs = toks(q), raw = toks(q, true);
    if (!qs.length) qs = raw;
    if (!qs.length) return [];
    var qj = ' ' + raw.join(' ') + ' ';
    var want = {};
    ['mock', 'pyq', 'ca', 'notes', 'chapter', 'top'].forEach(function (k) { if (qs.indexOf(k) > -1) want[k] = 1; });
    if (qs.indexOf('exam') > -1 || qs.indexOf('syllabus') > -1 || qs.indexOf('vacancy') > -1 || qs.indexOf('salary') > -1 || qs.indexOf('date') > -1) want.exam = 1;
    var hasNum = /\d/.test(q), deva = /[\u0900-\u097f]/.test(q), res = [];
    for (var i = 0; i < PAGES.length; i++) {
      var p = PAGES[i], sc = 0, miss = 0, fz = 0;
      for (var k = 0; k < qs.length; k++) {
        var w = qs[k], best = 0, j, num = /^\d+$/.test(w);
        for (j = 0; j < p.T.length && best < 12; j++) {
          var t = p.T[j];
          if (t === w) best = 12;
          else if (!num && w.length >= 2 && t.indexOf(w) === 0) best = Math.max(best, 7);
          else if (!num && w.length >= 4 && t.length >= 4 && best < 6 && near(w, t)) { best = Math.max(best, 6); fz = 1; }
        }
        for (j = 0; j < p.S.length && best < 5; j++) {
          var s2 = p.S[j];
          if (s2 === w) best = 5;
          else if (!num && w.length >= 3 && s2.indexOf(w) === 0) best = Math.max(best, 3);
          else if (!num && w.length >= 5 && s2.length >= 5 && best < 2 && near(w, s2)) { best = 2; fz = 1; }
        }
        if (!best) miss++; sc += best;
      }
      if (miss && !(qs.length >= 3 && miss === 1)) continue;
      sc -= miss * 8;
      sc += (p.r || 0) * 1.5 - (p.c === 'ca' ? 0 : Math.min(p.T.length, 14) * 0.25);   // hubs up, long titles a little down
      if (deva) sc += p.hi ? 6 : 0; else if (p.hi && qs.indexOf('hindi') < 0) sc -= 3;
      if (raw.length > 1 && p.TJ.indexOf(qj) > -1) sc += 12;
      if (p.T[0] && p.T[0].indexOf(qs[0]) === 0) sc += 3;
      if (want[p.c]) sc += 8;
      else if (want.mock || want.pyq || want.ca || want.notes) sc -= 2;
      if (p.c === 'pyq' && p.r === -2 && !hasNum) sc -= 4;      // single papers only when a year/date is typed
      if (p.c === 'ca' && p.d) sc += (want.ca ? 6 : 0) + ((Date.parse(p.d) || 0) - 1.7e12) / 864e5 * 0.08;   // newer days first
      res.push([sc, p, fz]);
    }
    var exact = res.filter(function (x) { return !x[2]; });
    if (exact.length >= 3) res = exact;                    // spelling guesses only when exact words find too little
    res.sort(function (a, b) { return b[0] - a[0]; });
    return res.slice(0, limit || 10).map(function (x) { return x[1]; });
  }

  /* ---------- drawing ---------- */
  function esc(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }
  function mark(el, text, words) {
    var ws = words.filter(function (w) { return w.length > 1; }).map(esc);
    if (!ws.length) { el.textContent = text; return; }
    var re = new RegExp('(' + ws.join('|') + ')', 'ig'), last = 0, m;
    while ((m = re.exec(text))) {
      if (m.index > last) el.appendChild(document.createTextNode(text.slice(last, m.index)));
      var b = document.createElement('mark'); b.textContent = m[0]; el.appendChild(b);
      last = m.index + m[0].length; if (!m[0].length) re.lastIndex++;
    }
    if (last < text.length) el.appendChild(document.createTextNode(text.slice(last)));
  }
  function go(p, box) {
    box.hidden = true;
    if (p.u.charAt(0) === '#') {
      var id = p.u.slice(1);
      if (typeof window.showSection === 'function' && document.getElementById(id) && document.getElementById(id).tagName === 'SECTION') window.showSection(id);
      else location.hash = p.u;
      return true;
    }
    return false;
  }
  function track(q) {
    try { if (q && window.gtag) window.gtag('event', 'search', { search_term: q.slice(0, 80) }); } catch (e) {}
    try {
      var r = JSON.parse(localStorage.getItem('tsscSearchRecent') || '[]').filter(function (x) { return x.toLowerCase() !== q.toLowerCase(); });
      r.unshift(q); localStorage.setItem('tsscSearchRecent', JSON.stringify(r.slice(0, 5)));
    } catch (e) {}
  }
  function latestCA() {
    var best = null;
    (PAGES || []).forEach(function (p) { if (p.c === 'ca' && p.d && p.u.indexOf('/hi/') < 0 && (!best || p.d > best.d)) best = p; });
    return best;
  }
  function chips(box, input, title, list) {
    if (!list.length) return;
    var h = document.createElement('div'); h.className = 'tsx-rh'; h.textContent = title; box.appendChild(h);
    var row = document.createElement('div'); row.className = 'tsx-chips';
    list.forEach(function (c) {
      var a = document.createElement('a'); a.className = 'tsx-chip'; a.textContent = c[0]; a.href = c[1] || '#';
      a.addEventListener('click', function (e) {
        if (c[1]) { track(c[0]); return; }
        e.preventDefault(); input.value = c[0]; draw(input, box); input.focus();
      });
      row.appendChild(a);
    });
    box.appendChild(row);
  }
  function emptyState(input, box) {
    box.innerHTML = '';
    var recent = [];
    try { recent = JSON.parse(localStorage.getItem('tsscSearchRecent') || '[]'); } catch (e) {}
    chips(box, input, 'Recent', recent.slice(0, 4).map(function (r) { return [r]; }));
    var ca = latestCA();
    chips(box, input, 'Popular', [['SSC CGL mock test'], ['SSC CHSL PYQ'], ['Geometry'], ['RRB NTPC'], ['Top Questions', '/top-questions.html'],
      ca ? ["Today's current affairs", ca.u] : ['Current affairs'], ['Study notes'], ['UP Police']]);
    box.hidden = false;
  }
  function draw(input, box, more) {
    var q = input.value.replace(/\s+/g, ' ').trim();
    if (!q) { emptyState(input, box); return; }
    if (!PAGES) { box.innerHTML = '<div class="none">Searching…</div>'; box.hidden = false; load(function () { draw(input, box, more); }); return; }
    var list = search(q, more ? 30 : 8), words = q.split(' ');
    toks(q).forEach(function (w) { if (words.indexOf(w) < 0) words.push(w); });
    box.innerHTML = '';
    if (!list.length) {
      var n = document.createElement('div'); n.className = 'none';
      n.textContent = 'Nothing found for “' + q + '”. Try a shorter word, or one of these:'; box.appendChild(n);
      chips(box, input, 'Popular', [['SSC CGL mock test'], ['SSC CHSL PYQ'], ['Chapter tests'], ['Current affairs']]);
      box.hidden = false; return;
    }
    list.forEach(function (p, i) {
      var a = document.createElement('a'); a.href = p.u; if (!i) a.className = 'k';
      var c = CAT[p.c] || CAT.page, tag = document.createElement('span');
      tag.className = 'tsx-tag'; tag.textContent = c[0]; tag.style.color = c[1]; tag.style.background = c[2];
      var b = document.createElement('b'); mark(b, p.t, words);
      var sm = document.createElement('small'); sm.textContent = p.x || '';
      a.appendChild(tag); a.appendChild(b); if (p.x) a.appendChild(sm);
      a.addEventListener('click', function (e) { track(q); if (go(p, box)) e.preventDefault(); });
      box.appendChild(a);
    });
    if (!more && list.length === 8) {
      var m = document.createElement('button'); m.type = 'button'; m.className = 'tsx-more'; m.textContent = 'Show more results';
      m.addEventListener('click', function (e) { e.stopPropagation(); draw(input, box, true); input.focus(); });
      box.appendChild(m);
    }
    box.hidden = false;
  }

  /* ---------- wiring ---------- */
  Array.prototype.forEach.call(INPUTS, function (input) {
    var box = input.parentNode.querySelector('.tsx-res'), timer = null;
    if (!box) return;
    input.addEventListener('focus', function () { load(); draw(input, box); });
    input.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(function () { draw(input, box); }, 90); });
    input.addEventListener('keydown', function (e) {
      var items = box.querySelectorAll('a[href]:not(.tsx-chip)'), cur = box.querySelector('a.k'), i = Array.prototype.indexOf.call(items, cur);
      if (e.key === 'Escape') { box.hidden = true; input.blur(); }
      else if ((e.key === 'ArrowDown' || e.key === 'ArrowUp') && items.length) {
        e.preventDefault(); if (cur) cur.className = '';
        i = e.key === 'ArrowDown' ? Math.min(items.length - 1, i + 1) : Math.max(0, i - 1);
        items[i].className = 'k'; items[i].scrollIntoView({ block: 'nearest' });
      } else if (e.key === 'Enter') {
        e.preventDefault();
        if (!PAGES) { load(function () { draw(input, box); var f = box.querySelector('a.k'); if (f) f.click(); }); return; }
        draw(input, box); var first = box.querySelector('a.k') || cur;
        if (first) { first.click(); if (first.getAttribute('href').charAt(0) !== '#') location.href = first.href; }
      }
    });
  });
  document.addEventListener('click', function (e) {
    var bs = document.querySelectorAll('.tsx-res');
    for (var i = 0; i < bs.length; i++) if (!bs[i].parentNode.contains(e.target)) bs[i].hidden = true;
  });
  document.addEventListener('keydown', function (e) {           // "/" jumps to the search box (computers)
    if (e.key !== '/' || e.ctrlKey || e.metaKey || e.altKey) return;
    var t = e.target, tag = t && t.tagName;
    if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || (t && t.isContentEditable)) return;
    var box = Array.prototype.filter.call(INPUTS, function (x) { return x.offsetParent !== null; })[0];
    if (box) { e.preventDefault(); box.focus(); }
  });
  /* warm the index when the visitor shows interest */
  Array.prototype.forEach.call(INPUTS, function (input) {
    input.addEventListener('pointerenter', function () { load(); }, { once: true });
  });
})();
