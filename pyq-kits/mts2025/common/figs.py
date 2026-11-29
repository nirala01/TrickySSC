"""Make the figure PNGs for a paper into <paperdir>/fig/ and build <PREFIX>-figures.docx.
usage: python figs.py <paperdir>
data.FIGSRC per figure question:
  ('pie_pct', [(label, %)...], title)   our own clean pie, labels "S1 22%"
  ('pie_deg', [(label, deg)...], title) our own clean pie, labels "A 72°"
  ('bar', [(label, value)...], title)   our own clean bar graph, value on each bar
  ('bar2', [(label, v1, v2)...], ylabel, (name1, name2))  our own clean double-bar graph (white + grey bars, legend)
  ('line', [(label, value)...], ylabel)  our own clean line chart, value written at each point
SOLUTION figures: <paperdir>/solfig.py holds one function qNN(F) per question (see common/solfig.py); each is drawn to
fig/qNN_sol.png and put in the docx under a "Solution:" line (the uploader stores it as the question's solutionImage).
A question may have a solution figure without being a figure question — then its block is just Q.N, Solution:, picture.
  ('png', 'raw/qNN_stem.png', [4 option png paths] or None)  black/white raster already pulled from the Testbook PDF
                                                (read through Claude in Chrome when the shell cannot fetch the PDF)
  ('pdf', stem_xref, [4 option xrefs] or None)  raster from <paperdir>/src.pdf (Testbook PDF), thresholded to pure
                                                black/white so the faint watermark digits vanish; native size, never upscaled
docx grammar (PROMPT-2): title "SSC MTS <year> – DD Mon YYYY – Shift n – Figures", then per question
"Q.N", "[figure]", picture, and for option figures "Figure 1".."Figure 4" each followed by its picture.
"""
import sys, os, io, importlib.util
from PIL import Image
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from docx import Document
from docx.shared import Inches

import re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
pdir = sys.argv[1]
spec = importlib.util.spec_from_file_location('data', os.path.join(pdir, 'data.py'))
D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
fdir = os.path.join(pdir, 'fig'); os.makedirs(fdir, exist_ok=True)
THRESH = getattr(D, 'THRESH', 185)


def pie(items, unit, fn):
    fig, ax = plt.subplots(figsize=(4.2, 4.2), dpi=110)
    vals = [v for _, v in items]
    labels = [f'{k}\n{v}{unit}' for k, v in items]
    ax.pie(vals, labels=None, startangle=90, counterclock=False,
           wedgeprops=dict(edgecolor='black', linewidth=1.2, facecolor='white'))
    import math
    tot = sum(vals); a = 90.0
    for (k, v), lab in zip(items, labels):
        mid = a - v / tot * 180.0; a -= v / tot * 360.0
        r = 0.62 if v / tot >= 0.08 else 1.2
        ax.text(r * math.cos(math.radians(mid)), r * math.sin(math.radians(mid)), lab, ha='center', va='center', fontsize=11)
    ax.set_aspect('equal'); ax.set_xlim(-1.45, 1.45); ax.set_ylim(-1.45, 1.45); ax.axis('off')
    fig.savefig(fn, bbox_inches='tight', pad_inches=0.08, facecolor='white'); plt.close(fig)


def bar(items, ylab, fn):
    fig, ax = plt.subplots(figsize=(max(4.2, 0.75 * len(items) + 1.5), 3.4), dpi=110)
    ks = [k for k, _ in items]; vs = [v for _, v in items]
    b = ax.bar(ks, vs, color='white', edgecolor='black', linewidth=1.2, width=0.5)
    for r, v in zip(b, vs):
        ax.text(r.get_x() + r.get_width() / 2, v, f'{v}', ha='center', va='bottom', fontsize=10)
    ax.set_ylabel(ylab, fontsize=10); ax.set_ylim(0, max(vs) * 1.18)
    ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)
    fig.savefig(fn, bbox_inches='tight', pad_inches=0.08, facecolor='white'); plt.close(fig)


def line(items, ylab, fn):
    fig, ax = plt.subplots(figsize=(max(4.6, 0.8 * len(items) + 1.5), 3.4), dpi=110)
    ks = [k for k, _ in items]; vs = [v for _, v in items]
    ax.plot(ks, vs, color='black', linewidth=1.3, marker='o', markersize=5, markerfacecolor='black')
    for i, v in enumerate(vs):
        low = 0 < i < len(vs) - 1 and v < vs[i - 1] and v < vs[i + 1]   # label a dip below the point, clear of the line
        ax.annotate(f'{v}', (i, v), textcoords='offset points', xytext=(0, -15 if low else 7), ha='center', fontsize=10)
    ax.set_ylabel(ylab, fontsize=10); ax.set_ylim(0, max(vs) * 1.2); ax.margins(x=0.08)
    ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)
    fig.savefig(fn, bbox_inches='tight', pad_inches=0.08, facecolor='white'); plt.close(fig)


def bar2(items, ylab, names, fn):
    import numpy as np
    fig, ax = plt.subplots(figsize=(max(5.0, 1.05 * len(items) + 1.5), 3.6), dpi=110)
    x = np.arange(len(items)); w = 0.34
    for off, idx, col, nm in ((-w / 2, 1, 'white', names[0]), (w / 2, 2, '0.6', names[1])):
        vs = [it[idx] for it in items]
        b = ax.bar(x + off, vs, w, color=col, edgecolor='black', linewidth=1.2, label=nm)
        for r, v in zip(b, vs):
            ax.text(r.get_x() + r.get_width() / 2, v, f'{v}', ha='center', va='bottom', fontsize=9)
    ax.set_xticks(x); ax.set_xticklabels([it[0] for it in items])
    ax.set_ylabel(ylab, fontsize=10); ax.set_ylim(0, max(max(it[1], it[2]) for it in items) * 1.2)
    ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.12), ncol=2, frameon=False, fontsize=10)
    fig.savefig(fn, bbox_inches='tight', pad_inches=0.08, facecolor='white'); plt.close(fig)


def copy_png(src, fn):
    Image.open(src).convert('1').save(fn)


def raster(doc, xref, fn):
    info = doc.extract_image(xref)
    im = Image.open(io.BytesIO(info['image'])).convert('L')
    im = im.point(lambda p: 255 if p >= THRESH else 0).convert('1')
    im.save(fn)
    return im.size


def solution_figs():
    """{n: png} for every qNN function in <paperdir>/solfig.py (none if the file is absent)"""
    path = os.path.join(pdir, 'solfig.py')
    if not os.path.exists(path): return {}
    from solfig import Fig
    sp = importlib.util.spec_from_file_location('paper_solfig', path); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
    out = {}
    for nm in sorted(x for x in dir(M) if re.fullmatch(r'q\d\d', x)):
        F = Fig(); getattr(M, nm)(F); fn = os.path.join(fdir, f'{nm}_sol.png'); F.save(fn); out[int(nm[1:])] = fn
    return out


def main():
    files = {}
    pdf = None
    for n in sorted(D.FIG):
        src = D.FIGSRC[n]; kind = src[0]
        stem = os.path.join(fdir, f'q{n:02d}_stem.png'); opts = []
        if kind == 'pie_pct': pie(src[1], '%', stem)
        elif kind == 'pie_deg': pie(src[1], '°', stem)
        elif kind == 'bar': bar(src[1], src[2], stem)
        elif kind == 'bar2': bar2(src[1], src[2], src[3], stem)
        elif kind == 'line': line(src[1], src[2], stem)
        elif kind == 'png':
            copy_png(os.path.join(pdir, src[1]), stem)
            for i, x in enumerate(src[2] or []):
                fn = os.path.join(fdir, f'q{n:02d}_opt{i + 1}.png'); copy_png(os.path.join(pdir, x), fn); opts.append(fn)
        elif kind == 'pdf':
            if pdf is None:
                import pymupdf
                pdf = pymupdf.open(os.path.join(pdir, 'src.pdf'))
            raster(pdf, src[1], stem)
            for i, x in enumerate(src[2] or []):
                fn = os.path.join(fdir, f'q{n:02d}_opt{i + 1}.png'); raster(pdf, x, fn); opts.append(fn)
        else:
            raise ValueError(kind)
        assert (D.FIG[n] == 'both') == bool(opts), f'Q{n} FIG kind vs option rasters'
        files[n] = (stem, opts)
    m = D.META
    docx = Document()
    docx.add_paragraph(f'SSC MTS {m["year"]} – {m["dd"]} {m["mon"]} {m["date"][-4:]} – Shift {m["shift"]} – Figures')
    sols = solution_figs()
    for n in sorted(set(files) | set(sols)):
        docx.add_paragraph(f'Q.{n}')
        if n in files:
            stem, opts = files[n]
            docx.add_paragraph('[figure]')
            w = Image.open(stem).size[0]
            docx.add_paragraph().add_run().add_picture(stem, width=Inches(min(5.5, w / 110)))
            for i, fn in enumerate(opts):
                docx.add_paragraph(f'Figure {i + 1}')
                docx.add_paragraph().add_run().add_picture(fn, width=Inches(min(2.2, Image.open(fn).size[0] / 110)))
        if n in sols:
            docx.add_paragraph('Solution:')
            docx.add_paragraph().add_run().add_picture(sols[n], width=Inches(min(4.6, Image.open(sols[n]).size[0] / 110)))
    out = os.path.join(pdir, 'out', f'{m["prefix"]}-figures.docx')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    docx.save(out); print('wrote', out, {n: (os.path.basename(s), len(o)) for n, (s, o) in files.items()}, 'solution figures', sorted(sols))


main()
