#!/usr/bin/env python3
"""TrickySSC exam alerts watcher  (TSSC-EXAMALERTS-V1)

Every run:
  1. Reads the admin's Approve / Skip taps on earlier alerts and posts approved ones to the channel.
  2. Reads the sources below, finds headlines that are new since the last run.
  3. Groups headlines by a key: body + exam + event (e.g. "RRB | NTPC UG | admit card").
     A key is confirmed (and queued for the daily digest) when
       - 2 or more NEWS sites report it, or
       - an OFFICIAL site reports it.
     A key seen on only one news site waits up to 24 hours for a second site, then is dropped.
  4. Once a day at 7 AM IST, sends the admin one "Daily Exam Alerts" message with everything
     confirmed since the last one, with Approve / Skip. Approve posts it to the channel.
  5. Saves its state to state.json (kept on the "alerts-state" branch by the workflow).

Posts are written in our own words and link the official website, never the news sites.
Needs env: TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID (channel), TELEGRAM_ADMIN_ID.
Standard library only.
"""
import hashlib
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

STATE_FILE = os.environ.get('ALERTS_STATE', 'state.json')
DRY_RUN = os.environ.get('DRY_RUN', '') == '1'
ROUNDUP = os.environ.get('ROUNDUP', '') == '1'   # one-off: round-up of what the news sites list right now
DEBUG = os.environ.get('DEBUG', '') == '1'
TOKEN = (os.environ.get('TELEGRAM_BOT_TOKEN') or '').strip()
CHANNEL = (os.environ.get('TELEGRAM_CHAT_ID') or '').strip()
ADMIN = (os.environ.get('TELEGRAM_ADMIN_ID') or '').strip()

NOW = int(time.time())
DAY = 86400
PENDING_TTL = DAY            # single-source keys wait this long for a second site
REALERT_AFTER = 45 * DAY     # same key is not alerted again within this window
FAIL_ALERT_AT = 12           # consecutive failed runs before the admin is told (about 6 hours)

UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/131.0 Safari/537.36')

# name: (url, kind, body for official sources)
SOURCES = {
    'ssc-er':       ('https://sscer.org/', 'official', 'SSC'),
    'ssc-nr':       ('https://sscnr.nic.in/', 'official', 'SSC'),
    'ssc-wr':       ('https://sscwr.net/', 'official', 'SSC'),
    'ssc-nwr':      ('https://sscnwr.org/', 'official', 'SSC'),
    'uppbpb':       ('https://uppbpb.gov.in/', 'official', 'UP Police'),
    'freejobalert': ('https://www.freejobalert.com/', 'news', None),
    'jagranjosh':   ('https://www.jagranjosh.com/government-jobs', 'news', None),
    'sarkariexam':  ('https://www.sarkariexam.com/', 'news', None),
    'adda247':      ('https://www.adda247.com/exams/government-jobs/', 'news', None),
}
NEWS_NAMES = {'freejobalert': 'FreeJobAlert', 'jagranjosh': 'Jagran Josh',
              'sarkariexam': 'SarkariExam', 'adda247': 'Adda247'}
OFFICIAL_NAMES = {'ssc-er': 'SSC Eastern Region', 'ssc-nr': 'SSC Northern Region',
                  'ssc-wr': 'SSC Western Region', 'ssc-nwr': 'SSC North Western Region',
                  'uppbpb': 'UPPRPB'}

# ---------- classification ----------
BODY = [
    ('UPSSSC', r'\bUP ?SSSC\b'),
    ('UP Police', r'\bUP ?Police\b|\bUPPRPB\b|\bUPPBPB\b'),
    ('RRB', r'\bRRB\b|\bRailway Recruitment Board\b'),
    ('SSC', r'\bSSC\b|Staff Selection Commission'),
]
EXCLUDE = (r'IBPS|Navy|Army|Air ?Force|Goa SSC|\bOSSC\b|\bHSSC\b|\bAPSSB\b|\bJSSC\b|\bBSSC\b|\bPSSSB\b'
           r'|\bRRC\b|Konkan|NTPC (Ltd|Limited|Assistant Officer|Executive)|Apprentice|Syllabus|Exam Pattern'
           r'|Salary|Previous Year|Mock Test|Preparation|Books?\b|Tender|E-?mail ID|Dossier')
EXAM = [
    ('Exam Calendar', r'Exam Calendar|Calendar of Exam|परीक्षा कैलेंडर'),
    ('NTPC UG', r'NTPC.*(\bUG\b|Under ?graduate|10\+2|Inter)'),
    ('NTPC Graduate', r'NTPC.*Graduate'),
    ('NTPC', r'NTPC'),
    ('Group D', r'Group ?D|Level ?1\b'),
    ('ALP', r'\bALP\b|Assistant Loco'),
    ('Technician', r'Technician'),
    ('Section Controller', r'Section Controller'),
    ('Station Master', r'Station Master'),
    ('JE', r'\bJE\b|Junior Engineer'),
    ('Paramedical', r'Paramedical'),
    ('Ministerial & Isolated', r'Ministerial|Isolated'),
    ('CHSL', r'\bCHSL\b|Higher Secondary'),
    ('CGL', r'\bCGL\b|Combined Graduate'),
    ('MTS', r'\bMTS\b|Multi[- ]Task'),
    ('GD Constable', r'\bGD\b|Constable \(GD\)'),
    ('CPO / Delhi Police SI', r'\bCPO\b|Sub-?Inspector.*(Delhi|CAPF)|\bSI\b.*(Delhi|CAPF)'),
    ('Delhi Police Constable', r'Delhi Police Constable'),
    ('Stenographer', r'Steno'),
    ('JHT', r'\bJHT\b|Hindi Translator'),
    ('Selection Post', r'Selection Post|Phase[- ]?[XIV]+'),
    ('SI', r'\bSI\b|Sub-?Inspector|Daroga|उपनिरीक्षक|दरोगा'),
    ('Constable', r'Constable|Sipahi|आरक्षी|सिपाही'),
    ('Jail Warder', r'Jail Warder|Warder|बंदीरक्षक|जेल वार्डर'),
    ('Computer Operator', r'Computer Operator'),
    ('PET', r'\bPET\b(?!/| ?PST)'),
    ('Junior Assistant', r'Junior Assistant'),
    ('VDO / Gram Panchayat Adhikari', r'\bVDO\b|Gram Panchayat|Gram Vikas'),
    ('Lekhpal', r'Lekhpal'),
    ('Forest Guard', r'Forest Guard'),
    ('Veterinary Pharmacist', r'Veterinary Pharmacist'),
    ('Pharmacist', r'Pharmacist'),
    ('Auditor / Asst Accountant', r'Auditor|Assistant Accountant'),
    ('Livestock Extension Officer', r'Livestock'),
    ('Vidhan Bhawan Guard', r'Vidhan Bhawan'),
    ('Inter Level', r'Inter Level'),
]
EVENT = [
    ('Exam City Slip', r'City (Intimation|Slip|Details)'),
    ('Admit Card', r'Admit Card|Hall Ticket|Call Letter|e-?Admit|प्रवेश ?पत्र|एडमिट कार्ड'),
    ('Answer Key', r'Answer Key|Response Sheet|उत्तर ?कुंजी|आंसर की'),
    ('Result', r'Result|Marks|Merit List|Selection List|Cut ?off|Score ?Card|परिणाम|रिजल्ट'),
    ('Exam Date', r'Exam Date|Exam Schedule|Schedule of|Exam Calendar|Calendar|Re-?schedul|Postpone|परीक्षा (तिथि|कार्यक्रम)'),
    ('Notification', r'Notification|Notice of .*Exam|Online Form|Apply Online|Vacanc|Recruitment|Advertisement|विज्ञप्ति|अधिसूचना|भर्ती'),
]
# minor or region-specific notices on the official SSC regional sites that students don't need as alerts
OFFICIAL_SKIP = (r'Rejection List|Eligible List|Select(ion)? List for the Post|Post Categor|Post Code|Cancellation|Withdrawal'
                 r'|Corrigendum|Document(s)? Verification|Re-?schedul|Proforma|Requisition|Departmental|Typewriting'
                 r'|Typing Test|Identity Verification|Dossier|Option Form|Know Your Status|Reserve List|Operating Reserve'
                 r'|Annual|under review|withheld|recommended candidates|Skill Test Call|ER1\d{4}|NR\d{5}|WR\d{5}')

EMOJI = {'SSC': '📢', 'RRB': '🚆', 'UPSSSC': '📝', 'UP Police': '👮'}
OFFICIAL_SITE = {
    'SSC': 'https://ssc.gov.in',
    'RRB': 'https://www.rrbapply.gov.in (and your regional RRB website)',
    'UPSSSC': 'https://upsssc.gov.in',
    'UP Police': 'https://uppbpb.gov.in',
}
EVENT_LINE = {
    'Exam City Slip': 'Exam city details are out. Check your exam city and date.',
    'Admit Card': 'Admit cards are out. Download yours from the official website.',
    'Answer Key': 'The answer key is out. Check it and raise objections before the last date.',
    'Result': 'The result is out. Check it on the official website.',
    'Exam Date': 'Exam dates / schedule are out. Check the official notice for details.',
    'Notification': 'The official notification is out. Check eligibility and last date before applying.',
}
PRACTICE = {
    ('SSC', 'CGL'): 'https://trickyssc.com/ssc-cgl-mock-test.html',
    ('SSC', 'CHSL'): 'https://trickyssc.com/ssc-chsl-mock-test.html',
    ('SSC', 'MTS'): 'https://trickyssc.com/ssc-mts.html',
    ('SSC', 'GD Constable'): 'https://trickyssc.com/ssc-gd.html',
    ('SSC', 'CPO / Delhi Police SI'): 'https://trickyssc.com/ssc-cpo-2026.html',
    ('RRB', 'NTPC UG'): 'https://trickyssc.com/rrb-ntpc-ug.html',
    ('RRB', 'NTPC Graduate'): 'https://trickyssc.com/rrb-ntpc-mock-test.html',
    ('RRB', 'Group D'): 'https://trickyssc.com/rrb-group-d.html',
    ('RRB', 'Station Master'): 'https://trickyssc.com/rrb-station-master.html',
    ('RRB', 'Section Controller'): 'https://trickyssc.com/rrb-station-master.html',
    ('UP Police', 'Constable'): 'https://trickyssc.com/up-police-constable-2026.html',
}


def log(*a):
    print(*a, flush=True)


def norm_space(s):
    return re.sub(r'\s+', ' ', s).strip()


def classify(text, forced_body=None):
    """Return (body, exam, event) or None."""
    if re.search(EXCLUDE, text, re.I):
        return None
    body = forced_body or next((n for n, r in BODY if re.search(r, text, re.I)), None)
    if not body:
        return None
    event = next((n for n, r in EVENT if re.search(r, text, re.I)), None)
    if not event:
        return None
    exam = next((n for n, r in EXAM if re.search(r, text, re.I)), None)
    if body == 'RRB' and exam in ('GD Constable', 'CGL', 'CHSL', 'MTS', 'Constable', 'SI'):
        exam = None
    if body == 'UP Police' and exam in ('CPO / Delhi Police SI',):
        exam = 'SI'
    if body in ('SSC', 'RRB') and exam in ('Lekhpal', 'VDO / Gram Panchayat Adhikari', 'Jail Warder'):
        return None
    if not exam:
        return None
    # skip clearly old items (a year two or more years back, and no recent year)
    years = [int(y) for y in re.findall(r'\b(20[12]\d)\b', text)]
    this_year = time.gmtime(NOW).tm_year
    if years and max(years) <= this_year - 2:
        return None
    return (body, exam, event)


# ---------- fetching ----------
def fetch(url):
    req = urllib.request.Request(url, headers={
        'User-Agent': UA, 'Accept': 'text/html,*/*', 'Accept-Language': 'en-IN,en;q=0.9'})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read(4_000_000)
        cs = r.headers.get_content_charset() or 'utf-8'
    return raw.decode(cs, errors='ignore')


ANCHOR_LOOSE = re.compile(r'<a\b[^>]*?href\s*=\s*["\']([^"\']+)["\'][^>]*>(.{0,200}?)</a>', re.S | re.I)
ANCHOR = re.compile(r'<a\b[^>]*?href\s*=\s*["\']([^"\']+)["\'][^>]*>(.*?)</a>', re.S | re.I)


def headlines(page, base):
    out, seen = [], set()
    for href, inner in ANCHOR.findall(page):
        txt = norm_space(html.unescape(re.sub(r'<[^>]+>', ' ', inner)))
        if len(txt) < 12 or len(txt) > 300 or txt in seen:
            continue
        if href.startswith(('javascript:', 'mailto:', '#')):
            continue
        seen.add(txt)
        out.append((txt, urllib.parse.urljoin(base, href)))
    return out


# ---------- telegram ----------
def tg(method, **params):
    if not TOKEN:
        return None
    data = json.dumps(params).encode()
    req = urllib.request.Request(f'https://api.telegram.org/bot{TOKEN}/{method}', data=data,
                                 headers={'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            res = json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        try:
            res = json.loads(e.read().decode())
        except Exception:
            res = {'ok': False, 'description': str(e)}
    except Exception as e:
        res = {'ok': False, 'description': str(e)}
    if not res.get('ok'):
        log(f'telegram {method} failed: {str(res.get("description"))[:200]}')
    return res


def esc(s):
    return html.escape(s, quote=False)


IST = 19800                  # India is UTC+5:30
DIGEST_HOUR = 7              # daily digest goes to the admin at 7 AM IST
TG_LIMIT = 3900              # stay under Telegram's 4096-character message limit
BODY_ORDER = ['SSC', 'RRB', 'UPSSSC', 'UP Police']
EVENT_SHORT = {
    'Exam City Slip': 'exam city slip out',
    'Admit Card': 'admit card out',
    'Answer Key': 'answer key out',
    'Result': 'result out',
    'Exam Date': 'exam date / schedule update',
    'Notification': 'notification / application update',
}
OFFICIAL_URL = {'SSC': 'https://ssc.gov.in', 'RRB': 'https://www.rrbapply.gov.in',
                'UPSSSC': 'https://upsssc.gov.in', 'UP Police': 'https://uppbpb.gov.in'}
OFFICIAL_SHORT = {'SSC': 'ssc.gov.in', 'RRB': 'rrbapply.gov.in', 'UPSSSC': 'upsssc.gov.in',
                  'UP Police': 'uppbpb.gov.in'}


def ist_date(t=None):
    return time.strftime('%d %b %Y', time.gmtime((t or NOW) + IST))


OFFICIAL_HOST = re.compile(r'(\.gov\.in|\.nic\.in|digialm\.com|\.gov|uppbpb\.gov\.in)$', re.I)
EVENT_WORDS = {
    'Exam City Slip': r'city|intimation|slip',
    'Admit Card': r'admit|hall ?ticket|call ?letter|e-?admit',
    'Answer Key': r'answer|key|response',
    'Result': r'result|merit|marks|cut ?off|score',
    'Exam Date': r'schedule|date|calendar|notice',
    'Notification': r'notification|advt|advertisement|apply|registration|notice|cen',
}


def find_official_link(item):
    """Look inside the news articles for a direct link to an official (.gov.in / .nic.in) page or PDF."""
    body, exam, event = item['key'].split(' | ')
    words = EVENT_WORDS.get(event, '')
    best = None
    for s in item['sources']:
        if s.get('kind') != 'news':
            continue
        try:
            page = fetch(s['url'])
        except Exception as e:
            log(f'  link search: could not open {s["url"][:80]} ({str(e)[:60]})')
            continue
        for txt, url in headlines(page, s['url']) + [(t, u) for u, t in ANCHOR_LOOSE.findall(page)]:
            host = urllib.parse.urlparse(url).hostname or ''
            if not OFFICIAL_HOST.search(host):
                continue
            score = 1
            hay = f'{txt} {url}'
            if words and re.search(words, hay, re.I):
                score += 3
            if url.lower().endswith('.pdf'):
                score += 1
            if urllib.parse.urlparse(url).path in ('', '/'):
                score -= 1
            if not best or score > best[0]:
                best = (score, url)
    return best[1] if best and best[0] >= 2 else None


def item_line(item):
    body, exam, event = item['key'].split(' | ')
    txt = 'Exam calendar update' if exam == 'Exam Calendar' else f'{exam}: {EVENT_SHORT.get(event, event)}'
    line = f'• <b>{esc(txt)}</b>'
    off = next((s for s in item['sources'] if s.get('kind') == 'official'), None)
    links = []
    if off:
        links.append(f'<a href="{esc(off["url"])}">Official notice</a>')
    elif item.get('link'):
        links.append(f'<a href="{esc(item["link"])}">Official link</a>')
    else:
        links.append(f'<a href="{esc(OFFICIAL_URL[body])}">Official website</a>')
    prac = PRACTICE.get((body, exam))
    if prac:
        links.append(f'<a href="{esc(prac)}">Free practice</a>')
    return body, line + '\n   🔗 ' + ' | '.join(links)


def build_digest(items, date, title='Daily Exam Alerts'):
    """Channel post(s) for the day. Returns a list of message texts (split if too long)."""
    groups = {}
    for it in items:
        b, line = item_line(it)
        groups.setdefault(b, []).append(line)
    head = f'📋 <b>{esc(title)} — {esc(date)}</b>'
    blocks = []
    for b in BODY_ORDER + sorted(set(groups) - set(BODY_ORDER)):
        if b in groups:
            blocks.append(f'{EMOJI.get(b, "📢")} <b>{esc(b)}</b>\n' + '\n'.join(groups[b]))
    sites = ' | '.join(f'{b}: {OFFICIAL_SHORT[b]}' for b in BODY_ORDER if b in groups)
    foot = (f'🔗 Official websites — {esc(sites)}\n'
            '📝 Free mocks & PYQs: https://trickyssc.com\n'
            'Join: @trickyssc')
    posts, cur = [], head
    for blk in blocks:
        if len(cur) + len(blk) + len(foot) + 4 > TG_LIMIT:
            posts.append(cur)
            cur = head + ' (contd.)'
        cur += '\n\n' + blk
    posts.append(cur + '\n\n' + foot)
    return posts


def sources_text(items, date):
    lines = [f'🔎 <b>Sources for {esc(date)} — check before approving</b>']
    for i, it in enumerate(items, 1):
        lines.append(f'\n<b>{i}. {esc(it["key"])}</b>')
        for s in it['sources']:
            name = OFFICIAL_NAMES.get(s['site']) or NEWS_NAMES.get(s['site'], s['site'])
            lines.append(f'• {esc(name)}: <a href="{esc(s["url"])}">{esc(s["title"][:110])}</a>')
    out, cur = [], ''
    for l in lines:
        if len(cur) + len(l) + 1 > TG_LIMIT:
            out.append(cur)
            cur = ''
        cur += ('\n' if cur else '') + l
    if cur:
        out.append(cur)
    return out


def admin_preview(alert, note=''):
    n = len(alert['posts'])
    top = ('📬 <b>Your daily exam alerts are ready</b>\n'
           f'{len(alert["items"])} new notice(s). Tap Approve to post '
           + ('this' if n == 1 else f'these {n} posts') + ' to the channel.\n'
           '────────────\n')
    body = alert['posts'][0] if n == 1 else alert['posts'][0] + '\n…(continued in the next post)'
    return top + body + ('\n────────────\n<b>' + note + '</b>' if note else '')


def buttons(aid):
    return {'inline_keyboard': [[{'text': '✅ Approve', 'callback_data': f'ap:{aid}'},
                                 {'text': '❌ Skip', 'callback_data': f'sk:{aid}'}]]}


# ---------- state ----------
def load_state():
    try:
        with open(STATE_FILE, encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return {}


def save_state(st):
    with open(STATE_FILE, 'w', encoding='utf-8') as f:
        json.dump(st, f, ensure_ascii=False, indent=1, sort_keys=True)


def kstr(key):
    return ' | '.join(key)


def process_taps(st):
    """Handle Approve / Skip taps from the admin."""
    if not TOKEN or not ADMIN:
        return
    res = tg('getUpdates', offset=st.get('update_offset', 0), timeout=0,
             allowed_updates=['callback_query'])
    if not res or not res.get('ok'):
        return
    for u in res.get('result', []):
        st['update_offset'] = u['update_id'] + 1
        cq = u.get('callback_query')
        if not cq:
            continue
        if str(cq.get('from', {}).get('id')) != ADMIN:
            tg('answerCallbackQuery', callback_query_id=cq['id'], text='Not allowed')
            continue
        action, _, aid = (cq.get('data') or '').partition(':')
        alert = st.get('alerts', {}).get(aid)
        msg = cq.get('message') or {}
        if not alert or alert.get('status') != 'waiting':
            tg('answerCallbackQuery', callback_query_id=cq['id'], text='Already handled')
            continue
        if action == 'ap':
            ok = True
            if not DRY_RUN:
                for post in alert['posts']:
                    r = tg('sendMessage', chat_id=CHANNEL, text=post, parse_mode='HTML',
                           link_preview_options={'is_disabled': True})
                    ok = ok and bool(r and r.get('ok'))
            alert['status'] = 'posted' if ok else 'waiting'
            note = '✅ Posted to the channel' if ok else '⚠️ Posting failed, tap Approve again'
        else:
            alert['status'] = 'skipped'
            note = '❌ Skipped'
        alert['handled_at'] = NOW
        tg('answerCallbackQuery', callback_query_id=cq['id'], text=note)
        if msg.get('message_id'):
            tg('editMessageText', chat_id=msg['chat']['id'], message_id=msg['message_id'],
               text=admin_preview(alert, note), parse_mode='HTML',
               link_preview_options={'is_disabled': True})


def send_digest(st):
    """Once a day, at or after 7 AM IST, send the admin everything collected since the last digest."""
    today = ist_date()
    hour = time.gmtime(NOW + IST).tm_hour
    if 'last_digest' not in st:          # just switched on: first digest is the next 7 AM
        st['last_digest'] = today if hour >= DIGEST_HOUR else ''
        return 0
    if hour < DIGEST_HOUR or st.get('last_digest') == today:
        return 0
    items = st.get('queue', [])
    st['last_digest'] = today
    if not items:
        log('Digest: nothing new today')
        if not DRY_RUN:
            tg('sendMessage', chat_id=ADMIN, parse_mode='HTML',
               text=f'📋 <b>Daily Exam Alerts — {esc(today)}</b>\nNo new SSC / RRB / UPSSSC / UP Police notices in the last 24 hours.')
        return 0
    aid = hashlib.sha1(f'digest|{today}|{NOW}'.encode()).hexdigest()[:10]
    alert = {'type': 'digest', 'date': today, 'items': items, 'posts': build_digest(items, today),
             'status': 'waiting', 'created': NOW}
    st['alerts'][aid] = alert
    st['queue'] = []
    log(f'Digest {aid}: {len(items)} item(s), {len(alert["posts"])} post(s)')
    if DEBUG:
        for t in alert['posts']:
            log(t)
    if not DRY_RUN:
        for t in sources_text(items, today):
            tg('sendMessage', chat_id=ADMIN, text=t, parse_mode='HTML',
               link_preview_options={'is_disabled': True})
        tg('sendMessage', chat_id=ADMIN, text=admin_preview(alert), parse_mode='HTML',
           link_preview_options={'is_disabled': True}, reply_markup=buttons(aid))
    return len(items)


def send_roundup(st):
    """One-off 'Latest Exam Updates' digest built from what the sources list right now
    (2+ news sites agree, or an official site plus a news site). Does not touch seen/alerted."""
    groups = {}
    for name, (url, kind, fbody) in SOURCES.items():
        try:
            items = headlines(fetch(url), url)
        except Exception as e:
            log(f'{name}: FAILED ({str(e)[:80]})')
            continue
        for title, link in items:
            slug = urllib.parse.urlparse(link).path.replace('-', ' ').replace('_', ' ')
            if kind == 'official' and re.search(OFFICIAL_SKIP, title, re.I):
                continue
            key = classify(f'{title} {slug}', fbody if kind == 'official' else None)
            if not key:
                continue
            g = groups.setdefault(kstr(key), [])
            if not any(x['site'] == name for x in g):
                g.append({'site': name, 'kind': kind, 'title': title, 'url': link})
    items = []
    for k, srcs in groups.items():
        news = {x['site'] for x in srcs if x['kind'] == 'news'}
        if len(news) >= 2 or (news and any(x['kind'] == 'official' for x in srcs)):
            it = {'key': k, 'sources': srcs, 'confirmed': NOW}
            if not any(x['kind'] == 'official' for x in srcs):
                it['link'] = find_official_link(it)
            items.append(it)
            log(f'ROUNDUP: {k} <= {[x["site"] for x in srcs]}  link={it.get("link")}')
    order = {b: i for i, b in enumerate(BODY_ORDER)}
    items.sort(key=lambda it: order.get(it['key'].split(' | ')[0], 9))
    if not items:
        log('Roundup: nothing confirmed')
        return
    today = ist_date()
    aid = hashlib.sha1(f'roundup|{NOW}'.encode()).hexdigest()[:10]
    alert = {'type': 'roundup', 'date': today, 'items': items, 'status': 'waiting', 'created': NOW,
             'posts': build_digest(items, today, 'Latest Exam Updates')}
    st['alerts'][aid] = alert
    if DEBUG or DRY_RUN:
        for t in alert['posts']:
            log(t)
    if not DRY_RUN:
        for t in sources_text(items, today):
            tg('sendMessage', chat_id=ADMIN, text=t, parse_mode='HTML', link_preview_options={'is_disabled': True})
        tg('sendMessage', chat_id=ADMIN, text=admin_preview(alert), parse_mode='HTML',
           link_preview_options={'is_disabled': True}, reply_markup=buttons(aid))


def main():
    if not DRY_RUN and (not TOKEN or not ADMIN or not CHANNEL):
        log('Missing TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID / TELEGRAM_ADMIN_ID')
        return 1
    st = load_state()
    first_run = not st.get('seen')
    st.setdefault('seen', {})        # headline hash -> first seen time
    st.setdefault('pending', {})     # key -> {first, sources:[...]}
    st.setdefault('alerted', {})     # key -> time alerted (or baseline)
    st.setdefault('alerts', {})      # id -> alert
    st.setdefault('fails', {})       # source -> consecutive fails

    process_taps(st)
    if ROUNDUP:
        send_roundup(st)
        if not DRY_RUN:
            save_state(st)
        return 0

    new_items = []
    for name, (url, kind, fbody) in SOURCES.items():
        try:
            page = fetch(url)
            items = headlines(page, url)
            st['fails'][name] = 0
        except Exception as e:
            st['fails'][name] = st['fails'].get(name, 0) + 1
            log(f'{name}: FAILED ({str(e)[:120]}) fails={st["fails"][name]}')
            if st['fails'][name] == FAIL_ALERT_AT and name != 'adda247':
                tg('sendMessage', chat_id=ADMIN,
                   text=f'⚠️ Exam alerts: {name} ({url}) has not loaded for about 6 hours.')
            continue
        n_new = 0
        for title, link in items:
            slug = urllib.parse.urlparse(link).path.replace('-', ' ').replace('_', ' ')
            if kind == 'official' and re.search(OFFICIAL_SKIP, title, re.I):
                continue
            key = classify(f'{title} {slug}', fbody if kind == 'official' else None)
            if not key:
                continue
            if DEBUG:
                log(f'  [{name}] {kstr(key)}  ::  {title[:120]}')
            h = hashlib.sha1(f'{name}|{title}'.encode()).hexdigest()[:16]
            if h in st['seen']:
                continue
            st['seen'][h] = NOW
            n_new += 1
            new_items.append((name, kind, key, title, link))
        log(f'{name}: ok, {len(items)} links, {n_new} new relevant')

    if first_run and not DRY_RUN:
        for name, kind, key, title, link in new_items:
            st['alerted'][kstr(key)] = NOW
        log(f'First run: marked {len(new_items)} current headlines as already seen. No alerts sent.')
        st['last_run'] = NOW
        save_state(st)
        return 0

    for name, kind, key, title, link in new_items:
        k = kstr(key)
        p = st['pending'].setdefault(k, {'first': NOW, 'sources': []})
        if not any(s['site'] == name for s in p['sources']):
            p['sources'].append({'site': name, 'kind': kind, 'title': title, 'url': link})

    st.setdefault('queue', [])
    queued = 0
    for k, p in list(st['pending'].items()):
        last = st['alerted'].get(k)
        if last and NOW - last < REALERT_AFTER:
            del st['pending'][k]
            continue
        news = {s['site'] for s in p['sources'] if s['kind'] == 'news'}
        official = any(s['kind'] == 'official' for s in p['sources'])
        if official or len(news) >= 2:
            item = {'key': k, 'sources': p['sources'], 'confirmed': NOW}
            if not any(x['kind'] == 'official' for x in p['sources']):
                item['link'] = find_official_link(item)
            st['queue'].append(item)
            st['alerted'][k] = NOW
            del st['pending'][k]
            log(f'QUEUED for digest: {k} <= {[s["site"] for s in p["sources"]]}')
            log(f'    link: {item.get("link") or "(official notice / website)"}')
            queued += 1
        elif NOW - p['first'] > PENDING_TTL:
            log(f'dropped (single source for 24h): {k} <= {[s["site"] for s in p["sources"]]}')
            del st['pending'][k]

    sent = send_digest(st)

    # housekeeping
    st['seen'] = {h: t for h, t in st['seen'].items() if NOW - t < 120 * DAY}
    st['alerted'] = {k: t for k, t in st['alerted'].items() if NOW - t < 120 * DAY}
    st['alerts'] = {a: v for a, v in st['alerts'].items() if NOW - v['created'] < 30 * DAY}
    st['last_run'] = NOW
    if not DRY_RUN:
        save_state(st)
    log(f'Done. {queued} newly confirmed, {len(st["queue"])} queued for the next digest, '
        f'{sent} sent in a digest now, {len(st["pending"])} waiting for a second source.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
