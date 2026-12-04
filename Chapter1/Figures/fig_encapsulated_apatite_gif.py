"""
Animated (GIF) version of the encapsulated Durango apatite permeation-lag figure.

Sequence:
  1. Uncorrected (red) data shown alone.
  2. A copy of the red data moves linearly (in ln(D/a^2), with its error bars)
     to the corrected positions, shifting colour red -> purple -> blue.
     The original red data stay fixed.
  3. Both populations are held.
  4. The uncorrected (red) data fade out entirely.
  5. Final hold on the corrected data.

Reads: data/apatite_tube_plotables.csv
Output: generated/encapsulated_DApErr.gif
        generated/encapsulated_DApErr_first_frame.png  (still of the first frame)
"""
import os, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot_style import apply_style
apply_style()
DATA_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(DATA_DIR)
OUTDIR = os.path.join(DATA_DIR, 'generated')
os.makedirs(OUTDIR, exist_ok=True)

# ---- animation timing (frames) and rendering ----
FRAME_MS = 50
N_START_HOLD = 20   # red only
N_MOVE = 45         # copy travels red -> blue
N_MID_HOLD = 20     # both populations shown
N_FADE = 35         # red fades out
N_END_HOLD = 30     # corrected only
DPI = 150
BASE_ALPHA = 0.6

# ---- data ----
ApatiteDat = pd.read_csv('data/apatite_tube_plotables.csv')
plotable = (ApatiteDat['2s'] < 2).to_numpy()
x_all = ApatiteDat['10000/TK'].to_numpy()
y_unc = ApatiteDat['UncCor'].to_numpy()
e_unc = ApatiteDat['U2s'].to_numpy()
x_cor = x_all[plotable]
y_cor = ApatiteDat['Cor ln(d/a^2)'].to_numpy()[plotable]
e_cor = ApatiteDat['2s'].to_numpy()[plotable]
y_start = y_unc[plotable]
e_start = e_unc[plotable]

Ctemps = np.array([100, 150, 200, 250, 300, 400])
xlim = [1E4 / (420 + 273), 1E4 / (80 + 273)]
farley_y = np.log(((10**1.5) / 0.015**2)
                  * np.exp(-33000 / (1.987 * (273 + np.array([420, 80])))))

RED = np.array([1.0, 0.0, 0.0])
BLUE = np.array([0.0, 0.0, 1.0])  # linear blend passes through purple (0.5, 0, 0.5)

# fixed y-limits so the axes never rescale mid-animation
_ally = np.concatenate([y_unc - e_unc, y_unc + e_unc, y_cor - e_cor, y_cor + e_cor,
                        farley_y])
pad = 0.05 * (_ally.max() - _ally.min())
ylim = (_ally.min() - pad, _ally.max() + pad)


def draw_frame(t_move, red_alpha, show_moving):
    """Render one frame; return an RGB uint8 array."""
    fig = plt.figure()
    ax1 = fig.add_subplot(111)
    ax2 = ax1.twiny()

    ax1.plot(xlim, farley_y, color='green',
             label='Farley, 2000 Durango, r = 150 µm')

    if red_alpha > 0:
        ax1.errorbar(x_all, y_unc, yerr=e_unc, marker='s', capsize=5,
                     color='red', alpha=red_alpha, linestyle=':',
                     label='Uncorrected Apparent Diffusivities')

    if show_moving:
        y_now = y_start + t_move * (y_cor - y_start)
        e_now = e_start + t_move * (e_cor - e_start)
        col = tuple((1 - t_move) * RED + t_move * BLUE)
        label = ('Corrected Apparent Diffusivities' if t_move >= 1
                 else 'Correcting...')
        ax1.errorbar(x_cor, y_now, yerr=e_now, capsize=5, alpha=BASE_ALPHA,
                     marker='o', color=col, linestyle=':', label=label)

    ax1.set_xlim(xlim)
    ax1.set_ylim(ylim)
    ax2.set_xticks(1E4 / (Ctemps + 273))
    ax2.set_xlim(ax1.get_xlim())
    ax2.set_xticklabels(Ctemps)
    ax2.set_xlabel('Temperature (°C)')
    ax1.set_xlabel(r'$10^4/T$ (K)')
    ax1.set_ylabel(r'$\ln(D/a^2)$ (s$^{-1}$)')
    ax1.grid(True)
    ax1.legend(loc='upper right')
    plt.title('Permeation Lag in Encapsulated Durango Apatite')
    fig.tight_layout()
    fig.set_dpi(DPI)
    fig.canvas.draw()
    img = np.asarray(fig.canvas.buffer_rgba())[..., :3].copy()
    plt.close(fig)
    return img


# ---- build frame schedule: (t_move, red_alpha, show_moving) ----
schedule = []
schedule += [(0.0, BASE_ALPHA, False)] * N_START_HOLD
schedule += [(t, BASE_ALPHA, True) for t in np.linspace(0, 1, N_MOVE)]
schedule += [(1.0, BASE_ALPHA, True)] * N_MID_HOLD
schedule += [(1.0, a, True) for a in np.linspace(BASE_ALPHA, 0, N_FADE)]
schedule += [(1.0, 0.0, True)] * N_END_HOLD

cache = {}
frames = []
for s in schedule:
    if s not in cache:
        cache[s] = Image.fromarray(draw_frame(*s)).convert(
            'P', palette=Image.ADAPTIVE, colors=256)
    frames.append(cache[s])

# still image of the first frame (uncorrected data only)
still = os.path.join(OUTDIR, 'encapsulated_DApErr_first_frame.png')
Image.fromarray(draw_frame(*schedule[0])).save(still)
print(f'Wrote {still}')

out = os.path.join(OUTDIR, 'encapsulated_DApErr.gif')
frames[0].save(out, save_all=True, append_images=frames[1:],
               duration=FRAME_MS, loop=0, optimize=False, disposal=2)
print(f'Wrote {out}: {len(frames)} frames, {os.path.getsize(out)/1e6:.2f} MB')
