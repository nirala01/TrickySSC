// trickyssc-play — Cloudflare Worker for Google Play purchases made in the TrickySSC Android app.
//
// The app sends:  POST /verify  { idToken, productId, purchaseToken, amount }
//   1. the Firebase ID token is checked            -> who is buying (uid)
//   2. the purchase is checked with Google Play    -> it is real and paid
//   3. entitlements/{uid}.modules[<pass>] is set   -> the pass opens in the app and on the website
//   4. a row is added to payments (My orders) and the purchase is consumed (so it can be renewed later)
// Google Play sends: POST /rtdn (see rtdn() below) — a payment confirmed while the app is closed opens the pass;
//   a refunded order is flagged on admin-premium.html (the pass is NOT closed automatically).
//
// One secret, set in Cloudflare (Worker -> Settings -> Variables and Secrets), never in this file:
//   GOOGLE_SA_JSON = the whole service-account JSON of the Firebase project.
// The same service account must be added in Play Console -> Users and permissions
// (permission: "View financial data, orders" + "Manage orders and subscriptions", and
// "Manage store presence" for the admin pricing -> Play products sync, TSSC-PLAYSYNC-V1),
// and the "Google Play Android Developer API" must be enabled in the Google Cloud project.

const PACKAGE = 'com.trickyssc.app';
const VALID_DAYS = 365;
// Built-in courses; catalog.json (below) adds the ones released later.
const PRODUCTS = {
  pass_ssc_cgl: { key: 'ssc-cgl-mocks', label: 'SSC CGL Mock Test Series' },
  pass_ssc_chsl: { key: 'ssc-chsl-mocks', label: 'SSC CHSL Mock Test Series' },
  pass_ssc_mts: { key: 'ssc-mts-mocks', label: 'SSC MTS Mock Test Series' },
  pass_ssc_gd: { key: 'ssc-gd-mocks', label: 'SSC GD Constable Mock Test Series' },
  pass_rrb_ntpc: { key: 'rrb-ntpc-mocks', label: 'RRB NTPC Mock Test Series' },
  pass_rrb_sm: { key: 'rrb-sm-mocks', label: 'RRB Station Master Mock Test Series' },
  pass_all_mocks: { key: 'all-mocks', label: 'All Mock Test Series' },
};
// Combos: Play product id combo_<exam>_<exam>[...] in this order, e.g. combo_ssc_cgl is not used; combo_cgl_chsl = CGL + CHSL.
const SHORT = { cgl: ['ssc-cgl-mocks', 'SSC CGL'], chsl: ['ssc-chsl-mocks', 'SSC CHSL'], mts: ['ssc-mts-mocks', 'SSC MTS'], gd: ['ssc-gd-mocks', 'SSC GD'], ntpc: ['rrb-ntpc-mocks', 'RRB NTPC'], sm: ['rrb-sm-mocks', 'RRB Station Master'] };
// Upgrade to Full Access for students who already paid (plan doc): two fixed Play products.
const UPGRADES = { upgrade_full_49: 49, upgrade_full_20: 20 };
// Keys the app never grants (Dashboard Pro is retired; every gate also accepts ssc-cgl-mocks).
const DROP = ['ssc-cgl-dashboard'];
function productOf(id) {
  if (UPGRADES[id]) return { keys: [], key: 'upgrade-full', label: 'Upgrade to Full Access (All Mocks Pass)', upgrade: true, price: UPGRADES[id] };
  const one = PRODUCTS[id];
  if (one) return { keys: [one.key], key: one.key, label: one.label };
  const m = /^combo_([a-z_]+)$/.exec(String(id || ''));
  if (!m) return null;
  const parts = m[1].split('_');
  if (parts.length < 2 || parts.length >= Object.keys(SHORT).length || new Set(parts).size !== parts.length || parts.some((x) => !SHORT[x])) return null;
  const keys = parts.map((x) => SHORT[x][0]);
  return { keys, key: keys.join('+'), label: parts.map((x) => SHORT[x][1]).join(' + ') + ' Mock Tests (Combo)', combo: true };
}
// The matching product in admin-pricing (config/pricing): p-<key> for a single pass or the All Mocks Pass,
// for a combo the live product whose mock keys are exactly these. Its grants, label and id are used,
// so the app unlocks exactly what the website does (e.g. the CGL pass also opens ssc-cgl-dashboard).
let MOCK_KEYS = ['all-mocks', ...Object.values(SHORT).map((v) => v[0])];
// The course list the app also reads (flutter_app/catalog.json in the repo). A course added there can be
// bought in the app without changing this Worker. Read at most once every 5 minutes; if it cannot be read,
// the built-in courses above are used.
const CATALOG_URLS = ['https://trickyssc.com/flutter_app/catalog.json', 'https://raw.githubusercontent.com/nirala01/TrickySSC/main/flutter_app/catalog.json'];
let catalogAt = 0;
let CAT_ORDER = [];   // TSSC-PLAYSYNC-V1: course codes in the app's order, set only when catalog.json was read
async function loadCatalog() {
  if (Date.now() - catalogAt < 300000) return;
  for (const u of CATALOG_URLS) {
    try {
      const r = await fetch(u + '?t=' + Math.floor(Date.now() / 300000));
      if (!r.ok) continue;
      const j = await r.json();
      if (!j || !Array.isArray(j.exams)) continue;
      for (const e of j.exams) {
        if (!e || e.live === false || !/^[a-z0-9]+$/.test(e.k || '') || !/^[a-z0-9-]+$/.test(e.pass || '') || e.pass === 'all-mocks') continue;
        const play = e.play || 'pass_' + e.pass.replace('-mocks', '').replace(/-/g, '_');
        if (UPGRADES[play] || play === 'pass_all_mocks' || !/^[a-z0-9_]+$/.test(play)) continue;
        PRODUCTS[play] = { key: e.pass, label: e.passName || (e.name || e.pass) + ' Mock Test Series' };
        SHORT[e.k] = [e.pass, e.name || e.pass];
      }
      MOCK_KEYS = ['all-mocks', ...Object.values(SHORT).map((v) => v[0])];
      CAT_ORDER = j.exams.filter((e) => e && /^[a-z0-9]+$/.test(e.k || '') && SHORT[e.k] && SHORT[e.k][0] === e.pass).map((e) => e.k);   // TSSC-PLAYSYNC-V1
      catalogAt = Date.now();
      return;
    } catch (e) {}
  }
}
// TSSC-SYNC-V1 (2026-12-03): admin pricing (config/pricing) as plain rows, read at most once a minute:
// [{ id, label, grants, price, live }]. Null when it cannot be read.
let pricingCache = { at: 0, list: null };
async function pricing(pid, tok) {
  if (pricingCache.list && Date.now() - pricingCache.at < 60000) return pricingCache.list;
  try {
    const d = await fsGet(pid, tok, 'config/pricing');
    const list = ((((d || {}).fields || {}).products || {}).arrayValue || {}).values;
    if (!Array.isArray(list)) return null;
    const out = list.map((v) => {
      const f = (v.mapValue || {}).fields || {};
      const pr = f.price || {};
      return {
        id: (f.id || {}).stringValue || '', label: (f.label || {}).stringValue || '',
        grants: (((f.grants || {}).arrayValue || {}).values || []).map((x) => x.stringValue).filter(Boolean),
        price: Number(pr.integerValue ?? pr.doubleValue ?? pr.stringValue ?? NaN),
        live: (f.live || {}).booleanValue !== false,
      };
    });
    pricingCache = { at: Date.now(), list: out };
    return out;
  } catch (e) { return null; }
}
async function websiteProduct(pid, tok, product) {
  for (const w of (await pricing(pid, tok)) || []) {
    if (w.id.startsWith('p-upgrade-')) continue;
    const mock = w.grants.filter((k) => MOCK_KEYS.includes(k));
    const hit = product.combo
      ? mock.length === product.keys.length && product.keys.every((k) => mock.includes(k))
      : w.id === 'p-' + product.key;
    if (hit) return { id: w.id, label: w.label, grants: w.grants, price: w.price };
  }
  return null;
}

// CORS: trickyssc.com calls /upgrade-free (the "Claim now" free Full Access button on the mock pages).
const CORS = { 'access-control-allow-origin': '*', 'access-control-allow-methods': 'POST, GET, OPTIONS', 'access-control-allow-headers': 'content-type', 'access-control-max-age': '86400' };
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json', ...CORS } });
const b64u = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const b64uText = (s) => b64u(new TextEncoder().encode(s));
const fromB64u = (s) => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), (c) => c.charCodeAt(0));

// New expiry for one course: a year from now, or a year on top of a pass still running.
// [granted]: the purchase was already recorded, so the year is not added twice when the grant is retried.
function expiryFor(ent, key, granted = false) {
  const cur = ((((((ent || {}).fields || {}).modules || {}).mapValue || {}).fields || {})[key] || {}).mapValue;
  const curExp = cur && (cur.fields.active || {}).booleanValue === true ? (expMsOf(cur.fields.expiresAt) || 0) : 0;
  if (granted && cur && (cur.fields.source || {}).stringValue === 'google-play' && curExp > Date.now() + (VALID_DAYS - 2) * 86400000) return curExp;
  return Math.max(Date.now(), curExp > Date.now() ? curExp : 0) + VALID_DAYS * 86400000;
}

// ---- Google access token from the service account (cached while the Worker stays warm)
let tokenCache = { token: '', exp: 0 };
async function accessToken(sa) {
  const now = Math.floor(Date.now() / 1000);
  if (tokenCache.token && tokenCache.exp - 60 > now) return tokenCache.token;
  const head = b64uText(JSON.stringify({ alg: 'RS256', typ: 'JWT' }));
  const claim = b64uText(JSON.stringify({
    iss: sa.client_email,
    scope: 'https://www.googleapis.com/auth/androidpublisher https://www.googleapis.com/auth/datastore',
    aud: 'https://oauth2.googleapis.com/token', iat: now, exp: now + 3600,
  }));
  const pem = sa.private_key.replace(/-----[A-Z ]+-----/g, '').replace(/\s+/g, '');
  const key = await crypto.subtle.importKey('pkcs8', Uint8Array.from(atob(pem), (c) => c.charCodeAt(0)), { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['sign']);
  const sig = b64u(await crypto.subtle.sign('RSASSA-PKCS1-v1_5', key, new TextEncoder().encode(head + '.' + claim)));
  const r = await fetch('https://oauth2.googleapis.com/token', {
    method: 'POST', headers: { 'content-type': 'application/x-www-form-urlencoded' },
    body: 'grant_type=urn%3Aietf%3Aparams%3Aoauth%3Agrant-type%3Ajwt-bearer&assertion=' + head + '.' + claim + '.' + sig,
  });
  const j = await r.json();
  if (!j.access_token) throw new Error('google-auth');
  tokenCache = { token: j.access_token, exp: now + (j.expires_in || 3600) };
  return j.access_token;
}

// ---- Firebase ID token -> uid
let jwks = { keys: [], at: 0 };
async function verifyIdToken(idToken, projectId) {
  const c = await verifyIdClaims(idToken, projectId);
  return c ? c.sub : null;
}
// The whole checked token (sub = uid, email, email_verified). TSSC-PAYTRACK-V1 uses the email for admins.
async function verifyIdClaims(idToken, projectId) {
  const [h, p, s] = String(idToken || '').split('.');
  if (!h || !p || !s) return null;
  const head = JSON.parse(new TextDecoder().decode(fromB64u(h)));
  const body = JSON.parse(new TextDecoder().decode(fromB64u(p)));
  const now = Math.floor(Date.now() / 1000);
  if (head.alg !== 'RS256' || body.aud !== projectId || body.iss !== 'https://securetoken.google.com/' + projectId) return null;
  if (!body.sub || body.exp < now || body.iat > now + 300) return null;
  if (Date.now() - jwks.at > 3600000 || !jwks.keys.find((k) => k.kid === head.kid)) {
    const r = await fetch('https://www.googleapis.com/service_accounts/v1/jwk/securetoken@system.gserviceaccount.com');
    jwks = { keys: (await r.json()).keys || [], at: Date.now() };
  }
  const jwk = jwks.keys.find((k) => k.kid === head.kid);
  if (!jwk) return null;
  const key = await crypto.subtle.importKey('jwk', jwk, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['verify']);
  const ok = await crypto.subtle.verify('RSASSA-PKCS1-v1_5', key, fromB64u(s), new TextEncoder().encode(h + '.' + p));
  return ok ? body : null;
}

// ---- TSSC-STAYIN-V3: a saved login for the app. Some phones lose Firebase's own saved login when the app is
// closed (seen on a Samsung). Google accounts come back silently; an OTP account (custom token) cannot, so the
// app keeps a signed "keep" token from /keep and swaps it at /restore for a fresh Firebase custom token.
// The keep token names one uid, lasts KEEP_DAYS (ten years) and is signed with a key only this Worker can derive.
const KEEP_DAYS = 3650; // in effect until the student signs out (the app renews it every week it is used)
const KEEP_SKIP = ['iss', 'aud', 'auth_time', 'user_id', 'sub', 'iat', 'exp', 'email', 'email_verified', 'phone_number', 'name', 'picture',
  'firebase', 'acr', 'amr', 'at_hash', 'azp', 'cnf', 'c_hash', 'jti', 'nbf', 'nonce'];
async function keepKey(sa) {
  const raw = await crypto.subtle.digest('SHA-256', new TextEncoder().encode('tssc-keep-v1|' + sa.private_key_id + '|' + sa.private_key));
  return crypto.subtle.importKey('raw', raw, { name: 'HMAC', hash: 'SHA-256' }, false, ['sign', 'verify']);
}
async function keepIssue(sa, pid, b) {
  const c = await verifyIdClaims(b.idToken, pid);
  if (!c) return json({ ok: false, error: 'sign-in' }, 401);
  let extra = {};
  for (const k of Object.keys(c)) if (!KEEP_SKIP.includes(k)) extra[k] = c[k];   // the account's own claims travel with it
  if (JSON.stringify(extra).length > 700) extra = {};
  const now = Math.floor(Date.now() / 1000);
  const body = b64uText(JSON.stringify({ v: 1, uid: c.sub, iat: now, exp: now + KEEP_DAYS * 86400, c: extra }));
  const sig = b64u(await crypto.subtle.sign('HMAC', await keepKey(sa), new TextEncoder().encode(body)));
  return json({ ok: true, keep: body + '.' + sig });
}
async function keepRestore(sa, b) {
  const [body, sig] = String(b.keep || '').split('.');
  if (!body || !sig) return json({ ok: false, error: 'bad-keep' }, 400);
  let good = false, k = null;
  try {
    good = await crypto.subtle.verify('HMAC', await keepKey(sa), fromB64u(sig), new TextEncoder().encode(body));
    k = JSON.parse(new TextDecoder().decode(fromB64u(body)));
  } catch (e) { good = false; }
  const now = Math.floor(Date.now() / 1000);
  if (!good || !k || k.v !== 1 || !k.uid || !(k.exp > now)) return json({ ok: false, error: 'bad-keep' }, 401);
  const head = b64uText(JSON.stringify({ alg: 'RS256', typ: 'JWT' }));
  const pay = { iss: sa.client_email, sub: sa.client_email, aud: 'https://identitytoolkit.googleapis.com/google.identity.identitytoolkit.v1.IdentityToolkit', iat: now, exp: now + 3600, uid: String(k.uid) };
  if (k.c && Object.keys(k.c).length) pay.claims = k.c;
  const claim = b64uText(JSON.stringify(pay));
  const pem = sa.private_key.replace(/-----[A-Z ]+-----/g, '').replace(/\s+/g, '');
  const key = await crypto.subtle.importKey('pkcs8', Uint8Array.from(atob(pem), (ch) => ch.charCodeAt(0)), { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['sign']);
  const s = b64u(await crypto.subtle.sign('RSASSA-PKCS1-v1_5', key, new TextEncoder().encode(head + '.' + claim)));
  return json({ ok: true, token: head + '.' + claim + '.' + s });
}

// ---- Firestore (REST, as the service account)
const fsBase = (pid) => `https://firestore.googleapis.com/v1/projects/${pid}/databases/(default)/documents`;
const ts = (ms) => ({ timestampValue: new Date(ms).toISOString() });
const str = (v) => ({ stringValue: String(v) });
async function fsGet(pid, tok, path) {
  const r = await fetch(`${fsBase(pid)}/${path}`, { headers: { authorization: 'Bearer ' + tok } });
  return r.status === 200 ? r.json() : null;
}
async function fsPatch(pid, tok, path, fields, mask, extra = '') {
  const q = mask.map((m) => 'updateMask.fieldPaths=' + encodeURIComponent(m)).join('&');
  const r = await fetch(`${fsBase(pid)}/${path}?${q}${extra}`, {
    method: 'PATCH', headers: { authorization: 'Bearer ' + tok, 'content-type': 'application/json' }, body: JSON.stringify({ fields }),
  });
  return r.status;
}

// ---- Upgrade to Full Access: price from the student's paid orders (plan doc)
//   until 2026-12-03 by the amount paid; now the website's rule (see quote): holds 1 course -> p-upgrade-all-1 · 2 or more -> p-upgrade-all-2 · full access -> nothing
// expiresAt as milliseconds. The website Worker (index.js) saves it as an ISO text, this Worker as a timestamp;
// both are read. NaN when the pass has no expiry date. (2026-11-18)
const expMsOf = (f) => {
  const x = f || {};
  const v = x.timestampValue ?? x.stringValue ?? (x.integerValue != null ? Number(x.integerValue) : x.doubleValue);
  if (v == null || v === '') return NaN;
  return typeof v === 'number' ? v : Date.parse(v);
};
// A pass with active:true and no expiry date (opened by hand from admin premium) counts as owned, the same as
// in the app (data.dart _active): activeExp gives NO_EXPIRY for it. (2026-11-18)
const NO_EXPIRY = 8640000000000000;
const activeExp = (ent, key) => {
  const m = ((((((ent || {}).fields || {}).modules || {}).mapValue || {}).fields || {})[key] || {}).mapValue;
  if (!m || !m.fields || (m.fields.active || {}).booleanValue !== true) return 0;
  const e = expMsOf(m.fields.expiresAt);
  if (!isFinite(e)) return NO_EXPIRY;
  return e > Date.now() ? e : 0;
};
// Every payment row of this student (payments where uid == uid), as Firestore field maps.
async function payRows(pid, tok, uid) {
  const r = await fetch(`${fsBase(pid)}:runQuery`, {
    method: 'POST', headers: { authorization: 'Bearer ' + tok, 'content-type': 'application/json' },
    body: JSON.stringify({ structuredQuery: { from: [{ collectionId: 'payments' }], where: { fieldFilter: { field: { fieldPath: 'uid' }, op: 'EQUAL', value: { stringValue: uid } } } } }),
  });
  if (r.status !== 200) return [];
  return (await r.json()).map((row) => ((row || {}).document || {}).fields).filter(Boolean);
}
function paidTotal(rows) {
  let total = 0;
  for (const f of rows) {
    if ((f.status || {}).stringValue !== 'paid' || (f.mode || {}).stringValue === 'test') continue;
    const a = f.amount || {};
    const n = Number(a.integerValue ?? a.doubleValue ?? a.stringValue ?? 0);
    if (isFinite(n) && n > 0 && n < 100000) total += n;
  }
  return total;
}
// TSSC-FULLNEW-V1 (2026-12-03): Full Access covers courses added later. A student who bought Full Access (the
// All Mocks Pass, or the upgrade to it, in the app or on the website) holds it for a year from that payment.
// Returns that Full Access order still running with the latest end date: { exp (ms), orderId }, or null.
// A refunded order does not count. Test orders count (they opened the passes too).
// TSSC-SYNC-V1: the order is judged by its product. grantedKeys is used only for an order this Worker wrote —
// a website order lists every pass the account held at that moment, so an old (run out) all-mocks there would
// make a later single-pass order look like Full Access. [fullIds] = website products that grant all-mocks.
function fullAccess(rows, fullIds = []) {
  let best = null;
  for (const f of rows) {
    if ((f.status || {}).stringValue !== 'paid' || (f.refunded || {}).booleanValue === true) continue;
    const prod = (f.productId || {}).stringValue || '', course = (f.courseId || {}).stringValue || '';
    const gw = (f.gateway || {}).stringValue || '';
    const keys = gw === 'google-play' || gw === 'free-upgrade' ? (((f.grantedKeys || {}).arrayValue || {}).values || []).map((x) => x.stringValue) : [];
    const isFull = /^upgrade_full_/.test(prod) || prod === 'pass_all_mocks' || /^p-upgrade-all/.test(course) || course === 'p-all-mocks' || course === 'upgrade-full' || keys.includes('all-mocks') || fullIds.includes(course);
    if (!isFull) continue;
    const paid = expMsOf(f.paidAt), made = expMsOf(f.createdAt);
    const start = isFinite(paid) ? paid : made;
    if (!isFinite(start)) continue;
    const exp = start + VALID_DAYS * 86400000;
    if (exp > Date.now() && (!best || exp > best.exp)) best = { exp, orderId: (f.orderId || {}).stringValue || '' };
  }
  return best;
}
// TSSC-SYNC-V1: Full Access is the all-mocks key — the same key a website Full Access order writes, and the one
// every website page and the app read as "every course, also one added later". A Full Access holder whose account
// lacks it (an upgrade bought in the app before 2026-12-03 opened each course of that day's list instead) gets it
// here, till the end of their Full Access year. Courses already running are not touched. Returns ['all-mocks'] or [].
async function openNewCourses(pid, tok, uid, ent, fa) {
  const mods = (((((ent || {}).fields || {}).modules || {}).mapValue || {}).fields) || {};
  // never written before (a key closed by hand from admin premium stays closed) ...
  if (mods['all-mocks']) return [];
  // ... and the courses that Full Access order opened are still open (not revoked)
  const alive = Object.keys(mods).some((k) => {
    const f = ((mods[k] || {}).mapValue || {}).fields || {};
    const src = (f.source || {}).stringValue || '', oid = (f.orderId || {}).stringValue || '';
    return activeExp(ent, k) > 0 && (src === 'upgrade-full' || src === 'full-access-new-course' || (fa.orderId && oid === fa.orderId));
  });
  if (!alive) return [];
  const fields = { 'all-mocks': { mapValue: { fields: { active: { booleanValue: true }, expiresAt: ts(fa.exp), source: str('full-access'), orderId: str(fa.orderId) } } } };
  const st = await fsPatch(pid, tok, `entitlements/${uid}`, { modules: { mapValue: { fields } }, updatedAt: ts(Date.now()) }, ['updatedAt', 'modules.`all-mocks`']);
  console.log('full-access-key', st);
  return st === 200 ? ['all-mocks'] : [];
}
// The keys an upgrade opens: all-mocks (TSSC-SYNC-V1 — Full Access itself, a year from the upgrade) and every
// course of today's list (one already running keeps its own date).
async function upgradeKeys(pid, tok) {
  const w = await websiteProduct(pid, tok, { key: 'all-mocks', keys: ['all-mocks'] });
  const k = ((w && w.grants) || []).filter((x) => x !== 'all-mocks' && !DROP.includes(x));
  return ['all-mocks', ...new Set([...k, ...Object.values(SHORT).map((v) => v[0])])];
}
async function quote(pid, tok, uid) {
  let ent = await fsGet(pid, tok, `entitlements/${uid}`);
  // TSSC-FULLNEW-V1: a Full Access holder first gets any course added since they paid
  const rows = await payRows(pid, tok, uid);
  const plist = (await pricing(pid, tok)) || [];
  const fa = fullAccess(rows, plist.filter((w) => w.grants.includes('all-mocks')).map((w) => w.id));
  let added = [];
  if (fa) {
    added = await openNewCourses(pid, tok, uid, ent, fa);
    if (added.length) ent = await fsGet(pid, tok, `entitlements/${uid}`);
  }
  const f = (ent || {}).fields || {};
  const allAcc = (((f.allAccess || {}).mapValue || {}).fields || {});
  const fullFlag = (allAcc.active || {}).booleanValue === true && (!isFinite(expMsOf(allAcc.expiresAt)) || expMsOf(allAcc.expiresAt) > Date.now());
  const exams = Object.values(SHORT).map((v) => v[0]);
  const owned = {}; // pass -> expiry (ms), for the "stays valid till" line; passes without an expiry date are left out
  let have = 0;
  for (const k of exams) { const e = activeExp(ent, k); if (e) { have++; if (e !== NO_EXPIRY) owned[k] = e; } }
  const full = fullFlag || activeExp(ent, 'all-mocks') > 0 || have >= exams.length;
  const paid = have > 0;
  const total = paid ? paidTotal(rows) : 0;
  // TSSC-SYNC-V1: the website's rule and the website's price — one course held: p-upgrade-all-1, two or more:
  // p-upgrade-all-2 (admin pricing). Offered in the app only when a Play product has that same price; otherwise
  // no offer here (webPrice still says what the website charges). Pricing unreadable: Rs 49 / Rs 20.
  let webPrice = null, price = null;
  if (!full && paid) {
    const tier = have >= 2 ? 2 : 1;
    const w = plist.find((x) => x.id === 'p-upgrade-all-' + tier);
    webPrice = !plist.length ? (tier === 2 ? 20 : 49) : w && w.live && w.price > 0 ? w.price : null;
    if (Object.values(UPGRADES).includes(webPrice)) price = webPrice;
  }
  const product = price === null ? null : Object.keys(UPGRADES).find((k) => UPGRADES[k] === price);
  return { ok: true, paid, full, have, total, price, webPrice, product, owned, added };
}
// Validity rule: a course already running keeps its expiry; every newly opened course gets a year from today.
async function grantUpgrade(pid, tok, uid, orderId) {
  const ent = await fsGet(pid, tok, `entitlements/${uid}`);
  const keys = await upgradeKeys(pid, tok);
  const year = Date.now() + VALID_DAYS * 86400000;
  const fields = {}, mask = ['updatedAt'], added = [];
  for (const k of keys) {
    if (activeExp(ent, k)) continue;
    fields[k] = { mapValue: { fields: { active: { booleanValue: true }, expiresAt: ts(year), source: str('upgrade-full'), orderId: str(orderId) } } };
    mask.push('modules.`' + k + '`');
    added.push(k);
  }
  if (!added.length) return { st: 200, added, year };
  const st = await fsPatch(pid, tok, `entitlements/${uid}`, { modules: { mapValue: { fields } }, updatedAt: ts(Date.now()) }, mask);
  return { st, added, year };
}

// ---- One purchase: check it with Google Play, open the pass, write the order row, consume.
// Used by /verify (the app, [uid] from the student's login) and by /rtdn (Google's own notification, [uid] null:
// the buyer is then the account id the app attached to the purchase). Returns [reply, http status]. (2026-12-03)
async function openPurchaseCore(pid, tok, uid, productId, purchaseToken, amount, ctx) {
  const product = productOf(productId);
  if (product) ctx.label = product.label;
  if (!product || purchaseToken.length < 20) return [{ ok: false, error: 'bad-request' }, 400];

  // 1. is the purchase real and paid?
  const api = `https://androidpublisher.googleapis.com/androidpublisher/v3/applications/${PACKAGE}/purchases/products/${productId}/tokens/${encodeURIComponent(purchaseToken)}`;
  const gr = await fetch(api, { headers: { authorization: 'Bearer ' + tok } });
  if (gr.status !== 200) {
    // shown in Cloudflare -> Worker -> Observability: why Google did not confirm the purchase (no secrets in it)
    console.log('play-check', productId, gr.status, (await gr.text().catch(() => '')).replace(/\s+/g, ' ').slice(0, 300));
    return [{ ok: false, error: 'not-found-at-google', status: gr.status }, 402];
  }
  const g = await gr.json();
  ctx.orderId = g.orderId || '';
  ctx.test = g.purchaseType === 0;
  if (g.purchaseState === 2) return [{ ok: false, error: 'pending' }, 202];   // e.g. cash / slow UPI: Play tells the app (and /rtdn) again when it is paid
  if (g.purchaseState !== 0) { console.log('play-check', productId, 'state', g.purchaseState); return [{ ok: false, error: 'not-paid' }, 402]; }
  if (uid && g.obfuscatedExternalAccountId && g.obfuscatedExternalAccountId !== uid) return [{ ok: false, error: 'other-account' }, 409];
  if (!uid) uid = g.obfuscatedExternalAccountId || '';
  if (!/^[A-Za-z0-9_-]{6,128}$/.test(uid)) return [{ ok: false, error: 'no-account' }, 409];
  ctx.uid = uid;

  const hash = b64u(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(purchaseToken)));
  const recPath = `play_purchases/${hash}`;
  let rec = await fsGet(pid, tok, recPath);
  const recStatus = (((rec || {}).fields || {}).status || {}).stringValue || '';

  let web = null, keys;
  if (product.upgrade) {
    if (!rec) {   // eligibility is checked once, when the purchase is first seen (a retry after the grant would read "already full")
      const q = await quote(pid, tok, uid);
      // not acknowledged -> Google refunds it automatically within 3 days
      if (q.full) return [{ ok: false, error: 'already-full' }, 409];
      if (!q.paid || q.price === null || product.price < q.price) return [{ ok: false, error: 'not-eligible', price: q.price }, 409];
    }
    keys = await upgradeKeys(pid, tok);
  } else {
    web = await websiteProduct(pid, tok, product);
    keys = [...new Set([...product.keys, ...((web && web.grants) || [])])].filter((k) => !DROP.includes(k));
  }

  // 2. one purchase unlocks one account, once
  const payPath = `payments/play_${hash}`;
  const okAmount = isFinite(amount) && amount > 0 && amount < 100000;
  let expMs;
  if (rec) {
    const f = rec.fields || {};
    if ((f.uid || {}).stringValue !== uid) return [{ ok: false, error: 'used' }, 409];
    expMs = Date.parse((f.expiresAt || {}).timestampValue);
    if (recStatus === 'granted') {
      // consume again — if the first consume failed, Play would keep saying "You already own this item"
      // and the student could never renew or buy this pass again.
      if (g.consumptionState !== 1) await fetch(api + ':consume', { method: 'POST', headers: { authorization: 'Bearer ' + tok } }).catch(() => {});
      // the pass was opened from Google's notification, which carries no price: the app fills it in now
      if (okAmount) {
        const pay = await fsGet(pid, tok, payPath);
        const pf = (pay || {}).fields || {};
        // no amount yet, or one taken from the price list (TSSC-PLAYAMT-V1): the app's price is the real one
        if (pay && (!(pf.amount || {}).doubleValue || pf.amountFrom)) await fsPatch(pid, tok, payPath, { amount: { doubleValue: amount } }, ['amount', 'amountFrom']);
      }
      ctx.expMs = expMs;
      return [{ ok: true, key: product.key, expiresAt: expMs, repeat: true }, 200];
    }
  } else {
    const ent = await fsGet(pid, tok, `entitlements/${uid}`);
    expMs = 0;
    if (product.upgrade) expMs = Date.now() + VALID_DAYS * 86400000;
    else for (const k of keys) expMs = Math.max(expMs, expiryFor(ent, k));
    const st = await fsPatch(pid, tok, recPath, {
      uid: str(uid), productId: str(productId), key: str(product.key), orderId: str(g.orderId || ''), status: str('pending'),
      expiresAt: ts(expMs), createdAt: ts(Date.now()),
    }, ['uid', 'productId', 'key', 'orderId', 'status', 'expiresAt', 'createdAt'], '&currentDocument.exists=false');
    if (st !== 200) return [{ ok: false, error: 'busy' }, 409];
  }

  // 3. open the pass (each course of a combo: renewing early adds a year on top of its own expiry)
  const entNow = await fsGet(pid, tok, `entitlements/${uid}`);
  const fields = {}, mask = ['updatedAt'];
  for (const k of keys) {
    // validity rule: a course already running keeps its own expiry. Only a course this same order opened
    // (the grant is being retried) is written again. 2026-11-18: the old check compared `!a === b`, which is
    // never true, so the upgrade moved every running course to a year from today.
    const curOrder = ((((((((entNow || {}).fields || {}).modules || {}).mapValue || {}).fields || {})[k] || {}).mapValue || { fields: {} }).fields.orderId || {}).stringValue || '';
    if (product.upgrade && activeExp(entNow, k) && !(g.orderId && curOrder === g.orderId)) continue;
    const e = product.upgrade ? expMs : keys.length === 1 ? expMs : expiryFor(entNow, k, true);
    fields[k] = { mapValue: { fields: { active: { booleanValue: true }, expiresAt: ts(e), source: str('google-play'), orderId: str(g.orderId || '') } } };
    mask.push('modules.`' + k + '`');
  }
  const st = await fsPatch(pid, tok, `entitlements/${uid}`, { modules: { mapValue: { fields } }, updatedAt: ts(Date.now()) }, mask);
  if (st !== 200) return [{ ok: false, error: 'grant-failed' }, 500];

  // 4. order row for "My orders", mark done, consume (lets the student renew next year)
  // buyer details for admin-premium.html (the website's checkout writes them from the form)
  const uf = ((await fsGet(pid, tok, `users/${uid}`)) || {}).fields || {};
  const us = k => (uf[k] || {}).stringValue || '';
  await fsPatch(pid, tok, payPath, {
    name: str(us('name')), email: str(us('email')), mobile: str(us('phone') || us('mobile')), place: str(us('place') || us('city')),
    grantedKeys: { arrayValue: { values: keys.map(str) } }, expiresAt: ts(expMs),
    mode: str(g.purchaseType === 0 ? 'test' : 'live'), platform: str('app'),
    uid: str(uid), status: str('paid'), gateway: str('google-play'), productId: str(productId), courseId: str(web && web.id ? web.id : product.key), productLabel: str(web && web.label ? web.label : product.label),
    // 2026-12-25: Google's notification carries no price. When it overlapped the app's own check it blanked the
    // amount the app had just saved (the order then showed as Rs 0), so without a price the amount is not touched.
    ...(okAmount ? { amount: { doubleValue: amount } } : {}),
    paymentId: str(g.orderId || ''), orderId: str(g.orderId || ''), paidAt: ts(Number(g.purchaseTimeMillis) || Date.now()), createdAt: ts(Date.now()),
  }, ['uid', 'status', 'gateway', 'productId', 'courseId', 'productLabel', ...(okAmount ? ['amount', 'amountFrom'] : []), 'paymentId', 'orderId', 'paidAt', 'createdAt',
      'name', 'email', 'mobile', 'place', 'grantedKeys', 'expiresAt', 'mode', 'platform']);
  // TSSC-PLAYAMT-V1 (2026-12-25): opened from Google's notification with the app closed (slow UPI): nobody sends
  // the price, so the pass's admin-pricing price is saved, marked amountFrom 'price-list'. Written only if the
  // order has not changed since it was read, so it can never replace the price the app sends; the app's price
  // replaces it whenever it comes. Not for a free promo-code order (purchaseType 1).
  const listPrice = product.upgrade ? product.price : (web && web.price);
  if (!okAmount && g.purchaseType !== 1 && listPrice > 0) {
    try {
      const pay = await fsGet(pid, tok, payPath);
      if (pay && pay.updateTime && !((pay.fields || {}).amount || {}).doubleValue) {
        await fsPatch(pid, tok, payPath, { amount: { doubleValue: listPrice }, amountFrom: str('price-list') }, ['amount', 'amountFrom'],
          '&currentDocument.updateTime=' + encodeURIComponent(pay.updateTime));
      }
    } catch (e) { console.log('list-price', String(e).slice(0, 200)); }   // the pass is open already: never fail on this
  }
  await fsPatch(pid, tok, recPath, { status: str('granted') }, ['status']);
  const cr = await fetch(api + ':consume', { method: 'POST', headers: { authorization: 'Bearer ' + tok } }).catch(() => null);
  ctx.keys = keys; ctx.expMs = expMs; ctx.label = (web && web.label) || product.label; ctx.consumed = !!(cr && cr.ok);
  return [{ ok: true, key: product.key, expiresAt: expMs }, 200];
}

// ---- TSSC-PAYTRACK-V1 (2026-12-05): app payment tracker for admin-premium.html ---------------------------
// One document per payment attempt: payTrack/{uid}_{attempt} (attempt = id made by the app at the Buy tap), or
// play_{hash of the purchase token} when Google's notification comes first. Each step is appended to "events"
// with where it happened: App, Google Play, Our server, Google notification. The status only moves forward
// (a late "checking" from the app cannot hide "paid"). Written by this Worker with the service account, so no
// Firestore rules change; admin-premium.html reads it through POST /admin-track (admins only).
const TRACK_STATUS = {
  opened: 'started', 'not-on-sale': 'failed', 'play-open': 'at-google', 'play-open-failed': 'failed',
  cancelled: 'cancelled', error: 'failed', pending: 'pending', 'already-owned': 'checking', 'paid-at-google': 'checking',
  'pass-opened': 'paid', 'not-opened': 'paid-not-opened', 'pending-cancelled': 'cancelled',
  'razorpay-chosen': 'razorpay', 'razorpay-open': 'razorpay', 'razorpay-paid': 'paid', 'razorpay-not-confirmed': 'paid-not-opened',
  'razorpay-failed': 'failed', 'razorpay-cancelled': 'cancelled',
  'server-paid': 'paid', 'server-pending': 'pending', 'server-not-paid': 'failed', 'server-failed': 'paid-not-opened',
  'server-other-login': 'paid-not-opened', 'server-auto-refund': 'auto-refund', refund: 'refunded',
};
const TRACK_RANK = { started: 1, 'at-google': 2, razorpay: 2, checking: 3, pending: 3, cancelled: 4, failed: 4, 'auto-refund': 5, 'paid-not-opened': 5, paid: 6, refunded: 7 };
const ADMINS = ['nirala01@gmail.com', 'ashish@trickyssc.com'];
const isAdminEmail = (e) => !!e && (ADMINS.includes(e) || /@trickyssc\.com$/.test(e));
const tokenHash = async (t) => b64u(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(String(t))));
const okAttempt = (a) => /^[A-Za-z0-9_-]{6,40}$/.test(String(a || ''));
// the tracker document of a purchase: the app's attempt, else the one already holding this purchase, else play_{hash}
async function trackDocFor(pid, tok, uid, attempt, hash) {
  if (uid && okAttempt(attempt)) return `${uid}_${attempt}`;
  if (hash) {
    const r = await fetch(`${fsBase(pid)}:runQuery`, {
      method: 'POST', headers: { authorization: 'Bearer ' + tok, 'content-type': 'application/json' },
      body: JSON.stringify({ structuredQuery: { from: [{ collectionId: 'payTrack' }], where: { fieldFilter: { field: { fieldPath: 'purchaseHash' }, op: 'EQUAL', value: { stringValue: hash } } }, limit: 1 } }),
    }).catch(() => null);
    const row = r && r.ok ? ((await r.json())[0] || {}).document : null;
    if (row) return row.name.split('/').pop();
    return 'play_' + hash;
  }
  return null;
}
// add one step. fields: Firestore-encoded fields to set (uid, productId, orderId, purchaseHash, ...)
async function track(pid, tok, id, fields, ev) {
  if (!id) return;
  try {
    const cur = ((await fsGet(pid, tok, `payTrack/${id}`)) || {}).fields || {};
    const f = { ...fields, lastAt: ts(Date.now()) };
    for (const k of Object.keys(f)) if (f[k] && f[k].stringValue === '') delete f[k];   // never blank out a known value
    if (ev.step !== 'message') f.lastStep = str(ev.step);
    const ns = TRACK_STATUS[ev.step], os = (cur.status || {}).stringValue || '';
    if (ns && (TRACK_RANK[ns] || 0) >= (TRACK_RANK[os] || 0)) f.status = str(ns);
    const uid = (f.uid || cur.uid || {}).stringValue || '';
    if (uid && !(cur.email || cur.name)) {   // first step of this attempt: who is paying
      const uf = ((await fsGet(pid, tok, `users/${uid}`)) || {}).fields || {};
      const us = (k) => (uf[k] || {}).stringValue || '';
      if (us('name')) f.name = str(us('name'));
      if (us('email')) f.email = str(us('email'));
      if (us('phone') || us('mobile')) f.mobile = str(us('phone') || us('mobile'));
      if (us('loginMethod') || us('provider')) f.loginMethod = str(us('loginMethod') || us('provider'));
    }
    const name = `projects/${pid}/databases/(default)/documents/payTrack/${id}`;
    const e = { mapValue: { fields: { at: ts(Date.now()), where: str(ev.where || ''), step: str(ev.step || ''), detail: str(String(ev.detail || '').slice(0, 600)), ...(ev.clientMs ? { phoneAt: ts(ev.clientMs) } : {}) } } };
    const r = await fetch(`${fsBase(pid)}:commit`, {
      method: 'POST', headers: { authorization: 'Bearer ' + tok, 'content-type': 'application/json' },
      body: JSON.stringify({ writes: [{ update: { name, fields: f }, updateMask: { fieldPaths: Object.keys(f) },
        updateTransforms: [{ fieldPath: 'events', appendMissingElements: { values: [e] } }, { fieldPath: 'startedMs', minimum: { integerValue: String(Date.now()) } }] }] }),
    });
    if (!r.ok) console.log('track-write', r.status, (await r.text()).slice(0, 200));
  } catch (err) { console.log('track-error', String(err).slice(0, 200)); }
}
const fmtDay = (ms) => new Date(ms + 19800000).toISOString().slice(0, 10).split('-').reverse().join('-');   // IST date
// openPurchaseCore + one tracker step saying what our server found
async function openPurchase(pid, tok, uid, productId, purchaseToken, amount, where = 'Our server', attempt = '') {
  const ctx = {};
  const [out, status] = await openPurchaseCore(pid, tok, uid, productId, purchaseToken, amount, ctx);
  try {
    if (purchaseToken.length >= 20) {
      const hash = await tokenHash(purchaseToken);
      const id = await trackDocFor(pid, tok, uid || ctx.uid, attempt, hash);
      const e = out.error || '', gs = out.status ? ' (Google said ' + out.status + ')' : '';
      const [step, detail] = out.ok
        ? ['server-paid', out.repeat ? 'Checked again: already paid and opened earlier.'
          : `Google confirmed the payment${ctx.test ? ' (TEST card)' : ''}. Pass opened: ${(ctx.keys || []).join(', ')} until ${ctx.expMs ? fmtDay(ctx.expMs) : '—'}. Order saved in My orders.${ctx.consumed ? ' Purchase closed at Google (can buy again next year).' : ' Could not close the purchase at Google yet (retried on the next check).'}`]
        : e === 'pending' ? ['server-pending', 'Google says the payment is still pending at the bank.']
        : e === 'not-paid' ? ['server-not-paid', 'Google says this purchase is not paid.']
        : e === 'not-found-at-google' ? ['server-failed', 'Google did not confirm this purchase' + gs + '.']
        : e === 'other-account' || e === 'used' ? ['server-other-login', 'Paid from another TrickySSC login' + (e === 'used' ? ' (this payment already opened a pass for another account)' : '') + '.']
        : e === 'already-full' || e === 'not-eligible' ? ['server-auto-refund', `Upgrade not valid for this account (${e}). Not used, so Google refunds it automatically within 3 days.`]
        : e === 'busy' ? ['server-busy', 'Another check of this same payment was running; asked again.']
        : ['server-failed', 'Could not open the pass: ' + e + '.'];
      await track(pid, tok, id, {
        uid: str(uid || ctx.uid || ''), productId: str(productId), label: str(ctx.label || ''), orderId: str(ctx.orderId || ''),
        purchaseHash: str(hash), gateway: str('google-play'), ...(ctx.test ? { test: { booleanValue: true } } : {}),
        ...(isFinite(amount) && amount > 0 ? { price: { doubleValue: amount } } : {}),
      }, { where, step, detail });
    }
  } catch (err) { console.log('track-verify', String(err).slice(0, 200)); }
  return [out, status];
}
// POST /track from the app: one step of a payment attempt
async function trackFromApp(sa, pid, b) {
  const uid = await verifyIdToken(b.idToken, pid);
  if (!uid) return json({ ok: false, error: 'sign-in' }, 401);
  const tok = await accessToken(sa);
  const tokn = String(b.purchaseToken || '');
  const hash = tokn.length >= 20 ? await tokenHash(tokn) : '';
  const id = await trackDocFor(pid, tok, uid, b.attempt, hash);
  if (!id) return json({ ok: false, error: 'no-attempt' }, 400);
  const f = { uid: str(uid), appVersion: str(String(b.appVersion || '').slice(0, 30)), via: str(String(b.via || '').slice(0, 60)) };
  if (/^[a-z0-9_]{3,60}$/.test(String(b.productId || ''))) f.productId = str(b.productId);
  if (b.label) f.label = str(String(b.label).slice(0, 120));
  if (b.priceText) f.priceText = str(String(b.priceText).slice(0, 30));
  if (isFinite(Number(b.price)) && Number(b.price) > 0) f.price = { doubleValue: Number(b.price) };
  if (hash) f.purchaseHash = str(hash);
  if (/^GPA\.[0-9-]+$/.test(String(b.orderId || ''))) f.orderId = str(b.orderId);
  if (b.gateway) f.gateway = str(b.gateway === 'razorpay' ? 'razorpay' : 'google-play');
  if (b.loginEmail) f.loginEmail = str(String(b.loginEmail).slice(0, 120));
  if (b.loginPhone) f.loginPhone = str(String(b.loginPhone).slice(0, 20));
  if (b.loginMethod) f.loginMethod = str(String(b.loginMethod).slice(0, 20));
  const step = /^[a-z-]{3,30}$/.test(String(b.step || '')) ? b.step : 'note';
  const where = { app: 'App', play: 'Google Play', choice: 'Google choice screen', razorpay: 'Razorpay' }[b.where] || 'App';
  const cms = Number(b.clientMs);
  await track(pid, tok, id, f, { where, step, detail: String(b.detail || ''), clientMs: Math.abs(cms - Date.now()) < 86400000 ? cms : 0 });
  return json({ ok: true });
}
// plain JSON of a Firestore value
function plain(v) {
  if (!v) return null;
  if ('stringValue' in v) return v.stringValue;
  if ('timestampValue' in v) return Date.parse(v.timestampValue);
  if ('integerValue' in v) return Number(v.integerValue);
  if ('doubleValue' in v) return v.doubleValue;
  if ('booleanValue' in v) return v.booleanValue;
  if ('arrayValue' in v) return (v.arrayValue.values || []).map(plain);
  if ('mapValue' in v) { const o = {}; for (const [k, x] of Object.entries(v.mapValue.fields || {})) o[k] = plain(x); return o; }
  return null;
}
// POST /admin-track { idToken, days } -> the latest attempts (admins only)
async function adminTrack(sa, pid, b) {
  const c = await verifyIdClaims(b.idToken, pid);
  if (!c || !c.email_verified || !isAdminEmail(String(c.email || '').toLowerCase())) return json({ ok: false, error: 'admins only' }, 403);
  const tok = await accessToken(sa);
  const days = Math.min(Math.max(Number(b.days) || 30, 1), 400);
  const r = await fetch(`${fsBase(pid)}:runQuery`, {
    method: 'POST', headers: { authorization: 'Bearer ' + tok, 'content-type': 'application/json' },
    body: JSON.stringify({ structuredQuery: { from: [{ collectionId: 'payTrack' }],
      where: { fieldFilter: { field: { fieldPath: 'lastAt' }, op: 'GREATER_THAN_OR_EQUAL', value: ts(Date.now() - days * 86400000) } },
      orderBy: [{ field: { fieldPath: 'lastAt' }, direction: 'DESCENDING' }], limit: 1000 } }),
  });
  if (!r.ok) return json({ ok: false, error: 'read ' + r.status }, 500);
  const rows = (await r.json()).map((x) => (x || {}).document).filter(Boolean).map((d) => {
    const o = plain({ mapValue: { fields: d.fields || {} } });
    o.id = d.name.split('/').pop();
    return o;
  });
  return json({ ok: true, rows });
}

// TSSC-SMSBAL-V1 (2026-12-18): POST /admin-sms { idToken } -> the Fast2SMS wallet balance for candidates.html (admins only).
// Needs the Worker secret FAST2SMS_KEY (the same API key the trickyssc-otp Worker uses). It only reads the balance.
async function adminSms(env, pid, b) {
  const c = await verifyIdClaims(b.idToken, pid);
  if (!c || !c.email_verified || !isAdminEmail(String(c.email || '').toLowerCase())) return json({ ok: false, error: 'admins only' }, 403);
  const key = String(env.FAST2SMS_KEY || '').trim();
  if (!key) return json({ ok: false, error: 'no-key' }, 500);
  try {
    const r = await fetch('https://www.fast2sms.com/dev/wallet', { method: 'POST', headers: { authorization: key }, signal: AbortSignal.timeout(15000) });
    const d = await r.json().catch(() => ({}));
    const raw = String(d.wallet ?? '').replace(/,/g, '').trim();
    const balance = Number(raw);
    if (!r.ok || d.return !== true || !raw || !Number.isFinite(balance)) return json({ ok: false, error: 'Fast2SMS error ' + (d.status_code || r.status) }, 502);
    return json({ ok: true, balance });
  } catch (e) {
    return json({ ok: false, error: 'Fast2SMS did not answer' }, 502);
  }
}

// ---- POST /rtdn : Google Play's own notifications (Play Console -> Monetisation setup -> Real-time developer
// notifications -> a Pub/Sub topic whose push subscription points at this URL). (2026-12-03)
//   * payment confirmed (e.g. a slow UPI payment, the app closed): the pass opens without the app.
//   * order refunded / charged back: the order is FLAGGED for admin-premium.html. No pass is closed here.
// A notification is only a hint: every purchase is checked again with Google, and a refund flag is written only on
// an order this Worker itself recorded, so a made-up notification cannot open or flag anything.
// Reply 2xx = done (Pub/Sub stops), 5xx = try again later.
async function rtdn(sa, pid, body) {
  let n;
  try { n = JSON.parse(atob(String(((body || {}).message || {}).data || ''))); } catch (e) { return json({ ok: true, skipped: 'bad-message' }); }
  if (!n || n.packageName !== PACKAGE) return json({ ok: true, skipped: 'other-app' });
  const tok = await accessToken(sa);
  const one = n.oneTimeProductNotification;
  if (one && one.notificationType === 1) {
    const [out, status] = await openPurchase(pid, tok, null, String(one.sku || ''), String(one.purchaseToken || ''), NaN, 'Google notification');
    console.log('rtdn-purchase', one.sku, status, out.error || 'ok');
    // busy = the app is opening the same purchase right now; server errors: let Pub/Sub send it again
    return json(out, out.error === 'busy' || status >= 500 ? 503 : 200);
  }
  // TSSC-PAYTRACK-V1: a pending payment cancelled (the bank never confirmed it) — shown on the tracker only
  if (one && one.notificationType === 2 && one.purchaseToken) {
    const hash = await tokenHash(one.purchaseToken);
    const id = await trackDocFor(pid, tok, null, '', hash);
    if (id && !id.startsWith('play_')) await track(pid, tok, id, {}, { where: 'Google notification', step: 'pending-cancelled', detail: 'Google cancelled the pending payment (the bank did not confirm it). The student was not charged.' });
    return json({ ok: true, tracked: 'cancelled' });
  }
  const v = n.voidedPurchaseNotification;
  if (v && v.purchaseToken) {
    const hash = b64u(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(String(v.purchaseToken))));
    const payPath = `payments/play_${hash}`;
    const pay = await fsGet(pid, tok, payPath);
    if (!pay) { console.log('rtdn-voided', 'no order here', v.orderId || ''); return json({ ok: true, skipped: 'unknown-order' }); }
    const st = await fsPatch(pid, tok, payPath, {
      refunded: { booleanValue: true }, refundedAt: ts(Number(n.eventTimeMillis) || Date.now()),
      refundNote: str(v.refundType === 2 ? 'partial refund on Google Play' : 'refunded on Google Play'),
    }, ['refunded', 'refundedAt', 'refundNote']);
    console.log('rtdn-voided', v.orderId || '', st);
    try {   // TSSC-PAYTRACK-V1
      const pf = pay.fields || {};
      const id = await trackDocFor(pid, tok, null, '', hash);
      await track(pid, tok, id, { uid: str((pf.uid || {}).stringValue || ''), orderId: str(v.orderId || (pf.orderId || {}).stringValue || ''), purchaseHash: str(hash),
        productId: str((pf.productId || {}).stringValue || ''), label: str((pf.productLabel || {}).stringValue || ''), gateway: str('google-play') },
        { where: 'Google notification', step: 'refund', detail: (v.refundType === 2 ? 'Partial refund' : 'Refund') + ' / chargeback by Google Play' + (v.voidedReason != null ? ' (reason code ' + v.voidedReason + ')' : '') + '. Flagged on the orders table. The pass is still open: Revoke it or keep it.' });
    } catch (err) { console.log('track-refund', String(err).slice(0, 200)); }
    return json({ ok: st === 200, flagged: st === 200 }, st === 200 ? 200 : 503);
  }
  return json({ ok: true, skipped: 'not-used' });   // test message, a cancelled pending payment, subscriptions
}

// ---- TSSC-UCB-V1 (2026-12-04): user choice billing (Razorpay inside the app, next to Google Play) ----
// The trickyssc-pay Worker creates and opens these orders (payments/{razorpay order id} with channel
// 'android-ucb', the externalTransactionToken from Google Play's choice screen, and the student's state).
// Google requires every such sale to be reported within 24 hours, and a refund to be reported too. A cron
// (every 15 minutes) reports what is not yet reported; a failed report is retried at the next run.
// Google charges its fee on reported sales (Play's fee less 4%) and invoices it monthly.
const IN_STATES = ['ANDAMAN AND NICOBAR ISLANDS', 'ANDHRA PRADESH', 'ARUNACHAL PRADESH', 'ASSAM', 'BIHAR', 'CHANDIGARH', 'CHHATTISGARH',
  'DADRA AND NAGAR HAVELI AND DAMAN AND DIU', 'DELHI', 'GOA', 'GUJARAT', 'HARYANA', 'HIMACHAL PRADESH', 'JAMMU AND KASHMIR', 'JHARKHAND',
  'KARNATAKA', 'KERALA', 'LADAKH', 'LAKSHADWEEP', 'MADHYA PRADESH', 'MAHARASHTRA', 'MANIPUR', 'MEGHALAYA', 'MIZORAM', 'NAGALAND', 'ODISHA',
  'PUDUCHERRY', 'PUNJAB', 'RAJASTHAN', 'SIKKIM', 'TAMIL NADU', 'TELANGANA', 'TRIPURA', 'UTTAR PRADESH', 'UTTARAKHAND', 'WEST BENGAL'];
// Google's id for the sale: 1-63 characters of a-z 0-9 _ -, no personal data. Razorpay order ids are case-sensitive,
// so the id is a hash of the order id (stable, so a retry never reports the same sale twice).
async function ucbExternalId(orderId) {
  const h = new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(orderId)));
  return 'rzp-' + [...h.slice(0, 20)].map((b) => b.toString(16).padStart(2, '0')).join('');
}
const fv = (f, k) => {
  const x = (f || {})[k] || {};
  return x.stringValue ?? x.timestampValue ?? (x.booleanValue != null ? x.booleanValue : x.integerValue != null ? Number(x.integerValue) : x.doubleValue);
};
async function ucbReport(sa, pid) {
  const tok = await accessToken(sa);
  const r = await fetch(`${fsBase(pid)}:runQuery`, {
    method: 'POST', headers: { authorization: 'Bearer ' + tok, 'content-type': 'application/json' },
    body: JSON.stringify({ structuredQuery: { from: [{ collectionId: 'payments' }], where: { fieldFilter: { field: { fieldPath: 'channel' }, op: 'EQUAL', value: { stringValue: 'android-ucb' } } }, limit: 500 } }),
  });
  if (r.status !== 200) { console.log('ucb-query', r.status); return { error: 'query ' + r.status }; }
  const rows = (await r.json()).map((x) => (x || {}).document).filter(Boolean);
  const api = `https://androidpublisher.googleapis.com/androidpublisher/v3/applications/${PACKAGE}/externalTransactions`;
  const out = { reported: 0, refunds: 0, failed: 0 };
  for (const doc of rows) {
    const f = doc.fields || {}, path = doc.name.split('/documents/')[1];
    if (fv(f, 'status') !== 'paid') continue;
    const orderId = fv(f, 'orderId') || path.split('/').pop();
    const extId = fv(f, 'ucbExternalId') || await ucbExternalId(orderId);
    const now = Date.now();
    if (!fv(f, 'ucbReportedAt')) {
      const amount = Number(fv(f, 'amount') || 0);
      const state = IN_STATES.includes(fv(f, 'ucbState')) ? fv(f, 'ucbState') : '';
      const body = {
        originalPreTaxAmount: { priceMicros: String(Math.round(amount * 1e6)), currency: 'INR' },
        originalTaxAmount: { priceMicros: '0', currency: 'INR' },  // no GST registration: no tax charged
        transactionTime: new Date(Date.parse(fv(f, 'paidAt')) || now).toISOString(),
        oneTimeTransaction: { externalTransactionToken: fv(f, 'ucbToken') || '' },
        userTaxAddress: state ? { regionCode: 'IN', administrativeArea: state } : { regionCode: 'IN' },
      };
      if (fv(f, 'mode') === 'test') body.testPurchase = {};
      const res = await fetch(`${api}?externalTransactionId=${extId}`, { method: 'POST', headers: { authorization: 'Bearer ' + tok, 'content-type': 'application/json' }, body: JSON.stringify(body) });
      const txt = await res.text();
      const ok = res.status === 200 || res.status === 409;   // 409: Google already has it
      await fsPatch(pid, tok, path, ok
        ? { ucbExternalId: str(extId), ucbReportedAt: ts(now), ucbReportError: str('') }
        : { ucbExternalId: str(extId), ucbReportError: str(`${res.status} ${txt}`.slice(0, 300)), ucbLastTry: ts(now) },
        ok ? ['ucbExternalId', 'ucbReportedAt', 'ucbReportError'] : ['ucbExternalId', 'ucbReportError', 'ucbLastTry']);
      if (ok) out.reported++; else { out.failed++; console.log('ucb-report', res.status, txt.slice(0, 200)); }
      if (!ok) continue;
    }
    // a refund (flagged by the trickyssc-pay Worker from Razorpay's refund event, or by hand) is reported once
    if (fv(f, 'refunded') === true && !fv(f, 'ucbRefundReportedAt')) {
      const body = { refundTime: new Date(Date.parse(fv(f, 'refundedAt')) || now).toISOString(), fullRefund: {} };
      const res = await fetch(`${api}/${extId}:refund`, { method: 'POST', headers: { authorization: 'Bearer ' + tok, 'content-type': 'application/json' }, body: JSON.stringify(body) });
      const txt = await res.text();
      const ok = res.status === 200 || (res.status === 400 && /already|refunded|canceled/i.test(txt));
      await fsPatch(pid, tok, path, ok ? { ucbRefundReportedAt: ts(now) } : { ucbReportError: str(`refund ${res.status} ${txt}`.slice(0, 300)) },
        ok ? ['ucbRefundReportedAt'] : ['ucbReportError']);
      if (ok) out.refunds++; else { out.failed++; console.log('ucb-refund', res.status, txt.slice(0, 200)); }
    }
  }
  return out;
}

// ============================================ TSSC-PLAYSYNC-V1 (2026-12-24) — admin pricing -> Google Play products
// admin-pricing.html (config/pricing) is the one place passes are edited. This copies it to Play Console's
// one-time products, so a pass or combo added there can be bought in the app without opening Play Console:
//   live row, no Play product      -> created from an existing product's settings, then activated
//   price differs (India, INR)     -> Play prices set again (other countries copied from a product of the same
//                                     price, or converted by Google)
//   label changed since last sync  -> Play title changed
//   row not live / removed         -> Play product deactivated (never deleted)
// Which Play product a row is: id "p-all-mocks" -> pass_all_mocks; id "p-<course key>" -> that course's pass;
// a row granting two or more courses (not all) -> combo_<codes in app order>. Upgrade products are left alone.
// POST /admin-sync-play { idToken, dry } (admins only; dry = only say what would change) and once a day by cron.
// Play Console: the service account needs "Manage store presence" for the app.
const GP = `https://androidpublisher.googleapis.com/androidpublisher/v3/applications/${PACKAGE}`;
async function gp(tok, method, url, body) {
  const r = await fetch(url, { method, headers: { authorization: 'Bearer ' + tok, 'content-type': 'application/json' }, body: body ? JSON.stringify(body) : undefined });
  const text = await r.text();
  let j = null;
  try { j = JSON.parse(text); } catch (e) {}
  return { ok: r.ok, status: r.status, j, text: text.replace(/\s+/g, ' ').slice(0, 300) };
}
const moneyNum = (m) => (m ? Number(m.units || 0) + Number(m.nanos || 0) / 1e9 : NaN);
const inr = (n) => ({ currencyCode: 'INR', units: String(Math.trunc(n)), nanos: Math.round((n - Math.trunc(n)) * 1e9) });
const buyOpt = (p) => ((p || {}).purchaseOptions || []).find((o) => o.buyOption && o.buyOption.legacyCompatible) || ((p || {}).purchaseOptions || []).find((o) => o.buyOption) || null;
const inPrice = (p) => { const o = buyOpt(p); const c = o && (o.regionalPricingAndAvailabilityConfigs || []).find((x) => x.regionCode === 'IN'); return c ? moneyNum(c.price) : NaN; };
const clip = (t, n) => { const x = String(t || '').replace(/\s+/g, ' ').trim(); return x.length <= n ? x : x.slice(0, n - 1).trimEnd() + '…'; };
// config/pricing rows -> { playId: { label, price, row } } ; null when the course list could not be read
function playWanted(rows) {
  if (!CAT_ORDER.length) return null;
  const passOf = {};   // course key -> Play id
  for (const [id, v] of Object.entries(PRODUCTS)) if (v.key !== 'all-mocks') passOf[v.key] = id;
  const want = {}, notes = [];
  const put = (id, w) => { if (want[id]) notes.push(`${w.id}: same Play product as ${want[id].row} (${id}); the first one is used`); else want[id] = { label: w.label, price: w.price, row: w.id }; };
  for (const w of rows) {
    if (!w.live || !w.id || w.id.startsWith('p-upgrade-')) continue;
    if (!(w.price > 0)) { notes.push(`${w.id}: no price`); continue; }
    const ks = CAT_ORDER.filter((k) => w.grants.includes(SHORT[k][0]));
    if (w.id === 'p-all-mocks' || w.grants.includes('all-mocks') || ks.length === CAT_ORDER.length) { put('pass_all_mocks', w); continue; }
    if (ks.length === 1) { const key = SHORT[ks[0]][0]; if (w.id === 'p-' + key && passOf[key]) put(passOf[key], w); continue; }
    if (ks.length >= 2) put('combo_' + ks.join('_'), w);
  }
  return { want, notes };
}
async function playSync(sa, pid, dry, daily = false) {
  const tok = await accessToken(sa);
  catalogAt = 0; await loadCatalog();
  pricingCache = { at: 0, list: null };
  const rows = await pricing(pid, tok);
  if (!rows || !rows.length) return { ok: false, error: 'Admin pricing could not be read. Nothing was changed.' };
  const pw = playWanted(rows);
  if (!pw || !Object.keys(pw.want).length) return { ok: false, error: 'The app course list (catalog.json) could not be read. Nothing was changed.' };
  const { want, notes } = pw;
  // what Play has now
  const have = {};
  let page = '';
  for (let i = 0; i < 5; i++) {
    const r = await gp(tok, 'GET', `${GP}/oneTimeProducts?pageSize=200${page ? '&pageToken=' + encodeURIComponent(page) : ''}`);
    if (!r.ok) return { ok: false, error: r.status === 403 ? 'Google Play refused (403): the service account needs the "Manage store presence" permission for the app in Play Console. Nothing was changed.' : `Google Play could not be read (${r.status}). Nothing was changed.`, detail: r.text };
    for (const p of (r.j || {}).oneTimeProducts || []) have[p.productId] = p;
    page = (r.j || {}).nextPageToken || '';
    if (!page) break;
  }
  // labels as they were at the last sync (a Play title is changed only when the admin label changed after that)
  const st = await fsGet(pid, tok, 'config/playSync');
  if (daily && !st) return { ok: false, error: 'no first sync from the admin page yet' };   // the nightly run starts only after one sync was run and seen by hand
  const seen = {};
  for (const [k, v] of Object.entries((((((st || {}).fields || {}).titles || {}).mapValue || {}).fields) || {})) seen[k] = v.stringValue || '';
  const tpl = Object.values(have).find((p) => buyOpt(p) && buyOpt(p).state === 'ACTIVE') || Object.values(have).find((p) => buyOpt(p)) || null;
  const out = [], activate = [], deactivate = [];
  // regional prices for an INR price: copied from an active product of the same price, else converted by Google
  const regional = async (price) => {
    const same = Object.values(have).find((p) => buyOpt(p) && buyOpt(p).state === 'ACTIVE' && inPrice(p) === price && (p.regionsVersion || {}).version);
    if (same) { const o = buyOpt(same); return { configs: o.regionalPricingAndAvailabilityConfigs, other: o.newRegionsConfig, version: same.regionsVersion.version, from: same.productId }; }
    const r = await gp(tok, 'POST', `${GP}/pricing:convertRegionPrices`, { price: inr(price) });
    if (!r.ok || !r.j || !r.j.convertedRegionPrices) return null;
    const configs = Object.values(r.j.convertedRegionPrices).map((c) => ({ regionCode: c.regionCode, price: c.regionCode === 'IN' ? inr(price) : c.price, availability: 'AVAILABLE' }));
    if (!configs.some((c) => c.regionCode === 'IN')) configs.push({ regionCode: 'IN', price: inr(price), availability: 'AVAILABLE' });
    const o = r.j.convertedOtherRegionsPrice || {};
    return { configs, other: o.usdPrice && o.eurPrice ? { usdPrice: o.usdPrice, eurPrice: o.eurPrice, availability: 'AVAILABLE' } : undefined, version: (r.j.regionVersion || {}).version || '', from: 'Google conversion' };
  };
  const patch = async (body, mask, version) => gp(tok, 'PATCH', `${GP}/onetimeproducts/${body.productId}?updateMask=${mask}&regionsVersion.version=${encodeURIComponent(version)}&allowMissing=true`, body);
  for (const [id, w] of Object.entries(want)) {
    const p = have[id];
    const row = { id, label: w.label, price: w.price, row: w.row, did: [] };
    out.push(row);
    try {
      if (!p) {
        const rg = await regional(w.price);
        if (!rg || !rg.version) { row.error = 'prices for other countries could not be worked out'; continue; }
        const lang = ((tpl && tpl.listings && tpl.listings[0]) || {}).languageCode || 'en-US';
        const body = {
          packageName: PACKAGE, productId: id,
          listings: [{ languageCode: lang, title: clip(w.label, 55), description: clip(`1-year access to ${w.label.replace(/\s*\(Combo\)\s*$/i, '')} in the TrickySSC app. Hindi and English.`, 200) }],
          purchaseOptions: [{ ...(tpl ? { ...buyOpt(tpl) } : { purchaseOptionId: 'buy', buyOption: { legacyCompatible: true } }), regionalPricingAndAvailabilityConfigs: rg.configs, newRegionsConfig: rg.other }],
        };
        delete body.purchaseOptions[0].state;
        if (tpl && tpl.taxAndComplianceSettings) body.taxAndComplianceSettings = tpl.taxAndComplianceSettings;
        row.did.push(`create at ₹${w.price} (other countries from ${rg.from})`);
        if (!dry) {
          const r = await patch(body, 'listings,purchaseOptions,taxAndComplianceSettings', rg.version);
          if (!r.ok) { row.error = `Google Play said ${r.status}: ${r.text}`; continue; }
          have[id] = r.j;
        }
        activate.push([id, body.purchaseOptions[0].purchaseOptionId]);
        seen[id] = w.label;
        continue;
      }
      const o = buyOpt(p);
      if (!o) { row.error = 'this Play product has no buy option; fix it in Play Console'; continue; }
      const now = inPrice(p);
      if (now !== w.price) {
        const rg = await regional(w.price);
        if (!rg || !rg.version) { row.error = 'prices for other countries could not be worked out'; continue; }
        const po = { ...o, regionalPricingAndAvailabilityConfigs: rg.configs, newRegionsConfig: rg.other };
        delete po.state;
        row.did.push(`price ₹${Number.isNaN(now) ? '?' : now} -> ₹${w.price}`);
        if (!dry) {
          const r = await patch({ packageName: PACKAGE, productId: id, purchaseOptions: [po, ...p.purchaseOptions.filter((x) => x !== o).map((x) => { const y = { ...x }; delete y.state; return y; })] }, 'purchaseOptions', rg.version);
          if (!r.ok) { row.error = `Google Play said ${r.status}: ${r.text}`; continue; }
        }
      }
      if (seen[id] === undefined) seen[id] = w.label;   // first sync: the Play title is kept as it is
      else if (seen[id] !== w.label) {
        row.did.push(`title -> ${clip(w.label, 55)}`);
        if (!dry) {
          const r = await patch({ packageName: PACKAGE, productId: id, listings: (p.listings || []).map((l) => ({ ...l, title: clip(w.label, 55) })) }, 'listings', (p.regionsVersion || {}).version || '');
          if (!r.ok) { row.error = `Google Play said ${r.status}: ${r.text}`; continue; }
        }
        seen[id] = w.label;
      }
      if (o.state !== 'ACTIVE') { row.did.push('activate'); activate.push([id, o.purchaseOptionId]); }
    } catch (e) { row.error = String((e && e.message) || e).slice(0, 160); }
  }
  // passes and combos on Play that admin pricing no longer sells
  for (const [id, p] of Object.entries(have)) {
    if (want[id] || !/^(pass_|combo_)/.test(id)) continue;
    const o = buyOpt(p);
    if (!o || o.state !== 'ACTIVE') continue;
    out.push({ id, label: ((p.listings || [])[0] || {}).title || id, price: inPrice(p), row: '', did: ['deactivate (not live in admin pricing)'] });
    deactivate.push([id, o.purchaseOptionId]);
  }
  if (!dry && (activate.length || deactivate.length)) {
    const reqs = [
      ...activate.filter(([id]) => !out.find((x) => x.id === id).error).map(([id, po]) => ({ activatePurchaseOptionRequest: { packageName: PACKAGE, productId: id, purchaseOptionId: po } })),
      ...deactivate.map(([id, po]) => ({ deactivatePurchaseOptionRequest: { packageName: PACKAGE, productId: id, purchaseOptionId: po } })),
    ];
    if (reqs.length) {
      const r = await gp(tok, 'POST', `${GP}/oneTimeProducts/-/purchaseOptions:batchUpdateStates`, { requests: reqs });
      if (!r.ok) for (const x of out) if (x.did.some((d) => /^(create|activate|deactivate)/.test(d)) && !x.error) x.error = `switching on/off failed (${r.status}): ${r.text}`;
    }
  }
  if (!dry) {
    const titles = {};
    for (const [k, v] of Object.entries(seen)) if (/^[a-z0-9_]+$/.test(k)) titles[k] = str(v);
    await fsPatch(pid, tok, 'config/playSync', { titles: { mapValue: { fields: titles } }, at: ts(Date.now()) }, ['titles', 'at']);
  }
  for (const x of out) if (!x.error && !x.did.length) x.did.push('same');
  return { ok: !out.some((x) => x.error), dry: !!dry, products: out, notes, changed: out.filter((x) => !x.error && x.did[0] !== 'same').length, failed: out.filter((x) => x.error).length };
}
async function adminSyncPlay(sa, pid, b) {
  const c = await verifyIdClaims(b.idToken, pid);
  if (!c || !c.email_verified || !isAdminEmail(String(c.email || '').toLowerCase())) return json({ ok: false, error: 'admins only' }, 403);
  const o = await playSync(sa, pid, b.dry !== false);
  console.log('play-sync', c.email, JSON.stringify({ dry: o.dry, changed: o.changed, failed: o.failed, error: o.error }));
  return json(o);
}

export default {
  // TSSC-UCB-V1: every 15 minutes, report app Razorpay sales and refunds to Google Play
  async scheduled(event, env, ctx) {
    if (!env.GOOGLE_SA_JSON) return;
    const sa = JSON.parse(env.GOOGLE_SA_JSON);
    ctx.waitUntil(ucbReport(sa, sa.project_id).then((o) => console.log('ucb-run', JSON.stringify(o))).catch((e) => console.log('ucb-run-error', String(e).slice(0, 200))));
    // TSSC-PLAYSYNC-V1: once a day (about 02:30 IST), in case a Save in admin pricing did not reach Google Play
    const at = new Date(event.scheduledTime || Date.now());
    if (at.getUTCHours() === 21 && at.getUTCMinutes() < 15) ctx.waitUntil(playSync(sa, sa.project_id, false, true).then((o) => console.log('play-sync-daily', JSON.stringify({ changed: o.changed, failed: o.failed, error: o.error, products: (o.products || []).filter((x) => x.error || x.did[0] !== 'same') }))).catch((e) => console.log('play-sync-daily-error', String(e).slice(0, 200))));
  },
  async fetch(req, env) {
    const url = new URL(req.url);
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: CORS });
    if (req.method === 'GET') return json({ ok: true, service: 'trickyssc-play' });
    if (req.method !== 'POST' || !['/verify', '/quote', '/upgrade-free', '/rtdn', '/track', '/admin-track', '/admin-sms', '/admin-sync-play', '/keep', '/restore'].includes(url.pathname)) return json({ ok: false, error: 'not-found' }, 404);
    try {
      if (!env.GOOGLE_SA_JSON) return json({ ok: false, error: 'not-configured' }, 500);
      const sa = JSON.parse(env.GOOGLE_SA_JSON);
      const pid = sa.project_id;
      const b = await req.json();
      if (url.pathname === '/keep') return keepIssue(sa, pid, b);             // TSSC-STAYIN-V3
      if (url.pathname === '/restore') return keepRestore(sa, b);             // TSSC-STAYIN-V3
      if (url.pathname === '/track') return trackFromApp(sa, pid, b);         // TSSC-PAYTRACK-V1
      if (url.pathname === '/admin-track') return adminTrack(sa, pid, b);     // TSSC-PAYTRACK-V1
      if (url.pathname === '/admin-sms') return adminSms(env, pid, b);        // TSSC-SMSBAL-V1
      if (url.pathname === '/admin-sync-play') return adminSyncPlay(sa, pid, b);   // TSSC-PLAYSYNC-V1
      await loadCatalog();
      if (url.pathname !== '/verify' && url.pathname !== '/rtdn') {
        const who = await verifyIdToken(b.idToken, pid);
        if (!who) return json({ ok: false, error: 'sign-in' }, 401);
        const t = await accessToken(sa);
        const q = await quote(pid, t, who);
        if (url.pathname === '/quote') return json(q);
        // /upgrade-free: switched off 2026-11-18 (the free upgrade was dropped)
        if (q.full) return json({ ok: true, already: true });
        if (url.pathname === '/upgrade-free') return json({ ok: false, error: 'not-eligible' }, 409);
        const g = await grantUpgrade(pid, t, who, 'free_' + who);
        if (g.st !== 200) return json({ ok: false, error: 'grant-failed' }, 500);
        const uf = ((await fsGet(pid, t, `users/${who}`)) || {}).fields || {};
        const us = (k) => (uf[k] || {}).stringValue || '';
        await fsPatch(pid, t, `payments/free_upgrade_${who}`, {
          uid: str(who), status: str('paid'), gateway: str('free-upgrade'), productId: str('upgrade_full_free'), courseId: str('p-upgrade-all-free'),
          productLabel: str('Free upgrade to Full Access'), amount: { doubleValue: 0 }, mode: str('live'), platform: str(b.platform === 'web' ? 'web' : 'app'),
          name: str(us('name')), email: str(us('email')), mobile: str(us('phone') || us('mobile')),
          grantedKeys: { arrayValue: { values: g.added.map(str) } }, expiresAt: ts(g.year), paidAt: ts(Date.now()), createdAt: ts(Date.now()),
        }, ['uid', 'status', 'gateway', 'productId', 'courseId', 'productLabel', 'amount', 'mode', 'platform', 'name', 'email', 'mobile', 'grantedKeys', 'expiresAt', 'paidAt', 'createdAt']);
        return json({ ok: true, added: g.added });
      }
      if (url.pathname === '/rtdn') return rtdn(sa, pid, b);
      const uid = await verifyIdToken(b.idToken, pid);
      if (!uid) return json({ ok: false, error: 'sign-in' }, 401);
      const [out, status] = await openPurchase(pid, await accessToken(sa), uid, b.productId, String(b.purchaseToken || ''), Number(b.amount), 'Our server', b.attempt);
      return json(out, status);
    } catch (e) {
      console.log('play-error', url.pathname, String((e && e.message) || e).slice(0, 200));
      return json({ ok: false, error: 'server' }, 500);
    }
  },
};
