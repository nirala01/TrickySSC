/* ============================================================================
   tssc-dark.js — dark mode for the website                       TSSC-DARK-V1
   ----------------------------------------------------------------------------
   A student asked for dark mode (less strain on the eyes); the app has it too.

   - Loaded by one <script src="/tssc-dark.js"></script> at the top of <head> on every student page (not admin
     or uploader pages). The PYQ page builders add it too.
   - Off by default. The round 🌙 / ☀️ button beside the menu lines (right edge where a page has no menu button)
     switches it On / Off in one tap; the choice
     is saved in this browser (localStorage tssc_theme). ?theme=dark / light / system in a link sets it too.
   - How: the pages keep their light colours. In dark mode every stylesheet and inline style is read once and
     light backgrounds, dark text and pale borders are swapped for dark ones (same rules as the app). Bright
     accents, white text on coloured cards and dark headers stay. Figures sit on a white card.
   - Live for everyone (LIVE = true below). Switch off for everyone: set ON = false.
   ========================================================================== */
(function () {
  'use strict';
  var ON = true;
  if (!ON || window.__tsscDark) return;
  window.__tsscDark = 1;

  // PREVIEW: while LIVE is false nothing here runs for visitors (no switch, no dark mode). To see it on your own
  // phone open any page with ?darkpreview=1 (e.g. trickyssc.com/?darkpreview=1); it then stays on in that browser
  // until ?darkpreview=0. Set LIVE = true to publish for everyone.
  var LIVE = true; // live for everyone since 2026-12-07
  try {
    var pv = (location.search.match(/[?&]darkpreview=(\w+)/) || [])[1] || '';
    if (pv === '0') localStorage.removeItem('tssc_dark_preview');
    else if (pv) localStorage.setItem('tssc_dark_preview', '1');
    if (!LIVE && localStorage.getItem('tssc_dark_preview') !== '1') return;
  } catch (e) { if (!LIVE) return; }

  var KEY = 'tssc_theme';
  var DEFAULT = 'light'; // Off unless the student turns it on
  var BG = '#0E1322', SURFACE = [26, 32, 51], RAISED = [35, 42, 64], LINE = [46, 54, 80];
  var root = document.documentElement;
  var mq = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;

  function pref() {
    try { return localStorage.getItem(KEY) || DEFAULT; } catch (e) { return DEFAULT; }
  }
  try {
    var q = (location.search.match(/[?&]theme=(dark|light|system)/) || [])[1];
    if (q) localStorage.setItem(KEY, q);
  } catch (e) {}
  function wantDark() {
    var p = pref();
    return p === 'dark' || (p === 'system' && !!(mq && mq.matches));
  }

  /* ---------- colours ---------- */
  var NAMED = { white: [255, 255, 255, 1], black: [0, 0, 0, 1], whitesmoke: [245, 245, 245, 1], snow: [255, 250, 250, 1], ghostwhite: [248, 248, 255, 1], aliceblue: [240, 248, 255, 1], ivory: [255, 255, 240, 1], beige: [245, 245, 220, 1], lightgray: [211, 211, 211, 1], lightgrey: [211, 211, 211, 1], gainsboro: [220, 220, 220, 1], linen: [250, 240, 230, 1], honeydew: [240, 255, 240, 1], azure: [240, 255, 255, 1], lavender: [230, 230, 250, 1], mintcream: [245, 255, 250, 1], floralwhite: [255, 250, 240, 1], oldlace: [253, 245, 230, 1], seashell: [255, 245, 238, 1], cornsilk: [255, 248, 220, 1], lemonchiffon: [255, 250, 205, 1], lightyellow: [255, 255, 224, 1], lavenderblush: [255, 240, 245, 1], mistyrose: [255, 228, 225, 1], dimgray: [105, 105, 105, 1], gray: [128, 128, 128, 1], grey: [128, 128, 128, 1], darkgray: [169, 169, 169, 1], silver: [192, 192, 192, 1], navy: [0, 0, 128, 1], darkslategray: [47, 79, 79, 1], darkblue: [0, 0, 139, 1], maroon: [128, 0, 0, 1], darkgreen: [0, 100, 0, 1], brown: [165, 42, 42, 1] };
  var TOKEN = /#[0-9a-fA-F]{3,8}\b|rgba?\([^)]*\)|hsla?\([^)]*\)|\b(?:white|black|whitesmoke|snow|ghostwhite|aliceblue|ivory|beige|lightgr[ae]y|gainsboro|linen|honeydew|azure|lavender|mintcream|floralwhite|oldlace|seashell|cornsilk|lemonchiffon|lightyellow|lavenderblush|mistyrose|dimgr[ae]y|gr[ae]y|darkgr[ae]y|silver|navy|darkslategr[ae]y|darkblue|maroon|darkgreen|brown)\b/gi;

  function parse(t) {
    var s = t.toLowerCase(), m;
    if (s[0] === '#') {
      var h = s.slice(1);
      if (h.length === 3 || h.length === 4) h = h.split('').map(function (c) { return c + c; }).join('');
      if (h.length !== 6 && h.length !== 8) return null;
      return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16), h.length === 8 ? parseInt(h.slice(6, 8), 16) / 255 : 1];
    }
    if ((m = s.match(/^rgba?\(\s*([\d.]+%?)[\s,]+([\d.]+%?)[\s,]+([\d.]+%?)(?:[\s,/]+([\d.]+%?))?\s*\)$/))) {
      var v = function (x) { return x.slice(-1) === '%' ? parseFloat(x) * 2.55 : parseFloat(x); };
      var a = m[4] == null ? 1 : (m[4].slice(-1) === '%' ? parseFloat(m[4]) / 100 : parseFloat(m[4]));
      return [v(m[1]), v(m[2]), v(m[3]), a];
    }
    if ((m = s.match(/^hsla?\(\s*([\d.]+)(?:deg)?[\s,]+([\d.]+)%[\s,]+([\d.]+)%(?:[\s,/]+([\d.]+%?))?\s*\)$/))) {
      var rgb = hsl2rgb(parseFloat(m[1]), parseFloat(m[2]) / 100, parseFloat(m[3]) / 100);
      rgb.push(m[4] == null ? 1 : (m[4].slice(-1) === '%' ? parseFloat(m[4]) / 100 : parseFloat(m[4])));
      return rgb;
    }
    return NAMED[s] ? NAMED[s].slice() : null;
  }
  function rgb2hsl(r, g, b) {
    r /= 255; g /= 255; b /= 255;
    var mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2, h = 0, s = 0, d = mx - mn;
    if (d) {
      s = l > 0.5 ? d / (2 - mx - mn) : d / (mx + mn);
      h = mx === r ? (g - b) / d + (g < b ? 6 : 0) : (mx === g ? (b - r) / d + 2 : (r - g) / d + 4);
      h *= 60;
    }
    return [h, s, l];
  }
  function hsl2rgb(h, s, l) {
    if (!s) return [l * 255, l * 255, l * 255];
    var q2 = l < 0.5 ? l * (1 + s) : l + s - l * s, p = 2 * l - q2;
    function f(t) {
      t = (t % 360 + 360) % 360 / 360;
      if (t < 1 / 6) return p + (q2 - p) * 6 * t;
      if (t < 1 / 2) return q2;
      if (t < 2 / 3) return p + (q2 - p) * (2 / 3 - t) * 6;
      return p;
    }
    return [f(h + 120) * 255, f(h) * 255, f(h - 120) * 255];
  }
  function out(c) {
    var r = Math.round(c[0]), g = Math.round(c[1]), b = Math.round(c[2]);
    return c[3] >= 1 ? 'rgb(' + r + ',' + g + ',' + b + ')' : 'rgba(' + r + ',' + g + ',' + b + ',' + (+c[3].toFixed(3)) + ')';
  }
  function toBg(c) {
    if (c[3] < 0.5) return null;
    var h = rgb2hsl(c[0], c[1], c[2]);
    if (h[2] < 0.74) return null;
    var key = (Math.round(c[0]) << 16) | (Math.round(c[1]) << 8) | Math.round(c[2]);
    if (key === 0xFFFFFF) return SURFACE.concat(c[3]);
    if (key === 0xEEF2FF || key === 0xF0F4F8 || key === 0xF0F9FF || key === 0xF5F3FF || key === 0xF4F6FB || key === 0xF5F7FA) return [14, 19, 34, c[3]];
    if (key === 0xF8FAFC || key === 0xF1F5F9 || key === 0xF8FAFF || key === 0xF9FAFB || key === 0xF3F4F6) return RAISED.concat(c[3]);
    var neutral = h[1] < 0.12 || h[2] > 0.985;
    return hsl2rgb(neutral ? 225 : h[0], neutral ? 0.25 : Math.min(0.22, h[1] * 0.3), 0.13 + (1 - h[2]) * 0.55).concat(c[3]);
  }
  function toFg(c) {
    var h = rgb2hsl(c[0], c[1], c[2]);
    if (h[2] >= 0.5) {
      // strong blues and violets are "light" by number but still too dark to read on the dark cards
      var f = function (v) { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
      if (h[2] > 0.62 || 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]) >= 0.16) return null;
      return hsl2rgb(h[0], h[1] * 0.9, 0.74).concat(c[3]);
    }
    return hsl2rgb(h[0], h[1] < 0.25 ? h[1] : h[1] * 0.85, 0.93 - h[2] * 0.55).concat(c[3]);
  }
  function toLine(c) {
    if (c[3] < 0.5) return null;
    var h = rgb2hsl(c[0], c[1], c[2]);
    if (h[2] < 0.3) return toFg(c); // a dark outline would vanish on the dark page
    if (h[2] < 0.7) return null;
    if (h[1] < 0.12 || h[2] > 0.985) return LINE.concat(c[3]);
    return hsl2rgb(h[0], Math.min(1, h[1] * 0.35), 0.22 + (1 - h[2]) * 0.3).concat(c[3]);
  }
  var FN = { bg: toBg, fg: toFg, line: toLine };
  var cache = { bg: {}, fg: {}, line: {} };
  // var(--x) in a background / text / border property reads the dark twin of --x made for that use
  // (--tdb-x / --tdf-x / --tdl-x, see doStyle), falling back to --x itself.
  function rewriteVars(v, role) {
    var tag = '--td' + role.charAt(0) + '-', i = 0, res = '', changed = false;
    for (;;) {
      var k = v.indexOf('var(--', i);
      if (k < 0) { res += v.slice(i); break; }
      var ne = k + 6;
      while (ne < v.length && /[\w-]/.test(v.charAt(ne))) ne++;
      var name = v.slice(k + 6, ne), d = 0, j = k + 3;
      for (; j < v.length; j++) { var ch = v.charAt(j); if (ch === '(') d++; else if (ch === ')') { d--; if (d === 0) break; } }
      if (/^td[bfl]-/.test(name)) { res += v.slice(i, j + 1); i = j + 1; continue; }
      var inner = v.slice(ne, j);
      res += v.slice(i, k) + 'var(' + tag + name + ', var(--' + name + (rewriteVars(inner, role) || inner) + '))';
      i = j + 1; changed = true;
    }
    return changed ? res : null;
  }
  function mapValue(v, role) {
    if (!v) return null;
    var changed = false, fn = FN[role], cc = cache[role];
    var rv = v.indexOf('var(--') > -1 ? rewriteVars(v, role) : null;
    if (rv) { v = rv; changed = true; }
    var res = v.replace(TOKEN, function (t, off, str) {
      if (str.charAt(off - 1) === '-' || str.charAt(off + t.length) === '-') return t; // part of a name
      var k = t.toLowerCase();
      if (cc[k] === undefined) {
        var c = parse(t), m = c && fn(c);
        cc[k] = m ? out(m) : null;
      }
      if (cc[k] === null) return t;
      changed = true;
      return cc[k];
    });
    return changed ? res : null;
  }

  /* ---------- which property is which ---------- */
  function roleOf(p) {
    if (p === 'color' || p === '-webkit-text-fill-color' || p === 'caret-color' || p === 'text-decoration-color' || p === 'fill' || p === 'stroke' || p === '-webkit-text-stroke-color') return 'fg';
    if (p === 'background-color' || p === 'background-image' || p === 'background') return 'bg';
    if (/^border(-(top|right|bottom|left|block|inline)(-(start|end))?)?-color$/.test(p) || p === 'outline-color' || p === 'column-rule-color' || p === 'border-color') return 'line';
    return null;
  }
  /* ---------- applying ---------- */
  var done = [];   // [style, prop, old, priority, new]
  var SHORT = ['background', 'border', 'border-top', 'border-right', 'border-bottom', 'border-left', 'border-color', 'outline'];
  var ROLES = ['bg', 'fg', 'line'];
  // what was already changed, so a rule read a second time is never changed twice
  var mine = typeof WeakMap === 'function' ? new WeakMap() : null;
  function put(st, p, nv, old, pr) {
    st.setProperty(p, nv, pr);
    var now = st.getPropertyValue(p);
    done.push([st, p, old, pr, now]);
    if (mine) { var m = mine.get(st); if (!m) { m = {}; mine.set(st, m); } m[p] = now; }
  }
  function isMine(st, p, v) {
    var m = mine && mine.get(st);
    return !!m && m[p] === v;
  }
  function doStyle(st) {
    var props = [], i, j;
    for (i = 0; i < st.length; i++) props.push(st[i]);
    var THIN = /^(0?\.\d+|[1-4](\.\d+)?)px$/;
    var thin = THIN.test(st.getPropertyValue('height')) || THIN.test(st.getPropertyValue('width'));
    // dark text on the rule's own bright badge / button colour (amber, orange...) stays dark: that colour is kept
    var own = (st.getPropertyValue('background-color') || st.getPropertyValue('background') || '').match(TOKEN), keepFg = false;
    if (own && st.getPropertyValue('background').indexOf('gradient') < 0) {
      var oc = parse(own[0]), ol = oc && rgb2hsl(oc[0], oc[1], oc[2])[2];
      keepFg = !!oc && oc[3] > 0.5 && ol >= 0.45 && ol < 0.74;
    }
    for (j = 0; j < props.length; j++) {
      var p = props[j], old = st.getPropertyValue(p), pr = st.getPropertyPriority(p), nv;
      if (isMine(st, p, old)) continue;
      if (p.slice(0, 2) === '--') {
        if (/^--td[bfl]-/.test(p)) continue;
        for (i = 0; i < 3; i++) {
          nv = mapValue(old, ROLES[i]);
          if (nv !== null) put(st, '--td' + ROLES[i].charAt(0) + '-' + p.slice(2), nv, '', pr);
        }
        continue;
      }
      var role = roleOf(p);
      if (!role || (role === 'fg' && keepFg)) continue;
      if (role === 'bg' && thin) {
        // a bar 1-4px thick drawn with a dark background is really a line (the three menu lines): make it light
        nv = mapValue(old, 'fg');
        if (nv !== null && nv !== old) { put(st, p, nv, old, pr); continue; }
      }
      nv = mapValue(old, role);
      if (nv !== null && nv !== old) put(st, p, nv, old, pr);
    }
    // a shorthand written with var() has no readable longhands, so it is done as a whole
    for (j = 0; j < SHORT.length; j++) {
      var sv = st.getPropertyValue(SHORT[j]);
      if (!sv || sv.indexOf('var(--') < 0 || isMine(st, SHORT[j], sv)) continue;
      nv = mapValue(sv, SHORT[j] === 'background' ? (thin ? 'fg' : 'bg') : 'line');
      if (nv !== null && nv !== sv) put(st, SHORT[j], nv, sv, st.getPropertyPriority(SHORT[j]));
    }
  }
  function doRules(rules) {
    for (var i = 0; i < rules.length; i++) {
      var r = rules[i];
      if (r.style) doStyle(r.style);
      if (r.cssRules && r.cssRules.length) doRules(r.cssRules);
    }
  }
  var seen = typeof WeakSet === 'function' ? new WeakSet() : null;
  function doSheet(sh) {
    if (!sh || (seen && seen.has(sh))) return;
    var rules;
    try { rules = sh.cssRules; } catch (e) { return; } // another site's stylesheet (fonts)
    if (!rules) return;
    if (seen) seen.add(sh);
    if (sh.ownerNode && sh.ownerNode.id === 'tssc-dark-base') return;
    doRules(rules);
  }
  var lastInline = typeof WeakMap === 'function' ? new WeakMap() : null;
  function doEl(el) {
    if (el.nodeType !== 1) return;
    if (el.tagName === 'STYLE') { if (el.sheet) doSheet(el.sheet); return; }
    if (el.tagName === 'LINK') {
      if (/stylesheet/i.test(el.rel)) { if (el.sheet) doSheet(el.sheet); el.addEventListener('load', function () { if (active) doSheet(el.sheet); }); }
      return;
    }
    if (el.hasAttribute && el.hasAttribute('style')) doInline(el);
    if (el.namespaceURI === 'http://www.w3.org/2000/svg' && (el.hasAttribute('fill') || el.hasAttribute('stroke'))) doSvgAttr(el);
    if (el.firstElementChild) {
      var l = el.querySelectorAll('[style],style,link[rel~="stylesheet"],svg [fill],svg [stroke],svg[fill],svg[stroke]');
      for (var i = 0; i < l.length; i++) doEl(l[i]);
    }
  }
  // <path fill="#1A202C"> : a colour given as an attribute, not as CSS
  function doSvgAttr(el) {
    if (el.__tdSvg || !el.style) return;
    el.__tdSvg = 1;
    var a = ['fill', 'stroke'];
    for (var i = 0; i < 2; i++) {
      var v = el.getAttribute(a[i]);
      if (!v || v === 'none' || v === 'currentColor' || el.style.getPropertyValue(a[i])) continue;
      var nv = mapValue(v, 'fg');
      if (nv !== null) { el.style.setProperty(a[i], nv); done.push([el.style, a[i], '', '', el.style.getPropertyValue(a[i])]); svgDone.push(el); }
    }
  }
  var svgDone = [];
  function doInline(el) {
    var st = el.style;
    if (!st || !st.length || el.__tdKeep) return;
    if (lastInline && lastInline.get(el) === st.cssText) return;
    doStyle(st);
    if (lastInline) lastInline.set(el, st.cssText);
  }
  function doAll() {
    for (var i = 0; i < document.styleSheets.length; i++) doSheet(document.styleSheets[i]);
    var l = document.querySelectorAll('[style]');
    for (var j = 0; j < l.length; j++) doInline(l[j]);
    l = document.querySelectorAll('svg [fill],svg [stroke],svg[fill],svg[stroke]');
    for (j = 0; j < l.length; j++) doSvgAttr(l[j]);
    if (window.Chart && window.Chart.defaults) {
      try { window.Chart.defaults.color = '#CBD5E1'; window.Chart.defaults.borderColor = 'rgba(148,163,184,.18)'; } catch (e) {}
    }
  }

  var obs = null, active = false;
  function watch() {
    if (obs || typeof MutationObserver !== 'function') return;
    obs = new MutationObserver(function (list) {
      for (var i = 0; i < list.length; i++) {
        var m = list[i];
        if (m.type === 'attributes') { if (m.target.nodeType === 1) doInline(m.target); continue; }
        for (var j = 0; j < m.addedNodes.length; j++) doEl(m.addedNodes[j]);
        if (m.target && m.target.tagName === 'STYLE' && m.target.sheet) { if (seen) seen.delete(m.target.sheet); doSheet(m.target.sheet); }
      }
    });
    obs.observe(document.documentElement, { childList: true, subtree: true, attributes: true, attributeFilter: ['style'] });
  }

  var base = document.createElement('style');
  base.id = 'tssc-dark-base';
  base.textContent =
    'html.tssc-dark{color-scheme:dark;background-color:' + BG + '}' +
    'html.tssc-dark body{background-color:' + BG + ';color:#E2E8F0}' +
    'html.tssc-dark img[src*="/figs/"],html.tssc-dark img[src*="ibb.co"],html.tssc-dark img[src*="imgbb"],html.tssc-dark img[src*="googleusercontent"],html.tssc-dark .q-fig img,html.tssc-dark .fig img{background-color:#fff;border-radius:6px;padding:3px}' +
    'html.tssc-dark input,html.tssc-dark textarea,html.tssc-dark select{color-scheme:dark}' +
    'html.tssc-dark ::placeholder{color:#7C8AA5}' +
    /* TSSC-DARKBTN-POS (2026-12-26, asked by a student): on pages without a menu button the round button sat at the right edge 38% down, over the text; it now sits in the bottom right corner, above the bottom bar of a test */
    '#tsscDarkBtn{position:fixed;right:0;top:auto;bottom:92px;z-index:2147482000;box-sizing:border-box;width:38px;height:38px;border-radius:50%;border:2px solid #fff;margin:0;padding:0;' +
    'background:#1E1B4B;color:#fff;box-shadow:0 3px 10px rgba(30,27,75,.35);font-size:19px;line-height:34px;text-align:center;cursor:pointer;-webkit-tap-highlight-color:transparent;display:block;user-select:none}' +
    '#tsscDarkBtn.edge{right:8px;opacity:.92}' +
    '#tsscDarkBtn.nav{position:absolute;right:auto;bottom:auto;z-index:5}' +
    'html.tssc-dark #tsscDarkBtn{background:#0E1322;border-color:#FBBF24;box-shadow:0 0 0 3px rgba(251,191,36,.25)}' +
    /* the blinking Join Telegram button of the notes pages keeps its own yellow and white, so its dark text can always be read */
    '@keyframes tdTgBlink{0%,100%{background:#FFD400;box-shadow:0 0 0 0 rgba(255,212,0,.75)}50%{background:#FFFFFF;box-shadow:0 0 0 9px rgba(255,212,0,0)}}' +
    'html.tssc-dark .un .tgt a{color:#1A202C;animation-name:tdTgBlink}' +
    '@media print{#tsscDarkBtn{display:none}}';
  (document.head || document.documentElement).appendChild(base);

  function enable() {
    if (active) return;
    active = true;
    root.classList.add('tssc-dark');
    doAll();
    watch();
  }
  function disable() {
    if (!active) return;
    active = false;
    root.classList.remove('tssc-dark');
    if (obs) { obs.disconnect(); obs = null; }
    for (var i = done.length - 1; i >= 0; i--) {
      var d = done[i];
      try { if (d[0].getPropertyValue(d[1]) === d[4]) { if (d[2] === '') d[0].removeProperty(d[1]); else d[0].setProperty(d[1], d[2], d[3]); } } catch (e) {}
    }
    done = [];
    mine = typeof WeakMap === 'function' ? new WeakMap() : null;
    for (var n = 0; n < svgDone.length; n++) svgDone[n].__tdSvg = 0;
    svgDone = [];
    seen = typeof WeakSet === 'function' ? new WeakSet() : null;
    lastInline = typeof WeakMap === 'function' ? new WeakMap() : null;
    for (var k in cache) cache[k] = {};
  }
  function apply() {
    if (wantDark()) enable(); else disable();
    var b = document.getElementById('tsscDarkBtn');
    if (b) b.textContent = active ? '☀️' : '🌙';
    setTimeout(menuLines, 60);
  }

  if (wantDark()) {
    root.classList.add('tssc-dark');
    active = true;
    watch(); // stylesheets are worked on as the page arrives, so cards do not flash white
    doAll();
  }
  document.addEventListener('DOMContentLoaded', function () { if (active) doAll(); });
  window.addEventListener('load', function () { if (active) doAll(); });
  if (mq) {
    var onSys = function () { if (pref() === 'system') apply(); };
    if (mq.addEventListener) mq.addEventListener('change', onSys); else if (mq.addListener) mq.addListener(onSys);
  }
  window.addEventListener('storage', function (e) { if (e.key === KEY) apply(); });

  /* ---------- the 🌙 / ☀️ tab on the right edge of every page ---------- */
  function setPref(p) {
    try { localStorage.setItem(KEY, p); } catch (e) {}
    apply();
  }
  // Where it sits: just left of the page's menu button (the three lines) when one is showing; on pages
  // without one (test screens, wide screens) it is a round button on the right edge.
  var MENU = '.nav-toggle,.hamburger,.burger,.menu-btn,[class*="hamburger"],[class*="burger"],[class*="nav-toggle"],[class*="menu-toggle"]';
  var btn = null;
  // The three menu lines: whatever way a page colours them, they must show on the dark header.
  function menuLines() {
    if (!active) return;
    var l = document.querySelectorAll(MENU);
    for (var i = 0; i < l.length; i++) {
      var kids = l[i].querySelectorAll('span,i,div,b');
      for (var j = 0; j < kids.length; j++) {
        var k = kids[j], r = k.getBoundingClientRect();
        if (!r.width || r.height > 4 || k.childElementCount) continue;
        var c = parse(getComputedStyle(k).backgroundColor);
        if (c && c[3] > 0.5 && rgb2hsl(c[0], c[1], c[2])[2] < 0.45) {
          var old = k.style.getPropertyValue('background-color'), pr = k.style.getPropertyPriority('background-color');
          k.__tdKeep = 1;
          k.style.setProperty('background-color', '#E2E8F0', 'important');
          done.push([k.style, 'background-color', old, pr, k.style.getPropertyValue('background-color')]);
        }
      }
    }
  }
  function place() {
    menuLines();
    if (!btn) return;
    var ham = null, l = document.querySelectorAll(MENU);
    for (var i = 0; i < l.length; i++) {
      var r = l[i].getBoundingClientRect();
      if (l[i] !== btn && r.width > 8 && r.height > 4 && r.width < 90 && l[i].offsetParent && r.left > 60) { ham = l[i]; break; }
    }
    if (!ham) {
      if (btn.parentNode !== document.body || btn.className !== 'edge') { btn.className = 'edge'; btn.style.left = btn.style.top = ''; document.body.appendChild(btn); }
      return;
    }
    if (btn.nextSibling !== ham || btn.className !== 'nav') { btn.className = 'nav'; ham.parentNode.insertBefore(btn, ham); }
    btn.style.left = (ham.offsetLeft - 46) + 'px';
    btn.style.top = (ham.offsetTop + (ham.offsetHeight - 38) / 2) + 'px';
  }
  function addButton() {
    if (btn || window.self !== window.top || !document.body) return;
    btn = document.createElement('tssc-dark-btn'); // its own tag, so no page style for buttons or spans touches it
    btn.id = 'tsscDarkBtn';
    btn.setAttribute('role', 'button');
    btn.setAttribute('tabindex', '0');
    btn.setAttribute('aria-label', 'Dark mode on / off');
    btn.title = 'Dark mode on / off';
    btn.textContent = active ? '☀️' : '🌙';
    btn.addEventListener('click', function (e) { e.preventDefault(); e.stopPropagation(); setPref(active ? 'light' : 'dark'); });
    btn.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); setPref(active ? 'light' : 'dark'); } });
    place();
    window.addEventListener('resize', place);
    window.addEventListener('load', place);
    setTimeout(place, 1500);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', addButton); else addButton();

  window.tsscTheme = { set: setPref, get: pref, dark: function () { return active; } };
})();

/* TSSC-PYQSOL-V1 (2026-12-20) — this is the one script every page loads, so it also brings in
   /tssc-pyq-sol.js, which gives every attempted test in every list its "Solutions" and "Analysis"
   links beside Re-attempt. Not on the test screens, the dashboard / analysis pages or admin pages. */
(function () {
  try {
    if (window.__tsscPyqSol || window.self !== window.top) return;
    var p = (location.pathname.split('/').pop() || 'index.html').toLowerCase();
    if (/^(admin|content-admin|reports-admin|question-uploader|test|mock-test|chapterwise-test|pyq-chapter-test|ai-|dashboard|login|app-login|my-revision|rank|candidates)/.test(p)) return;
    window.__tsscPyqSol = 1;
    var s = document.createElement('script');
    s.type = 'module';
    s.src = '/tssc-pyq-sol.js?v=2';
    (document.head || document.documentElement).appendChild(s);
  } catch (e) {}
})();

/* TSSC-NAV-V1 (2026-12-21) — brings in /tssc-nav.js: one menu on every page (a one-line top bar on computers, the
   home page's side menu behind the three lines on phones). Not on the home page (it has its own), test screens, app
   pages, sign-in, dashboard / analysis pages, or inside the Android app. Until it arrives the old menu is hidden and
   its space kept, so the page does not jump; if it cannot load, the old menu comes back.
   To go back to the old menus everywhere: set NAV = false. */
(function () {
  var NAV = true;
  try {
    if (!NAV || window.__tsscNavLoad || window.self !== window.top) return;
    var p = (location.pathname.split('/').pop() || 'index.html').toLowerCase();
    if (/^(index|admin|content-admin|reports-admin|question-uploader|candidates|app[-.]|login|offline|dashboard|test[-.]|my-revision|rank\.|mock-test|chapterwise-test|pyq-chapter-test|ai-|tricks\.)/.test(p)) return;
    var inApp = /; wv\)|\bwv\b/.test(navigator.userAgent || '') || /[?&]app=1\b/.test(location.search) || document.documentElement.classList.contains('tssc-app') ||
      (window.matchMedia && matchMedia('(display-mode: standalone)').matches);
    try { inApp = inApp || sessionStorage.getItem('tssc_app') === '1'; } catch (e) {}
    if (inApp) return;
    window.__tsscNavLoad = 1;
    var head = document.head || document.documentElement, st = document.createElement('style'), s = document.createElement('script');
    st.id = 'tssc-nav-early';
    st.textContent = 'nav.tssc-nav,#tsscMobileMenu,body>nav.nav,body>nav.topbar,body>nav.site-nav,body>header.nav,body>header.bar,body>header.site-head{display:none!important}body>nav:has(.logo,.nav-inner,.nav-in,.main-nav){display:none!important}body:before{content:"";display:block;height:64px;background:#fff}html.tssc-dark body:before{background:#1A2033}@media print{body:before{display:none}}';
    function back() { if (st.parentNode) st.parentNode.removeChild(st); }
    s.src = '/tssc-nav.js?v=5'; s.async = true; s.onerror = back;
    head.appendChild(st); head.appendChild(s);
    setTimeout(back, 8000);
  } catch (e) {}
})();
