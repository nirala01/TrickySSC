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
  var LIVE = true;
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
    // TSSC-APPBTN-AFTERPAY-V1: the same card shows "Opening secure payment…" / "Confirming your payment…" with
    // "Start practising" hidden — show this button only when "Start practising" shows (Course unlocked)
    function sync() { b.hidden = goBtn.hidden; b.style.display = goBtn.hidden ? 'none' : ''; }
    sync();
    if (window.MutationObserver) new MutationObserver(sync).observe(goBtn, { attributes: true, attributeFilter: ['hidden', 'style'] });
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
      /^(test|mock-test|chapterwise-test|pyq-chapter-test|my-revision|test-analysis)/.test(p) ||
      /(admin|uploader|cleaner|inspector|checker|translator|pipeline|-diag|^ai-|^loader|^offline)/.test(p);   // internal tools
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
  // ---- the small banner: a strip at the bottom that covers nothing important (the format Google asks for) ----
  function banner() {
    if (!/Android/i.test(navigator.userAgent || '') || inApp() || quietPage()) return;
    // shown on every page, every time it is opened (like the Telegram and YouTube buttons): the x closes it for
    // this page view only, and nothing is remembered
    if (document.getElementById('tsscGetAppBar') || document.getElementById('tsscGetAppFull')) return;
    var st = document.createElement('style');
    st.id = 'tsscGetAppBarCss';
    st.textContent =
      '#tsscGetAppBar{position:fixed;left:0;right:0;bottom:0;z-index:2147482998;overflow:hidden;border-radius:18px 18px 0 0;' +
        'background:linear-gradient(110deg,#0B1220 0%,#16233B 55%,#1E3A5F 100%);box-shadow:0 -10px 30px rgba(2,6,23,.38);' +
        'padding:13px 12px calc(12px + env(safe-area-inset-bottom));display:flex;align-items:center;gap:10px;font-family:inherit;' +
        'animation:tgaUp .5s cubic-bezier(.2,.9,.3,1.2) both}' +
      '#tsscGetAppBar:before{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:linear-gradient(90deg,#F97316,#FBBF24,#F97316)}' +
      '#tsscGetAppBar:after{content:"";position:absolute;top:0;bottom:0;width:70px;left:-90px;transform:skewX(-20deg);' +
        'background:linear-gradient(90deg,transparent,rgba(255,255,255,.16),transparent);animation:tgaShine 4.5s ease-in-out 1.2s infinite;pointer-events:none}' +
      '#tsscGetAppBar .tga-ic{flex:0 0 46px;height:46px;border-radius:13px;background:linear-gradient(135deg,#FB923C,#EA580C);display:flex;align-items:center;justify-content:center;' +
        'box-shadow:0 4px 14px rgba(249,115,22,.45);animation:tgaHop 3s ease-in-out 1s infinite}' +
      '#tsscGetAppBar .tga-t{flex:1;min-width:0}' +
      '#tsscGetAppBar .tga-h{font-weight:800;font-size:.95rem;color:#fff;line-height:1.2;white-space:nowrap;display:flex;align-items:center;gap:6px}' +
      '#tsscGetAppBar .tga-new{position:relative;font-size:.6rem;font-weight:900;letter-spacing:.06em;color:#0B1220;background:#FBBF24;border-radius:6px;padding:2px 6px;animation:tgaTwinkle 1.3s ease-in-out infinite}' +
      '#tsscGetAppBar .tga-new:before,#tsscGetAppBar .tga-new:after{content:"\\2726";position:absolute;color:#FFF7C2;text-shadow:0 0 6px #FDE68A;pointer-events:none;animation:tgaStar 1.3s ease-in-out infinite}' +
      '#tsscGetAppBar .tga-new:before{font-size:.7rem;top:-9px;right:-7px}' +
      '#tsscGetAppBar .tga-new:after{font-size:.5rem;bottom:-6px;left:-5px;animation-delay:.65s}' +
      '#tsscGetAppBar .tga-s{font-size:.76rem;color:#CBD5E1;line-height:1.3;margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}' +
      '#tsscGetAppBar .tga-go{position:relative;z-index:1;flex:0 0 auto;display:flex;align-items:center;gap:5px;padding:.66rem .9rem;border-radius:12px;border:0;' +
        'background:linear-gradient(135deg,#FB923C,#EA580C);color:#fff;font-weight:900;font-size:.92rem;cursor:pointer;animation:tgaPulse 1.8s ease-out 1.5s infinite}' +
      '#tsscGetAppBar .tga-x{position:relative;z-index:1;flex:0 0 auto;width:28px;height:28px;border-radius:50%;border:0;background:rgba(255,255,255,.12);color:#CBD5E1;font-size:1.05rem;line-height:1;cursor:pointer}' +
      '@keyframes tgaTwinkle{0%,100%{background:#FBBF24;box-shadow:0 0 0 rgba(253,224,71,0);transform:scale(1)}50%{background:#FEF08A;box-shadow:0 0 12px 3px rgba(253,224,71,.85);transform:scale(1.1)}}' +
      '@keyframes tgaStar{0%,100%{opacity:0;transform:scale(.3) rotate(0)}50%{opacity:1;transform:scale(1.15) rotate(45deg)}}' +
      '@keyframes tgaUp{from{transform:translateY(110%)}to{transform:none}}' +
      '@keyframes tgaShine{0%{left:-90px}45%,100%{left:110%}}' +
      '@keyframes tgaHop{0%,80%,100%{transform:none}86%{transform:translateY(-5px)}92%{transform:none}96%{transform:translateY(-2px)}}' +
      '@keyframes tgaPulse{0%{box-shadow:0 0 0 0 rgba(251,146,60,.65)}70%,100%{box-shadow:0 0 0 12px rgba(251,146,60,0)}}' +
      '@media (prefers-reduced-motion:reduce){#tsscGetAppBar,#tsscGetAppBar:after,#tsscGetAppBar .tga-ic,#tsscGetAppBar .tga-go,#tsscGetAppBar .tga-new,#tsscGetAppBar .tga-new:before,#tsscGetAppBar .tga-new:after{animation:none}}';
    document.head.appendChild(st);
    var w = document.createElement('div');
    w.id = 'tsscGetAppBar';
    w.innerHTML =
      '<div class="tga-ic">' + phoneIcon(27, '#fff') + '</div>' +
      '<div class="tga-t"><div class="tga-h">TrickySSC App <span class="tga-new">NEW</span></div>' +
      '<div class="tga-s">Faster mocks &middot; Free</div></div>' +
      '<button type="button" class="tga-go" data-x="1">Download <span aria-hidden="true">&#8595;</span></button>' +
      '<button type="button" class="tga-x" data-x="0" aria-label="Close">&times;</button>';
    var st2 = document.createElement('style');
    var timers = [];
    function floats() { return document.querySelectorAll('.tgf,.ytf'); }
    function tidy() {
      st.remove(); st2.remove();
      timers.forEach(clearTimeout);
      [].forEach.call(floats(), function (f) { f.style.removeProperty('left'); f.style.removeProperty('right'); f.style.translate = ''; var fa = f.querySelector('a'); if (fa) fa.style.minWidth = ''; });
    }
    w.addEventListener('click', function (e) {
      var b = e.target && e.target.closest ? e.target.closest('button[data-x]') : null;
      if (!b) return;
      w.remove(); tidy();
      if (b.getAttribute('data-x') === '1') show(URL_PLAY, 'banner');
    });
    document.body.appendChild(w);
    var h = w.offsetHeight;
    // while the strip is up, the Telegram and YouTube buttons become two matching chips in one row just above it
    st2.textContent = 'body{padding-bottom:' + (h + 12) + 'px!important}' +
      '.tgf,.ytf{bottom:' + (h + 10) + 'px!important;top:auto!important;animation:none!important}' +
      '.tgf-hop{animation:none!important}' +
      '.tgf-a,.ytf-a{height:40px!important;box-sizing:border-box!important;padding:4px 14px 4px 4px!important;gap:8px!important;border-radius:999px!important;' +
        'border:1.5px solid rgba(255,255,255,.9)!important;animation:none!important;box-shadow:0 6px 16px rgba(2,6,23,.28)!important}' +
      '.tgf-a:after{display:none!important}' +
      '.tgf-ic,.ytf-ic{flex:0 0 30px!important;width:30px!important;height:30px!important;box-shadow:none!important}' +
      '.tgf-ic svg,.ytf-ic svg{width:17px!important;height:17px!important}' +
      '.tgf-t,.ytf-t{font-size:14px!important;font-weight:800!important}' +
      '.tgf-x,.ytf-x{display:none!important}' +
      '.tgf.min .tgf-a,.ytf.min .ytf-a{padding:4px!important}';
    document.head.appendChild(st2);
    function row() {
      if (!w.isConnected) return;
      var list = [], wide = 0, y = window.innerHeight - h - 10;
      ['.tgf', '.ytf'].forEach(function (sel) {          // Telegram at the bottom, YouTube stacked above it
        var f = document.querySelector(sel);
        if (!f || !f.offsetWidth) return;
        var a = f.querySelector('a') || f;
        a.style.minWidth = '';
        list.push([f, a]);
      });
      list.forEach(function (p) { if (!p[0].classList.contains('min') && p[1].offsetWidth > wide) wide = p[1].offsetWidth; });
      list.forEach(function (p) {
        var f = p[0], a = p[1];
        f.style.setProperty('right', 'auto', 'important');
        f.style.setProperty('left', '12px', 'important');
        if (!f.classList.contains('min')) a.style.minWidth = wide + 'px';   // same width, so the two line up
        f.style.translate = '';
        var d = Math.round(y - a.getBoundingClientRect().bottom);
        if (d) f.style.translate = '0 ' + d + 'px';
        y -= a.offsetHeight + 8;
      });
    }
    [0, 500, 1200, 2500, 4000, 6000, 9000, 14000].forEach(function (ms) { timers.push(setTimeout(row, ms)); });
    window.addEventListener('resize', row);
  }
  window.__tsscGetAppBanner = banner;
  // the small banner is what visitors get; the full-screen card (prompt) is kept but not used
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', banner); else banner();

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
