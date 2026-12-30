/* TSSC-LIVECOUNT-V1 (2026-12-25): how many mocks of a series are live right now, read from the database
   (mock_tests, published ones) and written into the page. No number is typed by hand, so it stays right
   as mocks are uploaded.

   <span data-live-count="up-police-si">New mocks are added regularly</span>
     data-live-count = the exam id; data-live-fmt = en (default) | hi | full | sec | short | num (just "40 live").
     The words inside the span stay as they are when the count cannot be read.
   After adding such a span from a script, call tsscLiveCount.paint().

   It asks the database for counts only (2 small reads), kept 5 minutes in this tab. */
(function () {
  if (window.tsscLiveCount) return;
  var TOTAL = {                                                   /* mocks planned in each series; t = its tiers */
    'up-police-constable': { full: 100, sec: 200, exam: 'up-police-constable', t: ['tier1', 'sec'] },
    'up-police-si':  { full: 100, sec: 200, exam: 'up-police-si', t: ['tier1', 'sec'] },
    'rrb-group-d':   { full: 100, sec: 100, exam: 'rrb-group-d',  t: ['cbt1', 'sec'] },
    'rrb-ntpc-cbt2': { full: 50,  sec: 0,   exam: 'rrb-ntpc',     t: ['cbt2'] },
    'ssc-chsl-tier1':{ full: 80,  sec: 0,   exam: 'ssc-chsl',     t: ['tier1'] },
    'ssc-chsl-tier2':{ full: 70,  sec: 0,   exam: 'ssc-chsl',     t: ['tier2'] }
  };
  var KEY = 'AIzaSyC4kjEYEZ6Zit9su9V5xpUhMd7vLhE90zA';             /* public web key, same as the pages use */
  var URL_ = 'https://firestore.googleapis.com/v1/projects/trickyssc-17bb3/databases/(default)/documents:runAggregationQuery?key=' + KEY;
  var KEEP = 5 * 60 * 1000, asked = {};

  function eq(f, v) { return { fieldFilter: { field: { fieldPath: f }, op: 'EQUAL', value: v === true ? { booleanValue: true } : { stringValue: v } } }; }
  function count(exam, tier) {
    return fetch(URL_, { method: 'POST', body: JSON.stringify({ structuredAggregationQuery: {
      structuredQuery: { from: [{ collectionId: 'mock_tests' }],
        where: { compositeFilter: { op: 'AND', filters: [eq('exam', exam), eq('tier', tier), eq('lang', 'en'), eq('isPublished', true)] } } },
      aggregations: [{ alias: 'n', count: {} }] } }) })
      .then(function (r) { if (!r.ok) throw new Error('count HTTP ' + r.status); return r.json(); })
      .then(function (j) { var n = parseInt(j[0].result.aggregateFields.n.integerValue, 10); if (!(n >= 0)) throw new Error('no count'); return n; });
  }
  function get(exam) {
    if (asked[exam]) return asked[exam];
    var k = 'tssc_livecount_' + exam;
    try { var c = JSON.parse(sessionStorage.getItem(k) || 'null'); if (c && Date.now() - c.at < KEEP) return (asked[exam] = Promise.resolve(c)); } catch (e) {}
    return (asked[exam] = Promise.all(TOTAL[exam].t.map(function (x) { return count(TOTAL[exam].exam, x); })).then(function (a) {
      var v = { full: a[0], sec: a[1] || 0, at: Date.now() };
      try { sessionStorage.setItem(k, JSON.stringify(v)); } catch (e) {}
      return v;
    }));
  }
  function words(v, t, fmt) {
    var f = v.full, s = v.sec;
    if (fmt === 'num') return f + ' live';
    if (!t.sec) return fmt === 'hi' ? 'अभी ' + t.full + ' में से ' + f + ' मॉक लाइव हैं' : f + ' of ' + t.full + (fmt === 'full' ? '' : ' mocks are') + ' live now';
    if (fmt === 'hi') return 'अभी ' + t.full + ' में से ' + f + ' फुल मॉक और ' + t.sec + ' में से ' + s + ' सेक्शनल टेस्ट लाइव हैं';
    if (fmt === 'full') return f + ' of ' + t.full + ' live now';
    if (fmt === 'sec') return s + ' of ' + t.sec + ' live now';
    if (fmt === 'short') return f + ' full + ' + s + ' sectional live now';
    return f + ' of ' + t.full + ' full mocks and ' + s + ' of ' + t.sec + ' sectional tests are live now';
  }
  function paint(root) {
    [].forEach.call((root || document).querySelectorAll('[data-live-count]'), function (el) {
      var exam = el.getAttribute('data-live-count'), t = TOTAL[exam];
      if (!t) return;
      get(exam).then(function (v) {
        if (v.full + v.sec < 1) return;                 /* nothing out yet: keep the page's own words */
        el.textContent = words(v, t, el.getAttribute('data-live-fmt') || 'en');
        el.hidden = false;
      }).catch(function () {});
    });
  }
  window.tsscLiveCount = { get: get, paint: paint };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { paint(); }); else paint();
})();
