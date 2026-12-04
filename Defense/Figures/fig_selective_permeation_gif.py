"""
Animated (GIF) schematic of selective permeation through a semi-permeable membrane.

Initial frame: right chamber is vacuum; left chamber holds an equal mix of small
(blue) and large (orange) molecules. The membrane passes small molecules freely
but acts as a hard wall for large ones, so the small species equilibrates
across both chambers while the large species stays trapped on the left.

2-D hard-disk gas (elastic disk-disk collisions, equal mean kinetic energy per
molecule so small ones move faster), reflecting outer walls.

Output: selective_permeation.gif, selective_permeation_first_frame.png
"""
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
from PIL import Image

OUTDIR = os.path.dirname(os.path.abspath(__file__))

# ---- parameters ----
SEED = 7
N_SMALL = 24
N_LARGE = 10                 # small and large molecule counts
R_SMALL, R_LARGE = 0.028, 0.060
M_SMALL, M_LARGE = 1.0, (R_LARGE / R_SMALL) ** 2
KE = 0.5 * 0.55**2 * M_SMALL        # mean 1-D-ish kinetic energy scale
L = 1.0                     # half-width of box (x in [-L, L]), height H
XM = -L + 2 * L / 4         # membrane x: left chamber is 1/3 the width of the right
H = 1.0
N_FRAMES = 150
FRAME_MS = 50
SUBSTEPS = 6
DT = 0.06 / SUBSTEPS
DPI = 300

C_SMALL, C_LARGE = '#2a6fdb', '#e8871e'
C_MEM = '#555555'

rng = np.random.default_rng(SEED)
n = N_SMALL + N_LARGE
r = np.r_[np.full(N_SMALL, R_SMALL), np.full(N_LARGE, R_LARGE)]
m = np.r_[np.full(N_SMALL, M_SMALL), np.full(N_LARGE, M_LARGE)]
small = np.r_[np.ones(N_SMALL, bool), np.zeros(N_LARGE, bool)]

# ---- initial positions: non-overlapping, all on left side ----
pos = np.zeros((n, 2))
for i in np.argsort(-r):                      # place large first
    for _ in range(10000):
        p = np.array([rng.uniform(-L + r[i], XM - r[i] - 0.02),
                      rng.uniform(r[i], H - r[i])])
        placed = [j for j in range(n) if (pos[j] != 0).any()]
        if all(np.hypot(*(p - pos[j])) > r[i] + r[j] + 0.01 for j in placed):
            pos[i] = p
            break
    else:
        raise RuntimeError('could not place particles')
speed = np.sqrt(2 * KE / m)
ang = rng.uniform(0, 2 * np.pi, n)
vel = speed[:, None] * np.c_[np.cos(ang), np.sin(ang)]


def step():
    global pos, vel
    pos = pos + vel * DT
    # outer walls
    for ax, lo, hi in ((0, -L, L), (1, 0, H)):
        low = pos[:, ax] < lo + r
        high = pos[:, ax] > hi - r
        pos[low, ax] = 2 * (lo + r[low]) - pos[low, ax]
        pos[high, ax] = 2 * (hi - r[high]) - pos[high, ax]
        vel[low | high, ax] *= -1
    # membrane at x=XM: large molecules bounce, small pass
    big = ~small
    dx = pos[:, 0] - XM
    hit_r = big & (dx > -r) & (vel[:, 0] < 0) & (dx < r)
    hit_l = big & (dx < r) & (vel[:, 0] > 0) & (dx > -r)
    pos[hit_r, 0] = XM + 2 * r[hit_r] - dx[hit_r]
    pos[hit_l, 0] = XM - 2 * r[hit_l] - dx[hit_l]
    vel[hit_r | hit_l, 0] *= -1
    # disk-disk elastic collisions
    for i in range(n):
        d = pos[i + 1:] - pos[i]
        dist = np.hypot(d[:, 0], d[:, 1])
        for k in np.nonzero(dist < r[i] + r[i + 1:])[0]:
            j = i + 1 + k
            nvec = d[k] / max(dist[k], 1e-12)
            rel = vel[i] - vel[j]
            vn = rel @ nvec
            if vn <= 0:
                continue
            imp = 2 * vn / (m[i] + m[j])
            vel[i] -= imp * m[j] * nvec
            vel[j] += imp * m[i] * nvec
            overlap = r[i] + r[j] - dist[k]
            pos[i] -= nvec * overlap * m[j] / (m[i] + m[j])
            pos[j] += nvec * overlap * m[i] / (m[i] + m[j])


# ---- figure ----
fig, ax = plt.subplots(figsize=(7, 3.6), dpi=DPI)
ax.set_xlim(-L - 0.04, L + 0.04)
ax.set_ylim(-0.04, H + 0.04)
ax.set_aspect('equal')
ax.axis('off')
ax.add_patch(Rectangle((-L, 0), 2 * L, H, fill=False, ec='k', lw=2))
# membrane: dashed column with pore gaps
for y0 in np.arange(0.0, H, 0.1):
    ax.add_patch(Rectangle((XM - 0.012, y0 + 0.012), 0.024, 0.076, fc=C_MEM, ec='none'))
ax.text((-L + XM) / 2, H + 0.06, 'Tube', ha='center', va='bottom', fontsize=11)
ax.text((XM + L) / 2, H + 0.06, 'Vacuum', ha='center', va='bottom', fontsize=11)
ax.text(XM, -0.06, 'Glass', ha='center', va='top', fontsize=9, color=C_MEM)
ax.set_ylim(-0.12, H + 0.14)
ax.plot([], [], 'o', c=C_SMALL, ms=6, label='Helium')
ax.plot([], [], 'o', c=C_LARGE, ms=11, label='Water')
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.02), ncol=2, frameon=False, fontsize=9)
patches = [Circle(pos[i], r[i], fc=C_SMALL if small[i] else C_LARGE,
                  ec='k', lw=0.6, alpha=0.9) for i in range(n)]
for p in patches:
    ax.add_patch(p)
fig.tight_layout()


def render():
    for i, p in enumerate(patches):
        p.center = pos[i]
    fig.canvas.draw()
    return Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[..., :3].copy())


frames = []
for f in range(N_FRAMES):
    frames.append(render())
    if f == 0:
        frames[0].save(os.path.join(OUTDIR, 'selective_permeation_first_frame.png'))
    for _ in range(SUBSTEPS):
        step()

# hold first and last frames briefly
durations = [FRAME_MS] * len(frames)
durations[0] = 1000
durations[-1] = 1500
out = os.path.join(OUTDIR, 'selective_permeation.gif')
frames[0].convert('P', palette=Image.ADAPTIVE).save(
    out, save_all=True, append_images=[im.convert('P', palette=Image.ADAPTIVE) for im in frames[1:]],
    duration=durations, loop=0, optimize=True)

xs = pos[:, 0] - XM
print('final: small left/right = %d/%d ; large left/right = %d/%d' % (
    (small & (xs < 0)).sum(), (small & (xs > 0)).sum(),
    (~small & (xs < 0)).sum(), (~small & (xs > 0)).sum()))
print(out, os.path.getsize(out) // 1024, 'kB')
