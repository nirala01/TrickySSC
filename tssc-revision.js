/* TSSC-REVISION-V1 — "Save for revision" on every solution of a mock / previous-year paper,
   and (TSSC-QSAVE-V1) a Save chip next to the question number during the test.

   Loaded (type="module") on the mock and PYQ test screens. The engines are not edited: when the
   solutions are drawn, a Save button is added at the end of each question's card.

   A saved question is one entry in the student's own user document, the same one the app writes:
     users/{uid}.rev.s["<paper>~<question number>"] = seconds
   <paper> is the mock / paper id without its language and without a subject suffix, so the same
   question is one entry whether it was seen in English or Hindi, in the full paper or a section test.
   The lists and the practice mock are on my-revision.html.

   Fail-open: any error leaves the page exactly as the engine drew it. */
import { getApps, getApp, initializeApp } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-app.js";
import { getFirestore, doc, getDoc, setDoc, deleteField } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-firestore.js";
import { getAuth, onAuthStateChanged } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-auth.js";

(function () {
  if (window.__tsscRevision) return; window.__tsscRevision = 1;

  let paper = '';
  try {
    const sp = new URLSearchParams(location.search);
    paper = String(sp.get('mockId') || sp.get('paperId') || '');
  } catch (e) {}
  if (!paper) return;   /* chapter tests and anything without a paper id are not on the revision lists */
  const base = paper.replace(/__.*$/, '').replace(/([_\-])(hi|en|hindi|english)$/i, '').replace(/[^A-Za-z0-9_\-]/g, '-');
  const keyOf = qn => base + '~' + qn;

  const FB_CONFIG = {
    apiKey: "AIzaSyC4kjEYEZ6Zit9su9V5xpUhMd7vLhE90zA",
    authDomain: "trickyssc-17bb3.firebaseapp.com",
    projectId: "trickyssc-17bb3",
    storageBucket: "trickyssc-17bb3.firebasestorage.app",
    messagingSenderId: "450627057220",
    appId: "1:450627057220:web:366267bf437d94f20c6e11"
  };
  let db, auth;
  try {
    const app = getApps().length ? getApp() : initializeApp(FB_CONFIG);
    db = getFirestore(app); auth = getAuth(app);
  } catch (e) { return; }

  let uid = '', saved = null;   /* saved: null until the student's list is read */
  let busy = false;

  const css =
    '.tsrv-row{display:flex;justify-content:flex-end;align-items:center;gap:10px;margin-top:10px;}' +
    '.tsrv-btn{display:inline-flex;align-items:center;gap:6px;min-height:40px;padding:0 14px;border-radius:999px;' +
      'border:1.5px solid #C2410C;background:#fff;color:#C2410C;font-family:inherit;font-weight:700;font-size:13.5px;cursor:pointer;}' +
    '.tsrv-btn svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2;stroke-linejoin:round;}' +
    '.tsrv-btn.on{background:#C2410C;color:#fff;}.tsrv-btn.on svg{fill:currentColor;}' +
    '.tsrv-btn:disabled{opacity:.6;cursor:default;}' +
    '.tsrv-link{font-size:12.5px;font-weight:700;color:#C2410C;text-decoration:none;}' +
    '.tsrv-msg{font-size:12.5px;font-weight:600;color:#B91C1C;}' +
    '.tsrv-chip{min-height:38px;}' +
    'html.tssc-dark .tsrv-btn,body.tssc-dark .tsrv-btn{background:transparent;color:#FB923C;border-color:#FB923C;}' +
    'html.tssc-dark .tsrv-btn.on,body.tssc-dark .tsrv-btn.on{background:#C2410C;color:#fff;}' +
    '#tsrvToast{position:fixed;left:50%;bottom:84px;transform:translateX(-50%);background:#1E293B;color:#fff;font-size:13.5px;font-weight:600;padding:10px 16px;border-radius:10px;box-shadow:0 6px 20px rgba(0,0,0,.25);z-index:99999;max-width:90vw;text-align:center;transition:opacity .25s;}';
  function addCss() {
    if (document.getElementById('tsrv-css')) return;
    const s = document.createElement('style'); s.id = 'tsrv-css'; s.textContent = css;
    (document.head || document.documentElement).appendChild(s);
  }

  const ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h12v18l-6-4.5L6 21z"/></svg>';
  function paint(btn) {
    const on = !!(saved && saved[keyOf(btn.getAttribute('data-qn'))]);
    btn.classList.toggle('on', on);
    btn.innerHTML = ICON + (on ? 'Saved' : (btn.classList.contains('tsrv-chip') ? 'Save' : 'Save for revision'));
    btn.setAttribute('aria-pressed', on ? 'true' : 'false');
    const link = btn.parentNode && btn.parentNode.querySelector('.tsrv-link');
    if (link) link.style.display = on ? '' : 'none';
  }
  function paintAll() { document.querySelectorAll('.tsrv-btn').forEach(paint); }

  async function toggle(btn) {
    if (busy) return;
    const chip = btn.classList.contains('tsrv-chip');
    const row = btn.parentNode, msg = chip ? null : row.querySelector('.tsrv-msg');
    const say = t => { if (msg) msg.textContent = t; else if (t) toast(t); };
    say('');
    if (!uid) { say('Log in to save questions.'); return; }
    const key = keyOf(btn.getAttribute('data-qn'));
    const on = !(saved && saved[key]);
    busy = true; btn.disabled = true;
    try {
      const now = Math.floor(Date.now() / 1000);
      await setDoc(doc(db, 'users', uid), { rev: { s: { [key]: on ? now : deleteField() } } }, { merge: true });
      saved = saved || {};
      if (on) saved[key] = now; else delete saved[key];
      if (chip) toast(on ? 'Saved to My Revision (Dashboard \u203a My Revision)' : 'Removed from Saved');
    } catch (e) {
      say('Could not save just now. Check your internet and try again.');
    }
    busy = false; btn.disabled = false;
    paintAll();
  }

  function toast(t) {
    let el = document.getElementById('tsrvToast');
    if (!el) { el = document.createElement('div'); el.id = 'tsrvToast'; document.body.appendChild(el); }
    el.textContent = t; el.style.opacity = '1'; clearTimeout(el._t); el._t = setTimeout(() => { el.style.opacity = '0'; }, 2200);
  }

  /* TSSC-QSAVE-V1 (2026-12-12): a "Save" chip next to the question number while the test is on, so a question
     can be saved before or after answering. The page tells which question is showing (__tsscResumeAdapter.curQn). */
  function chip() {
    const A = window.__tsscResumeAdapter, row = document.querySelector('.qNum-row');
    if (!row || !A || typeof A.curQn !== 'function') return;
    let btn = row.querySelector('.tsrv-chip');
    let qn = 0; try { qn = (A.review && A.review()) ? 0 : (parseInt(A.curQn(), 10) || 0); } catch (e) { qn = 0; }
    if (!qn || !uid) { if (btn) btn.style.display = 'none'; return; }
    addCss();
    if (!btn) {
      btn = document.createElement('button'); btn.type = 'button'; btn.className = 'tsrv-btn tsrv-chip';
      btn.title = 'Save this question for revision';
      btn.addEventListener('click', () => toggle(btn));
      row.appendChild(btn);
    }
    btn.style.display = '';
    if (btn.getAttribute('data-qn') !== String(qn) || !btn.innerHTML) { btn.setAttribute('data-qn', String(qn)); paint(btn); }
  }

  function dress() {
    try { chip(); } catch (e) {}
    const items = document.querySelectorAll('.review-item[data-qn]');
    if (!items.length) return;
    addCss();
    items.forEach(it => {
      if (it.querySelector('.tsrv-row')) return;
      const qn = parseInt(it.getAttribute('data-qn'), 10);
      if (!qn) return;
      const row = document.createElement('div'); row.className = 'tsrv-row';
      const msg = document.createElement('span'); msg.className = 'tsrv-msg';
      const link = document.createElement('a'); link.className = 'tsrv-link'; link.href = '/my-revision.html'; link.textContent = 'Open My Revision';
      link.style.display = 'none';
      const btn = document.createElement('button'); btn.type = 'button'; btn.className = 'tsrv-btn'; btn.setAttribute('data-qn', String(qn));
      btn.addEventListener('click', () => toggle(btn));
      row.appendChild(msg); row.appendChild(link); row.appendChild(btn);
      it.appendChild(row);
      paint(btn);
    });
  }

  let t = 0;
  function later() { clearTimeout(t); t = setTimeout(() => { try { dress(); } catch (e) {} }, 250); }
  try {
    new MutationObserver(later).observe(document.documentElement, { childList: true, subtree: true });
    later();
  } catch (e) {}

  try {
    onAuthStateChanged(auth, async u => {
      uid = u ? u.uid : ''; saved = null;
      if (!uid) { paintAll(); try { chip(); } catch (e) {} return; }
      try {
        const sn = await getDoc(doc(db, 'users', uid));
        const rev = sn.exists() ? (sn.data().rev || {}) : {};
        saved = Object.assign({}, rev.s || {});
      } catch (e) { saved = {}; }
      paintAll(); try { chip(); } catch (e) {}
    });
  } catch (e) {}
})();
