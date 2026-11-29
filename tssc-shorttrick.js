/* TSSC-SHORTTRICK-V1 — the "Short trick" part of a solution is shown in its own box,
   one line per step, each line starting with an arrow.

   Loaded on the test screens (mock-test*, test*, chapterwise-test, pyq-chapter-test).
   The engines and the stored solutions are not edited: this only restyles what is drawn.

   What it looks for, inside a solution (.sol-body):
     a heading that says exactly "Short trick" / "शॉर्ट ट्रिक", followed by its text.
   The text is split at sentence ends, so "A = 5. B = 4. Total = 12 hours." becomes three lines.
   Formulas (KaTeX, \( … \)) are never split.
   Fail-open: any error leaves the solution exactly as the engine drew it. */
(function () {
  'use strict';
  if (window.__tsscShortTrick) return; window.__tsscShortTrick = 1;

  var HEAD = /^(short\s*trick|शॉर्ट\s*ट्रिक|शार्ट\s*ट्रिक)\s*[:：]?$/i;
  var ABBR = /(?:\b(?:Rs|No|Nos|approx|vs|etc|i\.e|e\.g|viz|cm|km|kg|hr|hrs|min|sec|sq|cu|p\.a|a\.m|p\.m|St|Dr|Mr)|\b[A-Za-z])\.$/;

  var css =
    '.tsst{margin:2px 0 16px;border:1px solid #FCD34D;border-radius:14px;overflow:hidden;' +
      'background:#FFFBEB;box-shadow:0 2px 10px rgba(217,119,6,.10);}' +
    '.tsst-h{display:flex;align-items:center;gap:8px;padding:8px 14px;' +
      'background:linear-gradient(90deg,#FDE68A,#FEF3C7);color:#92400E;' +
      'font-weight:800;font-size:12.5px;letter-spacing:.07em;text-transform:uppercase;}' +
    '.tsst-h .tsst-ic{font-size:15px;line-height:1;}' +
    '.tsst-b{padding:10px 14px 11px;}' +
    '.tsst-r{display:flex;gap:10px;align-items:flex-start;padding:5px 0;' +
      'font-size:14px;line-height:1.65;color:#1F2937;}' +
    '.tsst-r + .tsst-r{border-top:1px dashed #FDE68A;}' +
    '.tsst-a{flex:0 0 auto;width:20px;height:20px;margin-top:2px;border-radius:50%;' +
      'background:#F59E0B;color:#fff;font-size:12px;font-weight:800;line-height:20px;text-align:center;}' +
    '.tsst-t{flex:1 1 auto;min-width:0;}' +
    '.tsst-r:last-child .tsst-t{font-weight:700;color:#92400E;}' +
    '@media(max-width:560px){.tsst-b{padding:8px 12px 9px;}.tsst-r{font-size:13.5px;}}';

  function addCss() {
    if (document.getElementById('tsst-css')) return;
    var s = document.createElement('style'); s.id = 'tsst-css'; s.textContent = css;
    (document.head || document.documentElement).appendChild(s);
  }

  function txt(el) { return (el.textContent || '').replace(/\s+/g, ' ').trim(); }

  /* split one piece of plain text at sentence ends; formulas still written as \( … \) stay whole */
  function splitText(s) {
    var parts = s.split(/(\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]|\$\$[\s\S]*?\$\$)/), out = [''], i;
    for (i = 0; i < parts.length; i++) {
      if (i % 2) { out[out.length - 1] += parts[i]; continue; }
      var re = /([.!?।])(\s+)(?=\S)/g, last = 0, m, seg = parts[i];
      while ((m = re.exec(seg))) {
        var upto = seg.slice(last, m.index + 1), next = seg.charAt(m.index + m[0].length);
        var whole = out[out.length - 1] + upto;
        if (/[a-z]/.test(next) || (m[1] === '.' && ABBR.test(whole))) continue;
        out[out.length - 1] = whole; out.push(''); last = m.index + m[0].length;
      }
      out[out.length - 1] += seg.slice(last);
    }
    return out;
  }

  /* the body nodes → an array of rows (each row = array of nodes) */
  function rowsFrom(nodes) {
    var rows = [[]], i, j;
    function cur() { return rows[rows.length - 1]; }
    for (i = 0; i < nodes.length; i++) {
      var n = nodes[i];
      if (n.nodeType === 3) {
        var bits = splitText(n.nodeValue);
        for (j = 0; j < bits.length; j++) {
          if (j > 0) rows.push([]);
          if (bits[j]) cur().push(document.createTextNode(bits[j]));
        }
      } else if (n.nodeType === 1 && /^br$/i.test(n.tagName)) {
        rows.push([]);
      } else {
        cur().push(n);
      }
    }
    return rows.filter(function (r) {
      return r.some(function (x) { return x.nodeType !== 3 || x.nodeValue.trim(); });
    });
  }

  function build(headText, bodies) {
    var nodes = [], i, k;
    for (i = 0; i < bodies.length; i++) {
      var kids = [].slice.call(bodies[i].childNodes);
      for (k = 0; k < kids.length; k++) {
        var c = kids[k];
        /* drop the leading "—" marker the old layout used */
        if (c.nodeType === 1 && /^[—–\-•]$/.test(txt(c)) && !c.querySelector('.katex')) continue;
        if (c.nodeType === 1 && /^(span)$/i.test(c.tagName) && !c.className && !c.getAttribute('style') ) {
          [].push.apply(nodes, [].slice.call(c.childNodes)); continue;
        }
        nodes.push(c);
      }
      if (i < bodies.length - 1) nodes.push(document.createElement('br'));
    }
    if (nodes.length && nodes[0].nodeType === 3) nodes[0].nodeValue = nodes[0].nodeValue.replace(/^\s*[—–\-•]\s+/, '');
    var rows = rowsFrom(nodes);
    if (!rows.length) return null;

    var box = document.createElement('div'); box.className = 'tsst'; box.setAttribute('data-tsst', '1');
    var h = document.createElement('div'); h.className = 'tsst-h';
    h.innerHTML = '<span class="tsst-ic">⚡</span><span></span>';
    h.lastChild.textContent = headText.replace(/[:：]\s*$/, '');
    var b = document.createElement('div'); b.className = 'tsst-b';
    rows.forEach(function (r) {
      var row = document.createElement('div'); row.className = 'tsst-r';
      var a = document.createElement('span'); a.className = 'tsst-a'; a.textContent = '➜';
      var t = document.createElement('span'); t.className = 'tsst-t';
      r.forEach(function (x) { t.appendChild(x); });
      row.appendChild(a); row.appendChild(t); b.appendChild(row);
    });
    box.appendChild(h); box.appendChild(b);
    return box;
  }

  function isStop(el) {
    if (!el || el.nodeType !== 1) return true;
    if (el.getAttribute('data-tsst')) return true;
    if (/^(img|table|figure|hr)$/i.test(el.tagName)) return true;
    if (/\bsol-(step|section|verdict)\b/.test(el.className || '')) return true;
    var t = txt(el);
    if (/^(Step|चरण)\s*\d+\s*[:：.]/.test(t)) return true;
    /* a heading-only block: one bold child and nothing else */
    var only = el.children.length === 1 && /^(strong|b)$/i.test(el.children[0].tagName) && txt(el.children[0]) === t;
    return only;
  }

  function scan(root) {
    if (!root || !root.querySelectorAll) return;
    var bodies = root.matches && root.matches('.sol-body') ? [root] : [].slice.call(root.querySelectorAll('.sol-body'));
    bodies.forEach(function (body) {
      var kids = [].slice.call(body.children), i;
      for (i = 0; i < kids.length; i++) {
        var hd = kids[i];
        if (hd.getAttribute('data-tsst') || !HEAD.test(txt(hd)) || hd.parentNode !== body) continue;
        var take = [], nx = hd.nextElementSibling;
        while (nx && !isStop(nx)) { take.push(nx); nx = nx.nextElementSibling; }
        if (!take.length) continue;
        var box = build(txt(hd), take);
        if (!box) continue;
        body.insertBefore(box, hd);
        body.removeChild(hd);
        take.forEach(function (x) { if (x.parentNode) x.parentNode.removeChild(x); });
      }
    });
  }

  var queued = false;
  function run() {
    queued = false;
    try { addCss(); scan(document.body); } catch (e) { /* fail-open */ }
  }
  function queue() { if (!queued) { queued = true; setTimeout(run, 0); } }

  function start() {
    queue();
    try {
      new MutationObserver(function (ms) {
        for (var i = 0; i < ms.length; i++) {
          var t = ms[i].target;
          if (t && t.closest && t.closest('.tsst')) continue;
          queue(); return;
        }
      }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['data-lang'] });
    } catch (e) { /* fail-open */ }
  }
  if (document.body) start(); else document.addEventListener('DOMContentLoaded', start);
})();
