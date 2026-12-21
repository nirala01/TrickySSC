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
        tabs = list(page.find_tables().tables)
        boxes = []
        lines_all = [l for b in page.get_text('dict')['blocks'] if b.get('type') == 0 for l in b['lines']]
        for t in tabs:
            rows = [[(c or '').replace('\n', ' ').strip() for c in r] for r in t.extract()]
            # a framed box of text (not a table): read as text
            if any(len(c) > 300 for r in rows for c in r) or any(r and re.match(r'^[A-Z]?\d+\.\d+\s', r[0]) for r in rows[1:]):
                if not getattr(t, '_inner', False):   # a real table may sit inside the box
                    for x in page.find_tables(clip=fitz.Rect(t.bbox) + (3, 3, -3, -3)).tables:
                        if tuple(round(v) for v in x.bbox) != tuple(round(v) for v in t.bbox): x._inner = True; tabs.append(x)
                continue
            boxes.append(t.bbox)
            # a header cell of two lines can start just above the table's frame: those first lines belong to the header
            try: cols = [c for c in t.rows[0].cells]
            except Exception: cols = []
            if rows and cols and len(cols) == len(rows[0]):
                top = t.bbox[1]; extra = [''] * len(cols)
                for l in sorted(lines_all, key=lambda l: l['bbox'][1]):
                    x0, y0, x1, y1 = l['bbox']; cx = (x0 + x1) / 2; tx = ''.join(sp['text'] for sp in l['spans']).strip()
                    if not tx or not (top - 16 <= y0 and y1 <= top + 2): continue
                    for i, c in enumerate(cols):
                        if c and c[0] - 1 <= cx <= c[2] + 1:
                            extra[i] = (extra[i] + ' ' + tx).strip(); boxes.append(l['bbox']); break
                rows[0] = [(e + ' ' + r).strip() for e, r in zip(extra, rows[0])]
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
            if rows: items.append((pno, t.bbox[1], 'table', rows, cols))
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
                if re.fullmatch(r'[→←↓↑⇒➜➔]+', ln[2]): continue   # an arrow of a flow drawing, not text
                k = cfg['kind'](ln[1], ln[2])
                cont = k == prev and k in ('h3', 'h4') and not re.match(r'^[A-Z]?\d+(\.\d+)?\s', ln[2])   # a heading on two lines
                if prev is not None and not cont and (k != prev or k != 'p' or BUL.match(ln[2])): flush()
                run.append(ln); prev = k
            flush()
    items.sort(key=lambda x: (x[0], x[1]))
    # a header row whose first lines were printed before the table (often at the foot of the page before):
    # the short lines just before it go into the header cells by their position
    fixed = []
    for it in items:
        if it[2] == 'table' and len(it) > 4 and it[4] and fixed and fixed[-1][2] == 'lines' and any(not c for c in it[3][0]):
            prev, cols, rows = fixed[-1], it[4], it[3]
            if prev[0] in (it[0], it[0] - 1) and len(prev[3]) <= 2 * len(cols):
                slot = []
                for bb, sp, tx in prev[3]:
                    cx = (bb[0] + bb[2]) / 2
                    i = next((i for i, c in enumerate(cols) if c and c[0] - 1 <= cx <= c[2] + 1), None)
                    if i is None or len(tx) > 60 or re.match(r'^[A-Z]?\d+\.\d+\s', tx): slot = None; break
                    slot.append((i, tx))
                if slot and len({i for i, _ in slot}) >= 2:
                    head = list(rows[0])
                    for i, tx in reversed(slot): head[i] = (tx + ' ' + head[i]).strip()
                    rows[0] = head; fixed.pop()
        # a table that runs on from the page before: one table; a first row with empty cells is the rest of the last row
        if it[2] == 'table' and fixed and fixed[-1][2] == 'table' and fixed[-1][0] == it[0] - 1 and len(fixed[-1][3][0]) == len(it[3][0]):
            prev_rows, rows = fixed[-1][3], [list(r) for r in it[3]]
            if rows and any(not c for c in rows[0]) and len(prev_rows) > 1:
                prev_rows[-1] = [(a + ' ' + b).strip() for a, b in zip(prev_rows[-1], rows[0])]; rows = rows[1:]
            prev_rows.extend(rows); continue
        fixed.append(it)
    items = fixed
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
    for pno, y, kind, pay, *_ in items:
        if kind == 'table':
            keep = [i for i in range(len(pay[0])) if any(i < len(r) and r[i] for r in pay)]   # columns empty in every row go
            pay = [[r[i] for i in keep if i < len(r)] for r in pay]
            cap = ''
            if len(pay) > 2 and sum(1 for c in pay[0] if c) == 1 and len(pay[0]) > 1 and all(pay[1]):   # a title line read as the header
                cap = next(c for c in pay[0] if c); pay = pay[1:]
            for i in range(len(pay[0]) - 1, 0, -1):   # a column with no header holds the overflow of the column on its left
                if not pay[0][i]:
                    for r in pay:
                        if i < len(r): r[i - 1] = (r[i - 1] + ' ' + r[i]).strip(); del r[i]
            if cap: add(f'<p><b>{E(cap)}</b></p>')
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
            if cur and cur['html'].endswith(f'</{k}>') and not re.match(r'^[A-Z]?\d+(\.\d+)?\s', text):   # the second line of a heading
                cur['html'] = cur['html'][:-len(f'</{k}>')] + ' ' + E(text) + f'</{k}>'; continue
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
