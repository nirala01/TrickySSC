// ═══════════════════════════════════════════════════════════════════════════
//  ca-bot/daily-practice.js — TSSC-CA-PRACTICE-V1 (2026-12-16)
//  TrickySSC "Daily Current Affairs Practice": one question from each current
//  affairs topic, every day. No AI and no news feed: every question comes from
//  the checked bank ca-topics/kit/bank/<YYYY-MM>.csv.
//
//  - Topics and months come from ca-topics/index.json. Only the LATEST 12 months
//    there are used, so the window moves by itself when a month is added.
//  - Latest first: each topic uses up its newest month, then the month before it. The month is
//    written at the end of every question, e.g. [Dec 2026].
//  - ca-bot/latest-bank/<YYYY-MM>.csv holds questions of the running month.
//  - No repeats: each page keeps the ids of its questions (QS[].id); an id found
//    on any earlier page is never asked again. Only if a topic has nothing new
//    left does it take the question asked longest ago (a warning is logged),
//    and never one from the last 45 days: then the topic is left out that day.
//  - ca-bot/practice-skip.json lists bank questions that are not to be asked.
//  - Writes ca-archive/DD-MM-YYYY.html from ca-bot/practice-template.html and
//    updates current-affairs.html, ca-archive/index.json and sitemap.xml.
//  - Hindi: scripts/ca_hindi.py makes ca-archive/hi/DD-MM-YYYY.html from it.
//
//  Env: CA_DATE=DD-MM-YYYY (default today, IST) · FORCE=true rebuilds the day.
//  Replaces the daily news page bot fetch-ca.js (discontinued 2026-12-16; see git history).
// ═══════════════════════════════════════════════════════════════════════════
'use strict';
const fs = require('fs');
const path = require('path');

const ROOT = path.join(__dirname, '..');
const ARCHIVE = path.join(ROOT, 'ca-archive');
const TEMPLATE = path.join(__dirname, 'practice-template.html');
const TOPICS = path.join(ROOT, 'ca-topics');
const BANK = path.join(TOPICS, 'kit', 'bank');
const LATEST = path.join(__dirname, 'latest-bank');   // questions of the running month, before the monthly kit covers it (qNum from 9001)
const HUB = path.join(ROOT, 'current-affairs.html');
const SITEMAP = path.join(ROOT, 'sitemap.xml');
const SITE = 'https://trickyssc.com';

const FORCE = String(process.env.FORCE || '').toLowerCase() === 'true';
const WINDOW_MONTHS = 12;
const MIN_GAP_DAYS = 45;
const SHORT = {                       // short topic names for the question label and Telegram
  'ca.international': 'International', 'ca.national': 'National', 'ca.economic': 'Economy',
  'ca.science-tech': 'Science & Tech', 'ca.sports': 'Sports', 'ca.awards': 'Awards & Honours',
  'ca.conferences': 'Summits & Festivals', 'ca.appointments': 'Appointments',
  'ca.military': 'Defence & Exercises', 'ca.important-days': 'Important Days',
};
const SHORT_HI = {
  'ca.international': 'अंतरराष्ट्रीय', 'ca.national': 'राष्ट्रीय', 'ca.economic': 'अर्थव्यवस्था',
  'ca.science-tech': 'विज्ञान एवं प्रौद्योगिकी', 'ca.sports': 'खेल', 'ca.awards': 'पुरस्कार एवं सम्मान',
  'ca.conferences': 'सम्मेलन एवं उत्सव', 'ca.appointments': 'नियुक्तियाँ',
  'ca.military': 'रक्षा एवं सैन्य अभ्यास', 'ca.important-days': 'महत्वपूर्ण दिवस',
};

const MONTHS = ['January','February','March','April','May','June','July','August','September','October','November','December'];
const DAYS = ['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];

const log = (...a) => console.log('[ca-practice]', ...a);
const die = (msg) => { console.error('[ca-practice] ERROR:', msg); process.exit(1); };
function targetDate() {
  const env = (process.env.CA_DATE || '').trim();
  if (env) {
    const m = env.match(/^(\d{2})-(\d{2})-(\d{4})$/);
    if (!m) die('CA_DATE must be DD-MM-YYYY, got ' + env);
    return { d: +m[1], m: +m[2], y: +m[3] };
  }
  const ist = new Date(Date.now() + 5.5 * 3600 * 1000); // shift to IST, read UTC fields
  return { d: ist.getUTCDate(), m: ist.getUTCMonth() + 1, y: ist.getUTCFullYear() };
}
const pad = (n) => String(n).padStart(2, '0');

function decode(s) {
  return String(s || '')
    .replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, '$1')
    .replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(+n))
    .replace(/&#x([0-9a-f]+);/gi, (_, n) => String.fromCodePoint(parseInt(n, 16)))
    .replace(/&nbsp;/g, ' ').replace(/&quot;/g, '"').replace(/&#39;|&apos;/g, "'")
    .replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&')
    .replace(/\s+/g, ' ').trim();
}
const esc = (s) => String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

// ─────────────────────────── bank ───────────────────────────
function parseCsv(text) {
  const t = String(text).replace(/^﻿/, '');
  const rows = []; let row = [], f = '', q = false;
  for (let i = 0; i < t.length; i++) {
    const c = t[i];
    if (q) { if (c === '"') { if (t[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += c; }
    else if (c === '"') q = true;
    else if (c === ',') { row.push(f); f = ''; }
    else if (c === '\n') { row.push(f); rows.push(row); row = []; f = ''; }
    else if (c !== '\r') f += c;
  }
  if (f.length || row.length) { row.push(f); rows.push(row); }
  const head = (rows[0] || []).map(h => h.trim());
  return rows.slice(1).filter(r => r.some(v => v && v.trim())).map(r => Object.fromEntries(head.map((k, i) => [k, r[i] || ''])));
}
const text = (s) => decode(String(s).replace(/<[^>]+>/g, ' ')).replace(/\s+([,.;:]|['’]s\b)/g, '$1');

function loadBank(months, skip) {
  const out = [], seen = new Set();
  for (const month of months) {
    const files = [path.join(LATEST, month + '.csv'), path.join(BANK, month + '.csv')].filter(f => fs.existsSync(f));
    if (!files.length) { log(`bank ${month}.csv is missing`); continue; }
    for (const r of files.flatMap(f => parseCsv(fs.readFileSync(f, 'utf8')))) {
      const topic = r.chapter, n = +r.qNum, id = `${topic}-${n}`;
      if ((skip[topic] || []).includes(n) || seen.has(id)) continue;
      const o = ['A', 'B', 'C', 'D'].map(k => text(r['option_' + k]));
      const a = 'ABCD'.indexOf(String(r.correct).trim().toUpperCase());
      if (!text(r.text) || a < 0 || String(r.correct).trim().length !== 1 || o.some(x => !x) || new Set(o.map(x => x.toLowerCase())).size < 4) { log('unusable question skipped:', id); continue; }
      seen.add(id);
      const li = [...r.explanation.matchAll(/<li>([\s\S]*?)<\/li>/gi)].map(m => text(m[1])).filter(Boolean);
      out.push({ id, topic, month, q: text(r.text), o, a, e: li.length ? li.map(x => '• ' + x).join('\n') : text(r.explanation) });
    }
  }
  return out;
}

// ids on every other day's page → the latest day (day number) each was asked
function askedBefore(today) {
  const last = new Map();
  for (const f of fs.readdirSync(ARCHIVE)) {
    const m = f.match(/^(\d{2})-(\d{2})-(\d{4})\.html$/);
    if (!m) continue;
    const day = Date.UTC(+m[3], +m[2] - 1, +m[1]) / 864e5;
    if (day === today) continue;
    const h = fs.readFileSync(path.join(ARCHIVE, f), 'utf8');
    if (!h.includes('TSSC-CA-PRACTICE-V1')) continue;
    for (const x of h.matchAll(/"id":\s*"(ca\.[a-z-]+-\d+)"/g)) last.set(x[1], Math.max(day, last.get(x[1]) || 0));
  }
  return last;
}

// a fixed order for each topic + month, so a rebuild of a day gives the same questions
function hash(s) { let h = 2166136261; for (const c of s) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } h ^= h >>> 13; h = Math.imul(h, 0x5bd1e995); return (h ^ (h >>> 15)) >>> 0; }

function pickDay(topics, months, bank, asked, day) {
  const picks = [];
  const low = (s) => s.toLowerCase();
  topics.forEach((t) => {
    const mine = bank.filter(x => x.topic === t.id).sort((a, b) => hash(a.id) - hash(b.id));
    // two questions of a day never share an answer, and no question gives away another one's answer
    const clash = (x) => picks.some(y => { const a = low(x.o[x.a]), b = low(y.o[y.a]); return a === b || (a.length > 3 && low(y.q).includes(a)) || (b.length > 3 && low(x.q).includes(b)); });
    const fresh = mine.filter(x => !asked.has(x.id));
    let hit = null;
    for (const mon of months.slice().reverse()) {                 // latest month first, then the month before it, and so on
      if (hit) break;
      hit = fresh.find(x => x.month === mon && !clash(x)) || null;
    }
    if (!hit) hit = fresh[0] || null;
    if (!hit) {
      hit = mine.filter(x => day - asked.get(x.id) >= MIN_GAP_DAYS).sort((a, b) => asked.get(a.id) - asked.get(b.id))[0] || null;
      console.log(`::warning::${t.id}: no new question left in the last ${months.length} months — ${hit ? 'repeating ' + hit.id : 'topic left out today'}. Add a month to the bank.`);
    }
    if (!hit) return;
    picks.push(hit);
  });
  return picks;
}

// ─────────────────────────── hub / index / sitemap ───────────────────────────
function listDays() {
  return fs.readdirSync(ARCHIVE)
    .map(f => { const m = f.match(/^(\d{2})-(\d{2})-(\d{4})\.html$/); return m ? { f, d: +m[1], m: +m[2], y: +m[3] } : null; })
    .filter(Boolean)
    .sort((a, b) => (b.y - a.y) || (b.m - a.m) || (b.d - a.d));
}

function updateIndexJson(days) {
  const dated = days.map(x => x.f);
  const other = fs.readdirSync(ARCHIVE).filter(f => /\.html?$/i.test(f) && f !== 'index.html' && !dated.includes(f)).sort().reverse();
  const all = dated.concat(other);
  fs.writeFileSync(path.join(ARCHIVE, 'index.json'), JSON.stringify(all, null, 2) + '\n');
}

function replaceBetween(html, start, end, inner) {
  const a = html.indexOf(start), b = html.indexOf(end);
  if (a < 0 || b < a) return null;
  return html.slice(0, a + start.length) + '\n' + inner + '\n    ' + html.slice(b);
}

function updateHub(days, latest) {
  if (!fs.existsSync(HUB)) { log('current-affairs.html not found — skipped'); return; }
  let h = fs.readFileSync(HUB, 'utf8');

  // 1. static month-grouped list
  const groups = [];
  for (const x of days) {
    const key = x.y + '-' + x.m;
    let g = groups.find(g => g.key === key);
    if (!g) { g = { key, label: MONTHS[x.m - 1] + ' ' + x.y, items: [] }; groups.push(g); }
    g.items.push(x);
  }
  const list = groups.map((g, gi) => `    <div class="month">
      <h3>${g.label} <span>${g.items.length} day${g.items.length > 1 ? 's' : ''}</span></h3>
      <div class="grid">
${g.items.map((x, i) => {
    const wd = DAYS[new Date(Date.UTC(x.y, x.m - 1, x.d)).getUTCDay()];
    return `        <a class="day${gi === 0 && i === 0 ? ' new' : ''}" href="ca-archive/${x.f}">
          <div class="dnum">${pad(x.d)}</div>
          <div class="dtxt">
            <div class="dlabel">${x.d} ${MONTHS[x.m - 1]} ${x.y}</div>
            <div class="dsub">${wd}</div>
          </div>
          <span class="arrow">➜</span>
        </a>`;
  }).join('\n')}
      </div>
    </div>`).join('\n');
  const h1 = replaceBetween(h, '<!-- CA-LIST:START -->', '<!-- CA-LIST:END -->', list);
  if (h1) h = h1; else log('CA-LIST markers missing — list not updated');

  // 2. featured latest card (only when this run created the newest day)
  const top = days[0];
  if (latest && top && top.f === latest.file) {
    const card = `  <a class="feat" id="latestCard" href="ca-archive/${latest.file}">
    <div class="cal"><div class="m" id="latM">${MONTHS[top.m - 1].slice(0, 3)}</div><div class="d" id="latD">${pad(top.d)}</div></div>
    <div class="txt">
      <div class="k">⚡ Today's practice</div>
      <h2 id="latH">Daily Current Affairs Practice — ${latest.dateLong}</h2>
      <p id="latP">${esc(latest.cardLine)}</p>
    </div>
    <span class="go">Start Practice →</span>
  </a>`;
    const h2 = replaceBetween(h, '<!-- CA-LATEST:START -->', '<!-- CA-LATEST:END -->', card);
    if (h2) h = h2; else log('CA-LATEST markers missing — card not updated');
  }

  // 3. ItemList JSON-LD
  const items = days.slice(0, 60).map((x, i) => `      {"@type":"ListItem","position":${i + 1},"name":"Current Affairs ${x.d} ${MONTHS[x.m - 1]} ${x.y}","url":"${SITE}/ca-archive/${x.f}"}`).join(',\n');
  h = h.replace(/"numberOfItems":\d+,\s*"itemListElement":\[[\s\S]*?\n\s*\]/, `"numberOfItems":${Math.min(days.length, 60)},\n    "itemListElement":[\n${items}\n    ]`);

  fs.writeFileSync(HUB, h);
  log('current-affairs.html updated');
}

function latestInfo(x) {
  const html = fs.readFileSync(path.join(ARCHIVE, x.f), 'utf8');
  const og = html.match(/<meta property="og:description" content="([^"]*)"/i) || html.match(/<meta name="description" content="([^"]*)"/i);
  let line = og ? decode(og[1]) : '';
  line = line.replace(/^Daily Current Affairs[^—]*—\s*/i, '');
  return { file: x.f, dateLong: `${x.d} ${MONTHS[x.m - 1]} ${x.y}`, cardLine: line || 'Exam-ready topics with practice MCQs.' };
}

function updateSitemap(file, iso, bumpHub) {
  if (!fs.existsSync(SITEMAP)) return;
  let s = fs.readFileSync(SITEMAP, 'utf8');
  if (bumpHub) s = s.replace(/(<loc>https:\/\/trickyssc\.com\/current-affairs\.html<\/loc>\s*<lastmod>)[^<]*(<\/lastmod>)/, `$1${bumpHub}$2`);
  const loc = `${SITE}/ca-archive/${file}`;
  if (!s.includes(`<loc>${loc}</loc>`)) {
    const entry = `  <url>\n    <loc>${loc}</loc>\n    <lastmod>${iso}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n`;
    // insert right after the current-affairs.html entry so all CA urls stay together
    const m = s.match(/  <url>\s*<loc>https:\/\/trickyssc\.com\/current-affairs\.html<\/loc>[\s\S]*?<\/url>\n/);
    s = m ? s.replace(m[0], m[0] + entry) : s.replace('</urlset>', entry + '</urlset>');
  }
  fs.writeFileSync(SITEMAP, s);
}

function refreshArchive(iso, file) {
  const days = listDays();
  updateIndexJson(days);
  if (days.length) updateHub(days, latestInfo(days[0]));
  for (const x of days) updateSitemap(x.f, `${x.y}-${pad(x.m)}-${pad(x.d)}`, x.f === file ? iso : null);
}

const jsonLd = (o) => '<script type="application/ld+json">\n' + JSON.stringify(o, null, 2) + '\n</script>';

// ─────────────────────────── main ───────────────────────────
function main() {
  const T = targetDate();
  const file = `${pad(T.d)}-${pad(T.m)}-${T.y}.html`, iso = `${T.y}-${pad(T.m)}-${pad(T.d)}`;
  const dateLong = `${T.d} ${MONTHS[T.m - 1]} ${T.y}`;
  const day = Date.UTC(T.y, T.m - 1, T.d) / 864e5;
  const outPath = path.join(ARCHIVE, file);
  if (fs.existsSync(outPath) && !FORCE) {
    log(`ca-archive/${file} already exists — only refreshing the list (FORCE=true rebuilds it).`);
    refreshArchive(iso, file); return;
  }
  const idx = JSON.parse(fs.readFileSync(path.join(TOPICS, 'index.json'), 'utf8'));
  const extra = fs.existsSync(LATEST) ? fs.readdirSync(LATEST).map(f => (f.match(/^(\d{4}-\d{2})\.csv$/) || [])[1]).filter(Boolean) : [];
  const now = `${T.y}-${pad(T.m)}`;
  const months = [...new Set(idx.months.concat(extra))].filter(m => m <= now).sort().slice(-WINDOW_MONTHS);
  const skipFile = path.join(__dirname, 'practice-skip.json');
  const bank = loadBank(months, fs.existsSync(skipFile) ? JSON.parse(fs.readFileSync(skipFile, 'utf8')) : {});
  const topics = idx.topics.filter(t => bank.some(x => x.topic === t.id));   // Economic Survey and Budget have no month, so they stay out
  const asked = askedBefore(day);
  const picks = pickDay(topics, months, bank, asked, day);
  if (picks.length < 5) die(`only ${picks.length} questions available — page not made`);
  const left = topics.map(t => bank.filter(x => x.topic === t.id && !asked.has(x.id)).length);
  log(`${picks.length} questions from ${months[0]} to ${months[months.length - 1]}: ${picks.map(x => x.id).join(', ')}`);
  log(`New questions left per topic before today: ${topics.map((t, i) => `${t.id} ${left[i]}`).join(', ')}`);
  if (Math.min(...left) <= 10) console.log(`::warning::Some topic has only ${Math.min(...left)} new questions left. Add a month to ca-topics/kit/bank soon.`);

  const ml = (m) => `${MONTHS[+m.slice(5) - 1].slice(0, 3)} ${m.slice(0, 4)}`;
  const period = `${MONTHS[+months[0].slice(5) - 1]} ${months[0].slice(0, 4)} to ${MONTHS[+months[months.length - 1].slice(5) - 1]} ${months[months.length - 1].slice(0, 4)}`;
  const name = (id) => SHORT[id] || (idx.topics.find(t => t.id === id) || {}).name || id;
  const n = picks.length, canon = `${SITE}/ca-archive/${file}`;
  const title = `Daily Current Affairs Practice ${dateLong} | TrickySSC`;
  const desc = `Daily Current Affairs Practice ${dateLong}: ${n} exam-level MCQs for SSC and Railway exams, one from each topic, with answers.`;
  const card = `${n} questions, one from each topic, from important news of the last 1 year.`;
  const faqs = [
    { q: 'How are these current affairs questions chosen?', a: `One question is taken from each current affairs topic, from important news of the last 1 year (${period}). Questions already asked in the daily practice are kept out, so you get new ones every day.` },
    { q: 'Which exams is this daily practice useful for?', a: 'SSC CGL, CHSL, MTS, CPO and GD Constable, RRB NTPC and other Railway exams, and UP Police exams. All of them ask factual current affairs in the General Awareness section.' },
    { q: 'Is the daily current affairs practice free?', a: 'Yes. It is free every day on the website, in the TrickySSC app and on Telegram, with no login needed.' },
    { q: 'Where can I read the notes for these topics?', a: 'Open Topic-wise Current Affairs on TrickySSC. Every topic has month-wise notes and full tests of 25 questions.' },
  ];
  const tok = {
    HEAD_META: `<title>${title}</title>
<meta name="description" content="${esc(desc)}">
<meta name="keywords" content="daily current affairs practice, current affairs quiz ${dateLong.toLowerCase()}, current affairs mcq, ssc current affairs quiz, railway current affairs questions">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="author" content="TrickySSC">
<link rel="canonical" href="${canon}">
<link rel="icon" href="${SITE}/favicon.png">

<meta property="og:type" content="article">
<meta property="og:site_name" content="Tricky SSC">
<meta property="og:title" content="Daily Current Affairs Practice — ${dateLong}">
<meta property="og:description" content="${esc(card)}">
<meta property="og:url" content="${canon}">
<meta property="og:image" content="${SITE}/favicon.png">
<meta property="article:published_time" content="${iso}T20:00:00+05:30">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Daily Current Affairs Practice — ${dateLong}">
<meta name="twitter:description" content="${esc(card)}">`,
    DATE_LONG: dateLong, DD: pad(T.d), MON3: MONTHS[T.m - 1].slice(0, 3), YEAR: String(T.y),
    WEEKDAY: DAYS[new Date(Date.UTC(T.y, T.m - 1, T.d)).getUTCDay()],
    N_MCQ: String(n), PERIOD: period,
    // shown only in the first weeks after the change
    NOTICE: iso > '2027-01-15' ? '' : `<div class="note" style="margin:0 0 22px"><b>Daily Current Affairs has been discontinued.</b> Daily Current Affairs Practice has started in its place. It has important news of the last 1 year, for current SSC and Railway exams.</div>\n`,
    TOPIC_LIST: picks.map(x => `      <li><strong>${esc(name(x.topic))}</strong></li>`).join('\n'),
    FAQ_HTML: faqs.map(f => `    <details class="faq"><summary>${esc(f.q)}</summary><div class="fa">${esc(f.a)}</div></details>`).join('\n\n'),
    JSONLD: [
      jsonLd({ '@context': 'https://schema.org', '@type': 'Quiz', name: `Daily Current Affairs Practice ${dateLong}`, description: desc, url: canon, inLanguage: 'en-IN', datePublished: iso, isAccessibleForFree: true, educationalUse: 'practice', provider: { '@type': 'Organization', name: 'TrickySSC', url: SITE + '/' } }),
      jsonLd({ '@context': 'https://schema.org', '@type': 'BreadcrumbList', itemListElement: [
        { '@type': 'ListItem', position: 1, name: 'Home', item: SITE + '/' },
        { '@type': 'ListItem', position: 2, name: 'Current Affairs', item: SITE + '/current-affairs.html' },
        { '@type': 'ListItem', position: 3, name: `Daily Practice ${dateLong}`, item: canon }] }),
      jsonLd({ '@context': 'https://schema.org', '@type': 'FAQPage', mainEntity: faqs.map(f => ({ '@type': 'Question', name: f.q, acceptedAnswer: { '@type': 'Answer', text: f.a } })) }),
    ].join('\n\n'),
    QS_JSON: JSON.stringify(picks.map(x => ({ id: x.id, t: name(x.topic), th: SHORT_HI[x.topic] || name(x.topic), m: ml(x.month), q: `${x.q} [${ml(x.month)}]`, o: x.o, a: x.a, e: x.e })), null, 1).replace(/</g, '\\u003c'),
  };
  const page = fs.readFileSync(TEMPLATE, 'utf8').replace(/\{\{([A-Z0-9_]+)\}\}/g, (m, k) => (k in tok ? tok[k] : m));
  fs.writeFileSync(outPath, page);
  refreshArchive(iso, file);
  log(`Wrote ca-archive/${file}`);
}
main();
