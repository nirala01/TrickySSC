/* ============================================================================
   TSSC-QORDER-V1 (2026-12-23) — "Mixed / Section-wise" question order for the RRB NTPC papers.

   Used by   mock-test.html   (RRB NTPC Graduate + NTPC UG mocks, CBT 1 and CBT 2)
             test-ntpc.html   (RRB NTPC Graduate + NTPC UG previous-year papers, CBT-1 and CBT-2)
   Same rules in the app: flutter_app/lib/test/engine.dart (ntpcMixedOrder / ntpcSectionOrder).

   Mixed (default)  all the questions in ONE mixed section.
   Section-wise     three tabs: General Awareness, Mathematics, Reasoning, on the same single clock.

   A paper is stored either already mixed (Graduate) or in subject blocks (UG). A mixed paper keeps its
   stored order in Mixed and is sorted by subject for Section-wise; a paper in blocks is the other way
   round, with one fixed mixed order per paper (seeded by the paper id: same for every student, on the
   website and in the app). Answers are logged by qNum, so marks, rank, solutions and analysis do not
   depend on the order.

   Takes over from TSSC-NTPCUG-MIXED-V1 (UG mocks only, section-wise by default); the mixed order of a
   UG mock is unchanged. If this file does not load, the papers open in their stored order.
   ========================================================================== */
(function () {
  'use strict';
  var KEY = 'tssc_ntpcug_order';        // the student's choice (same key as V1): 'mixed' | 'section'
  var LAST = 'tssc_qorder_last';        // paper -> order of the last attempt on this device, for its solutions
  var ORDER = ['Gen. Awareness', 'Quant', 'Reasoning'];
  var LABEL = { 'Gen. Awareness': 'General Awareness', 'Quant': 'Mathematics', 'Reasoning': 'Reasoning' };
  var MIXED_RUNS = 20;                  // the subject changes this often or more = the paper is stored mixed

  function hash(s) {
    var h = 2166136261;
    for (var i = 0; i < s.length; i++) h = Math.imul((h ^ (s.charCodeAt(i) & 255)) >>> 0, 16777619) >>> 0;
    h ^= h >>> 16; h = Math.imul(h, 0x85ebca6b) >>> 0; h ^= h >>> 13; h = Math.imul(h, 0xc2b2ae35) >>> 0; h ^= h >>> 16;
    return h >>> 0;
  }
  function baseId(id) { return String(id || '').toLowerCase().replace(/[_-](en|hi|english|hindi)$/, ''); }
  function qn(q, i) { return parseInt(q.qNum, 10) || (i + 1); }

  /* questions that share one passage / data set / figure (same long opening text or same image) stay together */
  function mixedOrder(base, seed, subj) {
    var txt = function (q) { return String(q.text || q.question || '').replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ').trim(); };
    var groups = [];
    base.forEach(function (q, i) {
      var p = i ? base[i - 1] : null, g = groups[groups.length - 1], link = false;
      if (p && g && g.qs.length < 5 && subj(p) === subj(q)) {
        var a = txt(p), b = txt(q), n = 0, m = Math.min(a.length, b.length, 90);
        while (n < m && a.charCodeAt(n) === b.charCodeAt(n)) n++;
        if (n >= 90) link = true;
        var ia = String(p.imageUrl || ''), ib = String(q.imageUrl || ''); if (ia && ia === ib) link = true;
      }
      if (link) g.qs.push(q); else groups.push({ k: hash(seed + '|' + qn(q, i)), n: qn(q, i), qs: [q] });
    });
    groups.sort(function (x, y) { return (x.k - y.k) || (x.n - y.n); });
    var out = []; groups.forEach(function (g) { g.qs.forEach(function (q) { out.push(q); }); });
    return out;
  }
  function sectionOrder(base, subj) {
    var out = [];
    ORDER.forEach(function (s) { base.forEach(function (q) { if (subj(q) === s) out.push(q); }); });
    return out;
  }

  /* o: { id, exam:'RRB NTPC', real:true|false, canon(rawSubject), questions (the engine's own array),
          review(), running(), changed() } */
  function create(o) {
    var qs = o.questions, base = null, runs = 0, stored = 'mixed', mode = '';   // mode '' = no choice on this paper
    var subj = function (q) { return o.canon(q.subject || q.section || ''); };

    function layout() {
      runs = 0; var prev = null, seen = {};
      if (!base || base.length < 30) { runs = 0; return false; }
      for (var i = 0; i < base.length; i++) {
        var s = subj(base[i]); if (ORDER.indexOf(s) < 0) { runs = 0; return false; }
        seen[s] = 1; if (s !== prev) { runs++; prev = s; }
      }
      if (Object.keys(seen).length < 2) { runs = 0; return false; }
      return true;
    }
    function pref() { try { return localStorage.getItem(KEY) === 'section' ? 'section' : 'mixed'; } catch (e) { return 'mixed'; } }
    function lastMap() { try { return JSON.parse(localStorage.getItem(LAST) || '{}') || {}; } catch (e) { return {}; } }
    function arrange(m) {
      var arr = m === 'mixed' ? (stored === 'mixed' ? base : mixedOrder(base, baseId(o.id), subj)) : sectionOrder(base, subj);
      mode = m; qs.length = 0; arr.forEach(function (q) { qs.push(q); });
    }
    function counts() { var c = {}; base.forEach(function (q) { var s = subj(q); c[s] = (c[s] || 0) + 1; }); return c; }

    var me = {
      get mode() { return mode; },
      avail: function () { return !!mode; },

      /* call once, when the questions are loaded and sorted by qNum */
      init: function () {
        base = qs.slice(); mode = '';
        if (!layout()) return;
        stored = runs >= MIXED_RUNS ? 'mixed' : 'section';
        /* solutions of an earlier attempt: the order it was taken in on this device, else the stored one */
        if (o.review()) { var l = lastMap()[baseId(o.id)]; arrange(l === 'm' ? 'mixed' : l === 's' ? 'section' : stored); }
        else arrange(pref());
      },

      /* section tabs for the current order (null = the engine keeps its own) */
      sections: function () {
        if (!mode) return null;
        if (mode === 'mixed') return [{ name: '', label: 'All Questions', from: 0, to: qs.length - 1 }];
        var out = [], prev = null;
        qs.forEach(function (q, i) {
          var s = subj(q); if (s === prev) return;
          if (out.length) out[out.length - 1].to = i - 1;
          out.push({ name: s, label: LABEL[s], from: i, to: qs.length - 1 }); prev = s;
        });
        return out;
      },

      /* the student's tap: only before the test starts (nothing answered yet) */
      choose: function (m) {
        if (!mode || o.running()) return;
        m = m === 'section' ? 'section' : 'mixed';
        try { localStorage.setItem(KEY, m); } catch (e) {}
        if (m !== mode) { arrange(m); o.changed(); }
        me.paint();
      },

      /* a saved test goes on in the order it was started in. Saves made before this file carry no "od":
         their answers sit on the stored order (or on V1's mixed order), so they are moved to the new places. */
      resume: function (s) {
        if (!mode || !s) return s;
        var want = s.od === 'mixed' || s.od === 'section' ? s.od : (s.o === 'mixed' ? 'mixed' : stored);
        if (want !== mode) { arrange(want); o.changed(); me.paint(); }
        if (s.od || s.o === 'mixed') return s;
        var to = base.map(function (q) { return qs.indexOf(q); });
        if (to.every(function (x, i) { return x === i; })) return s;
        var mv = function (x) { var r = {}; Object.keys(x || {}).forEach(function (k) { var t = to[k]; if (t !== undefined) r[t] = x[k]; }); return r; };
        var q = to[parseInt(s.q, 10) || 0];
        return Object.assign({}, s, { a: mv(s.a), m: mv(s.m), qt: mv(s.qt), q: q === undefined ? 0 : q });
      },

      /* the test has started: keep its order for the solutions page */
      remember: function () {
        if (!mode || o.review()) return;
        try {
          var m = lastMap(), k = baseId(o.id); delete m[k]; m[k] = mode === 'mixed' ? 'm' : 's';
          var ks = Object.keys(m); while (ks.length > 300) delete m[ks.shift()];
          localStorage.setItem(LAST, JSON.stringify(m));
        } catch (e) {}
      },

      paint: function () {
        if (!mode) return;
        document.querySelectorAll('#ugOrdPick label,#ugOrdQS button').forEach(function (el) {
          var on = el.getAttribute('data-v') === mode; el.classList.toggle('on', on);
          if (el.tagName === 'BUTTON') el.setAttribute('aria-pressed', on ? 'true' : 'false');
          var i = el.querySelector('input'); if (i) i.checked = on;
        });
        var li = document.querySelector('.instr-list li[data-qorder]');
        if (!li) document.querySelectorAll('.instr-list li').forEach(function (x) {
          if (!li && /questions in 3 sections|one (mixed )?section of\s+\d+\s+questions/.test(x.textContent)) { li = x; li.setAttribute('data-qorder', '1'); }
        });
        var c = counts(), ga = c['Gen. Awareness'] || 0, ma = c['Quant'] || 0, re = c['Reasoning'] || 0, n = qs.length;
        if (li) li.innerHTML = mode === 'mixed'
          ? 'You chose <strong>Mixed</strong>: <strong>one mixed section of ' + n + ' questions</strong>, with General Awareness (' + ga + '), Mathematics (' + ma + ') and General Intelligence &amp; Reasoning (' + re + ') mixed together. There are no separate section tabs.'
          : 'You chose <strong>Section-wise</strong>: <strong>' + n + ' questions in 3 sections</strong>: General Awareness (' + ga + '), Mathematics (' + ma + ') and General Intelligence &amp; Reasoning (' + re + '). Click a section name in the top bar to go to it; you can move between sections at any time.';
        document.querySelectorAll('.tssc-notabs').forEach(function (x) { x.style.display = mode === 'mixed' ? '' : 'none'; });
      },

      /* the two pickers: on the instruction sheet and in the "Ready to start?" popup */
      ui: function () {
        if (!mode) return;
        var n = qs.length;
        if (!document.getElementById('ugOrdCSS')) {
          var st = document.createElement('style'); st.id = 'ugOrdCSS';
          st.textContent = '#ugOrdPick{margin:18px 0 6px;padding:14px;border:1.5px solid #FED7AA;border-radius:14px;background:#FFF7ED;}'
            + '#ugOrdPick .t{font-weight:800;font-size:15px;color:#0F172A;margin-bottom:4px;}'
            + '#ugOrdPick .d{font-size:12.5px;color:#64748B;line-height:1.45;}'
            + '#ugOrdPick label{display:flex;gap:10px;align-items:flex-start;padding:10px 12px;margin-top:8px;border:1.5px solid #E2E8F0;border-radius:11px;background:#fff;cursor:pointer;}'
            + '#ugOrdPick label.on{border-color:#FF6B00;background:#FFF1E6;}'
            + '#ugOrdPick input{margin-top:3px;width:18px;height:18px;accent-color:#FF6B00;flex:none;}'
            + '#ugOrdPick b{display:block;color:#0F172A;font-size:14px;}'
            + '#ugOrdPick small{display:block;color:#64748B;font-size:12.5px;line-height:1.45;margin-top:2px;}'
            + '#ugOrdQS{margin:12px 0 4px;}'
            + '#ugOrdQS .l{font-size:12.5px;font-weight:800;color:#334155;margin-bottom:8px;text-align:center;letter-spacing:.3px;text-transform:uppercase;}'
            + '#ugOrdQS .seg{display:grid;grid-template-columns:1fr 1fr;gap:10px;}'
            + '#ugOrdQS .seg button{font:inherit;border:2px solid #E2E8F0;border-radius:12px;padding:9px 6px;background:#fff;color:#334155;cursor:pointer;line-height:1.2;text-align:center;}'
            + '#ugOrdQS .seg .nm{display:block;font-size:15px;font-weight:900;color:#0F172A;}'
            + '#ugOrdQS .seg .sb{display:block;font-size:11.5px;font-weight:700;color:#64748B;margin-top:2px;}'
            + '#ugOrdQS .seg button.on{border-color:#FF6B00;background:#FFF1E6;box-shadow:0 4px 12px rgba(255,107,0,.18);}';
          document.head.appendChild(st);
        }
        if (!document.getElementById('ugOrdPick')) {
          var foot = document.querySelector('#instrScreen .instr-footer');
          if (foot && foot.parentNode) {
            var box = document.createElement('div'); box.id = 'ugOrdPick';
            box.innerHTML = '<div class="t">&#128256; Choose the question order</div>'
              + '<div class="d">Same ' + n + ' questions, same 90-minute clock and same marking in both. Your choice is remembered for the next test.</div>'
              + '<label data-v="mixed"><input type="radio" name="ugord" value="mixed"><span><b>Mixed' + (o.real ? ' &middot; real exam pattern' : '') + '</b>'
              + '<small>All ' + n + ' questions in one mixed section' + (o.real ? ', as they come in the real RRB NTPC exam' : '') + '. Best for practising time management.</small></span></label>'
              + '<label data-v="section"><input type="radio" name="ugord" value="section"><span><b>Section-wise</b>'
              + '<small>Three section tabs: General Awareness, Mathematics and Reasoning. Move between them at any time.</small></span></label>';
            foot.parentNode.insertBefore(box, foot);
            box.addEventListener('change', function (e) { if (e.target && e.target.name === 'ugord') me.choose(e.target.value); });
          }
        }
        if (!document.getElementById('ugOrdQS')) {
          var btns = document.getElementById('tqsBtns');
          if (btns && btns.parentNode) {
            var d = document.createElement('div'); d.id = 'ugOrdQS';
            d.innerHTML = '<div class="l">Question order</div><div class="seg">'
              + '<button type="button" data-v="mixed"><span class="nm">Mixed</span><span class="sb">' + (o.real ? 'Real exam pattern' : 'All subjects together') + '</span></button>'
              + '<button type="button" data-v="section"><span class="nm">Section-wise</span><span class="sb">3 section tabs</span></button></div>';
            btns.parentNode.insertBefore(d, btns);
            d.addEventListener('click', function (e) { var b = e.target.closest && e.target.closest('button'); if (b) me.choose(b.getAttribute('data-v')); });
          }
        }
        me.paint();
      }
    };
    return me;
  }

  window.TsscQOrder = { create: create };
})();
