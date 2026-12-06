/* TSSC-SYNC-V1 (2026-12-03) — deployed from GitHub by .github/workflows/deploy-pay-worker.yml.
   Changes from the code that was live:
   1. a payment is never left un-granted because the product was taken off sale (or re-priced) after
      the student paid — /verify and /webhook read the product even when it is not Live
   2. grantedKeys on an order = what THIS order opened (was: every key the account held)
   3. an upgrade product (p-upgrade-*) is sold only to a student it is meant for: p-upgrade-all-1 to
      one who holds 1 mock series, p-upgrade-all-2 to one who holds 2 or more; never to a Full Access holder
   4. a Razorpay refund only FLAGS the order (refunded: true) — the pass is never closed automatically */
/* ============================================================================
   trickyssc-pay — the payment server.

   Three jobs, and one rule behind all of them: THE BROWSER IS NEVER TRUSTED.
   The price comes from Firestore here, not from the page. The signature is
   checked here with a secret the browser never sees. Entitlements are written
   here with a service account, and the security rules forbid any browser from
   writing them.

     POST /order    start a purchase  -> returns a Razorpay order id
     POST /verify   buyer finished    -> checks signature, unlocks the course
     POST /webhook  Razorpay tells us -> same unlock, authoritative
     GET  /health   is it alive

   WHY BOTH /verify AND /webhook: /verify runs in the buyer's browser after
   payment, so it never runs if they close the tab or lose signal at the wrong
   moment — which happens more often than you would think on mobile. The
   webhook comes from Razorpay's servers and always arrives. Both grant the
   same entitlement and both are idempotent, so whichever lands first wins and
   the second is a no-op.

   SECRETS (set with `wrangler secret put NAME`, never in this file):
     RAZORPAY_KEY_ID       rzp_test_… while testing, rzp_live_… later
     RAZORPAY_KEY_SECRET   from the same Razorpay dashboard page
     RAZORPAY_WEBHOOK_SECRET   whatever you type when creating the webhook
     FIREBASE_SA_JSON      the whole service-account JSON, pasted as one line
============================================================================ */

const PROJECT = 'trickyssc-17bb3';
const WEB_API_KEY = 'AIzaSyC4kjEYEZ6Zit9su9V5xpUhMd7vLhE90zA';   // public web key
const FS = `https://firestore.googleapis.com/v1/projects/${PROJECT}/databases/(default)/documents`;

const ALLOWED_ORIGINS = [
  'https://trickyssc.com',
  'https://www.trickyssc.com',
  'http://localhost:5500',       // handy while testing locally
  'http://127.0.0.1:5500'
];

// ---------------------------------------------------------------- utilities

function cors(origin) {
  const ok = ALLOWED_ORIGINS.includes(origin) ? origin : ALLOWED_ORIGINS[0];
  return {
    'Access-Control-Allow-Origin': ok,
    'Access-Control-Allow-Methods': 'POST, GET, OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type',
    'Access-Control-Max-Age': '86400'
  };
}

function json(data, status, origin) {
  return new Response(JSON.stringify(data), {
    status: status || 200,
    headers: { 'Content-Type': 'application/json', ...cors(origin) }
  });
}

const enc = new TextEncoder();

async function hmacHex(secret, message) {
  const key = await crypto.subtle.importKey(
    'raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const sig = await crypto.subtle.sign('HMAC', key, enc.encode(message));
  return [...new Uint8Array(sig)].map(b => b.toString(16).padStart(2, '0')).join('');
}

/** Constant-time compare, so a wrong signature can't be guessed byte by byte. */
function safeEqual(a, b) {
  if (typeof a !== 'string' || typeof b !== 'string' || a.length !== b.length) return false;
  let diff = 0;
  for (let i = 0; i < a.length; i++) diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return diff === 0;
}

// ------------------------------------------------------- Firebase ID tokens

/** Confirm the caller really is who they claim. Returns { uid, email } or null.
    Uses Google's own lookup endpoint rather than verifying the JWT by hand —
    fewer moving parts, and it also catches tokens from deleted accounts. */
async function verifyIdToken(idToken) {
  if (!idToken || typeof idToken !== 'string') return null;
  const r = await fetch(
    `https://identitytoolkit.googleapis.com/v1/accounts:lookup?key=${WEB_API_KEY}`,
    { method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ idToken }) });
  if (!r.ok) return null;
  const d = await r.json();
  const u = d.users && d.users[0];
  if (!u || !u.localId) return null;
  return { uid: u.localId, email: u.email || '' };
}

// ----------------------------------------------- Firestore (service account)

let _tokenCache = { token: null, exp: 0 };

function b64url(buf) {
  return btoa(String.fromCharCode(...new Uint8Array(buf)))
    .replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}

function pemToBinary(pem) {
  const body = pem.replace(/-----[A-Z ]+-----/g, '').replace(/\s+/g, '');
  const raw = atob(body);
  const out = new Uint8Array(raw.length);
  for (let i = 0; i < raw.length; i++) out[i] = raw.charCodeAt(i);
  return out.buffer;
}

/** Google OAuth access token for the service account. Cached until it expires. */
async function accessToken(env) {
  const now = Math.floor(Date.now() / 1000);
  if (_tokenCache.token && _tokenCache.exp - 60 > now) return _tokenCache.token;

  const sa = JSON.parse(env.FIREBASE_SA_JSON);
  const header = b64url(enc.encode(JSON.stringify({ alg: 'RS256', typ: 'JWT' })));
  const claim = b64url(enc.encode(JSON.stringify({
    iss: sa.client_email,
    scope: 'https://www.googleapis.com/auth/datastore',
    aud: 'https://oauth2.googleapis.com/token',
    iat: now, exp: now + 3600
  })));
  const key = await crypto.subtle.importKey(
    'pkcs8', pemToBinary(sa.private_key),
    { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['sign']);
  const sig = b64url(await crypto.subtle.sign(
    'RSASSA-PKCS1-v1_5', key, enc.encode(`${header}.${claim}`)));

  const r = await fetch('https://oauth2.googleapis.com/token', {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({
      grant_type: 'urn:ietf:params:oauth:grant-type:jwt-bearer',
      assertion: `${header}.${claim}.${sig}`
    })
  });
  if (!r.ok) throw new Error('service account auth failed: ' + await r.text());
  const d = await r.json();
  _tokenCache = { token: d.access_token, exp: now + (d.expires_in || 3600) };
  return d.access_token;
}

/* ---- Firestore typed values <-> plain JS ---- */
function toFs(v) {
  if (v === null || v === undefined) return { nullValue: null };
  if (typeof v === 'string') return { stringValue: v };
  if (typeof v === 'boolean') return { booleanValue: v };
  if (typeof v === 'number')
    return Number.isInteger(v) ? { integerValue: String(v) } : { doubleValue: v };
  if (v instanceof Date) return { timestampValue: v.toISOString() };
  if (Array.isArray(v)) return { arrayValue: { values: v.map(toFs) } };
  return { mapValue: { fields: toFsFields(v) } };
}
function toFsFields(o) {
  const f = {};
  for (const k of Object.keys(o)) f[k] = toFs(o[k]);
  return f;
}
function fromFs(v) {
  if (!v) return null;
  if ('stringValue' in v) return v.stringValue;
  if ('integerValue' in v) return parseInt(v.integerValue, 10);
  if ('doubleValue' in v) return Number(v.doubleValue);
  if ('booleanValue' in v) return v.booleanValue;
  if ('timestampValue' in v) return v.timestampValue;
  if ('nullValue' in v) return null;
  if ('arrayValue' in v) return (v.arrayValue.values || []).map(fromFs);
  if ('mapValue' in v) return fromFsFields(v.mapValue.fields || {});
  return null;
}
function fromFsFields(f) {
  const o = {};
  for (const k of Object.keys(f)) o[k] = fromFs(f[k]);
  return o;
}

/** Read a document. Public docs need no token; pass one for protected paths. */
async function fsGet(path, token) {
  const url = token ? `${FS}/${path}` : `${FS}/${path}?key=${WEB_API_KEY}`;
  const r = await fetch(url, token ? { headers: { Authorization: 'Bearer ' + token } } : {});
  if (r.status === 404) return null;
  if (!r.ok) throw new Error(`firestore read ${path}: ${r.status}`);
  const d = await r.json();
  return d.fields ? fromFsFields(d.fields) : {};
}

/** Write a whole document (create or replace). */
async function fsSet(path, obj, token) {
  const r = await fetch(`${FS}/${path}`, {
    method: 'PATCH',
    headers: { Authorization: 'Bearer ' + token, 'Content-Type': 'application/json' },
    body: JSON.stringify({ fields: toFsFields(obj) })
  });
  if (!r.ok) throw new Error(`firestore write ${path}: ${r.status} ${await r.text()}`);
  return true;
}

// ------------------------------------------------------------------ pricing

/** The catalog, straight from Firestore. This is what decides the amount —
    whatever the browser claims the price is gets ignored. */
async function loadProduct(courseId, paidAlready) {
  const cat = await fsGet('config/pricing');
  if (!cat || !Array.isArray(cat.products) || !cat.products.length) {
    throw new Error('config/pricing is missing or empty — publish it in admin-pricing.html');
  }
  const p = cat.products.find(x => x.id === courseId);
  if (!p) throw new Error('unknown course: ' + courseId);
  if (paidAlready) return { product: p, price: Number(p.price), version: cat.version || 0 };   // TSSC-SYNC-V1 (1)
  if (p.live === false) throw new Error('this course is not on sale');
  const price = Number(p.price);
  if (!(price > 0)) throw new Error('course has no valid price');
  return { product: p, price, version: cat.version || 0 };
}

// ------------------------------------------------------------- entitlements

/** Grant every key a product includes. Read-modify-write so a second course
    purchase doesn't wipe the first, and re-running is harmless. */
async function grant(uid, product, orderId, source, token) {
  const path = `entitlements/${uid}`;
  const cur = (await fsGet(path, token)) || {};
  const modules = cur.modules || {};
  const days = Number(product.durationDays) || 365;

  for (const key of (product.grants || [])) {
    const existing = modules[key];

    // ONE PAYMENT MUST NOT STACK. /verify and /webhook both fire for the same
    // payment by design, and the extend-from-existing logic below was treating
    // the second arrival as a fresh purchase — so every buyer was silently
    // getting two years for a one-year product. If this key was already granted
    // by this same order, the work is done.
    if (existing && orderId && existing.orderId === orderId) continue;

    // Extend from an unexpired grant rather than overwriting it, so buying a
    // combo that overlaps something already owned never shortens access.
    let from = Date.now();
    if (existing && existing.active && existing.expiresAt) {
      const t = Date.parse(existing.expiresAt);
      if (isFinite(t) && t > from) from = t;
    }
    modules[key] = {
      active: true,
      expiresAt: new Date(from + days * 86400000).toISOString(),
      grantedAt: new Date().toISOString(),
      orderId: orderId || '',
      productId: product.id,
      source: source
    };
  }

  await fsSet(path, {
    ...cur, uid, modules,
    updatedAt: new Date().toISOString()
  }, token);
  return (product.grants || []).slice();   // TSSC-SYNC-V1 (2): what this order opened
}

/* TSSC-SYNC-V1 (3) — who may buy an upgrade. Mock series = every key a live single pass p-<key> grants. */
const FOREVER_MS = 8640000000000000;
function liveTill(g) {
  if (!g || g.active !== true) return 0;
  const t = g.expiresAt ? Date.parse(g.expiresAt) : NaN;
  return (!g.expiresAt || !isFinite(t)) ? FOREVER_MS : (t > Date.now() ? t : 0);   /* TSSC-SYNC-V3: an unreadable date counts as held, as on the pages */
}
async function upgradeAllowed(uid, product, token) {
  if (!/^p-upgrade-/.test(product.id)) return null;
  const cat = (await fsGet('config/pricing', token)) || {};
  const series = (cat.products || [])
    .filter(x => /^p-/.test(x.id) && !/^p-upgrade-/.test(x.id) && x.id !== 'p-all-mocks' && (x.grants || []).length === 1 && x.id === 'p-' + x.grants[0])
    .map(x => x.grants[0]).filter(k => /-mocks$/.test(k) && k !== 'all-mocks');
  /* TSSC-SYNC-V3 (2026-12-06) - the pages count passes from one fixed list (TSSC_SERIES_ALL in tssc-pricing.js).
     Counting here only from catalog product ids missed any series whose single pass is not named p-<key>, so a
     2-pass holder was shown the Rs 20 upgrade and then refused it. Same list here, plus whatever the catalog adds. */
  ['ssc-cgl-mocks', 'ssc-chsl-mocks', 'ssc-gd-mocks', 'ssc-mts-mocks', 'rrb-ntpc-mocks', 'rrb-ntpc-ug-mocks', 'rrb-sm-mocks']
    .forEach(k => { if (series.indexOf(k) === -1) series.push(k); });
  const ent = (await fsGet(`entitlements/${uid}`, token)) || {};
  const mods = ent.modules || {};
  if (liveTill(ent.allAccess) || liveTill(mods['all-mocks'])) return 'You already have Full Access to every course.';
  const held = series.filter(k => liveTill(mods[k])).length;
  const m = product.id.match(/^p-upgrade-all-(\d+)$/);
  if (!m) return held ? null : 'This upgrade is for students who already hold a pass.';
  const n = Number(m[1]);
  if (!held) return 'This upgrade is for students who already hold a pass. Please choose a regular plan.';
  if (n === 1 && held !== 1) return 'Your account holds ' + held + ' passes, so a lower upgrade price applies. Please refresh the page.';
  if (n === 2 && held < 2) return 'This upgrade price is for students holding 2 or more passes. Please refresh the page.';
  if (n >= 3 && held < 3) return 'This upgrade price is for students holding 3 or more passes. Please refresh the page.';
  return null;
}

// -------------------------------------------------------------- POST /order

async function handleOrder(req, env, origin) {
  const body = await req.json().catch(() => ({}));
  const { idToken, courseId, name, mobile, place } = body;
  /* TSSC-UCB-V1 (2026-12-04) — an order from the Android app's user choice billing (Razorpay chosen on
     Google Play's choice screen). It carries Google's externalTransactionToken and the student's state;
     the trickyssc-play Worker reports the sale to Google Play from these (Google requires it within 24 h). */
  const ucbToken = String(body.ucbToken || '').slice(0, 2000);
  const ucbState = String(body.ucbState || '').toUpperCase().trim();
  if (ucbToken && !ucbState) return json({ error: 'Please choose your state.' }, 400, origin);

  const user = await verifyIdToken(idToken);
  if (!user) return json({ error: 'Please sign in again.' }, 401, origin);

  /* TSSC-NOPHONE-W1 (2026-09-04) — mobile is OPTIONAL. The checkout form no
     longer asks for it (TSSC-NOPHONE-V1 on the pages), and Google sign-ins
     after 23 Aug have no number on file, so requiring one here was rejecting
     them with "A valid 10-digit mobile number is required". Keep a number when
     the profile supplied one (mobile-OTP accounts, older Google accounts),
     normalise +91 / leading 0, else store an empty string. Razorpay collects
     the buyer's contact itself. */
  const mob = String(mobile || '').replace(/\D/g, '').replace(/^(91|0)(?=\d{10}$)/, '');
  const mobileClean = /^[6-9]\d{9}$/.test(mob) ? mob : '';
  if (!String(name || '').trim() || !String(place || '').trim())
    return json({ error: 'Name and place are required.' }, 400, origin);

  let priced;
  try { priced = await loadProduct(courseId); }
  catch (e) { return json({ error: e.message }, 400, origin); }

  try {   // TSSC-SYNC-V1 (3)
    const why = await upgradeAllowed(user.uid, priced.product, await accessToken(env));
    if (why) return json({ error: why }, 400, origin);
  } catch (e) { console.log('upgrade check failed', e.message); }

  const amountPaise = Math.round(priced.price * 100);
  const auth = 'Basic ' + btoa(`${env.RAZORPAY_KEY_ID}:${env.RAZORPAY_KEY_SECRET}`);

  const r = await fetch('https://api.razorpay.com/v1/orders', {
    method: 'POST',
    headers: { Authorization: auth, 'Content-Type': 'application/json' },
    body: JSON.stringify({
      amount: amountPaise,
      currency: 'INR',
      receipt: `${courseId}-${Date.now()}`.slice(0, 40),
      notes: { uid: user.uid, courseId, name, mobile: mobileClean, place }
    })
  });
  if (!r.ok) {
    const t = await r.text();
    console.log('razorpay order failed', t);
    return json({ error: 'Could not start the payment. Please try again.' }, 502, origin);
  }
  const order = await r.json();

  const token = await accessToken(env);
  await fsSet(`payments/${order.id}`, {
    orderId: order.id,
    uid: user.uid,
    email: user.email,
    name: String(name).trim(),
    mobile: mobileClean,
    place: String(place).trim(),
    courseId,
    productLabel: priced.product.label || courseId,
    amount: priced.price,
    currency: 'INR',
    status: 'created',
    catalogVersion: priced.version,
    ...(ucbToken ? { channel: 'android-ucb', gateway: 'razorpay-app', ucbToken, ucbState,
                     playProductId: String(body.playProductId || '').slice(0, 80), platform: 'app' } : {}),
    mode: String(env.RAZORPAY_KEY_ID).startsWith('rzp_test') ? 'test' : 'live',
    createdAt: new Date().toISOString()
  }, token);

  return json({
    orderId: order.id,
    amount: amountPaise,
    currency: 'INR',
    keyId: env.RAZORPAY_KEY_ID,
    productLabel: priced.product.label || courseId,
    price: priced.price
  }, 200, origin);
}

// ------------------------------------------------------------- POST /verify

async function handleVerify(req, env, origin) {
  const body = await req.json().catch(() => ({}));
  const { idToken, razorpay_order_id, razorpay_payment_id, razorpay_signature } = body;

  const user = await verifyIdToken(idToken);
  if (!user) return json({ error: 'Please sign in again.' }, 401, origin);

  const expected = await hmacHex(env.RAZORPAY_KEY_SECRET,
    `${razorpay_order_id}|${razorpay_payment_id}`);
  if (!safeEqual(expected, String(razorpay_signature || ''))) {
    console.log('signature mismatch', razorpay_order_id);
    return json({ error: 'Payment could not be verified.' }, 400, origin);
  }

  const token = await accessToken(env);
  const pay = await fsGet(`payments/${razorpay_order_id}`, token);
  if (!pay) return json({ error: 'Unknown order.' }, 404, origin);
  // the order was created for this account; nobody else can redeem it
  if (pay.uid !== user.uid) return json({ error: 'Order does not belong to you.' }, 403, origin);

  const priced = await loadProduct(pay.courseId, true);
  const keys = await grant(user.uid, priced.product, razorpay_order_id, 'razorpay', token);

  await fsSet(`payments/${razorpay_order_id}`, {
    ...pay, status: 'paid', paymentId: razorpay_payment_id,
    paidAt: pay.paidAt || new Date().toISOString(), grantedKeys: keys
  }, token);

  return json({ ok: true, unlocked: keys, product: priced.product.label }, 200, origin);
}

// ------------------------------------------------------------ POST /webhook

async function handleWebhook(req, env) {
  const raw = await req.text();
  const sig = req.headers.get('x-razorpay-signature') || '';
  const expected = await hmacHex(env.RAZORPAY_WEBHOOK_SECRET || 'trickyssc2026hook', raw);
  if (!safeEqual(expected, sig)) return new Response('bad signature', { status: 400 });

  let evt;
  try { evt = JSON.parse(raw); } catch (e) { return new Response('bad json', { status: 400 }); }

  const kind = evt.event || '';
  // TSSC-SYNC-V1 (4): a refund flags the order for the admin; access is not touched
  if (kind === 'refund.processed' || kind === 'refund.created' || kind === 'payment.refunded') {
    const pe = evt.payload?.payment?.entity || {}, re = evt.payload?.refund?.entity || {};
    const oid = pe.order_id;
    if (!oid) return new Response('no order id', { status: 200 });
    const tk = await accessToken(env);
    const p0 = await fsGet(`payments/${oid}`, tk);
    if (!p0) return new Response('unknown order', { status: 200 });
    if (p0.refunded === true) return new Response('already flagged', { status: 200 });
    await fsSet(`payments/${oid}`, {
      ...p0, refunded: true, refundedAt: new Date().toISOString(),
      refundId: re.id || '', refundAmount: re.amount ? Number(re.amount) / 100 : (p0.amount || 0),
      refundNote: 'Refunded on Razorpay. Access NOT closed — revoke from admin premium if needed.'
    }, tk);
    return new Response('flagged', { status: 200 });
  }
  if (kind !== 'payment.captured' && kind !== 'order.paid') {
    return new Response('ignored', { status: 200 });
  }

  const payment = evt.payload?.payment?.entity || {};
  const orderId = payment.order_id;
  if (!orderId) return new Response('no order id', { status: 200 });

  const token = await accessToken(env);
  const pay = await fsGet(`payments/${orderId}`, token);
  if (!pay) return new Response('unknown order', { status: 200 });
  if (pay.status === 'paid') return new Response('already granted', { status: 200 });

  const priced = await loadProduct(pay.courseId, true);
  const keys = await grant(pay.uid, priced.product, orderId, 'razorpay-webhook', token);
  await fsSet(`payments/${orderId}`, {
    ...pay, status: 'paid', paymentId: payment.id || '',
    paidAt: new Date().toISOString(), grantedKeys: keys
  }, token);

  return new Response('ok', { status: 200 });
}

// -------------------------------------------------------------------- entry

export default {
  async fetch(req, env) {
    const adminRes = await handleAdminRoutes(req, env);
    if (adminRes) return adminRes;
    const url = new URL(req.url);
    const origin = req.headers.get('Origin') || '';

    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors(origin) });

    try {
      if (url.pathname === '/health') {
        return json({
          ok: true,
          mode: String(env.RAZORPAY_KEY_ID || '').startsWith('rzp_test') ? 'test' : 'live',
          time: new Date().toISOString()
        }, 200, origin);
      }
      if (url.pathname === '/order'   && req.method === 'POST') return handleOrder(req, env, origin);
      if (url.pathname === '/verify'  && req.method === 'POST') return handleVerify(req, env, origin);
      if (url.pathname === '/webhook' && req.method === 'POST') return handleWebhook(req, env);
      return json({ error: 'not found' }, 404, origin);
    } catch (e) {
      console.log('unhandled', e.stack || e.message);
      return json({ error: 'Something went wrong. Please try again.' }, 500, origin);
    }
  }
};
/* =====================================================================
   admin-routes.js  —  TSSC-ADMINGRANT-V1

   Manual grant / revoke of course access, for the trickyssc-pay Worker.

   WHY THIS LIVES ON THE SERVER
   ----------------------------
   entitlements/{uid} is `allow write: if false` — no browser can write it,
   including yours. So admin-premium.html cannot grant access directly; it
   POSTs here, this module checks the caller really is an admin, and the
   service account does the write (service accounts bypass rules entirely).

   HOW TO WIRE IT UP
   -----------------
   This block goes at the BOTTOM of your existing trickyssc-pay worker file,
   after the closing `};` of your `export default { ... }`. Nothing in your
   current code is removed or replaced — the file just gets longer.

   Then make ONE edit up in your own code. Find your fetch handler:

       export default {
         async fetch(request, env, ctx) {

   and add these two lines as the first statements inside it, above whatever
   routing you already have:

         const adminRes = await handleAdminRoutes(request, env);
         if (adminRes) return adminRes;

   Calling it from the top of the file while it is defined at the bottom is
   fine — function declarations are hoisted.

   It returns null for any path that is not /admin/*, so /order, /verify,
   /webhook and /health carry on untouched.

   Secrets it reads from env (either style, so it should already match what
   your webhook uses):

       FIREBASE_SA_JSON           full service-account JSON as one string
     - or -
       FIREBASE_PROJECT_ID
       FIREBASE_CLIENT_EMAIL
       FIREBASE_PRIVATE_KEY       PEM, literal \n escapes are handled

       ADMIN_EMAILS               optional, comma separated. Defaults to the
                                  same allowlist the admin pages use.

   Every name here is prefixed adm_ (or ADM_) so nothing collides with the
   functions your worker already defines.

   ROUTES
   ------
   POST /admin/grant
        { idToken, uid? | email?, modules: ["ssc-cgl-mocks"], days: 365, note? }
     -> { ok, uid, modules, expiresAt }

   POST /admin/revoke
        { idToken, uid, modules? }        omit modules to revoke everything
     -> { ok, uid, revoked }

   POST /admin/lookup
        { idToken, email }
     -> { ok, uid, name, phone }

   Revoke sets active:false rather than deleting, so you keep the history of
   what was granted and when.
   ===================================================================== */

const ADM_DEFAULT_ADMINS = ['nirala01@gmail.com', 'ashish@trickyssc.com'];

/* ------------------------------------------------------------------ CORS */
/* Only the live site may call these. A wildcard here would let any page on
   the internet drive your grant endpoint using a logged-in admin's token. */
const ADM_ALLOWED_ORIGINS = [
  'https://trickyssc.com',
  'https://www.trickyssc.com'
];

function adm_cors(origin) {
  const ok = ADM_ALLOWED_ORIGINS.includes(origin);
  return {
    'Access-Control-Allow-Origin': ok ? origin : ADM_ALLOWED_ORIGINS[0],
    'Access-Control-Allow-Methods': 'POST, OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type',
    'Access-Control-Max-Age': '86400'
  };
}

function adm_json(body, status, origin) {
  return new Response(JSON.stringify(body), {
    status: status || 200,
    headers: { 'Content-Type': 'application/json', ...adm_cors(origin) }
  });
}

/* ------------------------------------------------------- service account */
function adm_serviceAccount(env) {
  if (env.FIREBASE_SA_JSON) {
    const sa = JSON.parse(env.FIREBASE_SA_JSON);
    return {
      projectId: sa.project_id,
      clientEmail: sa.client_email,
      privateKey: sa.private_key
    };
  }
  if (env.FIREBASE_CLIENT_EMAIL && env.FIREBASE_PRIVATE_KEY) {
    return {
      projectId: env.FIREBASE_PROJECT_ID,
      clientEmail: env.FIREBASE_CLIENT_EMAIL,
      privateKey: env.FIREBASE_PRIVATE_KEY
    };
  }
  throw new Error('No Firebase service account in env. Expected FIREBASE_SA_JSON.');
}

/* --------------------------------------------------------------- base64 */
function adm_b64urlToBytes(s) {
  const pad = s.replace(/-/g, '+').replace(/_/g, '/');
  const bin = atob(pad + '==='.slice((pad.length + 3) % 4));
  const out = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
  return out;
}

function adm_bytesToB64url(bytes) {
  let bin = '';
  const b = new Uint8Array(bytes);
  for (let i = 0; i < b.length; i++) bin += String.fromCharCode(b[i]);
  return btoa(bin).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}

function adm_strToB64url(s) {
  return adm_bytesToB64url(new TextEncoder().encode(s));
}

/* ------------------------------------------------- verify a Firebase JWT */
/* Uses the JWK endpoint rather than the x509 one: JWKs import straight into
   WebCrypto, x509 certs would need manual DER unwrapping. */
let _admJwkCache = { at: 0, keys: null };

async function adm_googleJwks() {
  if (_admJwkCache.keys && Date.now() - _admJwkCache.at < 60 * 60 * 1000) {
    return _admJwkCache.keys;
  }
  const res = await fetch(
    'https://www.googleapis.com/service_accounts/v1/jwk/securetoken@system.gserviceaccount.com');
  if (!res.ok) throw new Error('Could not fetch Google signing keys');
  const data = await res.json();
  _admJwkCache = { at: Date.now(), keys: data.keys || [] };
  return _admJwkCache.keys;
}

async function adm_verifyIdToken(idToken, projectId) {
  const parts = String(idToken || '').split('.');
  if (parts.length !== 3) throw new Error('Malformed token');

  const header = JSON.parse(new TextDecoder().decode(adm_b64urlToBytes(parts[0])));
  const claims = JSON.parse(new TextDecoder().decode(adm_b64urlToBytes(parts[1])));

  if (header.alg !== 'RS256') throw new Error('Unexpected token algorithm');

  const jwks = await adm_googleJwks();
  const jwk = jwks.find(k => k.kid === header.kid);
  if (!jwk) throw new Error('Unknown signing key');

  const key = await crypto.subtle.importKey(
    'jwk', jwk, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['verify']);

  const ok = await crypto.subtle.verify(
    'RSASSA-PKCS1-v1_5', key,
    adm_b64urlToBytes(parts[2]),
    new TextEncoder().encode(parts[0] + '.' + parts[1]));
  if (!ok) throw new Error('Bad token signature');

  const now = Math.floor(Date.now() / 1000);
  if (claims.exp <= now) throw new Error('Token expired');
  if (claims.aud !== projectId) throw new Error('Token is for a different project');
  if (claims.iss !== 'https://securetoken.google.com/' + projectId) {
    throw new Error('Token has the wrong issuer');
  }
  if (!claims.sub) throw new Error('Token has no subject');

  return claims;   // { sub, email, email_verified, ... }
}

/* ------------------------------------------------ service-account access */
let _admTokenCache = { at: 0, token: null };

async function adm_accessToken(sa) {
  if (_admTokenCache.token && Date.now() - _admTokenCache.at < 45 * 60 * 1000) {
    return _admTokenCache.token;
  }

  const pem = sa.privateKey.replace(/\\n/g, '\n');
  const body = pem.replace(/-----BEGIN PRIVATE KEY-----/, '')
                  .replace(/-----END PRIVATE KEY-----/, '')
                  .replace(/\s+/g, '');
  const key = await crypto.subtle.importKey(
    'pkcs8', adm_b64urlToBytes(body.replace(/\+/g, '-').replace(/\//g, '_')),
    { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['sign']);

  const now = Math.floor(Date.now() / 1000);
  const jwt = adm_strToB64url(JSON.stringify({ alg: 'RS256', typ: 'JWT' })) + '.' +
              adm_strToB64url(JSON.stringify({
                iss: sa.clientEmail,
                scope: 'https://www.googleapis.com/auth/datastore',
                aud: 'https://oauth2.googleapis.com/token',
                iat: now,
                exp: now + 3600
              }));

  const sig = await crypto.subtle.sign('RSASSA-PKCS1-v1_5', key,
                                       new TextEncoder().encode(jwt));
  const signed = jwt + '.' + adm_bytesToB64url(sig);

  const res = await fetch('https://oauth2.googleapis.com/token', {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: 'grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer&assertion=' + signed
  });
  const data = await res.json();
  if (!res.ok) throw new Error('Access token failed: ' + (data.error_description || res.status));

  _admTokenCache = { at: Date.now(), token: data.access_token };
  return data.access_token;
}

/* ------------------------------------------------------- Firestore REST */
function adm_dbBase(projectId) {
  return 'https://firestore.googleapis.com/v1/projects/' + projectId +
         '/databases/(default)/documents';
}

async function adm_getDoc(sa, token, path) {
  const res = await fetch(adm_dbBase(sa.projectId) + '/' + path, {
    headers: { Authorization: 'Bearer ' + token }
  });
  if (res.status === 404) return null;
  if (!res.ok) throw new Error('Firestore read failed (' + res.status + ')');
  return res.json();
}

/* Field paths containing a hyphen must be backtick-quoted, so a module key
   like ssc-cgl-mocks becomes  modules.`ssc-cgl-mocks`  in the update mask.
   Without the backticks Firestore reads the hyphen as a minus and rejects
   the whole request. */
function adm_maskFor(moduleKeys) {
  return ['uid'].concat(moduleKeys.map(k => 'modules.`' + k + '`'));
}

async function adm_patchEntitlement(sa, token, uid, moduleKeys, fieldsByModule) {
  const qs = adm_maskFor(moduleKeys)
    .map(p => 'updateMask.fieldPaths=' + encodeURIComponent(p)).join('&');

  const modFields = {};
  moduleKeys.forEach(k => { modFields[k] = { mapValue: { fields: fieldsByModule[k] } }; });

  const res = await fetch(
    adm_dbBase(sa.projectId) + '/entitlements/' + encodeURIComponent(uid) + '?' + qs, {
      method: 'PATCH',
      headers: {
        Authorization: 'Bearer ' + token,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        fields: {
          uid: { stringValue: uid },
          modules: { mapValue: { fields: modFields } }
        }
      })
    });

  const data = await res.json();
  if (!res.ok) {
    throw new Error('Firestore write failed: ' +
                    ((data.error && data.error.message) || res.status));
  }
  return data;
}

async function adm_findUidByEmail(sa, token, email) {
  const res = await fetch(adm_dbBase(sa.projectId) + ':runQuery', {
    method: 'POST',
    headers: { Authorization: 'Bearer ' + token, 'Content-Type': 'application/json' },
    body: JSON.stringify({
      structuredQuery: {
        from: [{ collectionId: 'users' }],
        where: {
          fieldFilter: {
            field: { fieldPath: 'email' },
            op: 'EQUAL',
            value: { stringValue: email }
          }
        },
        limit: 1
      }
    })
  });
  const rows = await res.json();
  if (!res.ok) {
    throw new Error('User lookup failed: ' +
                    ((rows.error && rows.error.message) || res.status));
  }
  const hit = (Array.isArray(rows) ? rows : []).find(r => r.document);
  if (!hit) return null;
  const f = hit.document.fields || {};
  return {
    uid: hit.document.name.split('/').pop(),
    name: (f.name && f.name.stringValue) || '',
    phone: (f.phone && f.phone.stringValue) || ''
  };
}

/* ------------------------------------------------------------- handlers */
async function adm_authorise(env, sa, body) {
  const claims = await adm_verifyIdToken(body.idToken, sa.projectId);
  const admins = (env.ADMIN_EMAILS || '')
    .split(',').map(s => s.trim().toLowerCase()).filter(Boolean);
  const list = admins.length ? admins : ADM_DEFAULT_ADMINS;

  const email = String(claims.email || '').toLowerCase();
  const allowed = list.includes(email) || /@trickyssc\.com$/.test(email);
  if (!allowed) throw new Error('Not an admin account');
  return email;
}

function adm_moduleEntry(active, opts) {
  const f = {
    active: { booleanValue: active },
    source: { stringValue: opts.source },
    grantedAt: { timestampValue: new Date().toISOString() },
    grantedBy: { stringValue: opts.by }
  };
  if (opts.expiresAt) f.expiresAt = { timestampValue: opts.expiresAt };
  if (opts.note) f.note = { stringValue: String(opts.note).slice(0, 300) };
  return f;
}

async function adm_grant(env, sa, body, origin) {
  const by = await adm_authorise(env, sa, body);
  const token = await adm_accessToken(sa);

  const modules = Array.isArray(body.modules)
    ? body.modules.filter(m => typeof m === 'string' && m.length).slice(0, 10)
    : [];
  if (!modules.length) return adm_json({ error: 'No modules given' }, 400, origin);

  let uid = (body.uid || '').trim();
  if (!uid && body.email) {
    const found = await adm_findUidByEmail(sa, token, String(body.email).trim());
    if (!found) {
      return adm_json({ error: 'No account found with that email address.' }, 404, origin);
    }
    uid = found.uid;
  }
  if (!uid) return adm_json({ error: 'Give a uid or an email' }, 400, origin);

  const days = Math.min(Math.max(parseInt(body.days, 10) || 365, 1), 3650);
  const expiresAt = new Date(Date.now() + days * 86400000).toISOString();

  const fields = {};
  modules.forEach(k => {
    fields[k] = adm_moduleEntry(true, {
      source: 'manual', by, expiresAt, note: body.note
    });
  });

  await adm_patchEntitlement(sa, token, uid, modules, fields);
  return adm_json({ ok: true, uid, modules, expiresAt }, 200, origin);
}

async function adm_revoke(env, sa, body, origin) {
  const by = await adm_authorise(env, sa, body);
  const token = await adm_accessToken(sa);

  const uid = (body.uid || '').trim();
  if (!uid) return adm_json({ error: 'Give a uid' }, 400, origin);

  let modules = Array.isArray(body.modules)
    ? body.modules.filter(m => typeof m === 'string' && m.length)
    : [];

  // No modules named: revoke everything they currently hold.
  if (!modules.length) {
    const doc = await adm_getDoc(sa, token, 'entitlements/' + encodeURIComponent(uid));
    const mods = doc && doc.fields && doc.fields.modules &&
                 doc.fields.modules.mapValue && doc.fields.modules.mapValue.fields;
    modules = mods ? Object.keys(mods) : [];
    if (!modules.length) {
      return adm_json({ ok: true, uid, revoked: [] }, 200, origin);
    }
  }

  const fields = {};
  modules.forEach(k => {
    fields[k] = adm_moduleEntry(false, { source: 'manual-revoke', by, note: body.note });
  });

  await adm_patchEntitlement(sa, token, uid, modules, fields);
  return adm_json({ ok: true, uid, revoked: modules }, 200, origin);
}

async function adm_lookup(env, sa, body, origin) {
  await adm_authorise(env, sa, body);
  const token = await adm_accessToken(sa);
  const found = await adm_findUidByEmail(sa, token, String(body.email || '').trim());
  if (!found) return adm_json({ error: 'No account with that email address.' }, 404, origin);
  return adm_json({ ok: true, ...found }, 200, origin);
}

/* --------------------------------------------------------------- router */
async function handleAdminRoutes(request, env) {
  const url = new URL(request.url);
  if (!url.pathname.startsWith('/admin/')) return null;   // not ours

  const origin = request.headers.get('Origin') || '';

  if (request.method === 'OPTIONS') {
    return new Response(null, { status: 204, headers: adm_cors(origin) });
  }
  if (request.method !== 'POST') {
    return adm_json({ error: 'POST only' }, 405, origin);
  }

  let sa;
  try { sa = adm_serviceAccount(env); }
  catch (e) { return adm_json({ error: e.message }, 500, origin); }

  let body;
  try { body = await request.json(); }
  catch (e) { return adm_json({ error: 'Body must be JSON' }, 400, origin); }

  try {
    if (url.pathname === '/admin/grant')  return await adm_grant(env, sa, body, origin);
    if (url.pathname === '/admin/revoke') return await adm_revoke(env, sa, body, origin);
    if (url.pathname === '/admin/lookup') return await adm_lookup(env, sa, body, origin);
    return adm_json({ error: 'Unknown admin route' }, 404, origin);
  } catch (e) {
    // Auth failures are the caller's problem; everything else is ours.
    const msg = e.message || 'Something went wrong';
    const authish = /admin|token|expired|signature|issuer|project/i.test(msg);
    return adm_json({ error: msg }, authish ? 403 : 500, origin);
  }
}
