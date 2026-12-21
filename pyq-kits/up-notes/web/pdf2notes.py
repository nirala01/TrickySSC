"""TSSC-PDFNOTES-V1 (21 Dec 2026): turns Ashish's notes PDFs (made from HTML: headings, paragraphs, lists, tables)
into notes-page HTML. Used by build_pdf_notes.py; needs PyMuPDF (pip install pymupdf).

convert(pdf, cfg) -> list of chapters [{'title', 'html'}]
cfg: h2 / h3 / h4 = rules that tell a heading line from body text, skip = lines to drop (headers, footers),
bold = how a span is bold, skip_pages = pages to drop (cover, contents)."""
import re, html
import pymupdf as fitz

E = lambda x: html.escape(x, quote=False)

def _inside(bb, boxes):
    cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
    return any(b[0] - 1 <= cx <= b[2] + 1 and b[1] - 1 <= cy <= b[3] + 1 for b in boxes)

def _spans_html(spans, isbold):
    out, cur, curb = [], '', None
    for s in spans:
        b = isbold(s)
        if b != curb and cur:
            out.append(f'<b>{E(cur)}</b>' if curb else E(cur)); cur = ''
        curb = b; cur += s['text']
    if cur: out.append(f'<b>{E(cur)}</b>' if curb else E(cur))
    h = ''.join(out)
    return re.sub(r'</b>(\s*)<b>', r'\1', h)

BUL = re.compile(r'^\s*([•●▪◦‣\-–]|\d{1,2}[.)]|\([a-z]\)|[a-d][.)])\s+')

def convert(path, cfg):
    d = fitz.open(path)
    isbold = cfg['bold']
    items = []          # (page, y, kind, payload)
    for pno, page in enumerate(d):
        if pno in cfg.get('skip_pages', ()): continue
        tabs = page.find_tables().tables
        boxes = [t.bbox for t in tabs]
        for t in tabs:
            rows = [[(c or '').replace('\n', ' ').strip() for c in r] for r in t.extract()]
            rows = [r for r in rows if any(r)]
            j = []      # a cell that wrapped onto a new line comes back as a row with an empty first cell
            for r in rows:
                if j and len(j) > 1 and not r[0] and any(r[1:]) and len(r) == len(j[-1]):
                    j[-1] = [(a + ' ' + b).strip() for a, b in zip(j[-1], r)]
                elif (j and len(j) > 1 and r[0] and not any(r[1:]) and len(r) == len(j[-1]) and len(r) > 1
                        and (j[-1][0].endswith(('/', ',', '-', '–', ' and', '&')) or r[0][:1].islower())):
                    j[-1][0] = (j[-1][0] + ' ' + r[0]).strip()
                else: j.append(r)
            rows = j
            if rows: items.append((pno, t.bbox[1], 'table', rows))
        for b in page.get_text('dict')['blocks']:
            if b.get('type') != 0: continue
            lines = []
            for l in b['lines']:
                sp = [s for s in l['spans'] if s['text'].strip() or s['text'] == ' ']
                if not sp or _inside(l['bbox'], boxes): continue
                txt = ''.join(s['text'] for s in sp).strip()
                if not txt or cfg['skip'](txt, sp): continue
                lines.append((l['bbox'], sp, txt))
            if not lines: continue
            # one block can hold a heading and text; split it into runs of the same kind
            run = []
            def flush():
                if run: items.append((pno, run[0][0][1], 'lines', list(run))); run.clear()
            prev = None
            for ln in lines:
                k = cfg['kind'](ln[1], ln[2])
                if prev is not None and (k != prev or k != 'p' or BUL.match(ln[2])): flush()
                run.append(ln); prev = k
            flush()
    items.sort(key=lambda x: (x[0], x[1]))
    if cfg.get('join'):     # PDFs that put every line in its own block: join the lines of one paragraph
        out = []
        for it in items:
            pv = out[-1] if out else None
            if (pv and it[2] == 'lines' and pv[2] == 'lines' and it[0] == pv[0]
                    and cfg['kind'](it[3][0][1], it[3][0][2]) == 'p' and cfg['kind'](pv[3][0][1], pv[3][0][2]) == 'p'
                    and not BUL.match(it[3][0][2])):
                a, b = pv[3][-1][0], it[3][0][0]
                if abs(a[0] - b[0]) < 1.5 and 0 <= b[1] - a[3] < 0.42 * it[3][0][1][0]['size']:
                    pv[3].extend(it[3]); continue
            out.append(it)
        items = out
    chapters, cur = [], None
    def add(h):
        nonlocal cur
        if cur is None: cur = {'title': '', 'html': ''}; chapters.append(cur)
        cur['html'] += h
    for pno, y, kind, pay in items:
        if kind == 'table':
            head, body = pay[0], pay[1:]
            if len(head) == 1 and not body:      # a one-cell box (tip / note)
                add(f'<div class="box key"><span class="t">Note</span>{E(head[0])}</div>'); continue
            th = ''.join(f'<th>{E(c)}</th>' for c in head)
            tb = ''.join('<tr>' + ''.join(f'<td>{E(c)}</td>' for c in r) + '</tr>' for r in body)
            add(f'<div class="tw wide"><table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>'); continue
        k = cfg['kind'](pay[0][1], pay[0][2])
        text = ' '.join(t for _, _, t in pay)
        if k == 'skip': continue
        if k == 'h2':
            cur = {'title': text, 'html': ''}; chapters.append(cur); continue
        if k in ('h3', 'h4'):
            add(f'<{k}>{E(text)}</{k}>'); continue
        hs = ' '.join(_spans_html(sp, isbold) for _, sp, _ in pay)
        m = BUL.match(text)
        bx = cfg.get('bullet_x')
        if not m and bx and bx[0] <= pay[0][0][0] <= bx[1]:
            add(f'<li>{hs}</li>'); continue
        if m:
            hs = BUL.sub('', hs, count=1) if BUL.match(re.sub('<[^>]+>', '', hs)) else hs
            hs = re.sub(r'^(<b>)?\s*([•●▪◦‣\-–]|\d{1,2}[.)]|\([a-z]\)|[a-d][.)])\s+', r'\1', hs)
            add(f'<li>{hs}</li>')
        else:
            add(f'<p>{hs}</p>')
    for c in chapters:
        h = c['html']
        h = re.sub(r'((?:<li>.*?</li>)+)', r'<ul>\1</ul>', h, flags=re.S)
        h = re.sub(r'<b>\s*</b>', '', h)
        c['html'] = h
    return chapters
