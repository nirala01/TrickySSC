/* TSSC-PYQSOL-V1 (2026-12-20) — every attempted test in every list shows three things:
       ↻ Re-attempt   ·   📖 Solutions   ·   📊 Analysis
     Solutions → the test's own page with &review=<attemptId>  (answers + solutions, nothing re-saved)
     Analysis  → test-analysis.html?id=<attemptId>

   Loaded on every list page by tssc-dark.js (the one script all pages share) — no page or page-builder
   needs a script tag, and pages built later get it automatically. It does two jobs:

   1. ANALYSIS BESIDE SOLUTIONS (mocks, chapter tests, chapter PYQs, subject PYQs, Top Questions …).
      Those lists already add a solutions link (href carries review=<attemptId>) to an attempted test.
      For every such link this adds the matching Analysis link next to it and labels the pair alike.
      No extra reads.

   2. FULL-PAPER PYQ LISTS (ssc-cgl-pyq, ssc-chsl-pyq, ssc-gd-pyq, ssc-mts, rrb-*, up-police-* …), which
      showed only "Re-attempt". Rows there are
        <a|button class="pyq-attempt-btn" data-en="…" data-hi="…" data-pid-en="…" data-pid-hi="…">
      and get both links. The candidate's attempts are read only when a row on the page is attempted and
      its attempt id is not known yet; the ids are then kept in sessionStorage for 10 minutes.

   3. ATTEMPT LINE (TSSC-ATTLINE-V1, 2026-12-23, asked by a student): date of the attempt, marks, and the official
      cut-off, shown on every attempted row that has an Analysis link. Only the few fields needed are read, once per
      attempt: a saved mock / paper attempt never changes, so its line is kept in localStorage. Chapter tests are saved
      over the same id on every re-attempt, so those are read again after 10 minutes or on coming back from a test. */
import { getApps, getApp } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-app.js";
import { getAuth, onAuthStateChanged } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-auth.js";
import { getFirestore, collection, query, where, getDocs } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-firestore.js";

const TTL = 10 * 60 * 1000;
const LAST = {};          /* paperId -> { id, t }  newest attempt */
const SOL = {};           /* paperId -> { id, t }  newest attempt that carries saved answers */
const MISS = new Set();   /* paperIds looked up on the server and not found on this account */
let uid = null, db = null, busy = false, readOnce = false, timer = 0;

function css() {
  if (document.getElementById('tssc-pyqsol-css')) return;
  const st = document.createElement('style');
  st.id = 'tssc-pyqsol-css';
  st.textContent =
    ".tssc-sol-btn{display:inline-flex;align-items:center;justify-content:center;gap:0.3rem;text-decoration:none!important;cursor:pointer;" +
    "border-radius:9px;font-family:'Rajdhani',sans-serif;font-weight:700;font-size:0.82rem;letter-spacing:0.2px;white-space:nowrap;" +
    "padding:0.48rem 0.8rem;background:#fff;box-shadow:0 1px 4px rgba(0,0,0,0.06);-webkit-tap-highlight-color:transparent;line-height:1.2;}" +
    ".tssc-sol-btn.sol{color:#0D9488!important;border:1.5px solid #5EEAD4;}" +
    ".tssc-sol-btn.an{color:#4F46E5!important;border:1.5px solid #C7D2FE;}" +
    ".tssc-sol-btn:hover{opacity:0.85;}" +
    ".tssc-an-row{display:flex;gap:0.35rem;width:100%;box-sizing:border-box;align-items:stretch;}" +
    ".tssc-an-row>a{flex:1 1 0;min-width:0;width:auto!important;margin-top:0!important;margin-left:0!important;margin-right:0!important;" +
    "display:flex!important;align-items:center;justify-content:center;text-align:center;white-space:nowrap;}" +
    "@media (max-width:600px){.tssc-an-row>a{font-size:0.72rem!important;padding-left:0.15rem!important;padding-right:0.15rem!important;letter-spacing:0!important;}}" +
    ".tssc-sol-box{display:flex;align-items:center;gap:0.4rem;flex-shrink:0;flex-wrap:wrap;justify-content:flex-end;}" +
    "@media (max-width:600px){" +
    ".tssc-has-sol{flex-wrap:wrap!important;}" +
    ".tssc-has-sol .tssc-sol-host{width:100%!important;flex-direction:row!important;flex-wrap:wrap!important;justify-content:flex-start!important;align-items:center!important;}" +
    ".tssc-has-sol .tssc-sol-host>a,.tssc-has-sol .tssc-sol-host>button{flex:1 1 auto;justify-content:center;}" +
    ".tssc-sol-btn{font-size:0.78rem;padding:0.5rem 0.6rem;}" +
    ".tssc-has-sol .tssc-sol-host>.pyq-attempt-btn{font-size:0.78rem!important;padding:0.5rem 0.6rem!important;}" +
    "}";
  document.head.appendChild(st);
}

function note(key, a, docId) {
  if (!key || !docId) return;
  const ts = a.timestamp;
  const t = (ts && ts.toMillis) ? ts.toMillis() : (ts && ts.seconds ? ts.seconds * 1000 : (Date.parse(a.clientSubmittedAt || '') || 0));
  if (!LAST[key] || t >= LAST[key].t) LAST[key] = { id: String(docId), t: t };
  if (Array.isArray(a.answers) && a.answers.length && (!SOL[key] || t >= SOL[key].t)) SOL[key] = { id: String(docId), t: t };
}

function buttons() {
  /* subject-wise rows are left to their own page code: those attempts are saved under "<paperId>__<subject>" */
  return [...document.querySelectorAll('.pyq-attempt-btn[data-pid-en], .pyq-attempt-btn[data-pid-hi]')]
    .filter(b => !/[?&]subject=/.test((b.getAttribute('data-en') || '') + (b.getAttribute('data-hi') || '')));
}
function isDone(btn) { return /Re-attempt/i.test(btn.textContent || ''); }

function clear(btn) {
  const host = btn.parentNode; if (!host) return;
  host.querySelectorAll('.tssc-sol-btn').forEach(x => x.remove());
  const row = btn.closest('.tssc-has-sol'); if (row) row.classList.remove('tssc-has-sol');
}

function paint() {
  css();
  buttons().forEach(btn => {
    const pe = btn.getAttribute('data-pid-en'), ph = btn.getAttribute('data-pid-hi');
    if (!uid || !isDone(btn)) { clear(btn); return; }
    const se = pe && SOL[pe], sh = ph && SOL[ph];
    const s = (se && sh) ? (sh.t > se.t ? sh : se) : (se || sh);
    const le = pe && LAST[pe], lh = ph && LAST[ph];
    const l = (le && lh) ? (lh.t > le.t ? lh : le) : (le || lh);
    const url = s ? (btn.getAttribute(s === sh ? 'data-hi' : 'data-en') || '') : '';
    if (!l) { clear(btn); return; }

    /* host = the row's button group; a bare button sitting directly in the row gets its own group */
    let host = btn.parentNode;
    if (!host.classList.contains('tssc-sol-host')) {
      if (/\bpyq-(actions|btns)\b/.test(host.className || '')) host.classList.add('tssc-sol-host');
      else {
        const box = document.createElement('div');
        box.className = 'tssc-sol-box tssc-sol-host';
        host.insertBefore(box, btn); box.appendChild(btn); host = box;
      }
    }
    const row = host.closest('.pyq-row') || host.parentNode;
    if (row && row.classList) row.classList.add('tssc-has-sol');

    let a = host.querySelector('.tssc-sol-btn.sol'), b = host.querySelector('.tssc-sol-btn.an');
    if (s && url) {
      if (!a) {
        a = document.createElement('a'); a.className = 'tssc-sol-btn sol';
        a.title = 'See your answers and the step-by-step solutions';
        a.textContent = '📖 Solutions'; host.appendChild(a);
      }
      a.href = url + (url.indexOf('?') >= 0 ? '&' : '?') + 'review=' + encodeURIComponent(s.id);
    } else if (a) a.remove();
    if (!b) {
      b = document.createElement('a'); b.className = 'tssc-sol-btn an';
      b.title = 'Score, rank and section-wise analysis of your attempt';
      b.textContent = '📊 Analysis'; host.appendChild(b);
    }
    b.href = 'https://trickyssc.com/test-analysis.html?id=' + encodeURIComponent(l.id);
  });
}

/* attempted rows whose attempt id we do not have (and have not already failed to find) */
function unknown() {
  const out = [];
  buttons().forEach(btn => {
    if (!isDone(btn)) return;
    const pe = btn.getAttribute('data-pid-en'), ph = btn.getAttribute('data-pid-hi');
    if ((pe && LAST[pe]) || (ph && LAST[ph])) return;
    if ((!pe || MISS.has(pe)) && (!ph || MISS.has(ph))) return;
    out.push(pe || ph);
  });
  return out;
}

function loadCache() {
  try {
    const o = JSON.parse(sessionStorage.getItem('tssc_pyqsol_' + uid) || 'null');
    if (!o || Date.now() - (o.ts || 0) > TTL) return;
    Object.assign(LAST, o.l || {}); Object.assign(SOL, o.s || {});
    (o.n || []).forEach(x => MISS.add(x));
  } catch (e) {}
}
function saveCache() {
  try { sessionStorage.setItem('tssc_pyqsol_' + uid, JSON.stringify({ ts: Date.now(), l: LAST, s: SOL, n: [...MISS] })); } catch (e) {}
}

async function ensure(force) {
  if (!uid || !db || busy) return;
  const need = unknown();
  if (!force && (!need.length || readOnce)) { paint(); return; }
  busy = true; readOnce = true;
  try {
    const snap = await getDocs(query(collection(db, 'attempts'), where('uid', '==', uid)));
    snap.forEach(d => { const a = d.data() || {}; if (a.paperId) note(String(a.paperId), a, d.id); if (a.mockId && a.mockId !== a.paperId) note(String(a.mockId), a, d.id); });   /* TSSC-CPO-P2-V1: a mock list may use these buttons too */
    MISS.clear();
    buttons().forEach(btn => {
      if (!isDone(btn)) return;
      ['data-pid-en', 'data-pid-hi'].forEach(k => { const p = btn.getAttribute(k); if (p && !LAST[p]) MISS.add(p); });
    });
    saveCache();
  } catch (e) { console.warn('[TrickySSC] solutions links: attempts read failed:', e && e.message); }
  busy = false;
  paint();
}

/* ---- job 1: an Analysis link beside every solutions link the page itself shows ---- */
const AN_BASE = 'https://trickyssc.com/test-analysis.html?id=';
function pairAnalysis() {
  css();
  document.querySelectorAll('a[href*="review="]').forEach(src => {
    if (src.classList.contains('tssc-an') || src.classList.contains('tssc-sol-btn')) return;
    const m = /[?&]review=([^&#]+)/.exec(src.getAttribute('href') || ''); if (!m) return;
    let id = m[1]; try { id = decodeURIComponent(id); } catch (e) {}
    const href = AN_BASE + encodeURIComponent(id);
    let an = src._tsscAn;
    if (an && !an.isConnected) an = null;
    if (!an) {
      const par = src.parentNode;
      if (!par || par.querySelector('a[href*="test-analysis.html"]')) return;   /* the page already offers it */
      const block = getComputedStyle(src).display === 'block';
      const mt = getComputedStyle(src).marginTop;
      an = src.cloneNode(false);            /* same class + inline style → sits and sizes exactly like its neighbour */
      an.removeAttribute('id');
      an.classList.add('tssc-an');
      an.textContent = '📊 Analysis';
      an.title = 'Score, rank and section-wise analysis of your attempt';
      an.style.setProperty('color', '#4F46E5', 'important');
      if (parseFloat(getComputedStyle(src).borderTopWidth) > 0) an.style.borderColor = '#C7D2FE';
      if (/review solutions|view solution/i.test(src.textContent || '')) src.textContent = '📖 Solutions';
      src._tsscAn = an; an._tsscSrc = src;
      if (block) {                          /* full-width link under the button → the two share that line */
        const row = document.createElement('div');
        row.className = 'tssc-an-row';
        row.style.marginTop = mt;
        par.insertBefore(row, src);
        row.appendChild(src); row.appendChild(an);
      } else {
        src.insertAdjacentElement('afterend', an);
        /* three buttons in one row: on a phone the group drops under the test's details (same rule as job 2) */
        if (par.querySelector(':scope > .pyq-attempt-btn')) {
          const row = (par.closest && par.closest('.pyq-row')) || par.parentNode;
          par.classList.add('tssc-sol-host'); if (row && row.classList) row.classList.add('tssc-has-sol');
        }
      }
    }
    if (an.getAttribute('href') !== href) an.setAttribute('href', href);
  });
  document.querySelectorAll('a.tssc-an').forEach(an => {      /* its solutions link was taken away → so is it */
    if (an._tsscSrc && an._tsscSrc.isConnected && an._tsscSrc.parentNode === an.parentNode) return;
    const row = an.parentNode; an.remove();
    if (row && row.classList.contains('tssc-an-row')) { while (row.firstChild) row.parentNode.insertBefore(row.firstChild, row); row.remove(); }
  });
}

/* ---- job 3 (TSSC-ATTLINE-V1): "21 Dec 2026 · Marks 142/200 · Cut-off 136.83 (GEN, CGL 2025)" ---- */
/* The same official figures as CUTOFFS in dashboard.html, test-analysis.html and the app (dash/logic.dart):
   when SSC publishes a new cut-off, change it in all four. No entry = no cut-off shown. */
const CUT = {
  'ssc-cgl|tier1':  { y: 'CGL 2025', max: 200, cut: { GEN: 136.83, OBC: 130.37, EWS: 127.42, SC: 114.97, ST: 106.37 } },
  'ssc-chsl|tier1': { y: 'CHSL 2025', max: 200, cut: { GEN: 144.26, OBC: 143.83, EWS: 141.42, SC: 125.40, ST: 115.25 } },
  'ssc-cgl|tier2':  { y: 'CGL 2024 final', max: 390, cut: { GEN: 322.77, OBC: 306.28, EWS: 300.04, SC: 285.46, ST: 266.50 } },
  'ssc-gd|tier1':   { y: 'GD 2026', max: 160, cut: { GEN: 146.18, OBC: 145.56, EWS: 144.21, SC: 140.95, ST: 135.03 } }
};
const FIELDS = ['uid', 'timestamp', 'clientSubmittedAt', 'marks', 'maxMarks', 'percentage', 'total', 'exam', 'tier', 'paperId', 'mockId',
  'type', 'testKind', 'subjectStats', 'subjectMarks', 'computerMax', 'meritV', 'aic'];
let INFO = {};            /* attemptId -> { d: ms, m: marks, x: max marks, k: cut-off key or '', h: result time of a live Challenge } */
const TRIES = {};         /* attemptId -> failed reads */
let infoUid = null, infoBusy = false, freshFrom = 0;   /* chapter lines read before freshFrom are read again */
const stale = (id, o) => !/_\d{12,}$/.test(id) && (o.s || 0) < Math.max(freshFrom, Date.now() - TTL);
const infoKey = () => 'tssc_attline_' + uid;

function plain(v) {       /* Firestore REST value -> plain value */
  if (!v) return undefined;
  if ('stringValue' in v) return v.stringValue;
  if ('integerValue' in v) return Number(v.integerValue);
  if ('doubleValue' in v) return Number(v.doubleValue);
  if ('booleanValue' in v) return v.booleanValue;
  if ('timestampValue' in v) return Date.parse(v.timestampValue);
  if ('mapValue' in v) { const o = {}, f = v.mapValue.fields || {}; for (const k in f) o[k] = plain(f[k]); return o; }
  return undefined;
}
/* marks per question, only for old attempts saved without maxMarks (same table as _tsscPN in dashboard.html) */
function perQ(a, ids, tier2, paper23, old) {
  const e = String(a.exam || '');
  if (/^rrb-(ntpc|ntpc-ug|sm|group-d)$/.test(e)) return 1;
  if (e === 'ssc-cpo') return /ssc-cpo_p2/i.test(ids) ? 2 : 1;   /* TSSC-CPO-V1 · TSSC-CPO-P2-V1: Paper II is +2 */
  if (e === 'up-police-si') return 2.5;
  if (e === 'up-police-constable') return 2;
  if (old) return old === 'english' ? 1 : 2;
  if (paper23) return 2;
  if (e === 'ssc-mts') return 3;
  if (e === 'ssc-gd') return 2;
  return tier2 ? 3 : 2;
}
function lineInfo(a, docId) {
  const ids = String(a.mockId || '') + '_' + String(a.paperId || ''), tier = String(a.tier || '');
  const om = /^ssc-cgl_\d{4}_tier2_(quant|english)_/i.exec(String(a.paperId || '')), old = om ? om[1].toLowerCase() : '';
  const paper23 = /(^|_)paper[23](_|$)/i.test(ids) || /^paper[23]$/i.test(tier);
  const tier2 = tier === 'tier2' || /tier2|tier-2|tier_2/i.test(ids);
  const chapter = a.type === 'chapterwise' || a.type === 'pyq-chapter';
  const full = !chapter && a.testKind !== 'pyq-subject' && a.testKind !== 'mock-subject' && ids.indexOf('__') < 0;
  const r1 = v => Math.round(v * 10) / 10;
  let max = Number(a.maxMarks) || (parseInt(a.total) || 100) * perQ(a, ids, tier2, paper23, old);
  const has = a.marks !== undefined && a.marks !== null && a.marks !== '';
  let m = has ? (parseFloat(a.marks) || 0) : Math.round((parseFloat(a.percentage) || 0) / 100 * max);
  /* TSSC-MERIT390-V1: a CGL (390) or CHSL (360) Tier II attempt saved before Computer became qualifying only is put on 390 (tsscMeritNorm) */
  if (full && has && tier2 && !old && !paper23 && (a.exam === 'ssc-cgl' || a.exam === 'ssc-chsl') && !a.meritV) {
    const st = a.subjectStats || {}, sm = a.subjectMarks || {}, ks = Object.keys(st).length ? Object.keys(st) : Object.keys(sm);
    const k = ks.find(x => /comput|\u0915\u0902\u092a\u094d\u092f\u0942\u091f\u0930/i.test(x));
    if (k && ks.length > 1) {
      const s = st[k] || {}, c = parseInt(s.correct) || 0, w = parseInt(s.wrong) || 0, q = c + w + (parseInt(s.skip) || 0);
      const cm = sm[k] !== undefined ? (Number(sm[k]) || 0) : c * 3 - w, cx = q ? q * 3 : (Number(a.computerMax) || (a.exam === 'ssc-chsl' ? 45 : 60));
      if (max - cx > 0) { m = r1(m - cm); max -= cx; }
    }
  }
  const idT = /_(\d{12,})$/.exec(docId);
  const key = (a.exam || 'ssc-cgl') + '|' + (old ? 'tier2old' : paper23 ? 'paper' : tier2 ? 'tier2' : 'tier1');
  const c = full && CUT[key];
  const o = { d: Number(a.timestamp) || Date.parse(a.clientSubmittedAt || '') || (idT ? Number(idT[1]) : 0), m: r1(m), x: r1(max), k: c && c.max === r1(max) ? key : '' };
  if (a.aic && a.aic.live) o.h = Number(a.aic.resultAt) || (o.d + 48 * 36e5);   /* a live All India Challenge: marks stay hidden till its result */
  return o;
}
function loadInfo() {
  if (infoUid === uid) return;
  infoUid = uid; INFO = {}; Object.keys(TRIES).forEach(k => delete TRIES[k]);
  try { INFO = JSON.parse(localStorage.getItem(infoKey()) || '{}') || {}; } catch (e) { INFO = {}; }
}
function saveInfo() {
  try {
    const ks = Object.keys(INFO);
    if (ks.length > 1500) ks.sort((a, b) => INFO[a].d - INFO[b].d).slice(0, ks.length - 1200).forEach(k => delete INFO[k]);
    localStorage.setItem(infoKey(), JSON.stringify(INFO));
  } catch (e) {}
}
/* the row / card / tile of an Analysis link, and where the line goes in it */
function lineSpot(link) {
  const tile = link.closest('.tt');
  if (tile) { const d = tile.querySelector('.tt-done'); return { box: tile, after: d || tile.querySelector('.tt-n') }; }
  const card = link.closest('.mock-card');
  if (card) { const f = card.querySelector('.mc-foot'); return f ? { box: card, after: f.previousElementSibling, foot: f } : null; }
  let p = link.parentElement;
  for (let i = 0; p && p !== document.body && i < 6; i++, p = p.parentElement) {
    const pills = p.querySelectorAll('.attempt-pill');
    if (pills.length > 1) return null;
    if (pills.length === 1) return { box: p, after: pills[0].parentElement };
  }
  return null;
}
const day = ms => new Date(ms).toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' });
function lineHtml(o) {
  const parts = [];
  if (o.d) parts.push('<span>🗓 ' + day(o.d) + '</span>');
  if (o.h && Date.now() < o.h) { parts.push('<span>Result on ' + day(o.h) + '</span>'); return parts.join(''); }
  const c = o.k && CUT[o.k];
  let cat = 'GEN'; try { cat = localStorage.getItem('tssc_cat') || 'GEN'; } catch (e) {}
  if (c && !c.cut[cat]) cat = 'GEN';
  parts.push('<span>Marks <b' + (c ? ' class="' + (o.m >= c.cut[cat] ? 'up' : 'dn') + '"' : '') + '>' + o.m + '/' + o.x + '</b></span>');
  if (c) parts.push('<span title="Official ' + c.y + ' cut-off. Change your category on the Analysis page.">Cut-off <b>' + c.cut[cat] + '</b> (' + cat + ', ' + c.y + ')</span>');
  return parts.join('');
}
function lineCss() {
  if (document.getElementById('tssc-attline-css')) return;
  const st = document.createElement('style'); st.id = 'tssc-attline-css';
  st.textContent = ".tssc-attline{display:flex;flex-wrap:wrap;gap:0.1rem 0.7rem;margin-top:0.3rem;font-size:0.76rem;line-height:1.45;color:#475569;font-weight:500;text-align:left;}" +
    ".tssc-attline b{font-weight:700;color:#1A202C;}.tssc-attline b.up{color:#15803D;}.tssc-attline b.dn{color:#B91C1C;}" +
    ".mock-card .tssc-attline{margin:0 0 0.5rem;}" +
    ".tt .tssc-attline{justify-content:center;margin:0.15rem 0;font-size:0.72rem;gap:0 0.5rem;}" +
    "html.tssc-dark .tssc-attline{color:#CBD5E1;}";
  document.head.appendChild(st);
}
function paintLines() {
  const need = [], live = new Set();
  if (uid) {
    loadInfo();
    document.querySelectorAll('a.tssc-an,a.tssc-sol-btn.an,a.pyq-sol-btn.an').forEach(link => {
      const m = /[?&]id=([^&#]+)/.exec(link.getAttribute('href') || ''); if (!m) return;
      let id = m[1]; try { id = decodeURIComponent(id); } catch (e) {}
      const at = lineSpot(link); if (!at) return;
      const o = INFO[id];
      if ((!o || stale(id, o)) && (TRIES[id] || 0) < 3 && need.indexOf(id) < 0) need.push(id);
      if (!o) return;
      lineCss();
      let el = at.box.querySelector('.tssc-attline');
      if (!el) {
        el = document.createElement('div'); el.className = 'tssc-attline';
        if (at.after) at.after.insertAdjacentElement('afterend', el); else at.foot.insertAdjacentElement('beforebegin', el);
      }
      const h = lineHtml(o);
      if (el._h !== h) { el.innerHTML = h; el._h = h; }
      live.add(el);
    });
  }
  if (!need.length || !uid) document.querySelectorAll('.tssc-attline').forEach(el => { if (!live.has(el)) el.remove(); });   /* signed out, or its row is no longer attempted */
  if (need.length) readLines(need);
}
async function readLines(ids) {
  if (infoBusy) return;
  infoBusy = true;
  const me = uid;
  try {
    const part = ids.slice(0, 100);
    part.forEach(id => { TRIES[id] = (TRIES[id] || 0) + 1; });
    const app = getApp(), user = getAuth(app).currentUser;
    if (!user || user.uid !== me) return;
    const root = 'projects/' + app.options.projectId + '/databases/(default)/documents', api = 'https://firestore.googleapis.com/v1/' + root;
    const key = 'key=' + encodeURIComponent(app.options.apiKey), auth = { Authorization: 'Bearer ' + await user.getIdToken() };
    const r = await fetch(api + ':batchGet?' + key, { method: 'POST', headers: Object.assign({ 'Content-Type': 'application/json' }, auth),
      body: JSON.stringify({ documents: part.map(id => root + '/attempts/' + id), mask: { fieldPaths: FIELDS } }) });
    let docs = [];
    if (r.ok) docs = ((await r.json()) || []).map(x => x && x.found);
    else {      /* one id that is not saved yet can make the whole batch fail → one by one */
      const mask = FIELDS.map(f => '&mask.fieldPaths=' + f).join('');
      docs = await Promise.all(part.map(id => fetch(api + '/attempts/' + encodeURIComponent(id) + '?' + key + mask, { headers: auth }).then(q => q.ok ? q.json() : null).catch(() => null)));
    }
    if (uid !== me) return;
    docs.forEach(x => {
      if (!x || !x.name) return;
      const id = x.name.split('/').pop(), a = plain({ mapValue: { fields: x.fields || {} } });
      if (a.uid === me) { INFO[id] = lineInfo(a, id); INFO[id].s = Date.now(); delete TRIES[id]; }
    });
    saveInfo();
  } catch (e) { console.warn('[TrickySSC] attempt lines: read failed:', e && e.message); }
  finally { infoBusy = false; soon(); }
}

function soon() { clearTimeout(timer); timer = setTimeout(() => { pairAnalysis(); ensure(false); paintLines(); }, 120); }

let tries = 0;
function start() {
  if (!document.body) { document.addEventListener('DOMContentLoaded', start, { once: true }); return; }
  if (!tries) {
    /* lists flip rows to "Re-attempt" / add their solutions link after their own (async) attempts read, and some re-render */
    new MutationObserver(muts => {
      for (const m of muts) {
        const t = m.target.nodeType === 1 ? m.target : m.target.parentNode;
        if (m.type === 'childList' || (t && t.closest && t.closest('.pyq-attempt-btn'))) { soon(); return; }
      }
    }).observe(document.body, { childList: true, subtree: true, characterData: true });
    pairAnalysis();
  }
  /* job 2 needs the Firebase app the page's own module creates; pages without one only get job 1 */
  if (!getApps().length) { if (++tries < 40) setTimeout(start, 300); return; }
  tries = 99;
  const app = getApp();
  db = getFirestore(app);
  /* A test just finished → its attempt is newer than anything cached */
  let fresh = false;
  try { fresh = /\/(test|mock-test|chapterwise-test|pyq-chapter-test)[\w-]*\.html/i.test(new URL(document.referrer).pathname); } catch (e) {}
  onAuthStateChanged(getAuth(app), user => {
    uid = user ? user.uid : null;
    Object.keys(LAST).forEach(k => delete LAST[k]); Object.keys(SOL).forEach(k => delete SOL[k]); MISS.clear();
    readOnce = false;
    if (!uid) { paint(); paintLines(); return; }
    if (fresh) freshFrom = Date.now(); else loadCache();
    paint(); soon();
  });
  /* Back from a just-finished test (page restored from the back/forward cache) */
  window.addEventListener('pageshow', e => { if (e && e.persisted && uid) { freshFrom = Date.now(); readOnce = false; ensure(true); soon(); } });
}
start();
