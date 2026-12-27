/* ============================================================================
   tssc-practice.js — "without timer" on subject-wise previous-year shifts     TSSC-SUBJPRAC-V1 (2026-12-27)
   ----------------------------------------------------------------------------
   A student asked for the chapter tests' "without timer" option on the PYQ shifts too. Used by every
   test-*-subject.html page. Only previous-year papers offer it: mocks and full papers stay timed.

   - The student picks "with timer" or "without timer" in the start popup or on the instructions page.
   - Without timer: no clock, no auto-submit, and "View Solution" under every question. View Solution shows
     right / wrong with the solution and locks that answer (same behaviour as TSSC-PRACTICE-V1).
   - The score is saved like any attempt (untimed:true), but it never goes to the leaderboard or qstats.
   - A timed attempt AFTER practising the same paper is saved but not ranked, because the answers were seen.

   The page's own module does the test work; it sets window.__tsscPracOk, window.__tsscItem (solution HTML)
   and window.__tsscMath, and asks window.tsscPrac.on. If this file fails to load, every test runs timed as before.
   ========================================================================== */
(function () {
  'use strict';
  if (window.tsscPrac) return;
  var P = window.tsscPrac = { on: false, seen: {}, key: '' };
  var LS = 'tssc_prac_seen', drawn = '';
  function $(id) { return document.getElementById(id); }
  function B() { return window.__tsscEdq || null; }

  /* papers whose solutions were opened in practice on this device (language-free paper key) */
  function seenMap() { try { return JSON.parse(localStorage.getItem(LS) || '{}') || {}; } catch (e) { return {}; } }
  P.markSeen = function () { if (!P.key) return; try { var m = seenMap(); if (!m[P.key]) { m[P.key] = 1; localStorage.setItem(LS, JSON.stringify(m)); } } catch (e) {} };
  P.wasSeen = function (key) { return !!seenMap()[key]; };

  var css = ''
    + '#pracPick{margin:18px 0 6px;padding:14px;border:1.5px solid #A7F3D0;border-radius:14px;background:#F0FDF4;}'
    + '#pracPick .t{font-weight:800;font-size:15px;color:#0F172A;margin-bottom:10px;}'
    + '#pracPick .seg{display:flex;gap:8px;flex-wrap:wrap;}'
    + '#pracPick button{flex:1 1 140px;font:inherit;font-weight:800;font-size:14.5px;min-height:46px;padding:10px 14px;border-radius:11px;border:1.5px solid #CBD5E1;background:#fff;color:#475569;cursor:pointer;}'
    + '#pracPick button.on{border-color:#FF6B00;background:#FFF3E9;color:#C2410C;}'
    + '#pracPick .n{font-size:12.5px;color:#475569;line-height:1.5;margin-top:9px;}'
    + '#pracChip{display:none;align-items:center;gap:10px;padding:6px 14px;border-radius:999px;background:#ECFDF5;border:1.5px solid #6EE7B7;color:#065F46;font-weight:700;font-size:13px;white-space:nowrap;}'
    + 'body.tssc-practice #pracChip{display:inline-flex;}'
    + 'body.tssc-practice .topbar .timer-wrap,body.tssc-practice #pauseBtn{display:none!important;}'
    + '#pracChip .pc-r{color:#15803D;}#pracChip .pc-w{color:#DC2626;}'
    + '#pracBar{display:none;margin-top:12px;}'
    + '#pracViewBtn{width:100%;min-height:48px;padding:13px 16px;border-radius:12px;border:1.5px solid #10B981;background:#ECFDF5;color:#047857;font-family:inherit;font-size:15px;font-weight:800;cursor:pointer;}'
    + '#pracViewBtn:hover{background:#D1FAE5;}'
    + '#pracHint{font-size:12px;color:#64748B;text-align:center;margin-top:6px;font-weight:500;}'
    + '#pracSol{margin-top:4px;}'
    + '#pracSol .review-item{border:0!important;box-shadow:none!important;padding:0!important;margin:0!important;background:transparent!important;}'
    + '#pracSol .review-item::before{display:none!important;}'
    + 'body.tssc-practice .option.pr-lock{cursor:default;}'
    + 'body.tssc-practice .option.pr-c{border-color:#22C55E;background:#F0FDF4;box-shadow:none;}'
    + 'body.tssc-practice .option.pr-c .opt-label{background:#22C55E;color:#fff;border-color:#22C55E;}'
    + 'body.tssc-practice .option.pr-w{border-color:#EF4444;background:#FEF2F2;box-shadow:none;}'
    + 'body.tssc-practice .option.pr-w .opt-label{background:#EF4444;color:#fff;border-color:#EF4444;}'
    + 'body.tssc-practice .topbar{border-bottom:3px solid #10B981;}'
    + 'body.tssc-practice .dot.answered{background:#fff;border-color:#22C55E;color:#15803D;}'
    + 'body.tssc-practice .dot.pr-right{background:#22C55E;border-color:#22C55E;color:#fff;}'
    + 'body.tssc-practice .dot.pr-wrong{background:#EF4444;border-color:#EF4444;color:#fff;}'
    + 'body.tssc-practice .dot.pr-skip{background:#E2E8F0;border-color:#94A3B8;color:#334155;}'
    + 'body.tssc-practice .dot.pr-right.current,body.tssc-practice .dot.pr-wrong.current,body.tssc-practice .dot.pr-skip.current{box-shadow:0 0 0 2px rgba(255,107,0,.55);}'
    + '@media(max-width:640px){#pracChip{font-size:11.5px;padding:5px 10px;gap:7px;}#pracChip .pc-t{display:none;}#pracBar,#pracSol{padding:0 12px;}}';

  function el(tag, id, html) { var e = document.createElement(tag); e.id = id; if (html != null) e.innerHTML = html; return e; }

  /* ───────── choosing ───────── */
  function paintPick() {
    var box = $('pracPick'); if (!box) return;
    Array.prototype.forEach.call(box.querySelectorAll('button'), function (b) {
      var me = (b.getAttribute('data-v') === 'free') === P.on; b.classList.toggle('on', me); b.setAttribute('aria-pressed', me ? 'true' : 'false');
    });
    box.querySelector('.n').textContent = P.on
      ? 'No clock and no auto-submit. View Solution shows the answer under each question. Your score is saved, but it is not counted in the rank.'
      : 'Same time limit as this section. Your score is counted in the rank.';
  }
  P.set = function (v) {
    P.on = !!v && !!window.__tsscPracOk;
    paintPick();
    try { if (window.__tsscEdqAfter) window.__tsscEdqAfter(); } catch (e) {}   /* practice always uses the Classic screen */
  };
  function buildPick() {
    if ($('pracPick')) return true;
    var foot = document.querySelector('#instrScreen .instr-footer'); if (!foot || !foot.parentNode) return false;
    var box = el('div', 'pracPick', '<div class="t">⏱ Timer</div><div class="seg"><button type="button" data-v="timed">⏱ With timer</button>'
      + '<button type="button" data-v="free">🧘 Without timer</button></div><div class="n"></div>');
    foot.parentNode.insertBefore(box, foot);
    box.addEventListener('click', function (e) { var b = e.target.closest && e.target.closest('button'); if (b) P.set(b.getAttribute('data-v') === 'free'); });
    paintPick(); return true;
  }

  /* ───────── test screen ───────── */
  function buildTest() {
    if ($('pracBar')) return;
    var opts = $('options'), mid = document.querySelector('#testScreen .topbar-center'); if (!opts || !mid) return;
    var bar = el('div', 'pracBar', '<button type="button" id="pracViewBtn">💡 View Solution</button>'
      + '<div id="pracHint">Check your answer and read the solution. After this the answer cannot be changed.</div>');
    var sol = el('div', 'pracSol');
    opts.parentNode.insertBefore(bar, opts.nextSibling); bar.parentNode.insertBefore(sol, bar.nextSibling);
    mid.appendChild(el('div', 'pracChip', '<span>🧘 <span class="pc-t">Without timer</span></span><span class="pc-r">✓ <b id="pracRight">0</b></span><span class="pc-w">✕ <b id="pracWrong">0</b></span>'));
    $('pracViewBtn').addEventListener('click', function () {
      var b = B(); if (!P.on || !b || !b.q.length) return;
      P.seen[b.i] = true; P.markSeen(); b.render();
      try { if (sol.firstElementChild) sol.firstElementChild.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); } catch (e) {}
    });
  }
  function stat(b, i) { var a = b.a[i]; return !a ? 'skip' : (a === b.q[i].correct ? 'right' : 'wrong'); }

  function paintQuestion(b) {
    var i = b.i, q = b.q[i], seen = !!P.seen[i], bar = $('pracBar'), box = $('pracSol');
    bar.style.display = seen ? 'none' : 'block';
    if (!seen) { box.innerHTML = ''; drawn = ''; return; }
    Array.prototype.forEach.call(document.querySelectorAll('#options .option'), function (o, k) {
      var L = ['A', 'B', 'C', 'D'][k]; o.classList.remove('selected'); o.classList.add('pr-lock');
      if (L === q.correct) o.classList.add('pr-c'); else if (L === b.a[i]) o.classList.add('pr-w');
    });
    var cb = $('clearBtn'); if (cb) cb.disabled = true;
    if (drawn === String(i)) return;
    drawn = String(i);
    var t = document.createElement('div'); t.innerHTML = window.__tsscItem(q, i).html;
    var w = document.createElement('div'); w.className = 'review-item'; w.setAttribute('data-qn', parseInt(q.qNum, 10) || (i + 1));   /* tssc-revision.js adds "Save for revision" */
    Array.prototype.forEach.call(t.querySelectorAll('.verdict,.sol-panel'), function (n) { w.appendChild(n); });
    if (!w.querySelector('.sol-panel')) { var d = document.createElement('div'); d.style.cssText = 'font-size:13px;color:#64748B;margin-top:10px;'; d.textContent = 'The correct answer is option ' + (q.correct || '') + '. A written solution is not available for this question.'; w.appendChild(d); }
    box.innerHTML = ''; box.appendChild(w);
    try { window.__tsscMath(box); } catch (e) {}
  }
  function paintPalette(b) {
    var c = { right: 0, wrong: 0, skip: 0 }, sel = 0, i;
    function dot(d, i) { if (!d || !P.seen[i]) return; d.classList.remove('answered', 'marked', 'ans', 'skipped'); d.classList.add('pr-' + stat(b, i)); }
    for (i = 0; i < b.q.length; i++) { if (P.seen[i]) c[stat(b, i)]++; else if (b.a[i]) sel++; dot($('dot' + i), i); }
    Array.prototype.forEach.call(document.querySelectorAll('#drawerGrid .dot'), function (d) { var n = parseInt(d.textContent, 10) - 1; if (n >= 0) dot(d, n); });
    $('pracRight').textContent = c.right; $('pracWrong').textContent = c.wrong;
    var row = function (st, l, n) { return '<div class="legend-item"><div class="legend-dot" style="' + st + '"></div>' + l + (n === null ? '' : '<b style="margin-left:auto;color:#0F172A;">' + n + '</b>') + '</div>'; };
    var lg = row('background:#22C55E;', 'Correct', c.right) + row('background:#EF4444;', 'Wrong', c.wrong)
      + row('background:#E2E8F0;border:1.5px solid #94A3B8;', 'Solution seen, not answered', c.skip)
      + row('background:#fff;border:1.5px solid #22C55E;', 'Chosen, not checked yet', sel)
      + row('background:#EEF2FF;border:1.5px solid #6366F1;', 'Marked for Review', null)
      + row('background:#FFF3E8;border:2px solid #FF6B00;', 'Current', null);
    Array.prototype.forEach.call(document.querySelectorAll('.legend'), function (l) { l.innerHTML = lg; });
  }
  P.paint = function () {
    var b = B(); if (!P.on || !b || !b.q.length) return;
    buildTest(); if (!$('pracBar')) return;
    document.body.classList.add('tssc-practice');
    var nb = $('nextBtn'); if (nb) nb.innerHTML = 'Next &rarr;';
    var cb = $('clearBtn'); if (cb) cb.disabled = false;
    paintQuestion(b); paintPalette(b);
  };
  /* submitted: back to the normal look (the result screen has every solution) */
  P.done = function () { document.body.classList.remove('tssc-practice'); var s = $('pracSol'); if (s) s.innerHTML = ''; drawn = ''; };

  function init() {
    var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
    var n = 0, iv = setInterval(function () {
      var s = $('instrScreen'); if (++n > 1200) clearInterval(iv);
      if (window.__tsscPracOk && s && s.getClientRects().length && buildPick()) clearInterval(iv);
    }, 250);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
