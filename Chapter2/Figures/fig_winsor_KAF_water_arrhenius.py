"""
Win-06-01b goethite, KAF vacuum step-heating (Farley et al., 2024):
 (1) Arrhenius plot of ln(D/a^2) for 3He and 4He, points coloured by the
     cumulative fraction of water released at the end of each step;
 (2) cumulative water vs cumulative 3He / 4He on a 1:1 plot.

Reads:
  data/Winsor_waterKAF_BJT.csv           (Pf = water pressure per step)
  generated/data/He{3,4}_KAFwinsor_diffusion.csv
      (D/a^2 reductions, written by fig_winsor_goethite_analysis.py)

Outputs (generated/):
  Winsor_KAF_Arrhenius_byWater.{pdf,png}
  Winsor_KAF_CumWater_vs_CumHe.{pdf,png}

Normalisation: water is normalised to the total released through the 330 C
step (same convention as alpha_w in fig_goethite_vacuum_kinetics.py; the
fusion step releases no water).  In the Arrhenius plot the fusion step is
not shown (no D/a^2).  In the 1:1 plot He is normalised to the total
including the fusion step (so the step heats end below 1 on the He axis,
and the fusion step is plotted as the final point at (1, 1)).
"""
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MultipleLocator

from plot_style import apply_style
TEXT_SCALE = 1.5   # 1.0 = shared dissertation style
apply_style(scale=TEXT_SCALE)

FIG_DIR = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(FIG_DIR, 'generated')
DATA_OUTDIR = os.path.join(OUTDIR, 'data')

# ---------------------------------------------------------------------------
# Data (29 step heats; row 30 of the raw file is the fusion step)
# ---------------------------------------------------------------------------
allrows = pd.read_csv(os.path.join(FIG_DIR, 'data', 'Winsor_waterKAF_BJT.csv'),
                      skiprows=1, encoding='utf-8-sig').iloc[:30].copy()
for c in ['Temp (C)', 'Pf', '3He PCC', '4He NCC']:
    allrows[c] = pd.to_numeric(allrows[c])
raw = allrows.iloc[:29].copy()
fusion = allrows.iloc[29]          # time = 0 row: fusion step, Pf = 0 (no water)
assert fusion['Pf'] == 0
water_cum = raw['Pf'].cumsum().to_numpy() / raw['Pf'].sum()

red = {iso: pd.read_csv(os.path.join(DATA_OUTDIR, f'He{iso}_KAFwinsor_diffusion.csv')).iloc[:29]
       for iso in ('3', '4')}
assert np.allclose(red['3']['Temp (C)'], raw['Temp (C)'])

# ---------------------------------------------------------------------------
# Figure 1: Arrhenius, coloured by cumulative water
# ---------------------------------------------------------------------------
CMAP = 'RdYlBu_r'
STYLE = {'3': dict(marker='o', ls='-',  label=r'$^3$He'),
         '4': dict(marker='D', ls=':', label=r'$^4$He')}

fig, ax = plt.subplots(figsize=(8.0, 5.4), layout='constrained')
for iso in ('3', '4'):
    x, y = red[iso]['10^4/T'].to_numpy(), red[iso]['ln(D/a^2)'].to_numpy()
    s = STYLE[iso]
    ax.plot(x, y, color='0.55', lw=1.1, ls=s['ls'], zorder=2)
    sc = ax.scatter(x, y, c=water_cum, cmap=CMAP, vmin=0, vmax=1, marker=s['marker'],
                    s=46 if iso == '3' else 34, edgecolor='k', linewidth=0.6, zorder=3)

ax.set_xlabel(r'$10^4/T$ (K$^{-1}$)')
ax.set_ylabel(r'$\ln(D/a^2)$ (s$^{-1}$)')
ax.set_xlim(16.2, 29.8)
ax.xaxis.set_major_locator(MultipleLocator(2))
ax.xaxis.set_minor_locator(MultipleLocator(1))
ax.yaxis.set_major_locator(MultipleLocator(5))
ax.yaxis.set_minor_locator(MultipleLocator(1))
ax.grid(which='major', color='0.8', lw=0.8, zorder=0)
ax.grid(which='minor', color='0.92', lw=0.5, zorder=0)
ax.set_axisbelow(True)

# secondary temperature axis along the top
temps = np.arange(100, 301, 50)
top = ax.secondary_xaxis('top', functions=(lambda x: 1e4 / x - 273.15,
                                           lambda t: 1e4 / (t + 273.15)))
top.set_xticks(temps)
top.set_xlabel('Temperature (°C)', labelpad=6)

ax.legend(handles=[Line2D([], [], color='0.4', marker=STYLE[i]['marker'], ls=STYLE[i]['ls'],
                          mfc='0.75', mec='k', mew=0.6, label=STYLE[i]['label'])
                   for i in ('3', '4')],
          loc='lower left', frameon=True, framealpha=0.95, edgecolor='0.7',
          title='Isotope', title_fontsize=11 * TEXT_SCALE)

cb = fig.colorbar(sc, ax=ax, pad=0.02, aspect=26)
cb.set_label('Cumulative water released\n(fraction of total)')
cb.outline.set_linewidth(0.6)

for ext in ('pdf', 'png'):
    fig.savefig(os.path.join(OUTDIR, f'Winsor_KAF_Arrhenius_byWater.{ext}'), dpi=300)
plt.close(fig)

# ---------------------------------------------------------------------------
# Figure 2: cumulative water vs cumulative He, 1:1
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9.2, 7.6), layout='constrained')
ax.plot([0, 1], [0, 1], color='k', lw=1.2, ls='--', zorder=1, label='1:1')
temp = raw['Temp (C)'].to_numpy()
for iso, col in (('3', '3He PCC'), ('4', '4He NCC')):
    he_tot = raw[col].sum() + fusion[col]
    he_cum = raw[col].cumsum().to_numpy() / he_tot
    s = STYLE[iso]
    # final segment to the fusion step (He -> 100 %, water unchanged)
    ax.plot(np.append(he_cum, 1.0), np.append(water_cum, 1.0), color='0.55', lw=1.1,
            ls=s['ls'], zorder=2)
    ax.scatter([1.0], [1.0], marker=s['marker'], s=70 if iso == '3' else 54, facecolor='white',
               edgecolor='k', linewidth=1.0, zorder=4)
    sc2 = ax.scatter(he_cum, water_cum, c=temp, cmap='RdYlBu_r', vmin=175, vmax=temp.max(),
                     marker=s['marker'], s=46 if iso == '3' else 34,
                     edgecolor='k', linewidth=0.6, zorder=3)

ax.set_xlim(-0.02, 1.02)
ax.set_ylim(-0.02, 1.02)
ax.set_aspect('equal')
ax.set_xlabel('Cumulative Fractional He Released')
ax.set_ylabel('Cumulative Fractional Water Released')
ax.xaxis.set_major_locator(MultipleLocator(0.2))
ax.yaxis.set_major_locator(MultipleLocator(0.2))
ax.xaxis.set_minor_locator(MultipleLocator(0.05))
ax.yaxis.set_minor_locator(MultipleLocator(0.05))
ax.grid(which='major', color='0.8', lw=0.8, zorder=0)
ax.grid(which='minor', color='0.92', lw=0.5, zorder=0)
ax.set_axisbelow(True)
ax.legend(handles=[Line2D([], [], color='k', ls='--', lw=1.2, label='1:1')] +
                  [Line2D([], [], color='0.4', marker=STYLE[i]['marker'], ls=STYLE[i]['ls'],
                          mfc='0.75', mec='k', mew=0.6, label=STYLE[i]['label'])
                   for i in ('3', '4')] +
                  [Line2D([], [], color='none', marker='o', mfc='white', mec='k', mew=1.0,
                          label='Fusion step')],
          loc='lower right', frameon=True, framealpha=0.95, edgecolor='0.7')
cb2 = fig.colorbar(sc2, ax=ax, pad=0.02, fraction=0.046, aspect=22, extend='min')
cb2.set_label('Step temperature (°C)')
cb2.outline.set_linewidth(0.6)

for ext in ('pdf', 'png'):
    fig.savefig(os.path.join(OUTDIR, f'Winsor_KAF_CumWater_vs_CumHe.{ext}'), dpi=300)
plt.close(fig)
print('wrote figures to', OUTDIR)
