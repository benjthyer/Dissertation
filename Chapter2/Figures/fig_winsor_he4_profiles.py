"""
Present-day radiogenic 4He concentration profiles in the dominant diffusion
domain of Win-06-01b goethite, for the best age-consistent steady-cooling and
burial thermal histories of the adopted four-domain structure.

The profile is the eigenfunction series used throughout the thermal-history
model (winsor_he43_mdd.path_modes_multi):

    C(x) = sum_k A_k sin(k pi x) / x ,   x = rho / a  (radial position / domain radius),

with A_k the present-day mode amplitudes for production P = 1 per Myr. C0 is
the bulk (volume-averaged) present-day 4He concentration of the same domain,
C0 = 3 * integral_0^1 x^2 C dx = 3 * sum_k A_k (-1)^(k+1) / (k pi), so
C/C0 > 1 in the interior and C/C0 = 0 at the boundary. The same A_k,
decayed by exp(-k^2 pi^2 tau) in the laboratory, give the predicted 4He/3He
spectrum (fig_winsor_mdd_report.py), so these are exactly the profiles that the
spectrum fits imply.

Radial position is normalized to the radius r0 of the dominant domain itself
(97% of the 3He; 1.12 times the Stage 1 reference radius), so rho/r0 runs
from 0 to 1. The second version gives radial position in micrometres for an
assumed r0 (default 60 um).

The shaded rim marks the outer shell of the dominant domain that holds the
same fraction of its (uniform) 3He as the domain released during the
experiment (~12%): a guide to how deep the step heat samples, not a sharp
boundary.

Reads caches only:
  generated/data/mdd_free/absolute/N4.json
  generated/data/mdd_free/absolute/maps_N4.csv              (burial grid)
  generated/data/mdd_free/absolute/maps_alt_linear_N4.csv   (steady-cooling grid)

Writes (generated/mdd_free/absolute/chapter/):
  ch2_mdd_he4_profiles_N4_rr0.{pdf,png}   radial position as rho / r0 (r0 = dominant-domain radius)
  ch2_mdd_he4_profiles_N4_um.{pdf,png}    radial position in micrometres
  ../../../data/mdd_free/absolute/he4_profiles_N4.csv

Usage: python fig_winsor_he4_profiles.py [--r0-um 60]
"""
import os
import sys
import json

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import winsor_he43_model as M
import winsor_he43_mdd as D
from plot_style import apply_style

ARGS = sys.argv[1:]
R0_UM = float(ARGS[ARGS.index('--r0-um') + 1]) if '--r0-um' in ARGS else 60.0
N_SEL = 4
DATA_DIR = os.path.join(M.DATA_OUTDIR, 'mdd_free', 'absolute')
OUT = os.path.join(M.OUTDIR, 'mdd_free', 'absolute', 'chapter')
os.makedirs(OUT, exist_ok=True)

# Same conventions as fig_winsor_mdd_report.py
MEASURED_AGE = (130.0, 180.0)
T_END_LINEAR = 25.0
DT_MYR = 1.0
C_BUR, C_COOL, C_REF, INK = '#2a78d6', '#1baa6b', '#eb6834', '#222222'


def age_ok(a):
    return (a >= MEASURED_AGE[0]) & (a <= MEASURED_AGE[1])


def best_age_consistent(g):
    ok = g[age_ok(g['bulk_age_Ma'])]
    return (ok if len(ok) else g).loc[(ok if len(ok) else g)['chi2'].idxmin()]


res = json.load(open(os.path.join(DATA_DIR, f'N{N_SEL}.json')))
f, r = np.asarray(res['f']), np.asarray(res['r'])
j_main = int(np.argmax(f))
r_main = float(r[j_main])
f_lab = float(res['frac_degassed_in_lab'][j_main])

gb = pd.read_csv(os.path.join(DATA_DIR, f'maps_N{N_SEL}.csv'))
gl = pd.read_csv(os.path.join(DATA_DIR, f'maps_alt_linear_N{N_SEL}.csv'))
bb, bl = best_age_consistent(gb), best_age_consistent(gl)
paths = [
    dict(key='cooling', color=C_COOL, t_form=float(bl['t_form_Ma']),
         nodes=([bl['t_form_Ma'], 0.0], [bl['T_C'], T_END_LINEAR]),
         label=rf"Steady cooling: {bl['T_C']:.0f} °C at {bl['t_form_Ma']:.0f} Ma → 25 °C"),
    dict(key='burial', color=C_BUR, t_form=float(bb['t_form_Ma']),
         nodes=([bb['t_form_Ma'], bb['t_peak_Ma'], 50.0, 0.0], [M.T_SURF, bb['T_max_C'], M.T_SURF, M.T_SURF]),
         label=rf"Burial: {bb['t_form_Ma']:.0f} Ma, peak {bb['T_max_C']:.0f} °C at {bb['t_peak_Ma']:.0f} Ma"),
]

# radial grid on the domain's own radius, dense toward the rim
x = np.unique(np.r_[np.linspace(0.0, 0.9, 400), 1.0 - np.geomspace(0.1, 1e-5, 1200), 1.0])
k = np.arange(1, M.K_MODES + 1)
with np.errstate(invalid='ignore', divide='ignore'):
    S = np.where(x[:, None] > 0, np.sin(np.outer(x, k) * np.pi) / x[:, None], k[None, :] * np.pi)

rows = dict(rho_over_r0=x, rho_um=x * R0_UM)
for p in paths:
    A = D.path_modes_multi(*p['nodes'], r, dt_myr=DT_MYR)[j_main]
    p['C_bulk'] = 3.0 * float(A @ M.W_INT)             # volume-averaged concentration
    p['C'] = (S @ A) / p['C_bulk']                       # C / C0, C0 = bulk concentration
    p['retained'] = p['C_bulk'] / p['t_form']           # bulk / full-retention concentration
    rows[f"C_over_C0_{p['key']}"] = p['C']
pd.DataFrame(rows).to_csv(os.path.join(DATA_DIR, f'he4_profiles_N{N_SEL}.csv'), index=False)

x_lab = (1.0 - f_lab) ** (1.0 / 3.0)                    # shell holding the lab-released 3He fraction


def plot(scale, unit_label, fname):
    apply_style(scale=1.1)
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.4), gridspec_kw=dict(width_ratios=[1.25, 1]))
    edge = scale
    ymax = 1.05 * max(p['C'].max() for p in paths)
    for ax, zoom in zip(axes, (False, True)):
        ax.axvspan(x_lab * edge, edge, color='#ececec', lw=0, zorder=0)
        ax.axhline(1.0, color=INK, lw=1.0, ls=':', zorder=1)
        for p in paths:
            ax.plot(x * edge, p['C'], color=p['color'], lw=2.4, zorder=3)
        ax.set_ylim(0, ymax)
        ax.set_xlabel(unit_label)
        if zoom:
            ax.set_xlim(0.85 * edge, edge)
            ax.set_title('Outer 15% of the radius', fontsize=13)
        else:
            ax.set_xlim(0, edge)
            ax.set_ylabel(r'$C/C_0$ (radiogenic $^4$He)')
            ax.set_title(rf'Dominant domain ({100 * f[j_main]:.0f}% of $^3$He)', fontsize=13)
    handles = [Line2D([], [], color=p['color'], lw=2.4, label=p['label']) for p in paths]
    handles += [Line2D([], [], color=INK, lw=1.0, ls=':', label=r'$C_0$: bulk concentration'),
                plt.Rectangle((0, 0), 1, 1, fc='#ececec', ec='none',
                              label=rf'Outer shell degassed in the experiment ({100 * f_lab:.0f}% of $^3$He)')]
    axes[0].legend(handles=handles, loc='lower left', fontsize=12.5, framealpha=0.95)
    fig.tight_layout()
    for ext in ('pdf', 'png'):
        fig.savefig(os.path.join(OUT, f'{fname}.{ext}'), dpi=200)
    plt.close(fig)


plot(1.0, r'Radial position, $\rho/r_0$', f'ch2_mdd_he4_profiles_N{N_SEL}_rr0')
plot(R0_UM, rf'Radial position ($\mu$m; $r_0$ = {R0_UM:g} $\mu$m)', f'ch2_mdd_he4_profiles_N{N_SEL}_um')

for p in paths:
    C = p['C']
    def depth_at(level):
        i = np.where(C < level)[0]
        return (1 - x[i[0]]) if len(i) else np.nan
    print(f"{p['key']:8s} t_form={p['t_form']:.0f}  retained={p['retained']:.3f}  C/C0 centre={C[0]:.3f}  "
          f"C/C0 max={C.max():.3f}  depth(C/C0<1)={depth_at(1.0) * R0_UM:.2f} um  depth(<0.5)={depth_at(0.5) * R0_UM:.2f} um")
print(f"r_main/r_stage1={r_main:.4f}  lab-degassed fraction={f_lab:.3f}  shell x>{x_lab:.4f} "
      f"(outer {(1 - x_lab) * R0_UM:.2f} um for r0 = {R0_UM:g} um)")
