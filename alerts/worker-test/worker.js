// TSSC-EXAMALERTS-WORKERTEST-V1
// Test only: can a Cloudflare Worker open the official SSC / RRB / UP Police sites
// that block GitHub's servers? Open the Worker's address in a browser; the answer
// shows which Cloudflare data centre ran it (colo) and what each site returned.
// Nothing is stored and nothing is posted to Telegram.

const SITES = [
  ['ssc-home', 'https://ssc.gov.in/'],
  ['ssc-noticeboard', 'https://ssc.gov.in/home/notice-board'],
  ['ssc-old', 'https://ssc.nic.in/'],
  ['rrb-chandigarh', 'https://www.rrbcdg.gov.in/'],
  ['rrb-apply', 'https://www.rrbapply.gov.in/'],
  ['rrb-prayagraj', 'https://rrbald.gov.in/'],
  ['rrb-chennai', 'https://www.rrbchennai.gov.in/'],
  ['rrb-mumbai', 'https://rrbmumbai.gov.in/'],
  ['up-police-uppbpb', 'https://uppbpb.gov.in/'],
];

const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36';

async function check(name, url) {
  const t0 = Date.now();
  const ctl = new AbortController();
  const timer = setTimeout(() => ctl.abort(), 20000);
  try {
    const r = await fetch(url, {
      headers: { 'User-Agent': UA, 'Accept-Language': 'en-IN,en;q=0.9', Accept: 'text/html,*/*' },
      redirect: 'follow',
      signal: ctl.signal,
    });
    const body = await r.text();
    const m = body.match(/<title[^>]*>([^<]*)/i);
    return {
      name, url, status: r.status, bytes: body.length, ms: Date.now() - t0,
      ok: r.status === 200 && body.length > 500,
      title: m ? m[1].replace(/\s+/g, ' ').trim().slice(0, 80) : '',
    };
  } catch (e) {
    return { name, url, status: 'ERR', ok: false, ms: Date.now() - t0, error: String(e && e.message || e).slice(0, 150) };
  } finally {
    clearTimeout(timer);
  }
}

export default {
  async fetch(request) {
    const results = await Promise.all(SITES.map(([n, u]) => check(n, u)));
    const cf = request.cf || {};
    const out = {
      ranAt: new Date().toISOString(),
      colo: cf.colo || '?',
      visitorCountry: cf.country || '?',
      reachable: results.filter(r => r.ok).length + ' of ' + results.length,
      results,
    };
    return new Response(JSON.stringify(out, null, 2), {
      headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
    });
  },
};
