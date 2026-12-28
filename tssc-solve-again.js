/* TSSC-SOLVEAGAIN-V2 (2026-12-22) — "Read solutions | Solve again" on the solutions screen.

   A student asked for it (TestWill has something like it): reading a solution straight away does not make you
   think, so "Solve again" shows the same question clean, as in the test, and opens the answer and the solution
   only after the student has tried it (or taps View solution).

   · Read solutions is always the default and is exactly the screen it was before. The choice is not remembered.
   · Solve again starts with the wrong and skipped questions of this attempt; "All" takes the whole paper.
   · Every time Solve again is opened all questions are clean (V2, 2026-12-28, a student's report: it worked only
     once, because the answers of the last round came back). "Try this question again" cleans one question.
   · Nothing is written to Firebase: marks, rank, analysis and My Revision do not change. The progress is kept in
     this browser only (localStorage tsscSolveAgain, last 12 attempts). A half-done round comes back only when the
     student taps "Continue your last round", which goes away with the first answer of the new round.

   Loaded on mock-test, mock-test-tier2, pyq-chapter-test and chapterwise-test. The engines are not edited: this
   works on the cards they draw (.review-item) and reads the right answer (.rv-opt.c) and the first answer
   (.rv-opt.w) from them. While it is on, .rv-wrap carries data-tsa and data-rvpm="solve", which also keeps the
   one-by-one pager (TSSC-RVPAGER) out of the way. Fail-open: any error leaves the solutions as they were. */
(function () {
  'use strict';
  if (window.__tsscSolveAgain) return; window.__tsscSolveAgain = 1;

  var W = '.rv-wrap[data-tsa]', I = W + ' .rv-items>.review-item';
  var css =
    '.tsa-sw{display:flex;gap:4px;padding:4px;margin:0 0 12px;background:#E9EEF5;border-radius:12px;}' +
    '.tsa-sw button{flex:1;min-height:42px;padding:8px;border:0;border-radius:9px;background:transparent;font-family:inherit;font-size:14.5px;font-weight:800;color:#475569;cursor:pointer;}' +
    '.tsa-sw button.tsa-sel{background:#FF6B00;color:#fff;}' +
    '.rv-wrap:not([data-tsa]) .tsa-top,.rv-wrap:not([data-tsa]) .tsa-nav,.rv-wrap:not([data-tsa]) .tsa-sum,.rv-wrap:not([data-tsa]) .tsa-h,.rv-wrap:not([data-tsa]) .tsa-act,.rv-wrap:not([data-tsa]) .tsa-none{display:none!important;}' +
    /* what the read screen shows and a clean question must not */
    W + ' .rvp-mode,' + W + ' .rv-secsum,' + W + ' .rv-palette,' + W + ' .rvp-nav,' + W + ' .rvp-empty,' + W + ' .rvp-qhead,' + W + ' .rvp-cmp,' + W + ' .rv-head,' + W + ' .verdict{display:none!important;}' +
    I + '{display:none;}' + I + '.tsa-on{display:block;border-left-color:#CBD5E1;margin-bottom:0;}' +
    I + '.tsa-on.tsa-ok{border-left-color:#22C55E;}' + I + '.tsa-on.tsa-no{border-left-color:#EF4444;}' +
    I + ':not(.tsa-done)>.tsa-act~*{display:none!important;}' +
    /* options: plain until checked */
    W + ' .rv-opts{grid-template-columns:1fr;}' + W + ' .rv-opts.tsa-img{grid-template-columns:1fr 1fr;}' +
    W + ' .rv-opt .rv-mk{display:none;}' +
    W + ' .rv-opt.c,' + W + ' .rv-opt.w,' + W + ' .rv-opt{background:#F9FAFB;border-color:#E5E9F0;color:#1F2937;font-weight:600;}' +
    W + ' .rv-opt.c .rv-key,' + W + ' .rv-opt.w .rv-key,' + W + ' .rv-opt .rv-key{background:#fff;border-color:#E2E8F0;color:#475569;}' +
    I + ':not(.tsa-done) .rv-opt{cursor:pointer;-webkit-tap-highlight-color:transparent;}' +
    '@media(hover:hover){' + I + ':not(.tsa-done) .rv-opt:not(.tsa-pick):hover{border-color:#94A3B8;}}' +
    I + ' .rv-opt.tsa-pick{background:#EFF6FF;border-color:#2563EB;}' + I + ' .rv-opt.tsa-pick .rv-key{background:#2563EB;border-color:#2563EB;color:#fff;}' +
    I + '.tsa-done .rv-opt.tsa-good{background:#F0FDF4;border-color:#22C55E;color:#15803D;}' + I + '.tsa-done .rv-opt.tsa-good .rv-key{background:#22C55E;border-color:#22C55E;color:#fff;}' +
    I + '.tsa-done .rv-opt.tsa-bad{background:#FEF2F2;border-color:#EF4444;color:#DC2626;}' + I + '.tsa-done .rv-opt.tsa-bad .rv-key{background:#EF4444;border-color:#EF4444;color:#fff;}' +
    I + '.tsa-done .rv-opt.tsa-old{border-style:dashed;border-color:#F87171;}' +
    W + ' .rv-opt[data-tsa-tag]{flex-wrap:wrap;}' +
    W + ' .rv-opt[data-tsa-tag]::after{content:attr(data-tsa-tag);margin-left:auto;align-self:center;font-size:12px;font-weight:800;white-space:nowrap;}' +
    W + ' .rv-opt>span:nth-child(2){min-width:0;max-width:calc(100% - 34px);}' +
    I + '.tsa-done .rv-opt.tsa-old:not(.tsa-bad):not(.tsa-good)::after{color:#DC2626;}' +
    '.rv-wrap:not([data-tsa]) .rv-opt::after{content:none;}' +
    /* card header, buttons, verdict */
    '.tsa-h{display:flex;align-items:center;gap:8px;margin:0 0 10px;min-height:26px;}' +
    '.tsa-clock{padding:4px 11px;border-radius:999px;background:#F1F5F9;color:#0F172A;font-size:13px;font-weight:800;font-variant-numeric:tabular-nums;}' +
    '.tsa-tag{padding:4px 11px;border-radius:999px;font-size:12px;font-weight:800;}' +
    '.tsa-tag.ok{background:#DCFCE7;color:#15803D;}.tsa-tag.no{background:#FEE2E2;color:#DC2626;}.tsa-tag.seen{background:#F1F5F9;color:#475569;}' +
    '.tsa-btn{display:block;width:100%;min-height:46px;margin:12px 0 0;padding:11px 14px;border-radius:12px;border:1.5px solid #FF6B00;background:#FF6B00;color:#fff;font-family:inherit;font-size:15px;font-weight:800;text-align:center;text-decoration:none;cursor:pointer;box-sizing:border-box;}' +
    '.tsa-btn.line{background:#fff;color:#FF6B00;}' +
    '.tsa-btn:disabled{background:#E2E8F0;border-color:#E2E8F0;color:#64748B;cursor:default;}' +
    '.tsa-link{display:block;margin:6px auto 0;padding:10px 12px;border:0;background:none;color:#2563EB;font-family:inherit;font-size:14px;font-weight:700;cursor:pointer;}' +
    '.tsa-v{padding:11px 14px;margin:12px 0 0;border-radius:12px;border:1px solid #E2E8F0;background:#F8FAFC;color:#334155;font-size:14px;font-weight:700;line-height:1.5;}' +
    '.tsa-v small{display:block;font-size:12.5px;font-weight:600;color:#475569;}' +
    '.tsa-v.ok{background:#F0FDF4;border-color:#BBF7D0;color:#15803D;}.tsa-v.no{background:#FEF2F2;border-color:#FECACA;color:#DC2626;}' +
    /* above and below the question */
    '.tsa-top{margin:0 0 12px;}' +
    '.tsa-ch{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 10px;}' +
    '.tsa-ch button{min-height:36px;padding:6px 14px;border-radius:999px;border:1.5px solid #E2E8F0;background:#fff;color:#334155;font-family:inherit;font-size:13px;font-weight:800;cursor:pointer;}' +
    '.tsa-ch button.tsa-sel{border-color:#FF6B00;color:#C2410C;background:#FFF7F0;}.tsa-ch button:disabled{opacity:.5;cursor:default;}' +
    '.tsa-pr{display:flex;justify-content:space-between;gap:10px;margin:0 0 6px;font-size:13px;font-weight:700;color:#475569;}.tsa-pr b{color:#15803D;font-weight:800;white-space:nowrap;}' +
    '.tsa-bar{height:7px;border-radius:99px;background:#DDE4ED;overflow:hidden;}.tsa-bar i{display:block;height:100%;border-radius:99px;background:#22C55E;transition:width .25s ease;}' +
    '.tsa-nav{position:sticky;bottom:0;z-index:25;display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:12px;padding:10px 2px calc(10px + env(safe-area-inset-bottom,0px));background:#F0F4F8;border-top:1px solid #E2E8F0;}' +
    '.tsa-nav button{min-width:96px;min-height:44px;padding:9px 14px;border-radius:12px;border:1.5px solid #FF6B00;background:#fff;color:#FF6B00;font-family:inherit;font-size:14px;font-weight:800;cursor:pointer;}' +
    '.tsa-nav button.pri{background:#FF6B00;color:#fff;}.tsa-nav button.x{visibility:hidden;}' +
    '.tsa-nav button.mid{flex:1;min-width:0;border-color:#E2E8F0;color:#475569;font-size:12px;line-height:1.3;}.tsa-nav button.mid b{display:block;font-size:15px;color:#1E293B;}' +
    '.tsa-none{padding:22px 14px;border:1px dashed #CBD5E1;border-radius:14px;background:#fff;color:#475569;font-size:14px;font-weight:600;text-align:center;}.tsa-none[hidden]{display:none!important;}' +
    /* summary */
    '.tsa-sum{display:none;}.rv-wrap[data-tsa="sum"] .tsa-sum{display:block;}' +
    '.rv-wrap[data-tsa="sum"] .rv-panel,.rv-wrap[data-tsa="sum"] .rv-tabs,.rv-wrap[data-tsa="sum"] .tsa-top,.rv-wrap[data-tsa="sum"] .tsa-nav,.rv-wrap[data-tsa="sum"] .tsa-none{display:none!important;}' +
    '.tsa-card{padding:16px 18px;margin:0 0 12px;border:1px solid #EDF1F6;border-radius:16px;background:#fff;box-shadow:0 3px 14px rgba(15,23,42,.05);}' +
    '.tsa-nums{margin-top:12px;}.tsa-big{text-align:center;padding:6px 0 14px;}.tsa-big b{display:block;font-family:Rajdhani,sans-serif;font-size:56px;font-weight:700;line-height:1.05;color:#16A34A;}.tsa-big span{font-size:14.5px;font-weight:700;color:#334155;}' +
    '.tsa-row{display:flex;align-items:center;gap:10px;padding:11px 2px;border-top:1px solid #EDF1F6;font-size:14px;font-weight:600;color:#334155;}.tsa-row b{margin-left:auto;font-size:17px;}' +
    '.tsa-row i{width:12px;height:12px;border-radius:4px;border:1.5px solid #94A3B8;box-sizing:border-box;}' +
    '.tsa-card h4{margin:14px 0 8px;font-size:14px;color:#0F172A;}.tsa-card h4:first-child{margin-top:0;}' +
    '.tsa-grid{display:flex;flex-wrap:wrap;gap:8px;}.tsa-grid button{width:42px;height:42px;padding:0;border-radius:9px;border:1.5px solid #CBD5E1;background:#fff;color:#334155;font-family:inherit;font-size:13.5px;font-weight:800;cursor:pointer;}' +
    '.tsa-grid .ok,.tsa-row i.ok{background:#15803D;border-color:#15803D;color:#fff;}.tsa-grid .no,.tsa-row i.no{background:#DC2626;border-color:#DC2626;color:#fff;}.tsa-grid .seen,.tsa-row i.seen{background:#64748B;border-color:#64748B;color:#fff;}' +
    '.tsa-note{margin:12px 0 4px;font-size:12.5px;font-weight:600;color:#64748B;text-align:center;}' +
    /* dark mode (tssc-dark.js swaps the rest by itself): a red that reads on the dark cards */
    'html.tssc-dark .tsa-v.no,html.tssc-dark .tsa-tag.no,html.tssc-dark ' + I + '.tsa-done .rv-opt.tsa-bad,html.tssc-dark ' + I + '.tsa-done .rv-opt.tsa-old:not(.tsa-bad):not(.tsa-good)::after{color:#F87171;}' +
    '@media(max-width:560px){.tsa-nav button{min-width:0;padding:9px 12px;font-size:13.5px;}}';

  function A(x) { return Array.prototype.slice.call(x); }
  function wrap() { return document.querySelector('#review .rv-wrap'); }
  function items() { return A(document.querySelectorAll('#review .rv-items>.review-item')); }
  function el(tag, cls, html) { var e = document.createElement(tag); e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function fmt(s) { return s < 60 ? s + ' s' : Math.floor(s / 60) + ' m ' + (s % 60) + ' s'; }
  function clock(s) { return '⏱ ' + Math.floor(s / 60) + ':' + ('0' + s % 60).slice(-2); }
  function keyOf(o) { var k = o && o.querySelector('.rv-key'); return k ? k.textContent.trim() : ''; }

  /* S: the solve-again round of the solutions on screen.
     q[n] = { it, n, right, old, st, sec } from the drawn card;  r[n] = { p: picked, r: ok | no | seen, s: seconds } */
  var S = null, STORE = 'tsscSolveAgain';

  function read(w) {
    var q = {}, order = [];
    items().forEach(function (it, pos) {
      var m = /^rvq(\d+)$/.exec(it.id || ''), n = m ? parseInt(m[1], 10) : pos, c = it.querySelector('.rv-opt.c');
      if (!c) return;                                   /* no answer key on the card: nothing to check against */
      var x = it.querySelector('.rv-opt.w'), p = it.closest('.rv-panel');
      var st = it.classList.contains('correct') ? 'correct' : it.classList.contains('wrong') ? 'wrong' : 'skip';
      q[n] = { it: it, n: n, right: keyOf(c), old: st === 'correct' ? keyOf(c) : keyOf(x), st: st, sec: p ? parseInt(p.getAttribute('data-sec'), 10) || 0 : 0 };
      order.push(n);
    });
    var todo = order.filter(function (n) { return q[n].st !== 'correct'; });
    return { w: w, q: q, order: order, todo: todo, set: todo.length ? 'todo' : 'all', cur: null, sum: false, on: false, r: {}, pick: {}, t: {}, id: '', last: null };
  }
  function list() { return S.set === 'all' ? S.order : S.todo; }

  /* ---- progress, this browser only ---- */
  function sign() {
    var h = 2166136261, s = S.order.map(function (n) { return n + S.q[n].old; }).join(',');
    for (var i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619) >>> 0;
    var k = (window.__tsscQs && window.__tsscQs.key) || location.pathname;
    return k + '|' + h.toString(36);
  }
  function store() { try { var o = JSON.parse(localStorage.getItem(STORE) || '{}'); return o && typeof o === 'object' ? o : {}; } catch (e) { return {}; } }
  /* a clean start, every time. S.last = the round left half-done, if there is one: { r, set, left, of } */
  function fresh() {
    if (!S.id) S.id = sign();
    S.r = {}; S.pick = {}; S.t = {}; S.cur = null; S.last = null; S.set = S.todo.length ? 'todo' : 'all';
    items().forEach(function (it) { it.classList.remove('tsa-done', 'tsa-ok', 'tsa-no'); });
    var o = store()[S.id], r = o && o.r, keep = {}; if (!r) return;
    Object.keys(r).forEach(function (n) { var x = r[n]; if (S.q[n] && x && /^(ok|no|seen)$/.test(x.r)) keep[n] = { p: String(x.p || ''), r: x.r, s: Number(x.s) || 0 }; });
    var set = o.set === 'all' || !S.todo.length ? 'all' : 'todo', L = set === 'all' ? S.order : S.todo;
    var left = L.filter(function (n) { return !keep[n]; }).length;
    if (left && left < L.length) S.last = { r: keep, set: set, left: left, of: L.length };
  }
  function save() {
    try {
      var o = store(); if (Object.keys(S.r).length) o[S.id] = { at: Date.now(), r: S.r, set: S.set }; else delete o[S.id];
      Object.keys(o).sort(function (a, b) { return (o[b].at || 0) - (o[a].at || 0); }).slice(12).forEach(function (k) { delete o[k]; });
      localStorage.setItem(STORE, JSON.stringify(o));
    } catch (e) {}
  }

  /* ---- drawing ---- */
  function secName(si) { var t = document.querySelectorAll('#rvTabs .rv-tab .rv-tab-name')[si]; return t ? t.textContent.trim() : ''; }
  function count(L) { var c = { ok: 0, no: 0, seen: 0, left: 0 }; L.forEach(function (n) { c[S.r[n] ? S.r[n].r : 'left']++; }); return c; }

  function dressItem(q) {
    var it = q.it, opts = it.querySelector('.rv-opts'); if (!opts) return;
    if (!it.querySelector('.tsa-h')) it.insertBefore(el('div', 'tsa-h'), it.firstChild);
    if (!it.querySelector('.tsa-act')) opts.parentNode.insertBefore(el('div', 'tsa-act'), opts.nextSibling);
    var os = A(opts.querySelectorAll('.rv-opt'));
    opts.classList.toggle('tsa-img', os.length > 0 && os.every(function (o) { var b = o.children[1]; return b && b.querySelector('img') && !b.textContent.replace(/[✓✕]/g, '').trim(); }));
  }
  function paintItem(q) {
    dressItem(q);
    var it = q.it, r = S.r[q.n], h = it.querySelector('.tsa-h'), act = it.querySelector('.tsa-act'), d = it.querySelector('.rv-head .rv-diff');
    if (!h || !act) return;
    it.classList.toggle('tsa-done', !!r); it.classList.toggle('tsa-ok', !!r && r.r === 'ok'); it.classList.toggle('tsa-no', !!r && r.r === 'no');
    var TAG = { ok: q.st === 'correct' ? '✓ Correct' : '✓ Fixed', no: '✕ Still wrong', seen: 'Solution viewed' };
    if (r && r.r === 'no' && q.st !== 'wrong') TAG.no = '✕ Wrong';
    h.innerHTML = (d ? d.outerHTML : '') + (r ? '<span class="tsa-tag ' + r.r + '">' + TAG[r.r] + '</span>' : '<span class="tsa-clock">' + clock(S.t[q.n] || 0) + '</span>');
    A(it.querySelectorAll('.rv-opts .rv-opt')).forEach(function (o) {
      var k = keyOf(o), tag = '';
      o.classList.toggle('tsa-pick', !r && S.pick[q.n] === k);
      o.classList.toggle('tsa-good', !!r && k === q.right);
      o.classList.toggle('tsa-bad', !!r && r.r === 'no' && k === r.p);
      o.classList.toggle('tsa-old', !!r && !!q.old && k === q.old && k !== q.right);
      if (r) {
        if (k === q.right) tag = r.r === 'ok' ? '✓ You, now' : '✓ Correct';
        else if (r.r === 'no' && k === r.p) tag = k === q.old ? '✕ You, both times' : '✕ You, now';
        else if (k === q.old) tag = 'Your first answer';
        o.removeAttribute('role'); o.removeAttribute('tabindex'); o.removeAttribute('aria-pressed');
      } else { o.setAttribute('role', 'button'); o.setAttribute('tabindex', '0'); o.setAttribute('aria-pressed', S.pick[q.n] === k ? 'true' : 'false'); }
      if (tag) o.setAttribute('data-tsa-tag', tag); else o.removeAttribute('data-tsa-tag');
    });
    if (!r) {
      act.innerHTML = '<button type="button" class="tsa-btn" data-tsa-do="check"' + (S.pick[q.n] ? '' : ' disabled') + '>Check answer</button>' +
        '<button type="button" class="tsa-link" data-tsa-do="view">Can’t solve it? View solution</button>';
      return;
    }
    var t0 = parseInt(it.getAttribute('data-t'), 10) || 0, sub = [];
    if (r.r !== 'seen' && r.s) sub.push('Now ' + fmt(r.s));
    if (q.st === 'skip') sub.push('You had skipped it in the test'); else if (t0) sub.push('In the test ' + fmt(t0));
    var msg = r.r === 'ok' ? (q.st === 'correct' ? 'Correct again!' : 'Correct this time!')
      : r.r === 'no' ? 'Not yet. The correct answer is ' + q.right + '. Go through the solution below.'
      : 'The correct answer is ' + q.right + '.';
    act.innerHTML = '<div class="tsa-v ' + r.r + '" role="status">' + msg + (sub.length ? '<small>' + sub.join(' · ') + '</small>' : '') + '</div>' +
      '<button type="button" class="tsa-link" data-tsa-do="retry">↻ Try this question again</button>';
  }

  function paintTop() {
    var L = list(), c = count(L), k = L.indexOf(S.cur), top = S.w.querySelector('.tsa-top'), nav = S.w.querySelector('.tsa-nav'), sec = secName(S.sec);
    top.innerHTML = '<div class="tsa-ch"><button type="button" data-tsa-set="todo" class="' + (S.set === 'todo' ? 'tsa-sel' : '') + '"' + (S.todo.length ? '' : ' disabled') + '>Wrong + Skipped ' + S.todo.length + '</button>' +
      '<button type="button" data-tsa-set="all" class="' + (S.set === 'all' ? 'tsa-sel' : '') + '">All ' + S.order.length + '</button></div>' +
      '<div class="tsa-pr"><span>' + (k < 0 ? '' : 'Question ' + (k + 1) + ' of ' + L.length + (sec ? ' · ' + sec : '')) + '</span><b>✓ ' + c.ok + (S.set === 'all' ? ' correct' : ' fixed') + '</b></div>' +
      '<div class="tsa-bar"><i style="width:' + (L.length ? (L.length - c.left) * 100 / L.length : 0) + '%"></i></div>' +
      (S.last ? '<button type="button" class="tsa-link tsa-last" data-tsa-do="last">Continue your last round (' + (S.last.of - S.last.left) + ' of ' + S.last.of + ' done)</button>' : '');
    nav.innerHTML = '<button type="button" data-tsa-do="prev" class="' + (k > 0 ? '' : 'x') + '">‹ Prev</button>' +
      '<button type="button" data-tsa-do="sum" class="mid" aria-label="Progress of all questions"><b>' + (k < 0 ? '–' : k + 1) + ' / ' + L.length + '</b>See progress</button>' +
      '<button type="button" data-tsa-do="next" class="pri">' + (k >= 0 && k === L.length - 1 ? 'Finish' : 'Next ›') + '</button>';
  }

  function paintSum() {
    var L = list(), c = count(L), all = S.set === 'all', by = {}, h, back = window.__tsscAfter;
    function row(cls, name, v) { return '<div class="tsa-row"><i class="' + cls + '"></i>' + name + '<b>' + v + '</b></div>'; }
    h = '<div class="tsa-card"><div class="tsa-big"><b>' + c.ok + ' / ' + L.length + '</b><span>' + (all ? 'questions right this time' : 'questions fixed this time') + '</span></div>' +
      row('ok', all ? 'Correct now' : 'Fixed now', c.ok) + row('no', all ? 'Wrong' : 'Still wrong', c.no) + row('seen', 'Viewed solution', c.seen) + (c.left ? row('', 'Not tried yet', c.left) : '') + '</div>';
    if (c.left) h += '<button type="button" class="tsa-btn" data-tsa-do="resume">' + (c.left === L.length ? 'Start' : 'Continue: ' + c.left + ' left') + '</button>';
    else if (c.no + c.seen) h += '<button type="button" class="tsa-btn" data-tsa-do="again">Solve the remaining ' + (c.no + c.seen) + ' again</button>';
    else h += '<button type="button" class="tsa-btn" data-tsa-do="over">Start over</button>';
    L.forEach(function (n) { (by[S.q[n].sec] = by[S.q[n].sec] || []).push(n); });
    h += '<div class="tsa-card tsa-nums">' + Object.keys(by).map(function (s) {
      return '<h4>' + (secName(s) || 'Tap a number to open it') + '</h4><div class="tsa-grid">' + by[s].map(function (n) {
        var r = S.r[n] ? S.r[n].r : ''; return '<button type="button" data-tsa-q="' + n + '" class="' + r + '" aria-label="Question ' + (n + 1) + '">' + (n + 1) + '</button>'; }).join('') + '</div>';
    }).join('') + '</div>';
    h += '<button type="button" class="tsa-btn line" data-tsa-do="read">Read solutions</button>';
    if (typeof back === 'string' && /test-analysis\.html/.test(back)) h += '<a class="tsa-btn line" data-tsa-back="1">Back to analysis</a>';
    h += '<p class="tsa-note">Your test marks and rank do not change.</p>';
    var box = S.w.querySelector('.tsa-sum'); box.innerHTML = h;
    var a = box.querySelector('[data-tsa-back]'); if (a) a.href = back;
  }

  function toTop(force) {
    var bar = document.getElementById('rvTabs'), bh = bar ? bar.getBoundingClientRect().height : 0;
    var t = (S.sum || force) ? S.w : S.q[S.cur] && S.q[S.cur].it; if (!t) return;
    var y = t.getBoundingClientRect().top;
    if (force || S.sum || y < bh + 6 || y > window.innerHeight * 0.45) window.scrollTo({ top: Math.max(0, y + window.scrollY - (t === S.w ? 6 : bh + 10)), behavior: 'auto' });
  }
  function openSec(si) {
    var p = A(document.querySelectorAll('#review .rv-panel')).filter(function (x) { return String(x.getAttribute('data-sec')) === String(si); })[0];
    if (p && p.style.display === 'none' && typeof window.rvSwitch === 'function') { var y = window.scrollY; window.rvSwitch(si); window.scrollTo({ top: y, behavior: 'auto' }); }   /* also renders the section's formulas */
  }
  function show(n, force) {
    S.sum = false; S.w.setAttribute('data-tsa', 'q'); S.cur = n; S.sec = S.q[n].sec; openSec(S.sec);
    S.w.querySelector('.tsa-none').hidden = true;
    items().forEach(function (x) { x.classList.toggle('tsa-on', x === S.q[n].it); });
    paintItem(S.q[n]); paintTop(); toTop(force);
  }
  function showSum() { S.sum = true; S.w.setAttribute('data-tsa', 'sum'); paintSum(); toTop(true); }
  function firstLeft(L) { var f = L.filter(function (n) { return !S.r[n]; }); return f.length ? f[0] : null; }
  function openSection(si) {
    var L = list().filter(function (n) { return S.q[n].sec === si; }), f = firstLeft(L);
    if (L.length) { show(f == null ? L[0] : f); return; }
    S.cur = null; S.sec = si; openSec(si); items().forEach(function (x) { x.classList.remove('tsa-on'); });
    var e = S.w.querySelector('.tsa-none'); e.textContent = 'No wrong or skipped questions in this section.'; e.hidden = false; paintTop();
  }
  function step(d) {
    var L = list(), k = L.indexOf(S.cur);
    if (k < 0) { var nx = L.filter(function (n) { return d > 0 ? S.q[n].sec > S.sec : S.q[n].sec < S.sec; }); if (nx.length) show(d > 0 ? nx[0] : nx[nx.length - 1]); else showSum(); return; }
    if (k + d >= L.length) showSum(); else if (k + d >= 0) show(L[k + d]);
  }

  /* ---- on / off ---- */
  function paintSwitch() { A(S.w.querySelectorAll('.tsa-sw button')).forEach(function (b) { var on = (b.getAttribute('data-tsa-mode') === 'solve') === S.on; b.classList.toggle('tsa-sel', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); }); }
  function enter() {
    if (S.on) return;
    var w = S.w, tabs = w.querySelector('.rv-tabs'), first = w.querySelector('.rv-panel');
    if (!w.querySelector('.tsa-top')) {
      w.insertBefore(el('div', 'tsa-top'), tabs ? tabs.nextSibling : first);
      var ref = w.querySelector('.rvp-ov');
      [['div', 'tsa-none'], ['div', 'tsa-nav'], ['div', 'tsa-sum']].forEach(function (x) { w.insertBefore(el(x[0], x[1]), ref); });
    }
    w.setAttribute('data-tsa-prev', w.getAttribute('data-rvpm') || 'scroll');
    w.setAttribute('data-rvpm', 'solve'); w.setAttribute('data-tsa', 'q'); w.classList.remove('rvp-open');
    S.on = true; fresh();
    paintSwitch();
    var f = firstLeft(list()); if (f != null) show(f, true); else showSum();
  }
  function leave() {
    var w = S.w, at = S.cur != null && S.q[S.cur] && S.q[S.cur].it, sum = S.sum;
    clean(w); S.on = false; S.sum = false; paintSwitch();
    if (at && !sum && w.getAttribute('data-rvpm') === 'scroll') { var bar = document.getElementById('rvTabs'); window.scrollTo({ top: Math.max(0, at.getBoundingClientRect().top + window.scrollY - (bar ? bar.offsetHeight : 0) - 12), behavior: 'auto' }); }
    else toTop(true);
  }
  function clean(w) {
    w.setAttribute('data-rvpm', w.getAttribute('data-tsa-prev') || 'scroll'); w.removeAttribute('data-tsa'); w.removeAttribute('data-tsa-prev');
    A(w.querySelectorAll('.rv-opt')).forEach(function (o) { o.removeAttribute('role'); o.removeAttribute('tabindex'); o.removeAttribute('aria-pressed'); });
  }

  function finish(kind) {
    var n = S.cur, q = S.q[n]; if (!q || S.r[n]) return;
    if (kind === 'check') { var p = S.pick[n]; if (!p) return; S.r[n] = { p: p, r: p === q.right ? 'ok' : 'no', s: S.t[n] || 0 }; }
    else S.r[n] = { p: '', r: 'seen', s: S.t[n] || 0 };
    S.last = null; save(); paintItem(q); paintTop();
  }
  function forget(L) { L.forEach(function (n) { delete S.r[n]; delete S.pick[n]; delete S.t[n]; }); save(); var f = firstLeft(list()); if (f != null) show(f, true); }

  function pickOpt(o) {
    var n = S.cur, k = keyOf(o); if (n == null || S.r[n] || !k || !S.q[n].it.contains(o)) return;
    S.pick[n] = S.pick[n] === k ? '' : k; paintItem(S.q[n]);
  }

  document.addEventListener('click', function (e) {
    var t = e.target; if (!S || !t || !t.closest || !S.w.contains(t)) return;
    var b = t.closest('[data-tsa-mode]');
    if (b) { e.preventDefault(); if (b.getAttribute('data-tsa-mode') === 'solve') enter(); else if (S.on) leave(); return; }
    if (!S.on) return;
    if ((b = t.closest('.rv-tab'))) { e.preventDefault(); e.stopImmediatePropagation(); openSection(A(document.querySelectorAll('#rvTabs .rv-tab')).indexOf(b)); return; }
    if ((b = t.closest('[data-tsa-set]'))) { S.set = b.getAttribute('data-tsa-set'); var f = firstLeft(list()); show(f == null ? list()[0] : f); return; }
    if ((b = t.closest('[data-tsa-q]'))) { show(parseInt(b.getAttribute('data-tsa-q'), 10), true); return; }
    if ((b = t.closest('[data-tsa-do]'))) {
      var d = b.getAttribute('data-tsa-do'), L = list();
      if (d === 'check' || d === 'view') finish(d);
      else if (d === 'prev') step(-1);
      else if (d === 'next') step(1);
      else if (d === 'sum') showSum();
      else if (d === 'read') leave();
      else if (d === 'resume') { var g = firstLeft(L); if (g != null) show(g, true); }
      else if (d === 'again') forget(L.filter(function (n) { return S.r[n] && S.r[n].r !== 'ok'; }));
      else if (d === 'retry') { var m = S.cur; delete S.r[m]; delete S.pick[m]; delete S.t[m]; save(); show(m); }
      else if (d === 'last') { if (S.last) { S.r = S.last.r; S.set = S.last.set; S.last = null; S.pick = {}; S.t = {}; show(firstLeft(list()), true); } }
      else if (d === 'over') forget(L.slice());
      return;
    }
    if ((b = t.closest('.rv-opt'))) pickOpt(b);
  }, true);
  document.addEventListener('keydown', function (e) {
    if (!S || !S.on || S.sum || !S.w.isConnected || e.ctrlKey || e.metaKey || e.altKey) return;
    var t = e.target; if (t && (/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName) || t.isContentEditable)) return;
    if (e.key === 'ArrowRight') { e.preventDefault(); step(1); }
    else if (e.key === 'ArrowLeft') { e.preventDefault(); step(-1); }
    else if ((e.key === 'Enter' || e.key === ' ') && t && t.classList && t.classList.contains('rv-opt') && S.w.contains(t)) { e.preventDefault(); pickOpt(t); }
  });
  setInterval(function () {
    if (!S || !S.on || S.sum || S.cur == null || S.r[S.cur] || document.hidden || !S.w.isConnected) return;
    S.t[S.cur] = (S.t[S.cur] || 0) + 1;
    var c = S.q[S.cur].it.querySelector('.tsa-clock'); if (c) c.textContent = clock(S.t[S.cur]);
  }, 1000);

  /* ---- the switch goes on top of every solutions screen that is drawn ---- */
  function run() {
    var w = wrap(); if (!w) { S = null; return; }
    if (!S || S.w !== w) {
      if (w.hasAttribute('data-tsa')) clean(w);
      S = read(w); if (!S.order.length) { S = null; return; }
      if (!document.getElementById('tsa-css')) { var s = el('style', ''); s.id = 'tsa-css'; s.textContent = css; document.head.appendChild(s); }
    }
    var sw = w.querySelector('.tsa-sw');
    if (!sw) sw = el('div', 'tsa-sw', '<button type="button" data-tsa-mode="read">Read solutions</button><button type="button" data-tsa-mode="solve">Solve again</button>');
    sw.setAttribute('role', 'group'); sw.setAttribute('aria-label', 'Read the solutions or solve the questions again');
    if (w.firstChild !== sw) w.insertBefore(sw, w.firstChild);
    paintSwitch();
  }
  var tm = 0;
  function later() { clearTimeout(tm); tm = setTimeout(function () { try { run(); } catch (e) {} }, 40); }
  function start() {
    later();
    try { new MutationObserver(function (ms) { for (var i = 0; i < ms.length; i++) { var n = ms[i].target; if (n && (n.id === 'review' || n.id === 'resultScreen')) { later(); return; } } }).observe(document.body, { childList: true, subtree: true }); } catch (e) {}
  }
  if (document.body) start(); else document.addEventListener('DOMContentLoaded', start);
})();
