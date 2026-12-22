# Question figures redrawn for the 2022 papers: 3-circle Venn, bar graph, line graph with a table, crops of the embedded pictures.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solfig import *
from PIL import Image
COL = ['#4472C4', '#ED7D31', '#70AD47', '#A5A5A5']; RED = '#c0392b'
def venn3(out, names, n):   # n = top-left only, top-right only, bottom only, TL&TR, TL&B, TR&B, all three
    fig, ax = new(5.2, 4.8)
    for c in ((-1, 0.75), (1, 0.75), (0, -0.95)): ax.add_patch(Circle(c, 1.75, fc='none', ec='black', lw=1.6))
    for (x, y), t in zip(((-1.65, 1.15), (1.65, 1.15), (0, -1.75), (0, 1.3), (-0.95, -0.2), (0.95, -0.2), (0, 0.2)), n): note(ax, x, y, str(t), 14)
    note(ax, -1.9, 2.75, names[0], 13, BLUE); note(ax, 1.9, 2.75, names[1], 13, BLUE); note(ax, 0, -3.0, names[2], 13, BLUE); ax.set_xlim(-3.4, 3.4); save(fig, ax, out)
def venn3t(out, names, n):   # one circle on top, two below; n = top only, left only, right only, T&L, T&R, L&R, all
    fig, ax = new(5.2, 4.8)
    for c in ((0, 0.95), (-1, -0.75), (1, -0.75)): ax.add_patch(Circle(c, 1.75, fc='none', ec='black', lw=1.6))
    for (x, y), t in zip(((0, 1.6), (-1.75, -1.3), (1.75, -1.3), (-0.95, 0.2), (0.95, 0.2), (0, -1.35), (0, -0.2)), n): note(ax, x, y, str(t), 14)
    note(ax, 0, 2.2, names[0], 13, BLUE); note(ax, -1.75, -0.8, names[1], 13, BLUE); note(ax, 1.75, -0.8, names[2], 13, BLUE); save(fig, ax, out)
def bars(out, cats, series, title='', ylabel='', horiz=False, w=7, h=4.2, lim=None):   # series = [(name, values)]
    fig, ax = plt.subplots(figsize=(w, h)); k = len(series); bw = 0.8 / k
    for i, (nm, v) in enumerate(series):
        p = [j + (i - (k - 1) / 2) * bw for j in range(len(cats))]
        b = (ax.barh if horiz else ax.bar)(p, v, bw * 0.92, color=COL[i], label=nm)
        for q, x in zip(p, v): ax.text(x, q, f' {x}', va='center', fontsize=10) if horiz else ax.text(q, x, str(x), ha='center', va='bottom', fontsize=10)
    if horiz: ax.set_yticks(range(len(cats)), cats); ax.invert_yaxis(); ax.set_xlabel(ylabel); ax.grid(axis='x', color='#ccc', lw=0.6)
    else: ax.set_xticks(range(len(cats)), cats); ax.set_ylabel(ylabel); ax.grid(axis='y', color='#ccc', lw=0.6)
    if lim: (ax.set_xlim if horiz else ax.set_ylim)(0, lim)
    ax.set_axisbelow(True); [ax.spines[s].set_visible(False) for s in ('top', 'right')]
    if k > 1: ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.12 if not (horiz and ylabel) else -0.17), ncol=k, frameon=False)
    if title: ax.set_title(title, fontsize=13)
    fig.savefig(out, dpi=140, bbox_inches='tight', pad_inches=0.12, facecolor='white'); plt.close(fig); print(out)
def lines(out, cats, series, title='', ylabel='', table=True, w=7.4, h=4.4, lim=None):
    fig, ax = plt.subplots(figsize=(w, h))
    for i, (nm, v) in enumerate(series): ax.plot(range(len(cats)), v, marker='os^'[i], color=COL[i], lw=2, label=nm)
    ax.set_xlim(-0.5, len(cats) - 0.5); ax.grid(axis='y', color='#ccc', lw=0.6); ax.set_ylabel(ylabel)
    if lim: ax.set_ylim(0, lim)
    if table:
        ax.set_xticks([]); t = ax.table([[str(x) for x in v] for _, v in series], rowLabels=[s for s, _ in series], colLabels=cats, loc='bottom', cellLoc='center'); t.auto_set_font_size(False); t.set_fontsize(10.5); t.scale(1, 1.5)
        for i in range(len(series)): t[i + 1, -1].get_text().set_color(COL[i])
    ax.legend(loc='upper left', frameon=False)
    if title: ax.set_title(title, fontsize=13)
    fig.savefig(out, dpi=140, bbox_inches='tight', pad_inches=0.12, facecolor='white'); plt.close(fig); print(out)
def crop(src, box, out, k=2):   # part of a picture embedded in the PDF (box in its own pixels), enlarged k times
    if not os.path.exists(src): print('source picture missing, keep the old', out); return
    im = Image.open(src).convert('RGB').crop(box); im = im.resize((im.width * k, im.height * k), Image.LANCZOS)
    o = Image.new('RGB', (im.width + 16, im.height + 16), 'white'); o.paste(im, (8, 8)); o.save(out); print(out, o.size)
