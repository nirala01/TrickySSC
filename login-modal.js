/* ============================================================================
   login-modal.js — TrickySSC in-place login popup            TSSC-LOGINMODAL-V1.1
   ----------------------------------------------------------------------------
   Include ONCE on any page (before </body> is fine):

       <script type="module" src="/login-modal.js"></script>

   After that, none of these leave the page any more — a popup opens instead:

     • any link whose href points at login.html   (intercepted automatically;
       ?next=/path on that link is honoured after login)
     • any element carrying a  data-login  attribute
           <button data-login>Login</button>
           <a data-login="/mock-test.html?mock=7">Start</a>   ← go there after login
     • from JS:
           tsscLogin.open()      → Promise<user|null>  always shows the popup
           tsscLogin.require()   → Promise<user|null>  resolves at once if already
                                                        signed in, else shows popup
           tsscLogin.user()      → current Firebase user or null
           tsscLogin.logout()    → sign out + clear tssc_user

   On success the module writes localStorage.tssc_user exactly like login.html
   does, then fires   window 'tssc:login'   with  detail:{user, method, profile}.
   Pages that already use onAuthStateChanged update on their own; pages that
   built their UI once at load can listen for 'tssc:login' and re-render.
   Dismissing the popup resolves the promise with null (never rejects).

   Uses the SAME Firebase SDK version as the rest of the site (10.7.1). If the
   page has already initialised the default app, that app is reused.
   ========================================================================== */

import { initializeApp, getApps, getApp }
  from "https://www.gstatic.com/firebasejs/10.7.1/firebase-app.js";
import { getFirestore, doc, setDoc, getDoc, getDocs, collection, query, where, serverTimestamp }
  from "https://www.gstatic.com/firebasejs/10.7.1/firebase-firestore.js";
import { getAuth, signInWithPopup, GoogleAuthProvider, signInWithCustomToken,
         updateProfile, signOut, onAuthStateChanged }
  from "https://www.gstatic.com/firebasejs/10.7.1/firebase-auth.js";

/* TSSC-OTP-V2 (2026-09-26) ───────────────────────────────────────────
   Phone OTPs are now SENT by the trickyssc-otp Cloudflare Worker (Fast2SMS
   DLT route, sender TRKSSC — live 2026-10-03) instead of Firebase's own SMS. Firebase Auth is still the
   identity: the Worker signs a custom token for the SAME uid a number always
   had, so profiles, attempts, premium status and Google login are untouched.
   Only sendOTP() / verifyOTP() and the recaptcha helpers changed. Keep these
   two constants identical to the ones in login.html. */
const TSSC_OTP_API = 'https://trickyssc-otp.nirala01.workers.dev';   // live: TSSC-OTP-V2.2, Fast2SMS DLT (TRKSSC)
const TSSC_TURNSTILE_SITEKEY = '';   // optional Cloudflare Turnstile site key (leave '' to disable)

async function tsscOtpCall(path, payload){
  let res, data;
  try{
    res = await fetch(TSSC_OTP_API + path, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) });
    data = await res.json();
  }catch(e){
    throw Object.assign(new Error('⚠️ Could not reach the OTP service. Check your connection and try again.'), { code: 'network' });
  }
  if(!res.ok || !data || !data.ok){
    throw Object.assign(new Error((data && data.message) || '⚠️ OTP service error. Please try again.'), { code: (data && data.error) || 'server_error' });
  }
  return data;
}

const FIREBASE_CONFIG = {
  apiKey:"AIzaSyC4kjEYEZ6Zit9su9V5xpUhMd7vLhE90zA",
  authDomain:"trickyssc-17bb3.firebaseapp.com",
  projectId:"trickyssc-17bb3",
  storageBucket:"trickyssc-17bb3.firebasestorage.app",
  messagingSenderId:"450627057220",
  appId:"1:450627057220:web:366267bf437d94f20c6e11"
};

const app  = getApps().length ? getApp() : initializeApp(FIREBASE_CONFIG);
const db   = getFirestore(app);
const auth = getAuth(app);
const gProvider = new GoogleAuthProvider();

/* ───────────────────────── markup + styles ───────────────────────── */

const GOOGLE_SVG = '<svg width="20" height="20" viewBox="0 0 24 24"><path fill="#4285F4" d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z"/><path fill="#34A853" d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z"/><path fill="#FBBC05" d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l2.85-2.22.81-.62z"/><path fill="#EA4335" d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z"/></svg>';

const CSS = `
#tsscLoginModal{position:fixed;inset:0;z-index:2147483000;display:none;align-items:center;justify-content:center;padding:1rem;
  background:rgba(15,23,42,.62);backdrop-filter:blur(4px);-webkit-backdrop-filter:blur(4px);
  font-family:'Hind','Segoe UI',system-ui,sans-serif;color:#1A202C;box-sizing:border-box;}
#tsscLoginModal.tlm-show{display:flex;}
#tsscLoginModal *{box-sizing:border-box;}
.tlm-card{width:100%;max-width:420px;background:#fff;border-radius:22px;box-shadow:0 24px 70px rgba(0,0,0,.28);
  overflow:hidden;position:relative;animation:tlmPop .22s ease-out;max-height:calc(100vh - 2rem);overflow-y:auto;}
@keyframes tlmPop{from{transform:translateY(14px) scale(.97);opacity:0}to{transform:none;opacity:1}}
.tlm-head{padding:1.4rem 1.6rem 1.1rem;border-bottom:1px solid #E2E8F0;background:linear-gradient(135deg,#fff9f5,#fff);}
.tlm-brand{display:flex;align-items:center;gap:.5rem;margin-bottom:.5rem;}
.tlm-brand-icon{width:30px;height:30px;border-radius:9px;background:linear-gradient(135deg,#FF6B00,#FF8C38);display:flex;align-items:center;justify-content:center;font-size:.95rem;box-shadow:0 3px 12px rgba(255,107,0,.35);}
.tlm-brand-name{font-family:'Baloo 2','Rajdhani',sans-serif;font-weight:800;font-size:1.05rem;}
.tlm-title{font-family:'Baloo 2','Rajdhani',sans-serif;font-size:1.35rem;font-weight:800;line-height:1.2;}
.tlm-sub{font-size:.85rem;color:#64748B;margin-top:.15rem;}
#tsscLoginModal.tlm-locked .tlm-close{display:none;} /* TSSC-NAMELOCK-V1 */
.tlm-close{position:absolute;top:.8rem;right:.8rem;width:34px;height:34px;border:none;border-radius:50%;background:#F1F5F9;color:#64748B;
  font-size:1.15rem;line-height:1;cursor:pointer;display:flex;align-items:center;justify-content:center;}
.tlm-close:hover{background:#E2E8F0;color:#1A202C;}
.tlm-body{padding:1.2rem 1.6rem 1.5rem;}
.tlm-tabs{display:flex;background:#F1F5F9;border-radius:10px;padding:3px;margin-bottom:1.1rem;}
.tlm-tab{flex:1;padding:.55rem;border:none;border-radius:8px;font-family:'Rajdhani',sans-serif;font-size:.9rem;font-weight:700;cursor:pointer;background:transparent;color:#64748B;transition:all .2s;}
.tlm-tab.on{background:#fff;color:#1A202C;box-shadow:0 2px 8px rgba(0,0,0,.1);}
.tlm-sec{display:none;} .tlm-sec.on{display:block;}
.tlm-msg{display:none;padding:.7rem .9rem;border-radius:10px;font-size:.86rem;font-weight:600;font-family:'Rajdhani',sans-serif;margin-bottom:.9rem;line-height:1.4;}
.tlm-msg.err{display:block;background:#FEF2F2;border:1px solid #FECACA;color:#DC2626;}
.tlm-msg.ok{display:block;background:#F0FDF4;border:1px solid #BBF7D0;color:#16A34A;}
.tlm-gbtn{width:100%;display:flex;align-items:center;justify-content:center;gap:.7rem;background:#fff;border:2px solid #E2E8F0;border-radius:12px;
  padding:.85rem 1rem;font-family:'Rajdhani',sans-serif;font-size:1rem;font-weight:700;color:#1A202C;cursor:pointer;transition:all .2s;margin-bottom:.9rem;}
.tlm-gbtn:hover{border-color:#4285F4;box-shadow:0 4px 15px rgba(66,133,244,.15);}
.tlm-gbtn:disabled{opacity:.6;cursor:not-allowed;}
.tlm-hint{text-align:center;font-size:.8rem;color:#94A3B8;font-family:'Rajdhani',sans-serif;}
.tlm-label{display:block;font-family:'Rajdhani',sans-serif;font-size:.76rem;font-weight:700;text-transform:uppercase;letter-spacing:1px;color:#64748B;margin-bottom:.45rem;}
.tlm-phonewrap{display:flex;border:2px solid #E2E8F0;border-radius:12px;overflow:hidden;margin-bottom:1rem;transition:border-color .2s;}
.tlm-phonewrap:focus-within{border-color:#FF6B00;}
.tlm-cc{padding:0 .9rem;background:#F8FAFC;font-family:'Rajdhani',sans-serif;font-size:.95rem;font-weight:700;display:flex;align-items:center;border-right:2px solid #E2E8F0;}
.tlm-phonewrap input{flex:1;min-width:0;padding:.85rem 1rem;border:none;outline:none;font-family:inherit;font-size:1rem;background:#fff;color:#1A202C;}
.tlm-input{width:100%;background:#F8FAFC;border:2px solid #E2E8F0;border-radius:12px;padding:.85rem 1rem;font-family:inherit;font-size:.95rem;color:#1A202C;outline:none;margin-bottom:1rem;}
.tlm-input:focus{border-color:#FF6B00;}
.tlm-otp{font-size:1.3rem;text-align:center;letter-spacing:.4em;}
.tlm-cta{width:100%;padding:.95rem;border:none;border-radius:12px;font-family:'Rajdhani',sans-serif;font-size:1.05rem;font-weight:700;letter-spacing:.5px;cursor:pointer;
  background:linear-gradient(135deg,#FF6B00,#FF8C38);color:#fff;box-shadow:0 4px 20px rgba(255,107,0,.35);transition:all .2s;}
.tlm-cta:hover{transform:translateY(-1px);box-shadow:0 8px 28px rgba(255,107,0,.45);}
.tlm-cta:disabled{opacity:.6;cursor:not-allowed;transform:none;}
.tlm-center{text-align:center;margin-bottom:1rem;}
.tlm-center .big{font-size:1.5rem;margin-bottom:.3rem;}
.tlm-center .t{font-family:'Rajdhani',sans-serif;font-weight:700;}
.tlm-center .s{font-size:.8rem;color:#94A3B8;margin-top:.15rem;}
.tlm-resend{text-align:center;margin-top:.75rem;font-size:.82rem;color:#94A3B8;}
.tlm-resend a{color:#FF6B00;font-weight:700;cursor:pointer;}
.tlm-step{display:none;} .tlm-step.on{display:block;}
.tlm-foot{padding:0 1.6rem 1.1rem;text-align:center;font-size:.74rem;color:#94A3B8;font-family:'Rajdhani',sans-serif;}
@media(max-width:520px){
  #tsscLoginModal{padding:0;align-items:flex-end;}
  .tlm-card{max-width:100%;border-radius:20px 20px 0 0;max-height:92vh;animation:tlmUp .25s ease-out;}
  @keyframes tlmUp{from{transform:translateY(40px);opacity:0}to{transform:none;opacity:1}}
}
`;

const HTML = `
<div class="tlm-card" role="dialog" aria-modal="true" aria-labelledby="tlmTitle">
  <button class="tlm-close" id="tlmClose" aria-label="Close">×</button>
  <div class="tlm-head">
    <div class="tlm-brand"><div class="tlm-brand-icon">⚡</div><div class="tlm-brand-name">TrickySSC</div></div>
    <div class="tlm-title" id="tlmTitle">Login to continue 👋</div>
    <div class="tlm-sub" id="tlmSub">Sign in or create your free account — you'll stay right here.</div>
  </div>
  <div class="tlm-body">
    <div class="tlm-tabs">
      <button class="tlm-tab on" id="tlmTabG" type="button">🔵 Google</button>
      <button class="tlm-tab" id="tlmTabM" type="button">📱 Mobile OTP</button>
    </div>

    <div class="tlm-sec on" id="tlmSecG">
      <div class="tlm-msg" id="tlmMsgG"></div>
      <button class="tlm-gbtn" id="tlmGBtn" type="button">${GOOGLE_SVG} Continue with Google</button>
      <p class="tlm-hint">Sign in with your Google account · Free &amp; instant</p>
    </div>

    <div class="tlm-sec" id="tlmSecM">
      <div class="tlm-msg" id="tlmMsgM"></div>

      <div class="tlm-step on" id="tlmStepPhone">
        <label class="tlm-label">📱 Mobile Number</label>
        <div class="tlm-phonewrap">
          <div class="tlm-cc">🇮🇳 +91</div>
          <input type="tel" id="tlmPhone" maxlength="10" placeholder="10-digit mobile number" inputmode="numeric" autocomplete="tel-national">
        </div>
        <button class="tlm-cta" id="tlmSendBtn" type="button">Send OTP →</button>
        <div id="tlm-recaptcha" style="margin-top:.8rem;"></div>
      </div>

      <div class="tlm-step" id="tlmStepOtp">
        <div class="tlm-center"><div class="big">📨</div>
          <div class="t">OTP sent to <span id="tlmSentTo" style="color:#FF6B00;"></span></div>
          <div class="s">Enter the 6-digit code</div></div>
        <input type="tel" id="tlmCode" maxlength="6" placeholder="Enter 6-digit OTP" class="tlm-input tlm-otp" inputmode="numeric" autocomplete="one-time-code">
        <button class="tlm-cta" id="tlmVerifyBtn" type="button">Verify OTP →</button>
        <div class="tlm-resend">Didn't receive? <a id="tlmResend">Resend OTP</a></div>
      </div>

      <div class="tlm-step" id="tlmStepName">
        <div class="tlm-center"><div class="big">✅</div>
          <div class="t">Phone verified!</div>
          <div class="s">Just tell us your name</div></div>
        <label class="tlm-label">👤 Full Name</label>
        <input type="text" id="tlmName" placeholder="Enter your full name" class="tlm-input" autocomplete="name">
        <button class="tlm-cta" id="tlmDoneBtn" type="button">Start Learning →</button>
      </div>
    </div>
  </div>
  <div class="tlm-foot">Google and Mobile OTP are separate accounts — use the method you signed up with.</div>
</div>`;

/* ───────────────────────── state ───────────────────────── */

let root = null;               // #tsscLoginModal
let pending = null;            // { resolve, next, reload }
let confirmation = null;       // Firebase ConfirmationResult
let otpPhone = '';             // '+91XXXXXXXXXX'
let pendingUser = null;        // phone user waiting for a name
let pendingGoogle = false;     // TSSC-NONAME-V1: Google user waiting for a name
let verifier = null;           // Turnstile widget id (TSSC-OTP-V2), unused when no site key
let tab = 'google';
let pendingPromise = null;
const $ = id => root.querySelector('#' + id);

/* ───────────────────────── helpers ───────────────────────── */

function safeNext(n){
  if(!n) return '';
  try{
    const u = new URL(n, location.href);
    if(u.origin !== location.origin) return '';
    return u.pathname + u.search + u.hash;
  }catch(_){ return ''; }
}
function isCurrentPage(path){
  try{ const u = new URL(path, location.href); return u.pathname === location.pathname && u.search === location.search; }
  catch(_){ return false; }
}
function msg(which, type, text){           // which: 'g' | 'm'
  const el = which === 'g' ? $('tlmMsgG') : $('tlmMsgM');
  if(!type || !text){ el.className = 'tlm-msg'; el.textContent = ''; return; }
  el.className = 'tlm-msg ' + (type === 'error' ? 'err' : 'ok');
  el.innerHTML = text;
}
function step(name){
  ['Phone','Otp','Name'].forEach(s => $('tlmStep' + s).classList.toggle('on', s === name));
  /* TSSC-NAMELOCK-V1 — on the Name step the popup cannot be dismissed:
     no ×, no backdrop click, no Escape, no tab switch. The account is
     already signed in at this point, so the only way out is a name. */
  root.classList.toggle('tlm-locked', name === 'Name');
}
function nameLocked(){
  if(!root || !root.classList.contains('tlm-locked')) return false;
  msg('m', 'error', '\u26A0\uFE0F Please enter your name to finish logging in.');
  const n = $('tlmName'); if(n){ n.focus(); }
  return true;
}
function setTab(t){
  tab = t;
  $('tlmTabG').classList.toggle('on', t === 'google');
  $('tlmTabM').classList.toggle('on', t === 'mobile');
  $('tlmSecG').classList.toggle('on', t === 'google');
  $('tlmSecM').classList.toggle('on', t === 'mobile');
  if(t === 'mobile'){ initRecaptcha(); setTimeout(() => $('tlmPhone')?.focus(), 80); }
}
function normPhone(v){
  let d = String(v == null ? '' : v).replace(/\D/g, '');
  if(d.length === 12 && d.startsWith('91')) d = d.slice(2);
  if(d.length === 11 && d.startsWith('0'))  d = d.slice(1);
  return d.length === 10 ? d : '';
}
/* TSSC-PHONEUNIQ-V1 — same rule as login.html: one number, one account.
   Throws on failure so callers fail CLOSED. */
/* phoneOwner() removed 2026-10-03 (TSSC-PHONEUNIQ-V2): the check lives in the
   trickyssc-otp Worker's /verify now. */
async function saveGoogleProfile(user){
  const ref = doc(db, 'users', user.uid);
  const snap = await getDoc(ref);
  if(!snap.exists()){
    await setDoc(ref, {
      uid: user.uid, name: user.displayName || 'Student', email: user.email || '',
      phone: user.phoneNumber || '', photoURL: user.photoURL || '',
      createdAt: serverTimestamp(), loginMethod: 'google',
      totalTests: 0, avgScore: 0, bestScore: 0,
    });
  }
}
// TSSC-OTP-V2: Firebase's reCAPTCHA is gone with Firebase SMS. If a Cloudflare
// Turnstile site key is set, an invisible widget renders into #tlm-recaptcha and
// its token is sent with /send; with no key the Worker's rate limits are the
// only bot defence (fine to start with).
function initRecaptcha(){
  if(!TSSC_TURNSTILE_SITEKEY || verifier !== null) return;
  const render = () => {
    try{
      const el = root && $('tlm-recaptcha'); if(!el || verifier !== null) return;
      verifier = turnstile.render(el, { sitekey: TSSC_TURNSTILE_SITEKEY, size: 'invisible' });
    }catch(e){ console.warn('[login-modal] turnstile init failed:', e.message); }
  };
  if(window.turnstile){ render(); return; }
  let s = document.getElementById('cf-turnstile-js');
  if(!s){
    s = document.createElement('script'); s.id = 'cf-turnstile-js'; s.async = true; s.defer = true;
    s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit';
    document.head.appendChild(s);
  }
  s.addEventListener('load', render);
}
function clearRecaptcha(){
  try{ if(verifier !== null && window.turnstile) turnstile.reset(verifier); }catch(_){}
}
async function tsscTurnstileToken(){
  if(!TSSC_TURNSTILE_SITEKEY || !window.turnstile || verifier === null) return '';
  try{
    turnstile.reset(verifier);
    return await new Promise(resolve => {
      let done = false; const finish = t => { if(!done){ done = true; resolve(t || ''); } };
      turnstile.execute(verifier, { callback: finish, 'error-callback': () => finish('') });
      setTimeout(() => finish(turnstile.getResponse(verifier) || ''), 8000);
    });
  }catch(_){ return ''; }
}
function resetForms(){
  msg('g'); msg('m');
  step('Phone');
  $('tlmPhone').value = ''; $('tlmCode').value = ''; $('tlmName').value = '';
  $('tlmSendBtn').disabled = false;  $('tlmSendBtn').textContent = 'Send OTP →';
  $('tlmVerifyBtn').disabled = false; $('tlmVerifyBtn').textContent = 'Verify OTP →';
  $('tlmDoneBtn').disabled = false;  $('tlmDoneBtn').textContent = 'Start Learning →';
  $('tlmGBtn').disabled = false;     $('tlmGBtn').innerHTML = GOOGLE_SVG + ' Continue with Google';
  confirmation = null; otpPhone = ''; pendingUser = null; pendingGoogle = false;
  root.classList.remove('tlm-locked');
  try{ $('tlmStepName').querySelector('.t').textContent = 'Phone verified!'; $('tlmStepName').querySelector('.s').textContent = 'Just tell us your name'; }catch(_){}
  clearRecaptcha();
}

/* ───────────────────────── finish / close ───────────────────────── */

function finish(user, method, profile){
  const data = {
    uid: user.uid,
    name: (profile && profile.name) || user.displayName || 'Student',
    phone: (profile && profile.phone) || user.phoneNumber || '',
    email: (profile && profile.email != null) ? profile.email : (user.email || ''),
    photoURL: user.photoURL || '',
    loginMethod: method,
  };
  localStorage.setItem('tssc_user', JSON.stringify(data));
  localStorage.removeItem('loginReturnTo');           // stale key from the old flow
  window.dispatchEvent(new CustomEvent('tssc:login', { detail: { user, method, profile: data } }));

  msg(tab === 'google' ? 'g' : 'm', 'success', '✅ Logged in! Taking you back…');
  const p = pending; pending = null;
  setTimeout(() => {
    close(true);
    if(p){
      p.resolve(user);
      if(p.next && !isCurrentPage(p.next)) location.href = p.next;
      else if(p.reload) location.reload();
    }
  }, 650);
}
function close(done){
  if(!root) return;
  root.classList.remove('tlm-show');
  document.documentElement.style.overflow = '';
  /* TSSC-NONAME-V1 — closing the modal on the name step means the account
     is signed in but nameless; sign it out so it can never roam as "Student".
     The OTP / Google sign-in can simply be repeated. */
  if(!done && pendingUser){ try{ signOut(auth); }catch(_){} }
  resetForms();
  if(!done && pending){ const p = pending; pending = null; p.resolve(null); }
}

/* ───────────────────────── flows ───────────────────────── */

async function googleLogin(){
  const btn = $('tlmGBtn');
  btn.disabled = true; btn.innerHTML = '⏳ Signing in…';
  msg('g');
  try{
    const result = await signInWithPopup(auth, gProvider);
    /* TSSC-NONAME-V1 (2026-09-24) — a Google account with no display name used
       to be saved as "Student". Ask for the name first, like the OTP flow. */
    const u = result.user;
    const dn = String(u.displayName || '').trim();
    if(!dn || dn === 'Student'){
      let stored = '';
      try{ const sn = await getDoc(doc(db, 'users', u.uid)); stored = sn.exists() ? String((sn.data() || {}).name || '').trim() : ''; }catch(_){}
      if(!stored || stored === 'Student'){
        pendingUser = u; pendingGoogle = true;
        $('tlmStepName').querySelector('.t').textContent = 'Signed in with Google!';
        $('tlmStepName').querySelector('.s').textContent = 'Your Google account has no name \u2014 just tell us your name';
        setTab('mobile'); step('Name'); msg('m');
        setTimeout(() => $('tlmName')?.focus(), 100);
        return;
      }
      try{ await updateProfile(u, { displayName: stored }); }catch(_){}
      finish(u, 'google', { name: stored });
      return;
    }
    try{ await saveGoogleProfile(u); }
    catch(e){ console.error('[login-modal] profile write failed, continuing:', e); }
    finish(u, 'google');
  }catch(e){
    btn.disabled = false; btn.innerHTML = GOOGLE_SVG + ' Continue with Google';
    if(e.code === 'auth/popup-blocked') msg('g', 'error', '⚠️ Popup blocked. Please allow popups for trickyssc.com');
    else if(e.code === 'auth/popup-closed-by-user' || e.code === 'auth/cancelled-popup-request') msg('g');
    else msg('g', 'error', 'Login failed: ' + e.message);
  }
}

async function sendOTP(){
  const phone = normPhone($('tlmPhone').value);
  const btn = $('tlmSendBtn');
  if(!phone){ msg('m', 'error', '⚠️ Enter valid 10-digit mobile number'); return; }
  btn.disabled = true; btn.textContent = '⏳ Sending OTP…'; msg('m');
  try{
    /* TSSC-OTP-V2 — the Worker sends the SMS (Fast2SMS DLT route, sender TRKSSC). */
    initRecaptcha();
    const cf_token = await tsscTurnstileToken();
    await tsscOtpCall('/send', { phone, cf_token });
    otpPhone = '+91' + phone;
    $('tlmSentTo').textContent = '+91 ' + phone;
    step('Otp');
    msg('m', 'success', '✅ OTP sent to +91 ' + phone);
    setTimeout(() => $('tlmCode')?.focus(), 100);
  }catch(e){
    btn.disabled = false; btn.textContent = 'Send OTP →';
    // The Worker already returns user-facing messages (cooldown, limits, SMS failure).
    msg('m', 'error', e.message || '⚠️ Could not send OTP. Please try again.');
  }
}

async function verifyOTP(){
  const code = $('tlmCode').value.trim();
  const btn = $('tlmVerifyBtn');
  if(code.length !== 6){ msg('m', 'error', '⚠️ Enter the 6-digit OTP'); return; }
  if(!otpPhone){ msg('m', 'error', '⚠️ Please request an OTP first.'); step('Phone'); return; }
  btn.disabled = true; btn.textContent = '⏳ Verifying…';
  try{
    /* TSSC-OTP-V2 — the Worker checks the code, looks up the Firebase account
       for this number (same uid as always, or a new one for a new number) and
       returns a custom token. From `user` onward nothing below has changed. */
    const v = await tsscOtpCall('/verify', { phone: normPhone(otpPhone), otp: code });
    const result = await signInWithCustomToken(auth, v.token);
    const user = result.user;
    let returning = false;
    try{
      const snap = await getDoc(doc(db, 'users', user.uid));
      if(snap.exists() && snap.data().name && snap.data().name !== 'Student'){
        returning = true;
        const ud = snap.data();
        if(!user.displayName){ try{ await updateProfile(user, { displayName: ud.name }); }catch(_){} }
        finish(user, 'phone', { name: ud.name, phone: otpPhone, email: ud.email || '' });
      }
    }catch(fsErr){ console.warn('[login-modal] Firestore check failed, treating as new user:', fsErr.message); }
    if(!returning){
      pendingUser = user;
      step('Name'); msg('m');
      setTimeout(() => $('tlmName')?.focus(), 100);
    }
  }catch(e){
    btn.disabled = false; btn.textContent = 'Verify OTP →';
    if(e.code === 'auth/invalid-custom-token' || e.code === 'auth/custom-token-mismatch')
      msg('m', 'error', '⚠️ Sign-in could not be completed. Please request a new OTP.');
    else msg('m', 'error', e.message || '⚠️ Verification failed. Please try again.');
  }
}

async function completeMobile(){
  const name = $('tlmName').value.trim();
  const btn = $('tlmDoneBtn');
  const user = pendingUser;
  if(name.length < 2){ msg('m', 'error', '⚠️ Please enter your full name'); return; }
  if(!user){ msg('m', 'error', '⚠️ Session lost. Please request the OTP again.'); step('Phone'); return; }
  btn.disabled = true; btn.textContent = '⏳ Saving…';

  /* TSSC-NONAME-V1 — Google user finishing the name step: no phone check. */
  if(pendingGoogle){
    try{
      await setDoc(doc(db, 'users', user.uid), {
        uid: user.uid, name, email: user.email || '', photoURL: user.photoURL || '',
        loginMethod: 'google', createdAt: serverTimestamp(),
        totalTests: 0, avgScore: 0, bestScore: 0,
      }, { merge: true });
      try{ await updateProfile(user, { displayName: name }); }catch(_){}
      pendingGoogle = false; pendingUser = null;
      finish(user, 'google', { name, email: user.email || '' });
    }catch(e){
      btn.disabled = false; btn.textContent = 'Start Learning →';
      msg('m', 'error', 'Error: ' + e.message);
    }
    return;
  }

  // TSSC-PHONEUNIQ-V2: one-number-one-account is enforced by the Worker's
  // /verify now (409 phone_taken, surfaced by verifyOTP). The old client query
  // on `users` could never pass the owner-only rules. Nothing to do here.

  try{
    await setDoc(doc(db, 'users', user.uid), {
      uid: user.uid, name, phone: otpPhone, email: '', photoURL: '',
      loginMethod: 'phone', createdAt: serverTimestamp(),
      totalTests: 0, avgScore: 0, bestScore: 0,
    }, { merge: true });
    try{ await updateProfile(user, { displayName: name }); }catch(_){}
    finish(user, 'phone', { name, phone: otpPhone, email: '' });
  }catch(e){
    btn.disabled = false; btn.textContent = 'Start Learning →';
    msg('m', 'error', 'Error: ' + e.message);
  }
}

function resendOTP(){
  step('Phone'); msg('m');
  $('tlmCode').value = '';
  $('tlmSendBtn').disabled = false; $('tlmSendBtn').textContent = 'Send OTP →';
  clearRecaptcha();   // TSSC-OTP-V2: resets Turnstile if enabled; nothing to re-create
}

/* ───────────────────────── mount / open ───────────────────────── */

function mount(){
  if(root) return;
  const style = document.createElement('style');
  style.id = 'tsscLoginModalCss'; style.textContent = CSS;
  document.head.appendChild(style);
  root = document.createElement('div');
  root.id = 'tsscLoginModal'; root.innerHTML = HTML;
  document.body.appendChild(root);

  $('tlmClose').onclick = () => { if(!nameLocked()) close(false); };
  root.addEventListener('click', e => { if(e.target === root && !nameLocked()) close(false); });
  document.addEventListener('keydown', e => { if(e.key === 'Escape' && root.classList.contains('tlm-show') && !nameLocked()) close(false); });
  $('tlmTabG').onclick = () => { if(!nameLocked()) setTab('google'); };
  $('tlmTabM').onclick = () => { if(!nameLocked()) setTab('mobile'); };
  $('tlmGBtn').onclick = googleLogin;
  $('tlmSendBtn').onclick = sendOTP;
  $('tlmVerifyBtn').onclick = verifyOTP;
  $('tlmDoneBtn').onclick = completeMobile;
  $('tlmResend').onclick = resendOTP;
  $('tlmPhone').oninput = e => { e.target.value = e.target.value.replace(/\D/g, '').slice(0, 10); };
  $('tlmCode').oninput  = e => { e.target.value = e.target.value.replace(/\D/g, '').slice(0, 6); };
  $('tlmPhone').onkeydown = e => { if(e.key === 'Enter') sendOTP(); };
  $('tlmCode').onkeydown  = e => { if(e.key === 'Enter') verifyOTP(); };
  $('tlmName').onkeydown  = e => { if(e.key === 'Enter') completeMobile(); };
}

/**
 * open({ next, reload, title, sub })
 *   next   — same-origin path to go to AFTER login (omit to stay on this page)
 *   reload — reload this page after login (for pages that only read login state at load)
 *   title / sub — override the popup heading text
 * Resolves with the Firebase user, or null if the popup is dismissed.
 */
function open(opts = {}){
  mount();
  if(pending) return pendingPromise;           // already open — reuse
  if(root && root.classList.contains('tlm-locked')) return Promise.resolve(null); // TSSC-NAMELOCK-V1
  if(opts.title) $('tlmTitle').textContent = opts.title; else $('tlmTitle').textContent = 'Login to continue 👋';
  if(opts.sub)   $('tlmSub').textContent = opts.sub;     else $('tlmSub').textContent = "Sign in or create your free account — you'll stay right here.";
  resetForms(); setTab('google');
  root.classList.add('tlm-show');
  document.documentElement.style.overflow = 'hidden';
  pendingPromise = new Promise(resolve => { pending = { resolve, next: safeNext(opts.next), reload: !!opts.reload }; });
  return pendingPromise;
}

async function require(opts = {}){
  try{ if(auth.authStateReady) await auth.authStateReady(); }catch(_){}
  if(auth.currentUser) return auth.currentUser;
  return open(opts);
}

async function logout(){
  try{ await signOut(auth); }catch(_){}
  localStorage.removeItem('tssc_user');
  window.dispatchEvent(new CustomEvent('tssc:logout'));
}

/* ─────────── intercept every "go to login.html" link / data-login ─────────── */

/* Resolve where a login click wants to go, then act. The auth check is ASYNC on
   purpose: Firebase restores an existing session from IndexedDB a few hundred ms
   after page load, so auth.currentUser is briefly null even for a signed-in user.
   Checking it synchronously would flash the popup at a logged-in (paid) user who
   clicked a stale Login button in that window. preventDefault() still happens
   synchronously, so the old page navigation never fires either way. */
async function handleLoginClick(next){
  try{ if(auth.authStateReady) await auth.authStateReady(); }catch(_){}
  const n = safeNext(next);
  if(auth.currentUser){                       // already signed in — no popup, ever
    localStorage.removeItem('loginReturnTo');
    if(n && !isCurrentPage(n)) location.href = n;
    return;
  }
  open({ next: n });
}

document.addEventListener('click', e => {
  const el = e.target.closest('a[href],[data-login]');
  if(!el) return;
  if(e.metaKey || e.ctrlKey || e.shiftKey || el.target === '_blank') return;

  if(el.hasAttribute('data-login')){
    e.preventDefault(); e.stopPropagation();
    handleLoginClick(el.getAttribute('data-login') || el.getAttribute('data-next') || '');
    return;
  }
  const href = el.getAttribute('href') || '';
  if(!/(^|\/)login\.html(\?|#|$)/i.test(href)) return;
  e.preventDefault(); e.stopPropagation();
  let next = '';
  try{
    const u = new URL(href, location.href);
    next = u.searchParams.get('next') || u.searchParams.get('return') || u.searchParams.get('redirect') || '';
  }catch(_){}
  /* TSSC-STAYHERE-V1 (2026-09-24) — after login the student stays on the page
     they are on. The old loginReturnTo stash is ignored (it could point at a
     page visited earlier) and cleared. */
  try{ localStorage.removeItem('loginReturnTo'); }catch(_){}
  handleLoginClick(next);
}, true);

/* ─────────── auth state on <html> + self-healing tssc_user ───────────
   No-flicker nav: a page marks its Login chip data-auth="out" and its
   signed-in chip data-auth="in", with this CSS in <head>:
     [data-auth]{visibility:hidden}
     html.tssc-auth-in [data-auth="in"],html.tssc-auth-out [data-auth="out"]{visibility:visible}
   Neither is shown until Firebase has actually restored the session, so a
   signed-in student never sees "Login" flash for a moment.
   The same pass rewrites localStorage.tssc_user from the real session when it
   is missing or belongs to a different uid, so pages that read that cache
   never disagree with Firebase about who is signed in. Existing richer
   records (name from Firestore, phone, etc.) are left alone. */
function markAuth(user){
  const h = document.documentElement;
  h.classList.toggle('tssc-auth-in',  !!user);
  h.classList.toggle('tssc-auth-out', !user);
  if(!user) return;
  try{
    const cur = JSON.parse(localStorage.getItem('tssc_user') || 'null');
    if(cur && cur.uid === user.uid) return;
    const prov = (user.providerData || []).map(p => p && p.providerId);
    localStorage.setItem('tssc_user', JSON.stringify({
      uid: user.uid, name: user.displayName || 'Student', phone: user.phoneNumber || '',
      email: user.email || '', photoURL: user.photoURL || '',
      loginMethod: prov.includes('phone') ? 'phone' : 'google',
    }));
  }catch(_){}
}
onAuthStateChanged(auth, markAuth);

window.tsscLogin = { open, require, close: () => close(false), user: () => auth.currentUser, logout, auth };

/* ============================================================================
   TSSC-INAPP-V1 (2026-12-05) — payment inside Telegram / Instagram / Facebook
   in-app browsers. Their built-in browsers often cannot hand off to the UPI
   app (PhonePe, GPay…), so Razorpay's window closes again and again and the
   student sees "processing" forever (a student made 11 tries this way).
   Every page that sells loads this file, so the guard lives here: when
   Razorpay's window is about to open inside such a browser, we first offer
   "Open in Chrome", with "Pay here anyway" still available. The TrickySSC
   app's own WebView is NOT matched (its user agent has none of these names).
   ========================================================================== */
(function () {
  const ua = navigator.userAgent || '';
  function inAppName() {
    if (window.TelegramWebviewProxy || window.TelegramWebview || /Telegram/i.test(ua)) return 'Telegram';
    if (/Instagram/i.test(ua)) return 'Instagram';
    if (/FBAN|FBAV|FB_IAB|FBIOS/i.test(ua)) return 'Facebook';
    if (/WhatsApp/i.test(ua)) return 'WhatsApp';
    if (/\bLine\//i.test(ua)) return 'Line';
    if (/Snapchat/i.test(ua)) return 'Snapchat';
    return '';
  }
  const app = inAppName();
  window.tsscInAppBrowser = app;
  if (!app) return;

  const isAndroid = /Android/i.test(ua);
  const isIOS = /iPhone|iPad|iPod/i.test(ua);
  let skip = false;                       // "Pay here anyway" chosen once

  function chromeUrl() {
    const u = location.href.replace(/^https?:\/\//, '');
    return 'intent://' + u + '#Intent;scheme=https;package=com.android.chrome;S.browser_fallback_url=' +
      encodeURIComponent(location.href) + ';end';
  }

  function showGuard(opts, realOpen) {
    let box = document.getElementById('tsscInappBox');
    if (box) box.remove();
    box = document.createElement('div');
    box.id = 'tsscInappBox';
    box.style.cssText = 'position:fixed;inset:0;z-index:2147483647;background:rgba(0,0,0,.6);display:flex;align-items:center;justify-content:center;padding:16px;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif';
    const howTo = isIOS
      ? 'Tap <b>⋯</b> or the share icon, then <b>Open in Safari</b>.'
      : 'Tap <b>⋮</b> (top right), then <b>Open in browser</b> / <b>Open in Chrome</b>.';
    box.innerHTML =
      '<div style="background:#fff;color:#1a1a1a;max-width:380px;width:100%;border-radius:16px;padding:20px 18px;box-shadow:0 10px 40px rgba(0,0,0,.3)">' +
        '<div style="font-size:34px;line-height:1;margin-bottom:8px">⚠️</div>' +
        '<div style="font-weight:700;font-size:18px;margin-bottom:6px">Open in ' + (isIOS ? 'Safari' : 'Chrome') + ' to pay</div>' +
        '<div style="font-size:14px;line-height:1.5;color:#444;margin-bottom:6px">You are inside <b>' + app + '</b>’s browser. UPI apps (PhonePe, GPay, Paytm) often do not open from here, so the payment gets stuck.</div>' +
        '<div style="font-size:14px;line-height:1.5;color:#444;margin-bottom:6px">' + app + ' ke browser me UPI payment atak jata hai — please ' + (isIOS ? 'Safari' : 'Chrome') + ' me kholo. No money has been taken.</div>' +
        '<div style="font-size:13px;line-height:1.5;color:#666;margin-bottom:14px">' + howTo + ' Then sign in with the same number/Google account and buy again.</div>' +
        (isAndroid ? '<button type="button" data-k="chrome" style="display:block;width:100%;padding:13px;border:0;border-radius:10px;background:#FF6B00;color:#fff;font-weight:700;font-size:15px;margin-bottom:8px">Open in Chrome</button>' : '') +
        '<button type="button" data-k="copy" style="display:block;width:100%;padding:12px;border:1px solid #FF6B00;border-radius:10px;background:#fff;color:#FF6B00;font-weight:700;font-size:14px;margin-bottom:8px">Copy page link</button>' +
        '<button type="button" data-k="here" style="display:block;width:100%;padding:10px;border:0;background:none;color:#777;font-size:13px;text-decoration:underline">Pay here anyway</button>' +
        '<button type="button" data-k="close" style="display:block;width:100%;padding:8px;border:0;background:none;color:#999;font-size:13px">Cancel</button>' +
      '</div>';
    document.body.appendChild(box);

    function dismiss(note) {
      box.remove();
      try { opts && opts.modal && typeof opts.modal.ondismiss === 'function' && opts.modal.ondismiss(); } catch (_) {}
      try { window.tsscRecordFailure && window.tsscRecordFailure('inapp', note); } catch (_) {}
    }
    box.addEventListener('click', function (e) {
      const k = e.target && e.target.getAttribute && e.target.getAttribute('data-k');
      if (!k) return;
      if (k === 'chrome') {
        dismiss('In ' + app + ' browser — sent to Chrome');
        location.href = chromeUrl();
      } else if (k === 'copy') {
        const done = function () { e.target.textContent = 'Link copied ✓ — paste it in ' + (isIOS ? 'Safari' : 'Chrome'); };
        try {
          navigator.clipboard.writeText(location.href).then(done, function () { prompt('Copy this link:', location.href); });
        } catch (_) { prompt('Copy this link:', location.href); }
      } else if (k === 'here') {
        skip = true;
        box.remove();
        realOpen();
      } else if (k === 'close') {
        dismiss('In ' + app + ' browser — cancelled at Open-in-Chrome notice');
      }
    });
  }

  function wrap(R) {
    if (!R || R.__tsscInapp) return R;
    function W(opts) {
      const inst = new R(opts);
      const realOpen = inst.open.bind(inst);
      inst.open = function () {
        if (skip) return realOpen();
        showGuard(opts, realOpen);
        return inst;
      };
      return inst;
    }
    try { Object.setPrototypeOf(W, R); } catch (_) {}
    W.prototype = R.prototype;
    W.__tsscInapp = true;
    return W;
  }

  let current = wrap(window.Razorpay);
  try {
    Object.defineProperty(window, 'Razorpay', {
      configurable: true,
      get: function () { return current; },
      set: function (v) { current = wrap(v); }
    });
  } catch (_) {}
})();
