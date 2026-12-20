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
      its attempt id is not known yet; the ids are then kept in sessionStorage for 10 minutes. */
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
    snap.forEach(d => { const a = d.data() || {}; if (a.paperId) note(String(a.paperId), a, d.id); });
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

function soon() { clearTimeout(timer); timer = setTimeout(() => { pairAnalysis(); ensure(false); }, 120); }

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
  try { fresh = /\/(test|mock-test)[\w-]*\.html/i.test(new URL(document.referrer).pathname); } catch (e) {}
  onAuthStateChanged(getAuth(app), user => {
    uid = user ? user.uid : null;
    Object.keys(LAST).forEach(k => delete LAST[k]); Object.keys(SOL).forEach(k => delete SOL[k]); MISS.clear();
    readOnce = false;
    if (!uid) { paint(); return; }
    if (!fresh) loadCache();
    paint(); soon();
  });
  /* Back from a just-finished test (page restored from the back/forward cache) */
  window.addEventListener('pageshow', e => { if (e && e.persisted && uid) { readOnce = false; ensure(true); } });
}
start();
