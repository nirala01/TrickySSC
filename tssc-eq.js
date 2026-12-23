/* ============================================================================
   tssc-eq.js — clear "=" sign in maths                              TSSC-EQ-V1
   ----------------------------------------------------------------------------
   Students complained that "=" looks like "-" : KaTeX draws "=" with two thin
   lines that merge on phone screens. Every "=" inside a formula is now shown
   bold inside a small highlight box, so it can never be read as a minus.

   - Loaded by one <script defer src="/tssc-eq.js"></script> placed right after
     the KaTeX auto-render script on every page that shows maths in a test
     (mocks, PYQs, chapter tests, sectional tests, My Revision, AI test).
   - Only the plain "=" is changed. ≠ ≈ ≤ ≥ → and the minus sign stay as they are.
   - The sign is tagged straight after each maths render (before the page fits
     wide formulas to the screen), and a watcher tags anything rendered later.
   - Switch off for everyone: set ON = false.
   ========================================================================== */
(function () {
  'use strict';
  var ON = true;
  if (!ON || window.__tsscEq) return;
  window.__tsscEq = 1;

  var css =
    '.katex .mrel.tssc-eq{' +
      'font-family:Arial,"Helvetica Neue",Roboto,sans-serif !important;' +
      'font-weight:700 !important;font-size:1em !important;' +
      'color:#633806 !important;background:#FAEEDA !important;' +
      'border-radius:4px;padding:0 .28em;margin:0;' +
      '-webkit-text-stroke:0 !important;text-stroke:0 !important;' +
    '}' +
    'html.tssc-dark .katex .mrel.tssc-eq{color:#FAC775 !important;background:#4A3206 !important;}' +
    '@media print{.katex .mrel.tssc-eq{background:none !important;color:#000 !important;padding:0 .15em;}}';

  function addCss() {
    if (document.getElementById('tssc-eq-css')) return;
    var s = document.createElement('style');
    s.id = 'tssc-eq-css';
    s.textContent = css;
    (document.head || document.documentElement).appendChild(s);
  }

  function tag(root) {
    if (!root || !root.querySelectorAll) return;
    try {
      var list = root.querySelectorAll('.katex .mrel:not(.tssc-eq)');
      for (var i = 0; i < list.length; i++) {
        var s = list[i];
        if (s.firstElementChild) continue;                 /* wrapper, not the glyph */
        if (s.parentNode && s.parentNode.classList && s.parentNode.classList.contains('mrel')) continue;   /* the = inside a ≠ sign */
        if (s.textContent === '=') s.classList.add('tssc-eq');
      }
    } catch (e) { /* never break rendering */ }
  }
  window.tsscEqTag = tag;

  /* Tag straight after every auto-render call, so the page's own width fitting
     (fitMath) measures the formula with the final "=" already in place. */
  function wrap() {
    var orig = window.renderMathInElement;
    if (typeof orig !== 'function' || orig.__tsscEq) return !!orig;
    var w = function (el) {
      var r = orig.apply(this, arguments);
      tag(el && el.parentNode ? el.parentNode : el);
      return r;
    };
    w.__tsscEq = 1;
    try { window.renderMathInElement = w; } catch (e) {}
    return true;
  }

  /* Safety net: anything rendered another way (or before the wrap) is tagged too. */
  function watch() {
    tag(document);
    if (!window.MutationObserver || !document.body) return;
    var queued = false;
    new MutationObserver(function () {
      if (queued) return;
      queued = true;
      setTimeout(function () { queued = false; tag(document); }, 0);
    }).observe(document.body, { childList: true, subtree: true });
  }

  addCss();
  if (!wrap()) {
    var n = 0, t = setInterval(function () { if (wrap() || ++n > 100) clearInterval(t); }, 100);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', watch);
  else watch();
})();
