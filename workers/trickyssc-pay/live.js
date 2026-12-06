var __defProp = Object.defineProperty;
var __name = (target, value) => __defProp(target, "name", { value, configurable: true });

// worker.js
var PROJECT = "trickyssc-17bb3";
var WEB_API_KEY = "AIzaSyC4kjEYEZ6Zit9su9V5xpUhMd7vLhE90zA";
var FS = `https://firestore.googleapis.com/v1/projects/${PROJECT}/databases/(default)/documents`;
var ALLOWED_ORIGINS = [
  "https://trickyssc.com",
  "https://www.trickyssc.com",
  "http://localhost:5500",
  // handy while testing locally
  "http://127.0.0.1:5500"
];
function cors(origin) {
  const ok = ALLOWED_ORIGINS.includes(origin) ? origin : ALLOWED_ORIGINS[0];
  return {
    "Access-Control-Allow-Origin": ok,
    "Access-Control-Allow-Methods": "POST, GET, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Access-Control-Max-Age": "86400"
  };
}
__name(cors, "cors");
function json(data, status, origin) {
  return new Response(JSON.stringify(data), {
    status: status || 200,
    headers: { "Content-Type": "application/json", ...cors(origin) }
  });
}
__name(json, "json");
var enc = new TextEncoder();
async function hmacHex(secret, message) {
  const key = await crypto.subtle.importKey(
    "raw",
    enc.encode(secret),
    { name: "HMAC", hash: "SHA-256" },
    false,
    ["sign"]
  );
  const sig = await crypto.subtle.sign("HMAC", key, enc.encode(message));
  return [...new Uint8Array(sig)].map((b) => b.toString(16).padStart(2, "0")).join("");
}
__name(hmacHex, "hmacHex");
function safeEqual(a, b) {
  if (typeof a !== "string" || typeof b !== "string" || a.length !== b.length) return false;
  let diff = 0;
  for (let i = 0; i < a.length; i++) diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return diff === 0;
}
__name(safeEqual, "safeEqual");
async function verifyIdToken(idToken) {
  if (!idToken || typeof idToken !== "string") return null;
  const r = await fetch(
    `https://identitytoolkit.googleapis.com/v1/accounts:lookup?key=${WEB_API_KEY}`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ idToken })
    }
  );
  if (!r.ok) return null;
  const d = await r.json();
  const u = d.users && d.users[0];
  if (!u || !u.localId) return null;
  return { uid: u.localId, email: u.email || "" };
}
__name(verifyIdToken, "verifyIdToken");
var _tokenCache = { token: null, exp: 0 };
function b64url(buf) {
  return btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}
__name(b64url, "b64url");
function pemToBinary(pem) {
  const body = pem.replace(/-----[A-Z ]+-----/g, "").replace(/\s+/g, "");
  const raw = atob(body);
  const out = new Uint8Array(raw.length);
  for (let i = 0; i < raw.length; i++) out[i] = raw.charCodeAt(i);
  return out.buffer;
}
__name(pemToBinary, "pemToBinary");
async function accessToken(env) {
  const now = Math.floor(Date.now() / 1e3);
  if (_tokenCache.token && _tokenCache.exp - 60 > now) return _tokenCache.token;
  const sa = JSON.parse(env.FIREBASE_SA_JSON);
  const header = b64url(enc.encode(JSON.stringify({ alg: "RS256", typ: "JWT" })));
  const claim = b64url(enc.encode(JSON.stringify({
    iss: sa.client_email,
    scope: "https://www.googleapis.com/auth/datastore",
    aud: "https://oauth2.googleapis.com/token",
    iat: now,
    exp: now + 3600
  })));
  const key = await crypto.subtle.importKey(
    "pkcs8",
    pemToBinary(sa.private_key),
    { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" },
    false,
    ["sign"]
  );
  const sig = b64url(await crypto.subtle.sign(
    "RSASSA-PKCS1-v1_5",
    key,
    enc.encode(`${header}.${claim}`)
  ));
  const r = await fetch("https://oauth2.googleapis.com/token", {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({
      grant_type: "urn:ietf:params:oauth:grant-type:jwt-bearer",
      assertion: `${header}.${claim}.${sig}`
    })
  });
  if (!r.ok) throw new Error("service account auth failed: " + await r.text());
  const d = await r.json();
  _tokenCache = { token: d.access_token, exp: now + (d.expires_in || 3600) };
  return d.access_token;
}
__name(accessToken, "accessToken");
function toFs(v) {
  if (v === null || v === void 0) return { nullValue: null };
  if (typeof v === "string") return { stringValue: v };
  if (typeof v === "boolean") return { booleanValue: v };
  if (typeof v === "number")
    return Number.isInteger(v) ? { integerValue: String(v) } : { doubleValue: v };
  if (v instanceof Date) return { timestampValue: v.toISOString() };
  if (Array.isArray(v)) return { arrayValue: { values: v.map(toFs) } };
  return { mapValue: { fields: toFsFields(v) } };
}
__name(toFs, "toFs");
function toFsFields(o) {
  const f = {};
  for (const k of Object.keys(o)) f[k] = toFs(o[k]);
  return f;
}
__name(toFsFields, "toFsFields");
function fromFs(v) {
  if (!v) return null;
  if ("stringValue" in v) return v.stringValue;
  if ("integerValue" in v) return parseInt(v.integerValue, 10);
  if ("doubleValue" in v) return Number(v.doubleValue);
  if ("booleanValue" in v) return v.booleanValue;
  if ("timestampValue" in v) return v.timestampValue;
  if ("nullValue" in v) return null;
  if ("arrayValue" in v) return (v.arrayValue.values || []).map(fromFs);
  if ("mapValue" in v) return fromFsFields(v.mapValue.fields || {});
  return null;
}
__name(fromFs, "fromFs");
function fromFsFields(f) {
  const o = {};
  for (const k of Object.keys(f)) o[k] = fromFs(f[k]);
  return o;
}
__name(fromFsFields, "fromFsFields");
async function fsGet(path, token) {
  const url = token ? `${FS}/${path}` : `${FS}/${path}?key=${WEB_API_KEY}`;
  const r = await fetch(url, token ? { headers: { Authorization: "Bearer " + token } } : {});
  if (r.status === 404) return null;
  if (!r.ok) throw new Error(`firestore read ${path}: ${r.status}`);
  const d = await r.json();
  return d.fields ? fromFsFields(d.fields) : {};
}
__name(fsGet, "fsGet");
async function fsSet(path, obj, token) {
  const r = await fetch(`${FS}/${path}`, {
    method: "PATCH",
    headers: { Authorization: "Bearer " + token, "Content-Type": "application/json" },
    body: JSON.stringify({ fields: toFsFields(obj) })
  });
  if (!r.ok) throw new Error(`firestore write ${path}: ${r.status} ${await r.text()}`);
  return true;
}
__name(fsSet, "fsSet");
async function loadProduct(courseId, paidAlready) {
  const cat = await fsGet("config/pricing");
  if (!cat || !Array.isArray(cat.products) || !cat.products.length) {
    throw new Error("config/pricing is missing or empty \u2014 publish it in admin-pricing.html");
  }
  const p = cat.products.find((x) => x.id === courseId);
  if (!p) throw new Error("unknown course: " + courseId);
  if (paidAlready) return { product: p, price: Number(p.price), version: cat.version || 0 };
  if (p.live === false) throw new Error("this course is not on sale");
  const price = Number(p.price);
  if (!(price > 0)) throw new Error("course has no valid price");
  return { product: p, price, version: cat.version || 0 };
}
__name(loadProduct, "loadProduct");
async function grant(uid, product, orderId, source, token) {
  const path = `entitlements/${uid}`;
  const cur = await fsGet(path, token) || {};
  const modules = cur.modules || {};
  const days = Number(product.durationDays) || 365;
  for (const key of product.grants || []) {
    const existing = modules[key];
    if (existing && orderId && existing.orderId === orderId) continue;
    let from = Date.now();
    if (existing && existing.active && existing.expiresAt) {
      const t = Date.parse(existing.expiresAt);
      if (isFinite(t) && t > from) from = t;
    }
    modules[key] = {
      active: true,
      expiresAt: new Date(from + days * 864e5).toISOString(),
      grantedAt: (/* @__PURE__ */ new Date()).toISOString(),
      orderId: orderId || "",
      productId: product.id,
      source
    };
  }
  await fsSet(path, {
    ...cur,
    uid,
    modules,
    updatedAt: (/* @__PURE__ */ new Date()).toISOString()
  }, token);
  return (product.grants || []).slice();
}
__name(grant, "grant");
var FOREVER_MS = 864e13;
function liveTill(g) {
  if (!g || g.active !== true) return 0;
  const t = g.expiresAt ? Date.parse(g.expiresAt) : NaN;
  return !g.expiresAt || !isFinite(t) ? FOREVER_MS : t > Date.now() ? t : 0;
}
__name(liveTill, "liveTill");
async function upgradeAllowed(uid, product, token) {
  if (!/^p-upgrade-/.test(product.id)) return null;
  const cat = await fsGet("config/pricing", token) || {};
  const series = (cat.products || []).filter((x) => /^p-/.test(x.id) && !/^p-upgrade-/.test(x.id) && x.id !== "p-all-mocks" && (x.grants || []).length === 1 && x.id === "p-" + x.grants[0]).map((x) => x.grants[0]).filter((k) => /-mocks$/.test(k) && k !== "all-mocks");
  ["ssc-cgl-mocks", "ssc-chsl-mocks", "ssc-gd-mocks", "ssc-mts-mocks", "rrb-ntpc-mocks", "rrb-ntpc-ug-mocks", "rrb-sm-mocks"].forEach((k) => {
    if (series.indexOf(k) === -1) series.push(k);
  });
  const ent = await fsGet(`entitlements/${uid}`, token) || {};
  const mods = ent.modules || {};
  if (liveTill(ent.allAccess) || liveTill(mods["all-mocks"])) return "You already have Full Access to every course.";
  const held = series.filter((k) => liveTill(mods[k])).length;
  const m = product.id.match(/^p-upgrade-all-(\d+)$/);
  if (!m) return held ? null : "This upgrade is for students who already hold a pass.";
  const n = Number(m[1]);
  if (!held) return "This upgrade is for students who already hold a pass. Please choose a regular plan.";
  if (n === 1 && held !== 1) return "Your account holds " + held + " passes, so a lower upgrade price applies. Please refresh the page.";
  if (n === 2 && held < 2) return "This upgrade price is for students holding 2 or more passes. Please refresh the page.";
  if (n >= 3 && held < 3) return "This upgrade price is for students holding 3 or more passes. Please refresh the page.";
  return null;
}
__name(upgradeAllowed, "upgradeAllowed");
async function handleOrder(req, env, origin) {
  const body = await req.json().catch(() => ({}));
  const { idToken, courseId, name, mobile, place } = body;
  const ucbToken = String(body.ucbToken || "").slice(0, 2e3);
  const ucbState = String(body.ucbState || "").toUpperCase().trim();
  if (ucbToken && !ucbState) return json({ error: "Please choose your state." }, 400, origin);
  const user = await verifyIdToken(idToken);
  if (!user) return json({ error: "Please sign in again." }, 401, origin);
  const mob = String(mobile || "").replace(/\D/g, "").replace(/^(91|0)(?=\d{10}$)/, "");
  const mobileClean = /^[6-9]\d{9}$/.test(mob) ? mob : "";
  if (!String(name || "").trim() || !String(place || "").trim())
    return json({ error: "Name and place are required." }, 400, origin);
  let priced;
  try {
    priced = await loadProduct(courseId);
  } catch (e) {
    return json({ error: e.message }, 400, origin);
  }
  try {
    const why = await upgradeAllowed(user.uid, priced.product, await accessToken(env));
    if (why) return json({ error: why }, 400, origin);
  } catch (e) {
    console.log("upgrade check failed", e.message);
  }
  const amountPaise = Math.round(priced.price * 100);
  const auth = "Basic " + btoa(`${env.RAZORPAY_KEY_ID}:${env.RAZORPAY_KEY_SECRET}`);
  const r = await fetch("https://api.razorpay.com/v1/orders", {
    method: "POST",
    headers: { Authorization: auth, "Content-Type": "application/json" },
    body: JSON.stringify({
      amount: amountPaise,
      currency: "INR",
      receipt: `${courseId}-${Date.now()}`.slice(0, 40),
      notes: { uid: user.uid, courseId, name, mobile: mobileClean, place }
    })
  });
  if (!r.ok) {
    const t = await r.text();
    console.log("razorpay order failed", t);
    return json({ error: "Could not start the payment. Please try again." }, 502, origin);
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
    currency: "INR",
    status: "created",
    catalogVersion: priced.version,
    ...ucbToken ? {
      channel: "android-ucb",
      gateway: "razorpay-app",
      ucbToken,
      ucbState,
      playProductId: String(body.playProductId || "").slice(0, 80),
      platform: "app"
    } : {},
    mode: String(env.RAZORPAY_KEY_ID).startsWith("rzp_test") ? "test" : "live",
    createdAt: (/* @__PURE__ */ new Date()).toISOString()
  }, token);
  return json({
    orderId: order.id,
    amount: amountPaise,
    currency: "INR",
    keyId: env.RAZORPAY_KEY_ID,
    productLabel: priced.product.label || courseId,
    price: priced.price
  }, 200, origin);
}
__name(handleOrder, "handleOrder");
async function handleVerify(req, env, origin) {
  const body = await req.json().catch(() => ({}));
  const { idToken, razorpay_order_id, razorpay_payment_id, razorpay_signature } = body;
  const user = await verifyIdToken(idToken);
  if (!user) return json({ error: "Please sign in again." }, 401, origin);
  const expected = await hmacHex(
    env.RAZORPAY_KEY_SECRET,
    `${razorpay_order_id}|${razorpay_payment_id}`
  );
  if (!safeEqual(expected, String(razorpay_signature || ""))) {
    console.log("signature mismatch", razorpay_order_id);
    return json({ error: "Payment could not be verified." }, 400, origin);
  }
  const token = await accessToken(env);
  const pay = await fsGet(`payments/${razorpay_order_id}`, token);
  if (!pay) return json({ error: "Unknown order." }, 404, origin);
  if (pay.uid !== user.uid) return json({ error: "Order does not belong to you." }, 403, origin);
  const priced = await loadProduct(pay.courseId, true);
  const keys = await grant(user.uid, priced.product, razorpay_order_id, "razorpay", token);
  await fsSet(`payments/${razorpay_order_id}`, {
    ...pay,
    status: "paid",
    paymentId: razorpay_payment_id,
    paidAt: pay.paidAt || (/* @__PURE__ */ new Date()).toISOString(),
    grantedKeys: keys
  }, token);
  return json({ ok: true, unlocked: keys, product: priced.product.label }, 200, origin);
}
__name(handleVerify, "handleVerify");
async function handleWebhook(req, env) {
  const raw = await req.text();
  const sig = req.headers.get("x-razorpay-signature") || "";
  const expected = await hmacHex(env.RAZORPAY_WEBHOOK_SECRET || "trickyssc2026hook", raw);
  if (!safeEqual(expected, sig)) return new Response("bad signature", { status: 400 });
  let evt;
  try {
    evt = JSON.parse(raw);
  } catch (e) {
    return new Response("bad json", { status: 400 });
  }
  const kind = evt.event || "";
  if (kind === "refund.processed" || kind === "refund.created" || kind === "payment.refunded") {
    const pe = evt.payload?.payment?.entity || {}, re = evt.payload?.refund?.entity || {};
    const oid = pe.order_id;
    if (!oid) return new Response("no order id", { status: 200 });
    const tk = await accessToken(env);
    const p0 = await fsGet(`payments/${oid}`, tk);
    if (!p0) return new Response("unknown order", { status: 200 });
    if (p0.refunded === true) return new Response("already flagged", { status: 200 });
    await fsSet(`payments/${oid}`, {
      ...p0,
      refunded: true,
      refundedAt: (/* @__PURE__ */ new Date()).toISOString(),
      refundId: re.id || "",
      refundAmount: re.amount ? Number(re.amount) / 100 : p0.amount || 0,
      refundNote: "Refunded on Razorpay. Access NOT closed \u2014 revoke from admin premium if needed."
    }, tk);
    return new Response("flagged", { status: 200 });
  }
  if (kind !== "payment.captured" && kind !== "order.paid") {
    return new Response("ignored", { status: 200 });
  }
  const payment = evt.payload?.payment?.entity || {};
  const orderId = payment.order_id;
  if (!orderId) return new Response("no order id", { status: 200 });
  const token = await accessToken(env);
  const pay = await fsGet(`payments/${orderId}`, token);
  if (!pay) return new Response("unknown order", { status: 200 });
  if (pay.status === "paid") return new Response("already granted", { status: 200 });
  const priced = await loadProduct(pay.courseId, true);
  const keys = await grant(pay.uid, priced.product, orderId, "razorpay-webhook", token);
  await fsSet(`payments/${orderId}`, {
    ...pay,
    status: "paid",
    paymentId: payment.id || "",
    paidAt: (/* @__PURE__ */ new Date()).toISOString(),
    grantedKeys: keys
  }, token);
  return new Response("ok", { status: 200 });
}
__name(handleWebhook, "handleWebhook");
var worker_default = {
  async fetch(req, env) {
    const adminRes = await handleAdminRoutes(req, env);
    if (adminRes) return adminRes;
    const url = new URL(req.url);
    const origin = req.headers.get("Origin") || "";
    if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: cors(origin) });
    try {
      if (url.pathname === "/health") {
        return json({
          ok: true,
          mode: String(env.RAZORPAY_KEY_ID || "").startsWith("rzp_test") ? "test" : "live",
          time: (/* @__PURE__ */ new Date()).toISOString()
        }, 200, origin);
      }
      if (url.pathname === "/order" && req.method === "POST") return handleOrder(req, env, origin);
      if (url.pathname === "/verify" && req.method === "POST") return handleVerify(req, env, origin);
      if (url.pathname === "/webhook" && req.method === "POST") return handleWebhook(req, env);
      return json({ error: "not found" }, 404, origin);
    } catch (e) {
      console.log("unhandled", e.stack || e.message);
      return json({ error: "Something went wrong. Please try again." }, 500, origin);
    }
  }
};
var ADM_DEFAULT_ADMINS = ["nirala01@gmail.com", "ashish@trickyssc.com"];
var ADM_ALLOWED_ORIGINS = [
  "https://trickyssc.com",
  "https://www.trickyssc.com"
];
function adm_cors(origin) {
  const ok = ADM_ALLOWED_ORIGINS.includes(origin);
  return {
    "Access-Control-Allow-Origin": ok ? origin : ADM_ALLOWED_ORIGINS[0],
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Access-Control-Max-Age": "86400"
  };
}
__name(adm_cors, "adm_cors");
function adm_json(body, status, origin) {
  return new Response(JSON.stringify(body), {
    status: status || 200,
    headers: { "Content-Type": "application/json", ...adm_cors(origin) }
  });
}
__name(adm_json, "adm_json");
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
  throw new Error("No Firebase service account in env. Expected FIREBASE_SA_JSON.");
}
__name(adm_serviceAccount, "adm_serviceAccount");
function adm_b64urlToBytes(s) {
  const pad = s.replace(/-/g, "+").replace(/_/g, "/");
  const bin = atob(pad + "===".slice((pad.length + 3) % 4));
  const out = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
  return out;
}
__name(adm_b64urlToBytes, "adm_b64urlToBytes");
function adm_bytesToB64url(bytes) {
  let bin = "";
  const b = new Uint8Array(bytes);
  for (let i = 0; i < b.length; i++) bin += String.fromCharCode(b[i]);
  return btoa(bin).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}
__name(adm_bytesToB64url, "adm_bytesToB64url");
function adm_strToB64url(s) {
  return adm_bytesToB64url(new TextEncoder().encode(s));
}
__name(adm_strToB64url, "adm_strToB64url");
var _admJwkCache = { at: 0, keys: null };
async function adm_googleJwks() {
  if (_admJwkCache.keys && Date.now() - _admJwkCache.at < 60 * 60 * 1e3) {
    return _admJwkCache.keys;
  }
  const res = await fetch(
    "https://www.googleapis.com/service_accounts/v1/jwk/securetoken@system.gserviceaccount.com"
  );
  if (!res.ok) throw new Error("Could not fetch Google signing keys");
  const data = await res.json();
  _admJwkCache = { at: Date.now(), keys: data.keys || [] };
  return _admJwkCache.keys;
}
__name(adm_googleJwks, "adm_googleJwks");
async function adm_verifyIdToken(idToken, projectId) {
  const parts = String(idToken || "").split(".");
  if (parts.length !== 3) throw new Error("Malformed token");
  const header = JSON.parse(new TextDecoder().decode(adm_b64urlToBytes(parts[0])));
  const claims = JSON.parse(new TextDecoder().decode(adm_b64urlToBytes(parts[1])));
  if (header.alg !== "RS256") throw new Error("Unexpected token algorithm");
  const jwks = await adm_googleJwks();
  const jwk = jwks.find((k) => k.kid === header.kid);
  if (!jwk) throw new Error("Unknown signing key");
  const key = await crypto.subtle.importKey(
    "jwk",
    jwk,
    { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" },
    false,
    ["verify"]
  );
  const ok = await crypto.subtle.verify(
    "RSASSA-PKCS1-v1_5",
    key,
    adm_b64urlToBytes(parts[2]),
    new TextEncoder().encode(parts[0] + "." + parts[1])
  );
  if (!ok) throw new Error("Bad token signature");
  const now = Math.floor(Date.now() / 1e3);
  if (claims.exp <= now) throw new Error("Token expired");
  if (claims.aud !== projectId) throw new Error("Token is for a different project");
  if (claims.iss !== "https://securetoken.google.com/" + projectId) {
    throw new Error("Token has the wrong issuer");
  }
  if (!claims.sub) throw new Error("Token has no subject");
  return claims;
}
__name(adm_verifyIdToken, "adm_verifyIdToken");
var _admTokenCache = { at: 0, token: null };
async function adm_accessToken(sa) {
  if (_admTokenCache.token && Date.now() - _admTokenCache.at < 45 * 60 * 1e3) {
    return _admTokenCache.token;
  }
  const pem = sa.privateKey.replace(/\\n/g, "\n");
  const body = pem.replace(/-----BEGIN PRIVATE KEY-----/, "").replace(/-----END PRIVATE KEY-----/, "").replace(/\s+/g, "");
  const key = await crypto.subtle.importKey(
    "pkcs8",
    adm_b64urlToBytes(body.replace(/\+/g, "-").replace(/\//g, "_")),
    { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" },
    false,
    ["sign"]
  );
  const now = Math.floor(Date.now() / 1e3);
  const jwt = adm_strToB64url(JSON.stringify({ alg: "RS256", typ: "JWT" })) + "." + adm_strToB64url(JSON.stringify({
    iss: sa.clientEmail,
    scope: "https://www.googleapis.com/auth/datastore",
    aud: "https://oauth2.googleapis.com/token",
    iat: now,
    exp: now + 3600
  }));
  const sig = await crypto.subtle.sign(
    "RSASSA-PKCS1-v1_5",
    key,
    new TextEncoder().encode(jwt)
  );
  const signed = jwt + "." + adm_bytesToB64url(sig);
  const res = await fetch("https://oauth2.googleapis.com/token", {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: "grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer&assertion=" + signed
  });
  const data = await res.json();
  if (!res.ok) throw new Error("Access token failed: " + (data.error_description || res.status));
  _admTokenCache = { at: Date.now(), token: data.access_token };
  return data.access_token;
}
__name(adm_accessToken, "adm_accessToken");
function adm_dbBase(projectId) {
  return "https://firestore.googleapis.com/v1/projects/" + projectId + "/databases/(default)/documents";
}
__name(adm_dbBase, "adm_dbBase");
async function adm_getDoc(sa, token, path) {
  const res = await fetch(adm_dbBase(sa.projectId) + "/" + path, {
    headers: { Authorization: "Bearer " + token }
  });
  if (res.status === 404) return null;
  if (!res.ok) throw new Error("Firestore read failed (" + res.status + ")");
  return res.json();
}
__name(adm_getDoc, "adm_getDoc");
function adm_maskFor(moduleKeys) {
  return ["uid"].concat(moduleKeys.map((k) => "modules.`" + k + "`"));
}
__name(adm_maskFor, "adm_maskFor");
async function adm_patchEntitlement(sa, token, uid, moduleKeys, fieldsByModule) {
  const qs = adm_maskFor(moduleKeys).map((p) => "updateMask.fieldPaths=" + encodeURIComponent(p)).join("&");
  const modFields = {};
  moduleKeys.forEach((k) => {
    modFields[k] = { mapValue: { fields: fieldsByModule[k] } };
  });
  const res = await fetch(
    adm_dbBase(sa.projectId) + "/entitlements/" + encodeURIComponent(uid) + "?" + qs,
    {
      method: "PATCH",
      headers: {
        Authorization: "Bearer " + token,
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        fields: {
          uid: { stringValue: uid },
          modules: { mapValue: { fields: modFields } }
        }
      })
    }
  );
  const data = await res.json();
  if (!res.ok) {
    throw new Error("Firestore write failed: " + (data.error && data.error.message || res.status));
  }
  return data;
}
__name(adm_patchEntitlement, "adm_patchEntitlement");
async function adm_findUidByEmail(sa, token, email) {
  const res = await fetch(adm_dbBase(sa.projectId) + ":runQuery", {
    method: "POST",
    headers: { Authorization: "Bearer " + token, "Content-Type": "application/json" },
    body: JSON.stringify({
      structuredQuery: {
        from: [{ collectionId: "users" }],
        where: {
          fieldFilter: {
            field: { fieldPath: "email" },
            op: "EQUAL",
            value: { stringValue: email }
          }
        },
        limit: 1
      }
    })
  });
  const rows = await res.json();
  if (!res.ok) {
    throw new Error("User lookup failed: " + (rows.error && rows.error.message || res.status));
  }
  const hit = (Array.isArray(rows) ? rows : []).find((r) => r.document);
  if (!hit) return null;
  const f = hit.document.fields || {};
  return {
    uid: hit.document.name.split("/").pop(),
    name: f.name && f.name.stringValue || "",
    phone: f.phone && f.phone.stringValue || ""
  };
}
__name(adm_findUidByEmail, "adm_findUidByEmail");
async function adm_authorise(env, sa, body) {
  const claims = await adm_verifyIdToken(body.idToken, sa.projectId);
  const admins = (env.ADMIN_EMAILS || "").split(",").map((s) => s.trim().toLowerCase()).filter(Boolean);
  const list = admins.length ? admins : ADM_DEFAULT_ADMINS;
  const email = String(claims.email || "").toLowerCase();
  const allowed = list.includes(email) || /@trickyssc\.com$/.test(email);
  if (!allowed) throw new Error("Not an admin account");
  return email;
}
__name(adm_authorise, "adm_authorise");
function adm_moduleEntry(active, opts) {
  const f = {
    active: { booleanValue: active },
    source: { stringValue: opts.source },
    grantedAt: { timestampValue: (/* @__PURE__ */ new Date()).toISOString() },
    grantedBy: { stringValue: opts.by }
  };
  if (opts.expiresAt) f.expiresAt = { timestampValue: opts.expiresAt };
  if (opts.note) f.note = { stringValue: String(opts.note).slice(0, 300) };
  return f;
}
__name(adm_moduleEntry, "adm_moduleEntry");
async function adm_grant(env, sa, body, origin) {
  const by = await adm_authorise(env, sa, body);
  const token = await adm_accessToken(sa);
  const modules = Array.isArray(body.modules) ? body.modules.filter((m) => typeof m === "string" && m.length).slice(0, 10) : [];
  if (!modules.length) return adm_json({ error: "No modules given" }, 400, origin);
  let uid = (body.uid || "").trim();
  if (!uid && body.email) {
    const found = await adm_findUidByEmail(sa, token, String(body.email).trim());
    if (!found) {
      return adm_json({ error: "No account found with that email address." }, 404, origin);
    }
    uid = found.uid;
  }
  if (!uid) return adm_json({ error: "Give a uid or an email" }, 400, origin);
  const days = Math.min(Math.max(parseInt(body.days, 10) || 365, 1), 3650);
  const expiresAt = new Date(Date.now() + days * 864e5).toISOString();
  const fields = {};
  modules.forEach((k) => {
    fields[k] = adm_moduleEntry(true, {
      source: "manual",
      by,
      expiresAt,
      note: body.note
    });
  });
  await adm_patchEntitlement(sa, token, uid, modules, fields);
  return adm_json({ ok: true, uid, modules, expiresAt }, 200, origin);
}
__name(adm_grant, "adm_grant");
async function adm_revoke(env, sa, body, origin) {
  const by = await adm_authorise(env, sa, body);
  const token = await adm_accessToken(sa);
  const uid = (body.uid || "").trim();
  if (!uid) return adm_json({ error: "Give a uid" }, 400, origin);
  let modules = Array.isArray(body.modules) ? body.modules.filter((m) => typeof m === "string" && m.length) : [];
  if (!modules.length) {
    const doc = await adm_getDoc(sa, token, "entitlements/" + encodeURIComponent(uid));
    const mods = doc && doc.fields && doc.fields.modules && doc.fields.modules.mapValue && doc.fields.modules.mapValue.fields;
    modules = mods ? Object.keys(mods) : [];
    if (!modules.length) {
      return adm_json({ ok: true, uid, revoked: [] }, 200, origin);
    }
  }
  const fields = {};
  modules.forEach((k) => {
    fields[k] = adm_moduleEntry(false, { source: "manual-revoke", by, note: body.note });
  });
  await adm_patchEntitlement(sa, token, uid, modules, fields);
  return adm_json({ ok: true, uid, revoked: modules }, 200, origin);
}
__name(adm_revoke, "adm_revoke");
async function adm_lookup(env, sa, body, origin) {
  await adm_authorise(env, sa, body);
  const token = await adm_accessToken(sa);
  const found = await adm_findUidByEmail(sa, token, String(body.email || "").trim());
  if (!found) return adm_json({ error: "No account with that email address." }, 404, origin);
  return adm_json({ ok: true, ...found }, 200, origin);
}
__name(adm_lookup, "adm_lookup");
async function handleAdminRoutes(request, env) {
  const url = new URL(request.url);
  if (!url.pathname.startsWith("/admin/")) return null;
  const origin = request.headers.get("Origin") || "";
  if (request.method === "OPTIONS") {
    return new Response(null, { status: 204, headers: adm_cors(origin) });
  }
  if (request.method !== "POST") {
    return adm_json({ error: "POST only" }, 405, origin);
  }
  let sa;
  try {
    sa = adm_serviceAccount(env);
  } catch (e) {
    return adm_json({ error: e.message }, 500, origin);
  }
  let body;
  try {
    body = await request.json();
  } catch (e) {
    return adm_json({ error: "Body must be JSON" }, 400, origin);
  }
  try {
    if (url.pathname === "/admin/grant") return await adm_grant(env, sa, body, origin);
    if (url.pathname === "/admin/revoke") return await adm_revoke(env, sa, body, origin);
    if (url.pathname === "/admin/lookup") return await adm_lookup(env, sa, body, origin);
    return adm_json({ error: "Unknown admin route" }, 404, origin);
  } catch (e) {
    const msg = e.message || "Something went wrong";
    const authish = /admin|token|expired|signature|issuer|project/i.test(msg);
    return adm_json({ error: msg }, authish ? 403 : 500, origin);
  }
}
__name(handleAdminRoutes, "handleAdminRoutes");
export {
  worker_default as default
};
//# sourceMappingURL=worker.js.map
