/* ============================================================================
   tssc-getapp.js — the website's notes about the Android app
                                          TSSC-WEBONLY-V1 · TSSC-APPVIAWEB-V1
   ----------------------------------------------------------------------------
   While passes are sold only on trickyssc.com (flutter_app/catalog.json
   "purchaseMode": "web"):

   1. GET-THE-APP SCREEN (Android phone / tablet, any page). The page blurs behind a card: "Download the
      TrickySSC Android app", with Download and Continue with web. Not inside the app, not on a test screen or an
      admin page. "Continue with web" keeps it away for a day, "Download" for a week.
   2. BEFORE GOOGLE PLAY. Download (and any other link to the app's Play page on a phone) first shows two short
      notes: purchases are on the website only; a pass already bought opens in the app with the same login.
   3. AFTER A PURCHASE. The "Course unlocked" step of the buy popup (#mbpDoneGo, "Start practising") gets a
      second button, "Practise on App", which opens Google Play directly.

   Loaded by one script tag on every student page, and by tssc-pricing.js. Every tap that opens Google Play is
   noted (see note()).
   Switch off (when passes are sold in the app again): set ON = false below.
   ========================================================================== */
(function () {
  'use strict';
  var ON = true;
  if (!ON || window.__tsscGetApp) return;
  window.__tsscGetApp = 1;

  // PREVIEW: while LIVE is false nothing here runs for visitors. To see it on your own phone open any page with
  // ?appcard=1 (e.g. trickyssc.com/?appcard=1); it then stays on in that browser until ?appcard=0.
  // ?appcard=paid on a mock page also opens the "Course unlocked" step. Set LIVE = true to publish for everyone.
  var LIVE = false;
  var pv = (location.search.match(/[?&]appcard=(\w+)/) || [])[1] || '';
  try {
    if (pv === '0') localStorage.removeItem('tssc_getapp_preview');
    else if (pv) { localStorage.setItem('tssc_getapp_preview', '1'); localStorage.removeItem('tssc_getapp_until'); }
    if (!LIVE && localStorage.getItem('tssc_getapp_preview') !== '1') return;
  } catch (e) { if (!LIVE) return; }
  var URL_PLAY = 'https://play.google.com/store/apps/details?id=com.trickyssc.app&referrer=utm_source%3Dtrickyssc.com%26utm_medium%3Dweb-card'; // TSSC-INSTALLSRC-V1: counted as a trickyssc.com download
  var PLAY = /play\.google\.com\/store\/apps\/details\?id=com\.trickyssc\.app|market:\/\/details\?id=com\.trickyssc\.app/;
  var mobile = /Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent || '');

  // TSSC-APPVIAWEB-V1: note the tap (the page's own window.__tsscAppLink saves it for a signed-in student;
  // Google Analytics gets an app_link_click event for everyone), then open Google Play. Never waits over 0.7 s.
  function note(from) {
    try { if (window.gtag) window.gtag('event', 'app_link_click', { device: mobile ? 'phone' : 'desktop', from: from || 'link' }); } catch (e) {}
    var p = null;
    try { p = window.__tsscAppLink ? window.__tsscAppLink() : saveTap(); } catch (e) {}
    return Promise.race([Promise.resolve(p).catch(function () {}), new Promise(function (r) { setTimeout(r, 700); })]);
  }
  // Pages without their own window.__tsscAppLink (the mock pages): the same record, written through the page's
  // Firebase app. users/{uid}: appLinkAt = first tap, appLinkLast, appLinkCount. Signed-in students only.
  function saveTap() {
    var V = 'https://www.gstatic.com/firebasejs/10.7.1/';
    return Promise.all([import(V + 'firebase-app.js'), import(V + 'firebase-auth.js'), import(V + 'firebase-firestore.js')]).then(function (m) {
      var apps = m[0].getApps();
      if (!apps.length) return;
      var u = m[1].getAuth(apps[0]).currentUser;
      if (!u) return;
      var F = m[2], ref = F.doc(F.getFirestore(apps[0]), 'users', u.uid);
      return F.getDoc(ref).then(function (d) {
        var body = { appLinkLast: F.serverTimestamp(), appLinkCount: F.increment(1) };
        if (!((d.data() || {}).appLinkAt)) body.appLinkAt = F.serverTimestamp();
        return F.setDoc(ref, body, { merge: true });
      });
    }).catch(function () {});
  }
  function go(href, from) { note(from).then(function () { location.href = href; }); }

  var P = 'margin:0 0 .6rem;font-size:.93rem;line-height:1.5;color:#334155';
  var STEP = 'display:flex;gap:.6rem;align-items:flex-start;margin:0 0 .5rem;font-size:.92rem;line-height:1.45;color:#334155';
  var NUM = 'flex:0 0 1.5rem;height:1.5rem;border-radius:50%;background:#FFEDD5;color:#C2410C;font-weight:800;font-size:.82rem;display:flex;align-items:center;justify-content:center';
  function step(n, t) { return '<div style="' + STEP + '"><span style="' + NUM + '">' + n + '</span><span>' + t + '</span></div>'; }

  // phone with a download arrow (a plain drawing, not a brand mark)
  function phoneIcon(sz, c) {
    return '<svg width="' + sz + '" height="' + sz + '" viewBox="0 0 24 24" fill="none" stroke="' + c + '" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M12 7v7"/><path d="M9 11.5l3 3 3-3"/><path d="M10.5 18.5h3"/></svg>';
  }
  function noteRow(emoji, t) {
    return '<div style="display:flex;gap:.7rem;align-items:flex-start;background:#F8FAFC;border:1px solid #E2E8F0;border-radius:14px;padding:.75rem .8rem;margin:0 0 .6rem;font-size:.94rem;line-height:1.45;color:#0F172A">' +
      '<span style="font-size:1.35rem;line-height:1.2">' + emoji + '</span><span>' + t + '</span></div>';
  }
  // the two short notes shown before Google Play opens
  var NOTES =
    '<div style="font-size:1.15rem;font-weight:800;color:#0F172A;margin-bottom:.7rem">Before you download</div>' +
    noteRow('&#128179;', '<b>All purchases are on trickyssc.com only.</b> The app has no payment option.') +
    noteRow('&#9989;', '<b>Already paid?</b> Sign in to the app with the same login and your course is open.') +
    '<div style="height:.4rem"></div>';

  function show(href, kind) {
    var old = document.getElementById('tsscGetApp');
    if (old) old.remove();
    var w = document.createElement('div');
    w.id = 'tsscGetApp';
    w.setAttribute('role', 'dialog');
    w.setAttribute('aria-modal', 'true');
    w.style.cssText = 'position:fixed;inset:0;z-index:2147483000;background:rgba(15,23,42,.55);display:flex;align-items:' + (mobile ? 'flex-end' : 'center') + ';justify-content:center;font-family:inherit';
    w.innerHTML =
      '<div style="background:#fff;width:100%;max-width:460px;border-radius:' + (mobile ? '20px 20px 0 0' : '20px') + ';padding:22px 20px 18px;box-shadow:0 -10px 40px rgba(0,0,0,.25);text-align:left">' +
        NOTES +
        '<div style="display:flex;gap:.6rem">' +
          '<button type="button" data-x="0" style="flex:1;padding:.8rem;border-radius:12px;border:1.5px solid #CBD5E1;background:#fff;color:#334155;font-weight:700;font-size:.95rem;cursor:pointer">' + 'Not now' + '</button>' +
          '<button type="button" data-x="1" style="flex:1.5;padding:.8rem;border-radius:12px;border:0;background:#16A34A;color:#fff;font-weight:800;font-size:.95rem;cursor:pointer">' + 'Continue to Play Store' + '</button>' +
        '</div>' +
      '</div>';
    w.addEventListener('click', function (e) {
      var b = e.target && e.target.closest ? e.target.closest('button[data-x]') : null;
      if (!b && e.target !== w) return;
      w.remove();
      if (b && b.getAttribute('data-x') === '1') go(href, kind || 'link');
    });
    document.body.appendChild(w);
  }

  // every link to the Play listing
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var href = a.getAttribute('href') || '';
    if (!PLAY.test(href)) return;
    e.preventDefault();
    if (mobile) show(href, 'link'); else go(href, 'link'); // desktop: no note, the tap is still counted
  }, true);

  // "Practise on the app" under "Start practising" in the Course unlocked step
  function addAppButton() {
    var goBtn = document.getElementById('mbpDoneGo');
    if (!goBtn || document.getElementById('tsscAppBtn')) return;
    var b = document.createElement('button');
    b.type = 'button';
    b.id = 'tsscAppBtn';
    b.innerHTML = '<span style="display:inline-flex;vertical-align:-5px;margin-right:.4rem">' + phoneIcon(22, '#15803D') + '</span>Practise on App <span style="font-weight:700;font-size:.8rem;color:#16A34A">(Android)</span>';
    b.style.cssText = 'width:100%;margin-top:.6rem;background:#fff;color:#15803D;border:2px solid #16A34A;border-radius:11px;padding:.72rem;font-family:inherit;font-weight:800;font-size:1rem;cursor:pointer';
    b.addEventListener('click', function (e) { e.preventDefault(); e.stopPropagation(); b.disabled = true; go(URL_PLAY, 'after-purchase'); }); // paid already: straight to Google Play
    goBtn.parentNode.insertBefore(b, goBtn.nextSibling);
  }

  // ---- 1. the get-the-app screen: Android phones and tablets, outside the app ----
  var KEY = 'tssc_getapp_until';
  function inApp() {
    try {
      if (/; wv\)|\bwv\b/.test(navigator.userAgent || '')) return true;
      if (window.matchMedia && window.matchMedia('(display-mode: standalone)').matches) return true;
      if (window.sessionStorage && sessionStorage.getItem('tssc_app') === '1') return true;
    } catch (e) {}
    return /[?&]app=1\b/.test(location.search || '');
  }
  function quietPage() {
    var p = (location.pathname.split('/').pop() || 'index.html').toLowerCase();
    return /^(admin|batch-|upload|app\.html|app-|candidates|login|testcheck|solution-updater|reports-admin)/.test(p) ||
      /^(test|mock-test|chapterwise-test|pyq-chapter-test|my-revision|test-analysis)/.test(p);
  }
  function snooze(days) { try { localStorage.setItem(KEY, String(Date.now() + days * 864e5)); } catch (e) {} }
  function prompt() {
    if (!/Android/i.test(navigator.userAgent || '') || inApp() || quietPage()) return;
    try { if (Number(localStorage.getItem(KEY) || 0) > Date.now()) return; } catch (e) {}
    if (document.getElementById('tsscGetAppFull') || document.getElementById('tsscGetApp')) return;
    var w = document.createElement('div');
    w.id = 'tsscGetAppFull';
    w.setAttribute('role', 'dialog');
    w.setAttribute('aria-modal', 'true');
    w.style.cssText = 'position:fixed;inset:0;z-index:2147482999;background:rgba(15,23,42,.45);-webkit-backdrop-filter:blur(9px);backdrop-filter:blur(9px);display:flex;align-items:center;justify-content:center;padding:20px;font-family:inherit';
    w.innerHTML =
      '<div style="background:#fff;width:100%;max-width:400px;border-radius:24px;padding:26px 22px 20px;box-shadow:0 20px 60px rgba(0,0,0,.35);text-align:center">' +
        '<div style="width:76px;height:76px;margin:0 auto .8rem;border-radius:22px;background:linear-gradient(135deg,#22C55E,#15803D);display:flex;align-items:center;justify-content:center;box-shadow:0 8px 20px rgba(22,163,74,.35)">' + phoneIcon(42, '#fff') + '</div>' +
        '<div style="font-size:.78rem;font-weight:800;letter-spacing:.08em;color:#16A34A;margin-bottom:.2rem">FOR ANDROID</div>' +
        '<div style="font-size:1.35rem;font-weight:800;color:#0F172A;line-height:1.25;margin-bottom:.4rem">Download the TrickySSC Android app</div>' +
        '<p style="margin:0 0 1.1rem;font-size:.93rem;line-height:1.5;color:#475569">Mocks, PYQs and chapter tests run faster in the app. It is free.</p>' +
        '<button type="button" data-x="1" style="width:100%;padding:.9rem;border-radius:14px;border:0;background:#16A34A;color:#fff;font-weight:800;font-size:1.05rem;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:.5rem">' + phoneIcon(22, '#fff') + 'Download</button>' +
        '<button type="button" data-x="0" style="width:100%;margin-top:.6rem;padding:.8rem;border-radius:14px;border:1.5px solid #CBD5E1;background:#fff;color:#334155;font-weight:700;font-size:.98rem;cursor:pointer">Continue with web</button>' +
      '</div>';
    w.addEventListener('click', function (e) {
      var b = e.target && e.target.closest ? e.target.closest('button[data-x]') : null;
      if (!b) return;
      w.remove();
      document.documentElement.style.overflow = '';
      if (b.getAttribute('data-x') === '1') { snooze(7); show(URL_PLAY, 'prompt'); } else snooze(1);
    });
    document.documentElement.style.overflow = 'hidden';
    document.body.appendChild(w);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', prompt); else prompt();

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', addAppButton); else addAppButton();
  // preview only: ?appcard=paid shows the "Course unlocked" step of the buy popup without a payment
  if (pv === 'paid') window.addEventListener('load', function () {
    setTimeout(function () {
      var pop = document.getElementById('mockBuyPop');
      if (!pop) return;
      var full = document.getElementById('tsscGetAppFull');
      if (full) { full.remove(); document.documentElement.style.overflow = ''; }
      pop.style.display = 'flex';
      [].forEach.call(pop.querySelectorAll('.mbp-step'), function (x) { x.hidden = x.getAttribute('data-step') !== '3'; });
      [].forEach.call(pop.querySelectorAll('.mbp-dot'), function (d) { d.classList.add('on'); });
      addAppButton();
    }, 1200);
  });
  window.addEventListener('load', addAppButton);
})();
