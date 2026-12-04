"""
HeFESTo Earth training-coverage Harker grids (as density_Harker_HeFESToEarth.pdf from
ngibbs_thesis_plots.py), with the cation mole-fraction ranges in Tables/WeiyiRanges.csv
drawn over them as transparent boxes: one box per model (whole mantle / two-layer upper /
two-layer lower, each with and without Na/Cr), spanning the pivot cation's range on x and
the other cation's range on y.

Produces, under --out-dir (default: generated/ next to this file), PDF + PNG:

    weiyi_ranges_Harker_Si_HeFESToEarth        Si vs every other cation, full training extent
    weiyi_ranges_Harker_Mg_HeFESToEarth        Mg vs every other cation, full training extent
    weiyi_ranges_Harker_Si_HeFESToEarth_zoom   the same, zoomed onto the boxes
    weiyi_ranges_Harker_Mg_HeFESToEarth_zoom

Range conventions in the CSV:
    "a-b"  -> box from a to b
    "a-"   -> no upper bound given: the box runs to the top/right edge of the panel, its
              fill and side edges fading to transparent there. Everything else is drawn
              first and the axis limits frozen, so the open boxes never set the limits.
    "0"    -> cation absent from that model: a zero-thickness box (a line) at 0

Usage
-----
    python fig_weiyi_ranges_harker.py
    python fig_weiyi_ranges_harker.py --out-dir thesis_plots
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, Rectangle
from matplotlib.lines import Line2D
from matplotlib.collections import LineCollection
from matplotlib.colors import to_rgb

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from ngibbs_thesis_plots import (   # noqa: E402
    FAMILIES, FS, TEXT_W, _density_heatmap, _fonts, _load_family, _tex,
)

RANGES_CSV = HERE.parent / 'Tables' / 'WeiyiRanges.csv'
FAMILY = 'HeFESToEarth'

# CSV cation name -> HeFESTo Earth Elkeys name
CSV_TO_KEY = {'Fe 2+': 'Fe', 'Fe 3+': 'Fe3'}

# Colour = mantle model (layer); line style = Na/Cr included or not.
# Colours chosen to stand off viridis (purple -> yellow).
LAYER_COLOR = {'Whole mantle': '#1a1a1a',
               'Two-layer upper': '#f28e1c',
               'Two-layer lower': '#e0218a'}
NACR_LS = {False: (0, (3, 1.5)), True: '-'}
OPEN_END = 1.0          # stands in for a missing upper bound (cation mol frac <= 1)
FILL_ALPHA = 0.22

# Bulk composition marked with a red cross: moles of each element, oxygen included, in
# HeFESTo's input format. Converted to the plots' basis by bulk_cation_fractions().
BULK_MOLES = {'Si': 3.70044876, 'Mg': 4.88475000, 'Fe': 0.47956251, 'Ca': 0.38712295,
              'Al': 0.33693795, 'Na': 0.30919042, 'Cr': 0.05985319, 'O': 13.97393808}
BULK_LABEL = 'bulk composition'
BOX_LW = 1.1


def _scenario_style(col: str):
    """'Two-layer, Na/Cr: upper' -> ('Two-layer upper', True)."""
    nacr = 'no Na/Cr' not in col
    if col.startswith('Whole mantle'):
        layer = 'Whole mantle'
    else:
        layer = 'Two-layer ' + col.rsplit(':', 1)[1].strip()
    return layer, nacr


def _parse_range(s) -> tuple[float, float, bool]:
    """'0.349-0.366' -> (lo, hi, open_top). '0.54-' -> (0.54, OPEN_END, True). '0' -> (0, 0, False)."""
    s = str(s).strip().replace('–', '-').replace('—', '-')   # en/em dashes
    if '-' not in s:
        v = float(s)
        return v, v, False
    lo, hi = s.split('-', 1)
    if hi.strip() == '':
        return float(lo), OPEN_END, True
    return float(lo), float(hi), False


def load_ranges(keys, path: Path = RANGES_CSV) -> dict:
    """{scenario column: {cation key: (lo, hi, open_top)}} for the rows that are one of the
    plotted cations ``keys``; any other row (e.g. 'Total Fe/Mg', or a note row with no name)
    is skipped and reported, since it has no axis on a cation-vs-cation panel."""
    df = pd.read_csv(path, skiprows=1, encoding='utf-8-sig', dtype=str)
    names = df['Cation'].fillna('').str.strip().map(lambda c: CSV_TO_KEY.get(c, c))
    keep = names.isin(keys)
    skipped = [n or '<unnamed row>' for n in names[~keep]]
    if skipped:
        print(f'  WeiyiRanges: skipping non-cation rows {skipped}')
    df = df[keep].set_index(names[keep])
    out = {}
    for col in df.columns.drop('Cation'):
        out[col] = {c: _parse_range(v) for c, v in df[col].items()
                    if isinstance(v, str) and v.strip()}
    return out


def bulk_cation_fractions(moles: dict = BULK_MOLES) -> dict:
    """Element moles (with O) -> cation mole fractions with 'Fe' ferrous and 'Fe3' ferric,
    oxygen converted to Fe3 by charge balance with ngibbs's own add_ferric_column -- the same
    speciation HeFESToAPI.ForwardMB and the deployment tests' standard-rock loader use."""
    from ngibbs.engine.API import add_ferric_column
    headers = list(moles)
    vals, headers = add_ferric_column(np.array([[moles[k] for k in headers]], float), headers)
    vals = vals[0].astype(float)
    return dict(zip(headers, vals / vals.sum()))


def _draw_boxes(ax, ranges, pivot, other):
    """Bounded boxes only: drawn before the axis limits are frozen, so they set them."""
    for col, r in ranges.items():
        if pivot not in r or other not in r:
            continue
        x0, x1, xopen = r[pivot]
        y0, y1, yopen = r[other]
        if xopen or yopen:
            continue
        layer, nacr = _scenario_style(col)
        c = LAYER_COLOR[layer]
        ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor=c, alpha=FILL_ALPHA,
                               edgecolor='none', zorder=6))
        ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor='none', edgecolor=c,
                               lw=BOX_LW, ls=NACR_LS[nacr], zorder=7))


def _faded_edge(ax, p0, p1, color, nacr, fade):
    """A straight box edge from p0 to p1 (data coords), cut into dashes (or short pieces,
    if solid) in display space so the dash pattern matches the bounded boxes, each piece
    drawn at the alpha ``fade`` gives at its midpoint."""
    to_disp, to_data = ax.transData.transform, ax.transData.inverted().transform
    d0, d1 = to_disp(p0), to_disp(p1)
    length = np.hypot(*(d1 - d0))
    if length <= 0:
        return
    px_per_pt = ax.figure.dpi / 72.0
    if nacr:   # solid
        on, off = 0.5 * px_per_pt, 0.0
    else:      # dashes scale with linewidth, as matplotlib's own do
        on, off = (BOX_LW * s * px_per_pt for s in NACR_LS[False][1])
    segs, cols = [], []
    s = 0.0
    while s < length:
        e = min(s + on, length)
        a, b = d0 + (d1 - d0) * s / length, d0 + (d1 - d0) * e / length
        da, db = to_data([a, b])
        alpha = fade(*(0.5 * (da + db)))
        if alpha > 0:
            segs.append([da, db])
            cols.append((*to_rgb(color), alpha))
        s = e + off
    ax.add_collection(LineCollection(segs, colors=cols, linewidths=BOX_LW,
                                     capstyle='butt', zorder=7))


def _draw_open_boxes(ax, ranges, pivot, other, n=200):
    """Boxes with a missing upper bound, drawn after the limits are frozen: they run to the
    panel edge on their open side(s), fill and side edges fading linearly to alpha = 0 there,
    with no edge line on the open side."""
    (xl, xh), (yl, yh) = ax.get_xlim(), ax.get_ylim()
    for col, r in ranges.items():
        if pivot not in r or other not in r:
            continue
        x0, x1, xopen = r[pivot]
        y0, y1, yopen = r[other]
        if not (xopen or yopen):
            continue
        if xopen:
            x1 = xh
        if yopen:
            y1 = yh
        if x1 <= x0 or y1 <= y0:          # the known bound is already off the panel
            continue
        layer, nacr = _scenario_style(col)
        c = LAYER_COLOR[layer]

        def fade(x, y, x0=x0, x1=x1, y0=y0, y1=y1, xopen=xopen, yopen=yopen):
            fx = np.clip((x1 - x) / (x1 - x0), 0, 1) if xopen else 1.0
            fy = np.clip((y1 - y) / (y1 - y0), 0, 1) if yopen else 1.0
            return fx * fy

        gx, gy = np.meshgrid(np.linspace(x0, x1, n), np.linspace(y0, y1, n))
        rgba = np.empty((n, n, 4))
        rgba[..., :3] = to_rgb(c)
        rgba[..., 3] = FILL_ALPHA * fade(gx, gy)
        ax.imshow(rgba, extent=(x0, x1, y0, y1), origin='lower', aspect='auto',
                  interpolation='bilinear', zorder=6)
        _faded_edge(ax, (x0, y0), (x0, y1), c, nacr, fade)          # left
        _faded_edge(ax, (x0, y0), (x1, y0), c, nacr, fade)          # bottom
        if not xopen:
            _faded_edge(ax, (x1, y0), (x1, y1), c, nacr, fade)      # right
        if not yopen:
            _faded_edge(ax, (x0, y1), (x1, y1), c, nacr, fade)      # top
    ax.set_xlim(xl, xh)                    # imshow would otherwise re-fit the limits
    ax.set_ylim(yl, yh)


def _zoom_window(ranges, pivot, other, pad=0.35, min_span=0.02):
    """Axis limits around every box in a panel, ignoring missing (open) upper bounds."""
    xs, ys = [], []
    for r in ranges.values():
        if pivot in r and other in r:
            for key, acc in ((pivot, xs), (other, ys)):
                lo, hi, open_top = r[key]
                acc.append(lo)
                acc.append(lo if open_top else hi)

    def lims(v):
        lo, hi = min(v), max(v)
        span = max(hi - lo, min_span)
        mid = 0.5 * (lo + hi)
        lo, hi = mid - 0.5 * span * (1 + 2 * pad), mid + 0.5 * span * (1 + 2 * pad)
        return max(lo, 0.0 if min(v) > 0 else -0.05 * span), hi
    return lims(xs), lims(ys)


def _legend_handles():
    h = [Patch(facecolor=c, alpha=0.5, edgecolor=c, label=l) for l, c in LAYER_COLOR.items()]
    h += [Line2D([], [], color='0.3', lw=1.1, ls=NACR_LS[False], label='no Na/Cr'),
          Line2D([], [], color='0.3', lw=1.1, ls=NACR_LS[True], label='with Na/Cr'),
          Line2D([], [], color='red', marker='x', ls='none', ms=6, mew=1.5,
                 label=BULK_LABEL)]
    return h


def plot_ranges_harker(comp, bulk, ranges, pivot, out_dir, zoom=False, ncols=4):
    unit = 'cation mol frac.'
    others = [k for k in comp if k != pivot]
    nrows = int(np.ceil(len(others) / ncols))
    fig, axes = plt.subplots(nrows, ncols, figsize=(TEXT_W, 1.45 * nrows + 0.35),
                             squeeze=False, layout='constrained')
    panels = []
    for k, other in enumerate(others):
        ax = axes[k // ncols][k % ncols]
        x = np.asarray(comp[pivot], float)
        y = np.asarray(comp[other], float)
        bins = 50
        if zoom:
            (xl, xh), (yl, yh) = _zoom_window(ranges, pivot, other)
            bins = [np.linspace(xl, xh, 26), np.linspace(yl, yh, 26)]
            keep = (x >= xl) & (x <= xh) & (y >= yl) & (y <= yh)
            x, y = x[keep], y[keep]
        _density_heatmap(ax, x, y, '', '', '', bins=bins, standard_xy=None)
        _draw_boxes(ax, ranges, pivot, other)
        ax.scatter([bulk[pivot]], [bulk[other]], marker='x', c='red', s=45, linewidths=1.5,
                   zorder=9)
        if zoom:
            ax.set_xlim(xl, xh)
            ax.set_ylim(yl, yh)
        else:                              # freeze what the data + bounded boxes gave
            ax.set_xlim(ax.get_xlim())
            ax.set_ylim(ax.get_ylim())
        ax.locator_params(nbins=3)
        _fonts(ax, title=_tex(other))
        panels.append((ax, other))
    for k in range(len(others), nrows * ncols):
        axes[k // ncols][k % ncols].axis('off')
    # Legend in the first empty panel if there is one, else below the grid.
    if len(others) < nrows * ncols:
        lax = axes[-1][-1]
        lax.legend(handles=_legend_handles(), loc='center', fontsize=FS['legend'] - 1.5,
                   frameon=False, handlelength=2.2)
    else:
        fig.legend(handles=_legend_handles(), loc='outside lower center', ncols=3,
                   fontsize=FS['legend'] - 1, frameon=False)
    fig.supxlabel(f'{_tex(pivot)} ({unit})', fontsize=FS['label'])
    fig.supylabel(unit, fontsize=FS['label'])
    # The faded edges are cut into dashes in display space, so lay the figure out first and
    # keep that layout: the open boxes sit inside the axes and cannot change it.
    fig.canvas.draw()
    fig.set_layout_engine('none')
    for ax, other in panels:
        _draw_open_boxes(ax, ranges, pivot, other)
    path = out_dir / f'weiyi_ranges_Harker_{pivot}_{FAMILY}{"_zoom" if zoom else ""}'
    fig.savefig(path.with_suffix('.pdf'), dpi=300, facecolor='white')
    fig.savefig(path.with_suffix('.png'), dpi=300, facecolor='white')
    plt.close(fig)
    print(f'  -> {path}')


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--out-dir', type=Path, default=HERE / 'generated')
    args = ap.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    sys.stdout.reconfigure(errors='backslashreplace')   # CSV row names may hold e.g. U+207A

    fam = FAMILIES[FAMILY]
    print(f'[weiyi ranges] {fam["label"]}')
    _P, _T, comp, keys = _load_family(fam)
    ranges = load_ranges(keys)
    bulk = bulk_cation_fractions()
    print('  bulk (cation mol frac):', {k: round(v, 5) for k, v in bulk.items()})
    for pivot in ('Si', 'Mg'):
        for zoom in (False, True):
            plot_ranges_harker(comp, bulk, ranges, pivot, args.out_dir, zoom=zoom)


if __name__ == '__main__':
    main()
